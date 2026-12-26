# Round 2 revision of `baden-2016-01`

The round-2 revision is finished. No outcome changed and none is proposed. `python tools/entry.py all entries/baden-2016` passes in 35 minutes, and nothing is committed.

## Outcomes
The verifier agreed with all 44: 26 reproduced, 5 partially reproduced, 1 not reproduced and 12 blocked. It also considers both round-1 disagreements settled. No finding is rated `critical`, so the round has no findings to record.

## Corrected
- **Soma positions (`roi_table`):**
  - Each field now uses the cell label or the label order, whichever fits more cells. The 124 cells with no region of matching area get no position.
  - This changed numbers only in two blocked claims, `groups-uniform-in-space` and `alpha-mini-independent-mosaics`, and in the field-placement check. The conclusions are the same.
- **`known-types-accounted-for`:** the text no longer says that all named groups have their stated properties. G31 and G32 are not lower in the contrast part of the chirp than just before it; they are higher, by 0.02 and 0.12.
- **`ventral-chromatic-preference`:** the Fig. E6b and E1e legends are now part of the evidence. The text says that support for green first is weak and that the outcome depends on it entirely.
- **G30 in the Summary:** it now gives the 22.4% share, its interval and its rank.
- **Finding 3:** it now says that the README does not explain the pixel labels, and describes field 36 correctly.
- **Smaller fixes:**
  - The README run time is now 35 to 45 minutes.
  - The G11 response timing, the names of the five groups tested and the field placement error are corrected.
  - Two omissions in the round-1 record are filled in.

## Added outputs
- A map of experiment 17 by group, with the number of fields each group occupies.
- The melanopsin ratings: 5 cells at 0.5 and 13 at 1.
- The responses of G31 and G32 by part of the chirp.
- Which groups resemble the alpha cells more than their minis do: three for G8, none for G24.

## Not done
- **Colour order and sparse PCA settings:** the dataset and paper do not settle these. They remain stated assumptions and questions for the paper's authors.
- **The 136 µm² question:** it was already in `questions/baden-2016.yaml` from round 1, so I added nothing. The verifier could not see that file.
- **Joint clustering search:** it still uses steps of five and one seed, as the text says.
