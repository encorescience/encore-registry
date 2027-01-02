# Verifier report, round 2: lopezcaballero-2023

**Main point.** I agree with all 34 outcomes. However, much of the prose was not updated to this execution. The conclusions, the summary, the record's notes and the seed notebook quote an earlier run. Most differences are in the third decimal, but several change a statement (section 2A). Cell numbers are those of the current `reproduce_lopezcaballero_2023.ipynb`; "S" marks `registration_seeds.ipynb`.

## 1. Outcomes and assumptions

Counted from the record and the claims file, there are 34 claims: 21 reproduced, 4 partially reproduced, 6 not reproduced and 3 blocked. **I agree with each.** The printed values behind each outcome are:

| Claim | Outcome, agreed | Printed value (cell) |
|---|---|---|
| table2-groups-matched | reproduced | 0 of 8 significant, smallest p .078 (21) |
| table2-patients-lower-ses-cognition | reproduced | all three lower, p < .001 (24) |
| cpz-no-correlation | reproduced | smallest p .686; .571 over readings (119) |
| fig2-mmn-in-both-groups | reproduced | ratios 5.86 to 10.39 (28) |
| fig2-mmn-peak-latencies | reproduced | 116 and 172 ms (31) |
| fig3-sources-in-auditory-cortex | partial | 5 and 5 of 8 (35) |
| sources-same-location | not reproduced | right peaks in OP1, OP1, OP4, LBelt (38) |
| no-frontal-sources | reproduced | 8 of 8, both definitions (41) |
| a1-largest-source-activity | reproduced | A1 .559, LBelt .518 (44) |
| fig4a-a1-source-peaks | reproduced | 8 of 8 in the window (47) |
| table3-a1-means | not reproduced | 0 of 8 (50) |
| table3-belt-means | not reproduced | 0 of 22; magnetometers 11 of 22 (53) |
| a1-pmmn-group-trend | reproduced | p .175; magnetometers .032 and .024 (58) |
| fig4b-a1-pmmn-per-hemisphere | reproduced | p .262, .301 (61) |
| a1-dmmn-reduced | reproduced | F 5.56, p .022 (64) |
| a1-dmmn-no-interaction | reproduced | p .972 (67) |
| fig4b-a1-dmmn-left-reduced | reproduced, fragile | p .043, d .577 (70) |
| fig4b-a1-dmmn-right-not-reduced | reproduced | p .070, d .513 (73) |
| belt-pmmn-no-difference | reproduced | p .358, .331, .422 (76) |
| belt-dmmn-no-difference | not reproduced | p .044, .055, .044 (79) |
| fig5-affective-like-controls | partial | 2 of 4 within; pattern 4 of 4 (83) |
| fig5-fesz-below-affective | partial | 1 of 4 within; lowest in 4 of 4 (86) |
| fep-a1-pmmn-trend | reproduced | p .416, .401, .653 (90) |
| fep-a1-dmmn-reduced | not reproduced | p .086 (93) |
| fep-a1-dmmn-left-reduced | not reproduced | p .169, d .363 (96) |
| fep-a1-dmmn-right-not-reduced | reproduced | p .139 (99) |
| dmmn-effect-above-scalp-meta-analysis | reproduced | d .577 (103) |
| dmmn-overlap-with-controls | reproduced | .885 and .773 (106) |
| volumes-no-difference-fesz, volumes-no-difference-fep, table4-dmmn-volume-no-correlation | blocked | no volumes, T2w or BOLD (13) |
| table4-right-a1-duration-of-illness | partial | rho −.431 (within), −.529 (outside) (110) |
| table4-duration-correlation-not-fdr | reproduced | adjusted p .130 over 24 tests, .174 over 32 (113) |
| table4-other-clinical-no-correlation | reproduced | 18 of 20 not significant (116) |

**Assumptions.** Every outcome with `assumed: true` states its assumptions, and they are reasonable. Three remarks:
- **Sensors.** The support for 306 sensors is weak: "one per sensor" describes the forward model. The record discloses this and shows the alternatives.
- **Artefact removal.** The 0.25 threshold is a standard choice, but it matters. Correlations of .24 and .25 (2496A, 2242A, cell 5) decide who counts as incompletely cleaned.
- **Wrong count.** The deviation text "Ten participants (eight FEsz)" appears under 29 claims. Cells 5 and 126 show seven FEsz, two C and one FEAff.

I found no misreading of the paper in the claims file.

## 2. Text against the printed outputs

### A. Statements the outputs contradict

| Where | Quote | Printed |
|---|---|---|
| Cell 6 | "Electrode 062 has no such component in six participants, all FEsz" | Five: one C (2496A) and four FEsz (5) |
| Cell 36, record | "the parcel with the largest mean is one of the four in 4 of 8" | 5 of 8 (35, 123) |
| Record, fig3 | "The same counts are found under all five seeds" | 5 and 5 under the claim's seed, 5 and 4 under the others (123, S3) |
| Cell 51, record | "0 of 8 with all sensors and with magnetometers" | Magnetometers: 1 of 8 in dSPM (50) |
| Cell 51, record | "the normal component with all sensors (4 of 8)" would be partial | 3 of 8, which is not partial (50) |
| Cell 54, record | "12 of 22 are within tolerance" | 11 of 22, exactly the threshold for partial (53) |
| Cell 84, record | "only left pitch is within tolerance" | Left pitch and right duration (83) |
| Cell 114, record | Log of the time course "at the limit over the 24 tests (0.049)" | .044, so FEsz survives over 24 tests; .059 over 32 (113) |
| Cell 117, record | "17 of 20"; "in FEP (rho = −0.35, p = 0.047)" significant | 18 of 20; FEP p = .052, not significant (116) |
| Record, table4-other | "Over the five seeds 17 or 18 of 20" | 18 or 19 (123, S3) |
| Cell 120, record | "every p above 0.78" | Smallest p .686 (119) |
| Cell 127 | "one C, eight FEsz and one FEAff" | Two C, seven FEsz, one FEAff (126) |
| Cell 127 | "slightly smaller (d = 0.51 in place of 0.565), so part of the loss is that of eight patients" | d .397 in place of .577: a clear fall, so the inference fails (126) |
| Cell 127 | "Four outcomes would change" | Five: dmmn-effect-above-scalp-meta-analysis also becomes not reproduced (126) |
| Cells 65, 127, 131, record | Without these participants p = 0.085; left .107; belts .129 to .195 | .157; .203; .215 to .255 (126) |
| Cell 131 | "ten participants, eight of them FEsz" | Seven FEsz (126) |

### B. Stale values that leave the meaning unchanged

| Cell | Text | Printed |
|---|---|---|
| 6 | .41 to .10; .46 to .18; components 2.54 and 2.88 | .11; .17; 2.62 and 2.85 |
| 10 | .003 (left); at most .066 | .0024; .065 |
| 29 | up to 10.3 | 10.39 |
| 42 | .32 to .59 | .313 to .584 |
| 45 | 34 of 52 | 33 |
| 48 | at least 5.6 times | about 5.9 is the smallest (.557/.094) |
| 54 | 0.005 higher | .008 |
| 59 | F 1.93, p .171; .031 | 1.894, .175; .032 |
| 62 | .256, .295 | .262, .301 |
| 65 | 5.48, .023; .014 to .025; no log .064 | 5.556, .022; .016 to .025; .063 |
| 68 | .981; smallest .460 | .972; .453 |
| 71 | t 2.04, p .047, d .565; .059; d .71/.69, p .013/.017; accurate coils .047, .564 | 2.080, .043, .577; .055; .702/.675, .015/.019; .043, .576 |
| 74 | .069; .057 to .092; .515 against .565 | .070; .061 to .099; .513 against .577 |
| 77 | .349, .440; smallest .060 | .358, .422; .057 |
| 80 | PBelt .042, LBelt .052; no log .058 to .137 | .044, .055; .057 to .142 |
| 84 | .12, .46, .22, .03 | .131, .464, .258, .063 |
| 87 | .44, .82, .85, .50 | .450, .824, .898, .516 |
| 91 | .70, .405; .390, .641 | .671, .416; .401, .653 |
| 94 | 3.12, .082; .064 | 3.044, .086; .068 |
| 97 | smallest .055 | .062 |
| 100 | .132, d .40 | .139, .391 |
| 104 | .565; up to .71; 0.01 to 1.12 | .577; .702; .022 to 1.132 |
| 107 | .78 | .773 |
| 111 | FEP −.44, .009; corrected −.41/.016 and −.47 | −.431, .011; −.399/.019 and −.462 |
| 114 | .108, .144; .031, .042; ".173 or more" | .130, .174; .033, .044; .167 |
| 117 | FEsz .031 and .049 | .029 and .047 |
| 120 | .599; .129; 28 of 32 | .571; .165; 29 |
| S6 | left .041 to .043, d .575 to .582; right .062 to .073; LBelt .043 to .051; PBelt .033 to .038 | .037 to .039, .587 to .594; .064 to .075; .046 to .055; .035 to .041 |

- **Record.** Its notes, `measured` lists and seed ranges carry the same old values. For left A1 the five seeds now give p .043, .041, .039, .037, .039 and d .577, .581, .587, .594, .589. Finding 6 says −0.47 with corrected days; cell 110 prints −.462.
- **Cell 80** also says "Without the log10 they do not reach it". That holds for the adopted value only; with magnetometers MBelt gives .040, and the normal component .047 and .021 (79).
- **Cell 131** says "One independent component is removed per artefact type". Cell 5 shows that 14 participants had fewer than three removed.

### C. README

- The outcome table and the three sensor or reading dependencies agree with the outputs.
- Run times are wrong: "about 47 minutes" was 67 (cell 1), and "about 55 minutes" was 78 (S1). Both exceed the one-hour limit that S0 cites.
- It omits that five outcomes flip without the ten incompletely cleaned participants.

### D. Round-1 reasons in the record

They are my words and values, with points from section B correctly merged. The blocked claims leave out my remark that the reason given was partly about the environment, though the response answers it. The responses quote old values (p 0.085, "eight of them FEsz", accurate coils .047 and .564).

## 3. Round-1 points

**Resolved:**
- 1, 2 and 4: dependence on the reading, and the choice not being blind, are stated.
- 3: the counts are now stated, but the numbers are stale.
- 5 and 6: anatomy overlays, residuals and the sample caveat were added.
- 7: PANSS scores equal their item sums in 34 of 34 patients (18).
- 8: corrected dates were run (110).
- 9, 10 and 11: the reason for blocking, the strict location rule and the coil variant were addressed.
- Seed sensitivity: no outcome changes over five seeds (123, S3).
- Artefact removal can now be inspected (5).

**Remaining, bearing on a conclusion:**
1. **The prose must be regenerated from this execution**, in both notebooks, the record and the README. Section 2A comes first.
2. **Results vary between executions under the same seed, and this is not disclosed.**
   - Left A1 moved from p .047 to .043. Without the ten participants it moved from .107 to .203, and one person's membership changed group.
   - The registration outputs match the text (shifts 0.28 and 1.38 mm), while component correlations and sensor ratios do not. This points to a step before the sources, possibly the component analysis (`max_iter=100`). I could not confirm the cause, or exclude a code change.
   - The seed test does not cover this variation.
3. **The dMMN results depend on incomplete artefact removal (126).** Five outcomes flip: a1-dmmn-reduced, fig4b-a1-dmmn-left-reduced, belt-dmmn-no-difference, dmmn-effect-above-scalp-meta-analysis and table4-right-a1-duration-of-illness. The notes of the last two do not say so. The selection is post hoc and loses power, so it does not change the outcomes.
4. **Agreement with Brainstorm is untested.** This is stated.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** The wrong MEG dates (finding 6) are revealed by scans.tsv and the FIF headers, so `minor` is right.

The `major` ratings are reasonable:
- **Finding 1:** cell 12 shows the counts.
- **Finding 2:** cell 13 shows the missing files and the three grids.
- **Finding 5:** cell 15 shows 0, 1 and 46 run-02 files in versions 1.0.0, 1.0.1 and 1.0.2, which supports both `versions` and `fixed_in`.

One gap in a minor finding: finding 7 says the electrodes "are typed in some recordings and not in others", but cell 17 does not print this.

## 5. Plots

I opened every plot in the claims' cells and in the cells of the major findings. All agree with the printed numbers; where they differ from the prose, the prose is stale.

- **Cell 38 misleads.** Seen from above, the right peaks in OP1 and OP4 fall among the A1, LBelt and MBelt points, so they look inside the four parcels. Height is not shown. Two markers are also hidden: C pitch under C duration (right) and FEsz pitch under FEsz duration (left). A side view or labels would fix this.
- **Cell 103:** the legend covers the upper end of the top interval.
- **Cell 83, pitch:** the legend touches the lowest control point.
- **Cell 53:** the plot does not say that the two right PBelt duration means are left out.
- **Cell 15 (finding 5):** the plot shows the continuous tone train of 2253A, which supports finding 4. Nothing plots the missing files per version; the three printed counts are enough.
- **Cells 12 and 13 (findings 1 and 2):** no plot, with the reason given. This is acceptable.
- **Blocked claims:** no plot is possible.
