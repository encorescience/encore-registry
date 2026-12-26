The Baratham et al. (2022) attempt on CRCNS ac-7 is finished. Of 38 claims, 17 are reproduced, 8 partially reproduced, 6 not reproduced and 7 blocked. The entry check passes with 0 errors, the clean run passed, and the handover package is built. Nothing is committed or pushed, and I did not verify my own work.

## 1. Outcomes

† marks an outcome that rests on an assumption another reading would change.

| Claim | Outcome | Key numbers |
|---|---|---|
| tuned-electrode-counts | blocked, data missing | four of five placements |
| hg-most-tuned | not reproduced | gamma 287, high gamma 266 |
| fig1e-hg-peak | reproduced | peak at 94.5 Hz |
| fig1e-multiunit-response | reproduced | 11 to 18 SE above baseline |
| fig1-hg-exceeds-5sd | reproduced † | 60.8% of presentations at 0 dB, 30.5% at -10 dB |
| fig1-low-frequencies-unmodulated | reproduced | at most 0.48 SD |
| fig2-v-shaped-tuning | partial | holds for tMuA (thresholded multiunit activity), not high gamma |
| fig2g-boundaries-overlap | not reproduced † | differences up to 18.4 dB |
| fig2c-tonotopy | blocked, metadata insufficient | grid orientation not given |
| fig2d-neighbours-differ | reproduced † | 19 pairs; none with Eq. 6 as adopted |
| fig2h-median-bf | reproduced | 9.12 kHz; shuffled data also pass (7.97) |
| fig2h-bf-by-component | reproduced † | p = 0.0036; paper's p < 0.001 does not hold |
| bf-correlated-across-components | reproduced | median R 0.947 |
| fig2i-median-bandwidth | reproduced | 1.40 octaves |
| fig2i-bandwidth-decreases | partial † | one step rises |
| fig3-model-fit-quality | not reproduced | median R2 0.95 to 0.999, tMuA 0.585 |
| fig3-weights-localized | not reproduced | 94.5, 100 or 59.2% by pooling; paper 70% |
| fig3c-dv-exceeds-ap | blocked, metadata insufficient | grid orientation not given |
| fig3c-lower-frequencies-spread | partial †, seed sensitive | holds along one axis |
| fig3ab-tmua-weights-smaller | reproduced † | four of four neighbours |
| fig4f-peak-near-100hz | partial | recordings 94.5 Hz, simulation 47.2 Hz |
| fig4g-correlation-mean-normalized | not reproduced | 0.775; 0.901 with the code's baseline |
| fig4g-correlation-zscored | not reproduced † | 0.839; within tolerance at -10 dB |
| fig4f-simulation-lacks-low-frequency-zscore | reproduced | beta 0.155 against 0.189 |
| fig5a-simulation-magnitude-and-frequency | partial | the 35 Hz run breaks the order |
| fig5c-experiment-magnitude-and-frequency | partial † | frequency dips between -40 and -10 dB |
| fig5c-curves-correspond | partial † | 5 of 8 points within 1 SD |
| fig6a-infragranular-largest-raw | reproduced | layers V and VI largest |
| fig6b-layer-shares-high-gamma | partial | 56.3, 29.9 and 13.8% |
| fig6-layer5-lesion | reproduced | 60% drop at 94 Hz |
| fig6d-contribution-grows-with-depth | reproduced | slope positive, p = 0.12 |
| fig7c-slices-largest-raw | reproduced | 800 to 1400 um largest |
| fig7d-slices-share-high-gamma | reproduced | 56.8% |
| secondary-peak-375hz | reproduced | 104 of 267 electrodes, 83 of them in one rat |
| fig4c-layer-time-to-peak, fig6f-layer-regression, fig7ab-segments-by-depth, fig7h-slice-regression | blocked, data missing | no spikes, membrane potentials or segment counts |

## 2. The data set, assumptions and questions

**Major findings about the data**
- R6_B10 and R6_B16 have no trials table. The tone sequence shared by the other two files fits their responses, so I used it.
- One placement and one rat are missing. Three grids have 64 channels, not 128, and each tone has 20 repeats, not 25.
- The grid orientation is not given.
- In R32_B7 the clock of the played sound drifts about 17 ms against the recording. The trials table and marks are safe to use.
- In R32_B7 five channel pairs carry almost the same signal, one of them 800 um apart.
- The 35 Hz simulation has a background 3.7 to 4.9 times that of the other runs, with no explanation.
- The simulation's spikes, membrane potentials and segment counts are not included.

**Minor findings about the data**
- `recorded_stim` is a copy of the mark track.
- Descriptive fields hold placeholders ("foo", "TODO").
- In three recordings almost every electrode prefers the same tone, 6608 Hz.

**Assumptions, each also a question for the paper's authors**
- **tMuA threshold:** 4 SD in the 500 to 1100 Hz band.
- **Tuning boundary:** the inflection point is the softest zero of the second derivative, and the boundary is scaled to the loudest level.
- **Tuning test:** entries are shuffled along each axis in turn.
- **Best frequency:** the tone with the largest response, for Figures 2d and 5c.
- **Linear models:** tuned electrodes as regressors, with the default settings of `pyuoi`.
- **Sound level:** 0 dB for Figures 1 and 4. The code's `amp == '7'` is -10 dB in these files.

I asked no questions of a reader.

## 3. Where the protocol was unclear

1. **Unversioned archive:** there is no version to pin, so I recorded `unversioned` and put MD5 sums in the header.
2. **Seeds for shared models:** five claims use one set of models, but seeds are per claim. I fitted the adopted reading under each claim's own seeds; the other readings share one seed.
3. **"Any reading" against "the reading they all give":** I used "any" for reported numbers and the adopted reading elsewhere.
4. **`assumed` on criterion cut-offs:** it is unclear whether it covers cut-offs the claims file itself calls assumptions. I did not mark those.
5. **Partial outcomes:** some criteria define only "reproduced". For fig4f I used the protocol's general wording.
6. **Criterion against published code:** they use different simulation baselines in fig4g. I followed the criterion and reported the other as a variant.
7. **Severity of the clock drift:** the table lists "different clocks" as critical. I rated it major because correct times are in the same file.
8. **Copy-and-run finding cells:** cells on neural responses need the loaded data, so some findings are not standalone.

## 4. Runtime and failures

- The final clean run took 40 minutes, over the ten-minute aim but under the 60-minute limit. Loading took 13 minutes and the linear models about 20.
- An earlier full run gave the same numbers.
- `pyuoi` does not install on this Python, so I wrote the algorithm out and checked it on made input.
- The two preprocessing variants (60 Hz notch, common average) ran on R18_B12 only.
- During development I kept derived measures and the simulated traces in a temporary folder. The notebook itself streams everything.
