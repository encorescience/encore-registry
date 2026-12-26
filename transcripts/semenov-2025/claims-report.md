I wrote `claims/semenov-2025.yaml` with 43 claims across the paper's datasets. The quote checker reports 0 problems. I haven't committed anything.

## Text read
- **Main text:** the NIH author manuscript (PMC12320893) with its Methods. I did not read the version of record.
- **Supplement:** Figures S1 to S4, which I also viewed as images, and Table S1.
- **Code:** the paper links none, so no method detail is settled by code.
- **Not opened:** the earlier attempts, questions and transcripts. From DANDI I read only titles, descriptions and the related-paper links.

## Claims

| | Count |
|---|---|
| Claims | 43 |
| With a quote | 41 |
| With an `inferred` note | 2 |
| With statistics | 5 (10 tests) |
| With expected values | 18 |
| With a criterion | 43 |

Every id comes from the earlier files. Eight old ids are gone, because their findings are covered by finer-grained or differently named claims.

## Datasets
The paper doesn't say which figure is in which dataset, so I assigned them from titles and descriptions:

| Datasets | Figures |
|---|---|
| `001032` to `001035` | 1, 2, 3A, 3B |
| `001030` | 3C |
| `001271` | S2 |
| `001272` | S1 |
| `001273` | 4 |
| `001274` | 5, 6, S3 |

- **`001048`:** no claim rests on it. It holds HEK cell recordings and is not in the paper's own list.
- **`001031`:** no claim rests on it. It is in the paper's list, but no finding uses its 100-kHz pulses.
- **Pulses for Figures 5 and 6:** claims that need them list both `001273` and `001274`, because `001274`'s description doesn't mention those pulses.

## Details the paper leaves open
The file header lists these with their readings and marks the best supported one for most of them.
- **Soma outline:** whole outline, or eroded by 2 pixels.
- **Baseline before the stimulus:** all frames, or the last 20 ms.
- **AP detection:** a peak above 5%, or a rise of at least 5%. Di-8-ANEPPS has its own levels.
- **Sustained depolarization:** raised above the baseline before the stimulus, or above the level after it.
- **Field strength:** read as the peak. Volts convert at 36 V/cm per V, with 42 as a variant.
- **Neurons in Figure 2D:** all of them, or only those with a bracketed threshold.
- **57.7 V/cm threshold:** for 1 AP or for 5 APs.
- **Beat phase:** the modulated wave starts at its minimum or its maximum.
- **Strobe data:** debris scaling, ROI size, fit weighting and amplitude, LOESS span (0.75, 0.5 or 0.25), and regression per frame or per cycle.
- **Figure 4 tests:** paired or unpaired (the Results and the legend disagree), which time constant doubled, and what was pooled.

Some thresholds have no basis in the paper, such as "more than half of the neurons". The file labels them as standard choices.

## Changes from the earlier files
- **Sustained depolarization and "delayed" APs:** two earlier readings would have rejected the paper's own traces in Figures S1 and S2, so I replaced them.
- **Heating claim:** the paper's temperatures match neither the peak nor the RMS field. Scaling E² by 2/π gives all three within tolerance, but I found that by matching the numbers, so it is reported and not judged.

## Missing from the paper
- **Figures 1 to 6:** there is no main-text PDF, so I could not see them. That leaves out the Figure 2D bars and n, the Figure 3B points, the group means in Figures 4D and 4E, and the ROI positions in Figure 5E.
- **`fig5fg-no-migration`:** this claim needs those ROI positions from the dataset, and is blocked without them.
- **Other gaps:** the paper gives no cell shape rule, no number of tetrodotoxin or vehicle neurons, and no dataset versions.
