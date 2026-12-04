# RR-interval error over consecutive matched beats (held out: GUDB)

dRR = (detected interval) - (reference interval) for two consecutive reference beats that were both matched (+/-150 ms, one-to-one). A constant offset between a detector's marker and the annotation cancels exactly, so this measures interval timing, which is what rhythm and HRV analysis use; it is not an oracle. It does not cancel a change of offset from one beat to the next (morphology-dependent marker position), and it is conditional on detection: read it next to Se and PPV. Median is read from 1 ms bins.

| Detector | median abs dRR (ms) | mean abs (ms) | RMSE (ms) | >=20 ms (%) | >=40 ms (%) | >=75 ms (%) | median GUDB | pairs | Se | PPV |
|---|---|---|---|---|---|---|---|---|---|---|
| MinEl (10 Hz) | 0.5 | 2.5 | 7.7 | 1.0 | 0.9 | 0.2 | 0.5 | 22623 | 98.88 | 99.59 |
| emrich2023 | 0.5 | 0.4 | 4.7 | 0.2 | 0.2 | 0.1 | 0.5 | 22354 | 97.31 | 97.40 |
| engzeemod2012 | 0.5 | 2.7 | 12.0 | 1.2 | 1.2 | 0.9 | 0.5 | 18891 | 85.24 | 96.28 |
| WFDB gqrs | 0.5 | 4.2 | 11.4 | 7.3 | 0.8 | 0.3 | 0.5 | 22904 | 99.43 | 99.38 |
| nabian2018 | 0.5 | 1.9 | 6.3 | 0.2 | 0.2 | 0.2 | 0.5 | 12114 | 58.63 | 64.66 |
| WFDB xqrs | 0.5 | 5.0 | 14.6 | 7.7 | 1.6 | 0.9 | 0.5 | 22928 | 99.58 | 97.07 |
| rodrigues2021 | 0.5 | 3.3 | 8.7 | 4.2 | 0.4 | 0.2 | 0.5 | 22458 | 98.58 | 99.11 |
| elgendi2010 | 0.5 | 8.3 | 22.7 | 10.0 | 9.7 | 0.7 | 0.5 | 22532 | 98.58 | 99.33 |
| Energy + find_peaks (baseline) | 0.5 | 3.6 | 9.7 | 5.8 | 0.5 | 0.2 | 0.5 | 20559 | 92.40 | 96.38 |
| ssf | 0.5 | 1.9 | 3.6 | 0.1 | 0.1 | 0.0 | 0.5 | 21412 | 94.42 | 95.73 |
| martinez2004 | 0.5 | 1.9 | 5.7 | 0.2 | 0.2 | 0.1 | 0.5 | 6875 | 34.96 | 70.72 |
| neurokit | 0.5 | 2.1 | 5.7 | 0.3 | 0.3 | 0.1 | 0.5 | 22378 | 98.03 | 99.17 |
| kalidas2017 | 0.5 | 3.1 | 9.8 | 1.1 | 0.7 | 0.5 | 0.5 | 22936 | 99.50 | 99.84 |
| elgendi2013 | 0.5 | 4.8 | 16.0 | 6.9 | 1.8 | 1.2 | 0.5 | 18181 | 85.49 | 61.66 |
| Fusion (10 Hz, exploratory) | 0.5 | 2.1 | 6.2 | 0.7 | 0.6 | 0.1 | 0.5 | 22956 | 99.67 | 99.84 |
| TiTen (10 Hz) | 0.5 | 2.4 | 8.1 | 1.2 | 1.2 | 0.1 | 0.5 | 22596 | 98.82 | 99.25 |
| Matched filter (py-ecg-detectors) | 0.5 | 7.7 | 24.8 | 11.0 | 4.6 | 2.5 | 0.5 | 22788 | 99.13 | 97.20 |
| zong2003 | 4.5 | 13.7 | 31.8 | 17.3 | 10.4 | 5.8 | 4.5 | 22633 | 98.82 | 73.38 |
| khamis2016 | 4.5 | 4.7 | 13.6 | 3.4 | 1.7 | 1.1 | 4.5 | 22402 | 97.26 | 77.02 |
| hamilton2002 | 4.5 | 14.2 | 24.7 | 34.7 | 6.5 | 1.1 | 4.5 | 22879 | 99.39 | 98.95 |
| manikandan2012 | 4.5 | 8.3 | 16.0 | 10.9 | 3.2 | 0.8 | 4.5 | 22276 | 97.76 | 97.19 |
| christov2004 | 4.5 | 8.3 | 22.2 | 9.3 | 4.8 | 2.4 | 4.5 | 22781 | 99.19 | 82.56 |
| pantompkins1985 | 8.5 | 25.3 | 37.7 | 46.3 | 34.5 | 5.8 | 8.5 | 22956 | 99.57 | 96.74 |
| gamboa2008 | 104.5 | 88.8 | 119.4 | 65.1 | 59.9 | 57.3 | 104.5 | 18479 | 89.09 | 46.41 |
