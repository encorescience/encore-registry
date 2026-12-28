The kepecs-2008 attempt is recorded, and the entry's checks pass with 0 errors. The notebook runs from a clean environment in 342 s, and the handover package is built. Of 36 claims, 23 are reproduced, 9 partially reproduced, 1 not reproduced and 3 blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| fig1c-psychometric | reproduced | 21 of 29 sessions rise at every step |
| fig1d-accuracy-by-difficulty | reproduced | falls at each step toward 50/50 |
| fig2bcd-example-neuron | blocked, metadata_insufficient | no session matches 98/92/68%; closest is 100/92.1/68.1 |
| fig2ef-difficulty-counts | partial, assumed | 0.187 and 0.109 (0.213, 0.117) |
| fig2ef-tuning-curves | reproduced, assumed | small margin at 56% A |
| fig3ab-example-neuron | reproduced | OP -0.49 |
| fig3e-selectivity-5644 | partial, assumed | 0.060 and 0.032 (0.145, 0.066) |
| fig3f-selectivity-6832 | partial, assumed, seed-sensitive | one-sided 0.128 and 0.082 (0.153, 0.089) |
| fig3cd-larger-difference-easier | reproduced | difference is about one standard error |
| fig4bcd, suppfig7, suppfig2c, suppfig6 (models) | reproduced | simulations, no data |
| fig4e, fig4f, suppfig2a (example neuron) | reproduced | |
| suppfig2b-population-beyond-stimulus | reproduced | |
| fig4g-negative-count | partial, assumed, seed-sensitive | 0.178, one-sided 0.207 (0.236) |
| fig4g-population-pattern, fig4h-accuracy-by-rate | reproduced | accuracy falls from 89 to 53% |
| methods-top-rates-chance | reproduced | 0.990, under reading (c) only |
| positive-count | partial | 0.102, one-sided 0.135 (0.187) |
| suppfig4a, suppfig4c, suppfig4d | reproduced | |
| suppfig3c-concordant-sides | partial | 11 of 18, r² 0.10 (16 of 19, 0.66) |
| suppfig3d-easier-stronger | reproduced | 11 of 12 (21 of 23) |
| suppfig8-difficulty-outcome-correlation | reproduced | 0.80 over units significant for both; 0.39 over all units (0.75) |
| suppfig8-selectivity-counts | not reproduced, assumed | none of the four fractions within tolerance |
| suppfig5a-example-history | partial | outcome two trials back is also significant |
| example-history-model-comparison | reproduced | error rises 2.0%, not significant |
| suppfig5b-history-counts | partial | 0.98, 0.40, 0.03 (0.91, 0.53, 0.03) |
| suppfig5b-history-weights | reproduced | 0.598, at the edge of tolerance |
| history-model-comparison | partial | 0.17 (0.103); mean gain 2.6% |
| fig5c, reinitiation-task-accuracy | blocked, data_missing | |

## 2. The dataset, assumptions and questions

**Match to the paper:** there are 561 units (paper 563), and exactly the paper's 317 with 56/44 mixtures.

**Problems found in the data:**
- **Critical:** 244 trials marked `Error` have no choice side, and in 150 of them the correct side's water valve opened. These look like rewarded correct choices with the wrong label.
- **Critical:** some units contain other units' spikes. For example, N48/050331 `Sc1_3` is exactly `Sc1_1` plus `Sc1_2`.
- **Major:**
  - 30 sessions contain an undocumented second odour pair.
  - 27 sessions withhold reward on some correct choices.
  - One session marks every completed 50/50 trial as an error.
  - The reinitiation task is missing.
- **Minor:**
  - Some valve and trial-start times are wrong.
  - Units and conventions are not described.
  - Two units are missing.
  - Reward delays start earlier than the legends say for two sessions.

**Choices and assumptions:**
- I used the first odour pair and the error labels as filed. Only that combination gives a count (308) near the paper's 310 neurons with enough error trials. The alternatives are shown and change no outcome where they were run.
- I assumed the anticipation period ends at the session's shortest reward delay, as the criterion says. A 0.4 s window cut at each trial's water, with a one-sided test, would bring fig3e, fig3f and fig4g within tolerance. It is shown as a variant and decides nothing.
- I assumed an unpaired rank-sum test for Figure 2, as the claims file does.

**Questions for the authors:**
- How was the anticipation period set for each session?
- Was the permutation test one-sided?
- How were the regressors coded, which 116 neurons were compared, and what was permuted?
- Which neurons are the r² of 0.66 and the correlation of 0.75 over?

I asked no reader questions.

## 3. Points where the protocol was unclear

1. Some criteria (fig4g-negative-count, positive-count) define only "reproduced". I used the protocol's general meaning of "partially reproduced" for effects that are present but weaker.
2. It does not say whether variants outside the criterion's readings can decide an outcome. I let them decide nothing.
3. "Trust the data" conflicts with repeating the paper's method when labels look wrong but the paper seems to have used them. I kept the filed labels and ran the other version.
4. The checker requires `inputs` for `data: elsewhere` claims, even for simulations with no data. I listed the paper's model parameters.
5. "Shortest delay" does not say what to do with impossible or stray values. I dropped delays of zero or less and showed a robust version.
6. A finding cell should load only what it needs, but this dataset is a single tar.gz that must be streamed whole (6 s). The finding cells share one load.
7. `seed_sensitive` is not defined for claims judged over several readings. I applied it when the best outcome over the readings changes with the seed.
8. The CRCNS notes assume zip files. I streamed the tar.gz with `tarfile`.

## 4. Runtime and failures

- The work took about 40 minutes, and no claim was blocked for time or size.
- Early development runs failed on a missing SciPy warning class and on trials without a choice side. Both are fixed.
- `pytest` is not installed here, so I did not run the repository's own tests.
- `git status` also lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`, which are not part of this work. The commit should include only `entries/kepecs-2008/` and `attempts/kepecs-2008-01.yaml`.
