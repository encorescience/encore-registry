# Verifier report, round 1: Romo et al. 1999 on CRCNS pfc-4

The code does what it says. The main dispute is about which claims should be blocked: I would not block `setb-encodes-base-not-motor` or `setb-timing-groups`.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-setb-performance | reproduced | Cell 15: RR014 has 12 of 12 pairs within 10% under both readings, with a mean difference of 0.5 points pooled. RR015 has 9 of 12 and both monkeys together 11 of 12. One reading is enough. |
| fig1b-seta-performance | partially_reproduced | Cell 17: 6 of 10 pairs pooled and 7 of 10 by session. These are 452 trials of RR014, not the paper's first three monkeys, so this is a weak test. |
| seta-motor-probability | reproduced | Cell 19: P is 0 at 10 and 14 Hz, about 0.5 at 18 to 26 Hz, and 1 at 30 and 34 Hz. It never falls. |
| setb-motor-probability | reproduced | Cell 20: 0.5 over pairs and 0.499 to 0.502 over trials, at every base frequency. |
| shuffle-false-positive-rate | not_reproduced | Cell 25: the main reading gives 0.146 (RR014), 0.398 (RR015) and 0.344 (both), against 0.04 ± 0.022. No reading, monkey or seed is within tolerance; the lowest is 0.071 (2b, RR014). |
| fig2-example-neurons | reproduced, on set B neurons | Cell 35, main reading: RR014 has 23 positive and 5 negative neurons under soft rule (a), and 17 and 5 under (b). Shuffled labels give 0 and 0. Set A alone gives no positive neuron in the main reading. |
| fig3af-both-signs-per-group | reproduced | Cell 37: all six combinations are filled for set B in every reading. They remain filled for RR014 and RR015 when signals must last 400 ms or more. Set A drops to five of six under 1b. |
| fig3g-signal-time-course | partially_reproduced | Cell 39, reading (b): 250, 144 and 280 neurons, so both maxima are at least 1.5 times the minimum. The shuffled curve is flat. Reading (a) literally meets all three tolerances, but on 25 marked neurons; see B3. |
| firing-depends-on-time | reproduced | Cell 41: the rate changes in 0.50 to 0.83 of marked neurons, and in 0.50 to 0.61 of all neurons, against a 0.23 threshold. |
| setb-encodes-base-not-motor | reproduced; the notebook blocks it | Cell 31: both shares exceed their shuffled values for both monkeys pooled and for RR015, in every reading and seed. For RR014 the late share is weak: 0.094 against a shuffled mean of 0.068, failing at 1 of 5 seeds in the main reading. |
| setb-monotonic-fraction | blocked (methods_underspecified) | Cell 22: the main reading is partial (0.506, 0.583, 0.565), but 2b is not reproduced (0.316 to 0.350) and neither is 1b for RR014 (0.494). No reading reaches 0.69 or the paper's chance rate. |
| setb-sign | blocked (methods_underspecified) | Cell 28: by criterion alone it is partial for RR014 and for both, and not reproduced for RR015, in every reading. It rests on a marking procedure that misses the paper's own control. |
| setb-timing-groups | not_reproduced; the notebook blocks it | Cell 29: "not" in all 30 rows. In the main reading RR014 has persistent (0.357) above early (0.299), and RR015 has late largest. |
| setb-smooth-shape | blocked (methods_underspecified) | Cell 30: the outcome depends on the reading. The main reading is partial (0.535 to 0.570), 2b pooled is mostly within tolerance (e.g. 0.684 and 0.717), and 3b is not reproduced (0.15 to 0.31). |
| seta-monotonic-fraction, seta-sign, seta-timing-groups, seta-fit-shape | blocked (data_missing) | The first three monkeys are absent. Only 38 usable neurons of RR014 exist (cell 33), and shuffled labels mark 0.605 of them against 0.658 with true labels. |
| setab-similar-responses | blocked (data_missing) | It needs the set A shares above. |
| late-neurons-scale-with-delay | blocked (data_missing) | The longest delay in any run is 3.1 s (cell 7). |
| inferior-convexity-only | blocked (data_missing) | Folders give only "prefront" with left or right. No site or depth field appears in the columns or the description. |
| s2-early-like-neurons, s1-no-delay-response | blocked (data_missing) | pfc-4 holds PFC recordings only. |

**Archive check for the blocked claims**
- The bucket listing for pfc-4 has one data file, `data.tar.gz` (72,944,015 bytes), two copies of the description, a file list and checksums. The MD5 matches the notebook's.
- The description names only monkeys 14 and 15, PFC.
- No other CRCNS `pfc-*` or `ssc-*` page I opened (pfc-1 to 3 and 5 to 7, ssc-1 to 11) describes this task or mentions Romo.
- Part of the set A claims could be computed on RR014, and cell 33 does so. It is not a test of the paper's population.

## B. Problems

1. **[affects a conclusion]** `setb-encodes-base-not-motor` should not be blocked (cells 0, 27, 31). Its criterion compares true labels with shuffled labels under the same procedure, so an inflated chance rate is already accounted for. The dependency on `setb-monotonic-fraction` alone is not a reason.
2. **[affects a conclusion]** `setb-timing-groups` is blocked although its outcome is the same in every reading, variant and monkey (cell 29). The 400 ms table in cell 37 also fails the required order. The unmatched chance rate is a caveat, not an ambiguity between outcomes.
3. **[affects a conclusion]** `fig3g-signal-time-course`, reading (a), is never compared with its tolerances (cell 39).
   - Set A in the main reading gives 0.400, 0.160 and 0.440, all within tolerance, so the criterion literally says "reproduced".
   - I do not accept that. It rests on 25 neurons and bins of 4 to 11, and the shuffled rate for these neurons is 0.76.
   - It also fails with a 0.1-s bin, a 50-ms step, 2b and 3b. The author must state and justify the choice.
4. **[affects a conclusion]** The six set A runs of RR014 are treated inconsistently (cells 0, 17, 19, 33, 39). They count as a test for `fig1b-seta-performance` and `seta-motor-probability`, but as missing data for the other set A claims. The motor claim depends only on the design; the performance claim does not, and needs an explicit caveat.
5. **[affects a conclusion]** The main slope test has the wrong size at these trial counts.
   - Cell 26 shows 0.074 at 5 trials per frequency and 0.033 at 10, against a nominal 0.01.
   - My synthetic untuned Poisson units (200 per condition) were marked in 0.30 to 0.73 of cases by the main reading and 0.23 to 0.31 by 2b.
   - With added trial-to-trial gain, the ranges were 0.09 to 0.66 and 0.05 to 0.21.
   - The high chance rate is therefore a property of the stated procedure, not a coding error. This supports not_reproduced for the shuffle claim and caution on every claim that uses marked neurons.
6. **[does not affect a conclusion]** Reading 3b makes "linear" impossible (`pwm.fits`, cell 30: linear share 0.000). The sigmoid's chi-squared is almost never above the line's, and it gets more degrees of freedom, so its Q is higher. The paper reports 40% linear for set A, so 3b contradicts the paper. The notebook does not say this.
7. **[does not affect a conclusion]** The denominator is every electrode with spikes: 310 for RR014, against the paper's 123 judged task-related. The stand-in selection in cell 23 raises the marked share only to 0.577 (RR014) and 0.624 (RR015). The claims file requires this denominator.
8. **[does not affect a conclusion]** Late neurons of RR014 are close to chance in `fig3af-both-signs-per-group` (cell 37): 12 positive and 16 negative, against about 21 of both signs when shuffled. The 400 ms table (3 and 8) gives better support.
9. **[does not affect a conclusion]** Reading (b) of `firing-depends-on-time` cannot discriminate (cell 41). Shuffled neurons are almost never persistent (about 23 of roughly 400), so false positives count as support. Reading (a) carries the claim.
10. **[does not affect a conclusion]** The author's own choices are stated and reasonable: kernel cut, exclusion of empty trials, and logistic bounds. Each has a variant, and none moves a fraction by more than about 0.02. They do flip RR014 between "partial" and "not", because it sits at 0.50.
11. **[does not affect a conclusion]** Cell 1 prints the published MD5 but never hashes the streamed bytes. The archive's ETag equals that MD5.
12. **[does not affect a conclusion]** Five of the six set A runs share a session with a set B or B42 run (cell 12), so "A and B" in cell 39 may count a few units twice.
13. **[does not affect a conclusion]** The status table in cell 0 shows which claims the author blocked, so my view was not fully blind to that.

**Helper tests that passed**
- Edge-corrected density is flat at 30 spikes/s for a 30 spikes/s input.
- The weighted line, its P and Q, and the residual t test match independent calculations.
- The logistic fit matches a multi-start least-squares fit in 5 of 5 cases.
- The timing groups are assigned as the criterion states.

**Claims file against the paper**
- I found no misreading. The values and pairs of Figures 1b and 1c, including 34>44, match the PDF. The counts and Methods details match the text.

## C. What I could not check

- **Raw data.** I did not load the files. Set labels, event times and spike contents rest on cells 3 to 12, which are internally consistent.
- **Site information.** Printing the raw header row and one example row of `result` would confirm that no site or depth field exists.
- **Combined readings.** Readings were run one at a time, as the criterion says. A table for 1b with 2b would show whether any combination reaches the paper's 0.04.
- **Why RR015 has a higher chance rate than RR014 at equal trial counts (cell 25).** Shuffled rate by firing rate and by spike-count variability would show whether this is expected.
- **Sign and timing beyond chance.** Shuffled sign shares, and shuffled group shares among marked neurons, would show how far false positives distort `setb-sign` and `setb-timing-groups`.
- **Protocol text.** `docs/protocol.md` and `docs/archives/` were not in my materials, so I applied the rule on underspecified methods only as the claims file and the brief describe it.
