# Kim et al. (2023) from dandisets 000631 to 000634

Tests the findings of [Kim et al. (2023)](https://doi.org/10.3390/ijms241310921) on the four
dandisets deposited with the paper, one per figure:
[000631](https://dandiarchive.org/dandiset/000631/0.231012.1508) (Figure 2),
[000632](https://dandiarchive.org/dandiset/000632/0.231012.1930) (Figure 3),
[000633](https://dandiarchive.org/dandiset/000633/0.231013.2226) (Figure 4) and
[000634](https://dandiarchive.org/dandiset/000634/0.231005.1820) (Figure 5). The first three hold
stitched YO-PRO-1 and MemBrite images of whole dishes; the fourth holds strobe image series of
FluoVolt-loaded cells.

| Claim | Outcome |
|---|---|
| 2-fold (1 Hz) and 20-fold (833 kHz) cancellation at 180 degrees | Partially reproduced |
| Crossover at about 160 degrees (1 Hz) and 130 degrees (833 kHz) | Reproduced |
| Three-fold facilitation at 90 to 100 degrees, then a plateau | Partially reproduced |
| Enhancement at small angles, inhibition at large, frequency dependent | Reproduced |
| 60-fold difference between co- and counter-directional pairs at 833 kHz | Not reproduced (rests on an assumption) |
| Co- and cross-directional pairs equal at 1 Hz | Reproduced |
| 770 kHz enhances co-directional pairs | Not reproduced |
| Cross-directional pairs equal at 770 kHz and 1 Hz | Reproduced |
| Co- above cross-directional pairs at 770 kHz | Not reproduced |
| Uptake does not depend on the membrane area electroporated | Reproduced |
| Single-pulse uptake follows the field map | Reproduced (rests on an assumption) |
| Paired pulses electroporate near the apex, not the base | Reproduced |
| Comet-shaped electroporated region | Partially reproduced (rests on an assumption) |
| Sawtooth polarization of about 10% between the base electrodes | Reproduced (rests on an assumption) |
| About 25% polarization near the apex, more than twice the base | Reproduced (rests on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files hold the images only: no pixel size, ROI, electrode position or field value. The
electrode footprints are found in each image, the scale comes from the 1.5 mm needle diameter, and
the field angles come from a 2D conduction model. Five of the outcomes rest on an assumption,
stated in the attempt record: which part of the electrode footprints is the background (the
60-fold ratio), which base electrode was energized in Figure 4A, how the comet shape is measured,
and which 000634 files hold which location. Several files are duplicated or
mislabelled (see the record's findings). The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/kim-2023-05.yaml`](../../attempts/kim-2023-05.yaml).

Checks made on the data (in the notebook's data check): counts of files per condition against the
paper's n; the channel order (the footprints are dark in the YP channel); the image scale from the
footprints against the nominal 0.65 um per pixel; the electrode spacing across images; duplicated
images across and within dandisets; the strobe frame interval from the pulse period; and the
dark first frame of the strobe series; saturated pixels in the ROIs; the footprint detection in
the square arrays of 000632 (diagonals and radii); and that each strobe file holds one pulse
train. The images carry no time, so there is no clock to check.

- `reproduce_kim_2023.ipynb`: the analysis. It takes about 25 minutes, most of it streaming the
  41 images (about 62 GB) into memory one at a time.
- `kim2023.py`: loading the files by parallel range requests, block-mean reduction, electrode
  detection, the ROI layout, the two field models and the strobe pole measures. Other notebooks
  on these dandisets can import it.
