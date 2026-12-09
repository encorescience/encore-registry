# Ramachandran et al. (2026) on dandiset 001363

Tests the claims of [Ramachandran et al. (2026)](https://doi.org/10.1038/s41378-026-01391-1) on
[DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943. The
dandiset holds raw recordings from flexible NET electrodes in 5 rats (55 files, no sorted units),
sorted spike times with trial times from 7 subject ids (129 files), and sorted spike times without
trial times from 6 more (84 files).

| Claim | Outcome |
|---|---|
| Flexible electrodes remove the vibration artifact of rigid ones (Figure 1, three claims) | Blocked: data missing (no rigid-electrode recording) |
| Signal quality over six weeks (Supplementary Figure 1C) | Blocked: data missing |
| Simulated displacement and radiation force (Figure 2, four claims) | Blocked: data missing |
| RSU and FSU sorting by waveform (Figure 7A) | Blocked: data missing (no waveforms) |
| RSU and FSU responses to pressure, duty cycle and PRF, sham and trends (Figures 4 to 6, Supplementary Figures 2 and 3, Discussion; 23 claims) | Blocked: data missing (depend on the cell types) |
| Brain temperature (Supplementary Figure 5, two claims) | Blocked: data missing |

No claim could be tested. Every neural result of the paper is split by cell type, assigned from
each unit's average waveform, and no file holds a waveform. For the blocked claims the notebook
reports, as context, the responses with all units pooled; these are not the paper's tests.

Checks made (in the notebook's data check): the file inventory and what each kind of file holds;
the stimulation codes against the paper's design; trial counts, trial lengths and intervals; unit
counts and subject metadata; a scan of every pair of units files for recordings deposited twice;
a byte comparison of two raw files with one identifier; that spikes and trials share a clock
(response at the trial starts against shifted times, per file); and, on the raw 50 V recordings,
the change of the trace at the trigger.

What was found about the dataset, with the cell that shows each, is in the attempt record,
[`attempts/ramachandran-2026-01.yaml`](../../attempts/ramachandran-2026-01.yaml): no waveforms;
no trial times in 84 files; recordings deposited under two subjects or two conditions; one raw
recording deposited twice; stimulation codes with two meanings and pressure given only as voltage;
a rigid probe named as the device of the units files.

- `reproduce_ramachandran_2026.ipynb`: the data check, the flexible-electrode measures and the
  pooled analyses. It takes about ten minutes, most of it streaming the raw windows.
- `tfus.py`: listing and streaming the files, reading the condition codes, unit responses, the
  duplicate scan and the raw-window reader. Other notebooks on this dandiset can import it.
