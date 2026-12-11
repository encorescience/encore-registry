# Padilla-Coreano et al. (2022) on DANDI:001749

Tests the claims of Padilla-Coreano, Batra, Patarino et al. (2022), "Cortical ensembles orchestrate
social competition through hypothalamic outputs", Nature 603, 667-671, on dandiset 001749 at version
0.260311.1727, with the claims file `claims/padilla-coreano-2022.yaml`.

- `reproduce_padilla_coreano_2022.ipynb`: the data check, the clock checks, the findings about the
  dataset, and the five behaviour claims of Extended Data Fig. 5 that the dataset can test.
- `padilla.py`: streaming, file and description parsing, the mapping of label columns to tones, the
  trial winner rule of Methods 5, and the offset scan used by the clock check.

Outcomes: four behaviour claims reproduced or partially reproduced and one not reproduced (ED Fig. 5d,
reward latency); every neural claim blocked, because the spike times and the raw voltage are on a
clock that differs from the events' by a factor of 1.5 for the spikes and by a per-session offset that
the files do not give; the claims on the unimplanted cohort, the alone sessions, phototagging, ex vivo
recordings and optogenetics blocked as their data are not in the dataset.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Checks made of the data against its description: counts of files, subjects, ranks, units, tones,
deliveries, labelled trials, port entries and pose by file; that each mouse has one rank over all
descriptions; that the two files of a competition share tones and pose and hold mirror-image labels;
the units and sampling rate of the raw voltage; the span of the spike times against the raw recording
and the tones; tone-locked firing of the units at the stored tone times and at shifted times, with the
spike times as stored and multiplied by 1.5; tone-locked multi-unit activity in the raw voltage of three
files; the agreement of the self-in-port labels with the port entries, against labels moved by one
trial; delivery times; the first pose timestamps against the stated video offsets.

Runtime about 3 minutes, peak memory about 1 GB.
