The blind repeat attempt on `azcorra-2023` is finished and handed over for verification. Of 28 claims, 20 are reproduced, 6 partially reproduced, none not reproduced and 2 blocked. The entry passes its check and ran from a clean environment. Nothing was committed or pushed.

**Blindness:** I saw one piece of earlier information by accident. The DANDI release notes for this version say the data were re-converted after "a reproduction attempt of the paper" found problems. I read the first item (fiber coordinates are now ordered AP, ML, DV) and stopped, without opening the linked issue or pull request.

## 1. Outcomes

| Claim | Outcome | Result (paper's value in brackets) |
|---|---|---|
| recording-counts-locomotion | partially reproduced, assumed | 42, 22, 43, 64, 73 (42, 22, 47, 74, 75) |
| recording-counts-stimuli | reproduced | all eight counts equal |
| fig2f-xcorr-direction | reproduced | -0.034, -0.031, +0.017 |
| fig2i-trough-lag | partially reproduced | 0.414 and 0.152 s (0.42, 0.17); Calb1 misses tolerance by 0.001 s |
| fig2jk-pca-variance | reproduced | 61.0%, 20.3% (64.2, 20.1) |
| fig2l-pc-angles | reproduced | 138, 207, 234 degrees (141, 208, 239) |
| fig2g-event-counts | reproduced | 135.3, 136.9 (135, 138) |
| ed7f-prob-transient-after-event | reproduced | 62.5, 62.2, 57.8% (62.4, 62.3, 57.5) |
| ed6f-dec-peak-timing | partially reproduced | 0.460 and 0.315 s (0.35, 0.23); the order holds |
| fig5ab-transient-scaling | reproduced, assumed | 214, 243, 197% (214, 243, 206) |
| fig4g-reward-response | partially reproduced | 8.8, 13.7, 6.7 (7.9, 12.4, 5.9) |
| fig4g-anxa1-no-reward | reproduced | mean -0.42, p = 0.12 |
| fig4g-airpuff-response | partially reproduced | 16.8, 5.4, -3.7, DAT 2.7 (15.8, 5.3, -3.7, 5.3) |
| fig4h-reward-vs-airpuff | reproduced | +8.0, -8.3 |
| fig4i-reward-size | partially reproduced | 4.5, 2.4 (3.9, 1.9) |
| ed8f-rest-reward-same | reproduced | n = 8 per subtype, so little power |
| fig6c-kmeans | reproduced | 90.0% under all five seeds (91) |
| fig7f-soma-axon-correlation | reproduced | 0.65, 0.67, 0.54, DAT 0.37 (0.65, 0.67, 0.58, 0.37) |
| ed9c-snc-stimulus-responses | reproduced | all five parts hold |
| ed9k-snc-variance-explained | reproduced | 74.5% (77.6) |
| ed1h-aldh1a1-depth | reproduced | rho -0.61; the ventral part rests on 4 recordings |
| ed1i-aldh1a1-reward-locomotion | reproduced | rho -0.52, p = 0.023 |
| fig3a-overlap-locomotion | reproduced | p = 8e-4 |
| fig4l-overlap-stimuli | reproduced | p = 5e-4 |
| snrna-nuclei-qc | reproduced | 12,065 nuclei, 3,436 UMIs, 1,684 genes |
| snrna-anxa1-within-aldh1a1 | reproduced | odds ratio 8.2 |
| snrna-clusters, scrna-meta-integration | blocked (`not_runnable`) | need Seurat and SCTransform in R |

## 2. Dataset, assumptions and questions

**Problems in the files**
- **Critical:** in 18 of 1181 files, the processed traces and events are placed 5 to 300 s from their true time in the raw recording. The paper's analyses use only the processed series, so they are not affected.
- **Major:** on 11 dates in 2022, 230 small rewards are tagged `long`.
- **Major:** 7 files hold only the last 3 to 13 s of processed traces.
- **Minor:**
  - `running_time_in_s` includes the 5 s after stimuli, and its description does not say so.
  - The raw air puff and velocity voltages contain infinite values (checked in every 15th file).
  - 48 files have no raw 100 Hz series.

**Assumption:** a second fiber is judged by the first fiber's artifact result, as the published code does. If each fiber is judged by its own, the locomotion counts would be not reproduced and fig5ab partially reproduced.

**Questions for the paper's authors**
- Was that rule for second fibers intended, and did the final analysis use the running times and artifact flags stored in the files?
- How were the mean peak times in Extended Data Figure 6f taken?
- Is the DAT air puff mean of 5.3 a repeat of the Calb1 value?

**Question for a reader** (`questions/azcorra-2023.yaml`): should the locomotion criterion use the files' stored running time and artifact flag? With them, all five counts equal the paper's.

## 3. Protocol points

1. **Release notes can break blindness.** Step 1 asks for the archive's metadata, which here describes an earlier attempt. I stopped reading and report it above.
2. **The claims file's locomotion rule has more than one reading.** It says the selection is "the code's" but describes each recording's own artifact share, recomputed. I followed the code on recomputed values, showed the other readings and asked the reader question.
3. **The criteria use the Methods' windows and lags, but the printed values follow the code's.** This alone decides fig2i, fig4g-reward and fig4i, which would all be reproduced with the code's conventions. I kept the criteria as written.
4. **"No artifact exclusion" in fig7f can be read two ways.** I ran both, and they select the same pairs.
5. **Rating mislabelled rewards is unclear.** "Labels that say the opposite of the data" is an example of critical, but here the stored pulse lengths reveal the error. I rated it major.
6. **`entry.py check` does not seem to cover everything.** It passed before the attempt record and README existed, so I also validated the record against `schemas/attempt.schema.json`.

## 4. Runtime and failures

- The notebook runs in 254 s. The work ended at 11:14 UTC, well before the 14:09 limit.
- The entry never failed a check or a run. I ran it three times: the second added the infinite values finding, and the third included the record and corrected text. The analysis numbers did not change between runs.
- An empty `.claude` folder in `entries/azcorra-2023` was created by the tool sandbox. I left it in place, and git ignores empty folders.
