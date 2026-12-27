**Round 2 report.** Cell numbers are those of the current notebook, which has 94 cells (0 to 93).

## 1. Outcomes and assumptions

The claims file has 39 claims and the attempt record has 39 matching outcomes: 14 reproduced, 5 partially reproduced, 3 not reproduced and 17 blocked. I agree with 38 and disagree with one, `fig3a-pressure-dependence`.

**Reproduced (14): agree with all**
- `human-response-outlasts-pressure` (cell 24), `human-pser-peak-time` (27), `human-pmuc-peak-time` (30), `fig5a-human-cl-free` (57), `fig5a-human-cl-hco3-free` (60), `fig6a-ttx-other-regions` (66), `human-pmuc-ttx-insensitive` (69) and `human-pge2-ttx` (78) need no comment.
- `human-pser-duration` and `human-pmuc-duration` (33, 36; assumed). Using the "Integral end" mark is stated and reasonable. Without the marks, at most three of four serosal medians and two of four mucosal medians are within tolerance.
- `fig2a-pser-larger-than-pmuc` (39; assumed). Peak amplitude is stated and reasonable.
- `fig2a-descending-no-difference` (42). The evidence is weak, and the notebook says so.
- `fig4a-human-reproducible` (54). Low power, and the notebook says so.
- `human-neostigmine` (84; assumed). A1, C1 and no drift correction are stated and reasonable. It fails with the drift correction (p = 0.12) and under C2 (p = 1).

**Partially reproduced (5)**

| Claim | View | Reason |
|---|---|---|
| `fig2a-transverse-largest` (45; assumed) | Agree, changed from round 1 | All six pairs is a reasonable reading and is stated. Ascending gives p = 0.077 over six pairs and 0.039 over three. The three-pair result is also lost with the drift correction (0.22), and the six-pair test on patients gives 0.37. The outcome remains fragile. |
| `fig3a-pressure-dependence` (48; assumed) | Disagree with the label | See below. |
| `human-pressure-correlation` (51) | Agree | r and p meet the criterion, but nothing below 10 mmHg is deposited. |
| `fig6a-ttx-ascending` (63; assumed) | Agree | D1 and no drift correction are stated and reasonable. |
| `fig7a-piroxicam-human` (72; assumed) | Agree | The support is firmer under C2. Under C1 the group median is not lower (13.1 and 13.1), which the record says. |

On `fig3a-pressure-dependence`:
- The assumption that a tissue counts once (B1) is stated and reasonable, but it does not lead to "partially reproduced".
- The criterion gives that outcome only "when the tests hold and a median does not". Under B1, 10 against 20 mmHg has p = 0.12, so the tests do not hold and the criterion gives not reproduced.
- Under B3 the criterion gives reproduced, which was my round-1 reading.
- I no longer argue for B3, because it rests on 5 and 3 distensions of two tissues each. With B1 deciding, the outcome should be not reproduced, or the departure from the criterion should be stated wherever the outcome is.

**Not reproduced (3): agree with all**
- `fig7a-piroxicam-ttx-human` (75).
- `human-conotoxin` (81; assumed), changed from round 1. The claims file defines C1 as "same tissue where a control distension exists". C1 gives the paper's n of 12 and medians closer to the paper's. C2 would give partially reproduced, and this is stated.
- `human-neostigmine-ttx` (87; assumed). The amplitude assumption is stated and reasonable. The record leaves out that C2 also reverses the outcome (p = 0.23).

**Blocked (17): agree with all.** These are 14 porcine or species claims, two volume claims and one filter claim (cells 3 and 7).

**Claims file against the paper:** I found no misreading that changes an outcome.

## 2. Statements against the outputs

All numbers in the "Result" conclusions match the printed outputs. The README and Summary tables are identical and match the record. These sentences are unsupported, incomplete or inconsistent:

1. **Record notes on the 14 porcine claims, and cell 92:** "found no porcine dataset by its authors".
   - No output shows this search; cell 92 says it was "not run here".
   - It conflicts with my round-1 report, which found SPARC dataset 124, porcine neuron imaging by the same group.
   - It should say that no porcine distension recordings were found. The blocked outcomes stand.
2. **Cell 93:** the Methods' other pairing "changes the outcome for omega-conotoxin and neostigmine". The record's finding 8 says the same. Both omit TTX after neostigmine, where C2 gives 0.23 (cell 87). Cell 88 itself says this would be reproduced.
3. **Cell 93:** "On an assumption" marks an outcome that "another defensible reading of the paper's method would change".
   - This is not applied evenly. `fig4a-human-reproducible` fails under A2 in three regions (0.0045, 0.033, 0.015; cell 54). `fig2a-descending-no-difference` fails under A2 with B3 (0.014; cell 42). Neither is marked.
   - Either mark them, or say that readings fixed by the claims file are exempt.
4. **Cell 49:** it gives "partially reproduced" without saying that the criterion's condition for that outcome is not met. Only the record says so.
5. **Cell 55:** "No distension was skipped for lack of a 'max' mark".
   - This is true of the tissues used. However, sigma/rectum has 19 tissues without the marks and 14 with them (cell 54), so five tissues drop out for lack of a mark.
   - With all 19 the ANOVA gives p = 0.85, which supports the outcome.
6. **Cell 9 (heading text in cell 8):** the cut-off of 2 uA/cm2 is said to be where an unlabelled filter recording would appear. An 89% cut of the 19.8 median leaves about 2.2, so many such recordings would sit above the cut-off.
7. **Cell 93:** pressure from both sides "which the readme does not mention". Cell 7 prints only the readme sentences that match four search words, so the output does not show this.
8. **Record, porcine notes:** "no file or comment names porcine tissue". Cell 7 searches only the comments for this. My round-1 check of the manifest supports the part about files.
9. **README:** the analysis "takes about four minutes". The execution times show under two minutes, 91 s of it loading.
10. **Record finding 1 and cell 93:** no 60 s distension below 10 mmHg. Cell 7 lists two tissues at -20 mmHg (suction), so "no positive pressure below 10 mmHg" would be exact.

**My round-1 reasons:** the record gives them in my words for every claim. A few are joined from my table and problem list, or have a word such as "Fragile" moved to the front, without a change of meaning. The three disagreements are recorded correctly.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Filter search | Resolved for labelled recordings (cell 7). Unlabelled ones cannot be excluded, and the record says so. |
| 2. Volume search | Resolved. 15 comments hold a volume, all about drugs (cell 7). |
| 3. Sparse pressure levels | Limit now stated (cells 49, 52, 93). The fig3a label remains open. |
| 4. Dunn family | Resolved. Both families are given, and I accept the outcome. |
| 5. Piroxicam and conotoxin readings | Resolved (cells 73, 82, 93). |
| 6. Mean control | Resolved. It is labelled a variant that no outcome uses (cell 21). |
| 7. Durations rest on marks | Resolved by the mark-free durations (cells 33, 36). |
| 8. Pressures per tissue | Resolved (cell 48). |
| 9. Three in a row | Resolved, apart from the five tissues in section 2, item 5. |
| 10. Viability | Resolved. No excluded tissue lacks an EFS (cell 3). |
| 11. Doses and channels | Resolved (cells 18, 19). |
| 12. Low pressure traces | Resolved. No test changes side (cell 90). |
| 13. Tissues of one patient | Resolved (cells 48, 51, 54, 90). |
| 14. Units | Resolved as far as the data allow. All 31 embedded headers with a unit say µA (cell 14). |
| Order of decisions on A1 | The claim is withdrawn, and the claims file's reason is given in its place (cell 21). |

**What remains and bears on a conclusion**
- The fig3a label does not follow from the criterion under the reading that is said to decide.
- The dependence of `human-neostigmine-ttx` on pairing is missing from the record and the Summary.
- "On an assumption" is applied unevenly.
- The porcine catalogue statement needs correcting. It does not change an outcome.

## 4. Critical findings

No finding is rated `critical`, and I see none that should be. The outputs show no recording deposited twice (cell 3), no mark tagged with another channel than its stimulus (cell 19), and a pressure channel aligned with the comments (cell 3). The distension labelled 20 mmHg with a trace at -21.9 mmHg (cell 16) is evident from the values, so `minor` is right.

I would change one other rating. Finding 3, the unit of Isc (cell 14), is rated `major`. By the definitions given, a wrong or conflicting unit label is `minor`. The 8% difference cancels in ratios and tests, and it blocks no analysis.
