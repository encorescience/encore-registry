# Verifier report, round 2: vered-2026

"Main" and "Rob" are the two supplied notebooks, with cell indices from 0. Counts from the attempt record: 46 claims, of which 18 are reproduced, 12 partially reproduced, 6 not reproduced and 10 blocked.

**Main result.** I agree with all 46 outcomes. However, the text on the GMM and DBSCAN searches was written from an earlier run. The supplied notebooks print different numbers, and one supporting argument for the GMM outcome is now contradicted.

## 1. Outcomes and assumptions

**Outcomes.** I agree with all 46, applying the criteria to the numbers now printed. These four rest on changed numbers or on a changed outcome:

| Claim | Outcome | On the printed numbers |
|---|---|---|
| `gmm-three-clusters` | partially reproduced | Three components still win the main search (−3.494 vs −4.712). Sizes 31/40/45 fail (Main 38). The support is weaker than the text says. |
| `umap-best-reduction` | reproduced | UMAP is ahead for all three algorithms. DBSCAN scores 0.410 vs −1 and −1 (Main 32). |
| `kmeans-most-stable` | not reproduced | DBSCAN 0.995, K-Means 0.743, GMM 0.623 (Rob 10). |
| `dbscan-clinical-profile` | not reproduced | One cluster under every random state (Main 64). This is the change I asked for. |

**Assumptions** (33 outcomes have `assumed: true`)
- **umap-learn 0.5.7:** stated and reasonable, but it decides the DBSCAN results.
  - Main 26 shows that the authors' files hold every attribute of 0.5.7 and that two of them lack `_n_features_out`.
  - The match to 0.5.5 and 0.5.6, and the release dates, are not printed.
- **Topography thresholds** (7 of 13 regions, positive correlation): stated, and taken from the criterion. Reasonable.
- **100 permutation trials and linear power as the main reading:** stated, and set by the criteria. Reasonable.
- **`ctt` is CTT2:** well supported. The authors' labels give 115.271, 138.366 and 92.988 s (Main 58), which match Table S6.

**`seed_sensitive` flag.** `clusters-differ-moca` does not carry it, although 67 of 100 random states reverse the outcome (Main 55). If the flag covers only the five named seeds, the record should say so.

**Claims file.** I found no misreading of the paper.

## 2. Text against the printed outputs

### Main 39, `gmm-three-clusters` (outputs in Main 38)

| Text | Printed |
|---|---|
| "(-2.60 against -4.71)" | −3.494 against −4.712 |
| "SD 23.9; the median is 6.77 against -4.66" | SD 6.04; median −2.99 against −4.66 |
| "hangs on a few patients with very low values" | Not evident: mean −3.49, median −2.99, lowest −20 |
| "three components win in 73% of the resamples" | 82% |
| "two components win in three of four" | Two of four (seeds +1000 and +2000) |
| "fitted again on all 116 subsamples with four other random states, three components win each time" | **Contradicted.** By the mean, three components win once in four (seed +2000). By the median, they win three times in four. |

### Main 33, `umap-best-reduction`
- "slightly above the 0.435 of UMAP": printed 0.410 (Main 30, 32).

### Attempt record notes
- **`umap-best-reduction`:**
  - GMM −2.6 should be −3.494.
  - DBSCAN 0.435 (twice) should be 0.410.
  - Cosine UMAP −0.438 should be −0.329.
  - 25 failed three-component candidates should be 24.
  - "the best GMM scores 4.6 to 28.0" should be 7.9 to 27.1.
  - K-Means "0.492 to 0.494" should start at 0.491.
- **`gmm-three-clusters`:**
  - All the Main 39 errors recur.
  - The four seed pairs are now 13.7/4.9, 13.2/1.0, 7.1/7.9 and 3.6/27.1. The outcome would therefore be not reproduced under two extra seeds, not three.
  - BIC −3861 should be 96.
  - 79 of 116 patients should be 71.
  - "-0.78 to -3.52 with one failed fit" should be −4.34 to −5.50 with none.
- **`dbscan-two-clusters`:**
  - 61 noise patients at eps 0.8 should be 55.
  - The best search model "43, 41 and 20 with 12 noise" should be 43, 40 and 20 with 13 (Main 41).
- **`kmeans-most-stable`:**
  - DBSCAN 0.998, in both `measured` and the notes, should be 0.995.
  - Its standard error of 0.002 should be 0.003.
  - The extra seeds "0.991 to 1.000" are all 1.000 (Rob 8, 10).
- **Response to `gmm-three-clusters`:** it repeats "73%" and "three components win each time".

### README, Summary and Rob 34
- **README and Main 114:** "one on every embedding fitted here" is too strong.
  - 0.5% of the DBSCAN resampling trials do not have ARI 1 (Rob 10), so some fits did not give a single cluster.
  - The best search embedding gives three clusters at its own eps (Main 41).
  - "Every full-cohort fit with the final settings" would be correct.
  - The `dbscan-neurophysiology` note has the same wording.
- **Rob 34:** "K-Means and GMM behave much as in the paper" is too generous. GMM's silhouette (0.374) and Davies-Bouldin index (1.002) are both outside tolerance (Rob 5), and K-Means prefers two clusters (Main 35).

Every other "Result:" conclusion, and the rest of the Summary and README, agrees with the outputs.

### Statements with no printed output behind them
- The Hoehn and Yahr limit in finding 6. Main 8 prints only MoCA and age.
- The presence of the data problems in versions 1.0.0 and 1.0.1. Only 1.0.2 is read.
- The trials with UMAP 0.5.5, 0.5.6 and 0.6.1. The record does say these were not run in the notebook.

### Verification entry
- **My reasons:** they are in my own words, with only trivial joins, and their cell numbers follow the round-1 notebooks. One omission matters: I also ran UMAP 0.5.9.post2 on the published table and got one DBSCAN cluster every time. The record says only that older versions are untested.
- **Run description:** it does not match the supplied files.
  - It says the robustness notebook used cached features and that a clean run "is still to be made". The supplied copy shows a 35.1-minute extraction and no cache notice (Rob 1).
  - It says all earlier outputs are identical. DBSCAN stability has moved from 0.998 to 0.995.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. `dbscan-clinical-profile` was blocked | Resolved |
| 2. Constant offset in the permutation importance | Resolved. The control drop is 0.0471 (Rob 17). It is disclosed in the conclusions, Summary, README and a finding. |
| 3. Absolute power during walking not robust | Resolved (Main 84, 85). The README and Summary tables still say only "Reproduced", but the text below them qualifies it. |
| 4. GMM choice unstable | **Partly resolved.** The right checks were added and "not firm" is correct, but the numbers are stale and one check is misreported. |
| 5. Imputation misdescribed | Resolved. The column mean is confirmed, with zero difference from a hand calculation (Main 26). |
| 6. One UMAP version | Partly resolved. The stored-embedding test (77/28/11 noise, Main 41) shows that the failure arises in the UMAP fit. The version question remains open. |
| 7. Five DBSCAN trials | Disclosed, acceptable |
| 8. Seed 42 not typical | Resolved |

**What remains that bears on a conclusion**
1. Rewrite Main 33 and 39, the four record notes, the `measured` value and the GMM response from the supplied outputs.
2. Say that the searches are not repeatable from run to run. With the same seeds, the best GMM score moved from −2.60 to −3.49 and the UMAP DBSCAN score from 0.435 to 0.410. The outcomes did not change, but the GMM evidence did.
3. State the GMM result plainly. Three components win the main search, but on refitting the two chosen candidates, two components win by the mean in three of four runs.
4. Mention in Main 42 or the Summary that UMAP 0.6.1 reportedly gave clusters like the paper's. At present only the record says this. It bears directly on whether the DBSCAN failures belong to the paper or to the assumed version. I could not check it.
5. Correct the run description in the verification entry.

## 4. Critical findings

No finding is rated `critical`. Of the 21 findings, the eight about the data are rated `major` (1 to 3) or `minor` (4 to 8), and the 13 about the paper carry no severity.

I would not raise any of them to `critical`. The closest is finding 3, the three walking recordings with extreme power. Main 10 shows it, and the problem is evident from the values, so `major` is right.
