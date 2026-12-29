# Round 1 revision, grootswagers-2024-01

**Outcomes:** none changed. All 33 claims stay "reproduced", and the verifier gave the same outcome for each. The full re-run passed (51 and 23 minutes), the entry check gives 0 errors, and I checked the rewritten conclusions against the new outputs. The round is recorded under `verifications`; nothing is committed.

## The EEG reference is no longer an assumption
`fig4-no-orientation-interactions` rested on assuming the data were used as recorded. The authors' own per-participant results, in the paper's repository, settle this:
- **Channels:** their searchlight results have 127 channels for everyone, while the deposited epochs of sub-07 to sub-16 have 128.
- **Accuracies:** for all ten of those participants, their accuracies are closer to ours as recorded.
- **Same test on their data:** it also finds 0 of 36 pairs, with a largest BF of 7.2 (ours is 6.9).

I removed `assumed` and rewrote finding 6, which had asked the authors about the reference. It now says the published results did not come from the deposited files. The conclusion still says the claim would fail with the average reference (BF 12.6). These files are used only for comparison, and round 2 should check this step.

## Replies to the verifier's points
| Point | Change |
|---|---|
| 1. Reference | Sensitivity stated; exact Table 1 matches printed (39 of 41 as recorded, 35 with the deposited reference) |
| 2. 20 Hz interactions | Limited to the five named interactions; the pairs that differ at 20 Hz are listed |
| 3. Two stages | Says it rests on the lenient reading and is weak for orientation; a pre-stimulus comparison was added |
| 4. Prolonged decoding | Says only the registry's own threshold is met |
| 5. Figure 3 rule | Passes by chance in 6% of shuffled time courses (6 to 11% over five seeds); similar dynamics not shown for orientation |
| 6. sub-02 events | No change needed |
| 7. Neighbour count | The code's count of 4 and FieldTrip's layout were run; same outcome as recorded |
| 8. Two folds | Match the `cosmo_chunkize` source |
| 9. Solver | Within 3 trials of an exact LDA for sub-06 and sub-09 |
| 10. Pre-stimulus points | Located at -100, -76 and -52 ms; cause not tested |

I also added the neighbour lists and attached every participant's accuracies to the notebook output.

One new sensitivity: with the code's neighbour count and the average reference together, `fig2a-central-occipital` would be only partially reproduced. The notebook and record say so.

## Not done
- **Epoch agreement at every time point:** checked on all 127 recorded channels at nine times (lowest correlation 0.9999). The full comparison would stream over 50 GB more.
- **S1 to S8 Figs:** the image files were not supplied, and I did not open the repository's versions.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.

The decoding notebook now takes about 51 minutes, close to the 60-minute limit. `tools/runner/chain.sh` was already modified when I started, and I left it alone.
