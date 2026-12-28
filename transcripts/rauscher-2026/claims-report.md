I've written `claims/rauscher-2026.yaml`. The quote checker reports 28 claims, 25 quotes, 11 statistical values, 0 problems. I made no commit.

**Text read.** The author manuscript from PubMed Central (PMC13196791): main text, Methods, the main figure legends and the Extended Data 1–10 legends. I also read the Supplementary Information PDF (Supplementary Fig. 1, the two movie legends, Supplementary Tables 1 and 2). There was no PDF of the main article, so I saw no figures and took no number from one.

**Code read.** NIL-NeuroScience/Neuromodulation at commit d7e38e8. The code settles several details the Methods leave out:
- the filter is a 6th-order Butterworth run forward and backward;
- the sliding windows step every 3 s (Fig. 1g) and every 6 s (Fig. 3);
- performance is averaged over the right-hemisphere standard field of view;
- the order of the 12 behaviour correlations printed in Extended Data Fig. 2c;
- the mixed-effects model is `Data ~ Group + (1|Mouse)`;
- KS p-values are MATLAB `kstest2`'s approximation. The blocker test's p = 0.033 with 3 mice per group only comes out this way; an exact test gives 0.1.

**Claims.**
- **Counts:** 28 claims. 25 have quotes; 3 are `inferred` (the session counts, the Fig. 2c lags and the Extended Data Fig. 2j value).
- **Statistics:** 15 claims carry statistics: Wilcoxon signed-rank, two-sample Kolmogorov-Smirnov and linear mixed-effects tests, all as bounds except p = 0.033.
- **Criteria:** every claim has a criterion. All expected values use the paper's SEM as tolerance, or 10% where no SEM is given.

**Details the paper leaves open, and the readings named:**
- **Which runs are used:** every run in the dandiset, or the per-figure counts in Supplementary Table 2. The Methods drop runs with "little fluctuations in pupil diameter" but give no threshold, and the code drops none.
- **NE value per sliding window:** the mean over the window (Methods, the main reading) or the code's 3-s or 6-s moving mean at the window centre (a variant).
- **Fig. 1h "anterior dorsal cortex":** read as MOs or MOp.
- **"NE very similar across FOV":** no threshold in the paper. I chose mean inter-region r ≥ 0.8, or every r ≥ 0.7; these are mine, not the paper's.
- **"Consistently" positive or negative weights:** every mouse's mean has the right sign, or every pixel of the average map does.
- **Weights against Fig. 1 performance maps:** correlation across pixels or across the 12 region means.
- **IRF_NE sign:** the code makes it negative by construction (`[hrf1, -hrf2]`), so the test is the sign of the fitted regression weights.
- **"No undershoot" and "slow kinetics" after the blocker:** no value below zero, or a dip under 5% of the peak; and a later time to peak. These thresholds are mine.
- **2-photon vessel threshold:** not given; Otsu's threshold or the ROI's mean intensity.
- **"Peaking around 0.02 Hz":** from Extended Data Fig. 8d or Fig. 8c.
- **NE-cohort session count:** 114 (Supplementary Table 2) or 123 (figure legends).
- **Example-mouse run counts:** 36 against 31 for Fig. 1g, and 10 against 9 for Fig. 3d; both are reported.

**What a claim needed and the paper lacks:**
- **Main figures:** without them I can't tell which bars in Fig. 1f, Fig. 2k and Extended Data Figs. 3q and 5o carry significance stars, or which region pairs in Fig. 3g,h are marked significant. The criteria report the test results instead of matching the marks.
- **Blocker code:** the script that produces the blocker experiment's data is not in the repository.
- **The ACh claim from the Discussion:** the paper never fits a model with ACh. That claim is judged on the ACh–Ca2+ collinearity claim, with an ACh model shown as an uncounted variant.
