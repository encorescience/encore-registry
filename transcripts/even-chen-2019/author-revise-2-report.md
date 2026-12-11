The verifier agreed with all 24 outcomes in round 2, so no outcome changed and nothing is under `proposed`. The entry has been re-run with `python tools/entry.py all entries/even-chen-2019`: 0 errors, the notebook passes in about 12 minutes, and every claim's numbers are identical to the previous run. The attempt record also validates against the schema.

**Outputs added**
- **Electrode groups:** the sanity cell now prints the electrode groups of all 15 files, not 2. Units 96 to 191 are the PMd group in every file.
- **Hand series:** the same cell prints each file's hand series: 1000 Hz, unit meters with conversion 0.001 (so the values are mm), and a median frame interval of 16 to 17 ms. This backs the README sentence the verifier flagged. These checks are in `describe_file` in `evenchen.py`.
- **Synthetic speed check:** a new sanity cell runs the speed calculation on a synthetic 10 cm minimum-jerk reach at every frame phase. Reading (a) gives 470.8 to 472.2 mm/s against a true 468.8 (0.45% to 0.73% too high), and reading (b) gives 458.6 to 460.0. This backs the "within 1%" deviation.
- **Distance-error cell:** it now prints the gap between arc error and distance error over every reading and seed. For J it is 0.48 to 1.11 cm per ring and 0.56 to 0.89 cm pooled.

**Text corrected** (notebook conclusions, notes, README)
- **on-greater-than-off:** the outcome rests on reading b. It holds under O1 b with either axis, and under O1 a only with Reggie's blocks and the mean-state axis. The ring targets are now given per monkey (15 to 19 of J's 24, 24 to 31 of R's 36), and Reggie's 3-rings p range is now 0.11 to 0.14.
- **Other numbers:**
  - R's tuned ring accuracy is now 13.6 to 15.2%.
  - J needs 7 or 8 PCs for 95% of variance, not 7.
  - The distance-error gap in the conclusion and notes now matches the printed range.
  - My round-1 speed range is now 470.8 to 472.2 mm/s.
- **arc-error-distance-independent:** added the caveat the verifier asked for. The tuned reading tests about half the trials, and J's arc errors spread more across rings when tuned, so its higher p comes from the smaller sample.
- **Round-1 reason for delays-and-times:** restored the verifier's reaction-time numbers and threshold-onset failures, which my earlier summary had left out.

**Findings:** finding 3 (Reggie has no trials without a delay) is now `minor` instead of `major`, as the verifier suggested. It shows in the values, and the paper discards those trials anyway. No finding is rated `critical`, so the round's `findings` list is empty. I recorded the rating change in the round's `reviewed` text, because the schema's per-finding entries are meant for critical findings.

**Recorded:** round 2 is under `verifications`, with 24 results, the verifier's reasons in its own words, and my response to each.

**Not done:** the verifier reported no place where the claims file misreads the paper, so I added nothing to `questions/even-chen-2019.yaml`. Nothing is committed.
