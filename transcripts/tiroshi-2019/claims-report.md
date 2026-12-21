I wrote `claims/tiroshi-2019.yaml`. Every quote passes `tools/claims_check.py`. The checker still exits 1, because it flags 8 p-values as not found. They are printed in the paper as "1.2·10 −6", a form it cannot parse, and I confirmed each one by reading the text. Nothing was committed.

**Text read:** the version of record (PMC6382172, Europe PMC full text): main text, Methods, figure legends, Table 1 and the legends of S1 to S3 Figs. I also read the S1 Appendix (XPPAUT code). The paper links no analysis code; its MATLAB code is not published. There was no PDF, so no figure was opened.

**Claims:** 17, all with quotes. 7 carry statistics (11 p-values in all) and all 17 have criteria. Two of them are noted below; the full list is in the file.
- One claim, the Fig 6 model locking phases, is a simulation. It is marked `data: elsewhere`, pointing at the S1 Appendix code.
- The soma-diameter claim (two-photon images) rests on data the CRCNS description does not list.

**Details the paper leaves open, and the readings named:**
- **Fig 2E phase from the cross-correlation:** negate the inward current or take the trough; cross-correlate the averaged current or each repetition; run the ANCOVA on per-cell or mean values, over all frequencies or only 6 to 16 Hz.
- **Fig 2F amplitude:** half peak-to-peak or the fitted sinusoid. No test is named, so the readings are a rank-sum test (the paper's default) or a signed-rank test. A Spearman correlation for "no relationship" with the phase shift is my choice, and the criterion says so.
- **Cable fit:** one time constant shared by the dendrite and soma terms, or two separate ones.
- **ChR2 pulse response:** pulse-triggered average or deconvolution, since pulses overlap. The fit window is not given; I set a standard choice. The ± spreads in Table 1 are not named but are used as tolerances.
- **PRC:** units and sign (normalised by the mean interval or raw); triangle fitted to the mean PRC or per cell; the "rise stage" used by the ANCOVA (below the smaller peak or each condition's own peak); per-cell or mean values. "No negative lobe" uses phase bounds of 0.1 to 0.9, which I chose.
- **Firing rates:** steady-state window 4 to 9 s or the whole barrage; the percent increase as change of the mean, mean of per-cell changes, or median.
- **PSTH:** the peak as the empirical bin or the fitted curve; pooled or per-cell PSTH. The delay tolerance is one 4 ms bin, wider than 10%, and the file says why.
- **Entrainment:**
  - The natural rate f0 is taken from the pre-stimulus rate or the cell's median rate.
  - The locking vector comes from raw phases or a histogram.
  - The average phase is an arithmetic, circular or amplitude-weighted mean.
  - The bootstrap is one- or two-sided.
  - Efficacy is the fraction of trials above the 0.175 threshold, or the amplitude distributions.
  - The Fig 5 test and the 0.5 to 0.66 phase band are my choices, because the paper shows only one example cell.

**Missing:** the extracted text drops every display equation, Eq 1 to Eq 9. The table1 cable-fit claim needs Eq 2, the PSTH claim needs Eq 8 (and Eq 6–7), and the ChR2-kinetics claims need Eq 9. The iterative map (Eq 3–4) is needed for the Fig 5 map analysis and the model locking-phase claim. Eq 5 is given as code in the S1 Appendix. For Eq 9 and Eq 3 the criteria give a standard form, while Eq 2 and Eq 8 must be taken from the typeset article. The file's header says this, as do the claims concerned.
