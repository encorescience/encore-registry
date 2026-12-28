**Verifier report, round 2: Sedlinska et al. (2023), OSF:73huk (attempt sedlinska-2023-01)**

The claims file has 17 claims, and the attempt record has 17 outcomes: 13 reproduced, 2 partially reproduced, 1 not reproduced, 1 blocked. My round-1 header was wrong when it said 16 claims and 10/3/1/1. My round-1 table has 17 rows and gives the same split as the record, and the record took its reasons from that table.

### 1. Outcomes

I agree with all 17 outcomes.

- **Claims without assumptions:** sample-exclusions (partially reproduced), blinding (blocked, data_missing), the two ratings claims, the three PPI claims and the four accuracy claims. Each matches the criterion and the printed values (behaviour_eeg cells 6, 9, 13, 15, 18, 19, 22, 25, 28, 31, 34).
- **Claims marked `assumed: true`:** every assumption is stated in `deviations`.
  - **eeg-theta-null** (reproduced). The EEG pipeline is stated as an assumption. Nothing reaches significance under any baseline reading or on the deposited values (cell 46), so the outcome does not depend on the assumption.
  - **model-pi** (not reproduced). It gets at most 1 of 4 under every reading, seed and hierarchy (model cell 8; blockdev cell 5). This is reasonable.
  - **model-go-bias** (partially reproduced). It gets 2 of 4 in the main reading and 3 of 4 under logit (model cell 11). Agreed. With participant-by-block deviations it drops to 1 of 4, and the notes say so.
  - **model-learning-rate** (reproduced). Agreed, because the criterion allows "under one reading". It is fragile: 3 of 3 appears only with the go-cost in r and without block deviations. The main reading, the logit reading, the −0.5/0.5 readings and all three block-deviation fits give 2 of 3. The record says so.
  - **model-temperature** (reproduced). The main reading gets 4 of 4 and is within tolerance across all seeds (model cell 17). Agreed. It rests on the hierarchy without block deviations and on r without the go-cost, as stated.
  - **pi-theta-mixed-model** (reproduced). All eight criterion readings meet both parts (model cell 21). Agreed. It rests on this attempt's pi from an unvalidated fit, as stated.
- **The hierarchy assumption is reasonable as a reading of the authors' model, but only weakly supported.**
  - For it: the deposited change in pi has an SD of 0.004 to 0.009 within each group (model cell 6).
  - Against it: in the block-deviation fits the participant-by-block SDs are as large as the participant-intercept SDs (pi 1.83 against 1.91, b 1.10 against 1.34; blockdev cell 3). So the model without deviations is a poor description of the data, and its HD-tDCS HDIs are probably too narrow. Its pi also correlates only 0.164 with the deposited pi, so it is not shown to be the authors' model.
  - Read model-go-bias, model-learning-rate and model-temperature as "reproduced under the authors' apparent hierarchy", not as robust results. The record and the model Summary say this.

### 2. Statements against the printed outputs

Almost every sentence checks. These are the exceptions:

- **README:** "61 minutes in the author's last run". Model cell 23 prints 62.2 min.
- **README:** "cue codes follow EEG_triggers.xlsx". No cell prints the workbook or compares against it. Cell 40 prints only the codes found, and the mapping is in a comment in `gonogo.py`.
- **Finding 2** (attempt record): "The EDF exports also carry a 0.1 Hz high-pass that the .easy files do not". The named cell, `finding-edf-truncated` (behaviour_eeg cell 38), prints only file sizes and durations. No output shows the filter.
- **Finding 4** names output `claim:sample-exclusions` (cell 6). The 93 of 160 epochs it cites are printed in cell 44, which has no tag.
- **Model Summary** (model cell 24): "its pi block 3 change in the sham group is the deposited one". The fit gives −0.369 against the deposited −0.386 (cell 6), and the fit's block 3 coefficient is −0.326 with an HDI that includes zero (cell 8). "Close to" is supported; "is" is not.
- **Wording that overstates slightly:**
  - Behaviour_eeg cell 20 says the GG df "are the table's (1.76 and 1.73 against 97.07 and 95.16)". The table prints 1.77 and 97.08; the difference is rounding.
  - The eeg-theta-null notes say "every number of the paper comes out" on the deposited values. The d CI there is [−0.224, 0.818] against the paper's [−0.206, 0.82] (cell 46).
  - The README says the raw files give the RBI/PBS tables "exactly". The largest difference is 5e-07 (cell 3).
- **Participant 1 having only EDF files** (behaviour_eeg Summary, finding 3) is not printed by participant. Cell 40 shows only "edf: 2".

All other figures in the "**Result:**" cells, both Summaries and the notes match the outputs. I checked in particular:
- the p ranges 0.0013 to 0.0046, 0.007 to 0.036 and 0.019 to 0.038, and Block × theta p = 0.044 (model cell 21);
- the Satterthwaite df 53.03 and 49.06;
- the block-deviation figures (blockdev cells 3, 5, 7);
- R-hat at most 1.028 with no divergences (model cell 4);
- 678 of 17,600 epochs dropped, and the 992.8 ms lag (cells 40 and 42);
- the Supplementary Table 1 sums of squares and the Supplementary Table 4 values, against the paper.

**My round-1 reasons in the record:** they are restated faithfully, close to my own words, and placed against the right claims: problems 1, 2, 4, 5, 6, 7, 8 and 3. Problem 3's point that the matching verdict depended entirely on the deposited pi and theta is carried by "Reproduced on deposited inputs only". The record does not reproduce the "could not check" items from my section C, which were not tied to individual claims.

### 3. Round-1 points

**Resolved:**
- **2:** the readings are now crossed. Logit with the go-cost gives 2 of 4 for go-bias and 3 of 3 for learning rate.
- **3:** the mixed model now uses this attempt's MFtheta under both criterion readings, with Satterthwaite df.
- **5:** the EEG markers are shown to be locked to the trial (constant 992.8 ms lag, SD at most 3.5 ms).
- **6:** the sampling frame is printed from the task-file README, and participant 27's kept epochs are computed.
- **7:** the −0.5/0.5 coding is refitted.
- **C, section 2.6:** printed in full. It gives no priors, transforms or hierarchy.
- **1:** run, in model_blockdev.ipynb. What it showed is listed below.
- **4 and 8:** passed to the questions file. Neither affects an outcome.

**What remains that bears on a conclusion:**
- **(a) Hierarchy.** With participant-by-block deviations, go-bias would be not reproduced and temperature partially reproduced, and learning rate would lose its HD-tDCS effect. The three outcomes rest on the hierarchy without deviations. That assumption is stated and has indirect support, but the data favour the deviations (section 1).
- **(b) Unvalidated fit.** This attempt's pi correlates 0.09 to 0.16 with the deposited pi. Every model outcome, and the pi input to pi-theta-mixed-model, comes from a fit not shown to be the authors'.
- **(c) Theta in pi-theta-mixed-model.** The "no theta term" part depends on the inputs. The deposited pi with this attempt's theta gives a theta term with p < 0.05 in 3 of 4 combinations, and the deposited pi and theta with treatment coding give p = 0.044. The criterion's readings do not include the conflict theta the authors evidently used; that is a gap in the claims file rather than a misreading. It is stated as a finding.
- **Still unchecked:** the helper functions on synthetic inputs. My environment still has no numpy.

**Claims-file misreading still standing:** the accuracy d values (round-1 point 4). The paper's ds come out only when repeated measures are stacked as separate observations, while the criterion defines one value per participant. This does not change any outcome.

### 4. Critical findings

No finding in the attempt record is rated `critical`. The six data findings (numbers 1 to 6) are all `minor`, and I agree with those ratings:
- **Finding 1 (missing blinding guesses):** the data are absent, which is evident.
- **Finding 2 (EDF exports 942 s long):** evident from the file sizes and durations, and the cue markers are kept in the example shown.
- **Finding 3 (participant 1 has only EDF files):** easy to work around.
- **Finding 4 (participant 27's files deposited):** the files are present, and the analysed tables already leave the participant out.
- **Finding 5 (three recordings with missing cues):** visible from the marker counts.
- **Finding 6 (misnamed columns):** wrong labels that the README documents.

Numbers 7 to 12 are about the paper and carry no severity.

**Possible missing finding:** the task file's `time` column is not the cue time. Its intervals differ from the EEG cue intervals by a median of 239 ms and up to 480 ms (cell 42). No README entry is printed that says what the column records. It appears only in the Summary, and would be a `minor` finding.
