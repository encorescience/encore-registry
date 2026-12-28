The round-1 revision of `zhu-2026-01` is done. One outcome changed, and the record now has 22 claims reproduced, 1 partially reproduced and 5 blocked. The entry re-ran from a clean environment with 0 errors (91 s). Nothing is committed.

## Outcomes
- **`fig2e-unimodal-continuum` changed from reproduced to partially reproduced.** The verifier was right that my dip test had replaced the criterion. Judged on the histogram peaks, "one peak" holds in no recording strictly, and only in pens 2 and 3 if bumps of 2 or 3 neurons are ignored. The dip test stays as a variant, with its low power shown.
- **`fig3ab-lag-distance-and-order` stays blocked**, as the verifier also concluded. The write-up now says part (2) held, and that the criterion read literally would give partially reproduced.
- **Nine reproduced outcomes are now marked as resting on an assumption:** the orientation at which the authors stored their indices, which the paper does not explain. Each would change at the orientation with the largest population response.

## For round 2 to weigh
- **`bown-all-compartments` reverses under the other orientation.** Ownership then depends on compartment (chi-square 19.29, p = 2.4e-04, against 4.78, p = 0.19). I had not run this variant in round 1.
- **Several pair-level results weaken when neurons are the unit.** These tests decide no outcome, but I added the problem as a finding about the paper.

| Result | p with neurons as the unit (clustered) |
|---|---|
| Pooled ownership slope | 4.3e-06 |
| Asymmetry shift, 4A/B-5/6 | 0.0033 |
| Asymmetry shift, 4C-2/3 | 0.020 |
| Ownership coefficient in the linear model | 0.061 |
| Asymmetry shift, 4A/B-2/3 | 0.079 |
| Asymmetry shift, 4C-5/6 | 0.095 |

## Added or corrected
- **README:** its full text is printed and its digest checked.
- **CCGs:** peak lag and asymmetry are recomputed from spikes for all 1974 identified nCRF pairs. All trials fit the stored values better than 8x8 dva trials alone.
- **Units that share spikes:** the CCG comparisons, slopes and linear models are repeated without the 8 smaller units. The CCG comparisons and ownership results hold.
- **`layer_depth`:** its meaning is taken from the authors' script, and it reproduces every neuron's stored compartment. This finding now has its own cell.
- **Record:** round 1 is recorded for all 28 claims, with the verifier's reasons and my responses.

## Not done, and why
- **Neuron-level tests on the CRF side:** those pairs have no neuron numbers, so their variance is assumed to grow as the nCRF pairs' does.
- **Printed CRF pair counts per recording:** the deposit cannot show why they differ from the files.
- **Supplementary files 1 to 3 and the figure images:** not available, so not compared.
- **Reader questions:** none added, because the verifier found no misreading that changes an outcome.

One of my shell commands hung for an hour on a mistake of mine; it cost time but affected no results.
