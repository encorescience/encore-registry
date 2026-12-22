I've worked through the verifier's round-1 report and re-run the entry with `python tools/entry.py all entries/johnson-2017`. It passed with 0 errors in 36.5 minutes, and `entry.py check` and the attempt schema also pass. Every conclusion now matches the executed numbers. Nothing is committed.

## Outcome changes (4)
Totals are now 10 reproduced, 3 partially reproduced, 8 not reproduced and 1 blocked.

| claim | was | now | why |
|---|---|---|---|
| accuracy-patients-impaired | partial | **reproduced** | The criterion accepts one reading, and the binomial logit model gives p = 8.5e-7. Its fit had reported "not converged"; after polishing, the estimates are the same and the largest gradient is 6.8e-6. |
| accuracy-no-hemifield-condition-effect | reproduced | **not reproduced** (assumed) | The model was fitted on raw codes, so "condition" was only the effect at hemifield = 0 (problem 7). With centred predictors, condition differs: p = 0.007 (linear) and p < 0.001 (binomial). The verifier said partial, but this criterion has no partial level, so that disagreement is recorded. |
| power-anterior-theta-controls | reproduced | **blocked (other)** | The padded-window bias is now measured: about +2.55 Z in the middle of a segment on noise, and +1.75 on the recordings. A bias-free reading I built myself gives a pooled maximum of 3.14, just under the 3.29 threshold. No valid test is possible without the epoch buffers the Methods mention, which the deposited segments lack. |
| psi-alphabeta-no-group-effect | not reproduced | **reproduced** (assumed) | The claims file's readings a and b find nothing in 32 tests. The code's per-seed test also finds clusters when the group labels are shuffled (20 of 20 tests), so its clusters show nothing. |

## What I added or corrected
- **Segment clock (problem 1):** I added the outputs the verifier asked for. The trial-table epoch columns are fixed offsets of each other (1900 ms, and 1400 ms plus the jitter). The patients' left-minus-right posterior ERP never crosses threshold, and the stimulus hemifield can't be decoded from single trials in either task segment. The clock therefore can't be confirmed from the data. This is now a finding, a stated assumption on the EEG claims, and a caveat on the ERP result.
- **PSI calibration (problem 2):** only Nolte's PSI behaves like a Z under white noise and a trial-shuffled surrogate of the real data (sd 1.2 to 1.5). The two readings that follow the paper's code have sd 33 to 104. Nolte's PSI is now the adopted reading for every Z threshold.
- **PSI code version 0.60 (problem 8):** I read it. It computes only the first time point, and its caller passes an extra argument the function doesn't take. Both are shown in the notebook and recorded as a finding.
- **Per-seed test (problem 4):** its false-positive rate is measured with shuffled labels and stated.
- **Missing variants (problems 5, 6, 9, 10):** hemifield codings B and S1, the paper code's processing-trial selection, a 2 to 40 Hz version and the bias-free window version are now run for the power claims. PSI and degree are run under coding B, and the "most subjects" reading for posterior alpha-beta. None of these changes an outcome. PSI needs no code-selection variant, because `psi_compute.m` selects processing trials with their own trial info.
- **Full script texts:** `psianalysis.m`, `psi_compute.m` and `tfr_compute.m` are printed in full, with the diffs against the 0.60 versions. The notebook also prints FieldTrip's edge rule from the pinned commit, the neighbours per channel, and the trial-table rows per block for the two-block patients.
- **Record:** the attempt record has the round-1 `verifications` block for all 22 claims, plus updated notes, deviations and findings.

## Not done
- **Raw recordings:** I tried to locate the derived trials in the raw `.bdf` recordings, to settle the clock directly. My rough approximation of their preprocessing didn't produce a reliable match, so I stopped. No number from that attempt is in the record.
- **Questions file:** the verifier didn't report any place where the claims file misreads the paper, so I added nothing to `questions/johnson-2017.yaml`.
