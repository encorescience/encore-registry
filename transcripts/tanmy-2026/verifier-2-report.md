**Verifier report, round 2: Tanmy, Wang & Lu (2026), DANDI:002058 0.261204.1934**

The claims file has 26 claims and the attempt record has 26 outcomes: 6 reproduced, 10 partially reproduced, 8 not reproduced and 2 blocked. Eight outcomes carry `assumed: true`.

### 1. Outcomes and assumptions

I agree with 25 of the 26 outcomes. I agree with fig2b only under a weaker assumption than the record states (first bullet below). Every `assumed: true` outcome states its assumption in `deviations`. The points that need comment:

- **fig2b-dnqx-blocks-ampa (reproduced, assumed).** The numbers meet reading (a) in 4 of 4 recordings. The assumption that each "DNQX-Normalized" window holds AMPA under DNQX is not reasonable for every window, though. Cell 31 shows:
  - sub-22-017-1 and sub-22-017-2 share one AMPA-DNQX trace, and it runs about 18 min, not 30.
  - The window of sub-22-017-2 starts at minute 4, one minute after the AMPA peak (112 at minute 3). It is the decay of the AMPA response itself, not a later DNQX application.
  - The windows of sub-22-017-1 and sub-22-018-2 cannot be placed in their recordings.
  
  Only sub-22-018-1 has a window that can be placed clearly after the response. Its ratio is 0.42 (0.45 as the running-minimum rise), which meets reading (a) but not (b). The outcome is right by the letter of the criterion, but it rests on one clean recording at the margin. The notes should say so.
- **fig1j and fig1k (partially reproduced, assumed D1b = first 40 frames).** I agree. The assumption is stated and well supported for the three example ROIs (cell 13: the Table 1 baselines are matched to 0.5 AU). It is weaker for the full set: the authors' own Prism baselines equal it within 0.5 in only 31 of 74 traces (cell 21). Both outcomes would be reproduced under D1b' (onset estimated from the trace; cells 19, 22, 25). The record shows this but does not adopt it, which is defensible.
- **fig3-dhpg-p7-to-p14 (partially reproduced, assumed).** The claims-file criterion defines only "reproduced". Under D1b the amplitude P21/P7 ratio is 0.33, against a bound of 0.25. Under D1a, the other claims-file reading, all four conditions hold (cell 54). "Partial" is acceptable as the protocol's fallback, but the record should say the criterion has no partial clause.
- **fig4 (partially reproduced, assumed D1b + dedup).** I agree. The area passes the P14 "within each other's SEM" check by a narrow margin: 5.32 ≤ 6.15 (cell 57). That margin depends on the area measure, which disagrees with the authors' own areas (section 3, R2).
- **fig5b and fig5-bimodal (assumed AP count).** I agree. The shape rule is stated and checked against the authors' three blanked charts (cell 89). fig5-bimodal fails under every AP count.
- **Claims file.** I found no new misreading of the paper. The fig2-ampa-residual-p21 criterion still cannot fail (round-1 point 5); the record reports this rather than correcting it.

### 2. Sentences the printed numbers do not support

- **Cell 61 and the record's notes for ampa-declines:** "None of the measured amplitude ratios is within 10% of the ratios derived from Table 2". Cell 60 shows the DHPG ratio as deposited at 0.179 (D1a) and 0.168 (D1b'), both within 0.18 ± 0.018. The outcome is unaffected.
- **Cell 41 and the record (fig2-ampa-pairwise):** "nor under any other reading (p >= 0.097)". Cell 40 shows Dunn p = 0.0966 for D1b deposited and 0.0782 for D1b with P13 counted in P14. The outcome is unaffected.
- **Cell 58 and the record (fig4):** "Under D1a and D1b', and with the files as deposited, the P14 condition fails for both measures". Cell 57 shows it passing for D1b' area in the "dedup, P13 in P14" unit, under both D2 readings.
- **Cell 55 and the record (fig3-dhpg):** "Tukey after ANOVA 0.47 to 0.52". Cell 54 shows 0.54 to 0.65 for the P13 variant and 0.78 to 0.93 under D1b'. The 0.47 to 0.52 range covers only dedup and subject mean under D1a and D1b.
- **Cell 17 and the record (fig1h):** "after the NMDA response has decayed (slope ... -5.1 ...)". In sub-24-013-1 the trace is still falling at 5 %/min when the window starts (cell 16).
- **Finding 1:** "Four of them are filed under different agonists or ages". Cell 5 shows five pairs that differ in age day; sub-24-052-1 (P21) and sub-25-066-2 (P22) are the fifth. Four differ in agonist or age *group*, which is how the Summary puts it.
- **README:** "the stimulus artifacts themselves cross the -20 mV threshold in most cells". Cell 88 counts trains, not cells (143 of 248). It also does not show that these crossings are artifacts and not APs (R4 below).
- **README:** "It takes about eight minutes". The execution timestamps show about 10 minutes.

All other "**Result:**" sentences, the Summary (cell 98), the README table and the record's notes match the outputs.

The record's `verifications` section states each of my round-1 reasons faithfully and in my own terms. The `agrees` flags are consistent with the earlier outcomes.

### 3. Round-1 points

**Resolved:**
- **2:** D1b is now the claims file's reading, with the length of the D1b frame window and the D1b' trace-onset settings varied (cell 22).
- **4:** the D5 tests are now handled correctly.
- **5:** the criterion flaw is reported and variants are added (cell 43).
- **6:** the trace with an x column in frames is fixed and printed (cell 3).
- **7:** the stimulation dedup now matches the bath dedup (cell 63).
- **8:** the duplicates and copies are now recorded as findings.
- **10:** the `area` docstring is fixed.
- **11:** this became the D1b evidence.
- **13:** the candidate DHPG files are listed (cell 46).
- All the "could not check" items are now printed: the area against the authors' areas, the dt trace, the latencies and rejected groups, D1b robustness, the antagonist traces, the DHPG sheets, and the AxoGraph names.
- **1:** largely resolved. Trains are now found from the artifacts alone, which exposed and fixed the artifact-counting error.
- **3:** resolved for AP5.

**Remaining, bearing on conclusions:**

- **R1 (fig2b, cell 31).** The checks added for round-1 point 3 show that the DNQX windows do not support the assumption (section 1).
- **R2 (area claims, cell 21).** On the same sheets and with the authors' own baseline, the areas here are a median 0.71 of the authors' Prism `totalArea`; only 20 of 74 are within 10%. For responses more than 10 points above baseline the median is 0.80, with 17 of 46 within 10%.
  - The README lists this comparison as a check made, but no conclusion mentions the disagreement.
  - It bears on fig1k, fig2e, fig3e and table3 areas, and on the narrow fig4 area pass.
  - A variant using the authors' per-file `totalArea`, where it exists, is needed.
- **R3 (bath amplitudes, cell 43).** The D1b fixed onset is an assumption. Max minus baseline is never negative: the same measure on the pre-drug frames alone gives 3.2% at P21 for NMDA and 4.4% for AMPA. The P21 means that miss 2.7 ± 1.0 (fig1j) and 1.7 ± 0.4 (fig3d) may therefore reflect the measure rather than the data.
- **R4 (fig5b and fig5-bimodal, cells 88–89).** A pulse is any one-sample jump above 8 mV, which an AP upstroke at 50 kHz can also produce.
  - Accepted trains have 0.72 to 1.34 of the expected pulses.
  - 92 five-second groups at 2.8 to 6.4 Hz and 11 groups at 14 to 37 Hz are rejected without explanation.
  - In 24oct24-01 every counted AP falls within 0.3 ms of a detected pulse onset (the blanking variants give 0/0/2). That is too early for a synaptic AP, so either the "pulse onset" there is the AP itself, or the authors' blanked copy keeps residual artifacts.
  - The fit to the authors' blanked copy in 14Oct24-01 does support the shape rule, but these points bear on the 42% mean and the 0.32 above-50% fraction.

### 4. Critical findings

- **Finding 1 (duplicate traces; `output: finding-duplicate-traces` = cell 5).**
  - **Shown:** yes. Cell 5 shows eight identical normalized traces, filed in two or three files each.
  - Four cross agonist or age group: AMPA at P8, P21 and P14 (sub-24-033, sub-25-049-1, sub-25-053-2); GABA at P1 and P8; DHPG at P14 and P7 (sub-24-011-1, sub-25-084); NMDA P14 (sub-25-059-1) and DHPG P7 (sub-25-081-2).
  - The rest, including sub-24-052-1 (P21) and sub-25-066-2 (P22), pair different animals under the same group. The wording point on "four" is in section 2.
  - Cell 21 confirms that the authors ran their own area analyses on several of these copied sheets, so the copies are the data the authors used, not an artefact of sheet picking.
  - **Rating:** `critical` is right. Data are filed under the wrong agonist, age or subject, and nothing in the files shows it. No `versions` or `fixed_in` are given.
- **Finding 2 (shared stimulation windows; `output: finding-stim-duplicate-windows` = cell 6).**
  - **Shown:** yes. Cell 6 shows 26 identical "Response Normalized" windows in 28 of the 52 stimulation files.
  - One 100 Hz window (amplitude 15.508) is in six animals at P7, P14 and P21: sub-25-005, -006, -009, -010-2, -013-2 and -040-1.
  - These windows carry the synaptic measures, and an analysis taking them as given counts other animals' responses.
  - **Rating:** `critical` is right. No `versions` or `fixed_in` are given.

Outside the request: finding 14 (rated `major`, cell 31) includes one AMPA-DNQX trace deposited under both sub-22-017-1 and sub-22-017-2. That is one recording deposited as two, which by the definition would be `critical`.
