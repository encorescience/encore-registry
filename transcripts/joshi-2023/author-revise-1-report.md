No outcome changed. The verifier agreed with all 25 outcomes: methods-epochs is not reproduced, ed1-plant-validation is reproduced, and the other 23 claims are blocked because the data are missing. The final run of `python tools/entry.py all entries/joshi-2023` passed with 0 errors, and its numbers match the conclusions.

**Added or corrected, by verifier point**
- **Point 1, the unopened modules:** `survey_file` now lists every group and dataset in `analog`, `associated_files` and `sample_count`, and a new notebook cell prints them for all 22 files. They hold headstage accelerometer, gyroscope and magnetometer channels (in 20 of the 22 files), state script logs (one is shown) and the acquisition sample count. None of them holds tracking.
- **Point 3, the matching script:** the ED1 cell now prints the matching loop and the `results` lines of `validate_plant_times.m` from the Zenodo deposit. The loop uses `min(abs(...))`, so the 50-frame limit is on the absolute distance and a tie goes to the earlier plant. That is what `plant_offsets` does.
- **Point 4, the 15-minute variant:** the notebook and the record now say this variant is the attempt's own and not part of the criterion.
- **Point 5, Lotus's `linear` epochs:** the count with them included is now printed. It is 19, still outside tolerance. Their poke rate is 0 to 0.07 per min, against 73.6 to 129.0 on Lotus's W-track epochs. The report had said "at least 3.5" on the W-track; the conclusion now uses the measured range.
- **Point 6, the task tables:** `survey_file` now reads every row of each task table. The counts did not change.
- **What the verifier could not check:** a new cell lists every W-track and `linear` epoch with its session date, duration and poke rate. The paper's code leaves its per-rat epoch lists blank, so these epochs still cannot be matched to the 61 the paper used. I added that to the record's notes.
- **Record and README:** the notes and deviations for both tested claims are updated. Round 1 is recorded under `verifications`, with all 25 claims, the verifier's reasons and my responses. The README lists the new checks.

**Not done**
- **Point 2:** ED1 still uses the deposit's plant frames, not plants re-detected with method P. The tracking of that video is not public, the verifier called this unavoidable, and the deviation already says so.
- **Questions file and findings:** the verifier reported no place where the claims file misreads the paper, so nothing went into `questions/joshi-2023.yaml`. No finding is rated critical, so this round has no finding reviews.
- **Commit:** I did not commit or push, as instructed.
