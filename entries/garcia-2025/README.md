# Garcia et al. (2025) from the tracing and recording dandisets

Tests the findings of [Garcia et al. (2025)](https://doi.org/10.1038/s41467-025-61020-9) on the
paper's four tracing dandisets, [DANDI:001344](https://dandiarchive.org/dandiset/001344/0.250521.2349),
[DANDI:001345](https://dandiarchive.org/dandiset/001345/0.250521.2344),
[DANDI:001346](https://dandiarchive.org/dandiset/001346/0.250521.2344) and
[DANDI:001353](https://dandiarchive.org/dandiset/001353/0.250521.2344), and, for the claims on
recordings, on the recording dandisets the paper also lists,
[DANDI:001419](https://dandiarchive.org/dandiset/001419/0.250521.2343),
[DANDI:001420](https://dandiarchive.org/dandiset/001420/0.250521.2343) and
[DANDI:001421](https://dandiarchive.org/dandiset/001421/0.250521.2343). All are at the versions the
paper cites, which are the only published ones.

| Claim | Outcome |
|---|---|
| Click CSD sinks reach L6 before L4 in A1 and A2; A2 L4 is slower than A1 L4 | Reproduced |
| MGv has larger spike amplitudes and higher rates than the non-lemniscal MGN | Partially reproduced |
| The L6 preference index is higher in A2 and for clicks (CSD half only) | Not reproduced |
| No-Cre controls have no rabies input neurons | Not reproduced |
| Contralateral cochlear nucleus inputs are 0.3% of the IC count | Not reproduced |
| Thirteen claims on spike latencies, tuning and waveform clusters | Blocked: spike times are whole seconds |
| Twenty-one claims on the tracing divisions, rostrocaudal positions and the BIC | Blocked: no division borders or section positions |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every outcome rests on stated assumptions: the cell detector, which is not the paper's QuPath
count; the reading of spike amplitude and rate; and the baseline and window of the CSD measures.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/garcia-2025-01.yaml`](../../attempts/garcia-2025-01.yaml).

What the data allow. The tracing dandisets hold section images only, with no cell counts, division
borders or bregma positions, and 001344 does not say which injections were in L4 and which in L6. In
the recording dandisets the channels carry the paper's layer and division labels and the cortex
files hold trial-averaged CSD traces, but every spike time is a whole number of seconds.

Checks made in the notebook: the groups in each README against the paper's n; byte-identical
images (none); the pixel size of every TIFF against its sidecar; the slice thickness; the dye of
every 001353 channel against the file name (all agree); the channel labels and spike times of all
133 recording files; and that the CSD of every click session shows its L4 sink after the stimulus
event.

- `reproduce_garcia_2025.ipynb`: the analysis, about four minutes, most of it streaming the 001353
  images.
- `tracing.py`: listing and streaming the tracing images and the nuclear cell detector.
- `ephys.py`: loading the recording sessions, the channel labels and CSD, and the response measures
  of the Methods (most of which need spike timing and are not run here).
