**Verifier report, round 2: Zemel et al. 2023 (doi:10.7554/elife.81992), Dryad 1zcrjdfvs v245933**

The claims file has 41 claims, and the attempt record has 41 outcomes. Cell numbers below are the re-executed notebook's indices, which have moved since round 1.

### 1. Outcomes

I agree with 39 of the 41 outcomes. The two where I disagree:

- **figs1e-spine-density-profile** (recorded partially_reproduced; I would give not_reproduced). The criterion says a second local maximum above half the main one "makes it not reproduced", and it defines no partial outcome. Cell 37 shows such maxima in both cell types under the criterion's readings 1 and 2: RA 0.258 at 120 µm and AId 0.682 at 90 µm. These are clear maxima, not artefacts of the old plateau bug. The per-run average gives the same result. In round 1 I gave partially_reproduced. I now take the criterion as written, the same way the record treats table1-passive.
- **genomics-kcnc1l-paralog** (recorded reproduced, `assumed: true`; I would give partially_reproduced).
  - The presence half is supported in cell 130:
    - the three named loci are reciprocal best matches (scores 2098 to 2188);
    - each one's best human match is KCNC1;
    - each is 39 to 40% identical to its own species' KCNC1.
  - The absence half is not really tested. A search of NCBI genes named "potassium … subfamily C" cannot show that a gene is missing. The notebook itself says the legend's chicken and mallard KCNC1L loci are not found by this search, and the paper bases absence on synteny and the songbird genome regions having no sequence gaps.
  - The anole support is weak: 1006 to 1034 against a second-best of 963 to 987.
  - The assumption is stated in the record. The decision rule is reasonable for presence but not for absence.
  - The legend names about 15 KCNC1L loci by LOC ID. Testing those directly would be stronger than picking species.

Other outcomes:

- **table1-passive-minor-differences, not_reproduced:** I agree, and change my round-1 partially_reproduced. The criterion allows a partial outcome only when the pattern of significance holds, and cell 43 shows 40 C Rin p = 0.41.
- **figs1d-spine-areas, partially_reproduced:** I agree. Literally the criterion gives not_reproduced, but only D fails, and the paper's own D and p disagree with each other (cell 34).
- **Assumptions:** genomics-kcnc3-in-zebra-finch rests on choosing the local, BLAST-like alignment. That is stated and reasonable, since the Methods name BLAST and the global readings fall outside tolerance (cell 124). The evidence for the "missing N-terminus" part is thin: the local alignment starts at human residue 82, while the global alignment starts at residue 1 (cell 124).

### 2. Text the outputs do not support

- **Summary (cell 138):** "the Fig.1G sheet has six unlabelled cells outside its table". Cell 15 lists 12. Finding 9 was corrected to twelve; the Summary was not.
- **Cell 8:** "Three counts differ from Table 1: the 40 C passive properties have 11 RA cells (Table 1, 10) and 12 AId cells (Table 1, 12) …". 12 against 12 is not a difference, so only two counts differ.
- **Cell 131 and the genomics-kcnc1l-paralog notes:** "For the kakapo query two anole genes align back to KCNC1L". Cell 130 shows `genes_back_to_KCNC1L = 2` for the anole under all three queries, not only the kakapo one.
- **Finding 2:** "with the two values divided by ten the mean is 129.15 +- 8.81 and t = 3.280, Table 1's values".
  - The notebook replaces the two values with tau/Cm and does not divide by ten (cell 43). The mean comes out the same, but the text should describe what was run.
  - Table 1's mean is 129.08 (cell 14). Only the SEM and t match.
- **genomics-kcnc1l-paralog deviation:** "The paper does not list the species it searched". That is true of the search as a whole, but the legend names KCNC1L loci in about 15 species, and the claims file's `where` points to them.
- **README:** "two deposited 40 C input resistances are ten times their value" should read "ten times the value their tau and Cm give". The KCNC3 row says "Reproduced" without the assumption that the Summary marks.

Everything else I checked agrees with the printed outputs: all the other "**Result:**" sentences, the rest of the Summary, the README, and the record's notes.

**Round-1 reasons:** the `verifications.results` entries state my round-1 reasons accurately and in my wording, including the outcomes where I disagreed (table1-passive, figs1e).

### 3. Round-1 points

**Resolved:**
- Problem 1 (local_maxima): fixed in `zemel.py:322`. The RA 50 µm bin is a strict maximum by 0.00005 (cell 37).
- Problem 2 (figs1e): the outcome now follows the criterion's rule. See section 1 for the remaining disagreement.
- Problem 3 (table1-passive): accepted as not_reproduced.
- Problems 4 to 8: stated in the conclusions and findings.
- Problem 9 (kcnc1l): tested in part.
- Problem 10 (`two_way_anova` docstring): corrected.
- Problem 11 (gap cost): `align_identity` now uses 12/1 and the identities are unchanged.
- Problem 12: no change was needed.
- Section C: Fig.1G stray cells, Fig. 6B header rows, the README descriptions, the exact Mann-Whitney p (0.00019) and the per-run profile are all now printed (cells 5, 15, 37, 58).

**Remaining, bearing on a conclusion:**
1. figs1e should be not_reproduced on its own criterion.
2. genomics-kcnc1l-paralog: the absence half is not tested by an annotation search, so I would give partially_reproduced.

**Remaining, text only:** the Summary's "six", cell 8's "three counts", the kakapo-only statement, and the wording of finding 2.

### 4. Critical findings

No finding in the attempt record is rated `critical`.

I would raise **finding 1** (Fig.4H is a copy of Fig.4D) from major to critical. Cell 13 shows `Fig.4D == Fig.4H: True`. That is TEA data filed under the 4-AP label, and nothing in the sheet itself shows it; it only appears when the sheet is compared with Fig.4D or rebuilt from Fig4-SuppFig.1C and D. An analysis that takes the sheet as given gets t = 3.782 instead of 2.499 (cell 79).

Finding 2 (the tenfold Rin values) is right as major. The error shows in the same sheet through Cm = tau/Rin (cell 9, ratios up to 10.01).
