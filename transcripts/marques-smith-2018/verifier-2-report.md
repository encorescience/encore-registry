**Verifier report, round 2: Marques-Smith et al. 2018 (doi:10.1101/370080) on CRCNS spe-1**

The claims file has 25 claims and the attempt record has 25 outcomes: 14 reproduced, 4 partially reproduced, 6 not reproduced and 1 blocked. Two outcomes are marked `assumed: true`. Cell indices below refer to the current notebooks: M is the main notebook and I is the inclusion notebook.

## 1. Outcomes

I agree with all 25 stated outcomes. Three need comment:

- **inclusion-21-of-43, reproduced.** I now agree. In round 1 I rated it partially reproduced. The criterion accepts any reading under which all four counts fall within tolerance. The counts of 16 and 2 are now computed from the data (I-9: computed set equals the table's 16, c8 at 9.8 µV, c32 at 7.0 µV). Under reading (b) the count of 4 is taken from the figure, so it is still not tested. The notes and the conclusion say so.
- **fig6-spikes-retained, not reproduced.** I now agree. The criterion's main reading gives 53.6% (M-58), the criterion defines no partial outcome, and the reader has kept that main reading.
- **interneurons-lower-amplitude, reproduced.** I agree. The criterion takes amplitudes "as in the header", meaning the computed PSTA. That gives an interneuron median of 13.0 µV, within 12.7 ± 1.27 (M-34).

Assumptions (`assumed: true`):

- **distance-major-factor.** The assumption is stated, and it is the claims file's own: it fixes the Spearman test itself and marks it as an assumption. It is reasonable to leave this to the reader's question.
- **predicted-channel-accuracy.** The assumption is stated, and I accept it with a caveat. The criterion makes the formula the main reading and the table's `chan_predicted` a variant. The attempt reverses that. The reversal is justified: the targeted depth is not in the table, and no reconstruction reproduces `chan_predicted` (M-46: within one channel in 17 of 43 cells at best). The reconstructed readings give 11, 8 and 3 of 21, so the "reproduced" outcome rests entirely on the authors' own values.

**Misreading in the claims file (reported, not corrected):** the predicted-channel criterion says the targeted depth is "in Data_Summary.xlsx". It is not; see the column list in M-1.

## 2. Sentences the outputs do not support

- **Finding 1, the README ("`cXX_extracellular_spikes.npy` is offset from the patch spike times by an undocumented constant") and the M-85 Summary ("is described as the patch spike times in probe samples but is shifted from them by a constant").** The notebook's own outputs explain the offset:
  - For every one of the 21 cells, `code_minus_ex` in M-8 equals minus the PSTA trough time on the highest channel in M-22, in samples. Examples: c2 −14 against +0.47 ms; c27 and c42 15 against −0.50 ms; c12 0 against 0.00 ms; c24 12 against −0.40 ms.
  - So the file holds the times of the extracellular negative peaks.
  - The data description's first file listing says exactly that: "corresponding to the peak of extracellular spikes in the channel closest to patched cell's soma".
  - The offset is therefore documented and is not a data defect. Only the second, looser description is ambiguous.
- **M-32 and the interneurons-5-of-21 notes: "the closest pyramidal cells are c14, c15, c24, c27 and c42 (half-width 0.300 ms)".** In M-31, several pyramidal cells have half-widths below 0.3 ms: c28 and c46 at 0.200, c37 at 0.233, and c26, c44 and c45 at 0.267. These cells are separated from the interneurons only by trough-to-peak. The sentence holds only as "closest from above on half-width".
- **fig6c-amplitude-decline notes: "The same holds in the three variants (… others at most 6 of one sign)".** In M-67, under code/mean, symmetry has 2 negative slopes, so 7 of 9 share one sign (p = 0.180). The outcome is unchanged, because the bound is 8.
- **README: "residuals within 3 probe samples".** M-8 shows −3.12 (c42) and 3.12 (c22), and I-6 shows −3.03 (c23). The M-85 Summary's "within 3.2" is correct.
- **README run times: "about 40 minutes" and "about 37 minutes".** The notebooks print 52.0 min (M-86) and 44.9 min (I-12).
- **Finding 5 ("on PSTAs … averaged over the first 270 s (an earlier run of this attempt) it failed").** No current output shows this failure; M-31 shows the function running on all 21 cells.

Every other conclusion sentence, the Summary sections and the record's notes match the printed numbers.

The record states my round-1 reasons faithfully. Each reason is my table entry, with the relevant B or C points paraphrased accurately.

## 3. Round-1 points

**Resolved:**
- 1 (partial reads): all 21 cells are read in full; c44 is at 175 and c22 at 17.2 µV.
- 2 (the 16 cells came from the table): they are now computed. The count of 4 is untestable, and the record says so.
- 3 (sessions): now flagged, with a question to the reader.
- 5 (fallback): no longer used.
- 6: the truncation variant is shown, with the same outcomes.
- 7, 8 and 9: fixed or shown.
- 11: stated.

**Remaining, bearing on a conclusion:**
- **Point 4 (predicted-channel-accuracy).** The outcome now rests on the authors' `chan_predicted`, not on the criterion's main reading. Every reconstruction of the formula gives 3 to 11 of 21.
- **Point 12 (distance-major-factor) and point 3 (sessions-classified).** Both depend on the reader's answers to the open questions.

**Remaining, not bearing on a conclusion:**
- **Point 10.** c21's margin is still one sample.
- **New, unstated deviation.** The header makes the Methods' 100 Hz patch spikes the main reading. All PSTAs, detection ratios and spike features instead use `cXX_wc_spike_samples.npy`, which is the code's 167 Hz filter. The record does not state this deviation. Rescaling by the printed counts in M-8 (for example c24: 2,690 against 2,378 spikes gives about 0.73, still above 0.5; c37 gives about 0.94) changes no fig5 outcome.

## 4. Critical findings

No finding in the attempt record is rated `critical`.

Finding 1 is rated `minor`. As shown in section 2, the outputs explain it (M-8 against M-22) and the data description documents it. I would withdraw it, or recast it as a note that the descriptor's two descriptions of the file differ.
