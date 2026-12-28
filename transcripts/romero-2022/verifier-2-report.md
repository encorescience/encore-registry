# Verifier report, round 2: romero-2022-01

Cell numbers are zero-based positions in the notebook. I worked from the printed outputs and re-ran nothing.

## 1. Outcomes and assumptions

The claims file has 30 claims. The attempt record has 4 `not_reproduced` and 26 `blocked` (25 `other`, 1 `data_missing`). I agree with all 30.

| Claim | Agree | Assumption |
|---|---|---|
| stms-responsive-neurons | Yes. Monkey A gives 15 to 22 of 35 and needs at least 31.5 (cell 31). | None needed, as all twelve readings agree. |
| fig2a-immediate-reduction-recovery | Yes, marginally. At 60 min z = 2.04, p = 0.042 (cell 21). | `assumed: true` is right. It is stated and reasonable: net response in 0 to 40 ms is the claims file's best supported reading, and it fails under all three alignments. |
| fig2b-delayed-reduction-hyperexcitability | Yes. At 40 min p = 0.223 in the adopted reading (cell 25). | `assumed: true` is right. It is stated and reasonable, but the evidence against it is understated (see below). |
| figs4-effect-similar-in-both-monkeys | Yes. The largest reduction is 51.2%, and none of 168 combinations is within tolerance (cells 34, 35). | Not flagged. That is acceptable, but one printed variant is within tolerance and the record does not say so (section 2, item 3). |
| fig3b-waveform-stable | Yes, `data_missing`. | None. |
| The other 25 blocked claims | Yes, `other`. This is a limit of the run, and the record says so. | None. |

**The fig2b assumption.**
- The author defends the 12 ms alignment partly because the printed z values are nearest under it.
- By the same measure, epochs counted per file with the unsubtracted response fit best of all 72 combinations: distance 1.66, against 2.71 for the adopted one (cell 26). That combination gives "partially reproduced".
- The paper's 40 min test implies about 40 trials (cell 19). Per-file epochs give 41, and the adopted epochs give 43.
- The outcome still stands. The net response is the best supported reading, and it fails at 40 min under every alignment and every way of cutting epochs. The record should state this evidence.

I found no misreading of the paper in the claims file that changes a tested claim.

## 2. Sentences the outputs do not support

The numbers in the "**Result:" conclusions and in the outcome notes match the outputs. The exceptions are below.

1. **Condition code finding (finding 8).** "so the README's own test, condition == 1, selects no trial."
   - This is wrong. The README defines `condition = d.trial(i).dsp_data.Condition+1` (cells 3, 16), and the files hold codes 0 and 2 (cells 5, 16).
   - By that definition, `condition == 1` selects the 36,038 no-stimulation trials, not none. A user following the README would analyse the wrong trial type.
2. **Unqualified dependence of Figure 2A.** README: "Figure 2A's is reproduced if the baseline is not subtracted from the response." Summary (cell 48): "Figure 2A's is reproduced if the baseline is not subtracted".
   - This holds in only one of the six unsubtracted readings: 12 ms alignment, 0 to 40 ms (cell 21). The other five give three "partially" and two "not reproduced".
   - The Figure 2B sentences in the README and cell 48, and "Epochs per file with a response not net of baseline would make the claim partially reproduced" in the record, also omit the 12 ms alignment they need (cell 26).
   - The net response in 12 to 40 ms also gives "partially" with epochs per file. Missing subtraction is therefore not the only route.
3. **figs4, omission.** The record and cell 36 give 31.6% for the 32 neurons with every epoch, without saying that this is within 26.1 to 31.9% (cell 34).
   - Cell 36 also says "no reading puts it within 26.1 to 31.9%". That is true only for the 34-neuron set.
   - The outcome need not change, as this is one non-adopted reading in a subset.
4. **README:** "A run with every file staged can test them, with the same notebook."
   - Not supported. No cell tests fig3a, no blocked claim has verdict code, and the normalised response that fig8 needs is not computed (cell 46 prints unnormalised rates).
5. **README, checks made:** "file clocks against the times in the file names." No cell prints this comparison. Cell 17 prints only the two clock restarts.
6. **Clock restart finding (finding 10).** "The clock restarts within two of monkey A's recordings in the hour after cTBS".
   - For 21_03_18 the restart falls between the pre-cTBS file and the first post-cTBS file (cell 17), not within the hour after cTBS.
7. **Missing epochs finding (finding 4).** "has 23 min of recording after cTBS" is not printed. Cell 13 prints trial counts only. The "about 27" min can be derived from cells 14 and 17.
8. **Pulse time finding (finding 11).** "spikes are absent from about 4 ms before to 7 ms after light onset, apart from a few near 4 ms".
   - The empty bins are -3 to 3 ms and 6 ms (cell 7). The 4 ms bin holds 11 spikes in 807 trials, about 13.6 spikes/s, which equals the rate before the pulse (13.1).
9. **"Using every trial with a light onset does not change the outcome"** (fig2a, fig2b). This is true but empty, because 0 trials were added for both neurons (cells 22, 26).

**My round-1 reasons in the record.** They are stated faithfully, with one omission. The fig2b reason leaves out my evidence that the paper's 40 min test had about 40 trials against 43 here, which is why I doubted the epochs.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 incomplete staging | Not resolved, and disclosed. 126 files are still missing. |
| B2 alignment conflict | Resolved. It is discussed, and the artifact-onset alignment and 12 to 40 ms after the adopted pulse were run. |
| B3 epoch boundaries | Resolved as analysis. The trial-count and distance evidence is printed but not discussed. |
| B4 short pre-cTBS files | Resolved. |
| B5 "cannot change the outcome" | Resolved for the missing neuron. The 32-neuron result still needs its "within tolerance" label. |
| B6 fig2a identification | Resolved by disclosure. |
| B7 fig2b nearest match | Resolved. |
| B8 recording used twice | Disclosed as a finding, but not linked to fig2a (see below). |
| B9 one baseline reading | Resolved. |
| Section C requests | Alignment, epochs, README text, missing neuron and all-trials checks are done. The pooled claims remain. |

**What remains that bears on a conclusion:**
- **Staging.** It blocks 25 claims, and the rate part of fig3b.
- **fig2b.** The best-fitting combination gives "partially reproduced". The record should say so beside the assumption.
- **fig2a.** Its pre-cTBS file, `10_04_18_17h18`, is the same file listed as a post-cTBS recording of the 16h11 neuron (cell 14). Its "pre" level may therefore follow an earlier cTBS. The fig2a notes and conclusion do not mention this, and they should.
- **figs4.** State that the 31.6% is within tolerance.

## 4. Critical findings

No finding is rated `critical`, so there is none to check. No finding gives `versions` or `fixed_in`.

I would not raise any finding to `critical`:
- **Finding 3, file listed for two neurons.** `major` is right. The same file name appears in both README lists, so the problem is visible.
- **Finding 8, condition code.** After correction I would rate it `major` rather than `minor`. Following the README literally swaps the trial type, though the stimulator type field (`none` or `lighton`) reveals it.
