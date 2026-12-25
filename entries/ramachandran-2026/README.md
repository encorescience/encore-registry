# Ramachandran et al. (2026) from dandiset 001363

Tests the findings of [Ramachandran et al. (2026)](https://doi.org/10.1038/s41378-026-01391-1) on
[DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943. The paper
records rat somatosensory cortex with flexible NET electrodes during transcranial focused ultrasound, sorts
units into regular and fast spiking units (RSU, FSU) from their waveforms, and compares their responses
across pressures, duty cycles and pulse repetition frequencies.

| Claim | Outcome |
|---|---|
| Rigid against flexible electrode artifacts (Figure 1G to 1N, three claims) | Blocked: data missing (no rigid-electrode traces) |
| Signal quality over six weeks (Supplementary Figure 1C) | Blocked: data missing |
| Simulated displacement and radiation force (Figure 2, four claims) | Blocked: data missing |
| RSU/FSU classification (Figure 7A) | Blocked: data missing (no waveforms) |
| Responses by cell type, Figures 4 to 6 and the Discussion (22 claims) | Blocked: data missing, through the classification |
| Radiation force against RSU rates (Supplementary Figure 2) | Blocked: data missing, through the classification |
| Brain temperature (Supplementary Figure 5, two claims) | Blocked: data missing |

No claim could be tested. The units tables hold spike times only, so the RSU/FSU split on which most claims
rest cannot be made. Of the 18 subjects, 5 have raw traces and no units, 7 have units and trial times, and 6
have units and no trial or stimulus times.

The notebook's data check made these checks: the file kinds and their contents; the trial counts against the
505 of the Methods; the interval between trials against the description; the stimulation parameters written
in the identifiers; the devices named in the files; a search for duplicate recordings (identifiers and start times of all 268
files; the 55 raw-trace files of the same shape compared on their first second of samples, and the one pair
found on three 1 s stretches and its trial times; unit spike trains compared by hash across all 213 files
with units); the clock attributes of
the raw traces; a shared clock for spikes and trials (responses with the true trial starts and none with starts
moved by 1 s, and none in the sham); the phase of spikes within the ultrasound pulse train; and the spikes that
units of one file share, against chance. Many spikes are held by more than one unit, and in three files at
30 Hz PRF 25 units are the ultrasound pulses. For the flexible half of the first two claims, the 1300 kPa NET
recordings were checked for a 1500 Hz peak and a trial-averaged deflection of the 300 Hz to 5 kHz bandpassed
trace (and of the trace with no filter), with multi-unit crossings and their locking to the pulses, and the
pressure series of all five NET subjects for their growth with pressure.

The attempt record, with what was found about the dataset, is
[`attempts/ramachandran-2026-02.yaml`](../../attempts/ramachandran-2026-02.yaml).

- `reproduce_ramachandran_2026.ipynb`: the data check, the flexible half of the artifact claims, and a table
  of all-unit responses by condition that tests no claim. It takes about 13 minutes, most of it streaming
  file metadata, spike times and five whole raw recordings for the spectrum of reading F1.
- `earlier_findings.ipynb`: the reconcile run's check of the findings of the earlier attempt
  `ramachandran-2026-01` that this attempt did not report.
- `nettfus.py`: listing and reading the files, the stimulation parameters from the identifiers, unit
  responses, pulse-phase locking, spikes shared between units and the spectral measures. Other notebooks on this dandiset can import it.
