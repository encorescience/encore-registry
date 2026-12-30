I've answered every point in the round-1 report, and two outcomes changed. The entry re-ran from a clean environment in 220 s with 0 errors. The record now has 11 claims reproduced, 4 partially reproduced, 4 not reproduced and 3 blocked. Nothing is committed.

## Outcomes changed
Both went from reproduced to not reproduced, as the verifier would have it:
- **`fig1-light-dark`**: preferred directions turn by about 18° in the dark and back again (corrected p = 0.001 to 0.004).
- **`cw-ccw-mean-direction`**: the two turning directions differ by 10.9° (p = 0.0018).

The paper does not say how angles are subtracted, and the claims file leaves it open. I now take differences the short way round the circle, recorded as an assumption. With raw degrees both claims would be reproduced, but only because a few cells cross 0/360. Without those cells the raw-degree test finds both effects too.

The protocol judges a claim of no difference on the paper's test "as written", which could be read as favouring raw degrees. I recorded that as a deviation for round 2 to review.

## Added or corrected
- **Place modulation (`fig2be-no-spatial-modulation`)**: still not reproduced, now worded as failing an assumed bound, not as evidence of place coding. A new simulation replaces the old one. Cells driven only by direction fail the preferred-sector bound as often as the real ones (about 21 of 42).
- **Figure 2D**: the deposit's own plots of these sessions print rates within 2% of mine, not the figure's. The two failures may be a mismatch between the figure and the deposit.
- **Figure 1A, cell 12**: the misfiled plot is shown with both units' curves over it. The text now says the outcome rests on this choice.
- **Head direction count**: all 39 units picked by the rule have a single main lobe, which had not been tested.
- **Units below 1 Hz**: I corrected a wrong sentence. Three of eight readings agree, so this count is weak support.
- **Theta skipping**: a positive index is a weak test, since 64 to 69% of flat autocorrelograms give one.
- **Blocked claims**: the README is now printed and does not help. Matching the 702 unlabelled rows by spike shape did not identify units, so all three blocks stand.
- **Data checks**: I added the paper's sampling rules, a raw page beside its parsed values, the original folder names and file checksums.

## Not done
- **Histology sections** are not shown, because the cells cannot be placed without electrode depths.
- **The published Figure 2D panel** is not shown beside the deposit's plots, because the registry does not copy figures.
- **Mean direction at the spikes and the angular-velocity readings** still cannot be run, because head direction over time is not deposited. The verifier accepted this.
- **No reader question** was added, as the verifier found no misreading of the paper.

Critical findings are reviewed in round 2, so none is recorded for this round.
