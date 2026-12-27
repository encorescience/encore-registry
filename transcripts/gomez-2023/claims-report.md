I wrote `claims/gomez-2023.yaml` with 38 claims, and the checker finds no problems. Nothing is committed. I did not open any dataset file.

**Text read**
- I read the eLife version of record (PMC9901933, JATS XML as text): Results, Methods, all figure legends and the legends of the four figure supplements.
- I read the linked code, `lexjgomez/Gomez_et_al_2023` at commit `53d289b7`. It covers firing rate by state and by movement, responsive units, and spindle bursts by state.

**Counts**

| Claims | With quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 38 | 38 | 18 (21 p-values) | 38 | 9 |

**Details the paper leaves open, with the readings named**
- **Time in state:** the denominator is the 40 min recording or all scored time. The sample is recordings or pups.
- **Movement baseline:** the threshold is 3 or 4 times the still-window baseline from Experiment 2. How the five still windows were chosen is an assumption.
- **Spindle detection (only if re-detected from the LFP):** the baseline is the whole recording or the 40 min before stimulation.
- **Unit activity at spindle bursts:** the increase is a mean before against after onset, or a peak against the baseline window.
- **M1 interaction at P8:** it is in the M1-M2 or the M1-mPFC recordings.
- **Rate order and M1 most responsive:** the pattern holds in all cases or in most.
- **P12 decline in responsive units:** it holds for every event type or on average.
- **Activation rate:** the 30% is of responsive units (Results and legend) or of recorded units (Methods wording). For the "similar" claims, responsive units decide and recorded units are a variant.
- **Spindle reshuffles:** onsets are redrawn at random or intervals are permuted. The bounds of the stimulation period are an assumption.
- **Urethane movement test:** one-sample on percentage change, or paired before against after.
- **Urethane firing and spindle rates:** the value tested is the difference, the percentage change or the post-injection rate. The 85% fall is the mean of pups or the fall of the group mean.
- **ISI "bottom fifth percentile":** the longest 5% (best supported) or the shortest 5%. Units are pooled or averaged.
- **Burst suppression:** the 10 s silences are ISIs of single units or gaps in the merged spike train.

**Inconsistencies in the paper, noted in the criteria**
- The ISI test is printed as t(5), but its p and Cohen's D fit 10 degrees of freedom, so the criterion uses 10.
- The movement t values (11.90 and 1.00) do not follow from the printed means and SEMs, which give 12.9 and 1.86.
- The bound for non-significant interactions, F ≤ 5.35, has p = 0.049 if it belongs to a test with 8 error degrees of freedom.

**Missing from the paper**
- **No usable method for three claims:** continuity from P8 to P12, no shared input to the areas (data not shown, method cited to Gómez et al., 2021), and the loss of sleep and wake states under urethane. PETH similarity has no measure either, so only peak timing is judged there.
- **No figure images or PDF:** I could not see which comparisons carry asterisks in Figure 5B and 5C.
- **Code gaps:** `Movement_Periods` is called but not in the repository. There is also no code for spindle detection, activation rate, reshuffles or the urethane experiment.
