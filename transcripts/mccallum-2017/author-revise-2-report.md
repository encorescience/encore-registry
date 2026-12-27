I've answered the round-2 report, and no outcome changed. The verifier agreed with all 30, so nothing is `proposed` and no third round is needed. The entry re-ran from a clean environment (136 s) and passes its checks with 0 errors. Nothing is committed.

## Assumptions now stated
- **`fig3d-group1-returns-to-baseline`:** the rate measure is now listed as an assumption, as the verifier asked.
- **`fig3d-group2-above-baseline`:** the unit of clustering is now listed too. I also found that the position of the 2 s window matters: p is 0.063 when it is centred and 0.034 when it is trailing. That is stated as well.
- **`fig3-hypoxia-repeatable-days`:** still reproduced, but now marked as resting on the spike threshold, although the verifier saw no need for an assumption. At 6.7 SD on day 7, almost as close a match to Table 2 as the 5.1 SD used, Group 1 rises. That would make the claim partially reproduced.

## Added to the notebook
- **T2 alternatives:** a new section runs every claim that uses T2 (the threshold matched to the paper's Table 2) at the four closest thresholds for each day.
- **Statements no output backed:** the notebook now prints the SPARC search, the "complete" statements, the events per file and its own run time.
- **`fig4b`:** the bins at -2 and +2 ms are now printed.

## Corrected
- **Unsupported sentences:** all six the verifier listed are rewritten, along with the two incomplete headings.
- **Omitted results:** the 3, 3.5, 7 and 8 SD values it said were left out are now given.
- **Finding 2:** it said no metadata sheet identifies the nerve channel, which was wrong. The code folder's manifest names channel "B", though only a script comment says which amplifiers that is.
- **Round-1 record:** the missing reason for `fig4a-pc-stable` is added and credited.

## Not done
- **scikit-learn check:** I removed this statement from the record instead of adding the check to the notebook.
- **Reader question:** none was added, because the verifier found no misreading in the claims file that affects a test.
- **Critical findings:** none is rated `critical`, so there was nothing to record for that review.
- **Open questions:** the spike threshold and the hand-separated clusters can only be settled by the paper's authors. The record asks them.
