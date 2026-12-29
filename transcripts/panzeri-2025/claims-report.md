I've written `claims/panzeri-2025.yaml` with 45 claims. The quote checker passes with 0 problems (all 45 quotes, 86 statistical values found in the text). Nothing is committed.

**What I read**
- **Paper:** the bioRxiv preprint doi:10.1101/2025.11.24.690099 (posted 26 Nov 2025), full text from the HTML: Results, figure legends, Discussion and Methods.
- **Supplement:** `supp-media-1.pdf` (Tables S1 and S2, legends for Figures S1 to S5).
- **Code:** github.com/Wahl-lab/Panzeri_ContralesionalStroke at commit `1b598239495f3696f8d0725e50c3c82e24610eb0`. It holds the DataJoint preprocessing, the ridge model code and the figure notebooks.

**Claims**
- All 45 have quotes; none needed `inferred`.
- 21 have statistics, 26 have expected values, and all 45 have criteria.
- They cover Figures 1 to 6 and S1 to S5. All are `data: dataset`; whether the dataset holds the MRI, histology and pose estimates is for the author to find.

**Details the paper leaves open, with the readings named**
- **Reward rate:** the Methods give % rewarded trials divided by session seconds; the code counts rewarded grasps divided by the end time of the last trial.
- **Figure 1F to 1H models:** the R formula is an image missing from the text, and the code for these panels is not in the repository. For per-grasp features I used the code's support-limb form, `y ~ p*g + (1|mouse_id/d)` with Bonferroni within each phase. For per-session measures that day term cannot be fitted, so the readings are `(1|mouse_id)` on raw values with the pre-stroke phase included, or on values relative to the pre-stroke baseline. The code's no-interaction model is a variant.
- **Activity and behaviour correlations (Fig 2F, 4D to 4F):** behaviour taken raw, as the code does, or relative to the pre-stroke baseline, as the Fig 2F legend says.
- **Fig 1I outcome:** reward rate, as the text and legend say, or % performance restricted to sessions above 5%, as the code does.
- **Contrast labels that disagree with Table S1:** in Fig 1H finger bend, Fig 2D late ipsilesional M1 and Fig 4B, the main text and Table S1 name different group pairs for the same p-value. Both pairs are readings.
- **Table S1 row labels:** they are shifted by one panel letter from the figures, so I matched rows by order and content. That is how the Fig 1H rotation effect was placed in the late phase.
- **Fig 1F late Rehab minus Stroke:** the printed interval [0.012, 0.017] does not contain the estimate 0.031. I treated it as a misprint and set the tolerance from the lower bound. Table S1 also gives p < 0.001 for late Sham vs Rehab, where the main text gives p = 1.
- **Matched-movement analysis:** the Methods use five feature time series; the code uses keypoint coordinates. The Methods are followed and the code is a variant.
- **Grasp features:** the Methods name DeepLabCut; the Fig 1 code reads a SLEAP-based table.
- **Vague terms:** "dominant" and "substantially" (Fig 3B), "all sensorimotor and premotor areas" (Fig 2E) and "motor outcome" (Fig 5C) have no definition in the paper. The thresholds and readings I fixed for them are marked as my own in the criteria.
- **Histology:** whether counts are summed or averaged over sections is not stated, so both are computed. The printed SEMs of "± 0.0" mean those claims use the default 10% tolerance.
- **Mouse selection:** the code restricts Figures 2 to 4 to database mouse IDs above 40. The paper's 21 mice are used.

**Missing from the paper**
- The Methods equations and the R model formula are images that the text does not include, and the main-text PDF is not under `paper/`.
- The code has no cells for the Fig 1F to 1H group comparisons, nor for the Kruskal-Wallis, ANOVA and correlation tests of Figures 5 and 6.
- No test statistics are reported for the histology results, and Figures 5C, 5R and 5S to 5U give no correlation values in the text.
