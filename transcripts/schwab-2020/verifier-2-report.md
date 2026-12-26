## 1. Outcomes and assumptions

I tallied the record against the 47 claim ids: 28 reproduced, 10 partially reproduced, 8 not reproduced, 1 blocked. 19 outcomes carry `assumed`. The README and both summary tables match the record. Each `**Result:**` cell matches its record note, apart from added pointers to the questions file.

**I agree with all 47 outcomes.** "u[n]" is a cell of `units_and_responses.ipynb` and "p[n]" a cell of `pairs.ipynb`. These rest on thin evidence:

| Claim | Outcome | Why it is thin |
|---|---|---|
| `table1-ap-width` | reproduced | Only pairing (a)(i) passes, with GPi at 0.263 against a limit of 0.264. Three of eight other windows fail (u[34]). |
| `fig3a-vla-leads-gpi` | reproduced | p = 0.021. It is lost with the longer trend (0.072) and with 000947's own units (0.38) (u[87]). |
| `ccf-sensitivity` | reproduced | Passes at 3 or 4 lags and fails at 5. One seed fails (p[9]). |
| `ccf-direction-specific` | reproduced | p = 0.059, and 0.044 at one seed (p[19]). |
| `gpi-burst-pause-durations` | reproduced | The reading was first chosen by its result, as the record says. |
| `figs12-gpi-gpi-synchrony-low` | partially reproduced | Depends on removing one pair. One seed gives 12.7% (p[31]). |
| `fig5-vla-decrease-after-gpi-bursts` | partially reproduced | See section 3. |

**Assumptions.** All 19 are stated, and all are reasonable. Three comments:
- **`table1-ap-width`:** round 1 assumed pairing (a)(ii), and this round assumes (a)(i). Each time it was the only pairing that passed. "Min-to-max" supports (a)(i), but the deviation should say the choice changed after the results were seen. Only the verification response says so.
- **`ccf-sensitivity`:** the width is now fitted to the deposit alone. It comes out at 4 lags for whole recordings and 6 for the other periods. The paper describes one procedure, so the model is probably not exactly the authors'.
- **`figs12-gpi-gpi-synchrony-low`:** should carry `assumed: true`. The claims file counts each record as a unit, and dropping the pair changes the outcome. The deviation does state this.

**Claims file, places where it misreads or leaves something open:**
- **New, `ccf-sensitivity`:** it says the 427 kept pairs fit the printed n of 388 and 216. All 432 pairs fit better: 90% is 388.8 and 50% is 216. The deposit's values over all pairs (20.1, 10.4, 6.1%) are also nearer the printed 20.1, 10.5 and 6.1 (p[9]). On that reading R gives 19.0, 10.0 and 5.75%, a safer margin than 18.15%.
- **From round 1, still in the file:** the trend period is not listed as open, the `fig6-simulation` axis is off by one sample, and the "before" period of `fig5d-pauses-follow-bursts` is not defined. The author has raised all three as questions.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**
- **u[121], Summary:** "The core finding, that VLa changes do not follow GPi changes, holds".
  - With 10% onsets, VLa decreases follow GPi increases by 20.5 ms (p = 0.0099, u[105]). That is the order gating predicts.
  - The overall lead is also not significant with 000947's own units or with the longer trend (u[87]).
- **u[7]:** "with the ISI function made only from spikes inside -1500 to +1000 ms, as the deposit's functions are".
  - At the window edges the deposit's function falls to 0.82 and 0.80. The variant falls to 0.35 and 0.35 (u[22]).
  - The variant finds 83 VLa decreases and the deposit has 113 (u[93]).
  - It is closer overall (median r 0.984 against 0.957, u[11]), but it is not the deposit's method.
  - The same overstatement is in u[56] ("so these account for"), u[62], u[71] and finding 11. The longer trend is well established; the ISI part is not.
- **p[10]:** "The deposit's stored c0 gives 19.8, 10.3 and 6.1%, as printed." The printed values are 20.1, 10.5 and 6.1.

**Minor**
- **README:** "Trial times, durations, sampling rates and spike times are in plausible ranges." Valid reaction times reach -2.482 s (u[4]), and 279 trials start before the cue (u[21]).
- **u[38]:** "Every reading agrees." In the main reading the signs of the slopes differ between areas (p = 0.01, u[37]), where the paper has p > 0.27. The criterion does not use this test, but it should be reported.
- **p[52]:** "the average after pauses stays above the band by 0.68 points". It stays above the band's lower edge.
- **u[97]:** "most latency differences are longer than 50 ms". No output shows this.
- **p[59] and finding 27:** the extra pairs "lie with units outside that list". This is an inference. The deposit names no units, and counting pairs once per file is not ruled out (14 pairs span several files, p[3]).
- **u[18] comment:** "all are in 000947". 38 of the sessions are not (u[19]), and one has no trial table (u[20]).
- **u[12] and the `unit-link` note:** "see the problems above". The problems come below, and the record has none above.
- **u[13]:** "can be run after the first cell". u[16], u[21] and u[22] use variables from other cells.

**My round-1 reasons** are recorded faithfully. The changes are limited to moved qualifiers, dropped cross-references and added problem summaries. The one `agrees: false` (`ccf-sensitivity`) is correct.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. c0 width | Resolved. The rule no longer uses 000947, and the record says the 4-lag results were already known. |
| 2. Surprise reading | Resolved. The reason now given is the definition, and the circularity is disclosed. |
| 3. Trend and ISI | Resolved for the trend: 96% or more of matched onsets fall within 1 ms (u[22]). The ISI part is open (section 2). |
| 4. Noise-correlation exclusion | Resolved as far as possible. A rule of 8 spikes per trial keeps the deposit's shares, and the two-sided test gives the printed p-values (p[35], p[37]). |
| 5. Duplicated neuron | Resolved. |
| 6. Action potential window | Resolved for the search window. The switch of pairing remains. |
| 7. Jitter test | Resolved by the null from the recordings (p[16]). |
| 8. Shuffle surrogates | Partly resolved. The variant is shown, but the main analysis keeps the biased surrogates. |
| 9. Missing pairs | Pair counts and own-unit variants added. The cause is still inferred. |
| 10. Outlier band | Resolved (p[31]). |
| 11. Outlier rule | Resolved by a variant and a finding. |
| 12. EMG control period | Resolved. |
| 13. Claims file | Raised as questions. |

My request for a listing of the NWB contents is also met (u[5]), and it supports the blocked outcome.

**What remains that bears on a conclusion**
1. **`fig5-vla-decrease-after-gpi-bursts`:** with shuffled events kept inside rest, the pause effect disappears. "Partial" then rests on burst onsets crossing at 779 ms by 0.11 points. With rest-only rates as well, nothing crosses, which would be not reproduced (p[51]).
2. The core-finding sentence in u[121] should name the 10%-onset result.
3. The eight-claim table in u[121] should say that "R as deposit" only approximates the deposit's ISI functions.
4. The `table1-ap-width` deviation should disclose the switch of pairing.
5. `figs12-gpi-gpi-synchrony-low` should be marked `assumed`.

## 4. Findings rated `critical`

Three findings are rated `critical`: numbers 1, 2 and 3. None gives `versions` or `fixed_in`.

**Finding 1, duplicate SDFs in `Isis_Analy.mat` (u[14])**
- **Shown:** rows 70 and 85 repeat the SDFs of rows 69 and 84. The sort code is a in `RespSDFIncr` and b in `RespISIIncr`, and the ISI functions are not repeated. u[11] adds poor matches with 000947 for both units (r from -0.54 to 0.67).
- **Not shown by the cell:** the channel of rows 69 and 84, and that values derived from the SDFs are wrong.
- **Rating:** I would give `major`. The sort codes of the two tables disagree, and that is how the cell finds the problem, so the files do show it. An analysis that joins by row would still go wrong silently.

**Finding 2, shared spikes in 000947 (u[15])**
- **Shown:** all six pairs, their shares (88 to 100%), the expected 2.9 to 7.9%, and the 42% case.
- **Not shown:** "No label in the units tables marks them." A `unit_quality_post_sorting` column exists (u[5]), but its values are never printed. The rating depends on this, so they should be printed.
- **Weaker cases:** "one neuron" is less certain for I_170322_4 11a and 12b (88%), and for I_170519_2, where one unit has twice the spikes of the other.
- **Rating:** `critical` is right, provided the quality column does not flag these units.

**Finding 3, one GPi neuron twice in the paper's list (p[5])**
- **Shown:** 99.0% of spikes coincide within 0.1 ms, and both units are in the list. The evidence is 000947's spikes; the deposit's SDFs for these units match them (u[11]).
- **Contradicted:** that it counts "as a pair of GPi units with itself".
  - In R this pair raises the largest mean CCF from 0.0097 to 0.0857. The deposit's largest is 0.0053, and its outlier peaks are only 0.10, 0.14 and 0.11 (p[31]).
  - The deposited GPi-GPi data therefore do not appear to hold this pair. That clause should be removed. It also supports leaving the pair out of R.
- **Rating:** `critical` is right for the unit list. It is the same neuron as in finding 2, seen in the other dataset.

**Finding 4** (G_140524_1 channel 3, rated `major`) is close to `critical`. Two units hold different activity in the two datasets, and nothing in the files shows which is right. `major` is acceptable while that is unknown.
