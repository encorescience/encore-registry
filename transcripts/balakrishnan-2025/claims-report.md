I wrote `claims/balakrishnan-2025.yaml` with 78 claims. The quote checker reports 0 problems, and nothing is committed.

## Text read
- **Paper:** the version of record (PMC12579867, JATS text), including Methods and all legends.
- **Supplement:** Figures S1 to S6 and Table S1, with the figures viewed in the PDF.
- **Code:** all four linked repositories, with three commits (`c9aa629`, `47c9ac0`, `f8d6df3`) and the simulation repository's `a000007` recorded in the header.
- **Archive:** title and description of five of the 14 datasets (000697, 000707, 000708, 001337, 001339). I opened no data files.

## Counts
| Item | Claims |
|---|---|
| Total | 78 |
| With a quote | 76 |
| With an `inferred` note (Table S1 counts) | 2 |
| With statistics | 16 (17 values) |
| With expected values | 23 |
| With a criterion | 78 |

Every claim has `datasets:`, and all are `data: dataset` by default. The paper's Zenodo deposits are derived from the same recordings, so the header names them only as possible variants.

## Details left open, with readings named
- **Bout end threshold:** 0.1 mm/s² as printed, or the code's rule. The reading that better matches the Table S1 bout counts is used throughout.
- **Cold-regime fish:** 72 in the legends, 67 passing the filter in Table S1.
- **Clustering cutoff:** r = 0.5 in the Methods, or 0.71 in the code and in Figures S3C and S3I.
- **Trigeminal test correlation cutoff:** 0.6 in the Methods, 0.5 in the code.
- **Decoding in Figure 4C:** per bout with a trajectory split, or per frame with a random split.
- **Imaging regressions (Figures 7 and S5A):** random or contiguous split. For Figure 7B, the stimulus model uses temperature alone or temperature plus its change.
- **Reversals:** maximum length, handedness measure, and how the 2-fold and 6-fold changes are taken.
- **Others:** the temperature change at which the Figure 5E and 5F contrasts are read, the KL averaging, the turn cutoff in Figure 1E, and which segmented units are counted.

Where the paper gives no test or defines no term ("often", "barely", "largely independent"), I set a bound. Most are labelled in the criterion as a choice made here, but the second reader should check these first.

## Inconsistencies in the paper
- The Results say predicted persistence in the cold is 1.5 times longer for cooling, the opposite of Figure 2F. The claim tests the sentence as printed.
- The Figure 1H legend prints "* p ≥ 0.05", where "<" must be meant.
- Figure 2F names a rank-sum test, but the code runs a permutation test.
- The legends give 30 to 40 uniform-temperature fish per bin, but Table S1 gives 13 to 44 passing.

## Missing
- **Main figure images (1 to 7):** these were not supplied. The significance marks in Figures 1H, 2A, 2B, 2F, 2G and 6D, and the KL values in Figure 6, are therefore recorded as not read.
- **Photo-activatable GFP stacks (Figure 3G):** these are in no deposit the paper lists. The claim is attached to 001339 as the nearest dataset and will probably be blocked.
- **Video S1:** not seen.
