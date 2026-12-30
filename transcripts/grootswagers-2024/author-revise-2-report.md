# Round 2 revision, grootswagers-2024-01

**Outcomes:** none changed and none proposed. All 33 stay "reproduced", as the verifier agreed. Both notebooks passed the full re-run (51 and 23 minutes) and the entry check gives 0 errors. The round is recorded under `verifications`; nothing is committed.

## Corrected
All nine sentences the verifier listed are fixed:
- **README:** the claim counts are now 13 and 8. It also says the duration claim holds under one of three readings.
- **Findings 6 and 8:** they now say the deposited epochs would change two outcomes. The second is `fig2a-central-occipital`, which would be partially reproduced with the code's neighbour count.
- **Duration claim:** the share is now "about 93%". The verifier counted 100 of 108 points for both features, but my re-runs gave 101 for spatial frequency. Its Bayes factor at 476 ms is 10.07, right at the threshold, so the text gives both counts.
- **Notebook wording:** the lenient two-stage reading, the noisy channels, the sub-10 peak and the summary's exception are reworded.
- **Record:** it now mentions the "128 electrodes" in the Methods, and says that the round 1 reasons use the old cell numbers.

## Added output
- **Solver check:** the identical differences at 100 and 148 ms are a coincidence. Different contrasts differ at the two times: 4 and 12 of 216 for sub-06, and 46 and 38 for sub-09.
- **sub-02's first 220 markers:** the verifier noted that their origin was only inferred. Their decoded levels match sequence 19, the one just before, at 0.349. The next best sequence at that rate reaches 0.264, and chance is 0.25.

## Critical finding
The verifier agreed that finding 1 (the sub-02 `events.tsv`) is critical, so the rating stays. The statement now covers only spatial frequency, colour and contrast, because orientation is near chance in sub-02 even with the right labels. It also cites the cell that compares the two dataset versions.

## Not done
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.
- **S1 to S8 figures:** still not checked, because the image files were not supplied.
- **Pre-stimulus points:** what causes the three points for spatial frequency is still untested, as the record says.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.
