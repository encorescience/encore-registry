The round 1 revision is finished: every point in the verifier's report is fixed or answered, and round 1 is recorded under `verifications`. The final clean run passed on all three notebooks (35, 28 and 45 minutes), and the entry check gives 0 errors. Nothing was committed.

**Text to correct:** the text in two notebooks still quotes five numbers from my development run. The record has the clean-run values and names each mismatch. No outcome depends on them. Correcting the text needs another run of about 1 h 49 min, which did not fit before the stop time.

| Claim | Notebook text | Clean run |
|---|---|---|
| `fig4-h1-wasserstein-positive`, Bayes factor | 506 | 508 |
| `fig7a-p1-gromov-lowest`, Gromov-Wasserstein median | 0.111 | 0.109 |
| `fig7b-p1-jaccard-variability`, Wasserstein range | 0.052 | 0.051 |
| `fig7a-gromov-later`, peak and highest Wasserstein | 0.137 and 0.097 | 0.138 and 0.098 |
| `fig7a-gromov-later`, bins above the best Wasserstein | 62 | 64 |

## Outcomes
There are now 17 reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. Seven changed:

| Claim | Round 1 | Now |
|---|---|---|
| `fig5a-early-peak` | partial | reproduced |
| `fig4-partial-wasserstein` | reproduced | partial |
| `supp-d-all-channels-similar` | reproduced | partial |
| `fig4-jaccard-correlation` | partial | not reproduced |
| `fig4-h2-wasserstein-above-jaccard` | partial | not reproduced |
| `supp-f-prior-sensitivity` | reproduced | not reproduced |
| `fig7-invariance-no-gain-poi` | reproduced | not reproduced |

- **Cause:** the changes come with the new stand-in font and the finer image alignment. Several outcomes are sensitive to the font.
- **Figure 4:** averaging samples over time, as the paper's code is reported to do, brings back most of the paper's pattern. The mismatches there probably reflect the paper's text and code disagreeing.
- **Narrow passes:** `fig5a-early-peak` passes by only 0.0005. `fig7-wasserstein-outperforms-jaccard` stays reproduced only when both time windows are counted (10 of 16 pairs).

## Added or corrected
- **Font:** the new stand-in was matched to the ink in Supplementary Figure 8 before any comparison with neural data. Four other fonts are shown for the main analyses and one, Roboto Light, for Figure 7. Roboto Light changes no Figure 7 outcome.
- **Distances:** letters are aligned at 250 pixels, and an optimised distance can no longer exceed the default one.
- **Robustness:** I added more random seeds, the other reading of the response rule, and a comparison with MNE's own ICA.
- **64-component ICA:** the notebook now explains why this fit fails.
- **Figure 8:** there is a partial look using two public networks, ResNet-50 and CORnet-Z.

## Not done
- **Real font and the authors' network data:** their GIN repository refused this machine every time (HTTP 403), though it served the verifier. I did not try to get around the block. The three Figure 8 claims stay blocked, with the reason changed to `other`.
- **`supp-g-ann-letter-accuracy`:** it stays blocked because the authors' trained networks were not found anywhere public.
- **Prior sensitivity:** it was run under only one reading of the response rule.
- **ICA seeds:** they were varied for participant 12 only.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.
