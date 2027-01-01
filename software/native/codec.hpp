#pragma once

#include "../engine/engine.h"
#include <array>
#include <map>
#include <string>
#include <string_view>

namespace tzdm::native {

// Control thread only. The wire diagnostics are PatchError code and JSON Pointer.
struct Error {
    std::string code;
    std::string path;
};

struct Target {
    enum State { unassigned, orphan, mapped } state = unassigned;
    uint32_t node = 0, parameter = 0;
    double min = 0, max = 0;
};

constexpr unsigned macroCount = 8;
struct Document {
    std::string original;
    std::string canonical; // empty on read-only fan-out
    std::string conflicts; // JSON array, with original cable IDs
    tzdm_plan plan{};
    std::array<Target, macroCount> macros{};
    std::map<std::string, uint32_t> probes;

    bool legacy() const { return canonical.empty(); }
};

// Positive generation. Throws Error without changing any caller state.
Document decode(std::string_view bytes, uint32_t generation);

// Snapshot the last applied parameter values. No pending events, notes or device data.
using Values = std::array<double, macroCount>;
std::string snapshot(const Document& document, const Values& applied);

} // namespace tzdm::native
