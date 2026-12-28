I've finished the author run (steps 1 to 6). The entry passes `check`, its notebook runs in about 37 s from a clean environment, and the handover package is built. Nothing is committed.

**1. Outcomes** (version 1.0.0, the only one published; 21 claims; 20 reproduced, 1 partially reproduced, none blocked)

| Claim | Outcome |
|---|---|
| table1-cohort-link | reproduced |
| fig1-single-tape-poor | reproduced (chest R² 0.684, abdomen 0.575; scaled sum 0.726) |
| fig3-scaled-sum-weight-r2 | reproduced (0.796) |
| fig2-scaled-sum-r2 | reproduced (0.726) |
| unscaled-sum-r2 | reproduced (0.774 with weight normalisation, 0.717 without) |
| weight-normalisation-improves | reproduced |
| fig3-offset | reproduced under reading (a) only (1.03 mL/kg; reading (b) gives 1.72) |
| fig5-subject-specific | reproduced (median subject R² 0.899, against 0.796 pooled) |
| fig4a, fig4b, fig4c | reproduced |
| fig6-8-consistent-within-subject, fig8-panting-dominance-varies | reproduced |
| fig9-11-amplitude-by-breath-type, fig9-11-panting-chest-lags | reproduced |
| fig12-loops-wider-in-active | partially reproduced (panting loop widest, but deep is not wider than normal at 0 cmH2O) |
| fig13, fig14 (both claims), fig15 | reproduced |
| normal-abdomen-exceeds-chest | reproduced at 0 cmH2O only (reading a) |

Apart from fig3-offset and fig12, every outcome holds under every combination of readings the claims file names.

**2. Dataset, assumptions, questions**
- **Subject link:** the paper's Table 1 matches dataset subjects 1–15 and 17–30. The excluded subject is dataset subject 16: its 4 cmH2O deep trial is missing from the processed data and its raw inspiratory sensor reads 0. So the paper's subjects 16–29 are dataset subjects 17–30, and nothing in the dataset documents this (recorded as an undocumented selection, about the paper).
- **Rated major:** in 26 of 269 trials, mostly at 4 and 8 cmH2O, expired volume is under 20% of inspired, which points to a failed expiratory flow channel.
- **Rated minor:**
  - The raw files end with rows of negative time and a 108 mm placeholder circumference.
  - `subject-info.csv` is an Excel workbook.
  - The README's file and column names don't match the files.
  - Subject 2's normal trials last 125 s, not 65 s, and one processed panting trial keeps only 6.6 s of 35 s.
  - The breath start marks miss breaths in 3 trials.
  - Three smokers or vapers have no type of use recorded.
- **Assumption:** reading B2 (flow crossing from negative to positive) needs a 0.05 L/s hysteresis, because literal crossings number in the hundreds per trial at PEEP. The dataset's own breath starts (B1) don't use it and give the same outcomes, so no outcome is marked `assumed`.
- **Question for the paper's authors** (a `methods_unavailable` finding): how the offset was read; how breaths, tidal volume and peak expansion were defined; and which PEEP Figure 12 shows and how loop width was judged.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. The clock check is written for spikes and trial tables. Flow and tapes here share one file, so I compared tidal volume with tape expansion with the tape breath shifted within each trial: R² is 0.556 unshifted and at most 0.052 shifted.
2. "No embedded numbers" doesn't say how to treat the paper's own table needed for a link claim. I copied Table 1 into the helper and listed the paper under `inputs`.
3. Nothing says what to do when a reading named by the claims file can't be run literally (B2). I added the hysteresis as a stated assumption.
4. It is unclear whether `measured` belongs on a claim with no expected values (fig1). I recorded the two single-tape R² values.
5. "A mismatch between files and paper is about the data" sits uneasily with a renumbering done only in the paper. I filed it as `selection_undocumented`, about the paper.
6. The header is asked to give the SHA-256 of each file read, but they are only known after reading. The header gives the `SHA256SUMS.txt` hash, and a code cell right after it prints all the others.
7. PhysioNet returned an occasional 502. The helper retries up to four times and then raises, so a failed read is still an error.

**4. Runtime and failures:** about 25 minutes of work (22:47 to 23:11 UTC). The only failure was one transient 502 during development, which led to the retry above.

The repo root shows untracked `.bashrc`, `.idea`, `scripts` and similar entries. They are sandbox device mounts, not files I created; leave them out of the commit.

Files are in `entries/guy-2023/`:
- `reproduce_guy_2023.ipynb`
- `cpapbreath.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/guy-2023-01.yaml`.
