// Production native engine, no TZDM_TEST models. The lesson reference is
// dsp/trace.zig, which calls the kernels directly with hand-wired delays.
#include "engine.h"
#include "../dsp/processors.hpp"
#include <cstdio>
#include <cstdlib>

static tzdm::dsp::Fold folder;
extern "C" double fold(unsigned rate, unsigned frame, double input, const double*) {
    if (!frame) folder = tzdm::dsp::Fold(rate);
    return folder.process({0.45}, {{true, input}, {}, {}}).out;
}
extern "C" const double* trace(unsigned, unsigned, unsigned, double);

#define CHECK(condition) do { if (!(condition)) { \
    std::fprintf(stderr, "Failed at voice-traces.cpp:%d, frame %u\n", __LINE__, start); return 1; \
} } while (false)

// Replay the same plan images and commands as the production Wasm topology
// tests. Each request carries the operation, expected status and five arguments.
// Return both buffers after every render, including muted and resumed blocks.
static int replay() {
    auto* e = tzdm_create(48000);
    if (!e) return 1;
    double cmd[7];
    while (std::fread(cmd, sizeof(cmd), 1, stdin)) {
        int status = TZDM_OK;
        switch (int(cmd[0])) {
        case 'S': case 'V': {
            tzdm_plan plan;
            if (!std::fread(&plan, sizeof(plan), 1, stdin)) return 2;
            status = cmd[0] == 'S' ? tzdm_stage(e, &plan) : tzdm_validate(&plan);
            break;
        }
        case 'B': case 'M': case 'X': case 'C': {
            tzdm_plan plan;
            if (!std::fread(&plan, sizeof(plan), 1, stdin)) return 2;
            if (cmd[0] == 'B') status = tzdm_validate_physical(&plan, cmd[2]);
            if (cmd[0] == 'M') status = tzdm_stage_physical_remap(e, &plan, cmd[2]);
            if (cmd[0] == 'X') status = tzdm_stage_physical_reset(e, &plan, cmd[2]);
            if (cmd[0] == 'C') {
                status = tzdm_connect_physical(&plan, cmd[2], cmd[3], cmd[4], cmd[5]);
                if (!std::fwrite(&plan, sizeof(plan), 1, stdout)) return 3;
            }
            break;
        }
        case 'D': {
            auto* addresses = tzdm_probe_buffer(e);
            if (std::fread(addresses, sizeof(uint32_t), TZDM_PROBES, stdin) != TZDM_PROBES) return 2;
            status = tzdm_select_probes(e, cmd[2], addresses, cmd[3]);
            break;
        }
        case 'O':
            if (std::fwrite(tzdm_probe_results(e), sizeof(tzdm_reading), TZDM_PROBES, stdout) != TZDM_PROBES)
                return 3;
            break;
        case 'T': status = tzdm_preview(e, cmd[2], cmd[3], cmd[4], cmd[5]); break;
        case 'A': status = tzdm_cancel_preview(e, cmd[2]); break;
        case 'K': status = tzdm_set(e, cmd[2], cmd[3], cmd[4], cmd[5], cmd[6]); break;
        case 'N': status = tzdm_note_on(e, cmd[2], cmd[3], cmd[4], cmd[5], cmd[6]); break;
        case 'F': status = tzdm_note_off(e, cmd[2], cmd[3], cmd[4], cmd[5]); break;
        case 'P': tzdm_panic(e); break;
        case 'U': status = tzdm_resume(e, unsigned(cmd[2])); break;
        case 'R': {
            const unsigned n = unsigned(cmd[2]);
            status = tzdm_render(e, n);
            if (status) break;
            if (std::fwrite(tzdm_volts(e), sizeof(double), n, stdout) != n ||
                std::fwrite(tzdm_monitor(e), sizeof(float), n, stdout) != n) return 3;
            break;
        }
        default: return 4;
        }
        if (status != cmd[1]) {
            std::fprintf(stderr, "%c returned %d, expected %g\n", int(cmd[0]), status, cmd[1]);
            return 5;
        }
    }
    tzdm_destroy(e);
    return 0;
}

int main(int argc, char** argv) {
    if (argc == 1) return replay();
    unsigned start = 0;
    CHECK(argc == 4);
    const unsigned rate = std::atoi(argv[1]), block = std::atoi(argv[2]);
    const bool events = std::atoi(argv[3]) != 0;
    const unsigned frames = events ? 4099 : rate * 2 / 5;
    tzdm_plan plan{2, 1, 6, 0, {
        {"source", TZDM_OSC2, {0, TZDM_PITCH}, {220}},
        {"motion", TZDM_ASR, {0, TZDM_GATE}, {0.04, 0.1}},
        {"split", TZDM_MULT, {}, {}},
        {"tone", TZDM_FOLD, {}, {0.45, 0.38, 0, 0.68}},
        {"filter", TZDM_VCF, {}, {0.35, 0.3, 0.3}},
        {"mix", TZDM_MIX4, {}, {0, 0.625, 1}}
    }};
    if (events) {
        plan = {2, 1, 4, 0, {plan.nodes[0], plan.nodes[1],
            {"keys", TZDM_MULT, {TZDM_PITCH, TZDM_GATE}, {}},
            {"cv", TZDM_MULT, {TZDM_VELOCITY, TZDM_CC1}, {}}
        }};
    } else {
        CHECK(!tzdm_connect(&plan, 1, 0, 2, 0));
        CHECK(!tzdm_connect(&plan, 2, 0, 4, 1));
        CHECK(!tzdm_connect(&plan, 2, 1, 5, 1));
        CHECK(!tzdm_connect(&plan, 0, 1, 3, 0));
        CHECK(!tzdm_connect(&plan, 3, 0, 4, 0));
        CHECK(!tzdm_connect(&plan, 4, 0, 5, 0));
    }

    constexpr unsigned voice[] = {2, 9, 18, 25, 33, 41};
    constexpr unsigned probe[] = {2, 9, 17, 22, 27, 30};
    tzdm_engine* engines[6];
    for (unsigned c = 0; c < 6; ++c) {
        auto* e = engines[c] = tzdm_create(rate);
        plan.monitor = events ? probe[c] : voice[c];
        CHECK(e && !tzdm_stage(e, &plan));
        if (events) {
            CHECK(!tzdm_note_on(e, 1, 4097, 1, 72, 1));
            CHECK(!tzdm_note_off(e, 1, 2048, 0, 60));
            CHECK(!tzdm_note_on(e, 1, 2047, 1, 72, 0));
            CHECK(!tzdm_note_on(e, 1, 128, 1, 72, 127));
            CHECK(!tzdm_note_on(e, 1, 127, 0, 60, 96));
            CHECK(!tzdm_note_off(e, 1, 1, 0, 48));
            CHECK(!tzdm_note_on(e, 1, 0, 0, 48, 64));
            CHECK(!tzdm_cc1(e, 1, 128, 127) && !tzdm_cc1(e, 1, 128, 42));
            CHECK(!tzdm_cc1(e, 1, 4097, 0));
        } else {
            CHECK(!tzdm_note_on(e, 1, rate * 120 / 1000, 0, 60, 100));
            CHECK(!tzdm_note_off(e, 1, rate / 4, 0, 60));
        }
        CHECK(!tzdm_render(e, 0) && !tzdm_generation(e));
        CHECK(tzdm_render(e, 4099) == TZDM_CAPACITY && !tzdm_generation(e));
    }
    constexpr unsigned varying[] = {1, 16, 64, 128, 192, 257, 512, 2048, 4099};
    unsigned turn = 0;
    while (start < frames) {
        unsigned request = block ? block : varying[turn++ % 9];
        while (request && start < frames) {
            unsigned length = request < TZDM_FRAMES ? request : unsigned(TZDM_FRAMES);
            if (length > frames - start) length = frames - start;
            const double* direct = events ? nullptr : trace(rate, start, length, 0.1);
            double rows[TZDM_FRAMES][12];
            for (unsigned c = 0; c < 6; ++c) {
                auto* e = engines[c];
                CHECK(!tzdm_render(e, length));
                for (unsigned i = 0; i < length; ++i) {
                    const double v = tzdm_volts(e)[i];
                    const float m = tzdm_monitor(e)[i];
                    if (direct) CHECK(v == direct[8 * i + c]);
                    CHECK(m == float(tzdm::dsp::detail::Range{-0.25, 0.25, 0}.clamp(v * 0.04)));
                    rows[i][2 * c] = v;
                    rows[i][2 * c + 1] = m;
                }
            }
            CHECK(std::fwrite(rows, sizeof(rows[0]), length, stdout) == length);
            start += length;
            request -= length;
        }
    }
    for (auto* e : engines) tzdm_destroy(e);
}
