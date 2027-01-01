# Verifier report, round 1: doi:10.1162/netn_a_00454 on ds004100 v1.1.3

**Blinding failed.** Cell 63 still holds the author's outcome table and discussion, and cells 23–60 print an `OUTCOME` line per claim. I decided each claim from the printed Bayes factors (BFs) and the criteria, but I had seen those outcomes. `docs/protocol.md`, `docs/archives/` and the attempt record were not among the materials.

My outcomes use the claims file's main reading, (a) for O1–O4, and the claim's own seed. Signs are + for SOZ higher and − for SOZ lower. "1b" means reading (b) of O1, and so on.

## A. Outcomes

The claims file has 35 claims. I find 14 reproduced, 6 partially reproduced, 15 not reproduced and none blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig3a-sink-five-measures | not_reproduced | ANM 142+ and DI 4e6+ hold; DTF and PDCOH 2.22−, DCOH 0.32− (cell 23). All five hold under 1b, so this rests on O1. |
| fig3a-cds-opposite | reproduced | CDS 77.1− and no other measure is lower, in all readings and seeds (cell 24). The sign flips without the 1/\|value\| conversion (184+). |
| fig3a-seven-insufficient | not_reproduced | SGC 380+ and LMFIT 4.1e3+ (cell 25). LMFIT exceeds 10 in every reading. |
| fig3b-source-anm-sgc | partially_reproduced | ANM 2.9e3+, SGC 0.375+ (cell 26). Under 1b both hold (SGC 8e11+). |
| fig3b-eleven-insufficient | not_reproduced | RECI 228+, DCOH 33.6+ and LMFIT 1.2e4+ (cell 27). RECI and LMFIT exceed 10 in every reading. |
| fig3-anm-supports-both | partially_reproduced | ANM supports both hypotheses, but so does LMFIT, in every reading and seed (cell 28). |
| figs1-engel-groups-similar | reproduced | Same sign for 8 of 8 effects and no contradictions (cell 29). In both groups DTF, DCOH and PDCOH share the sign opposite to the paper's. |
| figs2-in-strength-stable | not_reproduced | Only DI has BF > 10 in all three epochs, and three of six directions hold (cell 30). Partial under 1b. |
| figs2-out-strength-stable | not_reproduced | SGC 1.98+, 0.405−, 0.549+ (cell 31). Reproduced under 1b. |
| figs3-interictal-out-strength | not_reproduced | Only ANM of the three named effects holds; CDS 1.88−, SGC 0.20+ (cell 32). Partial under 1b. |
| figs3-ictal-in-strength | reproduced | CDS 25.4− is the only lower measure; ANM 1e4+ (cell 33). RECI, SGC and LMFIT are also higher, unlike Figure S3, but the criterion allows that. |
| fig4a-cross-patient-correlation | partially_reproduced | 10 positive where the paper has 8; 5 at p < 0.01; no negative one at p < 0.01 (cell 34). |
| fig4b-within-patient-correlation | reproduced | 9 positive by the mean r, 8 by the median (cell 35). Fragile: partial under 1b, at seed +3000, and with at least 3 contacts (8 and 8). |
| fig4b-negative-frequency-domain | not_reproduced | IGCI, not a frequency-domain measure, is negative by median and by mean (cell 36). |
| fig5a-first-passage-time | not_reproduced | Only ANM and DI of five hold, and CDS is opposite at 75.9− (cell 37). Under 1b all five hold, but CDS still fails it. |
| fig5a-eccentricity | not_reproduced | None of the five is higher, and ANM is 51.3− (cell 38). All five hold under 1b+2b, so this rests on O1 and O2. |
| fig5a-clustering-coefficient | reproduced | ANM 5.1e3+, DI 4e4+, DCOH 3e4+, CDS 70.3− (cell 39). |
| fig5a-betweenness | not_reproduced | RECI and LMFIT hold; ANM 5.46+ and CDS 6.31− fall short (cell 40). Unstable: two of five seeds reproduce it and one is partial. |
| fig5b-eccentricity | not_reproduced | None of the five is higher (cell 41). At most two hold under any reading. |
| fig5b-betweenness | partially_reproduced | RECI, DCOH and SGC hold; IGCI is only 2.57− (cell 42). Not reproduced under 2b. |
| fig5b-passage-clustering-inconsistent | partially_reproduced | Counts are 4 up and 2 down (passage time) and 5 up and 1 down (clustering), not 2 and 1 (cell 43). |
| fig6a-interictal-above-chance | reproduced | Median AUC 0.685 against chance 0.501, BF 7.9e19 (cell 46). Folds split by contact still give 2.1e16. |
| fig6a-ictal-above-chance | reproduced | Median AUC 0.669 against 0.498, BF 5.2e18 (cell 47). Folds by contact give 4.8e16. |
| fig6a-patient-range | reproduced | 0.468–0.909 interictal and 0.471–0.922 ictal (cell 48). The upper end is only just met. |
| fig6a-interictal-as-good-as-ictal | reproduced | Both periods are above chance, BF between them is 0.21, and medians are 0.685 and 0.669 (cell 49). |
| figs4-no-demographic-effects | reproduced | Largest BF is 9.8, ictal region (cell 50). Fragile: 390 from class scores and 21 per recording. |
| figs5-epochs-above-chance | reproduced | 21 of 21 sets are above chance and 19 of 21 medians are within 10% (cell 51). Class scores match only 7 medians, which is partial. |
| figs5-interictal-epochs-equal | reproduced | All six BFs are at most 0.29 (cell 52). |
| figs5-ictal-early-higher | not_reproduced | No recording has BF > 10; the largest is 0.32, or 0.35 paired (cell 53). |
| fig6-separate-windows-better | reproduced | All 6 and all 15 window medians exceed the pooled 0.685 and 0.669 (cell 54). Partial with class scores (4 of 6 interictal). |
| fig6b-eccentricity-highest | not_reproduced | BF 0.42 against passage time and 0.06 against clustering; out and in strength rank above it (cell 55). |
| fig6b-betweenness-lowest | reproduced | Lower than all five others with BF > 1e42 (cell 56). |
| fig6b-measures-di-anm | not_reproduced | DI and ANM each beat only two measures, the top two are LMFIT and DCOH, and SGC is below only two (cell 57). |
| fig6c-metrics-ictal | partially_reproduced | Betweenness is lowest, but in strength is highest (cell 58). |
| fig6c-measures-ictal | not_reproduced | The top two are LMFIT and SGC; DI beats none (cell 59). |

The paper's stated chance level is 0.5, and the notebook's shuffled medians (0.494–0.503) match it.

## B. Problems

1. **[affects a conclusion] Outcomes depend on O1 and O2 (cells 23, 26, 30–32, 35, 38, 42).**
   - Changing O1 and/or O2 changes the outcome of eight claims.
   - Cell 62 shows 1b+2b matching the paper on 97 of 130 entries, against 73 for the main reading, and on all 13 measures for interictal eccentricity.
   - Those "not reproduced" results should be worded as holding under the claims file's main reading, not as evidence against the paper.
2. **[affects a conclusion] Betweenness is decided by one seed (cell 40).** Five seeds give two reproduced, one partial and two not reproduced.
3. **[affects a conclusion] Joint readings were not run for the classifier (cell 44).** Only single-letter readings were run. The combination 1b+2b, which best matches the paper, was not. It bears most on fig6b-eccentricity-highest and fig6c-metrics-ictal. Neither 1b nor 2b alone puts eccentricity first.
4. **[affects a conclusion] Class scores as an open reading (cells 50, 51, 54, 60).**
   - The claims file lists class scores as reading (d).
   - Under (d), figs4 becomes not reproduced, and figs5-epochs and fig6-separate-windows become partial.
   - The text prints this, but cell 60's "readings_that_differ" column leaves it out.
5. **[does not affect a conclusion] Leakage in the pooled classifier (`forest._cv`, cell 44).**
   - Epochs of one contact fall in both training and test folds, and labels are shuffled by row.
   - In my simulation with random contact labels and stable contact features, this gave AUC 0.98 against a shuffled 0.50. Folds by contact gave 0.50.
   - The pooled null is therefore invalid. The conclusion stands on the folds-by-contact variant.
6. **[does not affect a conclusion] Spacing differs by group (`contact_table`).** Non-SOZ contacts are at least 10 mm apart. SOZ contacts are exempt, with a median nearest neighbour of about 5.8 mm in the archive's coordinates. Distance-dependent coupling could raise SOZ strength. This is the paper's design, but the notebook does not mention it.
7. **[does not affect a conclusion] Data exclusions lack a sensitivity check (cells 5, 13).** HUP111 run 4 was dropped with good reason. The one-signal pairs in HUP133 and HUP144 were kept, where 1/error for LMFIT becomes extreme. Neither choice was tested the other way.
8. **[does not affect a conclusion] Filter edge (`load_epochs`).** The first interictal epoch starts at the file edge, with zero padding. In my test a 1000 µV offset left ringing of about 13 µV SD in that epoch. The authors' code also cuts at the file start.
9. **[does not affect a conclusion] A named variant was skipped (cell 63).** PySpi's "kernel" estimator for CCE and DI was not run because of cost. This is stated.
10. **[does not affect a conclusion] Few repeats.** Ten runs and ten shuffles per patient were used where the Methods give 1,000. This is stated and allowed.
11. **[does not affect a conclusion] Some measures cannot tell in from out.** IGCI, GD and PSI have identical in and out strength after the absolute value (cells 23, 32), and DTF equals PDCOH. They are not independent tests of direction. Only the DTF and PDCOH identity is stated.

**Places where the claims file is wrong or incomplete**

12. **[does not affect a conclusion] figs4.** It says the code's dropped positions leave an insular patient in. In the archive's `participants.tsv` the second insular patient is HUP158, who is not among the 55. The code's five positions are exactly the five other-target patients, as cell 50 shows.
13. **[affects a conclusion] O1.** It omits that `Pap_method_visulisation.m` labels the columns of the untransposed PDCOH matrix "From" and the rows "To". The authors therefore knew that orientation. Whether they transposed before BCT is still unknown.

**Checks that passed**
- The t-test BF matches an independent integration.
- Eccentricity, passage time, betweenness and strengths match reference code. LMFIT, RECI and DI match direct computation.
- The forest matches scikit-learn: AUC 0.687 against 0.693, standard error 0.008.
- ANOVA Monte Carlo error is about 1%, and its prior scale matches bayesFactor's default.
- No good SOZ contact lacks coordinates.
- The archive holds 319 EDF files, 208 of them ictal, as the notebook says.
- I found no hard-coded result. The paper's Figure S5 medians are typed in for comparison only.

**Blocked claims.** The notebook treats none as blocked, so there was nothing to check in the archive.

## C. What I could not check

- **Agreement with PySpi, cdt and spectral_connectivity.** `pairwise.py` says this was checked but not run in the notebook. I did not verify ANM, CDS, IGCI, GD, PSI or the spectral measures against the packages. A table of maximum differences on one real epoch would settle it.
- **Classifier claims under 1b+2b,** and with lengths as weights for eccentricity only. Contribution medians and BFs for those runs are needed.
- **Stability of betweenness.** The BF from patient values averaged over all 50 draws would help.
- **Effect of the kept duplicates and the dropped run.** BF tables without HUP133 and HUP144, and with HUP111 run 4, are needed.
- **Size of the filter-edge effect.** The per-contact offset at 0 s in interictal files would show it.
- **The paper's printed values in Figures 3–6.** The main article PDF was not supplied, so the claims file's gaps there remain.
