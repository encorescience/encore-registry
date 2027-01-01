**Round 2 verifier report: Al Roumi et al. (2023), ds004483 and ds004482**

The claims file and the attempt record both hold 54 claims. The record has 27 reproduced, 13 partially reproduced, 7 not reproduced and 7 blocked. These match the grades printed in the two notebooks. "Cell n" is the MEG and behaviour notebook, and "fMRI cell n" is the fMRI one. I did not re-run any data.

## 1. Outcomes and assumptions

**I agree with all 54 stated outcomes.**

**MEG and behaviour (34 tested, 3 blocked).** No grade changed since round 1.
- The grade depends on the seed for 13 MEG claims, and the record marks all 13 `seed_sensitive`.
- The weakest "reproduced" grades are fig6s2-complexity-controlled-standard (positive p = 0.048), fig6s2-complexity-controlled-deviant, fig6b-regression-standard, fig6b-regression-deviant and fig6s4.

**fMRI (13 newly tested, 4 blocked).**

| Claim | Outcome I agree with | Reason |
|---|---|---|
| fig3a-habituation-positive-network | reproduced | 5 of 5 regions on both sides under (b). The bar is low, as any voxel counts: right IPS has 13, and left IPS has 0 in the 16 complete participants. |
| table1-habituation-negative-network | reproduced | 4 of 4 under (b) in all three participant sets. |
| fig3s1-standard-trials-network | not reproduced | The positive network is not smaller (2715 or 2596 against 2466 voxels), and both grades above "not" need that. |
| fig4-deviant-negative-network | partial | 9 of 10 regions. The only positive cluster is not medial. |
| fig4-detected-deviants | partial | 5 of 6 regions; SMA has none. |
| fig3a-roi-habituation-linear | partial | 7 of 9 under (a). |
| fig3a-roi-habituation-quadratic | partial | 5 of 7 under (a), 6 under (b), uncorrected. |
| fig3a-roi-deviant-linear | partial | 7 of 9; SMA has corrected p 0.049. |
| roi-deviant-quadratic | not reproduced | L-STG has corrected p 0.19. |
| roi-detected-deviants | partial | L-STG and R-CER8 only. |
| fig3b-time-course | partial | Each part holds in at least 5 regions, but all three together in only 4. |
| fig3b-ips-chunk-number | partial | R-IPS p 0.0099, L-IPS p 0.054. |
| fig5a-overlap-math | partial, unstable | 586 against 500 voxels, with no lobule VI. The order reverses in both other participant sets. |
| 4 fig5b claims | blocked: other | The masks are not in the dataset, and the paper gives no source. |

**Assumptions**
- **False-alarm count (`assumed: true`): stated, but its justification is incomplete.**
  - The Methods count *all* presses 200 to 2500 ms after a deviant as hits. The reading used counts 128 second presses inside about that interval as false alarms, out of 475 (cell 99). It therefore goes against the Methods' wording for those presses.
  - The record says the paper does not give "which presses are counted". Cell 102 says the count is kept "as the Methods call any press outside the interval a false alarm". Neither covers the 128. My round-1 acceptance missed this too.
  - The choice is still reasonable, because it returns F 159.4, F 2.18 and d′ 0.556 exactly. The text should say it rests on that match.
- **Maximum likelihood for fig2b-lot-best-model: stated and reasonable.**
- **sub-09 as the excluded participant: stated and reasonable, with two gaps.**
  - The paper also gives an average displacement of 2.9 mm. sub-09 has 0.57 mm in the measure used (fMRI cell 6), so the match is only in SD units. This is not mentioned.
  - sub-16's motion could not be measured, so it cannot be ruled out as the excluded participant.
  - Including sub-09 changes only fig5a-overlap-math.
- **Restored habituation labels: reasonable, but not listed everywhere.** The deviation is missing from fig6s2-complexity-controlled-habituation, fig6s3, fig6s4 and fig7b-delay, which also use habituation sounds. The check without those runs exists only for fig6a and fig6b habituation (cells 14 and 25).

**Claims file against the paper.** I found no misreading that changes a grade. Three looser points:
- table1-habituation-negative-network says "smaller network" in its statement, but the criterion never tests it. Here the negative network is about four times larger. The notebook and record disclose this.
- The paper says the deviant effects are *bilateral* for most regions in fig4-deviant-negative-network, and for temporal cortex and others in fig4-detected-deviants. The claims drop this. The notebook pools both sides, so its output cannot show whether both are present.
- fig3s1 quotes "much smaller", but the criterion asks only for fewer voxels.

## 2. Sentences the numbers do not support

**MEG and behaviour notebook**
1. **Cell 29:** "With other random starts of the ICA one of the two is lost (two seeds) or both are (one seed)". Those runs also changed the permutation seed. With only the ICA start changed, cell 55 shows one cluster lost under three starts and never both. At +1000 the positive p is 0.0482, so the permutation seed matters there. The record's "so the change comes from the start of the ICA" needs the same qualification.
2. **Cell 120:** restricted likelihood "returns the AIC values the paper prints". It does so for d′ LoT (587.9) and both response-time values. For d′ with surprise it gives 590.8 and 623.7 against 582.9 and 610.8 (cell 119).
3. **Cell 125, Summary:** the effects "on the decoder hold under every seed". This is true of the correlation with complexity and of the habituation projection. It is not true of fig7a-decoding-by-sequence, fig7a-early-peak or fig8b-gat-by-sequence (cells 63, 66 and 93).

**fMRI notebook**
4. **fMRI cell 12:** "most of the paper's other peaks lie within 5 mm of a cluster". The table shows only whether *any* peak of a region does (11 of 12 regions).
5. **fMRI cell 35:** SMA "is lost when sub-09 is included". fMRI cell 34 prints only the count (6), not which region drops out.
6. **fMRI cell 47:** "The result is at the threshold in both directions". R-IPS has p = 0.0099, which is not at the threshold.
7. **fMRI cell 53, Summary:** "activation by deviants falls with it in all nine regions". All nine slopes are negative, but seven are significant and L-preCG has uncorrected p 0.43.
8. **fMRI cell 53, Summary:** "What is missing is mostly at the threshold". Corrected p is 0.43 and 0.10 for the IPS and 0.19 for the quadratic term. The standard-trial network is larger, where the paper's is about a quarter. fMRI cell 18 itself calls the best case "still far from 'much smaller'".

**README**
9. "It takes about 50 minutes" and "about 30 minutes". The printed runtimes are 34.0 and 19.6 minutes (cell 126, fMRI cell 54).
10. "Where the table says that a result is not stable…" implies the other rows are stable. Cell 126 marks 13 claims as differing between seeds, and the table flags only five of them for that. The unflagged ones are:
    - fig6b-opposite-sign-deviants
    - fig6s3
    - fig6s4 (flagged only as weak evidence)
    - fig7a-decoding-by-sequence
    - fig7a-early-peak-simple-sequences
    - fig7b-delay-with-complexity
    - both fig8b claims

    The cell 125 table has the same gap.
11. "region masks not public" (also in fMRI cell 53). The evidence is that a web search found no public copy.

**Attempt record**
12. **fig6s1-gfp:** "They overlap the figure's three windows under (a)". The clusters are 100–508 and 572–600 ms, and the third window is about 525–570 ms, so only two overlap (cell 37). The grade is unaffected.
13. **fig2b-lot-best-model:** the paper's 582.9 and 610.8 "come from fits to 227 of the 230 cells" is stated as fact. It is an inference, and the output gives 610.9 (cell 122).
14. **Finding 7:**
    - It says 610.8 and 18.54 "come back"; the output gives 610.9 and 18.48.
    - "The likelihood ratio tests on equal data still favour surprise" is shown only for LoT (cell 113). Under maximum likelihood, entropy and change complexity gain nothing (cell 122).
15. **Finding 6:** "The headers and channels.tsv of all 263 recordings". The table covers all 263, but only one header is printed (cell 8).
16. **Finding 12:** "The JSON files are right". The output shows only that two fields of the same JSON agree with each other (fMRI cell 4). The code computes the template match before and after correction (`epi_r`, `epi_r_unwarped`), which could help test this, but it is not printed.

The other result conclusions, summary sentences and outcome notes agree with the printed outputs. Two notes cite preparatory runs that are "not in the notebook" (fig6s2-standard and fig7b-delay). They say so, and I cannot check them.

**My round-1 reasons.** They are stated faithfully, mostly in my own words, with two notes:
- For behav-false-alarms I wrote that the strict wording would be partial. The printed grades show partial for the percentage and not reproduced for the count (cell 110). The author's response is right and mine was incomplete.
- My statement that the raw fMRI data "are all deposited" came from file listings. Finding 11 shows that 18 of those files are cut short.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 peak counting, fig6s4 | Resolved. The largest peaks (184 and 160 ms) and the weakness are stated. |
| B2 shared ICA seeds | Resolved, apart from the wording in item 1 above. |
| B3 0.1 Hz variant | Resolved. It is graded for each MEG claim. |
| B4 "following minimum", fig7b-delay | Resolved. Both readings give partial. |
| B5 false-alarm reading | Mostly resolved. The conflict with the Methods is still unstated. |
| B6 likelihood choice | Resolved. |
| B7 AIC comparison | Resolved in cell 123. Small overstatements remain in the record. |
| B8 fMRI block | Resolved. 13 claims are tested, and the other 4 have a better reason. |
| B9 epoch loss | Partly resolved. A no-rejection check was added, but `autoreject` was not run. |
| B10 drift, fig8a | Resolved. |
| B11 restored labels | Accepted, apart from the missing deviations in section 1. |

**What remains that bears on a conclusion**
- **Epoch rejection.** The loss is 15.7% against the paper's 4.6%, and the cause is unknown. With no rejection four grades change (cells 28, 34, 46 and 58):
  - fig6b-regression-standard and fig6s2-complexity-controlled-standard become not reproduced.
  - fig6b-opposite-sign-deviants and fig6s4 become partial.

  The Summary lists the four changes from the 0.1 Hz filter but not these. The decoding claims have no such check.
- **ICA start.** It decides five regression claims, and no component maps are shown.
- **fig7b-delay.** The claim's seed gives partial and all four others give reproduced, under readings that change from seed to seed. The data do not settle it.
- **fMRI participants.** Restricting to the 16 complete participants changes five grades, as the Summary says. For fig3s1, fig3b (both claims) and fig5a, the grade reflects who is included as much as the effect.
- **fMRI software.** The replacement pipeline is declared but was not checked against SPM12 or TOPUP. The three "not reproduced" or missing-region results most exposed to this are the network sizes in fig3s1, lobule VI in fig5a, and the pars triangularis in fig4.

## 4. Critical findings

**No finding in the attempt record is rated `critical`,** and I would not raise any to it.

- **Finding 1 (onsets, major):** the right rating. Cell 4 shows steps of 0, 60 or 64 ms where 250 ms is expected, so the fault is visible in the values.
- **Findings 2, 3, 4 and 11 (missing or truncated data, major):** the right rating. Cells 5, 7 and 9 and fMRI cell 3 show them.
- **Findings 5, 6 and 12 (minor):** the right rating. For finding 12, the JSON files reveal the mismatch with the file names.
- **Findings 7 to 10** concern the paper or ask the authors questions, and carry no severity.

Every finding names a cell that exists. No finding gives `versions` or `fixed_in`.
