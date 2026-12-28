**Round 1 verifier report: doi:10.1523/eneuro.0140-19.2019, EBRAINS QDQJ-V0Z v1**

The notebook tests 19 claims and blocks 23, out of 42. My outcomes for the tested claims are 16 reproduced and 3 partially reproduced. I agree with all 23 blocks.

## A. Outcomes

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| table2-control-as-targets | reproduced | Cell 15: 6 of 6 within tolerance (heads 58.9%, necks 0.50%, shafts 40.6%, n = 1392 against 1396). |
| table2-control-ss-targets | reproduced | Cell 17: 6 of 6, n = 112. This depends on counting Symmetric 35 (M16 S3) on a spiny shaft; on a neck, necks become 1.79% and it is 5 of 6 (problem 2). |
| table2-1-control-cases | reproduced | Cell 19: 5 of 5. Heads are the largest AS target in every case, and 86 to 96% of SS are on shafts. |
| table2-2-control-type-target-association | reproduced | Cell 21: chi2 = 116.20, df 3, p = 5e-25, against 117.06 ± 11.7. The neck reading gives 116.27. |
| control-as-prefer-spine-heads | reproduced | Cell 23: Yates p = 9e-26, with 820 AS observed against 766 expected. Shares are 99.03% and 0.97%, both within tolerance. |
| control-ss-prefer-shafts | reproduced | Cell 25: Yates p = 9.2e-6 (aspiny) and 3.5e-15 (spiny), with SS in excess in both. All 4 shares are within tolerance. |
| fig4-control-type-by-target | reproduced | Cell 27: 8 of 8 under both readings of Symmetric 35. |
| fig5-control-single-multiple | partially_reproduced | Cell 29: 2 of 4. Single (93.4%) and AS+SS (1.93%) pass. Multiple is 6.63% (limit 6.05) and two AS is 4.34% (limit 3.96). See problem 1. |
| fig6-control-curvature-by-target | reproduced | Cell 31: means are 0.0522 and 0.0406. Heads against shafts gives Dunn p = 6e-10 (Bonferroni 1.9e-9) and two-group KW p = 6.5e-10. |
| table3-control-sas-by-target | reproduced | Cell 34: 18 of 18. With Symmetric 35 on a neck it is 15 of 18, which would be partial. |
| table6-cross-species-pattern | reproduced | Cell 36: 4 of 4 human values. The order holds in every column, with the human value largest for AS on shafts and smallest for SS on spines. |
| table4-control-as-shapes | reproduced | Cell 38: 5 of 5, n = 2561 exactly. |
| table4-control-ss-shapes | partially_reproduced | Cell 40: 4 of 5. Perforated is 4.72% against 3.9 ± 0.39, because of one synapse (6 against 5). |
| table4-1-control-cases | reproduced | Cell 42: 10 of 10, with perforated second in every case. |
| fig1c-control-horseshoe-more-in-ss | reproduced | Cell 44: Yates p = 3.9e-5. Horseshoes are 11.8% of SS and 3.9% of AS. Shares of 86.8% and 13.2% are within tolerance. |
| fig1c-control-type-share-by-shape | partially_reproduced | Cell 46: 4 of 5. The SS share of perforated is 1.95% against 1.6 ± 0.16, from the same single synapse. No fragmented synapse is SS. |
| fig8-control-macular-as-smaller | reproduced | Cell 48: the four-shape KW has p ≤ 3e-44 for all three measures, and macular has the smallest mean. Every pair has p ≤ 2.6e-6 under both readings. |
| table5-control-macular-ss-smaller | reproduced | Cell 51: macular is below perforated by 34% (area) and 37% (perimeter), and below horseshoe by 20% and 30%. |
| table5-control-sas-by-shape | reproduced | Cell 53: 21 of 21. |

**Blocked claims**

All 23 are blocked (data_missing).

| Claims | Reason |
|---|---|
| table2-ad-as-targets, table2-ad-ss-targets, ad-as-prefer-spine-heads, ad-ss-prefer-shafts, fig4-ad-type-by-target, fig5-ad-single-multiple, fig6-ad-curvature-by-target, table3-ad-sas-by-target, table4-ad-as-shapes, table4-ad-ss-shapes, fig1d-ad-type-share-by-shape, fig8-ad-macular-as-smaller, table5-ad-macular-ss-smaller, table5-ad-sas-by-shape | These need AD synapses only, so no part can be tested. |
| fig7-ad-fewer-as-on-spine-heads, fig7-ad-more-as-on-shafts, fig7-spine-necks-no-difference, fig7-ss-targets-similar, sas-size-by-target-control-vs-ad, ad-interindividual-variability, fig1b-ad-more-fragmented-as, fig1b-other-shapes-not-different, fig8-as-size-control-vs-ad | These compare AD with controls. Only the control side exists, and the tested claims already cover it. The comparison itself cannot be tested. |

I queried the archive's file list myself. It has 77 non-empty files: 30 xls, 30 txt, 15 seg and 2 pdf. All data files are under AB1, AB2, IF10, M16 and M17, with nothing for IF1, IF2, IF6, VK11 or VK22. The EBRAINS description also names only the five control cases.

## B. Problems

1. **[affects a conclusion] Cell 29, fig5: the outcome depends on which annotations are used.**
   - With every annotation used, there are 18 AS+AS pairs, 8 AS+SS pairs and 1 AS triple.
   - Leaving out the Notes column of M16 stack 3 gives 15 and 8 pairs. Those are exactly the 30 and 16 synapses the claims file derives from the paper, and all four values then pass (5.91, 3.62 and 1.93%; single 94.1%).
   - The paper probably missed those three pairs, but that is an inference. Using all annotations is the sounder default, and the conclusion should state this dependence.
   - "Multiple" includes the AS triple, while the paper's 5.5% is just 3.6 + 1.9. Without the triple it is 52/829 = 6.27%, still outside tolerance.

2. **[affects a conclusion] `target_of`, cells 17 and 34: Symmetric 35 is assigned using the paper's own table.**
   - It is placed on a spiny shaft because Table 2-1 requires that, so its agreement with Table 2 is partly circular.
   - The assumption is stated, both readings are shown, and I find it reasonable. Table 3 also supports it: the single SS on a neck measures 19,189 nm2 against 19,199 printed, which the other reading breaks.
   - table2-control-ss-targets and table3-control-sas-by-target are "reproduced" only under this assumption, and the conclusions should say so.

3. **[affects a conclusion] Claims file: three criteria do not define a partial outcome.**
   - They are fig5-control-single-multiple, table4-control-ss-shapes and fig1c-control-type-share-by-shape. Each says only "reproduced when every/all values are within tolerance".
   - My "partially_reproduced" for these three is a judgement: most values and the qualitative pattern hold.

4. **[does not affect a conclusion] Cells 40, 46 and 53: one synapse causes both shape misses.**
   - Symmetric 262 of AB1 is tagged "perforada", but Table 4-1 counts it as horseshoe-shaped.
   - Cell 53 shows that the paper's Table 5 means fit the dataset's tags (6 and 15), not Table 4's counts (5 and 16). The inconsistency therefore lies within the paper.

5. **[does not affect a conclusion] Cells 7 and 12: the frame explanation is incomplete.**
   - 65 synapses are included in "Espacial" but excluded in "Morfologia y Post", and 54 of the 3477 have no match in "Espacial". Neither is explained.
   - The inclusion flag is not checked against the frame geometry. The choice of sheet rests on matching the paper's counts, which is strong evidence (2561 and 127 exactly).

6. **[does not affect a conclusion] `multiplicity`, cell 29: two undocumented choices.**
   - A synapse that names itself as partner would be counted as an AS+AS pair. My synthetic test confirmed that such one-member groups can arise. The annotation counts in cells 8 and 29 fit fully reciprocal pairs, so this appears not to occur here.
   - Group members are counted as being on heads without checking their target tag. One such synapse exists (829 against 828 tagged "head").

7. **[does not affect a conclusion] Cells 8 and 9: some doubtful tags are kept.**
   - Asymmetric 232 and 313 of M16 S3 are annotated as the same synapse, and both are counted. This is shown, and it matches the paper's M16 counts.
   - Two synapses tagged "duplicated" and two tagged "warning" are never examined.

8. **[does not affect a conclusion] Cells 23, 25, 31, 44 and 48: synapses are pooled as independent.**
   - They come from five people. This follows the paper and the criteria.
   - By case, the curvature difference between heads and shafts is clear only in AB1 and M16 (KW p = 0.86, 0.36 and 0.22 in AB2, IF10 and M17).

**What I checked and found sound**
- Every measured number derives from the loaded tables. Typed-in values are the paper's targets and the Table 6 species values, which are labelled as outside input.
- `dunn` equals Kruskal-Wallis for two groups on synthetic data (z² = H), and the tag parsing works on test strings.
- From the paper's counts, `chi2` gives 117.06 without correction, and 0.7099, 0.024 and 0.039 with Yates' correction. This confirms the claims file's reasoning.
- Units and the direction of the shrinkage correction are supported by the Table 3 and Table 5 matches.
- I found no misreading of the paper in the claims file. The control-case values match the extended data tables.
- There is no train/test split, and the paper states no chance level.

## C. What I could not check

- **Protocol and archive pages.** `docs/protocol.md` and `docs/archives/` are not in the directory I was given. I worked from the task text and the public EBRAINS endpoints.
- **Shared-head groups.** I could not inspect individual groups. A printed list of the 27 groups, with each member's name, target tag, and tag or note text, would settle problems 1 and 6.
- **Inclusion flags.** A table of the 65 "Espacial only" synapses with centroids and both frames' limits on all six sides would help, as would a list of the 54 unmatched ones.
- **Tags against the EspINA sessions.** Only one of 15 sessions was compared (107 of 116 matched, with no record for nine). The same comparison for AB1 stack 2 and M16 stack 3 would test Symmetric 262, Symmetric 35 and the Notes pairs.
- **Shape and target calls.** They cannot be verified, because the dataset has no image stacks.
- **AD data elsewhere on EBRAINS.** My search queries returned 404, so I can only say that this dataset has none.
- **Figures.** Only the legends were available.
