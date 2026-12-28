**A. Outcomes**

Main basis: the dataset's raw EEG, filter readings (a) and (b), seed 0, with the other four seeds as a check. "Authors' EEG" means their preprocessed files, shown in the notebook as a variant.

| Claim | Outcome | Reason |
|---|---|---|
| table1-groups-matched | reproduced | Cell 25: sex counts are exact (chi2 0.1773, p 0.6737). Age is 33.07 vs 33.06 (p 0.9993). Education medians are 16 and 16 (p 0.2643, SZ n = 29). With the authors' value for sch_046 the paper's z = 1.0439 is recovered. |
| table1-clinical-characteristics | reproduced | Cell 27: all six means are within 10%. CPZ is 410.5 against 394.16 (n = 29); the others match to rounding. |
| methods-rejected-components | partially_reproduced | Cell 32: there is no group difference (p 0.51 to 0.77 over ten runs). The means are about 18.8 (all), 19.6/19.2 (HC, a/b) and 18.0/18.3 (SZ), all below tolerance. |
| fig1-representative-slopes | not_reproduced | Cell 36: beta_hi is significantly above beta_lo at F5 in both groups under every seed and both filters, so the pattern fails. 0 of 8 slopes are within tolerance. |
| fig3-bimodality-hc | not_reproduced | Cell 34: 55 channels against 36 ± 3.6, under both filters and all seeds. |
| fig3-bimodality-sz | not_reproduced | Cell 34: 55 channels against 35 ± 3.5, under both filters and all seeds. |
| fig3-bimodality-topography | not_reproduced | Cell 38: the significant fraction is 1.00 in every region, so it is not higher in parieto-occipital or central. The average difference does follow the paper's order (HC, filter a: 1.36 and 1.33 against 1.11/1.16). |
| mean-slopes-no-group-difference | reproduced | Cell 40: the smallest adjusted p at seed 0 is 0.377 (a) and 0.396 (b). No channel is significant after FDR. |
| broadband-no-group-difference | reproduced | Cell 42: the smallest adjusted p at seed 0 is 0.925 (a) and 0.823 (b). Unadjusted p is also never below 0.05. |
| fig4-da-variability-reduced | partially_reproduced | Cell 44: SZ is lower and both means are in tolerance (a: 0.1300 vs 0.1008; b: 0.1287 vs 0.1010). Unadjusted p is 0.026/0.031, but adjusted p is 0.087/0.091. Three of ten filter-seed runs have unadjusted p above 0.05. |
| fig4-vn-tendency | reproduced | Cell 46: p is 0.029/0.022 and adjusted p 0.087/0.091, with means in tolerance. One of ten runs (a, seed + 2000) gives p = 0.077. |
| fig4-sm-tendency | not_reproduced | Cell 48: SZ is lower, but p is 0.096 (a) and 0.168 (b), and above 0.05 in all ten runs. The SZ median is always out of tolerance. |
| fig4-val-fp-dmn-not-significant | partially_reproduced | Cell 50: SZ is lower and not significant in all three networks. The DMN SZ mean is out of tolerance in all ten runs (0.134/0.128 against 0.1134 ± 0.0113). |
| fig4-topography | partially_reproduced (rests on an assumption) | Cell 52: HC is above SZ at 51 (a) and 50 (b) of 55 channels, and parieto-occipital stands out in every run. The left frontal cluster passes in only 5 of 10 runs: seed 0 is partial under (a) and reproduced under (b). |
| figs1-low-range-variability-no-difference | reproduced | Cell 54: the smallest adjusted p at seed 0 is 0.563 (a) and 0.903 (b). No channel is significant after FDR. |
| fig5-da-variability-panss-positive | not_reproduced | Cell 56: Spearman r is -0.24 (p 0.19) under (a) and -0.19 (p 0.31) under (b). No raw-EEG run with the Methods' filter and the notebook's own ICA is significant. |

No claim is treated as blocked. The Zenodo API lists one version with two files, the raw EEG zip and the workbook. Their checksums match those the notebook quotes.

**B. Problems**

1. **[affects a conclusion] The Methods' filter itself produces bimodality (cells 20, 34, 36, 38).**
   - I passed synthetic single-slope noise through the helper's own filters and IRASA. A true slope of 1.0 came out as follows:

     | Filter | beta_lo | beta_hi |
     |---|---|---|
     | None | 1.06 | 1.01 |
     | (a) | 0.70 | 1.18 |
     | (b) | 0.61 | 1.28 |
     | Authors' FIR | 1.06 | 1.03 |

   - So 55 of 55 channels is at least partly a filter artifact, not evidence about the brain signal. Cell 21 says the filter reaches both ranges but never measures the bias.
   - The not_reproduced outcomes for Figures 1 and 3 should be described as failures of the described preprocessing. They do not contradict the paper's finding.

2. **[affects a conclusion] The paper's stated filter does not match the authors' files (cell 20).**
   - Their EEG has no 0.5 Hz high-pass and is flat to 99 Hz.
   - On that EEG the notebook recovers the paper's results: 36 and 35 channels, 8 of 8 Figure 1 slopes, and DA t = 2.7353 with p = 0.0082. With the authors' confounder table, Spearman r is -0.3989 (p = 0.0290; the paper prints 0.0298).
   - This validates the IRASA, network and statistics code. It places the differences in preprocessing, and any conclusion must say so.

3. **[affects a conclusion] Results depend on which components are removed (cells 34, 44, 56).** With the authors' filter but the notebook's own ICA and MARA:
   - Significant bimodal channels fall to 0 and 0.
   - The PANSS correlation is 0.006.
   - DA has adjusted p = 0.093.

   This variant has one seed, and 33 of its 61 ICA runs hit the 512-step limit, so it is weak evidence about the cause.

4. **[affects a conclusion] Seed dependence (cells 44, 46, 52).** DA, VN and especially fig4-topography change outcome with the ICA seed. They should not be reported from seed 0 alone.

5. **[does not affect a conclusion] One recording is counted as two patients (cell 6).**
   - sch_002 and sch_021 hold identical bytes, and both are in the final sample. The SZ group therefore has 29 independent recordings.
   - Dropping either leaves the DA, VN and SM outcomes unchanged. On the authors' EEG, the SZ bimodality count falls from 35 to 29, outside tolerance.

6. **[does not affect a conclusion] Cell 7 overstates the duplicate check.**
   - It says the claims are tested again without sch_021 and without sch_002. Dropping sch_002 is run only for the Figure 4 network tests.
   - Neither exclusion is run for Table 1, the component counts, Figure 1 or either topography claim.

7. **[does not affect a conclusion] Log interpolation (cell 44).** Without it, DA has unadjusted p = 0.085 (a) and 0.058 (b), which would lower that claim to not reproduced. The claims file makes interpolation the main method, so the outcome stands but is fragile. This variant is not shown for the other networks.

8. **[does not affect a conclusion] Missing confounders in Figure 5 (cell 56).** One education value and one CPZ dose are filled with the mean, a choice not stated in prose as an assumption. Complete cases and the authors' table give the same outcome.

9. **[does not affect a conclusion] The authors' CPZ table is shifted by one row for some patients (cell 29).** This is well supported by the output and is a finding about the paper's inputs. Table 1 stays within tolerance.

10. **[does not affect a conclusion] MARA and Infomax are Python rewrites, not the original toolboxes (`Mara`, `_infomax`).**
    - Indirect support is good. Counts correlate 0.83 to 0.89 with the authors', and the mean is 28.1 against their 27.6 when their filter is used.
    - The paper's printed mean of 26.55 also differs slightly from the 27.59 implied by the rank of the authors' own files.

Helper checks on synthetic inputs passed:
- Resampling has no phase error.
- IRASA recovers known slopes without filtering.
- Infomax separates mixed sources.
- `fdr` matches statsmodels.

I found no hard-coded results, unit errors or departures from the claims file's channels, windows or tests. I also found no place where the claims file misreads the paper's text.

**C. What I could not check**

- **MARA and ICA against the MATLAB originals.** A per-component comparison with EEGLAB/MARA output for a few participants would settle it.
- **How much of the 55/55 bimodality is filter bias in the real data.** A synthetic single-slope control run through each filter, or slopes corrected for the filter's known gain, would show it.
- **Whether filtering the full recording before cutting the epoch changes sigma.** The claims file fixes epoch-first, so edge effects fall in the first and last windows. A run without those windows, or with full-recording filtering, would show the effect.
- **Statements about the authors' repository.** This covers the `script_00` comments, the epoch list and the tables, which I know only through the notebook and the claims file. Printing the cited lines would help.
- **Values the claims file read from figure images.** The images are not in my materials, though the authors'-EEG results agree with them.
- **The author's conclusions.** They were removed, so I could not check whether they reflect problems 1 to 4.
