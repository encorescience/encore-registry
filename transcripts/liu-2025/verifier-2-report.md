**Verifier report, round 2: Liu et al. (2025) on DANDI:001541 (attempt `liu-2025-02`)**

Counts are taken from the files. The claims file has 21 claims, and the attempt record has 21 outcomes covering the same IDs: 8 blocked, 7 reproduced, 4 partially_reproduced, 2 not_reproduced. The record has 21 verifier results, 11 outcomes marked `assumed: true`, and 11 findings, of which 9 carry a severity.

**1. Outcomes**

I agree with all 21 stated outcomes.

- **Six Figure 1 claims and beta-calibration (blocked):** agreed. No oblique, phantom or OCT data are present (cell 23).
- **fig1d-fit-accuracy:** the claims file has a partial rule, "holds for the epi fits only". The epi correlations are 0.994 to 0.999 (cell 15). Blocked is still defensible, because that rule assumes the oblique fits were tested, and Figure 1's recording may not be in the dandiset.
- **fig2a, fig2b, fig2c-not-zero:** agreed (cells 33, 36, 44). Mask (c) now tests the 1/tau_c1 part without building it in.
- **fig2c-rho2-means (partial):** agreed. The criterion defines no partial outcome, so the downgrade is a judgement, and a sound one, since sub-003 is the only one of three mice that matches. One sentence in the deviations says "the outcome does not rest on that choice". That contradicts the notes, which say the outcome is partial because of that choice. The `measured` values are those of the mouse picked for matching, and the record should say so next to them.
- **fig3a, fig3b-fourfold, fig3d (reproduced):** agreed (cells 52, 55, 60). They rest on sub-001 and on the drawn ROI, and the record says so. fig3d is 0.003 inside the tolerance.
- **fig3c and fig3b-region (blocked):** agreed.
- **fig4a (partial):** agreed (cell 63).
- **fig4b-region (reproduced):** agreed (cell 66).
- **fig4-reperfusion (not reproduced):** agreed (cell 69).
- **fig4b-falls (partial):** agreed (cell 72).
- **fig4d-half-to-quarter (not reproduced):** agreed (cell 75).
- **fig4d-late (reproduced):** agreed (cell 78).

Assumptions:
- The 11 outcomes with `assumed: true` all state their assumptions in `deviations`, and the assumptions are reasonable.
- **fig4-reperfusion-fsd-recovers is missing `assumed: true`.** It rests on three assumptions:
  - the drawn vessel masks;
  - the whole window taken as the ischemic territory;
  - the stored order taken as the acquisition order of the three 1.5-h maps.

  All three are stated in its notes and deviations, but the flag is not set.

**2. Sentences against the outputs**

Two statements are not supported by the numbers:
- **Cell 53, and the attempt record's fig3a-permanent-fsd-reduced notes:** "it holds in all nine ROIs of sub-001 (first value 0.145 to 0.185)". Cell 52 gives 0.192 for centre (a) at 300 px, so the range is 0.145 to 0.192. The outcome does not change.
- **Finding 6, "FSD and SSD maps of the same time point are aligned":** no output checks this. `lsci.register` applies one shift to both kinds of map, and no comparison is printed. "Up to 46 pixels (sub-003 at 3 h and 24 h)" is also loose: at 3 h the shift is (44, -24), so 46 holds only at 24 h.

Everything else agrees with the printed outputs:
- the "**Result:" cells 29, 34, 37, 42, 45, 53 (apart from the range above), 56, 61, 64, 67, 70, 73, 76 and 79;
- the Summary (cell 81);
- the README;
- the attempt record's notes, which I checked number by number against cells 5, 11, 13, 15, 19, 28, 33, 36, 39, 41, 44, 47, 50, 52, 55, 58, 60, 63, 66, 69, 72, 75 and 78.

The record's "0.0995" is printed only as 0.100 with "< 0.1: True" (cell 72), which is consistent. The overlays in cell 20 do show that alignment is only partial: sub-001 at 3 h and 5 h, and sub-002 at 3 h, stay offset after the shift.

The `verifications` reasons restate my round-1 reasons faithfully and in my wording. Only the cell references were dropped.

**3. Round-1 points**

Resolved:
- **Point 1 (box placed on the rate being tested):** centre (c), on both rates, is now the main box, with (a) and (b) as variants, and the 160-px limit is gone. The circularity left for fig4a is acknowledged and reflected in its partial outcome.
- **Point 2 (which mouse is the permanent one):** it is now a stated assumption with weak support, and sub-002 runs as a variant. The check that sub-001 and sub-002 are different animals is in cell 19: correlation 0.095 between them, against 0.139 to 0.753 within a mouse.
- **Point 3 (masks by construction):** resolved by mask (c) and the 85th and 95th percentile thresholds.
- **Point 4 (registration decides fig4b-falls):** resolved; the outcome is now partial.
- **Point 5 (order of the 1.5-h maps):** resolved as far as the files allow. Cell 11 prints all the metadata, and the question is filed as a finding.
- **Point 6 (beta 0.6992 and the refit difference):** now discussed in cell 16 and filed as finding 11.
- **Point 7 (registration quality):** resolved by cells 19 to 21.
- **Point 8 (field-mean beta' not run):** run in cell 41.
- **Point 9 (outside the core taken as outside a 300-px box):** unchanged, and acceptable.
- **Point 10 (claims-file readings):** referred to a reader.
- **Section C:** every output I asked for is now shown.

Remaining points that bear on a conclusion:
- **Boxes still sit against the right image edge in the permanent mice.** In cell 47 the unconstrained minimum is at column 1078 of 1080 for sub-001 (a) and sub-003 (b). Many boxes still sit at the edge-fit limit (column 1004 for 150 px, 929 for 300 px), and this includes sub-001's main box (c, 150 px), moved from column 1020 to 1004. Cell 48 shows the reduced region running off the field. The ratios differ little between centres in sub-001, so the effect is probably small, but the stroke core may extend outside the field.
- **fig3a, fig3b-fourfold and fig3d rest on sub-001.** With sub-002, fig3b fails in 7 of 9 ROIs and fig3d in all 9. This is stated.
- **fig3d passes by 0.003.** The deposited SSD tau is 15% (median) away from a plain refit for sub-001 (cell 15). That cancels in the ratios only if the difference is the same at every time point, which is not shown.
- **fig4-reperfusion depends entirely on the unverifiable order of the 1.5-h maps.** This is stated, and it is the reason the flag in section 1 matters.

**4. Critical findings**

No finding in the attempt record is rated `critical`, and I would not rate any of them critical:
- Finding 3 (three maps stamped 1.5 h, cell 11) is visible in the timestamps, so `major` is right.
- Finding 6 (maps not registered, cells 18 to 20) reflects ordinary misalignment between sessions, not wrong data. `minor` is acceptable. I would accept `major`, since registration decides the one-half reading of fig4b-falls.
- Finding 2 (subjects, cell 5) shows ages that disagree with the paper, but nothing shows the data are filed under the wrong subject, so `major` is right.
