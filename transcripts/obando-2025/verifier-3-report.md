**Verifier report, round 3: obando-2025-01**

The attempt record has one proposed change of outcome, on figs21-decaying-threshold-block2 (line 402 of `obando-2025-01.yaml`). No other claim has a `proposed` entry. The claims file has 31 claims; for this one, the criterion's own wording is: "Reproduced when all three hold."

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| figs21-decaying-threshold-block2 | not_reproduced | Yes | — | See below. |

**Why I agree (cells 91–93)**

- **The numbers come from the data.** Cell 91 computes the model's Block 2 values with the Table S10 / code settings. The decay rates are 1.1891/5000 and 1.1891/1500, A = 0.01, and the run starts from the Block 1 starting thresholds and skill. The data are binned from the trial table, both for all 195 participants and for the 159 included.
  - Cell 92 runs the paper's own `model_v_data_plots.ipynb` cell 19 code. It gives exactly the port's values (maximum difference 0.0e+00), so the model's result comes from the paper's model, not from the port.
  - I recomputed one bin by hand. In the 195 set, at 10% coherence, bin 3 is 0.535 ± 1.96 × 0.015, which gives 0.506 to 0.564. That interval excludes 0.5 and is not inside 0.45 to 0.55, so the bin is correctly counted as not near 0.5.
- **Condition 3 fails under every reading** (same order of conditions at the start of Block 2). In the cell 91 output, the model's first-bin decision times are 0.868, 0.975 and 0.932 s for 5, 10 and 15%, an order of 5 < 15 < 10. The data give 0.828, 0.906 and 0.958 s (195) and 0.880, 0.942 and 0.999 s (159), both 5 < 10 < 15.
  - The variant that starts Block 2 from the end of Block 1 has the same model order.
  - The cell 92 sensitivity check shows the order depends on the starting thresholds from the code's qualitative fit (0.98, 1.08, 1.07). Those thresholds come from the paper's code, not from the attempt, so nothing was chosen to make the result come out either way.
- **Condition 1 fails under reading (i)** (error rates near 0.5 throughout). Cell 92 prints 19 of 24 bins near 0.5 (195) and 20 of 24 (159). Reading (i) is the one the attempt chose, before this claim, for the same words in figs6-lapses-long-decision-times. Only reading (ii) gives 24 of 24, and switching to it for this claim alone is the inconsistency I raised in round 2.
- **Condition 2 holds** (decision times falling). In cell 91, the last bin is below the first in every condition, in the data and in the model's main run.
- **The criterion is applied as written.** It says "Reproduced when all three hold" and defines no partial outcome. At least one condition fails under every reading, and two fail under the attempt's own reading. So not_reproduced is the outcome the criterion gives. This matches what I recorded in rounds 1 and 2, and the proposal's reason states my position accurately.

**Claims-file note (reported, not corrected)**

The paper's own Fig. S21 code produces the same mismatch in order (cell 92), yet the authors call the fit "qualitatively matched". The criterion's third condition, the same order at the start of Block 2, therefore probably reads the paper more strictly than the paper intends. The attempt record already puts this question to a reader. It does not change the outcome under the criterion as written.
