# Paired comparison: raw F1 at +/-150 ms [GUDBE — held out, nothing tuned on it]

106 held-out GUDBE records. Difference = reference minus comparator, in F1 points, pooled over records; CI from 2000 paired bootstrap resamples of records (the same resample for every detector, stratified by database); p from a Wilcoxon signed-rank test on per-record F1, Holm-corrected over the comparators of that reference. The two tests answer different questions: the CI is on pooled F1 (every beat counts equally, so long records weigh more), the Wilcoxon test on the typical record (every record counts equally). A comparison is marked only when both agree: CI excludes 0 and p(Holm) < 0.05.

## MinEl (10 Hz) against each other detector (reference F1 99.48)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.70 | -0.22 [-0.42, -0.06] | 0.0105 | 6 / 25 / 75 | reference worse |
| kalidas2017 | 99.62 | -0.14 [-0.50, +0.17] | 0.00921 | 53 / 19 / 34 |  |
| emrich2023 | 99.52 | -0.04 [-0.22, +0.11] | 0.641 | 15 / 20 / 71 |  |
| WFDB xqrs | 99.47 | +0.01 [-0.19, +0.19] | 0.388 | 27 / 18 / 61 |  |
| TiTen (10 Hz) | 99.34 | +0.14 [+0.04, +0.26] | 0.171 | 17 / 12 / 77 |  |
| rodrigues2021 | 99.31 | +0.17 [-0.01, +0.32] | 7.13e-08 | 69 / 13 / 24 |  |
| manikandan2012 | 99.24 | +0.24 [+0.02, +0.48] | 0.004 | 32 / 10 / 64 | reference better |
| neurokit | 99.20 | +0.28 [+0.12, +0.45] | 0.000117 | 52 / 16 / 38 | reference better |
| elgendi2010 | 99.11 | +0.37 [+0.12, +0.66] | 1.01e-06 | 61 / 11 / 34 | reference better |
| WFDB gqrs | 98.84 | +0.64 [+0.13, +1.25] | 0.000339 | 56 / 15 / 35 | reference better |
| Energy + find_peaks (baseline) | 98.53 | +0.95 [+0.49, +1.50] | 0.0174 | 24 / 12 / 70 | reference better |
| pantompkins1985 | 98.39 | +1.09 [+0.26, +2.10] | 7.79e-08 | 71 / 9 / 26 | reference better |
| hamilton2002 | 98.17 | +1.31 [+0.58, +2.22] | 6.32e-11 | 84 / 9 / 13 | reference better |
| Matched filter (py-ecg-detectors) | 97.96 | +1.52 [+1.04, +2.02] | 2.6e-13 | 93 / 3 / 10 | reference better |
| khamis2016 | 96.22 | +3.26 [+1.95, +4.87] | 4.76e-08 | 46 / 9 / 51 | reference better |
| ssf | 96.12 | +3.36 [+1.79, +5.04] | 1.82e-06 | 41 / 10 / 55 | reference better |
| engzeemod2012 | 95.63 | +3.85 [+2.48, +5.45] | 1.04e-13 | 88 / 7 / 11 | reference better |
| christov2004 | 95.33 | +4.15 [+1.76, +6.89] | 2.49e-10 | 73 / 8 / 25 | reference better |
| zong2003 | 90.69 | +8.80 [+6.67, +10.96] | 5.81e-14 | 87 / 6 / 13 | reference better |
| nabian2018 | 86.26 | +13.22 [+7.95, +19.27] | 1.29e-14 | 89 / 5 / 12 | reference better |
| elgendi2013 | 86.15 | +13.33 [+10.88, +15.89] | 3.19e-16 | 96 / 2 / 8 | reference better |
| martinez2004 | 74.19 | +25.29 [+19.73, +31.60] | 1.28e-13 | 79 / 3 / 24 | reference better |
| gamboa2008 | 59.46 | +40.02 [+37.85, +42.11] | 9.18e-18 | 106 / 0 / 0 | reference better |

## TiTen (10 Hz) against each other detector (reference F1 99.34)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.70 | -0.36 [-0.60, -0.16] | 0.000692 | 2 / 21 / 83 | reference worse |
| kalidas2017 | 99.62 | -0.27 [-0.67, +0.06] | 0.13 | 48 / 17 / 41 |  |
| emrich2023 | 99.52 | -0.18 [-0.36, -0.04] | 0.159 | 11 / 17 / 78 |  |
| MinEl (10 Hz) | 99.48 | -0.14 [-0.26, -0.04] | 0.159 | 12 / 17 / 77 |  |
| WFDB xqrs | 99.47 | -0.13 [-0.34, +0.06] | 0.828 | 23 / 15 / 68 |  |
| rodrigues2021 | 99.31 | +0.03 [-0.20, +0.22] | 0.000651 | 71 / 14 / 21 |  |
| manikandan2012 | 99.24 | +0.10 [-0.12, +0.31] | 0.102 | 34 / 11 / 61 |  |
| neurokit | 99.20 | +0.14 [-0.04, +0.32] | 0.00483 | 48 / 14 / 44 |  |
| elgendi2010 | 99.11 | +0.23 [-0.00, +0.49] | 0.000683 | 57 / 12 / 37 |  |
| WFDB gqrs | 98.84 | +0.50 [-0.02, +1.11] | 0.00323 | 56 / 14 / 36 |  |
| Energy + find_peaks (baseline) | 98.53 | +0.82 [+0.39, +1.29] | 0.0403 | 25 / 10 / 71 | reference better |
| pantompkins1985 | 98.39 | +0.95 [+0.10, +1.98] | 5.6e-06 | 73 / 11 / 22 | reference better |
| hamilton2002 | 98.17 | +1.17 [+0.44, +2.09] | 1.1e-09 | 84 / 9 / 13 | reference better |
| Matched filter (py-ecg-detectors) | 97.96 | +1.38 [+0.90, +1.87] | 1.48e-12 | 93 / 6 / 7 | reference better |
| khamis2016 | 96.22 | +3.12 [+1.83, +4.70] | 6.46e-08 | 48 / 5 / 53 | reference better |
| ssf | 96.12 | +3.22 [+1.67, +4.88] | 3.78e-06 | 40 / 6 / 60 | reference better |
| engzeemod2012 | 95.63 | +3.71 [+2.41, +5.24] | 5.63e-14 | 87 / 5 / 14 | reference better |
| christov2004 | 95.33 | +4.01 [+1.66, +6.74] | 3.21e-09 | 76 / 8 / 22 | reference better |
| zong2003 | 90.69 | +8.66 [+6.53, +10.82] | 1.79e-13 | 90 / 6 / 10 | reference better |
| nabian2018 | 86.26 | +13.08 [+7.85, +19.12] | 1.74e-14 | 90 / 3 / 13 | reference better |
| elgendi2013 | 86.15 | +13.19 [+10.72, +15.73] | 5.64e-16 | 94 / 3 / 9 | reference better |
| martinez2004 | 74.19 | +25.15 [+19.64, +31.44] | 3.03e-13 | 78 / 0 / 28 | reference better |
| gamboa2008 | 59.46 | +39.89 [+37.68, +41.99] | 9.18e-18 | 106 / 0 / 0 | reference better |

## Fusion (10 Hz, exploratory) against each other detector (reference F1 99.70)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| kalidas2017 | 99.62 | +0.09 [-0.10, +0.26] | 0.000599 | 51 / 9 / 46 |  |
| emrich2023 | 99.52 | +0.18 [+0.03, +0.39] | 0.011 | 17 / 7 / 82 | reference better |
| MinEl (10 Hz) | 99.48 | +0.22 [+0.06, +0.42] | 0.00419 | 25 / 6 / 75 | reference better |
| WFDB xqrs | 99.47 | +0.23 [+0.09, +0.41] | 0.00156 | 29 / 8 / 69 | reference better |
| TiTen (10 Hz) | 99.34 | +0.36 [+0.16, +0.60] | 0.000461 | 21 / 2 / 83 | reference better |
| rodrigues2021 | 99.31 | +0.39 [+0.27, +0.52] | 7.31e-11 | 78 / 6 / 22 | reference better |
| manikandan2012 | 99.24 | +0.46 [+0.28, +0.67] | 2.58e-06 | 41 / 5 / 60 | reference better |
| neurokit | 99.20 | +0.50 [+0.24, +0.82] | 1.45e-06 | 53 / 8 / 45 | reference better |
| elgendi2010 | 99.11 | +0.59 [+0.34, +0.93] | 7.64e-09 | 61 / 6 / 39 | reference better |
| WFDB gqrs | 98.84 | +0.87 [+0.41, +1.42] | 2.58e-06 | 57 / 10 / 39 | reference better |
| Energy + find_peaks (baseline) | 98.53 | +1.18 [+0.60, +1.79] | 0.000599 | 27 / 7 / 72 | reference better |
| pantompkins1985 | 98.39 | +1.31 [+0.53, +2.27] | 3.47e-09 | 77 / 9 / 20 | reference better |
| hamilton2002 | 98.17 | +1.53 [+0.87, +2.37] | 3.13e-12 | 85 / 7 / 14 | reference better |
| Matched filter (py-ecg-detectors) | 97.96 | +1.74 [+1.34, +2.22] | 6.3e-16 | 97 / 2 / 7 | reference better |
| khamis2016 | 96.22 | +3.48 [+2.10, +5.16] | 1.19e-08 | 51 / 5 / 50 | reference better |
| ssf | 96.12 | +3.58 [+1.92, +5.33] | 1.47e-07 | 43 / 3 / 60 | reference better |
| engzeemod2012 | 95.63 | +4.07 [+2.65, +5.67] | 4.98e-15 | 90 / 1 / 15 | reference better |
| christov2004 | 95.33 | +4.37 [+2.02, +7.10] | 3.13e-12 | 76 / 4 / 26 | reference better |
| zong2003 | 90.69 | +9.02 [+6.90, +11.19] | 4.76e-15 | 92 / 5 / 9 | reference better |
| nabian2018 | 86.26 | +13.44 [+8.16, +19.57] | 3.4e-15 | 91 / 1 / 14 | reference better |
| elgendi2013 | 86.15 | +13.55 [+11.01, +16.14] | 3.92e-16 | 96 / 0 / 10 | reference better |
| martinez2004 | 74.19 | +25.51 [+19.94, +31.91] | 1.95e-13 | 79 / 0 / 27 | reference better |
| gamboa2008 | 59.46 | +40.25 [+38.19, +42.30] | 9.18e-18 | 106 / 0 / 0 | reference better |

