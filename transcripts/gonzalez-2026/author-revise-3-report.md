The verifier agreed with both proposed changes in round 3, so both outcomes changed and no proposals remain.

- **fig5b-pre-sleep-near-zero** went from partially_reproduced to not_reproduced. Under the claims file's readings, CA1-RSC ripples give t = 2.09, p = 0.061, and only one t value of four is within tolerance.
- **ed17d-ca1-ca3-aligns-after-maze** went from reproduced to partially_reproduced, with `assumed: true` kept. With sub-M05 20240731 corrected for its 6 s clock offset, the main test gives p = 0.052. Only the partner-weight variant holds (p = 0.034).

What I changed:
- **Attempt record:** both outcomes are set, both `proposed` blocks are removed, and the ed17d notes now say the outcome is judged on the corrected fit. Round 3 is recorded under `verifications` with the verifier's reasons in its own words and my responses.
- **Notebook:** `sleep_membership.ipynb` has new result cells for both claims, an updated clock-offset cell and an updated summary table.
- **README:** the two outcome rows are updated.

`python tools/entry.py all entries/gonzalez-2026` reported 0 errors and all three notebooks passed. I checked the re-run outputs against the numbers quoted in the conclusions and they match.

Outside the outcomes, I updated the run times in the README and in `entry.yaml`. This run took about 36, 21 and 40 minutes, against the 26, 12 and 22 they gave before, so the old times no longer matched what the notebooks print. Nothing is committed, as instructed.
