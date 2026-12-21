# Round 2 verifier report: Kim, Daie & Li (2024), DANDI:001188 version 0.240912.1925

## 1. Outcomes

The claims file has 37 claims and the attempt record has 37 outcomes. One is partially_reproduced, 34 are blocked as data_missing and 2 are blocked as methods_underspecified.

- **methods-imaging-cohort, partially_reproduced: I agree.** Cell 28 prints 14 mice (expected 14) and 76 FOVs (expected 78). Both counts are exact and the criterion has no rule for a partial match, so read strictly the outcome is not_reproduced. The record's notes say so.
  - The outcome rests on counting a FOV as a (subject, FOV label) pair. This is stated as a deviation, not flagged `assumed`, and is now backed by the mean-image check in cell 30. It is reasonable.
- **fig6-rnn-reuses-cd, blocked (methods_underspecified): I agree.** The readout sweep in cell 35 shows the result depends on a scale the Methods do not give. The paper says only "Gaussian random readout vectors" (paper line 363). The other modelling choices are listed in the deviations, but the outcome is blocked, so it does not rest on them.
- **fig6-aff-new-and-reactivated-cd, blocked (methods_underspecified): I agree.**
- **The 34 data_missing claims: I agree with all of them.**
  - Cell 13: every outcome flag is 0 across all 71,870 trials.
  - Cells 7 and 15: every session's stimulus field is `tactile`, and no field records the task context.
  - Cell 4: the file tree has no behaviour, lick or video group.
  - Cell 7: there is one photostimulation type, and StimTrials is true on every trial.
  - The home-cage logs, GAD2 mice and videos are not in the dandiset.
- **No outcome is marked `assumed: true`.**
- **No misreading of the paper in the claims file for the tested claims.** I checked the RNN criterion's "Gaussian random readout vectors" (line 363) and "mostly followed the network output" (line 213) against the paper text.

## 2. Sentences against the printed outputs

Nearly every number in the conclusions (cells 31 and 36), the Summary (cell 38), the README and the record's notes matches the printed outputs:
- Cohort figures (cells 5, 28 and 30): 2 to 7 sessions per FOV; medians 0.750 and 0.088; 233 of 233 sessions whose closest match has their own label; 76 of 76 labels above 0.237; 8 overlapping label pairs at 0.322 to 0.532.
- RNN figures (cells 33 to 35): -0.112; |mean| 0.329; losses at most 0.008; 50 of 50 right signs; seed means -0.137 to -0.201; readings -0.267 to 0.307; cosine 0.245; sweep 0.805, 34 of 50, cosine 0.787, loss 0.190, 49 of 50, then 0.454, -0.186 and 0.145; Summary range -0.19 to 0.45.
- Claim group counts: 4 + 29 + 1 claims in the README.

These sentences are not supported, or only in part:

- **README:** "It takes about 55 minutes". Cell 39 prints "notebook ran in 44.3 min".
- **Cell 15 comment ("in every version read"), and finding 2's `versions` including 0.260213.1642.**
  - For the newest version, cell 15 prints the stimulus field and experiment description of one file only.
  - The two intermediate versions are not printed.
  - Only the cited version is shown for all 233 files.
- **Cell 31, and the record's cohort notes:** "which fits the 14 mice being those of the paper's neuronal analyses". The ranges match (26 to 233), but the means differ by exactly 1.00 day (96.86 against 95.86) and the s.d. by 0.8 (71.14 against 71.95).
  - From the per-mouse dates in cell 5, I can reproduce the paper's 95.86 ± 71.93 by shortening one mouse's span by 14 days, BAYLORJH160 in my check.
  - So the files' sessions differ from the paper's for at least one mouse. This is consistent with the conclusion but weaker than "fits".
- **Finding 3:** "ROI footprints read through it, as pynwb does, are wrong". Cell 18 shows the wrapped index but never reads footprints through pynwb. The statement is inferred, not shown.
- **Cell 31:** "no label covers two fields of view" is supported. However, cell 30 also shows that BAYLORJH035 FOV6's least similar within-label pair (0.434) is below its peak similarity to FOV4 (0.499). That fits the record's "overlap in part" and does not change the count.

The attempt record states my round-1 reasons faithfully, mostly in my own wording. My problems 6 and 7 are not recorded; neither bears on a conclusion.

## 3. Round-1 points

Resolved:
- **B1 (readout scale):** a sweep on 50 networks per reading was added (cell 35), and the outcome was changed to blocked.
- **B2 (CD direction against the readout):** the cosine is now reported for each reading and discussed in cell 36.
- **B4 (what a FOV is):** the mean-image comparison was added (cell 30). The file listing in cell 4 shows the files hold no imaging depth or position.
- **B5 (overstated footprint problem):** the wording in cell 37 is corrected.
- **C, `h5py` tree:** added in cell 4.
- **C, RNN robustness:** the readout scale was swept. The input s.d. was not varied, on the grounds that the Methods give it (0.3). That is reasonable.

Did not need resolving:
- **B3:** the BPTT gradients were already correct.
- **B6:** cell 9 still uses a later version and an ad hoc dF/F. It is disclosed as a timing check that feeds no claim.

Remaining points that bear on a conclusion:
- **Cohort outcome rule.** Partially_reproduced is a judgement, because the criterion has no rule for a partial match. The record states this.
- **The cohort's "fits" wording.** It should note that the mean span differs by exactly one day, which means at least one mouse's span differs between the files and the paper.
- **The 15th, removed mouse.** Its identity and which 2 FOVs are missing remain unknown, and the files cannot settle either. Neither point changes an outcome.

## 4. Critical findings

No finding in the attempt record is rated `critical`.

I checked the two that come closest to the definition of critical:
- **Finding 5, fluorescence time base ("signals on different clocks").** Cell 22 shows it in all 233 files: the last trial ends after the series ends on its own time base, for example 3,669 s against 1,951 s. Because the files show it, `major` is right.
- **Finding 6, location V1 and excitation 600 nm.** Cell 17 shows it, including the fix in 0.260213.1642. It is not critical: every file carries the same value, and the dandiset description in cell 1 says ALM. I would rate it `minor` instead of `major`, because the problem is evident from the values and blocks no analysis.
