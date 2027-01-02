# Verifier report, round 3: jahfari-2019-01

The attempt record has 35 outcomes for 35 claims, and one carries a `proposed` change. I agree with it. The outcome is reproduced but close to the threshold, and it depends on the voxel-weight assumption.

| Claim id | Proposed outcome | Agree? | Outcome if different | Reason |
|---|---|---|---|---|
| fig4b-visual-ab-value | reproduced (recorded: partially_reproduced) | **Agree**, keeping `assumed: true` | none | The criterion asks for a positive effect with p < 0.0125 at one or more time points in 0 to 8 s, in both regions. Cell 50, main reading, n = 41: FFA t = 3.74, p = 0.0006, 4.7 to 6.3 s. OC t = 2.74, p = 0.0092, 7.3 to 8.0 s. |

## Checks

**The numbers derive from the data.**
- Cell 41 takes the AB chosen-value course minus the unchosen-value course for each participant. It then runs a one-sample test at each time point.
- The inputs are the ROI signals processed in cell 2 and the event files' trial values.
- The printed values match the record's reason and notes, and the figure in cell 42 shows the same significant points.

**The criterion is applied as written.**
- The sign, the alpha of 0.0125, the 0 to 8 s window and the rule that both regions must pass are all correct in cells 41 and 50.
- OC does not depend on including the 8.0 s sample, where p is 0.0107. It also passes at 7.67 s (p = 0.0092), and under the package's own time labels.

**The choices were not made to reach this result.**
- **Voxel weights:** the main reading, localizer t above 2.0 as in the authors' code, was already the main reading in round 1. It gave partial then.
- **Registration of sub-031:**
  - It was changed after outcomes were known, which cell 81 says.
  - The rule is based on image match and applied to everyone. Mutual information went from −0.129 to −0.244, where the other participants are at −0.209 or better (cells 8 and 10).
  - The overlay in cell 8 looks correct.
  - It does not decide this claim. Without sub-031 the outcome is still reproduced (cell 50), and the round 2 run, before the correction, gave OC t = 2.75, p = 0.0089.
- **Fixed linear algebra code:** this is a reproducibility measure that does not refer to any outcome.

**Stability (cells 50 and 80).**

| Check | Result |
|---|---|
| Covariates, both own fits, 4 Hz, package time labels | reproduced |
| Both repeats with shifted registrations | reproduced (OC t = 2.74 and 2.71, threshold 2.62) |
| Cluster test | both regions, p = 0.011 each, found under all five seeds |
| Leave one participant out | reproduced in 37 of 43, partial in 6 |
| All localizer t-values as weights, with or without covariates | partial |
| The same with the sign put back | partial (OC passes, FFA does not) |
| Duration spread forwards | partial (OC p = 0.0155) |

The two repeats test sensitivity to small registration differences. They are not independent evidence for the effect.

## Points to correct or state (none changes my outcome)

1. **The voxel-weight assumption needs a fuller statement.**
   - The Methods say the binary OC and FFA templates were multiplied "with the individual t-stats from the localizer task contrast". They mention no threshold.
   - Read literally, that is reading O3 b, which gives partial. The threshold of 2.0 comes only from the code.
   - The claims file describes the multiplication in M3. However, O3 introduces the choice with two other phrases ("binary masks" and "weighting voxels according to ROI probability masks"), and the record's deviation repeats only those. I report this as an incomplete account of the paper, and have not corrected it.
   - I still accept O3 a. It is the authors' code and was fixed beforehand. Under O3 b the summed OC weights are negative in 37 participants (cell 41), which turns the signal upside down.
   - The conclusion should say that the text's literal wording gives partial.
2. **"Earlier runs gave OC a p of 0.016" (cell 51 and the notes) is incomplete.** The round 2 run gave 0.0089. The `proposed` reason has this right.
3. **The cause given for the earlier p = 0.016, another kernel of the linear algebra library, is not shown in the notebook.** Cell 80 shows that tiny differences change the signals, which makes it plausible. It should be worded as likely.
4. **One repeat loses a participant.** With the +0.01 mm start, the FFA has n = 40, not 41 (cell 50). The text does not mention it.

## If the change is accepted

- The tally becomes 21 reproduced, 5 partially and 9 not. The record now holds 20, 6 and 9.
- These need updating: the outcome, notes and `proposed` block in the record, cell 51, the count, text and table in cell 133, and the README row with its "change to reproduced proposed" note.
- Keep the statements that OC is near the threshold and that its outcome changed between runs.
