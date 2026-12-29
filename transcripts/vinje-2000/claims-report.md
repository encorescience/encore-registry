I wrote `claims/vinje-2000.yaml`: 20 claims, all with quotes. `claims_check.py` reports 0 problems. I did not commit it.

**Text read:** the version of record (*Science* 287, 1273–1276), in full. The Methods are the paper's numbered notes 9 to 24. The paper has no supplement and links no code. I also read the dataset's readme, but none of its data.

**Counts:** 20 quotes, 7 claims with statistics, 20 with criteria and 11 with expected values. All tolerances are 10%, because the paper gives no spread for any number.

**Read from a figure:** the text gives no counts of significant neurons for Fig. 2. I took them from the bar heights in the PDF: 25 of 39, 22 of 30 and 33 of 38. The bars add up to the printed n in each panel.

**Details the paper leaves open, with the readings named:**

| Detail | Readings |
|---|---|
| What the randomization tests permute | Size labels across neurons, exchange within neurons, or a trend over sizes; for one neuron, trials or frame responses; for pairs, pairs or neurons |
| One sparseness value for a neuron with several movies | All frames together, or per movie then averaged |
| Fixation averages | No delay or the peak response latency; saccade frames dropped or kept |
| Suppression to excitation ratio (4.5 to 1) | Frame counts, or summed response change |
| Ring effect (8%) | Relative change, or percentage points |
| Free-viewing regression | With an intercept, or through the origin |
| Kurtosis | With or without subtracting 3; trial-averaged responses or single-trial counts |
| Neuron pairs | All eligible pairs, or a random draw of 400 and 241 |
| Movie size for the Fig. 4 example neurons | 2x, 3x or 4x the classical receptive field |

One-sided or two-sided testing is never stated. I chose two-sided with the direction also required, and the file says so.

**Missing from the paper:**
- **Example neurons:** those in Figs. 1 and 4 are not named, so they can be tested only if identified independently.
- **Di Lorenzo's discrimination index:** it is cited but not defined. Without the formula, that claim is at most partially reproduced.
- **Gratings against movies:** no P-value, threshold or pairing is given. I judge it at 0.05 for each size, with the alternatives as variants.
- **No measure or test:** none is given for excitation at fixation onset or for the diversity of surround (nCRF) domains. Those two outcomes rest on a stated assumption. Saturation also has no test, so it is judged on the reported means.
- **Subset of 36 cells:** the paper does not say how it was chosen.

The schema has no "≤", so the paper's "P ≤ 0.001" is recorded as "<" and noted in the file's opening comment.
