**Checker result:** `claims/baden-2016.yaml: 44 claims, 43 quotes, 11 statistical values, 0 problems`. It gave the same line before and after my edits.

**Ready:** yes. I set `ready: true` in the `checks` entry dated 2026-12-26.

## Changes, by claim
- **`gad-staining-separates-clusters`**: the counts of 5 in-between clusters and 8 with too few rated cells were in the statement but not in `expected`. I added both, and the criterion now covers all four counts.
- **`dac-fraction`**: I added a criterion. It says the "expected range" comes from the paper's reference 26, is not printed, and is not tested.
- **`high-cf-groups-hold-several-types`**: the statement was stronger than the paper. It now says coverage factors (CFs) higher than 2 "may indicate" multiple types, and the quote includes that sentence.
- **`alpha-large-somata`**: the criterion now cites the Methods' warning that somata cut by the field edge are underestimated (G5c).
- **`mini-alpha-smaller-arbours`**:
  - The quote now covers the ON pair.
  - The same-sublamina test is marked as a reading.
  - The missing dependency on the group assignment is added.
- **`g2-new-off-ds`**: the criterion now says "These cells" could mean both OFF DS groups or G6 alone.
- **`dsi-does-not-separate-ds`**: the source is paragraph 5, not 4. I removed a 10% cut credited to a registry convention that is not in the protocol or the paper. How large the overlap must be is now named as open.
- **`ds-groups-several-directions`**: I removed the same 10% cut and put two readings in its place. The quote now includes the sentence on the sustained ON DS types.
- **`few-groups-prefer-high-frequency`**: "fewer than half" and the zero line for low contrast preference are now marked as readings.

I also downloaded the paper's plotting code again. Its sha256 matches the one in the file, and the points the file takes from it are correct.

## What remains open
- **Supplementary Information:** it was not supplied, so I could not check it for details the criteria call open.
- **Figures:** none were available. Fig. 4c directions, Fig. E3e group sets and Fig. 5 ChAT band depths rest on readings.
- **Words without a measure:** the paper gives none for "uniform", "consistent", "independent mosaics", "closely resembled", "moderately" or "broadly". Outcomes on those claims will rest on assumptions.
- **`alpha-smi32-positive-mini-not`:** the fallback likelihood-ratio test is not in the paper. The criterion already records it as a deviation.
- **Lesser observations without a claim:** cluster separability (Fig. E2b), G19, the DS clusters merged into G4, G18 and G28, and the uneven PV labelling (Fig. E8). The main findings all have claims.
