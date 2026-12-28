# Verifier report, round 2: day-2011-01

Cell indices are those of the re-executed notebook. They run one higher than in round 1 from the latency cells to cell 31, and two higher from the variability cell on.

## 1. Outcomes and assumptions

The claims file has 22 claims and the attempt record has 22 outcomes. **I agree with all 22.**

| Claim | Outcome | Agree | Basis and assumption |
|---|---|---|---|
| results-antidromic-yield | blocked, data_missing | yes | The deposit has 21 birds, all with an identified unit. |
| results-final-sample | partially_reproduced, assumed | yes | 13/6/7/9 against 12/5/7/9 (cell 17). The assumptions are stated and reasonable, but see 2.1 on 6741. |
| results-units-and-sessions | partially_reproduced, assumed | yes | 127 units, 12 sessions, 4 to 21 per session (cell 19). |
| fig2-hvcx-ensemble | not_reproduced | yes | 21 units against 15 (cell 21). |
| fig3-hvcra-ensemble | not_reproduced | yes | 17 units, or 16 on 8 features, against 15 (cell 21). |
| fig4-hvcra-burst-captured | reproduced, assumed | yes | 4 of 4 bursts are complete (cell 23). The waveform rule is stated, and rejected crossings are now printed. |
| results-hvcra-burst-rate | blocked, methods_underspecified | yes | 0 of 8 named readings match (cell 25). |
| fig5a-example-latency | reproduced | yes | 8.09 ms and 120 us (cell 27). |
| fig5b-collision | reproduced | yes | 0 of 31 collision trials, 49 of 52 others (cell 29). |
| results-latency-hvcx | reproduced, assumed | yes | All four values match in every reading (cell 31). |
| results-latency-hvcra | reproduced, assumed | yes | Fails only from the artefact, on the SD (1.96 ms). |
| results-latency-variability | reproduced, assumed | yes | All four values match (cell 33). The assumption is reasonable but not fully stated; see 2.1. |
| fig6ab-hvcra-cluster-isolated | partially_reproduced | yes | The cut-offs pass and the printed values are not met on 12 features (cell 35). |
| fig6c-waveforms-similar | reproduced | yes | The figure and the printed intervals show it (cell 37). |
| fig6d-coclustering | partially_reproduced | yes | 69% of antidromic spikes are within the farthest spontaneous spike (cell 39). |
| fig7-three-hvcx-simultaneous | reproduced | yes | The latencies match and nine windows qualify (cell 41). |
| fig8-unit-prefers-bos, fig8-hvcx-precise-to-bos | blocked, data_missing | yes | R-493 is absent (cell 3). |
| fig9ab-active-in-population-bursts | reproduced, assumed | yes | HVCX in five birds, HVCRA in four (cell 43). The window definition comes from the claims file. |
| fig9c-hvcx-conditional-probability | reproduced | yes | 8 of 8 readings under five seeds, and with any one HVCX left out (cell 46). |
| fig9d-hvcra-conditional-probability | reproduced | yes | 8 of 8 readings under five seeds (cell 48). |
| fig9cd-probability-values | not_reproduced | yes | No reading matches all four values (cell 50). |

**Flagging.** fig9c and fig9d rest on the same twelve-session sample as the latency claims but are not marked `assumed`. For fig9c this is defensible, because adding the later sessions still gives 8 of 8 readings. For fig9d, the later sessions add no HVCRA unit.

**Claims file.** I found no misreading that changes a test.

## 2. Sentences the outputs do not support

### 2.1 Bears on how a conclusion is worded

**The HVCX variability match is credited to the authors' lists, but it turns on a unit that has no list.**

- Cell 34: "Over the authors' own trials the variability is 0.081 +/- 0.032 ms in HVCX".
- Record, `methods_unavailable` finding on latency: "The reported variability is obtained from the authors' own lists of trials and not from fixed search windows."
- In cell 15, `listed` and `band` are identical for the five HVCX that have a list (6091, 6293, 6399, 6838, 9306).
- The whole HVCX gap between the two readings (SD 0.032 against 0.103) therefore comes from 6741 T4C4. It has no list and takes the notebook's 3 SD window: 51 us, against 329 us in the 1.6 ms window.
- For HVCRA the finding's sentence holds; the difference there is 8588, which has a list.
- The outcome survives. The five units with lists alone give 0.0870 ± 0.0322, and all four values match (cell 33, "no 6741"). That line is the better support and should be cited.
- The same choice puts 6741 among the 13 units of results-final-sample. Cell 18's "with the authors' own trials" is not true of that unit.

**The 366 us and 51 us figures for 6741 come from different windows.**

- Record, last `paper_inconsistency` finding: "The stimulus times behind that README row give 366 us, with which ... the unit fails the paper's 125 us limit. With the corrected stimulus times on file the unit has 51 us."
- The 366 us (cell 10) uses the 1.6 ms window. The 51 us uses 3 SD. In the 1.6 ms window the corrected times give 326 us (cell 10) or 329 us (cell 15), which also fails the limit.
- The 3 SD value for the superseded times is not printed, so the correction is not shown to make the difference.
- The misprint is worded as likely, which is fair. The README's variance for this row is NaN, so there is no cross-check on 37 us. That should be said.

### 2.2 Does not bear on a conclusion

1. **Cell 4:** "were recorded in September and November 2011". Cell 3 gives 6803 as 2011-12-01, so it should read September and December.
2. **Finding 1 and the Summary (cell 51):** `spktimes` cover different periods on different tetrodes "in eight sessions". Cell 9 shows this for seven. In 5846 all four tetrodes cover the same 641 to about 1308 s; there, some units are cut and others are not.
3. **Record, fig7 notes:** "the same under every reading". From the artefact the latencies are 9.63, 11.02 and 6.85 ms (cell 41), within tolerance but not the same.
4. **Cell 41, "listed end":** 9.47, 10.85 and 6.68 ms are pooled values, because the three units have only 4, 8 and 9 trials in that epoch. The fallback is not disclosed for session 6216. The true end values are 9.39, 10.81 and 6.64 ms (cell 15), also within tolerance.
5. **Cell 38:** "The collided and spontaneous spikes number 30 and 274, as printed." The 30 depends on a 1.75 ms cut from the deposited stimulus time. Cell 37 prints that two more stimuli have a spike at 1.75 to 2.5 ms, and cell 29 counts 32 triggered trials. The choice of cut is not listed as a deviation.
6. **Cell 44 and fig9ab notes:** the list of sessions above the shuffle under every seed omits 6091 (55 against 42 to 53, cell 43). This understates the result.
7. **Cell 26 and burst-rate notes:** the authors' rate is "spikes over duration". Cell 25 prints this as text and checks only the durations, not the rate formula.
8. **Burst-rate finding (`methods_unavailable`):** "is met for a longest interval of 7 to 9 ms". This holds only for pooled readings, never over units (cell 25).
9. **Fig. 9 finding (`paper_inconsistency`):** the HVCX bars "match means (0.0340 recorded ...)". This holds only for probability reading (b); reading (a) gives 0.0306. The finding also omits that the HVCRA bars do not match means (cell 50).
10. **README:** "It takes four to nine minutes". The only printed run time is 3.8 minutes (cell 52).

All other result sentences, Summary lines, README table rows and notes agree with the printed outputs.

### 2.3 Statements I could not check from my materials

- The feature set and quotation attributed to Schmitzer-Torbert et al. (2005). The Methods do cite that paper for the measures.
- The contents of `Toolbox.zip`.
- `questions/day-2011.yaml`.
- The `.t` header units.

### 2.4 My round-1 reasons in the record

They are given in my own words, condensed, and fairly. The agreement flags are right, including `agrees: false` for fig2 and fig3. Two shortenings lose content:

- **Fig. 9C:** the entry drops the named sessions (6741 dominant; 6399 and 9306 reversed).
- **Problem 5:** the entry drops the conclusion that 5 units and 86 pairs do not fit this data together. Cell 47 does cover both points.

## 3. Status of round-1 points

| Point | Status |
|---|---|
| 1. 8 against 12 features | Resolved. The conflict with the 9.9 ms unit is stated. |
| 2. `listed` assumption and 6741 | Partly resolved. The fallback is disclosed, but its decisive role is not (2.1). |
| 3. fig6d threshold | Resolved |
| 4. Five-unit variability | Resolved (cell 33) |
| 5. Pair counts with five HVCX | Resolved (cells 46, 47) |
| 6. Uneven effect, non-independent pairs | Resolved. One value per HVCX gives 6 of 6, P = 0.031. |
| 7. Sample restricted by acceptance date | Resolved. Stated, with the variant. |
| 8. Reading (b), collision test | Resolved. Now run, with the same counts (cell 17). |
| 9. Four early spikes | Resolved as far as the data allow. Left open in the text. |
| 10. Double detections | Resolved (cells 25, 46, 48) |
| 11. Attenuated burst spikes, session 7626 | Resolved (cell 23) |
| 12. Epoch fallback | Resolved for the adult sample, not for session 6216 (2.2, item 4) |
| 13. Docstring errors | Resolved |
| 14. Fig. 9 bars as means | Resolved. Now a finding. |
| fig2 and fig3 outcomes | Resolved. Changed to not_reproduced. |

**What remains that bears on a conclusion:** only the two points in 2.1. They need changes of wording in cells 18 and 34, the variability notes and two findings. No outcome changes.

## 4. Critical findings

**No finding is rated `critical`.** None of the findings gives `versions` or `fixed_in`.

I would not raise any to critical. The two nearest are:

- **Finding 1 (`spktimes`), rated major.** Cell 9 shows it, except for 5846. Major is right: the time ranges are visible in the values, and the full trains are in the same files.
- **Finding 2 (stimulus times), rated major.** Cell 8 shows the counts it states: 7 of 48, 4 of 40 and 36 of 37. Major is right: the shift is under 1 ms, the raw trace reveals it, and the spike trains are unaffected. It is the closer of the two, because nothing in the metadata flags it.

Finding 7 (undocumented variables, `.txt` and `.t` formats) names no cell, and no printed output shows it. Its `minor` rating is right.
