**The claims file for `mes-2020` is ready for an attempt (`ready: true`).** I corrected several criteria and quotes, and added one claim. No existing id changed, and nothing was committed.

**Checker:** `claims/mes-2020.yaml: 36 claims, 36 quotes, 36 statistical values, 0 problems`

I also recomputed the p-values from the printed F and t values, and counted the rows of Tables S3 to S6 (923, 849, 193 and 271). These agree with the file's notes. I did not analyse the dataset's data.

**Changes, by claim**
- **All ANOVA claims and `initial-mass-no-difference`:** the 3.84 outlier cut-off and its formula were given as if the Methods stated them. They are now marked as an assumption.
- **`body-mass-time-effect`, `sgr-time-effect`, `sgr-higher-with-exercise`, `syt-dl-control-three-weeks-highest`:** these required significance under both type II and type III sums of squares, which the paper does not ask for. Type III now decides if the two disagree, as an assumption.
- **`syt-dl-control-three-weeks-highest`:** the note on the printed interaction p of 0.001 now gives the p for both possible df.
- **`pcna-vv-no-effects`, `neurod-vv-no-effects`:** the order for trying the two conflicting residual df is now marked as an assumption.
- **The four `rnaseq-*` claims and `heatmap-clusters-by-treatment`:** I added the omitted alignment steps. The edgeR design is now named as open, because the Methods mention four treatment groups but RNA-seq had two. The header says so too.
- **`rnaseq-1772-genes-differ`:** the quote now covers the 849 genes higher in controls.
- **`rnaseq-plasticity-pathway-genes-up`:** the number of gene families required is now stated to be a choice.
- **`go-up-plasticity-proliferation-cognition`:** the old quote did not support "learning and cognition", so I replaced it with the Results sentence that introduces Table 2.
- **`go-down-plasticity-proliferation` (new):** Table 3 also reports downregulated plasticity and proliferation categories, and only its apoptosis categories had a claim.

**What remains open**
- **Growth and qPCR statistics:** the paper does not fix the outlier statistic, the type of sums of squares or the exact days for SGR. The SGR equation is missing from the text.
- **Residual df:** the printed values conflict for pcna in the Vv (26 and 23) and neurod in the Vv (28 and 32).
- **RNA-seq:** the number of fish (4 or 5 per group), the outlier samples removed, the edgeR design and the GOseq background are not settled.
- **Abstract:** it mentions neuronal excitability and signalling categories without naming them, so no claim tests that.
- **Figures:** no PDF or figure images were available, so statistics printed inside Figures 1 to 3 were not checked.
