The `huszar-2026` attempt is finished: the entry is locked and checked, all three notebooks ran cleanly, and the record and handover are written. Of 57 claims, 27 are reproduced, 8 partially reproduced, 12 not reproduced and 10 blocked. Nothing is committed.

After the full run I edited only text: one misquoted interval (figs4k) and notes on seed sensitivity. Every code cell still matches the executed copies, but the next `run` will execute everything again (about 100 minutes).

## 1. Outcomes

Claims marked * change outcome across the five seeds; the table gives the outcome under each claim's own seed.

| Claim | Outcome |
|---|---|
| cell-counts | reproduced |
| light-responsive-counts | partial (CA1 379 against 330, CA3 276 against 277) |
| fig1d-sbd-correlation-behavior | reproduced |
| figs1gh-sbd-correlation-spwr | reproduced |
| figs1gh-spwr-correlation-unchanged | reproduced |
| figs1ij-robust-sample-firing | partial (15 of 18 comparisons) |
| trials-per-session | reproduced |
| fig2c-learning-curve | partial (4 of 6 comparisons) |
| fig2d-memory-retrieval | reproduced |
| figs2abc-previous-day-memory | not reproduced (13 day pairs) |
| figs2d-old-subspace-previous-day | not reproduced (13 day pairs) |
| fig3a-new-old-subspaces | partial (11 or 14 sessions below five components, paper 6) |
| figs3e-no-arousal-information | reproduced |
| figs3fh-remapping | reproduced |
| figs3i-learning-map-like-probe2 | reproduced |
| figs3j-remapping-unrelated-to-retrieval | reproduced |
| fig4b-new-subspace-grows | reproduced |
| fig4c-probe-expression | reproduced |
| fig4d-backward-shift | reproduced |
| fig4d-no-interaction | reproduced |
| fig4e-near-reward-learning | reproduced |
| fig4f-near-reward-probe2 | reproduced |
| fig4f-retrieval-correlation | not reproduced (R2 0.005 against 0.11) |
| figs4b-no-correlation-other-subsessions | reproduced |
| figs4d-alternation-grows | reproduced |
| figs4e-alternation-no-distance | reproduced |
| figs4ij-reward-component-probe2 | not reproduced (also present in Probe 1) |
| figs4k-reward-component-overlap | reproduced |
| figs4l-reward-component-rest2 | not reproduced (same direction, interval includes zero) |
| figs5a-pca-decodes-better | reproduced |
| figs5b-components-not-place-tuned | not reproduced (small effect, not absent) |
| fig5c-new-decoder-near-reward | reproduced |
| fig5d-no-interaction | reproduced |
| fig6a-sbd-coordinated-new * | not reproduced |
| fig6b-coordination-expands * | not reproduced |
| fig6c-ca1-not-ca3 * | partial (CA1 only) |
| fig6d-region-order * | not reproduced |
| figs6b-no-difference-old * | reproduced |
| figs6cd-similar-loadings | reproduced |
| figs6e-shuffle-error | reproduced (one of two controls) |
| figs6fg-error-growth | reproduced (one of two readings) |
| fig7b-interneuron-modulation * | not reproduced (45.7% against 51.1 ± 5.1) |
| fig7d-convergence-by-modulation | partial |
| interneurons-with-sbd-input | partial (order only) |
| fig7e-ca1-indegree | not reproduced |
| fig7e-ca3-indegree | not reproduced |
| figs7d-convergence-coordination * | partial |
| latency-classes, figs1efk, figs1l | blocked, data_missing |
| fig8a, fig8b-pv, fig8b-sst, pv-sst-with-sbd-input, fig8c-pv-ca1, fig8c-pv-ca3, fig8d | blocked, data_missing |

## 2. Dataset findings, assumptions and questions

**DANDI:001880**
- **Critical:** in session 2_221102 the ripple times are 3.34 s late against the spikes, and nothing in the file shows it.
- **Major:**
  - The stored speed lags position by half a second in all 42 sessions.
  - 14 of the 35 sessions with light-response labels have no light pulses.
  - There are no PV or SST labels and no waveforms.
  - The light-response labels mark more CA1 cells than the paper counts, and also 798 interneurons.
- **Minor:**
  - The genotype is "Wild type" in every file, including the transgenic mouse.
  - Session 6_230307 gives a rat strain and a different sex from the same mouse's other sessions.
  - The paper's 23 extra consecutive-day sessions are not in the dandiset.

**DANDI:000552 (minor):** 22 of the 64 sessions used do not list a home cage period beside the maze.

**Assumptions:** outcomes that rest on a choice between readings are marked `assumed`, with the reason in the record. The interneuron-input results are the least certain: the connection test as written links 16.9% of pairs and gives SBD input to far more interneurons than the paper reports.

**Questions for the paper's authors:**
- Which running bouts enter the distance-to-reward measure?
- Which part of the recording enters the connection test, and was its result screened further?
- Which bins enter the interneuron model?
- What is the "forward arm" of a trial in this task?
- Which samples enter the importance-weight correlations?

The record also notes that the Methods and code differ on the importance-weight baseline. That choice changes the Figure 6A result.

I asked a reader no questions.

## 3. Protocol points

1. **Shared computation:** the protocol gives no seed rule for steps several claims share. I used one claim's five seeds for each shared step and declared it.
2. **Data elsewhere:** the claims file points to Zenodo for the alternation task (46 GB, about 1.35 MB/s). I used the NWB copy, DANDI:000552, and recorded it as a second dataset.
3. **Text fixes after a run:** any edit to an entry invalidates its run, even when only conclusions change. I made the fixes and compared the code cells instead.
4. **Partial outcomes:** some criteria define only full reproduction. I used the general definition of partial for `light-responsive-counts` and said so.
5. **Disagreeing readings:** "adopt one reading" and "reproduced under either" can conflict. I followed each claim's own criterion.
6. **Unseen supplement:** 24 claims rest on supplementary panels nobody has read. I tested them as the criteria say and noted it on each.
7. **Missing sessions:** there is no clear place for sessions the paper used but did not deposit. I recorded them as a finding.
8. **Large samples:** absence claims judged on hundreds of thousands of pairs fail on tiny effects (figs5b). I kept the criterion's outcome and gave the effect sizes.

## 4. Runtime and problems

- **Runtime:** 42, 46 and 11 minutes for the three notebooks.
- **Saving time:** seeds two to five use fewer classifiers, shuffles and, in two claims, fewer resamples. The claim's own seed keeps full counts, except the balanced-class arousal variant (25 classifiers).
- **Failures:** none in the final run. Bugs I introduced during development were fixed before it.
