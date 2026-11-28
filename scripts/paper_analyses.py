#!/usr/bin/env python3
"""Paper analyses beyond the main benchmark (tenhz 2.3.0). One script, one output folder.

    python scripts/paper_analyses.py all --data data --out results/paper_230 --workers 8

Subcommands (each reads the test databases EDB, NSRDB, QTDB, TWADB, NSTDB with benchmark_three's rules):
  detect    run MinEl, TiTen, Fusion and four competitors (hamilton2002, xqrs, neurokit, kalidas2017) once and save
            the detections to <out>/detections (used by hrv and jitter)
  ablation  representation ablation: the three detectors on four 10 values/s streams (min-max, signed max-abs per
            100 ms, one sample per 100 ms, anti-aliased decimation), and MinEl at 5/10/20/40 values/s (min-max or
            plain sampling; window lengths converted to seconds, not retuned)
  hrv       HRV agreement in 5 min segments (NSRDB, EDB): mean RR, SDNN, RMSSD, pNN50, ln LF, ln HF; one RR-editing
            rule for every beat source (0.3-2.0 s, within 20% of the previous RR); Bland-Altman summary
  jitter    per-beat offset to the reference over matched beats, per-record median removed
  stream    tenhz.Stream (default latency: MinEl 2 s, TiTen 0.5 s, Fusion 5 s) fed in 1 s chunks, against offline
            detection; F1, RR error and detection time; test databases and TELE
  figure1   Figure 1 (representation) from MITDB 119, 600-606.5 s
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
import benchmark_three as b  # noqa: E402
import tenhz  # noqa: E402
from tenhz import detectors as D, fusion as F  # noqa: E402
from tenhz._signal import butter, filtfilt_matlab  # noqa: E402
from tenhz.params import PARAMS  # noqa: E402

TEST = ["edb", "nsrdb", "qtdb", "twadb", "nstdb"]
OURS = ["minel", "titen", "fusion"]
COMPETITORS = ["hamilton2002", "xqrs", "neurokit", "kalidas2017"]
from tenhz.stream import LATENCY  # noqa: E402
A = {}


def _init(settings):
    warnings.filterwarnings("ignore")
    A.update(settings)


def _pool(fn, jobs, workers):
    warnings.filterwarnings("ignore")
    if workers <= 1:
        return [fn(j) for j in jobs]
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(dict(A),)) as ex:
        return list(ex.map(fn, jobs, chunksize=1))


def _records(dbs):
    r = b.records(A["data"], dbs)
    return sorted(r, key=lambda j: j[0] != "nsrdb")          # longest database first


def _score(d, ann, fs):
    tp, fp, fn, _ = b.match(d, ann, b.mround(0.15 * fs))
    n, sa, sq, _ = b.rr_error_stats(d, ann, fs)
    return dict(tp=tp, fp=fp, fn=fn, rr_n=n, rr_sumabs=sa, rr_sumsq=sq)


def _summary(X, keys):
    G = X.groupby(keys)[["tp", "fp", "fn", "rr_n", "rr_sumabs"]].sum()
    G["F1"] = 200 * G.tp / (2 * G.tp + G.fp + G.fn)
    G["Se"] = 100 * G.tp / (G.tp + G.fn)
    G["PPV"] = 100 * G.tp / (G.tp + G.fp)
    G["RR_MAE_ms"] = G.rr_sumabs / G.rr_n
    return G[["F1", "Se", "PPV", "RR_MAE_ms"]].reset_index()


# ---------------------------------------------------------------- detect
def _detect_one(job):
    db, rec, fs = job
    x, ann = b.load(A["data"], db, rec)
    d = os.path.join(A["out"], "detections", db)
    os.makedirs(d, exist_ok=True)
    np.save(os.path.join(d, f"{rec}__ref.npy"), ann.astype(np.int64))
    for m in OURS + COMPETITORS:
        f = os.path.join(d, f"{rec}__{m}.npy")
        if not os.path.exists(f):
            np.save(f, np.asarray(b.run_detector(m, x, fs), np.int64))
    return [db, rec, fs]


def detect():
    recs = _pool(_detect_one, _records(TEST), A["workers"])
    json.dump(recs, open(os.path.join(A["out"], "detections", "_records.json"), "w"))


def _load_dets():
    recs = json.load(open(os.path.join(A["out"], "detections", "_records.json")))
    path = lambda db, rec, m: os.path.join(A["out"], "detections", db, f"{rec}__{m}.npy")
    return recs, path


# ---------------------------------------------------------------- ablation
def _stream_minmax(xf, fs, ft=10):
    edges = D.block_edges(len(xf), 2 * fs / ft)
    return D._k_minmax_stream(np.ascontiguousarray(xf, dtype=np.float64), edges)


def _stream_point(xf, fs, ft=10):
    idx = np.round(np.arange(0, len(xf), fs / ft)).astype(np.int64)
    idx = idx[idx < len(xf)]
    return xf[idx].astype(float), idx


def _stream_antialiased(xf, fs, ft=10):
    bb, aa = butter(4, 0.4 * ft / (fs / 2), btype="low")
    y = filtfilt_matlab(bb, aa, xf)
    idx = _stream_point(xf, fs, ft)[1]
    return y[idx], idx


def _stream_maxabs(xf, fs, ft=10):
    e = np.unique(np.minimum(np.round(np.arange(0, len(xf) + fs / ft, fs / ft)).astype(np.int64), len(xf)))
    idx = np.array([a + np.argmax(np.abs(xf[a:c])) for a, c in zip(e[:-1], e[1:]) if c > a], np.int64)
    return xf[idx], idx


STREAMS = {"minmax": _stream_minmax, "maxabs": _stream_maxabs, "point": _stream_point,
           "antialiased": _stream_antialiased}


def _minel_rate(x, fs, rate, stream):
    p = PARAMS["minel"]
    lo, hi = p["band"]
    bb, aa = butter(1, [lo / (fs / 2), hi / (fs / 2)], btype="bandpass")
    val, idx = stream(filtfilt_matlab(bb, aa, x), fs, rate)
    tsec = (idx + 1) / fs
    prm = dict(p["params"], win_qrs=max(1, round(3 * rate / 10)), win_beat=max(2, round(6 * rate / 10)))
    loc, _ = D.minel_detect(val, rate, prm, tsec)
    loc, _ = D.snap_to_r(val, loc, tsec)
    return np.unique(idx[loc])


def _ablation_one(job):
    db, rec, fs = job
    x, ann = b.load(A["data"], db, rec)
    rows = []
    orig = D.minmax_stream
    try:
        for name, fn in STREAMS.items():
            D.minmax_stream = F.minmax_stream = fn
            for m in OURS:
                rows.append(dict(db=db, record=rec, detector=m, values_per_s=10, stream=name,
                                 **_score(tenhz.qrs_locations(x, fs, m), ann, fs)))
    finally:
        D.minmax_stream = F.minmax_stream = orig
    for rate in (5, 10, 20, 40):
        for name in ("minmax", "point"):
            rows.append(dict(db=db, record=rec, detector="minel_rate", values_per_s=rate, stream=name,
                             **_score(_minel_rate(x, fs, rate, STREAMS[name]), ann, fs)))
    return rows


def ablation():
    X = pd.DataFrame([r for o in _pool(_ablation_one, _records(TEST), A["workers"]) for r in o])
    X.to_csv(os.path.join(A["out"], "ablation_per_record.csv"), index=False)
    S = _summary(X, ["detector", "values_per_s", "stream"])
    S.to_csv(os.path.join(A["out"], "ablation.csv"), index=False)
    print(S.round(2).to_string(index=False))


# ---------------------------------------------------------------- hrv
def _clean_rr(t):
    rr = np.diff(t)
    keep = np.zeros(len(rr), bool)
    prev = None
    for i, v in enumerate(rr):
        keep[i] = 0.3 <= v <= 2.0 and (prev is None or abs(v - prev) <= 0.2 * prev)
        if 0.3 <= v <= 2.0:
            prev = v
    return t[1:][keep], rr[keep]


def _hrv(tt, rr):
    from scipy.interpolate import CubicSpline
    from scipy.signal import welch
    if len(rr) < 100:
        return None
    d = np.diff(rr) * 1000
    o = dict(meanRR=1000 * rr.mean(), SDNN=1000 * rr.std(ddof=1), RMSSD=np.sqrt(np.mean(d ** 2)),
             pNN50=100 * np.mean(np.abs(d) > 50), lnLF=np.nan, lnHF=np.nan)
    g = np.arange(tt[0], tt[-1], 0.25)
    if len(g) >= 256:
        f, P = welch(CubicSpline(tt, rr * 1000)(g) - 1000 * rr.mean(), fs=4.0, nperseg=256)
        band = lambda lo, hi: np.trapezoid(P[(f >= lo) & (f < hi)], f[(f >= lo) & (f < hi)])
        o.update(lnLF=np.log(band(0.04, 0.15)), lnHF=np.log(band(0.15, 0.4)))
    return o


def hrv(seg=300.0):
    recs, path = _load_dets()
    rows = []
    for db, rec, fs in recs:
        if db not in ("nsrdb", "edb"):
            continue
        tr, rr = _clean_rr(np.load(path(db, rec, "ref")) / fs)
        cl = {m: _clean_rr(np.sort(np.load(path(db, rec, m))) / fs) for m in OURS + COMPETITORS}
        for k in range(int(tr[-1] // seg)):
            s = (tr >= k * seg) & (tr < (k + 1) * seg)
            if rr[s].sum() < 0.8 * seg:                         # reference covers 80% of the segment
                continue
            h0 = _hrv(tr[s], rr[s])
            if h0 is None:
                continue
            for m, (t2, r2) in cl.items():
                q = (t2 >= k * seg) & (t2 < (k + 1) * seg)
                h = _hrv(t2[q], r2[q]) or {key: np.nan for key in h0}
                rows.append(dict(db=db, record=rec, segment=k, method=m, **{f"ref_{key}": v for key, v in h0.items()},
                                 **{f"det_{key}": h[key] for key in h0}))
    H = pd.DataFrame(rows)
    H.to_csv(os.path.join(A["out"], "hrv_segments.csv"), index=False)
    out = []
    for m, g in H.groupby("method"):
        for key in ["meanRR", "SDNN", "RMSSD", "pNN50", "lnLF", "lnHF"]:
            d = (g[f"det_{key}"] - g[f"ref_{key}"]).dropna()
            out.append(dict(method=m, metric=key, segments=len(d), missing=int(g[f"det_{key}"].isna().sum()),
                            bias=d.mean(), loa_lo=d.mean() - 1.96 * d.std(), loa_hi=d.mean() + 1.96 * d.std(),
                            median_abs=d.abs().median(), p95_abs=d.abs().quantile(0.95),
                            share_over_20=100 * (d.abs() > 20).mean()))
    T = pd.DataFrame(out)
    T.to_csv(os.path.join(A["out"], "hrv_agreement.csv"), index=False)
    print(T[T.metric.isin(["SDNN", "RMSSD"])].round(2).to_string(index=False))


# ---------------------------------------------------------------- jitter
def jitter():
    recs, path = _load_dets()
    acc = {}
    for db, rec, fs in recs:
        ann = np.load(path(db, rec, "ref"))
        for m in OURS + COMPETITORS:
            md, mg, gt = b.match_pairs(np.load(path(db, rec, m)), ann, b.mround(0.15 * fs))
            if len(md) < 10:
                continue
            off = 1000 * (md - gt[mg]) / fs
            acc.setdefault(m, []).append(np.abs(off - np.median(off)))
    rows = []
    for m, parts in acc.items():
        a = np.concatenate(parts)
        rows.append(dict(method=m, beats=len(a), jitter_sd_ms=np.sqrt(np.mean(a ** 2)), median_abs_ms=np.median(a),
                         p95_abs_ms=np.quantile(a, 0.95), share_over_20ms=100 * np.mean(a > 20)))
    T = pd.DataFrame(rows).sort_values("jitter_sd_ms")
    T.to_csv(os.path.join(A["out"], "jitter.csv"), index=False)
    print(T.round(2).to_string(index=False))


# ---------------------------------------------------------------- stream
def _stream(x, fs, m, lat, chunk_s=1.0):
    """Feed the record to tenhz.Stream in 1 s chunks, as a device would."""
    st, k, out = tenhz.Stream(fs, m, latency=lat), int(chunk_s * fs), []
    for i in range(0, len(x), k):
        out.append(st.push(x[i:i + k]))
    out.append(st.flush())
    return np.unique(np.concatenate(out))


def _stream_one(job):
    db, rec, fs = job
    x, ann = b.load(A["data"], db, rec)
    mk = b.load_mask(A["data"], db, rec, len(x))
    msk = (lambda d: d) if mk is None else (lambda d: d[~mk[np.clip(d, 0, len(x) - 1)]])
    rows = []
    for m, lat in LATENCY.items():
        t0 = time.perf_counter(); off = tenhz.qrs_locations(x, fs, m); t_off = time.perf_counter() - t0
        t0 = time.perf_counter(); st = _stream(x, fs, m, lat); t_st = time.perf_counter() - t0
        off, st = msk(off), msk(st)
        for mode, d, sec in (("offline", off, t_off), ("stream", st, t_st)):
            rows.append(dict(db=db, record=rec, detector=m, mode=mode, latency_s=lat, **_score(d, ann, fs),
                             within_10ms=b.match(d, off, b.mround(0.01 * fs))[0], n_offline=len(off),
                             seconds=sec, hours=len(x) / fs / 3600))
    return rows


def stream():
    X = pd.DataFrame([r for o in _pool(_stream_one, _records(TEST + ["tele"]), A["workers"]) for r in o])
    X.to_csv(os.path.join(A["out"], "stream_per_record.csv"), index=False)
    X["set"] = np.where(X.db == "tele", "tele", "test")
    S = _summary(X, ["set", "detector", "mode"])
    T = X.groupby(["set", "detector", "mode"])[["seconds", "hours"]].sum().reset_index()
    S["s_per_h"] = (T.seconds / T.hours).values
    S.to_csv(os.path.join(A["out"], "stream.csv"), index=False)
    print(S.round(3).to_string(index=False))


# ---------------------------------------------------------------- figure 1
def figure1(rec="119", t0=600.0, t1=606.5):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    x, ann = b.load(A["data"], "mitdb", rec)
    fs = float(json.load(open(os.path.join(A["data"], "mitdb-mat", "_manifest.json")))[rec]["fs"])
    p = PARAMS["minel"]
    bb, aa = butter(1, [p["band"][0] / (fs / 2), p["band"][1] / (fs / 2)], btype="bandpass")
    xf = filtfilt_matlab(bb, aa, x)
    val, idx = D.minmax_stream(xf, fs, 10)
    det = tenhz.qrs_locations(x, fs, "minel")
    s, e = int(t0 * fs), int(t1 * fs)
    t = np.arange(len(x)) / fs
    sel = (idx >= s) & (idx < e)
    ref, dd = ann[(ann >= s) & (ann < e)], det[(det >= s) & (det < e)]
    c_raw, c_bp, c_mm, c_det = "#4d4d4d", "#2c7fb8", "#d95f02", "#1b7837"
    plt.rcParams.update({"font.size": 7, "axes.titlesize": 7, "axes.spines.top": False, "axes.spines.right": False})
    fig = plt.figure(figsize=(7.2, 6.8))
    gs = fig.add_gridspec(4, 2, height_ratios=[1, 1, 1, 1.3], hspace=0.75, wspace=0.22)
    ax1 = fig.add_subplot(gs[0, :]); ax2 = fig.add_subplot(gs[1, :], sharex=ax1); ax3 = fig.add_subplot(gs[2, :], sharex=ax1)
    ax4 = fig.add_subplot(gs[3, 0]); ax5 = fig.add_subplot(gs[3, 1])
    ax1.plot(t[s:e], x[s:e], color=c_raw, lw=0.7)
    for ax in (ax1, ax3):
        for r in ref:
            ax.axvline(r / fs, color="k", lw=0.5, ls=":", zorder=0)
    ax1.set_ylabel("ECG (mV)")
    ax1.set_title(f"Recorded ECG at {fs:g} samples/s; dotted lines: reference beat annotations", loc="left")
    ax2.plot(t[s:e], xf[s:e], color=c_bp, lw=0.7)
    for k, bs in enumerate(np.arange(t0, t1, 0.2)):
        if k % 2 == 0:
            ax2.axvspan(bs, bs + 0.2, color="#eeeeee", zorder=0, lw=0)
    ax2.plot(t[idx[sel]], val[sel], "o", color=c_mm, ms=2.6)
    ax2.set_ylabel("mV")
    ax2.set_title("Band-passed (7-24 Hz, blue); each 200 ms block (shaded) keeps its min and max (orange)", loc="left")
    ax3.plot(t[idx[sel]], val[sel], "-o", color=c_mm, ms=2.6, lw=0.6)
    ax3.plot(dd / fs, np.full(len(dd), 1.55), "v", color=c_det, ms=5, clip_on=False)
    ax3.set_ylim(-0.8, 1.7); ax3.set_ylabel("mV"); ax3.set_xlabel("Time (s)")
    ax3.set_title("What the detector sees: 10 values/s; green triangles: MinEl detections", loc="left")

    def zoom(ax, c, title):
        a, z = int((c - 0.25) * fs), int((c + 0.25) * fs)
        ax.plot(1000 * (np.arange(a, z) - c * fs) / fs, xf[a:z], ".", color=c_bp, ms=2)
        m = (idx >= a) & (idx < z)
        ax.plot(1000 * (idx[m] - c * fs) / fs, val[m], "o", color=c_mm, ms=4)
        for ed in np.arange(np.ceil((a / fs - t0) / 0.2) * 0.2 + t0, z / fs, 0.2):
            ax.axvline(1000 * (ed - c), color="#bbbbbb", lw=0.6, zorder=0)
        q, r = dd[(dd >= a) & (dd < z)], ref[(ref >= a) & (ref < z)]
        for v in q:
            ax.axvline(1000 * (v - c * fs) / fs, color=c_det, lw=1.2)
        ax.set_xlabel("Time from beat (ms)")
        ax.set_title(f"{title}; detection - reference {1000 * (q[0] - r[0]) / fs:+.1f} ms", loc="left")

    zoom(ax4, ref[np.argmin(np.abs(ref / fs - 603.5))] / fs, "Regular beat")
    zoom(ax5, ref[np.argmin(np.abs(ref / fs - 602.2))] / fs, "Ectopic beat")
    ax4.set_ylabel("mV")
    ax4.text(0.02, 0.97, "blue dots: native samples\ngrey lines: block edges\ngreen line: detection",
             transform=ax4.transAxes, ha="left", va="top", fontsize=6.5)
    ax1.set_xlim(t0, t1)
    for ax, letter in zip((ax1, ax2, ax3, ax4, ax5), "abcde"):
        ax.text(-0.08 if ax in (ax1, ax2, ax3) else -0.16, 1.12, letter, transform=ax.transAxes, fontweight="bold",
                fontsize=9, va="bottom")
    plt.setp(ax1.get_xticklabels(), visible=False); plt.setp(ax2.get_xticklabels(), visible=False)
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(A["out"], f"fig1_representation.{ext}"), dpi=300, bbox_inches="tight")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["detect", "ablation", "hrv", "jitter", "stream", "figure1", "all"])
    ap.add_argument("--data", default=os.environ.get("TENHZ_DATA") or "data")
    ap.add_argument("--out", default="results/paper_230")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    A.update(data=a.data, out=a.out, workers=a.workers)
    os.makedirs(a.out, exist_ok=True)
    steps = {"detect": [detect], "ablation": [ablation], "hrv": [hrv], "jitter": [jitter], "stream": [stream],
             "figure1": [figure1], "all": [detect, hrv, jitter, ablation, stream, figure1]}[a.what]
    for f in steps:
        print(f"== {f.__name__}", flush=True)
        f()


if __name__ == "__main__":
    main()
