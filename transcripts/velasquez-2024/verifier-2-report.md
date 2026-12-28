## 1. Outcomes

By my count, the claims file has 21 claims and the attempt record has 21 outcomes: 11 reproduced, 4 partially reproduced and 6 not reproduced. **I agree with all 21.** Cell numbers are 0-based.

| Claim | Recorded outcome | Agree | Basis |
|---|---|---|---|
| simon-effect-overall | reproduced | yes | Cell 24: paired t = -15.53, unpaired t = -5.29. |
| stroop-effect-overall | reproduced | yes | Cell 27: paired t = -14.02, unpaired t = -5.99. |
| simon-effect-group | not reproduced | yes | Cell 30: p = 0.165 on correct trials, both means outside tolerance. With errors included, p = 0.037. |
| stroop-effect-group | reproduced | yes | Cell 33: p = 0.881, both means within tolerance. |
| error-rates-group | partially reproduced | yes | Cell 36: smallest Holm p 0.589. Simon means fail under both counting rules. |
| reaction-time-group | partially reproduced | yes | Cell 39: all p ≥ 0.45. One order and two means fail. |
| gold-msi-no-relation | reproduced | yes | Cell 42: 0 of 12 tests significant. |
| condition-waves-no-group-difference | not reproduced | yes, weak evidence | Cell 49: 2 of 240 tests survive, both slopes with missing participants. |
| n100-mean-amplitude-simon | partially reproduced | yes | Cell 52: partial in 15 of 15 versions. |
| n100-mean-amplitude-stroop | reproduced | yes, very fragile | Cell 55: the main version meets every part of the criterion. Across versions it is 4 reproduced, 6 partial, 5 not reproduced. |
| n100-difference-direction | reproduced | yes | Cell 58: 4/4 signs in 15 of 15 versions. |
| n450-mean-amplitude-simon | not reproduced | yes | Cell 61: fails in 15 of 15 versions. |
| n450-mean-amplitude-stroop | reproduced | yes | Cell 64: holds in 15 of 15 versions. |
| p200-p300-mean-amplitude | reproduced | yes, fragile | Cell 67: fails in 5 of 15 versions, including the first rejection rule. |
| n100-peak-amplitude-stroop | partially reproduced | yes, fragile | Cell 70: 8 partial, 7 not reproduced. |
| other-peak-amplitudes | not reproduced | yes | Cell 73: P2 Holm 0.031. It would be reproduced under P1. |
| n450-latency-simon-pz | not reproduced | yes | Cell 76: no reading or version is significant. |
| other-latency-auc-slope | not reproduced | yes | Cell 79: 4 of 71 tests survive. |
| f8-larger-than-f7-simon | reproduced | yes | Cell 82: partial in 2 of 15 versions. |
| f7-f8-no-interactions | reproduced | yes, but its text is wrong | Cell 85: main Holm 0.129. It is **not reproduced under the wider ICA rule**, which the record denies (section 2). |
| hemispheric-no-group-difference | reproduced | yes | Cell 88: 0 of 40 tests below 0.05, and none survives in any version. |

**Stroop N100 mean amplitude.** The record asks round 2 to weigh the new versions. I would keep "reproduced", because the criterion is applied to a main version that was not changed again. The conclusion must stay labelled fragile, since 11 of 15 versions do not fully reproduce it. The wider ICA rule, which removes blinks better, gives p = 0.280 and 0.162.

**Assumptions (`assumed: true`, 15 outcomes).**
- All are stated and reasonable: filter, mastoids, ICA rule, rejection rule, peak, slope and area readings, ANOVA form, and the Gold-MSI test.
- The weakest is the main blink rule. It leaves more than half of the largest frontal deflections in ten recordings (cell 15). This is disclosed.
- For p200-p300-mean-amplitude, the deviation on the rejection rule does not say that the outcome depends on the change. It should.
- The six behavioural outcomes not marked `assumed` rest on the inferred sample and on R 1 meaning correct. Cells 6, 7 and 9 support both well, and both are listed as deviations. I accept this.

**Claims file.** All 21 quotes are in the paper's text. I again found no misreading.

## 2. Sentences the printed outputs do not support

### Errors of substance

1. **Cell 86 and the record's notes for f7-f8-no-interactions:** "nor in the repeated measures form or under any of the fifteen versions (closest: the wider ICA rule, Holm 0.052)".
   - Cell 85 prints the wider ICA rule as `not_reproduced`, N450 group by channel p = 0.012, Holm **0.048**.
   - The record's reply "It holds in all fifteen versions" is therefore also false. It holds in fourteen.
   - Finding 10, "Seven outcomes change with these choices", should be eight: condition waves, Stroop N100 mean, P200/P300, Stroop N100 peak, other peaks, other latency/area/slope, F8 over F7, and this one.

2. **Cell 13:** "The change matters for two claims". **README:** "Two outcomes depend on that change". **Summary (cell 90):** "The Stroop N100 claims depend on that change."
   - p200-p300-mean-amplitude depends on it too. Cell 67 gives `not_reproduced` under the first rule (BH 0.031) and `reproduced` under the new one.
   - Three outcomes depend on the change. Cell 68 lists this version but does not link it to the changed rule.

3. **Summary (cell 90):** "leaves out three participants with both tasks recorded and years of training given (107, 125, 127)". Finding 3 names the same three.
   - Cell 11 also lists **102**, with years "0" (code 1) and no group. Cell 4 shows full Simon (614) and Stroop (630) recordings for 102.
   - There are four such participants.

4. **Record, `reviewed`:** "Simon numbers moved slightly from those the verifier read, because of the converged ICA". **Reply for f7-f8-no-interactions:** "The Holm p is now 0.138, as the ICA of one recording converges."
   - The printed outputs show the values I read in round 1: Holm 0.129, Fz p = 0.950, N450 p = 0.337 and 0.241, hemispheric Holm 0.225 and 0.023.
   - The written conclusions, not the outputs, are what differ.

### Stale Simon numbers

The conclusion cells and the notes carry values from a different run. No outcome changes, but every value below must be updated.

| Text cell | Written | Printed (cell) |
|---|---|---|
| 19 | P300 5.80 to 3.61; N450 2.74 to 0.61; mean difference 1.94 | 5.81 to 3.61; 2.75 to 0.62; 1.95 (18) |
| 50 | "39 tests have fewer than 23 participants" | 40 (49) |
| 53 | Cz F 5.37; Pz F 6.93; Fz p 0.947; means 0.426, 0.559, -0.562, -0.646 | 5.38; 6.92; 0.950; 0.429, 0.561, -0.558, -0.644 (52) |
| 59 | "-0.41 to -0.65 uV"; "p 0.109 to 0.299" | -0.41 to -0.64; 0.109 to 0.294 (58) |
| 62 | p 0.338, 0.239, 0.382; Pz low 4.18; variants p 0.414, 0.699; Cz 3.44; 2.57 and 2.23 | 0.337, 0.241, 0.370; 4.17; 0.418, 0.705; 3.45; 2.58 and 2.22 (61) |
| 74 | low -0.92 | -0.91 (73) |
| 77 | 400 to 600 ms window, p = 0.569 | 0.574 (76) |
| 83 | N450 2.44 uV; within F 15.48 and 10.04, p 0.0046; between F 14.69 and 12.39 | 2.45; 15.52 and 10.09, 0.0045; 15.41 and 12.71 (82) |
| 86 | F 4.62, p 0.035, Holm 0.138 | 4.74, 0.032, 0.129 (85) |
| 89 | smallest p 0.059, Holm 0.238; within Holm 0.024; p 0.035 and 0.046 | 0.056, 0.225; 0.023; 0.032 and 0.043 (88) |

The same values are in the record's notes. They also appear in:
- the `measured` lists of n100-mean-amplitude-simon and n450-mean-amplitude-simon;
- the condition-waves deviation ("39 of 240 tests");
- the `reviewed` text (5.80);
- the reply for n450-mean-amplitude-simon (3.44).

The likely cause is that the ICA of participant 126 (Simon) still depends on the run or machine. Cell 14 shows it needing 528 iterations, so 500 undamped steps come first. This is my inference. Cell 16's implication that damping ended the run-to-run movement is not shown.

### Minor points

- **Cells 47 and 90, "a smaller offset … goes on":** in Stroop at Cz the offset at 170 to 240 ms is +0.76 uV, not smaller than the +0.73 uV in the N100 window (cell 46).
- **Cells 50 and 80:** neither conclusion mentions that the S2/A2 readings each leave a further surviving test. These are Stroop incongruent N450 slope S2 at Pz (cell 49) and Simon N100 area A2 at Pz, Holm 0.046 (cell 79).
- **Not shown by any output:**
  - what the deposit's README says (23 participants, 46 recordings, trial-level behaviour, unexplained codes);
  - the January 2020 date in finding 6.

All other sentences in the conclusions, Summary, README and notes agree with the outputs.

### My round-1 reasons

The record states them faithfully and essentially in my words, shortened, with the relevant problems attached to the right claims. It also reports correctly what I did and did not do. Only the author's statements in point 4 above are wrong.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Rejection rule changed after results | Mostly resolved. It is disclosed, and versions without 115 and without F7 were added. P200/P300 is still missing from the list of dependent claims. |
| 2. Simon errors counted as correct | Resolved. |
| 3. Slopes with missing participants | Resolved, except 39 should be 40. |
| 4. Dependence on the peak rule | Resolved. |
| 5. Large late components | Resolved as far as possible. A 1 Hz high-pass explains part of the excess (cell 18). |
| 6. Sample identification | No change was needed. |
| 7. Reading N2 | Resolved (cell 76). |
| 8. Missing outputs | Resolved (cells 49, 76, 79 and 88). |
| 9. ICA of 126, blinks of 130 | Partly resolved. Convergence and blink checks are shown, but the text and outputs still disagree on Simon values. |
| 10. Early offset | Resolved (cells 46 and 47). |

**What remains that bears on a conclusion:**
1. Correct f7-f8-no-interactions. It fails under the wider ICA rule, so the absence of an interaction is fragile.
2. State that p200-p300-mean-amplitude also depends on the changed rejection rule.
3. Update all Simon numbers to the executed outputs, and either make the ICA of 126 stable across runs or say that it is not.
4. Correct the claim that my round-1 numbers were superseded.

## 4. Findings

**No finding is rated `critical`,** and none gives `versions` or `fixed_in`.

The names in `output` (for example `finding-sample`) match no cell id or tag in the notebook I was given. I matched them by the `# finding:` comments.

| No. | Rating | Shown by the outputs? | My rating |
|---|---|---|---|
| 1. Simon reaction times include errors | major | Yes, cell 7: 349.9 against 408.07 ms, 26 of 26. The p values are in cell 30. | major, but borderline |
| 2. Sample not named | major | Yes, cells 9 and 11, except what the README says. | major |
| 3. Groups table incomplete | minor | Partly, cell 11. It omits participant 102. | minor |
| 4. StroopA_125 holds two tasks | minor | Yes, cell 12. | minor, evident from 1245 stimuli |
| 5. Trial data and questionnaire answers missing | minor | It names no cell. Cell 1 shows only two tables and the README. The README's promise is not printed. | minor |
| 6. Event codes unexplained | minor | It names no cell. Cells 4 and 6 support the meaning and the reversed codes, but not the date. | minor |

Finding 1 is the only one near `critical`. The table does not say that errors are included, and using it as given changes the group result. I keep `major` because the values are correct as means over all responses, and the markers in the same record reveal the problem.

Findings 7 to 12 concern the paper and carry no severity. Findings 7 to 9 are supported by cells 9, 30 and 36. Finding 10 needs "seven" changed to "eight".
