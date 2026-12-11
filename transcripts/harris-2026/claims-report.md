I've written `claims/harris-2026.yaml` with 35 claims, and the quote checker passes with no problems (35 quotes, 34 statistical values found in the text). Nothing is committed.

**What I read**
- **Paper:** the version of record from PubMed Central (PMC13004855): main text, figure legends, Methods, Table 1 and the data and code statements.
- **Supplement:** the Supplementary Information PDF text, Supplementary Figures 1 to 16 with legends.
- **Not supplied:** the Source Data file, the peer review file and Supplementary Movie 1. No claim needs them.
- **Code:** SpatiotemporalMotifs.jl v0.4.0, commit 2acf9b4e29ce8d94e4eb054894d2807e91e296dc. It calls external packages (TimeseriesTools, AllenNeuropixels, ModulationIndices) that I did not read.

**Counts**
- 35 claims, all 35 with quotes, none inferred.
- 14 have statistics, 18 have expected values with tolerances, all 35 have criteria.
- 22 use `data: dataset` and 13 use `data: with_inputs`. The outside inputs are the Siegle et al. hierarchy scores (hard-coded in the code), the functional distance file FFscore_grating_10.npy (downloaded at runtime from the Allen GitHub), and the Allen CCF streamlines behind the streamline depths. Whether DANDI 000713 holds the session flags used for selection is left to the author.
- Six criteria (fig3a, fig3b, fig5b-packet-width, fig6ab, and the 6–10 Hz part of supp13-15) use a significance test that I named as a standard choice, because the paper reports none for those findings. The supp13-15 causal-filter lag measure (cross-correlation peak) is also my choice.

**Details the paper leaves open, with the readings named**
- **d-prime cutoff:** at least 1.0 (Methods) or above 1 (code). Manual exclusion of session 1093642839 is in the Methods only, so counts are given with and without it.
- **FOOOF fit:** 1–300 Hz with a knee (Results) or 3–300 Hz "fixed" (code). The residual-power denominator is 3–300 Hz (Methods) or 1–300 Hz (code).
- **Hierarchy test:** group p one-sided (Methods) or on absolute values (code). Fig. 2e shuffles: 10^5 (legend) or 10^4 (code).
- **Fig. 3a:** median or mean over sessions.
- **LDA null:** labels shuffled on the pre-offset window (legend, main reading) or the code's version. The code runs its null on the full window because of a bug. The Results call this null "probe-shuffled". LDA weights: two normalizations, median or mean over sessions.
- **A_θ sign:** a Methods sentence contradicts the Results and legend. I used the Results' convention (negative means feedback), which matches the code.
- **Fig. 5a/5b packets:** averaged over all packets (Methods) or the code's measure, which keeps one component per trial.
- **PAC:** phase-bin count 18 or 20. The Fig. 5c stimulus is spontaneous (Methods, main reading) or Natural_Images (code). The spatiotemporal PAC is per session or pooled.
- **Supp. Fig. 1 and 2:** per-trial or mean-spectrum exponent fits; Prony model order and the trial set.
- **Theta-sensitive units:** PPC above 0.1 only (Methods) or also a Rayleigh test (code).
- **"Peak firing rate":** the code's per-bin test, or one test on each unit's peak.
- **Interpretive cutoffs I set:** "approaching ±1" read as beyond 0.5; "repeated across areas" read as five of six; "higher" and "lower" areas defined.
- **Supp. Fig. 3:** the active-versus-passive legend reads opposite to the main text's engagement claim. Both are to be reported.

**Missing from the paper:** nothing a claim needs. The paper does not list the 53 session IDs or give values for the functional hierarchy distances, so both have to be worked out from the selection rules and the downloaded file.
