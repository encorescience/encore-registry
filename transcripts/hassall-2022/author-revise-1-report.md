Round 1 of `hassall-2022-01` is answered and recorded, and no outcome changed: 20 claims are reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. The entry re-ran from a clean environment (15 and 3.5 minutes) and passes its checks. All earlier numbers came out the same.

The verifier's table agrees with every outcome. Its opening count (19 reproduced, 7 partial) does not match that table, so I recorded the table.

## What the new analyses show
- **Model fit (point 1):** the verifier is right that this test can hardly fail. It also favours the model with a scaled component on surrogate EEG that has none. On held-out contiguous data that model is not better in any task. The three outcomes follow the paper's test, and the text now says they are not evidence for a scaled component.
- **PCA variance gap (point 7):** this is explained. With no penalty in the regression and all 32 channels in the PCA, all six production values of SI Table 5 fall within tolerance. The claim stays not reproduced, because the criterion uses the penalised regression. The question to the authors now asks about this.
- **Low production variance inflation (point 7):** a few very long response times cause it.
- **Channel mismatch (point 10):** confirmed in the paper's code, which reads F2, not C1, for two of the three decision-making signals. The scaling-index claim holds either way.
- **Scaling index (point 5):** formula (a) can favour scaled-only EEG when nothing is scaled. In decision making, formula (b) does too, in 4 of 5 surrogates.
- **ICA of sub-11 and sub-12 (point 8):** without these two participants, `fig3a`, `fig3ab-topographies-distinct` and `fig4b` would get a lower outcome. Their notes say so.

## Other corrections
- **P1 or P2 (point 3):** the notebook now compares both readings with SI Fig. 9 before the claims that depend on the choice. Only P2 matches the figure.
- **Pre-probe claim (point 4):** its scaled part depends on the thresholds; at alpha 0.05 in both tasks the contrast disappears.
- **Smaller points (6, 9, 11):**
  - The paper's intervals for removed samples divide the SD by n.
  - `fig3b` and `sifig4` are described as borderline.
  - The decision map is also shown without NFPz.
- **Added to the record:** four findings about the paper (16 to 19), a reworded finding 11, and one question for a reader on the channel mismatch in `questions/hassall-2022.yaml`.

## Kept as it was
- **Joint claims (point 2):** both `fig3cd` claims stay blocked, because they depend on a blocked claim. The notebook explains why "partial" does not apply.
- **Partial outcomes:** `fig4d-original-is-mixture-decision` and `fig5e` stay partial, as in the verifier's table. The text notes that a strict reading would give not reproduced.

## Not done
- ICA and ICLabel were not compared with EEGLAB itself. The removed components are listed with their maps and class probabilities instead.
- The verifier's synthetic design for the prediction task was not run, since it would not test the data.
- Deleting my temporary files outside the repository was denied, so they remain in the temp directory.
