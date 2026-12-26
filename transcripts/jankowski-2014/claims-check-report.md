**Checker:** `claims/jankowski-2014.yaml: 22 claims, 20 quotes, 0 statistical values, 0 problems` (after my edits)

**The file is ready for an attempt** (`ready: true`). I changed no claim ids, statements, quotes or expected values, only one tolerance, the criteria and the header. The numbers printed in Figures 1A, 1D, 2A, 2D and 3 match the images on the eLife site. Every main finding has a claim, and none comes from outside the paper. The paper prints no p-values, so there are correctly no `statistics` entries.

**Changes by claim**
- **Header, conflicting numbers:** two pairs of panels were listed as contradictions because they share a map peak, but their maps differ, so they are other sessions. The header now names the panels that do repeat a session: cell 1 is Figure 1D day 11, and cell 2 looks like Figure 2D light 1.
- **Header, definition A:** the peaks printed beside the polar plots differ from the line-plot peaks of the same sessions in Figure 2. This is now noted under the open smoothing question.
- **Header, definition F (new):** adds the paper's missing unit and session selection: same waveform, refractory period above 2 ms, and 90% of the field explored.
- **`hd-cell-prevalence`, `theta-skipping-prevalence`, `other-cell-classes`, `units-recorded`:** the first claim assumed a unit followed over days counts once, which the paper does not say. All four now test both once per unit and once per day.
- **`theta-skipping-prevalence`:** reading (c) now includes the third condition from Brandon et al. (2013), theta power above 0.01.
- **`other-cell-classes`:** adds the paper's description of the unidentified units, and names "maximum frequency" as undefined.
- **`units-recorded`:** the tolerance on 3 rats was 0 with no reason given, and is now 10%, which still allows only 3. I also added a criterion.
- **`fig1a-peak-rates`:** now says that the session of cell 1 is known.
- **`fig1c-recording-sites`:** now says that the figure marks only cells 1 to 11.
- **`cw-ccw-separation-half`:** explains why the offset is read in degrees when the paper says "mean peak firing rate", and marks the one-bin bound as an assumption.

**Still open, because the paper does not settle it**
- There is no rule for what counts as an HD cell, a theta skipping cell, a separation angle, stability across days or spatial modulation. The bounds the file uses for these are marked as assumptions.
- The paper does not say how the printed polar peak rates were smoothed.
- The paper does not say whether the 758 and 483 totals count a unit once or once per day.

Source for the theta skipping index: [Brandon et al. 2013](https://www.bu.edu/hasselmo/BrandonBogaardSchultheissHasselmo2013.pdf)
