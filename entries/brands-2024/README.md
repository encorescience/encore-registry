# Brands et al. (2024) from OPENNEURO:ds004194

Tests the findings of [Brands et al. (2024)](https://doi.org/10.1371/journal.pcbi.1012161), "Temporal dynamics of short-term neural adaptation across human visual cortex", on snapshot 3.0.0 of [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0). The dataset holds the paper's intracranial recordings of four patients (sub-p11 to sub-p14) who saw single and repeated images of six categories, with the authors' broadband signal, electrode lists and model fits.

All 30 claims were tested: 25 are reproduced, 4 partially reproduced and 1 not reproduced.

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| 79 visually responsive electrodes (17, 15, 47) | Reproduced |  |  |
| 26, 12 and 6 category-selective electrodes | Partially reproduced | yes |  |
| Category scaling improves the DN model | Reproduced |  |  |
| DN model better than L+Q and A+S | Partially reproduced |  |  |
| Sustained response lowest in V1-V3 | Reproduced |  |  |
| Slower rise in higher areas | Reproduced |  |  |
| Wider transient in higher areas | Reproduced | yes |  |
| The broadening grows with duration | Reproduced, by the criterion only |  |  |
| LOTC more sustained than VOTC | Reproduced |  | yes |
| DN model predicts the response shapes | Reproduced |  |  |
| Same area differences for preferred and non-preferred images | Reproduced |  |  |
| Repetition suppression that recovers with the interval, in all areas | Reproduced |  |  |
| Second response has a higher peak and weaker decay in V1-V3 | Partially reproduced | yes |  |
| Recovery at 533 ms of about 88, 71 and 73% | Reproduced |  |  |
| Average recovery highest in V1-V3 | Reproduced | yes | yes |
| Long-term recovery highest in V1-V3 | Reproduced |  |  |
| DN model predicts the recovery by area | Reproduced |  |  |
| DN model underestimates suppression in VOTC and LOTC | Reproduced |  |  |
| Area differences larger for preferred images | Reproduced |  |  |
| Slower drive and normalization, more of it lingering, in higher areas | Reproduced |  |  |
| tau1 higher in VOTC and LOTC | Reproduced |  |  |
| Exponent n higher in VOTC and LOTC | Not reproduced | yes |  |
| Lower long-term recovery for preferred categories | Reproduced |  |  |
| The preference effect is largest at long intervals | Reproduced |  |  |
| DN model captures the preference effect | Reproduced |  |  |
| DN model overestimates recovery for non-preferred images | Reproduced |  |  |
| The preference effect grows with the threshold | Reproduced |  |  |
| Lingering normalization far above sigma^n for preferred images | Reproduced |  |  |
| A+S model: offset response, narrow VOTC width | Partially reproduced | yes |  |
| A+S model: too much recovery, area differences at short intervals | Reproduced | yes | yes |

The broadening is judged as the criterion asks, by the average difference from V1-V3. Its growth from 17 to 533 ms is larger in VOTC than in LOTC, against the paper's words.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The attempt record, with the numbers, the assumptions and the differences from the paper's method, is [`attempts/brands-2024-01.yaml`](../../attempts/brands-2024-01.yaml).

## Limits

- V1-V3 electrodes come from two patients and most LOTC electrodes from a third. Within the two patients who have both, LOTC does not differ from V1-V3 in time-to-peak, width at 533 ms or recovery, while VOTC still peaks later and recovers less.
- The order of the exponent n between areas is fragile. With the shift of the model fitted, as the Methods say, n is lower in both higher areas. With the shift held at the code's value and the fit converged, it is higher in both. In the code's own fits, which hold the shift and stop early, it is lowest in LOTC.
- The outcome on the second response's decay rests on the measure of decay and on the plain mean for the first response. With the code's running average it would be reproduced under the claim's seed.
- Three reproduced outcomes change under one of five seeds (marked in the table). The A+S model's recovery has the narrowest margin.

## Files

- `reproduce_brands_2024.ipynb`: the data check, 28 claims and the findings about the dataset (5 to 9 minutes, depending on the machine).
- `cross_validation.ipynb`: the two claims that need cross-validated model fits (about 40 minutes).
- `ecog_adaptation.py`: loading, epochs, electrode selection, summary metrics and the bootstrap. Other notebooks on this dataset can import it.
- `dn_models.py`: the delayed normalization model and the two two-channel models, with their fits.

## Checks of the data

- Electrode, run and trial counts and the share of excluded epochs agree with the paper in all four patients.
- Epochs cut from the broadband files equal the authors' epoch files in the one channel per patient that was compared, and the excluded trials are the same in all electrodes.
- Stimulus durations and intervals in the events files agree with the trial names.
- In all 27 runs the trial labels fit the recording better than labels moved by 1 to 10 trials either way. Pairs with short and long intervals are told apart by the responses (62 to 100% right by run), and about half of them when the labels are moved by one trial.
- The authors' broadband was recomputed from the re-referenced voltage in one run of each patient, three electrodes each (r above 0.999).

## Problems found in the data

- 33 of 85 rows of the visually responsive electrode list carry the coordinates of another electrode. Take positions by name from the BIDS `electrodes.tsv`. The area labels in the list are right, and no claim here uses the coordinates.
- `model_fit/*/data.txt` leaves out some trials that belong to its electrode, with a small effect.
- The stored model values of Figure 8 and S7 and S8 Figs are not those of the figures, and neither are most stored parameter values of Figure 7C.
- The sidecars of 13 six-category runs name the task "prf", the electrode lists hold rows the README does not describe, one epoch file is all zeros, and three electrodes sit at a placeholder position.
