# Verifier report, round 1: lopezcaballero-2023

**Independence.** The author's conclusions were not fully removed. Cell 84 still holds the "Summary" with the full outcome table, and I read it before finishing my own judgments. I decided each outcome below from the outputs and the criteria. They all match that table, so the agreement should not count as fully blind.

"Adopted reading" means all 306 sensors, magnitude of the difference, and log10 of the window mean. "Four log readings" means the two sensor sets crossed with the two log orders.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table2-groups-matched | reproduced | Cell 15: 0 of 8 tests are significant (smallest p = .078, FEP age). The FEsz sample matches Table 2 closely. The "full" sample is 34 and 26, not 35 and 32. |
| table2-patients-lower-ses-cognition | reproduced | Cell 17: FEP are lower on SES, WASI Reasoning and MCCB (all p < .001). |
| cpz-no-correlation | reproduced | Cell 83: all p ≥ .599 for A1 dMMN under the four log readings. In the wide variant the smallest p is .129, so "all > .4" does not hold there. |
| fig2-mmn-in-both-groups | reproduced | Cell 20: window RMS is 5.9 to 10.3 times the baseline maximum in all four averages. |
| fig2-mmn-peak-latencies | reproduced | Cell 22: RMS peaks are at 116 and 172 ms, within 110 ± 11 and 160 ± 16, pooled and per group. |
| fig3-sources-in-auditory-cortex | partially_reproduced | Cell 25: 5 of 8 maps by peak vertex and 4 of 8 by top parcel. The others peak in OP1, OP4 or RI. |
| sources-same-location | not_reproduced | Cell 27: right-hemisphere peaks fall in OP1, OP1, OP4 and LBelt, and top parcels include RI and OP1. The left hemisphere alone passes by peak vertex. |
| no-frontal-sources | reproduced | Cell 29: inferior frontal values are below all four auditory parcels in 8 of 8 maps, for both definitions of the gyrus. |
| a1-largest-source-activity | reproduced | Cell 31: A1 is largest overall (0.560 against 0.519 for LBelt), and under all six sensor and value readings. |
| fig4a-a1-source-peaks | reproduced | Cell 33: 8 of 8 peaks are clear and inside the windows (reading b); 7 of 8 under reading a. |
| table3-a1-means | not_reproduced | Cell 35: 0 of 8 means are within tolerance, in dSPM or log10. Values here are about 1.4 to 1.6 times the paper's. See B3. |
| table3-belt-means | not_reproduced | Cell 37: 0 of 22 under the adopted reading. Magnetometers give 12 of 22. See B3. |
| a1-pmmn-group-trend | reproduced | Cell 41: F = 1.93, p = .171, so there is no trend below .1. It flips with magnetometers. See B1. |
| fig4b-a1-pmmn-per-hemisphere | reproduced | Cell 43: p = .256 and .295 (d = .32, .29). No log reading falls below .05. |
| a1-dmmn-reduced | reproduced | Cell 45: F = 5.48, p = .023, FEsz lower. This holds in all four log readings. |
| a1-dmmn-no-interaction | reproduced | Cell 47: p = .981; all four log readings give p ≥ .46. |
| fig4b-a1-dmmn-left-reduced | reproduced, fragile | Cell 49: t = 2.04, p = .047, d = .565, inside .61 ± .061. Only the adopted reading meets the full criterion. See B2. |
| fig4b-a1-dmmn-right-not-reduced | reproduced | Cell 51: p = .069. However, d = .515 against the paper's .28, almost as large as on the left. |
| belt-pmmn-no-difference | reproduced | Cell 53: p = .331 to .440; the lowest in any log reading is .060. |
| belt-dmmn-no-difference | not_reproduced | Cell 55: MBelt p = .044 and PBelt p = .042 (LBelt .052). At least two parcels are below .05 in every log reading. |
| fig5-affective-like-controls | partially_reproduced | Cell 58: only 1 of 4 d values is within tolerance, but FEAff is closer to C than to FEsz in all four comparisons. |
| fig5-fesz-below-affective | partially_reproduced | Cell 60: FEsz is lowest in 4 of 4, but only 1 of 4 d values is within tolerance. |
| fep-a1-pmmn-trend | reproduced | Cell 63: p = .405, .390 and .641. There is no trend. |
| fep-a1-dmmn-reduced | not_reproduced | Cell 65: p = .082, and .058 to .099 across log readings. Seven participants are absent. The observed effect at the paper's n would give p = .064. |
| fep-a1-dmmn-left-reduced | not_reproduced | Cell 67: p = .169, d = .363. No log reading falls below .05. |
| fep-a1-dmmn-right-not-reduced | reproduced | Cell 69: p = .132. |
| dmmn-effect-above-scalp-meta-analysis | reproduced | Cell 72: d = .565 > .47 in all log readings. The 95% interval, .011 to 1.120, does not separate the two values. |
| dmmn-overlap-with-controls | reproduced | Cell 74: 88.5% of FEsz are inside the control range; overlap coefficient .777. |
| volumes-no-difference-fesz | blocked (data_missing) | See B9. |
| volumes-no-difference-fep | blocked (data_missing) | See B9. |
| table4-dmmn-volume-no-correlation | blocked (data_missing) | See B9. |
| table4-right-a1-duration-of-illness | partially_reproduced | Cell 77: FEP rho = −.441 (p = .009, within tolerance). FEsz rho = −.531 (p = .005, outside −.447 ± .045). |
| table4-duration-correlation-not-fdr | reproduced | Cell 79, family (c): adjusted p = .108 with 24 tests and .144 with 32. FEsz survives under family (a), at .031 and .042. |
| table4-other-clinical-no-correlation | reproduced | Cell 81: 17 of 20 are not significant. The exceptions are FEP right MED2SCAN, FEsz right PANSS total and FEsz right MED2SCAN. |

**Totals (34 claims in the claims file):** 21 reproduced, 4 partially reproduced, 6 not reproduced, 3 blocked. No claim has a chance level to compare.

## B. Problems

1. **[affects a conclusion] The choice of sensors decides a1-pmmn-group-trend (cell 41).** Both magnetometer readings give p < .05 (.031 and .024), which would be "not reproduced". The positivity argument in cell 0 selects the magnitude of the difference. It does not select 306 sensors over 102 magnetometers, or one log order over the other. The conclusion must say it depends on this.

2. **[affects a conclusion] fig4b-a1-dmmn-left-reduced rests on one of four readings (cell 49).**
   - The 306-sensor time-course log gives p = .059 (not reproduced).
   - Both magnetometer readings give d = .712 and .687 (partially reproduced).
   - "Reproduced" should be reported as fragile.

3. **[affects a conclusion] The Table 3 outcomes depend on the reading (cells 35, 37).**
   - Belt means reach 12 of 22 with magnetometers and the magnitude of the difference. That meets the "at least 11" threshold for partial, and this reading allows a log10.
   - A1 means reach 4 of 8 (306 sensors) and 5 of 8 (magnetometers) with the normal component. O5 rules that component out as the paper's, because it gives non-positive values.
   - I kept the adopted reading for consistency. The conclusion should state these counts.

4. **[affects a conclusion] The adopted reading was not chosen blind.** Cell 0 says it was adopted before the group tests "on the final pipeline". Cell 84 says group results of an earlier run on 56 participants had already been seen. This matters most for items 1 and 2. Cell 0 should say so.

5. **[affects a conclusion] The anatomy is approximated (`mmn_anat.template`, `register`).**
   - Fsaverage5 is warped into each T1, in place of individual surfaces and multimodal parcels.
   - On this mesh A1 has only 24 (left) and 18 (right) vertices.
   - OP1 and RI lie about 10 mm from A1, so warp and coregistration error (median 3.2 mm, maximum 5.1 mm, cell 3) could move a peak between parcels.
   - The approximation is reasonable given the data and is stated. The failures in fig3, sources-same-location and the belt tests cannot be attributed to the paper.

6. **[affects a conclusion] The full-sample claims use 60 of 67 participants (cells 58 to 69).** This is disclosed. The fep-a1-dmmn failures are partly a matter of power and sample.

7. **[does not affect a conclusion] The PANSS subscales may not be the paper's (`mmn_io.participants`).**
   - The dataset's VariableKey.csv labels `panss_positive` and `panss_negative` as "(Shafer, 2019)". The paper cites Kay et al. (1987).
   - The notebook neither mentions this nor compares PANSS means with Table 2. The item scores P1–P7 and N1–N7 are in the table.
   - Only 8 of the 20 correlations are involved, so "more than half not significant" holds whatever they give.

8. **[does not affect a conclusion] Scan-date discrepancies were not followed up (cells 11, 77).** MEG dates differ by 1 to 44 days for 9 patients, yet PSYCH2SCAN is used as stored with no sensitivity check. It could shift rho, and so the 10% tolerance.

9. **[does not affect a conclusion] The reason given for blocking is partly about the environment (cell 84).**
   - I checked the archive. Snapshot 1.0.2 has 340 files, with no T2w, BOLD, surface, annotation or volume files. Neither the participants.csv header nor VariableKey.csv has a volume column.
   - "Data missing" is therefore right for the paper's method.
   - All 60 T1w images are present, so a T1-only FreeSurfer approximation is possible elsewhere. It would not be the paper's method, as the paper excluded its T1-only patient from the volumes.

10. **[does not affect a conclusion] The sources-same-location rule is stricter than the sentence it tests.** It fails any peak outside the four parcels, even if groups and deviants agree. In the right hemisphere, C pitch and C duration share the same vertex in OP1 (0 mm apart). The claims file states the rule as an assumption.

11. **[does not affect a conclusion] Small code points.**
    - `coil_list` uses MNE's "normal" coil integration, which differs by about 4% from the "accurate" one.
    - The cell 79 comment mentions a "p = 0.03" case that is never run.

**Helper tests on synthetic input, all passed:**
- `bh` matches SciPy, and the `anova` group effect matches a direct sum-of-squares calculation.
- `_stream_once` keeps timing across a split file at 1000 and 3000 Hz (onset error ≤ 2 ms, codes correct).
- `sarvas` equals MNE's sphere model to 1e-15 with matching coils.
- `inverse` gives uniform noise variance (0.909, as expected with 0.1 regularisation) and a median localisation error of 5 to 6 mm.

I found no hard-coded result, unit error or leakage, and no misreading of the paper in the claims file.

## C. What I could not check

- **Artefact removal.** The EOG and ECG channels are assumed to be 061 to 063. Printing `res[s]["ica"]` (component and correlation per electrode) and which types were dropped would show whether this worked. The number removed ranges from 1 to 3.
- **Coregistration and warp per participant.** Only summary statistics are shown. Overlays of the warped surface and A1 on a few T1s, plus residuals by group, would help.
- **PANSS definition.** A table of PANSS, PSYCH2SCAN, MED2SCAN and dose means beside Table 2, and sums of P1–P7 and N1–N7, would settle item 7.
- **Scan-date effect.** The PSYCH2SCAN correlations repeated with corrected dates would settle item 8.
- **Seed sensitivity at group level.** Cell 5 tests only three participants, with changes up to 0.027 in log10. With p = .047 on the left and .042 to .052 in the belts, group tests under several seeds are needed. Cell 84 cites two earlier runs, but their outputs are not in the notebook.
- **Agreement with Brainstorm.** The inverse is a re-implementation from stated defaults. I tested its behaviour, not its equality with Brainstorm output.
