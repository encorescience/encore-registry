The round-2 revision is finished. The full run passed in 19 minutes with no cell errors, and `entry.py check` gives 0 errors. Nothing is committed.

## Outcomes
**No outcome changed and none is proposed**, so no third round is needed. The verifier agreed with all 36: 14 reproduced, 19 partially reproduced, 2 not reproduced and 1 blocked. Every reading gives the same outcome as in the previous run.

## Added
- **Movement size and the hand names (critical finding):** the verifier noted that the hand classifier might be following movement size. I repeated the test with the two hands matched for height and speed.
  - **Result:** the split stays, with accuracy of 0.65 to 0.81 within the two session groups and 0.19 to 0.35 across them.
  - **Which names are wrong:** the unilateral sessions still point to S1 to S4, including in the setting the verifier found weakest.
  - **Rating:** it stays `critical`, as the verifier agreed. The names in S1 to S4 are still described as "likely" wrong.
  - **Limit:** matching on peak height leaves only 8 samples per hand in S1, so that version says little about S1.
- **`fig6-lda-separates-states`:** the testing-sample and log-power variants are now printed under every reading. All give 6 of 6 sessions.
- **Mains interference:** the notebook now prints which ipsilateral sessions exceed all others.

## Corrected
- **Unsupported sentences:** all four are fixed.
  - Interference is far stronger in six ipsilateral sessions, not seven.
  - With random folds, the state-based method loses its ipsilateral advantage in r only.
  - Gamma3 power rises quickly after movement and decays slowly.
  - The `fig6-lda-separates-states` sentence now says what was run.
- **`fig8-ipsi-better-low-bands`:** the text now says recording quality may hide the beta difference.
- **Assumptions:** `fig4-informative-sites-low-bands` now lists its reading of the region as an assumption. I shortened the over-long lists and the questions to the paper's authors, including for some claims the verifier had not named.
- **Smaller fixes:** I corrected the README wording on hand names, the `decode.py` docstring, the citation in finding 3, and the round-1 reason for `fig13-bilateral-example`.
- **Record:** round 2 is entered for all 36 claims and for finding 1.

## Not done
- **Hand names and fold type:** only the paper's authors can settle these. Both remain stated assumptions, with questions to the authors in the record.
- **Questions file:** the verifier found no misreading of the paper, so I added none.
