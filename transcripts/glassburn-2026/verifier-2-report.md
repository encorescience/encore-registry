# Round 2 verification: Glassburn et al. (2026) on DANDI:001510

I counted 46 claims in both files: 31 reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. 15 outcomes have `assumed: true`. Cell numbers are notebook cell indices from 0. I did not open the raw data. Values marked "my calculation" use only the notebook's printed, rounded tables.

## 1. Outcomes and assumptions

I agree with all 46 stated outcomes. Every assumption behind an `assumed: true` outcome is stated in the record.

| Outcome resting on an assumption | Assumption | Judgement |
|---|---|---|
| fig3j-connectivity, fig4g-cross-talk, fig4h-bias, fig5d, fig5e | The authors' own calls | Reasonable. The claims file prefers them. The results under trace calls are given. |
| fig2h-dorsal-medial-sparse | Post hoc model without sex and virus | Reasonable, and openly chosen after seeing the match. One piece of counter-evidence is missing from cell 23 (see 3a). |
| figa2c | Any step from rest, no time limit | Reasonable. No reading reproduces the claim. |
| figa2h, figa4n | "-60 mV" recording is a later one; ANOVA over shared steps | Reasonable. The paper says "and then with baseline current injected". The selection rule has two flaws (3b, 3c); neither changes an outcome. |
| fig3i | Second amplitude is a peak | Reasonable. |
| fig3e | Spike count from rest | Reasonable. |
| figa5c | Onset at 10% of the peak | Reasonable, but the evidence is weaker than stated (3d). |
| figa5e | Four sweeps skipped as wash-in | Reasonable, and openly chosen after seeing the result. |
| fig5-burst-wave-subset | Authors' call; interval from rest | Reasonable. The narrow margin is stated. |
| fig5f | No time limit on rebound | Reasonable. The limits that reverse the outcome are given. |

**Claims file:** I found no misreading of the paper that changes an outcome. Its header prefers post hoc reading (a), but the printed four-scheme P values match reading (b) (cell 12). That is an inference from the data, not a misreading.

## 2. Sentences checked against the outputs

The Summary's counts, outcome table and dataset list agree with the record and the outputs, and so does the README's outcome table. I could not check the README's run time of "about 9 minutes". The sentences below are not supported, or are misleading.

1. **Record, figa4n:** "Over recordings with a measured baseline current (16 and 18 cells) P without that cell is 0.050 and, over the positive steps, 0.048, so not reproduced by that rule."
   - The P values are printed in cell 118, but the description is wrong. Cells 41 and 119 describe the rule the same way.
   - The rule is a current above 5 pA. In cell 43, 74 of the 88 first recordings on channel 1 with a measured current read 7 to 9 pA. On channel 2, 88 of 101 read 0 to 2 pA.
   - This looks like a channel offset, so the rule admits most channel 1 recordings whether or not current was injected.
2. **Record, figa2h:** "One Tac1+ cell without steps of 25 and 50 pA in its recording is left out."
   - This is true only of the file chosen. Cell 43 shows that LG594_2_9f has another recording at -61 mV with steps from -100 to 525 pA. The rule chose a file with only a -100 pA step.
3. **Record, fig3e:** "From -60 mV 119 Hz (9 cells)", also in cell 57.
   - The mean includes a 0 Hz value. For LG545_2_5f the chosen file has only a -150 pA step, while another at -64 mV runs to 600 pA (cell 43).
   - Without that zero the mean is 134 Hz (my calculation), still out of tolerance.
4. **Record, figa2c:** "The Tac1- share is higher by 2 points only under the adopted reading."
   - This can be read as saying that Tac1- is higher only there. From -60 mV it is higher by 33 and 10 points (cell 60). Cell 61 words it correctly.
5. **Cell 58:** "all 13 cells were recorded from rest."
   - Cells 42, 43 and 57 show a readable recording for 12. The 13th file has no usable steps.
6. **Cell 36:** "it is the scheme with 4 mice and manual counts."
   - All four schemes have 4 mice (cell 5), and dorsal NOS+ also uses manual counts.
7. **Cell 6 (methods text):** plane 25 was "chosen because it matches more of the SST counts than the other starts printed below."
   - Cell 7 prints 66 matches for plane 24 and 55 for plane 25. This affects only the slab recount.

**My round-1 reasons in the record:** they are in my own words and accurate. Three were shortened in ways that lose something:
- **figa5c:** omits that the 2 SD onset rule shifted by up to about 0.9 ms in simulation, and that size-matched inward responses gave P = 0.175 with 6 cells.
- **fig2h-dorsal-medial-sparse:** omits the one-way ANOVA values, 0.162 and 0.146. The outcome notes do give them.
- **fig5-burst-wave-subset:** omits that the B2 thresholds were tuned to the authors' calls. Cell 99 states it.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 figa4n step range | Resolved. All ranges and the rate table are shown. The recording rule changed after both results were known, which is disclosed. |
| B2 post hoc model | Resolved, except 3a. |
| B3 onset rule | Mostly resolved: traces, mixed-cell variants and a scaling test were added. See 3d. |
| B4 effect-coded F | Resolved (cells 6, 21, 22). |
| B5 gabazine | Resolved (cells 91, 92). |
| B6 burst-wave markers | Resolved in the record, notebook and README. |
| B7 rebound window | Resolved. Limits and first-spike latencies are printed (cells 60, 109, 112). |
| B8 missing amplitude | Resolved (cell 81). |
| B9 section digit | Resolved (cells 125, 136). |
| B10 rest and -60 mV overlap | Resolved, but the new rule brings 3b and 3c. |
| B11 inferred steps | Resolved (cells 100, 109). |
| B12 B2 thresholds and cut-off | Resolved (cells 99, 101). |
| B13 LG396_1_2f | Resolved (cell 84). |
| B14 claims file and SEM | Resolved. The SEM is now a finding. |

**What remains that bears on a conclusion**

- **3a. fig2h-dorsal-medial-sparse, cell 23.** The text says the model without sex and virus is "very likely what the authors ran".
  - It does not mention that the anterior-posterior P values match the model with sex and virus: 0.680 and 0.571, against 0.663 and 0.549 without (cell 18).
  - The authors therefore used more than one model. The record's findings say this, and cell 23 should too.
- **3b. figa4n, the 5 pA rule.** The only counter-result under the new step and recording rules rests on the apparent offset.
  - I kept only adopted recordings whose current differs from the first by at least 5 pA. This leaves 9 and 13 cells, with P = 0.77 over 25 to 50 pA and 0.65 without the highest cell (my calculation).
  - This supports the outcome. The stated exception should be corrected or removed.
  - In 8 of the 35 adopted cells the current differs from the first recording by less than 5 pA, so they may not be "held" recordings.
- **3c. figa2h, truncated file.** Adding LG594_2_9f at any plausible rate keeps P above 0.4 over 25 to 75 pA (my calculation). The outcome stands.
- **3d. figa5c, a second biphasic cell.** Cell 88 shows LG360_2_5nf with an inward dip of about 4 pA just before its outward current, much like LG361_2_11f.
  - Its onset (10.3 ms) and that of LG361_2_11f (10.8 ms) are the two latest, but only LG361_2_11f was given an alternative onset.
  - Without both cells P is about 0.07. With LG361_2_11f at 4.6 ms and LG360_2_5nf at 5 to 6 ms, P is about 0.05 to 0.07 (my calculation).
  - "Not reproduced" still follows from the adopted rule, and outward onsets remain later. The result depends on two cells, and the conclusion should say so.

## 4. Critical findings

No finding is rated `critical`: six are `major`, seven are `minor`, and the 12 about the paper have no severity. None of the data findings needs raising to `critical`.

- **Finding 3 (files of the other channel, cell 126)** is closest. The output shows a flat voltage and a current without clear steps in the first 10 s. File names containing CCIV2 for channel 1 cells give it away, so `major` is right.
- **Finding 7 (LG282 sampling rate, cell 130)** concerns a wrong time base. The halved sample count and pulse width reveal it, and it affects one file of a non-responding cell. `minor` is right.
