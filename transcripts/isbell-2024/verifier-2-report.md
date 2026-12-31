## Verifier report, round 2: isbell-2024-01 on ds005863 2.0.0

Cell numbers are 0-based indices in `reproduce_isbell_2024.ipynb`; "seeds" is `seeds_isbell_2024.ipynb`. I did not download EEG or re-run a notebook. I recomputed 25 correlations and the regression coefficients from the per-participant table in cell 104. They match the printed values, including p = .0317 (adopted), .0571 (b3) and .0365 (as run) for parent education with P3b, and p = .0753, .0529 and .0496 for MMN with P3b.

### 1. Outcomes and assumptions

**I agree with all 26 outcomes.** The claims file has 26 claims, and the record has 21 reproduced, 4 partially reproduced and 1 not reproduced. Each follows from its criterion as written.

**`assumed: true` is set on six outcomes.** Each assumption is stated.

| Claim | Assumption | Reasonable? |
|---|---|---|
| mmn-condition-amplitudes, p3b-parent-education-step2, age-gender-null | Sample S1 | Yes, the claims file directs it |
| p3b-parent-education-correlation, p3b-parent-education-step1 | S1, and artifact channels b1 (all 26) | S1 yes. b1 is allowed by the claims file but is contradicted by the paper's own files (below) |
| mmn-p3b-data-quality-correlation | Assumed eye and mastoid positions for ICLabel | Yes. With scalp-only maps r = .294, which is within tolerance |

Dropping the assumption from `artifact-free-trial-counts` is justified, because the .erp bin label settles a1 (cell 17).

**Where the claims file departs from the paper (reported, not corrected)**
- **Artifact channels.** The Methods say "scalp channels of analytic interest" and "scalp channels of interest". The claims file calls "all scalp channels" the better supported reading.
  - The .erp histories record 19 of 26 channels (cell 17). The claims file's own argument, that z = 3.29 needs at least 13 channels, fits 19 equally well.
  - If b3 were adopted, `p3b-parent-education-correlation` would be not reproduced and `p3b-parent-education-step1` partially reproduced (cells 59 and 62).
  - This is the most consequential open point, and it is right to put it to a reader.
- **20 ms visual shift.** The claims file follows the Methods, but the paper's files show the visual codes were not shifted (cell 17). No outcome changes under `noshift` except `mmn-p3b-data-quality-correlation`, which becomes reproduced (cell 83).

### 2. Sentences the outputs do not support

**Bearing on how a conclusion reads**
1. **Cell 107, Summary: "Three outcomes change under the scripts' own processing."** The text quotes `code` values, and under `code` four change. `p3b-parent-education-correlation` also becomes partially reproduced (r = .306, above tolerance, cell 59). Three is right only for `as run`.
2. **Cell 107: "The visual aSME called "cluster" is that of Pz."** This is stated as fact. Cell 49 says "likely", and the finding puts it as a question.
   - The support is a higher correlation (.991 and .977 against .947 and .939, cell 48).
   - The printed .erp means are nearer the table for the cluster (.837 and 1.772) than for Pz (.942 and 1.975), against .855 and 1.744. The 100 ms windows may explain this, but the text does not mention it.
3. **Cell 60: "the effect is close to p = .05 throughout."** The same cell reports p = .008 for the variants with the scripts' filter, and S2 gives .095 to .32.
4. **Cells 60 and 107 on b3.** Both give p = .057 as the b3 result without saying that it depends on the seed. In seeds cell 4, the four further seeds give two not reproduced, one partial and one reproduced (p = .043 to .062). Only the attempt record says so.
5. **Cell 81 and the `mmn-p3b-correlation` deviation: with b3 "the outcome is the same".** One of the four further b3 seeds gives reproduced (r = -.256, p = .047, seeds cell 4). The notes give the p range but not the change of outcome.

**Not bearing on an outcome**

6. **Attempt record, "Over the five seeds" ranges.** Several do not match main plus seeds cell 3, which suggests they come from an earlier run. No outcome is affected.

| Quantity | Record | Printed |
|---|---|---|
| p3b-subjective-ses-null, p | .324 to .425 | .325 to .392 |
| P3b with parent education, r | from .246 | from .248 |
| P3b with parent education and Step 1, p | to .034 | to .033 |
| Step 1, B | from .204 | from .206 |
| Step 2, B; p | from .241; to .025 | from .245; to .022 |
| P3b frequent; rare | from 6.103; from 11.993 | from 6.095; from 12.0 |
| P3b mean | from 5.884 | from 5.885 |
| P3b bSME; visual rare aSME | from 1.554; from 1.407 | from 1.553; from 1.406 |
| Own education with P3b, p | .211 to .249 | .210 to .248 |
| P3b with d', r | from -.025 | from -.026 |

7. **README: "trial counts equal to the design, apart from two visual recordings with lost data."** Cell 4 shows auditory recordings with as few as 333 of 335 trials and 69 of 70 rare tones.
8. **Cell 107: S2 "adds people recorded in 2024."** No output shows this. Cell 25 prints dates only for the 86.
9. **Cell 20 and the trial-count notes: the lowest frequent count under b3 is 171.** No cell prints it, nor the SD of 5.3 in the response.
10. **Finding on practice trials: "with a buffer overflow marked".** This is not printed. The statement that no JSON file mentions practice rests on one file (cell 12).
11. **Finding on exclusions (4 for poor data, 4 more for accuracy).** No output shows these counts.
12. **Cell 84.** It lists the variants within tolerance but omits `noshift` (r = .336, reproduced).
13. **Cell 87: "(smallest p = .27), under every reading."** The .27 is for the adopted reading. The smallest over the readings is .171, or .124 with single channels. None is significant.
14. **Cell 18: "the processing here gives what EEGLAB, ERPLAB and ICLabel gave", with two visual exceptions.** This is somewhat strong. The auditory match goes down to r = .911, only 4 of 73 auditory recordings have the same frequent count, and auditory sub-056 differs by 23 trials (cell 17).

Every other "Result" sentence, README sentence and note I checked agrees with the outputs.

**My round-1 reasons.** They are recorded in my own words, shortened but not distorted. Two omissions are worth restoring:
- For `mmn-p3b-correlation`, that the paper's own amplitudes without the missing participant give p = .0505.
- For `erp-data-quality`, that the passband-edge filter closes part of the gap.

My reason for `ses-data-quality-null` was wrong on one detail: the smallest single-channel p is .24, not .27. The response corrects it properly.

### 3. Round-1 points

| Point | Status |
|---|---|
| 1. MMN with P3b is a borderline miss | Resolved (cells 80, 81) |
| 2. Headline result depends on the sample | Resolved (cells 60, 63, 66, 107, README) |
| 3. Low visual aSME | Largely resolved. Pz is a plausible cause, not an established one |
| 4. Sensitivity to `code` | Partly resolved; the Summary miscounts (item 1) |
| 5. S2 rules labelled as assumptions | Resolved (cells 14, 59) |
| 6. O1 exclusion and three bad channels | Resolved (cells 15, 17) |
| 7. sub-114 | Resolved: 134 trials fail at Fp2 (cell 19). The 171 should be printed |
| 8. ICA settings | Resolved as far as claimed: 21 recordings, r = .9987. Never compared with EEGLAB itself, which is stated |
| 9. Weak lag check | Resolved for the paper's sample (cell 17). Still weak outside it, as stated |
| 10. d' readings | Resolved (cell 101) |
| 11. Participant lost under `filter` | Resolved: sub-040 (cell 19) |
| 12. Gender with MMN bSME | Resolved (cell 90) |

**What remains that bears on a conclusion**
- Whether b1 or b3 should be the adopted reading. This decides two of the three headline P3b outcomes.
- The b3 result depends on the ICA seed, and the notebook conclusions and Summary should say so.
- The Summary should say that four outcomes change under `code`, and should call the Pz explanation likely.

### 4. Critical findings

**No finding is rated `critical`.** The record rates one finding `major` (finding 3, `Highest_Adult_Edu`) and six `minor`; the rest carry no severity.

I would not raise any of them to `critical` on the printed evidence. Two remarks:
- **Finding 3.** Cell 10 shows the 5 participants, 2 of them in the paper's sample. `major` is right, since the per-adult columns let a user detect the problem. The statement says "siblings", while the cell counts siblings and cousins together.
- **Finding 2.** The sub-084 header names `EP_PILA_TONE_001`, where participants.tsv gives COCOA_098 (cell 9). If that recording belonged to someone else, the finding would be `critical`. Nothing printed shows that it does, and sub-084 is not in the paper's sample. The finding should say that the recording's identity is unconfirmed.
