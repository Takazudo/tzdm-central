#include "engine.h"
#ifdef TZDM_WIDE
#include "wide.h"
#ifndef TZDM_VOICE
#error "The wide engine requires Zig voice kernels"
#endif
#endif
#include "../dsp/processors.hpp"
#ifdef __wasm__
// Placement construction in fixed storage without a C++ runtime.
inline void* operator new(__SIZE_TYPE__, void* address) noexcept { return address; }
#else
#include <new>
#endif

namespace {
using namespace tzdm::dsp;

static_assert(sizeof(tzdm_node) == 96 && sizeof(tzdm_plan) == 3088);
using Index = uint32_t;
constexpr Index absent = TZDM_NODES;

#ifdef TZDM_TEST
#include "sinks.hpp"
#endif

bool identifier(const char* id) {
    if (id[0] < 'a' || id[0] > 'z') return false;
    for (Index i = 1; i < TZDM_ID; ++i) {
        const char c = id[i];
        if (!c) continue;
        if (!id[i - 1]) return false;
        if (c != '-' && !(c >= 'a' && c <= 'z') && !(c >= '0' && c <= '9')) return false;
    }
    return true;
}

template<class T>
bool sameId(const T& a, const T& b) {
    for (Index i = 0; i < TZDM_ID; ++i)
        if (a.id[i] != b.id[i]) return false;
    return true;
}

#ifndef TZDM_WIDE
bool supported(Index abi) {
#ifdef TZDM_VOICE
    if (abi == TZDM_ABI2) return true;
#endif
    return abi == TZDM_ABI;
}

Index stride(Index abi) { return abi == TZDM_ABI2 ? 8 : 4; }

#endif

bool inputSlot(Index model, Index slot) {
#ifdef TZDM_TEST
    if (model == through || model == gate) return slot == 0;
#endif
    if (model == TZDM_OSC2 || model == TZDM_ASR) return slot == 1;
    if (model == TZDM_MULT || model == TZDM_VCF || model == TZDM_MIX4) return slot < 2;
    return model == TZDM_FOLD && slot < 3;
}

Index outputs(Index abi, Index model) {
#ifdef TZDM_TEST
    if (model == stimulus || model == through || model == gate) return 1;
#endif
    if (abi == TZDM_ABI2) {
        if (model == TZDM_MULT) return 6;
        if (model == TZDM_OSC2) return 4;
        if (model == TZDM_ASR || model == TZDM_VCF || model == TZDM_MIX4) return 1;
    }
    if (model == TZDM_OSC) return 4;
    return model == TZDM_AR || model == TZDM_FOLD ? 1 : 0;
}

#ifndef TZDM_WIDE
bool output(const tzdm_plan& plan, Index address) {
    if (!address) return true;
    const Index width = stride(plan.abi);
    const Index node = (address - 1) / width;
    return node < plan.count && (address - 1) % width < outputs(plan.abi, plan.nodes[node].model);
}

#endif

#ifdef TZDM_WIDE_FIXTURES
#ifndef TZDM_WIDE
#error "Wide fixtures require the private wide engine"
#endif
constexpr Index sparse = 0xf001;
#endif

#ifdef TZDM_WIDE_RECEIVERS
#ifndef TZDM_WIDE
#error "Receiver revisions require the private wide engine"
#endif
constexpr Index receiverBytes = 96; // receivers.zig checks the same bound
constexpr bool receiver(Index model) { return model >= TZDM_OSC3 && model <= TZDM_MIX42; }
#else
constexpr Index receiverBytes = 64;
[[maybe_unused]] constexpr bool receiver(Index) { return false; }
#endif

const detail::Range* parameter(Index model, Index slot) {
#ifdef TZDM_WIDE_FIXTURES
    static constexpr detail::Range testVoltage{-12, 12, 0};
    if (model == sparse && slot == 11) return &testVoltage;
#endif
    static constexpr detail::Range ar[] = {Ar::rise, Ar::fall};
    static constexpr detail::Range fold[] = {Fold::fold, Fold::depth, Fold::bias, Fold::level};
    static constexpr detail::Range unit{0, 1, 0}, bipolar{-1, 1, 0};
#ifdef TZDM_WIDE_RECEIVERS
    static constexpr detail::Range duty{0.036, 0.94, 0.5};
    if (model == TZDM_OSC3) {
        static constexpr const detail::Range* range[] = {&Osc::hz, nullptr, &bipolar, &duty, &bipolar, &unit};
        return slot < 6 ? range[slot] : nullptr;
    }
    if (model == TZDM_AR3) return slot < 2 ? ar + slot : nullptr;
    if (model == TZDM_VCF2) return slot > 5 ? nullptr : slot == 2 || slot == 3 || slot == 5 ? &bipolar : &unit;
    if (model == TZDM_MIX42) return slot > 9 ? nullptr : slot == 1 || slot > 5 ? &bipolar : &unit;
#endif
    if ((model == TZDM_OSC || model == TZDM_OSC2) && slot == 0) return &Osc::hz;
    if ((model == TZDM_AR || model == TZDM_ASR) && slot < 2) return ar + slot;
    if (model == TZDM_FOLD && slot < 4) return fold + slot;
    if (model == TZDM_VCF && slot < 3) return slot == 2 ? &bipolar : &unit;
    if (model == TZDM_MIX4 && slot < 3) return slot == 1 ? &bipolar : &unit;
#ifdef TZDM_TEST
    static constexpr detail::Range voltage{-12, 12, 0};
    if (model == stimulus && slot == 0) return &voltage;
#endif
    return nullptr;
}

bool valid(const detail::Range* range, double value) {
    return range && value >= range->min && value <= range->max;
}

bool accepts(Index model, Index slot, double value) {
#ifdef TZDM_WIDE_RECEIVERS
    // SYNC has named positions, 0 off and 1 hard. Nothing lies between them.
    if (model == TZDM_OSC3 && slot == 5 && value != 0 && value != 1) return false;
#endif
    return valid(parameter(model, slot), value);
}

#ifdef TZDM_WIDE
#include "wide-plan.hpp"
#else
using Node = tzdm_node;
using Plan = tzdm_plan;
using Scratch = tzdm_plan;
constexpr Index playbackAbi = TZDM_ABI2;

int validate(const tzdm_plan& plan) {
    if (plan.count > TZDM_NODES) return TZDM_CAPACITY;
    if (!supported(plan.abi) || !output(plan, plan.monitor)) return TZDM_INVALID;
    Index cables = 0;
    for (Index i = 0; i < plan.count; ++i) {
        const auto& n = plan.nodes[i];
        if (!identifier(n.id) || !outputs(plan.abi, n.model)) return TZDM_INVALID;
        for (Index j = 0; j < i; ++j)
            if (sameId(n, plan.nodes[j])) return TZDM_INVALID;
        for (Index p = 0; p < 4; ++p) {
            const auto* range = parameter(n.model, p);
            if (range ? !valid(range, n.param[p]) : n.param[p] != 0) return TZDM_INVALID;
        }
        for (Index p = 0; p < 3; ++p) {
            const Index a = n.input[p];
            if (!a) continue;
            const bool external = plan.abi == TZDM_ABI2 && a >= TZDM_PITCH && a <= TZDM_CC1;
            if (!inputSlot(n.model, p) || (!external && !output(plan, a))) return TZDM_INVALID;
            if (++cables > TZDM_CABLES) return TZDM_CAPACITY;
        }
    }
    if (plan.abi == TZDM_ABI2) {
        for (Index i = plan.count; i < TZDM_NODES; ++i) {
            const auto* bytes = reinterpret_cast<const unsigned char*>(&plan.nodes[i]);
            for (Index j = 0; j < sizeof(tzdm_node); ++j)
                if (bytes[j]) return TZDM_INVALID;
        }
    }
    return TZDM_OK;
}

#endif

#ifdef TZDM_VOICE
extern "C" Index voice_high(const void*);
extern "C" void voice_init(void*, Index);
#ifdef TZDM_WIDE_RECEIVERS
extern "C" Index receiver_high(const void*, Index);
extern "C" void receiver_init(void*, Index);
extern "C" void receiver_step(void*, Index, double, const double*, const Index*, const double*, double*);
#endif
extern "C" void voice_step(void*, Index, double, const double*, const Index*, double, double, double*);
#endif

struct State {
    Osc osc;
    Ar ar;
    Fold fold;
    double previous[8]{};
#ifdef TZDM_VOICE
    alignas(8) unsigned char voice[receiverBytes]{};
    double sampleRate;
#endif
#ifdef TZDM_TEST
    GateSink sink;
#endif

    explicit State(double rate = 48000, Index model = 0) : osc(rate), ar(rate), fold(rate) {
#ifdef TZDM_VOICE
        sampleRate = rate;
        if (model >= TZDM_OSC2 && model <= TZDM_MIX4) voice_init(voice, model);
#ifdef TZDM_WIDE_RECEIVERS
        if (receiver(model)) receiver_init(voice, model);
#endif
#else
        (void)model;
#endif
    }

    void process(const Node& node, const Input* in, double* out) {
        const auto* p = node.param;
        switch (node.model) {
        case TZDM_OSC: {
            const auto waves = osc.process({p[0]});
            out[0] = waves.sin;
            out[1] = waves.tri;
            out[2] = waves.saw;
            out[3] = waves.pul;
            break;
        }
        case TZDM_AR: out[0] = ar.process({p[0], p[1]}).env; break;
        case TZDM_FOLD: out[0] = fold.process({p[0], p[1], p[2], p[3]}, {in[0], in[1], in[2]}).out; break;
#ifdef TZDM_VOICE
        case TZDM_OSC2: case TZDM_ASR: case TZDM_MULT: case TZDM_VCF: case TZDM_MIX4:
            voice_step(voice, node.model, sampleRate, p, node.input, in[0].volts, in[1].volts, out);
            break;
#endif
#ifdef TZDM_WIDE_RECEIVERS
        case TZDM_OSC3: case TZDM_AR3: case TZDM_VCF2: case TZDM_MIX42: {
            double volts[TZDM_WIDE_INPUTS];
            for (Index i = 0; i < TZDM_WIDE_INPUTS; ++i) volts[i] = in[i].volts;
            receiver_step(voice, node.model, sampleRate, p, node.input, volts, out);
            break;
        }
#endif
#ifdef TZDM_TEST
        case stimulus: out[0] = p[0]; break;
        case through: out[0] = in[0].read(); break;
        case gate: out[0] = sink.edge(in[0].read()); break;
#endif
        }
    }
};

#include "events.hpp"
#ifdef TZDM_WIDE
#include "wide-bank.hpp"
#else
#include "topology.hpp"

struct Bank {
    tzdm_plan plan{};
    State state[TZDM_NODES];
    Input in[TZDM_NODES][3];
    Topology topology{};

    void clear(Index i, Mask groups, double rate) {
        const Index model = plan.nodes[i].model;
        if (model != TZDM_MULT) {
            if (groups & bit(group(i))) state[i] = State(rate, model);
            return;
        }
        // B-MULT is stateless apart from its six delayed voltages.
        for (Index bank = 0; bank < 2; ++bank)
            if (groups & bit(group(i, bank)))
                for (Index k = 0; k < 3; ++k) state[i].previous[3 * bank + k] = 0;
    }

    double sample(Adapter& adapter) {
        // Gather every cable before publishing any new output. This also
        // defines a one-sample delay on every edge in a feedback cycle.
        for (Index i = 0; i < plan.count; ++i) {
            for (Index p = 0; p < 3; ++p) {
                const Index a = plan.nodes[i].input[p];
                if (a >= TZDM_PITCH) in[i][p] = {true, adapter.previous[a - TZDM_PITCH]};
                else in[i][p] = {a != 0, a ? read(a) : 0};
            }
        }
        for (Index i = 0; i < plan.count; ++i)
            state[i].process(plan.nodes[i], in[i], state[i].previous);
        if (plan.abi == TZDM_ABI2) adapter.publish();
        return plan.monitor ? read(plan.monitor) : 0;
    }

    double read(Index address) const {
        const Index width = stride(plan.abi);
        return state[(address - 1) / width].previous[(address - 1) % width];
    }
};

#endif
#include "probes.hpp"

struct Audition {
    bool active = false, pending = false, cancelling = false;
    Index node = 0, slot = 0;
    double original = 0;

    void restore(Plan& plan) {
        if (active) plan.nodes[node].param[slot] = original;
        *this = {};
    }
};
} // namespace

struct tzdm_engine {
    ProbeSet probes{};
    Audition audition{};
    uint64_t frame = 0;
    double rate;
    Scratch scratch{};
    Bank banks[2];
    Index active = 0;
    bool pending = false;
    Index survivor[TZDM_NODES];
    Timeline timeline{};
    Adapter adapter{};
    Index latest = 0;
    bool muted = false, releasing = false;
    Index releaseAt = 0;
    double volts[TZDM_FRAMES];
    float monitor[TZDM_FRAMES];

    explicit tzdm_engine(double hz) : rate(hz) {}

    const Plan& target() const { return banks[active ^ pending].plan; }

    void swap() {
        auto& next = banks[active ^ 1];
        for (Index i = 0; i < next.plan.count; ++i) {
            if (survivor[i] == absent) next.state[i] = State(rate, next.plan.nodes[i].model);
            else {
                next.state[i] = banks[active].state[survivor[i]];
                if (next.topology.restart) next.clear(i, next.topology.restart, rate);
            }
        }
        audition = {};
        if (probes.count) {
            probes.count = 0;
            probes.clear();
        }
        active ^= 1;
        pending = false;
    }
};

#ifdef __wasm__
namespace {
#ifdef TZDM_WIDE
static_assert(sizeof(tzdm_engine) <= 112 * 1024, "Wide engine exceeds the handle budget");
#endif
struct Slot {
    alignas(tzdm_engine) unsigned char bytes[sizeof(tzdm_engine)];
    bool used;
};
Slot slots[4];
}
#endif

tzdm_engine* tzdm_create(double rate) {
    if (!(rate >= 8000 && rate <= 384000)) return nullptr;
#ifdef __wasm__
    for (auto& slot : slots) {
        if (slot.used) continue;
        slot.used = true;
        return new (slot.bytes) tzdm_engine(rate);
    }
    return nullptr;
#else
    return new (std::nothrow) tzdm_engine(rate);
#endif
}

void tzdm_destroy(tzdm_engine* e) {
#ifdef __wasm__
    for (auto& slot : slots) {
        if (slot.used && static_cast<void*>(slot.bytes) == e) {
            e->~tzdm_engine();
            slot.used = false;
            return;
        }
    }
#else
    delete e;
#endif
}

#ifndef TZDM_WIDE
uint32_t tzdm_plan_bytes() { return sizeof(tzdm_plan); }
tzdm_plan* tzdm_plan_buffer(tzdm_engine* e) { return &e->scratch; }
#endif
uint32_t tzdm_generation(const tzdm_engine* e) { return e->banks[e->active].plan.generation; }
const double* tzdm_volts(const tzdm_engine* e) { return e->volts; }
const float* tzdm_monitor(const tzdm_engine* e) { return e->monitor; }

#ifndef TZDM_WIDE
int tzdm_connect(tzdm_plan* plan, Index source, Index port, Index destination, Index input) {
    if (!plan || plan->count > TZDM_NODES || source >= plan->count || destination >= plan->count ||
        !supported(plan->abi) || port >= outputs(plan->abi, plan->nodes[source].model) ||
        !outputs(plan->abi, plan->nodes[destination].model) ||
        !inputSlot(plan->nodes[destination].model, input)) return TZDM_INVALID;
    auto& jack = plan->nodes[destination].input[input];
    const Index address = 1 + stride(plan->abi) * source + port;
    if (jack || !output(*plan, address)) return TZDM_INVALID;
    jack = address;
    return TZDM_OK;
}

int tzdm_validate(const tzdm_plan* plan) {
    if (!plan || !plan->generation) return TZDM_INVALID;
    return validate(*plan);
}

int tzdm_validate_physical(const tzdm_plan* plan, Index bytes) {
    if (bytes != sizeof(tzdm_plan) || !plan || plan->abi != TZDM_ABI2) return TZDM_INVALID;
    if (const int error = tzdm_validate(plan)) return error;
    // The ordinary validator established sparse input and address membership.
    // Each destination has one field. Count only actual plugs, never normals.
    bool used[TZDM_CC1 + 1]{};
    for (Index i = 0; i < plan->count; ++i) {
        if (plan->nodes[i].model > TZDM_MIX4) return TZDM_INVALID;
        for (const Index address : plan->nodes[i].input) {
            if (!address) continue;
            if (used[address]) return TZDM_INVALID;
            used[address] = true;
        }
    }
    return TZDM_OK;
}

int tzdm_connect_physical(tzdm_plan* plan, Index bytes, Index address, Index destination, Index input) {
    if (!address || !plan || bytes != sizeof(tzdm_plan) || destination >= plan->count ||
        destination >= TZDM_NODES || input >= 3 || plan->nodes[destination].input[input])
        return TZDM_INVALID;
    // Check the complete candidate, including this plug, before publishing it.
    tzdm_plan next = *plan;
    next.nodes[destination].input[input] = address;
    if (const int error = tzdm_validate_physical(&next, bytes)) return error;
    plan->nodes[destination].input[input] = address;
    return TZDM_OK;
}

#endif

enum class Stage { replace, reset, remap };

static int stage(tzdm_engine* e, const Plan* plan, Stage mode, bool physical = false) {
    if (!e || !plan || !plan->generation) return TZDM_INVALID;
    if (plan->generation <= e->latest) return TZDM_STALE;
    if (e->pending || e->audition.pending) return TZDM_BUSY;
#ifdef TZDM_WIDE
    (void)physical; // Already checked and lowered by submit().
#else
    const int error = physical ? tzdm_validate_physical(plan, sizeof(*plan)) : tzdm_validate(plan);
    if (error) return error;
#endif
    const auto& old = e->target();
    Index remap[TZDM_NODES];
    for (auto& target : remap) target = absent;
    for (Index i = 0; i < plan->count; ++i) {
        e->survivor[i] = absent;
        if (mode == Stage::reset) continue;
        for (Index j = 0; j < old.count; ++j) {
            if (plan->nodes[i].model == old.nodes[j].model && sameId(plan->nodes[i], old.nodes[j])) {
                e->survivor[i] = j;
                remap[j] = i;
                break;
            }
        }
    }
    auto& next = e->banks[e->active ^ 1];
    next.plan = *plan;
#ifdef TZDM_WIDE
    // Gather writes only occupied slots. Never inherit an unplugged value.
    for (auto& inputs : next.in) for (auto& input : inputs) input = {};
#endif
    const bool compatible = next.topology.prepare(next.plan, old, e->banks[e->active].topology, e->survivor);
    const bool keepAdapter = mode != Stage::reset && compatible;
    e->timeline.retain(keepAdapter, mode == Stage::remap ? remap : nullptr);
    if (!keepAdapter) e->adapter = {};
    e->latest = plan->generation;
    e->pending = true;
    return TZDM_OK;
}

#ifdef TZDM_WIDE
#include "wide-stage.hpp"
#else
int tzdm_stage(tzdm_engine* e, const tzdm_plan* plan) { return stage(e, plan, Stage::replace); }
int tzdm_stage_reset(tzdm_engine* e, const tzdm_plan* plan) { return stage(e, plan, Stage::reset); }
int tzdm_stage_remap(tzdm_engine* e, const tzdm_plan* plan) { return stage(e, plan, Stage::remap); }

int tzdm_stage_physical_remap(tzdm_engine* e, const tzdm_plan* plan, Index bytes) {
    return bytes == sizeof(tzdm_plan) ? stage(e, plan, Stage::remap, true) : TZDM_INVALID;
}
int tzdm_stage_physical_reset(tzdm_engine* e, const tzdm_plan* plan, Index bytes) {
    return bytes == sizeof(tzdm_plan) ? stage(e, plan, Stage::reset, true) : TZDM_INVALID;
}

#endif

static int schedule(tzdm_engine* e, Index generation, Event event) {
    if (!e || !generation) return TZDM_INVALID;
    const auto& plan = e->target();
    if (generation != plan.generation) return TZDM_STALE;
    if (event.kind == Kind::control) {
        if (event.node >= plan.count ||
            !accepts(plan.nodes[event.node].model, event.slot, event.value)) return TZDM_INVALID;
    } else if (plan.abi != playbackAbi) return TZDM_INVALID;
    if (!event.off() && (e->muted || (e->releasing && event.offset >= e->releaseAt))) return TZDM_MUTED;
    if (e->timeline.add(event)) return TZDM_OK;
    if (event.off()) tzdm_panic(e); // even the dedicated release reserve filled
    return TZDM_CAPACITY;
}

int tzdm_set(tzdm_engine* e, Index generation, Index offset, Index node, Index slot, double value) {
    return schedule(e, generation, {offset, Kind::control, node, slot, value});
}

static int live(const tzdm_engine* e, Index generation) {
    if (!e || !generation) return TZDM_INVALID;
    if (e->pending) return TZDM_BUSY;
    if (generation != e->target().generation) return TZDM_STALE;
    return e->target().abi == playbackAbi ? TZDM_OK : TZDM_INVALID;
}

int tzdm_preview(tzdm_engine* e, Index generation, Index node, Index slot, double value) {
    if (const int error = live(e, generation)) return error;
    auto& a = e->audition;
    if (a.pending || (a.active && (node != a.node || slot != a.slot))) return TZDM_BUSY;
    if (const int error = tzdm_set(e, generation, 0, node, slot, value)) return error;
    if (!a.active) a = {true, false, false, node, slot, e->target().nodes[node].param[slot]};
    a.pending = true;
    return TZDM_OK;
}

int tzdm_cancel_preview(tzdm_engine* e, Index generation) {
    if (const int error = live(e, generation)) return error;
    auto& a = e->audition;
    if (!a.active) return TZDM_INVALID;
    if (a.pending) return TZDM_BUSY;
    if (const int error = tzdm_set(e, generation, 0, a.node, a.slot, a.original)) return error;
    a.pending = a.cancelling = true;
    return TZDM_OK;
}

Index* tzdm_probe_buffer(tzdm_engine* e) { return e->probes.scratch; }
const tzdm_reading* tzdm_probe_results(const tzdm_engine* e) { return e->probes.data; }
int tzdm_select_probes(tzdm_engine* e, Index generation, const Index* addresses, Index count) {
    if (const int error = live(e, generation)) return error;
    return e->probes.select(e->target(), addresses, count);
}

static bool integer(double value, Index max = UINT32_MAX) {
    return value >= 0 && value <= max && Index(value) == value;
}

int tzdm_note_on(tzdm_engine* e, double generation, double offset,
                 double owner, double note, double velocity) {
    if (!integer(generation) || !integer(offset) || !integer(owner, TZDM_OWNERS - 1) ||
        !integer(note, 127) || !integer(velocity, 127)) return TZDM_INVALID;
    return schedule(e, Index(generation), {Index(offset), Kind::key, Index(owner), Index(note), velocity});
}

int tzdm_note_off(tzdm_engine* e, double generation, double offset, double owner, double note) {
    return tzdm_note_on(e, generation, offset, owner, note, 0);
}

int tzdm_cc1(tzdm_engine* e, double generation, double offset, double value) {
    if (!integer(generation) || !integer(offset) || !integer(value, 127)) return TZDM_INVALID;
    return schedule(e, Index(generation), {Index(offset), Kind::cc1, 0, 0, value});
}

int tzdm_release(tzdm_engine* e, Index generation, Index offset) {
    if (!e || !generation) return TZDM_INVALID;
    if (generation != e->target().generation) return TZDM_STALE;
    // A scheduled release also blocks resume when the monitor is already muted.
    if (!e->releasing || offset < e->releaseAt) {
        e->releaseAt = offset;
        e->releasing = true;
    }
    return TZDM_OK;
}

void tzdm_panic(tzdm_engine* e) {
    if (!e) return;
    e->muted = true;
    e->releasing = false;
    e->timeline.count = 0;
    e->adapter = {};
    auto& active = e->banks[e->active];
    e->audition.restore(active.plan);
    if (active.plan.abi == playbackAbi || e->target().abi == playbackAbi) {
        e->pending = false; // a cancelled generation cannot be staged again
        for (Index i = 0; i < active.plan.count; ++i)
            active.clear(i, active.topology.driven, e->rate);
    }
}

int tzdm_resume(tzdm_engine* e, Index generation) {
    if (!e || !generation) return TZDM_INVALID;
    if (generation != e->target().generation) return TZDM_STALE;
    if (e->releasing || e->pending) return TZDM_BUSY;
    e->muted = false;
    return TZDM_OK;
}

int tzdm_render(tzdm_engine* e, Index frames) {
    if (!e) return TZDM_INVALID;
    if (frames > TZDM_FRAMES) return TZDM_CAPACITY;
    if (!frames) return TZDM_OK;
    if (e->pending) e->swap();
    auto& bank = e->banks[e->active];
    Index consumed = 0;
    for (Index i = 0; i < frames; ++i) {
        if (e->releasing && i == e->releaseAt) {
            e->audition.restore(bank.plan);
            e->muted = true;
            e->releasing = false;
        }
        while (consumed < e->timeline.count && e->timeline.queue[consumed].offset == i) {
            const Event& event = e->timeline.queue[consumed++];
            if (e->muted && !event.off()) continue;
            if (event.kind == Kind::control) bank.plan.nodes[event.node].param[event.slot] = event.value;
            else e->adapter.apply(event);
        }
        const double v = bank.sample(e->adapter);
        if (e->probes.count) e->probes.sample(bank, e->adapter, e->frame, i);
        e->volts[i] = v;
        e->monitor[i] = e->muted ? 0 : float(tzdm::dsp::detail::Range{-0.25, 0.25, 0}.clamp(v * 0.04));
    }
    e->frame += frames;
    if (e->audition.cancelling) e->audition = {};
    else e->audition.pending = false;
    if (e->releasing) e->releaseAt -= frames;
    e->timeline.advance(consumed, frames, e->muted);
    return TZDM_OK;
}
