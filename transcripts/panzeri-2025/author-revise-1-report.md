I've revised the attempt for every point in the round-1 report and re-run the entry. `python tools/entry.py all entries/panzeri-2025` passed in 1802 s, and `check` reports 0 errors. Nothing is committed.

**Outcome changes**
- **fig3d-unique-variance-localized: blocked → not_reproduced.** I followed the verifier's problem 3 and computed unique explained variance on the ROI traces over the 61 pre-stroke sessions, with the claim's seed and four more.
  - The task-limb part fails: the largest value is in ipsilesional SSp-ll (0.185), not in an ipsilesional MOp, MOs or SSp-ul ROI.
  - The support-limb part fails narrowly: contralesional SSp-ll (0.139) is just above SSp-ul (0.132).
  - Both fail under all five seeds. The cue part cannot be tested because the dataset has no auditory ROI, so at most one of three parts could hold, and partial needs two.
  - The notes say the test uses ROI traces in place of pixel maps averaged within ROIs, and the failure may come from that.
- **fig4c** stays not_reproduced but is now marked `assumed: true`. With one ridge penalty per session (the code's structure), the contrast is significant (BH p 0.032). With a penalty per ROI it is not (BH p 0.0595), which would reproduce the claim. I added a finding asking the authors about this.

**Added**
- **Three Figure 4 variants:** a penalty per ROI, all grasps, and task-limb onsets without the "excluded" epochs. All grasps with a 1-s response number exactly 8247, the Figure 4A legend's count, against 8111 with the edge rule. Apart from fig4c, the only effect is on fig4f, which would become partial without the excluded epochs. That variant departs from the claims file's method, which uses all task-limb movements, so the outcome is kept and the notes say so.
- **fig1i:** relative reward rate on sessions above 5% performance, which gives the legend's n of 99. Here r = 0.476, -0.466 and 0.500, all within tolerance. The outcome stays partially_reproduced as the claims file decides it. I added the verifier's misreading as a question in `questions/panzeri-2025.yaml` (new file).
- **Requested outputs:**
  - The inventory now covers every dataset under `/general` for one file per group. None holds a lesion measure.
  - The trial and epoch column descriptions, including `t_servo_out`.
  - Epoch counts per class: excluded epochs are 16 to 194 a session.
  - Figure 2E counts per group: 2417, 2893, 2801, against the paper's 2417, 2893, 2802.
  - Bonferroni-adjusted intervals, which match the paper's printed ones.
- **Three new findings at the end of the record** (existing order kept):
  - Selections that appear only in the legend counts.
  - The undefined "excluded" class (minor).
  - The penalty question for the authors.
- **Verification round 1** is recorded for all 45 claims. There are no critical findings to review.

**Corrected**
- **fig2e:** the earlier text and record said 8 of 8 ROIs, and 3 of 8 against Sham. The outputs show 7 of 8 (MOs-medial fails at BH p 0.052) and 1 of 8. The outcome stays reproduced, since the criterion needs six.
- **Finger bend** in the correlation table is now averaged over the full-window grasps and labelled as relative to pre-stroke. fig2f is now -0.423, still within tolerance.
- **Ridge fit:** it now uses an equivalent eigendecomposition, about 4x faster, with the same numbers to 4 decimals.
- **The ridge text** now states where the linearity argument stops holding.
- **The finding about missing data** now says 18 claims are blocked, not 19.

**Not done**
- **The keypoint variant of figs3.** Loading the DeepLabCut keypoints of both limbs is about 50 MB a session, and a load of all sessions did not finish in 40 minutes. The notebook and the record say so.
- **Kenward–Roger degrees of freedom.** The tests stay z tests because no Python package gives them for these models. No deciding contrast is near the threshold.

**For the registry:** the run now takes about 30 minutes, and `runtime_minutes` is set to 35.
