"""Fusion decoder: the 2.1 and 2.3 decoders stay reproducible, the default still finds the beats, and 2.4 finds more
beats in a fast stretch than 2.3.

    python tests/test_decoder.py
"""
import hashlib

import numpy as np

import tenhz
from tenhz import fusion
from test_recover import _ecg, _hit_rate

GOLDEN_2_1 = "df03eb514f69234805f0fbbe559d8907082d2c3b853bacc32e24f308355bb02a"   # tenhz 2.1.1 fusion, same signal
GOLDEN_2_3 = "22f6d7277dd4234e377a516e6c7627f4c0ee68be5b187cff56cb1be1a7e14913"   # tenhz 2.3.1 fusion, _fast_signal


def _signal():
    x, beats, t = _ecg(fs=250, minutes=10, seed=3)
    rng = np.random.default_rng(7)
    return x + 0.15 * np.sin(2 * np.pi * 0.3 * t) + 0.08 * rng.standard_normal(len(x)), beats


def test_fusion_2_1_reproduced():
    x, _ = _signal()
    loc = fusion.run_chain(x, 250, params=fusion.FUSION_2_1).astype(np.int64)
    assert len(loc) == 704
    assert hashlib.sha256(loc.tobytes()).hexdigest() == GOLDEN_2_1


def test_fusion_2_2_default():
    x, beats = _signal()
    loc = tenhz.detect(x, 250, "fusion").locations
    assert _hit_rate(loc, beats, 250) > 0.99
    assert len(loc) < 1.02 * len(beats)


def _fast_signal(fs=250, seed=5):
    """2 min at 70 bpm, 400 beats at about 207 bpm, 2 min at 70 bpm (synthetic, wide QRS)."""
    rng = np.random.default_rng(seed)
    a = np.arange(1.0, 120, 0.85)
    b = a[-1] + np.cumsum(np.full(400, 0.29) + rng.normal(0, 0.02, 400))
    c = b[-1] + np.arange(0.85, 120, 0.85)
    beats = np.r_[a, b, c]
    t = np.arange(int((beats[-1] + 1) * fs)) / fs
    x = np.zeros(len(t))
    for q in beats:
        x += np.exp(-0.5 * ((t - q) / 0.025) ** 2) - 0.3 * np.exp(-0.5 * ((t - q - 0.05) / 0.025) ** 2)
    return x + 0.03 * rng.standard_normal(len(t)), b


def test_fusion_2_3_reproduced_and_2_4_faster_beats():
    x, fast = _fast_signal()
    l23 = fusion.run_chain(x, 250, params=fusion.FUSION_2_3).astype(np.int64)
    assert hashlib.sha256(l23.tobytes()).hexdigest() == GOLDEN_2_3
    l24 = tenhz.detect(x, 250, "fusion").locations
    assert _hit_rate(l24, fast, 250) > _hit_rate(l23, fast, 250) + 0.05


if __name__ == "__main__":
    test_fusion_2_1_reproduced(); test_fusion_2_2_default(); test_fusion_2_3_reproduced_and_2_4_faster_beats(); print("ok")
