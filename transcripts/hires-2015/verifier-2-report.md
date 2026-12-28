# Verifier report, round 2: hires-2015-02 (Hires et al. 2015, DANDI:000013 and CRCNS:ssc-5)

The counts come from the files themselves. The claims file has 45 claims and the attempt record has 45 outcomes: 21 reproduced, 8 partially reproduced, 3 not reproduced and 13 blocked (methods_underspecified). The README and the notebook's Summary (cell 155) give the same counts.

## 1. Outcomes and assumptions

**Assumptions.** No outcome in the record carries `assumed: true`. The two assumptions from round 1 (reading (ii) for whisking-rate-l4-no-change, and the single reading for fig3c-touch-spikes-l4c2) were withdrawn, and both claims are now blocked as their criteria require.

**I agree with 43 of the 45 outcomes.** Three of them reverse my round-1 view:
- **recordings-mice** and **behavior-whisking-bouts**: I now accept partially reproduced. Two of four expected values (cell 25) and two of three (cell 34) are within tolerance, and neither criterion has a rule for a partial match.
- **latency-determinable**: I accept partially reproduced for the same reason. Both PCTH readings give the same outcome (all 31 C2 cells match; 6 to 10 outside cells against 4; cell 75), so the "else methods_underspecified" clause does not apply. The record should say that the claim's main point, only 4 outside cells, fails.
- **fig4c-phase-decoding**: I now accept blocked. The criterion says "else methods_underspecified", and cell 123 shows no reading reaching 76% correct. To report, not correct: that criterion leaves no path to not_reproduced.
- **Blocked by dependency** (fig3c-outside, fig3c-l5, all four fig3d claims, fig4a-outside): this follows protocol step 1.5. Note that fig3c-outside, fig3d-l4c2 and fig3d-outside fail under every one of their own readings (cells 99, 104, 106).

**I disagree with two:**
- **example-cell-ff-around-touch** (record: blocked). The criterion says that if the Figure 1 cell does not match, "the claim is reproduced only if one [cell] does". It has no clause that blocks the claim when the touch readings disagree. Cell 52 shows Cell 11 matching under two of four groupings on both datasets, so by the criterion the outcome is reproduced, with the change of cell recorded. To report about the claims file: that match is 1 group in 422 tested, and the pre-touch count is within tolerance in only 9 to 10 of them. A criterion that accepts any group of any cell is close to passing by chance.
- **No other outcome contradicts its criterion.** phase-mod-l4-vs-l5 is reproduced as the criterion tests it, on depths as fitted. With the main mask the bias-corrected variants fail (p = 0.14 to 0.47; cell 86). Only 5 of 28 L4 C2 cells exceed the untuned 95th percentile (cell 84).

## 2. Sentences the printed outputs do not support

- **Cell 136:** "The mean minimum FF after touch is 0.51 to 0.68". The outputs give 0.494 (CRCNS) and 0.501 (DANDI). The record's "0.49 to 0.68" is correct.
- **Cell 151:** "0.51 to 0.70". The minimum is 0.494 (CRCNS) and 0.501 (DANDI). The record's "0.494 to 0.700" is correct.
- **Cell 97, and the notes for fig3c-touch-spikes-l4c2:** the time share is said to fall "to 13.0 to 13.3% under two circular-shuffle readings" on each dataset. On DANDI only one circular reading fails (13.14%); its other three failures are high values (16.58, 17.21, 17.26) (cell 96).
- **Notes for fig4a-touch-detection-outside:** "Under every reading the claim would be partially reproduced." Cell 117 shows (a) and (b) both holding under 7 of the 8 readings per dataset; only a1/detected fails (b). Partially reproduced is the overall outcome, not the outcome per reading.
- **Finding 11 (methods_unavailable, Figure 4C):** "the readings tried give resolutions from 3 deg to none". This is left over from the leaking round-1 decoder. Cell 123 now gives NaN, meaning no difference reaches 76%, under every reading.
- **Cell 124:** "so the paper's decoder must have used another". The outputs show only that these readings cannot reach 76%. "Must" goes beyond them.
- **Notes for latency-determinable:** the crossings at 0 to 6 ms "are not touch responses". This is an interpretation; cell 75 shows only the latency values.
- **Summary (cell 155):** "Spike times differ … by about 0.4 to 0.5 ms (median)". The per-cell medians in cell 5 run from 0.33 to 0.59 ms. Finding 7's "0.3 to 0.6" is correct.
- **Summary (cell 155) and README:** the pole position "holds values near 6e11". Cell 15 shows values of 0, 5.95e11, 1.19e12, 1.29e12 and 1.39e12. Finding 5's "0 to about 1.4e12" is correct.
- **README:** "the behaviour … [is] reproduced". Two of the four behaviour claims are partially reproduced (cells 35, 38).
- **Attempt record format:** the `outcomes:` key appears twice in a row. PyYAML keeps the second; a strict parser rejects the file.

Every other "**Result:**" sentence and record note I checked matches the printed outputs.

**My round-1 reasons** are given faithfully and in my own words. Where they quote my problem descriptions in parentheses, those quotes are accurate. The responses address problems 9 to 11 and every "could not check" item, through the new cells 9, 20, 46, 55 and 84.

## 3. My round-1 points

**Resolved:**
- **2:** spikes are now indexed to their own cycle (cell 46: 148 to 152 C2 spikes lie outside every cycle).
- **3:** the Figure 4C decoder now trains and tests on separate halves, with 100 runs.
- **4:** the Figure 4A time point is now chosen on the training half; the seeds give 16 to 19.
- **6:** the per-group readings are now run (cells 52, 138).
- **7:** the minimum ISI is now also shown without intervals under 1 ms; the L5 median is still 1.5 to 1.6 ms, so those intervals do not explain the gap and my explanation was wrong.
- **9, 10 and 11:** fixed.
- **8:** reported as finding 1. My round 1 also listed Cell 45 as shifted; cell 5 shows a difference of only −0.40 ms between datasets for it, so finding 1 is right to leave it out.

**Remaining points that bear on a conclusion:**
- **Point 1, phase-depth bias:** now disclosed, but phase-mod-l4-vs-l5 and the Table 1 depth values (L4 C2 mean 0.69) still rest on depths fitted to a median of 6 to 8 spikes.
- **Point 5, the fifth touch group:** it always has p ≈ 1 (median 0.996 to 1.0; cell 132) because of the claims file's reading (3). That is what makes the fig6s1b "all groups" reading fail. This is a claims-file issue, now put to a reader.
- **Point 12, the cutoff rule:** it gives t_w of 49 to 100 ms (cell 46), which drives the fig3d time shares. This is a claims-file issue, put to a reader.
- **The example-cell-ff-around-touch outcome:** see section 1.

## 4. Critical findings

Only one finding is rated `critical`: **finding 1**, the clock of Cell 20.

- **The output shows what it states.** The named cell, `finding-cell20-clock`, is cell 11:
  - DANDI ephys offset 0 ms for Cell 20, against −10 ms for Cells 19 and 21;
  - latency 18 ms in DANDI, against 8 ms in CRCNS and 8 ms in the metadata;
  - PCTH peak at 25 ms, against 15 ms.
- **Cell 5 corroborates it.** The median DANDI − CRCNS spike difference is +9.93 ms for Cell 20 and about −0.4 ms for every other cell except 40. That indirectly supports "every other Hires-lab session" being shifted, though cell 11 prints only four cells.
- **The Cell 40 part is stated as unresolved, and correctly so.** The latencies are 32 ms (DANDI), 23 ms (CRCNS) and 12 ms (metadata), and the spike difference is 9.54 ms.
- **No `versions` or `fixed_in`** is given.
- **`critical` is the right rating.** The spikes and whisker data are on different clocks, and nothing in the DANDI file marks it.

One finding might be under-rated, though the outputs cannot settle it. Finding 6: CRCNS gives the whisker of L4 C2 Cells 8 and 25 as C1, and DANDI does not say which whisker it holds. If the tracked whisker is wrong, it would be at least `major` for DANDI users.
