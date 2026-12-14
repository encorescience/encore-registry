The checker passes after my edits: `claims/heiser-2025.yaml: 45 claims, 44 quotes, 83 statistical values, 0 problems`. It gave the same result before them. The file is ready (`ready: true`). Nothing is committed.

**Changes, by claim:**
- **fig2b-healthy-transitions:** the claim compared healthy sessions 3 days apart, but the Results and the Fig 2B legend say "the next day", and healthy sessions were on consecutive days. The statement now says next day. The criterion runs next-day pairs as the main reading and the code's 3-day pairs as a second one. I added a note to the header saying the same.
- **figs1h-no-region-effect:** the statement covered only task performance, while the quote and criterion also include the neural coding metrics (Fig S1I). I widened the statement to match.
- **figs1g-visual-areas:** the criterion assumed performance relative to baseline, which the paper does not specify. Relative performance and SI in bits are now both readings.
- **figs2-no-licking-speed-change:** the Fig S2 legend says Tukey-Kramer and Table S1 says Bonferroni. The criterion now runs both and says what happens when they disagree. I also added paragraph 4 to the source, since running speed is cited there.
- **fig5c-synchronous-pairs-place-cells:** the criterion did not test the legend's statement that the two distributions differ most at the 95th percentile. It also turned "most cell pairs … were place cells" into overrepresentation only. Both parts are now in, and "most" has two readings: more than half, or overrepresented.
- **figs6-reward-distance-stability:** the distance difference had the opposite sign to the Results. It is now stable minus unstable, positive when unstable place cells are closer to a reward zone.
- **figs5a-distance-synchrony:** the legend's "average pairwise correlation" does not say what is averaged. Two readings are named: each pair averaged over its sessions, or each pair in each session as one point.
- **figs8-no-sex-difference:** the correction for the comparisons is given three ways (Bonferroni in the legend, Tukey-Kramer for S8B, Šídák in Table S1). The criterion no longer fixes Bonferroni alone.
- **fig1f-spheres-performance:** the paper does not say which mice enter the post-stroke correlation. The two readings are with and without the sham-operated mice.

**Still open (recorded under `checks`):**
- Several details in the header come from the analysis code, not the paper: how transitions are paired, the window and unit of the PVC slope, how the decoder widens reward zones, and how a cell counts as a place cell over a phase. Only the paper is available to this check, so I could not confirm them.
- The paper does not say how the one Recovery mouse excluded from Fig 3D–F was judged not above chance. The criterion's per-mouse test is a reading.

**Coverage:** every main finding (Figs 1F–G, 1J–L, 2B–D, 3A–F, 4A–G, 5B–G and the supplementary findings) has a claim. All claims come from this paper.
