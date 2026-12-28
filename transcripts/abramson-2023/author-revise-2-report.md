## Revision report, round 2: `abramson-2023-01`

**Outcomes:** none changed and none is proposed for change, so no third round is needed. The verifier agreed with all 16: 10 reproduced, 3 partially reproduced, 3 not reproduced. I re-ran the entry from a clean environment (97 s), and it passes its checks with 0 errors.

**Corrected or added, by the verifier's points**
- **Maximum firing rates (figs3-max-firing-rate-similar):** the record said the authors' published rates "are higher", with no output behind it. The notebook now prints the comparison. They are higher in 275 of 334 cells (median ratio 1.55), not in all, and the text says so.
- **Finding 3:** the notebook now prints the dataset README's lines on the session fields. They name `alltreadmill`, and do not mention the table `treadmill` or any flag.
- **Finding 4:** its wording was too strong. The README and the sheet do name the analyses, bins and metrics. What they leave out is the threshold and the rule for keeping cells, and the finding now says that.
- **Finding 8:** a new cell shows which columns the authors' script uses for the maximum rate. As written they give 679 cells; the three real peak rates would give 676, so the slip matters little.
- **Finding 9:** a new cell shows Equations 3 and 4 and the p-value labels as printed, in one place.
- **Seed labels:** they now say "registry's standard seed".
- **Round-1 cell numbers:** a note in the record explains that they refer to the round-1 notebook. Another says that cells from 17 on are now two higher than in the round-2 report.

**Record:** round 2 is entered under `verifications`, with a reason and response for each claim. It has no `findings` block, because no finding is rated `critical`.

**Not done, and why**
- **"Assumed" mark on figs3-max-firing-rate-similar:** I left it off. All 12 readings agree, and the verifier called this defensible. A deviation now explains it.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
- **Remaining limits:** seven outcomes still rest on the adopted reading of the cell selection. The three missing BK49 sessions leave the nine and nine session split and BK49's own test undecided. Neither can be settled from this dataset.

Nothing was committed or pushed.
