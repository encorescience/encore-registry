# Tanmy, Wang & Lu (2026) from dandiset 002058

Tests the findings of [Tanmy, Wang & Lu (2026)](https://doi.org/10.1007/s10162-026-01066-8) on
[DANDI:002058](https://dandiarchive.org/dandiset/002058/0.261204.1934), which holds the GCaMP6f
movies of mouse MNTB slices, with the authors' Excel and Prism analysis files embedded in each
NWB file, and ten whole-cell current-clamp recordings. The ROIs the paper drew are not in the
files, so every calcium measure is taken from the authors' ROI-averaged traces in their Prism
projects.

| Claim | Outcome |
|---|---|
| Example ROIs: % change to NMDA, AMPA and DHPG (Table 1) | Reproduced |
| AP5 abolishes the NMDA response | Reproduced (assumption) |
| NMDA amplitude declines with age (32.7, 19.0, 2.7%) | Partially reproduced (assumption) |
| NMDA area declines with age | Partially reproduced (assumption) |
| P7 to P14, NMDA area falls but amplitude not significantly | Partially reproduced |
| DNQX abolishes the AMPA response | Reproduced (assumption) |
| AMPA amplitude and area decline with age | Not reproduced (two claims) |
| AMPA pairwise comparisons | Partially reproduced |
| A residual AMPA response remains at P21 | Reproduced |
| LY367385 with MPEP abolish the DHPG response | Blocked: metadata insufficient |
| DHPG amplitude and area decline with age | Partially reproduced (two claims) |
| DHPG declines from P7 to P14 and is nearly absent at P21 | Partially reproduced (assumption) |
| Relative contributions of the receptors at each age (Fig. 4) | Partially reproduced (assumption) |
| AMPA declines less than NMDA and DHPG | Reproduced |
| AP probability does not differ with age, mean about 50% | Partially reproduced (assumption) |
| AP probability is bimodal | Not reproduced |
| Synaptic responses increase with frequency | Reproduced |
| Table 3, synaptic amplitude and area at 10, 50 and 100 Hz | Not reproduced (three claims) |
| Synaptic responses decline with age at every frequency | Partially reproduced |
| GABA/glycine responses at P1 to P7 differ (Fig. 6B, C) | Not reproduced |
| GABA/glycine responses correlate with age (Fig. 6D, E) | Not reproduced |
| Spikes during bath agonists | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The amplitude and area are measured from the mean of the first 40 frames (20 for DHPG), an
assumption: the paper normalizes to the "initial response" and does not say over which frames, but
its Table 1 baselines are exactly these means in the example ROIs; the notebook also shows the
first frame and an onset estimated from each trace. In the whole-cell recordings a -20 mV
crossing falls within 0.3 ms of the pulse onset at most pulses in 143 of 248 trains; such a
crossing is counted as an AP unless it ends abruptly, as the artifact does, a rule that matches the
authors' own artifact-blanked copies of three recordings. Whether these early crossings are APs
cannot be settled from the data, and counts that drop them are shown.
The dandiset stores 23 movies in more than one file under different subjects, 15 of them with
different ages or drugs. It also files several identical traces under different subjects, agonists or
ages, and many stimulation response windows under more than one subject; each recording is counted
once, and the files as deposited are shown as a variant. Three files were read from a sheet left over from another
recording, and a variant that corrects them changes no outcome. The record, with
the reasons and the differences from the paper's method, is
[`attempts/tanmy-2026-01.yaml`](../../attempts/tanmy-2026-01.yaml).

Checks made: counts by agonist, age and kind against the paper; frame intervals of the traces
against the Methods (3 s and 1 s); trace lengths against the movie frame counts; duplicate movies,
traces and windows; subject identifiers against the authors' folder names and dates of birth; the
stimulus trains in the whole-cell recordings against the Methods' 5-s trains at 10, 50 and 100 Hz;
the areas and peaks computed here against the authors' Prism results (the area here matches
their peak area, 'totalPeakArea', in 64 of 72 sheets within 10%; their 'totalArea' counts the area
below the baseline over the whole recording and is shown as a variant); and the AP counts against
the authors' artifact-blanked copies of three recordings.
No file records drug or stimulus times, so the clock of these events could not be checked.

- `reproduce_tanmy_2026.ipynb`: the analysis. It takes about ten minutes, most of it streaming
  the analysis files and the whole-cell recordings.
- `tanmy.py`: listing and streaming the files, reading the embedded Prism projects and Excel
  workbooks, choosing each recording's trace, the amplitude and area measures, the statistics of
  the Methods, and the train and AP detection in the whole-cell recordings. Other notebooks on this
  dandiset can import it.
