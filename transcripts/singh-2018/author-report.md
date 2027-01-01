The reproduction attempt on Singh et al. (2018) is finished: of the paper's 54 claims, 42 are reproduced, 7 partially reproduced and 5 not reproduced. None is blocked. Lock, check, run and handover all succeeded, and nothing was committed.

## 1. Outcomes

I added one claim of my own, `link-rest-participants`, which checks that the two datasets hold the same people. It is reproduced.

† The outcome rests on an assumption. ‡ The outcome changes with the random seed.

| Claim | Outcome |
|---|---|
| table1-groups-matched, table1-bdi-higher-in-pd | reproduced |
| fig1b-rt-conflict, fig1b-rt-no-group-effect, fig1c-error-rates-similar, fig1d-post-error-slowing, fig1d-post-error-no-group-effect | reproduced |
| rt-no-prior-congruency-effect | **partial**: no interaction with PD, but a large effect of the previous trial |
| fig2a-rest-theta-no-difference, fig2b-baseline-theta-no-difference, fig2b-baseline-alpha-differs | reproduced |
| fig2a-rest-alpha-higher-in-pd | **not reproduced**: p = 0.066 with 50 of 56 people |
| fig3c-cue-erp-no-effects, fig3f-cue-theta-alpha-attenuated, fig3gh-cue-conflict-theta-both-groups, fig3ij-cue-conflict-no-interaction, fig3j-cue-conflict-theta | reproduced |
| fig3j-cue-theta-lower-in-pd†, fig3m-cue-conflict-topography† | reproduced |
| fig4c-response-erp-conflict | **not reproduced**: p = 0.23, paper 0.051 |
| fig4c-response-erp-no-group-effect, fig4f-response-theta-alpha-attenuated, fig4i-response-conflict-no-cluster | reproduced |
| fig4j-response-conflict-theta, fig4j-response-theta-lower-in-pd, fig4j-response-conflict-interaction (fragile) | reproduced |
| fig4gh-response-conflict-controls-only† | **partial**: patients show the effect too |
| fig4m-response-conflict-topography† | **not reproduced**: 7 of 8 readings give partial |
| fig5c-error-erp† | **partial**: an extra group effect, p = 0.048 |
| fig5d-error-correct-theta-alpha-attenuated, fig5f-error-theta, fig5f-error-theta-lower-in-pd, fig5g-error-topography† | reproduced |
| fig5ef-error-no-interaction | **not reproduced**: a cluster at p = 0.002, absent with the script's wider epochs (p = 0.10) |
| fig6c-post-error-erp† | **partial**: an extra group effect, p = 0.0498 |
| fig6e-post-error-theta†, fig6e-post-error-theta-lower-in-pd, fig6e-post-error-interaction | reproduced |
| fig6f-post-error-topography† | **partial**: the largest difference is at AFz, not a central electrode |
| fig6g-post-error-theta-disease-duration† | **not reproduced**: rho = 0.34, p = 0.073 |
| fig7-off-group-effects, fig7-off-interactions | reproduced |
| fig7-off-condition-effects | **partial**: the error effect is missing, p = 0.084 |
| fig8abc-no-medication-effect, fig8abc-condition-effects, fig8d-post-error-on-against-off | reproduced |
| off-no-correlation-disease-duration, no-correlation-updrs†, visit-number-no-effect, figs1-itpc-reduced-to-responses | reproduced |
| fig9-combined-classification†, fig9-single-theta-classification†, fig9-alpha-classification‡ | reproduced |
| figs2-classification-robust†‡ | **partial**: 6 of 7 variants |

## 2. Dataset, assumptions and questions

**Data problems**
- **Participant 824, ON session:** electrode Cz is unusable for the first 92 trials, and the metadata do not say so.
- **Participant 820:** the dataset's own files disagree on which session was ON.
- **Half recordings:** 814 OFF and control 896 have two of the four blocks.
- **Behaviour files:** three are copies of others.
- **Smaller problems:**
  - Sex codes are reversed for three patients in one table.
  - AFz of control 895 carries large artefacts.
  - The doubled response deadlines are not documented.
- **Event timing:** the check that events share the EEG's clock passed in 68 of 83 recordings. The signal was too weak to tell in the other 15, which the notebook names.
- **Resting EEG:** it is in OPENNEURO:ds003490 1.1.0, for 50 of the 56 people. **The paper should be listed on that dataset.**

**Paper problems**
- **Figure 6G:** the authors' typed list gives p = 0.034, with participant 827 set to the group mean. Their deposited sheet has a different value for 827 and gives p = 0.088.
- **Figure 9:** the "sensitivity" reported for single features is the share of controls classified correctly.

**Assumptions when readings disagree**
- Blink components are chosen by correlation with the eye channel (VEOG).
- Participant 824 is replaced by the group mean.
- Participant 820's order follows `participants.tsv`.
- The previous trial is defined as in the authors' script.
- Labels are swapped within participants for paired tests.
- Chance is the binomial range for 28 people. I chose this after seeing both results, and the record says so.

**Questions for the paper's authors**
- What rule, or which ICA weights, identified the blink components?
- How were 824 and 827 handled, and which session of 820 was ON?
- Which trial counts as the previous one?
- How were labels shuffled in the paired tests?
- Which latencies were used for Figure 6C?
- Does the previous-trial sentence mean only the interaction with PD?
- What counts as chance, and which group's accuracy is "sensitivity"?
- What limits were meant by "few", "similar", "central" and "highly stable"?

I asked no reader any questions.

## 3. Protocol points

1. **Second dataset not listed for the paper.** The protocol says to put it under `inputs`, but findings about it have no clear home. I filed the missing recordings under ds003509.
2. **Seed-sensitive outcomes inside multi-reading claims.** It is unclear whether every reading needs five seeds. I ran five for the adopted reading only.
3. **Choosing between a criterion's readings after seeing results.** The protocol does not address this. I disclosed it for the chance level.
4. **Variant that changes an outcome but does not decide it (`fig5ef`).** No field exists for this, so I put it in the notes and the summary.
5. **Text edits force a full re-run.** Changing one sentence in the notebook cost 70 minutes. I drafted conclusions from cached results first, then checked them against the executed copy.
6. **`data:` when a claim uses only the second dataset.** I used `elsewhere` for Table 1, resting EEG and alpha alone, and `with_inputs` for the mixed classifiers.

## 4. Runtime and failures

- **Runtime:** the main notebook took 40 minutes and the variant notebook 29. I ran both in full twice, and every outcome matched the record each time.
- **Unusable recordings:** 824's ON session could not be cleaned in either notebook. Control 911 could not be cleaned in the variant only.
- **Development failure:** one 29-minute trial of the variant crashed on control 911. I fixed the cause before the full runs.
