I wrote `claims/li-2021.yaml`. The checker reports 47 claims, 47 quotes, 169 statistical values and 0 problems. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC8213405, open-access JATS): Results, Discussion, Methods, the Key Resources Table, and the legends of Figures 1 to 6 and all 14 figure supplements. eLife has no separate supplementary text, so nothing the results rest on is missing. No PDF was supplied, so I did not see the figures.

**Code.** The only linked repository is the photometry software (ganenlife1980/MultiFiberPhotometry__MetLab, commit e89f3a6). It is a MATLAB program shipped as encrypted `.p` files, so its source can't be read and it settles no method detail.

**Claims.**
- **Count:** 47 claims, all with quotes. 41 have statistics, 47 have criteria and 26 have expected values.
- **Coverage:** the optogenetic, chemogenetic, photometry, metergoline, 8-OH-DPAT and MDL 100907 experiments, plus the histology and slice-recording checks. Every claim is `data: dataset`; the Dryad deposit is the per-figure source data.
- **Expected values:** the text prints no group means, so the expected values are the reported t and F statistics, with a tolerance of 10% of the printed value. Three histology claims use the paper's percentage lower bounds instead.

**Details the paper leaves open, with the readings named:**
- **Comparison group (Fig 1H, 2D):** the legends say "CHR2 vs eNPHR3.0" and "CHR2 vs CTR", but the panel titles say eNpHR3.0 and control. Readings: G1, eNpHR against mCherry control, which the panel titles and Methods support; G2, eNpHR against ChR2, as the Fig 1H legend says.
- **Three-chamber light off and on values:** the session runs OFF-ON-OFF-ON, and the paper doesn't say how one off and one on value are formed. Readings: E1, times summed over both epochs before the ratio; E2, the mean of the two epochs' ratios; E3, the first pair of epochs only.
- **Fig 6 design:** the ANOVA degrees of freedom fit four independent groups, but the supplement 1 difference t-tests need each animal tested with both saline and CNO. Readings: A1, between-subjects; A2, saline and CNO within animals. How the differences are formed follows: D1, per animal; D2, by row order, recorded as an assumption.
- **Photometry windows ("2/8 s"):** W1, 2 s before and 8 s after; W2, a window set by bout length; W3, the per-animal values the dataset holds, if any.
- **Tails of the end-of-bout photometry tests (Fig 4—S2, Fig 5—S1):** the legends say two-tailed, but the printed t and p pairs match one-tailed p. Both readings are named. The onset tests and the opto t-tests match two-tailed p, so I fixed those from the paper's own numbers.
- **Colocalisation rates:** C1, cells pooled across animals; C2, the mean of per-animal rates.
- **Sample-size mismatches:** Fig 2—S2 prints male df that fit n = 7, and Fig 5—S2 prints F(1, 8) though the legend says N = 6 per group. Readings: N1, fewer animals were analysed; N2, the df are misprinted.

**Apparent errors in the paper, recorded and kept out of the expected values:**
- Fig 1—S4B: the female t and p are copied from panel C and conflict with its Bayes factor.
- Fig 4G2: the male t equals the female t, but the p differs.
- Fig 4I2: the running statistics repeat the selfgrooming ones.
- Fig 1L: the female post hoc values repeat the male ones.
- Fig 1—S5: the female chasing tests print t(14) for a paired test of 8 animals.
- Fig 3: the interaction degrees of freedom are printed as (1, df) though three groups give 2.
- Fig 2—S1A: the female chasing test is significant (p = 0.028) although the text calls the activation result null. The claim records this as printed.

**Missing for some claims.** Four claims rest only on representative images or traces with no count or test: CTB labelling, the light responses in Fig 1E–F, the Gq/CNO trace in Fig 3D, and the bound-only histology rates. Their criteria say they can't be tested unless the dataset holds those recordings or counts.
