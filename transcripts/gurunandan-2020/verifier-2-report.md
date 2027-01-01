**Round 2 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

Cell numbers are zero-based indices in the current notebook. The claims file has 32 claims and the attempt record 32 outcomes, in the same order: 17 reproduced, 7 partially reproduced, 4 not reproduced, 4 blocked. The README and Summary tables match the record.

I did not download the dataset or re-run the notebook. The notebook now prints every laterality index (LI) in cell 4, so I recomputed these from that table for all five selections:
- the Figure 2 and Figure 4 W and V;
- the rank-based F of Figure 5I;
- all joint-distribution percentages.

Every value I compared with a printed one agrees.

## 1. Outcomes and assumptions

**I agree with all 32 outcomes.**

- **fig5ib-comprehension-production-dissociate (changed to partially reproduced): agree.**
  - My separate SVD version of the `cov.trob` algorithm gives index values 0.1975 and 0.2752, a rise of 39.3%, as in cell 95. That is outside 42.64 to 52.12.
  - The criterion names "the default of common plotting software", so using the default stopping rule is reasonable.
  - The converged fit (43.62%) would pass. The conclusion says so.
- **fig2a-modality-differences (partially reproduced): agree.** It is the outcome most open to the choice of selection; see section 3.
- **exp2-ln-proficiency (not reproduced): agree.** The attribution to the deposited column is well supported (section 4).
- **Blocked claims: agree.** The corrected search in cell 12 still finds nothing.

**Assumptions.** Ten outcomes have `assumed: true`, and each states its assumption.

| Outcomes | Assumption | Reasonable? |
|---|---|---|
| fig2a-modality, fig2a-variable, fig2b-variable, fig3b-correlation, fig3a-q, fig3b-q, fig4a-ldi, fig4b-ldi | Yellow-marked LIs are left out | Yes. In Experiment II this returns the printed W and V exactly (cells 40, 70). |
| fig5ib-dissociate | Robust ellipse with the default stopping rule | Yes |
| fig5iia-converge | Both of the above | Yes |

- fig2a-variable has the same outcome under all five selections (cell 43). Its flag is justified only by the alternative way of comparing SDs, which its note explains.
- The unlabelled final samples are not flagged, but are stated as deviations. That is acceptable, because the outcomes agree over all scanned subjects.

## 2. Sentences the outputs do not support

No "**Result:" conclusion has a wrong number. These sentences need changes:

1. **Cell 16:** "`marked+rule` is probably what the authors used: only with sub-25's unmarked value also out do the tests of Figure 4A and the basic group's F of Figure 5 equal the printed ones."
   - The second half is right. The first does not follow, because `rule` also drops sub-25.
   - By my recomputation `rule` gives the same W (584.5, 41, 88, 53.5) and F (11.73). Cells 67 and 86 print identical p-values for the two selections.
   - My round-1 point B4 made the same error.
2. **Cell 16:** "Four other selections are run for every claim". **README:** "the notebook gives every claim's outcome and values under five selections". This holds only for the 23 LI claims, not for the proficiency, matching, accuracy or blocked claims.
3. **Cell 110:** "ds003545 lacks images of one session for four subjects who have LIs." Cell 10 shows only some runs of session 1 missing: 4, 3, 2 and 2 runs. "Lacks some session 1 runs" would be right. The record's finding words this correctly.
4. **Cell 105 and the fig5iia-converge note:** "so only the index shows convergence". The centroids also come closer, from 0.229 to 0.104 (cell 104). "The distances between points do not show convergence" would be right.
5. **Record, scanner finding:** 11 adolescents "were scanned on a Prisma in both sessions, as participants.tsv and the image sidecars say".
   - Cell 15 counts 21 Prisma sessions for 11 subjects, not 22. The gap fits sub-23 session 1, whose compL1 images are missing (cell 10).
   - The finding also names no cell, although cell 15 is tagged `finding-scanner`.
6. **Record, exp1-ln-proficiency deviation:** "Two of the 14 basic subjects (sub-26, sub-27) have no score." Cell 20 prints only "n 12 of 14". The subject names are not printed.

Two statements cannot be checked from the outputs. The quoted `derivatives/README` sentence is never printed. The README's "It takes under a minute" is not printed either, though the cell timestamps, about 21 s in total, support it.

**My round-1 reasons in the record.** They are my wording or faithful condensations, with no change of meaning. One entry could mislead: fig5ib-dissociate shows `agrees: true` with `outcome: reproduced`, while the outcome is now partially reproduced. The response explains the change, but `agrees` refers to the earlier outcome.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, `Ln_ses-02` | Resolved. The failure is attributed to the column, and the subset is called post hoc. |
| B2, dependence on the ellipse | Resolved in cells 96 and 105, the README and the notes |
| B3, dependence on selection | Resolved. Values are printed for each selection, and the eight dependent outcomes are listed correctly. |
| B4, Experiment I selection | Addressed as I asked, but my point was overstated (section 2, item 1) |
| B5, printed W of Figure 2A | Resolved. Cell 37 prints p = 0.0208 for 56 and 57 values, and the label exchange is a finding. |
| B6, robust fit | Resolved. The outcome was changed, and five tolerances are printed. |
| B7, Experiment I sample | Resolved. It is called an unconfirmed assumption. |
| B8, `.wav` pattern | Resolved |
| B9, code 0 for wrong and missing | No action was needed |
| B10 and B11, claims file | Open. The record says both were put to a reader. I was not given that questions file. |
| Request for an LI table | Resolved in cell 4 |

**What remains that bears on a conclusion**

- **fig2a-modality-differences.**
  - The evidence cannot separate `marked+rule` (partially reproduced) from `rule` (reproduced; p = 0.036 and 0.038).
  - Neither returns the printed W of 1998.5: they give 1741.5 and 1827.5.
  - Cell 38 already discloses the `rule` result. Only cell 16 needs correcting, and the outcome stands.
- **fig5iib-reading-speech-converge.** The claims file requires a "significant fall in cluster separation". The paper says only "post-training change", beside "converged further". If only significance were required, the outcome would be partially reproduced (cell 107).
- **fig4b-ldi-increase, fig2b-variable and fig3b-q.** The claims file says the final sample of 19 is the one to analyse. The printed Experiment II statistics are returned by all deposited subjects, not by the 19. These three outcomes would change under `final`.

**One further point on the claims file, with no effect on an outcome.** Block MODTEST says the printed p of reading against speech "follows from neither" test. That assumed 76 values per modality. With the deposited 78 and 80 values, W = 3840 gives p = 0.0123 (cell 40), which matches the printed 0.012.

**Not verifiable here:** the yellow marks at source, the LIs themselves, and values shown only in the figures.

## 4. Critical findings

One finding is rated `critical`: **number 1**, `Ln_ses-02` in ds003545.

- **Named cell.** `finding-ln-after-repeated` is cell 9. It shows 46 for all eight subjects from sub-17 to sub-24, with scores before training from 40 to 75. The longest run of one value is 8, against 2 in the column before training.
- **Rest of the statement.** The means (58.00, and 60.84 against 62.89 in the paper) and the significance with and without the eight are in cell 26, not cell 9. All are correct. The finding should also point to cell 26.
- **Further support.** If the paper's 62.89 is the mean of these 19, the five affected subjects must average about 53.8 after training, not 46. The deposited values therefore cannot be the ones behind Table 1.
- **Rating: I agree with `critical`.** The repeated value is visible to someone who reads the column. However, no output or note from the files flags it, the values are plausible scores, and a paired test runs normally and gives the wrong answer on a main result.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.

I would not raise any other finding to `critical`.
