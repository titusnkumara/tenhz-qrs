"""Other ways of detecting beats from less data, behind competitors.detect().

Compressed sensing: CSMF, the compressive-sensing matched filter of Da Poian G, Rozell C J, Bernardini R,
Rinaldo R and Clifford G D 2018 IEEE Trans Biomed Eng 65 1349-58, ported line by line from the authors'
MATLAB code (https://github.com/GiuliaDAP/CSMF, BSD-3-Clause, files Demo.m, tools/BuildTemplate.m,
tools/GetCSTemplate.m, tools/DetectionOnCS.m). Settings as in Demo.m: non-overlapping windows of 1.5 s,
a Gaussian sensing matrix Phi (m x N, entries N(0,1)/sqrt(m), one matrix per record, seed 0), the
orthogonalised estimator ('orth'), a QRS template (median of beats, +/-50 ms) built from 10 s of the
uncompressed signal. Departures, all needed to run it on every record:
  * the lead is band-passed 0.5-40 Hz (second-order Butterworth, zero phase) before compression, as the
    analogue front end of a sensor would; Demo.m compresses MITDB as recorded, and without the filter
    baseline wander and noise in GUDB and TELE lower F1 by up to 30 points;
  * the template beats come from the benchmark's energy baseline (Demo.m uses qrs_detect2 by Behar,
    GPL), on the first 10 s stretch in which it finds at least 5 beats with a full template window
    (Demo.m: the first 10 s);
  * the template shift offset is P+1 with P = round(0.05 fs) (Demo.m hard-codes 19, which is P+1 at
    360 Hz only), so detections stay aligned at every sampling rate;
  * MATLAB findpeaks is replaced by scipy.signal.find_peaks with the same height and distance.
Two compression settings: csmf_cr75, m = N/4 as in Demo.m (75 % compression ratio), and csmf_m30,
m = 30 per 1.5 s window = 20 numbers per second, the data rate of the 10 Hz stream (10 values and 10
indices per second).

Level-crossing: an ideal M-bit level-crossing converter (M = 6 or 7; no timer quantisation beyond the
native sample period) emulated on the recorded lead after AC coupling (causal first-order 0.5 Hz
high-pass): 2**M levels evenly spaced over a fixed +/-5 mV input range (values outside are clipped);
an event is produced at every native sample at which the signal has crossed one or more levels since
the previous event, with the value of the last level crossed; each level crossed counts as one event. The events are linearly interpolated back to the native grid and given to WFDB gqrs, the
"original gQRS on linearly re-sampled signals" arm of Zanoli S, Teijeiro T, Montagna F and Atienza D
2020 (DATE, 258-63). events_per_second() reports the event rate.
"""
from __future__ import annotations

import os

import numpy as np
from scipy.signal import find_peaks

# ------------------------------------------------------------------- CSMF
# The CSMF functions below (_build_template, _cs_template, _detect_on_cs, csmf) are a Python port of
# the authors' MATLAB code at https://github.com/GiuliaDAP/CSMF and are distributed under its licence:
#
# BSD 3-Clause License
#
# Copyright (c) 2021, Giulia Da Poian 
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this
#    list of conditions and the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice,
#    this list of conditions and the following disclaimer in the documentation
#    and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its
#    contributors may be used to endorse or promote products derived from
#    this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
WIN_S = 1.5
SEC_TEMP = 10.0
TH_L, TH_H = 0.5, 0.75


def _template_peaks(ecg, fs):
    import competitors
    P = int(round(0.05 * fs))
    L = int(round(SEC_TEMP * fs))
    for s0 in range(0, max(1, len(ecg) - L + 1), L):
        seg = ecg[s0:s0 + L]
        pk = competitors._energy(seg, fs)
        pk = pk[(pk > P) & (pk + P < len(seg))]
        if len(pk) >= 5:
            return seg, pk
    return None, None


def _build_template(peaks, ecg, fs):
    P = int(round(0.05 * fs))
    buf = np.stack([ecg[p - P:p + P + 1] for p in peaks], axis=1)
    t = np.median(buf, axis=1)
    return t - t.mean()


def _cs_template(peaks, ecg, fs, N, m, Phi):
    P = int(round(0.05 * fs))
    T = _build_template(peaks, ecg, fs)
    v = np.r_[T, np.zeros(N)]
    Lv = len(v)
    rows = np.arange(N)[:, None]               # shift i (0-based) = MATLAB row i+1
    cols = P + np.arange(N)[None, :]           # MATLAB columns P+1 .. P+N (0-based P .. P+N-1)
    S = v[(cols - rows) % Lv]                  # gallery('circul', v)(1:N, P+1:P+N)
    S = S - S.mean(axis=1, keepdims=True)
    inv_op = np.linalg.solve(Phi @ Phi.T, Phi)  # inv(Phi*Phi')*Phi
    psi = (N / m * inv_op @ S.T).T             # 'orth' estimator, N x m
    return psi, inv_op


def _detect_on_cs(y, psi, k, N, fs, Phi, inv_op):
    """tools/DetectionOnCS.m; indices 1-based inside, 0-based on return."""
    m = Phi.shape[0]
    QRS = []
    corr_prev = None
    val = np.zeros(k)
    medianRR = np.nan
    mean_vec = (N / m * inv_op @ (np.ones(N) / N))
    for idx in range(1, k + 1):
        yi = y[idx - 1].copy()
        est_mean = yi @ mean_vec
        yi = yi - Phi @ (est_mean * np.ones(N))
        corr = np.abs(yi @ psi.T)
        val[idx - 1] = corr.max()
        th = TH_H * val[idx - 1] if np.sqrt(np.mean(corr ** 2)) > 0.25 * val[idx - 1] else TH_L * val[idx - 1]
        if idx > 1 and val[idx - 1] < 0.25 * val[idx - 2]:
            pos = []
        else:
            pk, _ = find_peaks(corr, height=th, distance=max(1, int(round(fs * 0.25))))
            pos = list(pk + 1 + (idx - 1) * N)          # 1-based global
        if QRS and idx < k - 1:
            if pos:
                d = abs(QRS[-1] - pos[0])
                if d < 0.2 * fs or d < 0.2 * medianRR:  # double peak across the block edge
                    QRS = QRS[:-1] + [int(round(np.mean([QRS[-1], pos[0]])))] + pos[1:]
                elif d > 1.8 * medianRR and idx > 3:   # missed beat between two blocks
                    seg = np.r_[corr_prev[N - 41:N], corr[:40]]
                    mp, _ = find_peaks(seg, height=th * 0.75)
                    add = [int(mp[0] + 1 + N - 40 + N * (idx - 2))] if len(mp) else []
                    QRS = QRS + add + pos
                else:
                    QRS = QRS + pos
        else:
            QRS = QRS + pos
        q = np.asarray(QRS, float)
        if idx <= 10:
            medianRR = np.median(np.diff(q)) if len(q) > 1 else np.nan
        else:
            t = q[q > N * (idx - 10)]
            medianRR = np.median(np.diff(t)) if len(t) > 1 else np.nan
        corr_prev = corr
    return np.unique(np.asarray(QRS, np.int64) - 1)


def csmf(ecg, fs, m_rule):
    from scipy.signal import butter, filtfilt
    b, a = butter(2, [0.5 / (fs / 2), 40 / (fs / 2)], btype="bandpass")   # front-end band-pass
    ecg = filtfilt(b, a, ecg)
    N = int(round(WIN_S * fs))
    m = N // 4 if m_rule == "cr75" else 30
    k = len(ecg) // N
    if k < 3:
        return np.zeros(0, np.int64)
    seg, pk = _template_peaks(ecg, fs)
    if pk is None:
        raise RuntimeError("no 10 s stretch with 5 template beats")
    rng = np.random.default_rng(0)
    Phi = rng.standard_normal((m, N)) / np.sqrt(m)
    X = ecg[:k * N].reshape(k, N)              # MATLAB reshape is column-major: column j = window j
    y = X @ Phi.T                              # (Phi*SegmSignal)'
    psi, inv_op = _cs_template(pk, seg, fs, N, m, Phi)
    q = _detect_on_cs(y, psi, k, N, fs, Phi, inv_op)
    return q[(q >= 0) & (q < len(ecg))]


# --------------------------------------------------------- level crossing
LC_RANGE_MV = 5.0      # fixed input range +/-5 mV after AC coupling, as in a hardware front end
LC_HP_HZ = 0.5         # AC coupling: causal first-order Butterworth high-pass


def lc_events(ecg, fs, bits):
    """Level-crossing events of an ideal M-bit converter with a fixed +/-5 mV range. Returns the event
    sample indices (with the first and last sample added as anchors), their values and the number of
    level crossings (a sample that crosses k levels counts k)."""
    from scipy.signal import butter, lfilter
    b, a = butter(1, LC_HP_HZ / (fs / 2), btype="high")
    x = lfilter(b, a, ecg - ecg[0])
    lo, hi = -LC_RANGE_MV, LC_RANGE_MV
    step = (hi - lo) / (2 ** bits)
    lev = np.floor((np.clip(x, lo, hi - 1e-9) - lo) / step).astype(np.int64)
    ch = np.flatnonzero(np.diff(lev)) + 1          # samples at which the level index changed
    n_cross = int(np.abs(np.diff(lev)).sum())
    prev, new = lev[ch - 1], lev[ch]
    edge = np.where(new > prev, new, new + 1)      # upwards: lower edge of the new level; downwards: its upper edge
    vals = lo + edge * step
    v0 = lo + (lev[0] + 0.5) * step
    t = np.r_[0, ch, len(ecg) - 1]
    v = np.r_[v0, vals, vals[-1] if len(vals) else v0]
    return t, v, n_cross


def events_per_second(ecg, fs, bits):
    t, v, n_cross = lc_events(ecg, fs, bits)
    return (len(t) - 2) / (len(ecg) / fs), n_cross / (len(ecg) / fs)


def lc_gqrs(ecg, fs, bits):
    from wfdb import processing
    t, v, _ = lc_events(ecg, fs, bits)
    t, i = np.unique(t, return_index=True)
    x = np.interp(np.arange(len(ecg)), t, v[i])
    return np.unique(np.asarray(processing.gqrs_detect(sig=x, fs=fs), np.int64))


# ------------------------------------------------------------- Yun 2022
def yun2022(ctx):
    d = os.environ.get("TENHZ_YUN_DIR")
    if not d:
        raise RuntimeError("TENHZ_YUN_DIR not set")
    return np.load(os.path.join(d, ctx["db"], f"{ctx['rec']}.npy")).astype(np.int64)


def detect(name, ecg, fs, ctx):
    if name == "csmf_cr75":
        return csmf(ecg, fs, "cr75")
    if name == "csmf_m30":
        return csmf(ecg, fs, "m30")
    if name == "lc6_gqrs":
        return lc_gqrs(ecg, fs, 6)
    if name == "lc7_gqrs":
        return lc_gqrs(ecg, fs, 7)
    if name == "yun2022":
        return yun2022(ctx)
    raise ValueError(name)
