I wrote `claims/holtze-2021.yaml` with 25 claims. The quote checker reports 0 problems, and nothing is committed. I did not look at the dataset's data or files.

**Text read**
- **Paper:** the published article in full from Europe PMC (PMC8019946), including Methods and figure legends.
- **Supplement:** Data Sheet 1, which holds Figures S1 and S2.
- **Authors' code:** GitHub v1.2, commit `6f8f897`, archived on Zenodo as record 4626512.
- **Library code:** the artifact-rejection plugin at the version the paper names (TBT v2.5.0), and the current version of the EEGLAB filter function.

**Counts**

| Field | Claims |
|---|---|
| Quote | 25 of 25 |
| Criterion | 25 of 25 |
| Statistics | 16 |
| Expected values | 10 |

**Left open by the paper, with the readings named**
- **No P3 to control words:** the paper gives no test of the control words alone. The readings are the paper's P3 test against zero, or name against control.
- **"Posterior", "temporal" and "fronto-central" maps:** the paper gives no measure. The readings are where the strongest channel lies, or a comparison of regional means. The channel groupings are my own operational choice.
- **Control envelope has "no clear temporal profile":** this was judged by eye. The readings compare either the range or the maximum with the other two curves.
- **Increase "in both conditions":** the Methods mention tests per condition, but no results are reported. The readings are a positive median change, or significance in all four cases.
- **Continuity correction in the Wilcoxon tests:** neither the paper nor the code states one. I inferred its form from the printed Z values, and both forms are shown if they fall on different sides of 0.05.

**Where the Methods and code differ or one is silent**
- **Epoch rejection:** the Methods reject an epoch with more than two bad channels, but the code rejects at two or more. The Methods are followed and the code's rule is a variant.
- **Figure 3B:** the Methods average the detected names over both conditions, but the code plots the higher-intelligibility value only. The Methods are followed and the code's choice is a variant.
- **Peak maps:** the Methods use the last four blocks, but the code averages all five. The Methods are followed and the code's choice is a variant.
- **102 ms delay:** the Methods correct for it, but the code applies no shift. I take the deposited events as already corrected, with a shift each way as a variant.
- **Cross-correlation scaling:** only the code gives it, so the code is followed.

**Missing from the paper or code**
- No text that a claim needed was missing.
- The code lacks the Figure 3B correlation, the attended-against-ignored increase test, the 760 ms latency calculation and the questionnaire scoring. Those criteria rest on the text.
- Artifact components were chosen by eye, so the P3 and tracking claims need the authors' component lists, which the code reads from the dataset's `sourcedata` folder.
