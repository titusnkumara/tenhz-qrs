# tenhz-qrs - QRS detection from 10 samples per second

**Accurate ECG QRS detection from a 10 Hz min-max representation of the signal.**

Three single-lead QRS detectors (`MinEl`, `TiTen` and `Fusion`) that operate on 10 values per second, compiled with Numba.

- **Accuracy:** Evaluated on 482 recordings (2,663 h, ~12 M beats) from 8 PhysioNet databases (`MITDB`, `SVDB`, `EDB`, `NSRDB`, `QTDB`, `TWADB`, `NSTDB`, `LTAFDB`). `Fusion` scores significantly higher F1 than all 21 competing detectors, on both the test set and the held-out `LTAFDB`, which was not used for tuning. `MinEl` and `TiTen` rank directly below it and are not significantly worse than any competitor.
- **Speed:** `TiTen` is the fastest of the three; `MinEl` takes 1.7× and `Fusion` 2.3× its runtime. Against the next three most accurate detectors (by test F1), `TiTen` runs 37-53× faster than `hamilton2002`, 71-109× faster than WFDB `xqrs` and 72-107× faster than `emrich2023`, with a mean RR interval error below 5 ms on the test set.
- **Determinism:** Identical detections on a Linux Xeon server and an Apple laptop.

**Method:** The ECG is band-pass filtered at its native sampling rate, and each 200 ms block is reduced to its minimum and maximum, giving 10 values per second. Detection runs on this 10 Hz stream; each detected beat is reported at the native-rate sample of its extremum.

## Installation

```bash
python3 -m venv .venv             # create a virtual environment
source .venv/bin/activate         # activate it
pip install -e .                  # core library (numpy, scipy, numba)
pip install -r requirements.txt   # competing detectors and plotting (pinned versions)
```

## Quickstart

```python
import tenhz

# Optional: compile the Numba kernels before timing
tenhz.warmup()

# Detect R-peaks (detector: "minel", "titen" or "fusion")
res = tenhz.detect(ecg, fs=250, detector="fusion")
print(res.locations)  # 0-based sample indices (int64)
print(res.peaks)      # ECG amplitude at each detected peak

# Sample indices only
locs = tenhz.qrs_locations(ecg, fs=250, detector="titen")
```

### Input requirements and notes
- Single-lead 1-D array in mV, at least **10 seconds** long, finite values only (no `NaN`/`Inf`).
- Filtering is zero-phase (`filtfilt`), so processing is offline.
- The first call compiles the Numba kernels and caches them locally; later runs load them from the cache.
- R-peak snap: each detection is moved to the R extremum of its QRS, with one QRS polarity per record decided on the first minute with a clear polarity (at most 10 min scanned, otherwise upright). `fusion` snaps both detectors with `MinEl`'s polarity. Pass `snap=False` for detections without this option.
- Long recordings : run `titen` and `fusion` on multi-day Holter recordings as they are; they recover from large transients and signal dropouts by default. Pass `recover=False` only to reproduce the detections of 2.1.0 and earlier.
- Recordings that start with artefact (e.g. rail saturation): handled by default since 2.3.0; `startup="2.2"` reproduces 2.2.0.
- `detector="fusion"` combines `MinEl` and `TiTen` on a shared 7–32 Hz stream using an RR-plausibility Viterbi decoder and an adaptive per-window switch. Its parameters were tuned on `MITDB` (excluding records `118` and `119`) and `SVDB` only.

## Real-time use

`detect` filters zero-phase over the whole recording. `tenhz.Stream` gives the same detectors with a fixed delay: each beat is reported once, a fixed latency after it occurs, using only the signal received up to then.

```python
s = tenhz.Stream(fs=250, detector="titen")   # latency: TiTen 0.5 s, MinEl 2 s, Fusion 5 s
for chunk in source:                          # any chunk size
    new_beats = s.push(chunk)                 # 0-based sample indices, final
new_beats = s.flush()                         # end of recording
```

Streaming against offline detection on the test set (274 recordings), records fed in 1 s chunks:

| Detector | Latency | ΔF1 | ΔRR error MAE (ms) |
| :--- | :---: | :---: | :---: |
| TiTen | 0.5 s | +0.03 | −0.01 |
| MinEl | 2 s | +0.00 | −0.10 |
| Fusion | 5 s | +0.00 | −0.07 |

Reproduce with `python scripts/paper_analyses.py stream`.

## Results

Top 7 of 24 detectors (all are shown in Figure 1). Beats are matched within ±150 ms. Results use the default settings.

**Version:** accuracy results and figures are for 2.4.0 (see [Changes in 2.4.0](#changes-in-240)). Runtimes, here and in [Runtime](#runtime), are from the 2.2.0 run at commit `c83dc21`; later changes alter detection time by less than 3%.

- **Test set:** 274 recordings (`EDB`, `NSRDB`, `QTDB`, `TWADB`, `NSTDB`).
- **Held out:** `LTAFDB`, 84 recordings, 1,961 h; `TELE` (telehealth ECG, dry handheld electrodes, Khamis et al. 2016), 250 recordings, 2 h, scored outside its visual artefact mask. `GUDB` (Glasgow University Database, chest strap; sitting to jogging), 123 recordings, 4.1 h, evaluated once under a [pre-registration](results/gudb_240/PREREGISTRATION.md) ([result](results/gudb_240/RESULT.md)).
- **RR error:** test set only.
- **Runtime:** relative to `TiTen`, measured on an Intel Xeon Platinum 8358 @ 2.60 GHz.
- **Significant:** the 95% paired bootstrap interval of the F1 difference excludes 0 and the Holm-corrected Wilcoxon p-value over records is below 0.05.

| Detector | Test F1 (%) | LTAFDB F1 (%) | TELE F1 (%) | GUDB F1 (%) | RR error MAE / RMSE (ms) | Runtime (TiTen = 1×) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Fusion (10 Hz)** | **99.59** | **99.07** | **95.40** | **99.75** | **4.2 / 8.8** | **2.3×** |
| **MinEl (10 Hz)** | **99.52** | **98.95** | **94.20** | **99.23** | **4.2 / 9.5** | **1.7×** |
| **TiTen (10 Hz)** | **99.49** | **98.70** | **90.82** | **99.04** | **4.1 / 8.9** | **1.0×** |
| hamilton2002 | 99.39 | 98.61 | 59.37 | 99.17 | 10.3 / 18.0 | 53× |
| WFDB `xqrs` | 99.37 | 97.77 | 59.16 | 98.31 | 4.5 / 10.1 | 109× |
| emrich2023 | 99.35 | 98.27 | 74.93 | 97.35 | 4.5 / 9.6 | 107× |
| WFDB `gqrs` | 99.04 | 97.37 | 95.30 | 99.41 | 4.7 / 9.9 | 317× |

On `TELE` two competitors outside this top 7 score higher than `Fusion`: neurokit 96.24 and khamis2016 96.05 (the detector written for this database). Neither difference, nor the one to WFDB `gqrs` (95.30), is significant. The matched filter (py-ecg-detectors) scores 59.83 on `TELE`, 97.58 on `LTAFDB` and 98.16 on `GUDB`; `Fusion` is significantly better on `TELE` (+35.6 [31.2, 40.2]) and on `GUDB` (+1.6 [1.0, 2.4]).

**Figure 1:** all 24 detectors.
- **A:** F1 on each of the 10 databases and the pooled test set.
- **B:** RR interval error, MAE / RMSE.
- **C:** runtime relative to `TiTen`.

<p align="center">
  <img src="figures/fig_comprehensive_raw150.png" alt="All detectors: F1 per database, RR error and runtime" width="100%">
</p>

**Figure 2:**
- **A:** test F1 against runtime.
- **B:** paired F1 difference between `Fusion` and each other detector, with 95% bootstrap confidence intervals, on the test set (274 recordings) and on the three held-out databases with equal weight per database (`LTAFDB`, `TELE`, `GUDB`; 457 recordings; `scripts/heldout_combined.py`). Held out, `Fusion` scores 98.08 and is significantly better than 22 of 23 detectors, tied with neurokit (97.86). Weighted per record instead, `TELE`'s 250 short recordings dominate and `Fusion` ranks third behind neurokit and WFDB `gqrs` ([results/heldout_240](results/heldout_240/weightings.csv)).

<p align="center">
  <img src="figures/fig_speed_accuracy_cleansweep.png" alt="Speed-accuracy trade-off and paired comparison" width="100%">
</p>

**Figure 3:** F1 against noise level on `NSTDB` (records 118 and 119 with added electrode-motion noise, 24 to −6 dB SNR), all 24 detectors. The dashed line is the best F1 any detector reaches at each noise level. `Fusion` is within 1.7 F1 points of it at every level and matches it at −6 dB.

<p align="center">
  <img src="figures/fig_nstdb_snr.png" alt="F1 against noise level on NSTDB" width="100%">
</p>

### Robustness across databases

How far does each detector fall behind the best competitor, database by database? On each of the eight databases that were not used for tuning (`EDB`, `NSRDB`, `QTDB`, `TWADB`, `NSTDB`, `LTAFDB`, `TELE`, `GUDB`), a detector's loss is the F1 of the best of the 21 competitors (the three 10 Hz detectors are not part of the reference) minus its own F1; a negative loss means it beat every competitor. Detectors are ranked by their mean loss over the eight databases (equal weight per database). The worst loss shows the largest single failure. F1 at ±150 ms, pooled over the records of each database.

| Rank | Detector | Mean loss | Worst loss (database) | Records with F1 < 50% (%) |
| ---: | :--- | ---: | ---: | ---: |
| 1 | **Fusion (10 Hz)** | -0.05 | 0.84 (TELE) | 0.8 |
| 2 | **MinEl (10 Hz)** | 0.40 | 2.04 (TELE) | 0.6 |
| 3 | **TiTen (10 Hz)** | 0.82 | 5.42 (TELE) | 1.1 |
| 4 | WFDB gqrs | 1.24 | 6.32 (NSTDB) | 0.2 |
| 5 | neurokit | 1.30 | 6.73 (NSRDB) | 0.5 |
| 6 | manikandan2012 | 1.83 | 6.28 (TELE) | 1.4 |
| 7 | elgendi2010 | 3.10 | 8.21 (NSRDB) | 0.6 |
| 8 | emrich2023 | 3.17 | 21.31 (TELE) | 4.7 |
| 9 | rodrigues2021 | 3.29 | 11.17 (TELE) | 0.7 |
| 10 | Energy + find_peaks | 3.95 | 7.62 (TELE) | 2.2 |
| 11 | kalidas2017 | 4.75 | 34.25 (TELE) | 7.6 |
| 12 | hamilton2002 | 5.14 | 36.87 (TELE) | 6.7 |
| 13 | WFDB xqrs | 5.19 | 37.08 (TELE) | 7.0 |
| 14 | pantompkins1985 | 5.63 | 36.26 (TELE) | 7.7 |
| 15 | khamis2016 | 6.16 | 13.71 (GUDB) | 1.3 |
| 16 | Matched filter (py-ecg) | 9.55 | 36.41 (TELE) | 10.3 |
| 17 | zong2003 | 12.44 | 18.05 (NSRDB) | 0.7 |
| 18 | engzeemod2012 | 12.83 | 53.31 (TELE) | 14.0 |
| 19 | nabian2018 | 15.27 | 38.17 (GUDB) | 13.0 |
| 20 | christov2004 | 16.66 | 44.01 (TELE) | 15.9 |
| 21 | ssf | 17.06 | 44.29 (TELE) | 20.5 |
| 22 | elgendi2013 | 18.21 | 42.32 (TELE) | 12.1 |
| 23 | martinez2004 | 33.60 | 52.88 (GUDB) | 43.9 |
| 24 | gamboa2008 | 43.85 | 50.72 (NSRDB) | 36.7 |

95% bootstrap rank intervals (1,000 resamples of records within each database, `scripts/robustness_ranking.py`): the top three keep ranks 1, 2 and 3; `WFDB gqrs` and neurokit are 4 to 5; manikandan2012 is 6; elgendi2010, emrich2023 and rodrigues2021 are 7 to 9; the energy baseline is 9 to 11. Ranked by the worst loss instead, the first three are the same and the energy baseline is 7th (6 to 8). `TELE` is the worst database for 16 of the 24 detectors. The spread of F1 across databases is in the CSV but is not used for ranking, because a detector that is uniformly poor has a small spread.

<p align="center">
  <img src="figures/fig_robustness_ranking.png" alt="F1 points lost to the best competitor on each unseen database" width="85%">
</p>

Data: `results/robustness_240/` (`robustness_ranking.csv`, `robustness_gap_by_db.csv`, `per_record.csv.gz`). Reproduce with `python scripts/robustness_ranking.py --results results/robustness_240 --out results/robustness_240` (a few seconds; no benchmark run needed).

### Notes on the competing detectors

All competing detectors run on the same single lead at its native sampling rate. NeuroKit2 methods use the NeuroKit2 cleaning method of the same name where one exists, and `neurokit` cleaning otherwise.

- **Matched filter (py-ecg-detectors):** the package has stock templates for 250 and 360 Hz only; for other sampling rates its 250 Hz template is resampled to the record's rate (`scripts/competitors.py`). Its `TELE` and `GUDB` results are in `results/matched_filter_240/` and were added to the tables after the first 2.4.0 run (`py-ecg-detectors==1.3.5`).
- **`ssf`:** NeuroKit2's default threshold finds no beats in ECG given in mV. The threshold is set to 600 (mV/s)², chosen on the training databases with `scripts/tune_ssf.py`.
- **NeuroKit2 errors:** the installed NeuroKit2 0.3.0 raises on some records for two methods, `manikandan2012` (41 records) and `emrich2023` (1 record, `LTAFDB` 113, which has a flat stretch of signal). Those records are re-run with patched copies of the two functions in `scripts/competitors.py`; every other record uses the installed code unchanged.

### Other approaches: a learned detector, compressed sensing, level-crossing

`results/external_240` compares Fusion with three approaches that need a different input or their own training data: the pretrained CNN of Yun et al (2022), the compressive-sensing matched filter of Da Poian et al (2018) and level-crossing sampling followed by gqrs (Zanoli et al 2020). F1 (%) at ±150 ms; the CNN is not scored on MITDB, QTDB or NSTDB, which it was trained on.

| Detector | EDB+NSRDB+TWADB pooled | LTAFDB | TELE | GUDB chest | Held-out, equal weight | Values per second | Detection time, one thread (s per h of ECG) |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| **Fusion (10 Hz)** | **99.66** | 99.07 | **95.40** | 99.75 | **98.08** | 10, fixed (each with a 5–8 bit block offset) | 0.028 |
| Yun 2022 CNN | 99.74 | 99.25 | 88.36 | 99.85 | 95.82 | 360 (full signal, resampled) | 4.0 |
| Level-crossing 7 bit + gqrs | 98.94 | 97.18 | 94.30 | 99.40 | 96.96 | 145–381 events on NSTDB, rising with noise (native: 360) | gqrs: 0.63 |
| CS matched filter, 75 % compression | 85.48 | 69.76 | 82.18 | 87.11 | 79.68 | a quarter of the native rate | — |
| CS matched filter, 20 measurements/s | 72.77 | 62.11 | 58.06 | 68.34 | 62.84 | 20 (twice the min–max stream) | — |

Running them: `python scripts/benchmark_three.py --methods csmf_cr75 csmf_m30 lc6_gqrs lc7_gqrs ...`; for the CNN, clone https://github.com/dactylogram/ECG_peak_detection (no licence, not included here), install `pip install -e .[external]`, run `scripts/external/yun2022_detect.py`, then `TENHZ_YUN_DIR=<its --out> python scripts/benchmark_three.py --methods yun2022 ...`.

## Reproducing the benchmark

**Runtime:** The full benchmark takes about 54 hours of total compute, almost all of it in the slower competing detectors. Run it with several workers unless you need single-process timings.

```bash
# Download the PhysioNet databases into data/
python scripts/download_physionet.py --dbs mitdb svdb edb nsrdb qtdb twadb nstdb ltafdb

# Run all detectors on all 8 databases (10 parallel workers)
python scripts/benchmark_three.py --data data --dbs mitdb svdb edb nsrdb qtdb twadb nstdb ltafdb --methods all --out results/benchmark_v1 --workers 10

# Build the figures
python scripts/plot_figures.py --results results/benchmark_v1 --out figures/

# Build the NSTDB noise-level figure
python scripts/plot_nstdb_snr.py --results results/benchmark_v1 --out figures/

# Print the runtime table below
python scripts/runtime_table.py results/benchmark_v1
```

The paper's further analyses (representation ablation, HRV agreement, timing jitter, streaming, Figure 1) run from one script: `python scripts/paper_analyses.py all --data data --out results/paper_240`. Results for 2.4.0 are in `results/paper_240/` (2.3.0: `results/paper_230/`).

Use the pinned versions in `requirements.txt`. Other versions of the competing libraries, WFDB in particular, can change those detectors' results; `MinEl`, `TiTen` and `Fusion` are unaffected. `run_info.json` in the results folder records the library versions, CPU, worker count and wall-clock time of a run.

## Runtime

Version 2.2.0 (commit `c83dc21`). Intel Xeon Platinum 8358 @ 2.60 GHz, 30 vCPUs, 222 GB RAM. Times are detection only (reading files, saving detections and RR statistics are excluded), summed over all 482 recordings, run with 30 parallel workers.

| Detector | Total time | Share |
| :--- | :---: | :---: |
| `martinez2004` | 892.1 min (14.9 h) | 27.5% |
| `christov2004` | 523.0 min (8.7 h) | 16.1% |
| `zong2003` | 501.9 min (8.4 h) | 15.5% |
| `WFDB gqrs` | 295.5 min (4.9 h) | 9.1% |
| `engzeemod2012` | 233.0 min (3.9 h) | 7.2% |
| `khamis2016` | 163.3 min (2.7 h) | 5.0% |
| 15 other detectors combined | 625.4 min (10.4 h) | 19.3% |
| **Fusion (10 Hz)** | **2.6 min (156 s)** | **0.08%** |
| **MinEl (10 Hz)** | **1.8 min (111 s)** | **0.06%** |
| **TiTen (10 Hz)** | **1.0 min (62 s)** | **0.03%** |
| **All 24 detectors** | **3,239.8 min (54.0 h)** | **100%** |

Total wall-clock time for the full benchmark with 30 workers: **114 min**.

## Citation

If you use `tenhz` in your research, please cite:

```bibtex
@article{jayarathna2026tenhz,
  title   = {MinEl and TiTen: QRS Detection from a 10 Hz Min-Max Representation of the ECG},
  author  = {Jayarathna, Titus},
  year    = {2026}
}
```

## Changes in 2.4.0

`Fusion` finds more beats at high heart rates: above 180 bpm its sensitivity rises from 84.29% to 87.25% (PPV 99.05%).
Inside `Fusion`, `TiTen` now runs without its width test, and the decoder was retuned on the training databases (clean,
synthetic noise, and time-compressed copies for fast beats). Standalone `MinEl` and `TiTen` are unchanged, and no
database loses more than 0.1 F1. `tenhz.fusion.run_chain(ecg, fs, params=tenhz.fusion.FUSION_2_3)` reproduces 2.3.x.
Design record: [results/fusion_240/DESIGN.md](results/fusion_240/DESIGN.md).

| Detector | Test F1 | LTAFDB F1 | TELE F1 | Se >180 bpm |
| :--- | :---: | :---: | :---: | :---: |
| **Fusion 2.4.0** | **99.59** | **99.07** | **95.40** | **87.25** |
| Fusion 2.3.1 | 99.60 | 99.05 | 94.85 | 84.29 |

## Changes in 2.3.1

Adds `tenhz.Stream` for real-time use with a fixed latency (see [Real-time use](#real-time-use)) and `scripts/paper_analyses.py` with its results in `results/paper_230/`. Detections are unchanged from 2.3.0.

## Changes in 2.3.0

`TiTen` no longer loses recordings that start with rail-saturated signal, which is common with handheld telehealth devices: on `TELE` its F1 rises from 62.49 to 90.82. Its levels now start from a quiet 2 s block of the first 10 s, implausibly large peaks are ignored, and a 5 s watchdog re-initialises the levels. `MinEl` and the `Fusion` decoder are unchanged, and no other database moves by more than 0.1 F1. `startup="2.2"` reproduces 2.2.0.

The fix was designed after the `TELE` failure was found, on training data and synthetic clipped starts only. One acceptance rule was relaxed after the result; see [results/startup_230/PREREGISTRATION.md](results/startup_230/PREREGISTRATION.md).

| Detector | Test F1 | LTAFDB F1 | TELE F1 |
| :--- | :---: | :---: | :---: |
| **TiTen 2.3.0** | **99.49** | **98.70** | **90.82** |
| TiTen 2.2.0 | 99.48 | 98.68 | 62.49 |
| **Fusion 2.3.0** | **99.60** | **99.05** | **94.85** |
| Fusion 2.2.0 | 99.60 | 99.05 | 93.66 |

## Changes in 2.2.0

2.2.0 changes only the `Fusion` decoder: its local median RR now comes from a first decoding pass instead of from agreed `MinEl` beats only (in stretches where the two detectors disagree that median was about twice the true RR, so true beats were skipped, mostly at high heart rates), and candidates much smaller than the local beat amplitude are penalised. The eight decoder values were tuned on the training databases (`MITDB` without 118 and 119, `SVDB`, clean and with synthetic noise) only. `MinEl` and `TiTen` are unchanged. The 2.1 decoder stays available: `tenhz.fusion.run_chain(ecg, fs, params=tenhz.fusion.FUSION_2_1)`.

F1 (%) with the default settings, beats matched within ±150 ms, same records as above. Fusion 2.1.1 values are from the 2.1.1 benchmark run.

| Detector | Test F1 | LTAFDB F1 | NSTDB F1 | LTAFDB sensitivity ≥ 180 bpm |
| :--- | :---: | :---: | :---: | :---: |
| **Fusion 2.2.0** | **99.60** | **99.05** | **92.19** | **81.5** |
| Fusion 2.1.1 | 99.60 | 99.01 | 91.95 | 76.9 |
| MinEl (unchanged) | 99.52 | 98.95 | 90.78 | 71.7 |
| TiTen (unchanged) | 99.48 | 98.68 | 91.69 | 75.1 |
