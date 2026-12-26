The round 1 revision is finished. `python tools/entry.py all entries/goard-2016` passes (366 s, 0 errors), and I checked the conclusions against the executed outputs. Nothing is committed.

## Outcomes
There are now 13 reproduced, 15 partially reproduced, 3 not reproduced and 15 blocked. Before, it was 12, 13, 6 and 15.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3c-fmc-response-and-delay` | partial | reproduced | Both shares are within tolerance with the earlier stimulus onset. |
| `fig4d-suppressed-latency-slow` | not | partial | Two of three regions exceed 400 ms, fMC by only 5 ms. |
| `fig6a-miss-hit-correlation` | reproduced | partial | fMC is 0.039, and the limit is 0.04. |
| `fig6-v1-stimulus` | partial | reproduced | One of 16 readings matches, under two of five seeds, so it is marked seed sensitive. |
| `fig6-v1-choice-weak` | not | partial | 4 of 16 readings meet the partial case. |
| `fig6-fmc-choice` | not | partial | 4 of 16 readings meet the partial case. |

- **Now different from the verifier:** three of the new outcomes are not the ones it gave. It had partial for `fig3c-fmc-response-and-delay` and `fig6-v1-stimulus`, and reproduced for `fig6a-miss-hit-correlation`, all with the old onset. Round 2 should look at these first.
- **Disagreement kept:** `fig6-ppc-stimulus` stays not reproduced where the verifier gave partial. With the new onset, no reading is above chance within the stimulus epoch under the claim's seed. One reading is under one other seed, so it is also marked seed sensitive.

## Corrected
- **Stimulus onset:** it moved from sample 5 to sample 4, because V1 activity already rises before sample 5. I decided this before running any claim with it. With sample 5, four outcomes would differ.
- **Choosing between readings:** my rule that the first readings decide is gone. Any reading the criterion lists can now meet a case, except for the two claims whose criteria name the first readings.
- **Circular support removed:** the error-trial rule no longer cites the Figure 6A match, and the rule for the 62 neurons on both lists no longer cites the paper's counts.
- **Statistics:** the rank-sum tests now correct for ties.

## Added
- Every neural claim is also run with the onset at sample 5, and without sessions fMC-5 and fMC-6. I kept those sessions because the paper's own counts include them; without them only `fig3c-fmc-response-and-delay` changes, to partial.
- New outputs cover V1 decoding before the stimulus, why listed neurons fail the selection test, and how often noise passes the latency rule. The notebook also quotes the passages from Mante et al.
- The attempt record has round 1 for all 46 claims, and three findings are updated. The README and runtime are updated too.

## Not done
- The authors' neuron selection still cannot be recovered: the test finds 42 to 89% of the listed neurons.
- Results by mouse are not possible, because the files do not identify mice.
- Values shown only in the paper's figures were not compared, and the Mante et al. supplement was not read. Two details that rest on it are recorded as assumptions.
- `entry.py check` without `ENCORE_LOCAL_DATA` still gives one error, "names a local path", for `goard.py`. It was there before this round: the archive page for Dryad asks for that path. With the variable set, as I ran it, there are 0 errors.
- I added no questions file, since the verifier found no misreading of the paper.
