"""The arithmetic behind the claims. Worst corners, not averages."""
from itertools import product
from math import log, pi, sqrt

from .notes import HYST, Keeper

REF, FULL, K = 5., 2.5, 10
RF, RB, RG = 3.01, 51., 2.
GAIN = 1 + RF / RG + RF / RB
LIFT = REF * RF / RB
TRACK = REF * 30 / 50
CENT = 1 / 1200


def note_out(d, rf=RF, rb=RB, g1=1., g2=1., ref=REF):
    return d * (1 + rf / (g1 + g2) + rf / rb) - ref * rf / rb


def ratio_drift(volts, ppm=25, kelvin=K):
    """Largest change of OUT when every resistor drifts to its own limit."""
    d = (volts + LIFT) / GAIN
    e = ppm * kelvin * 1e-6
    return max(abs(note_out(d, *(r * (1 + s * e) for r, s in zip((RF, RB, 1., 1.), corner))) - volts)
               for corner in product((-1, 1), repeat=4))


def pitch_errors():
    """Everything left after a two-point calibration at 0 V and 5 V, in cents at 5 V."""
    lsb = FULL * GAIN / 65536
    return [
        ("Four output resistors, 25 ppm/K each", ratio_drift(5) / CENT),
        ("DAC reference, 5 ppm/K", 5e-6 * K * (5 + LIFT) / CENT),
        ("REF5050 in the offset arm, 8 ppm/K", 8e-6 * K * LIFT / CENT),
        ("DAC offset drift, 2 µV/K typical", 2e-6 * K * GAIN / CENT),
        ("DAC gain drift, 1 ppm/K typical", 1e-6 * K * (5 + LIFT) / CENT),
        ("Two OPA4197, 2.5 µV/K", 2.5e-6 * K * (GAIN + 1) / CENT),
        ("DAC linearity, 1 LSB at the note and 1 LSB from the end points", 2 * lsb / CENT),
        ("Rounding, half an LSB", lsb / 2 / CENT),
        ("Calibration meter, 0.1 mV", 1e-4 / CENT),
    ]


def pitch_total():
    return sum(v for _, v in pitch_errors())


def border_margin():
    """What the processor converter may be wrong before a neighbour semitone sounds."""
    return 50 - HYST


def adc_noise():
    """9 effective bits as RMS error at the jack, in cents."""
    return 3.208 / 2**9 / sqrt(12) * 2 / CENT


def sar_step():
    share = (1 / 100) / (1 / 100 + 2 / 51)
    return REF / 65536 / share


def sar_span(v):
    g = 1 / 100 + 2 / 51
    return (v / 100 + REF / 51) / g


def signed(v):
    return (v / 20 + REF / 20) / (2 / 20 + 1 / 14.7)


def fade_corner(split, f):
    return 1 / (1 + (f / split) ** 2)


def settle_half(split):
    """Time until a two-pole low-pass has gone half the way, in ms. (1+x)·e^−x = 0.5."""
    return 1.67835 / (2 * pi * split) * 1000


def keeper_steps(split=2, step=200):
    k = Keeper(split, 0)
    for _ in range(2000):
        k.sample(2400)
    first = None
    for n in range(200):
        y = k.sample(2400 + step)[0]
        if first is None and abs(y - 2400) > 50:
            first = n / 10
    return first


__all__ = [n for n in dir() if n[0] != "_" and n not in ("product", "log")]
