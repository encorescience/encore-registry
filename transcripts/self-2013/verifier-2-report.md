**Verifier report: Self et al. 2013 (EBRAINS 6C7V-HKW v1), round 2**

The claims file has 22 claims. The attempt record has 22 outcomes: 9 reproduced, 3 partially reproduced and 10 blocked (7 data_missing, 3 methods_underspecified). My round-1 totals line was wrong: it said "10 reproduced … 9 blocked". The per-claim table in that report was right. Cell indices have shifted since round 1, and the indices below refer to the current notebook.

### 1. Outcomes

I agree with all 22 stated outcomes.

- **recording-sample, reproduced.** Cell 20.
- **fig2c, reproduced.** Cell 24: F(3, 120.1) = 90.6; 4c is earlier and superficial later than every other compartment; superficial minus 4c is 12.09 ms. The new variant without the 6 site latencies below 30 ms gives F = 101.3 and the same pattern.
- **fig2e, reproduced, `assumed: true`.** The assumption is stated and reasonable. Cell 14 prints the descriptor's CSD passage: the formula is garbled, and the words "sink", "convention" and "positive" occur 0 times. The notes now say plainly that only the place and time are tested, and that the claim would fail under the printed formula's sign.
- **fig2f, partially reproduced.** Cell 30: 4c (0.218) is above superficial (0.209), so the ordering holds for 4ab only. That fits the criterion's partial clause.
- **fig4a, center-fgm-percent-increase, fig4c, fig4c-deep-superficial-similar, edge-fgm-significant, fig4d: reproduced.** Cells 33, 36, 39, 42, 45 and 48. Under the criterion, the 4ab part of fig4d is only reported, and it is reported correctly as not significant.
- **fig5a, partially reproduced, `assumed: true`.** The assumption is stated and reasonable. Cell 59: layer 5 is 98.5 ms, and significant sink clusters cover layer 5 and 0.9–1.0 mm under all five seeds. Partial is correct because the paper's trial resampling cannot be run. A caveat on the layer-1 part is in section 3.
- **fig5b, partially reproduced, without `assumed`.** I accept this with the round-1 caveat. Cell 62:
  - Under the assumed sign, the only matching sink is a 7-sample cluster (stat 17.9, p = 0.97). That is below the 10-sample size rule, so "sink found" rests on a non-significant event.
  - The significant in-band current at 69.6–143 ms is a source under the assumed sign.
  - Under the literal sign, that cluster is a significant sink, but its latency (73.6 ms) is outside 52.2–63.8.
  - Either sign gives a partial result at best, so not flagging it as assumed is defensible.
- **fig6c, all three blocked (methods_underspecified).** This is now well supported by the recovery test in cell 55: with a known latency, only 20 of 165 centre fits and 22 of 96 edge fits come within 10 ms. The narrower bounds do no better (21–27), and the known traces fit with the same median adjusted r² as the real ones (0.3–0.4).
- **The seven data_missing blocks.** Cells 6 and 64; the file holds only CSD, LUT, MUA and px.

### 2. Statements against the outputs

I checked every "**Result:**" cell (21, 25, 28, 31, 34, 37, 40, 43, 46, 49, 57, 60, 63), the Summary (cell 65), the README and the attempt record's notes and findings. Every number I checked matches the printed outputs. The fig6c ranges also match: p 0.17–0.78, means 69.8–82.7 ms, superficial 58.2–71.4 ms, smallest p 0.040 and 0.012, 21/27 and 24/27 within 10 ms. The exceptions:

- **README:** "It takes about fourteen minutes". Cell 66 prints 1025 s, about 17 minutes.
- **Cell 60** (and the fig5a notes): "covering 0.9 and 1.0 mm … the 1.0 mm trace, which a significant sink cluster covers, is within tolerance."
  - The significant cluster covering 1.0 mm starts at 133.8 ms.
  - The current at 1.0–1.1 mm around the 105 ms latency is a separate cluster, 107.6–129.9 ms, p = 0.72, not significant (cell 59 table).
  - So the statement is literally true, but the significant layer-1 sink does not start "about 100 ms". It does not change the partial outcome.
- **fig5a `measured` [98.5, 105.0]:** 105.0 is the more favourable of the two timing rules. Under reading (i), 1.0 mm gives 15.9 ms. The notes give both readings.
- **Cell 60, literal-sign sentence.** It lists the literal-sign sink clusters as "-0.7 to -0.4 mm and +0.2 to +0.7 mm". It leaves out a third significant negative cluster at +0.0 to +0.2 mm, 241–299 ms (p = 0.016, cell 59). The conclusion, that they are not in layer 5 or at 0.9–1.1 mm, still holds.
- **Cell 65 (Summary):** "the values hold sinks as positive numbers". This is stated as fact, but it is the assumption of cells 15 and 28 and should be worded as one.

**My round-1 reasons in the record:** the `verifications` block states them faithfully and mostly verbatim, including problems 1, 2, 3, 5, 6, 10 and 11 under the right claims, and the round-1 "what I could not check" items. The cell numbers in it are the old ones (e.g. "Cell 44", "Cell 46"), which is correct for round 1.

### 3. Round-1 points

**Resolved:**
- **B1 (`trace_latency`).** Fixed: it now times the first crossing from below. `upward_crossings` and `peak_latency` were added, and the 1.0 mm trace is printed sample by sample.
- **B2 (fitter reliability).** Resolved as evidence for the block: narrower-bounds variants, fits with r² ≥ 0.5, the recovery test and example fits were all added.
- **B3 (CSD sign).** Resolved as far as the files allow: the descriptor passage is printed, and fig5b's per-seed output now labels the negative cluster as a source.
- **B5.** The monkey now comes from the LUT; cell 27 shows one code per penetration (1–32 S, 33–46 E).
- **B6.** Resolved by the variant in cell 24.
- **Early fig5b clusters.** Now listed in cell 62.
- **B4, B7–B11.** Need no change.

**Remaining, bearing on a conclusion:**
- **CSD sign.** It is still an assumption that no file settles. fig2e's sink polarity and fig5a's localisation depend on it; both are flagged.
- **fig5b.** Under the assumed sign, the partial outcome rests on a sub-threshold, non-significant 7-sample event, while the significant in-band current there is the opposite of the paper's.
- **fig5a layer 1.** The in-tolerance value (105.0 ms) needs the crossing-into-maximum reading, which was added after round 1. At that time the 1.0 mm sink is not significant; it becomes significant only from 133.8 ms.

**Remaining, not bearing on a conclusion:** the depth alignment and the 13 extra monkey-S centre sites cannot be checked with these data; 603 sites is within tolerance.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`. Nothing in the outputs calls for that rating:
- The LUT-column error (finding 2) is visible from the file's five columns (cell 5).
- The undocumented CSD sign (finding 3) is missing metadata, not data shown to be wrong.

`major` is appropriate for both.
