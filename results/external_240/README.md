# Other ways of detecting beats from less data, and a learned detector (tenhz-qrs 2.4.0)

Run outside the main 24-detector benchmark because each needs a different input or its own training
data. Scoring is the benchmark's (±150 ms, one-to-one, TELE outside its artefact mask). Code:
`scripts/external/` (see the docstrings).

| Comparator | Code | Notes |
| :--- | :--- | :--- |
| Yun 2022 CNN | `yun2022_detect.py` | Pretrained model of Yun et al (2022), run unchanged with the authors' code and weights from https://github.com/dactylogram/ECG_peak_detection (not distributed here: that repository has no licence). Trained on MITDB, INCART and QTDB, so MITDB, QTDB and NSTDB are its training data and are not used to compare it. |
| CS matched filter, CR 75 % / 20 measurements/s | `lowrate.py` (csmf_cr75, csmf_m30) | Python port of the compressive-sensing matched filter of Da Poian et al (2018), BSD-3 (notice in the file). 0.5–40 Hz front-end band-pass before compression; template from the first 10 s stretch with 5 beats found by the energy baseline. CR 75 % = N/4 measurements per 1.5 s window (a quarter of the native rate); 20 measurements/s = twice the min–max stream's 10 values per second. 7 TELE records have no 10 s stretch with 5 template beats and score as missed. |
| Level-crossing 6 / 7 bit + gqrs | `lowrate.py` (lc6_gqrs, lc7_gqrs) | Ideal level-crossing converter, AC coupled (causal 0.5 Hz), fixed ±5 mV range; events interpolated back to the native rate and given to WFDB gqrs (the reference arm of Zanoli et al 2020). |

Files:

* `per_record_yun2022.csv`, `per_record_lowrate.csv`: TP/FP/FN per record (benchmark_three.py format).
* `compare_f1.csv`: pooled F1 per database, clean test databases pooled (EDB+NSRDB+TWADB) and held-out
  databases with equal weight (LTAFDB, TELE, GUDB chest strap). Fusion and gqrs rows from results/benchmark_v240
  and results/gudb_240.
* `compare_paired.csv`: Fusion minus each comparator, 95 % CI from 2000 paired bootstrap resamples of records
  (within database).
* `lc_event_rate.csv`: level crossings per second per record (6 and 7 bit); each event is one value with its time. The min–max stream sends 10 values per second, each with its offset within the 200 ms block (5–8 bits).
* `timing_single_thread.json`: detection time, one thread, detectors run one after another on the first 10 EDB
  records (20 h) on one machine (`time_single_thread.py`; Yun 2022 with `yun2022_detect.py --threads 1`).
* `fig_lowrate_compare.png`: NSTDB F1 against SNR, values per second against SNR (with NSTDB's native 360 samples per second), single-thread detection time.

Runs: Yun 2022 on a MacBook (PyTorch CPU); CS matched filter and level-crossing on TELE, GUDB and NSTDB on the
MacBook and on EDB, NSRDB, TWADB and LTAFDB on a 30-core server (identical CSMF results on EDB and TWADB on both).
wfdb 5.5.1, numpy 2.5.5, scipy 1.18.1.
