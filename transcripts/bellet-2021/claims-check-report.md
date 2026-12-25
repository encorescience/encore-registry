**Checker:** `claims/bellet-2021.yaml: 38 claims, 38 quotes, 28 statistical values, 0 problems`. It gave the same result before and after my edits.

I checked the claims against the main text, the Methods, the legends, the tables, Figures 3 to 6 and S3 to S6, and the authors' code at v1.2. I did not open the dataset's data. No statement, expected value, tolerance or id changed, and no claims were added or removed. The main findings each have a claim, and none comes from outside the paper.

## Changes by claim
- **Header (M1, new variant V6), `figs5cd-interactions-main-effects`, `figs5ab-deviance-without-eye-movements`:** the Methods compute Figure S5 rates with a 50 ms moving window in 10 ms steps. The file had missed this. It is now the main method, and the Figure 3 rates are a variant.
- **`fig5-generalization-context`, `-local-deviance`, `-global-deviance`:** the same-pair test listed n as all 6 and 10 sessions. Monkey A had 4 pairs in 6 sessions, so some sessions have no same-pair partner. The n and criteria now say so.
- **`fig3af-stimulus-identity`:** the 0.9 bound is now applied after rounding to one decimal, because monkey H's own peaks in Figure 3F sit at about 0.9. This slightly loosens the criterion.
- **`fig2d-selectivity-types`:** the p-value correction also covers the six effects, as in the code.
- **`fig6c-deviance-not-adaptation`:** p < 0.01 is printed for panel B only. For panel C it comes from the code.
- **`figs6-change-decoder`:** the code leaves out 567 images in turn for this decoder, not 757.
- **`participation-ratio`:** I repaired an incomplete sentence; the method is the same.
- **Header, O1:** added that Table S1 does not exactly give the Results percentages.

## Still open
- **Selectivity percentages:** Table S1 gives about 38% classical selectivity, against 33% in the Results. The table rounds its p-values and lists 66 neurons, where the code prints 67. The expected values stay those of the Results.
- **Unprinted p-values:** the 0.01 recorded for Figures 6C and S6B is not printed for those panels.
- **Decision rules:** seven findings have no test in the paper, so their rules are the file's own. So are the bounds for partial reproduction throughout.
- **Method ambiguities:** O1 to O6 in the header cannot be settled from the paper and stay as named readings.

**Ready:** yes, `ready: true` is recorded under `checks`. Nothing was committed or pushed.
