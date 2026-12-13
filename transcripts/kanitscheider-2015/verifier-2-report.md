# Verifier report, round 2: Kanitscheider et al. 2015 (attempt kanitscheider-2015-01)

The claims file has 27 claims and the attempt record has 27 outcomes: 15 reproduced, 2 partially reproduced, 1 not reproduced and 9 blocked.

## 1. Outcomes and assumptions

I agree with all 27 stated outcomes as the claims file's criteria define them.

- **fig6-decoder-gap-7deg** (`assumed: true`): the assumption is stated and reasonable. The Methods say the weights start random, and the scale (output SD 0.1 of the target) is not given anywhere. The zero start gives 17.90% (reproduced), the main small start 18.01%, and a large start 24.57% (partially reproduced) (v1 cell 19).
- **s5-shuffle-diag-cortical** (`assumed: true`): the assumption is stated and reasonable. The outcome is weak, as in round 1:
  - The pass rests on test (ii) alone, in one condition (reading a).
  - Test (i) fails for I_diag in that same condition under all three truths (cell 43).
  - It is "reproduced" only because the criterion accepts (i) **or** (ii).
- **fig1b-decoder-underestimates** is not marked `assumed`, but it should be.
  - Its 90% crossing moves from T/N = 20.55 (zero start) to 21.26 (small start) to 30.61 (large start) (model cell 8). That passes right through the tolerance band of 22.5–27.5.
  - So "partially reproduced" holds for the three starts that were run, but a start scale between 0.1 and 1 could give "reproduced". The outcome rests on the assumed scale.
- **Other decoder claims** (fig2a-bc-better-all-t, fig4, fig5, s4, fig6-asymptote-between-bounds, fig6-decoder-gap-all-conditions, fig6-bc-50-150-trials, s7): each keeps its outcome under all three starts. The assumption is listed as a deviation, and leaving them unflagged is acceptable.
- **fig2a-relative-error-250**: the outcome does not depend on the start, because the BC error is 12.14% whichever start is used.
- **Seed sensitivity** is flagged correctly for fig6-bc-100-trials-7deg and fig5-idiag.

## 2. Sentences the printed outputs do not support

**s7-other-decoders, attempt record (`measured` and `notes`).** None of the timing numbers match the re-executed other_decoders.ipynb.
- The record gives `measured` [1.22, 1.97] and says: "10^1.83 (early stopping), 10^1.97 (variational Bayes) and 10^1.22 (ridge) … the five seeds give 1.22 to 1.98 … Timed in one process alone … 1.78, 1.96 and 1.26 … these Python ports span 1.22 to 1.97."
- Cell 9 prints es 1.86, vb 2.03 and rd 1.36, and the seeds give 1.36–2.03.
- Cell 7 (one process alone) prints 1.90, 2.02 and 1.46.
- The outcome is unaffected, but the record must be updated to these outputs. The round-1 response is consistent with them.

**other_decoders cell 11 (Summary):** "run time ratios between one and two orders of magnitude". Variational Bayes is at 2.03 (cell 9). Cell 10's "between 1.1 and 2.1" is correct.

**s5 notes in the record:** "BC I_diag 32.38 at T = 150 against 11.49 at 900, a T near N where Eq 29 is unstable".
- T = 150 is about 3N, not near N.
- The instability is visible in the outputs (T = 75 mean −87.96 in v1 cell 17; BC MSE 33,050 at T = 150 in cell 43), but "near N" is not accurate.

**Finding 9 (methods_unavailable):** "with any of these truths the direct estimator does not have the lower MSE at every T >= 150 in most conditions".
- With the BC value as truth, it has the lower MSE in 2 of 4 conditions (cell 43). That is half, not "most" failing.
- The rest of the sentence is supported ("within 10% … by T = 150 in three of four").

**Findings 7 and 8 (code_mismatch):** no printed output shows what they state.
- Finding 7 says Pcorrect2FI.m takes radians. Cell 5 does not print Pcorrect2FI.m.
- Finding 8 says the S5 figure section of the V1 script plots the I_shuffle variables. Cell 5 does not print that section.
- Neither finding names a cell. They are not critical, so this is a documentation gap only.

All other "**Result:**" conclusions match their cells' outputs: v1 cells 20, 23, 26, 29, 32, 35, 38, 41, 44, 45 and model cells 9, 12, 15, 18, 21, 24, 27, 30. So do:
- the two Summary sections, v1 cells 46–47 and model cell 33;
- the entry README (outcome table, data notes, list of checks);
- the remaining attempt-record notes.

**Round-1 reasons in `verifications`:** they state my points accurately and in my own terms. Two small omissions:
- fig4-ishuffle and fig5-idiag do not carry my Problem 1 remark that the decoder figures could shift with a random start.
- Both claims were nevertheless rerun under all three starts.

## 3. Round-1 points

**Resolved**
- **P1, random start.** The main runs now start from random weights, and the zero and large starts run for every decoder claim. Cell 5 prints the code lines, which confirm `w=zeros`, the step size 1/(10 λmax), `maxiters`, NR/NP/NT, the stopping rule and that the V1 script loads V1data.
- **P2, I_diag training value.** `diag_tr` is now the shuffle-trained weights read out on the original training trials (fisherinfo.py:279).
- **P3, fig7c testable part.** The failing silent-trial share is now recorded (v1 cell 45, summary and notes).
- **P4, seed fragility.** It is flagged, and the SE of the mean is printed (cell 22: 4.03 and 2.96).
- **P5, all-trial truth.** The variant with the all-trial truth is printed (model cell 17).
- **P6, gap range.** The mean-of-100 range is printed (cell 28).
- **P7, timing.** A one-process timing was added, but see §2 on the stale record numbers.
- **C, code fidelity and FI2Pcorrect.m.** Both are covered by cell 5.

**Remaining, and bearing on a conclusion**
- **Start scale (from P1).** fig1b's outcome depends on an unspecified start scale (crossing 20.55 → 30.61 across the band), and it is not marked `assumed` (§1). fig6-decoder-gap-7deg likewise rests on a small start; that one is stated.
- **P8, simulations not run.** Reading (b), simulating the model, was declined. This affects:
  - fig2bcd-population-size and s2-ishuffle-population-size, now blocked;
  - fig7ab-low-counts-model, now partially reproduced (g = 1 untested).

  The claims file allows that reading. The reasons given are an unclear LogNormal parameter and time. The first is a fair limit on fidelity; the second is not a methodological reason.
- **s5 rests on one test in one condition.** It passes on test (ii) in one condition only, and the I_diag MSE comparison, test (i), fails there. The criterion allows this, but "direct estimator more reliable" is not supported for I_diag on V1.
- **s7 record numbers** are stale (§2). This does not change the outcome.

## 4. Critical findings

No finding in `findings` is rated `critical`. Of the nine findings:
- 1 and 2 are `major` (data_missing);
- 3, 4 and 5 are `minor`;
- 6 to 9 have no severity.

I agree none qualifies as critical:
- The 51 units (cell 10) and the silent-trial excess (cell 14) are evident from the values.
- Nothing in the outputs shows mislabelled or merged data. The label-shuffle check gives BC 8–146 rad^-2 against about 0 with labels shuffled (cell 8), and there are no duplicate conditions or units (cell 6).
