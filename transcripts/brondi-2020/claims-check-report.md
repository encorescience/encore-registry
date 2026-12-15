The claims file is ready for an attempt (`ready: true`). I made seven corrections from the paper and recorded them under `checks`. Nothing was committed or pushed.

**Checker result:** `claims/brondi-2020.yaml: 37 claims, 37 quotes, 116 statistical values, 0 problems`. It gave the same line before and after my edits.

**Changes, by claim**
- **intro-sls-gain:** the Introduction says the ~60% and ~36% gains hold "during spontaneous and whisker-evoked activities", but the criterion drew only on Figure 5, which is evoked activity alone. The statement now includes both kinds of activity, and I added a reading that uses the event-rate increase from Figure 7A and 7B.
- **fig2b-cytoplasm-higher-snr:** the criterion required the cytoplasm SNR to exceed the nuclear SNR in every one of the 8 FOVs. The paper reports only means and SDs, so that condition was made up. It now requires the means within tolerance and the cytoplasm mean higher; the per-FOV result is reported only.
- **fig2e-snr-peak:** the file called the 182 ± 36 pixels a "box surface". The paper calls it "average total ROI surface" and never defines it. A box of 11.8 µm side at 0.77 µm per pixel holds about 235 pixels, outside 182 ± 36. The value is now named as printed, the mismatch is stated, and the value is reported but no longer required.
- **figs2-pixel-selection-stable:** the criterion read the Results' "F-test" as a variance-ratio test. The Methods say Fisher's exact test was used to compare pixel sets in long against short t-series, so both are now listed as readings.
- **figs5-repeated-scans-reliable:** the criterion paired the t tests over the 4 sequences. The legend does not say this, and with 3 degrees of freedom a p of 7E-12 is hardly attainable. The pairing unit is now open, with three readings: border regions, region-by-sequence combinations, or sequences. The `n` field now says the unit is not stated.
- **figs9f-module-sparseness:** `n` read "modules or acquisitions"; the legend says acquisitions, and I corrected it. The criterion now names as open how the module values within an acquisition are combined (mean or median).
- **photodamage-none:** I added the reported cell counts for the first and fourth hour (83 ± 28 identified cells, 2 ± 1 filled cells) to the expected values.

**Still open (recorded in the entry)**
- **Missing raster data:** the archive describes only one raster example. All the SLS-versus-raster claims may therefore be untestable: Figures 5D/5E, 6, 7, S8 and S9, the decoding claim, and intro-sls-gain.
- **Missing hardware and histology data:** Figures S1, S4, S5 and S6A–C need histology, galvo signals, grid, pollen and slice recordings that the dataset may not hold.
- **Method details the paper leaves open:** the criteria name readings for each. They are:
  - which trace the signal SNR uses;
  - the event time-to-peak bound;
  - the ensemble detection details;
  - how the AR(2) model is fitted;
  - the random-pixel control in Figure 3F;
  - how event amplitude is normalized;
  - the sparseness formula.

Every main finding has a claim, and none comes from outside this paper.
