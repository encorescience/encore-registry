I've revised attempt `lohani-2022-02` after verification round 1, and two outcomes changed. The full run passes with 0 errors (1,147 s), and the attempt record is valid against the schema. Nothing is committed.

**Outcomes that changed**
- **`fig3c-ach-sustained-face`: reproduced → partially reproduced.** The verifier was right that the epochs match the paper's Supplemental Table 1 only when the quiet period after the last run is left out. That is now the main analysis for every sustained-state claim. High against low face has p = 0.065 with the criterion's test and 0.076 with the paired t-test the paper's code runs.
- **`s3-hemodynamic-correction`: blocked → partially reproduced.** I rebuilt the uncorrected signals from the raw movies.
  - The spatial correction leaves a smaller dip after gratings than the pixel-wise one, for ACh (p = 0.005) and calcium (p = 0.037), as in the paper.
  - The calcium result depends on the measure: it holds with the one in the Methods, but not with the one in the code (p = 0.193).
  - The GFP and mCherry control mice are not in the files, so the claim can hold only in part.

The tally is now 10 reproduced, 9 partially reproduced, 3 not reproduced and 4 blocked. The verifier agreed with the other 24 outcomes, and there is no remaining disagreement on the 21 it judged.

**Added or corrected**
- **Checks it asked for:**
  - comparison with the published Figure 2 values
  - results leaving out each mouse in turn
  - maps of the significant pairs
  - the affected wheel epochs, which touch no result
  - the raw-to-ΔF/F frame offset, now confirmed to the frame
- **Conclusions reworded:**
  - ACh correlations rising with face movement are "undecided by these data", though the outcome stays not reproduced.
  - The parcel-link claim says its mask rule was relaxed after the failure was seen, and that a strict reading is not reproduced.
  - The large calcium p-value is no longer read as "no effect of face movement".
- **Findings:** I updated five and added two at the end. One is that the stored control signal is smoothed over 5 frames, which is not documented. The other is a set of questions for the authors about Figure S3.
- **Questions for a reader:** `questions/lohani-2022.yaml` is new and has three: the post hoc test, the onsets behind the transient gradient, and the missing criterion for the hemodynamic claim.

**Not done**
- The significant pairs are not compared with Supplemental Table 3. Its download sits behind a bot-check page, which I did not work around.
- The hemodynamic test does not cover behaviour-related signals, because the paper shows those only as example traces for ACh3.0 mice.
