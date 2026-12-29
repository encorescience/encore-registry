# Verifier report, round 2

I read the materials only and re-ran nothing. The claims file and the attempt record both hold 39 claims: 19 reproduced, 14 partially reproduced, 3 not reproduced, 3 blocked. The README table and the notebook summaries give the same outcomes.

**Main problem:** the conclusions of notebooks 3 and 4 quote numbers from a different run than the outputs beside them. No outcome changes, but the text, one seed flag and a README paragraph are wrong.

## 1. Outcomes and assumptions

I agree with all 36 tested outcomes. The five changed since round 1 (fig1g, ed5c, ed6, fig4e, ed17d) now match mine. Remarks on some:

- **fig1i-rnn-rotation:** I agree with partially reproduced. `seed_sensitive: true` is wrong, because notebook 4 cell 4 prints "partial" for all five seeds.
- **ed14c-subsampled-members:** partially reproduced follows the criterion. The failing part rests on a temporal index that both the author and I consider unsound. The two sound measures hold at every quantile.
- **ed15-sorting-quality:** not reproduced follows the criterion. The note says the paper's own CA3 test (p = 0.005) also fails it, so this outcome is weak evidence against the paper.
- **ed11a-first-dimension-variance:** I agree with reproduced. Reading (b) passes in all five seeds, so "depends on the seed" applies to reading (a) only.
- **fig3d-visual-deep, ed13-allen-ca1-v1:** I agree they are untested. `too_large` is the wrong reason, since the notes themselves say the block is "one of time and not of access".
- **ed10d-odor-specificity:** I agree with blocked.

**Assumptions.** Eight outcomes carry `assumed: true`: fig1i, ed8de, ed8c, fig3c, fig3d (space and odor), fig4c, ed14c and fig4e. Each is stated.
- They are reasonable, with two cautions. The 10% limit in ed8de and the 0.5 limit in ed8c decide those outcomes and have no basis in the paper. ed8c also depends on peak normalisation.
- Position as one regressor (fig4e) is a fair reading of the Methods.
- fig1g calls its half-window dimension count "an assumption" but has no flag. ed5a and ed6 use the same fits and do not state it.

## 2. Sentences against the printed outputs

The conclusions in notebooks 1 and 2 match their outputs, apart from the smaller points below. All 36 conclusions are identical to the record's notes, so each error appears in both places.

**Notebook 4, conclusion in cell 5, output in cell 4**

| Text | Printed |
|---|---|
| "test loss 8.2 against 0.96" | fixed 8.475 (a) and 9.296 (b) |
| "Reading (a) has 2 of 10 and reading (b) 3 of 10" | 1/10 and 0/10 at 500 epochs; 2/10 and 2/10 at 200 |
| "the median r is 0.45 and 0.08" | +0.37 and +0.30 at 500 epochs; +0.27 and +0.22 at 200 |
| "from 85 to 68 deg" | 85 to 74 deg |
| "Under the seed plus 4000 reading (b) reaches most sessions" | False for every reading and seed |

"Depends on the seed" for this claim is therefore unsupported in notebook 4 cell 6 and in the README.

**Notebook 3**
- **Cell 7 (output cell 4):** "alignment is 0.39 against 0.07" is printed as 0.442 against 0.067. "0.44 against 0.06" is printed as 0.432 against 0.053.
- **Cell 10 (output cell 9):** "0.089 against 0.127, p = 0.0425" is printed as 0.088 against 0.133, p = 0.0342. "0.086 against 0.124" is printed as 0.084 against 0.121.
- **Cell 10:** "random row order brought the index from about 0.4 to about 0.02" has no output in any notebook. The record says the trial was run outside the locked environment.

**README**
- "Notebooks 3 and 4 are unchanged in code since their earlier run there, and their executed copies come from that run; a run of all four together was stopped by a time limit."
- The execution timestamps contradict this. The four notebooks ran back to back on 2026-12-29:

| Notebook | Start (UTC) | End (UTC) |
|---|---|---|
| 1 | 06:35 | 07:18 |
| 2 | 07:18 | 07:44 |
| 3 | 07:44 | 08:07 |
| 4 | 08:07 | 08:35 |

- "About 3 GB" and "up to 8 GB of memory" are not printed anywhere.

**Attempt record**
- **ed15 response:** "A question asks whether the criterion fits the paper's own CA3 result." No such question exists. The only two questions in the record concern the within angle and the analysis code.
- **ed13 note:** "R = 0.523 against the expected 0.215, n = 290 cells" has no output in any notebook. The same holds for the 3-session trial cited in fig3d-visual-deep.
- **fig1g and fig1i responses:** they mention trials on three and two sessions without giving the results or an output.
- **fig5b-pre-sleep-near-zero:** the note leaves out a relevant result. With M05_ses-20240731 as deposited, CA1-RSC ripples give t = 2.07, p = 0.063 (notebook 2 cell 33). On the supplement's sessions the paper's significance pattern then no longer holds. Reading (a) was not run as deposited.

**Smaller points**
- Notebook 1 cell 70 omits the clock correction from "Differences from the paper's method". Several items there do not name their claim, for example "No surrogates are used".
- Notebook 1 cell 2 says all 15 files carry the novel-maze description. Cell 9 prints it for four.
- Notebook 2 cell 43 says "Of 1,777 events". That is the CA1-CA3 count; CA1-RSC has 1,889.

**My round-1 reasons:** all 39 are quoted word for word, with my outcomes correct.

**Claims file.** These points from round 1 stand:
- It says the rule dropping two CA1-CA3 sessions is not stated, and does not use the supplement's sample sizes.
- ed14c leaves out panel d's members over all significant subspaces.
- The Allen claims are limited to functional connectivity sessions, which cannot supply the supplement's 44.

## 3. Round-1 points

**Resolved**
- B5: partner weights are shown over five seeds.
- B9, B12 and B14.
- B11: violation rate without the ceiling, and threshold shares.
- B6 for fig3b, fig3c, ed15, fig5b and fig5f.
- B7 for fig5b, fig5e and fig5f.
- B10 in part: pooled percentiles were run.
- B15 in part: the files' burst index was run.

**Stated but not tested**
- B1: the row-order bias.
- B3: the overlap in reading (b).
- B4: the limits of the RNN test.

**Remaining, and bearing on a conclusion**
1. The conclusions of notebooks 3 and 4, their notes, the fig1i seed flag and the README run statement must be redone from the current outputs.
2. ed14c has no run on all sessions with shuffled rows or on all bins (B1, B2). Its temporal part is undecided.
3. fig1g and ed6 part (1) have no full run with non-overlapping halves and dimensions tested per half (B3).
4. fig1g and fig2d were not run with M05_ses-20240731 as deposited (B7).
5. fig4c was not run on the supplement's 10 sessions (B6).
6. fig1i shows no evidence that the networks learn. Test R², an aligned start and all windows are missing (B4).
7. The Allen claims are untested (B13). My point that DANDI:000021 is probably also needed was not answered.
8. The fig2d note does not say that alternate trials split by running direction (B8). A reader could take reading (b)'s failure as evidence against the claim.

**Remaining, and not bearing on a conclusion as far as the outputs show:** SiNAPS fits conditioned on one region, and 10 ms smoothing outside ed3b (B10).

## 4. Critical findings

One finding is rated critical: **number 1**, the behaviour clock of M05_ses-20240731. It names notebook 1, `finding-position-clock`, which is cell 7.

- **Shown in cell 7:** the decoding error is 24.4 cm as deposited and 9.9 cm at −6 s. The theta-speed correlation is 0.20 at −6 s and −0.04 unshifted.
- **Loosely worded:** "the same shift in each third" is printed as −6.0, −6.0 and −6.5 s.
- **Shown elsewhere:** "The other 14 maze sessions are aligned" rests on cell 5. Cell 7 shows only one control session.
- **Not shown by any output:** "Nothing in the file shows it".
- **Correction applied:** the analysis uses 5.75 s, while the finding says 6 s. No output derives 5.75 s, though cell 5 confirms that it works (9.5 cm).
- **Rating:** `critical` is right. The signals are on different clocks and only decoding or theta reveals it. It also changes results: cell 18 gives 12 against 8 CA1-CA3 dimensions, and a first-dimension weight correlation of 0.62 between the two versions.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.

## Not checked

- The supplement's figure values quoted in notebook 2 (Supplementary Figs. 6 and 9b,d). The PDF could not be rendered here, and a command to read my text extraction of it was denied.
- The notebooks' plots.
- `docs/protocol.md`, which was not in my materials.
