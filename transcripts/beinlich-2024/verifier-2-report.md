**Round-2 verification: Beinlich et al. 2024 on DANDI:000891 (beinlich-2024-01)**

The claims file has 54 claims. The attempt record gives 9 reproduced, 1 partially reproduced, 36 not reproduced and 8 blocked, which matches the README.

## 1. Outcomes and assumptions

**I disagree with two outcomes:**

| Claim | Record | My view | Why |
|---|---|---|---|
| figs9-no-pockets-in-mneongreen | not_reproduced | partially_reproduced | The criterion needs both readings to fail for "not reproduced", and reading (b) was not run. Under the Methods detection, reading (a) holds against both comparisons (ratios 0.01 and 0.06, pockets cell 94). The mNeonGreen "events" have mean decreases of 0.22–0.25%, so they would almost certainly fail reading (b)'s 20.6% bar. |
| fig4m-burden-lower-when-running | reproduced | not_reproduced | The only reading in tolerance is code_b with D6 (b). Under that reading the KX pocket decrease is −0.01% (pockets cell 13) and 2.01/1.73% for awake/running (cell 72), so the burden is mostly noise clipped at 0. The reading the attempt adopts for amplitudes everywhere else, D6 (a), gives 38.3% (cell 86). The Methods result that supported my round-1 "reproduced" (51%) is now 32.3/38.5%. |

**I agree with every other outcome.** Some come with caveats:
- **figs3b, figs3d, fig1i, figs6, figs5: blocked (metadata_insufficient).** I agree.
- **fig3tx: blocked (methods_underspecified).** I agree. By the criterion's letter, both values are negative under reading (a) at both thresholds, which would make it "partially". But the reference windows give the same BLI change (−0.65 / −0.58%), and the event counts are 4–32 times the paper's, so the test is not meaningful.
- **fig4k: reproduced.** I accept it. The Methods detection gives 7.38 pockets per ROI against the paper's 2.8, so the Methods reading does not reproduce the paper's baseline. Still, a claim of absence passes more easily under code_b, which has fewer events.

**Assumptions.** Every `assumed: true` outcome rests on the stated deviations. These are stated and reasonable:
- The raw-frame active area: cell 1 shows the detrended rule keeps 0.999–1.0 of the field.
- The Matlab perimeter.
- The resized vessel masks.

**The code_b adoption needs one more sentence in the record.** The rule is: where the criterion does not accept any reading, code_b decides. The claims header says the opposite: "the Methods reading is the main one, the code's the variant". The record does not say it overrides the header.

This choice decides 7 outcomes:
- **Reproduced only because code_b is adopted:** fig4h-running-shorter, fig4j-running-smaller, fig4k-recurrence-unchanged.
- **Not reproduced only because code_b is adopted** (the Methods or code reading is in tolerance): fig3g-hypercapnia-amplitude, fig4j-awake-larger-than-kx, fig4i-running-lower-amplitude, figs9-no-pockets-in-mneongreen.

The choice is well supported for durations and counts: D7 (a) gives 7–9 s against 48 s, while code_b gives 46.6 s and 211.6 per recording. It is weakly supported for amplitudes, where no reading comes near the paper.

## 2. Sentences the outputs do not support

- **fig3e (pockets cell 29, the record's notes and the round-1 response):** "4.36, 2.32 and 4.49 … (all within tolerance)" / "(in)". Cell 28 prints `[False, True, True, False]`: 4.36 is outside 3.9 ± 0.39. The outcome (partially) still stands.
- **fig3g (pockets cell 33 and the record's notes):** "The amplitudes (4 to 10%) are far below the paper's 12.1, 8.2 and 8.4%". Cell 32 shows code_b after = 9.57, above 8.4.
- **Pockets Summary (cell 96), README, and the authors' question (finding 8):** "amplitudes … 4 to 10% against 27%". The KX amplitudes in cell 13 are 2.84–6.67%, and −0.01% for code_b with the mean.
- **Reproduce Summary (cell 48):** "finds 4 to 30 times the paper's events". Cell 46 gives 931/261 = 3.6 and 8395/261 = 32.
- **Finding 2:**
  - "followed by a BLI rise only when the camera is taken to start after the electrode". In cell 11, nm190906 and nm190910-01002 also rise at 0 s (0.09% and 0.40%); only two sessions go negative at 0 s.
  - "These offsets match the electrode lags (12, 6 and 5 s)". The offsets for those trials are 12, 4 and 8 s, so only nm190911-A1 matches. The notebook's own wording in cell 21, "of the size of the lags", is accurate.

Everything else checks against the outputs:
- the other Result cells;
- the IOSI notebook;
- the README counts;
- the remaining notes.

**My round-1 reasons** appear in the record as I wrote them, with only character substitutions (+/-, um2). The `agrees` flags are consistent with my round-1 table.

**Minor:** seven blocked outcomes carry no `notebook`/`output` field. Five of them have analysis cells that could be cited (reproduce cells 20, 29, 32 and 43).

## 3. Round-1 points

**Resolved:** 1 (active area), 2 (clock checked; the timing claims are now blocked), 3 (NaN onsets), 5, 6, 8, 10, 12, 13 and 14. Point 4 is resolved for D5 (b) and D7 (b).

**What still bears on a conclusion:**
- **The code_b adoption and fig4m:** see section 1.
- **code_b's event boundaries may be too wide, which bears on fig2lm-size-and-duration and fig4h-running-shorter.** Three outputs point that way:
  - code_b covers 12.19% of the area, 5 times the paper's 2.43% (cell 7).
  - Its mean amplitude is about 0 (cell 13).
  - Its hyperoxia durations are 90 and 121 s (cell 54).

  So code_b's agreement on KX duration may be partly coincidental. This weakens the reproduced outcomes that rest on its durations.
- **figs10 registration (point 9).** In FB2316–FB2320 the annotated vessels are brighter than the rest of the frame (ratios 1.07–1.64, cell 25), the opposite of what light-absorbing vessels should show. Picking the darkest of 8 orientations does not establish registration or scale. The doubled distances could come from that.
- **Point 4, smaller pieces.** D3 (denoised stacks) was never checked against the dataset. No Methods + D5 (b) combination was run.
- **Point 7.** The Matlab perimeter weights were checked on one 2 × 2 example. Whether they match the Matlab version the paper used is not shown, and fig2op depends on it.
- **A possible mislabel the attempt did not check.** The sub-FB2315 awake and iso files hold series named "01_FB2314…" and "03_FB2314…" (reproduce cell 1). The event counts differ from FB2314's (cell 2), so the data are probably not duplicates, but this was not checked.

## 4. Critical findings

The record rates no finding `critical`.

**I would rate finding 2 (finding-electrode-offset) critical.** Cell 11 shows:
- The image series and the electrode both start at 0 s in every calibration file.
- No camera trigger is recorded.
- The pulse responses put the camera 4–17 s after the electrode, with BLI responses of −6.22% and −4.95% at 0 s against +10.07% and +4.22% at the best offset.

That is two signals presented on one clock when they are not. Nothing in the files records the offset, so an onset or peak comparison that takes the files as given comes out wrong (cell 20: the 40% onset p = 0.042 vanishes under the offsets). Two caveats: the offsets are inferred from unlabelled pulses, and nm190906's response is weak (0.15% against 0.09%).

**I would keep finding 10 (finding-session-01001) at major.** Cell 8 shows nm190910-01001's pO2 range is 9.7 mmHg, so the wrong label is evident from the values. Its identity as the fig. S5 session is an inference.

**The other ratings are right:** findings 1, 3 and 7 are major, and findings 4–6 are minor. One detail is missing from finding 3: in nm200423-A2 awake, clamp1 has 1194 edges for a 700-frame series (cells 1 and 26).
