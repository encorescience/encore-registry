**Checker:** `claims/gong-2026.yaml: 39 claims, 33 quotes, 0 statistical values, 0 problems`. It was also clean before my edits, with 34 quotes.

**Ready:** yes. The entry is under `checks` with `ready: true`. No ids changed, and nothing was committed.

## Changes
- **T2 claims (header O2):** I removed "mode" as a way to summarise T2. The histogram peaks in Extended Data Fig. 1C sit below the table's values for macaque white matter and both human tissues.
- **Header O3 and SANDI recipe:** I named the spread of the training noise as an open detail. I also added that MTE-SANDI noise is set at the shortest TE, as the Methods say.
- **`fig6-cerebellum-soma-fraction`:** the statement said "highest", but the paper says the map "highlighted" the cerebellum. I restated it.
- **`fig6-motor-soma-radius` and `fig5-prefrontal-supragranular-lower`:** one reading contained the other, so the weaker one alone was enough to pass. The weaker reading alone now gives only a partial result.
- **`fig6-consistent-across-macaques`:** I named the second meaning of "consistent variabilities" (spread within each ROI). It is reported and does not decide the outcome.
- **`human-highres-snr` and `human-multidim-snr`:** the paper's values are now under `expected`.
- **`human-hippocampal-tracts`:** the manual annotation has no entorhinal cortex, so taking it from the FreeSurfer segmentation is now marked as an assumption.
- **`fig5-supra-infragranular-boundary`:** I noted that the paper's "layer I-VI" is read as I to IV.
- **`edfig5-prior-concentration-simulation`:** the quote gave only the aim, so an `inferred` note citing the supplement legend replaces it. I added the missing R values to `expected` and the printed errors to the criterion.

## Still open
- **Main figures:** the main-text PDF is not under `paper/`, so Figures 1 to 6 could not be checked.
- **Human high-resolution SNR:** the text says about 25, but the table gives 35.2 and 23.4. Both are kept as readings.
- **Fixed diffusivity:** the symbol for the value fixed at 0.6 µm²/ms is lost in the text. The file's reading is supported but not proven.
- **Internal capsule topography:** the rules are only in ref. 24, so agreement with them is reported and not judged.
- **Criteria without a paper measure:** several use the file's own rules, so outcomes that turn on them rest on assumptions.
- **Dot compartment:** the remark that it "did not affect estimation accuracy" with more b-values has no claim, because the paper shows no data for it.
- **Code:** I checked the Microstructure.jl statements against the cited commit. I did not re-read the lincbrain repositories.
