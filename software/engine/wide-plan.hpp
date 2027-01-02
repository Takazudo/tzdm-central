// Internal ABI 3 lowering. Only checked, oriented routes reach the renderer.
static_assert(sizeof(tzdm_wide_node) == 152 && sizeof(tzdm_wide_plan) == 5408);
constexpr Index playbackAbi = TZDM_ABI3;
using Scratch = tzdm_wide_plan;
constexpr Index groups = 4 * TZDM_NODES;
constexpr Index lastContact = TZDM_CONTACT_BASE + 8 * TZDM_NODES - 1;
constexpr Index group(Index node, Index bank = 0) { return 4 * node + bank; }

#ifdef TZDM_WIDE_FIXTURES
// Private routing fixtures. No real module code or public binding.
constexpr Index fixtureFeature = 1;
constexpr Index quartet = 0xf002, dual = 0xf003, observer = 0xf004;
#else
constexpr Index fixtureFeature = 0;
#endif
#ifdef TZDM_WIDE_RECEIVERS
constexpr Index receiverFeature = TZDM_FEATURE_RECEIVERS;
#else
constexpr Index receiverFeature = 0;
#endif
constexpr Index supportedFeatures = fixtureFeature | receiverFeature;

struct Shape {
    Index inputs, outputs; // slot masks, never high-water marks
    Index banks, width;    // interchangeable contacts within one conductor
};

Shape shape(Index model) {
#ifdef TZDM_WIDE_FIXTURES
    if (model == sparse) return {0x801, 0x81, 0, 0};
    if (model == quartet) return {0, 0, 1, 4};
    if (model == dual) return {0, 0, 2, 4};
    if (model == observer) return {0, 0, 4, 2};
#endif
#ifdef TZDM_WIDE_RECEIVERS
    // Slots of contracts/receivers.mjs. A hole is never a socket.
    if (model == TZDM_OSC3) return {0x1e, 0xf, 0, 0};
    if (model == TZDM_AR3) return {0xe, 1, 0, 0};
    if (model == TZDM_VCF2) return {0xf, 3, 0, 0};
    if (model == TZDM_MIX42) return {0x1ff, 1, 0, 0};
#endif
    if (!model || model > TZDM_MIX4) return {};
    Index inputs = 0;
    for (Index i = 0; i < 3; ++i)
        if (inputSlot(model, i)) inputs |= 1u << i;
    return {inputs, (1u << outputs(TZDM_ABI2, model)) - 1, 0, 0};
}

// An image may hold only the models of the features it declares.
Index required(Index model) {
    if (model <= TZDM_MIX4) return 0;
    return receiver(model) ? receiverFeature : fixtureFeature;
}

struct Node {
    char id[TZDM_ID];
    Index model;
    Index input[TZDM_WIDE_INPUTS];
    double param[TZDM_WIDE_PARAMS];
    Shape ports;
    Index inlet[4]; // receiving contact per driven passive bank
};

enum class Port { invalid, out, test, in, contact };

struct Plan {
    Index abi, generation, count, monitor;
    Node nodes[TZDM_NODES];
    Index peer[lastContact + 1];
    struct Route { Index source, node, slot; };
    Route routes[TZDM_CABLES];
    Index used;

    Port port(Index address) const {
        if (!address || address > lastContact) return Port::invalid;
        if (address >= TZDM_CONTACT_BASE) {
            const Index a = address - TZDM_CONTACT_BASE;
            if (a / 8 >= count) return Port::invalid;
            const auto& p = nodes[a / 8].ports;
            return a % 8 < p.banks * p.width ? Port::contact : Port::invalid;
        }
        if (address >= TZDM_INPUT_BASE) {
            const Index a = address - TZDM_INPUT_BASE;
            const Index n = a / TZDM_WIDE_INPUTS;
            return n < count && (nodes[n].ports.inputs & (1u << (a % TZDM_WIDE_INPUTS)))
                ? Port::in : Port::invalid;
        }
        if (address >= TZDM_PITCH) return Port::test;
        const Index a = address - 1;
        return a / 8 < count && (nodes[a / 8].ports.outputs & (1u << (a % 8)))
            ? Port::out : Port::invalid;
    }

    Index contactGroup(Index address) const {
        const Index a = address - TZDM_CONTACT_BASE;
        return group(a / 8, (a % 8) / nodes[a / 8].ports.width);
    }

    Index sourceGroup(Index address) const {
        if (address >= TZDM_CONTACT_BASE) return contactGroup(address);
        const Index n = (address - 1) / 8;
        return group(n, nodes[n].model == TZDM_MULT && (address - 1) % 8 >= 3);
    }

    void route(Index from, Index to) {
        const bool passive = to >= TZDM_CONTACT_BASE;
        const Index g = passive ? contactGroup(to) : 0;
        const Index n = passive ? g / 4 : (to - TZDM_INPUT_BASE) / TZDM_WIDE_INPUTS;
        const Index slot = passive ? g % 4 : (to - TZDM_INPUT_BASE) % TZDM_WIDE_INPUTS;
        if (passive) nodes[n].inlet[slot] = to;
        nodes[n].input[slot] = from;
        routes[used++] = {from, n, slot};
    }
};

bool zeroBytes(const void* data, Index bytes) {
    const auto* p = static_cast<const unsigned char*>(data);
    for (Index i = 0; i < bytes; ++i) if (p[i]) return false;
    return true;
}

// First validate physical occupancy, even for unused and floating contacts.
// Merge passive banks into a forest. Never attempt to resolve two drivers
// by edge order, and never route a contact through an implicit fan-out.
int wire(Plan& plan, const Scratch& image) {
    Index component[groups];
    for (Index g = 0; g < groups; ++g) component[g] = g;
    for (Index i = 0; i < image.cables; ++i) {
        const auto [a, b] = image.edges[i];
        const Port x = plan.port(a), y = plan.port(b);
        if (x == Port::invalid || y == Port::invalid || a == b || plan.peer[a] || plan.peer[b])
            return TZDM_INVALID;
        if (x == Port::contact && y == Port::contact) {
            const Index u = component[plan.contactGroup(a)], v = component[plan.contactGroup(b)];
            if (u == v) return TZDM_INVALID;
            for (auto& c : component) if (c == v) c = u;
        } else if (x != Port::contact && y != Port::contact && (x == Port::in) == (y == Port::in))
            return TZDM_INVALID;
        plan.peer[a] = b;
        plan.peer[b] = a;
    }

    bool powered[groups]{}, reached[groups]{};
    for (Index a = 1; a <= TZDM_CC1; ++a) {
        const Index b = plan.peer[a];
        if (!b) continue;
        if (b >= TZDM_CONTACT_BASE) {
            const Index g = plan.contactGroup(b);
            if (powered[component[g]]) return TZDM_INVALID;
            powered[component[g]] = reached[g] = true;
        }
        plan.route(a, b);
    }
    // Each successful pass orients at least one previously unreached bank.
    // A floating bank stays zero. Its loads still have a physical plug.
    for (Index pass = 0; pass < image.cables; ++pass) {
        bool progress = false;
        for (Index i = 0; i < image.cables; ++i) {
            const auto [a, b] = image.edges[i];
            if (a < TZDM_CONTACT_BASE || b < TZDM_CONTACT_BASE) continue;
            const Index u = plan.contactGroup(a), v = plan.contactGroup(b);
            if (reached[u] == reached[v]) continue;
            if (reached[u]) plan.route(a, b);
            else plan.route(b, a);
            reached[u] = reached[v] = progress = true;
        }
        if (!progress) break;
    }
    for (Index a = TZDM_INPUT_BASE; a < TZDM_CONTACT_BASE; ++a)
        if (plan.peer[a] >= TZDM_CONTACT_BASE) plan.route(plan.peer[a], a);
    return TZDM_OK;
}

int decode(Plan& plan, const void* image, Index bytes) {
    if (!image || bytes != sizeof(Scratch)) return TZDM_INVALID;
#ifdef __wasm__
    // Reject a truncated span at the end of linear memory before copying.
    if (reinterpret_cast<uintptr_t>(image) > __builtin_wasm_memory_size(0) * 65536u - bytes)
        return TZDM_INVALID;
#endif
    Scratch src;
    __builtin_memcpy(&src, image, sizeof src); // permit unaligned input
    if (src.abi != playbackAbi || src.bytes != bytes || !src.generation ||
        (src.features & ~supportedFeatures) || src.reserved) return TZDM_INVALID;
    if (src.count > TZDM_NODES || src.cables > TZDM_CABLES) return TZDM_CAPACITY;
    if (!zeroBytes(src.nodes + src.count, (TZDM_NODES - src.count) * sizeof(src.nodes[0])) ||
        !zeroBytes(src.edges + src.cables, (TZDM_CABLES - src.cables) * sizeof(tzdm_cable)))
        return TZDM_INVALID;

    plan.abi = src.abi;
    plan.generation = src.generation;
    plan.count = src.count;
    plan.monitor = src.monitor;
    for (Index i = 0; i < src.count; ++i) {
        const auto& s = src.nodes[i];
        auto& n = plan.nodes[i];
        n.model = s.model;
        n.ports = shape(s.model);
        if (!identifier(s.id) || s.reserved || (!n.ports.outputs && !n.ports.banks) ||
            (required(s.model) & ~src.features)) return TZDM_INVALID;
        __builtin_memcpy(n.id, s.id, TZDM_ID);
        for (Index j = 0; j < i; ++j)
            if (sameId(n, plan.nodes[j])) return TZDM_INVALID;
        for (Index p = 0; p < TZDM_WIDE_PARAMS; ++p) {
            const auto* range = parameter(n.model, p);
            if (range ? !accepts(n.model, p, s.param[p]) : !zeroBytes(&s.param[p], sizeof(double)))
                return TZDM_INVALID;
            n.param[p] = s.param[p];
        }
    }
    if (src.monitor && plan.port(src.monitor) != Port::out) return TZDM_INVALID;
    return wire(plan, src);
}
