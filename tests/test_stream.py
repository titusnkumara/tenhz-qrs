"""tenhz.Stream: chunk size does not change the output, and streamed beats match offline beats on clean ECG.

    python tests/test_stream.py
"""
import numpy as np

import tenhz
from test_recover import _ecg, _hit_rate


def test_stream():
    fs = 250
    x, beats, _ = _ecg(fs, minutes=3, seed=3)
    rng = np.random.default_rng(0)
    for det in ("minel", "titen", "fusion"):
        runs = []
        for chunks in ("1s", "random"):
            s, out, i = tenhz.Stream(fs, det), [], 0
            while i < len(x):
                k = fs if chunks == "1s" else int(rng.integers(1, 7 * fs))
                out.append(s.push(x[i:i + k]))
                i += k
            out.append(s.flush())
            runs.append(np.concatenate(out))
        assert np.array_equal(runs[0], runs[1])                       # chunking does not matter
        assert np.all(np.diff(runs[0]) > 0)                           # each beat is returned once, in order
        assert _hit_rate(runs[0], beats, fs) > 0.99
        off = tenhz.qrs_locations(x, fs, det)
        assert len(np.setxor1d(runs[0], off)) <= 2                    # same beats as offline on clean ECG


if __name__ == "__main__":
    test_stream()
    print("ok")
