# Paired comparison: offset-corrected (oracle) F1 at +/-75 ms [GUDB — held out, nothing tuned on it]

123 held-out GUDB records. Difference = reference minus comparator, in F1 points, pooled over records; CI from 2000 paired bootstrap resamples of records (the same resample for every detector, stratified by database); p from a Wilcoxon signed-rank test on per-record F1, Holm-corrected over the comparators of that reference. The two tests answer different questions: the CI is on pooled F1 (every beat counts equally, so long records weigh more), the Wilcoxon test on the typical record (every record counts equally). A comparison is marked only when both agree: CI excludes 0 and p(Holm) < 0.05.

## MinEl (10 Hz) against each other detector (reference F1 99.12)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.69 | -0.57 [-0.98, -0.24] | 0.00487 | 12 / 34 / 77 | reference worse |
| kalidas2017 | 99.30 | -0.17 [-0.53, +0.15] | 0.000194 | 88 / 21 / 14 |  |
| WFDB gqrs | 99.13 | -0.00 [-0.32, +0.33] | 0.141 | 59 / 26 / 38 |  |
| TiTen (10 Hz) | 98.97 | +0.16 [-0.13, +0.50] | 1 | 23 / 31 / 69 |  |
| rodrigues2021 | 98.68 | +0.44 [+0.21, +0.70] | 6.02e-08 | 82 / 10 / 31 | reference better |
| neurokit | 98.49 | +0.63 [+0.07, +1.37] | 0.0435 | 63 / 27 / 33 | reference better |
| elgendi2010 | 98.44 | +0.68 [+0.21, +1.30] | 7.12e-06 | 68 / 17 / 38 | reference better |
| WFDB xqrs | 97.82 | +1.31 [+0.24, +2.66] | 1 | 36 / 27 / 60 |  |
| emrich2023 | 97.27 | +1.86 [-0.01, +4.27] | 1 | 28 / 30 / 65 |  |
| hamilton2002 | 97.07 | +2.06 [+1.36, +2.93] | 6.89e-12 | 96 / 10 / 17 | reference better |
| manikandan2012 | 97.01 | +2.12 [+0.82, +3.77] | 0.0038 | 39 / 17 / 67 | reference better |
| Matched filter (py-ecg-detectors) | 96.30 | +2.83 [+1.98, +3.74] | 3.21e-16 | 111 / 8 / 4 | reference better |
| pantompkins1985 | 95.95 | +3.18 [+1.94, +4.65] | 1.83e-11 | 95 / 15 / 13 | reference better |
| ssf | 95.06 | +4.07 [+1.79, +7.03] | 6.76e-05 | 44 / 17 / 62 | reference better |
| Energy + find_peaks (baseline) | 94.12 | +5.01 [+2.95, +7.38] | 1.92e-07 | 54 / 16 / 53 | reference better |
| engzeemod2012 | 89.86 | +9.26 [+6.44, +12.46] | 4.35e-15 | 107 / 7 / 9 | reference better |
| christov2004 | 88.53 | +10.59 [+7.43, +13.93] | 4.09e-11 | 81 / 14 / 28 | reference better |
| khamis2016 | 85.46 | +13.67 [+10.42, +16.70] | 3.34e-14 | 85 / 7 / 31 | reference better |
| zong2003 | 81.36 | +17.76 [+15.21, +20.22] | 7.65e-20 | 117 / 4 / 2 | reference better |
| elgendi2013 | 70.82 | +28.30 [+24.82, +31.81] | 6.33e-20 | 119 / 0 / 4 | reference better |
| nabian2018 | 61.11 | +38.02 [+30.42, +45.29] | 1.42e-18 | 112 / 2 / 9 | reference better |
| martinez2004 | 47.58 | +51.55 [+43.17, +59.42] | 7.07e-19 | 112 / 0 / 11 | reference better |
| gamboa2008 | 32.06 | +67.06 [+65.29, +68.71] | 1.45e-20 | 123 / 0 / 0 | reference better |

## TiTen (10 Hz) against each other detector (reference F1 98.97)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| Fusion (10 Hz, exploratory) | 99.69 | -0.73 [-1.14, -0.35] | 0.000383 | 7 / 33 / 83 | reference worse |
| kalidas2017 | 99.30 | -0.33 [-0.75, +0.03] | 0.00229 | 78 / 23 / 22 |  |
| WFDB gqrs | 99.13 | -0.16 [-0.62, +0.30] | 0.848 | 49 / 24 / 50 |  |
| MinEl (10 Hz) | 99.12 | -0.16 [-0.50, +0.13] | 1 | 31 / 23 / 69 |  |
| rodrigues2021 | 98.68 | +0.29 [-0.12, +0.70] | 0.000175 | 82 / 20 / 21 |  |
| neurokit | 98.49 | +0.48 [+0.05, +1.04] | 0.0124 | 56 / 21 / 46 | reference better |
| elgendi2010 | 98.44 | +0.52 [-0.10, +1.27] | 0.000383 | 64 / 17 / 42 |  |
| WFDB xqrs | 97.82 | +1.15 [+0.29, +2.23] | 0.848 | 31 / 23 / 69 |  |
| emrich2023 | 97.27 | +1.70 [+0.04, +3.82] | 1 | 27 / 27 / 69 |  |
| hamilton2002 | 97.07 | +1.90 [+1.10, +2.81] | 3.16e-09 | 92 / 13 / 18 | reference better |
| manikandan2012 | 97.01 | +1.96 [+0.85, +3.36] | 0.000268 | 43 / 14 / 66 | reference better |
| Matched filter (py-ecg-detectors) | 96.30 | +2.67 [+1.77, +3.72] | 8.41e-15 | 109 / 11 / 3 | reference better |
| pantompkins1985 | 95.95 | +3.02 [+1.88, +4.37] | 1.92e-12 | 98 / 12 / 13 | reference better |
| ssf | 95.06 | +3.91 [+1.74, +6.79] | 7.49e-06 | 45 / 13 / 65 | reference better |
| Energy + find_peaks (baseline) | 94.12 | +4.85 [+2.94, +7.03] | 9.84e-09 | 56 / 7 / 60 | reference better |
| engzeemod2012 | 89.86 | +9.11 [+6.35, +12.09] | 2.39e-15 | 107 / 6 / 10 | reference better |
| christov2004 | 88.53 | +10.44 [+7.30, +13.69] | 3.61e-13 | 81 / 7 / 35 | reference better |
| khamis2016 | 85.46 | +13.51 [+10.34, +16.38] | 7.8e-15 | 87 / 3 / 33 | reference better |
| zong2003 | 81.36 | +17.61 [+15.07, +19.98] | 6.43e-20 | 118 / 3 / 2 | reference better |
| elgendi2013 | 70.82 | +28.15 [+24.67, +31.61] | 6.33e-20 | 119 / 0 / 4 | reference better |
| nabian2018 | 61.11 | +37.86 [+30.36, +45.16] | 7.26e-19 | 112 / 1 / 10 | reference better |
| martinez2004 | 47.58 | +51.39 [+43.07, +59.20] | 6.69e-19 | 112 / 0 / 11 | reference better |
| gamboa2008 | 32.06 | +66.90 [+65.24, +68.47] | 1.45e-20 | 123 / 0 / 0 | reference better |

## Fusion (10 Hz, exploratory) against each other detector (reference F1 99.69)

| Comparator | Its F1 | Difference [95% paired CI] | p (Holm) | records: reference better / worse / tied | |
|---|---|---|---|---|---|
| kalidas2017 | 99.30 | +0.40 [+0.17, +0.68] | 2.07e-09 | 89 / 13 / 21 | reference better |
| WFDB gqrs | 99.13 | +0.57 [+0.20, +1.10] | 1.92e-06 | 63 / 10 / 50 | reference better |
| MinEl (10 Hz) | 99.12 | +0.57 [+0.24, +0.98] | 0.00175 | 34 / 12 / 77 | reference better |
| TiTen (10 Hz) | 98.97 | +0.73 [+0.35, +1.14] | 0.000197 | 33 / 7 / 83 | reference better |
| rodrigues2021 | 98.68 | +1.01 [+0.57, +1.57] | 1.93e-14 | 97 / 6 / 20 | reference better |
| neurokit | 98.49 | +1.20 [+0.50, +2.01] | 8.53e-07 | 65 / 10 / 48 | reference better |
| elgendi2010 | 98.44 | +1.25 [+0.56, +2.17] | 9.61e-10 | 69 / 7 / 47 | reference better |
| WFDB xqrs | 97.82 | +1.87 [+0.73, +3.26] | 0.00175 | 39 / 14 / 70 | reference better |
| emrich2023 | 97.27 | +2.43 [+0.63, +4.83] | 0.00476 | 36 / 16 / 71 | reference better |
| hamilton2002 | 97.07 | +2.63 [+1.88, +3.56] | 4.38e-16 | 99 / 6 / 18 | reference better |
| manikandan2012 | 97.01 | +2.68 [+1.30, +4.37] | 1.62e-06 | 46 / 10 / 67 | reference better |
| Matched filter (py-ecg-detectors) | 96.30 | +3.40 [+2.39, +4.51] | 9.96e-20 | 116 / 4 / 3 | reference better |
| pantompkins1985 | 95.95 | +3.75 [+2.49, +5.21] | 8.92e-16 | 102 / 6 / 15 | reference better |
| ssf | 95.06 | +4.64 [+2.27, +7.69] | 8.53e-07 | 48 / 10 / 65 | reference better |
| Energy + find_peaks (baseline) | 94.12 | +5.58 [+3.40, +8.11] | 3.48e-09 | 57 / 7 / 59 | reference better |
| engzeemod2012 | 89.86 | +9.83 [+7.02, +13.02] | 9.03e-19 | 112 / 1 / 10 | reference better |
| christov2004 | 88.53 | +11.16 [+8.01, +14.56] | 1.32e-13 | 84 / 6 / 33 | reference better |
| khamis2016 | 85.46 | +14.24 [+10.87, +17.31] | 3.45e-15 | 88 / 3 / 32 | reference better |
| zong2003 | 81.36 | +18.33 [+15.84, +20.72] | 2.48e-20 | 120 / 2 / 1 | reference better |
| elgendi2013 | 70.82 | +28.87 [+25.30, +32.40] | 6.04e-20 | 119 / 0 / 4 | reference better |
| nabian2018 | 61.11 | +38.58 [+31.03, +45.88] | 8.58e-19 | 111 / 2 / 10 | reference better |
| martinez2004 | 47.58 | +52.12 [+43.73, +59.99] | 6.35e-19 | 112 / 0 / 11 | reference better |
| gamboa2008 | 32.06 | +67.63 [+66.00, +69.10] | 1.45e-20 | 123 / 0 / 0 | reference better |

