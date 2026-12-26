#pragma once

#include "codec.hpp"
#include <memory>

namespace tzdm::native {

// The mock uses one serial owner. No engine, buffer or callback belongs to a view.
class Host {
public:
    enum class Mode { physical, legacyPlayback };
    // remap edits a current save() snapshot. structure applies a structural
    // edit to the committed document without overwriting automation.
    enum class Change { reset, remap, structure };
    // Preserve C status values 0..5. An orphan and an empty slot both ignore automation.
    enum { orphan = 6, unassigned = 7, wrongMode = 8 };

    // Control side, between callbacks. Invalid documents throw Error.
    explicit Host(double rate, Mode mode = Mode::physical);
    int stage(std::string_view bytes, Change change = Change::reset);
    std::string save() const;
    // Returns a new, muted session. Render once to acknowledge, then explicitly resume.
    std::unique_ptr<Host> rebuild(double rate) const;

    uint32_t generation() const noexcept { return tzdm_generation(engine.get()); }
    uint32_t target() const noexcept { return docs[active ^ pending].plan.generation; }
    bool muted() const noexcept { return silent; }
    int key(uint32_t offset, unsigned owner, unsigned note, unsigned velocity) noexcept;
    int cc1(uint32_t offset, unsigned value) noexcept;
    int automate(uint32_t generation, uint64_t address, uint32_t offset,
                 double normalized, uint32_t duration = 0) noexcept;
    void panic() noexcept;
    int resume() noexcept;
    // Distinct planar float channels. Optional diagnostic tap in raw volts.
    int render(uint32_t frames, float* left, float* right, double* raw = nullptr) noexcept;

private:
    struct Event {
        uint64_t frame;
        unsigned slot;
        double goal;
        uint32_t duration;
    };
    struct Ramp {
        double start, goal;
        uint32_t duration, elapsed;
    };
    struct Automation {
        Values applied{};
        std::array<Ramp, macroCount> ramps{};
        // Separate bounded host scheduling storage. Only current values are
        // submitted to the C timeline, which retains its own admission limits.
        Event events[TZDM_EVENTS]{};
        unsigned count = 0;
        uint64_t frame = 0;
        void clear() noexcept { count = 0; ramps = {}; }
        void insert(Event event) noexcept;
        void prepare(const Document& doc, const Document& previous, const Automation& old,
                     Change change, tzdm_plan& image) noexcept;
    };
    const Mode mode;
    std::unique_ptr<tzdm_engine, decltype(&tzdm_destroy)> engine;
    Document docs[2];
    Automation automation[2];
    unsigned active = 0;
    uint32_t latest = 0;
    bool pending = false, silent = false;

    int chunk(uint32_t& frames) noexcept;
};

} // namespace tzdm::native
