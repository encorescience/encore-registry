The file is ready for an attempt. The checker passes: `claims/wang-2021.yaml: 23 claims, 23 quotes, 2 statistical values, 0 problems`. I checked every expected value, source, quote and statistic against the paper's text and Tables 1 to 8, A1 and A2. They are all correct except where noted below.

**Changes, by claim**
- **table3-correlation-groups:** the criterion said the largest Group 1 to Group 2 difference in Table 3 is 0.09. It is 0.10 (IRT-2 mean left canthus). Corrected; the 0.1 rule stays.
- **table4-auc-groups:** the largest group difference, 0.05, was put on TFR, which differs by only 0.03. The 0.05 differences are in IRT-1 mean left canthus, mean canthus and TCmax1. Corrected. I also added the Group 1 TFCmax AUC (0.84 for both IRTs) to the expected values; the criterion mentioned them but did not list them.
- **fig4-fig5-concurrency:** I added a note that, under the file's readings, the offset, ordinary and Deming lines all pass through the training means. So the point of concurrency is that point. The rule is unchanged.
- **table5-6-segmented-full-range:** the statement had dropped the clinical bias, which the paper's sentence includes; I put it back. The criterion now gives the real reason bias is not counted: in the paper's own tables segmented has the smallest absolute bias in only 3 of 8 cases, all of them ties. The bias part is marked as not judged.
- **table7-segmented-worst:** "worst" Se/Sp has no measure in the paper. I added lowest Se as a second reading beside largest dSeSp.
- **sec34-zone-metrics-predict-diagnosis:** I added the paper's literal wording as a variant that is shown but not judged. That wording is that the method with the smallest bias over 37 to 38.5 C has the smallest dSeSp, and the paper's own tables meet it in only 3 of 8 cases. The Spearman rule still decides.
- **sec41-inverse-regression:** the criterion counted all eight IRT and site cases. The paper names the metrics of Tables 5 to 7, which cover TCEmax and Tmax only, so I cut it to those four cases. Deming with ratio 1 gives the same line when inverted, so it is now shown and not counted. The threshold is now 4 of 16. The criterion's "main readings" of binning and segmented did not exist, so it now runs each reading.
- **fig6-scatter-trend:** dispersion is now σΔcb, the bias SD, because Section 3.3.1 equates the vertical spread with it. The residual SD around the trend line is kept as a variant.
- **sec42-performance-requirements:** I recorded that the paper's own values break the claim at the bias boundary. IRT-2 Deming meets all four requirements (bias -0.10 C) for TCEmax and Tmax, yet its dSeSp is 0.25 and 0.23, above the 0.2 the claim promises.

**Open (recorded under `checks`)**
- One finding has no claim. Section 3.5.2 says the best full range bias and SD differ little between forehead-based and canthus or face-based estimates. The paper gives no measure for "minimal differences", so I did not write a criterion.
- Several criteria use pass rules the file sets itself, because the paper reports no test. These are "similar" in Tables 3 and 4, the Spearman rule, the slope tests for Figures 7 and 9, the improvement rule in sec41, and the "better than NCITs" readings.
- The paper's own tables do not meet two claims literally: sec351-irt-vs-ncit-accuracy (IRT-1 weighted bias 0.22 C against NCIT model C at 0.15 C) and sec42-performance-requirements (the IRT-2 Deming cases above).
- No PDF was supplied, so claims on Figures 3 to 9 rest on the text and figure legends.

I did not commit or push. The untracked dotfiles in the working tree were there before me and I left them alone.
