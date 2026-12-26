#include "engine.h"
#include "../dsp/processors.hpp"
#ifndef __wasm__
#include <cstdio>
#endif

namespace {
using Index = uint32_t;
#include "sinks.hpp"
#define CHECK(condition) do { if (!(condition)) return __LINE__; } while (false)
constexpr double nanValue = __builtin_nan("");

struct Handle {
    tzdm_engine* e;
    explicit Handle(double rate = 48000) : e(tzdm_create(rate)) {}
    ~Handle() { tzdm_destroy(e); }
    operator tzdm_engine*() const { return e; }
    double operator[](Index i) const { return tzdm_volts(e)[i]; }
};

int delay() {
    Handle e;
    tzdm_plan plan{1, 1, 4, 5, {
        {"a", stimulus, {}, {}}, {"b", through, {}, {}},
        {"c", through, {}, {}}, {"d", through, {}, {}}
    }};
    CHECK(tzdm_connect(&plan, 0, 0, 1, 0) == TZDM_OK);
    CHECK(tzdm_connect(&plan, 0, 0, 2, 0) == TZDM_OK);
    CHECK(tzdm_connect(&plan, 2, 0, 3, 0) == TZDM_OK);
    CHECK(tzdm_connect(&plan, 3, 0, 1, 0) == TZDM_INVALID); // no second driver
    CHECK(tzdm_connect(&plan, 2, 1, 1, 0) == TZDM_INVALID);
    CHECK(tzdm_connect(&plan, 1, 0, 0, 0) == TZDM_INVALID);
    for (Index i = 1; i <= 3; ++i) {
        plan.monitor = i * 4 + 1;
        plan.generation = i;
        CHECK(tzdm_stage(e, &plan) == TZDM_OK);
        CHECK(tzdm_set(e, i, 2, 0, 0, 0) == TZDM_OK);
        CHECK(tzdm_set(e, i, 1, 0, 0, 8) == TZDM_OK);
        CHECK(tzdm_render(e, 2) == TZDM_OK && e[0] == 0 && e[1] == 0);
        CHECK(tzdm_render(e, 3) == TZDM_OK);
        CHECK(e[0] == (i == 3 ? 0 : 8) && e[1] == (i == 3 ? 8 : 0) && !e[2]);
        CHECK(tzdm_monitor(e)[i == 3 ? 1 : 0] == 0.25f);
    }
    // Feed the delayed impulse back on itself. Replace the cable at the boundary.
    plan.generation++;
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    CHECK(tzdm_set(e, 4, 0, 0, 0, -9) == TZDM_OK);
    CHECK(tzdm_render(e, 3) == TZDM_OK && e[2] == -9);
    plan.generation++;
    plan.nodes[3].input[0] = plan.monitor;
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    CHECK(tzdm_render(e, 2048) == TZDM_OK);
    for (Index i = 0; i < 2048; ++i) CHECK(e[i] == -9 && tzdm_monitor(e)[i] == -0.25f);
    // Delete the source and cable, then reuse the slot with a fresh ID.
    plan.generation++;
    plan.nodes[3].input[0] = 0;
    plan.nodes[0] = {"new", stimulus, {}, {1}};
    plan.nodes[1].input[0] = plan.nodes[2].input[0] = 0;
    CHECK(tzdm_stage(e, &plan) == TZDM_OK && tzdm_render(e, 1) == TZDM_OK && !e[0]);
    return 0;
}

int gates() {
    Handle e;
    tzdm_plan plan{1, 1, 2, 5, {{"a", stimulus, {}, {}}, {"b", gate, {1}, {}}}};
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    const double volts[] = {-4, 1.99, 2, 2, 1.9, 1.21, 5, 1.2, 2.5, -1, 4};
    for (Index n = 0; n < 11; ++n) CHECK(tzdm_set(e, 1, n, 0, 0, volts[n]) == TZDM_OK);
    for (Index n = 0; n < 13; ++n) {
        CHECK(tzdm_render(e, 1) == TZDM_OK);
        CHECK(e[0] == ((n == 3 || n == 9 || n == 11) ? 5 : 0));
    }
    // One rising edge per period at 100 Hz, including bipolar lows.
    plan.generation++;
    plan.nodes[0] = {"pulse", TZDM_OSC, {}, {100}};
    plan.nodes[1] = {"clock", gate, {4}, {}};
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    Index count = 0;
    for (Index block = 0; block < 12; ++block) {
        CHECK(tzdm_render(e, 480) == TZDM_OK);
        for (Index i = 0; i < 480; ++i) {
            if (e[i] == 5) ++count;
            CHECK(e[i] == (i == 2 ? 5 : 0));
        }
    }
    CHECK(count == 12);
    return 0;
}

int edits() {
    Handle live, reference, other(24000);
    tzdm_plan plan{1, 1, 3, 9, {
        {"a", TZDM_OSC, {}, {220}}, {"b", TZDM_AR, {}, {0.01, 0.02}},
        {"c", TZDM_FOLD, {2, 5, 5}, {0.45, 0.625, 0, 1}}
    }};
    CHECK(tzdm_stage(live, &plan) == TZDM_OK && tzdm_generation(live) == 0);
    CHECK(tzdm_stage(reference, &plan) == TZDM_OK);
    plan.monitor = 5;
    CHECK(tzdm_stage(other, &plan) == TZDM_OK);
    CHECK(tzdm_render(live, 0) == TZDM_OK && !tzdm_generation(live));
    CHECK(tzdm_render(live, 2049) == TZDM_CAPACITY && !tzdm_generation(live));
    for (Index k = 0; k < 20; ++k) {
        CHECK(tzdm_render(live, 257) == TZDM_OK);
        const double expected[] = {0, 8, 4};
        CHECK(tzdm_render(other, 240) == TZDM_OK);
        CHECK(tzdm::dsp::detail::magnitude(other[0] - expected[k % 3]) < 1e-9);
        CHECK(tzdm_render(reference, 257) == TZDM_OK);
        for (Index i = 0; i < 257; ++i) CHECK(live[i] == reference[i]);
        if (k == 0) {
            // Move all modules and duplicate the OSC under a fresh ID.
            plan = {1, 2, 4, 1, {
                {"c", TZDM_FOLD, {10, 13, 13}, {0.45, 0.625, 0, 1}},
                {"copy", TZDM_OSC, {}, {220}}, {"a", TZDM_OSC, {}, {220}},
                {"b", TZDM_AR, {}, {0.01, 0.02}}
            }};
            CHECK(tzdm_stage(live, &plan) == TZDM_OK && tzdm_generation(live) == 1);
            CHECK(tzdm_set(live, 1, 0, 0, 0, 110) == TZDM_STALE);
            plan.generation++;
            CHECK(tzdm_stage(live, &plan) == TZDM_BUSY);
        }
        if (k == 6) {
            // Delete copy. All state, including FOLD history and delayed values, survives.
            plan = {1, 3, 3, 9, {
                {"a", TZDM_OSC, {}, {220}}, {"b", TZDM_AR, {}, {0.01, 0.02}},
                {"c", TZDM_FOLD, {2, 5, 5}, {0.45, 0.625, 0, 1}}
            }};
            CHECK(tzdm_stage(live, &plan) == TZDM_OK);
        }
    }
    CHECK(tzdm_generation(live) == 3);
    plan.monitor = 2;
    plan.generation++;
    plan.nodes[0].id[0] = 'd';
    CHECK(tzdm_stage(live, &plan) == TZDM_OK && tzdm_render(live, 32) == TZDM_OK && live[0] == -5);
    plan.generation++;
    plan.nodes[0] = {"d", TZDM_AR, {}, {0.1, 0.1}};
    plan.nodes[2].input[0] = 0;
    plan.monitor = 1;
    CHECK(tzdm_stage(live, &plan) == TZDM_OK && tzdm_render(live, 2) == TZDM_OK);
    CHECK(live[0] == 0 && live[1] > 0);
    plan.generation++;
    plan.nodes[0] = {"d", TZDM_OSC, {}, {220}};
    plan.monitor = 2;
    CHECK(tzdm_stage(live, &plan) == TZDM_OK && tzdm_render(live, 1) == TZDM_OK && live[0] == -5);
    return 0;
}

int limits() {
    CHECK(!tzdm_create(nanValue) && !tzdm_create(7999) && !tzdm_create(384001));
    Handle e;
    tzdm_plan plan{1, 1, 1, 1, {{"source", stimulus, {}, {1}}}};
    CHECK(tzdm_stage(e, &plan) == TZDM_OK && tzdm_render(e, 1) == TZDM_OK);
    CHECK(tzdm_set(e, 1, 0, 0, 0, 3) == TZDM_OK);
    CHECK(tzdm_stage(e, &plan) == TZDM_STALE);
    plan.generation++;
    plan.count = 33;
    CHECK(tzdm_stage(e, &plan) == TZDM_CAPACITY);
    plan.count = 32;
    for (Index i = 1; i < 32; ++i) {
        plan.nodes[i] = {"fx", TZDM_FOLD, {1, 1, 0}, {1, -1, -1, 1}};
        plan.nodes[i].id[2] = char('a' + i / 10);
        plan.nodes[i].id[3] = char('0' + i % 10);
    }
    for (Index i = 1; i <= 3; ++i) plan.nodes[i].input[2] = 1; // 65
    CHECK(tzdm_stage(e, &plan) == TZDM_CAPACITY);
    plan.nodes[3].input[2] = 0;
    plan.monitor = 129;
    CHECK(tzdm_stage(e, &plan) == TZDM_INVALID);
    plan.monitor = 6;
    CHECK(tzdm_stage(e, &plan) == TZDM_INVALID);
    plan.monitor = 125;
    plan.nodes[1].input[0] = 2;
    CHECK(tzdm_stage(e, &plan) == TZDM_INVALID);
    plan.nodes[1].input[0] = 1;
    const auto original = plan.nodes[1];
    for (int i = 0; i < 7; ++i) {
        switch (i) {
        case 0: plan.nodes[1] = plan.nodes[2]; break;
        case 1: plan.nodes[1].param[3] = nanValue; break;
        case 2: plan.nodes[1].param[0] = 1.001; break;
        case 3: plan.nodes[1].model = 99; break;
        case 4: plan.nodes[1].id[0] = '9'; break;
        case 5: plan.nodes[1].id[2] = 0; break;
        case 6: plan.abi = 42; break;
        }
        CHECK(tzdm_stage(e, &plan) == TZDM_INVALID);
        plan.nodes[1] = original;
        plan.abi = 1;
    }
    CHECK(tzdm_render(e, 1) == TZDM_OK && e[0] == 3 && tzdm_generation(e) == 1);
    CHECK(tzdm_validate(&plan) == TZDM_OK);
    CHECK(tzdm_stage(e, &plan) == TZDM_OK); // 32 modules, 64 cables
    CHECK(tzdm_render(e, 2048) == TZDM_OK && tzdm_generation(e) == 2 && e[2000] != 0);
    // Real self-feedback after excitation, with no external writer at IN.
    plan.generation++;
    plan.nodes[31].input[0] = plan.monitor;
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    bool signal = false;
    for (int k = 0; k < 16; ++k) {
        CHECK(tzdm_render(e, 2048) == TZDM_OK);
        for (Index i = 0; i < 2048; ++i) {
            CHECK(e[i] >= -10 && e[i] <= 10);
            signal |= e[i] != 0;
        }
    }
    CHECK(signal);
    plan = {1, 4, 0, 0, {}};
    CHECK(tzdm_stage(e, &plan) == TZDM_OK && tzdm_render(e, 1) == TZDM_OK);
    CHECK(!e[0] && !tzdm_monitor(e)[0]);
    return 0;
}

int rejectedSource() {
    tzdm_plan plan{1, 1, 2, 5, {
        {"bad", 99, {}, {}}, {"tone", TZDM_FOLD, {}, {0.28, 0.38, 0, 0.68}}
    }};
    const auto original = plan;
    CHECK(tzdm_connect(&plan, 0, 0, 1, 0) == TZDM_INVALID);
    const auto* before = reinterpret_cast<const unsigned char*>(&original);
    const auto* after = reinterpret_cast<const unsigned char*>(&plan);
    for (Index i = 0; i < sizeof(plan); ++i) CHECK(before[i] == after[i]);
    plan.nodes[0] = {"good", TZDM_AR, {}, {0.18, 0.76}};
    CHECK(tzdm_connect(&plan, 0, 0, 1, 0) == TZDM_OK && tzdm_validate(&plan) == TZDM_OK);
    return 0;
}

int firstGraph(bool panic) {
    Handle e;
    tzdm_plan plan{1, 1, 1, 2, {{"osc", TZDM_OSC, {}, {110}}}};
    if (panic) tzdm_panic(e);
    CHECK(tzdm_release(e, 0, 0) == TZDM_INVALID);
    CHECK(tzdm_resume(e, 0) == TZDM_INVALID);
    CHECK(tzdm_release(e, 1, 0) == TZDM_STALE && tzdm_resume(e, 1) == TZDM_STALE);
    CHECK(tzdm_stage(e, &plan) == TZDM_OK && tzdm_generation(e) == 0);
    CHECK(tzdm_release(e, 0, 0) == TZDM_INVALID && tzdm_resume(e, 0) == TZDM_INVALID);
    CHECK(tzdm_resume(e, 1) == TZDM_BUSY);
    CHECK(tzdm_render(e, 1) == TZDM_OK && tzdm_generation(e) == 1);
    CHECK(e[0] == -5 && tzdm_monitor(e)[0] == (panic ? 0.f : -0.2f));
    CHECK(tzdm_resume(e, 1) == TZDM_OK);

    // Rejected commands must leave both the queued pitch and release intact.
    CHECK(tzdm_set(e, 1, 0, 0, 0, 220) == TZDM_OK);
    CHECK(tzdm_release(e, 1, 2) == TZDM_OK);
    CHECK(tzdm_release(e, 0, 0) == TZDM_INVALID && tzdm_resume(e, 0) == TZDM_INVALID);
    CHECK(tzdm_release(e, 2, 0) == TZDM_STALE && tzdm_resume(e, 2) == TZDM_STALE);
    CHECK(tzdm_render(e, 3) == TZDM_OK);
    tzdm::dsp::Osc reference(48000);
    reference.process({110});
    for (Index i = 0; i < 3; ++i) {
        const double v = reference.process({220}).tri;
        CHECK(e[i] == v && tzdm_monitor(e)[i] == (i < 2 ? float(v * 0.04) : 0.f));
    }
    return 0;
}

int mutedRelease(bool panic, bool edit) {
    Handle e;
    tzdm_plan plan{1, 1, 1, 2, {{"osc", TZDM_OSC, {}, {110}}}};
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    if (!panic) CHECK(tzdm_release(e, 1, 0) == TZDM_OK); // target first pending edit
    CHECK(tzdm_render(e, 1) == TZDM_OK && tzdm_generation(e) == 1);
    CHECK(tzdm_monitor(e)[0] == (panic ? -0.2f : 0.f));
    if (panic) tzdm_panic(e);
    CHECK(tzdm_release(e, 1, 4) == TZDM_OK && tzdm_resume(e, 1) == TZDM_BUSY);
    if (edit) {
        plan.generation++;
        CHECK(tzdm_stage(e, &plan) == TZDM_OK);
        CHECK(tzdm_release(e, 1, 0) == TZDM_STALE && tzdm_resume(e, 1) == TZDM_STALE);
    }
    CHECK(tzdm_render(e, 4) == TZDM_OK);
    for (Index i = 0; i < 4; ++i) CHECK(e[i] < 0 && tzdm_monitor(e)[i] == 0);
    // The next frame is the deadline. A later release cannot postpone it.
    CHECK(tzdm_release(e, plan.generation, 8) == TZDM_OK);
    CHECK(tzdm_resume(e, plan.generation) == TZDM_BUSY);
    CHECK(tzdm_render(e, 1) == TZDM_OK && e[0] < 0 && tzdm_monitor(e)[0] == 0);
    CHECK(tzdm_resume(e, plan.generation) == TZDM_OK);
    CHECK(tzdm_render(e, 1) == TZDM_OK && tzdm_monitor(e)[0] == float(e[0] * 0.04));
    // A new release after acknowledgement is binding too, until a new panic.
    tzdm_panic(e);
    CHECK(tzdm_release(e, plan.generation, 4) == TZDM_OK);
    CHECK(tzdm_resume(e, plan.generation) == TZDM_BUSY);
    tzdm_panic(e);
    CHECK(tzdm_resume(e, plan.generation) == TZDM_OK);
    CHECK(tzdm_render(e, 5) == TZDM_OK && tzdm_monitor(e)[4] < 0);
    return 0;
}

int commands() {
    Handle e;
    tzdm_plan plan{1, 1, 1, 1, {{"src", stimulus, {}, {1}}}};
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    CHECK(tzdm_set(e, 1, 0, 0, 1, 0) == TZDM_INVALID);
    CHECK(tzdm_set(e, 1, 0, 0, 0, nanValue) == TZDM_INVALID);
    CHECK(tzdm_set(e, 1, 0, 0, 0, 2) == TZDM_OK);
    CHECK(tzdm_set(e, 1, 0, 0, 0, 3) == TZDM_OK);
    CHECK(tzdm_set(e, 1, 2, 0, 0, 4) == TZDM_OK);
    CHECK(tzdm_render(e, 1) == TZDM_OK && e[0] == 3); // FIFO, last value wins
    plan.generation++;
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    CHECK(tzdm_release(e, 1, 0) == TZDM_STALE);
    CHECK(tzdm_render(e, 2) == TZDM_OK && e[0] == 1 && e[1] == 1);
    for (Index n = 0; n < TZDM_EVENTS; ++n)
        CHECK(tzdm_set(e, 2, TZDM_EVENTS - n, 0, 0, 3) == TZDM_OK);
    CHECK(tzdm_set(e, 2, 0, 0, 0, 4) == TZDM_CAPACITY);
    CHECK(tzdm_release(e, 2, 8) == TZDM_OK && tzdm_release(e, 2, 3) == TZDM_OK);
    CHECK(tzdm_resume(e, 2) == TZDM_BUSY && tzdm_set(e, 2, 3, 0, 0, 4) == TZDM_MUTED);
    CHECK(tzdm_render(e, 2) == TZDM_OK && e[0] == 1 && e[1] == 3);
    plan.generation++;
    CHECK(tzdm_stage(e, &plan) == TZDM_OK); // accepted release survives edit
    CHECK(tzdm_render(e, 2) == TZDM_OK && tzdm_monitor(e)[0] > 0 && !tzdm_monitor(e)[1]);
    CHECK(tzdm_resume(e, 2) == TZDM_STALE && tzdm_resume(e, 3) == TZDM_OK);
    CHECK(tzdm_set(e, 3, 0, 0, 0, -2) == TZDM_OK);
    CHECK(tzdm_set(e, 3, 1, 0, 0, 5) == TZDM_OK);
    CHECK(tzdm_release(e, 3, 1) == TZDM_OK);
    CHECK(tzdm_render(e, 3) == TZDM_OK && e[0] == -2 && e[2] == -2);
    CHECK(tzdm_monitor(e)[0] < 0 && !tzdm_monitor(e)[1]);
    CHECK(tzdm_resume(e, 3) == TZDM_OK);
    for (Index n = 0; n < TZDM_EVENTS; ++n) CHECK(tzdm_set(e, 3, n, 0, 0, 8) == TZDM_OK);
    tzdm_panic(e);
    CHECK(tzdm_render(e, 1) == TZDM_OK && !tzdm_monitor(e)[0] && e[0] == -2);
    CHECK(tzdm_set(e, 3, 0, 0, 0, 5) == TZDM_MUTED);
    CHECK(tzdm_resume(e, 3) == TZDM_OK && tzdm_render(e, 1) == TZDM_OK && tzdm_monitor(e)[0] < 0);
    return 0;
}
#ifdef TZDM_VOICE
int notes() {
    // Tap each adapter via a real multiple, including its sixth output.
    constexpr Index taps[] = {1, 6, 9, 14};
    const double expected[][4] = {
        {0, 0, 0, 0}, {-1, 5, 64, 0}, {1, 5, 127, 42}, {1, 5, 20, 42},
        {1, 5, 127, 42}, {-1, 5, 64, 42}, {-1, 0, 0, 42}, {0, 5, 127, 42},
        {0, 0, 0, 42}, {0, 0, 0, 42}
    };
    for (Index col = 0; col < 4; ++col) {
        Handle e;
        tzdm_plan plan{2, 1, 2, taps[col], {
            {"keys", TZDM_MULT, {TZDM_PITCH, TZDM_GATE}, {}},
            {"cv", TZDM_MULT, {TZDM_VELOCITY, TZDM_CC1}, {}}
        }};
        CHECK(!tzdm_stage(e, &plan));
        CHECK(!tzdm_note_on(e, 1, 0, 0, 48, 64));
        CHECK(!tzdm_note_on(e, 1, 1, 0, 72, 127));
        CHECK(!tzdm_note_on(e, 1, 1, 0, 48, 127)); // held, no reordering or velocity change
        CHECK(!tzdm_cc1(e, 1, 1, 127) && !tzdm_cc1(e, 1, 1, 42));
        CHECK(!tzdm_note_on(e, 1, 2, 15, 72, 20));
        CHECK(!tzdm_note_off(e, 1, 3, 15, 72));
        CHECK(!tzdm_note_off(e, 1, 3, 15, 72)); // unmatched
        CHECK(!tzdm_note_on(e, 1, 4, 0, 72, 0));
        CHECK(!tzdm_note_off(e, 1, 5, 0, 48));
        CHECK(!tzdm_note_off(e, 1, 6, 1, 60) && !tzdm_note_on(e, 1, 6, 1, 60, 127));
        CHECK(!tzdm_note_on(e, 1, 7, 2, 72, 90) && !tzdm_note_off(e, 1, 7, 2, 72));
        CHECK(!tzdm_note_off(e, 1, 7, 1, 60));
        CHECK(!tzdm_render(e, 10));
        for (Index i = 0; i < 10; ++i)
            CHECK(e[i] == (col < 2 ? expected[i][col] : expected[i][col] * 5 / 127));
    }
    return 0;
}

int saturation() {
    Handle e;
    tzdm_plan plan{2, 1, 1, 1, {{"a", TZDM_MULT, {TZDM_GATE}, {}}}};
    CHECK(!tzdm_stage(e, &plan) && !tzdm_note_on(e, 1, 0, 0, 60, 1));
    CHECK(!tzdm_render(e, 2) && e[1] == 5);
    for (Index i = 0; i < TZDM_EVENTS; ++i) CHECK(!tzdm_cc1(e, 1, 10, 0));
    CHECK(tzdm_note_on(e, 1, 0, 1, 72, 1) == TZDM_CAPACITY);
    CHECK(!tzdm_note_on(e, 1, 1, 0, 60, 0)); // reserve, even with full queue
    CHECK(!tzdm_render(e, 11) && e[1] == 5 && e[2] == 0 && tzdm_monitor(e)[1] > 0);
    CHECK(!tzdm_note_on(e, 1, 0, 0, 60, 1) && !tzdm_render(e, 2));
    CHECK(!tzdm_release(e, 1, 0) && !tzdm_render(e, 2));
    CHECK(e[1] == 5 && !tzdm_monitor(e)[1]); // mute alone does not release the voice
    CHECK(!tzdm_note_off(e, 1, 0, 0, 60) && !tzdm_render(e, 2) && !e[1]);
    CHECK(!tzdm_resume(e, 1));
    CHECK(!tzdm_note_on(e, 1, 0, 0, 60, 1) && !tzdm_render(e, 2));
    plan.generation = 2;
    CHECK(!tzdm_stage(e, &plan));
    for (Index i = 0; i < TZDM_EVENTS + TZDM_OFF_RESERVE; ++i)
        CHECK(!tzdm_note_off(e, 2, 9, 1, 48));
    CHECK(tzdm_note_off(e, 2, 0, 0, 60) == TZDM_CAPACITY); // forced panic
    CHECK(tzdm_note_on(e, 1, 0, 0, 60, 1) == TZDM_MUTED);
    CHECK(tzdm_generation(e) == 1 && tzdm_stage(e, &plan) == TZDM_STALE);
    CHECK(!tzdm_render(e, 10) && !e[0] && !e[9] && !tzdm_monitor(e)[0]);
    CHECK(!tzdm_resume(e, 1) && !tzdm_render(e, 1) && !e[0]);
    return 0;
}

// Observe every control, CC and owner release at its actual frame. The
// adapter taps include one cable delay. Stage between submission and expiry.
int fullRemap() {
    constexpr Index before[] = {1, 9, 12}, after[] = {9, 1, 4};
    for (Index tap = 0; tap < 3; ++tap) {
        Handle e;
        tzdm_plan a{2, 1, 2, before[tap], {
            {"cv", stimulus, {}, {}}, {"keys", TZDM_MULT, {TZDM_CC1, TZDM_VELOCITY}, {}}
        }};
        CHECK(!tzdm_stage(e, &a));
        for (Index owner = 0; owner < 16; ++owner)
            CHECK(!tzdm_note_on(e, 1, 0, owner, 60, owner + 1));
        CHECK(!tzdm_render(e, 2));
        for (Index i = 64; i; --i) {
            CHECK(!tzdm_set(e, 1, i + 7, 0, 0, 1 + (i - 1) % 8));
            CHECK(!tzdm_cc1(e, 1, i + 7, i));
        }
        for (Index owner = 0; owner < 16; ++owner)
            CHECK(!tzdm_note_off(e, 1, 85 - owner, owner, 60));
        CHECK(!tzdm_render(e, 5));
        tzdm_plan b{2, 2, 2, TZDM_GATE, {a.nodes[1], a.nodes[0]}};
        CHECK(tzdm_stage_remap(e, &b) == TZDM_INVALID);
        b.monitor = after[tap];
        CHECK(!tzdm_stage_remap(e, &b));
        CHECK(tzdm_set(e, 1, 0, 0, 0, 1) == TZDM_STALE);
        CHECK(tzdm_set(e, 2, 0, 1, 0, 1) == TZDM_CAPACITY);
        CHECK(tzdm_cc1(e, 2, 0, 0) == TZDM_CAPACITY);
        CHECK(!tzdm_render(e, 0) && tzdm_generation(e) == 1);
        a.generation = 3;
        CHECK(tzdm_stage_remap(e, &a) == TZDM_BUSY);
        for (Index frame = 5; frame < 96; ++frame) {
            // At 128 remaining entries the reserve is still release-only.
            if (frame == 16) CHECK(tzdm_cc1(e, 2, 0, 0) == TZDM_CAPACITY);
            CHECK(!tzdm_render(e, 1));
            const double control = frame < 8 ? 0 : frame > 71 ? 8 : 1 + (frame - 8) % 8;
            const double cc = frame < 9 ? 0 : frame > 72 ? 64 : frame - 8;
            const double velocity = frame < 71 ? 16 : frame > 85 ? 0 : 86 - frame;
            const double value = tap == 0 ? control : (tap == 1 ? cc : velocity) * 5 / 127;
            CHECK(e[0] == value && tzdm_generation(e) == 2);
        }
        // Reusing the slot, then restoring the ID, cannot revive old automation.
        CHECK(!tzdm_set(e, 2, 3, 1, 0, 9));
        a.nodes[0].id[0] = 'x';
        CHECK(!tzdm_stage_remap(e, &a) && !tzdm_render(e, 1));
        b.generation = 4;
        CHECK(!tzdm_stage_remap(e, &b) && !tzdm_render(e, 4));
        if (tap == 0) CHECK(e[2] == 0);
    }
    return 0;
}

int sparse() {
    Handle e;
    tzdm_plan plan{2, 1, 4, 22, {
        {"a", TZDM_OSC2, {}, {220}}, {"b", TZDM_ASR, {}, {0.04, 0.1}},
        {"c", TZDM_MULT, {TZDM_GATE}, {}}, {"d", TZDM_MULT, {}, {}}
    }};
    CHECK(tzdm_connect(&plan, 2, 5, 0, 0) == TZDM_INVALID);
    CHECK(tzdm_connect(&plan, 2, 5, 1, 0) == TZDM_INVALID);
    CHECK(tzdm_connect(&plan, 2, 6, 1, 1) == TZDM_INVALID);
    CHECK(tzdm_connect(&plan, 0, 4, 1, 1) == TZDM_INVALID);
    CHECK(!tzdm_connect(&plan, 2, 5, 1, 1) && plan.nodes[1].input[1] == 22);
    CHECK(!tzdm_connect(&plan, 2, 5, 3, 0)); // fan-out
    CHECK(!tzdm_stage(e, &plan));
    CHECK(tzdm_set(e, 1, 0, 0, 1, 0) == TZDM_INVALID);
    CHECK(tzdm_set(e, 1, 0, 1, 2, 0) == TZDM_INVALID);
    CHECK(tzdm_set(e, 1, 0, 2, 0, 0) == TZDM_INVALID);
    CHECK(!tzdm_note_on(e, 1, 0, 0, 60, 1) && !tzdm_render(e, 3) && e[2] == 5);
    plan.generation++;
    plan.nodes[2].input[1] = TZDM_PITCH; // connected zero breaks J5 normal
    CHECK(!tzdm_stage(e, &plan) && !tzdm_note_on(e, 2, 0, 0, 60, 1));
    CHECK(!tzdm_render(e, 3) && !e[2]);
    plan.generation++;
    plan.nodes[2].input[1] = 0;
    CHECK(!tzdm_stage(e, &plan) && !tzdm_note_on(e, 3, 0, 0, 60, 1));
    CHECK(!tzdm_render(e, 3) && e[2] == 5);
    return 0;
}
#endif
} // namespace

extern "C" int checks() {
    if (const int line = delay()) return line;
    if (const int line = gates()) return line;
    if (const int line = edits()) return line;
    if (const int line = limits()) return line;
    if (const int line = rejectedSource()) return line;
    for (int panic = 0; panic < 2; ++panic) {
        if (const int line = firstGraph(panic)) return line;
        if (const int line = mutedRelease(panic, false)) return line;
        if (const int line = mutedRelease(panic, true)) return line;
    }
#ifdef TZDM_VOICE
    if (const int line = notes()) return line;
    if (const int line = saturation()) return line;
    if (const int line = fullRemap()) return line;
    if (const int line = sparse()) return line;
#endif
    return commands();
}

#ifndef __wasm__
int main() {
    if (const int line = checks()) {
        std::fprintf(stderr, "Failed at checks.cpp:%d\n", line);
        return 1;
    }
}
#endif
