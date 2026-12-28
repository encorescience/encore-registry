**Checker result:** `claims/frassineti-2024.yaml: 26 claims, 25 quotes, 15 statistical values, 0 problems`. Before my edits it recorded 21 statistical values, also with 0 problems.

I checked the file against the full text, the supplement (text and figures), the images of Figures 1 to 3, and the model code at the two cited commits.

**Changes, by claim**
- **`fig1-bth-hf-central`**: the narrow central list (C3, Cz, C4) is now only a variant, and the broad list decides. In the paper's own δ → HF map those three electrodes are not significant, so the narrow reading would have failed on the published result.
- **`fig3-lf-delta-time-course`**: "no rebound" was defined so loosely that the θ → HF rebound the paper describes would not have counted as one. It now uses the definition in `fig3-theta-hf-time-course`.
- **`fig1-htb-lf-minimum-p`**:
  - The statistics entry held the 0.01 threshold, not a result, so I removed it.
  - The criterion said Figure 1's colours show uncorrected p values. The paper does not say this, so it is now named as open.
- **`figs1-direction-consistent`**: it now says which reading applies if the two differ. That is (b), preictal above postictal at every length, because the paper's own 3-min and 1-min maps contradict (a).
- **Statistics removed from five claims**: `fig1-htb-hf-less-spread`, `fig1-htb-more-than-bth`, `fig1-right-lateralization`, `figs1-short-windows-weaker` and `figs1-direction-consistent`. They compare counts or patterns of significant channels, which the paper does not test; p < 0.01 only selects the channels.

No claims were added and no ids changed. The paper's main findings are all covered, and no claim comes from outside the paper.

**What remains open** (recorded under `checks`)
- The minimum p value is garbled in the text; 4.07e-5 is the likely reading. The main PDF was not supplied to confirm it.
- The paper's code link returns 404. The model version, the value taken per window, the cluster procedure and the list of 38 seizures therefore stay open, with their readings named.
- The paper does not say how the 28 and 25 events in Figures S3 and S4 were counted, or exactly where the "1 hour before" window sits.
- The bars for "most", "almost all", "limited" and "several", and the electrode lists for regions, are readings of the text and maps.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
