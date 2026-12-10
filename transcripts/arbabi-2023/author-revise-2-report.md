I've finished the round-2 revision. No outcome changed: the verifier agreed with all 30 (22 reproduced, 2 partially reproduced, 6 blocked), so nothing went under `proposed`.

The entry was re-run twice with `python tools/entry.py all entries/arbabi-2023`, once after the code change and once after the text edits so the executed copies match the final text. Every notebook passed, the check reports 0 errors, and every claim's numbers came out the same as before.

**Added output**
- Finding 2: the `finding-two-response-series` cell in `gouwens_mouse.ipynb` now prints all four files and their animal. They are sessions 637823738, 637824890, 637833126 and 637838825 of subject sub-636828314, all from animal 349020. The finding now names that animal.

**Corrected text**
- **README data checks:** it said every cell has a positive input resistance. It now gives the counts: 306 of 307 human cells (minimum -18.75 MOhm) and 4,172 of 4,175 mouse cells (minimum -88.37 MOhm).
- **Run times:** corrected to the printed times in the README, in `berg_human.ipynb` (extraction now "about four minutes"), in `gouwens_mouse.ipynb` (about 2 minutes, not 4, for the full extraction) and in the fig4g-gouwens deviation. The mouse models notebook took 30.8 min in the run the verifier read and 42.4 min in this one, so the README gives a range.
- **`berg_human.ipynb` Summary:** it now says the main human variance partition differs from the paper mostly because of the Methods' rule of 20 or more cells per t-type. With that rule, even on the cells with F-a features, donor (18.64), seal resistance (1.91) and medical condition (1.08) are still outside tolerance.
- **fig2f-human notes and conclusion:** they no longer call the unfiltered result "the paper's numbers". It matches the paper's values to their rounding, and its total of 34.80% is within tolerance of the paper's 35.6%. The notes also report the result with the 20-cell rule on the cells with F-a features.
- **link-berg-dandi notes:** the subthreshold features agree in 270 cells. For the other 8, both tables are empty, so they agree only in that both are missing.
- **fig4ab notes and deviation:** that the paper's full feature table used the F-a settings is now stated as an inference from how closely the features agree. The paper does not say so.
- **Round-1 reason:** "1.66 to 1.01" now reads "1.01 against the paper's 1.66", as the verifier asked.

**Recorded**
- Round 2 is under `verifications`, with 30 results, the verifier's reasons in its own words, and a `response` for each.
- There is no round `findings` list, because no finding is rated `critical`. The verifier agreed with "major" for finding 1 and "minor" for finding 2; I noted this under `reviewed`.

**Not done**
- No question was added to `questions/arbabi-2023.yaml`, because the verifier reported no place where the claims file misreads the paper.
- The six blocked claims stay blocked. The verifier called that a scope choice but agreed with the outcome.
- I left my round-1 response that says the extraction took "33 minutes" as written, since it records what was said in that round.
- Nothing was committed or pushed, as instructed.
