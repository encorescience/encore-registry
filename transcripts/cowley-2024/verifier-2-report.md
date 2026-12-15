**Verifier report, round 2: cowley-2024-02**

The claims file has 36 claims, and the attempt record has 36 outcomes, one per claim. All four notebooks carry execution timestamps from one complete run on 2026-12-12, 08:02 to 10:05.

### 1. Outcomes

I agree with all 36 stated outcomes. Each matches its criterion and the printed numbers.

The four outcomes that changed or were disputed after round 1 are now right:

- **extfig1c-distance-values, fig3e-variance-decomposition, extfig2-simulation-recovery:** now not reproduced. None of these criteria has a partial case.
- **extfig1c-blind-larger:** blocked by "other", not "data missing". I accept this. Ref. 9 names a Princeton DataSpace deposit that the attempt did not check.

Only extfig1g-control-years has `assumed: true`. The assumption (difference of means as the test statistic) is stated in its deviations and in NB01 cell 30. It is reasonable on its own. Two outcomes rest on the same kind of choice without being marked as assumed:

- **fig1e-distance-changes** rests on the difference of medians. Under means, none of the four named types is significant (NB01 cell 19), which is not reproduced. The record says picking the better of the two is "as the claims file allows". This criterion does not say "under one reading"; only the sine criterion does.
- **fig1e-sine-proportion** rests on means. Under medians it is 0 of 6 (NB01 cell 23).

The paper used one statistic for all of these tests. Under means alone, fig1e becomes not reproduced. Under medians alone, both the sine claim and extfig1g become not reproduced (NB01 cell 29: Pfast p = 0.082). fig1e should be marked `assumed: true`, and the record and README should say the three behavioural outcomes cannot all hold under one statistic. Author question (1) asks the right thing.

### 2. Sentences the printed numbers do not support

**Notebook text**

- **NB01 cell 4:** "the values run from about 4.7 to 42.8". Cells 3 and 8 print a range of 2.13 to 42.77. The finding in the record correctly says 2.1.
- **NB01 cell 17:** "the speed criterion admits 5 to 14% for any type". The cell 16 table runs from 2.0 (LC21) and 2.3 (LC10a) to 13.8 (LPLC2).
- **NB02 cell 0:** "about 6 min of test frames per type". Cell 3 prints 2.6 min (the smallest type) to 14.8 min (control). With 360 frames per session and 13 to 24 sessions per type, LC types get 2.6 to 4.8 min.
- **NB02 cell 29 (Summary) and the fig1f deviation in the record:** "2.6 min per LC type". This is the minimum, not a per-type value (cell 3 prints only the minimum and maximum).
- **NB02 cell 29 and the fig4bc notes in the record:** "LC13 contributes to neither angular velocity nor sine song". In cell 28, LC13's raw sine change is −0.14. Under reading a, negative changes are set to 1, so LC13 does contribute to sine. The sentence holds only under reading b. The outcome is unchanged, because the angular part (0.04) fails either way.
- **NB03 cell 22:** "all six song and forward-velocity pairs". These are 12 pairs: 4 outputs on 3 sequences (cell 21). The record words it correctly.

**Attempt record**

- **fig1f deviation:** "the two evaluations agree to 3e-6". NB02 cell 4 prints 4.05e-6.
- **finding-song-label-rate:** "runs on … to 23.6 times their length". NB01 cell 9 prints 23.6 labels per behaviour frame. At two labels per frame, that is about 11.8 times the track duration. The agreement of 0.98 to 0.998 comes from one session only.
- **finding-angular-jumps:** "reaches about 180 degrees per bin … in 449 of 459 sessions". The 449 in NB01 cell 10 counts sessions with any frame above 90°/bin. The smallest per-session maximum is 832°/s (cell 3).
- **finding-imaging-unlabelled and methods-imaging-flies:** "the subject description is the same text in every file". NB01 cell 11 shows only that it is the same length (915 characters) in all 36 files.
- **Verifications note:** "stopped by the time limit during notebook 04 … notebook 02 took 64 min". In the notebooks supplied, NB04 ran to completion (09:48 to 10:05), and NB02 took 55 min.

**README**

- The run times are low: NB02 "about 45 minutes" took 55 here, NB03 "about 30 minutes" took 47 (the tuning bank alone is 2,397 s, cell 24), and NB04 "about ten minutes" took 17.

Everything else in the conclusions, the Summary sections, the README and the record notes matches the outputs.

**My round-1 reasons in the record:** they are stated faithfully in my own words, with problems 1, 2, 5, 4 and 9 folded into the fig1f, fig3e/fig3d, fig5bc and fig3a rows. One small omission: the extfig8a reason leaves out my "not attempted in any notebook".

### 3. Round-1 points

**Resolved**

- **B1 (angular wrap jumps):** NB02 cell 8. 75 frames carry 0.219 of the angular sum of squares; without them angular R2 is 0.121, still below 0.135.
- **B2 (fresh windows and courtship reading b):** NB02 cell 8. A draw from another chunk gives forward R2 of 0.422 pooled, 0.385 control. Reading b gives 0.328. No draw reaches 0.45.
- **B3 (imaging stimulus series):** NB01 cell 11 prints all 32 series. All start at 0 with no timestamps or intervals, and genotype is empty in all 36 files.
- **B4 (fig5bc):** NB03 cell 31 now has a section saying it was not attempted and why.
- **B5 (the other size scale):** NB03 cells 26 and 29. The 2× scale gives an interaction share of 44.5%, and none of the three examples holds. The coarse grid matches the full grid to 0.001.
  - Correcting my own round-1 wording: the scale that was missing was the Methods scale. The claims file makes the Methods scale the main one; the attempt runs the code scale as its main and says so. Both are now run and both fail, so this does not matter.
- **Section C, per-criterion courtship shares:** NB01 cell 16.
- **B6, B7, B8, B10, B11:** no change was needed, and the responses are correct.

**Remaining that bear on a conclusion**

- **B9 (claims file, fig3a):** reading b, nonzero variance, cannot fail. The outcome passes only through it; under reading a, position (10) and rotation (11) fall short. The attempt deferred this to its questions file. It stays open.
- **New point:** the mixed test statistic across fig1e, the sine claim and extfig1g, as in section 1.
- **fig1f:** retraining on a new split (reading S b) was not run. Because the test frames were mostly training frames, this would be expected to raise R2 if anything, so the not-reproduced outcome looks sound. It is still untested.
- **extfig6d:** reproduced but fragile. Vary position against noKO gives p = 0.048, and seed +2000 gives 2 of 3. The record marks it `seed_sensitive`.
- **Not checked by me:** I did not open the paper's repository, so the layer order and output constants rest on the helper module. I am taking the Pslow/vary-rotation pairing from the claims file.

### 4. Critical findings

No finding in the attempt record is rated `critical`.

I would keep the current ratings:

- Imaging files unlabelled: major.
- Position units given as metres but holding millimetres: minor. The values show it.
- Song-label series labelled 30 Hz but holding 60 Hz: minor. The series length shows it, even though it is a clock-label error.
- Angular velocity jumps and the empty companion files: minor.

The wording problems in the song-label and angular-jump findings are listed in section 2.
