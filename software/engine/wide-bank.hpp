// Two machine words cover all 32 x 4 independent histories. The diagonal
// starts empty, so a path back to the same group identifies feedback.
struct Mask {
    uint64_t word[2]{};
    void add(Index g) { word[g / 64] |= uint64_t{1} << (g % 64); }
    bool has(Index g) const { return (word[g / 64] >> (g % 64)) & 1; }
    void merge(Mask other) {
        word[0] |= other.word[0];
        word[1] |= other.word[1];
    }
    bool intersects(Mask other) const {
        return (word[0] & other.word[0]) || (word[1] & other.word[1]);
    }
    bool includes(Mask other) const {
        return !(~word[0] & other.word[0]) && !(~word[1] & other.word[1]);
    }
    explicit operator bool() const { return word[0] || word[1]; }
};

bool sameSource(Index a, Index b, const Index* survivor) {
    if (!a || !b) return a == b;
    if (a >= TZDM_CONTACT_BASE && b >= TZDM_CONTACT_BASE) {
        a -= TZDM_CONTACT_BASE;
        b -= TZDM_CONTACT_BASE;
        return survivor[a / 8] == b / 8 && a % 8 == b % 8;
    }
    if (a >= TZDM_PITCH || b >= TZDM_PITCH) return a == b;
    return survivor[(a - 1) / 8] == (b - 1) / 8 && (a - 1) % 8 == (b - 1) % 8;
}

Index driver(const Node& node, Index port) {
    if (node.model == TZDM_MULT && port == 1 && !node.input[1]) return node.input[0];
    return node.input[port];
}

struct Topology {
    Mask driven, required, restart;

    bool prepare(const Plan& plan, const Plan& old, const Topology& prior, const Index* survivor) {
        *this = {};
        Mask dependencies[groups], direct, changed, retained, inherited, passive;
        for (Index i = 0; i < plan.count; ++i) {
            const Node& n = plan.nodes[i];
            const Index j = survivor[i];
            const Index banks = n.ports.banks ? n.ports.banks : (n.model == TZDM_MULT ? 2 : 1);
            for (Index bank = 0; bank < banks; ++bank) {
                const Index g = group(i, bank);
                bool same = j != absent;
                if (same && prior.driven.has(group(j, bank))) inherited.add(g);
                if (n.ports.banks) {
                    passive.add(g);
                    // The other end of a conductor can be moved to a different
                    // inlet without changing the upstream node or driver.
                    if (same && n.inlet[bank] % 8 != old.nodes[j].inlet[bank] % 8) same = false;
                }
                const bool independent = n.ports.banks || n.model == TZDM_MULT;
                for (Index p = 0; p < TZDM_WIDE_INPUTS; ++p) {
                    if (independent && p != bank) continue;
                    const Index a = driver(n, p);
                    if (a >= TZDM_PITCH && a <= TZDM_CC1) direct.add(g);
                    else if (a) dependencies[g].add(plan.sourceGroup(a));
                    if (same) {
                        const Node& before = old.nodes[j];
                        same = bool(n.input[p]) == bool(before.input[p]) &&
                               sameSource(a, driver(before, p), survivor);
                    }
                }
                if (same) retained.add(group(j, bank));
                else changed.add(g);
            }
        }
        const Index count = 4 * plan.count;
        for (Index k = 0; k < count; ++k)
            for (Index i = 0; i < count; ++i)
                if (dependencies[i].has(k)) dependencies[i].merge(dependencies[k]);

        driven = direct;
        for (Index i = 0; i < count; ++i) {
            const Mask inputs = dependencies[i];
            if (inputs.intersects(direct)) driven.add(i);
            if (driven.has(i)) {
                required.add(i);
                required.merge(inputs);
            }
            if (inputs.has(i) && inputs.intersects(changed)) restart.add(i);
            // A newly floating bank must not leak the old driven sample.
            if (passive.has(i) && (changed.has(i) || inputs.intersects(changed))) restart.add(i);
        }
        const bool compatible = old.abi == playbackAbi && retained.includes(prior.required) &&
                                !direct.intersects(changed);
        if (!compatible) restart.merge(inherited);
        return compatible;
    }
};

struct Bank {
    Plan plan{};
    State state[TZDM_NODES];
    Input in[TZDM_NODES][TZDM_WIDE_INPUTS]{};
    Topology topology{};

    void clear(Index i, Mask mask, double rate) {
        const auto& n = plan.nodes[i];
        if (n.ports.banks) {
            for (Index b = 0; b < n.ports.banks; ++b)
                if (mask.has(group(i, b))) state[i].previous[b] = 0;
        } else if (n.model == TZDM_MULT) {
            for (Index b = 0; b < 2; ++b)
                if (mask.has(group(i, b)))
                    for (Index k = 0; k < 3; ++k) state[i].previous[3 * b + k] = 0;
        } else if (mask.has(group(i))) state[i] = State(rate, n.model);
    }

    double read(Index address) const {
        if (address >= TZDM_CONTACT_BASE) {
            const Index g = plan.contactGroup(address);
            return state[g / 4].previous[g % 4];
        }
        return state[(address - 1) / 8].previous[(address - 1) % 8];
    }

    double sample(Adapter& adapter) {
        // Read the entire previous frame before publishing anything. A
        // conductor has no latency of its own. Each physical cable costs one.
        for (Index i = 0; i < plan.used; ++i) {
            const auto [a, node, slot] = plan.routes[i];
            in[node][slot] = {true, a >= TZDM_PITCH && a <= TZDM_CC1
                ? adapter.previous[a - TZDM_PITCH] : read(a)};
        }
        for (Index i = 0; i < plan.count; ++i) {
            const auto& n = plan.nodes[i];
            auto* out = state[i].previous;
            if (n.ports.banks) {
                for (Index b = 0; b < n.ports.banks; ++b) out[b] = in[i][b].volts;
            }
#ifdef TZDM_WIDE_FIXTURES
            else if (n.model == sparse) {
                out[0] = in[i][0].volts;
                out[7] = in[i][11].connected ? in[i][11].volts : n.param[11];
            }
#endif
            else state[i].process(n, in[i], out);
        }
        adapter.publish();
        return plan.monitor ? read(plan.monitor) : 0;
    }
};
