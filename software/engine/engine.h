#ifndef TZDM_ENGINE_H
#define TZDM_ENGINE_H
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct tzdm_engine tzdm_engine;

enum { TZDM_ABI = 1, TZDM_NODES = 32, TZDM_CABLES = 64, TZDM_FRAMES = 2048,
       TZDM_EVENTS = 128, TZDM_ID = 48 };
enum { TZDM_OSC = 1, TZDM_AR, TZDM_FOLD };
enum { TZDM_OK, TZDM_INVALID, TZDM_CAPACITY, TZDM_STALE, TZDM_BUSY, TZDM_MUTED };

// Compiled image. Input/output and parameter slots follow contracts/host-map.json.
// An output address is 1 + 4 * node index + output slot. Zero means unplugged.
typedef struct {
    char id[TZDM_ID]; // canonical ASCII, zero padded, no terminator at full length
    uint32_t model;
    uint32_t input[3];
    double param[4]; // unused slots must be zero
} tzdm_node;

typedef struct {
    uint32_t abi, generation, count, monitor;
    tzdm_node nodes[TZDM_NODES];
} tzdm_plan;

// One owner per handle. Serialize calls. Create/destroy outside the audio callback.
tzdm_engine *tzdm_create(double sample_rate);
void tzdm_destroy(tzdm_engine *engine);

// Build a complete plan off the audio thread. Native callers can use their own
// zero-initialized plan. Wasm callers can copy into this handle's scratch buffer.
uint32_t tzdm_plan_bytes(void);
tzdm_plan *tzdm_plan_buffer(tzdm_engine *engine);
int tzdm_connect(tzdm_plan *plan, uint32_t source, uint32_t output,
                 uint32_t destination, uint32_t input);
int tzdm_validate(const tzdm_plan *plan);
int tzdm_stage(tzdm_engine *engine, const tzdm_plan *plan);
uint32_t tzdm_generation(const tzdm_engine *engine);

// Offsets from the next sample, before processing it. Target the staged
// generation if present. Release/panic silence the monitor until explicit resume.
// Release and resume reject generation zero (TZDM_INVALID). Even while muted,
// a scheduled release blocks resume (TZDM_BUSY) until it fires. Panic clears it.
int tzdm_set(tzdm_engine *engine, uint32_t generation, uint32_t offset,
             uint32_t node, uint32_t parameter, double value);
int tzdm_release(tzdm_engine *engine, uint32_t generation, uint32_t offset);
void tzdm_panic(tzdm_engine *engine);
int tzdm_resume(tzdm_engine *engine, uint32_t generation);

// Render 1..TZDM_FRAMES samples. Zero is a no-op. Buffers belong to the handle.
int tzdm_render(tzdm_engine *engine, uint32_t frames);
const double *tzdm_volts(const tzdm_engine *engine);
const float *tzdm_monitor(const tzdm_engine *engine);

#ifdef __cplusplus
}
#endif
#endif
