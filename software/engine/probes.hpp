// Included after Bank. Select once per generation, then read only gathered
// inputs and published outputs. No second DSP step or extra graph connection.
static_assert(sizeof(tzdm_reading) == 40);

bool threshold(Index model, Index slot) {
#ifdef TZDM_WIDE_RECEIVERS
    if (model == TZDM_OSC3) return slot == 4;
    if (model == TZDM_AR3) return slot == 1;
#endif
    (void)slot;
    return model == TZDM_ASR;
}

#ifdef TZDM_VOICE
bool high(const Bank& bank, Index node) {
    const auto* state = bank.state[node].voice;
#ifdef TZDM_WIDE_RECEIVERS
    const Index model = bank.plan.nodes[node].model;
    if (receiver(model)) return receiver_high(state, model);
#endif
    return voice_high(state);
}
#endif

struct ProbeSet {
    struct Tap {
        Index address, node, slot, flags;
    };
    Index scratch[TZDM_PROBES]{};
    Tap taps[TZDM_PROBES]{};
    tzdm_reading data[TZDM_PROBES]{};
    Index count = 0;

    int select(const Plan& plan, const Index* addresses, Index size) {
        if (size > TZDM_PROBES) return TZDM_CAPACITY;
        if (size && !addresses) return TZDM_INVALID;
        Tap next[TZDM_PROBES]{};
        for (Index i = 0; i < size; ++i) {
            const Index a = addresses[i];
            for (Index j = 0; j < i; ++j)
                if (a == next[j].address) return TZDM_INVALID;
            auto& tap = next[i];
            tap.address = a;
#ifdef TZDM_WIDE
            const auto port = plan.port(a);
            if (port == Port::invalid) return TZDM_INVALID;
            if (plan.peer[a]) tap.flags |= TZDM_CONNECTED;
            if (port == Port::contact) {
                const Index g = plan.contactGroup(a);
                if (!plan.nodes[g / 4].input[g % 4]) tap.flags |= TZDM_FLOATING;
            } else if (port == Port::in) {
                tap.node = (a - TZDM_INPUT_BASE) / TZDM_WIDE_INPUTS;
                tap.slot = (a - TZDM_INPUT_BASE) % TZDM_WIDE_INPUTS;
                const auto& n = plan.nodes[tap.node];
#else
            if (a >= TZDM_INPUT_BASE) {
                tap.node = (a - TZDM_INPUT_BASE) / 3;
                tap.slot = (a - TZDM_INPUT_BASE) % 3;
                if (tap.node >= plan.count) return TZDM_INVALID;
                const auto& n = plan.nodes[tap.node];
                if (!inputSlot(n.model, tap.slot)) return TZDM_INVALID;
#endif
                if (n.input[tap.slot]) tap.flags |= TZDM_CONNECTED;
                else if (n.model == TZDM_MULT && tap.slot == 1) tap.flags |= TZDM_NORMAL_A;
                else tap.flags |= TZDM_NORMAL_ZERO;
                if (threshold(n.model, tap.slot)) tap.flags |= TZDM_THRESHOLD;
            }
#ifndef TZDM_WIDE
            else {
                if (!a || (a < TZDM_PITCH && !output(plan, a))) return TZDM_INVALID;
                for (Index n = 0; n < plan.count; ++n)
                    for (Index cable : plan.nodes[n].input)
                        if (cable == a) tap.flags |= TZDM_CONNECTED;
            }
#endif
        }
        for (Index i = 0; i < size; ++i) taps[i] = next[i];
        count = size;
        clear();
        return TZDM_OK;
    }

    void clear() {
        for (auto& reading : data) reading = {};
    }

    void sample(const Bank& bank, const Adapter& adapter, uint64_t first, Index offset) {
        for (Index i = 0; i < count; ++i) {
            const auto& t = taps[i];
            auto& r = data[i];
            r.flags = t.flags;
            double v;
#ifdef TZDM_WIDE
            if (t.address >= TZDM_CONTACT_BASE) v = bank.read(t.address);
            else
#endif
            if (t.address < TZDM_PITCH) v = bank.read(t.address);
            else if (t.address <= TZDM_CC1) v = adapter.previous[t.address - TZDM_PITCH];
            else {
                // IN is the delayed driver before receiver limiting. For an open
                // B jack use the actual normal after the multiple's A limit.
                v = t.flags & TZDM_NORMAL_A ? bank.state[t.node].previous[3]
                                             : bank.in[t.node][t.slot].volts;
#ifdef TZDM_VOICE
                if ((t.flags & TZDM_THRESHOLD) && high(bank, t.node))
                    r.flags |= TZDM_HIGH;
#endif
            }
            if (!offset) {
                r.frame = first;
                r.minimum = r.maximum = v;
            }
            if (v < r.minimum) r.minimum = v;
            if (v > r.maximum) r.maximum = v;
            r.last = v;
            r.frames = offset + 1;
        }
    }
};
