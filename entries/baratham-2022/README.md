# Baratham et al. (2022) from CRCNS ac-7

Tests the findings of [Baratham et al. (2022)](https://doi.org/10.1523/JNEUROSCI.1787-21.2022) on
[CRCNS ac-7](https://doi.org/10.6080/K0VT1Q93), which holds surface (uECoG) recordings of tone
responses in rat auditory cortex and the simulated surface potential of one cortical column. The
data set has four of the paper's five placements, from three of its four rats.

| Claim | Outcome |
|---|---|
| Numbers of electrodes tuned in each component | Blocked: data missing |
| High gamma has the most tuned electrodes | Not reproduced |
| The evoked spectrum peaks in high gamma | Reproduced |
| Responses above 500 Hz | Reproduced |
| High gamma often exceeds 5 SD at the best tone | Reproduced, on an assumption |
| Little modulation below 10 Hz | Reproduced |
| V-shaped tuning in high gamma and multiunit activity | Partially reproduced |
| Boundaries of the response areas overlap between components | Not reproduced, on an assumption |
| Best frequency rises from posterior to anterior | Blocked: metadata insufficient |
| Neighbouring electrodes can differ strongly in tuning | Reproduced, on an assumption |
| Median best frequency about 8.5 kHz | Reproduced, by a test that cannot tell tuned from untuned electrodes |
| Best frequency depends mildly on the component | Reproduced, on an assumption |
| Best frequencies of the components are correlated | Reproduced |
| Median bandwidth about 1.5 octaves | Reproduced |
| Bandwidth falls from low to high components | Partially reproduced, on an assumption |
| Linear models predict each electrode with R2 above 0.9 | Not reproduced |
| 70% of the weight lies within 200 um | Not reproduced |
| Weights are larger along the dorsoventral axis | Blocked: metadata insufficient |
| Lower frequencies spread farther | Partially reproduced, on an assumption |
| Weights are smaller for multiunit activity than for high gamma | Partially reproduced, on an assumption |
| Recorded and simulated spectra peak near 100 Hz | Partially reproduced |
| Correlation of recorded and simulated spectra, mean-normalized | Not reproduced, depends on the baseline and the level |
| The same, z-scored | Not reproduced, on an assumption, depends on the baseline |
| The simulation lacks low-frequency response | Reproduced |
| Magnitude and peak frequency rise with simulated input | Partially reproduced |
| Magnitude and peak frequency rise with sound level | Partially reproduced, on an assumption |
| The two relations have the same shape | Partially reproduced, on an assumption |
| Layers V and VI make the largest simulated signals | Reproduced |
| Layer shares of high gamma (51, 35 and 14%) | Partially reproduced |
| Removing layer V lowers high gamma most | Reproduced |
| Contribution grows with depth over layers | Reproduced |
| Slices from 800 to 1400 um make the largest signals | Reproduced |
| Those slices hold 56% of high gamma | Reproduced |
| Some electrodes have a second peak near 375 Hz | Reproduced |
| Spike timing by layer, segment counts, and the two regressions (four claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Outcomes "on an assumption" rest on a choice the paper leaves open, such as the level of the tones
or how the boundary of a response area is drawn. The notebook runs the other readings too.
"Depends on the baseline" marks two claims that are not reproduced with the simulated baseline that the
Methods describe. With the one that the paper's code uses, both would be at 0 dB, the level taken here, and
only the z-scored one at -10 dB, the level the code selects.

The attempt record, with the reasons, the assumptions and the questions for the authors, is
[`attempts/baratham-2022-01.yaml`](../../attempts/baratham-2022-01.yaml).

Checks made on the data: the marks against the trials tables; the tone sequence of the two
recordings without a trials table, against their neural responses; the frequency and level codes
against the sound itself in R32_B7; the clock of that sound against the marks and the responses; the spectral amplitudes against those stored by the authors;
the sum of the simulated parts against the full signal; and duplicates among recordings and
channels. Controls show what several tests give by chance: the tuning test, the median best frequency and
bandwidth, the 5 SD threshold and the peak near 375 Hz.

- `reproduce_baratham_2022.ipynb`: the analysis. It takes 32 to 42 minutes. In the longer run, 14 of
  these read and filter 320 channels, 6 run two recordings again with other preprocessing, and 20 fit
  and compare the linear models.
- `csep.py`: loading, spectral amplitudes, response areas and their boundaries, tuning, UoI Lasso
  and the measures of the simulated signals. Other notebooks on this data set can import it.
