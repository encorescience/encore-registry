**Verifier report, round 2: doi:10.1038/s41586-025-09778-2 on DANDI:001610 (0.251125.0504)**

`docs/protocol.md` and the "questions file" the record cites were not in my directory. I did not re-run the notebook. I ran one synthetic test of `timer_single.vector_angles` and checked the cited inter-spike interval (ISI) rule at its source. Cell numbers are indices in the round-2 notebook.

## 1. Outcomes

The record has 36 claims: 15 reproduced, 11 partially reproduced, 3 not reproduced and 7 blocked. I agree with 35 and disagree with one.

**Disagree: `ed4-trial-history-predicts-slope`. I give not_reproduced; the record has partially_reproduced.**
- The count is 13 of 23 sessions (57%), against 76–93% needed, and the criterion defines no partial result (cell 94).
- `ed2-temporal-scaling-cells` and `fig5e-inhibition-efficacy` also miss their tolerances, and both are rated not_reproduced.
- "Far above chance" (against 5%) leaves out the opposite tail. Three of the 23 sessions are positive at p_hist ≥ 0.995: ZY135-20221209, ZY78-20211016NP and ZY83-20211109NP.

**The two changes the author asked me to review**

- **`str-cell-types`, now reproduced: agree, on the assumption.**
  - Majumder et al. do keep units with a false positive rate below 0.15, and the code implements the Hill formula correctly.
  - All three values pass at 1.5, 2 and 2.5 ms (cell 45). The pooled unit counts also land near the paper's: 3,143 against 3,261 in the ALM, and 1,060 against 1,073 in the striatum (cell 29).
  - The paper names neither the threshold nor the refractory period. The second metric (AUC) is not applied and could only lower the count.
- **`ed11-rewind-direction`, now partially_reproduced: agree, weakly.** Two of three parts hold with the boxcar. The conclusion needs two more caveats (section 3, item 1).

**Agree, but the outcome is fragile**

| Claim | Why |
|---|---|
| `ed3-three-modes-explain` | The striatum is 72.2% against a limit of 72. The other reading gives 67.3%. |
| `ed4k-alm-str-ramp-timing` | One of five seeds gives p = 0.0435. |
| `fig4jm-str-during-alm-silencing` | Three of four parts hold at seed +0. At seed +3000 part (2) also fails (p = 0.084), leaving two. |
| `fig5cd-unilateral-half` | The ratio is 0.61 pooled, 0.76 with licks within 5 s and 0.22 by session means. |
| `fig6bc-timer-model` | With one decay for both onsets it fails at 25–100% of the state. |
| `ed1-network-models` | The order of the shifts reverses at the two fastest inputs. |

**Assumptions.** All 11 outcomes marked `assumed: true` state their assumption, and each is reasonable. The weakest is the boxcar in `ed11-rewind-direction`: it departs from the Methods' plain 50-ms bins, and the outcome depends on it.

## 2. Sentences the outputs do not support

**Notebook**
- **Cell 115:** "567 trials that are silenced have no type." Cell 12 shows silencing in six ALM files only (234 trials). The 567 span 14 files and count some trials twice. The finding in the record words this correctly.
- **Cell 115:** sessions with 0.6-s and 0.9-s onsets "were not found among them." Cell 111 finds one, ZY84-20211229NP, with 14 and 21 trials. The record says so.
- **Cell 46:** "the match comes from the paper's selection of units." It comes from a rule assumed to be the paper's.
- **Cell 27:** with counts as the formula gives them, "almost no cell passes." This is true for reading (a) (0%). Reading (b) gives 6.8% and 10.3% (cell 26).
- **Cell 87:** "The angles of the two conditions differ under four of the five seeds." This is true but omits the direction. ALM silencing is the more opposed to control (119–132°, against 110–115° for D1-SPN inhibition; cell 86).

**README**
- "Takes about 35 minutes": the execution timestamps run from 14:53 to 15:40, about 47 minutes.
- "Depends on the seed" is not applied to `fig4jm-str-during-alm-silencing`, where the number of parts that hold changes with the seed.
- "As the paper's methods do" states the assumed ISI rule as fact.

**Attempt record**
- **Response on `str-cell-types`:** the rule "was fixed before the shares were computed." The outputs cannot show this. The round-1 notebook already printed cell types under an ISI cut, so the choice was not blind to that effect.
- **Finding 10:** "with the warped time none" holds only for reading (a).

All other conclusions, summary lines and notes I checked match the outputs.

**My round-1 reasons** are given in my own words for all 36 claims, by automated sentence comparison. The one rewording is "On the ALM half, …" in `fig6-onset-and-hazard`, `ed10-duration-and-no-lick` and `ed12-weak-alm-silencing`, and it keeps my meaning.

## 3. Round-1 points

**Resolved:** B1–B5, B7–B11, B13 and B14.

**Partly resolved**
- **B6** (`ed11-rewind-direction`): the 30-point minimum and the reversed-trial control are in place. See item 1 below.
- **B12:** the light's timing is confirmed in striatal SPNs for unilateral D1-SPN inhibition (cell 6). For the bilateral sessions it is still inferred.
- **B15:** cell 0 is corrected. The claims file still says the Supplementary Information was not supplied and still sets the 103 optrode units apart from the 1,972.

**Round-1 section C:** the first five requested outputs are now printed. The paper's 19 simultaneous sessions still cannot be identified, and MATLAB was not run.

**What remains and bears on a conclusion**

1. **`ed11-rewind-direction`, cell 87.** Two caveats are missing.
   - *The ">90°" part does not separate the conditions.* ALM silencing exceeds 90° too, and by more.
   - *The failed third part is weak evidence against the claim.* In the notebook's own control, perfectly reversed trials point about equally to zero and to the reversed trajectory (66° and 65° at seed +0; 61° and 80° at seed +1000). In my synthetic test with the boxcar and high noise, a true rewind gave 108° to control, 35° to zero and 72° to reversed. A drop to 10% that then holds gave 102°, 40° and 78°. The data give 110°, 42° and 70°, so the measure cannot tell the two apart.
2. **`ed4-trial-history-predicts-slope`.** Change the outcome, or state why this miss is partial when the other two are not. Mention the three sessions with the opposite sign.
3. **`fig4jm-str-during-alm-silencing`.** Mark it as seed-sensitive, or say that only two parts hold at seed +3000.
4. **`ed2l-trial-history-encoding`.** The main count is two-sided, while `ed2k-iti-predicts-lick` is one-sided. Both legends say "higher than the trial shuffle control". The one-sided shares (11.8–15.7% at seed +0) also exceed 5%, so the outcome stands, but the inconsistency should be stated.

**Where the claims file misreads the paper**
- **`ed11-rewind-direction`:** it requires that D1-SPN inhibition does not point nearer to zero than to the reversed trajectory. The legend claims only "likely a mixture" of moving opposite to the normal trajectory and moving toward 0. The observed angles fit that weaker statement.
- **`str-cell-types`:** it labels the 1,972 units as Neuropixels only. Supplementary Table 1 includes the optrode units in that number.

## 4. Critical findings

**Finding 1 is the only one rated `critical`. The outputs show it, and the rating is right.**
- **Cell:** it names `finding-striatal-units-count`, which is cell 9. That cell shows 16 of 34 days affected, all from the five named mice. It shows 370 shared units, equal to the striatal file's unit count on each of those days, all labelled "MOs". Of these, 216 are among the selected ALM units, and the other 18 days have none.
- **Limit of the evidence:** cell 9 matches a signature of each unit's first 200 spikes. Cell 8 confirms full spike-train identity for three units of one day. "Identical spike times" for all 370 is therefore a well-supported inference, and the finding could cite cell 8 as well.
- **Rating:** striatal units are deposited a second time under a cortical label, and nothing in the ALM file shows it. An analysis that trusts the label counts them as ALM units.
- **Versions:** the finding gives no `versions` or `fixed_in`, and the dandiset has only one published version.
