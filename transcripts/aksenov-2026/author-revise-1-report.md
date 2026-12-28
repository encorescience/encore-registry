No outcome changed in this round: the verifier agreed with all 19 outcomes, and nothing I found argues for changing one. The entry was re-run with `python tools/entry.py all entries/aksenov-2026`; all five notebooks passed (reproduce 26 min, lfp 17, wb 15, mua 7, the new seeds notebook 29). Every conclusion was checked against the new outputs, and `entry.py check` reports 0 errors.

**Point 1, the only one affecting a conclusion (low recorded LFP counts)**
- **Paper's own run:** the code notebook (`Bootstrap Testing Final.ipynb`) kept the printed log of the paper's recorded LFP run. Its counts per band are exactly Table 1's.
- **Mismatch in the data:** in that run one experiment is Bonferroni-correlated in 6 of the 7 bands and four are in 3. In the deposited series no experiment is correlated in more than 2 bands. This comparison does not depend on how files are matched to experiments, so the experiment numbering is not the cause. The new cell `finding-lfp-recorded-pattern` shows it, and finding 6 now says it.
- **Where the gap is:** using the paper's recorded counts with this attempt's surrogate chance levels gives Table 1's conclusions (delta p = 4.4e-5; no other band below 0.05/7). So the surrogate side reproduces and the recorded side does not. I could not tell whether the deposited series differ from those analysed or the paper had a step this attempt does not repeat.
- **The six "not above chance" claims:** each claim's table now gives p at the paper's own recorded count. None falls below 0.05/7, which answers the "weak evidence" concern.
- The notebook also prints the p-value and best-fit window for every experiment and band, as the verifier asked.

**Other points**
- **Code's p-value null (point 4):** the new `seeds_aksenov_2026.ipynb` runs it as a variant, paired with the Methods' null on 50 iterations of the claim's seed. It raises the chance-level mean to 8.70 or 9.72, or gives 3.78 or 4.18 under the code's rule for small draws. No reading under it has all three values within tolerance, so su-bonferroni-experiments stays partially reproduced.
- **Seed sensitivity (point 3):** the seed section moved to the new notebook, which also brings the main notebook back under the 60-minute limit. The table now gives an interval for each chance-level estimate. Only seed +4000 under one penalty puts the recorded count in tolerance (14), and 10 iterations leave the rest of that seed open. The record says so and does not set `seed_sensitive`.
- **Experiment 16 timestamps (point 5):** this is the one single-unit file with timestamps instead of a rate. After 100 s its timestamps are wrong: 499 pairs of samples share a time, while the data are 2 Hz throughout. I added this as finding 10 (minor, cell `finding-exp16-timestamps`). No result depends on it, because the analysis uses sample positions.
- **Cluster-size confound in Figure 5I (point 6):** the cluster sizes and their relation to the fit are now printed. The result text and notes say the test cannot separate participation from cluster size. The outcome stays reproduced, as the criterion gives it.
- **Synchronization null (section C):** the mean null eigenvalue for the code's smoothed surrogates now prints beside the Methods' one (1.63 against 2.06).
- **Covariance scaling (point 9):** I kept `np.cov` (ddof 1), because the paper's code uses it on the same windows; the helper's docstring now says so.
- **Supplement (point 8):** notebook cell 0 is corrected. I added no reader question, because this is about the claims file's header, not a misreading of the paper.
- **Record:** the verification round is recorded under `verifications` with a response for each claim. The code-mismatch finding now lists five places and the methods question adds a fifth question.

**Not done, and why**
- The W-b chance-level runs: they would take over 12 hours. With 42 of 43 experiments recorded under W-b, that reading cannot put all three values in tolerance anyway.
- 100 iterations for the four extra seeds: about 30 to 45 minutes each, which did not fit the time.
- The README and `entry.yaml` runtimes are set higher than this run took (about 50 against 26 minutes for the main notebook). Changing them now would invalidate the stamp of the clean run.
- The untracked files at the repository root (`.bashrc`, `.idea`, `scripts` and so on) are sandbox device mounts, not files from this work. The workflow should not commit them.
