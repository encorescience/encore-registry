**Verifier report, round 1: doi:10.1371/journal.pone.0255894 on PHYSIONET:rr-interval-healthy-subjects 1.0.0**

The claims file has 30 claims, 13 on the dataset and 17 with inputs. The notebook tests 14 and treats 16 as blocked.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1a-rr-monotonic | reproduced | Cell 15: the slope up to 12 y is 0.123 (p = 3e-39), and 0.114 under strict < 12. Above 12 it is positive, 0.072 (p = 0.27, n = 15), and the criterion says that p does not decide. With the PhysioNet series added it is flat (-0.004). |
| fig1bcd-change-at-12 | partially_reproduced | Cell 17: all three indices rise, then fall. Above 12 only rMSSD is significant (p = 0.049); SDRR has p = 0.14 and pNN50 p = 0.085 (n = 15). With 403/404 at 13 y none is significant, and the grade is still partial. |
| eq5-rmssd-below-12 | partially_reproduced | Cell 19: 36.7 x^0.236 (36.3 x^0.221 under O1 b), p < 1e-10. The slope is positive, but both values are outside 18.6 ± 1.86 and 0.34 ± 0.034. The prefactor is about twice the paper's. |
| eq6-pnn50-below-12 | reproduced | Cell 21: 0.0374 x^0.821 (O1 a) and 0.0368 x^0.802 (O1 b), p < 1e-20. All values are within 0.037 ± 0.0037 and 0.78 ± 0.078. |
| gender-independent-below-12 | reproduced | Cell 23, O4 (a): p = 0.85, 0.87, 0.90, and 0.59, 0.86, 0.92 under O1 (b). The product variant gives p = 0.024 for SDRR under strict < 12, but the criterion does not judge on it. The 95% interval for pNN50 is wide (ratio 0.69 to 1.39). |
| fig2-beta-minimum-near-one-year | reproduced | Cell 27, O5 (a): joined-line vertex 0.81 y, slopes -0.176 and +0.115, both significant. Quadratic vertex 1.24 y, p = 1e-5. O5 (b) agrees. O5 (c) is partial under joined lines (vertex 2.17 y) and reproduced under the quadratic. |
| fig3b-alpha1-minimum-near-one-year | partially_reproduced | Cell 29: the two O8 readings disagree. Joined lines pass (vertex 1.75 y, interval 0.97 to 8.5). The quadratic has a significant minimum at 3.6 y, outside 0.5 to 2. The minimum is real, but its position is poorly determined. |
| fig3c-alpha2-minimum-near-one-year | reproduced | Cell 31: vertex 0.72 y (interval 0.51 to 0.94) and quadratic vertex 0.89 y, all p < 1e-6. This holds in every sample and scale variant. |
| fig23-rise-in-old-age | partially_reproduced | Cell 33, O9 (a), from 30 y: beta p = 0.008 and alpha2 p = 0.005 rise, alpha1 does not (p = 0.095). From 40 y only beta is significant (alpha2 p = 0.068). O9 (b) gives the same grade. |
| fig3a-alpha0-dispersed | reproduced | Cell 35: sd of alpha0 is 0.191, against 0.125 and 0.079. About the quadratic it is 0.163, against 0.113 and 0.068. |
| alpha-beta-gender-independent | reproduced | Cell 37: p = 0.42 for beta (a) and 0.66 for alpha2. No variant is below 0.05. |
| high-frequency-alpha-sensitive-to-m | partially_reproduced | Cell 39: part (i) holds (median change 0.126 and 0.058, against 0.031). Part (ii) holds for alpha1 but fails for alpha0, whose residual sd falls (0.188 to 0.162) and whose slope becomes more positive (0.038 to 0.143). |
| alpha2-correlates-best-with-beta | reproduced | Cell 41: R = 0.84 for alpha2, against 0.60 and 0.36. It is highest under every beta reading and sample. |
| fig4-q-deviates-at-young-ages | reproduced | Cell 43, O5 (a): 92.1% of people over 5 y are in the band. At 5 y or less the mean q is 1.18 (p = 4e-29), and the median deviation is 0.176 against 0.063. O5 (b) agrees. O5 (c) is partial (81.6% in the band). |
| eq3-rr-power-law, rr-law-unchanged-through-life, rr-gender-independent | blocked (data_missing) | They pool values from references 2, 33 and 34. |
| eq4-sdrr-below-12, eq4-sdrr-above-12, eq5-rmssd-above-12, eq6-pnn50-above-12 | blocked (data_missing) | Same pool, or reference 33 at least. |
| sdrr-threshold-12, table8-two-laws-beat-quadratic, weaker-fits-above-12, fig1-agreement-with-literature | blocked (data_missing) | Same. |
| table9-gender-sdrr-above-12, table9-gender-rmssd-above-12, table9-gender-pnn50-above-12 | blocked (data_missing) | They need reference 33, with or without 35. |
| fig23-agreement-with-pikkujamsa, shiogai-more-dispersed-and-steeper | blocked (data_missing) | They need the values of reference 34 and of reference 35. |

**Archive check for the blocked claims.** I read version 1.0.0's `SHA256SUMS.txt`, whose hash matches the pinned one, and the project page. The archive holds 147 series, `patient-info.csv` and a licence, and no literature values. The page only cites the earlier studies. No blocked claim can be decided from it. The volunteer-only and PhysioNet-added variants can be run, and cell 45 runs some of them.

**Chance level.** The paper states none for any selection.

## B. Problems

1. [affects a conclusion] **Cell 29, alpha1.** The two O8 readings give different grades, so an unqualified "reproduced" would be wrong. In my synthetic test with a true vertex at 1.0 y and unequal slopes, `quadratic` put it at 1.70 y and `vertex_lines` at 0.97 y. The quadratic's position is therefore biased for asymmetric curves. That favours the joined lines, but their interval still reaches 8.5 y.
2. [affects a conclusion] **Cells 27 and 43, O5 (c).** The per-person beta range lowers fig2 (joined lines) and fig4 to partial. With the PhysioNet series added, the joined-line grade for beta (c) is not_reproduced (vertex 50.6 y). The conclusions need to say they rest on O5 (a) and (b).
3. [affects a conclusion] **Cells 10 and 17, few adults.** The claims file expects about 23 volunteers over 12, and the main sample has 15. The non-significant SDRR and pNN50 slopes may reflect low power and are not evidence against the change.
4. [does not affect a conclusion] **Cell 46, selective summary.** It omits results from cell 45 that bear on blocked claims:
   - Volunteers alone over 12 give SDRR 291 x^-0.200, almost exactly Eq 4, though p = 0.14. Only the pooled 204 x^-0.098 is quoted, as "outside".
   - With the PhysioNet series, separate lines fit mean RR better than one line (p = 2e-4), which goes against rr-law-unchanged-through-life.
   - SDRR over 12 differs by gender in the volunteers (ratio 1.38, p = 0.002, n = 12).
   - The best SDRR cut by mean R is 29 y once the PhysioNet series are added. Only the volunteers' 6 and 13 are quoted.
5. [does not affect a conclusion] **Cell 45, incomplete variants.** The claims file asks for the same analysis on the volunteers alone for every with_inputs claim. These are missing:
   - per-gender power laws over 12 y, and their R
   - ANCOVA model O4 (b)
   - strict < 12 for the pooled-type fits
   - reading (b), the pooled MSE, for Table 8. From the printed SSE I get lower MSE for two laws in all three indices (SDRR 0.0098 against 0.0109, rMSSD 0.0340 against 0.0373, pNN50 0.164 against 0.185).
6. [does not affect a conclusion] **Cell 45, cut search.** Cuts leaving four or fewer people above are skipped (`len(b) > 4`), so the volunteers' search does not cover the full 5 to 30 y. This is not stated.
7. [does not affect a conclusion] **`_load_beats`, 3 s gap rule.** It is stated as an assumption, but it comes from a clinical pause criterion and no other threshold was tried. It passes 32 of 72 recordings, with 13 over 60 y against the paper's 22, so O9 (a) does not recover the paper's 41. The fig23 grade is the same under O9 (b).
8. [does not affect a conclusion] **Cells 6 and 10, files 403 and 404.** Dropping this duplicated recording departs from "every series available" (O2). It is stated, reasonable, and rerun at both ages with no change of grade. The scale-factor ANCOVA and cells 23, 33, 35 and 39 were not rerun, but both rows have unknown sex, so the gender tests cannot change.
9. [does not affect a conclusion] **Cell 4, sample identity.** The deposit has 14 people aged 0.67 to 1 y where the paper has 12. It is therefore not a plain subset of the paper's 154 with the same ages. The notebook prints this but does not say it. Nine series lack an age and nine table rows lack a series, which I confirmed from the archive's file list and `patient-info.csv`.
10. [does not affect a conclusion] **`vertex_lines`, p-values.** The slope p-values treat the searched vertex as fixed, so they are somewhat too small. The beta and alpha2 margins are large; alpha1's later slope (p = 0.006) is less secure.
11. [does not affect a conclusion] **Cell 8, rMSSD.** The jump filters are the author's own exploration and are not used for the grade. None recovers the paper's prefactor (lowest 22.6), so the twofold difference is unexplained. pNN50 comes from the same differences and does match.
12. [does not affect a conclusion] **`minimum_grade`.** It grades a minimum as partial even when both significance and position fail, while the criterion allows only one failure. No printed row in cells 27, 29 or 31 has both failing.

**Code checks.**
- `fluctuation` equals a brute-force DFA for m = 1 and 2.
- Noise with known beta of 0, 1 and 1.5 gave beta 0.00, 1.02, 1.56 and alpha2 0.50, 1.00, 1.25.
- `power_law` recovered a noiseless law, `time_domain` matched the definitions, and `ancova` had a 4.6% false-positive rate under the null.
- Units are correct. There is no training or test split, so leakage does not arise.
- I found no hard-coded results.

**Claims file against the paper.** I found no misreading that changes a test. Its figure of about 23 volunteers over 12 is right for the paper's Table 2 but not for the deposit.

## C. What I could not check

1. **Per-person values.** I did not download the series, so I relied on the printed fits. A printed table of age, sex and every index per person would let me recompute all the fits.
2. **O5 (c) upper limits.** `beta_c_upper` is computed but never printed. Its distribution would show whether the search sits at its limits of 0.01 or 0.1 per beat.
3. **Beta fit quality.** `beta_a_r` is also computed but never printed. Its range would show whether a single power law fits each person.
4. **Which PhysioNet recordings pass.** A list with `gap_pct`, `longest_s`, age and sex, plus the pass count at other gap thresholds, would let me judge O9 (a).
5. **Availability of the literature values.** The notebook says they "were not found as data" but shows no search. The archive page links reference 34 as an open PDF. I did not check whether it or the other sources contain values or plots that could be digitised. A search record would settle this.
6. **Figures.** Only the paper's text is supplied, so I could not check what the claims file takes from Figures 1 to 4, such as the 0.8 to 1.2 band and where the drawn segments turn.
7. **Protocol.** `docs/protocol.md` and `docs/archives/` were not in my materials. I applied the claims file's own rules, and where readings disagreed without a stated priority (alpha1) I graded partial.
