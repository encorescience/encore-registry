# Schwab et al. 2020: does GPi activity gate the thalamus during reaching?

A blind repeat attempt to reproduce Schwab et al. (2020), PLoS Biology 18(10), e3000829
([doi:10.1371/journal.pbio.3000829](https://doi.org/10.1371/journal.pbio.3000829)), from
[DANDI:000947](https://dandiarchive.org/dandiset/000947/0.261214.1219) (version 0.261214.1219, streamed) and the paper's own
deposit, [DRYAD:0cfxpnvxm](https://doi.org/10.5061/dryad.0cfxpnvxm) (version 79104).

- `units_and_responses.ipynb`: the link between the datasets, units, behaviour, movement responses, onset latencies, simulations.
- `pairs.ipynb`: cross-correlations, noise correlations, bursts and pauses.
- `schwab.py`: loading and measures, with the source of each parameter.

Of 47 claims, 28 are reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked. 19 of the
outcomes rest on an assumption about a method the paper leaves open. For claims on both datasets, the result from the spike
times of 000947 decides, and the result from the deposit's stored values is shown beside it.

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| `unit-link` | Reproduced |  |  |
| `table1-unit-counts` | Reproduced |  |  |
| `recording-trials-per-unit` | Reproduced |  |  |
| `table1-rest-rate` | Reproduced |  |  |
| `table1-ap-width` | Reproduced | yes |  |
| `hold-period-ramps` | Reproduced |  |  |
| `behavior-rt-mt` | Reproduced | yes |  |
| `behavior-error-rates` | Partially reproduced | yes |  |
| `figs3-emg-onset` | Reproduced | yes |  |
| `mvt-responsive-fraction` | Partially reproduced |  |  |
| `monophasic-more-in-vla` | Reproduced |  |  |
| `increases-most-common` | Partially reproduced |  |  |
| `increases-nominally-more-in-vla` | Not reproduced | yes |  |
| `fig2c-population-increase` | Reproduced |  |  |
| `integrated-change-positive` | Reproduced |  |  |
| `directional-units` | Partially reproduced | yes |  |
| `figs6a-population-no-direction-effect` | Reproduced |  |  |
| `figs6b-form-consistent-across-directions` | Partially reproduced | yes |  |
| `figs6c-integrated-change-correlated` | Reproduced |  |  |
| `figs6d-polarity-similar` | Reproduced |  |  |
| `fig3a-vla-leads-gpi` | Reproduced | yes |  |
| `fig3b-gpi-decr-lag-vla-incr` | Reproduced | yes |  |
| `fig3c-vla-decr-lead-gpi-incr` | Not reproduced |  |  |
| `gating-conflict-fraction` | Reproduced |  |  |
| `latency-no-direction-difference` | Reproduced | yes |  |
| `figs8ac-preferred-direction-latencies` | Not reproduced |  |  |
| `figs8df-ten-percent-latencies` | Not reproduced | yes |  |
| `figs9-latency-magnitude` | Not reproduced | yes |  |
| `figs5-detection-bias` | Reproduced | yes |  |
| `figs7-no-latency-bias` | Not reproduced |  |  |
| `fig4-ccf-rare` | Reproduced |  |  |
| `table2-ccf-fraction` | Partially reproduced |  |  |
| `ccf-direction-specific` | Reproduced |  | yes |
| `fig4df-population-ccf` | Reproduced |  |  |
| `ccf-sign-balance` | Reproduced |  |  |
| `ccf-peak-tracks-noise` | Reproduced | yes |  |
| `ccf-sensitivity` | Reproduced | yes | yes |
| `fig4-noise-corr-rare` | Not reproduced |  |  |
| `table2-noise-corr-fraction` | Partially reproduced |  |  |
| `noise-corr-sign-balance` | Reproduced |  |  |
| `figs12-gpi-gpi-synchrony-low` | Partially reproduced |  | yes |
| `fig5-vla-decrease-after-gpi-bursts` | Partially reproduced | yes |  |
| `fig5-pairs-mostly-decreases` | Not reproduced | yes |  |
| `fig5d-pauses-follow-bursts` | Partially reproduced | yes |  |
| `gpi-burst-pause-durations` | Reproduced | yes |  |
| `fig1-vla-localization` | Blocked (data_missing) |  |  |
| `fig6-simulation` | Reproduced |  |  |

## Checks of the data

- The digests of the Dryad files match the archive's list.
- Units of the two datasets are matched by file, channel and sort code, and their mean rate functions are compared. This also
  shows that spikes and trials share a clock in every file with units of the paper.
- Trial times, durations, sampling rates and spike times are in plausible ranges. Spikes lie within the recordings.
- Units of one file are compared for shared spikes.
- The two published versions of 000947 are compared.
- The groups and table columns of every pre-MPTP file are listed. None holds stimulation or mapping data.
- The detection of onsets is run on the deposit's own mean functions and compared with its stored onsets.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
