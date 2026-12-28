I wrote `claims/belal-2026.yaml` and the quote checker passes: 43 claims, 43 quotes, 43 statistical values, 0 problems. Nothing is committed.

**What I read**
- **Paper:** the bioRxiv preprint, version 1 (posted 22 June 2026), as served by PubMed Central (PMC13320840). That covers the main text, Methods and the legends for Figures 1 to 11.
- **Supplement:** Supplement 1 (legends and panels for Figures S1 to S6), which is in the same text file. No PDF of the main figures was supplied, so what a main panel shows comes from the text and legends.
- **Analysis code:** github.com/vernonclarke/analysis_Belal2026 at commit ff4ef82.
- **Simulation code:** github.com/vernonclarke/msNEURON_Belal2026 at commit 003dbfe. I read only its README and figure map; I did not run or open the notebooks.

**The claims**
- All 43 have quotes; none needed an `inferred` note.
- 20 record the paper's statistics and 8 have expected values. All 43 have criteria.
- 10 are simulation claims (Figures 4 to 6 and S1 to S4), marked `data: elsewhere` and pointing to the simulation repository.
- The rest are slice recordings (Figures 1 to 3 and 8 to 11, and S5), imaging (Figure 7), RNAscope (Figure 11b and S6), TH staining and the cylinder test.

**What the code settles**
- How per-cell traces are averaged, and how peak amplitude and charge transfer are measured.
- The two-component fits, whose settings are chosen by hand for each recording in the paper's scripts and are used as written.
- The Holm-correction families, which explain the adjusted p-values the legends print.
- The Figure 7 dF/F measure, and the robust mixed models with cluster bootstrap for Figures 7, 11b and S6.

**Places where the paper contradicts itself, and the reading chosen**
- **Figure 9 panel letters:** the Results cite panels 9h and 9i where the legends describe 9g and 9h. The statistics printed under the 9g scatter (W = 77 and W = 30) match the code's tests of total charge transfer, so they are recorded under 9f.
- **Figure 3e:** the Results say the slow component's amplitude fell; the legend and code test each component's charge transfer. The legend and code reading is the main one and amplitude is the second.
- **Figure 7 test:** the imaging Methods name an unpaired t-test, while the Statistics section, legend and code use a robust mixed model. The model is the main test and the t-test a variant.
- **Simulation timing sign:** the formula Delta t = t GLUT - t GABA (glutamate time minus GABA time) and the Figure S2 legend disagree with one Methods sentence and the Figure 5f sentence about which sign means GABA came first. The formula is used, and the Figure 5f criterion is written so it does not depend on the sign.
- **Knockdown timing:** the Results say four weeks after injection, the Methods five. This is noted in the file only.

**Details the paper leaves open, with the readings named**
- **Two simulation coincidence windows (about 60 and 200 ms):** whether "several-fold" means a 2-fold or 3-fold increase.
- **"Approximately an order of magnitude" between fast and slow decay times:** a ratio of 5 to 20, using the ratio of medians or the median of per-cell ratios.
- **Similar relative amplitudes of the two components in dSPNs and iSPNs:** the slow component as a fraction of the total, or the slow-to-fast ratio.
- **NGFI slow decay matching the ChI-evoked slow decay:** compared with the Figure 2 cells or with the Figure 3 knockdown controls.
- **ACh transient returning to baseline:** below 10% of peak, or within 2 SD of baseline, within 5 s.
- **TH "virtually gone":** below 10% of control.
- **Cylinder test:** whether touches with both paws count in the denominator.
- **β2 reduction similar in NDNF and TH cells:** relative reduction within a factor of two, or a non-significant interaction in a combined model.
- **Faster decay of NGFI currents after lesion:** charge divided by amplitude, or a single product-function fit. The code fits neither.
- **Component tests with no printed statistics (Figures 2e, 8e, 9 components, 10g):** judged on the tests the paper's own scripts compute.

**Missing from the paper**
- No sample sizes for Figure 7, for Figure 8 (the code's table has 8 control and 6 MCI-Park cells), or for Figure 3j-l (the code fits 8 recordings).
- No test for several statements: the components in Figures 8e, 9 and 10g, the similar NDNF and TH β2 reduction, and the faster NGFI decay.
- Whether the dandiset holds the TH images and cylinder scores is left for the author to find.
