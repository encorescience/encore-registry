The attempt on direito-2021 is recorded and handed over for verification. Of its 20 claims, 10 are reproduced, 5 partially reproduced, 2 not reproduced and 3 blocked. `tools/entry.py check` gives 0 errors, and nothing is committed.

## 1. Outcomes

"A" marks an outcome that rests on an assumption; "S" marks one that changes with the alignment's random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2-target-identified | Reproduced, A | 10 of 10 participants |
| text-target-volume | Blocked, data_missing | authors' masks absent |
| text-threshold-tau | Not reproduced | mean 0.41, range 0.15 to 0.64 (paper 0.52, 0.34 to 0.74) |
| table1-condition-clusters | Partially reproduced, A, S | 11 of 15; 12 needed, which two of five seeds give |
| fig3-reward-salience-clusters | Reproduced, A | 5 of 5 |
| text-target-no-condition-difference | Reproduced | F(2,18) = 0.462, p = 0.637 |
| fig4-success-declines | Partially reproduced | t 1.22, 0.88, -0.18, 0.14 |
| text-four-of-ten-modulate | Reproduced, A | 4 participants |
| fig5-response-shape | Partially reproduced | holds for four directions only |
| fig5-peak-4omi-higher | Reproduced, A | 0.135 against 0.130%, nearly tied |
| fig6-threshold-unrelated-to-success | Not reproduced, A, S | r = -0.32 and -0.63 (p = 0.049); three of five seeds reproduce it |
| fig7ab-putamen-active | Reproduced | both sides, all 8 readings |
| fig7ab-putamen-4omi-greater | Reproduced | +0.049 and +0.054% |
| fig7cd-insula-4omi-greater | Partially reproduced, A | effect not smaller than in the putamen |
| fig7ef-dmn-deactivation | Reproduced | both regions below zero |
| fig8-positive-stronger | Reproduced | 4 of 4 regions |
| fig9-valence-betas | Partially reproduced, A | higher in 6 of 6, significant in 3 |
| text-ventral-striatum-valence | Reproduced, A | p = 0.045, n = 9 |
| text-worse-than-previous-study | Blocked, data_missing | earlier study's t-values not public |
| text-debriefing-distracting | Blocked, data_missing | no reports in the dataset |

The fig6 result is weak evidence against the paper: only 5 of 128 combinations of readings give a significant correlation.

## 2. Dataset, assumptions and questions

**Problems in the dataset (versions 1.0.0 and 1.0.1)**
- **Major:** all five functional files of sub-06 are cut off. Its imagery runs hold about 191 to 193 of 275 volumes.
- **Major:** the target regions, thresholds and derived data are absent.
- **Major:** the condition labels are not described, and `two_directions` is the paper's four-direction condition.
- **Minor:** the feedback runs' event files list cues but not blocks.
- **Minor:** sub-01's two feedback runs carry the wrong protocol names.

**Assumptions**
- AR(2) serial correlation correction, the default in the paper's software.
- A spike predictor for each volume with framewise displacement above 0.5 mm.
- Smoothed data for the target region.
- NF1 and NF2 in one model, with a one-sided test.
- Table 1 clusters matched within 8 mm.
- Network regions taken from the clusters found here.
- Valence tested on cues in motion-imagery blocks, with a paired t-test.

**Questions for the paper's authors**
- How were the target box and the threshold set, and was the region's data smoothed?
- How did two runs make one verdict per participant, and was the test one-sided?
- What was the spike rule, and was serial correlation corrected?
- What do Figure 9's asterisks mark, and which cues enter?
- Which analysis supports the ventral striatum statement?
- How was the insula response judged "less evident"?

The record also lists inconsistencies within the paper, such as an F(2,18) test described with two conditions. I asked a reader nothing.

## 3. Points where the protocol was unclear

1. **Shared random step.** The seed rule is per claim, but one alignment serves all claims. I used the first claim's seed for all of them.
2. **Seed size.** The CRC32 seed can exceed the 31 bits ANTs takes, so I reduced it modulo 2^31.
3. **Hidden nondeterminism.** The protocol does not warn that a library can ignore its seed argument. ANTs did, until I set `ANTS_RANDOM_SEED`.
4. **Runtime.** Five seeds on a slow step conflict with "under ten minutes". I kept all five.
5. **Conclusions left in the handover.** The tool removes only `**Result:` cells and the summary. My header table and seed section also showed outcomes, so I removed them and re-ran. The insula, Figure 9 and ventral striatum cells still print the criterion's verdict for each reading, which the verifier will see.
6. **When to mark an assumption.** It is unclear whether this applies when only a minor reading differs. I marked every such case, including fig2.
7. **Severity of swapped-looking labels.** This could be critical or major. I chose major, because the label is ambiguous and not false.
8. **Unmodellable software.** There is no rule for replacing a closed program that cannot be installed. I rebuilt its steps and recorded that as a deviation, instead of blocking with `not_runnable`.

## 4. Runtime and failures

- The final clean run passed in 21 minutes. Its results match the earlier clean run and the development run.
- I looked at all 20 plots at full size in the first clean run, and in a reduced overview of the final one.
- Early alignments of sub-02 and sub-06 fitted the skull, which masking fixed.
- I did not read `docs/design.md` in full, only part of it.

The record is `attempts/direito-2021-01.yaml`, the entry is `entries/direito-2021/`, and the handover is `executed/direito-2021/handover/`.
