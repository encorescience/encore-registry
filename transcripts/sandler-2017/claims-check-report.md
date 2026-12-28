The claims file is ready for an attempt (`ready: true`). I corrected the errors I could show from the paper; no claims were added or removed, and no ids changed.

**Checker:** `claims/sandler-2017.yaml: 31 claims, 31 quotes, 23 statistical values, 0 problems`

I checked all 31 claims against the main text, the legends and the supplement. The quotes, sources, p-values and expected values match the paper, except as listed below. Each main finding has a claim, and none comes from outside this paper.

**Changes to the shared method (file header)**
- **Open method details:** the header now says how they decide an outcome, following the protocol. "Any reading may match" applies only to reported numbers.
- **Spike window:** the -5 to +5 s window is not in the paper. It is now a sensitivity check that cannot affect an outcome.
- **Sample-presentation cells:** added variance over trials as a reading the supplement allows. The smoothing shape is named as not given.
- **Model significance:** the mean, standard deviation and normal form of the surrogate test are marked as a reading. The supplement says only that Fisher's transformation was used.
- **Filter spectra:** the Figure 3 legend says "Fig 1a". The file cited 1E as if the legend said so, and now marks that as a reading.
- **Correlations:** I recomputed the number of points the printed R2 and P imply. It is 18 for Figure 3D and 18 to 19 for 4D. For S3A, 3C and 4C no number fits exactly, and the nearest are 13 to 15.
- **Inconsistencies in the paper:** added two, on the session split and on which period the firing rates cover.

**Changes by claim**
- `fig1b-mfr-unchanged`: the period behind the printed P is now named as open.
- `mfr-unchanged-by-epoch-and-cell-type`: added the missing dependency on `fig1c-fewer-sample-cells`, and removed the -5 to +5 s variant.
- `fig1c-equal-in-ca3-and-ca1`: now cites the legend, since the figure was not seen.
- `fig2-example-system`: the expected peak is now 8.55 ± 1.35 Hz, which matches the stated 7.2 to 9.9 Hz range. The criterion also says how to pick the two excitatory filters, and that the refractory period is not defined in the paper.
- `figs6-other-feedforward-gpdms`: notes that treating its two P values as correlations comes from the Figure S6 legend.

**Still open**
- The article's figures were not available, so the signs in Figure 4B, the points in the correlation panels and the marks in Figure 1C are unchecked.
- Neither the paper nor the supplement fixes the spike window, number of Laguerre functions, data split, permutation unit, control reference or correlation sessions, and no code is linked. All the model claims rest on such choices.
- `three-gpdms-sufficient` has no rule in the paper and will probably be blocked.
- "Several", "some" and "almost all" are given numbers by the file, not the paper. The one for "almost all" (more than half the energy) is lenient.
- The two insignificant-trend claims, `figs3a-sample-cells-behavior-trend` and `fig3c-feedforward-ei-behavior-trend`, depend strongly on how many sessions are used.

Only the claims file was changed, and nothing was committed or pushed.
