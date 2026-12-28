I answered both questions in `questions/chen-2026.yaml` (dated 2026-12-28). Neither shows a misreading, so `claims/chen-2026.yaml` is unchanged.

| Question | Claims file changed | Answer |
|---|---|---|
| `fig6f-anxa1-spontaneous-per-mouse` (also covers `source-data-link` part 4, `fig6f-anxa1-spontaneous-reduced` and `supp8c-calb1-spontaneous-not-reduced`) | No | The Methods only scale the integral "to the same unit as evoked integrals", and the paper's code takes a plain trapezoid integral with no division by duration. The author can show the divided version as a variant. |
| `fig2b-rab3-phosphorylation` | No | The paper names no normalisation for the synaptosome phosphopeptides, and its deposited code starts from a finished fold-change table. This is a missing method detail, so the author settles it (Author, step 1.6). |

- **Evidence not used:** I did not check or use the attempt's own results quoted in the questions, such as the match to the published values and the counts after median normalisation. The answers say so.
- **Quote check:** `tools/claims_check.py` found all 18 quotes. It reports one problem, the p-value 0.47779695 in `fig6e-anxa1-evoked-per-mouse`. I confirmed by reading that this value is printed in the Figure 6E legend for mouse 3743, so it needs no fix.
- **Code read:** I read the photometry code at GitHub commit d34558f. The two scripts that detect and integrate the transients are identical in the Zenodo archive.

Nothing was committed or pushed.
