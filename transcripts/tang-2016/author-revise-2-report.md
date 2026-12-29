The round 2 revision of `tang-2016-01` is finished. No outcome changed and none is proposed, so there is nothing for a third round to review. The 43 claims stay at 14 reproduced, 11 partially reproduced, 12 not reproduced and 6 blocked. The entry re-ran cleanly with 0 errors, and I updated the conclusions to match the new numbers.

**The one disagreement: `fig1e-circular-fields`**
- The verifier would call it not reproduced; I kept partially reproduced and recorded the disagreement.
- "Mostly circular" holds in every variant (65.9% to 70.7%), while the stored 66.5% misses the 67.6% lower bound by about one point.
- The verifier compared it with `dsos-noncircular`, but that claim is only an exact count.
- The verifier was right that failed fits alone do not explain the miss, so I corrected that sentence.

**Outputs added**

| Claim or finding | Result |
|---|---|
| `fig5-low-high-pass-values` | Random values match at least 5 of 9 in 17% to 18% or 33% to 34% of draws, so the text now calls the partial match little evidence. |
| `table2-linearity-index` | All nine selective units against the rest gives p = 0.19. |
| `on-off-other-properties-comparable` | Without the five shared units, no reading falls below 0.05; orientation selectivity moves from p = 0.051 to 0.066. |
| Finding 1 (critical, verifier agreed) | The cited cell now shows the lags and chance percentages. The statement says the overlap is partial. |
| Findings 4, 5 and 6 | The flicker field names, the change from 123 to 130 circular fields, and the four penetrations in mouse m0679 are now printed. |

**Text corrected**
- **Verifier's wording points:** all ten are addressed. For example, the text now says how close the direction set comes to the printed slope and R2, and that the 87-unit match does not reach the printed C50 maximum.
- **Assumptions:** `fig3c-cutoff-sf` now names the right ones, and `fig3b-preferred-sf` and `sf-low-pass-half` mark theirs.
- **Slip in the report:** it says three of the six highest pairs are one trio. Only two are, because the third shares 37%. I noted this in the response.

**Not done**
- I added no question for a reader, because the verifier found no misreading that changes an outcome.
- `tools/entry.py` was run with `ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614` set, as in earlier rounds. The round 1 report says the check gives one error without it, because it rejects the `/tmp/dryad` path the Dryad guide prescribes. The tool or the guide still needs fixing.

Nothing was committed or pushed.
