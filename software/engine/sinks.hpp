// Compiled only in the instrumented tests. No extra playable models or ports.
constexpr Index stimulus = 10, through = 11, gate = 12;

struct GateSink {
    bool high = false;

    // Synthetic TRIG thresholds from signals/jacks/tzdm-sh.json, in volts.
    double edge(double volts) {
        if (volts <= 1.2) high = false;
        if (high || volts < 2) return 0;
        high = true;
        return 5;
    }
};
