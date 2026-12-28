I've written `claims/lanfranco-2025.yaml`, and the quote checker reports 35 claims, 33 quotes, 37 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record (PMC12704745, open-access JATS from Europe PMC), with the Methods, the figure legends and the one supplement, the SI Appendix (SI Methods, Figs. S1 to S5, Tables S1 and S2). I opened SI pages 9 to 11 as images for two things the text leaves out:
- **Asynchrony levels:** Experiments 2 and 3 use 18, 36, 72 and 144 ms; only the figure axes say so.
- **Direction in Fig. S3A:** simultaneity d′ (Control Experiment 2) is higher than body ownership d′ (Experiment 1).

The main-text figures were not available as images, so I worked from their legends.

**Code:** the paper's only code link is OSF:fm96c, which is the dataset itself. I did not open it, because readers may not look at the dataset's files. So no detail is settled from the paper's code. The file names the published tools the analysis adapted (Maniscalco and Lau's type-2 SDT code, HMeta-d, HDDM via dockerHDDM, and the v-ratio of Desender et al. 2022), and tells the author to follow the OSF code where a detail is open.

**Counts:** 35 claims, all findings and all with a criterion. 33 have quotes; the two built from Table S2 are marked `inferred`. 24 carry statistics and 17 have expected values. All use `data: dataset`.

**Details left open, with the readings named:**
- **Edge correction:** (a) only rates of 0 or 1 are moved by half a trial; (b) half a trial is added to every cell.
- **Which d′:** (a) the 2AFC formula with 1/√2, from the Methods; (b) the maximum-likelihood fit's d′, Z(H) − Z(FA), which the Table S2 note and Fig. S3 legend say they used.
- **Padding in the meta-d′ fit:** none, or the toolbox default.
- **Hierarchical M-ratio:** (a) a separate fit per condition; (b) one repeated-measures fit.
- **Experiment 2 post hoc tests:** (a) Tukey HSD; (b) Bonferroni-corrected paired t-tests.
- **Experiment 2 per-touch tests against zero:** (a) trials pooled over asynchronies; (b) the mean of the per-asynchrony values.
- **Experiment 3 HDDM coding:** accuracy coding or stimulus coding.
- **Direction of the v-ratio:** the main text gives post-decision drift over decision drift, the SI the inverse. The main text's version, which is also the cited method's, is the main reading.
- **Design of the Experiment 3 "one-way ANOVAs":** (a) asynchrony as a between-groups factor; (b) repeated measures. Their degrees of freedom fit neither 65 nor 41 participants.
- **"Overwhelming preference" for "unclear" in Control Experiment 1:** (a) rating 1 is the most frequent; (b) rating 1 is more than half of all ratings.
- **Metacognitive bias definition:** the Methods don't define it beyond the fit, so the toolbox's candidates are named.

**Inconsistencies in the paper,** recorded and not resolved:
- Experiment 2 has 44 participants in the main text but 45 in the SI; the degrees of freedom fit 44.
- The Greenhouse–Geisser degrees of freedom for the Experiment 2 meta-d′ asynchrony effect don't fit 44 participants.
- The text says the 31 ms meta-d′ Bayes factor is above 10, but Fig. 2F gives 6.8 to 11.6 across priors.
- In Control Experiment 2, d = 0.183 at 88 ms is printed next to t(31) = 2.206, which would give about 0.39.
- The Fig. S2B and S2D legends are garbled.

**Missing:** nothing a claim needed is absent from the paper. The only gap is the analysis code, left unread under the protocol rule above.
