The round-2 revision of `bai-2025-01` is finished. No recorded outcome changed, but I propose two changes for a third verification round. The entry re-ran cleanly in 57 minutes with 0 check errors. The outputs I compared line by line match the ones the verifier reviewed, apart from the added checks. Nothing is committed.

## Outcomes
The record still has 18 reproduced, 1 partially reproduced, 10 not reproduced and 1 blocked.

The verifier noticed that the seed deciding every microstate claim was the one for `fig2a`, while the protocol uses each claim's own. I fixed that rule first, then ran the main reading under each of the 18 claims' own seeds. Sixteen kept their outcome. The other two are written under `proposed`:

| Claim | Recorded | Proposed | Why |
|---|---|---|---|
| `fig2c-occurrence-a-decrease` | reproduced | not reproduced | Own seed gives p = 0.067. All five of its own seeds miss the threshold, as do 29 of all 31 seeds run. This is the verifier's one disagreement, and it was right. |
| `mood-change-no-correlation` | reproduced | not reproduced | Own seed gives p = 0.048 for positive affect with the coverage of B. This is very fragile: the 31 seeds split 14 not reproduced, 12 reproduced and 5 partial. |

## Corrected
- **sub-06 header:** I no longer cite it as showing the filter came before the ICA. It fits the opposite order at least as well. The main reading keeps its order because of the text of Methods 2.4, and the notebook says which outcomes depend on that.
- **Electrode names:** the wrong names add about four of the paper's eight changes, not "most". The README and Summary now say which cleanings and maps the "7 or 8 of eight" result holds for.
- **Smaller points:** I fixed the other overstated sentences, added the omitted results, and corrected the run time and two round-1 responses. The explained-variance values are now labelled.

## Added
- **Critical findings:** the verifier agreed with all three ratings. The notebook now checks each one in every version from 1.0.0 to 1.0.8, and all nine versions have all three problems.

## Not done
- **Extra seeds:** the 16 claims whose outcome held were run under their own seed only, not the four extra ones, to stay under the 60-minute limit.
- **Reader questions:** I asked none, because the verifier found no misreading that changes an outcome.
- **Still open:** only the paper's authors can settle the electrode names, the six exclusions, the maps used and the missing mood scores.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.
