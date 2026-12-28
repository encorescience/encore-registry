**Round 2 verification: Bayles et al. 2019, SPARC:372 v1**

Cell numbers are 0-based indices in the current `reproduce_bayles_2019.ipynb`; "reads" means `reads_bayles_2019.ipynb`. They differ from the round-1 numbers. I read code and printed outputs only and re-ran nothing.

## 1. Outcomes and assumptions

The claims file has 36 claims and the attempt record has 36 outcomes, in the same order: 19 reproduced, 3 not reproduced, 14 blocked. **I agree with all 36.**

| Claims | Agree | Basis |
|---|---|---|
| rnaseq-depth-and-mapping | yes, weak on mapping | Reads cell 6: 74.53 M single reads; 97.26% mapped, 85.13% uniquely mapped. The criterion asks for 12 samples and mapping has 11. The mapped rate (ii) alone satisfies the criterion, so the missing library is very unlikely to change the outcome. |
| gene-filter-count | yes, retained genes only | Cell 53 |
| fig1b-ne-higher-female-ventricles, fig1b-base-to-apex-gradient | yes | Cells 29, 32 |
| fig1c-right-atrium-ne-ach | yes, only at n = 5 | Cell 35: p = 0.0019 and 0.026 with five females; 0.19 and 0.65 with six |
| fig1c-ne-ach-ratio-unchanged, ne-higher-every-region | yes | Cells 37, 40 |
| heart-no-dhpg | yes, not reproduced | Cell 43: 7 of 72 above zero |
| stellate-no-dhpg | yes | Cell 45: all 23 are ND |
| both table1 claims | yes | Cells 48, 50 |
| fig2-mds-separates-sexes | yes | Cell 56 |
| sympathetic-genes-highly-expressed, top100-genes-same-in-sexes | yes | Cells 59, 61 |
| de-counts-fdr05, both table2 claims, autosomal-fold-differences-small | yes | Cells 64, 67, 70, 72 |
| catecholaminergic-genes-no-difference | yes | Cell 75 |
| neurotransmission-genes-no-difference | yes, not reproduced | Cell 77: Htr3b has FDR 0.0289 |
| vmat1-low-vmat2-high | yes, not reproduced | Cell 80: Slc18a1 is 4.04 or 4.69 CPM, limit 3.85 |
| table3-overlap-with-mouse | yes | Cell 83 |
| fig5-th-protein-no-difference | yes, blocked | Cells 87, 88: apex p crosses 0.05 with the analysis choices (14 of 32 below) |
| no-pathway-enrichment, top-genes-match-earlier-studies | yes, blocked | The paper gives no criterion |
| body-weight-sex; nine qPCR claims (fig3, fig4, qpcr-agrees-with-rnaseq); sprague-dawley-no-sex-difference | yes, blocked | Cells 10, 23 and 25; for Sprague Dawley, no data in the dataset |

**Assumptions (`assumed: true`, three outcomes).** All are stated and reasonable.
- **fig1c-right-atrium-ne-ach:** Female Rat 3 is taken as the omitted atrium. It is the only omission that matches Figure 1C, and the all-six result is given beside it.
- **heart-no-dhpg:** any value above zero counts as detected, which is the criterion's own rule.
- **sympathetic-genes-highly-expressed:** four genes and a top-100 cut, taken from the claims file.

**Claims file.** I found no misreading of the paper. The O6 ambiguity remains (use all values, against five females in the criterion). The record says it has been raised as a question.

## 2. Sentences checked against the outputs

The numbers in the conclusions, Summary, README and record notes match the outputs, except as follows.

**Not supported as written**
1. **Record, qPCR finding:** "Each panel of the images holds two bars, an error bar for each and asterisks, and no points."
   - Cell 25 shows asterisk-sized marks in only 7 of 18 panels (5 stellate, 2 SCG).
   - It counts one separate error bar per panel; the male one is inferred to be joined to its bar.
   - The response to fig3-qpcr-higher-in-males repeats the error. Cell 26 has it right ("up to two small ones").
   - "No points" is also limited by the method: `panel_marks` samples every fourth pixel and ignores marks of 8 sampled pixels or fewer.
2. **Cell 89:** "The means per heart on optical density with the main band, 0.47 in males and 0.36 in females, are the nearest to Figure 5B". The record note says the same.
   - This holds only among the four default readings.
   - In cell 88, a window 2 pixels wider gives 0.49 and 0.38, which is nearer (apex p = 0.060).
   - A 41-pixel lane with both bands on optical density gives 0.48 and 0.41, about as near, with apex p = 0.047. This strengthens the case for blocked.
3. **Cell 81:** "The size of the miss is 15%", and the record's "Only the value of Slc18a1 misses, by 15%". This is reading (a) only. For females, reading (b), the miss is 34% (4.69 against 3.5).
4. **Record, Table 3 finding and note:** the mouse values "match a run without sFST5 and sFST6" and are "as in Table 3".
   - Kdm5c is -0.53 against -0.52.
   - The FDRs, which are not compared, differ. Eif2s3y is 1.2e-11 in cell 83 and 2.3e-10 in Table 3; Kdm5d is 5.9e-10 and 3.1e-9.
   - Cell 84's "close to" and "seems to" are the right strength.

**Needs a qualifier**

5. **README:** "The first reads of each file map at the same rate as reads from its middle." Reads cell 7 shows this for 11 of 12 libraries, and only after the same bases are masked (83.71% and 83.54%). Unmasked first reads map at 97.17%.
6. **Cell 92:** "minimap2 on 4000 pairs per library" omits that one library is missing.

**Stated without a printed output**

7. Cell 22 and the report finding say the report has "the same filter rule". Cell 21 prints the 0.3 CPM count but not the "at least 5 samples" part. "The manifest calls it additional experimental information" is not printed either.
8. Cell 82: the name "MvsF10samples_mouse", the RIN below 6 for two mice, and the SPARC:208 report are not printed.
9. Cell 10: "readme: 13 female, 11 male" is typed into the code, not read from the readme.
10. Record, sprague-dawley-no-sex-difference: the Pennsieve and Europe PMC searches appear in no output.
11. README run times ("About a minute", "About eight minutes") are not printed in full.

**My round-1 reasons.** They are stated faithfully, mostly verbatim, with points from my section B merged into the matching claims. Two parts of my fig1c reason are left out: that omitting any other female gives p > 0.2, and that the paper reports no exclusion. Both are in the notebook. My hand-calculated Grubbs value for NE (1.92) is correctly replaced by the computed 1.91.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 omitted atrium | Resolved. Both results, the circularity and Grubbs' test are stated (cells 15, 36). |
| B2 circular filter test | Resolved (cell 54). |
| B3 blot choices and saturation | Resolved by cell 88, apart from the "nearest" sentence (item 2 above). |
| B4 mapping rate | Resolved. It is called weak evidence, and a middle block was added. |
| B5 gradient | Resolved. The left-ventricle p and the Greenhouse-Geisser correction are given (cell 33). |
| B6 DHPG noise | Resolved in the record; no detection limit was found (cell 7). |
| B7 lane covariate | Resolved (reads cell 11). |
| B8 report of another run | Resolved as far as the files allow (cells 21, 22). |
| B9 ten mice | Resolved; the wording in the record is slightly strong (item 4). |
| B10 Bardsley data | Resolved (cell 91). |
| B11 lane pairing | Resolved (cell 85). |
| B12 PCR images and search scope | Search resolved. The images are characterised but not displayed; the author cites an entry rule. |
| C: sheet headers, workbook texts, unmatched labels, blot sensitivity, second read block | Resolved (cells 7, 77, 88; reads cell 7). |

**What remains that bears on a conclusion**
- **No outcome changes.** The one conclusion cell that needs correcting is cell 89 (item 2), and its verdict stands. Cell 81 should say that 15% refers to reading (a).
- **Only the authors can settle** which right atrium was left out and why, the DHPG detection limit, and the densitometry method.

## 4. Critical findings

**No finding is rated `critical`.** Of the 15 findings with a severity, 5 are major and 10 are minor. I see none that should be raised to critical:
- **Sex of `sub-Female-Rat-1`:** contradicted by its own id (cell 10).
- **Unmarked sixth atrium:** changes a main result, but it is visible as six values against the paper's n = 5. Major is right.
- **Wistar strain entry:** contradicted by the dataset's title and changes no analysis here. I would rate it minor, not major.

**Cell pointers.** The qPCR finding names `finding-qpcr-values-missing` (cell 23), but its statement about panel contents is shown by `check:pcr-images` (cell 25). The Western blot finding names the same cell, which shows only that no densitometry term was found; the blot images are in cell 86. The chromosome Y evidence in the sex finding is in cell 4, not the named cell 10.
