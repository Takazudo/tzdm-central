#include "host.hpp"
#include <algorithm>
#include <cmath>
#include <cstring>

namespace tzdm::native {

Host::Host(double rate, Mode m) : mode(m), engine(tzdm_create(rate), tzdm_destroy) {
    if (!engine) throw Error{"RANGE", "/sampleRate"};
}

void Host::Automation::insert(Event e) noexcept {
    // Earliest at the back. Ties are consumed in submission order.
    unsigned i = count++;
    while (i && events[i - 1].frame <= e.frame) {
        events[i] = events[i - 1];
        --i;
    }
    events[i] = e;
}

void Host::Automation::prepare(const Document& doc, const Document& previous,
                              const Automation& old, Change change, tzdm_plan& image) noexcept {
    clear();
    frame = 0;
    bool carry[macroCount]{};
    for (unsigned i = 0; i < macroCount; ++i) {
        const auto& t = doc.macros[i];
        if (t.state != Target::mapped) continue;
        auto& node = image.nodes[t.node];
        auto& value = node.param[t.parameter];
        applied[i] = value;
        const auto& last = previous.macros[i];
        if (change == Change::reset || last.state != Target::mapped || last.parameter != t.parameter) continue;
        const auto& before = previous.plan.nodes[last.node];
        if (node.model != before.model || std::memcmp(node.id, before.id, TZDM_ID)) continue;
        // Identical bytes can mean either a deliberate revert to the base
        // value or a reorder of the base document. Only the latter may
        // ignore a difference from the last applied value.
        const bool unchangedBase = change == Change::structure && value == before.param[t.parameter];
        if (!unchangedBase && value != old.applied[i]) continue;
        carry[i] = true;
        value = applied[i] = old.applied[i];
        ramps[i] = old.ramps[i];
    }
    if (change != Change::reset) {
        frame = old.frame;
        for (unsigned i = 0; i < old.count; ++i)
            if (carry[old.events[i].slot]) events[count++] = old.events[i];
    }
}

int Host::stage(std::string_view bytes, Change change) {
    if (pending) return TZDM_BUSY;
    if (latest == UINT32_MAX) return TZDM_CAPACITY;
    auto candidate = decode(bytes, latest + 1);
    const bool remap = change != Change::reset;
    if (candidate.legacy() != (mode == Mode::legacyPlayback) || (candidate.legacy() && remap))
        return wrongMode;

    auto& next = docs[active ^ 1];
    next = std::move(candidate);
    auto image = next.plan;
    automation[active ^ 1].prepare(next, docs[active], automation[active], change, image);
    auto* e = engine.get();
    int status = next.legacy() ? tzdm_stage_reset(e, &image)
        : remap ? tzdm_stage_physical_remap(e, &image, sizeof image)
                : tzdm_stage_physical_reset(e, &image, sizeof image);
    if (status == TZDM_OK) {
        ++latest;
        pending = true;
    }
    return status;
}

std::string Host::save() const {
    if (!generation()) throw Error{"STALE", {}};
    return snapshot(docs[active], automation[active].applied);
}

std::unique_ptr<Host> Host::rebuild(double rate) const {
    auto next = std::make_unique<Host>(rate, mode);
    if (next->stage(save()) != TZDM_OK ||
        tzdm_release(next->engine.get(), next->target(), 0) != TZDM_OK)
        throw Error{"STALE", {}};
    next->silent = true;
    return next;
}

int Host::key(uint32_t offset, unsigned owner, unsigned note, unsigned velocity) noexcept {
    auto* e = engine.get();
    if (velocity) return tzdm_note_on(e, target(), offset, owner, note, velocity);
    int status = tzdm_note_off(e, target(), offset, owner, note);
    // The C engine already latched panic if even the release reserve filled.
    if (status == TZDM_CAPACITY) panic();
    return status;
}

int Host::cc1(uint32_t offset, unsigned value) noexcept {
    return tzdm_cc1(engine.get(), target(), offset, value);
}

int Host::automate(uint32_t gen, uint64_t address, uint32_t offset, double normalized,
                   uint32_t duration) noexcept {
    if (!gen || address < 1 || address > macroCount || !(normalized >= 0 && normalized <= 1))
        return TZDM_INVALID;
    if (gen != target()) return TZDM_STALE;
    unsigned slot = unsigned(address - 1);
    const auto& t = docs[active ^ pending].macros[slot];
    if (t.state == Target::orphan) return orphan;
    if (t.state != Target::mapped) return unassigned;
    if (silent) return TZDM_MUTED;
    auto& state = automation[active ^ pending];
    if (state.count == TZDM_EVENTS) return TZDM_CAPACITY;
    const double goal = normalized == 1 ? t.max : t.min + normalized * (t.max - t.min);
    state.insert({state.frame + offset, slot, goal, duration});
    return TZDM_OK;
}

void Host::panic() noexcept {
    tzdm_panic(engine.get());
    silent = true;
    for (auto& state : automation) state.clear();
    // ABI 1 -> ABI 1 retains a staged edit. Every swap involving ABI 2
    // is cancelled and its generation stays spent.
    if (pending && (docs[active].plan.abi == TZDM_ABI2 || docs[active ^ 1].plan.abi == TZDM_ABI2))
        pending = false;
}

int Host::resume() noexcept {
    int status = tzdm_resume(engine.get(), target());
    if (status == TZDM_OK) silent = false;
    return status;
}

int Host::chunk(uint32_t& frames) noexcept {
    auto* e = engine.get();
    const auto next = active ^ pending;
    const auto& doc = docs[next];
    auto& state = automation[next];
    const auto gen = doc.plan.generation;
    auto values = state.applied;
    bool update[macroCount]{};
    while (state.count && state.events[state.count - 1].frame == state.frame) {
        const auto& event = state.events[--state.count];
        auto i = event.slot;
        state.ramps[i] = {values[i], event.goal, event.duration, 0};
        if (!event.duration) {
            values[i] = event.goal;
            update[i] = true;
        }
    }
    if (state.count) {
        auto until = state.events[state.count - 1].frame - state.frame;
        if (until < frames) frames = uint32_t(until);
    }
    for (unsigned i = 0; i < macroCount; ++i) {
        auto& r = state.ramps[i];
        const auto& t = doc.macros[i];
        if (r.elapsed < r.duration) {
            frames = 1;
            ++r.elapsed;
            values[i] = r.elapsed == r.duration ? r.goal :
                std::clamp(r.start + (r.goal - r.start) * (double(r.elapsed) / r.duration), t.min, t.max);
            update[i] = true;
        }
        if (update[i]) {
            int status = tzdm_set(e, gen, 0, t.node, t.parameter, values[i]);
            if (status != TZDM_OK) return status;
        }
    }
    int status = tzdm_render(e, frames);
    if (status != TZDM_OK) return status;
    if (tzdm_generation(e) != gen) return TZDM_STALE;
    state.applied = values;
    state.frame += frames;
    active = next;
    pending = false;
    return TZDM_OK;
}

int Host::render(uint32_t frames, float* left, float* right, double* raw) noexcept {
    if (!frames) return TZDM_OK;
    if (!left || !right || left == right) return TZDM_INVALID;
    for (uint32_t i = 0; i < frames;) {
        uint32_t n = std::min<uint32_t>(TZDM_FRAMES, frames - i);
        int status = target() ? chunk(n) : TZDM_INVALID;
        if (status != TZDM_OK) {
            panic();
            std::fill_n(left + i, frames - i, 0);
            std::fill_n(right + i, frames - i, 0);
            if (raw) std::fill_n(raw + i, frames - i, 0);
            return status;
        }
        const auto* monitor = tzdm_monitor(engine.get());
        std::copy_n(monitor, n, left + i);
        std::copy_n(monitor, n, right + i);
        if (raw) std::copy_n(tzdm_volts(engine.get()), n, raw + i);
        i += n;
    }
    return TZDM_OK;
}

} // namespace tzdm::native
