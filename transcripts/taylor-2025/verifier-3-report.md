**Round 3 verification, taylor-2025-01**

The attempt record holds 10 proposed changes among its 33 outcomes. **I agree with none of them. All ten verified outcomes should stand for now.**

The reason is the same for all ten: the analysis behind them did not run in the re-executed notebook. This is a lack of evidence, not evidence that the proposed outcomes are wrong.

Cell numbers are 0-based. A = `arial_light_and_networks`, R = `reproduce_taylor_2025`, G = `geometric_variants`.

## 1. What the re-executed notebook shows

- **The server refused again.** A1 prints "the authors' repository answered HTTP 403" for tries 1 to 4 of 4.
- **Nothing was computed.** The other ten code cells (A2, A4, A5, A8, A11, A14, A17, A20, A23, A26) print only "NOT RUN: the authors' server refused the repository…". There are no distances, fits, figures or outcome table.
- **The proposed numbers appear only as typed text.** They are in A6, A9, A12, A15, A18, A21, A24 and A27, and in the record. I cannot trace any of them to the data.
- **The cells the record cites are empty of results.** These are `arial-light-planned` (A11), `arial-light-controls` (A17), `arial-light-geometry` (A20) and `arial-light-networks` (A23).

## 2. Proposed changes

| Claim | Proposed outcome | Agree | My outcome | Reason |
|---|---|---|---|---|
| fig4-jaccard-correlation | partially reproduced | no | not reproduced | A11 did not run. The 0.040 against 0.048 is only in A12. The executed main analysis has Jaccard 0.0402 above Wasserstein 0.0363 (R29). The four other stand-in fonts would give partial (R29), so the proposal is plausible. |
| fig4-partial-wasserstein | reproduced | no | partially reproduced | A11 did not run. The 0.030 (0.010 to 0.049) is only in A12. The executed main analysis gives 0.0146 with an HDI that includes zero (R29). All four other fonts meet the full criterion (R29), so this is plausible too. |
| fig4-h2-wasserstein-above-jaccard | partially reproduced | no | not reproduced | A11 did not run. The Bayes factors of 2.8 are only in A12. The executed main analysis gives 0.55 for both (R29). The other fonts give 1.8 to 10.6, which would be partial. |
| supp-f-prior-sensitivity | reproduced | no | not reproduced | A11 did not run. "All 50 values" is only in A12. The executed sweep holds for 0 of 50 (R47). No sweep with another font was executed with concatenated samples. |
| supp-d-no-phonological-effect | not reproduced | no | reproduced | A17 did not run. The HDI of 0.002 to 0.041 is only in A18. In the executed main analysis all four HDIs include zero (R74). The lower bound is close to zero, so this needs the printed output. |
| supp-d-all-channels-similar | reproduced | no | partially reproduced | A17 did not run. The negative Jaccard partial is only in A18, and is 0.0002 or less in size. The executed value is +0.0015, so part (b) fails (R77). The four other fonts give the pattern (R77). |
| fig7-invariance-no-gain-poi | reproduced | no | not reproduced | A20 did not run. "No variant above" is only in A21. In the executed run Jaccard RS lies wholly above "-" by about 0.006 with all five seeds (G7). Roboto Light also fails, so other fonts do not support the change. |
| fig8-anns-similar-to-wasserstein | reproduced | no | blocked (other) | A23 did not run, so the six networks' RDMs were not read in this execution. With the two public networks, the best ResNet-50 layer overlaps Wasserstein in neither window (G25). |
| fig8-architectures-compared | reproduced | no | blocked (other) | A23 did not run. The training-set ranges (0.008 and 0.009 against 0.032 and 0.065) are only in A24. The public networks cannot test that part. |
| fig8-deep-not-final-layers | reproduced | no | blocked (other) | A23 did not run. "8 of 12" is only in A24. In the main analysis of the public networks, one of four cases qualifies (G25). |

## 3. The code and the criteria

I read the unexecuted code to see whether a successful run could settle these claims.

- **Criteria.** The outcome rules in A11, A17, A20 and A23 match the claims file for all ten claims. I found no error that would change an outcome.
- **Choice of font.** Arial Light is the paper's font and the one the claims file names. The choice is justified without reference to the result.
- **Rule for equal correlation peaks.** A3 adds a new alignment rule, said to come from the authors' code. A11 would separate its effect from the font's by rerunning the stand-in font with it. That output is missing, so "the font caused the failures" (A12) is also unverified.
- **supp-d-all-channels-similar.** Even if confirmed, this would meet the criterion by almost nothing. A18 says half the draws are above zero. The outcome should say so.
- **fig8-deep-not-final-layers.** By A24's own text it would hold only under reading (a). At 150 to 225 ms it holds in 2 of 6 cases.

**Claims file.** I found no misreading of the paper for these ten claims. Eight quotes are in the supplied main text. The two Supplement D quotes are in the PDF, which I could not extract here, so I did not recheck them.

## 4. Statements to correct

These follow from the same missing output:

- **README and record.** Both say the server answered in the third author run. Neither says that it refused in the re-execution, so the cited cells show no result.
- **Unchanged claims.** Many responses in the record say the test "was repeated with the paper's own font… which gives the same outcome". No executed output shows this.
- **Neural RDMs.** The statement that the authors' neural RDMs match averaged samples in all 15 participants has no output (A8). It is in the README, several outcome notes and one finding.
- **Findings.** Four findings cite `authors-neural-rdms` or `geometry-fonts`, which are empty. The mislabelled letters and the two-font Jaccard variants rest on them entirely. The averaging and excluded-epochs findings rest on them in part. The noise-ceiling evidence for averaging was executed and still stands.

## 5. What would settle it

The ten changes can be reviewed once a re-executed notebook shows the outputs of A4, A5, A11, A17, A20, A23 and A26. This needs a run in which the server answers, or a copy of the needed files at the cited commit, with checksums, that the re-execution can read. Until then the changes should stay out of the outcomes.
