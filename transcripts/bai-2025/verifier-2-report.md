## 1. Outcomes

I read all 30 claims and all 30 outcomes, and the claim ids match. The record has 18 reproduced, 1 partially reproduced, 10 not reproduced and 1 blocked, as cell 119 says.

**I agree with 29 outcomes and disagree with one.**

| Claim | Recorded | My view |
|---|---|---|
| `table1-participants`, `fig1a`, `fig1b`, `table1-rt-variability-increase`, `table1-lapses-unchanged`, `fig1c-positive-affect-decrease` | reproduced | Agree. |
| `fig1c-negative-affect-unchanged` | not reproduced | Agree. It is weak evidence, and the record now says so. |
| `methods-data-quality-equal` | blocked | Agree. |
| `methods-explained-variance` | not reproduced | Agree. All 80 corrected-name rows fail both parts (cell 109). The closest SC value is 60.12, against a limit of 60.06. |
| `fig2a-canonical-topographies` | partially reproduced | Agree, changed from my round 1 answer. SD is ABCD and SC has a conflict in all five seeds (cell 42). It becomes not reproduced with `ica_first` or `likely`. |
| `fig2b-duration-b-decrease`, `fig2c-occurrence-c-increase`, `results-coverage-a-decrease`, `results-coverage-c-increase` | not reproduced | Agree. No seed is significant in the paper's direction. |
| `fig2b-duration-c-increase` | reproduced | Agree, 5 of 5 seeds. It depends on the cleaning: with grand mean maps only the 4 `filter_first` readings reproduce it and the 8 others do not (cell 49). |
| **`fig2c-occurrence-a-decrease`** | **reproduced** | **Disagree: not reproduced.** See below. |
| `fig2c-occurrence-b-decrease`, `results-coverage-b-decrease`, `occurrence-d-no-increase` | reproduced | Agree, 5 of 5 seeds. |
| `fig3a`, `fig3c`, `fig4a`, `results-pa-coverage-b-sd` | not reproduced | Agree, 0 of 5 seeds. Power is low. |
| `fig3b`, `fig3d`, `fig4b`, `kss-only-occurrence-b` | reproduced | Agree. All but `fig4b` (n = 65) are weak absences, with n of 28 or 29. |
| `mood-change-no-correlation` | reproduced | Agree, but very fragile. Three of five seeds have no hit. My round 1 disagreement is withdrawn. |
| `figs1`, `figs2` | reproduced | Agree. |

**Why I disagree on `fig2c-occurrence-a-decrease`**
- Only the first seed passes (p = 0.040). The other four give p = 0.059 to 0.066.
- All 100 starts together (p = 0.066), the stricter cleaning (p = 0.097) and both corrections (0.081 and 0.097) also miss.
- I apply the same majority-of-seeds rule as in round 1.
- The record says the protocol lets the claim's own seed decide. The protocol was not in my materials, so I could not check that. If it does, the outcome follows formally, and `seed_sensitive` is the right mark.
- The seed used is not this claim's own. All microstate claims share the seed of `fig2a` (cell 0 and the deviations).

**Assumptions**
- Every outcome marked `assumed: true` states its assumptions. They are the automatic cleaning, filter order and montage, corrected names, the six exclusions, the maps for backfitting and the toolbox defaults.
- All are reasonable.
- One supporting argument is overstated: the sub-06 header (section 2, item 5).

**Claims file:** I found no misreading of the paper that changes an outcome.

## 2. Sentences the outputs do not support

**Wrong or overstated**

1. Cell 55 and the note of `fig2b-duration-b-decrease`: "No seed gives a shorter duration in SD."
   - Seed 1 gives t = 0.01 and all 100 starts give t = 0.02, both nominally shorter (cell 54).
   - It should say "significantly shorter".
2. Cell 70 and the note of `occurrence-d-no-increase`: "with no rise under any of the five seeds or the 48 readings".
   - t goes down to -1.32 over the 48 readings (cell 69), so some have a rise that is not significant.
   - It should say "no significant rise".
3. Cell 52: "the wrong electrode names can produce most of the paper's changes."
   - Cell 51 has 7 or 8 changes with the names as stored, 3 or 4 with them corrected, and 5 or 6 among the 51 participants who needed no correction.
   - The names therefore add about four of the eight changes, not most of them.
4. README: "With the names as stored, 7 or 8 of the eight microstate changes the paper reports appear". Cell 119 says the same.
   - This holds for the main cleaning with grand mean maps only.
   - Three of the six cleanings give 2 or 3 changes, and individual maps give 0 to 2 (cell 51).
   - Cell 52 and finding 11 give the cleaning limit. The README and the Summary do not.
5. Cell 15: "It has the filter before the ICA, extended infomax, ICLabel and 61 electrodes without FCz, as the main reading here." Cell 71 and the deviations use the same argument.
   - The header shows a 0.2 to 45 Hz filter and an average reference before the ICA (cell 13).
   - The main reading fits the ICA to 2 to 20 Hz data. The header has no 2 to 20 Hz step, so it does not show that this filter came before the ICA.
   - An ICA on broadband data is at least as close to `ica_first`.
   - My round 1 problem 7 made the same mistake.
   - The main reading still has support from the order of the text in Methods 2.4.
   - The point matters because `fig2a` and `fig2b-duration-c-increase` fail under `ica_first` with grand mean maps.
6. Responses for `fig2c-occurrence-a-decrease` ("the claim's own seed") and `mood-change-no-correlation` ("the claim's own seed decide"). The seed is that of `fig2a`.

**Not shown by any output**

7. Note of `fig2a`: "Before the processor's code was fixed, two runs of this notebook had a conflict in SD as well". No cell prints this. My round 1 copy was one such run.
8. README: "It takes about 50 minutes, about 25 of them streaming and cleaning". The outputs say 41.9 and 21.9 minutes (cells 118 and 1).

**Omissions worth a sentence**

9. Cell 98 leaves out that all five seeds give not reproduced among the 51 participants who needed no correction. It also leaves out that no seed gives reproduced without sub-06 (cell 97).
10. Cell 58 leaves out that no `ica_first` or `likely` reading with grand mean maps reproduces the longer duration of C.
11. Cell 89 leaves out that 6 of the 48 readings with names as stored reproduce `fig3c` (cell 88).
12. The `measured` values of `methods-explained-variance` are those of the individual clustering (66.2, 67.4 and so on). The notes, README and Summary lead with the grand mean maps (61.1 and 61.4). A deviation explains this, but a reader can be misled.

All other numbers in the conclusions, Summary, README and notes match the outputs.

**My round 1 reasons:** they are given in my own words for all 30 claims. The `methods-data-quality-equal` reason is correctly assembled from my archive check. My qualifiers ("fragile", "weak", "seed-dependent", "on absence only") are kept.

## 3. Round 1 points

| Point | Status |
|---|---|
| 1. Names as stored | Resolved in the notebook. The README and Summary need the limit in item 4. |
| 2. Explained variance under all readings | Resolved. |
| 3. Competing group maps | Resolved as disclosure. Scores, rivals and the 100-start variant are printed (cell 43). The ambiguity remains: the median gap is 0.005. |
| 4. Ambiguous labels | Resolved. Labels are printed per reading, and conflicted readings are not counted as support (cells 49 and 50). |
| 5. PANAS block | Resolved. |
| 6. Main reading not blind | Disclosed. |
| 7. sub-06 | Resolved: cited, and rerun without it. The inference drawn from it needs correcting (item 5). |
| 8. Exclusion rule | Resolved (cell 41). |
| 9. Lenient cleaning | Resolved for retained time. The strict variant interpolates no more electrodes, and the record says so. |
| 10. PVT table against trial files | No change was needed. |
| 11. Lapse variant | Resolved (cell 89). |

**What remains and bears on a conclusion**
- `fig2c-occurrence-a-decrease` rests on one seed of five.
- `mood-change-no-correlation` turns over with the seed, with all 100 starts and with the stricter cleaning.
- `fig2a` and `fig2b-duration-c-increase` depend on fitting the ICA to 2 to 20 Hz data with the 0.9 threshold. The sub-06 header does not settle this.
- Only the authors can settle the electrode names, the exclusions, the maps used and the missing PANAS scores.

## 4. Critical findings

Three findings are rated critical: numbers 1, 2 and 3. None gives `fixed_in`.

**Finding 1, PANAS columns hold SAI scores (`finding-panas-sai`, cell 8)**
- **Shown:** yes. All 31 rows with SAI scores match in both columns, from sub-39 to sub-69. Four rows exceed 50. The means are 30.21 with these rows and 23.19 without.
- **Versions:** it names 1.0.0 to 1.0.8, but the cell reads 1.0.8 only.
  - Cell 0 states in text that the file is the same from 1.0.3 to 1.0.8, checked outside the notebook.
  - In round 1 I saw the same values in 1.0.0.
  - No output shows the problem in any version before 1.0.8. Print the check for each version, or limit the list.
- **Rating:** critical is right. The data are filed under the wrong label, and the file as it is reverses the positive affect result (cell 35). The four values above 50 and the matching SAI columns are clues, but 27 of the rows look plausible.

**Finding 2, electrode names (`finding-electrode-names`, cell 9)**
- **Shown:** yes. The 15 recordings listed match the output (12 SC, 3 SD). Stored names fit at 0.14 or less and the other order at 0.62 to 0.86, against a median of 0.81. `channels.tsv` is wrong for 29.
- **Versions:** none are given, and the output covers 1.0.8 only.
- **Rating:** critical is right. Nothing in the files shows it, and it changes the microstate results (cell 51).

**Finding 3, PVT rows (`finding-pvt-rows`, cell 10)**
- **Shown:** yes. 49 of 67 match and 18 do not. Of the 18, 14 equal another file and 4 equal none. The shifts are among sub-01 to sub-13, and the sessions of sub-23 are exchanged.
- **Versions:** none are given, and the output covers 1.0.8 only.
- **Rating:** critical is right. Scores are filed under the wrong subject or session, and nothing in the files says so. No outcome changes here (cells 26, 29, 32, 88 and 91), but any analysis per participant is affected.
