#ifndef TZDM_WIDE_H
#define TZDM_WIDE_H
#include "engine.h"

// Separate opt-in engine build. Share the handle, control, render and probe
// API from engine.h. Resolve only these plan functions in a wide binary.
#ifdef __cplusplus
extern "C" {
#endif

enum { TZDM_ABI3 = 3, TZDM_WIDE_INPUTS = 12, TZDM_WIDE_PARAMS = 12,
       TZDM_CONTACT_BASE = TZDM_INPUT_BASE + TZDM_NODES * TZDM_WIDE_INPUTS,
       TZDM_FLOATING = 32 };

// Receiver revisions, only in a build with TZDM_WIDE_RECEIVERS. Every image
// that holds one must set the feature bit. Bit 0 belongs to the fixtures and
// 0x10000 to the larger study in #294.
enum { TZDM_FEATURE_RECEIVERS = 2 };
enum { TZDM_OSC3 = 13, TZDM_AR3, TZDM_VCF2, TZDM_MIX42 };

// OUT and test addresses are unchanged. IN = 261 + 12 * node + slot.
// Passive contact = 645 + 8 * node + slot. Zero means no monitor only.
typedef struct {
    char id[TZDM_ID];
    uint32_t model, reserved;
    double param[TZDM_WIDE_PARAMS];
} tzdm_wide_node;

typedef struct { uint32_t a, b; } tzdm_cable;
typedef struct {
    uint32_t abi, bytes, generation, count, monitor, cables, features, reserved;
    tzdm_wide_node nodes[TZDM_NODES];
    tzdm_cable edges[TZDM_CABLES];
} tzdm_wide_plan;

// Zero if the version or required feature set is unavailable. The image
// repeats both fields. No fallback to a legacy plan or to a smaller image.
uint32_t tzdm_wide_bytes(uint32_t abi, uint32_t features);
tzdm_wide_plan *tzdm_wide_buffer(tzdm_engine *engine);
int tzdm_validate_wide(const void *image, uint32_t bytes);
int tzdm_stage_wide_remap(tzdm_engine *engine, const void *image, uint32_t bytes);
int tzdm_stage_wide_reset(tzdm_engine *engine, const void *image, uint32_t bytes);

#ifdef __cplusplus
}
#endif
#endif
