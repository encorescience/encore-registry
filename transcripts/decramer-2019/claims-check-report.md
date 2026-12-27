**Checker:** `claims/decramer-2019.yaml: 41 claims, 41 quotes, 56 statistical values, 0 problems`

**Result:** the file is ready for an attempt (`ready: true`). I found no wrong expected value, statistic or claim statement, and every main finding has a claim. All claims come from this paper. The corrections are to criteria, one quote and the header.

I also viewed Figures 2, 3, 5, 6, 7 and 8 on the publisher's site to check what the file says about axes. I did not open the dataset.

## Changes by claim
- **Header:**
  - Added three contradictions within the paper: a neighbor slope in Table 2, the fovea in Figure 7A, and the ratio in Figure 6D.
  - Noted that a second high-gamma interval excludes zero.
  - Listed two items not written as claims: S3 Fig and the split-half check.
- **`fig1-array-in-loc`:** the Methods give no MNI normalization or first-level model; now stated.
- **`sua-selectivity-latency`:** the Results' different wording of the latency is now a variant. The Methods' definition still decides.
- **`fig4-example-neuron`:** the criterion now tests intact against scrambled, as the statement says. The 5 best stimuli may be shapes or lines.
- **`fig5-sua-ranking`:**
  - Replaced a quote that described the method, not the finding.
  - Non-overlapping intervals are no longer attributed to the Methods.
- **`fig5-sua-ranking`, `fig6ab-mua-ranking`, `fig6-shape-preference-clustered`:** what the normalization divides by is open and affects the slopes, so its readings are now named. The last claim also gains Table 2's neighbor slopes for lines, as a variant.
- **`fig5-scrambled-no-tuning`, `fig6cd-scrambled-no-tuning`:** the choice of points regressed is marked as an assumption.
- **`fig6cd-high-gamma-range`:** added a note on the ratio in Figure 6D.
- **`high-gamma-scrambling-clustered`:** neighbors with no recorded channel are left out, a case the paper does not address.
- **`fig7a-rf-size`, `rf-bilateral-units`, `fig7-average-rf-bilateral`:** single-unit responses are net of baseline, as Figure 7A's scale shows.
- **`fig7-average-rf-bilateral`:**
  - The criterion required a foveal response above 50% that the paper's own Figure 7A does not show, so I added a second reading.
  - Figure 7B settles the high-gamma level as normalized power.
- **`high-gamma-3d-selective`, `fig8d-example-channel`, `fig9-3d-preference-clustered`:** added a 0 to 700 ms window as the first reading. The 0 to 900 ms window conflicts with Figure 8D and with trials of at most 1 s.
- **`fig8c-example-neuron`:** onset and peak are now defined.
- **`fig8c-3d-selective-units`, `fig8c-mua-convex`, `high-gamma-3d-selective`:** corrected the statement that every other test in the paper uses 0.05.
- **`stereo-behavior`:** pooling the two patients is now called an inference.

## Still open
- **`fig6cd-high-gamma-range`:** by eye, Figure 6D gives a ratio near 2.6 in patient 2, not 3 to 4, and no listed reading clearly gives rank 15 there. The reading that counts from the most effective shape has little support in the text, but I kept it.
- **`fig6cd-scrambled-no-tuning`:** the paper's sentence and its Table 2 disagree for patient 1. Data that match the table exactly would count as not reproduced.
- **`3d-latencies`:** the paper prints both 275 and 225 ms for one latency. Accepting both makes this test lenient.
- **Example units** (`fig2a-example-neuron`, `fig4-example-neuron`, `fig8c-example-neuron`, `fig8d-example-channel`): these can be tested only if the dataset names them.
