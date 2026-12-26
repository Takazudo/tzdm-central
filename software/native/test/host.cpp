#include "../host.hpp"
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <new>

using namespace tzdm::native;

extern "C" void boundary(const tzdm_plan*, const tzdm_plan*, const uint32_t*, const uint32_t*);

// A separate, unsanitized build instruments C++ allocation. Let ASan
// intercept every new and delete itself in the sanitizer build.
#ifdef TZDM_GUARD_ALLOCATIONS
static bool rendering;
static size_t allocations, releases;
void* operator new(size_t n) {
    assert(!rendering);
    if (auto* p = std::malloc(n ? n : 1)) {
        ++allocations;
        return p;
    }
    throw std::bad_alloc();
}
void* operator new[](size_t n) { return ::operator new(n); }
void* operator new(size_t n, const std::nothrow_t&) noexcept {
    try { return ::operator new(n); }
    catch (const std::bad_alloc&) { return nullptr; }
}
void* operator new[](size_t n, const std::nothrow_t& tag) noexcept { return ::operator new(n, tag); }
void operator delete(void* p) noexcept {
    assert(!rendering);
    if (p) ++releases;
    std::free(p);
}
void operator delete(void* p, size_t) noexcept { ::operator delete(p); }
void operator delete[](void* p) noexcept { ::operator delete(p); }
void operator delete[](void* p, size_t) noexcept { ::operator delete(p); }
void operator delete(void* p, const std::nothrow_t&) noexcept { ::operator delete(p); }
void operator delete[](void* p, const std::nothrow_t&) noexcept { ::operator delete(p); }
#endif

static std::string file(const std::string& name) {
    std::ifstream in(name, std::ios::binary);
    assert(in);
    return {std::istreambuf_iterator<char>(in), {}};
}

struct Block {
    float left[4099], right[4099];
    double raw[4099];
    void run(Host& h, unsigned n, int expected = TZDM_OK) {
        assert(n <= 4099);
        std::fill_n(left, n, NAN);
        std::fill_n(right, n, NAN);
#ifdef TZDM_GUARD_ALLOCATIONS
        rendering = true;
#endif
        int status = h.render(n, left, right, raw);
#ifdef TZDM_GUARD_ALLOCATIONS
        rendering = false;
#endif
        assert(status == expected);
        for (unsigned i = 0; i < n; ++i) {
            assert(std::isfinite(raw[i]) && std::abs(left[i]) <= 0.25f);
            assert(left[i] == right[i]);
        }
    }
    bool silent(unsigned n) const {
        return std::all_of(left, left + n, [](float s) { return s == 0; });
    }
    void same(const Block& other, unsigned n) const {
        assert(std::equal(raw, raw + n, other.raw));
        assert(std::equal(left, left + n, other.left));
    }
};

static void probes(const std::string& voice, const std::string& reverse) {
    auto a = decode(voice, 1), b = decode(reverse, 2);
    uint32_t first[8], second[8];
    unsigned i = 0;
    for (auto name : {"@test.gate", "motion.sig", "split.b-in", "split.a-in",
                      "tone.in", "source.tri", "mix.out", "@test.pitch"}) {
        first[i] = a.probes.at(name);
        second[i++] = b.probes.at(name);
    }
    boundary(&a.plan, &b.plan, first, second);
}

static void pressure(const std::string& voice, const std::string& reverse) {
    Host h(48000);
    Block b;
    assert(h.stage(voice) == TZDM_OK);
    b.run(h, 1);
    for (unsigned i = 0; i < 16; ++i) assert(h.key(i, i, 60 + i, 100) == TZDM_OK);
    for (unsigned i = 16; i < 128; ++i) assert(h.cc1(2000, i) == TZDM_OK);
    assert(h.key(64, 0, 40, 1) == TZDM_CAPACITY);
    assert(h.stage(reverse, Host::Change::remap) == TZDM_OK);
    for (unsigned i = 0; i < 16; ++i) assert(h.key(3000 + i, i, 60 + i, 0) == TZDM_OK);
    b.run(h, 4099);
    assert(!b.silent(4099));
    b.run(h, 4099);
    b.run(h, 512);
    assert(b.silent(512));

    for (unsigned i = 0; i < 128; ++i) assert(h.cc1(999, i) == TZDM_OK);
    assert(h.stage(voice, Host::Change::remap) == TZDM_OK);
    for (unsigned i = 0; i < 16; ++i) assert(h.key(10, i, 60, 0) == TZDM_OK);
    assert(h.key(0, 1, 61, 0) == TZDM_CAPACITY && h.muted());
    assert(h.target() == 2 && h.generation() == 2 && h.save() == reverse);
    b.run(h, 1);
    assert(h.resume() == TZDM_OK);
    assert(h.stage(voice) == TZDM_OK && h.target() == 4);
    b.run(h, 1);
    for (unsigned i = 0; i < 128; ++i) assert(h.automate(4, 1, i, 0.5) == TZDM_OK);
    assert(h.automate(4, 1, 0, 1) == TZDM_CAPACITY);
    for (unsigned i = 0; i < 128; ++i) assert(h.cc1(200, i) == TZDM_OK);
    b.run(h, 128, TZDM_CAPACITY);
    assert(h.muted() && b.silent(128) && h.save() == voice);
    assert(h.resume() == TZDM_OK);
    b.run(h, 512);
    assert(h.save() == voice && b.silent(512));
}

static void mapping(const std::string& voice, const std::string& reverse) {
    Block b;
    Host h(48000);
    assert(h.stage(voice) == TZDM_OK);
    b.run(h, 0);
    assert(!h.generation() && h.stage(reverse) == TZDM_BUSY);
    assert(h.automate(1, 0, 0, 1) == TZDM_INVALID && h.automate(1, 9, 0, 1) == TZDM_INVALID);
    assert(h.automate(1, UINT64_MAX, 0, 1) == TZDM_INVALID);
    for (double v : {std::nan(""), -0.01, 1.01}) assert(h.automate(1, 1, 0, v) == TZDM_INVALID);
    assert(h.automate(1, 1, 10, 1, 100) == TZDM_OK);
    assert(h.automate(1, 2, 90, 0.8) == TZDM_OK);
    b.run(h, 10);
    assert(h.save() == voice);
    b.run(h, 25);
    auto mid = h.save();
    assert(decode(mid, 8).plan.nodes[0].param[0] == 275);
    assert(h.stage(reverse, Host::Change::structure) == TZDM_OK);
    assert(h.save() == mid && h.automate(1, 1, 0, 0) == TZDM_STALE);
    b.run(h, 75);
    auto applied = decode(h.save(), 8);
    assert(applied.plan.nodes[5].param[0] == 440 && applied.plan.nodes[2].param[0] == 0.8);

    assert(h.automate(2, 2, 0, 0.1, 1024) == TZDM_OK);
    assert(h.automate(2, 2, 45, 1) == TZDM_OK);
    b.run(h, 16);
    auto removed = file("removed");
    assert(h.stage(removed, Host::Change::remap) == TZDM_OK);
    assert(h.automate(3, 2, 0, 1) == Host::orphan);
    assert(h.automate(3, 3, 0, 1) == Host::orphan);
    b.run(h, 128);
    auto rebound = file("rebound");
    assert(h.stage(rebound, Host::Change::remap) == TZDM_OK);
    b.run(h, 2048);
    assert(decode(h.save(), 8).plan.nodes[5].param[0] == 0.45); // no inherited ramp
    assert(h.automate(4, 2, 0, 0.9) == TZDM_OK);
    b.run(h, 1);
    assert(decode(h.save(), 8).plan.nodes[5].param[0] == 0.9);
    // Change an active target directly while it has queued events, without
    // going through an orphan first. A matching address alone cannot carry.
    assert(h.automate(4, 2, 10, 0) == TZDM_OK);
    assert(h.stage(voice, Host::Change::remap) == TZDM_OK);
    b.run(h, 128);
    assert(decode(h.save(), 8).plan.nodes[3].param[0] == 0.45);
    assert(h.automate(5, 2, 0, 1) == TZDM_OK);
    b.run(h, 1);
    const auto committed = h.save();
    assert(h.stage(reverse) == TZDM_OK);
    assert(h.automate(6, 2, 0, 0) == TZDM_OK);
    h.panic();
    assert(h.generation() == 5 && h.target() == 5 && h.save() == committed);
    assert(h.resume() == TZDM_OK);
    b.run(h, 64);
    assert(h.save() == committed);
    assert(h.stage(voice) == TZDM_OK);
    b.run(h, 1);
    assert(h.save() == voice && h.generation() == 7);
}

// Same candidate value as the committed base is still an edit when the
// caller started at save(). Keep the independent queued FOLD change.
static void editIntent(const std::string& voice, const std::string& reverse) {
    for (auto requested : {220, 221}) {
        Host h(48000);
        Block b;
        assert(h.stage(voice) == TZDM_OK && h.automate(1, 1, 0, 1) == TZDM_OK);
        b.run(h, 1);
        auto edited = h.save();
        const auto hz = edited.find("\"hz\":440");
        assert(hz != std::string::npos);
        edited.replace(hz + 5, 3, std::to_string(requested));
        assert(h.automate(1, 1, 5, 0) == TZDM_OK);
        assert(h.automate(1, 2, 5, 1) == TZDM_OK);
        assert(h.stage(edited, Host::Change::remap) == TZDM_OK);
        b.run(h, 1);
        assert(h.generation() == 2 && h.save() == edited);
        b.run(h, 5);
        auto plan = decode(h.save(), 2).plan;
        assert(plan.nodes[0].param[0] == requested && plan.nodes[3].param[0] == 1);
    }
    // Both a structural reorder of the old base and a reorder of the
    // current snapshot preserve 440 Hz until the exact queued sample.
    for (auto intent : {Host::Change::structure, Host::Change::remap}) {
        Host h(48000);
        Block b;
        assert(h.stage(voice) == TZDM_OK && h.automate(1, 1, 0, 1) == TZDM_OK);
        b.run(h, 1);
        assert(h.automate(1, 1, 5, 0) == TZDM_OK);
        auto reordered = intent == Host::Change::structure ? reverse : file("reverse-captured");
        assert(h.stage(reordered, intent) == TZDM_OK);
        b.run(h, 5);
        assert(h.generation() == 2 && decode(h.save(), 2).plan.nodes[5].param[0] == 440);
        b.run(h, 1);
        assert(decode(h.save(), 2).plan.nodes[5].param[0] == 55);
    }
    Host h(48000);
    Block b;
    assert(h.stage(voice) == TZDM_OK && h.automate(1, 1, 0, 1, 100) == TZDM_OK);
    b.run(h, 25);
    assert(decode(h.save(), 1).plan.nodes[0].param[0] == 275);
    assert(h.stage(voice, Host::Change::remap) == TZDM_OK);
    b.run(h, 100);
    assert(h.save() == voice); // explicit revert also ends an in-flight ramp
}

// The pane owns a read-only snapshot. Destroy it between every callback,
// while an independent free oscillator, a voice and both controls run.
struct Pane {
    std::string snapshot;
    explicit Pane(const Host& h) : snapshot(h.save()) {}
};

static void lifecycle(const std::string& voice) {
    const auto loop = file("loop");
    Host a(48000), b(44100), controlA(48000), controlB(44100);
    Block x, y;
    for (auto* h : {&a, &controlA}) {
        assert(h->stage(voice) == TZDM_OK && h->key(0, 0, 60, 100) == TZDM_OK);
        assert(h->automate(1, 8, 23, 0.6, 5000) == TZDM_OK);
    }
    for (auto* h : {&b, &controlB}) {
        assert(h->stage(loop) == TZDM_OK);
        assert(h->automate(1, 1, 0, 1) == Host::unassigned);
    }
    for (int i = 0; i < 100; ++i) {
        unsigned n = 16 + i;
        x.run(a, n); y.run(controlA, n); x.same(y, n);
        if (i > 3) assert(!x.silent(n));
        { Pane view(a); assert(view.snapshot == controlA.save()); }
        if (i == 50) {
            auto saved = a.save();
            for (auto& bad : {std::string("{"), file("invalid"), file("stale")}) {
                try { a.stage(bad); assert(false); } catch (const Error&) {}
                assert(a.save() == saved && a.generation() == 1);
            }
            assert(a.stage(file("branch")) == Host::wrongMode);
        }
        x.run(b, n); y.run(controlB, n); x.same(y, n);
        assert(!x.silent(n) && b.save() == loop);
    }
    auto saved = a.save();
    Host restored(48000);
    assert(restored.stage(saved) == TZDM_OK);
    x.run(restored, 512);
    assert(x.silent(512) && restored.save() == saved);
    assert(a.stage(saved) == TZDM_OK);
    x.run(a, 512);
    assert(x.silent(512) && a.save() == saved); // identical IDs, fresh state
    assert(a.key(0, 1, 72, 100) == TZDM_OK);
    x.run(a, 512);
    assert(!x.silent(512));
    a.panic();
    x.run(a, 512);
    assert(x.silent(512) && a.key(0, 0, 60, 1) == TZDM_MUTED);
    assert(a.resume() == TZDM_OK);
    x.run(a, 4099);
    assert(x.silent(4099));
    assert(a.key(0, 0, 72, 100) == TZDM_OK);
    x.run(a, 128);
    try { a.rebuild(7999); assert(false); } catch (const Error& error) { assert(error.code == "RANGE"); }
    assert(a.save() == saved && !a.muted());
    auto rebuilt = a.rebuild(96000);
    assert(rebuilt->muted() && rebuilt->resume() == TZDM_BUSY);
    x.run(*rebuilt, 128);
    assert(x.silent(128) && rebuilt->save() == saved && rebuilt->resume() == TZDM_OK);
    x.run(*rebuilt, 4099);
    assert(x.silent(4099));
    Host fresh(96000);
    assert(fresh.stage(saved) == TZDM_OK);
    y.run(fresh, 4099);
    y.run(fresh, 128);
    for (auto* h : {rebuilt.get(), &fresh}) assert(h->key(0, 0, 72, 100) == TZDM_OK);
    x.run(*rebuilt, 4099); y.run(fresh, 4099); x.same(y, 4099);
    assert(!x.silent(4099));
    x.run(b, 4099); y.run(controlB, 4099); x.same(y, 4099);
}

static void trace(const std::string& name, unsigned rate, unsigned frames, int scenario) {
    auto bytes = file(name);
    auto d = decode(bytes, 1);
    Host h(rate, d.legacy() ? Host::Mode::legacyPlayback : Host::Mode::physical);
    assert(h.stage(bytes) == TZDM_OK);
    if (scenario == 1) {
        assert(h.key(rate * 120 / 1000, 0, 60, 100) == TZDM_OK);
        assert(h.key(rate / 4, 0, 60, 0) == TZDM_OK);
    } else if (scenario == 2) {
        assert(h.key(0, 0, 60, 100) == TZDM_OK);
        assert(h.key(6901, 0, 60, 0) == TZDM_OK);
        for (unsigned i = 1; i <= 8; ++i)
            assert(h.automate(1, i, i * 31, i / 10.0, 2300 + i * 23) == TZDM_OK);
        assert(h.automate(1, 8, 3000, 0) == TZDM_OK);
        assert(h.automate(1, 8, 3000, 0.5, 5000) == TZDM_OK);
    }
    Block b;
    unsigned i = 0;
    constexpr unsigned blocks[] = {0, 1, 16, 64, 128, 192, 257, 512, 2048, 4099};
    while (frames) {
        unsigned n = std::min(frames, blocks[i++ % 10]);
        b.run(h, n);
        std::cout.write(reinterpret_cast<const char*>(b.raw), n * sizeof(double));
        std::cout.write(reinterpret_cast<const char*>(b.left), n * sizeof(float));
        frames -= n;
    }
    std::cout << h.save();
}

int main(int argc, char** argv) {
    if (argc == 5) {
        trace(argv[1], std::stoul(argv[2]), std::stoul(argv[3]), std::stoi(argv[4]));
        return 0;
    }
#ifdef TZDM_GUARD_ALLOCATIONS
    const auto before = allocations, freed = releases;
    { Host instance(48000); } // exercise the engine's nothrow allocation
    assert(allocations > before && allocations - before == releases - freed);
    std::cout << "C++ render allocation guard active\n";
#endif
    const auto voice = file("voice"), reverse = file("reverse");
    probes(voice, reverse);
    pressure(voice, reverse);
    mapping(voice, reverse);
    editIntent(voice, reverse);
    lifecycle(voice);
    std::cout << "PASS C ABI, preview/cancel, probes, queue 128+16, remap, orphan, panic, "
                 "two instances, 100 pane cycles, restore and rate rebuild\n";
}
