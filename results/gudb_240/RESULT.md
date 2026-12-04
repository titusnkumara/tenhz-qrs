# GUDB held-out evaluation: result

Pre-registered in [PREREGISTRATION.md](PREREGISTRATION.md) (commit 00f2c31) before any detector was run; run once
with tenhz-qrs 2.4.0 and the 21 competitors, no deviations.

## Statements (raw ±150 ms)

| Detector | Chest strap (primary), F1 | Statement | Einthoven II, F1 | Statement |
| :--- | :---: | :--- | :---: | :--- |
| **Fusion** | **99.75** | Tied with the best: highest F1, significantly better than 21 of 22 others, tied with kalidas2017 (99.67) | **99.70** | Tied with the best: highest F1, better than 21 of 22, tied with kalidas2017 (99.62) |
| MinEl | 99.23 | Behind: significantly worse than Fusion only | 99.48 | Behind: worse than Fusion only |
| TiTen | 99.04 | Behind: significantly worse than Fusion only | 99.34 | Behind: worse than Fusion only |

Fusion against kalidas2017: +0.08 F1 [−0.05, +0.21] on the chest strap and +0.09 [−0.10, +0.26] on Einthoven II.
The Wilcoxon test is significant in both, but the paired CI includes 0, so by the pre-registered rule they are tied.

## F1 by task (chest strap, ±150 ms)

| Detector | sitting | maths | walking | hand bike | jogging |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Fusion** | 99.96 | 99.92 | 99.99 | 99.76 | 99.34 |
| MinEl | 99.94 | 99.91 | 99.93 | 99.43 | 97.69 |
| TiTen | 99.47 | 99.46 | 99.74 | 99.35 | 97.76 |
| kalidas2017 | 99.83 | 99.88 | 99.84 | 99.66 | 99.31 |
| WFDB gqrs | 99.83 | 99.86 | 99.77 | 98.84 | 98.96 |
| hamilton2002 | 99.38 | 99.58 | 99.28 | 98.88 | 98.88 |
| neurokit | 98.77 | 99.34 | 98.55 | 99.34 | 97.51 |
| WFDB xqrs | 98.46 | 98.38 | 98.29 | 97.70 | 98.58 |

All detectors: `summary.md`, `paired_raw_150_gudb*.md`, `rr_error_gudb*.md`, `f1_by_task.csv`.
Heart rates stay below 180 bpm, so this database does not test the fast-beat weakness.

## Update (4 December 2026): matched filter added

The py-ecg-detectors matched filter, which had no GUDB result in the run above because the package was not installed in that environment, was run afterwards with the same code and records (`results/matched_filter_240/`). It scores 98.16 (chest strap) and 97.96 (Einthoven II). Fusion is significantly better than it on the chest strap (+1.6 F1 [1.0, 2.4]). With it included, Fusion is significantly better than 22 of 23 detectors on the chest strap, tied with kalidas2017. The pre-registered statements above are unchanged; the tables in this folder now include the matched filter.
