I've made the round-2 revisions. The entry re-ran cleanly with `python tools/entry.py all entries/aksenov-2026`: all five notebooks passed, with 0 check errors, in 1 h 49 min. Every conclusion in the notebooks, README and record matches the new outputs.

**Outcomes**
- No verified outcome changed.
- **lfp-delta-exceeds-chance** stays not reproduced, but I added a proposal to change it to reproduced for round 3 to review. The verifier's check 3(a) found the cause of finding 6: in every LFP file except experiment 1, the bands sit beside the PO2 of a different recording. When I pair the bands of LFP file k with the PO2 of single-unit file k:
  - recorded counts come close to Table 1 (delta 18 under L-a or 16 under L-b against 16, theta 8 against 8);
  - experiments are correlated in up to 4 bands, against the paper's run with one in 6 and four in 3;
  - the delta surrogate side is unchanged (MAP 0.127);
  - delta is the only band above chance (p 2.0e-6 or 4.1e-5). Under L-b all three values are in tolerance.
  - Under the other four seeds the delta count is 17 to 19, in tolerance under one penalty for each seed.
- **The six absence claims** stay reproduced under the new pairing too (p at least 0.051).
- **su-bonferroni-experiments** is now marked `seed_sensitive: true`, which flags the outcome without changing it.

**Added or corrected**
- **New finding 11 (critical):** the within-file mismatch of bands and PO2 above. It is shown in a new cell in the LFP notebook (`finding-lfp-po2-pairing`). Findings 1 and 6, and question (4) to the authors, now refer to it.
- **Repository CSVs:** a new cell (`repo-su-csvs`) compares the 43 single-unit files with the repository's single-unit CSVs; all 43 are equal. The experiment 16 timestamps are now shown to equal `rs_exp16.csv`. This supports "all 86 files equal the CSVs" and "same numbering" for both halves.
- **Text fixes from section 2:**
  - the two copies of PO2 "match" (r 0.99984 to 1.0), where the text said "equal";
  - finding 10 now says the PO2 differs in 454 of the 499 pairs;
  - finding 5 now cites the LFP notebook's sanity cell;
  - the su-bonferroni notes now say the claim's own seed under L-b also has the count in tolerance;
  - problem 8 is added to the round-1 figs4 reason.
- **Round 2 in `verifications`:** all 19 claims agreed, plus the verifier's review of finding 1, whose `critical` rating is kept.
- **Load cache:** `load_all` in `neurovasc.py` now keeps the loaded files in a pickle in the temp directory, named by dandiset version. I needed this to fit the full run inside the 2-hour limit on a single foreground command. The first notebook still streams from DANDI, and the results are identical.

**Not done**
- **100-iteration run of seed +4000** (about 35 minutes): it would have pushed the seeds notebook past the 60-minute limit per notebook, and the full run past what one foreground command allows. I took the verifier's other option, the `seed_sensitive` flag.
- **Re-paired surrogates for the six non-delta bands:** those bands keep the surrogate experiments from the deposited pairing, also for time. The delta re-run shows the pairing barely moves the surrogate side.
- **No question for a reader:** the verifier reported no place where the claims file misreads the paper.
- **One rounding mismatch:** the LFP notebook says the re-paired delta p under the other seeds is "at most 9.5e-6", while the table prints it rounded as 0.000009. The record says "below 1e-5".

Untracked dotfiles such as `.bashrc`, `.idea` and `scripts/` appeared in the repository root. I didn't create them and left them alone; they shouldn't go into the commit. Nothing was committed or pushed.
