# Verifier report, round 2: coen-cagli-2015-01 (doi:10.1038/nn.4128, CRCNS pvc-8)

The claims file has 25 claims and the attempt record 25 outcomes.

The main problem in this round is that many of the model-dependent numbers in the conclusions, the Summary, the README and the record do not match the notebook's printed outputs. Nearly every mismatch matches what round 1 printed (122, 205, 0.512 with median −0.049, selection (b) 10, supp-table1 PQ p = 0.79). So the text appears to have been written from a different run than the notebook I was given. The README's run time points the same way: it says about 55 minutes, but cell 95 prints 1562 s (26 min), the README's own figure for the first run. None of these mismatches changes an outcome.

## 1. Outcomes

I agree with all 25 stated outcomes:
- **Reproduced:** fig1-mean-mr, sel-126-modulated, supp-fig3-random-gating, supp-fig6-phase-insensitive.
- **Partially reproduced:** fig1b-grating-correlation, fig1c-nmr, fig1c-significant-weaker, fig2-standard-model, fig7d-same-image-across-neurons, supp-fig2a-probabilities-bimodal, supp-modeling-heuristic.
- **Not reproduced:** fig3a-surround-drive, fig6a-homogeneous-more-suppressive, fig6b-per-neuron, homogeneity-beats-drive, fig3b-drive-within-class, fig5b-flexible-better, fig5b-balanced-tertile, fig7e-per-image, supp-table1-robustness, supp-fig1-center-model.
- **Blocked:** fig7c-example-image (other); supp-fig7-grating-filters, supp-fig2c-continuous-gating and supp-fig5-noise-and-scrambling (data missing).

**Outcomes marked `assumed: true`.** Each assumption is stated in the deviations and is reasonable:
- **fig1-mean-mr:** the spontaneous rate is pooled over all blanks. This is reasonable, since Figure 1a shows one spontaneous line per neuron. With the per-image rate the best value is 0.689, just outside (cell 20).
- **fig2-standard-model:** prediction quality is pooled over held-out pairs. This is reasonable, because the per-pair means reach −9.8e25 (cell 45). The Methods' oracle ("error is due exclusively to the fact that the observed mean is estimated from a finite number of trials") reads most naturally as the sampling-error oracle, reading (d). That is the reading that gives 0.474 (cell 45), so the main reading's 0.429 understates the case for this claim. Partially reproduced is still right: the 147-neuron subset is outside 126 ± 12.6, and the in-tolerance 122-neuron subset gives 0.22 to 0.35.
- **supp-fig2a-probabilities-bimodal:** the outcome depends on which subset is used. It is stated, and partially reproduced is fair (cell 88).
- **supp-modeling-heuristic:** the range of the energy grid is assumed. It is stated. The linear grid's 0.985 adds little, because 80.5% of its points are homogeneous (cell 91). The main log grid's 0.855 is the fair measure, so partially reproduced is right.

**Assumptions that are not marked:**
- **sel-126-modulated** should be marked. Under the spontaneous SD, the only in-tolerance count (137, cell 40) comes from a per-pair reading that the record itself calls unstable. The clean hit is the response-SD likelihood ratio test, 122 (cell 40).
- **Every homogeneity outcome** rests on the deposited P_HOMOG with the large image's probability above 0.5 being the paper's gate. These are fig6a, fig6b, homogeneity-beats-drive, fig3b, fig5b-flexible-better, fig5b-balanced-tertile, fig7d, fig7e and supp-table1. The deviations state the assumption, but these outcomes are not marked `assumed`; I would mark them.

## 2. Text against the printed outputs

Unless noted otherwise, each item below gives the text's number with the printed output in brackets.

**Throughout:** the "121-neuron response-SD selection" appears in cells 50, 56, 62, 65, 68, 71, 74, 80, 83, 86 and 89, in the Summary, and in the record's notes and responses. The printed selection has 122 neurons (cells 40, 43, 45, 52, 58, 64, 82; 119 after failed fits in cells 49 and 88). The Summary's and README's "121 to 138" should read 122 to 138.

**Conclusion cells:**

| Cell | Text | Printed |
|---|---|---|
| 41 | spontaneous SD: fitted error 199; cross-validation 107 to 175 | 205; 107 to 179 (cell 40) |
| 41 | response SD: 121, 172 and 87 to 160 | 122, 169 and 90 to 153 |
| 41 | "130 to 138 (response SD, several cross-validated readings)" | 132 and 135 (138 is the centre-model variant) |
| 47 | per-pair hit "0.515 … median -0.059" | 0.512, median −0.049 (cell 45) |
| 47 | "0.475 and 0.462 (selection a, 156)" | selection a has 154 neurons and gives 0.457 and 0.456, outside the tolerance |
| 47 | "0.467 (selection of 137)" | 0.472 and 0.459 |
| 47 | "Every response-SD selection gives 0.18 to 0.41" | 0.170 to 0.399 |
| 47 | the warm start "raises … by 0.004 to 0.005 … at most 0.08", so 0.474 becomes "about 0.469" | +0.0007 to +0.0011 for the standard model, largest difference 0.016 (cell 46), so about 0.473 |
| 50 | "-55% to +9.0%" | −54.1% to +9.2% (cell 49) |
| 53 | "one-SD p from 0.0000 to 0.0123" | up to 0.0149 (cell 52) |
| 56 | "0.720 against 0.697" | 0.719 (cell 55) |
| 59 | "4 to 9 neurons" | 4 to 10; selection (b) gives 10 (cell 58) |
| 62 | "at most +5.3% against +9.3%, the script's rule" | +5.6% against +8.2%, selection b, script's rule (cell 61) |
| 65 | "0.683 against 0.732 (p = 0.0001)" | 0.682 against 0.731, p = 0.0000 (cell 64) |
| 68 | "-4.6%" | −4.5% (cell 67) |
| 68 | "-0.2%, -1.5% and +11.8% (p = 0.46, 0.63 and 0.019)" | +0.2%, −1.2% and +11.8% (p = 0.454, 0.602 and 0.019) |
| 71 | "1.333 against 1.405 (p = 0.053)" | 1.332 against 1.405, p = 0.0471 (cell 70) |
| 71 | "1.367 against 1.385" | 1.364 |
| 80 | "0.379 against 0.383, p = 0.82" | standard 0.382, p = 0.7897 (cell 79) |
| 80 | response-SD full population "p 0.54, 0.99 and 0.089" | 0.49, 0.99 and 0.089 |
| 80 | response-SD halves "0.30, 0.69, 0.82 and 0.35, 0.87, 0.029" | 0.28, 0.70, 0.89 and 0.35, 0.87, 0.084 |
| 83 | variant 1 "p = 0.069" | 0.0759 (cell 82) |
| 83 | centre model under the response-SD selection "0.309" | 0.310 (cell 82) |
| 86 | "0.345 to 0.398" | 0.346 to 0.398 (cell 85) |
| 89 | "0.360 against 0.343, p = 0.0002" | 0.360 against 0.344, p = 0.0006 (cell 88) |

**Summary (cell 96):**
- "121 to 138" (see above).
- fig2 "0.462 to 0.475 with the sampling oracle": the printed values are 0.456 to 0.474 (cell 45).
- "lowers prediction quality by 0.001 to 0.005": the printed values are 0.0007 to 0.0014 (cell 46).

**README:**
- "121 to 138" (see above).
- "about 55 minutes": cell 95 prints 1562 s.
- The rest is supported, including "under 0.01 on average" for the warm start.

**Record notes.** The record repeats the cell 41, 47, 53, 62, 68, 80 and 83 numbers above (it lists the cell 62 range as −5.3% to +5.1%). It also has these:
- **sel-126-modulated:** "122 is now 121, 205 is 199". Cell 40 prints 122 and 205.
- **fig2-standard-model:** "lowers … by 0.003 to 0.005 (at most 0.08)", with 0.474 becoming about 0.469 (cell 46 prints 0.0007 to 0.0011, at most 0.016, so about 0.473).
- **fig3a-surround-drive:** "strong 0.646 to 0.681, weak 0.690 to 0.735". The printed ranges are 0.646 to 0.686 and 0.689 to 0.740.
- **fig6b-per-neuron:** "selection (b) 9 (44%)". Cell 58 prints 10 (50%).
- **fig5b-balanced-tertile:** selection (b) "-5.9%, -3.5% and +7.4%". Cell 67 prints −6.4%, −3.0% and +7.0%.
- **fig7d-same-image-across-neurons:**
  - selection (b) "1.346 against 1.491 (120 images, p = 0.0003)": cell 70 prints 1.340 against 1.474, p = 0.0011.
  - the response-SD selection "p = 0.053": cell 70 prints 0.047.
  - the size-set gratings "0.665 to 0.779, p 0.014 to 0.90": cell 70 prints 0.673 to 0.779, p 0.025 to 0.90.
- **fig7e-per-image:** selection (b) "9 of 48, 44%". Cell 73 prints 9 of 38, 56%.
- **supp-fig1-center-model:** selection (b) "0.384". Cell 82 prints 0.383.
- **supp-fig2a-probabilities-bimodal:** "p = 0.0002". Cell 88 prints 0.0006.
- **Responses to round 1:** "On this runner … 121", "selection (b) gives 9" and "full-population PQ p is 0.82" are contradicted by cells 40, 58 and 79.

The remaining sentences, including all fig1 conclusions, the seed ranges in cell 94, fig6a, fig3b and the heuristic, are supported. The finding-phomog-nan finding cites the AUC of 0.988 and the 85% SEM agreement, but those are in cell 18, not in its tagged cell 14.

**My round-1 reasons in the record.** They are mostly my round-1 table text with problem text appended, so they are in my words. Two gaps:
- Problem 5 (the homogeneity share, which affects a conclusion) appears in no reason.
- Problem 4 is attached only to fig3b and fig5b-balanced-tertile. It also applied to fig7d, fig7e, supp-table1 and supp-fig1/2a/3.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Image set | Resolved as far as the data allow. The per-image spontaneous rate, 1 SEM and non-NaN readings are run (cells 18, 20, 23, 26). None gives 207 neurons. The question is passed to a reader. |
| 2. Per-pair prediction quality | Resolved. The per-pair hit is no longer counted, and the pooled reading is marked assumed. |
| 3. Warm start | Resolved. Cell 46 shows a bias of about 0.001, too small to matter. The text misstates its size (section 2). |
| 4. Subset | Resolved. The 122-neuron subset is run downstream. One outcome changed: supp-fig2a is now partially reproduced. |
| 5. Homogeneity share | Resolved as a finding. Cell 38 shows 88.7% homogeneous over all non-NaN pairs, 86.8% to 91.1% by animal, so the share comes from the files, not the selection. |
| 6–8 | Stated; none affects a conclusion. |
| 9. supp-modeling-heuristic | Resolved: tested in cells 90 to 92. |

**What remains that bears on a conclusion:**
- **The text–output mismatch in section 2.** The numbers need regenerating from the run that is submitted.
- **Whether P_HOMOG is the paper's gate.** This is open, passed to the authors, and decides every homogeneity outcome.
- **Model soundness is still not checked.** The centre model scores 0.397 against the standard model's 0.428 (cell 82), so the surround adds little. The fitted γ is never printed. This bears on fig2, fig5b and supp-fig1.

## 4. Critical findings

No finding in the record is rated `critical`.

Finding 1 (the size-grating order in sessions 01 to 07) comes closest: anyone parsing with the data set's script gets wrong size and orientation labels without warning. Cell 10 shows it: 8 of 224 positions match, and the sessions agree once reordered. Because the stored images do reveal the true order, `major` is defensible, and I would keep it.
