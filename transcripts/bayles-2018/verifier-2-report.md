# Verification report, round 2: Bayles et al. 2018, SPARC:208 v4

The claims file has 35 claims, and the attempt record has 35 outcomes with the same ids. They are 16 reproduced, 5 partially reproduced and 14 blocked. The README, the notebook summary, the result cells and the record agree on every outcome. I did not re-run the notebook or download data.

## 1. Outcomes

**I agree with all 35 outcomes.**

| Claims | Assumption the outcome rests on | Stated? | Reasonable? |
|---|---|---|---|
| figs1-scg-normalization | Bound of 0.022 | Yes | Yes. It comes from the claims file. |
| fig1-sympathetic-genes-high | Cut at 100 genes | Yes | Yes, but the outcome depends on it: 9 of 10 pass at 200 and 10 of 10 at 400 (cell 30). |
| top100-genes-same-in-sexes | Overlap of at least 90 | Yes | Yes. The overlap is 94. |
| table1-right-atrium-dhpg-ach, dhpg-right-over-left-atrium-females, dhpg-ne-ratio-atria-ventricles, combined-atria-higher-in-females | The three red-marked DHPG values are left out | Yes, with the all-values result | Yes. The workbook says "RED text = outlier", and leaving them out gives Table 1's DHPG means and SDs (cell 14). |
| combined-atria-higher-in-females | Also, only mice with both atria are used | Yes | Acceptable, but weak. DHPG p is 0.25 and 0.30 if one atrium is allowed (cell 76). |

- **Departure from the claims file.** The four neurochemistry outcomes do not follow note O6 ("All values present in the dataset are used").
  - Followed literally, O6 gives not reproduced for the first two and partially reproduced for the other two.
  - I accept the departure because O6 fits poorly with the paper's n = 4–6. It is disclosed, but a reader of the claims file still has to settle it.
- **Unflagged assumption.** table1-other-cardiac-no-sex-difference and table2-stellate-no-differences use Student's t-test, which O4 calls an assumption. Neither has `assumed: true`. It is stated under deviations and is reasonable. For the stellate claim, the support cited is the legend of the cardiac table; `Table_2_stellate.docx` was not consulted.
- **rnaseq-depth-and-mapping.** Blocked is acceptable. If "raw reads" means the SRA reads, the claim cannot come out as reproduced, and the record says so.
- **Claims file.** Apart from O6, I found no misreading of the paper that changes an outcome.

## 2. Sentences against the printed outputs

The "Result:" cells match their outputs, apart from one slip in cell 71. These sentences are not supported, or only partly:

| Where | Sentence | Problem |
|---|---|---|
| README | "It takes under a minute." | The cell timestamps run from 17:12:04 to 17:13:11, about 67 seconds. |
| Cell 0, cell 95, README checks, record deviations | "the legend in the dataset's `Table_1_atria_ventricles.docx` says 'unpaired t test'" (cell 95: "which the dataset's Table 1 names") | No cell prints this legend. The file is only checksummed (cells 1 and 7). The README does not repeat the sentence. |
| Cell 8 | "the readmes of the earlier versions differ from it" | Cell 7 prints only that no version has a matching checksum. It does not show whether the API gives a readme checksum for versions 1 to 3. |
| Cell 0 | "the metadata sheets and the readme differ" | Same limit. A missing checksum would look the same as a different file. |
| Cell 0 | "where the two differ the outcome is marked as assumed" | The README and record mark it. The notebook's own summary (cell 95) does not. |
| Cell 71 | "With four to six animals per group" | The ten comparisons have 5 or 6 per group (cell 70). Four occurs only after the shared samples are dropped. |
| Cell 19 | "The gene ontology analysis named in the readme is in no file." | Cell 18 searched the file manifest, one PDF and the workbook headings. The two supplement PDFs and the CSV files were not searched. The same limit applies to "No file holds per-animal qPCR values". |
| Findings 4 and 5 | `versions` 1 to 4 | Only version 4's files are listed (cell 3). Matching workbooks do not show that versions 1 to 3 held no other file with these data. |
| Finding 8 | "the readme and the paper say 16 to 19 weeks" | The finding names no cell. Cell 3 prints "19 weeks", but the readme's text is not printed. The paper does say 16–19. |

The STAR memory figures (30 GB and 12 GB, cell 90 and record) are not outputs. The 12 GB is labelled a rough estimate.

Three findings also draw on cells they do not name:
- **Finding 1:** its last sentence rests on cells 70, 73 and 79.
- **Finding 3:** its p-values are in cell 64.
- **Finding 5:** the missing tissue weight is in cell 5 and the removed genes in cell 24.

**My round-1 reasons** are recorded faithfully, close to verbatim, for all 35 claims. `agrees: false` on gene-filter-counts is consistent with the change of outcome the author describes. Two gaps remain:
- My problem 6 called the shared measurements "a real data-integrity problem" and said the affected tests hold without them. The record keeps only the remark about the two looser pairs.
- The cell numbers quoted from round 1 refer to the stripped copy and no longer match this notebook. For example, "cell 26" for figs1 is now cell 27. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Outcomes depend on exclusions | Resolved by disclosure. All three outcomes for right atrial ACh are given (cells 64 and 65). |
| 2. Combined atria need complete cases | Resolved by disclosure. The result is called weak (cell 77). |
| 3. Circular gene count | Resolved. The outcome was changed and the filter edge is shown (cell 24). |
| 4. Fourth red cell | Resolved. D9 is the ratio of male mouse 3, right atrium, which is already excluded (cells 5 and 73). |
| 5. NE of male mouse 3 | Resolved (cells 14 and 15). |
| 6. Shared measurements, looser pairs | Resolved (cells 10 and 11). |
| 7. Reference sample explains the factor difference | Resolved (cell 28). |
| 8. Sheet 2 lists 101 and 102 genes | Resolved (cell 36). |
| 9. Read subsample | Answered, not run. The reason is stated. |
| 10. Checksums for five of nine files | Resolved. All nine are compared, apart from the overstatements above. |
| 11. Note O6 | Open. It is said to be in `questions/bayles-2018.yaml`, which I was not given. |

**What still bears on a conclusion:**
- **O6 and the authors' exclusions.** The four neurochemistry outcomes depend on them.
- **Right atrial ACh.** The paper's significant difference needs an undisclosed removal (p = 0.132 with the value, 0.040 without).
- **Combined-atria DHPG.** It rests on five males and four females. In its favour, reading (b) also passes when male mouse 3's ACh and NE are dropped (p = 0.041, 0.0065 and 0.0012, cell 76). Cell 77 does not mention this.
- **The cut of 100 genes** in fig1-sympathetic-genes-high.

One gap does not change an outcome. The stellate tests were repeated without the left ganglia of female mice 3 and 5, but not without the right ones, although the files do not say which was measured. I estimated this from the printed means and SDs. Dropping the right values gives p from 0.32 to 0.77 for the unpaired comparisons they enter, so the outcome holds.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the four pairs of neurochemistry samples that share one catecholamine measurement.

- **Does the named cell show it?** Yes. `finding-shared-hplc` is cell 10.
  - **Ventricles:** the NE and DHPG amounts are identical for male mouse 4 left and female mouse 4 right (43.6158524 and 7.37685173). They are also identical for male mouse 5 left and female mouse 5 left (52.0183222 and 9.60554807). Tissue weights and ACh differ.
  - **Stellates:** in female mice 3 and 5, left NE, DOPAC and DA are the right values times 0.997335 and 0.994063, with a spread of about 1e-16.
- **"The outcomes here do not change without them."** Supported by cells 70, 73 and 79, not by cell 10. For the stellates only the left side was dropped; see section 3.
- **Versions.** Supported. Cell 7 shows the same workbook checksum in versions 1 to 4. No `fixed_in` is given, and none is indicated.
- **Rating.** `critical` is right. One measurement is deposited as two samples, in two cases across animals of different sex, and no note or mark in the notebook's outputs flags it. An analysis that takes the values as given counts it twice. The small effect on this paper's outcomes does not change that.

I would not raise any other finding to `critical`. The Table 3 exchange (number 2) is visible against Sheet 1, and `major` fits.
