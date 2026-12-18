**Verifier report: gardner-2022, round 2.** The claims file has 28 claims and the attempt record has 28 outcomes: 1 reproduced, 6 partially reproduced, 13 not reproduced, 8 blocked. "nb1" is `reproduce_gardner_2022.ipynb`, "awake", "sleep" and "dec" are the barcode and decoding notebooks.

### 1. Outcomes

I agree with every outcome except the qualifications below.

- **recording-link (reproduced): qualified.** The rats and modules are clearly identified: OF times agree within 0 to 6 s, every figshare cell has a match, and each module's majority cluster holds 66 to 95% of its cells (nb1 cell 10).
  - The criterion, which the author added, asks for the session times of every recording to agree within 10 s. Cell 10 prints four sessions that miss: Q WW +90 s, R day 1 WW end −913 s, R day 2 first rest −171 s, and S's two WW sessions are absent.
  - "Reproduced" therefore rests on reading the 10 s rule as identifying the recordings rather than matching every session. That reading is not stated or marked `assumed`; it should be.
- **fig2f and fig2g (not reproduced, `assumed: true`): agree.** The criterion asks for the Methods' alignment. Under it Q2 fails: distance P = 0.014, r P = 0.21, residual 0.56 (dec cell 14).
  - The stated assumption is the reading of the shear rule. It is reasonable, but Q2's failure does not depend on it: Q2's OF parametrization is degenerate (0.8°, dec cell 6).
- **fig3de (not reproduced, `assumed: true`): agree.** The assumption is that each sleep parametrization is fitted on its OF mapping. It is stated, and it is reasonable because sleep has no positions.
  - The outcome holds under all three alignments shown: Methods' alignment, best-matching automorphism, and common OF (dec cell 20).
- **ed5c (not reproduced): agree.** 4 of 23 combinations fail, and the criterion allows at most 2 for a partial outcome (dec cell 9).
- **fig3a (not reproduced): agree, though the outcome is fragile.**
  - S1 fails only on H2 bars (1.27× and 1.71× threshold), and the H2 threshold comes from 2 shuffles.
  - R1 in SWS passes at 1.03× the 25-shuffle threshold (sleep cell 8).
- **fig4c (not reproduced): agree under the criterion, with two caveats.**
  - It turns on "all pure R1 cells are toroidal in SWS", and that is the same 1.03× call.
  - The "bursty" cluster is not the bursty one by the attempt's own measure. Its short-lag peak ratio is 1.42 against T's 2.22 (nb1 cell 27). `name_classes` gives the B label to whichever cluster is not T.
- **ed8b (partially reproduced): agree as a judgement.** The criterion has no partial outcome. Under pure and conjunctive cells it is met in both modules (nb1 cell 33). "Partial" rests on there being 2 classes rather than 3, and the notes should say that.
- **Blocked claims.**
  - I still hold that fig2d, fig3b and ed8e are testable. `too_large` rests on an estimate of 8 to 30 hours that was never measured. The disagreement is recorded.
  - ed4e: the criterion allows a reduced run, and the record's own estimate is about 50 minutes, so `too_large` is not right. It should be `other`.

### 2. Text against the printed outputs

- **Record (recording-link notes and `measured: 1163`):** "All 1,163 figshare module cells are matched". Cell 10 prints 97+66+166+168+149+189+172+183+140 = **1,330**; 1,163 appears nowhere in the outputs. The same sentence is in nb1 cell 12.
- **dec cell 24:** "R1 P = 0.54, Q2 P = 0.16". The output (cell 23) prints 0.52 and 0.17. The record has the right values.
- **Record fig4bd deviation:** "class names from the autocorrelograms (… B highest short-lag peak)". The same statement is in nb1 cell 26: "B has the highest peak within 10 ms". The main-reading output (cell 27) has B 1.42 against T 2.22.
- **nb1 cell 28 and the record's fig4bd notes:** "the speed filter of the OF spike trains does not explain the missing class". This is not shown. The sleep clusters have no theta separation (theta ratio 0.84 against 0.88, cell 27), so autocorrelograms from a different brain state do not test the OF structure.
- **sleep cell 9 and the record's fig3a notes:** "the criterion fails under every seed because of S1's H2 bars". The seeds vary only the H1 threshold; the H2 threshold comes from the claim seed's 2 shuffles in every case (cell 8).
- **README:**
  - The table marks fig3de "(assumed)" but not fig2f or fig2g, which are also `assumed: true`.
  - "Blocked: not run (eight claims)": four of the eight are `too_large`.
  - "run 25 times per module and condition": fig4c and the variants got 5.
  - The alignment failure is attributed to "Q2 in the open field" only. R2 SWS, Q1 REM and Q2 REM are also degenerate (dec cell 9).
- **Record finding 6** gives only rat Q's count of OF units absent from WW (10). R day 1 also lacks 14 (1,410 against 1,396, nb1 cell 5).
- Every other sentence I checked in the conclusions, summaries, README and notes matches the outputs.
- **My round-1 reasons:** all 28 `results` entries state them as I gave them.

### 3. Round-1 points

**Resolved:**
- **Point 2:** the matched paper cells are now run as a variant for most claims.
- **Point 3:** the Methods' alignment is run, and it changed fig2f and fig2g.
- **Points 7, 8, 9 and 10:** fixed or printed.
- **Not-checked items** that are now settled: every session printed, the sleep parameters, ToMATo's raw modes and the symmetric graph.

**What remains that bears on a conclusion:**
1. **Shuffle thresholds (point 1, partly resolved).** H1 now comes from 25 shuffles but H2 still from 2. The fig3a (S1 H2, R1 SWS at 1.03×) and fig4c calls sit at the threshold, where 1,000 shuffles could reverse them.
2. **Degenerate parametrizations (new).** Q2 OF, R2 SWS, Q1 REM and Q2 REM decode with both axes in one direction. This drives fig2a's partial outcome, ed5c, and Q2 in fig2f, fig2g and fig3de.
   - The data support a hexagonal Q2 torus: Q2's WW parametrization applied to the same OF activity gives 60.7° (dec cell 9), and the matched Q2 cells give 64.5° (dec cell 6).
   - In each of the four, the third H1 bar is close to the second (ratio 1.05 to 1.16, dec cell 4), so the wrong cocycle pair may have been decoded. This is not examined.
3. **The B/T labels** (above), which bear on fig4c and on the class names in fig4fg.
4. **fig1b (point 5)** is still not run at the Methods' settings.
5. **Point 6:** the k = 1,000 variant is not run. ed4f, ed8d, ed8fg and ed7 are testable and not run, and ed4e's reduced run was not made.
6. **Speed filter (point 4):** it cannot be undone. The only test, for the cell classes, does not settle it (see section 2).

### 4. Critical findings

No finding in the attempt record is rated `critical`. The ratings given (major and minor) are appropriate.

One statement needs follow-up. Finding 2 says the dataset's sorting of rat Q "merges units the paper kept apart". If that were confirmed, it would be critical: a spike train holding another unit's spikes, which nothing in the dataset shows.

nb1 cell 10 shows only the many-to-one matching: 97 Q1 cells match 84 units, 66 Q2 cells match 48. It does not show which side is wrong; the paper's deposit holding duplicates would give the same picture. The outputs therefore do not establish the merge.

It should be split into its own finding with a check, for example:
- the overlap between the paired figshare spike trains;
- ISI violations in the shared dataset units.

Then it can be rated on that evidence.
