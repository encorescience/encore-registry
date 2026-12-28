Cell numbers are 0-based. NB1, NB2 and NB3 are the three notebooks. I checked saved outputs, the helper code, the claims file and the supplement. I did not download data or re-run anything.

## 1. Outcomes and assumptions

**I agree with all 78 outcomes:** 52 reproduced, 9 partially reproduced, 8 not reproduced and 9 blocked, counted from the attempt record. The claims file has the same 78 claims in the same order. The README and all three notebook summaries match the record.

**My two round-1 disagreements are settled**
- **v1-nemo-link:** now reproduced, and I agree. NB1 [18] lists all 13 T-types. By the scripts' rules, 12 of 13 (92%) are within 10% on both measures.
- **fig4a-gene-counts:** now not reproduced, and I agree. NB1 [143] gives 274, 217 and 57. Only the last is within tolerance.

**Blocked claims**
- For the two fig6e claims I accept `other` in place of my `data_missing`, since the data exist at CNGB.
- The other seven blocks are reasonable.

**Assumptions (18 outcomes marked `assumed: true`).** Each is stated and reasonable.

| Assumption | Claims | Check |
|---|---|---|
| Measure or test the paper does not name | fig1a-dadap-stable, figs1b | For figs1b, feature scaling also decides the outcome (p 1.3e-4 or 1.0, NB1 [42]). The record says so. |
| Sweeps failing ipfx limits are kept | fig2h, fig2i-kcnc1, fig2-chandelier-v1, figs4a-f, figs6, figs7a, fig4c, fig4d | The "limits" output changes the outcome in each. |
| All VIP and SNCG cells that meet the criteria are used | figs4a-f, figs4g, figs7-cacna1h | See below for figs7-cacna1h. |
| M1 reading M-a | fig5a, fig5d, fig5g, figs9b, figs9gh, figs10a | M-b changes the outcome in all six. |

- **figs7-cacna1h:** the outcome changes only with the Table S1 weights (0.110). With 38 and 11 cells the value is 0.139, above the 0.13 limit, and the claim stays not reproduced (NB1 [137]). The notes imply this, but the deviation says only that the outcome differs "with the paper's cell numbers".
- **figs4-lamp5-exception** may also depend on the VIP and SNCG cells, but this was not tested (see 2).

## 2. Sentences the outputs do not support

The numbers in the "Result" cells match the outputs. The exceptions are about wording, scope or missing outputs.

**Bears on a conclusion**
1. **figs4-lamp5-exception, deviation:** "The notebook shows the result with the paper's cell numbers as well." NB1 [101] shows no such result. The notes say the larger cell number makes the gene tests more sensitive, and the partial outcome rests on those tests.
2. **VIP/SNCG finding and NB1 [85]:** "The rules of the script do not remove the excess (413 and 159)."
   - This is true at that step. But NB1 [86] also shows that the scripts' rules leave 95 VIP and 22 SNCG cells at the last step, against 177 and 56 by the Methods and 38 and 11 in the paper. Neither text says this.
   - Much of the gap comes from onset bursting. Table S1 has 143 of 248 VIP cells bursting (58%). The scripts' rules give 226 of 413 (55%) and the Methods 90 of 441 (20%).
3. **fig2l notes and NB1 [73]:** the script reading "is therefore not confirmed by the paper's numbers." This holds for PV and SST. For VIP, SNCG and LAMP5 the script reading is closer to Table S1 than the Methods are (NB1 [86]):

   | Class | Table S1 | Scripts | Methods |
   |---|---|---|---|
   | VIP | 58% | 55% | 20% |
   | SNCG | 51% | 64% | 31% |
   | LAMP5 | 34% | 29% | 7% |

**Does not change an outcome**

4. **figs12, deviation:** "a total of 2, the other reading of the Methods, is shown." NB3 [18] runs only the added step.
5. **NB1 [144] and fig4a notes:** "so the difference comes from the half-width and dAdap of the T-types." The outputs show that the DEG lists agree in number. They do not rule out the expression averages or the set of genes tested.
6. **NB2 [46] and fig5-m1-chandelier notes:** "near the 5 of 16 of Table S5, a difference of less than one cell." From Table S5 the difference is exactly one cell (4 against 5). The phrase fits only the excess over all PV cells (25.0 against 21.3%), so it should say so.
7. **fig6e notes and finding 20:** "the sequence files they name answer 404" and the portal that "asks for an appId and accessId". No output shows either. NB1 [170] shows one run folder with two `.md5` files.
8. **S1 and macaque notes:** "Searches of DANDI by author, species, region and method do not find them (shown in the notebook)."
   - NB1 [170] has no macaque query naming V1, LIP or PFC.
   - It lists several macaque Patch-seq dandisets (such as 000569, 001753 and 001856) without saying why they are not the paper's.
9. **figs10a notes and NB2 [60]:** the corrected p is given for Kcnc1 (0.047) but not for Kcnc2, where it is 0.065 (NB2 [59]).
10. **NB1 [8]:** "Standard errors at a bound are not meaningful." The text and the variant cover only the amplitude bound of 2,000 Hz. The decay rate c1 is printed as 50/s, its lower bound, in 4 of the 7 V1 fits in NB1 [11] and 1 of the 6 M1 fits in NB2 [9].
11. **PV count of Table S1:** the record uses 277 in the sweep deviations and 258 in the VIP/SNCG finding without explanation. Both are in Table S1, on different sheets.
12. **Finding 10** cites NB1 [72], but its M1 values are in NB2 [36].
13. **README:** "T-type means against Tables S1 and S5." No output compares M1 type means with Table S5. The sentence describes checks made while preparing.

**My round-1 reasons** are stated in my words, with "B" changed to "Problem" and the problem text added to the claims it touches. The change of block type for fig6e is disclosed in the response.

**Places where the claims file misreads or departs from the paper or its code**
- **Entry O** gives the script's sweep rule as above 1.5 times rheobase and omits the M1 upper limit of 4 times.
- **Entry E** says failed sweeps are dropped. By the helper's account, ipfx only marks those failing noise and drift limits. I did not check ipfx.
- **fig2l** corrects within a cell type. The Methods correct within a T-type. The outcome is the same either way.
- **figs1b** gives p near 3e-5 for the printed accuracies. NB1 [42] gives 7.1e-5. The conclusion is the same.
- **figs1a** defines no partial outcome, though one is given. I still find it fair, as the three counts match.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, missing T-types | Resolved, NB1 [18] |
| B2, VIP and SNCG cells | Resolved as disclosure, NB1 [85] to [87]. The cause is still open. |
| B3, M1 limit of 4 times rheobase | Resolved in the code and NB2 [36]. Script fractions are now 21.3, 13.3 and 12.3%. |
| B4, prevalence filter | Resolved. The Methods' filter is the main reading, NB1 [2] and [5]. |
| B5, fits without a standard error | Resolved in the code |
| B6, check against lmfit | Resolved, NB1 [7]. Six bursting cells were added. |
| B7, script reading of V1 bursting | Resolved for PV and SST. Item 3 above remains. |
| B8, M1 contamination reference | Resolved, NB2 [6] and [7] |
| B9, duplicate search | Resolved, NB1 [13] and NB2 [11] |
| B10, evidence for blocked claims | Mostly resolved. Items 7 and 8 above remain. |
| B11, claims file | Reported as questions to the authors, according to the record. I was not given that file. |
| Voltage traces and fitted curves | Added, NB1 [10] and [11], NB2 [8] and [9] |

**What remains that bears on a conclusion**
- **figs4-lamp5-exception:** run the gene tests with the paper's cell numbers, or correct the deviation and mark the outcome as resting on the cell set.
- **VIP and SNCG cells:** say that the onset-bursting rule accounts for much of the excess at the last step. This affects how figs4a-f, figs4g, fig3d and figs7 are read.
- **Onset-bursting fractions (fig2l, fig5e):** these depend on the reading, and fits with c1 at its bound are not counted. The partial outcomes stand.

## 4. Critical findings

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`.

**Finding 1 (DANDI:000020, sessions 680563483 and 680897463): shown, and `critical` is right.**
- The named cell, NB1 [14], shows 24 and 24 sweeps, all 24 identical sample by sample.
- The mice, T-types and layers are in NB1 [15], and the search is in NB1 [13]. The finding does not name these cells.
- The search covered 4,434 of 4,435 cells, because file 653191386 has no complete step. "Between all 4435 files" is slightly too broad.
- One recording is filed under two mice with different types, so one of the two is wrong. A user would find this only by comparing traces.

**Finding 2 (DANDI:000008, three pairs): shown, and `critical` is right.**
- The named cell, NB2 [12], shows 80 of 80 sweeps identical for each pair.
- The shared mouse and the two RNA types of the second pair are in NB2 [13]. The search over all 1,328 files is in NB2 [11].
- Each pair counts one recording as two cells, and one pair also has two RNA types.

For both, "The files do not show which" is not tested by any output. The notebooks compare voltages and labels, not the rest of the files' metadata.
