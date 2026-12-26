#ifndef TZDM_ENGINE_H
#define TZDM_ENGINE_H
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct tzdm_engine tzdm_engine;

enum { TZDM_ABI = 1, TZDM_ABI2 = 2, TZDM_NODES = 32, TZDM_CABLES = 64, TZDM_FRAMES = 2048,
       TZDM_EVENTS = 128, TZDM_ID = 48, TZDM_OWNERS = 16, TZDM_OFF_RESERVE = 16 };
enum { TZDM_OSC = 1, TZDM_AR, TZDM_FOLD, TZDM_OSC2, TZDM_ASR, TZDM_MULT, TZDM_VCF, TZDM_MIX4 };
enum { TZDM_PITCH = 257, TZDM_GATE, TZDM_VELOCITY, TZDM_CC1 };
enum { TZDM_OK, TZDM_INVALID, TZDM_CAPACITY, TZDM_STALE, TZDM_BUSY, TZDM_MUTED };

// Compiled image. Input/output and parameter slots follow contracts/host-map.json.
// Address 1 + stride * node + output slot. Stride 4 for ABI 1, 8 for ABI 2.
// Zero is unplugged. ABI 2 also accepts 257..260 as input sources only.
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
// Live edit: also retain queued controls for surviving IDs and model codes.
// Same validation and swap boundary as tzdm_stage, no new queue admission.
int tzdm_stage_remap(tzdm_engine *engine, const tzdm_plan *plan);
// Explicit replacement (import, reset, lesson change) even with identical IDs.
int tzdm_stage_reset(tzdm_engine *engine, const tzdm_plan *plan);
uint32_t tzdm_generation(const tzdm_engine *engine);

// Physical v3 uses the ABI 2 image with one consumer per source, including
// the four test outputs. A monitor is a tap. Use a separate legacy playback
// handle for old branched documents. No connection or stage mutates on error.
int tzdm_validate_physical(const tzdm_plan *plan, uint32_t bytes);
int tzdm_connect_physical(tzdm_plan *plan, uint32_t bytes, uint32_t address,
                          uint32_t destination, uint32_t input);
int tzdm_stage_physical_remap(tzdm_engine *engine, const tzdm_plan *plan, uint32_t bytes);
int tzdm_stage_physical_reset(tzdm_engine *engine, const tzdm_plan *plan, uint32_t bytes);

// One live audition per physical handle. Uses the ordinary offset-zero
// control queue. Check the return code, then render a nonempty block before
// acknowledging, cancelling, submitting another value or staging a commit.
int tzdm_preview(tzdm_engine *engine, uint32_t generation, uint32_t node,
                 uint32_t parameter, double value);
int tzdm_cancel_preview(tzdm_engine *engine, uint32_t generation);

// Select up to eight distinct ABI 2 addresses. Use OUT addresses as in plans,
// or INPUT_BASE + 3 * node + input slot. Test OUTs are 257..260. Scratch and
// results are engine-owned. Re-select by ID after every generation change.
enum { TZDM_PROBES = 8, TZDM_INPUT_BASE = TZDM_CC1 + 1 };
enum { TZDM_CONNECTED = 1, TZDM_NORMAL_ZERO = 2, TZDM_NORMAL_A = 4,
       TZDM_THRESHOLD = 8, TZDM_HIGH = 16 };
typedef struct {
    uint64_t frame; // first frame in the most recent nonempty render
    double minimum, maximum, last;
    uint32_t flags, frames;
} tzdm_reading;
uint32_t *tzdm_probe_buffer(tzdm_engine *engine);
int tzdm_select_probes(tzdm_engine *engine, uint32_t generation, const uint32_t *addresses, uint32_t count);
const tzdm_reading *tzdm_probe_results(const tzdm_engine *engine);

// Offsets from the next sample, before processing it. Target the staged
// generation if present. Release/panic silence the monitor until explicit resume.
// Release and resume reject generation zero (TZDM_INVALID). Even while muted,
// a scheduled release blocks resume (TZDM_BUSY) until it fires. Panic clears it.
int tzdm_set(tzdm_engine *engine, uint32_t generation, uint32_t offset,
             uint32_t node, uint32_t parameter, double value);
// ABI 2 test source. Numeric arguments are validated integers, including
// when called from JS (avoid implicit Wasm i32 coercion). Owner 0..15, note,
// velocity and CC1 0..127. A zero velocity is a note-off for this pair.
int tzdm_note_on(tzdm_engine *engine, double generation, double offset,
                 double owner, double note, double velocity);
int tzdm_note_off(tzdm_engine *engine, double generation, double offset,
                  double owner, double note);
int tzdm_cc1(tzdm_engine *engine, double generation, double offset, double value);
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
