#!/usr/bin/env python3
"""Data rate of level-crossing sampling against the fixed 10 Hz min-max stream, per record.

    python scripts/external/lc_event_rate.py --data <data> --out <csv> [--bits 6 7]

For each record: level crossings per second of the emulated converter (lowrate.lc_events: AC coupling,
fixed +/-5 mV range, every level crossed is one event of a value and a time) and the min-max stream's
10 value-time pairs per second (fixed by construction). NSTDB records carry their SNR.
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _argv = sys.argv[:1], sys.argv
import benchmark_three as b  # noqa: E402
import lowrate  # noqa: E402
sys.argv = _argv


def snr(rec):
    tag = rec[4:]
    return -6 if tag == "_6" else int(tag)


def one(args):
    data, db, rec, fs, bits = args
    ecg, _ = b.load(data, db, rec)
    out = dict(db=db, record=rec, fs=fs, hours=len(ecg) / fs / 3600,
               snr_db=snr(rec) if db == "nstdb" else np.nan)
    for m in bits:
        _, _, n = lowrate.lc_events(ecg, fs, m)
        out[f"lc{m}_events_per_s"] = n / (len(ecg) / fs)
    out["minmax_pairs_per_s"] = 10.0
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--bits", nargs="+", type=int, default=[6, 7])
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    import pandas as pd
    from multiprocessing import Pool
    recs = b.records(a.data, b.TRAIN + b.TEST + b.HELDOUT)
    with Pool(a.workers) as p:
        rows = p.map(one, [(a.data, db, rec, fs, a.bits) for db, rec, fs in recs], chunksize=4)
    pd.DataFrame(rows).to_csv(a.out, index=False)
    print("wrote", a.out, len(rows))


if __name__ == "__main__":
    main()
