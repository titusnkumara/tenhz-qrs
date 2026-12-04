#!/usr/bin/env python3
"""Robustness ranking: which detectors avoid large failures on any database?

    python scripts/robustness_ranking.py --results results/robustness_240 --out results/robustness_240

Input: a folder with per_record.csv or per_record.csv.gz (the benchmark's per-record table; only the rows with
variant "raw" and tol_ms 150 are used, and only the columns db, record, method, tp, fp, fn).

For each of the eight databases that were not used for tuning (EDB, NSRDB, QTDB, TWADB, NSTDB, LTAFDB, TELE, GUDB):
  F1 of a detector     = F1 pooled over the records of that database (beats matched within +/-150 ms);
  loss of a detector   = F1 of the best of the competing detectors (the three 10 Hz detectors are not part of the
                         reference) minus its own F1; negative means it beat every competitor on that database.
Primary ranking: the mean loss over the eight databases (equal weight per database). Second ranking: the worst loss
over the eight databases, which shows catastrophic failures.
Rank intervals come from 1,000 bootstrap resamples of the records within each database (the same resample for
every detector, seed 1). Also written: the share of records with F1 below 90% and below 50% (equal weight per
database) and the spread (SD) of F1 over the databases. The spread is NOT used for ranking: a detector that is
uniformly poor has a small spread.

Writes robustness_ranking.csv/.md, robustness_gap_by_db.csv and fig_robustness_ranking.png/.pdf in --out.
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

UNSEEN = ["edb", "nsrdb", "qtdb", "twadb", "nstdb", "ltafdb", "tele", "gudb"]
COLS = ["EDB", "NSRDB", "QTDB", "TWADB", "NSTDB", "LTAFDB", "TELE", "GUDB"]
OURS = ["fusion", "minel", "titen"]
LABEL = {"fusion": "Fusion (10 Hz)", "minel": "MinEl (10 Hz)", "titen": "TiTen (10 Hz)", "gqrs": "WFDB gqrs",
         "xqrs": "WFDB xqrs", "energy": "Energy + find_peaks", "pyecg_matched": "Matched filter (py-ecg)"}


def f1_of(tp, fp, fn):
    return 200.0 * tp / np.maximum(2.0 * tp + fp + fn, 1e-12)


def load(results):
    for name in ("per_record.csv", "per_record.csv.gz"):
        f = os.path.join(results, name)
        if os.path.exists(f):
            R = pd.read_csv(f, dtype={"record": str}, keep_default_na=False, low_memory=False)
            if "variant" in R:
                R = R[(R.variant == "raw") & (R.tol_ms == 150)]
            return R[R.db.isin(UNSEEN)][["db", "record", "method", "tp", "fp", "fn"]].copy()
    sys.exit(f"no per_record.csv(.gz) in {results}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--B", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    g = load(a.results)
    for c in ("tp", "fp", "fn"):
        g[c] = g[c].astype(float)
    g["f1r"] = f1_of(g.tp, g.fp, g.fn)
    pooled = g.groupby(["method", "db"])[["tp", "fp", "fn"]].sum()
    pooled["f1"] = f1_of(pooled.tp, pooled.fp, pooled.fn)
    F = pooled.f1.unstack("db")[UNSEEN]
    if F.isna().any().any():
        sys.exit("a detector has no result on some database:\n" + str(F[F.isna().any(axis=1)]))
    meths = list(F.index)
    comp = [m for m in meths if m not in OURS]
    gap = F.loc[comp].max(axis=0) - F                     # loss against the best competitor, per database
    ew = g.groupby(["method", "db"]).f1r.agg(lt90=lambda x: (x < 90).mean() * 100, lt50=lambda x: (x < 50).mean() * 100)
    ew = ew.groupby("method").mean()

    T = pd.DataFrame({"name": [LABEL.get(m, m) for m in meths], "mean_F1": F.mean(axis=1), "worst_F1": F.min(axis=1),
                      "worst_loss": gap.max(axis=1), "worst_loss_db": gap.idxmax(axis=1).str.upper(),
                      "mean_loss": gap.mean(axis=1), "sd_across_db": F.std(axis=1, ddof=0),
                      "pct_records_F1_lt90": ew.lt90, "pct_records_F1_lt50": ew.lt50}, index=meths)
    T["rank_worst"] = T.worst_loss.rank(method="min").astype(int)
    T["rank_mean"] = T.mean_loss.rank(method="min").astype(int)

    # paired bootstrap over records within each database
    rng = np.random.default_rng(a.seed)
    arr = {}
    for db in UNSEEN:
        x = g[g.db == db].pivot_table(index="record", columns="method", values=["tp", "fp", "fn"], aggfunc="first")
        arr[db] = tuple(x[c][meths].to_numpy(float) for c in ("tp", "fp", "fn"))
    ic = [meths.index(m) for m in comp]
    rw, rm = np.zeros((a.B, len(meths)), int), np.zeros((a.B, len(meths)), int)
    for b in range(a.B):
        Fb = np.zeros((len(meths), len(UNSEEN)))
        for j, db in enumerate(UNSEEN):
            tp, fp, fn = arr[db]
            i = rng.integers(0, len(tp), len(tp))
            Fb[:, j] = f1_of(tp[i].sum(0), fp[i].sum(0), fn[i].sum(0))
        Sb = Fb[ic].max(axis=0) - Fb
        rw[b] = np.argsort(np.argsort(Sb.max(axis=1))) + 1
        rm[b] = np.argsort(np.argsort(Sb.mean(axis=1))) + 1
    for nm, r in (("worst", rw), ("mean", rm)):
        T[f"rank_{nm}_lo"] = np.percentile(r, 2.5, axis=0).astype(int)
        T[f"rank_{nm}_hi"] = np.percentile(r, 97.5, axis=0).astype(int)

    T = T.sort_values(["mean_loss", "worst_loss"])
    T.index.name = "method"
    T.round(2).to_csv(os.path.join(a.out, "robustness_ranking.csv"))
    gap.loc[T.index].round(2).rename(columns=dict(zip(UNSEEN, COLS))).to_csv(os.path.join(a.out, "robustness_gap_by_db.csv"))

    with open(os.path.join(a.out, "robustness_ranking.md"), "w") as f:
        f.write("# Robustness ranking (raw +/-150 ms, eight unseen databases)\n\n"
                "Loss = F1 points below the best competitor on a database (negative: better than every competitor). "
                "Rank intervals: 95% over 1,000 bootstrap resamples of records.\n\n"
                "| Detector | Mean loss | Rank (95% interval) | Worst loss (database) | Rank (95% interval) | Records F1 < 50% (%) |\n"
                "| :--- | ---: | :---: | ---: | :---: | ---: |\n")
        for m, r in T.iterrows():
            f.write(f"| {r['name']} | {r.mean_loss:.2f} | {r.rank_mean} ({r.rank_mean_lo}-{r.rank_mean_hi}) | "
                    f"{r.worst_loss:.2f} ({r.worst_loss_db}) | {r.rank_worst} ({r.rank_worst_lo}-{r.rank_worst_hi}) | {r.pct_records_F1_lt50:.1f} |\n")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import PowerNorm
    M = gap.loc[T.index]
    fig, ax = plt.subplots(figsize=(9.2, 8.6))
    im = ax.imshow(M.clip(lower=0).to_numpy(), cmap="YlOrBr", norm=PowerNorm(0.5, vmin=0, vmax=55), aspect="auto")
    ax.set_xticks(range(len(COLS)))
    ax.set_xticklabels(COLS)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(M)))
    ax.set_yticklabels([f"{i + 1}. {T.loc[m, 'name']}" for i, m in enumerate(M.index)])
    for t, m in zip(ax.get_yticklabels(), M.index):
        if m in OURS:
            t.set_color("#1b7a3a")
            t.set_fontweight("bold")
    for i in range(len(M)):
        for j in range(len(COLS)):
            v = M.iloc[i, j]
            ax.text(j, i, "0" if abs(v) < 0.05 else f"{v:.1f}", ha="center", va="center", fontsize=7,
                    color="white" if v > 22 else "#222")
    ax.axvline(4.5, color="#333", lw=1, ls="--")
    for i, m in enumerate(M.index):
        ax.text(8.2, i, f"{T.loc[m, 'mean_loss']:.1f}", ha="left", va="center", fontsize=7.5)
        ax.text(9.5, i, f"{T.loc[m, 'worst_loss']:.1f}", ha="left", va="center", fontsize=7.5)
    ax.text(8.2, -0.95, "mean", ha="left", fontsize=8, fontweight="bold")
    ax.text(9.5, -0.95, "worst", ha="left", fontsize=8, fontweight="bold")
    ax.set_xlim(-0.5, 10.4)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.01, ticks=[0, 1, 5, 15, 30, 50])
    cb.set_label("F1 points below the best competitor")
    fig.suptitle("F1 points lost to the best competitor, per unseen database (rows ranked by the mean over databases)",
                 x=0.02, ha="left", fontsize=9.5, y=0.995)
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(a.out, f"fig_robustness_ranking.{ext}"), dpi=220, bbox_inches="tight")
    print(T[["name", "mean_loss", "rank_mean", "rank_mean_lo", "rank_mean_hi", "worst_loss", "worst_loss_db", "rank_worst"]].round(2).to_string())
    print(f"wrote robustness_ranking.csv/.md, robustness_gap_by_db.csv and fig_robustness_ranking.png/.pdf in {a.out}")


if __name__ == "__main__":
    main()
