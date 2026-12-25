The round-2 revision of `itti-2006-01` is done. No outcome changed, and I propose no changes. `python tools/entry.py all entries/itti-2006` passes with 0 errors; the three notebooks took 56, 40 and 14 minutes. Nothing is committed.

## Outcomes
The tally is still 11 reproduced, 6 partially reproduced, 3 not reproduced and 1 blocked. The verifier agreed with 20 of the 21.

**`intensity-least-affected` stays reproduced, against the verifier, who would record "not reproduced".** The disagreement is recorded.
- **The objection was right:** the paper has one foveation constant and my main setting used two. It is now 530 pixels in both variants, which is the claims file's reading (b). Of the distances tried, it fits Figures 3 and 4b best when the two figures are weighted equally.
- **New evidence:** the verifier could only see the 530-pixel reading on 15 traces, where the order is reversed. On all 45 traces, 530 gives the paper's order (intensity 324, colour 361), and so does 640. Only 400 reverses it.
- **Still fragile:** 8 of the 19 clip selections give the reverse order. This is also the second time I changed the constant after seeing scores; the README, notebook and record all say so.

## Added or corrected
- **Scores:** the new setting moves the foveated score to 78.51% and the shifted score to 61.06%. `table1-nsf-salience` now depends on the clips, with 10 of 19 selections within tolerance.
- **New notebook:** `foveation_itti_2006.ipynb` runs the other constants on the same 45 traces.
- **Seed sensitivity:** `table2-variant-barely-affects-random` is now marked seed-sensitive, and the selection B failure is reported.
- **Short readings:** the photograph, onset, pyramid-level and 240 Hz runs now use the main setting.
- **Assumptions and findings:** the eye-centred integrators are listed as an assumption, with a new finding that asks the authors about them.
- **Text:** the unsupported sentences are corrected or removed, including my round-1 response that misstated the verifier's request.
- **Reader question:** the open question on the foveation constant now asks about the claims file's 600-pixel limit.

## Not done
- **Unexplained scores:** I did not find why the shifted score is so low or the human-derived score so high.
- **Shorter runs:** to fit the time limit, the short readings use 120 frames per trace (previously 160 or 300), and the 700-pixel run was dropped.
- **All 235 traces:** these are still scored only on the raw clips.
- **Screen-centred integrators:** this alternative was not run.

The changes under `tools/` were there before I started, and I left them alone.
