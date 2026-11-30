#!/usr/bin/env python3
"""Single-thread detection time of several detectors on the same records, one after another.

    OMP_NUM_THREADS=1 python scripts/external/time_single_thread.py --data <data> --out timing.json \
        [--db edb --n 10] [--methods titen fusion xqrs hamilton2002 gqrs]

Times detection only (records are loaded first), in one process, detectors run sequentially so that
none shares the CPU with another. The paper's comparison used the first 10 EDB records (20 h). The
pretrained CNN of Yun et al (2022) is timed on the same records in its own environment with
    OMP_NUM_THREADS=1 python scripts/external/yun2022_detect.py --threads 1 --records <same list> ...
whose timing.csv gives its seconds.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.argv, _argv = sys.argv[:1], sys.argv
import benchmark_three as b  # noqa: E402
import competitors  # noqa: E402
import tenhz  # noqa: E402
sys.argv = _argv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--db", default="edb")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--methods", nargs="+", default=["titen", "fusion", "xqrs", "hamilton2002", "gqrs"])
    ap.add_argument("--records-out", default=None, help="write the record list (for yun2022_detect.py)")
    a = ap.parse_args()
    recs = b.records(a.data, [a.db])[:a.n]
    if a.records_out:
        json.dump(recs, open(a.records_out, "w"))
    sig = [(b.load(a.data, db, rec)[0], fs) for db, rec, fs in recs]
    hours = sum(len(x) / fs for x, fs in sig) / 3600
    tenhz.qrs_locations(sig[0][0][:100000], sig[0][1], "fusion")          # compile the Numba kernels first
    res = {"records": [r[1] for r in recs], "hours": hours, "seconds": {}}
    for m in a.methods:
        t = 0.0
        for x, fs in sig:
            t0 = time.perf_counter()
            if m in competitors.OURS:
                tenhz.qrs_locations(x, fs, m)
            else:
                competitors.detect(m, x, fs)
            t += time.perf_counter() - t0
        res["seconds"][m] = t
        print(f"{m}: {t:.1f} s, {t / hours:.3f} s per hour of ECG", flush=True)
    json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
