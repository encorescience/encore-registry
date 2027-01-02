The claims file for `grandjean-2019` is corrected and marked `ready: true`. No statement, quote, expected value or id in the original claims was changed.

**Checker:** `claims/grandjean-2019.yaml: 34 claims, 31 quotes, 19 statistical values, 9 problems`

The file is valid and every quote matches. The 9 problems are p-values printed only in the supplement PDF, which the checker can't search. I confirmed each by reading: 3 in the legend of Supplementary Figure 8 and 6 in the image of Supplementary Figure 12.

I also read two sources outside `paper/`: the publisher's open-access PDF for Figures 2 to 5, and the BROCCOLI source at the cited commit.

**Changes to the shared methods (header)**
- **M6 and M5, unit of the tests:** the file fixed the animal as the unit for the restraint and fluoxetine tests. The Methods also allow scans as rows, with scan order in the design, so both are now readings. M5 now says the Reporting Summary lists gender as the only covariate.
- **M7, region tests:** a test on scans is now a named reading, because the Figure 4c box plots draw scans.
- **M4, regions:** a region's COPE (response amplitude) is now defined as the mean of its voxels' COPEs. Notes clarify the labels Str, MBd and MBv.
- **Notes added:** the controls are called both eYFP and wild-type. The printed correlation p-values fit 39 regions better than the stated 38.

**Changes by claim**
- **`receptors-better-than-projections`:** new claim, for the abstract's headline comparison, which had none.
- **`fig4b-restraint-blunts-voxelwise`:** added `data: with_inputs`, because its criterion needs the atlas.
- **`figs9g-cbv-larger-than-bold`:** the choice of CBV mice is now marked as an assumption.
- **`figs10-delta-tracks-cbv`:** added the sample of 6 recordings.
- **`fig4b`, `fig4c`, `figs14`, `fig5b`:** wording now follows the new M6 and M7 readings.
- **Criteria added** to seven claims that had neither a criterion nor expected values: `fig1de`, `fig1h`, `fig1k`, `figs8-waveform-types-differ`, `figs8c`, `fig3b` and `fig3cd`.

**Still open**
- **Not given in the paper:** region masks, contrast weights, percent baseline, region-wise test, unit of the tests, non-responder rule, and which sessions the n = 10 group came from. The file names readings or assumptions for these.
- **CBV gain over BOLD:** the paper is inconsistent, giving seven-fold in the text, "nearly 10 fold" in a legend, and about 4.5 from the drawn traces.
- **Limits chosen by a reader, not the paper:**
  - from the first reader: the 10% limit in `fig2a-adaptation`, the 20 s baseline in `fig2a-rebound-overshoot` and the 5 mm radius in `fmri-minimal-motion`
  - from me: the 10% tolerance and the spike-rate measure in `fig1h-slice-fidelity`, both labelled in its criterion
