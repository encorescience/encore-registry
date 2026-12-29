I checked the claims file against the paper. I corrected nine problems and left three questions open. The file is ready for an attempt.

**Checker result:** `claims/mackevicius-2020.yaml: 23 claims, 23 quotes, 9 statistical values, 0 problems`. I got the same line before and after my edits.

**Changes, by claim:**
- **fig3c-latencies-before-onset:** The criterion favoured reading (c), all 54 song-locked neurons. The paper's own numbers rule that out: 19 of the 54 peak 0 to 25 ms after onset, so at most 65% peak before onset, but the paper reports at least 79% in every stage. Reading (a), projectors only, is also ruled out, because 80% in subsong cannot be a whole fraction of four or fewer projectors. Reading (b) is the one the numbers allow, and the criterion now says so; all three readings are still run.
- **fig3-subsong-onset-bursts:** The "at least half" threshold was made up. The full outcome now needs at least 5 locked subsong units. That number comes from Fig. 3c: 80% of six or fewer neurons is only possible as 4 of 5. "At least half" remains only for the partial outcome, marked as set by the reader.
- **figs3-no-latency-position-correlation:** The file named a pooled Pearson test. Under that test the paper's own R² = 0.15 with n = 33 is significant (p about 0.03), so a matching R² could never reproduce the claim. The test is now marked as open, with two readings: (a) pooled Pearson, (b) a model with bird as a factor. The outcome is marked as resting on the reading.
- **methods-isolate-vs-raised:** The Methods do not say the latencies are means. Mean is now named as the reading, with the median as a variant.
- **fig4-singing-syllable-selectivity:** The Results say "song-locked" projectors, while the Fig. 4f legend says "all NIfHVC neurons" in those birds. Both readings are now named, and the Bonferroni factor of 8 is marked as taken from n.
- **fig4e-example-neuron-singing:** The thresholds p < 1e-50 (ANOVA) and p < 0.05 (t-test) were made up. They are now the Fig. 4f Bonferroni threshold and the legend's own bound, p < 4.82e-33, with more firing for syllable M.
- **fig6d-example-neuron-tutoring:** The ANOVA threshold p < 1e-5 was made up. It is now the Fig. 6e Bonferroni threshold, and the legend's direction (more firing for syllable P) is required.
- **fig8bc-model-syllable-durations:** The 10% widening was applied to the upper bound only. The shortest duration may now be up to 165 ms, against 150 before.
- **Header, outside data:** The header said the Okubo et al. 2015 recordings are on CRCNS as am-3. The paper does not say this, so the author now has to confirm it.

**Still open:**
- Whether and where the Okubo et al. 2015 recordings (ref. 40, used for Fig. 3d) are public.
- Which test is behind the paper's "no significant correlation" between latency and recording position. This applies to Supplementary Fig. 3 and to the matching tutoring sentence, which has no claim of its own.
- The details and checksum of the model code (Supplementary Code 1) in the header were not rechecked, because I did not open the code.

All changes and open questions are recorded in a new `checks` entry at the end of the file with `ready: true`. Nothing was committed.
