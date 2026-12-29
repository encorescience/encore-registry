I've revised the attempt for every point in the round-1 report and re-run the entry. The final `python tools/entry.py all entries/ihmig-2020` passed in 34 min with 0 check errors, and every conclusion in the notebook, README and record matches the new numbers. Nothing is committed.

**Outcome changes**
- **kappa-bands: blocked → not_reproduced.** The verifier was right that it can be decided without the SB models. Over every reading combination the EDA2 two-level kappa is 0.325 to 0.438, below the 0.61 floor, and the HR2 three-level kappa is 0.207 to 0.286, below 0.41. A new section shows this.
- **relevant-features: partially_reproduced → blocked (data_missing).** Once the imputation leak was fixed, BRavNN is picked in 2 of the 3 runs, not 3. So the respiration condition no longer fails on its own.
  - The named-feature condition now depends on how ties are counted: with the claim's seed, 4 of 6 named features if ties are counted, 3 of 6 if ties are broken by selection order.
  - A second seed gives 5 of 6 and 2 of 6.
  - The two SB runs, which need the missing ratings, could change either condition, so the five-run criterion can't be decided. This is the same reasoning already used for bagged-trees-most-suitable.
- **online-playback:** still blocked, but the reason is now `other` (the authors' application is not published) in place of `not_runnable`, as the verifier gave it.

All other outcomes are unchanged after the re-run.

**What I added or corrected, by report item**
1. **Which rest is used for 'low' and the baselines.** The assumption now quotes the project page ("BIOFEEDBACK-REST for the resting phase"). New per-subject output shows the clips sit close to this rest: mean clip HR is below it in 15 of 56 subjects, and mean clip EDA falls inside its range in 45 of 56. A variant takes 'low' from the first or last 3 min of the rest; no outcome changes. The notes say the not_reproduced outcomes depend on this choice.
2. **SB three-level counts.** Computed: 385 and 2305 against 398 and 2392, both within tolerance. The claim stays blocked because the two-level counts need the ratings.
3. **kappa-bands.** Changed, as above.
4. **Tie rule in relevant-features.** Both tie rules and a second seed are now shown.
5. **SVM kernel scale.** It is now stated as an assumption. I ran seven scales from 0.25 to 4, including two heuristics. The true-high rate never reaches its floor (best 75.6 against 75.78), so table3-hr1-60s-svm stays partially reproduced. I added a kernel-scale question for the paper's authors to the methods finding. MATLAB's documentation does not describe its 'auto' heuristic, so I couldn't copy it exactly.
6. **Imputation leak.** Fixed: missing values are now filled with the training fold's median. Numbers moved by less than 1 point.
7. **Beat artifacts and VP70.** New output gives each subject's artifact rate and each ECG file's own sampling rate; VP70's is 92.5 per second. A cleaned-beats variant changes no outcome.
8. **Clock check.** The text now says alignment holds when pooled over subjects, not subject by subject.
9. **Clips with no mean.** None occur in this dataset; the notebook prints this and the helper's docstring says how one would be labelled.
- **Seed checks:** the classifier comparison now runs under five seeds. Bagged Trees is best in 1 or 2 of the 3 testable settings, so that claim stays blocked.
- **Record:** I wrote the round-1 `verifications` entry for all 25 claims, with the verifier's reasons in its words and my responses, and updated all notes, measured values and deviations.

**Not done**
- Feature selection ran under the claim's seed and one more seed only, and only on the default readings. The six selections take 24 min, and the other readings and seeds would push the notebook past the time limit.
- No reader questions were added, because the verifier found no place where the claims file misreads the paper.
- No findings are rated critical, so there was no severity review to record.
