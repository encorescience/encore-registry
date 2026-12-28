The claims file is fit for an attempt. Only `claims/braunwarth-2026.yaml` was changed, and nothing was committed.

**Checker result:** `claims/braunwarth-2026.yaml: 21 claims, 20 quotes, 67 statistical values, 0 problems` (the same before and after my edits).

**Changes, by claim:**
- **Header O1:**
  - The range of fractional (Welch) df was given as t(87) to t(96). The paper also prints t(78.40) and t(81), so it now reads t(78.4) to t(96).
  - The note on where the printed Cohen's d does not equal t/√rows now names only the within-group FRN half and valence comparisons, t(45) and t(51). The between-group FRN half comparisons do match.
- **frn-halves-younger:** the quote stopped before the two valence comparisons the statement includes. It now runs on to "...larger FRN after negative as compared to positive feedback in Learning Half 2".
- **p3b-younger:** the criterion judges the four channel steps against tolerance, but `expected` lacked them. I added t(51) = −4.73, −3.35, 7.04 and 4.18, each with a 10% tolerance.
- **p3b-older:** the same gap. I added the channel steps t(91) = 5.26 and −4.75, each with a 10% tolerance.
- **rt-learning-block:** I reworded an unclear note. Under a Bonferroni correction over three comparisons (O2 (b)), the printed LB3 vs LB4 p of 0.028 would fail, since the threshold is 0.0167.

**Checked and left as they were:** I found no other errors. That covers statements, quotes, sources, statistics, expected values, the sign convention for t values, and how df and d were worked out for the follow-up tests. No statistic is a threshold used to count units. Every main finding has a claim, and no claim comes from another paper.

**Still open (recorded in `checks`):**
- **Header O10 (b), artifact removal by ICA:** the file assumes a single rule (components labelled eye or muscle with probability above 0.9). The paper says only "semi manually using IClabel and visual inspection", and this choice could change the ERP amplitudes. It stays as a stated assumption, used only if the dataset has no preprocessed data.
- **frn-halves-anova:** `expected` lists 2 of the paper's 16 trial counts, with the participant SD as tolerance, but the criterion never judges them. They work only as a check on the preprocessing.

The `checks` entry is dated 2026-12-21 with `ready: true`.
