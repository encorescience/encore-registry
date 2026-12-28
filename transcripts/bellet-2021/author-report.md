The attempt on Bellet et al. is finished through step 6. Of 38 claims, 26 are reproduced, 7 partially reproduced, 2 not reproduced and 3 blocked. Both notebooks pass in the locked environment, `check` reports 0 errors, and the handover is written. I committed nothing and did not verify my own work.

## 1. Outcomes

Claims marked † change outcome under some of the five seeds.

| Claim | Outcome | Main result |
|---|---|---|
| tables2-trial-counts | not reproduced | 0 of 16 totals match with habituation trials, 16 of 16 without (asked of a reader) |
| fig2d-selectivity-types | partial | 2 of 4 shares in tolerance |
| fig2-selectivity-variables | reproduced | order holds; 2 of 6 values outside tolerance |
| figs2-informative-channels | not reproduced | at most 2 of 6 named channels rank first |
| fig3af-stimulus-identity | partial | peaks at least 0.93 for items 1 to 3; last item 0.83 and 0.87 |
| fig3bg-serial-position | reproduced | all positions above 0.25, first and last highest |
| fig3bg-first-item-reactivation | reproduced | +0.295 and +0.227 |
| figs3-last-item-incomplete-trials | reproduced | under one of two windows |
| fig3ch-global-context | reproduced | 0.62 to 0.65 before onset |
| tables3-s4-context-channels | reproduced | 8 of 8 counts, with Holm-Sidak and test trials |
| figs4ab-example-channels | reproduced | 4 of 4, channels counted from 0 |
| fig3di-local-deviance | reproduced | 0.992 at 0.200 s, 0.921 at 0.175 s |
| figs4gh-unpredicted-local-deviants | reproduced | 0.726 and 0.592 |
| fig3ej-global-deviance † | reproduced | 0.712 at 0.550 s, 0.651 at 0.475 s |
| fig3ej-biphasic | reproduced | both readings |
| figs4cd-global-deviance-by-sequence † | reproduced | xY is earlier in both monkeys |
| figs4ef-cross-condition † | partial | monkey H under both readings, monkey A under one |
| figs4gh-local-axis-no-global | reproduced | no late cluster above 0.5 |
| figs5ab-eye-velocity-local, figs5ab-eye-velocity-global, figs5ab-deviance-without-eye-movements | blocked (`data_missing`) | no eye position in the dataset |
| participation-ratio | partial | 12 of 16 with the code's measure, 0 of 16 with the Methods' |
| figs5cd-interactions-main-effects | partial | all significant; stimulus peaks drop 12.8% and 11.3% |
| figs5cd-interactions-decoded | reproduced | all six significant |
| fig4a-d-context-after-any-trial | reproduced | 72 of 72 bins in every case |
| fig4ef-context-weakened † | reproduced | all four cases, p at most 0.023 |
| fig4ef-context-restored | reproduced | no case weaker by trial 3 |
| fig4gh-habituation-slope | partial | slopes 0.0127 and 0.0064, about twice the paper's |
| fig4ij-context-on-deviance-axis | reproduced | mean AUROC 0.569 and 0.558 |
| fig4ij-rare-xx-extra-deviation | reproduced | small margin in monkey H |
| fig5-generalization-context, fig5-generalization-local-deviance, fig5-generalization-global-deviance | reproduced | context is weak: 0.566 and 0.521 |
| fig6b-deviance-decoder, fig6c-deviance-not-adaptation, fig6a-change-response-declines, fig6d-diverse-mua, figs6-change-decoder | reproduced | tested on the paper's Figshare control data |

Two reproduced claims weaken in a variant that keeps only deviants with no other deviant nearby. There, fig4ef-context-weakened holds in 1 of 4 cases, and in fig4ef-context-restored one case is still weaker at trial 3.

## 2. Dataset, assumptions and questions

**Dataset (v1, the only version found)**
- **Coverage:** all 16 sessions are there, and all share the clock of the trial table.
- **Major problems:**
  - There is no eye position.
  - Parietal channels are empty in 6 sessions.
  - In 9 sessions, 1 to 8 pairs of prefrontal channels share most of their spikes, although the data descriptor says such events were removed.
- **Minor problems:**
  - The descriptor gives the wrong time unit and time zero, and its filter settings differ from the paper's.
  - `blockType` has no legend.
  - Five completed trials lack an item row.
  - One session of monkey H has no isolated neurons.

**Assumptions**
- No outcome is marked `assumed`. Where the criterion names several readings, I ran them all and applied its rule.
- Aborted trials are read by the mean of the ten fold decoders, which the paper does not state. It is recorded as a deviation.

**Questions for the paper's authors**
1. Was Holm-Sidak used for all reported counts, where the Methods cite false discovery rate?
2. What scale do the habituation slopes have?
3. Were classes balanced when the cross-condition decoder was trained?
4. How were the "most informative" channels of Figure S2 chosen?

**Question for a reader**
- Should Table S2 be compared with trial counts that leave out habituation? If so, that claim would be reproduced.

## 3. Points where the protocol was unclear or did not fit

1. **Criterion resting on a misreading (Table S2):** I kept the outcome as written, showed the other count as a variant and asked a reader.
2. **Severity of the shared spikes:** the "critical" example of one train holding another unit's spikes could apply. The files do not show the cause, so I rated it major.
3. **Seeds for claims that share a decoder:** the protocol gives one seed per claim. Three Figure 6 claims reuse the classifiers of fig6b-deviance-decoder, under its seeds, and this is recorded as a deviation.
4. **Control data outside the dataset:** I listed the Figshare deposit as an input and a related dataset, and tested it in its own notebook.
5. **Run hash covers the README and `entry.yaml`:** the true `runtime_minutes` is known only after a run, and entering it forces another. I ran the entry twice.
6. **Findings from documents alone:** the filter mismatch has no data to show in a cell, so I recorded it as minor without one.

## 4. Runtime and failures

- The final run took 26 minutes: 7.5 for the main notebook and 18 for the control notebook. It finished at 06:39 UTC.
- No notebook failed, and no claim was blocked for computation.
- The EBRAINS search service timed out, so I took the version from the DOI record.

The record is `attempts/bellet-2021-01.yaml`, the entry is `entries/bellet-2021/`, and the reader's question is in `questions/bellet-2021.yaml`.
