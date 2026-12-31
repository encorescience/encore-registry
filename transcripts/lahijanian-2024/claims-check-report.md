**Checker result:** `claims/lahijanian-2024.yaml: 27 claims, 27 quotes, 9 statistical values, 2 problems`

Both problems are false alarms. The p-values 3.2280e−10 and 2.6000e−04 are in the text, but the checker drops the trailing zeros when it searches. The file is valid and every quote matches. I also recomputed the p-values from the printed t and r values, and they agree, allowing for rounding.

**Changes by claim**
- **Opening comment:**
  - Added the dataset version the paper cites (v1.0.0).
  - Named the filter passband as open: the Methods say 0.5 Hz on both sides, while the Results and the Figure 2c legend say bins 0.5 Hz wide. The Methods' version stays the main reading, and `fig2b-f2f-no-increase` and `fig2d-er-f2f-no-correlation` now say so.
  - Noted that the paper's wording favours removing the rejected sources from the data.
  - Added a second contradiction between the Introduction and the Results, on whether F2F correlates with the entrainment response.
- **`fig1a-psd-peak-40hz`:** the statement now includes the rise in power from rest. The missing peak at rest is marked as read from the figure. The test uses power in dB, as in Figure 1a.
- **`fig1c-es-variability`:** the source now also cites paragraph 1, where "not all brains" is stated.
- **`fig3-sources-overlap-dmn`:** noted that one of the map's strongest maxima is deep and frontal, in a place the text does not name.
- **`fig4b-offset-decay`:** a missing undershoot now counts as not reproduced; before, it had no outcome.
- **`fig4b-f2f-separates-ad` and `fig4b-f2p-p2p-separate-mci`:**
  - Removed "p < 0.05" from the statistics, because it is the threshold for marking time samples, not a result.
  - "Most separation" can mean within a set of sites or between sets, so the statements keep the paper's wording and both readings are run.

The paper's main findings each have a claim, and no claim comes from outside the paper. No claim ids changed.

**Still open**
- The preprocessing values credited to Makoto's pipeline page were not rechecked; the paper gives none.
- The paper gives no rule for choosing the "most responsive" sources, no atlas and no default mode network map. Both `fig3` claims therefore rest on the file's own choices, marked as such.
- Several cut-offs, and the slope test for "no cumulative effect", are the file's own rules, because the paper judges these by eye.
- In the published figure, F2P phase locking is highest late in the stimulus, so "about 5 s" fits only a first maximum or plateau.

**Ready for an attempt:** yes (`ready: true`). Nothing was committed or pushed.
