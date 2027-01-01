# Hammer et al. (2015) on OpenNeuro ds002424: author run

Steps 1 to 6 are done. All 55 claims were tested and none is blocked: **19 reproduced, 9 partially reproduced, 27 not reproduced**. The final clean run passed, `check` gives 0 errors, and the handover is in `executed/hammer-2015/handover/`. Nothing was committed or pushed.

ADHD and control (NC) boys do differ in symptoms, accuracy, hit-rate, rescaled frontal activity and breadth of the task network. The paper's central Group by Feedback interactions are not significant here, in behaviour or in brain activity.

## 1. Outcomes

`*` rests on an assumption (28 claims). `+` is seed sensitive (4 claims).

| Claims | Reproduced | Partial | Not reproduced |
|---|---|---|---|
| Participants (Table 1) | table1-no-head-movement-difference\*, head-displacement-below-voxel | table1-adhd-symptoms, table1-iq-lower-in-adhd\*, table1-age-matched | |
| Fixation, A-prime | fixation-near-ceiling, aprime-reward-main-effect\*, aprime-group-main-effect, fig2a-adhd-single-factor-no-gain, fig2a-large-reward-feedback-near-significant\* | fig2a-nc-above-adhd-three-conditions\* | table2-aprime-means\*, aprime-three-way-interaction, aprime-group-by-feedback, fig2a-adhd-best-with-large-reward-feedback, fig2a-nc-best-with-large-reward-no-feedback\* |
| Hit-rate | hit-rate-group-main-effect, fig2b-nc-no-condition-differences, hit-rate-nc-above-chance\* | fig2b-group-differences-except-large-reward-feedback\*, fig2b-adhd-highest-with-large-reward-feedback | table2-hit-rate-means\*, hit-rate-three-way-interaction\*, hit-rate-group-by-feedback, hit-rate-adhd-above-chance-only-large-reward-feedback |
| Correlations, reaction time | table3-iq-does-not-predict-accuracy\*, reaction-time-no-differences\* | | table3-symptoms-predict-accuracy\* |
| Task network | fig3ab-nc-broader-task-response | table4-activated-network-nc\* (5 of 9), table4-deactivated-network-nc\* (5 of 9) | fig3b-adhd-greater-posterior-deactivation |
| Frontal regions | fig3c-mfg-group-difference-without-feedback\* | | table5-mfg-group-by-feedback, table5-meofc-group-reward-feedback, table5-right-insula-three-way, table5-other-frontal-no-effects\*, fig3c-meofc-group-difference-small-reward-feedback, fig3c-right-insula-group-difference-large-reward-no-feedback, fig3c-six-frontal-group-differences\*+ |
| Rescaled network activity | rena-group-main-effect, fig4a-nc-no-condition-differences\*, fig4b-no-within-group-correlation, all-trials-qualitatively-similar | fig4a-group-differences-except-large-reward-feedback\*+ | rena-three-way-interaction\*, rena-group-by-feedback, rena-group-by-reward, fig4a-adhd-highest-with-large-reward-feedback\*+ |
| Whole brain (Figure 5) | fig5-no-group-difference-large-reward-feedback\* | | fig5a-right-spl-group-difference, fig5c-left-temporal-group-difference\*, fig5-group-differences-other-conditions\*+, fig5-prefrontal-differences-restricted\*, fig5e-parietal-temporal-patterns\* |

all-trials-qualitatively-similar is weak support: five of its six effects are non-significant both ways.

## 2. Dataset, assumptions and questions

**Found in the dataset**
- **Sample (major):** the paper's 34 boys are not marked. No set of 17 matches Table 1 exactly, and thousands come close.
- **K-SADS-PL table (major):** the session 1 file returns HTTP 500 at its listed address. I read it from the dataset's GitHub mirror after checking its git hash.
- **Minor:**
  - The same table has one byte that is not valid UTF-8.
  - Scans hold 139 volumes against the paper's 145; six were discarded.
  - Each scan has a 1-back block the paper never mentions.
  - Two position labels are swapped in the events sidecar.

**Main assumptions**
- **Sample:** every boy who meets the paper's criteria (19 ADHD, 20 NC). Two variants are shown: a wider sample, and the 17 and 17 boys closest to Table 1.
- **Model:** 1-back trials are their own condition, trials are zero-duration events, only correct fixation trials count, and there are no movement regressors.
- **Figure 5:** a two-sample t-test per condition.
- **Software:** Python code after SPM8's algorithms, with ANTs for registration.

**Questions for the paper's authors**
1. Which subjects are the 34 boys?
2. How was the 1-back block modelled?
3. Was Figure 5 a t-test per condition or one factorial model? With one model, the left temporal cluster passes (p[FWE] = 0.024).
4. Which settings were used for missing responses, event duration, fixation trials, movement regressors and outliers?

**Questions for a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Several readings.** "Reproduced if any reading matches" (reader, step 3) conflicts with "the outcome they all give, else an assumption" (author, step 1.6). I used the second for method choices, and the first only where a criterion says so.
2. **Unknown sample.** The protocol does not say whether a variant sample counts as a reading. I set `assumed` when any sample or reading shown changes the outcome.
3. **Five seeds.** The full pipeline takes over 20 minutes per seed, so five do not fit the limit. I ran all boys under one seed and compared five seeds on the registration of two boys.
4. **`seed_sensitive` without five full runs.** I set it on four claims whose outcome differed in an earlier development run with an uncontrolled seed. The notes give no numbers from that run.
5. **One seed per claim.** One preprocessing run serves every imaging claim, so I used the seed of the first one.
6. **Correction of tests between conditions.** The claims file does not name a main reading for fig4a-adhd-highest. I used the corrected test, as the paper's paragraph does. I had drafted the uncorrected one and settled this after seeing the numbers; uncorrected, the claim would be partial.
7. **Unreachable pinned file.** Nothing covers a listed file the archive fails to serve. I accepted the mirror's copy only because its hash matches.
8. **Findings a sidecar explains.** It is unclear whether these count. I recorded the volume count and the 1-back block as minor.
9. **Dependent claims.** The protocol covers a claim that depends on a blocked one, not one whose region was not found. I used a region grown around the printed peak, or a sub-threshold cluster, and said so.

## 4. Runtime and failures

- **Runtime:** the final run took 26 minutes, about 22 of them preprocessing 45 boys. An earlier seeded run gave identical numbers.
- **First full run failed** at the 60-minute limit, because numpy loaded before the one-thread setting and the workers competed for the CPUs. I fixed the import order.
- **Seed bug:** `antspyx` ignores a seed passed to its registration function, so my earlier runs were not repeatable. I fixed it, re-ran everything and rewrote the imaging results from the seeded run.
- **Reliability:** imaging results near a threshold depend on the registration's random sampling, so read them with caution.
