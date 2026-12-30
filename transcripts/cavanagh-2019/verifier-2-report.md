# Round 2 verifier report

**Main finding.** The EEG numbers in the conclusions, notes, `measured` values and author responses do not come from this notebook's run. The printed EEG outputs (cells 52-112) match the values I quoted in round 1. The prose carries slightly different numbers, presumably from one of the "two earlier runs of this notebook (not shown here)" in cell 115. Most gaps are in the third decimal, but several sentences are false against the printed outputs. No outcome label changes. The behaviour and model text (cells 4-49) matches its outputs.

**Counts, from the claims file and the record:** 50 claims.
- 28 tested: 24 reproduced, 2 partially reproduced, 2 not reproduced.
- 22 blocked: 19 `data_missing`, 3 `not_runnable`.
- The notebook summary and the README table agree with the record for all 50.

## 1. Outcomes and assumptions

**I agree with all 50 outcomes**, judged on the printed outputs.
- **Reproduced, behaviour and model:** the three Table 1 claims on symptoms, sex/age and performance; the three fig2a and three fig2b claims; model-comparison; table1-other-parameters-null.
- **Reproduced, EEG:** erp-amplitudes, fig3a-frn-anxiety-null, eeg-pe-coupling-no-group-difference, fig3cd-pe-coupling-robust, frn-pe-learning-bias, fig4ab, fig4c, fig4e-theta-learning-bias, delta-learning-null, ctl-power-learning-null, sobel-mediation-null, fig5ab-ctl-pe-split-erps, power-pe-coupling-weaker.
- **Partially reproduced:** fig3c-frn-pe-anxiety (0.303, p = 0.041) and frn-pe-go-not-nogo (Go -0.484, NoGo p = 0.69).
- **Not reproduced:** table1-gain-learning-rate (p = 0.052) and fig4e-theta-nogo-not-go (NoGo p = 0.13, Go p = 0.027).
- **Blocked:** I agree with all 22. I accept `not_runnable` for the three sLORETA claims, which I had filed under "other".

**The seven outcomes marked `assumed: true`:**

| Claim | Stated and reasonable? |
|---|---|
| fig3a-frn-anxiety-null | Yes. Runica (p = 0.042, cell 60) and the code's order (p = 0.046, cell 66) both flip it. |
| fig3cd-pe-coupling-robust | Reasonable, wording wrong. Only the template-only rule changes the outcome at the main baseline (p = 0.063). Eye-only (0.034) and the authors' list (0.048) do not (cell 72). |
| fig3c-frn-pe-anxiety | Reasonable, wording too broad. Either single list flips it to not reproduced, but the authors' list stays partial (cell 75). |
| frn-pe-learning-bias | Reasonable, wording too broad. At the main order and baseline only template-only changes it, to partial (cell 78). |
| fig4e-theta-learning-bias | Reasonable, wording wrong. It says the outcome differs "when only one list" is removed, but single lists were never run for power, as the next deviation says. The authors' list does change it, to partial (cell 94). |
| fig5ab-ctl-pe-split-erps | Yes. |
| power-pe-coupling-weaker | Yes. |

**Two outcomes should also be marked `assumed: true`:**
- **eeg-pe-coupling-no-group-difference.** Removing only the blink-map component gives p = 0.032 and 0.045, which is not reproduced (cell 69). The record does not say so.
- **frn-pe-go-not-nogo.** With the code's order and the same component rule, Go is -0.397 (p = 0.006), which is reproduced (cell 81). By the standard applied to fig3a, this rests on the order of re-referencing.

**`seed_sensitive`:**
- It is right for table1-gain-learning-rate, fig3cd-pe-coupling-robust and fig3c-frn-pe-anxiety.
- It is not supported for eeg-pe-coupling-no-group-difference. All five seeds and the 100-start fit give p ≥ 0.059 (cell 69).

**Claims file.** I found no place where it misreads the paper. All its quotes occur in the paper's text.

## 2. Sentences checked

### Contradicted by the outputs
The attempt record's notes repeat each of the conclusion-cell sentences below.

| Conclusion cell | Sentence | Printed output |
|---|---|---|
| 70 | "no preprocessing variant finds a difference. The smallest p is 0.055" | p = 0.032 and 0.045, template-only (cell 69) |
| 70 | "The result depends on the seed of the model fits: one of the five gives p = 0.0498" | Lowest is 0.0592 (cell 69) |
| 73 | "it would fail (0.060) with the component at the authors' listed place removed" | That variant passes, p = 0.0477. Template-only fails, 0.0631 (cell 72) |
| 82 | "Only the code's order of re-referencing with the blink-map component alone removed comes within tolerance (-0.363 and -0.374)" | Five code-order variants do: -0.397, -0.362, -0.369, -0.399, -0.398 (cell 81) |
| 85 | "under every variant … (largest p = 0.002)" | Largest is 0.010, Rew-P, eye-only with the code's baseline. All are still below 0.05 (cell 84) |
| 104 | "smallest p = 0.081, delta with Go accuracy" (of the six main correlations) | Main smallest is 0.12, theta with Go. 0.081 is a code-order variant (cell 103) |

### Contradicted, in the attempt record only
- **eeg-pe-coupling response:** "In this run the template-only variants give p = 0.055 and 0.089, not below 0.05". The outputs are 0.032 and 0.045, so this wrongly rebuts a correct round-1 observation.
- **fig5ab response:** "largest p = 0.001". It is 0.010.
- **fig3cd response:** the runica check "gives p = 0.040". It is 0.0345 (cell 60).
- **Finding 10:** "Four outcomes here change with the rule used". The outputs show five at the main order and baseline: eeg-pe-coupling, fig3cd, fig3c-frn-pe-anxiety, frn-pe-learning-bias and fig4e-theta-learning-bias.

### Stale numbers that do not change the meaning
The notes and `measured` values repeat these.

| Cell | Text | Output |
|---|---|---|
| 64 | t = -1.15, p = 0.25; -1.26, p = 0.21; smallest p 0.056 | -1.13, 0.26; -1.39, 0.17; 0.081 |
| 67 | 0.297, p = 0.045; 0.294, p = 0.047; others 0.17 to 0.27 | 0.296, 0.046; 0.295, 0.047; 0.16 to 0.26 |
| 70 | t = -1.71, p = 0.090; 1.06, p = 0.29 | -1.64, 0.104; 1.03, 0.305 |
| 73 | t = 2.12, p = 0.036; seeds 0.059 to 0.086; code baseline t = 3.04, p = 0.003; CTL p = 0.50 | 2.19, 0.031; 0.051 to 0.074; 3.15, 0.002; 0.44 |
| 76 | 0.306, p = 0.039; seed 0.052; 0.10; 0.0501; 0.048 to 0.067; 0.302, p = 0.041 | 0.303, 0.041; 0.053; 0.107; 0.0513; 0.044 to 0.058; 0.300, 0.043 |
| 79 | -0.348; seeds to -0.367; variants -0.307 to -0.420 | -0.350; -0.369; -0.309 to -0.417 |
| 82 | NoGo 0.058, p = 0.70 | 0.060, 0.69 |
| 85 | 2.68 (t 3.76); 2.52 (5.37); 2.25 (5.06) | 2.69 (3.79); 2.50 (5.30); 2.22 (4.94) |
| 89 | CTL theta 3.17/1.02; delta 3.44 and 3.50 | 3.16/1.00; 3.41 and 3.51 |
| 92 | 2,731 pixels from 98 ms; 665; 0.339, p = 0.021 | 2,736 from 94 ms; 662; 0.336, 0.022 |
| 95 | -0.356; -0.313, p = 0.035 | -0.355; -0.310, 0.036 |
| 98 | 0.226; Go p = 0.026; smallest 0.067 | 0.224; 0.027; 0.0685 |
| 101 | -0.19, 0.08; 0.069 | -0.18, 0.07; 0.065 |
| 104 | p = 0.47 and 0.78 | 0.51 and 0.76 |
| 107 | z = -1.54 | -1.55 |
| 110 | 0.128 against 0.306; -0.101 against -0.348; p = 0.40, 0.50 | 0.130, 0.303; -0.096, -0.350; 0.39, 0.52 |
| 113 | 0.306; z = 1.54, p = 0.062; seeds 0.047 and 0.049 | 0.303; 1.53, 0.064; 0.049 and 0.049 |

Stale in the record only:
- fig3-other-erp-symptom-null: Rew-P rho -0.101, printed -0.103.
- fig4d-delta-depression: -0.173 (p = 0.25), printed -0.177 (0.24).
- fig3c-frn-pe-anxiety-specific: seed range 0.047 to 0.062, printed 0.049 to 0.064.
- Finding 7: 0.306, printed 0.303.
- The "Re-run" figures in the author responses for the EEG claims.

### Not shown by any output
- **Cell 115:** the "two earlier runs". Their numbers are the likely source of the stale text.
- **Record notes, 19 blocked claims:** the "HTTP 401" on the PRED+CT folder.
- **Finding 5** (channel types, sex levels): it names no cell, and none prints this. The last point of the dataset list in cell 115 has the same gap.

### Supported
- The rest of the Summary (cell 115) and the README. The README's "about 30 minutes" is not what this run took: cells 40, 51 and 60 took about 74 minutes. Its "an hour or more" covers that.
- My round-1 reasons are quoted word for word for all 50 claims. The cell numbers in them refer to the round-1 notebook.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. FASTER distance | Resolved. One CTL recording changes and no DEP correlation does (cells 54, 60). |
| 2. Fits, borderline result | Resolved (cell 46). |
| 3. Flat eye channel | Resolved by the "usable" variant. The prose numbers are stale. |
| 4. Meng comparison | Resolved. z = 1.53, p = 0.064 (cell 112); the claim stays blocked. |
| 5. Missing list entry | Resolved. |
| 6. Code baseline in the split table | Resolved in the table. The text on the largest p is wrong. |
| 7. Places where the code differs | Resolved. |
| 8. Pre-interpolated channels, rank | Resolved. The rank cap moves no result across 0.05 (cells 54, 60). |
| 9. Trial count | Resolved. The gap is discussed and remains unexplained. |
| 10. sLORETA download | Resolved (cell 114). |
| ICA quality (section C) | Largely resolved. Per-recording r is at least 0.998, but runica hit its 512-pass limit in 32 of 46 recordings. It ran on DEP only, so the group tests in that column mix two algorithms. |

**What remains that bears on a conclusion:**
1. Rewrite the EEG conclusions, notes, `measured` values, findings 7 and 10 and the responses from this run's outputs. The six contradicted conclusion sentences come first.
2. For eeg-pe-coupling-no-group-difference, say that template-only removal gives a significant difference, mark it `assumed: true`, and drop `seed_sensitive` and the seed sentence.
3. For frn-pe-go-not-nogo, say that the code's order gives "reproduced" in five of ten variants, and mark the assumption.
4. Correct the shared "Assumed: the blink components…" text for each claim.

## 4. Critical findings

**Finding 1 (response key labels) is the only one rated `critical`.**

- **Do the outputs show it?** Yes. It names `finding-response-labels`, which is cell 5. That cell prints keypad1 as "Left response" and keypad2 as "Right response" across all files. It gives 0.798, 0.695 and 0.588 with keypad2 as left, and 0.195, 0.292 and 0.385 with the files' labels. The cell does not print the supporting statement about the authors' code and `Triggers.docx`.
- **Versions.** Cell 5 reads 1.1.0 only. Cell 3 shows that 1.0.0 and 1.1.0 differ only in `CHANGES`, `README` and `dataset_description.json`, so the problem is in both. No `fixed_in` is given, and none is claimed.
- **Is `critical` right?** I would rate it **`major`**. The labels are wrong, and an analysis that trusts them inverts every accuracy. But the files do show the problem: the feedback codes contradict the labels, the deposited code and `Triggers.docx` use keypad2 as left, and accuracies far below chance would be noticed. `critical` requires that nothing in the files shows it.
