#include "engine.h"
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

bool sameId(const tzdm_node& a, const tzdm_node& b) {
    for (Index i = 0; i < TZDM_ID; ++i)
        if (a.id[i] != b.id[i]) return false;
    return true;
}

Index inputs(Index model) {
#ifdef TZDM_TEST
    if (model == through || model == gate) return 1;
#endif
    return model == TZDM_FOLD ? 3 : 0;
}

Index outputs(Index model) {
#ifdef TZDM_TEST
    if (model == stimulus || model == through || model == gate) return 1;
#endif
    if (model == TZDM_OSC) return 4;
    return model == TZDM_AR || model == TZDM_FOLD ? 1 : 0;
}

bool output(const tzdm_plan& plan, Index address) {
    if (!address) return true;
    const Index node = (address - 1) / 4;
    return node < plan.count && (address - 1) % 4 < outputs(plan.nodes[node].model);
}

bool parameter(Index model, Index slot, double value) {
    constexpr detail::Range osc[] = {Osc::hz}, ar[] = {Ar::rise, Ar::fall};
    constexpr detail::Range fold[] = {Fold::fold, Fold::depth, Fold::bias, Fold::level};
    const detail::Range* range = nullptr;
    if (model == TZDM_OSC && slot == 0) range = osc;
    if (model == TZDM_AR && slot < 2) range = ar + slot;
    if (model == TZDM_FOLD && slot < 4) range = fold + slot;
#ifdef TZDM_TEST
    if (model == stimulus && slot == 0) return value >= -12 && value <= 12;
#endif
    return range && value >= range->min && value <= range->max;
}

int validate(const tzdm_plan& plan) {
    if (plan.count > TZDM_NODES) return TZDM_CAPACITY;
    if (plan.abi != TZDM_ABI || !output(plan, plan.monitor)) return TZDM_INVALID;
    Index cables = 0;
    for (Index i = 0; i < plan.count; ++i) {
        const auto& n = plan.nodes[i];
        if (!identifier(n.id)) return TZDM_INVALID;
        for (Index j = 0; j < i; ++j)
            if (sameId(n, plan.nodes[j])) return TZDM_INVALID;
        Index params;
        switch (n.model) {
        case TZDM_OSC: params = 1; break;
        case TZDM_AR: params = 2; break;
        case TZDM_FOLD: params = 4; break;
#ifdef TZDM_TEST
        case stimulus: params = 1; break;
        case through: case gate: params = 0; break;
#endif
        default: return TZDM_INVALID;
        }
        for (Index p = 0; p < 4; ++p)
            if (p < params ? !parameter(n.model, p, n.param[p]) : n.param[p] != 0)
                return TZDM_INVALID;
        for (Index p = 0; p < 3; ++p) {
            if (!n.input[p]) continue;
            if (p >= inputs(n.model) || !output(plan, n.input[p])) return TZDM_INVALID;
            if (++cables > TZDM_CABLES) return TZDM_CAPACITY;
        }
    }
    return TZDM_OK;
}

struct State {
    Osc osc;
    Ar ar;
    Fold fold;
    double previous[4]{};
#ifdef TZDM_TEST
    GateSink sink;
#endif

    explicit State(double rate = 48000) : osc(rate), ar(rate), fold(rate) {}

    void process(const tzdm_node& node, const Input* in, double* out) {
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
#ifdef TZDM_TEST
        case stimulus: out[0] = p[0]; break;
        case through: out[0] = in[0].read(); break;
        case gate: out[0] = sink.edge(in[0].read()); break;
#endif
        }
    }
};

struct Bank {
    tzdm_plan plan{};
    State state[TZDM_NODES];
    Input in[TZDM_NODES][3];

    double sample() {
        // Gather every cable before publishing any new output. This also
        // defines a one-sample delay on every edge in a feedback cycle.
        for (Index i = 0; i < plan.count; ++i) {
            for (Index p = 0; p < inputs(plan.nodes[i].model); ++p) {
                const Index a = plan.nodes[i].input[p];
                in[i][p] = {a != 0, a ? read(a) : 0};
            }
        }
        for (Index i = 0; i < plan.count; ++i)
            state[i].process(plan.nodes[i], in[i], state[i].previous);
        return plan.monitor ? read(plan.monitor) : 0;
    }

    double read(Index address) const {
        return state[(address - 1) / 4].previous[(address - 1) % 4];
    }
};

struct Event {
    Index offset, node, parameter;
    double value;
};
} // namespace

struct tzdm_engine {
    double rate;
    tzdm_plan scratch{};
    Bank banks[2];
    Index active = 0;
    bool pending = false;
    Index survivor[TZDM_NODES];
    Event queue[TZDM_EVENTS];
    Index count = 0;
    bool muted = false, releasing = false;
    Index releaseAt = 0;
    double volts[TZDM_FRAMES];
    float monitor[TZDM_FRAMES];

    explicit tzdm_engine(double hz) : rate(hz) {}

    const tzdm_plan& target() const { return banks[active ^ pending].plan; }

    void swap() {
        auto& next = banks[active ^ 1];
        for (Index i = 0; i < next.plan.count; ++i)
            next.state[i] = survivor[i] == absent ? State(rate) : banks[active].state[survivor[i]];
        active ^= 1;
        pending = false;
    }
};

#ifdef __wasm__
namespace {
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

uint32_t tzdm_plan_bytes() { return sizeof(tzdm_plan); }
tzdm_plan* tzdm_plan_buffer(tzdm_engine* e) { return &e->scratch; }
uint32_t tzdm_generation(const tzdm_engine* e) { return e->banks[e->active].plan.generation; }
const double* tzdm_volts(const tzdm_engine* e) { return e->volts; }
const float* tzdm_monitor(const tzdm_engine* e) { return e->monitor; }

int tzdm_connect(tzdm_plan* plan, Index source, Index port, Index destination, Index input) {
    if (!plan || plan->count > TZDM_NODES || source >= plan->count || destination >= plan->count ||
        port >= 4 || input >= inputs(plan->nodes[destination].model)) return TZDM_INVALID;
    auto& jack = plan->nodes[destination].input[input];
    const Index address = 1 + 4 * source + port;
    if (jack || !output(*plan, address)) return TZDM_INVALID;
    jack = address;
    return TZDM_OK;
}

int tzdm_validate(const tzdm_plan* plan) {
    if (!plan || !plan->generation) return TZDM_INVALID;
    return validate(*plan);
}

int tzdm_stage(tzdm_engine* e, const tzdm_plan* plan) {
    if (!e || !plan || !plan->generation) return TZDM_INVALID;
    if (plan->generation <= e->target().generation) return TZDM_STALE;
    if (e->pending) return TZDM_BUSY;
    if (const int error = tzdm_validate(plan)) return error;
    const auto& old = e->target();
    for (Index i = 0; i < plan->count; ++i) {
        e->survivor[i] = absent;
        for (Index j = 0; j < old.count; ++j) {
            if (plan->nodes[i].model == old.nodes[j].model && sameId(plan->nodes[i], old.nodes[j])) {
                e->survivor[i] = j;
                break;
            }
        }
    }
    e->banks[e->active ^ 1].plan = *plan;
    e->count = 0; // edits replace all controls, including queued commands for old slots
    e->pending = true;
    return TZDM_OK;
}

int tzdm_set(tzdm_engine* e, Index generation, Index offset, Index node, Index slot, double value) {
    if (!e) return TZDM_INVALID;
    const auto& plan = e->target();
    if (generation != plan.generation) return TZDM_STALE;
    if (node >= plan.count || !parameter(plan.nodes[node].model, slot, value)) return TZDM_INVALID;
    if (e->muted || (e->releasing && offset >= e->releaseAt)) return TZDM_MUTED;
    if (e->count == TZDM_EVENTS) return TZDM_CAPACITY;
    Index i = e->count++;
    while (i && e->queue[i - 1].offset > offset) {
        e->queue[i] = e->queue[i - 1];
        --i;
    }
    e->queue[i] = {offset, node, slot, value};
    return TZDM_OK;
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
    e->count = 0;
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
        if (e->releasing && i == e->releaseAt) tzdm_panic(e);
        while (consumed < e->count && e->queue[consumed].offset == i) {
            const Event& event = e->queue[consumed++];
            bank.plan.nodes[event.node].param[event.parameter] = event.value;
        }
        const double v = bank.sample();
        e->volts[i] = v;
        e->monitor[i] = e->muted ? 0 : float(tzdm::dsp::detail::Range{-0.25, 0.25, 0}.clamp(v * 0.04));
    }
    if (e->releasing) e->releaseAt -= frames;
    Index keep = 0;
    for (Index i = consumed; i < e->count; ++i) {
        auto event = e->queue[i];
        event.offset -= frames;
        e->queue[keep++] = event;
    }
    e->count = keep;
    return TZDM_OK;
}
