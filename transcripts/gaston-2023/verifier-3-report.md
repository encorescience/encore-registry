# Verifier report, round 3

The attempt record holds 30 claims and one `proposed` entry, for `fig3a-surprisal-in-stg`. I reviewed only that one. I did not re-run anything. Cell indices are for `single_words.ipynb` (SW).

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig3a-surprisal-in-stg | reproduced (now partially_reproduced) | **Agree** | None; keep `assumed: true` | In the main reading both parts of the criterion hold (SW [35]). (a) 55 of 110 left and 71 of 108 right sources of the superior temporal gyrus are significant. (b) The peak of the map, t = 5.71, is in right Heschl's gyrus. The main reading was not chosen to reach this result. The outcome rests on that reading, because (b) fails in two of six. |

## Basis

**The numbers derive from the data.**
- SW [35] uses the maps computed in SW [31] from the fitted models: full model minus model without surprisal, smoothed, then a t test with TFCE and 10,000 random sign changes.
- It computes both parts of the criterion from those maps and the aparc labels; no result is typed in.
- The counts agree: 55 + 71 = 126 superior temporal sources in the region table, and the table sums to the 561 significant sources in SW [31].

**The criterion is applied as written.**
- It asks for (a) significant sources in the superior temporal gyrus, and (b) the peak t in that label or in Heschl's gyrus. It is reproduced when both hold.
- The code tests exactly these labels. The peak is taken over the whole analysed area.
- Each hemisphere is reported, as required. In the main reading the peak is in Heschl's gyrus in both (t = 4.89 left, 5.71 right).

**The choice of main reading was not made to reach the result.**
- **Lexicon:** stress stripped gives r = 0.389 for the predictor correlation, which rounds to the printed 0.39. Stress kept gives 0.399 (SW [14]). This is independent of the maps.
- **Scale:** linear follows the paper's text, which states no transform.
- **Metric:** the l1 norm is the deciding metric the claims file names for the neighbouring map claim on entropy.
- The same reading was already the main one in round 1, and it decides the other map claims.

**Fixing the arithmetic did not produce the result.** The settings were added after the peak was known to move between runs, so I checked this. The outputs I reviewed in round 2, made before the fix, already had the main peak in Heschl's gyrus with largest t = 5.71. The new run gives the same.

**The claims file does not misread the paper here.** The quoted sentence is in the Discussion. The paper judges the map by eye, and the claims file says that the peak measure is the readers' own assumption.

## Limits to state with the outcome

1. **Two of six readings would give partially reproduced (SW [35]).** (a) holds in all six. (b) fails for the 0.6 power scale with the l1 norm (precentral, 26 mm away) and for stress kept with squares (middle temporal, 11 mm away). The first matters more: it changes only the scale, which the paper leaves open, and keeps the deciding metric.
2. **The peak is a near tie.**
   - The largest t is 5.71 inside the two gyri and 5.46 outside.
   - With one participant left out, the peak stays inside in 14 of 18 maps. On squares, otherwise the same reading, it stays in only 7 of 18.
   - The author reports that an intermediate run put the main peak in precentral cortex. That output is not in my materials.
   - Fixed arithmetic makes the result repeatable, but does not make the location more certain.
3. **The effect is not confined to the superior temporal gyrus.** 126 of the 561 significant sources lie there. Supramarginal (109), postcentral (97) and precentral (88) cortex hold many of the rest. The criterion does not ask for confinement, but the conclusion in SW [36] should say this.
4. **The maps use the squared error in fitting, not the paper's l1 error.** The record states this. How it affects the peak is untested.

The proposal's reason and SW [36] match the printed output, and they disclose limit 1 and the near tie. They omit the 7 of 18 figure on squares.

## Edits needed if the change is adopted

- Set the outcome to `reproduced`, keep `assumed: true`, and remove the `proposed` entry.
- Remove the sentence in the record note that the old outcome is kept because none may change in round 2.
- Update the result line and closing sentence of SW [36], the summary row in SW [66], and the README row.
