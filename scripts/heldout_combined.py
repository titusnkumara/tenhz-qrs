#!/usr/bin/env python3
"""Held-out databases combined with equal weight: paired comparison of Fusion against every other detector.

    python scripts/heldout_combined.py --results <merged results folder> [--dbs ltafdb tele gudb]

A beat-pooled held-out F1 would be LTAFDB alone (9.0 M of about 9.03 M held-out beats), so each held-out database
gets equal weight instead: F1 is pooled over the records of each database, then averaged over the databases.
The 95% CI of the difference (Fusion minus comparator) comes from 2,000 paired bootstrap resamples of records within
each database (the same resample for every detector). A difference is called only when the CI excludes 0; no
record-wise test is used, because it would weight TELE's 250 short records most. Detectors without a result on every
held-out database are left out. Writes paired_raw_150_heldout.csv/.md in the results folder.
"""
import argparse, os
import numpy as np, pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True)
ap.add_argument("--dbs", nargs="+", default=["ltafdb", "tele", "gudb"])
ap.add_argument("--B", type=int, default=2000)
ap.add_argument("--seed", type=int, default=1)
a = ap.parse_args()

P = pd.read_csv(os.path.join(a.results, "per_record.csv"), dtype={"record": str}, keep_default_na=False, low_memory=False)
P = P[(P.variant == "raw") & (P.tol_ms == 150) & P.db.isin(a.dbs)]
methods = [m for m, g in P.groupby("method") if set(g.db) == set(a.dbs)]
cube = {}
for db in a.dbs:
    g = P[(P.db == db) & P.method.isin(methods)]
    recs = sorted(g.record.unique())
    cube[db] = {k: g.pivot_table(index="record", columns="method", values=k, aggfunc="first").reindex(index=recs, columns=methods).to_numpy(float)
                for k in ("tp", "fp", "fn")}


def f1_mean(idx):
    out = []
    for db in a.dbs:
        c = cube[db]; i = idx[db]
        tp, fp, fn = c["tp"][i].sum(0), c["fp"][i].sum(0), c["fn"][i].sum(0)
        out.append(200 * tp / (2 * tp + fp + fn))
    return np.mean(out, axis=0)


full = {db: np.arange(len(cube[db]["tp"])) for db in a.dbs}
F = f1_mean(full)
rng = np.random.default_rng(a.seed)
boot = np.array([f1_mean({db: rng.integers(0, len(cube[db]["tp"]), len(cube[db]["tp"])) for db in a.dbs})
                 for _ in range(a.B)])
r = methods.index("fusion")
rows = []
for j, m in enumerate(methods):
    if m == "fusion":
        continue
    d = boot[:, r] - boot[:, j]
    lo, hi = np.percentile(d, [2.5, 97.5])
    verdict = "reference better" if lo > 0 else ("reference worse" if hi < 0 else "")
    rows.append(dict(variant="raw", tol_ms=150.0, reference="fusion", comparator=m, ref_F1=F[r], comp_F1=F[j],
                     diff=F[r] - F[j], ci_lo=lo, ci_hi=hi, verdict=verdict,
                     rec_better=np.nan, rec_worse=np.nan, rec_tied=np.nan))
T = pd.DataFrame(rows).sort_values("comp_F1", ascending=False)
T.to_csv(os.path.join(a.results, "paired_raw_150_heldout.csv"), index=False)
with open(os.path.join(a.results, "paired_raw_150_heldout.md"), "w") as fh:
    fh.write(f"# Held-out databases with equal weight ({', '.join(d.upper() for d in a.dbs)}): Fusion against each detector, raw F1 at +/-150 ms\n\n")
    fh.write("Mean of the per-database F1. CI: 2,000 paired bootstrap resamples of records within each database. "
             "Called only when the CI excludes 0.\n\n")
    fh.write(f"Fusion: {F[r]:.2f}\n\n| Comparator | Its F1 | Difference [95% CI] | |\n|---|---|---|---|\n")
    for _, q in T.iterrows():
        fh.write(f"| {q.comparator} | {q.comp_F1:.2f} | {q['diff']:+.2f} [{q.ci_lo:+.2f}, {q.ci_hi:+.2f}] | {q.verdict} |\n")
print(f"Fusion {F[r]:.2f}; better than {int((T.verdict == 'reference better').sum())}, tied with "
      f"{int((T.verdict == '').sum())}, worse than {int((T.verdict == 'reference worse').sum())} of {len(T)}")
print(T[["comparator", "comp_F1", "diff", "ci_lo", "ci_hi", "verdict"]].head(8).round(2).to_string(index=False))
