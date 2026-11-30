#!/usr/bin/env python3
"""Run the pretrained detector of Yun et al (2022) unchanged on the benchmark records.

    python scripts/external/yun2022_detect.py --yun <clone of dactylogram/ECG_peak_detection> \
        --data <data> --records records.json --out <dir> [--threads 8]

Yun D, Lee H C, Jung C W, Kwon S, Lee S R, Kim K, Kim Y S and Han S S 2022 Robust R-peak detection in an
electrocardiogram with stationary wavelet transformation and separable convolution. Sci Rep 12 19638.
Code and weights: https://github.com/dactylogram/ECG_peak_detection (model/trained_model.pt). The model
was trained on MITDB, INCART and QTDB, so QTDB, MITDB and NSTDB (built on MITDB 118/119) are training
data for it.

The pipeline follows the authors' utils/db_loader.py, utils/evaluator.py and utils/localizer.py:
resample to 360 Hz (scipy.signal.resample), DWT removal of the level-9 approximation (db3), 40 Hz
fifth-order Butterworth low-pass forwards and backwards, features = [SWT sym4 level-4 detail, first
difference], each divided by 16 x its RMS; padded to a multiple of 2048; model; sigmoid; 75 ms moving
average; peaks above 0.5 at least 200 ms apart; peaks in flat stretches (sum of |difference| over 2 s
below 0.1) dropped. The only part left out is the reference-annotation mask the authors apply to TELE,
because the benchmark scores TELE outside its artefact mask itself. Peaks are mapped back to the native
rate by rounding p * fs / 360. Not distributed with tenhz-qrs: the authors' repository has no licence.

Detection time per record covers resampling, filtering, features, model and peak finding (not file
reading), in one process with --threads PyTorch threads.
"""
import argparse
import json
import os
import sys
import time

import numpy as np
import pandas as pd


def load(data, db, rec):
    base = os.path.join(data, f"{db}-mat", rec)
    ecg = pd.read_csv(base + ".txt", header=None, sep=r"\s+", usecols=[0], engine="c").to_numpy(dtype=float, copy=True).ravel()
    ecg[~np.isfinite(ecg)] = 0
    return ecg.astype(np.float32).astype(float)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yun", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--records", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--dbs", nargs="*", default=None)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    data, out, recfile = (os.path.abspath(p) for p in (a.data, a.out, a.records))

    import torch
    torch.set_num_threads(a.threads)
    sys.path.insert(0, os.path.abspath(a.yun))
    from scipy import signal
    from utils.db_loader import DB_loading, fs_resampling
    from utils.sep_conv import Sep_conv_detector
    from utils.localizer import window, refractory

    class Loader(DB_loading):            # the authors' class without its Excel record table
        def __init__(self):
            pass

    L = Loader()
    model = Sep_conv_detector(n_channel=2, atrous_rate=[1, 3, 6, 9])
    model.load_state_dict(torch.load(os.path.join(a.yun, "model", "trained_model.pt"), map_location="cpu"))
    model.eval()

    def detect(ecg, fs):
        x = L.resample_ecg(ecg, fs, fs_resampling)                 # resample + DWT + low-pass
        feat = L.transform(x, use_swt=True)                         # (n, 2)
        n = feat.shape[0]
        flat = np.convolve(np.abs(feat[:, 1]), np.ones(fs_resampling * 2), mode="same") < 0.1
        pad = -n % 2048
        X = np.pad(feat, ((0, pad), (0, 0))).T[None].astype(np.float32)
        with torch.no_grad():
            pred = torch.sigmoid(model(torch.from_numpy(X)).squeeze()).numpy()
        tw = int(fs_resampling * window)
        c = np.convolve(pred, np.ones(tw) / tw, mode="same")
        binary = np.where(c > 0.5, c, 0)
        pk, _ = signal.find_peaks(binary, height=0.5, distance=int(fs_resampling * refractory))
        pk = pk[pk < n]
        pk = pk[~flat[pk]]
        return np.unique(np.clip(np.round(pk * fs / fs_resampling).astype(np.int64), 0, len(ecg) - 1))

    recs = json.load(open(recfile))
    if a.dbs:
        recs = [r for r in recs if r[0] in a.dbs]
    if a.limit:
        recs = recs[:a.limit]
    os.makedirs(out, exist_ok=True)
    tpath = os.path.join(out, "timing.csv")
    done = set()
    if os.path.exists(tpath):
        done = {(r.db, str(r.record)) for r in pd.read_csv(tpath, dtype={"record": str}).itertuples()}
    for db, rec, fs in recs:
        if (db, rec) in done:
            continue
        ecg = load(data, db, rec)
        t0 = time.perf_counter()
        det = detect(ecg, fs)
        sec = time.perf_counter() - t0
        os.makedirs(os.path.join(out, db), exist_ok=True)
        np.save(os.path.join(out, db, f"{rec}.npy"), det.astype(np.int64))
        new = not os.path.exists(tpath)
        with open(tpath, "a") as f:
            if new:
                f.write("db,record,fs,hours,seconds,n_det\n")
            f.write(f"{db},{rec},{fs},{len(ecg) / fs / 3600:.6f},{sec:.4f},{len(det)}\n")
        print(db, rec, f"{sec:.1f}s", len(det), flush=True)


if __name__ == "__main__":
    main()
