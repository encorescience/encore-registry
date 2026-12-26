The attempt is finished: 4 claims are reproduced, 2 partially, 2 not, and 19 are blocked. The main cause is that the choice-locked and outcome-locked files hold only the first trial of each patient. The entry is locked, passes its checks with no errors, and has been handed over; I committed nothing.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig1d-slower-punishment | partially reproduced | 1679 and 2180 ms against 1173 and 1726; p = 0.018 |
| fig1e-above-chance | reproduced | 0.654 and 0.603; t = 4.23 and 5.13 |
| fig1e-accuracy-no-difference | reproduced | t = 1.68, p = 0.137 |
| fig1g-last-four-trials | reproduced | 0.709 and 0.680 |
| fig1h-ql-better-than-random | reproduced | AIC 636.6 for the model, 732.0 for random; p = 0.014 |
| fig2c-qp-after-cue | partially reproduced, on an assumption | positive cluster, pc < 0.0001; estimate 0.054 against 0.39 |
| fig2c-no-qr-after-cue | not reproduced | Qr clusters overlap the window, pc about 0.001 and 0.003 |
| fig2c-qp-above-qr-after-cue | not reproduced | difference 0.033 against 0.41; pc 0.14 |
| fig2ab, fig2d (3), fig3 (7), figs5, figs6, fig4 (3), bms, figs2-s3 | blocked, `data_missing` (18) | see section 2 |
| figs4-cortex-similar | blocked, `other` | cortical data are not public |

No outcome changed over the five seeds.

## 2. The dataset, assumptions and questions

**Problems in the dataset**
- **Missing trials:** the choice-locked and outcome-locked files hold trial 1 only (major).
- **Missing frequencies:** only 4 to 12 Hz power is deposited (major).
- **Patient 3:** all six sites carry nearly the same signal, with correlations of 0.89 to 0.99 (major).
- **Site labels:** dipoles 1 to 6 are not mapped to side or nucleus (major).
- **Scaling:** the LFO is z-scored across trials, which is undocumented and differs from the Methods (major).
- **Minor:** excluded trials are not marked, the cue pair header does not match its values, and one reaction time is 0.

**Before the cue:** both the Qp and Qr associations are already present before the cue. Neither is significant with the 8 patients as the unit (p = 0.23 and 0.28).

**Assumption:** a loss counts as +1. With signed losses, fig2c-qp-after-cue would not be reproduced. The two "not reproduced" outcomes hold under every reading, though fig2c-no-qr-after-cue is marginal when Q and R are z-scored within each condition.

**Questions for the paper's authors**
- Were reaction times summarised as per-patient medians? Medians give 1172 and 1726 ms, matching the paper.
- Do losses enter the regressions as -1 or +1?
- Over which trials were Q and R z-scored, and which Q was used?
- In what units was the LFO regressed?

I also recorded that the paper's two AIC labels are swapped.

**Question for a reader:** should the median count as a reading for fig1d? If so, that claim would be reproduced.

## 3. Points where the protocol was unclear

1. **Data not public, claim marked `elsewhere`:** the protocol says such a claim should be `data: dataset` and `data_missing`, but the claims file says `elsewhere` and the checker rejects `data_missing`. I used `other`.
2. **Claims testable in part:** there is no rule for an absence claim where one of three epochs can be tested (figs2-s3). I blocked it and showed the cue-locked result, which finds no difference.
3. **Substitute measures:** nothing says whether data rebuilt from another file can decide a claim. I re-aligned 49% of the cue-locked trials to the choice. The result leans towards Figure 2d, but I showed it as exploratory only.
4. **Unknown scale:** there is no rule for expected estimates when the deposited data have a different scale. I applied the tolerance as written.
5. **Criterion narrower than the paper:** the fig1d criterion admits means only, where the paper does not say. It is unclear whether this is a misreading or a missing detail, so I asked a reader.
6. **Significance floor:** "overlaps the window" has no minimum. One reading of fig2c-no-qr-after-cue overlaps by a single time point, which I counted and flagged.

## 4. Runtime and failures

- The notebook runs in 46 s, and the whole session took about 16 minutes.
- The first check failed on point 1 above and passed once fixed.
- The paper's supplement could not be fetched (server error 500), so Table S1 and Figures S1 to S6 remain unread.
- My request for the paper's Source Data file also failed (503). It is not used, and I don't know what it holds.
- The zero of the LFO time axis could not be checked. Trial order was confirmed through the link with reaction time.
- The paired version of the nucleus and side test was not run.
