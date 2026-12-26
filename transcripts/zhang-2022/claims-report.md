I've written `claims/zhang-2022.yaml` with 41 claims. All 41 quotes match the paper word for word, and the file passes the schema. The checker still exits non-zero on one item: it can't find the p-value in `fig9b-gmm-clusters`. The paper misprints it as "p < 0.00,001"; I confirmed it by reading and recorded it as 0.00001.

## Text read
- **Paper:** the version of record (PMC9761682), including Methods, Tables 1 to 3 and all figure legends. It cites no supplement.
- **Figures:** no PDF was supplied, so I did not see them.
- **Code:** none read. The paper links no repository, but the Figshare item is titled "Data + code", so the code is probably inside its zip. The author should read it first, as it may settle the open details below.

## Counts
Of the 41 claims, 41 have quotes, 23 have statistics (76 p-values), 28 have expected values and 39 have criteria. The two without a criterion are the unclassified shares, which their expected values settle.

## Details the paper leaves open
| Detail | Readings named |
|---|---|
| Trough bins of the tetradirectional (TD) score (45° is not a multiple of 6°) | mean of the bins on either side; one of them alone |
| Cells that meet both the head direction (HD) and a multidirectional definition | counted as HD; counted as multidirectional |
| Samples in the Kolmogorov-Smirnov tests | all cells and lags pooled; mean correlograms |
| Subgroup rules for TD cells in single compartments | between-compartment: all four or only the passing compartments; within-compartment: same or any three |
| Shuffle comparison for within-compartment TD scores | paired with each cell's shuffle mean; against zero |
| Dark trials | Rayleigh length quadrupled or plain; ANOVA repeated-measures or independent |
| 1-box results | medians over all cells or passing cells; arena bidirectional score in both trials or either |
| Rotation angles (174° and 188°) | mean of per-cell angles or peak of the mean curve; preferred-direction change or correlogram peak |
| Dwell-time Rayleigh test | weights in seconds; weights as shares |
| Egocentric boundary pass | which baseline trials and environments count |
| Interspike interval latency | width at half maximum; latency to half peak |
| Burst index | share of intervals; share of spikes |
| Tuning width | half height from zero or from the minimum; baseline or door-closed trials |
| Cluster quality test | parametric; nonparametric |

Smaller open points, such as which trial a mean firing rate uses, are in the criteria.

**Limits I set:** the paper gives none for two claims, so I chose them and marked them as mine. They are 45° for `no-hierarchy-of-compartments` and 5% for a partial result in `fig7-few-egocentric-cells`. For `fig5d-cue-rotation` the paper gives no rule for "responded", so its readings and the two-cell minimum are also mine.

## Inconsistencies in the paper
These are listed in the file's opening comment:
- The shuffle counts cover 478 and 660 cells, against 575 and 743 recorded.
- The "repeated-measures" F(2,78) has the degrees of freedom of independent groups.
- One t-test, t(28) = 1.70 with p = 0.05, is one-tailed.
- Most interspike interval latencies exceed the stated 50 ms window.
- The tuning width F of 11.33 does not follow from Table 3's means and errors, which give about 20.0. The effect sizes do fit groups of 9, 9 and 102 cells, and the criterion uses those.

## Missing from the paper
- A definition of tuning width.
- The dysgranular or granular assignment of each cell; Table 2 gives recording sites per rat only.
- Any test or values for cluster quality.
- Any count or rule for cue-rotation responses.
