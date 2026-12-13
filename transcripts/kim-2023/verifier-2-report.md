**Verifier report, round 2: kim-2023-05**

**1. Outcomes and assumptions**

The claims file has 15 claims. The attempt record gives 9 reproduced, 3 partially_reproduced and 3 not_reproduced, and 5 outcomes carry `assumed: true`. My round-1 report miscounted these as 8 reproduced and 4 partially reproduced; the per-claim table in that report was right.

I agree with all 15 outcomes.

- **fig2-180-cancellation (partially_reproduced): agree.** The 1 Hz fold is 1.95 and 2.14, the 833 kHz fold 13.61 (cell 31).
- **fig2-crossover-angle (reproduced): agree** (cell 34).
- **fig2-facilitation-plateau (partially_reproduced): agree.** At 1 Hz every part fails. At 833 kHz level reading (2), P1 and the rise end hold (cell 37).
- **fig2-frequency-dependence (reproduced): agree** (cell 40).
- **fig2-60-fold-co-counter (not_reproduced, assumed): agree.** The assumption is stated: the background is taken from 0 to 0.7 of the footprint radius. It is reasonable, but the stated reason for it is inaccurate.
  - It is called "the flat floor". In two of the three 833 kHz controls, 0 to 0.7 includes the bright centre rings (374 and 407 in the inner ring, cell 26).
  - The annulus from 0.33 to 0.7 excludes the centre and is the cleaner floor. It gives 43.0, the same outcome (cell 43), so the outcome stands on a better reason than the one given.
- **fig3-1hz-co-equals-cross, fig3-770khz-co-enhanced, fig3-770khz-cross-same-as-1hz, fig3-770khz-co-above-cross, fig3-no-area-dependence: agree** (cells 48, 51, 54, 57, 60). Leaving out the six flagged dishes changes no outcome. For co-directional dishes at 770 against 1 Hz it removes the effect entirely (1.75 becomes 0.98), which supports not_reproduced.
- **fig4a-single-pulse-follows-field (reproduced, assumed): agree.** The assumption that base1 is E1 is stated and reasonable. Reading (b) is partly circular under it: choosing E1 as the electrode with the most uptake fixes the top of the order. Only base2 (211) above the apex (53) is tested independently. Reading (a) holds for either electrode.
- **fig4bc-paired-pulse-focal-apex (reproduced): agree** (cell 68).
- **fig4-comet-shape (partially_reproduced, assumed): agree.** The measure (reach from the apex centre toward the base against the width) is stated and follows the criterion's "toward the base". Reach against half-width would pass both readings (cell 71).
- **fig5-base-sawtooth and fig5-apex-larger-polarization (reproduced, assumed): agree as conditional outcomes.** The assumption (`ground0` = 0 µm from the apex) is stated, and the other assignment is shown failing both claims (cells 78, 81). It is a plausible reading of the file names but is not supported by anything in the files.
  - The amended criterion still reads, literally, "if unlabeled, Cell 2 (left and right poles)" for the base location. That points to `ground0`, the other assignment.
  - A later sentence in the criterion allows the poles to follow the field gradient in images oriented otherwise. The analysis relies on that sentence and on reading the file names as labels.

**Claims file.** I found no misreading of the paper. It does contradict itself on Figure 5:
- The header and the `checks` entry still say the Figure 5 inset was not read, while the amended fig5 criteria describe the inset. The amendment is not recorded in `checks`.
- The fig5-apex criterion still names "Cell 1, top and bottom poles", while the analysis uses left/right for the apex location.

**2. Statements the printed numbers do not support**

- **Cell 84 (Summary):** "The two models agree within 6 degrees over the ROIs used." Cell 24 shows differences up to 17.7°: ROI 31 is 1.3 against 19.0, ROI 30 is 10.3 against 24.0, and ROI 28 is 25.9 against 34.6. They agree within 6° only for ROIs 0 to 26.
- **Cell 44 and the fig2-60-fold notes:** "206 to 240 at 0.3 to 0.6 of the radius". The printed rings at 0.3 to 0.6 run from 206 to 262 (cell 26). The 206 to 240 range holds for 0.3 to 0.5 only.
- **fig2-180-cancellation notes and the round-2 response:** "none is within 18 to 22, so the outcome does not rest on the background choice." The fold is 15.12 at 0 to 0.9 and 23.57 at 0 to 1.0 (cell 31). A region between those two would put it inside 18 to 22. The outcome holds for every region run, but "does not rest on" overstates this.
- **fig3-1hz-co-equals-cross notes:** "11-29 dishes about twice the 12-04 ones." The ratio varies by group (cell 46): cross 1 Hz is 1522 against 475 (3.2×), co 1 Hz is 655 against 684 (about 1×), and co 770 kHz is 1611 against 493 (3.3×).
- **fig2-facilitation-plateau notes (incomplete, not wrong):** the 0 to 0.9 background puts the 833 kHz reading (1) level at 3.08, within tolerance, with the rise end at 111.1° (cell 37). This is not mentioned.

Everything else checks out against cells 31 to 81, the Summary, the README and the notes, apart from two rounding-level points: the README's "about 62 GB" against 63.3 GB summed in cell 3, and the 3-frame variant's 9.0%, which sits on the tolerance bound.

The record's `verifications.results` state my round-1 reasons faithfully and in my own words, including `agrees: false` for fig2-facilitation-plateau and fig4-comet-shape. Both outcomes now match mine.

**3. Round-1 points**

Resolved:
- 1, background variants (cells 24, 26, 29).
- 2, same-day and 3-of-5 control choices (cell 29).
- 3, comet measure, with the outcome changed.
- 4, detection flags and variants (cell 10).
- 5, the single-pulse image scale (cell 65).
- 7, a run without ROI 31.
- 8, a thinned grid for the Spearman test.
- 9, the data problems, which are documented.
- 10, the day effect, shown per day.

From "could not check", these are resolved: saturation (cells 24 and 46), per-dish values (cell 26) and detection overlays (cell 10).

What remains that bears on a conclusion:
- **Problem 6, unresolved.** Which 000634 files hold which location decides both Figure 5 outcomes. It is recorded as an assumption and a question for the authors.
- **Footprint background.** fig2-60-fold rests on it (assumed). The fig2-180-cancellation wording overstates how robust its outcome is (see section 2).
- **fig4a reading (b)** is partly circular under the base1 assumption.
- **Not affecting any outcome:** one of the ten 3-of-5 control choices fails both 1 Hz fold readings (2.43 and 2.43, cell 29). This does not change the outcome, because the 833 kHz fold already fails. Imaging settings stay unavailable. How the 220 frames relate to the 300 frames is still undocumented, though cell 76 now shows each file holds one train.

**4. Critical findings**

- **Finding 1** (000631 BPAE-03 and BPAE-18 are one recording; output `finding-631-duplicate-control`, cell 16). The output shows it: an identical 2000×2000×2 crop and the same start time, 2021-07-31T20:19:49. It is corroborated by identical file sizes (cell 3), geometry (cell 7) and ROI values (cell 26). Critical is the right rating: one recording deposited as two, which inflates the control n.
- **Finding 2** (000632 co-directional `8unipolar-1Hz-04` is the cross-directional `8bipolar-1Hz-600ns-04`; output `finding-632-duplicate-co-cross`, cell 17). The output shows it: an identical crop, the same start time, and descriptions that say co- and cross-directional. Cell 18 shows dish 04 missing from the 2022-12-04 series of 11, with 11-29 dish 04 filed under both groups. Critical is the right rating: one recording filed under two conditions, so the co 1 Hz group as deposited holds a cross dish. This moves p from 0.310 to 0.660 (cell 48).

Neither finding gives `versions` or `fixed_in`.

Among the non-critical findings, three cite cells that do not show all of what they state:
- `finding-descriptions` says all 24 files of 000632 say "triangular array", but cells 17 and 19 print only 3 of them.
- `finding-634-frame-rate` cites a description of 220 frames over 11 µs that no cell prints.
- `finding-image-format` names the 29696 and 22323 pixel stitch sizes, which are shown in cell 12, not cell 20.
