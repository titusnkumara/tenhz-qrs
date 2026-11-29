# GUDB held-out evaluation: pre-registration

Written and committed before any detector was run on GUDB. Only the reference annotations had been read
(record and beat counts, heart-rate distribution). The analysis is run once; any deviation is listed at the end.

## Purpose

A third held-out database that was not used for any design decision of tenhz-qrs, scored once with the frozen 2.4.0
release. It answers two objections: that the PhysioNet databases are unrealistic for benchmarking (GUDB has motion
noise from walking, a hand bike and jogging), and that LTAFDB and TELE were looked at during the 2.3 and 2.4 changes.

## Data

- Glasgow University ECG Database (Howell and Porr; doi:10.5525/gla.researchdata.716), GitHub mirror
  berndporr/ECG-GUDB at commit 902905e1aff94f8074510a819dc984e5d5afc5b3, folder `docs/experiment_data`.
- 25 healthy adults, 5 tasks (sitting, maths, walking, hand_bike, jogging), 2 min each, 250 Hz, unfiltered.
- Converted with `scripts/convert_gudb.py`: volts to mV, no filtering, 0-based annotations stored 1-based.
- **Primary:** chest strap (about V2-V1), database `gudb`: all 123 annotated recordings, 23,222 beats.
- **Secondary:** Einthoven II, database `gudbe`: all 106 annotated recordings, 18,938 beats.
- Known in advance: heart rates stay below 180 bpm (jogging median 139 bpm; one chest-strap RR interval above
  180 bpm), so GUDB does not test the fast-beat weakness.

## Detectors

- MinEl, TiTen and Fusion from tenhz-qrs 2.4.0 (commit 2d781aa), default settings, through `benchmark_three.py`.
- The 21 competitors through `scripts/competitors.py` unchanged, as for TELE. Installed versions: neurokit2 0.3.0,
  wfdb 5.5.1, PyWavelets 1.8.0, ts2vg 1.2.5 (`requirements.txt` pins wfdb 5.0.0 and PyWavelets 1.10.0; TELE was
  run with the same installed versions). The matched filter (py-ecg-detectors) does not install here and has no result.
- A detector that raises an error scores every beat of that record as missed. Nothing is changed after the run.

## Scoring

The benchmark's rules, as for TELE (without a mask):

- One-to-one matching, closest pairs first. **Primary: raw ±150 ms.** Secondary: ±75 and ±40 ms.
- TP, FP and FN pooled over records before Se, PPV and F1; 95% CI from 2,000 record bootstraps.
- Paired comparison of each 10 Hz detector against every other detector: paired bootstrap CI of the pooled F1
  difference and Wilcoxon signed-rank test on per-record F1, Holm-corrected. A difference is called only when the
  CI excludes 0 and p(Holm) < 0.05.
- Also reported: RR-interval error over consecutive matched beats (MAE, RMSE), F1 per task (chest strap,
  ±150 ms), and the oracle offset-corrected score as a diagnostic only.
- Not computed: the JF score of Porr and Macfarlane (2024). Its definition is not in the version of the paper we
  have, and we will not reconstruct it.

## Statements fixed in advance (primary: chest strap, raw ±150 ms)

For each of Fusion, MinEl and TiTen, exactly one applies:

1. **Best:** significantly better than every other detector.
2. **Tied with the best:** not significantly worse than any other detector.
3. **Behind:** significantly worse than at least one detector; those detectors are named with their F1.

The paper reports the statement for Fusion as the headline GUDB result, with the Einthoven II statement next to it,
whatever they are. The per-task F1 is descriptive; no claim is made from a single task.

## Deviations

None so far.
