# Verifier report, round 2: brezovec-2022

I checked the record, notebook, README and claims file against each other. `docs/protocol.md` was not in my materials, so I followed the task text. All paper quotes in the claims file occur in the supplied text, and I found no place where it misreads the paper.

## 1. Outcomes and assumptions

**I agree with all 54 outcomes** (33 reproduced, 15 partially reproduced, 6 not reproduced). Two of these changed my view:

- **figs3c-width-grows-with-lag, reproduced.** I now agree. With the notch at 1.8797 Hz, Q10 gives R = 0.496 (cell 53), and the criterion asks for one reading. The match is weak: 1 of 12 values, spread over 0.10 to 0.60.
- **fig6d-network-sizes, partially reproduced.** I now agree. Walking variable Wb with the Figure S7 contours recovers 0.59 and 0.63 of the two lists (cell 90). The record rightly calls this fragile. The adopted variable Wa recovers exactly half of the turning list, which is not enough.

Agreements that need a caveat:

- **fig2e-fsb-layers, not reproduced.** Read literally, the criterion is met. Forward peaks at bins 6 and 10 and ipsilateral peaks at bins 5 and 9 agree within one voxel, with a trough between them (cell 36). I still agree, because the troughs are only 2 to 10% deep and the forward peaks move when a fly is left out. This is a judgement that overrides the letter of the criterion.
- **figs3d-acceleration-same-pattern, partially reproduced.** This depends on which sign is a right turn, not only on the pairing of turn and side.
  - If positive dRotLabZ is a left turn, the panel's right turn is `zneg`. Its values are 0.824 to 0.881, all above 0.8 (cell 63), and the claim would be reproduced.
  - Cell 110 says positive is a left turn if neither image is mirrored. The record gives the numbers but not this consequence.
- **fig5a-state-not-unique, not reproduced.** This rests on requiring the code's definition of walking. The record states that and gives the alternative.

**Assumptions**

- **Pairing of turn and side.** It is stated and now reasonable. The video and the registration together support it if neither image is mirrored, or if both are.
- **Contrary evidence is left out.** The deviation calls it "the paper's own pairing". The claims file header says the paper's scripts order positive dRotLabZ as the left turn. I raised this in round 1, and neither the record nor the notebook mentions it.
- **Other assumptions.** The notch rate, recovered slice times, affine registration, walking variable and Figure S7 contours are stated and reasonable.
- **Missing flag.** `fig5a-unique-maps-sparser` and `fig5a-forward-state-similar` lack `assumed: true`, although they use the same recovered slice times as flagged outcomes. Their results hold under every reading.

## 2. Sentences the outputs do not support

**Wrong**

1. **figs6a**, cell 99, the record's note and its response: "both distances exceed the null in five of the nine flies."
   - Cell 98 shows **four**: 087, 089, 097 and 098, using the 90–100 um bin.
   - With the 100–110 um bin it is two (087 and 097). Fly 100 fails at 5 um.
2. **figs6a**, cell 99 and note: "The absolute values are hundreds of times the paper's."
   - This is true per voxel only. Per um3, the criterion's other reading, dividing by the printed 33.8 gives about 8 to 24 times.
   - My round-1 reason made the same mistake: 17 against 0.71 is about 24 times.
3. **fig3cd-angular-motor-regions-lead**, cell 60 and note: "With the other pairing of turn and side two or three of the six lead by the 10th percentile."
   - This covers only filters chosen by peak (cell 106). The outcome rests on filters chosen by correlation.
   - For those, the other pairing equals the printed contralateral result, **5 of 6** (cell 59). That would be a partial reproduction.
4. **Cell 8**: "The other pairing is run for every result that depends on it." The README says the same: "the notebook shows the other one."
   - It was not run for the lobula and fan-shaped body profiles, the filters chosen by correlation, the network searches or the NBLAST replacement.
5. **Cell 8**: "What the results need is only that these two belong together." This is false for figs3d (section 1).
6. **Summary (cell 119)** and the walking-variable deviation: the other two readings are run "in every result that uses the regions or masks."
   - They were not run for figs6c (cell 87) or figs7 (cell 103), and both carry this deviation.
7. **Finding 12**: "median correlation 0.34 to 0.49." Cell 66 now gives 0.345 to 0.480. The claim's own note has the correct 0.34 to 0.48.
8. **Finding 7**: "no region's mode is later than 720 ms after deconvolution." This holds with the notch at the volume rate. The Q2 variant at 1.8 Hz gives 740 ms (cell 50).

**Incomplete or without printed support**

9. **figs6a** `measured` gives 1766 and 143.8, while cell 98 prints 1754 and 143.7. "It varies by about 1% between runs" has no output behind it.
10. **figs6a** note: "The outcome is the same under all five seeds." Cell 98 prints only the number of bins passed, not whether the 5 and 100 um bins pass.
11. **fig3cd-turning-input-regions-lead**, cell 60: "with every notch factor at the volume rate." This needs "after deconvolution". Without it, 2 of 4 regions lead by mode and 1 of 4 by median (cell 59).
12. **fig6b-other-dns-high-rank**, cell 88: the note omits that DNa04 leaves the top 1% with the other walking variables (rank 404 with Wb, 650 with Wc, cell 87).
13. **fig2e** response: "The result says that this is a judgement." Only the record's note says so. The result in cell 37 does not.

All other result sentences, Summary counts and table entries, README statements and notes agree with the outputs.

**My round-1 reasons in the record.** All 54 are carried over, 53 word for word and one with "rather than" changed to "instead of". Two qualifiers were dropped:
- The † mark on 12 claims, meaning the outcome depends on the turn sign.
- "(weak)" on fig2a-plp-column.

## 3. Round-1 points

| point | status |
|---|---|
| 1. Turn sign | Mostly resolved. Mirroring evidence was added and most other-pairing runs are shown. Items 3 to 5 above and the omitted code labelling remain. |
| 2. Notch frequency | Resolved. The gain at 1.8797 Hz is 0.0 at every Q (cell 48). |
| 3. Walking variables downstream | Resolved for the Figure 5C regions and the networks. Not run for figs6c and figs7. |
| 4. Unique walking inside the brain | Resolved. Wc stays below 1% and Wa above it (cell 76). |
| 5. Affine-only registration | Resolved as a sensitivity test with 4 um shifts (cells 45 and 87). It shows that NO coverage and the exact Dice ranks are not firm, and the record says so. |
| 6. Contours read by eye | Resolved. The derivation is stated and 30 settings are shown. |
| 7. Range across variables | Resolved (cell 50). |
| 8. Edge bins as peaks | Resolved. |
| 9. Table S1 readings | Resolved. The limit is stated and the missing cell is named. |
| 10. Approximations | Stated. No action needed. |

**What remains that bears on a conclusion**

- Whether exactly one image is mirrored cannot be settled from the files. If so, these change:
  - fig1-turning-ipsilateral, fig3cd-ipsilateral-first and fig4ij would fail.
  - fig4a-lh-angular-gradient and fig3cd-angular-motor would become partial.
  - fig2a-plp-column, fig2h, fig3cd-turning-input, fig6ab and fig6b would weaken or fail.
  - The network results are untested under that pairing.
- figs3d changes to reproduced if positive dRotLabZ is a left turn.
- figs3c and fig6d-network-sizes each depend on one favourable setting.

## 4. Critical findings

**No finding is rated `critical`.** Five of the 15 findings carry a severity: two `major` and three `minor`. No finding gives `versions` or `fixed_in`.

I would not raise any of them to `critical`. The closest is finding 2 (turn sign, side and mirrored movie), and cell 111 shows what it states. It establishes missing documentation and a reversed z axis, not that the data are filed under the wrong side, so `major` is right. It should also mention the paper's scripts that label positive as left.

Cells 109, 113, 115 and 117 show what the other four rated findings state, and I agree with their ratings.

Findings 10 and 11 ask the same question about the contours and could be merged.
