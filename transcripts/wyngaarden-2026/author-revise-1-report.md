The round 1 revision is done: no outcome changed, and the verifier agreed with all 26 (14 reproduced, 2 partially reproduced, 10 not reproduced). `entry.py all` passed on all three notebooks (23, 31 and 31 minutes), and the record passes its check with 0 errors. Nothing is committed.

## An error the verifier's point led to
The verifier noted that registration did not repeat under a fixed seed. The seed had never taken effect, because `ants.registration` silently ignores the argument I used. The "five seeds" in the first version were therefore five unseeded runs.

The seed is now set properly and runs repeat exactly. The imaging numbers moved slightly; for example, F for the condition effect is now 24.54. The reaction-time and questionnaire results are identical.

## Added
- **Five seeds on the full sample:** two new notebooks, `registration_seeds_1.ipynb` and `registration_seeds_2.ipynb`, run four more seeds. All 14 imaging claims keep their outcome. Large Gain against Small Loss, the result closest to its threshold, stays between p = 0.043 and 0.047.
- **Sensitivity of the connectivity nulls:** they are weaker evidence than the first version implied. If the paper's coefficients were true, these tests would detect them in about 45% (HS>LS), 31% (LG>N) and 9% (LL>N) of samples. For LL>N, my confidence interval includes the paper's value. The conclusions and notes now say so.
- **Squared reward sensitivity (`vs-activation-aberrant-rs`):** the main result now uses the MRIQC values, as the criterion asks, with the nine-item score as a variant. The published column behind this result matches the participant named in its row, so the row-order problem does not affect it.
- **Other checks the verifier asked for:**
  - Hits and misses equal the events files in all 76 runs.
  - The field map is applied in the right direction in all 26 participants checked.
  - All 46 row-to-participant matches are printed.
  - The 46-person sample is also built from the paper's script, which drops participant 1255.

## Corrected
- Text left over from an earlier run.
- The missing `abs` in the row check, which still gives 46 of 46.
- The overlapping titles in the BIS/BAS figure.

## Not done
- **Preprocessing:** it is still a Python substitute for fMRIPrep and FSL, which cannot be installed from a lock file.
- **Field-map check:** it covers every second participant, to save time.
- **Paper's squared-term model:** rerun on the published table, it gives t = -2.22, where the paper's notebook prints -2.37. I did not find out why.
- **Reader questions:** none were added, as the verifier found no misreading of the paper.
