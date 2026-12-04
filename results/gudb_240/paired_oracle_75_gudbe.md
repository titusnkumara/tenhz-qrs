# Paired comparison: offset-corrected (oracle) F1 at +/-75 ms [GUDBE — held out, nothing tuned on it]

106 held-out GUDBE records. Difference = reference minus comparator, in F1 points, pooled over records; CI from 2000 paired bootstrap resamples of records (the same resample for every detector, stratified by database); p from a Wilcoxon signed-rank test on per-record F1, Holm-corrected over the comparators of that reference. The two tests answer different questions: the CI is on pooled F1 (every beat counts equally, so long records weigh more), the Wilcoxon test on the typical record (every record counts equally). A comparison is marked only when both agree: CI excludes 0 and p(Holm) < 0.05.

## MinEl (10 Hz) against each other detector (reference F1 99.29)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.50 | -0.22 [-0.43, -0.04] | 0.0135 | 6 / 24 / 76 | reference worse |
| rodrigues2021 | 99.20 | +0.09 [-0.14, +0.27] | 2.82e-06 | 68 / 14 / 24 |  |
| TiTen (10 Hz) | 99.19 | +0.10 [-0.03, +0.25] | 0.883 | 15 / 14 / 77 |  |
| kalidas2017 | 99.05 | +0.24 [-0.15, +0.59] | 1.24e-08 | 81 / 12 / 13 |  |
| emrich2023 | 99.03 | +0.26 [-0.04, +0.61] | 0.883 | 19 / 18 / 69 |  |
| neurokit | 98.88 | +0.40 [+0.18, +0.68] | 1.48e-05 | 56 / 14 / 36 | reference better |
| WFDB xqrs | 98.81 | +0.47 [+0.15, +0.90] | 0.0135 | 33 / 14 / 59 | reference better |
| manikandan2012 | 98.72 | +0.57 [+0.27, +0.93] | 3.45e-05 | 34 / 7 / 65 | reference better |
| elgendi2010 | 98.62 | +0.66 [+0.32, +1.03] | 1.53e-08 | 67 / 8 / 31 | reference better |
| WFDB gqrs | 98.61 | +0.67 [+0.20, +1.25] | 5.07e-05 | 56 / 14 / 36 | reference better |
| Energy + find_peaks (baseline) | 98.15 | +1.13 [+0.54, +1.83] | 0.0222 | 23 / 12 / 71 | reference better |
| ssf | 96.10 | +3.19 [+1.65, +4.87] | 1.82e-06 | 41 / 10 / 55 | reference better |
| khamis2016 | 95.61 | +3.67 [+2.18, +5.47] | 1.53e-08 | 48 / 8 / 50 | reference better |
| hamilton2002 | 94.91 | +4.38 [+3.04, +5.89] | 5.26e-14 | 91 / 5 / 10 | reference better |
| engzeemod2012 | 94.58 | +4.70 [+3.10, +6.49] | 1.66e-15 | 94 / 5 / 7 | reference better |
| pantompkins1985 | 94.02 | +5.27 [+3.44, +7.26] | 3.51e-14 | 92 / 4 / 10 | reference better |
| Matched filter (py-ecg-detectors) | 91.91 | +7.38 [+5.90, +8.98] | 2.74e-17 | 103 / 0 / 3 | reference better |
| christov2004 | 90.86 | +8.43 [+5.19, +11.96] | 1.66e-15 | 91 / 2 / 13 | reference better |
| zong2003 | 85.55 | +13.73 [+11.14, +16.36] | 2.8e-16 | 98 / 2 / 6 | reference better |
| nabian2018 | 84.77 | +14.52 [+8.86, +20.96] | 1.04e-14 | 89 / 5 / 12 | reference better |
| elgendi2013 | 84.60 | +14.68 [+11.81, +17.71] | 2.9e-16 | 96 / 2 / 8 | reference better |
| martinez2004 | 73.65 | +25.63 [+20.01, +32.03] | 9.94e-14 | 79 / 3 / 24 | reference better |
| gamboa2008 | 29.42 | +69.86 [+68.32, +71.26] | 9.18e-18 | 106 / 0 / 0 | reference better |

## TiTen (10 Hz) against each other detector (reference F1 99.19)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.50 | -0.32 [-0.53, -0.13] | 0.00124 | 3 / 20 / 83 | reference worse |
| MinEl (10 Hz) | 99.29 | -0.10 [-0.25, +0.03] | 1 | 14 / 15 / 77 |  |
| rodrigues2021 | 99.20 | -0.01 [-0.26, +0.20] | 0.000549 | 70 / 15 / 21 |  |
| kalidas2017 | 99.05 | +0.14 [-0.23, +0.47] | 6.31e-07 | 76 / 12 / 18 |  |
| emrich2023 | 99.03 | +0.16 [-0.12, +0.52] | 1 | 16 / 15 / 75 |  |
| neurokit | 98.88 | +0.30 [+0.05, +0.60] | 0.000231 | 53 / 12 / 41 | reference better |
| WFDB xqrs | 98.81 | +0.37 [+0.03, +0.78] | 0.0151 | 30 / 10 / 66 | reference better |
| manikandan2012 | 98.72 | +0.47 [+0.17, +0.80] | 0.000899 | 38 / 8 / 60 | reference better |
| elgendi2010 | 98.62 | +0.56 [+0.27, +0.88] | 8.31e-07 | 62 / 9 / 35 | reference better |
| WFDB gqrs | 98.61 | +0.57 [+0.09, +1.16] | 0.00162 | 57 / 14 / 35 | reference better |
| Energy + find_peaks (baseline) | 98.15 | +1.03 [+0.46, +1.71] | 0.0182 | 25 / 10 / 71 | reference better |
| ssf | 96.10 | +3.09 [+1.56, +4.70] | 1.33e-05 | 39 / 7 / 60 | reference better |
| khamis2016 | 95.61 | +3.57 [+2.09, +5.42] | 5.04e-08 | 49 / 5 / 52 | reference better |
| hamilton2002 | 94.91 | +4.28 [+2.94, +5.81] | 9.89e-14 | 91 / 6 / 9 | reference better |
| engzeemod2012 | 94.58 | +4.60 [+3.06, +6.30] | 2.47e-15 | 93 / 4 / 9 | reference better |
| pantompkins1985 | 94.02 | +5.17 [+3.33, +7.17] | 6.31e-14 | 92 / 5 / 9 | reference better |
| Matched filter (py-ecg-detectors) | 91.91 | +7.28 [+5.83, +8.83] | 1.88e-17 | 104 / 0 / 2 | reference better |
| christov2004 | 90.86 | +8.33 [+5.11, +11.80] | 2.39e-15 | 94 / 1 / 11 | reference better |
| zong2003 | 85.55 | +13.63 [+11.02, +16.21] | 3.12e-16 | 99 / 2 / 5 | reference better |
| nabian2018 | 84.77 | +14.42 [+8.85, +20.81] | 1.36e-14 | 90 / 3 / 13 | reference better |
| elgendi2013 | 84.60 | +14.58 [+11.66, +17.60] | 5.29e-16 | 94 / 3 / 9 | reference better |
| martinez2004 | 73.65 | +25.53 [+19.96, +31.92] | 2.36e-13 | 78 / 0 / 28 | reference better |
| gamboa2008 | 29.42 | +69.76 [+68.23, +71.17] | 9.18e-18 | 106 / 0 / 0 | reference better |

## Fusion (10 Hz, exploratory) against each other detector (reference F1 99.50)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.29 | +0.22 [+0.04, +0.43] | 0.00296 | 24 / 6 / 76 | reference better |
| rodrigues2021 | 99.20 | +0.31 [+0.17, +0.45] | 2.84e-08 | 74 / 10 / 22 | reference better |
| TiTen (10 Hz) | 99.19 | +0.32 [+0.13, +0.53] | 0.000775 | 20 / 3 / 83 | reference better |
| kalidas2017 | 99.05 | +0.46 [+0.25, +0.69] | 7.13e-10 | 79 / 7 / 20 | reference better |
| emrich2023 | 99.03 | +0.48 [+0.15, +0.92] | 0.00138 | 21 / 7 / 78 | reference better |
| neurokit | 98.88 | +0.62 [+0.30, +1.04] | 3.19e-07 | 58 / 5 / 43 | reference better |
| WFDB xqrs | 98.81 | +0.69 [+0.31, +1.15] | 0.000118 | 33 / 7 / 66 | reference better |
| manikandan2012 | 98.72 | +0.78 [+0.43, +1.19] | 7.15e-07 | 43 / 4 / 59 | reference better |
| elgendi2010 | 98.62 | +0.88 [+0.56, +1.27] | 6.5e-11 | 68 / 2 / 36 | reference better |
| WFDB gqrs | 98.61 | +0.89 [+0.44, +1.45] | 9.6e-06 | 59 / 10 / 37 | reference better |
| Energy + find_peaks (baseline) | 98.15 | +1.35 [+0.64, +2.17] | 0.000775 | 27 / 7 / 72 | reference better |
| ssf | 96.10 | +3.41 [+1.79, +5.12] | 3.19e-07 | 43 / 3 / 60 | reference better |
| khamis2016 | 95.61 | +3.89 [+2.32, +5.80] | 1.1e-08 | 52 / 5 / 49 | reference better |
| hamilton2002 | 94.91 | +4.60 [+3.28, +6.13] | 1.35e-15 | 94 / 3 / 9 | reference better |
| engzeemod2012 | 94.58 | +4.92 [+3.25, +6.74] | 3.56e-16 | 96 / 0 / 10 | reference better |
| pantompkins1985 | 94.02 | +5.49 [+3.71, +7.45] | 1.34e-15 | 96 / 2 / 8 | reference better |
| Matched filter (py-ecg-detectors) | 91.91 | +7.60 [+6.09, +9.20] | 1.88e-17 | 104 / 0 / 2 | reference better |
| christov2004 | 90.86 | +8.65 [+5.40, +12.15] | 1e-15 | 93 / 0 / 13 | reference better |
| zong2003 | 85.55 | +13.95 [+11.35, +16.58] | 1.45e-16 | 99 / 2 / 5 | reference better |
| nabian2018 | 84.77 | +14.74 [+9.12, +21.21] | 2.55e-15 | 91 / 1 / 14 | reference better |
| elgendi2013 | 84.60 | +14.90 [+11.94, +18.00] | 3.56e-16 | 96 / 0 / 10 | reference better |
| martinez2004 | 73.65 | +25.85 [+20.22, +32.25] | 1.61e-13 | 79 / 0 / 27 | reference better |
| gamboa2008 | 29.42 | +70.08 [+68.63, +71.41] | 9.18e-18 | 106 / 0 / 0 | reference better |

