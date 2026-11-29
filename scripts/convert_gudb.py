#!/usr/bin/env python3
"""Convert the Glasgow University ECG Database (GUDB; Howell and Porr, doi:10.5525/gla.researchdata.716) to the
<db>-mat layout used by benchmark_three.py.

    git clone --depth 1 https://github.com/berndporr/ECG-GUDB.git
    python scripts/convert_gudb.py --src ECG-GUDB/docs/experiment_data --dst <data>

25 subjects x 5 tasks (sitting, maths, walking, hand_bike, jogging), two minutes each, 250 Hz, unfiltered and
DC-coupled. ECG.tsv columns: chest strap (about V2-V1), Einthoven II, Einthoven III, acceleration x/y/z; ECG in volts.
annotation_cs.tsv and annotation_cables.tsv hold 0-based R-peak sample indices (they index the numpy arrays in the
database's own loader).

Writes two databases, only for recordings that have annotations:
  <dst>/gudb-mat   chest strap ECG   (s<subject>_<task>)
  <dst>/gudbe-mat  Einthoven II ECG  (s<subject>_<task>)
Each has <rec>.txt (mV), <rec>-ann.txt (1-based beats) and _manifest.json. No filtering is applied.
"""
import argparse, json, os
import numpy as np

TASKS = ["sitting", "maths", "walking", "hand_bike", "jogging"]
ap = argparse.ArgumentParser()
ap.add_argument("--src", required=True)
ap.add_argument("--dst", required=True)
a = ap.parse_args()
for db, col, annf in [("gudb", 0, "annotation_cs.tsv"), ("gudbe", 1, "annotation_cables.tsv")]:
    out = os.path.join(a.dst, f"{db}-mat"); os.makedirs(out, exist_ok=True)
    man = {}
    for s in range(25):
        for task in TASKS:
            d = os.path.join(a.src, f"subject_{s:02d}", task)
            fa = os.path.join(d, annf)
            if not os.path.exists(fa) or os.path.getsize(fa) == 0:
                continue
            ann = np.atleast_1d(np.loadtxt(fa)).astype(np.int64)
            ecg = np.loadtxt(os.path.join(d, "ECG.tsv"))[:, col] * 1000.0   # V -> mV
            ann = ann[(ann >= 0) & (ann < len(ecg))]
            if len(ann) < 2:
                continue
            rec = f"s{s:02d}_{task}"
            np.savetxt(os.path.join(out, f"{rec}.txt"), ecg[:, None], fmt="%.6f")
            np.savetxt(os.path.join(out, f"{rec}-ann.txt"), (ann + 1)[:, None], fmt="%d")
            man[rec] = {"fs": 250.0, "status": "OK", "n_samples": int(len(ecg)), "n_beats": int(len(ann)), "task": task}
    json.dump(man, open(os.path.join(out, "_manifest.json"), "w"), indent=1)
    print(db, len(man), "records,", sum(m["n_beats"] for m in man.values()), "beats ->", out)
