**Verifier report, round 1: Kroon et al. 2019 (doi:10.3389/fncel.2019.00315) on EBRAINS:H38T-5C2 v1**

The claims file has 27 claims. The notebook tests 4 of them on the Allen human MTG release of 2018-06-14, which is outside data. It treats the other 23 as blocked because the data are missing.

**A. Outcomes**

| Claim | My outcome | Reason |
|---|---|---|
| fig1d-pyr-sipsc-frequency | blocked (data_missing) | The archive has no pyramidal-neuron recordings, no voltage-clamp recordings and no DHPG recordings (cell 14; my own archive listing agrees). |
| fig1e-pyr-sipsc-amplitude-unchanged | blocked (data_missing) | Same as fig1d. |
| fig1f-pyr-sipsc-rise-slower | blocked (data_missing) | Same as fig1d. |
| fig1g-pyr-sipsc-decay-slower | blocked (data_missing) | Same as fig1d. |
| results-pyr-tau-unchanged | blocked (data_missing) | There are no pyramidal neurons and no recordings from before and after an experiment. |
| fig2b-mc-depolarized | blocked (data_missing) | The longest file is 80 s of current steps, with no DHPG period (cell 14). |
| fig2c-mc-fire | blocked (data_missing) | Same as fig2b. |
| fig2f-mc-unitary-ipsp | blocked (data_missing) | There is no paired recording. Every file has a single voltage channel, plus a command-current channel in 7 files. |
| fig2g-mglur1a-in-sst | blocked (data_missing) | The dataset holds no immunohistochemistry. |
| fig2h-grm-in-sst | partially_reproduced | Criterion (a) holds: the median CPM of SST nuclei is above zero for both genes (GRM1 1.9 and GRM5 837 in L2-3; 1.4 and 922 in L1-3). Criterion (b) fails for GRM5 under every reading, because PVALB is higher (1298 in L2-3, 1221 in all layers) (cells 25 and 27). A GRM1 median of 1.9 CPM hardly supports "strong", and (a) holds only narrowly (see B1). |
| fig3c-l1-sipsc-frequency | blocked (data_missing) | There are no DHPG or voltage-clamp files. |
| fig3d-l1-sipsc-amplitude-unchanged | blocked (data_missing) | Same as fig3c. |
| fig3e-l1-holding-current | blocked (data_missing) | The overview's "Ihold (pA)" column is a single value per file and is not tied to DHPG. |
| fig3f-l1-no-firing | blocked (data_missing) | There are 15 L1 step recordings, but none with DHPG. |
| fig3g-grm-in-l1 | not_reproduced | The fraction of nuclei with GRM1 CPM above zero is 0.724 (all L1 inhibitory) and 0.730 (L1 PAX6/LAMP5). Both are above the 0.5 limit, while GRM5 is at 0.95 to 1.0 (cell 29). This outcome depends on the CPM definition (B1). |
| fig4c-fs-depolarized-no-firing | blocked (data_missing) | No DHPG recordings. |
| fig4d-grm-in-pv | reproduced | In PVALB nuclei, GRM5 is above GRM1 on both measures. Median CPM: 1298 against 0.45 in L2-3, 1221 against 0.44 in all layers. Fraction above zero: 1.0 against 0.53 (cell 31). |
| fig4f-fs-ipsp-frequency | blocked (data_missing) | No DHPG recordings. |
| fig4g-fs-ipsp-amplitude | blocked (data_missing) | No DHPG recordings. |
| results-fs-no-correlation | blocked (data_missing) | Both claims it depends on (fig4c, fig4f) are blocked. |
| fig5b-pyr-firing | blocked (data_missing) | No pyramidal neurons. |
| fig5c-grm-in-pyr | reproduced | In excitatory nuclei from L2 and L3 (n = 3423), the fraction above zero is 0.990 for GRM1 (limit: above 0.5) and 1.000 for GRM5 (limit: at least 0.9). This holds in each layer and each donor (cell 33). |
| results-sepsc-subset-increase | blocked (data_missing) | No sEPSC recordings. |
| fig5f-sepsc-frequency-unchanged | blocked (data_missing) | Same as results-sepsc-subset-increase. |
| fig5g-sepsc-unchanged-anova | blocked (data_missing) | Same as results-sepsc-subset-increase. |
| fig5j-eepsc-depression | blocked (data_missing) | No evoked EPSC recordings. |
| discussion-mc-mediate-inhibition | blocked (data_missing) | Every claim it depends on is blocked. |

**Check of the archive.** I queried the EBRAINS data proxy for this dataset's file list. It returns the same 34 objects the notebook prints: a data descriptor, the overview spreadsheet, a licence, and 15 L1 and 14 L2-3 ABF files. The largest ABF is 9.6 MB, which is far too small for 15 minutes or more of recording before, during and after DHPG. No part of any blocked claim can be tested. The step recordings could show cell identity (Martinotti against fast-spiking, cell 11), but no claim tests that.

**B. Problems**

1. **[affects a conclusion]** `kroon2019.allen_expression`, cells 25 to 29: CPM is computed only as exon plus intron counts per million. The paper does not define CPM. Exon-only CPM is a plausible reading, and the notebook did not run it.
   - Cell 29 shows that GRM1 in L1 interneurons sits right at the threshold: the fraction above 1 CPM is 0.486 to 0.532, and the median GRM1 CPM is about 1 in L1 and 1.9 in SST L2-3.
   - Under exon-only counts, fig3g could flip to reproduced, and fig2h(a) could fail for GRM1, which would make fig2h not_reproduced.
   - The exon-plus-intron choice is defensible, since it is the release's own CPM criterion, but the outcome of two claims rests on it.
   - fig4d and fig5c are far from their thresholds and would not change.
2. **[does not affect a conclusion]** Claims file, not the notebook (reported, not corrected): the criteria for fig2h and fig3g are weak tests of the paper's words.
   - For fig2h, "strong" is tested as a median above 0 CPM.
   - For fig3g, "rarely" is tested as a fraction above 0 CPM below one half, on deep single-nucleus data that include intron reads. With those reads, almost any expressed gene is detected in most nuclei.
   - The paper plots log-CPM violins (Methods). Its "rarely" more plausibly refers to low levels, and GRM1 medians of about 1 CPM against GRM5 around 1000 would fit that.
   - The notebook applies the criteria as written, which is correct.
3. **[does not affect a conclusion]** Cell 25: the SST, PVALB and PAX6/LAMP5 groups are taken from the third word of the cluster name.
   - I could not run a synthetic test because pandas is not installed here.
   - By inspection the logic is right, and the marker counts in cell 23 add up to all 4164 GABAergic nuclei.
   - The 134 "GAD1" nuclei are left out of the PAX6/LAMP5 pool. That pool is used only in fig2h(b), where the comparison fails on PVALB anyway.
4. **[does not affect a conclusion]** fig2h: the result depends strongly on the layers chosen. The median GRM1 CPM of SST nuclei is 124.5 across all layers but 1.9 in L2-3. The notebook prints this as a variant. Under any layer reading, (b) still fails on PVALB GRM5.
5. **[does not affect a conclusion]** Cells 3 to 21 describe the dataset (duplicates, dates, patients against Table 1, descriptor mismatches). No claim rests on them. Every number comes from the loaded files.

**C. What I could not check**

- **CPM values.** I did not download the Allen release, so I could not check any CPM value independently. Adding the cell 25 table computed with exon-only CPM, alongside the current one, would settle B1.
- **Cluster mapping.** A printed list of every GABAergic cluster name and the marker it was assigned to would let the pooling in B3 be checked directly.
- **Release used by the paper.** The paper does not state which Allen release or which web-browser view it used. Whether it is the MTG 2018-06-14 release cannot be confirmed from the paper, and nothing would fix that short of a reply from the authors.
