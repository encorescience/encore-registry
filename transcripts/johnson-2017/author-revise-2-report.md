I've answered every point in the round-2 report. The entry re-ran cleanly with `python tools/entry.py all entries/johnson-2017` (0 errors; the notebook passes in 29 min with 5.5 GB peak memory). Every number the new text cites matches the final executed copy. Nothing is committed.

**Outcomes**
- No recorded outcome changed, since round 2 does not allow it.
- **accuracy-no-hemifield-condition-effect:** I agree with the verifier. The criterion names the paper's test, which uses the data's own numeric codes (hemifield 1/2, condition 1 to 3). On that test every p is above 0.05 in both model readings: linear condition p = 0.602; binomial condition F = 2.32, p = 0.129, the closest to Table S3. The outcome stays `not_reproduced`, with a change to `reproduced` written under `proposed` for a third round to review. The notebook's conclusion now gives this analysis. The centred-model result (condition p = 0.007 linear, p < 0.001 binomial) is now a finding.

**Added or corrected**
- **New check on the trial labels:** the previous and next trial's hemifield cannot be decoded from any segment either (mean AUC 0.485 to 0.520, no window passes). So the labels are not shifted by one trial. Whether the time axis or the labels line up with the stimuli is still open, and the finding now says so.
- **erp-lesioned-maintenance:** the segment clock is now marked as an assumption, in the deviation, the conclusion and the Summary table. The text now says that if the segment started about 550 ms before the stimulus, both clusters would fall in encoding, not maintenance.
- **erp-intact-none and power-lowtheta-interaction:** the notes now say their hemifield split rests on the labels and the clock. power-lowtheta-interaction also gets a clock deviation.
- **Text corrections:**
  - The 9 matching patients are pfc01 to pfc09, which includes pfc03 (two blocks). pfc14 does not match.
  - The misses are four of the five patients recorded in two blocks.
  - ctrl08's first table has 123 rows numbered 1 to 240.
  - The PSI Z spread is now 33 to 104 under the nulls and 36 to 106 on the data. Nolte's Z is described as "close to calibrated, threshold liberal (9 to 19% beyond 1.96)", not "sd near 1".
  - The lateralised-ERP sentence now says it was tested in the 14 patients only.

  These are fixed in the notebook, the helper's docstring, the Summary, the notes and the findings.
- **Round-1 reasons:** problem 12 is restated as the verifier gave it. Problem 8 is added to the PSI claims, the N1 evidence (problem 6) to power-lowtheta-interaction, and problem 1 to the anterior-theta power and PSI encoding claims.
- **Round-2 record:** added under `verifications` for all 22 claims: 21 agree, and accuracy-no-hemifield-condition-effect does not, with the verifier giving `reproduced`.

**Not done**
- **Problem 11 (ERP baseline pooled across hemifields):** left as it is. The pooled baseline is what the paper's `erp_compute.m` computes, and the verifier says it affects no conclusion.
- **Lateralised ERP in controls:** not run, because which controls were swapped is not recorded.
- **Questions file:** no question was added, since the report found no place where the claims file misreads the paper.
