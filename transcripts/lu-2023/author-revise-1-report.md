The revision of `lu-2023-01` after round 1 is done. Three outcomes changed to reproduced, giving 9 reproduced, 11 partially reproduced and 3 not reproduced. Both notebooks passed the full re-run (21 and 49 minutes), and `entry.py check` gives 0 errors. Conclusions, README and record match the new numbers. Nothing is committed, and the claims file is unchanged.

## Outcomes that changed
These went from partially reproduced to reproduced, and all three rest on an assumption about the filter:
- `fig2a-new-immediate-faces`
- `fig2a-immediate-delayed-faces-over-scrambled`, which also depends on the seed (one of five gives partial)
- `fig2b-familiar-more-substantial`, by number of significant cells; by mean accuracy, familiar faces lead in only one of three pairs

**Cause:** the verifier suspected slow drift, and was right. The authors' own epochs match a filter that keeps nothing outside 0.1 to 30 Hz, not EEGLAB's default, which round 1 used. I chose the new filter by comparing signals, before decoding the claims with it. With the default filter, all three are still partially reproduced, and the notebook shows this.

**Marks that changed:**
- `fig2a-new-delayed-familiar` no longer depends on the seed.
- `fig2a-immediate-delayed-above-chance` now does.
- `fig2a-new-delayed-familiar` and `fig2b-new-delayed-minimal` are newly marked as resting on an assumption.

## Added or corrected
- **Usual cluster test:** it is now a row for every claim except `layer2-pca-307`, which has no such test. With the adopted readings it changes no outcome.
- **Layer 2 components:** standardising the nodes gives 286, within tolerance of 307, against 214 as adopted. I did not adopt it, because the Methods do not mention it and the results then look less like Figure S3.
- **Figure S3:** the modified networks are now compared with it. This supports the absolute ranking at layer 16, but does not settle the Fatigue parameters, so that citation is gone.
- **"O9 both" rows:** they now read undefined wherever the similarity cannot be computed.
- **Other points now shown:**
  - decoding without an effect gives about 0.484, not 0.5
  - eye artefacts remain after ICA, notably in sub-006
  - `fatigue-over-sharpening` holds on counts, not on the paper's pattern over time
- **Record:** round 1 is entered for all 23 claims, and three findings are added at the end. The verifier's opening count (7 reproduced, 13 partial) differs from its own table (6 and 14); I used the table and noted this.

## Not done
- **Another VGG-Face port** was not tried, so the Figure 4 mismatches still cannot be put down to the paper.
- **The default filter with ICA** was not re-run for Figure 4, to save time; it is shown there without ICA.
- **The verifier's two points on the claims file** (fixed clusters, and layer 16 ranking fixed in one claim but open in another) led to no edit. They do not misstate the paper, so I treated both as open details.
