**Verifier report, round 2: doi:10.1371/journal.pone.0255894 on PHYSIONET:rr-interval-healthy-subjects 1.0.0**

Cell numbers count every cell from 0. They differ from my round-1 numbers because cells were added. I refitted the main results from the per-person values printed in cells 11 and 12. All agree with the notebook to rounding: power laws, vertices, quadratics, common-slope ANCOVAs, q and the old-age slopes.

## 1. Outcomes

The claims file has 30 claims. The attempt record gives 9 reproduced, 5 partially reproduced and 16 blocked. **I agree with all 30**, each under the claims file's own criterion.

| Claims | Stated outcome | My view |
|---|---|---|
| fig1a-rr-monotonic | reproduced | Agree, with a caveat (point 3.1). |
| eq6-pnn50-below-12, gender-independent-below-12, fig3c-alpha2-minimum-near-one-year, fig3a-alpha0-dispersed, alpha-beta-gender-independent, alpha2-correlates-best-with-beta | reproduced | Agree. |
| fig1bcd-change-at-12, eq5-rmssd-below-12, high-frequency-alpha-sensitive-to-m | partially reproduced | Agree. |
| fig2-beta-minimum-near-one-year, fig4-q-deviates-at-young-ages | reproduced (assumed) | Agree. |
| fig3b-alpha1-minimum-near-one-year | partially reproduced (assumed) | Agree. This was my round-1 grade. |
| fig23-rise-in-old-age | partially reproduced (assumed) | Agree on the grade. What it shows about age is weak (point 3.2). |
| The 16 blocked claims | blocked, data missing | Agree. For shiogai-more-dispersed-and-steeper the search is incomplete (point 3.3). |

**Assumptions**
- **Beta range (fig2, fig4).** It is stated and reasonable. The conclusions say that reading (c) gives a lower grade.
- **Locating the alpha1 minimum (fig3b).** It is stated and reasonable. The outcome is what both readings support.
- **3 s gap rule (fig23).** It is stated and reasonable. The grade holds from 2 to 4 s and weakens at 5 s and 10 s (cell 43).

**Claims file against the paper**
- **O8 (a)** calls the joined lines the paper's "own approximation of these curves by line segments". The paper uses segments only to calculate approximate prediction intervals, and only for beta and alpha2. Cell 38 handles this correctly for alpha1.
- **fig1a** states a finding about "the newly analysed series". The file's header defines those as 195 series, PhysioNet included, but the criterion tests volunteers only. The header discloses the choice, but it matters (point 3.1).

## 2. Sentences the outputs do not support

**Notebook**
1. **Cell 65:** "The deposit has 147 of the 154 volunteers". Cell 4 says the deposit "is not simply the 154 with some people left out", and cell 6 shows only 146 distinct recordings. The record's repeated "136 of the paper's 154 volunteers" has the same problem.
2. **Cell 64:** "rMSSD and pNN50 do not differ (p = 0.12 and 0.18; with the product, 0.074 and 0.019)". The 0.019 for pNN50 is below 0.05, so the sentence holds only for the common-slope model.
3. **Cell 64:** SDRR up to 12 years is "within tolerance of 80 x^0.26". This holds with age 12 included (0.235). Without it the exponent is 0.226 (cell 20), below the limit of 0.234. The sentence should say so.
4. **Cell 21:** "the two slopes that miss significance say little against a fall". This fits SDRR (31% power). For pNN50 the printed power is 82%, so only the confidence interval supports it. Cell 65 and the fig1bcd note generalise in the same way.
5. **Cell 65:** "rMSSD below 12 years is about twice the paper's". This is true of the prefactor, at 1 year. From the two fits the ratio is about 2.6 at 1 month and 1.5 at 12 years.
6. **Cell 4:** "The description counts 71 people under one year". No output prints the 71.

**Entry README**
1. "24-hour RR interval series of 147 healthy volunteers". Cell 3 gives 8.8 to 24.0 h, with 20 series under 20 h, and cell 6 shows two files are one recording.
2. The row for high-frequency-alpha-sensitive-to-m drops the claim's second sentence, on dispersion and decrease with age. That is the part that fails, so "Partially reproduced" appears against the part that holds. The row for weaker-fits-above-12 also drops its second sentence.
3. "about three minutes, most of it reading the files". Cell 1 shows reading ends at 67 s, and the cell timestamps give about 145 s in total.

**Attempt record notes**
1. **fig23:** "The 8 volunteers alone show no rise". From 30 years the slopes are positive for beta (0.059) and alpha2 (0.191), but not significant (cell 43). Cell 44's "no significant rise" is correct.
2. **fig1bcd:** with 32 comparison series "SDRR does not" fall. Its slope is -0.098 (p = 0.22), so it does not fall significantly.
3. **Blocked claims:** "the notebook shows the search". Cell 61 shows Europe PMC, DataCite, one request for the thesis and this archive's file list. It does not show the check of the paper or any wider PhysioNet search. The supplied paper text has no data statement, so I could not confirm that part.

I found no other unsupported sentence in the conclusions, Summary, README or notes.

**My round-1 reasons in the record.** They are faithful and close to my wording, with one omission that matters. For fig3b the record leaves out my synthetic test, in which the quadratic misplaced an asymmetric minimum (1.70 y for a true 1.0 y) and the joined lines did not (0.97 y). That evidence favours the joined lines. Cell 38 says "There is no good ground for preferring the joined lines here" without mentioning it. The grade can stand, because the joined lines' own range reaches 8.55 y, but the evidence should be stated.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 alpha1 readings | Resolved by the regrade, apart from the omission above. |
| B2 beta reading (c) | Resolved (cells 35 and 59). |
| B3 few adults | Resolved (cells 20 and 21), apart from the pNN50 wording. |
| B4 selective summary | Resolved, apart from the two cell 64 sentences above. |
| B5 missing variants | Resolved (cell 63). |
| B6 cut search | Resolved. I was wrong: eight volunteers are over 30, so the condition never applied and every cut was already covered. |
| B7 gap rule | Resolved (cells 12, 43 and 44). |
| B8 files 403 and 404 | Resolved. |
| B9 sample identity | Resolved in cell 4, contradicted in cell 65. |
| B10 vertex p-values | Resolved. |
| B11 rMSSD filters | Resolved. The difference is stated as unexplained. |
| B12 `minimum_grade` | Resolved. No grade changed. |
| C1 to C4 | Resolved by the new tables and distributions. |
| C5 literature search | Partly resolved (point 3.3). |
| C6 and C7, paper's figures and protocol file | Still not available to me. |

**What remains and bears on a conclusion**
1. **fig1a.** With the comparison series added, the slope over 12 years is -0.004 (cell 17). Under the claim's own criterion that would be partially reproduced. Cell 18 gives the number but not its consequence, unlike the conclusions for fig2 and fig4.
2. **fig23, age against source.**
   - All 13 passing recordings over 60 y come from nsr2db (cell 12). The record says age and source are not separated, but cell 44 and the Summary do not.
   - I refitted from 30 y with a separate level for each source. No exponent then rises significantly (beta p = 0.49, alpha1 p = 0.36, alpha2 p = 0.26). Age and source overlap heavily, so this test has little power, but the rise cannot be attributed to age.
   - The paper says half of its 41 were female. The 32 used are 20 female and 12 male, which is further evidence that they are a different set.
3. **shiogai-more-dispersed-and-steeper.** This claim needs only reference 35. Cell 61 finds that article in PubMed Central (PMC2853263) and checks only whether it has a supplement. Whether its tables or figures give usable values is not reported. The other blocked claims that use reference 35 also need reference 33.

**What remains without bearing on a tested conclusion:** the unsupported sentences in section 2, and whether the thesis (reference 34) tabulates values, since the request returned HTTP 403.

## 4. Critical findings

One finding is rated `critical`: **number 1**, files 403 and 404.

- **Shown by the outputs: yes.** It names the tag `finding-duplicate-recording`, which is cell 6. That cell prints identical series, equal SHA-256, and ages 13 and 5 with unknown sex for both. The count of 105,037 intervals is not in cell 6 but is in cell 11, for both files.
- **Rating: `critical` is right.** One recording is deposited as two people, and at least one age is wrong. Nothing in the files flags it; only comparing the files or their checksums reveals it. The effect here is small: no outcome changes, though rMSSD over 12 years goes from p = 0.049 to 0.068 when the recording is counted at 13.
- **Versions:** it gives no `versions` or `fixed_in`, so there is nothing to check.

**Other rated findings**
- **Number 2 (`major`):** supported by cells 5 and 3. I agree with the rating.
- **Number 3 (`major`):** cell 8 supports the numbers. I would rate it `minor`. The intervals under 200 ms are evident from the values and barely change rMSSD (36.6 against 36.7). The larger effect comes from jumps over 20%, which are not shown to be artifacts. The archive keeps nonsinus beats and joins segments, and both can produce such jumps.
- **Numbers 4 and 5 (`minor`):** supported by cell 3, and I agree. Their output tag, `sanity`, is shared by cells 3, 7, 10, 11 and 12, so it does not identify the cell.
