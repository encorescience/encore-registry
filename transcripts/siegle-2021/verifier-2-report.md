# Verification report, round 2: Siegle, Jia et al. 2021

S = `survey_and_hierarchy.ipynb`, C = `cross_correlograms.ipynb`, B = `behaviour_tables.ipynb`. Cell indices refer to the current notebooks. My round-1 indices referred to the stripped copies.

I took all outputs as executed. I did not re-run anything or open the archive this round.

## 1. Outcomes and assumptions

**I agree with all 41 outcomes:** 26 reproduced, 9 partially reproduced, 4 not reproduced and 2 blocked (counted from the attempt record). The claims file, record, README and notebook summary tables agree with each other.

**The one changed outcome, link-unit-tables (partial to reproduced): I agree.**
- All ids match, both timescales agree for 99.9% of units, and latency agrees within 1 ms for 98.3% of 37,782 units (S[34]). The rule asks for 90%.
- The criterion fixes the 30 to 200 ms window but not the flash colour.
- The preferred-colour procedure was picked after comparing seven candidates with the table. A 1 ms match on that many units is not a selection artefact.
- The outcome rests on a procedure that neither the paper nor the criterion states. The record says so under `deviations`; I would also set `assumed: true`.
- The layer check passes only with cortical depth above zero. This is stated, and the reproduced rule does not depend on it.

**Outcomes marked `assumed: true`**

| Claim | Assumption | Stated | Reasonable |
|---|---|---|---|
| fig2-sharp-peak-pairs | Rate of each grating direction | Yes | Yes. It decides the outcome: one rate per unit gives 17,758 peaks, limit 17,731 (C[9]) |
| ed8-total-hierarchy-score | Same | Yes | Yes. One rate per unit gives 0.868, within tolerance (C[31]) |
| ed7fg-absent-in-spontaneous | 2 s segments; units above 2 Hz in the grey period | Yes | Yes, as the criterion names them |
| methods-gaze-stability | Every fitted frame counts | Yes | Yes, with 99.997% agreement as evidence (S[30]) |

- **Partial ratings without a rule:** ed8 and methods-gaze-stability are rated partial although their criteria define no partial. The record says this for ed8 but not for gaze. It should say it for both.
- **Other CCG claims:** under filter (b), one rate per unit leaves the outcomes of fig2-neighbour, ed7a, ed7c, ed7d, fig2f and ed10ce unchanged. No flag is needed. This variant is not shown for fig2d.

**Claims file: places that misread or go beyond the paper**
- **ed1jk-units-per-experiment:** it says the files "hold only units not classified as noise (Methods)". The Methods say "All units not classified as noise are packaged", which does not say that noise units are left out. Finding 2 repeats the "only".
- **fig3c-latency-hierarchy and the header:** they treat "all flashes enter the latency" as settled by the paper or its code. S[34] shows that the authors' latency table was not made that way. No outcome I can check changes: with the preferred colour and the Methods' windows, fig3c, ed9a, fig3-unit-counts and ed10b-layers keep their outcomes.

## 2. Sentences against the printed outputs

The numbers in the conclusions, summaries, README and notes match the outputs, except for the following.

**Not supported as written**
1. **S[83], Summary:** "its windows, the AllenSDK's receptive field test and modulation index, and the authors' latency table bring the unit counts, the pairs of areas and the layer differences to the paper's values."
   - With exactly that set ("table"), ed9d still has one disagreeing pair, LM-AL (S[60]).
   - ed9d agrees fully only with the all-flash latency ("code"), which leaves one ed9a pair wrong (S[57]).
   - No single printed set is shown to satisfy every pair claim.
   - S[61] and the ed9d note ("With the selection of the paper's code all 28 agree") should add the table result.
   - The README's "the pairs of areas … of the paper follow its code" needs the same limit.
2. **README:** "a check that DANDI:000713 does not hold the paper's behaviour sessions." B[27] does not establish this. B[28] and the record correctly say "as far as its dates and trial tables show".
3. **README:** "ranges of every metric". S[4] prints seven metrics. The intrinsic timescale and others are missing.
4. **Finding 5:** "so neither leads to the paper", and **S[83]:** "000021 and 000022 do not name it". S[9] prints only the related-resource field, not the description or citation. Only "list no related resource" is shown.
5. **Finding 14:** "Where the label is missing, the probe … has units in another visual area or in VIS". This holds in 20 of 22 sessions for PM and 13 of 16 for LM; the others have no such probe (S[21]). The outcome note gives this correctly.

**Imprecise**

6. **fig3c note:** "With the flashes of each unit's preferred colour, which is what the authors' table holds, r = 0.963." That value is for 30 to 250 ms. The table matches 30 to 200 ms, which gives 0.956; the table itself gives 0.954 (S[43]).
7. **Finding 4:** "the first dated 2022-06-22" is the first file by path, not shown to be the earliest (S[9]).
8. **ed7fg note and C[41]:** gratings are cut down "to the number of peaks each mouse has". The draws fall slightly short: 6,175 of 6,285 under (b) (C[40]).
9. **Finding 9:** the named cell C[9] shows the peak counts only. The total hierarchy score part is in C[31].

**My round-1 reasons**
- They are given in my own words, with two edits. For fig2-neighbour and fig2f, my single sentence on the missing leave-one-out check was split in two.
- My "affects a conclusion" and "does not affect a conclusion" labels were dropped throughout.
- The ed10b-layers reason omits the part of problem 1 that concerns it (MI 0.088). That part appears under fig1g and ed9e.
- Problem 12 is answered under fig4b but not quoted there.
- The record should say that the quoted cell indices refer to the stripped notebooks.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. AllenSDK or Methods definitions | Resolved. Stated for fig1g, ed9e and ed10b-layers |
| 2. Methods or code windows | Resolved. Stated, and recorded as finding 6 |
| 3. The 26th mouse | Resolved (C[34]). fig2-neighbour, ed7c and ed8 depend on it. Not run for ed7fg and ed10ce, which is stated |
| 4. Gaze frames | Resolved. Flagged, with evidence and a question to the authors |
| 5. Diagonal pairs | Resolved. 15-pair results are printed for ed7d and fig2f, and for the stored matrix |
| 6. Power of the spontaneous test | Mostly resolved; see below |
| 7. Intrinsic timescales at the bound | Resolved |
| 8. Flash colour | Resolved |
| 9. Latency table and layer codes | Resolved. The table's procedure was identified |
| 10. Targeting gap | Resolved. Quantified; the cause remains unknown |
| 11. DANDI:000713 | Resolved as far as the public data allow |
| 12. No dataset listed for fig4b | Resolved. The claims file does explain it in its header |

**What remains that bears on a conclusion**
- **ed7fg:** under the deciding filter (b), the grey-period r of 0.27 lies inside the 95% range of the subsampled gratings (0.21–0.24 to 0.74, C[40]).
  - The grey period is therefore not distinguishable from a grating-strength hierarchy seen with as few peaks.
  - It falls below that range only under (c) (0.01), and is at its lower edge under (a) (0.16).
  - The conclusion gives the power but not this comparison, and should. The outcome stands under the criterion's rule.
- **ed7d and fig2f:** both pass on 21 pairs, six of which are fixed at zero. ed7d is not significant over 15 pairs under (c) (p = 0.067). This is disclosed.
- **fig4b:** the 23 early sessions of 000713 come from 12 mice, the paper's number of mice. The exclusion rests on hit rates computed over all non-aborted trials. If the paper restricted trials further, it would weaken. The block is still right, since the paper names no deposit. The notes should mention this coincidence as a caveat.

## 4. Critical findings

Only finding 1 is rated `critical`.

**Finding 1 (z copies y in every electrode table)**
- **Cell:** it names `finding-z-copies-y`, which is S[6].
- **What the output shows:** z equals y at every electrode in 58 of 58 files, 32 of 32 in 000021 and 26 of 26 in 000022. This supports the main statement and the counts. C[36] agrees for the cortical units.
- **What the output does not show:**
  - "Nothing in them says so": the coordinate column descriptions are not printed.
  - Which column is the copy: the output shows equality only. That the shared value is dorso-ventral is a reasonable reading.
- **Rating: `critical` is right.** The values look plausible, and any 3D position or distance comes out wrong without an error. The probe files I read in round 1 offer no way round. Printing the descriptions of x, y and z would complete the evidence.
- **Versions:** it gives no `versions` or `fixed_in`, so there is nothing to compare.

I would not raise any other finding to `critical`. Finding 2 (noise units) is correctly below it, because the `quality` column marks those units.
