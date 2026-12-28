# Beinlich et al. (2024) from dandiset 000891

Tests the findings of [Beinlich et al. (2024)](https://doi.org/10.1126/science.adn1011) on
[DANDI:000891](https://dandiarchive.org/dandiset/000891/0.240215.0831), which holds the
bioluminescence (GeNL) recordings of the paper: the O2 calibration with its electrode, whisker
stimulation, the KX, awake, running, isoflurane, hypercapnia, hyperoxia and microsphere
recordings, the vessel annotations, the intrinsic optical recordings and one mNeonGreen
recording. The fiber photometry of the pH experiments (figs. S4 and S12) and the whisker
recordings with an electrode (fig. S5) are not in it.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Of 54 claims, 8 are reproduced, 2 partially reproduced, 36 not reproduced and 8 blocked; the
outcomes, with their reasons, are in
[`attempts/beinlich-2024-01.yaml`](../../attempts/beinlich-2024-01.yaml). The hypoxic pocket
detection runs under three readings: the Methods' parameters, the published code's parameters,
and the code's parameters with its automatic filters and its event start and end (`code_b`).
Under `code_b` the KX counts, durations and sizes come close to the paper's, and most of the
reproduced claims rest on it; the amplitudes stay far below the paper's (KX mean decreases of
2.8 to 6.7% under the Methods' and the code's parameters, and under `code_b` 6.1% with the
minimum and -0.01% with the mean, against 27.2%), and the manual curation of the code cannot be
repeated. After a third verification round, fig4m-burden-lower-when-running is not reproduced
(the one reading within tolerance measures noise clipped at 0) and figs9-no-pockets-in-mneongreen
is partially reproduced (no mNeonGreen events in a grid of squares).

Checks made: the counts of recordings, mice and frames per experiment against the claims
file; pixel sizes from the files' comments; the clock of the electrode against BLI (lag by
cross-correlation, and the camera offset from the pulses on the electrode's analog channel);
the air-puff times against the BLI response (the response at the puff times against times
shifted by 30 s, and the phase of the periodic response); the CO2 and O2 periods of the files
against the whole-field BLI; the active area on raw and detrended frames; the registration of
the vessel annotations against the mean BLI frame; the image series names (none denoised; the
sub-FB2315 series named after FB2314, with images that differ from FB2314's).

- `reproduce_beinlich_2024.ipynb`: data check, O2 calibration, whisker stimulation, whole-field
  BLI in hypercapnia and hyperoxia, and the findings about the dataset (about 25 minutes).
- `pockets_beinlich_2024.ipynb`: the pocket detection on 59 BLI recordings and the mNeonGreen
  recording, and the pocket claims (about 25 minutes, three processes).
- `iosi_beinlich_2024.ipynb`: the detection on the three intrinsic optical recordings (about 20
  minutes; 8.6 GB of memory).
- `hypoxia.py`: loading, the detection with its three readings, the microsphere spots, the session lists and the
  statistics. Other notebooks on this dandiset can import it.
