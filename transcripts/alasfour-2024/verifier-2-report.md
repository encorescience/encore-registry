**Round 2 verification: Alasfour & Gilja (2024) on DANDI:000055**

The claims file has 31 claims, and the attempt record gives an outcome for each of them: 20 reproduced, 10 partially reproduced, 1 not reproduced. 28 of the outcomes carry `assumed: true`. I found nothing where the claims file misreads the paper. I also checked the Figure 3 legend wording, "more than 70% for all frequency bands", and the claims file has it right.

### 1. Outcomes

I agree with all 31 outcomes. Each one follows its criterion from the printed counts. Three outcomes changed since round 1, and all three changes follow from the new main channel set:

- **fig4-missing-rois: partially reproduced → reproduced.** Under O5 a-i on the main channel set, exactly 02 and 04 lack an ROI. This is 1 of the 4 judged ROI readings (cell 59).
- **fig5-parietal-temporal-no-gamma: partially reproduced → reproduced.** The criterion holds in 2 of 256 judged readings (a-i, O5 a-i, O7 b) (cell 76).
- **all-rois-but-inferior-parietal: reproduced → partially reproduced.** The full criterion holds in 0 of 256 readings, and the partial condition (six of seven) in 6 (cell 85).

The two "(provisional)" outcomes from round 1 now have the breakdown I asked for. posthoc-band-averages holds in 29 of 512 judged readings and posthoc-roi-averages in 44 of 256. All of these use O5 (a) or (b), and none uses (c) (cells 47 and 50).

The assumptions are stated, once per outcome, in the shared deviations. All of them are reasonable:

- **Main channel set.** These are the electrodes good on the participant's day with the fewest good electrodes. This count matches Table 1 for 4 of 5 participants, which is a better basis than the round-1 choice.
- **Main reading.** O4 a-ii, O5 a-ii, O6 a, O7 a, and a chance level from all test samples. All of these are now readings the claims file names.
- **Other choices.** Single-label epochs only, NaN bins dropped, and the epoch offset. The offset is stated together with its caveat that the clock of sub-04 ses-3 is not established.

One assumption is only partly spelled out. The main channel set is applied to every day, so it includes electrodes that are flagged bad on other days. For participant 04 that is 67 − 58 = 9 electrodes, and for participant 08 it is 82 − 68 = 14 (cell 21). The record does say "These electrodes are used on every day", and the all-days variant brackets the effect, so I count this as stated.

Three outcomes depend on which channel set is used. A fourth, fig2-highest-accuracy, holds in 30 or 32 of 64 pipelines whichever set is used.

### 2. Sentences the numbers do not support

- **Cell 16** says the ROIs agree "(69 to 77% among electrodes the matrix puts in one of the eight ROIs)". The printed `eight_roi_label_agreement` values are 0.731, 0.774, 0.690, 0.641 and 0.685, so the range is 64 to 77%. The attempt record has this right (0.641 to 0.774).
- **Attempt record, `methods_unavailable` finding, question (1):** "With n per fold and alpha 0.05 no feature is significant here." Cell 27 prints "main pipeline, chance (0.05, 'fold') significant features: 5".
- **Attempt record, the shared deviation on all assumed outcomes, plus the Summary (cell 119) and the round-1 response:** "Leaving it out [sub-04 ses-3] does not change which claims hold under the main reading." Cell 117 checks only the 12 Figure 2 and Figure 5 claims (FIG2 + FIG5). It does not check the ANOVA, post-hoc, Figure 3, 4, 6 or 7 claims, and it does not check any judged reading other than the main one.
- **Attempt record, second `other` finding:** "Every other day with enough bins of each class decodes above chance (0.620 to 0.908)." This leaves out participant 04's day 7, which passes the notebook's bin threshold and decodes at 0.500 against a chance level of 0.682 (cell 12). Cell 13 does mention it.
- **README:** "Every analysis runs under the grid of readings the claims file names." This is not true for two sections:
  - Figure 3 runs only O4 a-ii and b-ii, and only O5 a-ii and b-i (cell 53).
  - Figure 7 runs only O4 a-ii.

  The attempt record states both restrictions.
- **README** says the run takes "about 21 minutes, 13 of them streaming". The printed times are 19.4 min in total and 12.2 min for extraction (cells 120 and 5). This is minor.
- **fig4-participant2-high (cell 63 and the record), wording only:** "at most 0.800 in any reading". The main-reading inferior temporal low gamma is 0.80046, which is above 80%. The outcome is still right, because high gamma is 0.784 and the criterion needs both to exceed 80%.

Every other "**Result:" sentence, the Summary, the README table and the record's notes match the printed outputs.

The `verifications` block states my round-1 reasons faithfully, close to verbatim. The only change is in posthoc-band-averages, where "rather than the author's (c)" became "not only the author's (c)". The meaning is the same.

### 3. Round-1 points

**Resolved:**

- **Problem 1 (channel set).** It is now the minimum-over-days set, and the old set is shown as a variant in every section.
- **Problem 2 (ROI reading).** The main reading is now O5 (a)(ii), O5 (c) is only a variant, and every section prints the O5 breakdown.
- **Problem 4 (`roi_assignment` reading "a").** It now requires a nonzero weight (ajile.py:626).
- **Problem 5 (ANOVA type III).** It now uses sum-to-zero coding.
- **Problem 7 (O13 (a) chance).** O13 (a) is now also run against the participant-level chance.
- **Problem 6 (ranking leak in O15 (b)).** The record now discloses it, and adds that one participant also exceeds 80% under O15 (a).
- **Section C requests.** The notebook now gives per-day accuracy for every participant, the minutes per day and per blocklist label, and the main pipeline without 04's day 3.

**Still open, and bearing on conclusions:**

1. **The reproductions rest on few readings that don't overlap (Problem 3).** This is now disclosed (cell 115 and the README) but not removed. Several "reproduced" outcomes rest on 2 to 17 of 256 judged readings:
   - fig2-rois-three-bands: 16
   - fig2-beta-temporal-only: 17
   - fig2-single-band-rois: 4
   - fig5-pre-postcentral: 2 (O7 a)
   - fig5-parietal-temporal-no-gamma: 2 (O7 b)
   - fig5-theta-alpha-lower-talking: 22

   The main reading meets 4 of the 12 Figure 2 and 5 claims. No single reading meets more than 3 of the 5 Figure 2 claims, or more than 4 of the 7 Figure 5 claims. Under the claims file's "under one reading" rule these outcomes are valid, but they are weak.
2. **The channel set decides 3 outcomes.** These are fig4-missing-rois, fig5-parietal-temporal-no-gamma and all-rois-but-inferior-parietal. Neither channel set matches Table 1 for participant 05 (100 or 99 against 104), so these outcomes rest on an assumption that is better supported than before but still not confirmed.
3. **Participant 04, day 3.** Its clock is still not established: it decodes at 0.478 against a chance level of 0.551. Leaving the day out was tested only for the 12 Figure 2/5 claims under the main reading. The fragile outcomes in point 1 hold only under other readings, so whether they survive without that day is not shown. No shifted offset was tried; the reason the record gives for this is acceptable.
4. **Signal-level features.** These still cannot be checked without the data. The envelope check covers one block and one channel.
