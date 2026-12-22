I've finished steps 1 to 5 and the handover for lohuis-2022, and the entry check passes. The clean run of the notebook takes 432 s, and the handover package is in `executed/lohuis-2022/handover/`. Nothing is committed and the claims file is unchanged. Of the 25 claims, 11 were tested and 14 are blocked.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| behavior-reaction-times | reproduced (334.6 and 437.8 ms) |
| behavior-lateralized-licks | not reproduced (no reading gets near 10.5% and 14.9%) |
| fig1a-performance-increases-with-change | blocked, data_missing |
| fig1e-more-responsive-in-trained | partially reproduced (naive-mouse visual fraction is 6.5% or 5.6%, against 5 ± 0.5%) |
| fig1e-chi2-tests | reproduced, but only under one reading (reading a, r = 1) |
| fig1f-modulation-amplitude | reproduced |
| fig2-no-laterality | partially reproduced (5 of the 6 significant tests hold; laterality BF 0.37 to 0.55) |
| fig3-encoding-model-fit, fig3d, fig3e, fig3h | blocked, too_large (about 51 min per seed, 4.2 h for the five seeds) |
| fig4-decoding-sessions, table1-decoding-accuracy, fig4i | blocked, too_large (about 21 h) |
| fig5-tca-components | partially reproduced, seed-sensitive |
| fig6-ppc-silencing-effective | blocked, data_missing (40 PPC units in the dataset, against 134 in the paper) |
| fig7a-v1-inactivation-impairs-vision | partially reproduced, rests on an assumption |
| fig7a-ppc, fig7d, fig7f, fig8, fig9d-h, fig10 | blocked, data_missing |
| fig9b-history-predicts-choice | partially reproduced (sensory history BF < 3) |
| fig9c-choice-weights | reproduced |

## 2. Dataset, assumptions, questions

**Dataset.** I pinned v1.0, the only published version. The dataset holds recording sessions only:
- No psychometric sessions of trained mice.
- 4 sessions with PPC photostimulation, against the paper's 15.

With the paper's criteria I get 428 trained and 214 naive PPC neurons from 22 and 10 sessions of 11 and 3 mice. The paper reports 453 and 218 neurons, 32 sessions and 14 mice. The session and mouse totals (32 and 14) match. The three recorded findings about the data:
- The missing sessions above (major).
- The `t_unit` field says `s` in 147 of 186 session tables, while the values are microseconds (minor).
- Mice 2037, 2044 and 2045, and an experiment label "ChangeDetectionConflict2", appear nowhere in the dataset's documentation (minor).

**Assumption, fig7a-v1.** I used a maximum-likelihood fit, as in the authors' MATLAB code deposited with the dataset, and a prior scale of r = 0.707. Recomputing the paper's own Figure 7A Bayes factors from its Cohen's d fits r = 0.707 better than r = 1. Under r = 1 the claim would be reproduced: the auditory-threshold BF is 3.13 at r = 0.707 and 2.63 at r = 1.

**Questions for the paper's authors** (recorded as findings, none to a reader):
- Which prior scale was used for the Bayesian t-tests?
- Which 19 V1 sessions enter Figure 7A? I find 25 eligible.
- In the Figure 9B legend, the Cohen's d and Bayes factor for trial number (0.67, 41.92) and sensory history (1.34, 4.10) look swapped. A paired test gives the larger factor to the larger effect.

## 3. Protocol gaps

1. The claims file names "shared readings" (the prior scale) in its header. Some criteria say "under one reading" and others don't. For fig1e and fig2 I applied the criterion's any-reading rule. For fig7a I applied step 1.6 and recorded an assumption.
2. It isn't said whether the five-seed rule counts towards the time limit. One seed of the encoding model would fit under 60 min; five do not. I counted all five and blocked it as too_large.
3. When the dataset holds a small part of the sessions a claim needs (4 of 15), it is unclear whether that is a deviation ("one session of four") or data_missing. I blocked those claims as data_missing.
4. The authors' MATLAB code is deposited inside the dataset while the paper links none. I treated it as the paper's code for method details.
5. Editing only the conclusion text changes the entry's hash and forces a full re-run. For a 50-minute notebook that doubles the cost, and this is part of why fig3 was not run.
6. too_large needs an estimate timed during preparation, but preparation runs may not "supply a number in the record". I recorded the timings as estimates only.

## 4. Runtime and failures

The run took about 2 h 20 min (16:45 to 19:02 UTC). One exploratory command hung for an hour on slow numerical integration in the d′ fit and was killed by its timeout. I replaced the integration with a fixed grid. The scikit-learn solver was also non-deterministic until I fixed its random state. Nothing else failed.
