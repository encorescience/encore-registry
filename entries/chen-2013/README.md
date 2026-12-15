# Chen et al. (2013), Figure 3, from CRCNS cai-1

Tests the findings of [Chen et al. (2013)](https://doi.org/10.1038/nature12354) that can be tested on
[CRCNS cai-1](https://doi.org/10.6080/K02R3PMN), which holds the simultaneous two-photon imaging and
loose-seal cell-attached recordings of layer 2/3 neurons in mouse V1 behind Figure 3: 9 GCaMP6s cells, 11
GCaMP6f cells, and 9 GCaMP5K cells from Akerboom et al. (2012). The GCaMP6m cells and the paper's other
experiments are not in it.

| Claim | Outcome |
|---|---|
| Single-spike dF/F0 of 23%, 19% and 3.6% for GCaMP6s, 6f and 5K | Not reproduced (rests on an assumption) |
| GCaMP6s single-spike response more than 6 times GCaMP5K | Not reproduced |
| GCaMP6s detects 99% of isolated spikes at 1% false positives (250 spikes) | Partially reproduced (rests on an assumption) |
| Detection lower for GCaMP6f (84%) and GCaMP5K (19%) | Reproduced (rests on an assumption) |
| Half decay and rise times of the three sensors | Not reproduced |
| Peak response grows with the number of spikes in 250 ms | Partially reproduced |
| Spikes in a burst resolvable at 100-150 ms (6s) and 50-75 ms (6f) | Partially reproduced (rests on an assumption) |
| Neuropil subtraction needed for fluorescence to reflect spikes | Reproduced (rests on an assumption) |
| GCaMP6m values, and the 20 claims on other experiments | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The GCaMP6 values agree with the paper more closely than the GCaMP5K ones. With a threshold set per cell and a
detection template that is the average of all of a sensor's single-spike traces, as the Methods say, the GCaMP6f
and GCaMP5K detection efficiencies match the paper's and GCaMP6s detects 98.4 to 98.7% of single spikes (isolation
as in the Methods). With thresholds pooled over a sensor's cells, GCaMP6f detects 77.3 to 77.7%, outside the paper's
spread. The
GCaMP5K amplitude and kinetics rest on 1 to 18 isolated spikes per cell, and noise raises the peak of such small
averages. The files hold no stimulus times, so dF/F0 uses the 10 frames before each spike in place of the
paper's 2 s before the grating. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/chen-2013-01.yaml`](../../attempts/chen-2013-01.yaml).

Checks made on the data: the file listing and the MD5 sums of the three processed archives against
`checksums.md5`; cell counts per sensor against the paper; frame and ephys rates; the coverage of the
imaging by the ephys; spike heights against ephys noise; recordings deposited twice (none); and the shared
clock of fluorescence and spikes (the response to isolated spikes, with spike times shifted by -1 to +1 s,
is largest within one frame of zero lag).

Checks made on the raw data: the GCaMP5K raw archive is listed in full, and the ScanImage headers of the first
GCaMP5K and GCaMP6s stacks are searched for stimulus times (there are none; the GCaMP5K header gives 50 Hz).

- `reproduce_chen_2013.ipynb`: the analysis. It takes about five minutes, most of it streaming the
  three processed archives (2.6 GB) and the GCaMP5K raw archive (0.2 GB).
- `cai1.py`: streaming the archives, neuropil correction, isolated spikes, event and noise vectors, the
  template-projection detection and the kinetics. Other notebooks on this data set can import it.
