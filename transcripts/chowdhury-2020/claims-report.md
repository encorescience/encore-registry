I brought `claims/chowdhury-2020.yaml` up to the current protocol from the full text. The quote checker reports 0 problems. Nothing was committed, and it is the only file I changed.

## Text read
- **Paper:** version of record, eLife 9:e48198 (Europe PMC, PMC6977965), with Methods, Appendix 1, decision letter and author response. Its one supplement, the transparent reporting form, was read too.
- **Figures:** `paper/` has no article PDF, so I opened Figures 1, 5, 7 to 11 and the three appendix figures at eLife. Values read by eye are marked as such.
- **Code:** `raeedcho/s1-kinematics` at `e6363cf`, the commit the paper cites, plus two pinned submodules (`TrialData`, `neuron-table`).
- **Datasets:** titles, descriptions and versions only.

## Claims
There are 19 claims. All have a quote and a criterion, 2 have statistics, and 8 have expected values. Seventeen rest on Dryad only. Two (hand speed, single-neuron separability) rest on both datasets, because the DANDI description lists no elbow or marker positions.

## What changed
- All ten old ids are kept. Each claim now has `datasets:` and a criterion, and the old top-level `dataset:` block is gone.
- Nine claims are new:
  - receptive field maps
  - tuning in both workspaces (260 of 288)
  - direction of the preferred direction (PD) shifts
  - session-by-session comparison, split from `fig7-pd-shift`
  - five from Appendix 1
- Expected values were added for Figures 4, 6 and 7.
- The tolerance on the 89% accuracy went from an unexplained 0.05 to the standard 10% (0.089).
- I dropped the "p < 0.05" recorded for the seven Figure 7B sessions, because the paper prints no p-value for them.

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| "Just as much" variance (Fig 5) | mean pR2 within 10%; paper's t-test per neuron |
| "Average over all neurons" (Fig 7B, OpenSim control) | pooled neurons; mean of session averages |
| "Generally small" shifts (Fig 7A) | one measure: hand-only against actual median shift |
| "Similar" hand speed (Fig 8B) | means within 10%; difference under one SD |
| "Many" separable neurons (Fig 8E) | half of a session's neurons; more than chance |
| "Many more" neurons (Fig 9) | share; number |
| "Many" inconsistent neurons (Fig 10) | more than in the two-workspace task; at least a quarter |
| Model consistency (Fig 11) | pR2 per condition; pR2 over both |
| "Comparable" force model (App. 1, Fig 3) | each model wins some neurons; averages within 10% |

- **Limits I set:** the 10%, one-SD, half and quarter limits are mine, not the paper's. The second reader should look at these first.
- **Settled from the code:** marker names, smoothing, trial and unit exclusions, and balancing of conditions, where the Methods are silent.
- **PD calculation:** the Methods and code differ, so the Methods are followed and the code is a variant.

## Missing or inconsistent in the paper
- No test is named for "the PD changed significantly" in many neurons, so that count is reported but decides nothing.
- No neuron counts are given for Figures 9 and 10 or for the Appendix 1 model comparisons.
- The paper does not say where the scaled OpenSim models for each monkey are; the OpenSim control may need them.
- The session in Figure 8D is Monkey C in the text but Monkey H in the legend.
- The reporting form swaps the monkey counts of the two experiments and names CRCNS as the archive; I followed the article.
