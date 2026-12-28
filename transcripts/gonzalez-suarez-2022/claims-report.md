I wrote `claims/gonzalez-suarez-2022.yaml`, and the quote checker passes it: 45 claims, 44 quotes, 18 statistical values, 0 problems. Nothing is committed.

**Text read**
- **Main text:** the PMC author manuscript (PMC9474608), with the Results, Discussion, STAR Methods and main figure legends.
- **Supplement:** the publisher's mmc1.pdf (legends of Figures S1 to S7), as extracted text. I did not open the supplement PDF.
- **Code:** github.com/ClarkLabCode/TimingModels at commit 100bb2f. It holds only the modelling: the lowpass and rise-time Barlow-Levick models, the circuit model, and averaged kernel files deconvolved at 200, 250 and 300 ms. There is no code for imaging analysis, and none for the pure-delay model.
- **Dataset:** titled "Drosophila visual neural responses to stochastic stimuli", with the paper's summary as its description.

**Claims**
- 45 claims. 44 have a quote; one (Figure S5M) is `inferred`, because the legend gives only what the experiment was for, not its result.
- 18 have statistics, 4 have expected values, and all 45 have a criterion.
- The claims cover the model predictions (Figures 1, 7, S1, S7), the kernel ordering and the effect of each ion-channel manipulation on kernels (Figures 2 to 4, S1 to S5), and the T4 tuning shifts (Figures 5, 6, S5, S6). They also cover the Discussion's comparison with the ~150 ms and 80 ms timings from electrophysiology.
- Shared methods are written out once in the opening comment: K (kernels), T (T4 tuning), S (statistics), M (circuit model) and B (Barlow-Levick models).

**Details left open, and the readings named**
- **Test name:** the legends say "Wilcoxon signed-rank tests across flies", but the groups are separate flies of unequal size, so a paired test can't be run. Readings: (a) rank-sum (Mann-Whitney), the main one; (b) signed-rank against the control median.
- **Which T4 measures were tested:** the significance stars in Figures 5 and 6 can't be seen. Readings: (a) per-fly center of mass; (b) normalized response at 128, 256 and 512 °/s.
- **Kernel extraction:**
  - Kernel length: 1 s or 2 s.
  - Aligning ~13 Hz imaging with the 30 Hz stimulus: interpolate responses, or use each frame's stimulus history.
  - Half-fall time: timed from lag 0 or from the peak, at frame resolution or interpolated.
  - ROI-selection threshold: cited to an earlier paper and not given.
- **Deconvolution:** the Methods' recurrence with α = 0.8 is the main reading; the code's Fourier-space division (or its pre-deconvolved kernel file) is a variant.
- **ESI and DSI formulas** (cited to earlier papers): computed on mean or on peak edge responses.
- **Combining T4 layers:** average the two layer curves, or pool ROIs.
- **Measure of kernel speed** for the Mi1/Tm3/Mi4 ordering and the "effect size" of the Figure S2 screen: half-rise, peak or half-fall time.
- **"Mean peak" dF/F in Figure S6:** the peak of the mean curve, or the mean of each fly's peak.
- **Model ND/PD ratio:** ratio of maxima, or ratio of means.
- **"Near zero" ND responses:** the bound is taken from the paper's own statement that a model ND response of about 1/4 of PD is larger than the measured ones.
- **Barlow-Levick weight A:** the Methods give 6 for Figure 1; the code uses 2. A = 6 is the main reading and A = 2 a variant.
- **Pure-delay model:** whether the moving point is periodic or isolated. Both are run.
- **Two parameters taken from the code** because the Methods give no values: reversal potentials +60 and −30, and deconvolution constants 200, 250 and 300 ms.

**Missing**
- No PDF of the main text, so Figures 1 to 7 could not be looked at. Which panels and velocities are significant in Figures 3 to 6 is unknown, and the criteria allow for it. The Methods and supplement are present, so I did not stop.
- No imaging-analysis code is linked.
- The paper's fly counts disagree between figures in several places (for example, the Mi1/+ T4 control is 36 flies in Figure 5D and 43 in Figure S5F). These are listed in the opening comment.
