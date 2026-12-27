**`claims/dominguez-alvaro-2020.yaml` is ready for an attempt** (`ready: true`), and I have added the `checks` entry.

**Checker:** `32 claims, 31 quotes, 22 statistical values, 0 problems`, the same before and after my edits. The 32nd claim comes only from a table and carries an `inferred` note.

I checked the file against the full text and the supplement, including its four figures. All expected values match the paper, no claim id changed, and each main finding has a claim. The main figures were not supplied as images, so those panels were checked from their legends only.

## Changes
- **`horseshoe-more-ss-layer3`**: the statement gave 6% as the general share of symmetric synapses. The paper gives 6% for macular synapses only; the general share is about 7% (Table 2).
- **`macular-as-smaller`, `neck-as-smaller-layer2`**: nothing said which unit decides if individual synapses and case means disagree. Case means now do, as an assumption.
- **`ss-shape-size-not-significant`, `target-as-size-similar-layer3`**: these already preferred case means; the reason now also cites Supplementary Figure 4B. By my reading of its histograms by eye, an ANOVA on individual synapses would be strongly significant, but the paper prints P > 0.05.
- **`density-layers-similar`**: the printed P = 0.18 does not follow from the four case densities per layer, which give 0.11. This is now noted; the test is unchanged.
- **`spatial-random`**: added the Results wording that supports using all reconstructed synapses.
- **`spine-head-multiplicity`**:
  - The printed percentages sum to 100, which supports leaving rare combinations out of the denominator.
  - Whether synapses outside the counting frame count is now named as open, with readings.
- **Header**: points 2 and 3 are corrected to match the above, and the paper's inconsistent overall ratios of asymmetric to symmetric synapses are listed.

## Still open
- **ANOVAs:** the paper states neither the unit nor a post hoc test. Tukey's test is the registry's choice.
- **`spatial-random`:** the paper judges the fit by eye, so the fit rules and the 22-of-24-stacks threshold are the registry's.
- **`as-size-by-shape-layers-similar`:** the paper's sentence contradicts its own Synaptic Size section. Reading it per shape is an interpretation, and the criterion says so.
- **`targets-layers-similar`:** the printed P = 0.46 for symmetric synapses does not follow from Table 5, which gives 0.40. Neither is near 0.05.

A cleanup command was denied, so the unpacked supplement and my scratch scripts remain in `/tmp/claude-1001`, outside the repository. Nothing was committed or pushed.
