The round-1 revision is finished. The final notebook passed a clean run in 3,031 s, about 51 minutes, and `entry.py check` reports 0 errors. Nothing is committed.

## Outcomes
No outcome changed: 28 claims are reproduced, 12 partially reproduced, 4 not reproduced and 7 blocked. The verifier agreed with 50 of 51.

**The one disagreement is `fig7e-generalizes-across-areas`.** The verifier gives partially reproduced; I kept reproduced and recorded the disagreement for round 2.
- **Change:** a tenth of the recordings is now held out within each area, so every area has held-out epochs. The pattern then holds under all five seeds, so I removed the seed-sensitive flag.
- **Dependence:** with one split of all recordings, the claim would be partially reproduced under its own seed and under two of the other four. The hold-out is therefore recorded as an assumption.

## Added or corrected
- **LSTM recordings:** the models now use all 104 GRAB-ACh files, of which 101 have a pupil trace. `fig7b` holds only if an iteration is a full pass through the data; with single gradient steps it fails under every split, scaling and seed.
- **Axon model:** it now uses 25 recordings, as in the paper. On these, `fig5ef` also depends on how the signals are scaled, now recorded as an assumption.
- **Decay fits:** fits to traces that rise after offset are dropped and counted. Keeping them changes no grade under the claims' own seeds.
- **Coherence:** Figure S4 now compares equal numbers of windows, and there are rows for scans with at least 41 windows.
- **Quiescence:** the variant that removes 3 s before runs only is now run. It would make `methods-lambda-by-state` partially reproduced (8.8% against 11.3%).
- **Spikes:** the added 1 s window is no longer graded, and the spike finder was checked on a synthetic trace.
- **VIS runs:** 242 of the 960 runs start after the imaging had ended. The rest of the gap to the paper's 751 runs is still unexplained.
- **Weak evidence:** the notes now say so where "no difference" rests on the trace minimum at run onset.

## Not done
- **Pupil scale:** it can't be recovered, because the eye-tracking series holds only the pupil centre in pixels. The 0.01 mm/s threshold stays an assumption.
- **Discarded axon scans:** which three scans the paper discarded also stays an assumption.
- **LSTM combinations:** to stay under the 60-minute limit, the 256-unit LSTM was fitted only with single gradient steps. The single-variable, shuffled and still models use one split and scaling, with full passes for one seed only.
- **Wiener filter on axons:** not run, because neither the paper nor its code gives a decay time.
- **`questions/neyhart-2024.yaml`:** not created, because the verifier found no misreading of the paper in the claims file.
