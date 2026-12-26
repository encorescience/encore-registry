# Round 1 revision of `baden-2016-01`

The revision is finished: one outcome changed and one disagreement with the verifier is recorded. `python tools/entry.py all entries/baden-2016` passes in 18 minutes. Two full runs gave identical results, and nothing is committed. The record now stands at 26 reproduced, 5 partially reproduced, 1 not reproduced and 12 blocked.

## Outcomes
- **Changed: `alpha-mini-independent-mosaics`**, from not reproduced to blocked (`methods_underspecified`). The paper gives no measure of a mosaic, the p < 0.05 rule was mine, and the simulations show that a null result is weak evidence. The conclusion still says that nothing run supports the claim.
- **Kept, disagreement recorded: `cluster-numbers-bic`** stays not reproduced; the verifier would give partially reproduced because two other ridge penalties match.
  - I ran the full curves it asked for. Each of those ridges puts both cluster numbers within tolerance in only 2 of 5 seeds, and the adopted version does in none.
  - The adopted version is the only one whose features are localised in time, as the Methods say.
  - The conclusion says that both other ridges come closer to the paper.

The verifier agreed with the other 42 outcomes.

## Added
- **Colour order:** blue first is now a second reading, and it would reverse the outcome. The README, now printed in the notebook, never names green or blue.
- **Field placement:** somata and receptive fields share axes and signs, and experiment 17 forms a 3 x 3 grid. A mosaic test within single fields gives the same result.
- **Coverage factor:** without the 27 near-empty fields, the mean (2.82), G12 (9.61) and G17 (8.69) all miss tolerance. The conclusions now call the match fragile.
- **Consistency and joint clustering:** both hold with a ridge of 1 and with all recorded cells.
- **Smaller additions:** GAD67 counts without the five alpha clusters alone, and broad-type shares of all recorded cells.

## Corrected
- **High-frequency claim:** I had written that the share is smaller among low-contrast groups "in every version". That fails under some of the other feature versions. The claim stays blocked.
- **Wording:** the text now says that the 100% direction-selective shares are by construction. I removed the typed line of outcomes, and corrected the p-value for experiment 17 to 0.009.
- **Fitting code:** about 20% faster, with identical cluster labels in 100 test fits.

I added one question for a reader in `questions/baden-2016.yaml`, on which soma size distribution the 136 µm² threshold refers to. It does not affect the outcome.

## Not done
- The joint clustering search still uses steps of five and one seed, which the text now states.
- The single regression over all groups for SMI-32 was not run, because it gives the same contrast.
- I did not compare the sparse PCA code with its sources again, and the Supplementary Information is still unavailable.
- No finding is rated critical, so round 2 has none to review.
