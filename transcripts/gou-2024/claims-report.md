I wrote `claims/gou-2024.yaml` with 41 claims. The quote checker passes: 41 claims, 41 quotes, 23 statistical values, 0 problems. Nothing was committed.

**What I read:** the PubMed Central author manuscript (PMC11834764): main text, STAR Methods, figure legends, and the Supplemental Information legends for Figs S1 to S7. The supplement PDF also contains the version of record. I opened its figure pages only to read significance marks, sparsity-index keys and the shaded analysis windows.

**Code:** none could be read. The GitHub repo (ClarkLabCode/SparsityLNL) returned 404, and the Dryad deposit (doi:10.5061/dryad.t1g1jwtbs) needs a login to download. Every method comes from the paper alone, and the opening comment records this.

**Counts:**
- All 41 claims have a quote and a criterion; none needed `inferred`.
- 16 claims carry statistics. All are Wilcoxon signed-rank tests across flies, read from the stars in the figures, since the text prints no exact p-values.
- 1 claim has expected values: the stimulus sparsity indices 0.82 and 0.71.
- 3 claims are `data: elsewhere`: the natural-scene analysis (an outside database, Meyer et al., ref 49, with no archive given) and the LN and LNL model simulations.

**Details the paper leaves open, with the readings named.** The opening comment gathers the shared methods as M1 to M8, and each criterion cites them.
- **ROI selection:** the moving-bar threshold is not given, so the author uses the dataset's ROIs or states the threshold chosen. The probe-correlation cutoff is "between 0.2 and 0.3", so 0.2, 0.25 and 0.3.
- **Filter regression timing:** (a) responses interpolated to the 30 Hz stimulus frames, or (b) stimulus history taken at each imaging frame. For moving bars, the stimulus time base is either 180 Hz frames or 12 bars per second.
- **"Baseline-subtracted":** (a) minus the mean before the flash, or (b) minus the epoch mean.
- **Shape-index lobes:** (a) lobes bounded by zero crossings, or (b) total positive area against total negative area.
- **Normalizing for the window test:** by the signed first peak or by its absolute value.
- **Analysis windows** (Figs S4, S6B, S7C/D, 5D regions, 7G): shown only as shading. I give approximate bounds read from the figures, and the author also reports results with each bound shifted by 0.05 s.
- **ArcLight filters:** the paper cites a higher-resolution method (ref 73) without describing it, so (a) per-ROI line-scan timing, or (b) the standard regression.
- **Uniform-noise contrast bins:** not given; two binnings named.
- **Fig 7H dense summation:** the summed fluctuation is smaller than (a) the larger of T4 and T5, or (b) both. The figure itself fails (b) for light bars.
- **Tests the paper doesn't report:** for baselines, contrast gain, transition frequency, the Chrimson control, the speed sweep and the Fig 7H summation, I chose the paper's own Wilcoxon tests or a Spearman trend, and say so in each criterion.

**Inconsistencies in the paper, noted in the file:**
- The Methods print "SI = 1 − F", but the printed values match 1 − √F. The square root was probably lost in extraction.
- The statistics section swaps the two Wilcoxon tests ("signed-rank (unpaired)", "rank-sum (paired)"). I use signed-rank for the same flies and rank-sum for separate groups.
- Fig S4J marks the L3 window test p < 0.01, while the text says L3 lacks the characteristic adaptation. The criterion reads the claim as no opposite-sign second lobe and still reports the S4J test.
- The Fig 7A and 7B legends give different T4 fly counts (10 against 11).
- The LNL filter formulas are garbled in the text, so the criterion uses the forms given for the LN and NL models in the same section.

**Missing from the paper:** no exact p-values or test statistics anywhere, only stars. No numeric analysis windows or region bounds. And no readable code to settle any of the open details above.
