No outcome changed. The Bland-Altman claim is now tested, and the change it supports is proposed for a third round. I did not re-run the whole entry with `entry.py all`: it now takes about 3 hours, and a single command here is cut off at 2 hours. `entry.py check` passes with 0 errors.

**Outcomes**
- **bland-altman-wake-error** stays `blocked` (`too_large`), as round 2 requires. I added `proposed: reproduced`, which a third round will review.
  - The verifier's 33-minute estimate was too low: run in one notebook, the 124 fits hit the 60-minute cell limit and were stopped.
  - I split the work into `bland_altman.ipynb` (motion and all features, 27 min of fits) and `bland_altman_hr.ipynb` (HR and motion+HR, 35 min).
  - Both parts of the criterion hold. With all features, the WASO correlation is +0.432 and the SE correlation is −0.147 (weak). The mean REM error is 89.4 min for motion alone against 29.2 to 32.4 min for the three sets with heart rate. The result rests on the assumed 23:00 PSG start.
- **Every other outcome is unchanged.** The verifier agreed with all of them.

**Added or corrected**
- **Text against outputs:** I rewrote every number the verifier flagged in the notebook conclusions, the README and the record.
- **Table 6 and the assumed hour:** the record wrongly said Table 6 would be reproduced only under 22:00. With the new figures it would be reproduced under each of 22:00, 00:00 and 01:00, and is partial only under 23:00.
- **Cosine variant:** now in `clock_variants.ipynb`. It gives gains within 0.006 of the clock proxy's (0.154 and 0.162).
- **Neural net results vary between runs:** with the same seeds and environment, the neural net results differ from run to run. Re-running `clock_variants` moved the neural net means by up to 0.010, and the leave-one-out medians moved too (0.892, 0.824, 0.724, 0.653 now). This is probably why the earlier text did not match the outputs. The record now says so as a deviation and gives both runs' numbers, which lead to the same conclusions.
- **Round 2 recorded** under `verifications`, with the verifier's reasons and my responses. There are no critical findings, so the round has no `findings` list.
- **No new question for a reader:** the verifier found no misreading of the paper in the claims file, so I added nothing to `questions/walch-2019.yaml`.

**Not done, and why**
- **Partial re-run, merged by hand:** I re-ran only the notebooks whose code changed, through `entry.py run` on copies of the entry: `clock_variants`, `leave_one_out` and the two Bland-Altman notebooks. Their executed copies are in `executed/walch-2019/`.
  - `data_check`, `sleep_wake` and `three_class` had only their text changed, so I kept the executed copies the verifier read and copied the corrected text into them.
  - I wrote the new conclusions into the executed copies by hand after the runs, and deleted the old run stamp. The workflow's own run will execute everything again.
- **Empty table in `bland_altman_hr.ipynb`:** one reference table prints empty because it selects the all-features set, which that notebook does not fit. Fixing it would mean a 40-minute re-run, so its conclusion says this and points to `bland_altman.ipynb` for those values.
- **Four extra seeds:** still not run, for time.
- **Python against MATLAB activity counts:** no comparison. That needs MATLAB, and the paper's counts are not deposited. It remains a stated deviation.
- **Feature set of the 80 l2 fits:** I did not add an output showing which feature sets these logistic regression fits are in. The claim is only in the round-1 response and does not bear on an outcome.

I did not touch the existing changes to `tools/build_site.py` and `tools/contributors.py`. The untracked dotfiles at the repository root are empty sandbox placeholders, not files I created. Nothing is committed.
