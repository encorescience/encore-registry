The attempt is finished and handed over, not verified. Of 39 claims, 24 are reproduced, 8 partially reproduced, 3 not reproduced and 4 blocked. The entry passes its check with 0 errors, and the locked run took 78 s. Nothing is committed.

## 1. Outcomes

(A) means the outcome rests on an assumption. (S) means it is not the same under all five seeds.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| recorded-units | blocked, data_missing | 522 units in the files (598 recorded, 544 analysed); no spike widths |
| tetrode-yield | partial | mean 2.58 (2.8), most 13 (10) |
| fig2a-recording-sites | blocked, data_missing | no histology |
| sessions-and-trials | partial | 7 to 22 sessions match; trial counts do not |
| accuracy-improves | reproduced (A) | 82.8% to 89.8% (82 to 89) |
| odor-sampling-and-movement-times | reproduced | 260 and 394 ms (255 and 386) |
| fig1bcd-example-rat | reproduced | P9 and T5 both match; no rat has 15 sessions |
| figs3-equal-water | blocked, data_missing | no calibration weights |
| mean-firing-rate | reproduced | 3.26 Hz (3.54) |
| epoch-modulation | partial (S) | 84.8, 58.5, 61.9, 70.4% (87, 57, 56, 75) |
| modulation-across-epochs | reproduced (S) | 22.1, 25.8, 36.0% (24, 27, 36) |
| figs1-balanced-rate-changes | reproduced | 41 to 47% increases among modulated units |
| fig3b-stimulus-selective | partial | 11.5 to 12.8% (14.5) |
| multiodor-category-selective | reproduced | 12.6% (12.3), p = 0.74 |
| multiodor-within-category-stimulus | not reproduced | 22.7% (3.5) |
| fig3c-stimulus-time-course | reproduced | rise at 191 ms, peak at 283 ms |
| choice-probability-few | reproduced (S) | 0.562 and 6.9% (0.57 and 5.8) |
| fig4b-direction-selective | reproduced | 41.7% (41) |
| fig4b-direction-symmetric | reproduced | mean 0.012 (0.02), 51% left |
| fig5b-location-selective | reproduced | 31.5% (35), at the edge of the tolerance |
| left-right-tuned-either-epoch | reproduced | 54.0% (56) |
| direction-most-common-selectivity | reproduced | direction largest under every reading |
| multiodor-within-category-left-right | partial | fractions match in 1 of 16 combinations; "much weaker" fails |
| fig4c-direction-not-odor | reproduced | 98% (98) |
| fig4d-direction-during-return | reproduced | 17.9% (19), only with the 250 ms window |
| fig6c-speed-correlation | reproduced | 31.6% (34.4) |
| fig6d-same-sign-both-directions | reproduced | 95.5% (96) |
| fig6b-example-speed-cell | reproduced (A) | N1/040709 Sc4_2, r = -0.45 and -0.52 (-0.45 and -0.57) |
| fig7a-no-correlation-with-bias | reproduced | r = -0.04, p = 0.34 |
| choice-history-no-drift | reproduced | at most 5 of 66 sessions above the band |
| fig7bc-current-choice-only | reproduced | 2.8% (3.6), only with an intercept and the larger SEM |
| figs4c-average-coefficients | reproduced | no past coefficient differs from zero |
| figs4ab-example-cells | partial | one of the two units agrees |
| figs5-no-depth-trend | blocked, data_missing | no depths |
| fig8b-outcome-selective | reproduced | 30.3% (29) |
| fig8b-omission-preferred | partial | mean -0.083 (-0.21); more units prefer omission |
| fig9b-location-cells-with-outcome | not reproduced | 40.0% (30) |
| fig9b-outcome-cells-with-location | not reproduced | 46.2% (34) |
| example-cells | partial (A) | 5 of 7 found |

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Critical:** two pairs of units share their spikes. T5/07_16_03b Sc2_2 has 94% of its spikes in Sc2_1. N1/040706 Sc4_1 has 87% of its spikes in Sc5_1, on another tetrode. I dropped the smaller unit of each pair.
- **Major:**
  - Units, spike widths, isolation distances and depths are missing.
  - In 24 of 66 sessions odor and water came after about 0.1 s, not the paper's 0.2 to 0.5 s.
  - P5/08_23_04b has no port events or choices.
  - 119 analysed units come from multiple-odor sessions, where the paper has 57.
  - P5's second odor pair, named in the description, is not marked in the files.
- **Minor:**
  - Some odor mixtures are not in the paper.
  - 11 trials have start times out of order.
  - Time units are not described.
- Whether spikes and events share a clock could not be established for P5/08_19_04b and P9/11_26_04.

**Assumptions**
- **Example cells and fig6b:** the example panels count only trials that follow a trial with a goal port entry. This gives the printed counts of Figures 3A and 9A exactly. Without it, no session matches any panel.
- **accuracy-improves:** all pure odors count in T5's six-odor sessions. The three other treatments I tried put the last session outside the tolerance.

**Questions for the paper's authors**
1. Were trials that do not follow a goal port entry left out of the example panels only, or of every analysis?
2. What "maximum delay" was used for error trials in the sessions with short delays? With the files' own value, the omission preference becomes -0.177 and the location cells 30.4%, both near the paper.
3. How was accuracy scored in six-odor sessions?
4. Did the regression have an intercept, and how was its SEM computed?
5. Which units make up the 57, 39, 36 and 463, and what is the return-movement window?

I asked no reader questions.

## 3. Protocol points

1. **Value outside tolerance:** the protocol does not say when this is "partially" and when "not" reproduced if the criterion is silent. I used partial when the effect was present but weaker or held in part, and not reproduced when the value was larger than reported.
2. **Reading that cannot apply:** "two-odor block only" has no meaning in sessions without such a block. I treated the choice as an assumption.
3. **Criterion against the files:** the criterion fixes a 0.5 s delay, but the files say otherwise in 24 sessions. No rule covers this, so I kept the criterion and showed the files' value as a variant.
4. **Seeds with many readings:** a claim passes if any reading matches, so different readings can match under different seeds. I judged each seed over all readings.
5. **`measured`:** the rule covers several matching readings but not none. I recorded the first reading listed.
6. **Shared tests:** several claims use the same selection. I used the seed of the claim that defines it.
7. **Unversioned data:** the "most recent published version" does not exist here. I recorded `unversioned`, the DOI and the MD5.
8. **Duplicated units:** the protocol covers duplicated recordings, not two units sharing spikes within a session. I applied the same rule.
9. **Findings about the paper:** the protocol does not say whether they need a cell. I gave one where it existed.

## 4. Runtime and failures

- The run started at 12:37 and finished at 13:14 UTC. The first full draft took about 3 minutes. I sped it up with parallel jobs and faster equivalent calculations, and the printed results did not change.
- One draft cell failed because P5/08_23_04b was misclassified; this is fixed.
- An early `pip install` failed on a read-only path and may have left partial packages in `~/.local`. I used a separate environment instead.
- `git status` also lists `scripts` and several dotfiles such as `.bashrc`. The two I checked, `scripts` and `.bashrc`, are sandbox placeholders, not files I made. The commit should include only `entries/feierstein-2006/` and `attempts/feierstein-2006-01.yaml`.
