The round 2 revision of `hjortkjr-2018-01` is finished, and no outcome changed. There are still 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked, and nothing is under `proposed`. The final clean run passed in about 18 minutes with 0 check errors, and the conclusions match its numbers. Nothing is committed.

## Corrected
- **Text that quoted a different run:** the independent component analysis (ICA) stops at a slightly different solution depending on which processor code the maths library picks.
  - `nback.py` now fixes that code path, and all text was rewritten from the new run.
  - F values of the significant effects moved by less than 1% from those the verifier read. Two full runs printed identical results.
- **Theta n-back effect:** the statement that it depends on excluding subject 6 is withdrawn.
  - It holds with any one of the three excluded subjects put back (p = 0.046, 0.022 and 0.033).
  - It is lost when subject 6 returns with subject 10 or 13, or when all three return (p = 0.094).
- **Penalty choice:** the derivative penalty is not the toolbox's default, and every place that said so is fixed. It stays as an assumption, on two grounds:
  - The paper gives a single number for lambda and cites Lalor & Foxe (2010).
  - The toolbox applies this penalty when given one number, and refers it to Lalor et al. (2006).
- **Joining trials:** the notebook and record now say that the toolbox's demonstration goes against this choice. Averaging single-trial fits instead gives p = 0.054 for the theta noise effect.
- **Smaller points:**
  - The README's meaning of "on an assumption" now covers the claim for which the paper names no test.
  - Four findings now say which cell shows each part.
  - Two loose round 1 points are attached to claims.

## Added
- The notebook now prints the processor code in use, the ICA iterations per subject, the count of subjects with P2 marked bad, and the evoked response at time 0.
- Round 2 is recorded for all 28 claims.

## Not done
- **Machine independence is only partly tested:** one subject gave identical digits with the newer processor features turned off, but I had no second machine to try.
- **Lalor & Foxe (2010) was not read**, and the notebook says so.
- **Some points cannot be settled from the deposit:** the excluded subjects, the cleaning choices, the noise-floor level, the penalty, the joining of trials and the n-back codes. All but the n-back codes are recorded as questions for the paper's authors; the notebook says those codes are taken as given.
- **No reader question or critical-finding review was needed:** the verifier found no misreading of the paper, and no finding is rated `critical`.
