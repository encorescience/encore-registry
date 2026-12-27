# Padilla-Coreano et al. (2022) on DANDI:001749

Tests the claims of Padilla-Coreano, Batra, Patarino et al. (2022), "Cortical ensembles orchestrate
social competition through hypothalamic outputs", Nature 603, 667-671, on dandiset 001749 at version
0.260311.1727, with the claims file `claims/padilla-coreano-2022.yaml`.

- `reproduce_padilla_coreano_2022.ipynb`: the data check, the clock checks, the findings about the
  dataset, and the five behaviour claims of Extended Data Fig. 5 that the dataset can test.
- `padilla.py`: streaming, file and description parsing, the mapping of label columns to tones, the
  trial winner rule of Methods 5 (from labels, and from two mice's port entries), the offset scan used
  by the clock check, the reading of the LED in the videos, a listing of a file's contents, the port and
  track check for ed7b and the check for a phototagging epoch.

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
and the tones (in 7 of the 10 ephys files tones fall after the end of the raw recording itself);
tone-locked firing of the units at the stored tone times and at shifted times, with the spike times as
stored and multiplied by 1.5 (offsets up to 120 s), and the same up to 600 s with each file's own
ratio as well, which shows that the peak of this scan does not reliably give an offset; tone-locked multi-unit activity in the raw voltage of three
files; the agreement of the self-in-port labels with the port entries, against labels moved by one
trial; the same labels against the competitor's port entries; delivery times; the first pose
timestamps against the stated video offsets; a full listing of one file per cohort; the LED in three
videos against the stored tones and the stated video start (the alignment the dandiset description
gives), which puts the LED within 1 s of the tones while the raw voltage responds 27.6 and 1.8 s
before them in two of the three files (the third is unclear); the fraction of pose frames without a position in every file (all NaN in the 22 BLA
files); the port location and the subject's pose track estimated from the port entries; the tone
schedule and labels of sessions with more than 30 tones; the 10 and 20 Hz power of the raw voltage
after the last tone, as a check for a phototagging epoch.

Runtime about 7 minutes, peak memory 1.1 to 1.3 GB.
