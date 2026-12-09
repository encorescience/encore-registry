# Kim et al. (2023) from dandisets 000631, 000632, 000633 and 000634

Tests the findings of [Kim et al. (2023)](https://doi.org/10.3390/ijms241310921) on the four
dandisets that hold its data, one per figure:
[DANDI:000631](https://dandiarchive.org/dandiset/000631/0.231012.1508) (Figure 2, triangular array,
paired against single pulses at 1 Hz and 833 kHz),
[DANDI:000632](https://dandiarchive.org/dandiset/000632/0.231012.1930) (Figure 3, square array,
co- and cross-directional pairs),
[DANDI:000633](https://dandiarchive.org/dandiset/000633/0.231013.2226) (Figure 4, the two pattern
images) and [DANDI:000634](https://dandiarchive.org/dandiset/000634/0.231005.1820) (Figure 5,
strobe images of membrane charging).

| Claim | Outcome |
|---|---|
| Paired pulses at 180 degrees give 2-fold (1 Hz) and 20-fold (833 kHz) less uptake | Partially reproduced (2.2 and 11.8-fold) |
| Paired equal single pulses at about 160 (1 Hz) and 130 degrees (833 kHz) | Reproduced |
| Three-fold facilitation at 90 to 100 degrees, then a plateau to 0 degrees | Partially reproduced (833 kHz only) |
| Enhancement at small angles, inhibition at large ones, stronger at 833 kHz | Reproduced |
| Co- and counter-directional pairs differ 60-fold at 833 kHz | Partially reproduced (32 to 37-fold) |
| Co- and cross-directional pairs are equal at 1 Hz | Reproduced |
| 770 kHz enhances co-directional pairs | Not reproduced (higher, p = 0.14) |
| Cross-directional pairs are the same at 770 kHz and 1 Hz | Reproduced |
| Co- above cross-directional pairs at 770 kHz | Not reproduced (higher, p = 0.19) |
| Uptake does not depend on the membrane area electroporated | Reproduced |
| Single-pulse uptake follows the field map | Reproduced, on an assumption |
| Paired pulses electroporate near the apex and not the base electrodes | Reproduced |
| The electroporated region is a comet pointing from the apex to the base | Reproduced, on an assumption |
| Sawtooth pole responses of about 10% between the base electrodes | Reproduced, on an assumption |
| About 25% and one-signed polarization near the apex | Reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The two Figure 5 outcomes rest on which group of files was recorded at which location, which the
files do not say; under the other reading of the image axes both are not reproduced. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/kim-2023-04.yaml`](../../attempts/kim-2023-04.yaml).

Checks made on the data: the channel order (YP is the second channel), the pixel size against the
1.5 mm needle footprints and the electrode spacing across image sizes, repeated recordings (pixel
hashes), the condition labels against the images (array shape, direction anisotropy in 000632), and
the strobe frame interval against the duration of the response.

- `reproduce_kim_2023.ipynb`: the analysis. It takes about 30 minutes, most of it streaming about
  63 GB of images.
- `kim2023.py`: loading the files, the electrode footprints, the ROIs, the field models and the
  strobe pole measures. Other notebooks on these dandisets can import it.
