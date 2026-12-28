All three tasks are done: I addressed the round-1 report, re-ran the entry with `python tools/entry.py all entries/tang-2025` (0 errors, notebook passes in 173 s, no cell errors), and recorded the round under `verifications` in `attempts/tang-2025-02.yaml`. Nothing is committed.

**Outcomes**
- **`figs3-duration-not-related-to-rate`: reproduced (assumed) → not reproduced**, as the verifier gave. The criterion counts it as reproduced only if no reading finds a difference, and three of four do. I dropped the assumption that picked the t-test.
  - New checks: a Mann-Whitney test with tie correction (p 1.6e-10 and 5.8e-08), and a comparison using only each capillary's first stall (p 0.086 and 0.67).
  - The verifier suggested comparing capillaries with equal stall counts, but within a recording those have equal rates. I ran a permutation test instead that keeps each capillary's stall count.
  - That test removes the difference in reading (a) (p 0.26 and 0.71). So reading (a)'s difference comes from averaging a few stalls against many, as the verifier suspected. Reading (c) stays significant (OCT about 0.02, Bessel-2PM 0.0005).
- **All other outcomes are unchanged.** The verifier agreed with each of them.

**What I added or corrected**
- **`figs1-one-hour-shifts-to-slow`:** added a fit with the fast time constant held at or below 20 min, and a grid over that time constant. The fit where both components tie is the best overall. Every fit that keeps the components apart gives a slow share of 0.973 to 1.000 and a slow time constant above 400 min. The outcome stays reproduced, still marked as resting on an assumption.
- **`tables4-stroke-prevalence`:** the notebook now prints Figure7.m's time axis, which starts at 0 as the analysis does. Starting it at 7.5 s instead puts only 1 of 5 prevalences within tolerance.
- **Bin edges for rate histograms:** every rate falls exactly on a bin edge. I added a copy of MATLAB's `hist` binning to `stalls.py`, and the notebook's `mhist` puts every possible rate in the same bin as it does.
  - For fig3b, the opposite edge rule gives the same counts of significant bins.
  - For fig7bc, the claims file's two readings turn out to be the two edge rules. The notes now say day 2 is near the threshold (p 0.049).
- **`fig5a-repeatability-10min`:** printed a tolerance check for each reading of the denominator and recorded it as partial evidence. The claim stays blocked.
- **Repository contents:** the last sanity cell now prints every repository file, the fields of the statistics and repeat-rate files, and the READMEs. None holds capillary positions or a match across recordings.
- **Other points:**
  - fig2c: a version that times each down-sampled subset from its own first frame moves the curve by at most 0.114 points, and all 160 points stay inside the band.
  - fig6c: the repository's precomputed repeat histogram counts 6 OCT capillaries with no stall in either period, where the stall-o-grams have none. Finding 8 now says so.
  - fig7e: the notes now say the pass rests on 1 of 4 reading and test combinations, with no correction for multiple comparisons.
  - Updated the text of finding 9.
- **Questions for a reader:** added two to `questions/tang-2025.yaml`.
  - figs3: the criterion gives no verdict when its readings disagree, and readings (a) and (d) are skewed by averaging over different numbers of stalls.
  - fig3a: reading (b) of "low rate" is just the complement of the high-rate group, so it tests nothing new.

**What I did not do, and why**
- I did not explain why the precomputed OCT repeat counts differ from the stall-o-grams. The repository does not show how they were made.
- I changed no claim's statement, expected values or criterion.
- I made no change for points 6 (210 against 209 Bessel capillaries) and 8 (weak clock check). Both were already stated in the record, and the response explains why.
- The round has no `findings` entry because no finding is rated critical.
