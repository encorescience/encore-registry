The attempt is recorded: 9 claims reproduced, 4 partially reproduced, 1 not reproduced and 4 blocked. The entry passes its checks with 0 errors, runs cleanly, and the handover package is built. I have not verified my own work, committed or pushed anything.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1-sensor-specifications | partially reproduced | 128 x 32 pixels hold; traces run at 43.5 frames/s, not 50; pixel pitch not in the files |
| suppfig1a-ph-sensitivity | not reproduced | 43.9 mV/pH against 51.6, on a different calibration (the paper's is not deposited) |
| suppfig1b-defective-pixels | blocked, data missing | no maps of the 12 sensors, and no threshold given |
| suppfig1c-ph-levels-distinct | partially reproduced* | all p < 0.001, but the voltage ranges overlap |
| suppfig1d-inter-pixel-variation | reproduced | medians equal the printed values |
| suppfig2-insertion-depth | blocked, data missing | no light response |
| suppfig3-histology-v1 | reproduced* | tract visible; placing it in V1 is an assumption |
| fig2c-direction-specific-patterns | reproduced* | mouse above saline in 8 of 8 directions |
| fig2d-no-change-in-saline | reproduced* | 0.47 to 0.66% of pixels significant, limit 5% |
| fig3-more-large-changes-in-brain | reproduced* | 8 of 8 directions |
| fig3a-direction-of-shift | partially reproduced* | 4 of 6 directions; 135 and 270 degrees are reversed |
| fig3b-no-shift-in-saline | reproduced* | all medians inside the interval, a lenient limit |
| fig4-more-pixels-beyond-threshold | reproduced* | 8 of 8 directions |
| fig5a-significant-pixels-differ-by-direction | blocked, data missing | no trials or significance map |
| fig5b-anova-brain-vs-saline | reproduced | F = 8.32, p = 0.0050 |
| fig5c-pooled-brain-vs-saline | partially reproduced | p = 0.0034 or 0.032, not < 0.001 |
| suppfig4a-three-response-types | blocked, data missing | no pixel time courses |
| suppfig4b-time-constants | partially reproduced* | fast constants are below 1 s, but none match the printed values |

\* Rests on a stated assumption.

## 2. Findings, assumptions and questions

**Dataset**
- **Processed values only:** trials, significance maps, the brain border and several calibration recordings are missing.
- **No time axis:** the Supplementary Fig. 4b traces only have frame numbers, and the stimulus edges imply 43.5 frames/s.
- **Title:** it says "awake brain", but the mice were under urethane.
- **Labelling:** aberrant pixels are not flagged, and experiment numbers are not tied between sheets.

**Paper**
- **Fig. 5b:** the F value is the main effect of brain against saline with 1 and 80 degrees of freedom, not an interaction with 1 and 95.
- **Fig. 5c:** p < 0.001 appears only when the eight directions are treated as the replicates.
- **Supplementary Fig. 1d:** the axis cuts off two sensors that exceed the 0.027 comparison value.
- **Supplementary Fig. 1a and 1c:** the two panels imply different sensitivities.
- **Significant-pixel counts:** they are far below what the described test would pass by chance.

**Main assumptions**
- "Defective" means pixels that read low.
- The mouse in Fig. 3a is the one in Fig. 2c.
- The shift is judged by the median, or by counts with the central 95% interval.
- Both exponential components go in the direction of the response.

**Questions for the paper's authors**
- How was the 95% interval defined, and how were shifts and distinct patterns judged?
- What was the pixel test's reference, and was it corrected?
- What were the exact fit equation and fitted interval?
- What was the rule for a defective pixel?
- How was V1 identified on the section?

I asked a reader no questions.

## 3. Protocol points

1. **Source data instead of recordings.** The protocol does not say whether the paper's own intermediate values count as a test. I used them where the claim's test starts from them, and recorded that as a deviation.
2. **Another recording of the same quantity.** It is unclear whether the 51.6 mV/pH claim should be blocked or tested on the other calibration. I tested it and stated the limit; a verifier may prefer blocked.
3. **A reading found only in the data.** The workbook's Fig. 5c rows show how p < 0.001 probably arose, but the criterion does not list that reading. I kept the criterion's outcome and reported it as a finding.
4. **`measured` with an untestable value.** It needs one number per expected value. I left it out for the sensor specifications.
5. **Criteria that do not discriminate.** The limits for fig2d and fig3b are also met by the mouse data. I applied them as written and said so.
6. **Partial outcomes "under every combination".** The time-constant criterion depends on what "rising" means. I ran both meanings and adopted one as an assumption.
7. **Claims judged by eye.** There is no guidance on evidence, so I show the image and measured positions.
8. **`methods_unavailable` with several claims.** The protocol asks for a finding per open question. I grouped related questions into five findings.
9. **An error in the claims file's reasoning.** It says the ± at pH 4.01 cannot be an SD over sensors, but the data show it is. This does not affect the outcome, so I did not raise it as a question.

## 4. Runtime and failures

The notebook takes about 16 s, and the work ran from 04:56 to 05:08 UTC. No analysis failed. One early shell command hit a sandbox error and worked when repeated. An exploratory fit took 36 s, so I replaced it with a faster exact version in the entry.

The new files are `entries/horiuchi-2020/` and `attempts/horiuchi-2020-01.yaml`. Untracked dotfiles such as `.bashrc` and `.mcp.json` in the checkout look like sandbox placeholders and should not be committed. An untracked `scripts` also shows in git status; I did not create or inspect it.
