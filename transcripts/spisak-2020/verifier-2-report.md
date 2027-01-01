**Verifier report, round 2: Spisak et al. (2020), ds002608 v1.0.2**

The claims file has 28 claims and the attempt record has 28 outcomes: 14 reproduced, 4 partially reproduced, 10 not reproduced. The ids match one to one. The summary table (cell 107) and the README table agree with the record. I re-ran nothing. All checks are against printed outputs, the code, the paper and its supplement.

## 1. Outcomes and assumptions

I agree with all 28 outcomes as the criteria are written.

| Claim | Recorded outcome | Check (cell) |
|---|---|---|
| study1-images-link | reproduced | 41/41 series and 41/41 FD (15) |
| study1-motion-exclusions | not reproduced | 5 excluded, 0.083 mm, 8.07%. Only one of the two means fits (19) |
| study1-pain-sensitivity-range | reproduced | -1.471, 1.547, 2.605 (22) |
| study1-optimal-hyperparameters | not reproduced | K 150, 0.99, 0.05 (27) |
| fig2b-internal-validation | partially reproduced | 0.385, 27.8%, 0.540, p 0.006 and 0.0006 (30) |
| fig2a-learning-curve | reproduced | Test error and gap fall for all five seeds (33) |
| rpn-21-connections | not reproduced | 25, limit 23.1 (37) |
| rpn-four-strongest-connections | not reproduced | Three pairs absent (40) |
| rpn-four-strongest-half-of-variance | not reproduced | No reading in 0.45 to 0.55, for either set of four (43) |
| rpn-global-signal | not reproduced | No such connection (46) |
| supp-table4-bootstrap-weights | not reproduced | 11, band 14.4 to 17.6 (49) |
| rpn-links-per-node | reproduced | 1.163 (52) |
| fig3-key-nodes | partially reproduced | 4 of 7, no posterior insula (55) |
| table1-study1-no-confounds | not reproduced | WDT and T50 (59) |
| table1-study1-largest-effects | partially reproduced | 0.109 and 0.106, both at least 0.09 (62) |
| studies23-pain-sensitivity-range | reproduced | All six values fit (66) |
| fig2c-external-validation-study2 | reproduced | 0.524, 17.8%, 0.429 (69) |
| fig2d-external-validation-study3 | partially reproduced | Explained variance 15.05%, limit 15.3, with centring (72) |
| table1-study2-no-confounds | not reproduced | Delay p 0.048, borderline (75) |
| table1-study3-no-confounds | reproduced | Nothing significant (78) |
| table1-studies23-largest-effects | reproduced | All four fit (81) |
| suppfig6-threshold-correlations | reproduced | Values and significance pattern fit (85) |
| suppfig8-shared-component | reproduced | p 0.0481, borderline (88) |
| suppfig10-composite-captures-shared-component | reproduced | All four fit (91) |
| suppfig11-12-prediction-by-modality | not reproduced | Two of six significant (94) |
| suppfig13-no-modality-bias | reproduced | 0.744, 0.263, 0.514 (97) |
| suppfig14-robust-to-noise | reproduced | Reading (b) only, 9 of 9 (100) |
| suppfig15-robust-to-dropout | reproduced | Holds through 19, lower at 19 than at none (103) |

**Two recorded outcomes are in the minority across registration seeds.** Both are disclosed and marked `seed_sensitive`.
- rpn-21-connections: the other two seeds would be reproduced (23 and 22). So would every preprocessing variant in cell 37 (21 or 22).
- table1-study1-largest-effects: the other two seeds would be not reproduced.

**Assumption.** Only suppfig11-12 has `assumed: true`. The assumption is that the images supply Study 1 and the model, while Studies 2 and 3 come from the authors' series. It is stated and defensible, but it decides the outcome: the authors' series throughout would be reproduced. suppfig13 states the same assumption without the flag. That is acceptable, because its outcome is the same either way (cell 97).

**Claims file.** All main-text quotes match the paper. I found no misreading in Supplementary Tables 1, 2 and 4 or Note 2. "MAE" is entered as the mean, as the paper labels it, although the values fit medians. No outcome rule uses it.

## 2. Sentences the outputs do not support

**Notebook**
1. **Cell 28:** "Only the short grid in the code, with the ratio fixed at 0.999, gives 25 and 0.005 on those series."
   - Cell 27 shows the code's exhaustive grid also gives K 25 and alpha 0.005 there, with ratio 0.5.
   - Only the full triple is unique to the short grid, as the record correctly says.
2. **Cell 105:** "repeats the registrations with three more seeds of ANTs". It is two (1001 and 2001).
3. **Cell 105:** "Two criteria have no rule for a partial outcome, and for them the table gives the number they turn on."
   - The two shown that way are rpn-four-strongest-connections and supp-table4. The first does have a partial rule.
   - Several others have none, for example rpn-21-connections and rpn-links-per-node.
4. **Cell 107:** "with no pointer to the repository that has them". No cell prints the dataset's README or `dataset_description.json`; cell 8 only lists file names.
5. **Cell 107:** the left-out prediction "is no better than the same search finds in shuffled scores".
   - The shuffles use the code's short grid (observed MSE 0.480). The reported 0.385 comes from the Methods' grid.
   - The conclusion still stands: 0.385 is above the shuffles' 5th percentile (0.327), and r 0.540 is below their 95th (0.637). The sentence should name the grid.
6. **Cell 95:** "The predictions hold in Study 1 (r = 0.56 with the composite)". This conflicts with cell 31, which finds no evidence of prediction beyond the search.
7. **Cell 73:** "all values fit (0.174, 16.5%, 0.467)". True of the three listed, but the mean absolute error (0.335, expected 0.248 ± 0.025) does not fit.

**README**
- "The authors' regional series give the paper's numbers, or come close". This is not so for the Methods' grid (K 15, 0.1, 0.01; cell 27), readings (a) and (b) of half of variance (about 0.84; cell 43), or noise on the series (0 of 9; cell 100).
- "`registration_seeds.ipynb`: the claims on the images under two more seeds". The learning curve, modality bias, noise and drop-out claims were not repeated. Cell 5 of that notebook says so, but the README, cell 107 and those claims' notes do not.

**Statements about history, which no output can confirm**
- Choices were "fixed before the first results were seen", and the revision was settled before its results were seen.
- An earlier run on another machine chose K = 15 (cell 0).

**Attempt record**
- I found no outcome note whose numbers disagree with the outputs. The registration-seed values match that notebook.
- Finding 3 names cell 9, which shows only the count of 41. The exclusion of 010 and 014 is in cell 11.
- Finding 4 says the code "drops the wrong frames". Cell 12 shows shortened series and a second removal, but not which frames had gone. This is a sound inference, not a printed result.
- Finding 6 names cell 30. The values 0.560 and 0.254 are in cells 69 and 72.

**My round-1 reasons.** They are fairly stated, and `agrees` is false for the right four claims: rpn-global-signal, supp-table4, fig3-key-nodes and table1-study1-largest-effects. The fig2b reason leaves out two of my points:
- At the paper's hyperparameters, MSE was 0.525, explained variance 1.7% and p_MSE 0.064.
- In my 40 simulations on random features, both p-values fell below 0.05 in 30%.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 mcflirt substitute | Resolved as disclosure. The comparison is shown (8% high in the four seen, 10% in the other 37), and the failure is attributed to the substitute. |
| B2 registration seed | Largely resolved. Three seeds were run where the protocol asks for five, and brain mask and tissue maps stay fixed. |
| B3 selection on reported errors | Resolved. The search is repeated in shuffles, and the conclusion states the consequence. |
| B4 choice of model | Resolved as disclosure, and the variant at the paper's hyperparameters was run. |
| B5 paper's four pairs | Resolved (0.393, 0.301, 0.058). |
| B6 key nodes by name | Resolved (also 4 of 7). |
| B7 preprocessing sensitivity | Resolved in the wording. |
| B8 MAE | Resolved. |
| B9 nested search on the short grid only | Not done, but disclosed with a reason. |
| B10 split by study | Resolved. |

**What remains that bears on a conclusion**
1. Single-connection and confounder outcomes from the images depend on the registration seed. Only three seeds were run, and four image claims were not repeated.
2. The preprocessing changed after round 1, and several outcomes moved with it. fig2b went from reproduced to partially reproduced, and rpn-21-connections from reproduced to not reproduced. This is disclosed. The Study 1 image outcomes describe this pipeline, not the paper's result.
3. The p-values of 0.079 and 0.109 for the authors' series rest on 100 shuffles and the short grid, so they are imprecise. The nested search on the same series still predicts (r 0.561, p 0.0004). Finding 9 should mention both.
4. suppfig14 and suppfig15 are reproduced on the images only through the participants the model was fitted to. This is disclosed.
5. There is still no image-based external test, because ds002609 was not used.
6. The wording errors in section 2 need correcting. None changes an outcome.

## 4. Critical findings

No finding is rated `critical`, and I see none that should be. The outputs show 82 distinct checksums for 82 images (cell 4) and every participant matched to the file of the same number (cell 15). No finding gives `versions` or `fixed_in`.

Ratings of the three dataset findings:
- **Finding 1, missing phenotype data:** `major` is right (cell 8).
- **Finding 2, wrong sidecars:** I would rate this `minor`. Cell 7 supports the statement, but the error is evident from the values (an MPRAGE description and a 2.07 ms echo time on an EPI file). The repetition time is correct, and the paper's pipeline uses no slice timing, so no main analysis is blocked or changed.
- **Finding 3, 41 participants against 39:** `minor` is right.

Findings 4 to 9 concern the paper and carry no severity.
