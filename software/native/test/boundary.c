// Compile as C, then link to the same C++/Zig object used by the host.
#include "../../engine/engine.h"
#include <assert.h>
#include <stddef.h>
#include <string.h>

_Static_assert(sizeof(tzdm_plan) == 3088 && offsetof(tzdm_node, param) == 64, "plan ABI");
_Static_assert(sizeof(tzdm_reading) == 40 && offsetof(tzdm_reading, frames) == 36, "probe ABI");

void boundary(const tzdm_plan *voice, const tzdm_plan *reverse, const uint32_t *first,
              const uint32_t *second) {
    tzdm_engine *e = tzdm_create(48000);
    const uint32_t bytes = tzdm_plan_bytes();
    assert(e && bytes == sizeof(*voice));
    assert(tzdm_stage_physical_reset(e, voice, bytes - 1) == TZDM_INVALID);
    assert(tzdm_stage_physical_reset(e, voice, bytes) == TZDM_OK);
    assert(tzdm_stage_physical_remap(e, reverse, bytes) == TZDM_BUSY);
    assert(tzdm_render(e, 0) == TZDM_OK && !tzdm_generation(e));
    assert(tzdm_render(e, 1) == TZDM_OK && tzdm_generation(e) == 1);
    assert(tzdm_select_probes(e, 1, first, TZDM_PROBES) == TZDM_OK);
    assert(tzdm_select_probes(e, 1, first, 9) == TZDM_CAPACITY);
    assert(tzdm_note_on(e, 1, 0, 0, 60, 100) == TZDM_OK);
    assert(tzdm_preview(e, 1, 3, 0, 0.2) == TZDM_OK);
    assert(tzdm_cancel_preview(e, 1) == TZDM_BUSY && tzdm_preview(e, 1, 3, 0, 0.3) == TZDM_BUSY);
    assert(tzdm_render(e, 16) == TZDM_OK);
    const tzdm_reading *r = tzdm_probe_results(e);
    assert(r[0].frame == 1 && r[0].frames == 16 && r[0].last == 5);
    assert(r[1].minimum == 0 && r[1].last == 5 && (r[1].flags & TZDM_HIGH));
    assert(r[2].flags == TZDM_NORMAL_A && r[2].last > 0);
    assert(tzdm_cancel_preview(e, 1) == TZDM_OK);
    assert(tzdm_stage_physical_remap(e, reverse, bytes) == TZDM_BUSY);
    assert(tzdm_render(e, 1) == TZDM_OK && tzdm_cancel_preview(e, 1) == TZDM_INVALID);

    tzdm_plan invalid = *reverse;
    invalid.nodes[2].input[1] = TZDM_GATE;
    assert(tzdm_stage_physical_remap(e, &invalid, bytes) == TZDM_INVALID);
    assert(tzdm_generation(e) == 1);
    assert(tzdm_stage_physical_remap(e, reverse, bytes) == TZDM_OK);
    assert(tzdm_note_off(e, 1, 3, 0, 60) == TZDM_STALE);
    assert(tzdm_note_off(e, 2, 3, 0, 60) == TZDM_OK);
    assert(tzdm_render(e, 1) == TZDM_OK && tzdm_generation(e) == 2);
    assert(!tzdm_probe_results(e)[0].frames && first[1] != second[1]);
    assert(tzdm_select_probes(e, 2, second, TZDM_PROBES) == TZDM_OK);
    assert(tzdm_render(e, 3) == TZDM_OK);
    r = tzdm_probe_results(e);
    assert(r[0].frame == 19 && r[0].minimum == 0 && r[0].maximum == 5 && r[0].last == 0);
    assert(r[1].last == 5);
    assert(tzdm_render(e, 1) == TZDM_OK && tzdm_probe_results(e)[1].last == 0);
    tzdm_destroy(e);
}
