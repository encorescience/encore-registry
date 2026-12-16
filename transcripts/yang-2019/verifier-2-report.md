**Verifier report, round 2: yang-2019-01 (doi:10.1093/cercor/bhz324, EBRAINS 93YQ-6QM v1)**

Counts come from the claims file and the attempt record. There are 33 claims and 33 outcomes, with matching ids:
- 14 blocked
- 12 reproduced
- 5 reproduced with `assumed: true`
- 1 not_reproduced
- 1 partially_reproduced

Cell indices below are 0-based positions in the re-executed notebook.

**1. Outcomes and assumptions**

I agree with 32 of the 33 outcomes. For fig6 I agree with the substance, with one reservation (below). Points that need comment:

- **fig1ij, fig3a, fig3b-ct, fig3b-cc, fig3c, fig3d, fig4b, fig4c, fig4e, fig5 amplitude, kinetics, supp5:** agree. fig3a (CC part), fig3b-cc and the kinetics groups with 5 or fewer connections cannot fail at their n, and the notes now say so.
- **fig4f-ct-mepsc-amplitude-unchanged, not_reproduced:** agree. ACh against ACh with DHbE gives exact two-sided p = 0.0156, with all 7 cells rising (cell 56). The criterion requires neither comparison to reach P < 0.05.
- **supp4-cc-mepsc-dhbe, reproduced, assumed:** agree, and the assumption is stated.
  - The claims file names a normal approximation as a reading without giving its sidedness. One-sided is consistent with its exact one-sided reading.
  - The result is fragile. There are 4 cells, the exact one-sided p is 0.0625 (its floor at n = 4), and with a continuity correction p = 0.0502 (cell 59).
  - The amplitude half is an absence test that cannot fail at n = 4. It also uses only the first 30 to 61 listed events; this is stated.
- **fig5e-cc-cv-failure-up, reproduced, assumed:** agree within the letter of the claims file. It rests on two stacked assumptions, both stated:
  - It uses reading W, the workbook's values.
  - The CC-interneuron failure rate passes only under the one-sided normal approximation: p = 0.0455, against exact one-sided 0.0547 and continuity-corrected 0.0542 (cell 71).

  On the values recomputed from the sweeps (reading R), neither set of changes holds.
- **fig5-cc-ppr-up, fig7ab, fig7b, all reproduced, assumed:** agree. Each rests on reading W, which is stated. The new noise-bias analysis (cell 68) and the column matching (cell 80) make W a reasonable choice.
  - The match is weak for the failure column: the "washout" failure values lie 5.7% from the recomputed third condition against 6.9% from control.
  - For the CV and PPR columns the match is clear: 0.12 against 0.32, and 0.040 against 0.23.
- **fig6-ct-uepsp-enhanced, partially_reproduced:** agree on substance.
  - The criterion's reading (b) is that every connection changes in the stated direction. Under reading W, together with the means being within tolerance, that is the condition for reproduced (cell 77, all four "True").
  - So the downgrade rests only on the dataset holding 4 of the paper's 7 connections. The record does not state this as the reason and does not mark it as a judgment. It should do one or the other.
- **Blocked claims:** agree with all 14. Two remarks:
  - **supp3-foxp2 (data_missing):** the notebook shows only that no file *name* refers to a stain (cell 22). The image viewing is "not run in the notebook, and not the basis of the block". On what the outputs show, the reason is metadata_insufficient. To keep data_missing, the image check needs to be in the notebook.
  - **fig1cdg (and the search for voltage-clamp recordings):** cell 23 finds 0 notebooks with "voltage clamp" or "VC". The 29 mEPSC notebooks (those naming TTX) are voltage-clamp recordings, so this search cannot detect such experiments. The block still stands, but this is not evidence for it.

**2. Sentences the printed outputs do not support**

- **Cell 88 (Summary):** "the peak reading matches the authors' stored values within about 1 mV". This holds for the 1 mM applications, which are within 0.43 mV (cell 8). For the 30 uM applications, cell 8 gives a peak difference of up to 2.64 mV, and cell 5 says up to 3.4 mV.
- **Cell 88 and the README:** "no immunofluorescence images" and "The dataset holds no immunofluorescence images". Cell 22 shows only that no file name mentions a stain.
- **Cell 57 and the fig4f notes:** "The paper's printed P = 0.0781 equals the control against ACh value here."
  - The numbers are right, but the paper prints 0.0781 for ACh against ACh with DHbE and 0.4258 for control against ACh (Fig. 4F legend). So the match is with a different comparison than the paper's, and the sentence reads as agreement. It should say so.
  - The notes also say "see the findings", but no finding covers this mismatch.
- **Cell 75 and the kinetics notes:** "All other comparisons give p >= 0.15". The CC-interneuron latency has p = 0.1484 (cell 74).
- **Attempt record notes, details not shown in any output:**
  - fig1ab: the "3 CC, 3 CT, one FS and one cell without a type" breakdown of the 8 notebooks, and "the other 25 … are dose-response series".
  - fig1cdg: "the 55 that name atropine are the 1 mM … and dose-response series".
  - fig1efh: "those naming TRO or PIR are paired recordings and mEPSC recordings".
  - fig7c: "the 18 naming DHbE are mEPSC recordings and 1 mM ACh experiments, none a paired recording". Cell 23 lists the 18 names only. Some match the mEPSC and nicotinic cells by name; 22022019 B, 28022019 D, 13032019 B and 09012019 A are not accounted for.
- **README:** "about twelve minutes". Cell 89 shows 14.8 min.
- **Findings 9 and 12** are stale duplicates of findings 8 and 11. Finding 12 gives "Spearman r 0.60" for CV in ACh, but cell 12 prints 0.72 (finding 11 has 0.72). They should be removed.

All other "**Result:**" sentences (cells 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 65, 69, 72, 75, 78, 81, 84, 87) match the printed values.

The verification entry states my round-1 reasons in my own words, accurately, including my outcome and blocking reason for each claim. Its account of B6 to B10 is faithful.

**3. Round-1 points**

Resolved:
- **B1 (fig4f file):** three files hold the same 7 values, and the waves are labelled control, ACh, DHbE in that order. The Numbers summary agrees (cell 56).
- **B2:** supp4 is now tested.
- **B3:** the FoxP2 folder is inventoried (cell 21).
- **B4:** the M4 RECEPTOR header is printed (cell 14), and the column matching is shown (cell 80).
- **B5:** the noise bias explains the PPR divergence between R and W (cell 68).
- **B6 to B10:** all resolved.
- **Section C outputs:** all printed, except the raw HEKA files, which were not read; this is stated.

Remaining points that bear on a conclusion:
- supp4 and fig5e hold only under the uncorrected one-sided normal approximation. fig5e additionally rests on reading W.
- fig5e, fig7ab and fig7b still differ between R and W for CV and failure rate. The noise bias accounts for the PPR differences, not for these. They are disclosed as assumptions.
- fig6 meets the criterion's "reproduced" condition under reading W on the 4 available connections; the reason for rating it partial needs to be stated.
- The fig4f p-value pairing with the paper (section 2).
- The supp3 blocking reason (section 1).

**4. Critical findings**

No finding in the attempt record is rated `critical`. None of the 13 gives `versions` or `fixed_in`.

On the non-critical ratings: I would keep finding 4 (finding-tro-column, cell 18) at `major`. The workbook labels ACh with PIR and TRO as "TRO", but the folder listing shows there is no TRO-only file, so the files do reveal it.

Findings 5 and 6 (minor) name no notebook output. Cell 11 does show the `sweep0` problem: `sweep0` equals the stored average in 84 of 86 files. Finding 5 should name that cell.
