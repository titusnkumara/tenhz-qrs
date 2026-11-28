"""Streaming detection with a fixed latency.

The band-pass filter is zero-phase (filtfilt) and MinEl and Fusion look a few seconds ahead, so offline detection uses
the whole record. Stream runs the same detector on a sliding buffer instead: every `step` seconds it detects on the
last `history + latency` seconds and commits the beats that are at least `latency` seconds old. Each beat is decided
once, from data available at that time, so the output is causal with a fixed delay. Zero-phase filtering of a finite
buffer only needs settled filter edges: the order-1 filters settle within 0.5 s, so the latency covers them.

    s = tenhz.Stream(fs=250, detector="titen")
    for chunk in source:                 # any chunk size
        beats = s.push(chunk)            # 0-based sample indices of new, final beats
    beats = s.flush()                    # end of recording: the remaining beats

Default latency: TiTen 0.5 s, MinEl 2 s, Fusion 5 s (MinEl uses a +/-4.5 s amplitude reference, Fusion decodes in
16.5 s windows; the defaults keep test-set F1 and RR error at their offline values, see the README).
"""
import numpy as np

LATENCY = {"titen": 0.5, "minel": 2.0, "fusion": 5.0}


class Stream:
    def __init__(self, fs, detector="minel", latency=None, history=30.0, step=2.0, **detect_kwargs):
        from . import ALL_DETECTORS
        key = str(detector).lower()
        if key not in ALL_DETECTORS:
            raise ValueError(f"detector must be one of {ALL_DETECTORS}, not {detector!r}")
        self.fs, self.detector = float(fs), key
        self.latency = float(LATENCY[key] if latency is None else latency)
        self.history, self.step, self.kw = float(history), float(step), detect_kwargs
        self._buf = np.zeros(0)          # samples from absolute index self._off onwards
        self._off = 0                    # absolute index of self._buf[0]
        self._n = 0                      # samples received
        self._done = 0                   # beats before this absolute index are committed
        self._next = int((self.latency + 10.0) * self.fs)   # absolute end index of the next detection run

    def _run(self, e, final):
        from . import qrs_locations
        a = max(0, e - int((self.history + self.latency) * self.fs))
        x = self._buf[a - self._off:e - self._off]
        d = qrs_locations(x, self.fs, self.detector, **self.kw) + a if len(x) >= 10 * self.fs else np.zeros(0, np.int64)
        cut = e if final else e - int(self.latency * self.fs)
        new = d[(d >= self._done) & (d < cut)]
        self._done = cut
        keep = max(0, e - int((self.history + self.latency) * self.fs))   # later runs end after e
        if keep > self._off:             # drop samples no later run needs
            self._buf = self._buf[keep - self._off:]
            self._off = keep
        return new

    def push(self, chunk):
        """Add samples; returns the 0-based indices (int64) of beats that became final."""
        chunk = np.asarray(chunk, dtype=float).ravel()
        if not np.all(np.isfinite(chunk)):
            raise ValueError("chunk contains NaN or Inf")
        self._buf = np.concatenate([self._buf, chunk])
        self._n += len(chunk)
        out = []
        while self._n > self._next:      # strictly more: a run that ends at the record end is the final one
            e = self._next
            self._next += int(self.step * self.fs)
            out.append(self._run(e, final=False))
        return np.unique(np.concatenate(out)).astype(np.int64) if out else np.zeros(0, np.int64)

    def flush(self):
        """End of the recording: detect on the last buffer and return the remaining beats."""
        if self._n == 0 or self._done >= self._n:
            return np.zeros(0, np.int64)
        return np.unique(self._run(self._n, final=True)).astype(np.int64)
