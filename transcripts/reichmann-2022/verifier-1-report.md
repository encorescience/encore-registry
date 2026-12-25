**Verification report, round 1: Reichmann et al. 2022 on EBRAINS VTP5-8J9 v1**

The claims file has 44 claims. The notebook tests 14 of them on Additional file 2 and blocks 30 as `too_large`. I checked the archive through the EBRAINS data-proxy API: it holds 102 objects totalling 181.54 GB, namely 96 `.fq.gz` files, 4 sample-sheet CSVs and 2 PDFs. There are no counts, BAM files or logs. To check the notebook's outputs I read Additional file 2 from the publisher (a 10 MB xlsx). That is not the dataset, and I did not re-run the notebook.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| sequencing-depth | blocked (too_large) | The archive holds only raw FASTQ, 181.5 GB. Cell 9 times streaming at 5.7 MB/s, which is about 8.9 h, or 2.2 h with 4 streams. STAR on GRCz11 cannot be run here. The 48-sample count matches (cell 3). The read-count estimate (cell 9) is rough and decides nothing. |
| f0-few-degs, fig3a, fig3b, fig3c, fig3d, fig3g, fig3h, fig3ef, figs4, fig4a, fig4bc, fig4de, figs6-s7, fig4f, fig4ghi, fig5, mirror-induced-degs, fig6, fig7, fig67, david-sex-none, immune-genes-up-in-haz (22 claims) | blocked (too_large) | I confirmed the archive has no count tables (cell 6 and my own API query). Making counts would need STAR plus HTSeq on 181.5 GB. Additional file 2 does hold the paper's own processed values (see B1). |
| figs8-qpcr-validation, fig8a, fig8b, magenta-deg-overlap, fig8cd, wgcna-duration-modules, fig8el (7 claims) | blocked (too_large) | They need counts from the dataset. The aggression-duration trait for WGCNA is in the batch 1 sample sheet (cell 3). |
| figs3-cohort1-similar-aggression | reproduced | All three Mann-Whitney P are at least 0.18 (cell 13). The means 429.52 ± 91.58 and 608.86 ± 108.16 equal the paper's. I confirmed U = 18, P = 1.0 for distance and for time immobile. |
| figs5-cohort2-behaviour | reproduced | Phenotype F = 110.4874 with P < 0.001; sex P = 0.90. HAZ mean 1117.95, LAZ mean 3.93, and 6 of 12 LAZ at 0 s (cell 15). The dataset's own sample sheet gives the same values. |
| fig1b-f0-variation | not_reproduced | The range 0 to 178.06 matches, but males against females gives Mann-Whitney P = 0.040, with males higher (cell 17). The sheet has 39 fish (17 males) against the paper's 40 (18 males), and the result depends on the missing male (B3). |
| fig1c-f0-extremes | reproduced | P = 0.00018 with the top 10 higher. The sheet values are the 10 highest and lowest of Fig. 1b (cell 20). |
| fig1dg-juvenile-heritability | reproduced | F1 P = 0.036, F3 P = 0.007 and F4 P = 0.0001, each with HAZ higher. F2 P = 0.73 (cell 22). |
| fig1hk-adult-heritability | reproduced | All four generations have P ≤ 0.015 with HAZ higher (cell 24). |
| fig1-haz-increase-over-generations | reproduced | Reproduced under reading (b), F4 above F1: adult HAZ ratio 3.21, juvenile HAZ 1.54, juvenile LAZ F4/F1 = 1.07 (within 25%), adult LAZ 8.41 (cell 26). Under reading (a) juvenile HAZ fails. Juvenile LAZ in F2 are 91% above F1, which the criterion's "stable" test does not look at. |
| fig1ln-prolonged-mirror | reproduced | Mirror time P < 1e-5 with HAZ higher. Distance P = 0.63 and immobility P = 0.57 (cell 28). |
| fig2ad-anxiety | reproduced | F3 P = 0.0091 and F4 P = 1e-5, both under 0.01 with HAZ higher. F1 P = 0.20 and F2 P = 0.37 (cell 30). |
| fig2el-aggression-anxiety-correlation | not_reproduced | The HAZ correlations in F3 and F4 are significant but positive (r = +0.649, P = 0.0027; r = +0.601, P = 0.0084; cell 32). The claim and criterion require them to be negative. F1, F2 and all LAZ correlations are not significant. See B4 on the paper's wording. |
| figs1-other-behaviour-similar | reproduced | None of the 8 measures differs (smallest P = 0.29), and the n per group match (cell 34). |
| fig9ab-body-size | reproduced | F = 9.2694 (P = 0.0064) and F = 8.3712 (P = 0.009), with HAZ larger (cell 36). |
| fig9df-stripes | not_reproduced | The three F values match exactly, and the X1D Tukey test holds under both readings (cell 38). The direction "HAZ darker 2D stripes" fails, though, if lower grayscale means darker, which the data indicate: HAZ have the higher 2D values (64 and 51 against 33 and 38). The notebook never checked this direction (B2). |
| figs9-sex-morphology | reproduced | All seven sex effects are significant, F matches to 3 decimals, and the five stated directions hold (cell 40). |

Tally: 11 reproduced, 3 not_reproduced, 30 blocked.

### B. Problems

1. [affects a conclusion] Cells 0, 11 and 41 never list the sheets of Additional file 2, which hold RNAseq outputs.
   - Sheet `Fig.8` has DESeq2-normalized HTSeq counts for all 32,520 genes in the 24 cohort 2 samples. Raw counts could be recovered from them via the size factors.
   - Sheets `Fig.S2`, `Fig.3a-c`, `Fig.3e,g`, `Fig.3f,h`, `Fig.4a-c`, `Fig.4d,e`, `Fig.4g`, `Fig.4h`, `Fig.S4a/b`, `Fig.S6` and `Fig.S7` have DESeq2 result tables with normalized counts. `Fig.4f` and `Fig.5` have the DEG lists. `Fig.S8` has both log2FC columns; I computed r = 0.869, P = 0.025 from it.
   - The claims file requires the RNAseq claims to use the dataset, so the blocks stand as written. Even so, the cohort 2 claims (fig4a, fig4bc, fig4de, figs6-s7, fig4f, fig4ghi, the WGCNA claims, and the r of figs8) could have been tested in part as data elsewhere. The notebook does not mention this.
   - The claims file header also misstates Additional file 2 as holding only "behavioural, morphometric and qPCR values". I am reporting that, not correcting it.
   - One thing these sheets settle: `baseMean` is identical in `Fig.4a-c` and `Fig.4d,e`, so the paper ran one DESeq2 model per experiment (header item 2, reading b).
2. [affects a conclusion] Cell 38 never tests the direction "darker" for 2D stripes. In the same file, stripes score lower than the whole body: 2D stripes run about 5 to 74 and 1D about 10 to 86 (sheet `Fig.S9g`), against 90 to 140 for the whole body (sheet `Fig.S9f`). So lower values are darker (Fiji's default scale), and HAZ 2D stripes are lighter. The paper does not state the scale, so this is an inference, but the notebook should have raised it.
3. [affects a conclusion] Cells 17 and 18 show 39 F0 fish instead of 40 but do not follow up. I added the missing male at different values: a value of 10 s gives P = 0.059, a value of 0 s gives P = 0.089, and 20 s or more keeps P below 0.05. So the not_reproduced outcome depends on data missing from Additional file 2, and that should be stated. The Welch t-test variant in cell 17 (P = 0.10) uses a test the paper does not name and cannot decide the claim.
4. [affects a conclusion] There is a claims-file reading issue on fig2el. The paper writes "significant negative correlation between aggression duration and time in the top zone … This suggests that aggressive HAZ are also less anxious". Less anxious means more time in the top zone, which is a positive correlation. So the paper contradicts itself, and the claims file encoded "negative" without noting it. The data agree with the paper's interpretation but not its sign word. I am reporting this, not correcting it.
5. [does not affect a conclusion] The read estimate in cell 9 is 2.54e9 reads counting both read files, against the paper's 3.48e9 raw reads. That is close to 48 × 51.2 M, the descriptor's trimmed mean. The estimate rests on the first 32 MB of 3 files, so whether the deposited files are raw or trimmed is undetermined.
6. [does not affect a conclusion] Cell 41 says the WGCNA claims are "blocked through the claims they depend on", but fig8a has no `depends_on`. It is blocked directly on counts.
7. [does not affect a conclusion] I tested `mwu`, `anova2` and `pearson` against the real sheets. They reproduce the notebook's U, P and r values, and the ANOVA F values match the paper to 3 to 4 decimals. `long_four` parses all the sheet headers used ("LAZ male", "HAZ female"). The type II choice is harmless with balanced cells. I found no leakage or unit issues.

### C. What I could not check

- The 60-minute notebook limit and the 16 GB runner memory behind `too_large`: `docs/protocol.md` and `docs/archives/` were not available to me.
  - Would have helped: a cell citing the limit.
- Whether the deposited FASTQ files are raw or trimmed.
  - Would have helped: a full read count of one sample's file pair, compared with its byte size.
- The missing 40th F0 fish.
  - Would have helped: a sensitivity output for the added male, like the one I ran.
- The grayscale scale direction.
  - Would have helped: the group means of the whole body and the 1D, 2D, 1V and 2V stripes printed side by side, plus a reading under each scale direction.
- All count-based claims.
  - Would have helped: a cell listing the sheet names and shapes of Additional file 2, which would have shown that the cohort 2 count matrix exists, and a stated decision on whether to use it.
