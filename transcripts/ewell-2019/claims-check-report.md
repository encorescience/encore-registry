I checked `claims/ewell-2019.yaml` against the paper, corrected it, and marked it **ready for an attempt** (`ready: true`). Nothing is committed.

**Checker:** `claims/ewell-2019.yaml: 38 claims, 38 quotes, 26 statistical values, 4 problems`. The file is valid and every quote was found. The 4 problems are p-values the checker cannot match because of how the text spaces them: 2.1e-6, 1.5e-6, 3.0e-8 and 1.6e-8. I read all four in the Results.

**Changes by claim**
- **Header, detection method (M1):** the five peaks are now one per cycle, as the Methods say. The authors' visual check of 20 events per session is now named.
- **Header, disagreements in the paper:** I added that z = 1.6 and p = 0.08 for theta before pHFOs do not match, since z = 1.6 gives 0.11.
- **`fig1s2cd-simulated-artifacts`:** the source of the threshold's mean and SD is now named as open, with two readings.
- **`fig3d-theta-before-phfo`, `fig3d-theta-suppressed-after-phfo`:** the wavelet width is now an assumption, because it could change the outcome. The open detection and classification details (O1 to O5) were missing and are added.
- **`fig3d-speed-unchanged-around-phfo`, `fig3s1e-phase-preference-differs`:** O1 to O5 are added here too.
- **`fig3s1c-layer-coherence-similar`:** the Chronux default tapers are now an assumption.
- **`fig6efg-similar-across-event-types`:** one or two significant comparisons now give partially reproduced. The paper says "several" measures are comparable, not all.
- **`fig7f-targeted-beats-random-removal`:** I removed a binomial test that is not in the paper.
- **`fig7h-improvement-scales-with-spikes`:** the statement now covers only neurons improved by targeted removal, as the paper says. The reading with all 21 maps is marked as inferred from the printed numbers.

Expected values, sources and claim ids are unchanged. The paper's main findings each have a claim, and no claim comes from outside the paper.

**Still open**
- **Detection code:** it is in the Dryad record and was not read. The author should use it to settle O1 to O5 where it can.
- **Figure 7H:** the text says the fit uses only the improved maps (10 of 21), but the printed p fits 21 maps.
- **Figure 5D:** the count of 59 modulated neurons does not fit the printed percentages, which fit 67. The shares are judged and the count is only reported.
- **Figure 6E to 6G:** the medians are in a source data table that was not supplied, so these claims are judged on the tests alone.
