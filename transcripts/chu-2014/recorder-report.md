I wrote both files and changed nothing else. `targets/dandisets.json` has no entry for CRCNS pvc-5, so the notes make no statement about a CatalystNeuro conversion.

**`docs/pilot-notes/chu-2014-01.md`**

# chu-2014, Chu et al. 2014

Fifteen claims reproduced on the dataset, 13 partially, 12 not reproduced and
14 blocked, all for missing data. The deposit holds one of the paper's two main
monkeys, M1, so every outcome speaks for M1 alone. Twelve outcomes rest on an
assumption, among them the sign of the ocular dominance (OD) index and the
reading of a p-value "with cross-validation" as the median over the training
fits, and five change with the seed. The first verification round agreed with
49 of the 54 outcomes. The author took three of its five objections, moving
`fig6hi-raw-peak-declines` and `fig6lm-cs-weak-decline` from not reproduced to
partially reproduced and `table1-od-non-significant` from partially reproduced
to reproduced, and kept `firing-rates` as reproduced and `fig8-od-pair-types`
as partially reproduced. The second round agreed with all 54, and nothing was
proposed after it, so there was no third round. CRCNS pvc-5 is recorded as
`unversioned`. The paper, Chu, Chien and Hung, "Tuning dissimilarity explains
short distance decline of spontaneous spike correlation in macaque V1" (Vision
Research 96:113-132), records spontaneous activity in V1 of anesthetized
macaques with 64-site arrays and fits generalized linear models of correlation
probability (CP) and correlation strength (CS) on the similarity of OD,
SF/phase/orientation, spatiotemporal receptive field (STRF) and color tuning
and on horizontal distance; it reports that both tuning similarity and
correlation fall with distance, and that distance adds nothing once tuning is
included. The claims were written from the publisher's article in press proof
without the supplement (Figures S1 to S3), and the paper links no code. Tuning
similarity and CP fall with distance (R = -0.969 for CP against -0.9), 441 of
2278 pairs are significant against 404, and the model ranks pairs above chance
(AUC 0.698 across cells and 0.712 across pairs, against 0.69 and 0.70) and
above shuffled data. The main claim, `fig11ef-distance-adds-nothing`,
reproduces on the deposited correlations, but the test is weak (80% power only
for 5.7 points of explained variance for CP and 26.6 for CS), and with
correlations recomputed from the spikes the paper's test finds a contribution
of distance to CS in 15 to 30 of 100 redraws, against 1 of 100 with the
deposited values. Explained variance across cells is 6.2% for CP and -6.7% for
CS, against 13.6% and 14.2%, and no variant reaches the paper's values for the
five-factor model across cells; across pairs it is 12.0% and 15.7%. The
goodness of fit, most model coefficients, the separate contribution of each
tuning (1 of 6 comparisons), the reduced additivity and the absence of an
effect of vertical and diagonal distance are not reproduced either. The blocked
claims need the second or third monkey or the recordings of the stimulus
blocks. Round 1 found that the log transform alone should not settle
`fig6lm-cs-weak-decline`, that the deposited significance and strengths differ
from the paper's stated method, that very small strengths might drive the CS
results, and that the criterion of `fig8-od-pair-types` asks for the most
contra-contra pairs where the paper says "many"; in reply most model claims
were rerun on recomputed correlations and without the smallest strengths, and
the last point went to a reader in `questions/chu-2014.yaml`, where it is still
open. Round 2 found 11 sentences the outputs did not support or that overstated
them, which were corrected, and the six model claims not yet rerun were
repeated; `distance-equal-sampling` would become not reproduced on recomputed
correlations. The author's run took about 50 minutes (05:20 to 06:10 UTC), and
the notebook ran in about 9.5 minutes at first, mostly the jitter test, and
18.5 minutes at the end. A first jitter code that was too slow and a first unit
matching that allowed invalid clusters were replaced before the final run.

The dataset holds one monkey and one recording block, the 15 min of spontaneous
activity; M2, the third monkey and the spikes of every stimulus block are
absent, and the tuning data exist only as pairwise similarities, which blocks
14 of the 54 claims (major). `SigPairs` marks 31 pairs as significant whose
corrected height is under 0.0005, less than the median of the pairs marked not
significant (0.00076), and at most 2 of them are significant when the test is
run on the deposited spikes; without them 410 significant pairs remain, near
the paper's 404, and with them the explained variance of strength across cells
is negative (major). The correlogram heights in `M1_CCG.mat` are not those the
paper's 1 ms bins give on the deposited spikes: the recomputed jitter-corrected
peak is 4 times the deposited one (median), and the deposited values fit a
correlogram smoothed over about 15 ms, which neither the paper nor the data
description mentions (major). In 39 pairs both heights are exactly 0, though
their spikes have 13 to 685 coincidences in the peak bin, so the zeros are
placeholders (major). The variable `Tag` is described as marking same-channel
pairs but is 1 for the 2196 pairs kept and 0 for 82, of which 61 are on
different channels and excluded without explanation (major). The mean
SF/phase/orientation similarity is 0.28 where Table 3 gives 0.17, so the files
may come from a different version of the analysis (major). One of the 68 units
is on channel 127, which has no spike file; the pair files do not say which
units a pair joins, though this can be recovered; the checkerboard and color
stimulus files do not describe the paper's stimuli; and 10 of the 95 sorted
clusters have more than 5% of interspike intervals under 2.5 ms, where the
paper says such clusters were sorted again (all minor). In the paper, the pair
counts are all the pairs that 68 and 50 units can form although same-channel
pairs and 101 double detections are said to be left out, and in Table 2 the
five-factor model has a lower log-likelihood than the three-factor model nested
in it, with printed p-values half of those of chi2(2). Six questions are put to
the paper's authors: how the splits across cells were drawn and explained
variance averaged over them, what a p-value with cross-validation is, whether
strength was log-transformed for Figure 6L and 6M and on which pairs, how the
spikes were jittered and the deposited heights computed, what limits separate
the OD classes and whether the OD index of each unit can be added, and whether
the 31 pairs were among the 404.

The author's points on the protocol: it has no rule for a two-monkey criterion
when one monkey is absent, and the M1 part was applied; `measured` needs one
value per expected value and allows no nulls, so only the M1 values were
listed; some two-part criteria have no rule for a partial result, and partial
was used when one part held; it is unclear how to score a significant change in
the opposite direction for a claim that a factor adds nothing; thresholds
counted over both monkeys had to be scaled to M1; it does not say whether
deposited or recomputed values decide, and the deposited ones were used; it
gives no guidance on recovering hidden variables, which was done for the OD
index as a stated assumption; the rule that finding cells load only what they
need conflicts with findings that need the matched units; it has no tie-break
for equally supported readings; and the dataset DOI was taken from
`targets/crcns.json`.

**`summaries/chu-2014-01.md`**

In the one monkey deposited, the paper's central finding held on the deposited correlation values: spike correlation became less likely with cortical distance, and distance added nothing to a model that already had tuning similarity. This is less secure with correlations recomputed from the spikes, where some tests find that distance adds to correlation strength. The model picked out correlated pairs better than chance but explained far less variance than reported (6.2% against 13.6% for correlation probability), possibly because the paper does not fully describe its cross-validation splits. The separate contributions of orientation, receptive field and color tuning mostly missed significance in a weak test. Agreement between monkeys could not be tested, as the second is not deposited.
