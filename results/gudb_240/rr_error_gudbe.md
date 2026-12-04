# RR-interval error over consecutive matched beats (held out: GUDBE)

dRR = (detected interval) - (reference interval) for two consecutive reference beats that were both matched (+/-150 ms, one-to-one). A constant offset between a detector's marker and the annotation cancels exactly, so this measures interval timing, which is what rhythm and HRV analysis use; it is not an oracle. It does not cancel a change of offset from one beat to the next (morphology-dependent marker position), and it is conditional on detection: read it next to Se and PPV. Median is read from 1 ms bins.

| Detector | median abs dRR (ms) | mean abs (ms) | RMSE (ms) | >=20 ms (%) | >=40 ms (%) | >=75 ms (%) | median GUDBE | pairs | Se | PPV |
|---|---|---|---|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 0.5 | 2.6 | 7.5 | 0.7 | 0.7 | 0.3 | 0.5 | 18594 | 99.30 | 99.66 |
| TiTen (10 Hz) | 0.5 | 2.3 | 6.9 | 0.6 | 0.6 | 0.2 | 0.5 | 18536 | 99.14 | 99.55 |
| Fusion (10 Hz, exploratory) | 0.5 | 2.4 | 8.0 | 0.8 | 0.8 | 0.3 | 0.5 | 18714 | 99.65 | 99.76 |
| neurokit | 0.5 | 3.0 | 9.5 | 1.0 | 0.9 | 0.5 | 0.5 | 18461 | 98.77 | 99.64 |
| elgendi2013 | 0.5 | 5.7 | 20.2 | 5.4 | 3.0 | 1.8 | 0.5 | 17020 | 94.48 | 79.17 |
| WFDB gqrs | 0.5 | 3.5 | 9.7 | 3.8 | 0.7 | 0.3 | 0.5 | 18720 | 99.57 | 98.12 |
| ssf | 0.5 | 2.4 | 4.8 | 0.5 | 0.1 | 0.1 | 0.5 | 18760 | 99.80 | 92.71 |
| emrich2023 | 0.5 | 1.1 | 10.0 | 1.2 | 1.0 | 0.7 | 0.5 | 18678 | 99.51 | 99.54 |
| engzeemod2012 | 0.5 | 3.8 | 14.9 | 1.9 | 1.8 | 1.5 | 0.5 | 16877 | 93.18 | 98.21 |
| Energy + find_peaks (baseline) | 0.5 | 3.1 | 9.4 | 1.8 | 0.6 | 0.4 | 0.5 | 18043 | 97.47 | 99.61 |
| martinez2004 | 0.5 | 2.3 | 7.2 | 0.4 | 0.3 | 0.2 | 0.5 | 9809 | 59.92 | 97.39 |
| rodrigues2021 | 0.5 | 2.7 | 6.8 | 1.1 | 0.3 | 0.2 | 0.5 | 18670 | 99.56 | 99.07 |
| WFDB xqrs | 0.5 | 4.3 | 15.0 | 3.1 | 1.5 | 1.1 | 0.5 | 18723 | 99.66 | 99.28 |
| nabian2018 | 0.5 | 3.3 | 12.9 | 1.0 | 0.9 | 0.8 | 0.5 | 14965 | 83.54 | 89.17 |
| christov2004 | 4.5 | 13.2 | 32.5 | 14.3 | 10.5 | 6.4 | 4.5 | 18613 | 99.31 | 91.66 |
| khamis2016 | 4.5 | 5.2 | 14.4 | 4.5 | 1.7 | 1.0 | 4.5 | 18767 | 99.80 | 92.89 |
| elgendi2010 | 4.5 | 9.0 | 24.6 | 10.0 | 9.8 | 1.3 | 4.5 | 18431 | 98.76 | 99.46 |
| manikandan2012 | 4.5 | 9.3 | 17.5 | 12.3 | 4.0 | 1.1 | 4.5 | 18606 | 99.36 | 99.12 |
| kalidas2017 | 4.5 | 4.0 | 13.2 | 1.8 | 1.2 | 0.9 | 4.5 | 18718 | 99.58 | 99.65 |
| zong2003 | 4.5 | 18.5 | 40.9 | 21.1 | 16.1 | 9.0 | 4.5 | 18491 | 99.04 | 83.63 |
| Matched filter (py-ecg-detectors) | 4.5 | 17.6 | 41.8 | 22.1 | 14.0 | 7.8 | 4.5 | 18488 | 98.86 | 97.08 |
| hamilton2002 | 8.5 | 18.2 | 30.2 | 41.4 | 8.9 | 2.7 | 8.5 | 18583 | 99.21 | 97.15 |
| pantompkins1985 | 28.5 | 30.8 | 44.7 | 55.1 | 36.0 | 10.5 | 28.5 | 18658 | 99.41 | 97.39 |
| gamboa2008 | 112.5 | 94.1 | 124.6 | 67.5 | 62.1 | 58.1 | 112.5 | 15932 | 91.49 | 44.04 |
