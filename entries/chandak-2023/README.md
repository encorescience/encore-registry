# Chandak & Raman (2023) from Figshare 22656154

Tests the findings of [Chandak and Raman (2023)](https://doi.org/10.1038/s41467-023-40443-2) on
[FIGSHARE:22656154](https://doi.org/10.6084/m9.figshare.22656154.v1), version 1: palp-opening
responses of locusts to 22 odorants, spike counts of 89 projection neurons (PNs), palp tracking after
conditioning, multi-unit signals of behaving locusts, and the authors' code.

| Claim | Outcome |
|---|---|
| Preference index and three classes of odorants (`fig1c-preference-classes`) | Reproduced |
| No sex difference for any odorant (P > 0.1) (`supp1a-no-sex-difference`) | Not reproduced |
| Vapor pressure poorly explains palp openings (R2 0.1) (`fig1d-vapor-pressure`) | Reproduced |
| Responses rise slightly over trials (R2 0.23) (`fig1e-no-fatigue`) | Reproduced |
| Subsets of 18 or more locusts give the same preferences (`fig1f-monte-carlo-converges`) | Reproduced |
| Consistent responses to six presentations of hexanol (`supp1d-repeated-presentation`) | Blocked: data missing |
| More ON and OFF responders, fewer inhibited PNs, with valence (`fig2d-responses-follow-valence`) | Partially reproduced |
| Counts of PNs by number of odorants (`fig2f-pn-selectivity`) | Partially reproduced |
| PNs that switch between ON and OFF with valence (`fig2c-on-off-switching`) | Partially reproduced |
| Few single PNs correlate with preference (4 ON, 2 OFF) (`fig2e-single-pn-valence-correlation`) | Partially reproduced |
| Appetitive and unappetitive ON trajectories do not overlap (`fig3a-pca-on-trajectories`) | Reproduced |
| ON responses cluster by valence (`fig3b-dendrogram-on`) | Not reproduced |
| ON activity predicts preference (R2 0.726) (`fig4b-on-regressor`) | Reproduced |
| OFF activity predicts it less well (R2 0.489) (`fig4c-off-regressor`) | Reproduced |
| Shuffled scores are not predicted (`fig4bc-shuffled-control`) | Reproduced |
| Regression weights are stable (`fig4d-weights-stable`) | Reproduced |
| ON and OFF weights differ (`fig4e-on-off-weights-differ`) | Reproduced |
| Error falls with the number of PNs (`supp2a-error-falls-with-pns`) | Reproduced |
| Poor prediction across periods (R2 0.291 and 0.156) (`supp2bc-cross-period-prediction`) | Partially reproduced |
| ON-conditioning works for hexanol and IAA only (`fig5b-on-conditioning`) | Reproduced |
| OFF-conditioning (0.5 s) works for hexanol, not benzaldehyde (`fig5d-off-conditioning`) | Reproduced |
| Palps open later after OFF-training (`supp4-off-training-slower`) | Reproduced |
| No learning with a 4 s gap (`fig6a-no-learning-4s`) | Reproduced |
| Cross-learning to hexanol and IAA (`fig6b-cross-learning`) | Partially reproduced |
| Learning only with gaps up to 2 s (`fig6cd-reward-timing`) | Partially reproduced |
| PN activity maps onto palp dynamics (`fig7-pn-activity-predicts-por-dynamics`) | Reproduced |
| Six models with similar weights, 21 positive and 19 negative (`fig8ab-weights-similar`) | Partially reproduced |
| Weights follow the tuning of the PNs (`fig8c-weights-follow-tuning`) | Reproduced |
| Four clusters of ON and OFF responses (`fig9ab-four-clusters`) | Partially reproduced |
| ON responses are more alike within a valence group (`fig9c-on-similarity`) | Reproduced |
| The same for OFF responses (`fig9d-off-similarity`) | Reproduced |
| ON and OFF strength go together (0.42) (`supp5a-on-off-strength`) | Reproduced (rests on an assumption) |
| Manifolds in behaving locusts overlap less after training (`supp6-manifolds-in-behaving-locusts`) | Not reproduced (rests on an assumption) |
| Two encoding ensembles (`fig10c-odor-ensembles`) | Reproduced (rests on an assumption) |
| Hebbian model of cross-learning (`fig10de-hebbian-model`) | Reproduced |
| NMR and infrared spectra do not predict preference (`supp7-chemical-features`) | Reproduced |
| Palp dynamics follow neural similarity to the trained odorant (`supp8-por-follows-neural-similarity`) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

One problem in the data bears on the results. PNs 53 to 60 have nearly the same spike trains for
hexanol and isoamyl acetate, trial by trial. The notebook runs every claim on the PNs again without
them. One outcome would change: the variance of Figure 3a rises from 32.0 to 33.3%, above the limit of
33%, and the claim would be partially reproduced. Some other values come closer to their limits or pass
them, with no change of outcome.

Several printed results appear only with the authors' code or stored values, where these depart from the
Methods:

- the clustering of Figure 3b, which separates the odorants only when a baseline is subtracted;
- the exact fractions of Figure 6b to 6d, which need palp responses sought to the end of the recording
  and a threshold cut to a whole number (the longer window alone brings every fraction within tolerance);
- the fall in inhibited PNs with valence in Figure 2d, the 11 PNs like PN C in Figure 2c, and the two OFF
  neurons of Figure 2e;
- the 21 positive and 19 negative weights of Figure 8a and 8b;
- the four variances of Supplementary Figure 6, which match exactly with the smoothing and baseline of the
  authors' script. With the 1 s baseline of the Methods three of the four are within tolerance, and the
  first misses narrowly (24.19%, limit 24.84%). The separation of the two groups grows after training in the
  ON period and falls in the OFF period with either baseline.

Checks made on the data: the MD5 of the file; the numbers of odorants, locusts, PNs, trials and bins;
that each locust had each odorant once; the time of the odor, from the PN response; missing values and
repeated traces in the palp and PN arrays; and the count array against the spike times of the three
recordings that have them. The locust each PN comes from is not given, so nothing could be checked by
animal.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/chandak-2023-01.yaml`](../../attempts/chandak-2023-01.yaml).

- `reproduce_chandak_2023.ipynb`: the analysis. It takes about ten minutes, most of it the regressions
  on random subsets of PNs.
- `locust.py`: loads the deposit from Figshare into memory and holds the measures, each with the source
  of its parameters. Other notebooks on this deposit can import it.
