# Paired comparison: raw F1 at +/-150 ms [GUDB — held out, nothing tuned on it]

123 held-out GUDB records. Difference = reference minus comparator, in F1 points, pooled over records; CI from 2000 paired bootstrap resamples of records (the same resample for every detector, stratified by database); p from a Wilcoxon signed-rank test on per-record F1, Holm-corrected over the comparators of that reference. The two tests answer different questions: the CI is on pooled F1 (every beat counts equally, so long records weigh more), the Wilcoxon test on the typical record (every record counts equally). A comparison is marked only when both agree: CI excludes 0 and p(Holm) < 0.05.

## MinEl (10 Hz) against each other detector (reference F1 99.23)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.75 | -0.52 [-0.89, -0.22] | 0.00222 | 10 / 36 / 77 | reference worse |
| kalidas2017 | 99.67 | -0.44 [-0.80, -0.12] | 1 | 52 / 33 / 38 |  |
| WFDB gqrs | 99.41 | -0.18 [-0.49, +0.12] | 1 | 56 / 29 / 38 |  |
| hamilton2002 | 99.17 | +0.06 [-0.27, +0.39] | 0.000363 | 73 / 18 / 32 |  |
| TiTen (10 Hz) | 99.04 | +0.20 [-0.05, +0.51] | 1 | 22 / 31 / 70 |  |
| elgendi2010 | 98.95 | +0.28 [+0.02, +0.57] | 0.000175 | 65 / 18 / 40 | reference better |
| rodrigues2021 | 98.85 | +0.39 [+0.18, +0.60] | 5.68e-08 | 81 / 11 / 31 | reference better |
| neurokit | 98.60 | +0.63 [+0.07, +1.38] | 0.155 | 59 / 29 / 35 |  |
| WFDB xqrs | 98.31 | +0.92 [-0.09, +2.26] | 1 | 31 / 31 / 61 |  |
| Matched filter (py-ecg-detectors) | 98.16 | +1.07 [+0.45, +1.88] | 1.35e-09 | 96 / 13 / 14 | reference better |
| pantompkins1985 | 98.14 | +1.10 [+0.05, +2.39] | 0.039 | 60 / 23 / 40 | reference better |
| manikandan2012 | 97.47 | +1.76 [+0.52, +3.35] | 0.00673 | 38 / 17 / 68 | reference better |
| emrich2023 | 97.35 | +1.88 [+0.02, +4.27] | 1 | 28 / 30 / 65 |  |
| ssf | 95.07 | +4.16 [+1.87, +7.17] | 6e-05 | 44 / 17 / 62 | reference better |
| Energy + find_peaks (baseline) | 94.34 | +4.89 [+2.86, +7.23] | 1.85e-07 | 54 / 16 / 53 | reference better |
| engzeemod2012 | 90.43 | +8.81 [+6.03, +12.00] | 7.03e-13 | 98 / 11 / 14 | reference better |
| christov2004 | 90.12 | +9.12 [+6.23, +12.06] | 1.01e-08 | 69 / 15 / 39 | reference better |
| khamis2016 | 85.96 | +13.27 [+10.13, +16.31] | 5.83e-14 | 85 / 7 / 31 | reference better |
| zong2003 | 84.22 | +15.01 [+12.56, +17.57] | 1.03e-17 | 108 / 9 / 6 | reference better |
| elgendi2013 | 71.64 | +27.59 [+24.18, +31.04] | 6.33e-20 | 119 / 0 / 4 | reference better |
| nabian2018 | 61.50 | +37.73 [+30.17, +45.07] | 1.49e-18 | 112 / 2 / 9 | reference better |
| gamboa2008 | 61.03 | +38.20 [+36.44, +39.94] | 1.45e-20 | 123 / 0 / 0 | reference better |
| martinez2004 | 46.79 | +52.44 [+43.78, +60.41] | 7.42e-19 | 112 / 0 / 11 | reference better |

## TiTen (10 Hz) against each other detector (reference F1 99.04)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.75 | -0.72 [-1.13, -0.35] | 0.000325 | 6 / 32 / 85 | reference worse |
| kalidas2017 | 99.67 | -0.63 [-1.03, -0.28] | 1 | 43 / 29 / 51 |  |
| WFDB gqrs | 99.41 | -0.37 [-0.75, -0.01] | 1 | 50 / 23 / 50 |  |
| MinEl (10 Hz) | 99.23 | -0.20 [-0.51, +0.05] | 1 | 31 / 22 / 70 |  |
| hamilton2002 | 99.17 | -0.14 [-0.51, +0.21] | 0.00404 | 72 / 16 / 35 |  |
| elgendi2010 | 98.95 | +0.08 [-0.33, +0.46] | 0.00692 | 61 / 18 / 44 |  |
| rodrigues2021 | 98.85 | +0.19 [-0.14, +0.49] | 3.17e-05 | 83 / 18 / 22 |  |
| neurokit | 98.60 | +0.44 [+0.03, +0.99] | 0.0353 | 55 / 20 / 48 | reference better |
| WFDB xqrs | 98.31 | +0.73 [-0.08, +1.81] | 1 | 27 / 24 / 72 |  |
| Matched filter (py-ecg-detectors) | 98.16 | +0.88 [+0.21, +1.70] | 1.46e-07 | 95 / 17 / 11 | reference better |
| pantompkins1985 | 98.14 | +0.90 [+0.01, +2.03] | 0.0047 | 62 / 20 / 41 | reference better |
| manikandan2012 | 97.47 | +1.56 [+0.56, +2.91] | 0.000107 | 43 / 12 / 68 | reference better |
| emrich2023 | 97.35 | +1.69 [+0.03, +3.80] | 1 | 28 / 26 / 69 |  |
| ssf | 95.07 | +3.97 [+1.77, +6.87] | 4.13e-06 | 46 / 11 / 66 | reference better |
| Energy + find_peaks (baseline) | 94.34 | +4.69 [+2.83, +6.85] | 4.18e-09 | 56 / 5 / 62 | reference better |
| engzeemod2012 | 90.43 | +8.61 [+5.89, +11.63] | 6.32e-14 | 99 / 6 / 18 | reference better |
| christov2004 | 90.12 | +8.92 [+6.12, +11.83] | 1.98e-11 | 71 / 9 / 43 | reference better |
| khamis2016 | 85.96 | +13.07 [+9.99, +16.02] | 1.08e-14 | 87 / 3 / 33 | reference better |
| zong2003 | 84.22 | +14.81 [+12.42, +17.35] | 1.97e-18 | 112 / 7 / 4 | reference better |
| elgendi2013 | 71.64 | +27.39 [+24.01, +30.80] | 6.33e-20 | 119 / 0 / 4 | reference better |
| nabian2018 | 61.50 | +37.54 [+30.08, +44.82] | 7.64e-19 | 112 / 1 / 10 | reference better |
| gamboa2008 | 61.03 | +38.00 [+36.22, +39.72] | 1.45e-20 | 123 / 0 / 0 | reference better |
| martinez2004 | 46.79 | +52.24 [+43.62, +60.21] | 6.87e-19 | 112 / 0 / 11 | reference better |

## Fusion (10 Hz, exploratory) against each other detector (reference F1 99.75)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| kalidas2017 | 99.67 | +0.08 [-0.05, +0.21] | 0.0153 | 52 / 17 / 54 |  |
| WFDB gqrs | 99.41 | +0.35 [+0.15, +0.58] | 1.05e-05 | 62 / 11 / 50 | reference better |
| MinEl (10 Hz) | 99.23 | +0.52 [+0.22, +0.89] | 0.000987 | 36 / 10 / 77 | reference better |
| hamilton2002 | 99.17 | +0.58 [+0.38, +0.82] | 1.25e-10 | 83 / 8 / 32 | reference better |
| TiTen (10 Hz) | 99.04 | +0.72 [+0.35, +1.13] | 0.000163 | 32 / 6 / 85 | reference better |
| elgendi2010 | 98.95 | +0.80 [+0.39, +1.34] | 6.96e-09 | 65 / 8 / 50 | reference better |
| rodrigues2021 | 98.85 | +0.91 [+0.56, +1.32] | 1.85e-14 | 97 / 6 / 20 | reference better |
| neurokit | 98.60 | +1.16 [+0.46, +1.97] | 3.04e-06 | 63 / 11 / 49 | reference better |
| WFDB xqrs | 98.31 | +1.45 [+0.43, +2.75] | 0.003 | 37 / 14 / 72 | reference better |
| Matched filter (py-ecg-detectors) | 98.16 | +1.60 [+0.96, +2.42] | 9.22e-17 | 105 / 7 / 11 | reference better |
| pantompkins1985 | 98.14 | +1.62 [+0.61, +2.85] | 3.61e-07 | 70 / 11 / 42 | reference better |
| manikandan2012 | 97.47 | +2.28 [+1.00, +3.89] | 2.86e-06 | 45 / 10 / 68 | reference better |
| emrich2023 | 97.35 | +2.40 [+0.62, +4.81] | 0.00503 | 34 / 16 / 73 | reference better |
| ssf | 95.07 | +4.68 [+2.30, +7.76] | 5.65e-07 | 48 / 9 / 66 | reference better |
| Energy + find_peaks (baseline) | 94.34 | +5.41 [+3.30, +7.91] | 3.28e-09 | 57 / 7 / 59 | reference better |
| engzeemod2012 | 90.43 | +9.33 [+6.59, +12.45] | 2.41e-17 | 104 / 1 / 18 | reference better |
| christov2004 | 90.12 | +9.64 [+6.75, +12.54] | 8.7e-12 | 76 / 6 / 41 | reference better |
| khamis2016 | 85.96 | +13.79 [+10.56, +16.85] | 8.94e-15 | 87 / 4 / 32 | reference better |
| zong2003 | 84.22 | +15.53 [+13.14, +17.97] | 2.57e-19 | 115 / 3 / 5 | reference better |
| elgendi2013 | 71.64 | +28.11 [+24.71, +31.62] | 6.32e-20 | 119 / 0 / 4 | reference better |
| nabian2018 | 61.50 | +38.26 [+30.73, +45.43] | 7.32e-19 | 112 / 1 / 10 | reference better |
| gamboa2008 | 61.03 | +38.72 [+37.11, +40.30] | 1.45e-20 | 123 / 0 / 0 | reference better |
| martinez2004 | 46.79 | +52.96 [+44.25, +61.06] | 6.69e-19 | 112 / 0 / 11 | reference better |

