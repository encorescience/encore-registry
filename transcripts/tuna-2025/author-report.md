The attempt on Tuna et al. (2025) is written, run and handed over. Of 56 claims, 23 are reproduced, 10 partially reproduced, 7 not reproduced and 16 blocked. The final clean run and the check passed with 0 errors. Nothing is committed or pushed, and I did not verify my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption about a method the paper leaves open.

| Outcome | Claims |
|---|---|
| Reproduced (23) | fig2e-habituation-cs-response, fig2j-conditioning-cs-evoked, fig2k-us-evoked, fig2m-cs-onset-decreases*, fig2n-cs-offset-decreases*, fig3h-extinction-transitions, fig3l-retrieval-transitions, fig3n-activity-leads-termination*, fig3op-slope-same*, fig4c-units-habituation-freezing*, fig4c-units-conditioning-freezing*, figs1b-units-conditioning-sex*, fig4c-units-retrieval-freezing*, fig4c-units-context-freezing*, fig4d-habituation-units-unresponsive, fig4d-conditioning-cs-us-similar*, fig4d-extinction-offset-decreases*, results-cs-latency*, fig4f-all-units-onset*, fig6a-initiation-decrease*, fig6a-termination-not-significant*, fig6b-firing-lower-in-freezing*, figs4b-extinction-firing-lower-in-freezing* |
| Partially reproduced (10) | fig3a-context-freezing, fig4c-units-extinction-freezing*, fig4e-conditioning-response-types*, fig4d-extinction-onset-decreases*, fig4d-retrieval-responsive-units*, fig5-extinction-cell-types, fig6c-six-clusters*, fig6de-opposite-clusters*, figs4a-extinction-transitions*, figs4c-extinction-clusters* |
| Not reproduced (7) | fig2jk-stimulus-by-trials*, fig2mn-retrieval-low*, fig3n-closer-in-retrieval, fig4i-retrieval-negative-slope*, fig4g-all-units-offset*, figs3-cs-clusters, figs3-matched-onset-offset |
| Blocked, all `data_missing` (16) | five human claims (fig1b ×3, fig1c, fig1d); fig2d ×4, figs1a, fig2o, figs2b, figs2d; fig3d, fig3ei, fig4h (numbers shown for these last three) |

Read these with care:
- **fig6b and figs4b:** the assumed reading of "peak" is significant by construction, in 100 of 100 random shifts of the bout times. The real difference is larger than in any shift. figs4b has no main effect under the other readings.
- **fig2mn:** four of the six main readings reproduce it. The one the claims file calls best supported does not.
- **fig2m and fig2n:** they mostly fail with a single dF/F fit over the session, which is a variant.

## 2. Dataset, assumptions and questions

**Dataset (critical, both corrected in the analysis)**
- `shock_onset_selected` marks the shock's end in nine RErec conditioning files.
- `tone_onset_selected` marks the tone's end in eight RErec retrieval files. Used as deposited, 2 of 72 units respond instead of 12.

**Dataset (major)**
- Photometry freezing scores are missing for conditioning, cued extinction and retrieval, and for 6 of 9 rats in habituation.
- Sessions, sorted units and continuous recordings are missing for some electrophysiology rats.
- The apparent load cell channel, `FP64`, has no label or scale.
- Eight habituation files lack a marker for the first tone.
- The timing of the RErec retrieval session could not be established.

The record also has eight minor findings, such as the photometry sampling rate and conversion factors.

**Assumptions, each also a question for the paper's authors**
1. Photometry responses: the maximum in the 2 s after the event, z-scored to the 2 s before it.
2. Unit z-scores: taken on the trial-averaged histogram against the 5 s before each CS. I chose this because only it gives counts of responsive units near the paper's.
3. Peak firing: the maximum outside freezing and the minimum inside it.
4. Freezing termination: normalized to the window's own first second.
5. Smoothing before the third derivative: 150 ms.
6. Load cell: channel `FP64`, with its clipping range as 100 percent.

One more finding about the paper: the error degrees of freedom printed for the Stimulus x Trials test fit an ANOVA that ignores rat, not the repeated-measures ANOVA it names.

I asked a reader no questions.

## 3. Protocol points

1. There is no rule for claims of absence with too few animals. I blocked fig2d habituation and fig3d (3 rats each).
2. A claim that depends on a blocked one must be blocked, even when its own comparison can be run. I blocked fig3ei and showed that comparison, which agrees with the paper.
3. There is no rule for a criterion that the remaining data cannot meet. I blocked fig4h (20 of 44 points) and showed the result.
4. There is no rule for a best-supported reading that makes an effect by construction. I applied the criterion, added the shifted control and stated the caveat.
5. It does not say whether matching the paper's reported counts may decide between readings. I did this for the unit z-scores and said so.
6. It does not say how to handle wrong event markers. I corrected them, showed the uncorrected result for the main unit counts and recorded findings.
7. `assumed` is defined for methods the paper leaves open. I also used it for the unlabelled load cell channel.
8. It does not say which value to put in `measured` when no reading matches. I used the first reading listed, or the adopted one.
9. The severity scale does not fit data the dataset never claims to hold. I rated the missing human data minor.

## 4. Runtime and failures

- The notebook takes about 3.5 minutes, of which about 70 s is loading the 179 files. The run finished at 03:38 UTC, well before the limit.
- The paper's Supplementary Data file returned HTTP 503 twice, so it was not used. It could settle several of the questions above.
- The first mixed-model fit did not converge, so I replaced it with a direct REML fit in the helper.

The entry is in `entries/tuna-2025/`, the record is `attempts/tuna-2025-01.yaml`, and the verifier's package is in `executed/tuna-2025/handover/`.
