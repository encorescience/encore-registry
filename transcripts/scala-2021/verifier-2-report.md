**Verifier report, round 2: Scala, Kobak et al. 2021 on DANDI:000008 and 000035**

The claims file has 48 claims, and the attempt record has 48 outcomes covering the same ids. The outcomes are 32 reproduced, 4 partially reproduced, 2 not reproduced and 10 blocked. ed2-smartseq-similarity has moved from blocked to reproduced since round 1. One outcome rests on an assumption (fig5b-ttype-variability). Two are marked seed-sensitive (fig5b-ttype-variability and fig5d-sst-pvalb-calb2-firing).

### 1. Outcomes

I agree with all 48 outcomes.

- **ed2-smartseq-similarity (now reproduced):** 000008 cell 141 shows the single-nucleus Smart-seq2 reference has the highest median maximal correlation (0.703). The single-cell Smart-seq2 and 10x v2 assignments agree for 0.786 of 1,232 cells. Both parts of the criterion hold. Using the reduced references is stated as a deviation and is reasonable.
- **fig4e, chandelier-pvalb-vipr2, l5-pvalb-martinotti-morphotypes and morph-reconstructions:** I accept the author's reasons. The data are held elsewhere, so these are blocked for missing methods (the paper gives no measure) or because the code could not run, not for missing data.
- **fig5b-ttype-variability (assumed: true):** The assumption is stated in the record's deviations and in cell 74, and it is reasonable. The code calls `KMeans(n_clusters=k, random_state=42)` (cell 78), and scikit-learn's default in 2020 was n_init 10. Cell 73 shows the outcome depends on it: with the current default, only 8 of 35 t-types are above the band (23%), which would make it partial. Two of the five seeds would also give partial. The fragility is disclosed.
- **fig4c-distance-correlation (not reproduced):** The criterion is applied correctly: r = 0.510 against a band of 0.54 to 0.66 (cell 92). The input, however, is not the paper's. The published reference pickle has no Sst Pvalb Calb2 cells, while the paper's 200 pairs imply its reference had them. The two checks the attempt could make (the Broad reference, r = 0.496; the code's family vector, r = 0.533) both stay below 0.54, so the outcome stands. The cause may still be the published input rather than the paper.
- **fig5d-sst-pvalb-calb2-firing (blocked):** The outcome follows the letter of the criterion. But the criterion says its permutation procedure is fixed "so that no random seed decides the outcome", and cell 114 shows the seed does decide it: at seed +1000 the bound is 0.0491 and the claim would be reproduced. The exact p over all 10.4 million subsets is 0.04969, below 0.05 (cell 116, computed in 7 s). The criterion defeats its own stated intent here. That is a problem with the claims file, not with the attempt.

**Where the claims file misreads its sources:**
- The header says "the code puts the L6b t-types in CT". The fig4c criterion counts pairs "by the code's family of each t-type name (L6b counted with CT)". The code's family vector, printed in 000008 cell 90, does something else: L6b Col6a1 and the two L6b Shisa6 types get families of their own, and the three L5/6 NP types are put in CT. With the code's vector, fig4c gives r = 0.533 over 184 pairs, which does not change the outcome.
- Finding 12 of the record says "the paper puts L6b in CT". The paper text under `paper/` does not mention L6b at all, so the grouping is the claims file's, not the paper's.

### 2. Sentences the printed outputs do not support

- **Record, ed6-it-et-overlap notes:** "Pvalb 30% as Sst". 000035 cell 20 prints Pvalb→Sst 0.4.
- **Record, link-features notes:** "175 on the rheobase". 000035 cell 11 prints 176. "181 of 184 cells are identical on 16 of the features" is a per-feature count, not a per-cell one, and AP width is 182.
- **Record, link-ephys-features notes:** "the 8 others differ in a few spike-train features (AP and ISI Fano factors and CVs, AP amplitude)". 000008 cell 52 shows three of those cells differ on about 24 features, including input resistance, sag ratio, AP threshold and latency.
- **Record, fig4c notes:** "against 0.633 printed by the code's notebook". No output shows this.
- **Record, fig4b and ed6-sst-transcriptomic-distance notes:** "as the code printed". No output shows this either.
- **Finding 1:** "differs … by more than 0.01 in 322 cells, by up to 0.44". This is shown in cell 35, not in the cell the finding names (cell 13).
- **000008 cell 33 (stimulus-protocol conclusion):** The -2.4 mV response of the sweep labelled 0 pA supports the conclusion. But cell 31 sets a second test, the slope against the input resistance, and cell 32 prints 376 MOhm against 604.5 MOhm. The conclusion does not mention this disagreement. That test cannot detect an offset anyway, because a constant offset leaves the slope unchanged.

Every other "**Result:**" sentence, both Summary sections and the README agree with the outputs. The README's "35 claims" for the 000008 notebook is correct: 48 claims, less 8 in the 000035 notebook and 5 with no notebook.

**My round-1 reasons in the record:** They are stated faithfully and in my own words, including problems 1 to 9. Problem 10 (normalized depth from the table and from the files differs by more than 0.01 in 322 cells; no effect on any outcome) is not carried into any reason. The stimulus-protocol reason repeats my own imprecise wording, "the 11% of files that start at -100 pA". The 11% are all 146 non-conforming files, and not all of them start at -100 pA.

### 3. My round-1 points

**Resolved:**
- **Problem 1:** The reference itself has 0 Sst Pvalb Calb2 cells in all four groups (cell 94), so the notebook's indexing is not the cause. Cell 141 gives the Broad comparison.
- **Problem 2:** The code's KMeans call is now printed (cell 78).
- **Problem 3:** The 13 Sncg cells are now left out (cell 61, 1,206 cells).
- **Problem 6:** The file starting at -100 pA was examined (cell 32), apart from the caveat in section 2.
- **Problem 7:** The glmnet stand-in agrees with an independent solver to within 3.0e-06 on this data (cells 121 and 124). This is indirect, since glmnet itself could not be run.
- **Problem 8:** The code's loops are printed (cell 78). With the cells in the table's order, ρ = 0.242 and p = 0.081, still not reproduced.
- **Section C requests:** The archive listing, the morphology table counts (cell 135) and the code snippets were all added.

**Unchanged, no effect on any outcome:** problems 5, 9 and 10.

**Still bearing on a conclusion:**
- **fig4c:** It is tested on a reference that lacks a t-type the paper's run had. "Not reproduced" may reflect the published input, not the paper.
- **fig5d:** The outcome turns on the seed of a random estimate, while the exact p (0.04969) would make the claim reproduced. Only the claims file can settle this.
- **fig5b:** The outcome rests on the n_init assumption and is sensitive to the seed, as disclosed.

### 4. Critical findings

Only finding 1 is rated `critical`: `cortical_thickness_um` holds the thickness in 4x units, and `cortical_thickness_4x` holds the soma depth.

- **Do the outputs show it?** Yes. 000008 cell 13 (`finding-thickness-fields`) prints that `cortical_thickness_um` equals the table's "Cortical thickness (4x)" in 1,283 of 1,283 cells, and `cortical_thickness_4x` equals "Soma depth (4x)" in 1,283 of 1,283 cells. Neither field equals any other column. The rows printed there give the 2.76 ratio to the µm thickness. The 322-cell and 0.44 figures are in cell 35, not cell 13.
- **Versions:** The finding gives no `versions` or `fixed_in`, so there is nothing to check there.
- **Rating:** `critical` is right. A soma depth filed under a field named for cortical thickness is data under the wrong label. Nothing in the files says so, and a user who reads the fields as named takes a depth for a thickness. The µm-for-4x unit error on `cortical_thickness_um` would be `minor` on its own. The rating is close because the "thickness" values in cell 9 range from 16.5 to 675.1, which a careful user might question, but I would keep it `critical`.
