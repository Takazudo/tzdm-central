#include "../codec.hpp"
#include <cassert>
#include <cstring>
#include <iostream>

using namespace tzdm::native;

static void write(std::string_view bytes) {
    uint32_t n = bytes.size();
    std::cout.write(reinterpret_cast<const char*>(&n), sizeof n);
    std::cout.write(bytes.data(), n);
}

// A length-prefixed test stream preserves invalid UTF-8 and embedded NUL.
int main() {
    assert(tzdm_plan_bytes() == sizeof(tzdm_plan));
    uint32_t size;
    while (std::cin.read(reinterpret_cast<char*>(&size), sizeof size)) {
        assert(size <= 131073);
        std::string bytes(size, 0);
        assert(std::cin.read(bytes.data(), size));
        try {
            auto d = decode(bytes, 37);
            assert(d.original == bytes);
            if (!d.legacy()) {
                auto again = decode(d.canonical, 37);
                assert(again.canonical == d.canonical);
                assert(!std::memcmp(&again.plan, &d.plan, sizeof d.plan));
            }
            write(d.legacy() ? "legacy" : "physical");
            write(d.legacy() ? d.conflicts : d.canonical);
            write({reinterpret_cast<const char*>(&d.plan), sizeof d.plan});
        } catch (const Error& error) {
            write(error.code);
            write(error.path);
        }
    }
    assert(std::cin.eof());
}
