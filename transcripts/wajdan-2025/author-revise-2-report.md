Round 2 is addressed. No recorded outcome changed; one change is proposed for a third round. The entry was re-run with `python tools/entry.py all entries/wajdan-2025` (0 errors, all three notebooks pass), and `entry.py check` passes on the final record.

**Why the numbers didn't match.** The training gives different results on different processors, because PyTorch and MKL pick their low-level arithmetic code to suit the chip. On a single machine it repeats exactly; I checked this twice on a short run. `valves.py` now fixes that code to one setting (AVX2) for every training process, and the notebook prints the setting. I ran the main notebook once as a test and then once for the record, and the two gave identical printed values. That a different processor now gives the same values is expected but not tested; the README and the summary say so.

**Outcomes**
- **All 14 recorded outcomes are unchanged.** On the new run every criterion gives the recorded outcome, except table2.
- **table2-pig-detection:** kept as partially reproduced, with reproduced written under `proposed`. In this run, under readings (1b, 2b), every value is within tolerance; MVC false detections are 15.89% against a lower bound of 15.75%. The four other seeds give partial, so the claim is flagged `seed_sensitive`. The notebook now prints each reading of the criterion and the outcome it gives, for canines and pigs.
- **poor-detection-few-cases:** kept as not reproduced, and the verifier's disagreement is recorded. Its reading of the criterion is right, but in this run pig dobutamine MVO is 82.7%, above the pig All row (79.7%), so neither condition holds. All four other seeds also give not reproduced. The notebook now prints the criterion's outcome.
- **Seed flags:**
  - fig8 does not get `seed_sensitive`: no seed reproduces it now.
  - detection-pooled loses its flag: all five seeds reproduce it.
  - esmolol keeps its flag: seed +1000 reproduces, the others are partial.

**Added or corrected**
- **Prose rewritten from the new run:** every Result cell, the convergence text, the summary, the README and each outcome's notes and measured values.
- **Longer-training check:** it lowers the validation loss by 2.0 to 4.1% but moves the detection rates by -1.31 to +0.21 points, with no consistent gain. The deviation, summary and notes now say this in place of the earlier "raises the rates by 1.4 to 3.3 points".
- **Margins:** the 0.18 ms margin of the pooled MVO error is now stated.
- **Corrected wording:** the column-swap count, the loading and unloading reasons, and the MK lag (10 and 20 ms).
- **Finding 1:** cell 5 now compares acc_x, acc_y and acc_z (all identical). The statement names the three axes, and `versions: [1.0.0]` is added. It stays critical, as the verifier agreed. Finding 4's numbers are updated.
- **`verifications`, round 2:**
  - One result per claim, with the verifier's reasons in its own words and my responses.
  - The verifier's review of finding 1.
  - Round 1's `reviewed` note now says its responses quote the run recorded at round 1, which has since been replaced.

**Not done**
- **No questions added to `questions/wajdan-2025.yaml`.** The report names no place where the claims file misreads the paper.
- **README run times are slightly off.** The README says about 47 and 45 minutes (main and each seed notebook); the recorded run took 43 and 36. I set these before the run, and changing them now would invalidate the saved run.
- **The YAML layout of the record changed.** I rewrote it through a YAML library, so lists and line wrapping look different, but the content is valid.
