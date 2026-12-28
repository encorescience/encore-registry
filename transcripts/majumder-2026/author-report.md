The reproduction attempt for Majumder et al. (2026) is finished. Of 65 claims, 28 are reproduced, 14 partially reproduced, 10 not reproduced and 13 blocked. The entry locks, checks and runs cleanly, and the handover for the verifier is built. Nothing is committed.

I did not verify my own work. My files are `entries/majumder-2026/` and `attempts/majumder-2026-01.yaml`. `git status` also shows `tools/` changes that were there before I started, and untracked dotfiles and a `scripts` entry at the repository root that are not part of the entry.

## 1. Outcomes

Markers: **A** means the outcome rests on a stated assumption. **S** means it is not the same under all five seeds.

| Claim | Outcome | Main reason when not fully reproduced |
|---|---|---|
| fig1b-delay-learning | reproduced | |
| fig1c-alm-paaip2-blocks-learning | reproduced | |
| fig1c-light-alone-no-effect | reproduced | |
| fig1c-m1-no-block | reproduced | |
| figs1k-after-reward-light | reproduced | |
| figs1gi-variability-unchanged | reproduced | |
| fig1d-cue-association | reproduced | |
| fig1f-camk2a-cko | reproduced | |
| fig2c-pt-required | reproduced | |
| fig2c-it-ct-not-required | reproduced | |
| fig2g-crispr-ko | reproduced | |
| fig2h-cofilin-ptupper | reproduced | |
| fig2h-cofilin-it-ct | reproduced | |
| fig2j-pt-cortexwide-cko | reproduced | |
| fig2j-it-cortexwide-cko | reproduced | |
| fig4eh-two-attractor-model | reproduced | |
| figs13h-model-angle-limits-lick-time | reproduced | |
| figs9a-task-modulated-stable | reproduced | |
| figs10c-prelick-invariant | reproduced | |
| fig3l-lick-time-encoding | reproduced (A) | |
| fig3o-shuffle-control | reproduced | |
| fig3p-trial-coefficient-expert | reproduced | |
| figs10d-population-correlation | reproduced | |
| figs13de-uncued-licks | reproduced (S) | |
| figs13a-behaviour-in-recordings | reproduced | |
| fig6c-ptlower-lick-time-coefficient | reproduced (S) | |
| fig6d-trial-coefficient-similar | reproduced | |
| fig6e-predictive-mode-preserved | reproduced | |
| figs1j-weber | partially | Expert slope is 1.91, expected 1.00 |
| recording-counts | partially | 10 of 30 control mice are deposited; IT has 934 cells, not 741 |
| fig3ce-cue-response-predicts-lick | partially | Holds on days 1-2 and day 3; days 5-6 are missing |
| fig3i-slope-days12 | partially | Slope is -8.6, expected -11.4 ± 1.7 |
| fig3h-intercept-falls | partially (S) | Expert part passes; days 5-6 are missing |
| fig3f-expert-cue-response | partially (S) | Holds without days 5-6 |
| fig3o-lick-time-coefficient-shrinks | partially | Below day 0 throughout; the later fall is untestable |
| figs9-baseline-prelick | partially | Lick-time encoding is above 0.05 on days 1-2 |
| fig4a-predictive-mode | partially (A, S) | No-lick response is not below the latest lick bin |
| fig4b-invariant-mode | partially (A, S) | Sustained part is not significant |
| figs12-two-modes-variance | partially | 69.7%, expected 55.1 ± 7.6 |
| figs9r-proportions-unchanged | partially (A, S) | Cue response (p = 0.036) and its CV (p = 0.049) differ |
| figs13g-ptlower-it-angle | partially (A) | PTlower passes; IT p = 0.078 |
| figs14-fast-spiking-similar | partially | Holds on days 1-2, not on day 3 |
| fig1e-expert-execution | not (A) | p = 0.033, driven by two sessions |
| fig3i-slope-flattens | not | Expert slope is flatter, p = 0.33 |
| fig3f-expert-temporal-scaling | not | Neither reading separates experts from days 1-2 |
| fig3m-trial-encoding-stable | not (A) | Kruskal-Wallis over sessions, p < 0.001 |
| fig3n-bias-decays | not (S) | p = 0.016 against a level of 0.0125 |
| figs9e-cv-stable | not (A) | CV rises with training |
| fig4d-angle-amplitude | not (A, S) | p = 0.133 and 0.175 |
| fig6f-invariant-mode-reduced | not (A) | 13% against 39%, but p = 0.022 against a level of 0.0167 |
| fig6h-ptupper-angle-flat | not (S) | Control does not pass either (p = 0.100) |
| fig6i-it-dimensionality | not | Right direction, p = 0.054 |
| figs1f, figs3, figs6, figs3-4, fig3j, figs10i, fig5-tagged-counts, fig5g, fig5h, fig5i, fig5jk, figs12a | blocked, data missing | |
| fig2e-sltp-blocked | blocked, other | Not in the file the claim names |

## 2. The dataset, assumptions and questions

**Dataset findings**
- **Missing recordings (major):** 20 of the 30 control mice, all control sessions after day 3, the opto-tagging mice and labels, the expert paAIP2 mice and the videography are not there.
- **Undocumented light trials (major):** 28 files labelled WT hold 4,229 light trials that nothing describes. In mouse ZY93 the light clearly suppresses activity.
- **Counts (minor):** the IT counts equal the paper's exactly only without mouse SM252. The expert count is within one cell only without ZY93.
- **Metadata (minor):** the light fields are wrong or empty, the made-up trial clock is not stated, and some trial flags are incomplete.

**Paper findings**
- The Supplementary Table 3 p-values for Fig. 2j do not follow from the Source Data.
- The expert Weber slope printed in the legend does not follow from the Source Data.
- The published model code ramps the cue input down, while the Methods say it is constant.

**Assumptions and questions for the paper's authors**
1. Were the mode projections scaled per session (Methods) or once for the pooled cells (figure legends), and which cells entered? I scaled per session and used task-modulated cells. Pooled scaling reproduces Figs. 4a, 4b and 4d and Supplementary Fig. 13g.
2. How is "activity explained" reduced to one number? None of my 12 readings gives 55.1%.
3. What is the unit of the Kruskal-Wallis tests? I followed the claims file: sessions for proportions, cells for per-cell measures.
4. How is the CV taken when the mean response is negative? I used the absolute mean, because the panels plot only positive values.
5. What does the bootstrap in Fig. 1e resample? I assumed the mean within-session change.
6. Are the time-scaled rates per scaled second or per real second? Both were run.
7. Do the encoding proportions use all cells, and is the test paired? I assumed all cells, with the paired test as the main one.

I also left out ZY93's light trials. I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Chance level.** The protocol blocks a claim when the attempt's chance rate is far from the paper's. The paper draws 0.05 and my shuffle gives 0.0024. The paper's own bars fall well below 0.05, so I read its line as the nominal level and did not block.
2. **Data elsewhere but absent.** `fig2e` is marked `elsewhere`, but the named file lacks the data, and the checker forbids `data_missing` there. I used `other`.
3. **Absence claims with an open detail.** They are to be judged on the paper's test "as written", which does not help when the test itself is unclear (Fig. 1e, the CV). I treated these as assumptions.
4. **A missing stage.** There is no rule for criteria that name days the dataset lacks. I capped claims of change at partially reproduced, and judged claims of no change on the days present.
5. **Near misses.** "The criterion decides" conflicts with "effect present but weaker" as partially reproduced. I followed the criterion, so `fig3n` and `fig6f` are not reproduced.
6. **Values outside tolerance.** Nothing says whether a right-direction result outside tolerance is partial. I called it partial (`fig3i-slope-days12`, `figs12`).
7. **No main reading named.** `fig6f` lists open readings without a main one. I used the one named for `fig6e`.
8. **Undocumented conditions in the data.** The protocol does not say what to do with them. I excluded the light trials and showed the expert results without ZY93 where they decide a claim.

## 4. Runtime and failures

The notebook runs in about 4.5 minutes, and the work ended at 05:52 UTC, well before the deadline. The publisher's site returned errors and Europe PMC timed out, so I read the Source Data from PubMed Central's open-access copy, checked by MD5. Nothing failed in the final run.
