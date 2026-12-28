The round 1 revision of `dalley-2026-01` is finished. Both notebooks pass in one clean run (33 and 10 minutes), and `tools/entry.py check` reports 0 errors. Nothing is committed.

## Outcomes
Counts are for the paper's 100 claims, without the link claim.

| | Reproduced | Partial | Not reproduced | Blocked |
|---|---|---|---|---|
| Before | 40 | 9 | 8 | 43 |
| Now | 46 | 10 | 11 | 33 |

The verifier agreed with 96 of 101 outcomes. I changed all five it disagreed with:
- **Blocked to reproduced:** `fig1d-lobes`, `res-acute-culture`, `fig5h-l5it-fi-slope` (fragile) and `fig6f-l6-passive-top`. The first two rest on the paper's metadata table and use no recording.
- **Partial to not reproduced:** `res-morphology-no-covariate-effect`. This assumes that both of the code's lobe tests count.

The verifier found the line between tested and blocked uneven. The notebook header now states one rule for all claims, and says that its 5% part was adopted after the size check was first seen. The rule moved six more claims out of blocked, all with very few cells. The verifier had agreed these were blocked, so round 2 should look at them:
- **Reproduced:** `figs6d-l3-burst`, `fig4e-l4it4-broad-ap`
- **Partial:** `fig3m-l3-ephys-top-features`, `fig3m-l3-updown-ratio`
- **Not reproduced:** `fig4e-l4-ap-kinetics-top`, `figs5g-l4-discriminability-ephys`

## Added or corrected
- **New outputs:**
  - the layer 5 supertype classifier, and d' with shuffled labels
  - the rheobase folds, and potassium current ratios
  - stimulus counts, example sweeps, and the two cells whose rheobase differs from the table
- **Corrections:** the current axis of the paper's F-I curves is fixed, and Dunn tests now require a significant overall test first. Neither changed a deciding outcome.
- **Conclusions:** they now say where a result reflects the small sample. The d' results say little about the paper, because shuffled labels give similar values.
- **`fig7e-l5it-rin-sag`:** it stays reproduced but now rests on an assumption. With the Methods' sweep criteria it would be partial.
- **Record:** I added one finding, that the published code bins F-I curves by the current itself while the legend says current above rheobase. The matching misreading in the claims file is in `questions/dalley-2026.yaml`.

## Kept or not done
- **Four partial outcomes kept:** `figs10c-np-latency`, `figs5h-across-l2-l3`, `fig7f-rin-basal-length` and `figs12-rin-apical-length`. Their criteria name no partial result, so I used the protocol's definition. Each says that a strict reading gives not reproduced.
- **`figs10b-l5-supertypes-harder-ephys` stays blocked:** the subclass classifier it depends on is blocked. Its own run is now shown.
- **Imputation within subclass is unchanged:** it is the paper's method and already a finding.
- **Table S2 was not supplied:** I could not confirm which test the paper's morphology statement rests on.
- **Chirp features are not computed:** the FDR correction covers 22 features instead of 24, which the record states.

The first full run failed in `published_tables.ipynb` because GitHub returned 503 errors for about two minutes. Downloads now keep retrying for about eight minutes, and I ran the whole entry again.
