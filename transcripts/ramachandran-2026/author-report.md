I tested none of the 34 claims: all are blocked. The main reason is that the dataset has spike times only, with no waveforms, so the paper's split of units into regular-spiking (RSU) and fast-spiking (FSU) cells, which most claims need, cannot be done. The entry is written at `entries/ramachandran-2026`, the record is `attempts/ramachandran-2026-02.yaml`, and `entry.py all` passed with 0 errors. The handover package is in `executed/ramachandran-2026/handover/`. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig1-flexible-no-artifact, fig1m-vibration-peak | Blocked, `data_missing`: no rigid-electrode traces. The flexible-electrode half is reported (see below). |
| fig1n-artifact-linear | Blocked, `data_missing`. A variant on the flexible recordings is shown. |
| figs1c-snr-over-weeks | Blocked, `data_missing`: no weekly recordings. |
| fig2i, fig2jl, fig2m, fig2no (simulations) | Blocked, `data_missing`: simulation output not deposited. |
| fig7a-cell-type-sorting | Blocked, `data_missing`: units have spike times only. |
| 22 claims of Figures 4 to 6 and the Discussion | Blocked, `data_missing`: each depends on fig7a. |
| figs2-arf-spike-rate-correlation | Blocked, `data_missing`: depends on fig4a, which depends on fig7a. |
| figs5-temperature, figs5d-temperature-time-course | Blocked, `data_missing`: no temperature recordings. |

**2. The dataset (version 0.260826.1943, the only published one)**

It has 18 subjects in three kinds of file:
- **5 subjects:** raw traces and trial times, no units.
- **7 subjects:** units and trial times, no traces.
- **6 subjects:** units but no trial or stimulus times, so their spikes cannot be aligned to the ultrasound.

Findings, each shown in a tagged notebook cell:
- **No waveforms** (major): the units tables hold spike times only, with no channel or label.
- **84 files with no trial times** (major), and **raw traces with no units** (major).
- **Stimulation parameters** (major): they appear only in each file's identifier. The second number is a pulse duration in microseconds in some files and a cycle count in others; `1500_600` fits both readings and `BH677_300_15000_10V` fits neither. Neither the voltage-to-pressure calibration nor the sham's parameters are given anywhere.
- **Device label** (major): the 7 subjects with units and trials name a rigid NeuroNexus probe, while the dataset describes a flexible electrode.
- **Duplicate recording** (rated critical): BH643's `4500_67_50V` recording is deposited twice, sample-identical. The verifier needs to review this rating.
- **Trial counts** (minor): 1 of 184 files has the stated 505 trials; most have 500, others 346 to 499, and one has 46.
- **Spikes locked to the ultrasound pulses** (major): in 28 files of 3 subjects, the spikes in the 0 to 67 ms window are locked to the ultrasound pulse train to within 45 to 163 µs at 1500 to 4500 Hz. That suggests part of the time-locked "spikes" may be artifacts sorted as units; the data cannot settle it.
- **Artifact in the flexible recordings** (about the paper): the paper says the artifact is eliminated, but at 1300 kPa 3 of 5 flexible-electrode recordings show a trial-averaged deflection 2.7 to 5.0 times baseline, and 2 of 5 show a 1500 Hz peak. Two subjects (BH589, BH625) show nothing at stimulus onset, so their clock could not be established.
- **Other gaps**: 18 subjects against the paper's 10, with nothing saying which ones the paper used (minor); the rigid, weekly and temperature data are missing (minor).

The spike and trial clocks agree in the 7 subjects with both: responses appear at the true trial starts, vanish when the starts are moved by 1 s, and are absent in the sham.

Assumptions: the reading of the second identifier field, and mapping 10 to 50 V in order onto 100 to 1300 kPa. Neither decides any outcome; they only affect an all-units table that tests no claim. I asked no questions of a reader and recorded none for the paper's authors.

**3. Where the protocol was unclear**
1. When a shared selection claim such as cell typing is blocked, the dependency rule blocks 22 claims, even though cell-type-free effects are visible in the data. I followed the rule and showed the pooled all-unit results as a table that decides nothing.
2. The claims file says "the flexible half is then reported alone", but the protocol has no outcome for a half result. I kept the claims blocked and put the flexible numbers in their notes and in a finding about the paper.
3. The clock check is described for spikes with trial tables; for raw traces with no units it does not fit. I used multi-unit threshold crossings and named the subjects where no clock could be established.
4. The severity table calls "one recording deposited as two" critical, though here the duplicate is visible from identical identifiers and start times. I rated it critical as the table says.
5. No finding kind fits two labels that contradict each other when neither can be shown wrong (the device label). I used `other`, rated major, the cap for things the data cannot settle.
6. Reading F1 asks for the whole recording; each file is 3 GB, so I used a 20 s stretch and recorded it as a deviation.
7. The finding about the unexplained subject selection points at a `sanity` cell; it is unclear whether the protocol allows that.

**4. Runtime and failures**
The notebook runs in 8.0 minutes; the session took about 50 minutes (03:57 to 04:44 UTC). Nothing failed. Re-sorting the 180 GB of raw traces to recover waveforms was judged too large and too different from the paper's sorter, and was not attempted.
