# Round 2 revision of `callaghan-2014-01`

## Outcomes
**No outcome changed, and no change is proposed.** The record stays at 26 reproduced, 8 partially reproduced, 3 not reproduced and 5 blocked. The verifier agreed with all 42 and rated no finding `critical`. The entry passes its checks and a clean run (477 s). Every number printed before is the same, apart from the corrected count below.

## The open question: `scanner-no-effect-maps`
The outcome rests on one PD* white matter voxel, with F = 28.222 against a limit of 28.210. The verifier pointed out that the limit also depends on how many residual images set the smoothness; SPM8 uses at most 64, and we use all 138.

| Residual images used | Limit | Voxel significant? |
|---|---|---|
| All 138 | 28.210 | Yes with the recorded brain volume, no with the summed one |
| 64, file order (SPM8's rule) | 28.092 | Yes with either volume |
| 64, five shuffled orders | 28.124 to 28.295 | Yes in 3 of 5 with the recorded volume |

SPM8's own rule, applied in file order, therefore supports the partial outcome. The paper does not give the order of people, so this is now stated as an assumption and added to finding 9 as a question for the authors.

## Corrected
- **Red nucleus claim:** the old cell counted 604 voxels outside the AAL atlas, and the verifier repeated that figure. It included the 146 voxels of the red nucleus itself, so the right number is 458. The notes now give counts by lobe and structure.
- **Callosum assumption:** the argument from the rates is limited to where it holds. The notes for `fig6-r2s-decrease` and `genu-not-splenium` now state the evidence against the assumption.
- **Other wording:** I corrected the text on the substantia nigra label, head position, vermis 10 and one mislabelled percentage.
- **Run cost:** the README said six minutes and 8 GB. Measured, it is about eight minutes and up to 12 GB, close to the protocol's 12 GB limit.

## Added
- **Plots:** I redrew or added every plot the verifier listed and looked at each one.
- **Spinal cord finding:** its cell now prints the README's sentence on raw data and the same check for snapshot 1.0.0.
- **Record:** round 2 is entered for all 42 claims. A note says that round 1's cell numbers refer to the first notebook.

## Not done
- **WFU atlas comparison:** no pinned public copy was found earlier, so the red nucleus gap in Table 1 stays unexplained.
- **Callosum extent:** only the paper's authors can settle how far from the midline it was taken.
- **Reader question:** none was added, because the verifier found no misreading in the claims file.
- **Protocol text and figures:** the verifier again lacked `docs/protocol.md` and the paper's figures. I can't supply either from this run.
