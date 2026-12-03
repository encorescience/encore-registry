I checked `claims/gow-2017.yaml` against the paper, corrected five things, and added the `checks` entry. The file is ready for an attempt (`ready: true`). Nothing is committed.

**Checker result:** `claims/gow-2017.yaml: 19 claims, 16 quotes, 63 statistical values, 0 problems` (same before and after my edits).

**Changes, by claim:**
- **table1-experts-vs-naive:**
  - The criterion said subject counts must match exactly "since 10% is under one subject". That is false for the men counts (13 and 20), whose tolerances were 1.3 and 2. I set those tolerances to 0 and gave the real reason: they are counts of enrolled subjects.
  - The statement names MMSE but nothing tested it. I added the Table 1 MMSE means (29.07 and 29.12) with 10% tolerance.
- **table1-randomized-groups and retention-6-months:** both used tolerance 0 on subject counts without saying why. I added the reason to the criteria.
- **rct-model3-age-gender:** the statement called the 0.011 group difference "more than an order of magnitude smaller" than the cross-sectional 0.058. The Results say that about the Tai Chi group's own change of 0.002; 0.011 is about a fifth of 0.058. I removed that clause and added t = 0.95 from Discussion, paragraph 6.
- **rct-dose-response:** `n` said "with a 6-month walk", which the paper does not say. It now uses the paper's group and notes that the number is not given.

**Checked and correct as written:**
- Every tolerance is either half the 95% CI or 10% of the value.
- Fitting by maximum likelihood (ML): the paper does not say so, but the gap between AIC and deviance in Tables 2 and 3 only fits ML.
- The hallway and age coding questions (D5, D6): the tables' parameter counts and Delta DF disagree, and the file names both readings. The likelihood-ratio p-values match the printed Delta DF.
- The other open details (D8 to D10), the range rule, and the sources.
- Every main finding has a claim, and every claim comes from this paper.

**Still open:**
- **D11, the dose-response test:** the paper does not say which change in alpha is used (baseline to 3 or to 6 months) or whether the regression is adjusted. The file picks one reading, which the protocol allows for a claim of absence.
- **Executive function Z-scores in Table 1** (0.28 against -0.12): no claim tests them, because the score is built by a method in ref 41, which was not read.
