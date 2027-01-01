# Verifier report, round 2: jahfari-2019-01

**Main result.** The conclusions, Summary, README table and attempt notes were not written from the outputs now in the notebook. Their BOLD and forest numbers match the run I saw in round 1. The re-executed outputs differ, and **three main outcomes change**.

- **What matches exactly:** outputs that use only the event files (cells 23, 26, 29, and 38 reading c), and the forests on the authors' published matrix (cell 114).
- **What differs:** outputs that depend on the images, and the fresh Q-learning fits (cell 34). Platform-dependent numerics in those two steps would fit this pattern, but I cannot establish the cause.
- **Consequence:** the Summary's claim that the code "gives identical results each time" is not supported.

## 1. Outcomes and assumptions

The claims file has 35 claims and the record has 35 outcomes: 20 reproduced, 6 partially, 9 not. I agree with 32 and disagree with 3. On the printed outputs the tally is 21, 5 and 9.

### Disagree

| Claim | Record | Printed main outcome | Evidence |
|---|---|---|---|
| fig4b-visual-ab-value | partially | **reproduced** (cell 50) | FFA t 3.70, p 0.0007. OC t 2.75, p 0.0089, significant at 7.3–8.0 s. Partial under O3 b, O3 b with O4 b, sign put back, and duration forwards, and in 6 of 43 leave-one-out runs. |
| fig5a-accumbens-unsigned-rpe | reproduced | **not reproduced** (cell 59) | Lowest t −2.51, p 0.016, no significant point. Not reproduced under all ten readings and variants. Reproduced in only 5 of 43 leave-one-out runs. |
| fig5b-ffa-unsigned-rpe | not reproduced | **reproduced** (cell 65) | t 3.07, p 0.0038, significant at 7.3–8.7 s. It overlaps the signed effect (6.7–7.3 s, cell 62) at one sample, 7.3 s. Not reproduced under O3 b, O3 b with O4 b, sign put back, and O1 b. |

All three sit near the threshold and have now flipped between two runs. Whichever outcome is recorded, the text must say so.

### Agree, 32 claims

- **Behaviour and model:** learning-above-chance, learning-decreases-with-uncertainty, fig3a-delta-value-by-pair, fig3a-ef-smallest, fig3ce-model-captures-choices, good-learners-34.
- **BOLD during learning:** fig4a-dorsal-striatum-ab-value, fig4a-accumbens-no-ab-value, fig4-no-value-modulation-cd-ef, fig5a-striatum-signed-rpe, fig5b-visual-signed-rpe, fig5-unsigned-rpe-only-accumbens-ffa, figs1-m1-ab-value, figs12-presma-no-learning-modulation, figs2-cortical-rpe.
- **Decoding:** fig6b-accuracy-all, fig6b-accuracy-good, rf-better-for-good-learners, rf-shuffled-labels, rf-oob-matches-validation, fig6c-uncertainty-tracks-delta-value, figs3a-uncertainty-all, fig6d-ranking-good, figs3b-ranking-all, fig6d-random-region-last, figs5a-removal-no-effect, figs5b-isolated-sets-lower, figs6a-accuracy-easy-hard, figs6b-ranking-easy, figs6c-ranking-hard.
- **Single-trial correlations:** figs4-single-trial-correlations, figs4-no-delta-value-correlation.

### Assumptions (`assumed: true`)

- The assumptions are stated and reasonable: single-trial method, rebuilt templates, voxel weights and intercept-only model, M10 (b), O6 b, and regions only for figs5b.
- If fig4b and fig5b-ffa-unsigned-rpe become reproduced, both need `assumed: true`, because the voxel weighting (O3) now decides them.
- fig5a-accumbens-unsigned-rpe no longer depends on voxel weights. Only the template assumption remains.

### Seed flags

- **figs6b-ranking-easy** needs `seed_sensitive: true`: seed +1000 is partial (cell 119).
- **figs6c-ranking-hard** should lose it: all five seeds are not reproduced (cell 120).
- The other flags are right.

### Claims file

I found no misreading of the paper in the passages I checked.

## 2. Sentences the outputs do not support

The attempt notes repeat the conclusions word for word, so each item applies to both.

### Statements that are wrong in substance

Cell numbers are those of the conclusion, with the output cell in brackets.

- **Cell 45 (44):** "spreading the decision time to later samples make both significant". The caudate has p 0.0169 there and the outcome is partial. Only a start at 0 does this.
- **Cell 51 (50):**
  - "OC is positive but does not pass 0.0125 (t = 2.52, p = 0.016 at 7.7 s)".
  - "At 8.0 s … p is 0.017". It is 0.0100.
  - "no positive OC point from 7.4 to 8.8 s passes". Points pass in the main reading, O4 b, O1 a and at 4 Hz.
  - "All readings with the paper's trial values and Q from 0.5 agree". They do not.
- **Cells 51, 63, 66 and 10 (7, 9, 41):** "two others have fewer than three FFA voxels … 40 participants enter for the FFA". Only sub-014 does. sub-038 has 3 voxels, and n is 41.
- **Cell 54 (53):** "With localizer weighting and covariates together … a course becomes significant". Covariates alone (O4 b) now also do this, for putamen CD.
- **Cell 60 (59):**
  - "Negative and significant at 10.7 to 11.0 s (t = -2.74, p = 0.009)".
  - "rests on two time points".
  - "lost with probability weights, with the own fit from 0.5, and in 9 of 43 samples".
- **Cell 66 (65):**
  - "does not pass 0.0125 (t = 2.46, p = 0.019…)".
  - "No reading finds it in 0 to 8 s, and no cluster test does". Six readings or variants find it, and the cluster test gives p 0.036.
  - "passes just after the window (p = 0.0085 at 8.3 s)".
  - "weak evidence against it".
- **Cell 72 (71):**
  - "With covariates … the DLPFC is negative and significant at one point, 8.0 s (t = -2.89, p = 0.006), which is partially reproduced". It is p 0.0147, and O4 b is reproduced.
  - The cluster "from 8.0 to 10.0 s" is absent.
  - The partial result under duration forwards (vmPFC) is not mentioned.
- **Cell 93 (92):** "The last is just above the bound". It is 62.0 against 61.6.
- **Cell 106 (104, 105):**
  - fig6d: "reproduced in 1, in part in 1 and not in 18". It is not reproduced in 20 of 20.
  - figs3b: "14 give a partial match, 3 a full one". It is 12 and 5.
  - figs3b: the order "preSMA, putamen, M1, caudate". The caudate is third and M1 fourth.
- **Cell 109 (108):**
  - "+0.05, negative in 2 of 5 forests". It is +0.08 and 1 of 5.
  - "One forest per group … gives -0.10 and -0.49, which would be reproduced". It is +0.07 and −0.41, which is partial. The matching deviation is also wrong.
  - "the other seeds give a partial match twice and none twice". It is one reproduced, one partial and two not.
  - The 20-split figures are now: negative in 11 and 8; last in 10 (good) and 19 (all); 2 full, 8 partial, 10 not.
  - Accuracy changes are +0.27 and +0.16 on the claim's split, and −0.21 and −0.32 over the 20. The text gives −0.12, +0.29, −0.03 and −0.13.
- **Cell 112 (111):**
  - "One GLM with percent signal has one drop above 1 point (1.02…), partially reproduced". It is 8 of 8, reproduced.
  - "drops up to 1.5 points". The largest is 0.97.
  - "at most 0.96 … and 0.40". It is 0.78 and 0.79.
- **Cell 115 (114):** reading (a) "is lower in four of six … (one of the other four seeds gives three of six, not reproduced…)". It is 5 of 6 on the own seed, and 5, 5, 4 and 4 on the others. No seed is not reproduced.
- **Cell 121 (118–120):**
  - figs6a: easy "above the tolerance in 3". It is 2.
  - figs6b: "The five seeds agree". Seed +1000 is partial.
  - figs6b: putamen "in the last three in 16". It is 15.
  - figs6c: the order is M1, vmPFC, preSMA, caudate, FFA, putamen, OC, accumbens, DLPFC.
  - figs6c: "one puts the FFA and OC in the first four". None does.
  - figs6c: "8 give a partial match and 12 none". It is 5 and 15.

### Stale numbers that leave the meaning unchanged

| Conclusion cell | Written | Printed |
|---|---|---|
| 36 | F 42.57 and 47.11 | 42.00 and 47.30 |
| 45 | putamen t 3.14; caudate t 2.51, p 0.016; cluster p 0.001 and 0.023 | 3.11; 2.42, p 0.0201; 0.003 and 0.025 |
| 48 | t 3.59, cluster p 0.03 | 3.60, 0.041 |
| 54 | OC CD t 2.34, FFA EF t 2.28 | 2.27, 2.50 |
| 57 | t 4.65, 5.41, 5.42 | 4.70, 5.51, 5.40 |
| 63 | FFA t 3.36 (6.0–7.7 s), OC t 3.13 (6.0–8.0 s), cluster p 0.006 and 0.009 | 2.91 (6.7–7.3 s), 3.09 (7.0–8.0 s), 0.008 and 0.033 |
| 69 | t −3.39, p 0.0016 | −3.54, 0.0010 |
| 72 | M1 at 3.3–5.7 s, preSMA t 2.00, DLPFC t −2.09 | 3.7–5.3 s, 2.25, −1.78 |
| 75 | cluster p 0.003 | 0.009 |
| 78 | M1 unsigned t −1.96, p 0.056; coverage 61% | −2.46, p 0.018; 62% |
| 87 | all: 68.9%, AUC 0.742; good: 71.3%; M10 (a): 75.7% | 68.8%, 0.741; 71.6%; 75.3% |
| 90 | gain 2.4 (2.4–4.6); M10 (a) 6.8 | 2.8 (2.5–4.7); 6.5 |
| 93 | 54.4 and 57.6; M10 (a) 64.4 | 54.3 and 58.1; 64.1 |
| 96 | good 28.1 and 28.7; all 32.2 and 31.1; gaps 0.5 and 1.1 | 28.4 and 28.4; 32.1 and 31.2; 0.0 and 0.9 |
| 101 | R² 0.350; own Q 0.304; Q from 0: 0.148 and 0.179 | 0.346; 0.302; 0.141 and 0.174 |
| 115 | all 59.7, 59.5, 56.3; good 62.8, 66.3, 59.8; 4.5 to 11.0 lower | 58.9, 59.9, 56.2; 63.3, 66.2, 59.6; 4.8 to 11.5 |
| 121 | easy 72.9, hard 58.9 | 73.1, 58.6 |
| 124 and single-trial deviation | r 0.89 | 0.88 (cell 12) |
| 127 | 0.032 | 0.033 |

Smaller figures in these cells are also stale. The `measured` values need regenerating too. Conclusions in cells 24, 27, 30 and 39 are supported.

### Summary (cell 130)

- "20 are reproduced, 6 partially and 9 not" and three table rows do not match the outputs.
- "One outcome changed" since round 1 is no longer true.
- "gives identical results each time" is contradicted, as above.

### README

- The same three table rows are wrong.
- The seed marks on the easy and hard rankings are wrong.
- "68.9%" and "0.742" should be 68.8% and 0.741.
- "about 50 minutes" is 60.2 minutes in cell 126.

### Findings that are out of date

- **Finding 7:** the claims listed as depending on voxel weights should now include fig4b and fig5b-ffa-unsigned-rpe, and not fig5a-accumbens-unsigned-rpe.
- **Finding 11:** the forest figures are stale.
- **Finding 12:** it says forward spreading changes fig4a-dorsal-striatum-ab-value. It no longer does.
- **Finding 14:** "2 of 5 forests" is 1 of 5.
- **Finding 1:** the "345 and 360 transfer trials" are not printed anywhere.

### My round-1 reasons

They are given in my words, with light trimming and the relevant problems merged in. The sample-size problem (B7) appears only through the responses. Several responses quote values these outputs contradict, for fig4a-dorsal-striatum, fig4b, fig5a-accumbens, fig5b-ffa, figs1, figs2, fig6b, rf-better, fig6d-ranking, figs3b, fig6d-random, figs5b, figs6a and figs6c.

## 3. Round-1 points

### Resolved

- **B1:** decoding is not shown from BOLD. This is now stated in the conclusions, Summary and README, and it holds in this run (cells 85 and 86).
- **B2:** both figs5b readings are recorded, with the better ground and a like-for-like reference. The seed counts need correcting.
- **B3:** the circularity is stated.
- **B4:** the sign artefact is explained, and a corrected reading is added.
- **B5:** true sample times are used, and the package's labels are a variant that changes no outcome.
- **B6:** 20 further splits are given for each ranking. The numbers need updating.
- **B7:** sample sizes are discussed. The FFA count is wrong.
- **B8:** the short fit and the sub-040 chains are disclosed.
- **B9:** the accumbens centre is discussed with atlas probabilities, and vmPFC coverage is stated.
- **Registration by eye:** in the cell 8 figure the outlines follow the anatomy in all six participants shown.
- **Direction of `Q_choice`:** confirmed in 13161 of 13161 trials (cell 5).
- **fig6d-random-region-last:** the change to partially reproduced is right.

### Remaining, bearing on a conclusion

1. Three outcomes contradict the executed notebook: fig4b, fig5a-accumbens-unsigned-rpe and fig5b-ffa-unsigned-rpe.
2. The image pipeline is not reproducible between runs at the level these claims need. Find the cause or fix the environment. Otherwise, report results from both runs and call these outcomes unstable.
3. All conclusions, notes, `measured` values, responses, findings, the Summary and the README must be regenerated from one run.
4. The `assumed` and `seed_sensitive` flags need the changes given in section 1.

The reason for 31 or 32 good learners instead of 34 stays open. It is correctly put to the authors.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. The missing BOLD files, missing events files and short trial lists are visible from the files themselves (cells 15–17). The data checks show no duplicated recordings, mislabelled data or clock mismatch (cells 4, 5 and 11).
