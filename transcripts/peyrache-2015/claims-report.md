I've updated `claims/peyrache-2015.yaml` to protocol pilot-20. The quote checker reports 0 problems and the file validates against the claims schema. Nothing is committed.

**Text read.** The NIH author manuscript (PMC4376557), from Europe PMC: Results, Discussion, Methods and figure legends. I did not read the version of record. All three supplements were there: the legends of Supplementary Figures 1 to 8, Supplementary Table 1, and the reporting checklist, which gives exact p-values and sample sizes. There is no PDF of the article, so numbers printed only inside the figures could not be read. The paper links no code, so none was read. The th-1 data description was read only to identify the data.

**Counts.** 35 claims: 34 have quotes and 1 is `inferred` (Supplementary Table 1). There are 33 statistical values and 35 criteria. Every claim lists `datasets: ["000056", crcns-th-1]`, because both datasets are described as the paper's own 42 sessions (th-1 is the lab's deposit, 000056 an NWB conversion of it). No claim uses outside data.

**What changed.** All ids, statements and expected values are kept.
- **Header:** new provenance and protocol version, a section describing the two datasets, and a list of the changes.
- **`datasets`:** added to every claim.
- **fig2e-decoded-speed:** the quote now includes the REM "similar" sentence the claim rests on.
- **fig6a-fast-oscillation:** the quote and source now include the Discussion sentence that gives the 130 to 160 Hz band.
- **fig5e-adn-predicts-pos:** records that the Fig. 5e legend says p < 1e-5 while the text gives p = 3e-5 for waking.
- **fig7d-same-preferred-direction:** adds the legend's p > 0.5.
- **fig5d-adn-predicts-pos-reliably:** the Methods say the weights minimize "the log-likelihood ratio". This is now named as a reading: minimizing its negative, i.e. maximizing the likelihood.
- **fig2f-rem-similar-to-wake:** now judged on one band, the median REM/wake ratio between 0.67 and 1.5. The Wilcoxon test is reported but does not decide, since the paper gives no test for "similar".
- **Header note:** the checklist says ADn cells came from 6 mice, but Supplementary Table 1 lists 7. The table is followed.
- **Check record:** I removed the old 2026-11-15 record (`ready: true`) because it approved the earlier text; its changes are all carried over. The file needs a fresh check.

**Details the paper leaves open, with the readings named.**
- **HD cell fit:** (hd-a) maximum-likelihood von Mises fit, or (hd-b) least-squares fit of the tuning curve.
- **0.5 Hz rate rule:** (rate-a) in every brain state, or (rate-b) in at least one.
- **Sessions:** "41% on average" could be (a) the mean over sessions or (b) over animals. Units per session for ensemble-sizes have readings (a) to (c), and sleep duration (a) to (b).
- **Thresholds the paper doesn't give a number for:** the shank average; the peak-rate ratio (medians or means); the information values (medians or means); the unimodality peak rule; what "strongly correlated" means (r ≥ 0.7 or ≥ 0.5) and which cells are included.
- **Speed estimates:** the bin and lag range for the cross-correlogram speed fit; the decoded-speed step; whether the waking speed is actual or decoded.
- **Fig. 3a:** what the Pearson test is run against (offset or its cosine) and the offset bins.
- **Supplementary Fig. 5 ANOVA:** which pairs, which state, and which rate measure.
- **Coherence:** the distance measure, how the reference vectors are sampled, the windows, and the summary.
- **Noise correlations:** the lag, the normalisation, and whether tuning curves are cross-validated.
- **OLE:** the estimator itself is undefined, because the Methods have no OLE section. The standard Salinas-Abbott form is used, and "50% better" is read as a ratio of 0.5 or 0.67.
- **GLM:** the link function, the assembly, the targets, and the readout-window grid and width.
- **Fig. 6:** the cross-correlogram bin, lag range and wavelet; the synchrony amplitude, offset groups and state.
- **Connections:** which pairs make up the 6960, whether the baseline is hollowed, and the form of the binomial test (14 vs 6 against one half gives p ≈ 0.12, not 0.014).
- **Fig. 7c:** the LFP control and channel.

**Missing from the paper.**
- Supplementary Table 1 sums to 50 sessions, against 42 in the text.
- The numbers inside the main figures (the Fig. 2a,b r values, Fig. 4d errors, Fig. 6c band) are not in the text, so the thresholds fixed in their place are assumptions.
- There is no OLE definition.
- The Methods cite figure panels by an earlier draft's numbering.
- No analysis code is available.
