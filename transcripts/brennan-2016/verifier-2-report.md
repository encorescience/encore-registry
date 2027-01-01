# Verifier report, round 2: brennan-2016-01

I read the outputs and code and did not re-run anything. Cell numbers are those of the current notebook.

## 1. Outcomes and assumptions

**The record has 25 outcomes: 7 reproduced, 8 partially reproduced and 10 not reproduced. I agree with all 25 as the result of the stated main reading.** They match the printed verdicts (cells 21 to 101, and cell 104) and the criteria as coded in `judge` and `judge_maps`. For `fig5-word-rate-localizer` my agreement is conditional (second bullet below).

18 outcomes carry `assumed: true`. My view of each assumption:

- **Frequency and breaks orthogonal to Word Rate, reading (b): stated and reasonable, but the support is weaker than the text says.**
  - The match to r = −0.54 also depends on dropping the clitics. With clitics added, reading (b) gives −0.031, not −0.517 (cell 24). No text says this.
  - Cell 29 in turn defends dropping clitics by "five of six values against four". That holds only under (b); under (a) it is four against four. The two choices support each other.
  - The −0.54 concerns the predictors. The six region outcomes that change do so because the localizer picks different spheres. With the same regions, the largest change in a nested p is 0.024 and in a coefficient 0.010 (cell 30). The text never says this.
- **The same assumption for `fig5-word-rate-localizer`: incompletely stated.**
  - Results 3.3, paragraph 1, says the predictors were entered "along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates".
  - The sentence is ambiguous. If it applies to Word Rate, the map tests Word Rate's unique effect, which is what reading (a) estimates.
  - Reading (a) gives not reproduced as adopted, and reproduced at mid-volume.
  - The claims file, the notebook and the record all omit this passage, and I missed it in round 1.
- **Start-of-volume sampling:** stated and reasonable.
- **First-listed readings, and comparison order (a) where the orders disagree:** stated and reasonable. For `table1-lifg-no-hierarchical` the criterion itself fixes order (a).
- **50 voxels, and the most probable label:** stated and reasonable. See section 2 for a consequence that is not stated.
- **Sound convolved:** stated and reasonable.

The seven outcomes without the flag are acceptable. Three of them change at 3 mm (`fig5-pos-bigram-fusiform`, `whole-brain-no-cfg-mg-effects`, `whole-brain-frequency-lifg`). Cell 80 shows that all 23 batch files write 2 mm, which settles that reading.

**Claims file.** I found no misquoted value. One omission: point (4) of `fig5-word-rate-localizer` should cite the Results 3.3 sentence above.

## 2. Sentences against outputs

The numbers in the "**Result:**" conclusions, the Summary tables, the README table and the record's notes agree with the outputs, except as follows.

**Not supported**
- **Cell 12 and finding 2:** "Anyone who took the README at its word would place every event 20 s late." / "places every event 20 s late". The direction is wrong. Someone who believes ten volumes were removed subtracts 20 s from each onset, but the series starts at scan 1 (cells 11 and 15). Events are then placed 20 s too early.
- **Finding 7 (`paper_inconsistency`):** "without it no positive cluster survives correction". This is true only for the adopted sampling and sound. Under (a), cell 83 shows two surviving clusters at mid-volume, one with sound not convolved (2 mm) and one with sub-38 added. Finding 8 states the mid-volume exception.
- **README:** "One detail matters most: whether word frequency and prosodic breaks were made orthogonal". That choice changes seven outcomes. The README's next lines say serial correlation changes eight.

**Incomplete**
- **Cell 96 and its note:** "With no size limit the largest there has 13 voxels". The criterion lists "no size limit" as a reading, and it gives *partially reproduced* in the adopted model (cell 95). Mid-volume sampling also gives partially reproduced. Neither outcome is stated.
- **Cell 25 and its note:** "With clitics added to the word before, four of six agree under either reading." This omits that the frequency correlation falls to −0.031 under (b).
- **Cell 44 and its note:** "at least one MG node count" is the criterion's second reading. The first, both counts in all four regions, fails because mg.bu in LIFG is not significant (cell 43). The text does not say so.
- **Finding 3:** the 6 mm smoothing and realignment to the mean are shown in cell 16, not in the cell it names (cell 5).

**Round-1 reasons in the record.** All 25 begin with my text verbatim, and the outcomes match. Eight have added sentences that turn my † and "(fragile)" marks into prose, such as "which it thinks is the better-supported reading (problem 1)". These are accurate but are not my words.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Reading of point (4) | Resolved: (b) adopted, both readings shown, late change disclosed. The gaps in section 1 remain. |
| 2. Clitics | Resolved: regions refitted and run under both readings. The dependence of −0.52 on dropping them is not stated. |
| 3. Serial correlation | Resolved as disclosure: run under (b), eight changes tabulated. |
| 4. Labelling rule | Resolved: rule stated and thresholds printed (cell 95). |
| 5. sub-38 | Resolved: added as a variant. No adopted region outcome changes except `table1-lifg-markov`, in order (a). |
| 6. Dependence on sub-53 | Resolved: stated in the affected conclusions. |
| 7. Shares of readings | Resolved: said not to be weights of evidence. |
| 8. Scaled counts | Resolved (cell 27). |
| 9. Movement above 1 mm | Disclosed, still unexplained. |
| 10. Clock | Resolved: offset 0 for all 23, and scan lists printed. |
| 11. SPM8 default | Resolved. |
| 12. Contiguity preference | Disclosed, not implemented. |

**What remains that bears on a conclusion**
1. Quote the Results 3.3 sentence in `fig5-word-rate-localizer`, and weigh it against reading (b).
2. State that the −0.54 match needs both reading (b) and dropped clitics.
3. State that the six region changes come only from where the localizer puts the regions. Outcomes for the "Word Rate alone" localizer, which Methods 2.4.3 literally names, are pooled into the shares and not shown separately.
4. State the partially reproduced outcome of the "no size limit" reading in cell 96.
5. Eight region outcomes change with serial correlation modelled, including `table1-latl-markov` and `table1-latl-mg`. This is disclosed, but those outcomes are not firm.

Correcting "20 s late" and finding 7 does not change an outcome.

## 4. Findings rated `critical`

**Finding 1, sub-53 preprocessed image damaged (`finding-sub53-damaged`, cell 9)**
- **Shown: yes.**
  - The MD5 matches, the gzip CRC check fails, and the stream is 600 bytes too long.
  - nibabel opens the file without an error.
  - Correlation with volume 5 is 0.034 to 0.422 for volumes 11 to 14, and about 0.46 at volumes 15, 20, 100 and 371.
  - Counted from the end of the file, the sampled volumes from 15 to 371 correlate at 0.999 to 1.0.
- **Versions:** the same file key is printed for all five snapshots, 1.0.0 to 1.0.4. No `fixed_in` is given, which is consistent.
- **Rating: `critical` is right.** A strict gzip check does reveal the damage, so it is not wholly hidden. But the usual reader returns a full-size series without an error, with most volumes displaced.

**Finding 11, sub-38 raw image reversed front to back (`finding-sub38-reversed`, cell 7)**
- **Shown: yes for the mismatch.**
  - Mutual information with the T1 is 0.033 as deposited, 0.217 with front and back reversed, and 0.179 with both axes reversed.
  - The other 25 participants all fit better as deposited.
  - A left-right reversal lowers the fit in all six others tested.
- **Not directly shown:** that the functional image is the wrong one and not the T1. The test only compares the two. Comparing each with the template would settle it.
- **Versions:** the same functional file key is printed for all five snapshots. The fit itself was run on 1.0.4 only, which suffices for the functional image. The T1's key is not printed for the other versions. No `fixed_in` is given.
- **Rating: `critical` is right.** The printed header directions give no warning, and a rigid fit that trusts them fails. A visual check of the registration would reveal it.

No other finding is rated `critical`, and I would not raise any of the others to it.
