# Peyrache et al. (2015) from DANDI:000056 and CRCNS:th-1

Tests the findings of [Peyrache, Lacroix, Petersen and Buzsaki (2015)](https://doi.org/10.1038/nn.3968) on
[DANDI:000056](https://dandiarchive.org/dandiset/000056/0.261106.1949) and
[CRCNS:th-1](https://doi.org/10.6080/K0G15XS1), two copies of the recordings of seven mice. Of 35 claims, 21
are reproduced, 8 partially reproduced and 6 not reproduced.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| `recording-sample` | Reproduced |  |
| `supptable1-per-animal` | Reproduced | yes |
| `hd-cell-fraction` | Reproduced | yes |
| `hd-fraction-hd-shanks` | Reproduced |  |
| `ensemble-sizes` | Not reproduced |  |
| `sleep-duration` | Reproduced |  |
| `adn-pos-peak-rate` | Reproduced | yes |
| `adn-pos-hd-information` | Reproduced |  |
| `supfig2a-unimodality` | Not reproduced | yes |
| `fig2a-rates-preserved` | Reproduced |  |
| `fig2b-pair-correlations-preserved` | Reproduced |  |
| `fig2f-sws-tenfold-faster` | Partially reproduced |  |
| `fig2e-decoded-speed` | Partially reproduced |  |
| `fig2f-rem-similar-to-wake` | Reproduced |  |
| `fig3a-packet-60-degrees` | Partially reproduced |  |
| `fig3a-adn-stronger-than-pos` | Partially reproduced | yes |
| `supfig5-rate-independent` | Not reproduced |  |
| `fig3b-packet-coherence` | Reproduced |  |
| `fig4b-noise-correlations` | Reproduced |  |
| `fig4c-noise-adn-vs-pos` | Reproduced |  |
| `fig4d-ole-near-bayesian` | Partially reproduced | yes |
| `fig4e-ole-covariance` | Not reproduced | yes |
| `decoding-tracks-hd` | Reproduced |  |
| `fig5b-sleep-tuning-similar` | Reproduced |  |
| `fig5b-adn-decoded-tuning` | Partially reproduced |  |
| `fig5d-adn-predicts-pos-reliably` | Reproduced |  |
| `fig5e-readout-windows` | Partially reproduced |  |
| `fig5e-adn-predicts-pos` | Partially reproduced |  |
| `fig6a-fast-oscillation` | Reproduced |  |
| `fig6b-adn-synchrony` | Reproduced |  |
| `fig7-adn-pos-connections` | Not reproduced |  |
| `fig7c-adn-triggered-pos-lfp` | Reproduced |  |
| `fig7d-same-preferred-direction` | Reproduced |  |
| `fig7e-driven-pos-hd-information` | Reproduced | yes |
| `fig7e-interneurons-no-difference` | Not reproduced | yes |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The attempt record, with the numbers, the assumptions and the differences from the method of the paper, is
[`attempts/peyrache-2015-03.yaml`](../../attempts/peyrache-2015-03.yaml).

- `reproduce_peyrache_2015.ipynb`: the analysis, about 50 minutes on 4 CPUs. It streams all data.
- `earlier_findings.ipynb`: written after the attempt, when it was reconciled with `peyrache-2015-02`. It checks the
  earlier findings that this attempt did not report, and the choices behind the outcomes that differ. It tests no claim.
- `thhd.py`: loading both archives, and the measures (tuning, HD classification, information, speed fit,
  decoders, coherence, spike train prediction, jittered correlograms, connections).

A few printed values move slightly between processors, through rounding: speed fits whose speed the data do not
determine, packet coherence, and cells predicted at almost 0 bits per spike. No outcome depends on them.

## Checks of the data that passed

- 42 sessions of 7 mice; head direction in radians, 0 to 2 pi; spike times sorted in every unit.
- Position and spikes share a clock in the waking epoch of all 42 sessions, to within the 0.25 s steps tested.
- Head direction in the DANDI files equals the .ang files of AngFiles.tar in th-1 in all 33 sessions that
archive holds.
- All 14 spike trains of Mouse24-131213 are identical in the two archives, and all 49 thalamic units of
Mouse32-140822 have the same spike counts.
- The HD flags stored in the files give the 111 post-subicular HD cells of the paper. In the 29 thalamic sessions
used they give its 242 as well, but this is not an independent check, since the sessions were chosen partly on
the numbers of flagged cells.
