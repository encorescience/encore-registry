The round 2 revision is finished. `python tools/entry.py all entries/goard-2016` passes (402 s, 0 errors), and I checked the changed conclusions against the new outputs. Nothing is committed.

## Outcomes
No outcome changed: 13 reproduced, 15 partially reproduced, 3 not reproduced and 15 blocked. Two changes are written under `proposed` for round 3:

| Claim | Now | Proposed | Why |
|---|---|---|---|
| `fig6-v1-stimulus` | reproduced | partially reproduced | The verifier is right. The one matching combination uses 41 to 64 neurons per session, and the criterion sets 100. With 100 pooled neurons, no combination matches under any seed. |
| `fig6-v1-choice-weak` | partially reproduced | not reproduced | It has the same problem, so I applied the same rule. The verifier agreed with partial, but said it would not hold if 100 neurons are required. |

I propose no change for `fig6-fmc-choice`, which the verifier raised for the same reason. Pooled, it fails at 100 neurons. In the one fMC session with 100, choice peaks higher than in PPC, mostly by about 0.01, and higher than in V1. No V1 session has 100 neurons, so V1 had to be pooled there. Round 3 may want to look at this reasoning.

## Added
- **100 neurons:** a new cell gives the neurons per session and the Figure 6 outcomes when only populations of 100 count.
- **Figure 7:** the two assumed details are now varied. Three claims keep their outcome. `fig7-suppressed-little-coding` would be partially reproduced with the axis averaged over the trial, and the record says so.
- **Smaller outputs:** which combination matches under each seed, the ratio of the two SDs, the share of latencies at 0 with the onset at sample 5, and the shifts in latency.

## Corrected
- I fixed every sentence the verifier quoted, in the notebook, record and README.
- `fig3c-ppc-heterogeneous` and `fig6-fmc-stimulus-absent` no longer carry the assumption flag. Keeping fMC-5 and fMC-6 is now labelled an assumption for `fig3c-fmc-response-and-delay`.
- The points missing from the round 1 reasons are added, and round 2 is recorded for all 46 claims.

## Not done
- **Mante et al. supplement:** I could not get it (Europe PMC returned an empty archive), so the two Figure 7 details remain assumptions.
- **Trials per decoding draw:** for pooled neurons only the fewest available was run, and the summary now says so.
- **Neuron selection:** the authors' selection is still not recovered, so every neural claim rests on their deposited lists.
- **No questions file or findings review:** the verifier found no misreading of the paper, and no finding is rated critical.
- **Local path check:** I ran the checks with `ENCORE_LOCAL_DATA` set to the staged Dryad folder. Round 1 reported that without it the check gives one "names a local path" error for `goard.py`; I did not re-test that.
