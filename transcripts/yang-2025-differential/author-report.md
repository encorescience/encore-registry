The attempt on Yang et al. (2025) is finished: of 38 claims, 15 are reproduced, 3 partially reproduced and 20 not reproduced. None are blocked. The final clean run and `check` passed, the handover package is built, and I looked at every plot in the executed copy. Nothing is committed.

## 1. Outcomes

"Assumed" marks an outcome that changes with a method detail the paper leaves open.

| Claim | Outcome |
|---|---|
| table1-low-alpha-task | not reproduced (opposite sign) |
| table1-low-alpha-age | partially reproduced |
| table1-low-alpha-interaction | not reproduced |
| table1-high-alpha-age | reproduced |
| table1-high-alpha-no-task-effect | reproduced |
| table1-high-alpha-interaction-occipital | not reproduced |
| table1-offset-age | reproduced |
| table1-offset-task-frontal | not reproduced (opposite sign) |
| table1-offset-no-interaction | reproduced |
| table1-exponent-age | reproduced |
| table1-exponent-task | not reproduced (opposite sign) |
| table1-exponent-interaction | not reproduced (opposite sign) |
| discussion-exponent-older-steepen-less | reproduced (criterion met, but the exponent falls in both groups) |
| fig3a-low-alpha-no-age-difference | not reproduced |
| fig3a-low-alpha-younger-decrease | not reproduced |
| fig3a-low-alpha-older-occipital-decrease | not reproduced |
| fig3b-high-alpha-age | reproduced |
| fig3b-high-alpha-younger-no-change | reproduced |
| fig3b-high-alpha-older-middle-change | not reproduced |
| fig3c-offset-age | reproduced |
| fig3c-offset-younger-no-change | reproduced |
| fig3c-offset-older-change | partially reproduced, assumed |
| fig3d-exponent-age | reproduced |
| fig3d-exponent-task | not reproduced |
| fig4b-low-alpha-wpli-younger-decrease | not reproduced |
| fig4c-low-alpha-wpli-older-mixed | partially reproduced, assumed |
| fig4e-high-alpha-wpli-younger-decrease | not reproduced |
| fig4f-high-alpha-wpli-older-decrease | not reproduced |
| fig4g-high-alpha-wpli-age-pre | reproduced |
| fig4-high-alpha-wpli-no-age-post | not reproduced |
| table2-low-alpha-efficiency | not reproduced |
| table2-high-alpha-efficiency | not reproduced (the two age terms hold) |
| fig5a-low-alpha-efficiency-no-age-difference | reproduced |
| fig5a-low-alpha-efficiency-younger-decline | not reproduced |
| fig5a-low-alpha-efficiency-older-no-change | reproduced, assumed |
| fig5b-high-alpha-efficiency-age-baseline | reproduced |
| fig5b-high-alpha-efficiency-younger-decline | not reproduced |
| fig5b-high-alpha-efficiency-older-change | not reproduced |

## 2. Findings, assumptions and questions

**Main result.** Most age effects match the paper, but the task effects run the other way.
- In these files low-alpha power rises after the task, and the aperiodic exponent and offset fall.
- The 12 task z values of Table 1 correlate with mine at -0.96. With pre and post exchanged, the correlation is +0.96.
- The electrode offsets grow from the recording labelled pre to those labelled post. This supports the files' labels but does not prove them.
- The exchange does not recover Table 2 or the high-alpha wPLI changes.

**Dataset findings (all minor).**
- The README says to ignore the EDF header scale. That scale is right wherever it could be checked, and it differs 22-fold between files.
- 830 of the 866 files end in 40 to 960 ms of padding at the digital minimum.
- Event onsets are in ms, 47 recordings hold undescribed codes, and there are no start or end markers.
- There are no acquisition times.
- Five electrodes drawn in Figure 1a were not recorded, and six recorded ones are not drawn.

**Paper findings.** The paper's counts need 436 participants and the files hold 433. The paper also contradicts itself in several places, which are listed in the record.

**Main assumptions.**
- Fixed rules replace artifact and ICA component removal by hand.
- Participants need at least 60 s of clean data, which keeps 196 younger and 222 older adults (paper 198 and 227).
- Alpha power is the log spectrum minus the 1/f fit.
- wPLI is averaged over 6 s segments.
- The network threshold is a share of the strongest edges.
- The mixed model is my own Python version. It was checked on simulated data but not against glmmTMB.

**Questions for the paper's authors.**
- Were pre and post exchanged at some step?
- Who was excluded, and by what rules were artifacts and components removed?
- What is the formula for 1/f-corrected power?
- Which wPLI segments, threshold meaning and local efficiency version were used?
- How were the metrics rescaled and the factors coded for the beta model?
- Which comparisons did each Bonferroni correction cover, and were the pre and post tests paired?

**Questions to a reader.** None.

## 3. Protocol points

1. **Seeds:** the rule is per claim, but one ICA feeds every claim. I used a fixed starting point and no random numbers.
2. **`assumed`:** it is unclear when every outcome rests on a stand-in that never changes it. I set it only where the outcome varies across readings or without component removal, and listed the stand-ins as deviations.
3. **Who a mismatch is about:** the protocol says a mismatch between files and paper is about the data, but also that a problem with nothing wrong in the files is about the paper. I filed the task reversal under the paper.
4. **Electrode pairs:** the claims file says 2016 pairs of 64 electrodes, but restoring FCz makes 65. I used the 64 recorded ones.
5. **File identifiers:** 866 are too many for the notebook header, so the first code cell prints them.
6. **Re-runs:** any edit to the entry, even to text, forces a full 47 min run. I wrote the texts from a development run and then compared the numbers, which match.
7. **Version:** the paper names none, and its access date fits 1.0.2. I used 1.0.3, which holds the same data.
8. **Handover:** it removes the result cells and the summary, but other text can still give conclusions away. I worded those cells neutrally, though some plot titles and printed outcomes remain.

## 4. Runtime and failures

- **Final run:** 47 min, with all 866 recordings processed and none failed.
- **First full run:** it failed on a 75 min cell timeout. The notebook loaded numpy before the helper limited it to one thread. Importing the helper first fixed it.
- **Time limit:** because of that failure, the final run ended at 08:45, after the 08:32 mark. No analysis was changed after 08:32.
- **Blocked command:** one command was denied because it deleted my own temporary images. I wrote new images to a fresh folder, so nothing was lost.

The record is `attempts/yang-2025-differential-01.yaml`, and the entry is in `entries/yang-2025-differential/`.
