The attempt is finished: of 26 claims, 17 are reproduced, 3 partially reproduced and 6 blocked. The entry's checks pass with 0 errors, it runs from a clean environment, and the handover package is built. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig1c-d1-prepost-ltd | reproduced | -32.28%, P = 0.00011 |
| fig1c-d2-prepost-no-change | reproduced | -12.81%, P = 0.128 |
| fig1c-d1-postpre-no-change | reproduced | -3.91%, P = 0.756 |
| fig1c-d2-postpre-no-change | reproduced | -3.84%, P = 0.569 |
| fig2b-d1-supralinear-calcium | blocked, data_missing | only ratios deposited |
| fig2b-d2-no-supralinear-calcium | blocked, data_missing | only ratios deposited |
| fig2c-nonlinearity-anova | reproduced | interaction F(1,20) = 20.17 |
| fig3a-nimodipine-blocks-ltd | reproduced | -4.15%; against control P = 0.00335 |
| fig3a-apv-spares-ltd | reproduced | -24.79%, P = 0.00066 |
| fig3b-skf-reduces-ltd | partially reproduced, assumed | -16.21% (paper -12.1); against control P = 0.021 |
| fig3b-skf-nimodipine-ltp | reproduced | +53.23%, P = 0.016 |
| fig3c-apv-spares-ltp | reproduced | +70.23%, P = 0.725, n = 4 |
| fig3c-nas-blocks-ltp | partially reproduced, assumed | no potentiation with NAS, but group test P = 0.126 |
| fig3e-nimodipine-blocks-supralinearity | reproduced | 1.253 against 1.030, P = 0.026 |
| fig3e-apv-spares-supralinearity | reproduced | 1.357, P = 0.337 |
| fig4a-rectification-increase | reproduced | 122.17% and 109.69% |
| fig4b-uncaged-dopamine-profile | blocked, data_missing | |
| fig4c-uncaged-dopamine-hyperpolarizes | reproduced | -14.78 against -0.216 mV |
| fig4e-dopamine-2s-ltp | partially reproduced, assumed | +27.19%, but P = 0.054 against control |
| fig4f-dopamine-2s-reverses-ltd | blocked, data_missing | |
| fig4f-dopamine-other-times-no-effect | blocked, data_missing | |
| fig4g-dopamine-other-times-no-ltp | reproduced | P = 0.65, 0.75, 0.69 |
| fig5d-theta-stimulation-releases-dopamine | blocked, data_missing | |
| fig5f-cortical-stimulation-bicuculline | reproduced | 11.63 nM, release in 2 of 7 recordings |
| fig5f-apv-reduces-dopamine | reproduced | 53.3% reduction |
| fig5f-own-protocol-no-dopamine | reproduced | zero in 4 of 4 recordings at 0.2 and 0.5 mA |

## 2. What was found

**Dataset**
- **Contents:** four workbooks hold per-cell values with the authors' SPSS output pasted beside them. Nearly every printed mean and test can be traced to specific cells.
- **Missing:** uncaging without nimodipine (Figure 4f), the calcium signals (2b), the voltammetry of uncaged dopamine (4b) and the theta stimulation (5d).
- **Averaging windows:** they differ between sheets, with no stated time origin.
- **Smaller problems:**
  - EPSPs are given only as percent of baseline.
  - No animals are named.
  - The sulpiride cells carry mixed labels.
  - Two of the six Figure 3e control values differ from the same spines in the Figure 2 sheet.

**Paper**
- **Figure 4e and 4g:** the printed P values and degrees of freedom come from tests against seven constants of 100, not the six control cells.
- **Figure 3d legend:** all six tests use a 12-15 min window, not the Methods' 10 to 20 min after pairing.
- **Figure 4g, +4 s:** the mean is -4.74% in the files but printed as +4.7%.

**Assumptions.** Each of these three outcomes would become "reproduced" under another reading shown in the notebook.
- **SKF:** "20-30 min" in the sheet is the Methods' window, counted from the start of pairing. The one group deposited trial by trial supports this.
- **NAS:** the 15-25 min window is used, because it gives the printed mean.
- **Figure 4e:** the control is the six-cell group in the Figure 4 file.

**Questions for the paper's authors**
1. From when are the window times counted, why was SKF averaged over 18-28 min, and which NAS window matches the Methods?
2. Which cells are the nimodipine control for Figures 4e and 4g, and was P = 0.009 meant to be against them?

I asked a reader no questions.

## 3. Protocol points

1. **Dataset settles a method:** the protocol does not say what to do when the dataset itself shows which test the paper ran. The claims file prefers tests in mV, but only percentages exist and they give the printed t. I recorded this as a deviation, not an assumption.
2. **Printed value from a different method:** there is no rule for a printed value that comes from a method other than the one in the Methods. I followed the criterion and showed the paper's actual choice as a variant.
3. **Pasted author statistics:** the protocol does not cover these. I used them only to trace where a printed number came from.
4. **Seven constants as a control:** the protocol has no category for a published test of this kind. I used `paper_inconsistency`.
5. **Mixed findings:** the window problem concerns both the data and the paper, so I recorded it as two findings.
6. **`finding-` cells:** "loads only what it needs" sits awkwardly with a shared loader. I made the loader read each workbook once, when first needed.
7. **Notebook and cell for tested claims:** the checker requires both for every tested claim, but the protocol's list of record fields does not say so.
8. **Embedded pictures:** the workbooks contain some that could not be opened without writing to disk. I looked at them only as coarse in-memory renderings and took no values from them.

## 4. Runtime and failures

- **Runtime:** the notebook takes 12 s, and the whole run took under 30 minutes.
- **Failures:** the first record failed the check because outcomes lacked their notebook and cell. That is fixed.
- **Other entries:** while looking up the Figshare id format I opened `entry.yaml` and `requirements.in` of `andreassen-2022`. I read no other attempt records, apart from the Fouke example you named, and no pilot notes.
