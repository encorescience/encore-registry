The Payne et al. 2023 attempt is finished through step 6: all 36 claims were tested and none is blocked. **11 are reproduced, 5 partially reproduced and 20 not reproduced.** The entry's check reports 0 errors, the notebook runs from the locked environment, and the handover is built. Nothing is committed or pushed.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open.

| Claim | Outcome | Assumed |
|---|---|---|
| fig2-synthetic-model | reproduced | yes |
| fig3a-ecap-example | partial | yes |
| table1-recording-efficiency | not | no |
| table1-latencies | not | yes |
| table1-conduction-velocities | partial | yes |
| table1-threshold-configuration | reproduced | yes |
| table1-threshold-population | not | no |
| fig3b-fast-afferent-peak | reproduced | no |
| fig3b-slow-afferent-peak | reproduced | no |
| fig3b-efferent-peak | reproduced | no |
| fig3c-ecap-lag-alignment | partial | yes |
| c-fiber-extraction-less-robust | not | no |
| fig4-filling-minimal | reproduced | no |
| fig4-fast-afferent-timecourse | reproduced | no |
| fig4-slow-afferent-timecourse | reproduced | yes |
| fig4-efferent-timecourse | reproduced | no |
| fig5a-capsaicin-example | not | yes |
| table3-capsaicin-increase | not | yes |
| fig5a-capsaicin-no-c-fiber-peak | not | yes |
| fig5b-pge2-example | not | yes |
| table3-pge2-increase | not | yes |
| fig5b-accessory-cut-example | not | yes |
| table3-accessory-reduction | not | yes |
| accessory-cut-abolishes | not | yes |
| accessory-ttx-small-decrease | not | yes |
| fig5c-pelvic-cut-example | not | yes |
| table3-pelvic-reduction | not | yes |
| pelvic-block-lidocaine-ttx | not | yes |
| table3-response-counts | not | no |
| fig6b1-extracted-weak | not | no |
| fig6b1-rms-weak | not | yes |
| fig6b2-integrated-strong | reproduced | yes |
| fig6-integrated-strongest | reproduced | no |
| integrated-pressure-saline-rats | partial | yes |
| integrated-pressure-capsaicin-unaffected | partial | yes |
| integrated-pressure-capsaicin-by-rat | not | yes |

**Several reproduced claims are weak evidence:**
- **Figure 3(b) peaks:** lags that no fiber can have give local maxima as often as the claimed lags do.
- **Figure 4 time courses:** the rise during voiding also appears at a lag of -26 ms. No single rat meets all four Figure 4 claims.
- **Integrated activity:** time alone also correlates with pressure (R2 of 0.45, against 0.76 for the integral, in rat 225).

**Two outcomes depend on the sign of a peak.** I counted only positive peaks. With peaks of either sign, `pelvic-block-lidocaine-ttx` would be reproduced and `table3-pelvic-reduction` partial.

I settled on positive peaks, and on requiring a control peak, after seeing first results. The record says so.

## 2. The dataset, assumptions and questions

**Dataset problems (10 findings, 6 rated major, none critical):**
- It holds 19 rats, the paper used 12, and nothing says which.
- The files disagree on whether rat 218's TTX was on the accessory or the proximal pelvic nerve.
- Rat 227 has no void marks, so I detected its voids from nerve activity.
- Stimulus currents are device codes with no conversion in the metadata.
- Most of the stored signal power sampled lies above the paper's 3000 Hz limit.
- Rats 016 and 028 carry a shared oscillation that hides any conduction peak.
- The four minor ones are misplaced labels in the manifest and in rat 214's void table, void columns named as pressures that hold times, and swapped dates.

**Main assumptions:**
- The 12 rats are 213 to 220, 225 to 227, and 013.
- The signals are filtered to 110 to 3000 Hz, and the cross correlation is not normalised.
- The last five voids of each condition are used.
- Every other reading was also run, and the notebook shows its results.

**Questions for the paper's authors (in the record):**
- Which rats and voids are in each figure and in Table III?
- What were the rules for a peak, a response and an abolished response?
- How were evoked responses of 0.05 µV told from noise? The largest peak at 0 µA has a median of 0.12 µV.
- How were the void times marked and the voids aligned?
- How were voids combined and activity integrated?
- What EMG waveform and amplitude did the synthetic model use?
- Which way did the lags run in the deposited Igor code? Its comment and its `correlate` call disagree.

**Questions for a reader:** none. I found no misreading in the claims file.

## 3. Protocol points

1. **Deposited code:** the protocol covers code "the paper links". This code is in the dataset and the paper does not link it. I used it only for the current formula and to support open choices.
2. **File layout:** `docs/archives/sparc.md` describes `samples.xlsx`, `files/README.txt` and derivative folders, which this dataset lacks. I used the files that exist.
3. **Unnamed example rats:** "reproduced when one rat meets it" gets easier with more rats and readings. I applied it as written and printed chance rates.
4. **Criteria met by chance:** there is no rule for a criterion that chance also satisfies. I kept the outcome and said so in the result.
5. **Adopting one reading:** the protocol does not say when that choice must be fixed. I disclosed the two made late.
6. **Undefined values:** `measured` accepts only numbers. I left it out where a value was undefined.
7. **Missing partial rule:** some example claims define only "reproduced". I recorded anything else as not reproduced.
8. **Caching:** it is unclear whether "do not download files" covers derived results. During development I kept reduced results in the temp folder. The entry itself writes nothing to disk.
9. **Severity:** the table does not cover sources that contradict each other when the data cannot settle it. I rated rat 218 major.

## 4. Runtime and failures

- **Notebook:** it takes about 6 minutes (367 s in the last run). Work finished at 20:33 UTC, well before the 23:28 limit.
- **Failures:** no claim was cut for time, and both full notebook runs passed. The errors I hit were in my own development code and are fixed.
- **Method difference:** the Greenhouse-Geisser corrected model was replaced by Wald tests, because the Python packages used have no equivalent when cells are missing.
