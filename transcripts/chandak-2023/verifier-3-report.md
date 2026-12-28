# Verifier report, round 3: chandak-2023

The attempt record has one `proposed` entry among its 37 outcomes, on `supp6-manifolds-in-behaving-locusts`. I reviewed only that. I read the notebook's code and stored outputs, and did not re-run it or download the data.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `supp6-manifolds-in-behaving-locusts` (recorded: partially reproduced) | not reproduced | **Yes** | – | With the Methods' baseline, neither part of the criterion holds (cell 66). The first component before training holds 24.19%, below the 24.84 limit. The OFF separation falls from -3.02 to -11.79 degrees, where the criterion needs it positive and larger after training. |

## Checks

**The numbers derive from the data.**
- Cell 3 loads the deposited before- and after-training arrays (6 odorants, 20 locusts, 200 bins).
- Cell 66 computes the variances and angles from them. The paper's four values are used only for comparison.
- The PCA input is the six odorants' 160-bin responses joined, over 20 locusts, as the criterion asks.
- The Methods version subtracts bins 21 to 40. The mean signal in cell 3 is flat to bin 40 and rises at bin 41, so this is the 1 s before the odor.

**The criterion is applied as written.** It is "reproduced" when both parts hold and "partially reproduced" when one does.

| Version (cell 66) | Variances within tolerance | ON separation, before to after | OFF separation, before to after | Parts that hold |
|---|---|---|---|---|
| **Methods: 1 s baseline, no extra smoothing** | 3 of 4 | -5.08 to +9.23 | -3.02 to -11.79 | **none** |
| Script: bins 11 to 20, five-bin smoothing | 4 of 4 | -1.21 to +10.09 | +2.51 to -10.73 | variances |
| Script's baseline only | 3 of 4 | -1.69 to +11.16 | +1.43 to -10.41 | none |
| Script's smoothing only | 3 of 4 | -5.52 to +7.63 | -4.44 to -12.95 | none |

- The variance part needs all four values, so 3 of 4 does not meet it.
- The separation part needs both periods, so the ON result alone does not meet it.
- Only the script's two changes together give "partially reproduced".

**The choice was not made to reach the result.**
- The Methods state the baseline: "the mean of 1 s baseline prior to odor presentation". The criterion refers to that Methods section.
- The claims file header says "Methods first, then the paper's code", and only for details left open. The baseline is not open.
- Cell 0 states the same rule, and it was already applied to `fig3b-dendrogram-on`.
- The proposal follows my round-2 objection and lowers the outcome. All four versions are shown.

## Reservations (none changes my answer)

1. **The miss is narrow, and the script matches exactly.**
   - 24.19 is 0.65 points below the limit, and the script gives all four printed values. The published figure was therefore very probably made with the script's settings.
   - "Not reproduced" here means that the stated method does not give the printed variances, and that the overlap finding fails in the OFF period. It does not mean the figure cannot be regenerated from the deposit.
   - The conclusion should keep the exact match, the 3 of 4 variances and the ON increase.
2. **The Methods are slightly ambiguous on smoothing.**
   - They say the PCA "followed a similar approach as mentioned above". The earlier PCA section smooths trajectories with a three-point moving average.
   - That section describes it for the projected trajectories, after the variances are fixed, so I read it as not applying. A three-point version before the PCA was not run.
   - It could matter only if it brought all four variances within tolerance. With the 1 s baseline, five-bin smoothing puts the last one at 23.27%, above its limit of 21.70.
3. **The overlap measure is still an assumption.** The paper gives none, and the criterion chose the net angle. `assumed: true` should stay. The variance failure does not depend on it.

## Claims file

I found no misreading of the paper that affects this claim. The criterion cites the Methods for the baseline without giving its 1 s length, which is an omission. The supplementary legend supports the quote and the 20 locusts. The legend's text does not include the axis percentages, and I did not check them against the figure image.

## If the change is adopted

These places still describe the old outcome or the script's values:
- **Record:** `outcome`, `measured` (now 27.6, 15.05, 28.64, 19.73; the Methods' values are 24.19, 15.67, 25.88, 21.03), the notes, and the deviation that begins "The recorded values use the authors' script".
- **Notebook:** cell 0 ("One outcome does not yet follow this rule"), cell 67, and cell 144 (the table row and the paragraph on how the analysis differs).
- **README:** the table row and the paragraph on the proposed change. Supplementary Figure 6 should also join the list of printed results that appear only with the authors' code.
