# Blackwell, Lesicko, Rao, De Biasi & Geffen (2020) from DRYAD:1t61c80

Tests the findings of [Blackwell et al. (2020)](https://doi.org/10.7554/elife.51890) on [the
authors' Dryad deposit](https://doi.org/10.5061/dryad.1t61c80), version 78699. It holds spikes of
units in the inferior colliculus and auditory cortex, the authors' processed arrays and their
code.

Of 49 claims, 32 are reproduced, 10 partially reproduced, 6 not reproduced and 1 is blocked.

| Claim | Outcome |
|---|---|
| fig1d-opsin-expression-ic | Blocked: data missing |
| fig2c-chr2-laser-alone-increase | Partially reproduced |
| fig2c-chr2-change-not-normal | Reproduced |
| fig2d-archt-laser-alone-little-change | Reproduced |
| fig2d-archt-change-normal | Reproduced |
| fig2e-chr2-click-response-decrease | Reproduced |
| fig2e-chr2-click-spontaneous-increase | Reproduced |
| fig2f-archt-clicks-no-effect | Reproduced |
| fig3a-chr2-spontaneous-increase | Reproduced |
| fig3a-chr2-magnitude-decrease | Reproduced |
| fig3b-archt-tones-no-effect | Reproduced |
| fig3s1-chr2-noise-correlations | Not reproduced |
| fig3s2-ac-example-units | Reproduced |
| fig4a-chr2-sparseness-decrease | Partially reproduced |
| fig4a-chr2-sparseness-other-units | Reproduced |
| fig4b-archt-sparseness-little-effect | Partially reproduced |
| fig5a-dcic-spontaneous-increase | Reproduced |
| fig5a-dcic-magnitude-decrease | Reproduced |
| fig5b-cnic-little-change | Partially reproduced |
| fig5c-dcic-sparseness-decrease | Partially reproduced |
| fig5d-cnic-sparseness-no-effect | Reproduced |
| fig5-matched-rates-below-40hz | Reproduced |
| fig6b-linear-fits | Reproduced |
| fig6c-top7-tone-evoked-response | Reproduced |
| fig6d-best-frequency-little-effect | Not reproduced |
| fig7-drc-rate-subsets | Reproduced |
| fig7b-lobe-persistence | Partially reproduced |
| fig7c-increased-units-positive-lobes-shrink | Partially reproduced |
| fig7c-decreased-units-temporal-width | Not reproduced |
| fig8b-pv-activation-ic-no-effect | Reproduced |
| fig8c-pv-activation-ic-sparseness | Not reproduced |
| fig8d-pv-suppression-ic-no-effect | Reproduced |
| fig8e-pv-suppression-ic-sparseness | Not reproduced |
| fig8f-pv-activation-ac-suppression | Reproduced |
| fig8g-pv-activation-ac-sparseness | Partially reproduced |
| fig8hk-pv-all-layers | Reproduced |
| fig8i-pv-suppression-ac-spontaneous | Reproduced |
| fig8j-pv-suppression-ac-sparseness | Reproduced |
| fig8s1-pv-activation-ic-by-state | Reproduced |
| fig8s1-pv-activation-ac-by-state | Reproduced |
| fig9b-sst-activation-ic-no-effect | Reproduced |
| fig9c-sst-activation-ic-sparseness | Reproduced |
| fig9d-sst-suppression-ic-spontaneous | Reproduced |
| fig9e-sst-suppression-ic-sparseness | Not reproduced |
| fig9f-sst-activation-ac-suppression | Reproduced |
| fig9g-sst-activation-ac-sparseness | Partially reproduced |
| fig9hk-sst-all-layers | Reproduced |
| fig9i-sst-suppression-ac-spontaneous | Partially reproduced |
| fig9j-sst-suppression-ac-sparseness | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's. TOP7 follows the authors' arrays, each laser condition
ranked on its own trials, which the Methods do not say. Claims of absence are judged with this
ranking too, following the claims file's rule that the code settles open readings. Its rule for
absence names reading (a); under (a) the absence would fail in fig3b, fig5b, fig8b, fig8d, fig9b,
fig9d and fig9i, and these sections say so. In fig8b, fig8d, fig9b and fig9d (a) can be run only on
the units with raw spikes. Sparseness uses the 75 ms window of the claims file. The Methods give it
for other measures, and no window for sparseness. The code's 50 ms window, which gives the printed
values, is a variant. With 50 ms fig4a (decrease), fig5c, fig8g and fig9g would be reproduced. In
IC the PV and SST subsets are computed here from the authors' PSTHs, and their sparseness from the
units with raw spikes. Over what the standard deviation of the subsets is taken, and how spike
trains were scrambled for the STRFs, are assumptions, and other choices are shown.

Two results need care. The subsets of fig4b, fig8c and fig9e are chosen on the trials that are
then tested. This gives p < 0.05 without any effect of the laser, in 90 to 100% of random swaps of
the laser labels for fig8c and 55 to 80% for fig9e. So "not reproduced" for these two means that
the criterion's test failed, and the p-values alone do not show an effect of the laser.

- For fig8c there is weak evidence for a small rise in sparseness. The rise in the units whose
  magnitude increases (+0.043) is larger than in any of 200 swaps, but it is not significant when
  the units are chosen on one half of the trials and tested on the other. All 196 units together do
  not change at the 3 highest sound levels (p = 0.2) and rise at all 8 (+0.008, p = 0.019).
- For fig9e the evidence is weak and inconsistent. The units whose magnitude decreases fall in one
  split half (p = 0.033) and not in the other (p = 0.72), and all 88 units together do not change
  (p = 0.91).

What was found about the dataset:

- In the ArchT subset lists the labels are swapped. The list called "mag increase" holds units
  whose magnitude falls, and the reverse, and so for spontaneous activity.
- The PV and SST subset lists for IC name the wrong units. Their lengths match the numbers of
  units above 1 SD, but the named units do not show the listed change. The lists look like row numbers
  looked up in a longer list of names.
- In `cellTTall2`, units of tetrode 10, the deepest, are labelled 1, the shallowest.
- Raw spikes are missing for part of the IC units of the PV and SST cohorts (196 of 223, 20 of 46,
  58 of 105 and 88 of 177 units are there).
- Five pairs of units recorded together share 20 to 48% of the smaller unit's spike times, four in
  IC of the PV-ChR2 cohort and one in AC of the SST-ArchT cohort. Six more pairs share 11 to 18%.
  Nothing marks them.
- Tuning files for two of three laser onsets that `Figure6.m` reads are missing.
- `CellInfo` of the 136 units of M3230 gives mouse 230 and tetrode 0.
- 24 raw files in the IC folders of the PV and SST cohorts belong to units that are not in the
  authors' arrays, and nothing marks them.

Checks made: unit counts per cohort and mouse against Table 1, trials per frequency, laser onsets
against the response before the tone, the laser times of the chord recordings and of every
laser-alone file, the tones in each repeat, the raw spikes against the authors' PSTHs, the subset
lists and tetrode labels against the raw spikes, and units that share spikes, among all units with raw
tone recordings but two.

The attempt record, with the reasons, is
[`attempts/blackwell-2020-01.yaml`](../../attempts/blackwell-2020-01.yaml).

- `reproduce_blackwell_2020.ipynb`: the analysis, about five minutes.
- `icfeedback.py`: loading, rates, sparseness, subsets and STRF lobes. Other notebooks on this
  deposit can import it.
