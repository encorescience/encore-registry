I've written `claims/fischer-2020.yaml` with 54 claims. It passes `tools/claims_check.py` with 0 problems, and nothing is committed.

**Text read**
- I read the eLife version of record (PMC7064342) in full: Results, all legends including the figure supplements, and Methods. The paper has no separate supplementary text.
- There was no PDF under `paper/`, so I read the figures on eLife's site for axes, units and panel values.
- The paper's only code, "Source code 1. Analysis code", is not an analysis. It is the program that ran the task, and it fixes only the track geometry and the behaviour columns.

**Counts**

| Claims | Quotes | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 54 | 54 | 25 | 32 | 54 |

**Details left open, with the readings named**

Each criterion's first reading is the base, and the others are run one at a time from it.
- **Transients:** whether the "six standard deviations" are taken over the baseline or the whole trace.
- **Task-engaged neurons:**
  - the form of the 3 SD threshold and of the shuffle z-score
  - which alignment must pass
  - the reward point (delivery or zone entry)
  - where a trial ends
- **Behaviour:** which lick counts as the first (any, or first after the landmark), and the span over which licks are shuffled.
- **Decoder:** the response in a single trial (mean or peak).
- **Location reconstruction:** where the maps end and how activity is scaled.
- **Layers:** the groups and units of the ANOVA.
- **Landmark with running (Figure 5):** whether a neuron counts once or once per trial type, and the black box window and which periods are used.
- **Naive against expert (Figure 6D):** which correlation is meant.
- **V1 axons:** how boutons are merged into one axon, and how negative ratios are treated.

**Missing from the paper**
- **Normalisation in Figures 4C, 4D and 7H:** it is never stated. The means and medians of 4C and 4D are therefore not expected values. The 7H slopes are, with a caveat.
- **No measure or cut-off:** the paper gives none for "single peak", landmark tuning, even tiling, similarity between layers or imaging stability. Those criteria use limits read from the figures, or say that the choice is not the paper's. The single-peak claim rests on an assumption.
- **Second Dryad deposit:** the paper lists `10.5061/dryad.6vd388v`, but Dryad's API did not find it.

**Contradictions in the paper, noted at the claims**
- Figures 3H and 4H: the text and the legends name different tests.
- Engaged neurons are given as 491, 367 and 418, 535 (summed from a panel) and 736.
- Figure 6F: the long-trial bars do not match the legend.
- Figure 5I: amplitude is marked as different, but the text calls it similar.
- The figure of 0.5% speed-modulated neurons on short trials does not fit n = 29.
- The p-values for successful against unsuccessful trials may have been swapped.
