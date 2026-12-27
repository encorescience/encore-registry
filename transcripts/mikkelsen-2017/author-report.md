# Report: mikkelsen-2017 on OpenNeuro ds004348, snapshot 1.0.5

The staging results of the paper reproduce closely. Of the 22 claims, 16 are reproduced, 1 partially, 2 are not reproduced and 3 are blocked. The entry passes its checks and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Result (paper's value in brackets) |
|---|---|---|
| recording-amount | reproduced | 7411 epochs, 61.8 h, same count for every subject |
| sleep-quality-reports | reproduced | 1 unchanged, 5 worse, 3 much worse |
| rejected-electrodes | not reproduced | 18 electrodes (14) |
| fig7-known-bad-electrodes | blocked, data missing | no list of the known bad electrodes |
| fig3a-stage-spectra | reproduced, assumed | order holds in all three derivations; pooled means would give partial |
| fig3b-sleep-events | blocked, methods underspecified | the two events are not identified |
| fig4-leave-one-out | reproduced, assumed | kappa 0.457, 0.477, 0.517 (0.45, 0.46, 0.52) |
| fig4-total | reproduced, assumed | 0.630, 0.696, 0.758 (0.61, 0.65, 0.73) |
| fig4-individual | reproduced, assumed | 0.667, 0.752, 0.790 (0.67, 0.75, 0.79) |
| abstract-kappa-range | reproduced, assumed, seed sensitive | 0.457 to 0.790; two of five seeds would give partial |
| fig4-kappa-ordering | reproduced, assumed | holds under all five seeds |
| table2-leave-one-out | reproduced, assumed | mean 0.449 (0.45); nine values correlate 0.998 with the paper's |
| table2-total | reproduced, assumed | mean 0.626 (0.62) |
| table2-individual | reproduced, assumed | mean 0.650 (0.65) |
| table2-one-eared-subject | reproduced, assumed | same schemes as in the paper |
| fig5-subject-7 | reproduced, assumed | 0.761 (0.765) |
| fig6-nrem1-hardest | reproduced, assumed | 7.1% of epochs, lowest sensitivity in all schemes |
| fig6-nrem2-nrem3-well-identified | reproduced, assumed | under reading (b) of the criterion, not (a) |
| fig6-sleep-wake | not reproduced | 0.86 and 0.75 (0.94 and 0.52) |
| neighbour-effect | partially reproduced, assumed | rise of 7.8, 4.9 or 7.6 points by reading (6) |
| cohort-of-30 | reproduced, assumed | 0.483 (0.5); loose fit, 0.476 to 0.536 over seeds and readings |
| fig8-feature-elimination | blocked, too large | about 24 h for one seed and one reading |

The two claims not reproduced have likely explanations:
- **Electrodes:** the 14 highest values of the paper's measure give Table 2's useable electrodes for all nine subjects. Only the count above the threshold differs.
- **Sleep-wake:** 0.94 and 0.52 match the shares of the automatic sleep and wake labels that are right (0.942 and 0.523). The abstract may be giving predictive values under other names.

## 2. Dataset, assumptions and questions

**Found in the dataset (3 major, 4 minor, none critical)**
- Major: for subjects 2 and 3 the night's `.fdt` file is a copy of the wake recording. The night is inside the `.set` file.
- Major: scoring onsets count from "Lights Off", 1.7 to 7925 s into the recording. Only the README hints at this.
- Major: no bad channel is marked, although the paper says NaN marks them.
- Minor: the subjects are numbered in another order than in the paper.
- Minor: `RecordingDuration` for every night is that of the wake recording.
- Minor: every channel is typed as EEG in microvolts, including EOG, EMG and oxygen saturation.
- Minor: two diary entries look like copying errors.

**Main assumptions, each also run another way**
- The 14 highest-ranked electrodes are left out.
- Usual band limits and a 95% spectral edge are used.
- The wavelet and spindle settings are assumed.
- Ten features are drawn at each split, which is [Matlab's documented default](https://www.mathworks.com/help/stats/templatetree.html) for the current release.
- Total's 20 subsets are contiguous blocks of the pooled epochs. This is the one that matters most: one block of each night per subset gives 0.696, outside the tolerance.

**Questions for the paper's authors**
- What were the feature definitions and filter settings?
- How were the 20 subsets cut, and what does the 6 points average over?
- How was the rejection density computed, and which 14 electrodes were rejected?
- Which subjects, averages and events do Figures 3a and 3b show?
- What cohort sizes and number of resamples went into the extrapolation?
- Are 0.94 and 0.52 predictive values?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear or incomplete

1. The claims file relies on NaN marks that do not exist. I inferred the electrodes from the paper's rule and Table 2, as an assumption.
2. The protocol does not cover a cited reference that is not open access (reference 15, which defines most features). I assumed usual definitions and ran a second set.
3. Readings that all agree can still rest on assumed details. I marked those outcomes `assumed: true`.
4. The rejected-electrodes criterion has no rule for a near miss. I recorded not reproduced and gave the explanation in the notes.
5. "Take every seed from the claim" does not say what claims that share a run should do. Claims that depend on Figure 4 reuse its runs, and the Table 2 claims have their own.
6. Five seeds for every reading would exceed the time limit. The main pipeline, the alternative Total subsets, the neighbour effect and the cohort runs have five seeds; the other readings have one.
7. A README edit makes `run` execute everything again, although no result depends on it. This cost one extra 49-minute run.
8. The severity table has no case for a problem that only the README discloses. I rated the scoring onset major.

## 4. Runtime and failures

- The notebook takes 49 minutes, under the 60-minute limit. Three full clean runs gave the same results.
- Figure 6 could not be fetched (HTTP 503), so the sleep-wake explanation is not checked against it.
- The paper's own download link did not respond.
- The feature elimination was only timed, and I did not try a faster tree implementation.
- Analysis finished at 17:03 UTC, before the 18:16 cutoff.
