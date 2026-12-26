# Revision after round 2: lu-2019-01

**Outcomes:** none changed, and none is proposed for change. The verifier agreed with all 17: 16 are blocked as `data_missing`, and `gender-no-influence` as `methods_underspecified`. I re-ran the entry; it passes its checks with 0 errors, and no earlier number moved. Round 2 is recorded under `verifications`.

## Corrected or added

| Point in the report | Change |
|---|---|
| 1. "Clearly in 21 of 26" (README) | It now says that 21 of 26 recordings pass both timing checks. |
| 2. "22 of 26" sentence (cell 6) | Removed. The text gives the 21 that pass both checks, and says that passing does not show a clear response in a single recording, with sub-025 as the example. |
| 3. What would unblock the claims | The summary now asks for all three blocks, their conditions, and ratings of both intensity and unpleasantness. It says the contents of the undeposited table are not known. |
| 4. "Two blocks are missing" | Finding 1 now says one block is deposited where the design has three. The summary and the claim notes match. |
| 5. Manual rejection | The notebook prints the deposited code's heading, "Manually deleting bad trials and interpolating bad channels". It also shows that `mark_ica` and `rerefer` hold the same 348 ratings. Finding 4 is updated. |
| 6. Electrode count and channel labels | The notebook prints `ManufacturersModelName` and checks the labels in all 26 BDF files. Finding 7 names the cell that shows no channel is flat. |
| 7. Reference 1 s earlier | The notebook now says this falls after the ratings only if the trials followed the paper's timing, which the files do not show. The intervals span 1.0 s, where a random 1 to 3 s gap alone would span about 2 s. This is added to finding 6. |
| Round-1 reasons | The three omitted passages are restored, and the record says their cell numbers refer to the round-1 notebook. |

I also reworded the comparison of the mean rating with the paper's, so that it no longer assumes these 26 people are among the paper's 30.

## Not done, and why

- **Review of critical findings:** none is recorded, because no finding is rated `critical` and the verifier would raise none.
- **Reader questions:** none, because the verifier found no misreading that affects an outcome.
- **DataCite search:** the verifier did not check it and I did not repeat it. The notes still say it was made outside the notebook.
- **What keeps the claims blocked:** the other blocks and a condition key, the missing measures, and Supplementary Tables 1 and 2. These have to come from the depositors or the publisher.

Nothing was committed or pushed. `git status` also lists untracked items such as `.bashrc` and `scripts`. They appear to be sandbox placeholders and should not be committed.
