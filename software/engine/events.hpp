// Internal to engine.cpp. One timeline for controls and the transient source.
enum class Kind { control, key, cc1 };

struct Event {
    Index offset;
    Kind kind;
    Index node, slot; // for key events these are owner and note
    double value;

    bool off() const { return kind == Kind::key && value == 0; }
};

struct Timeline {
    Event queue[TZDM_EVENTS + TZDM_OFF_RESERVE];
    Index count = 0;

    bool add(Event event) {
        if (count >= (event.off() ? TZDM_EVENTS + TZDM_OFF_RESERVE : TZDM_EVENTS)) return false;
        Index i = count++;
        while (i && queue[i - 1].offset > event.offset) {
            queue[i] = queue[i - 1];
            --i;
        }
        queue[i] = event;
        return true;
    }

    // Compact in submission order for ties. An accepted control keeps its
    // place even when later key-ups have filled the release reserve. Passing
    // no map preserves tzdm_stage's original superseding-control semantics.
    void retain(bool adapter, const Index* remap) {
        Index keep = 0;
        for (Index i = 0; i < count; ++i) {
            auto event = queue[i];
            if (event.kind == Kind::control) {
                if (!remap || remap[event.node] == absent) continue;
                event.node = remap[event.node];
            } else if (!adapter) continue;
            queue[keep++] = event;
        }
        count = keep;
    }

    void advance(Index consumed, Index frames, bool muted) {
        Index keep = 0;
        for (Index i = consumed; i < count; ++i) {
            auto event = queue[i];
            if (muted && !event.off()) continue;
            event.offset -= frames;
            queue[keep++] = event;
        }
        count = keep;
    }
};

struct Adapter {
    // Intrusive last-note list indexed by (owner, note). Zero is the sentinel.
    // Removal, retrigger suppression and fallback are constant time.
    struct Key {
        uint16_t older, newer;
        uint8_t velocity;
    };
    Key keys[1 + TZDM_OWNERS * 128]{};
    uint16_t top = 0;
    double pitch = 0, cc = 0;
    double previous[4]{};

    void apply(const Event& event) {
        if (event.kind == Kind::cc1) {
            cc = event.value * 5 / 127;
            return;
        }
        const uint16_t id = uint16_t(1 + event.node * 128 + event.slot);
        auto& key = keys[id];
        if (event.off()) {
            if (!key.velocity) return;
            if (key.newer) keys[key.newer].older = key.older;
            else top = key.older;
            if (key.older) keys[key.older].newer = key.newer;
            key = {};
        } else {
            if (key.velocity) return;
            key = {top, 0, uint8_t(event.value)};
            if (top) keys[top].newer = id;
            top = id;
        }
        if (top) pitch = ((top - 1) % 128 - 60) / 12.0;
    }

    // Publish after gather, just like a module output. Final pitch holds while
    // gate and velocity return to zero. CC1 is independent of the key list.
    void publish() {
        previous[0] = pitch;
        previous[1] = top ? 5 : 0;
        previous[2] = keys[top].velocity * 5.0 / 127;
        previous[3] = cc;
    }
};
