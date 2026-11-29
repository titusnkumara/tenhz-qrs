# Fusion 2.4.0: design record

## Problem

Above 180 bpm (63,171 reference beats on the unseen databases, 99.7% of them in `LTAFDB`) `Fusion` 2.3.1 found 84.29% of
beats, against 97.9-99.0% for `xqrs`, `christov2004` and `khamis2016`. Two causes were confirmed on the beats it missed:
`MinEl`'s refractory period (0.302 s) and `TiTen`'s fixed width test (more than 3 stream samples either side of a
peak). Neither the irregular-beat factor in `MinEl` nor the decoder's minimum RR (0.25 s) was a cause.

## What was tried (all against 2.3.1, rule: no database loses more than 0.1 F1)

| Change | Se >180 bpm | Outcome |
| :--- | :---: | :--- |
| Standalone `MinEl` refractory 0.26 s + `TiTen` width 0.80 s | 84.4 / 86.5 / 88.1 (MinEl / TiTen / Fusion) | rejected: EDB, QTDB, NSTDB lose up to 0.97 F1 |
| `TiTen` width test off inside `Fusion` only, 2.3 decoder | 87.1 | rejected: NSTDB −0.44 |
| as above, decoder retuned on clean + noisy training data | 84.4 | passes the rule, but the gain is lost |
| as above, decoder retuned with a fast-beat regime added (adopted) | 87.25 | passes the rule |

The fast-beat regime declares the clean training records' sampling rate 1.25-1.5× the true rate, which compresses them in
time (weight 0.35 in the objective). The other regimes are clean, 12, 6, 0 and −3 dB synthetic noise. Only `MITDB`
(without 118 and 119) and `SVDB` were used for tuning. The eight decoder values are in `decoder_choice.json`.

## Result (F1 at ±150 ms, raw; 2.3.1 → 2.4.0)

| MITDB | SVDB | EDB | NSRDB | QTDB | TWADB | NSTDB | Test | LTAFDB | TELE |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| −0.05 | −0.02 | −0.02 | −0.00 | −0.01 | +0.05 | −0.05 | −0.01 | +0.03 | +0.55 |

Sensitivity by heart rate in `hr_bins.csv`: above 180 bpm 84.29 → 87.25 (PPV 99.05), 140-180 bpm 98.09.
Single-process detection time is 3% lower than the 2.3 decoder (69 test records).

## Caveats

- The held-out databases were scored for more than one candidate before adoption (`LTAFDB` and `TELE` for each row
  of the table above), so they are not strictly untouched for this change.
- Fusion stays below `xqrs`, `christov2004` and `khamis2016` above 180 bpm. Those beats are 0.54% of the unseen beats.
- `tenhz.fusion.run_chain(x, fs, params=tenhz.fusion.FUSION_2_3)` reproduces 2.3.x exactly.
