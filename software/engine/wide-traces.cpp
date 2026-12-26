// Binary test driver. JS writes each command, its expected return status and
// the exact image or selection. Return both render buffers and probe bytes.
#include "wide.h"
#include <cstdio>
#include <cstdlib>

int main(int argc, char** argv) {
    if (argc != 3) return 1;
    const unsigned features = std::atoi(argv[2]);
    if (tzdm_wide_bytes(3, features) != sizeof(tzdm_wide_plan) ||
        tzdm_wide_bytes(2, 0) || tzdm_wide_bytes(3, features + 1) ||
        tzdm_validate_wide(nullptr, sizeof(tzdm_wide_plan)) != TZDM_INVALID) return 2;
    auto* e = tzdm_create(std::atof(argv[1]));
    if (!e) return 3;
    double c[7];
    while (std::fread(c, sizeof(c), 1, stdin)) {
        int status = 0;
        switch (int(c[0])) {
        case 'V': case 'X': case 'M': {
            // Exercise the unaligned byte API as well as aligned Wasm scratch.
            alignas(8) unsigned char storage[sizeof(tzdm_wide_plan) + 1];
            auto* p = storage + 1;
            if (!std::fread(p, sizeof(tzdm_wide_plan), 1, stdin)) return 4;
            if (c[0] == 'V') status = tzdm_validate_wide(p, c[2]);
            if (c[0] == 'X') status = tzdm_stage_wide_reset(e, p, c[2]);
            if (c[0] == 'M') status = tzdm_stage_wide_remap(e, p, c[2]);
            break;
        }
        case 'S': {
            auto* p = tzdm_probe_buffer(e);
            if (std::fread(p, sizeof(uint32_t), TZDM_PROBES, stdin) != TZDM_PROBES) return 5;
            status = tzdm_select_probes(e, c[2], p, c[3]);
            break;
        }
        case 'D':
            if (std::fwrite(tzdm_probe_results(e), sizeof(tzdm_reading), TZDM_PROBES, stdout) != TZDM_PROBES)
                return 6;
            break;
        case 'G': status = tzdm_generation(e); break;
        case 'N': status = tzdm_note_on(e, c[2], c[3], c[4], c[5], c[6]); break;
        case 'F': status = tzdm_note_off(e, c[2], c[3], c[4], c[5]); break;
        case 'C': status = tzdm_cc1(e, c[2], c[3], c[4]); break;
        case 'K': status = tzdm_set(e, c[2], c[3], c[4], c[5], c[6]); break;
        case 'T': status = tzdm_preview(e, c[2], c[3], c[4], c[5]); break;
        case 'A': status = tzdm_cancel_preview(e, c[2]); break;
        case 'U': status = tzdm_resume(e, c[2]); break;
        case 'P': tzdm_panic(e); break;
        case 'R': {
            const unsigned n = c[2];
            status = tzdm_render(e, n);
            if (status) break;
            if (std::fwrite(tzdm_volts(e), sizeof(double), n, stdout) != n ||
                std::fwrite(tzdm_monitor(e), sizeof(float), n, stdout) != n) return 7;
            break;
        }
        default: return 8;
        }
        if (status != c[1]) {
            std::fprintf(stderr, "%c returned %d, expected %g\n", int(c[0]), status, c[1]);
            return 9;
        }
    }
    tzdm_destroy(e);
    return 0;
}
