# Verifier report, round 3

The claims file has 78 claims. The attempt record has 59 reproduced, 14 partially reproduced, 4 not reproduced and 1 blocked. Two outcomes carry a `proposed` entry, and I reviewed only those. All cell indices are for `03_imaging.ipynb`.

| Claim | Outcome in record | Proposed | Agree | Outcome if different | Reason |
|---|---|---|---|---|---|
| fig4b-tg-novel-clustered | partially_reproduced | reproduced | Yes, assumed | none | With H2 among the types new in the medulla, both intervals lie above 1 under five of five seeds (cell 48). H2 is the hot cluster stronger on warming (cell 27), which is the paper's description of HH. Five other sets of clusters also pass (cell 88). |
| fig4c-decode-temperature | partially_reproduced | not_reproduced | Yes | none | Median test R2 is 0.877 (reading a) and 0.861 (reading b) (cell 59). The criterion needs more than 0.9 under one reading and has no partial rule. |

If both are accepted, the record becomes 59 reproduced, 13 partially reproduced, 5 not reproduced and 1 blocked, plus one move from partial to reproduced: 60, 12, 5 and 1 in total.

## fig4b-tg-novel-clustered

**Numbers derive from the data.** Cell 48 relabels the clusters and calls the same `spatial_metric` on the same coordinates, with the same seeds as cell 47. No value is typed in.

| Grouping, claim's seed | In the ganglion | New in the medulla |
|---|---|---|
| H2 as H (cell 47) | 1.10 (1.072 to 1.131) | 1.09 (0.996 to 1.168) |
| H2 as HH (cell 48) | 1.10 (1.077 to 1.127) | 1.11 (1.063 to 1.168) |

Over all five seeds with H2 as HH, the lowest bounds are 1.075 and 1.061, as the record says.

**The choice was not made to reach the result, though it came after the near miss.** I asked for this grouping in round 2, once 0.996 was known. Four things support it on other grounds:
- The claims file names types by the paper's descriptions, and puts HH among the new types. H2 has 0.274 activity on rising and 0.107 on falling temperature above 25 C (cell 27). It also peaks at 30 C and is higher for increasing temperature, p 1.1e-9 (cell 68).
- The record already read H2 as the hot and heating type in fig3def-types-tile-stimulus and fig7c-reversal-weights.
- The 0.1 threshold in `with_hh` decides nothing here. H is at +0.062 and H2 at -0.167, so the sign alone gives the same grouping.
- The result does not depend on H2 alone. Both intervals are above 1 with the HH stand-in, which leaves H2 out (cell 47), and in all four redraws and with the 0.5 cutoff (cell 88). Redraws 1 to 3 have no hot cluster stronger on warming, so they support the claim but do not test the reading of H2.

**The criterion is applied as written.** It uses mean distances, a shuffle over all segmented neurons, 1,000 shuffles for the claim's seed, a minimum of 6 neurons per group, and a bootstrap over fish.

**Limits to state with the outcome**
- The template method, which is this attempt's own naming rule, still calls H2 "H" (fit 0.65, cell 22). Its fit to the HH template is not printed.
- Whether the ganglion's hot cluster is also stronger on warming is not shown. If it were, H2 would be less clearly new in the medulla.
- The variants with inverse distances and with a shuffle among clustered neurons were not run for this grouping.
- The effect is small, about 10% above chance.
- Keep `assumed: true`, for the reading of H2 and the 0.71 cutoff. Keep `seed_sensitive: true` only if it is meant to cover the old grouping, since the new one agrees under every seed and redraw.

**Text to correct if the change is accepted**
- The deviation "One fish with fewer than 6 neurons in a group is skipped" no longer holds. Cell 48 uses 13 of 13 fish.
- "The other claims read H2 as the hot and heating type" (cell 50 and the notes) is too broad.
  - In fig7c-general-weights, the mean of the change types (-0.236, cell 83) leaves H2 out, because the code reduces its name to H. Including it gives about -0.222 by my arithmetic from the printed coefficients, so I expect no change of outcome.
  - In fig4d-types-tile-gradient, the printed "fits" for H2 is judged by the rule for H (cell 68). H2 also meets the rule for HH.
- Cell 50 and the summary in cell 90 still give the old outcome.

## fig4c-decode-temperature

**Numbers derive from the data.** Cell 59 fits one ridge regression per fish on the predicted activity. The inputs are standardised on training data only, and the score is taken on held-out data. The medians are over 101 fish.

| Test | Median R2 |
|---|---|
| Reading (a), trajectories held out (cell 59) | 0.877 |
| Reading (b), random split of frames (cell 59) | 0.861 |
| Reading (b), four more seeds (cell 62) | 0.862 to 0.865 |
| Reading (a), one cluster per type (cell 59) | 0.813 |

**The criterion is applied as written.** Both readings miss 0.9, and no rule allows a partial outcome. Partial was given because temperature can be decoded fairly well. That is true and belongs in the notes, but it is not in the criterion.

**The change does not favour a result.** It moves the outcome away from the paper and matches how figs1de-temperature-change-range and figs3f-mostly-nonlinear are treated.

**Limits to state with the outcome**
- The miss depends on which clusters come out. Redraw 2 gives 0.930 and 0.955, and the 0.5 cutoff printed in the Methods gives 0.948 and 0.965. The other three redraws reach at most 0.894 (cell 88). Round 1, with another selection, had 0.972 and 0.980.
- This is therefore weak evidence against the paper. Keep `assumed: true` and `seed_sensitive: true`, and keep these values in the notes.

**Text to correct if the change is accepted:** cell 63 and the summary in cell 90 still give the old outcome.

**One inconsistency remains.** fig3-segmented-neurons also has no partial rule and stays partially reproduced. The reason for this proposal cites two claims without a partial rule and does not mention that one. It differs in having two expected values, one of them within tolerance, and the record says so. No change to it is proposed, so I give no outcome.

## Claims file

I found no misreading of the paper in these two claims. For fig4b, the paper's text does not list which types count as present in the ganglion. The claims file takes the list from the code, and it agrees with the three ganglion types in the Results. For fig4c, the quote and the 0.9 threshold match the Results, and reading (a) matches the Figure 4C legend.

## Not checked

- I did not re-run the notebook or download data, as instructed.
- `docs/protocol.md` is not in the directory, so I followed the instructions in the task message.
