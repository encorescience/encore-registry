I wrote `claims/brys-2023.yaml` with 31 claims. The quote checker reports 31 quotes and 0 problems, and the file validates against the claims schema. Nothing is committed.

**Text read**
- The version of record, from Europe PMC (PMC10372079): main text, figure legends and Methods.
- The Supplementary Information PDF as extracted text: Tables S1 to S7 and Figures S1 to S12.
- I did not read Supplementary Data 1 (source data). There is no PDF of the main article.

**Code**
- The analysis code is "available upon reasonable request", so it is not public.
- I read the two linked repositories. `NRC-Lund/htrdetector` at fcd6395 agrees with the Methods for head-twitch detection; its demo uses a threshold of 0.3, and I followed the paper's 0.4. `NRC-Lund/ct-tools` at b07d645 covers electrode localisation only and settles no analysis choice.

**Counts**
- 31 claims, all with quotes.
- 14 claims carry statistics (19 statistical values), 14 have expected values, and all 31 have criteria.
- Three are claims of absence: no behaviour shared by both drug classes, no difference in HFO detection rate between the four psychedelics (Figure S8B), and no difference in entrainment strength between the 5-HT2A and NMDA classes.
- All claims use the dataset; there is no outside data.

**Details left open, with the readings named**
- **Drug grouping:** tested per class as the figures show; per drug, as the Methods' "for each drug" says, is a variant.
- **Nested ANOVA:** Matlab anovan, or an equivalent mixed model.
- **Missing equations:** the text drops the dB fractal formula and the peak model. I read dB fractal as 10·log10(S/S_fractal), and the model as the Gaussian from the Figure S7 legend plus a linear background for a4 and a5. IRASA resampling factors and the fitting range are standard choices.
- **HFO detection:** the thresholds are called "typical", so they may have varied; I used the stated values. Detection per hemisphere or with both hemispheres pooled.
- **HFO frequency:** a sample is either one detected window or the median per session.
- **Spike phase:** the band is 110 to 190 Hz or ±5 Hz around the HFO frequency. One phase per spike from several electrodes by circular mean, mean LFP, or pooling.
- **Neuron sets:** for preferred phase and kappa, either all units, units with kappa above 0.1, or entrained units.
- **Amplitude cross-correlation:** "clear HFO" channels above 15 µV or above 5 µV; compared per electrode pair or per structure combination.
- **Phase analysis:** the 5 µV criterion applies to both electrodes or to the pair's mean. Pairs with r below 0.5 excluded or included. The denominator for phase inversions is intrastructural pairs or all pairs with κ above 1.
- **Granger causality:** band mean or peak value within the band; all pairs, or only the Figure 5i pairs.
- **Thalamus comparison:** the test is not named; nested ANOVA or Wilcoxon rank sum.
- **Bhattacharyya distance:** read as the closed form between two bivariate normals fitted to each cluster.
- **Cell classification:** features standardized or not.
- **Prevalence classes:** the Results and the Figure S9 legend give slightly different bounds ("more than 33%" against "at least 33%"; "less than 5%" against "no more than 5%"); both are run.

**Inconsistencies and gaps in the paper**
- The Figure 2i legend says NMDA and amphetamine give IN inhibition and PC excitation. The Results say the opposite three times. The claim follows the Results.
- The paper reports 365 units; the EBRAINS description says 354, and that the data are cut to 30-minute baseline and drug windows.
- Without the main-article PDF, I could not read the per-structure classes in Figure 3g or the values in Figure 5k.
- Table S2 is garbled in the extracted text, and no claim needed it.
- Nothing a claim required is missing.
