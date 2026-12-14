**Verifier report, round 2: Arbabi et al. 2023 (doi:10.1016/j.isci.2023.107329)**

The claims file has 30 claims. The attempt record gives an outcome for each of the 30: 22 reproduced, 2 partially reproduced and 6 blocked. Its `verifications` entry has 30 results.

### 1. Outcomes and assumptions

I agree with all 30 outcomes.

- **fig4g-gouwens-mixed-models and fig4g-gouwens-fi-slope-trend (reproduced).** In round 1 I contested these as blocked; both now have outputs.
  - gouwens_models [6]: under F-a the betas are -0.315, 0.211, 0.294 and 0.239, all with p < 0.05. Under F-b they are -0.310, 0.229, 0.305 and 0.232. All are within tolerance and match the code's own output to within 0.001.
  - gouwens_models [9]: the f-I slope beta is -0.103 (p = 0.0595).
- **fig2f-human-variance-partition (partially reproduced).** This is correct under the criterion. The main cell set uses the Methods' filter of 20 or more cells per t-type; the paper's text confirms this filter in STAR Methods, "Associations".
  - On that set, berg [25] has donor at 18.02, seal resistance 1.41, medical condition 1.01 and the total 30.64, all outside tolerance.
  - Donor is the largest term and break-in time the second.
- **link-berg-dandi (partially reproduced).** This follows the criterion's fallback rule (berg [3], [9]).
- **The six blocked claims.** The record now gives its reasons: not_runnable for fig1-umap and the four fig3 claims, and `other` (lack of time) for fig1-microglial-markers. The outcome is the same as in my round 1. The reasons are stated and plausible, but blocking these claims is a scope choice; the human counts are in the paper's code repository.
- **Assumptions.** Only fig4def-mouse-pvalb-sema3e has `assumed: true`. The assumption is that failure to sustain firing is measured by the time of the last spike and the spike rate. The record states this in its deviations, and the criterion itself names the measure as a standard choice, so it is reasonable. The example contrast is large: gouwens_mouse [25] shows 2 and 4 spikes against 43 and 64.

### 2. Sentences the outputs do not support

- **README, "Checks made on the data":** "that the voltage of every cell follows its current steps (positive input resistance)". The outputs show it is not every cell:
  - berg [7]: "306 of 307", with a minimum of -18.75 MΩ.
  - gouwens_models [4]: "4172 of 4175", with a minimum of -88.37 MΩ.
- **README run times** do not match the printed times:
  - berg_human, "About ten minutes": [41] prints 4.0 min, and [5] prints 209 s for the extraction (berg [4] also says "About ten minutes").
  - gouwens_mouse, "About eleven minutes": [27] prints 7.8 min.
  - gouwens_models, "About 42 minutes": [14] prints 30.8 min.
  - The record's fig4g-gouwens deviation, "in about 33 minutes", against [2], which prints 30.1 min.
- **berg [42], Summary:** "Break-in times and seal resistances … that difference is what separates the main variance partition from the paper's numbers." Berg [25] contradicts this. The main set also differs from the paper's set by the t-type filter, and on the filtered set with F-a cells only, donor is 18.64, seal 1.91 and medical condition 1.08, all still outside tolerance. The filter accounts for most of the gap. Berg [27] and the record's notes describe this correctly; the Summary does not.
- **Record, fig2f-human-variance-partition notes:** "total 34.80%: the paper's numbers." The paper's total is 35.6%; 34.80 is within tolerance but is not the paper's number (berg [25]).
- **Record, link-berg-dandi notes:** "every subthreshold feature in all 278". For the 8 cells in berg [26] whose F-a extraction fails, the paper's table is also empty (`paper_input_resistance` is NaN). For those 8 cells "equal" means that both values are missing.
- **Record, fig4ab notes:** "holds under the paper's own extraction settings only". F-a is the setting of the paper's notebook for its example cells. That the full table used the same settings is an inference from the feature agreement (93.5% and 98.6%); the paper does not state it. This is fair, but it should be worded as an inference.
- **Finding 2** names four session ids and "one animal". gouwens_mouse [6] prints only the count (4) and the first file (sub-636828314, ses-637823738). The other three sessions, and the fact that all four belong to one animal, are not printed anywhere.

Every other "**Result:**" sentence and every number in the record's notes matches the outputs. I checked berg [11]–[40], gouwens_mouse [9]–[26], gouwens_models [7]–[13] and scores_scala [5]–[20].

**My round-1 reasons in the record.** These are stated faithfully, mostly in my own words. One is distorted: for fig2f-human, my "medical condition 1.66→1.01" (paper value, then measured value) appears as "1.66 to 1.01", which reads as a range. That was my notation's fault, but it should read "1.01 against the paper's 1.66".

### 3. Round-1 points

| Point | Status | Where |
|---|---|---|
| 1. Gouwens mixed models blocked | Resolved | gouwens_models [2], [6], [9] |
| 2. The 8 cells in fig2f-human | Resolved: the cross-tabulation has 8 and 261 on the diagonal and 0 off it | berg [26] |
| 3. R-a collapses to R-b | Resolved in the docstring and the deviation. Mouse outputs show R-a and R-b differ for seal resistance and break-in time (-0.03 against 0.07; 0.05 against 0.00), which fits the docstring's "repeated values" | gouwens_mouse [22] |
| 4. Age in weeks | Resolved: the mapping is cited as the code's own, a variant changes no share by more than 0.01, and it is recorded as a finding | gouwens_models [12] |
| 5. fig4c scores | Resolved: the text gives the scores before rescaling | berg [30] |
| 6. Results hold only under F-a | Acknowledged and stated in the notes; the outcomes stand under the criterion | — |
| 7. Access-resistance variant | Resolved | gouwens_models [12] |
| 8. Wald z in place of Satterthwaite t | Recorded; no conclusion turns on it | — |
| 9. Possible duplicates in 000209 | Resolved by session start times: the smallest gap is 133 s | berg [10] |
| 10. Blocking the transcriptome claims | Explained; the outcome is the same | — |

What still bears on a conclusion:
- fig2f-human depends on the cell set, Methods against code, and the record documents this. Only the berg [42] Summary sentence above misstates the cause.
- fig4ab, fig4a and fig4def pass only under F-a. In the other direction, the Gouwens f-I slope becomes significant under F-b (p = 0.008).

Neither changes an outcome under the criterion.

### 4. Critical findings

No finding in the attempt record is rated `critical`.
- Finding 1 is `major`. Berg [3] shows what it states: 0 of 278 cells in 000209, 278 of 278 and 318 of 318 in 000023, and 0 shared sessions. `major` is right: the data in the files are correct, and a user following the paper to 000209 would see at once that nothing matches.
- Finding 2 is `minor`. It is supported in part, as noted in section 2. `minor` is right, because IPFX raises an error on these files.
- Findings 3 to 6 are about the paper and carry no severity.
