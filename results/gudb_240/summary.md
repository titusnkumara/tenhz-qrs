# 10 Hz detectors and competitors, matching tolerance +/-150 ms

Test set: 0 records (EDB 0, NSRDB 0, QTDB 0, TWADB 0, NSTDB 0). Matching +/-150 ms, one-to-one, closest first; pooled over records. MinEl and TiTen were tuned on MITDB and SVDB, so their training columns are in-sample. 

**This run holds only the held-out database(s) GUDB, GUDBE: the test-set columns are empty by design; see the held-out table below.**

## Held-out: GUDB (123 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.23 [98.77, 99.63] | 98.88 | 99.59 | +4 | 0.1658 | 0 |
| TiTen (10 Hz) | 99.04 [98.54, 99.48] | 98.82 | 99.25 | +4 | 0.3392 | 0 |
| Fusion (10 Hz, exploratory) | 99.75 [99.61, 99.87] | 99.67 | 99.84 | +5 | 0.4837 | 0 |
| kalidas2017 | 99.67 [99.49, 99.81] | 99.50 | 99.84 | +27 | 1.2985 | 0 |
| WFDB gqrs | 99.41 [99.11, 99.65] | 99.43 | 99.38 | -28 | 8.7213 | 0 |
| hamilton2002 | 99.17 [98.89, 99.41] | 99.39 | 98.95 | +53 | 7.8955 | 0 |
| elgendi2010 | 98.95 [98.33, 99.45] | 98.58 | 99.33 | +53 | 13.0770 | 0 |
| rodrigues2021 | 98.85 [98.32, 99.28] | 98.58 | 99.11 | +7 | 4.5139 | 0 |
| neurokit | 98.60 [97.74, 99.36] | 98.03 | 99.17 | -2 | 4.2662 | 0 |
| WFDB xqrs | 98.31 [97.00, 99.33] | 99.58 | 97.07 | +6 | 2.0535 | 0 |
| Matched filter (py-ecg-detectors) | 98.16 [97.27, 98.84] | 99.13 | 97.20 | +99 | 0.8281 | 0 |
| pantompkins1985 | 98.14 [96.90, 99.15] | 99.57 | 96.74 | +57 | 3.4083 | 0 |
| manikandan2012 | 97.47 [95.85, 98.78] | 97.76 | 97.19 | +1 | 2.1166 | 0 |
| emrich2023 | 97.35 [94.95, 99.17] | 97.31 | 97.40 | -0 | 11.1666 | 0 |
| ssf | 95.07 [91.90, 97.52] | 94.42 | 95.73 | -2 | 3.3783 | 0 |
| Energy + find_peaks (baseline) | 94.34 [91.83, 96.50] | 92.40 | 96.38 | +6 | 0.5012 | 0 |
| engzeemod2012 | 90.43 [87.29, 93.14] | 85.24 | 96.28 | +0 | 25.9384 | 0 |
| christov2004 | 90.12 [87.21, 93.03] | 99.19 | 82.56 | +1 | 57.3475 | 0 |
| khamis2016 | 85.96 [82.89, 89.27] | 97.26 | 77.02 | +9 | 16.1731 | 0 |
| zong2003 | 84.22 [81.84, 86.62] | 98.82 | 73.38 | +14 | 64.4649 | 0 |
| elgendi2013 | 71.64 [68.15, 75.09] | 85.49 | 61.66 | +10 | 3.1839 | 0 |
| nabian2018 | 61.50 [54.24, 69.07] | 58.63 | 64.66 | -5 | 9.8369 | 0 |
| gamboa2008 | 61.03 [59.46, 62.61] | 89.09 | 46.41 | -14 | 5.3751 | 0 |
| martinez2004 | 46.79 [38.69, 55.49] | 34.96 | 70.72 | -0 | 3.0536 | 0 |


## Held-out: GUDBE (106 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.48 [99.03, 99.81] | 99.30 | 99.66 | +2 | 0.1384 | 0 |
| TiTen (10 Hz) | 99.34 [98.87, 99.72] | 99.14 | 99.55 | +1 | 0.3152 | 0 |
| Fusion (10 Hz, exploratory) | 99.70 [99.44, 99.89] | 99.65 | 99.76 | +2 | 0.4502 | 0 |
| kalidas2017 | 99.62 [99.47, 99.74] | 99.58 | 99.65 | +25 | 1.0898 | 0 |
| emrich2023 | 99.52 [99.08, 99.82] | 99.51 | 99.54 | +0 | 9.2697 | 0 |
| WFDB xqrs | 99.47 [99.07, 99.75] | 99.66 | 99.28 | +2 | 1.4150 | 0 |
| rodrigues2021 | 99.31 [99.02, 99.54] | 99.56 | 99.07 | +4 | 3.6488 | 0 |
| manikandan2012 | 99.24 [98.85, 99.56] | 99.36 | 99.12 | -8 | 1.8662 | 0 |
| neurokit | 99.20 [98.67, 99.61] | 98.77 | 99.64 | -1 | 1.2844 | 0 |
| elgendi2010 | 99.11 [98.65, 99.49] | 98.76 | 99.46 | +56 | 9.1040 | 0 |
| WFDB gqrs | 98.84 [98.29, 99.30] | 99.57 | 98.12 | -32 | 6.7902 | 0 |
| Energy + find_peaks (baseline) | 98.53 [97.70, 99.27] | 97.47 | 99.61 | +2 | 0.3468 | 0 |
| pantompkins1985 | 98.39 [97.44, 99.16] | 99.41 | 97.39 | +32 | 0.7678 | 0 |
| hamilton2002 | 98.17 [97.35, 98.80] | 99.21 | 97.15 | +39 | 5.7513 | 0 |
| Matched filter (py-ecg-detectors) | 97.96 [97.46, 98.40] | 98.86 | 97.08 | +91 | 0.8015 | 0 |
| khamis2016 | 96.22 [94.47, 97.72] | 99.80 | 92.89 | +7 | 13.4997 | 0 |
| ssf | 96.12 [94.27, 97.89] | 99.80 | 92.71 | -1 | 0.6289 | 0 |
| engzeemod2012 | 95.63 [93.94, 97.13] | 93.18 | 98.21 | +0 | 20.0263 | 0 |
| christov2004 | 95.33 [92.57, 97.73] | 99.31 | 91.66 | -3 | 47.6167 | 0 |
| zong2003 | 90.69 [88.57, 92.84] | 99.04 | 83.63 | -1 | 52.6065 | 0 |
| nabian2018 | 86.26 [80.04, 91.64] | 83.54 | 89.17 | -5 | 8.3071 | 0 |
| elgendi2013 | 86.15 [83.52, 88.76] | 94.48 | 79.17 | +3 | 0.6247 | 0 |
| martinez2004 | 74.19 [67.72, 79.83] | 59.92 | 97.39 | -1 | 2.5781 | 0 |
| gamboa2008 | 59.46 [57.50, 61.41] | 91.49 | 44.04 | -6 | 2.7192 | 0 |


Fallbacks used (the detector's own library raised an exception on these records):

- manikandan2012: 4 record(s), NeuroKit2 raised IndexError; patched copy without its unused index block (gudb/s11_maths, gudbe/s19_maths, gudbe/s22_hand_bike, gudbe/s24_walking)
- manikandan2012: 10 record(s), NeuroKit2 raised TypeError; patched copy without its unused index block (gudb/s08_hand_bike, gudb/s08_walking, gudb/s12_sitting, gudb/s14_maths, gudb/s22_hand_bike, gudbe/s05_maths, gudbe/s08_sitting, gudbe/s11_walking, gudbe/s12_maths, gudbe/s21_walking)

# 10 Hz detectors and competitors, matching tolerance +/-75 ms

Test set: 0 records (EDB 0, NSRDB 0, QTDB 0, TWADB 0, NSTDB 0). Matching +/-75 ms, one-to-one, closest first; pooled over records. MinEl and TiTen were tuned on MITDB and SVDB, so their training columns are in-sample. 

**This run holds only the held-out database(s) GUDB, GUDBE: the test-set columns are empty by design; see the held-out table below.**

## Held-out: GUDB (123 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.12 [98.56, 99.59] | 98.77 | 99.48 | +4 | 0.1658 | 0 |
| TiTen (10 Hz) | 98.98 [98.46, 99.45] | 98.76 | 99.19 | +4 | 0.3392 | 0 |
| Fusion (10 Hz, exploratory) | 99.69 [99.51, 99.84] | 99.61 | 99.78 | +5 | 0.4837 | 0 |
| kalidas2017 | 99.39 [99.02, 99.64] | 99.22 | 99.56 | +27 | 1.2985 | 0 |
| WFDB gqrs | 99.13 [98.50, 99.58] | 99.16 | 99.11 | -28 | 8.7213 | 0 |
| rodrigues2021 | 98.68 [97.98, 99.24] | 98.42 | 98.95 | +7 | 4.5139 | 0 |
| neurokit | 98.49 [97.59, 99.27] | 97.92 | 99.06 | -2 | 4.2662 | 0 |
| WFDB xqrs | 97.82 [96.43, 99.01] | 99.09 | 96.58 | +6 | 2.0535 | 0 |
| emrich2023 | 97.27 [94.82, 99.09] | 97.22 | 97.31 | -0 | 11.1666 | 0 |
| elgendi2010 | 97.03 [95.42, 98.36] | 96.66 | 97.40 | +53 | 13.0770 | 0 |
| hamilton2002 | 96.77 [95.53, 97.81] | 96.98 | 96.55 | +54 | 7.8955 | 0 |
| manikandan2012 | 96.69 [94.60, 98.38] | 96.97 | 96.41 | +0 | 2.1166 | 0 |
| ssf | 95.06 [91.87, 97.52] | 94.41 | 95.71 | -2 | 3.3783 | 0 |
| Energy + find_peaks (baseline) | 94.12 [91.50, 96.37] | 92.18 | 96.15 | +6 | 0.5012 | 0 |
| engzeemod2012 | 89.86 [86.68, 92.68] | 84.71 | 95.68 | +0 | 25.9384 | 0 |
| christov2004 | 88.45 [85.03, 91.73] | 97.36 | 81.04 | +2 | 57.3475 | 0 |
| khamis2016 | 85.46 [82.31, 88.87] | 96.70 | 76.57 | +9 | 16.1731 | 0 |
| zong2003 | 80.91 [78.45, 83.42] | 94.93 | 70.49 | +14 | 64.4649 | 0 |
| elgendi2013 | 70.81 [67.22, 74.44] | 84.49 | 60.94 | +10 | 3.1839 | 0 |
| pantompkins1985 | 66.33 [61.88, 70.70] | 67.29 | 65.38 | +39 | 3.4083 | 0 |
| nabian2018 | 61.11 [53.72, 68.67] | 58.26 | 64.24 | -5 | 9.8369 | 0 |
| martinez2004 | 46.57 [38.41, 55.21] | 34.80 | 70.39 | -0 | 3.0536 | 0 |
| gamboa2008 | 28.93 [27.62, 30.19] | 42.23 | 22.00 | +0 | 5.3751 | 0 |
| Matched filter (py-ecg-detectors) | 13.48 [9.39, 18.12] | 13.62 | 13.35 | +64 | 0.8281 | 0 |


## Held-out: GUDBE (106 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.29 [98.65, 99.72] | 99.11 | 99.47 | +2 | 0.1384 | 0 |
| TiTen (10 Hz) | 99.20 [98.57, 99.67] | 99.00 | 99.41 | +1 | 0.3152 | 0 |
| Fusion (10 Hz, exploratory) | 99.50 [99.04, 99.81] | 99.45 | 99.56 | +2 | 0.4502 | 0 |
| kalidas2017 | 99.23 [98.98, 99.44] | 99.19 | 99.26 | +25 | 1.0898 | 0 |
| rodrigues2021 | 99.19 [98.74, 99.51] | 99.43 | 98.95 | +4 | 3.6488 | 0 |
| emrich2023 | 99.03 [98.12, 99.64] | 99.02 | 99.04 | +0 | 9.2697 | 0 |
| neurokit | 98.88 [98.01, 99.48] | 98.45 | 99.32 | -1 | 1.2844 | 0 |
| WFDB xqrs | 98.85 [98.00, 99.50] | 99.03 | 98.66 | +2 | 1.4150 | 0 |
| manikandan2012 | 98.64 [97.84, 99.32] | 98.76 | 98.52 | -8 | 1.8662 | 0 |
| WFDB gqrs | 98.60 [97.92, 99.16] | 99.33 | 97.88 | -32 | 6.7902 | 0 |
| Energy + find_peaks (baseline) | 98.15 [96.91, 99.17] | 97.10 | 99.23 | +2 | 0.3468 | 0 |
| elgendi2010 | 96.93 [95.26, 98.22] | 96.59 | 97.27 | +54 | 9.1040 | 0 |
| ssf | 96.10 [94.23, 97.87] | 99.77 | 92.68 | -1 | 0.6289 | 0 |
| khamis2016 | 95.64 [93.56, 97.42] | 99.20 | 92.32 | +7 | 13.4997 | 0 |
| engzeemod2012 | 94.58 [92.53, 96.48] | 92.16 | 97.14 | +0 | 20.0263 | 0 |
| hamilton2002 | 92.36 [88.86, 95.09] | 93.34 | 91.40 | +44 | 5.7513 | 0 |
| christov2004 | 90.97 [87.45, 94.40] | 94.77 | 87.47 | -2 | 47.6167 | 0 |
| zong2003 | 85.37 [82.55, 88.14] | 93.24 | 78.72 | -1 | 52.6065 | 0 |
| elgendi2013 | 84.60 [81.33, 87.70] | 92.78 | 77.74 | +3 | 0.6247 | 0 |
| nabian2018 | 84.54 [77.89, 90.28] | 81.87 | 87.39 | -5 | 8.3071 | 0 |
| pantompkins1985 | 79.28 [75.75, 82.65] | 80.11 | 78.48 | +24 | 0.7678 | 0 |
| martinez2004 | 73.58 [66.98, 79.42] | 59.43 | 96.58 | -1 | 2.5781 | 0 |
| gamboa2008 | 28.78 [27.75, 29.87] | 44.28 | 21.31 | +0 | 2.7192 | 0 |
| Matched filter (py-ecg-detectors) | 28.24 [22.87, 33.81] | 28.50 | 27.99 | +43 | 0.8015 | 0 |


Fallbacks used (the detector's own library raised an exception on these records):

- manikandan2012: 4 record(s), NeuroKit2 raised IndexError; patched copy without its unused index block (gudb/s11_maths, gudbe/s19_maths, gudbe/s22_hand_bike, gudbe/s24_walking)
- manikandan2012: 10 record(s), NeuroKit2 raised TypeError; patched copy without its unused index block (gudb/s08_hand_bike, gudb/s08_walking, gudb/s12_sitting, gudb/s14_maths, gudb/s22_hand_bike, gudbe/s05_maths, gudbe/s08_sitting, gudbe/s11_walking, gudbe/s12_maths, gudbe/s21_walking)

# 10 Hz detectors and competitors, matching tolerance +/-40 ms

Test set: 0 records (EDB 0, NSRDB 0, QTDB 0, TWADB 0, NSTDB 0). Matching +/-40 ms, one-to-one, closest first; pooled over records. MinEl and TiTen were tuned on MITDB and SVDB, so their training columns are in-sample. 

**This run holds only the held-out database(s) GUDB, GUDBE: the test-set columns are empty by design; see the held-out table below.**

## Held-out: GUDB (123 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 98.67 [98.06, 99.20] | 98.31 | 99.02 | +4 | 0.1658 | 0 |
| TiTen (10 Hz) | 98.85 [98.31, 99.34] | 98.64 | 99.07 | +4 | 0.3392 | 0 |
| Fusion (10 Hz, exploratory) | 99.39 [99.13, 99.61] | 99.31 | 99.47 | +5 | 0.4837 | 0 |
| WFDB gqrs | 98.51 [97.55, 99.22] | 98.53 | 98.48 | -28 | 8.7213 | 0 |
| neurokit | 98.40 [97.46, 99.21] | 97.84 | 98.98 | -2 | 4.2662 | 0 |
| rodrigues2021 | 98.21 [97.26, 98.97] | 97.95 | 98.48 | +7 | 4.5139 | 0 |
| WFDB xqrs | 97.59 [96.10, 98.86] | 98.86 | 96.36 | +6 | 2.0535 | 0 |
| emrich2023 | 97.24 [94.80, 99.08] | 97.20 | 97.28 | -0 | 11.1666 | 0 |
| ssf | 95.03 [91.85, 97.51] | 94.38 | 95.69 | -2 | 3.3783 | 0 |
| kalidas2017 | 94.67 [91.11, 97.55] | 94.51 | 94.84 | +26 | 1.2985 | 0 |
| manikandan2012 | 94.35 [91.42, 96.90] | 94.63 | 94.08 | +0 | 2.1166 | 0 |
| Energy + find_peaks (baseline) | 93.83 [91.16, 96.14] | 91.90 | 95.85 | +6 | 0.5012 | 0 |
| engzeemod2012 | 89.72 [86.50, 92.54] | 84.57 | 95.53 | +0 | 25.9384 | 0 |
| christov2004 | 86.08 [81.91, 89.92] | 94.75 | 78.86 | +2 | 57.3475 | 0 |
| khamis2016 | 84.96 [81.66, 88.43] | 96.12 | 76.12 | +9 | 16.1731 | 0 |
| zong2003 | 75.56 [72.11, 78.86] | 88.66 | 65.84 | +12 | 64.4649 | 0 |
| elgendi2013 | 70.16 [66.53, 73.89] | 83.72 | 60.38 | +9 | 3.1839 | 0 |
| nabian2018 | 61.09 [53.71, 68.65] | 58.24 | 64.22 | -5 | 9.8369 | 0 |
| pantompkins1985 | 47.00 [42.40, 51.82] | 47.69 | 46.33 | +28 | 3.4083 | 0 |
| martinez2004 | 46.52 [38.34, 55.17] | 34.76 | 70.31 | -0 | 3.0536 | 0 |
| gamboa2008 | 27.76 [26.57, 28.88] | 40.52 | 21.11 | +0 | 5.3751 | 0 |
| hamilton2002 | 26.26 [22.76, 29.75] | 26.32 | 26.20 | +27 | 7.8955 | 0 |
| elgendi2010 | 22.19 [16.51, 28.31] | 22.11 | 22.28 | +8 | 13.0770 | 0 |
| Matched filter (py-ecg-detectors) | 2.91 [2.05, 3.87] | 2.94 | 2.88 | +23 | 0.8281 | 0 |


## Held-out: GUDBE (106 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.07 [98.29, 99.65] | 98.90 | 99.25 | +2 | 0.1384 | 0 |
| TiTen (10 Hz) | 99.06 [98.35, 99.59] | 98.85 | 99.26 | +1 | 0.3152 | 0 |
| Fusion (10 Hz, exploratory) | 99.27 [98.69, 99.69] | 99.21 | 99.32 | +2 | 0.4502 | 0 |
| rodrigues2021 | 99.15 [98.67, 99.49] | 99.39 | 98.91 | +4 | 3.6488 | 0 |
| emrich2023 | 98.86 [97.80, 99.58] | 98.85 | 98.87 | +0 | 9.2697 | 0 |
| WFDB xqrs | 98.74 [97.81, 99.45] | 98.92 | 98.55 | +2 | 1.4150 | 0 |
| kalidas2017 | 98.69 [98.13, 99.15] | 98.65 | 98.72 | +25 | 1.0898 | 0 |
| neurokit | 98.65 [97.73, 99.38] | 98.22 | 99.09 | -1 | 1.2844 | 0 |
| Energy + find_peaks (baseline) | 98.08 [96.79, 99.13] | 97.03 | 99.16 | +2 | 0.3468 | 0 |
| WFDB gqrs | 97.89 [96.99, 98.64] | 98.62 | 97.17 | -32 | 6.7902 | 0 |
| manikandan2012 | 96.88 [95.25, 98.31] | 97.00 | 96.76 | -8 | 1.8662 | 0 |
| ssf | 96.06 [94.18, 97.85] | 99.73 | 92.64 | -1 | 0.6289 | 0 |
| khamis2016 | 95.06 [92.71, 97.16] | 98.60 | 91.77 | +6 | 13.4997 | 0 |
| engzeemod2012 | 94.34 [92.19, 96.34] | 91.93 | 96.89 | +0 | 20.0263 | 0 |
| christov2004 | 86.04 [81.12, 90.77] | 89.63 | 82.72 | -2 | 47.6167 | 0 |
| nabian2018 | 84.48 [77.79, 90.24] | 81.81 | 87.32 | -5 | 8.3071 | 0 |
| elgendi2013 | 83.90 [80.38, 87.20] | 92.01 | 77.10 | +3 | 0.6247 | 0 |
| zong2003 | 77.30 [72.93, 81.35] | 84.42 | 71.28 | +3 | 52.6065 | 0 |
| martinez2004 | 73.50 [66.84, 79.37] | 59.36 | 96.48 | -1 | 2.5781 | 0 |
| pantompkins1985 | 65.71 [62.12, 69.22] | 66.40 | 65.04 | +18 | 0.7678 | 0 |
| hamilton2002 | 45.53 [41.08, 49.83] | 46.01 | 45.06 | +29 | 5.7513 | 0 |
| gamboa2008 | 26.70 [25.83, 27.59] | 41.09 | 19.78 | +0 | 2.7192 | 0 |
| elgendi2010 | 22.88 [16.67, 29.78] | 22.80 | 22.96 | +8 | 9.1040 | 0 |
| Matched filter (py-ecg-detectors) | 13.50 [10.42, 16.91] | 13.63 | 13.38 | +19 | 0.8015 | 0 |


Fallbacks used (the detector's own library raised an exception on these records):

- manikandan2012: 4 record(s), NeuroKit2 raised IndexError; patched copy without its unused index block (gudb/s11_maths, gudbe/s19_maths, gudbe/s22_hand_bike, gudbe/s24_walking)
- manikandan2012: 10 record(s), NeuroKit2 raised TypeError; patched copy without its unused index block (gudb/s08_hand_bike, gudb/s08_walking, gudb/s12_sitting, gudb/s14_maths, gudb/s22_hand_bike, gudbe/s05_maths, gudbe/s08_sitting, gudbe/s11_walking, gudbe/s12_maths, gudbe/s21_walking)

# 10 Hz detectors and competitors, matching tolerance +/-150 ms [OFFSET-CORRECTED, ORACLE: per-record median offset removed using the reference; diagnostic only]

Test set: 0 records (EDB 0, NSRDB 0, QTDB 0, TWADB 0, NSTDB 0). Matching +/-150 ms, one-to-one, closest first; pooled over records. MinEl and TiTen were tuned on MITDB and SVDB, so their training columns are in-sample. 

**This run holds only the held-out database(s) GUDB, GUDBE: the test-set columns are empty by design; see the held-out table below.**

## Held-out: GUDB (123 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.23 [98.77, 99.63] | 98.88 | 99.59 | +0 | 0.1658 | 0 |
| TiTen (10 Hz) | 99.03 [98.54, 99.48] | 98.82 | 99.25 | +0 | 0.3392 | 0 |
| Fusion (10 Hz, exploratory) | 99.75 [99.61, 99.87] | 99.67 | 99.84 | +0 | 0.4837 | 0 |
| kalidas2017 | 99.62 [99.42, 99.78] | 99.45 | 99.80 | +0 | 1.2985 | 0 |
| WFDB gqrs | 99.38 [99.07, 99.64] | 99.41 | 99.36 | -0 | 8.7213 | 0 |
| elgendi2010 | 98.86 [98.25, 99.36] | 98.48 | 99.24 | +0 | 13.0770 | 0 |
| rodrigues2021 | 98.85 [98.33, 99.28] | 98.59 | 99.12 | +0 | 4.5139 | 0 |
| hamilton2002 | 98.84 [98.48, 99.14] | 99.06 | 98.62 | +0 | 7.8955 | 0 |
| neurokit | 98.60 [97.74, 99.36] | 98.03 | 99.17 | -0 | 4.2662 | 0 |
| WFDB xqrs | 98.31 [97.00, 99.34] | 99.59 | 97.07 | +0 | 2.0535 | 0 |
| manikandan2012 | 98.26 [97.31, 99.05] | 98.54 | 97.97 | +1 | 2.1166 | 0 |
| pantompkins1985 | 97.98 [96.70, 99.03] | 99.41 | 96.59 | +0 | 3.4083 | 0 |
| Matched filter (py-ecg-detectors) | 97.86 [96.93, 98.62] | 98.83 | 96.91 | +0 | 0.8281 | 0 |
| emrich2023 | 97.35 [94.95, 99.17] | 97.31 | 97.40 | +0 | 11.1666 | 0 |
| ssf | 95.07 [91.91, 97.52] | 94.43 | 95.73 | +0 | 3.3783 | 0 |
| Energy + find_peaks (baseline) | 94.37 [91.87, 96.50] | 92.42 | 96.40 | +0 | 0.5012 | 0 |
| engzeemod2012 | 90.43 [87.29, 93.14] | 85.24 | 96.28 | +0 | 25.9384 | 0 |
| christov2004 | 90.14 [87.25, 93.05] | 99.22 | 82.59 | -0 | 57.3475 | 0 |
| khamis2016 | 85.99 [82.91, 89.26] | 97.29 | 77.04 | +0 | 16.1731 | 0 |
| zong2003 | 84.22 [81.79, 86.60] | 98.82 | 73.38 | +0 | 64.4649 | 0 |
| elgendi2013 | 72.42 [69.15, 75.66] | 86.41 | 62.32 | +1 | 3.1839 | 0 |
| nabian2018 | 61.40 [54.08, 69.00] | 58.54 | 64.56 | +0 | 9.8369 | 0 |
| gamboa2008 | 61.18 [59.62, 62.74] | 89.31 | 46.53 | -4 | 5.3751 | 0 |
| martinez2004 | 47.69 [39.82, 56.08] | 35.63 | 72.08 | +0 | 3.0536 | 0 |


## Held-out: GUDBE (106 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.48 [99.03, 99.81] | 99.30 | 99.66 | -0 | 0.1384 | 0 |
| TiTen (10 Hz) | 99.34 [98.87, 99.72] | 99.14 | 99.55 | +0 | 0.3152 | 0 |
| Fusion (10 Hz, exploratory) | 99.70 [99.44, 99.89] | 99.65 | 99.76 | +0 | 0.4502 | 0 |
| kalidas2017 | 99.53 [99.34, 99.68] | 99.49 | 99.56 | +0 | 1.0898 | 0 |
| emrich2023 | 99.52 [99.08, 99.82] | 99.51 | 99.54 | +0 | 9.2697 | 0 |
| WFDB xqrs | 99.40 [99.00, 99.72] | 99.59 | 99.22 | +0 | 1.4150 | 0 |
| rodrigues2021 | 99.32 [99.03, 99.55] | 99.56 | 99.08 | +0 | 3.6488 | 0 |
| manikandan2012 | 99.24 [98.85, 99.56] | 99.36 | 99.12 | -0 | 1.8662 | 0 |
| neurokit | 99.20 [98.65, 99.62] | 98.76 | 99.64 | +0 | 1.2844 | 0 |
| elgendi2010 | 98.92 [98.48, 99.31] | 98.58 | 99.27 | +0 | 9.1040 | 0 |
| WFDB gqrs | 98.83 [98.26, 99.30] | 99.56 | 98.11 | +0 | 6.7902 | 0 |
| Energy + find_peaks (baseline) | 98.51 [97.65, 99.27] | 97.45 | 99.60 | +0 | 0.3468 | 0 |
| pantompkins1985 | 98.18 [97.22, 98.95] | 99.20 | 97.18 | +0 | 0.7678 | 0 |
| hamilton2002 | 97.62 [96.69, 98.34] | 98.66 | 96.61 | +0 | 5.7513 | 0 |
| Matched filter (py-ecg-detectors) | 96.82 [95.99, 97.54] | 97.70 | 95.95 | +1 | 0.8015 | 0 |
| khamis2016 | 96.22 [94.46, 97.72] | 99.80 | 92.89 | +0 | 13.4997 | 0 |
| ssf | 96.13 [94.27, 97.89] | 99.80 | 92.71 | -0 | 0.6289 | 0 |
| engzeemod2012 | 95.62 [93.93, 97.12] | 93.17 | 98.21 | +0 | 20.0263 | 0 |
| christov2004 | 95.32 [92.54, 97.70] | 99.30 | 91.64 | -0 | 47.6167 | 0 |
| zong2003 | 90.60 [88.50, 92.76] | 98.95 | 83.55 | +0 | 52.6065 | 0 |
| nabian2018 | 86.36 [80.27, 91.64] | 83.64 | 89.27 | +0 | 8.3071 | 0 |
| elgendi2013 | 86.16 [83.52, 88.76] | 94.49 | 79.18 | +0 | 0.6247 | 0 |
| martinez2004 | 74.20 [67.72, 79.84] | 59.93 | 97.40 | -0 | 2.5781 | 0 |
| gamboa2008 | 59.42 [57.48, 61.40] | 91.44 | 44.01 | -3 | 2.7192 | 0 |


Fallbacks used (the detector's own library raised an exception on these records):

- manikandan2012: 4 record(s), NeuroKit2 raised IndexError; patched copy without its unused index block (gudb/s11_maths, gudbe/s19_maths, gudbe/s22_hand_bike, gudbe/s24_walking)
- manikandan2012: 10 record(s), NeuroKit2 raised TypeError; patched copy without its unused index block (gudb/s08_hand_bike, gudb/s08_walking, gudb/s12_sitting, gudb/s14_maths, gudb/s22_hand_bike, gudbe/s05_maths, gudbe/s08_sitting, gudbe/s11_walking, gudbe/s12_maths, gudbe/s21_walking)

# 10 Hz detectors and competitors, matching tolerance +/-75 ms [OFFSET-CORRECTED, ORACLE: per-record median offset removed using the reference; diagnostic only]

Test set: 0 records (EDB 0, NSRDB 0, QTDB 0, TWADB 0, NSTDB 0). Matching +/-75 ms, one-to-one, closest first; pooled over records. MinEl and TiTen were tuned on MITDB and SVDB, so their training columns are in-sample. 

**This run holds only the held-out database(s) GUDB, GUDBE: the test-set columns are empty by design; see the held-out table below.**

## Held-out: GUDB (123 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.12 [98.56, 99.59] | 98.77 | 99.48 | -0 | 0.1658 | 0 |
| TiTen (10 Hz) | 98.97 [98.45, 99.44] | 98.76 | 99.18 | +0 | 0.3392 | 0 |
| Fusion (10 Hz, exploratory) | 99.69 [99.51, 99.84] | 99.61 | 99.78 | +0 | 0.4837 | 0 |
| kalidas2017 | 99.30 [98.88, 99.59] | 99.13 | 99.47 | +0 | 1.2985 | 0 |
| WFDB gqrs | 99.13 [98.47, 99.60] | 99.15 | 99.10 | -0 | 8.7213 | 0 |
| rodrigues2021 | 98.68 [97.98, 99.24] | 98.42 | 98.95 | +0 | 4.5139 | 0 |
| neurokit | 98.49 [97.59, 99.27] | 97.92 | 99.06 | -0 | 4.2662 | 0 |
| elgendi2010 | 98.44 [97.37, 99.24] | 98.07 | 98.82 | +0 | 13.0770 | 0 |
| WFDB xqrs | 97.82 [96.43, 99.01] | 99.09 | 96.58 | +0 | 2.0535 | 0 |
| emrich2023 | 97.27 [94.82, 99.09] | 97.22 | 97.31 | +0 | 11.1666 | 0 |
| hamilton2002 | 97.07 [96.05, 97.87] | 97.28 | 96.85 | +1 | 7.8955 | 0 |
| manikandan2012 | 97.01 [95.25, 98.48] | 97.29 | 96.73 | +0 | 2.1166 | 0 |
| Matched filter (py-ecg-detectors) | 96.30 [95.02, 97.38] | 97.26 | 95.36 | +0 | 0.8281 | 0 |
| pantompkins1985 | 95.95 [94.41, 97.26] | 97.35 | 94.59 | +0 | 3.4083 | 0 |
| ssf | 95.06 [91.87, 97.52] | 94.41 | 95.71 | +0 | 3.3783 | 0 |
| Energy + find_peaks (baseline) | 94.12 [91.50, 96.37] | 92.18 | 96.15 | +0 | 0.5012 | 0 |
| engzeemod2012 | 89.86 [86.68, 92.68] | 84.71 | 95.68 | +0 | 25.9384 | 0 |
| christov2004 | 88.53 [85.12, 91.71] | 97.45 | 81.11 | -0 | 57.3475 | 0 |
| khamis2016 | 85.46 [82.30, 88.87] | 96.69 | 76.56 | -0 | 16.1731 | 0 |
| zong2003 | 81.36 [78.93, 83.86] | 95.47 | 70.89 | -0 | 64.4649 | 0 |
| elgendi2013 | 70.82 [67.23, 74.45] | 84.51 | 60.95 | +0 | 3.1839 | 0 |
| nabian2018 | 61.11 [53.73, 68.67] | 58.26 | 64.25 | -0 | 9.8369 | 0 |
| martinez2004 | 47.58 [39.73, 56.00] | 35.55 | 71.91 | +0 | 3.0536 | 0 |
| gamboa2008 | 32.06 [30.63, 33.65] | 46.80 | 24.38 | +0 | 5.3751 | 0 |


## Held-out: GUDBE (106 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.29 [98.64, 99.72] | 99.11 | 99.46 | +0 | 0.1384 | 0 |
| TiTen (10 Hz) | 99.19 [98.55, 99.66] | 98.98 | 99.39 | +0 | 0.3152 | 0 |
| Fusion (10 Hz, exploratory) | 99.50 [99.04, 99.81] | 99.45 | 99.56 | +0 | 0.4502 | 0 |
| rodrigues2021 | 99.20 [98.75, 99.51] | 99.44 | 98.95 | +0 | 3.6488 | 0 |
| kalidas2017 | 99.05 [98.67, 99.35] | 99.01 | 99.08 | +0 | 1.0898 | 0 |
| emrich2023 | 99.03 [98.12, 99.64] | 99.02 | 99.04 | +0 | 9.2697 | 0 |
| neurokit | 98.88 [98.03, 99.47] | 98.45 | 99.32 | +0 | 1.2844 | 0 |
| WFDB xqrs | 98.81 [97.96, 99.49] | 99.00 | 98.63 | +0 | 1.4150 | 0 |
| manikandan2012 | 98.72 [97.96, 99.35] | 98.84 | 98.60 | +0 | 1.8662 | 0 |
| elgendi2010 | 98.62 [98.01, 99.13] | 98.28 | 98.97 | +0 | 9.1040 | 0 |
| WFDB gqrs | 98.61 [97.94, 99.18] | 99.35 | 97.89 | -0 | 6.7902 | 0 |
| Energy + find_peaks (baseline) | 98.15 [96.91, 99.16] | 97.10 | 99.23 | +0 | 0.3468 | 0 |
| ssf | 96.10 [94.23, 97.87] | 99.77 | 92.68 | -0 | 0.6289 | 0 |
| khamis2016 | 95.61 [93.54, 97.40] | 99.17 | 92.30 | +0 | 13.4997 | 0 |
| hamilton2002 | 94.91 [93.36, 96.31] | 95.91 | 93.92 | +1 | 5.7513 | 0 |
| engzeemod2012 | 94.58 [92.53, 96.48] | 92.16 | 97.14 | +0 | 20.0263 | 0 |
| pantompkins1985 | 94.02 [92.00, 95.82] | 94.99 | 93.06 | +1 | 0.7678 | 0 |
| Matched filter (py-ecg-detectors) | 91.91 [89.93, 93.66] | 92.75 | 91.08 | +2 | 0.8015 | 0 |
| christov2004 | 90.86 [87.17, 94.20] | 94.65 | 87.35 | +1 | 47.6167 | 0 |
| zong2003 | 85.55 [82.76, 88.21] | 93.44 | 78.89 | +0 | 52.6065 | 0 |
| nabian2018 | 84.77 [78.11, 90.49] | 82.09 | 87.62 | -0 | 8.3071 | 0 |
| elgendi2013 | 84.60 [81.33, 87.70] | 92.78 | 77.75 | +0 | 0.6247 | 0 |
| martinez2004 | 73.65 [67.09, 79.42] | 59.48 | 96.68 | +0 | 2.5781 | 0 |
| gamboa2008 | 29.42 [28.25, 30.73] | 45.27 | 21.79 | +2 | 2.7192 | 0 |


Fallbacks used (the detector's own library raised an exception on these records):

- manikandan2012: 4 record(s), NeuroKit2 raised IndexError; patched copy without its unused index block (gudb/s11_maths, gudbe/s19_maths, gudbe/s22_hand_bike, gudbe/s24_walking)
- manikandan2012: 10 record(s), NeuroKit2 raised TypeError; patched copy without its unused index block (gudb/s08_hand_bike, gudb/s08_walking, gudb/s12_sitting, gudb/s14_maths, gudb/s22_hand_bike, gudbe/s05_maths, gudbe/s08_sitting, gudbe/s11_walking, gudbe/s12_maths, gudbe/s21_walking)

# 10 Hz detectors and competitors, matching tolerance +/-40 ms [OFFSET-CORRECTED, ORACLE: per-record median offset removed using the reference; diagnostic only]

Test set: 0 records (EDB 0, NSRDB 0, QTDB 0, TWADB 0, NSTDB 0). Matching +/-40 ms, one-to-one, closest first; pooled over records. MinEl and TiTen were tuned on MITDB and SVDB, so their training columns are in-sample. 

**This run holds only the held-out database(s) GUDB, GUDBE: the test-set columns are empty by design; see the held-out table below.**

## Held-out: GUDB (123 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 98.72 [98.11, 99.24] | 98.37 | 99.08 | -0 | 0.1658 | 0 |
| TiTen (10 Hz) | 98.41 [97.82, 98.92] | 98.20 | 98.62 | +0 | 0.3392 | 0 |
| Fusion (10 Hz, exploratory) | 99.45 [99.22, 99.65] | 99.37 | 99.53 | +0 | 0.4837 | 0 |
| kalidas2017 | 99.20 [98.66, 99.57] | 99.03 | 99.37 | +0 | 1.2985 | 0 |
| WFDB gqrs | 98.97 [98.16, 99.54] | 99.00 | 98.95 | -0 | 8.7213 | 0 |
| rodrigues2021 | 98.61 [97.78, 99.23] | 98.34 | 98.87 | +0 | 4.5139 | 0 |
| neurokit | 98.40 [97.46, 99.22] | 97.84 | 98.98 | -0 | 4.2662 | 0 |
| WFDB xqrs | 97.70 [96.22, 98.95] | 98.97 | 96.47 | +0 | 2.0535 | 0 |
| emrich2023 | 97.24 [94.80, 99.08] | 97.20 | 97.28 | +0 | 11.1666 | 0 |
| hamilton2002 | 96.26 [95.05, 97.27] | 96.48 | 96.05 | +1 | 7.8955 | 0 |
| manikandan2012 | 95.79 [93.58, 97.65] | 96.06 | 95.51 | -0 | 2.1166 | 0 |
| ssf | 95.03 [91.85, 97.51] | 94.38 | 95.69 | +0 | 3.3783 | 0 |
| Matched filter (py-ecg-detectors) | 94.86 [93.36, 96.16] | 95.80 | 93.93 | +0 | 0.8281 | 0 |
| Energy + find_peaks (baseline) | 94.01 [91.34, 96.32] | 92.07 | 96.03 | +0 | 0.5012 | 0 |
| elgendi2010 | 90.03 [86.93, 93.10] | 89.69 | 90.37 | +0 | 13.0770 | 0 |
| engzeemod2012 | 89.72 [86.50, 92.54] | 84.57 | 95.53 | +0 | 25.9384 | 0 |
| christov2004 | 86.71 [82.69, 90.42] | 95.44 | 79.44 | +0 | 57.3475 | 0 |
| khamis2016 | 85.15 [81.90, 88.63] | 96.34 | 76.29 | -0 | 16.1731 | 0 |
| zong2003 | 78.86 [76.16, 81.70] | 92.53 | 68.71 | -0 | 64.4649 | 0 |
| pantompkins1985 | 77.98 [75.75, 80.18] | 79.12 | 76.87 | +0 | 3.4083 | 0 |
| elgendi2013 | 70.39 [66.75, 74.14] | 83.99 | 60.58 | -0 | 3.1839 | 0 |
| nabian2018 | 61.08 [53.70, 68.65] | 58.24 | 64.22 | -0 | 9.8369 | 0 |
| martinez2004 | 47.52 [39.67, 55.97] | 35.51 | 71.83 | +0 | 3.0536 | 0 |
| gamboa2008 | 29.34 [28.04, 30.62] | 42.82 | 22.31 | +1 | 5.3751 | 0 |


## Held-out: GUDBE (106 records, 4 h; nothing was tuned on it)

| Detector | F1 [95% CI] | Se | PPV | marker offset (ms) | s per h of ECG | failed |
|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 99.06 [98.29, 99.63] | 98.88 | 99.24 | +0 | 0.1384 | 0 |
| TiTen (10 Hz) | 99.02 [98.32, 99.56] | 98.81 | 99.22 | +0 | 0.3152 | 0 |
| Fusion (10 Hz, exploratory) | 99.27 [98.69, 99.69] | 99.21 | 99.32 | +0 | 0.4502 | 0 |
| rodrigues2021 | 99.14 [98.66, 99.48] | 99.39 | 98.90 | +0 | 3.6488 | 0 |
| kalidas2017 | 98.92 [98.44, 99.30] | 98.89 | 98.95 | +0 | 1.0898 | 0 |
| emrich2023 | 98.86 [97.80, 99.58] | 98.85 | 98.87 | +0 | 9.2697 | 0 |
| WFDB xqrs | 98.73 [97.80, 99.45] | 98.91 | 98.54 | +0 | 1.4150 | 0 |
| neurokit | 98.66 [97.74, 99.38] | 98.23 | 99.09 | +0 | 1.2844 | 0 |
| WFDB gqrs | 98.48 [97.75, 99.10] | 99.21 | 97.76 | -0 | 6.7902 | 0 |
| Energy + find_peaks (baseline) | 98.07 [96.79, 99.13] | 97.02 | 99.15 | +0 | 0.3468 | 0 |
| manikandan2012 | 97.26 [95.75, 98.64] | 97.38 | 97.14 | +0 | 1.8662 | 0 |
| ssf | 96.06 [94.18, 97.85] | 99.73 | 92.64 | -0 | 0.6289 | 0 |
| khamis2016 | 95.17 [92.79, 97.21] | 98.71 | 91.87 | +0 | 13.4997 | 0 |
| engzeemod2012 | 94.34 [92.19, 96.34] | 91.93 | 96.89 | +0 | 20.0263 | 0 |
| hamilton2002 | 93.08 [91.07, 94.86] | 94.07 | 92.11 | +1 | 5.7513 | 0 |
| elgendi2010 | 91.80 [89.29, 94.32] | 91.48 | 92.12 | +0 | 9.1040 | 0 |
| Matched filter (py-ecg-detectors) | 87.19 [84.12, 89.89] | 87.99 | 86.41 | +2 | 0.8015 | 0 |
| christov2004 | 86.63 [81.89, 91.13] | 90.25 | 83.29 | +0 | 47.6167 | 0 |
| nabian2018 | 84.71 [78.05, 90.44] | 82.03 | 87.56 | -0 | 8.3071 | 0 |
| elgendi2013 | 83.91 [80.44, 87.20] | 92.03 | 77.12 | +0 | 0.6247 | 0 |
| zong2003 | 80.25 [76.64, 83.60] | 87.64 | 74.00 | +0 | 52.6065 | 0 |
| pantompkins1985 | 77.06 [74.09, 80.03] | 77.86 | 76.28 | -2 | 0.7678 | 0 |
| martinez2004 | 73.58 [66.94, 79.37] | 59.43 | 96.58 | +0 | 2.5781 | 0 |
| gamboa2008 | 26.71 [25.71, 27.66] | 41.10 | 19.78 | +1 | 2.7192 | 0 |


Fallbacks used (the detector's own library raised an exception on these records):

- manikandan2012: 4 record(s), NeuroKit2 raised IndexError; patched copy without its unused index block (gudb/s11_maths, gudbe/s19_maths, gudbe/s22_hand_bike, gudbe/s24_walking)
- manikandan2012: 10 record(s), NeuroKit2 raised TypeError; patched copy without its unused index block (gudb/s08_hand_bike, gudb/s08_walking, gudb/s12_sitting, gudb/s14_maths, gudb/s22_hand_bike, gudbe/s05_maths, gudbe/s08_sitting, gudbe/s11_walking, gudbe/s12_maths, gudbe/s21_walking)


tenhz 2.4.0; numpy 2.5.5.
