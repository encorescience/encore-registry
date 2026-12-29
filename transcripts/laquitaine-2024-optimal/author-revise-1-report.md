# Round 1 revision of `laquitaine-2024-optimal-01`

No outcome changed. Of 53 claims, 23 are reproduced, 5 partially reproduced, 3 not reproduced and 22 blocked. The verifier agreed with 52. The entry re-ran cleanly in about 12.5 minutes with 0 check errors, and nothing is committed.

## The one disagreement
**`fig4e-dmpfc-theta-model`:** I keep "not reproduced"; the verifier would give "partially reproduced".
- **Why I keep it:** under the reading closest to the Methods, high-gamma improves the model more than theta does, for all five seeds. The criterion allows "partial" only when theta is ahead.
- **What is now stated:** the eight readings split into 4 reproduced, 2 partial and 2 not reproduced. The notebook, notes and response all say so.

## What I added
- **Simulated label-shuffle null:** `fig2a-dmpfc-theta-rule` stays "not reproduced", but the result is not firm. One reading of four falls below 0.05 (p = 0.032) and the others give 0.064 to 0.200. The paper's own null needs single trials, which are not in the deposit.
- **Undescribed columns:** `BBG` is the noise regressor, which the deposited DIC tables name "Noise". `presstemporL` is the response time limit, so the blocked laterality and pre-rule claims stay blocked.
- **Course matching:** repeating it on the response-locked files gives the same low dmPFC counts. Two STN theta courses that should match a map also do not.
- **Behavioral models:** I ran a variant with the varied parameter at group level only, and the starting-point model still fits best.
- **Preceding-trial count:** a variant without the runs that have visible gaps keeps the switch costs within tolerance.

## What I corrected
- **Convergence:** the statement was wrong. The behavioral chains are now longer, and the largest R-hat is about 1.02.
- **`fig4c-starting-point-lower`:** the values are now 0.223 and 0.442. The old text came from an earlier run.
- **Conclusions that needed caveats:**
  - The peak-timing claims depend on the search interval.
  - The Figure S7 windows build in part of the lag.
  - Two of the response-locked passes come from broadband clusters.
  - The deposited neural fits match none of my refits.

## Question for a reader
I asked whether the beta window in `figs8a-dmpfc-beta-anticipation` is relative to the rule and not to the response. The claim is blocked either way.

## Not done
- **Supplement:** I could not read it because the Europe PMC download failed again, so those criteria still rest on the claims file.
- **Power windows:** the alternative windows for the neural models cannot be run, because the deposit has one value per trial and band.
- **Repeated "-219 ± 39 ms":** I added no reader question, since the claims file does not misread the paper there and the record already lists it as a finding.
