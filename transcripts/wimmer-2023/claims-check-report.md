The file is ready for an attempt. The checker's result line on the final file is: `claims/wimmer-2023.yaml: 34 claims, 34 quotes, 99 statistical values, 0 problems`. Before my edits it was 33 claims, 91 values, 0 problems.

**Changes, by claim** (each is also logged under `checks`):
- **Header O7 (memory scoring):** the Methods (Structure Learning Session 2) say accuracy used the first transition, so that is no longer open for structure learning. It stays open only for the reward learning probes. `beh-memory-high` and `struct-backward-memory` now follow this.
- **dec-localizer-peak:** the criterion used a t-test against 1/12, which the paper never uses. Fig. S4A judges decoding against a label-shuffle permutation threshold, and the criterion now does too. The paper allows two readings of "140 to 210 ms": the range of participants' peak times (SI) or the peak of the group curve (Fig. 2B). Both are named, and either one is enough. The widened range is now 126 to 231 ms.
- **plan-generalization-controls:** a "within 10% of the largest" margin was made up. The Fig. S5 legend says no other lag beat 70 ms, so 70 ms must be the largest. It is checked over 10 to 130 ms or 10 to 350 ms.
- **double-dissociation:** I named two places where the paper contradicts itself.
  - The same rarity contrast, z = 1.778, is attached to current world replay in the main text (P = 0.815) and to other world replay in the SI (P = 0.988).
  - P = 0.119 is other world replay in the main text and current world replay in Table S3.
  - Both worlds are now run.
- **fb-rarity-specificity:** the statement covers non-sequential reactivation, but the tests did not. I added the SI values (P = 0.305 and 0.850).
- **rl-replay-controls:** the statement covers planning period replay. I added the planning forward 40 ms and 70 ms controls (P = 0.421 and 0.443).
- **beh-option-regression:** added the paper's TOST, P = 0.44, so equivalence is not shown.
- **beh-model-based-stable:** added the paper's TOST, P = 0.021.
- **beh-world-change-cost:** the SI does not say which regression held the world change term, so the stay model and the option model are both named as readings.
- **beh-rl-model-comparison:** labelled the 1% AIC margin as this file's choice, not the paper's.
- **struct-backward-memory:** cited the SI as the source of its t-test. I kept Fig. S6C as the source even though the main text cites Fig. S5, because the S6C legend is the matching panel.
- **plan-not-memory-retrieval (new):** the main text reports that a planning account fit better than a memory retrieval account, and no claim covered that finding.

**What remains open:**
- **O1, direction of the trial-wise models:** the SI's methods support reading (a), with sequenceness as the predictors. The Results wording allows (b), so both readings stay.
- **Details neither the paper nor its example code gives:**
  - the fixation data used to train the classifiers (O3)
  - the optimizer settings for the RL fits (O6)
  - how a coefficient is converted to Cohen's d for TOST (O8)
  - the grid of recency learning rates
  - the wavelet parameters
  - whether 50 ms is the RSA kernel's width or its standard deviation

  Each criterion names its readings or labels its choice.
- **Printing errors in the paper:** it prints t = 3.440 with P = 0.006, and two coefficients whose sign disagrees with their intervals. I could not settle these values; the criteria judge only sign and significance.

Only `claims/wimmer-2023.yaml` was changed; nothing is committed or pushed.
