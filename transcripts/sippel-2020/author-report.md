I've completed steps 1 to 6 for **sippel-2020**: the entry is `entries/sippel-2020/` and the record is `attempts/sippel-2020-01.yaml`. `tools/entry.py check` reports 0 errors, and the final clean run passed in 25 min. The verifier's package is in `executed/sippel-2020/handover/`. Nothing is committed.

The approach: every measure the raw files allow is recomputed from them (EDF, scoring and tracking files, streamed from v1, the only published version). The dataset also contains `All_Data.xlsx`, the authors' own per-mouse values, which I show beside each result. The Ki67 counts and the strategy points exist only in that table, so those claims use it.

### 1. Outcomes
Of 34 claims: 18 reproduced, 2 partially reproduced, 14 not reproduced, none blocked.

| claim | outcome |
|---|---|
| fig2-ki67-reduced | reproduced |
| mwm-day1-similar | reproduced |
| mwm-learning-within-group | partially reproduced (WT route efficiency p = 0.054 after Greenhouse-Geisser correction) |
| fig3a-route-efficiency-days2-3 | not reproduced (differences match, p = 0.092 and 0.216) |
| fig3d-strategy-ranking-days2-3 | not reproduced |
| fig3c-fewer-hippocampal-strategies | reproduced |
| suppfig1a-latency | reproduced |
| suppfig1b-target-quadrant | not reproduced |
| suppfig1c-swim-speed | reproduced |
| fig4ab, fig4cd, fig4a, fig4b, fig4c, fig4d | reproduced |
| fig4e-baseline-arousal-index, arousal-index-learning | not reproduced (assumed) |
| fig5ab-baseline-so-spindle-count | not reproduced |
| fig5c-baseline-density-similar | reproduced |
| fig5d-baseline-pac-reduced | reproduced |
| fig5a-learning-so | reproduced (only with thresholds pooled over each animal's four recordings) |
| fig5b-learning-spindle-count | partially reproduced |
| fig5c-learning-spindle-density | not reproduced |
| fig5d-learning-pac-unchanged | reproduced (assumed EEG2) |
| fig5e, fig5f, fig5g (correlations with the arousal index) | not reproduced (assumed) |
| fig6a, fig6b, fig7a, nrem-search-strategy-correlation | reproduced |
| fig7b-spindles-route-efficiency | not reproduced |
| no-other-sleep-mwm-correlations | not reproduced (assumed) |
| suppfig2-daily-sleep | reproduced |

Three causes account for most failures:
- **Water maze tests:** the paper's p-values come out exactly when each of the 60 trials per group is a unit, not with the 10 mice per group that the paper states.
- **Arousal index:** the claims file's reading (every sleep-to-wake transition) gives a 7.7% group difference, not 30%. The table's arousal column reproduces the paper's numbers.
- **Spindles:** the Methods' 200 ms smoothing finds far fewer spindles. The linked code's 200-sample smoothing on EEG2 reproduces the table's spindle counts.

### 2. Dataset, assumptions, questions
- **Matches the table:** sleep scoring reproduces every TST, NREM and REM value exactly, with the unmentioned intermediate stages counted as REM. Tracks reproduce latency, speed and quadrant time.
- **No duplicate recordings,** and EEG, EMG and scoring share one clock.
- **Data findings:**
  - Major: the table's arousal index has no definition and cannot be derived from the scoring files.
  - Minor: the scoring files come in two layouts; the gk-3977 baseline has one hour unscored; one file repeats an epoch.
  - Minor: EDF headers often name other mice on the same rig instead of the file's own mouse.
  - Minor: the deposited strategy script is set to platform S while every trial used platform N, and the per-trial strategy classes are not deposited.
- **Paper findings:**
  - The Methods say 200 ms smoothing for spindles; the linked code uses 200 samples (500 ms at 400 Hz).
  - The water maze statistics treat trials as units although n = 10 per group is stated.
  - The day 1 WT strategy ranking is printed as 0.7; the data give 0.067.
- **Assumptions:**
  - fig5d-learning-pac-unchanged assumes EEG2, the channel whose modulation index matches the table (r = 1.000).
  - The arousal claims and no-other-sleep-mwm-correlations rest on the claims file's readings and are marked assumed.
- **Questions for the authors (one `methods_unavailable` finding):**
  - What counts as an arousal?
  - Which EEG channel was used?
  - How were the modulation index values of NREM stretches combined?
  - How were slow oscillations selected? Neither the Methods nor the code reproduces the table's counts.
  - Were the water maze tests run per trial?
- **Questions to a reader:** none.

### 3. Protocol gaps
1. Nothing says whether to judge outcomes on raw recomputation or on derived values the authors deposited with the data. I judged on raw data and showed the table as a variant.
2. The claims file's "reproduced under one reading" conflicts with step 1.6's "the outcome is the one they all give". I followed the criterion, and used a step 1.6 assumption for the absence claim whose readings disagree.
3. The criterion's definitions of "partially reproduced" are not exhaustive (mwm-learning-within-group). I used the protocol's general definition.
4. The rule that absence is "judged on the paper's test alone" is unclear when the readings concern the measure (which channel) rather than the test. I treated it as step 1.6.
5. Whether the code variants the claims file names ("shown alongside") may decide an outcome is not stated. I reported them without letting them decide.
6. Whether `assumed: true` applies when the assumption is the claims file's own reading is unclear. I set it.
7. `docs/archives/ebrains.md` does not mention that the data proxy sometimes returns 404 for files it lists. I added retries; an error is still raised if all attempts fail.

### 4. Runtime and failures
Wall time was about 2 h 10 min (23:17 to 01:28). The notebook takes 25 min, of which 20 min is streaming and filtering the 17 GB of EEG; peak memory per process is about 3.5 GB. The first full run failed after 19 min on a transient data-proxy 404; the run after adding retries passed. Nothing else failed.
