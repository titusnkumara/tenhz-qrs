# Robustness ranking (raw +/-150 ms, eight unseen databases)

Loss = F1 points below the best competitor on a database (negative: better than every competitor). Rank intervals: 95% over 1,000 bootstrap resamples of records.

| Detector | Mean loss | Rank (95% interval) | Worst loss (database) | Rank (95% interval) | Records F1 < 50% (%) |
| :--- | ---: | :---: | ---: | :---: | ---: |
| Fusion (10 Hz) | -0.05 | 1 (1-1) | 0.84 (TELE) | 1 (1-1) | 0.8 |
| MinEl (10 Hz) | 0.40 | 2 (2-2) | 2.04 (TELE) | 2 (2-2) | 0.6 |
| TiTen (10 Hz) | 0.82 | 3 (3-3) | 5.42 (TELE) | 3 (3-6) | 1.1 |
| WFDB gqrs | 1.24 | 4 (4-5) | 6.32 (NSTDB) | 5 (3-8) | 0.2 |
| neurokit | 1.30 | 5 (4-5) | 6.73 (NSRDB) | 6 (3-6) | 0.5 |
| manikandan2012 | 1.83 | 6 (6-6) | 6.28 (TELE) | 4 (3-7) | 1.5 |
| elgendi2010 | 3.10 | 7 (7-9) | 8.21 (NSRDB) | 8 (6-8) | 0.6 |
| emrich2023 | 3.17 | 8 (7-9) | 21.31 (TELE) | 12 (11-12) | 4.7 |
| rodrigues2021 | 3.29 | 9 (7-9) | 11.17 (TELE) | 9 (9-9) | 0.7 |
| Energy + find_peaks | 3.95 | 10 (9-11) | 7.62 (TELE) | 7 (6-8) | 2.2 |
| kalidas2017 | 4.75 | 11 (10-13) | 34.25 (TELE) | 13 (13-17) | 7.6 |
| hamilton2002 | 5.14 | 12 (11-14) | 36.87 (TELE) | 16 (14-18) | 6.7 |
| WFDB xqrs | 5.19 | 13 (11-14) | 37.08 (TELE) | 17 (13-19) | 7.0 |
| pantompkins1985 | 5.63 | 14 (13-15) | 36.26 (TELE) | 14 (13-18) | 7.7 |
| khamis2016 | 6.16 | 15 (12-15) | 13.71 (GUDB) | 10 (10-11) | 1.3 |
| Matched filter (py-ecg) | 9.55 | 16 (16-16) | 36.41 (TELE) | 15 (14-18) | 10.3 |
| zong2003 | 12.44 | 17 (17-18) | 18.05 (NSRDB) | 11 (10-12) | 0.7 |
| engzeemod2012 | 12.83 | 18 (17-18) | 53.31 (TELE) | 24 (22-24) | 14.0 |
| nabian2018 | 15.27 | 19 (19-21) | 38.17 (GUDB) | 18 (13-21) | 13.0 |
| christov2004 | 16.66 | 20 (19-22) | 44.01 (TELE) | 20 (18-21) | 15.9 |
| ssf | 17.06 | 21 (19-22) | 44.29 (TELE) | 21 (18-22) | 20.5 |
| elgendi2013 | 18.21 | 22 (21-22) | 42.32 (TELE) | 19 (18-21) | 12.1 |
| martinez2004 | 33.60 | 23 (23-23) | 52.88 (GUDB) | 23 (22-24) | 43.9 |
| gamboa2008 | 43.85 | 24 (24-24) | 50.72 (NSRDB) | 22 (21-24) | 36.7 |
