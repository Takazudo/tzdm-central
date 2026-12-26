// Stage-time dependencies. Each processor has one group of mutually dependent
// outputs, except B-MULT whose two banks can have independent histories.
using Mask = uint64_t;
static_assert(2 * TZDM_NODES <= 64);
constexpr Mask bit(Index group) { return Mask{1} << group; }
constexpr Index group(Index node, Index bank = 0) { return 2 * node + bank; }

Index sourceGroup(const tzdm_plan& plan, Index address) {
    const Index node = (address - 1) / 8;
    const bool bankB = plan.nodes[node].model == TZDM_MULT && (address - 1) % 8 >= 3;
    return group(node, bankB);
}

Index driver(const tzdm_node& node, Index port) {
    // The B normal copies the A input, without an additional sample of delay.
    if (node.model == TZDM_MULT && port == 1 && !node.input[1]) return node.input[0];
    return node.input[port];
}

bool sameDriver(Index now, Index before, Index oldStride, const Index* survivor) {
    if (!now || !before || now >= TZDM_PITCH || before >= TZDM_PITCH) return now == before;
    return survivor[(now - 1) / 8] == (before - 1) / oldStride &&
           (now - 1) % 8 == (before - 1) % oldStride;
}

struct Topology {
    Mask driven = 0;   // adapter destinations and their downstream outputs
    Mask required = 0; // also includes all inputs contributing to those outputs
    Mask restart = 0;  // surviving groups that cannot inherit their history

    bool prepare(const tzdm_plan& plan, const tzdm_plan& old, const Topology& prior,
                 const Index* survivor) {
        *this = {};
        Mask dependencies[2 * TZDM_NODES]{};
        Mask direct = 0, changed = 0, retained = 0, inherited = 0;
        for (Index i = 0; i < plan.count; ++i) {
            const auto& node = plan.nodes[i];
            const Index j = survivor[i];
            const Index banks = node.model == TZDM_MULT ? 2 : 1;
            for (Index bank = 0; bank < banks; ++bank) {
                const Index g = group(i, bank);
                if (j != absent && (prior.driven & bit(group(j, bank)))) inherited |= bit(g);
                if (plan.abi != TZDM_ABI2) continue;
                bool same = j != absent;
                for (Index p = 0; p < 3; ++p) {
                    if (banks == 2 && p != bank) continue;
                    const Index a = driver(node, p);
                    if (a >= TZDM_PITCH) direct |= bit(g);
                    else if (a) dependencies[g] |= bit(sourceGroup(plan, a));
                    if (same) {
                        const auto& previous = old.nodes[j];
                        same = bool(node.input[p]) == bool(previous.input[p]) &&
                               sameDriver(a, driver(previous, p), stride(old.abi), survivor);
                    }
                }
                if (same) retained |= bit(group(j, bank));
                else changed |= bit(g);
            }
        }
        if (plan.abi != TZDM_ABI2) {
            restart = inherited;
            return false;
        }

        // Transitive closure over at most 64 groups. Leave the diagonal empty
        // initially so self-reachability identifies real feedback cycles.
        const Index count = 2 * plan.count;
        for (Index k = 0; k < count; ++k)
            for (Index i = 0; i < count; ++i)
                if (dependencies[i] & bit(k)) dependencies[i] |= dependencies[k];

        driven = direct;
        for (Index i = 0; i < count; ++i) {
            const Mask inputs = dependencies[i];
            if (inputs & direct) driven |= bit(i);
            if (driven & bit(i)) required |= bit(i) | inputs;
            // A new or rewired loop must not be seeded by any member's old
            // sample or internal state, even if that member was independent.
            if ((inputs & bit(i)) && (inputs & changed)) restart |= bit(i);
        }

        // retained is in old plan order, direct and changed in new plan order.
        const bool compatible = old.abi == TZDM_ABI2 && !(prior.required & ~retained) &&
                                !(direct & changed);
        if (!compatible) restart |= inherited;
        return compatible;
    }
};
