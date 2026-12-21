# Sedlinska et al. (2023) on OSF:73huk

Tests the claims of Sedlinska, Bolte, Melsæter, Mittner and Csifcsák (2023), "Transcranial
direct-current stimulation enhances Pavlovian tendencies during intermittent loss of control"
(Front. Psychiatry, doi:10.3389/fpsyt.2023.1164208), on OSF project 73huk, every file read at
version 1 (the project dated 2022-12-16T11:16:00.169960).

- `behaviour_eeg.ipynb`: sample, ratings, Pavlovian performance index, accuracy, and mid-frontal
  theta recomputed from the raw EEG (about 5 minutes).
- `model.ipynb`: the hierarchical reinforcement-learning model (nine fits in numpyro, crossing the
  readings of the reward, the transform and the Stimulation coding, and five seeds) and the mixed
  model of pi on theta with Satterthwaite df (61 minutes in the author's last run).
- `model_blockdev.ipynb`: the same model with participant-by-block deviations, under three
  readings (about 28 minutes).
- `gonogo.py`: listing and reading the OSF files, behaviour, rmANOVA, effect sizes with BCa
  intervals, the RL model and the EEG measure.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made of the data against its description: the 57 task files have 480 trials each, 40 per
card and block, and one label per card; outcomes follow the stated 80/20 and 50/50 contingencies;
the raw files give the analysed accuracy and RBI/PBS tables exactly; the column the README calls
feedback holds the feedback with the go-cost; groups agree across the analysed tables; the .easy
channel order matches the EDF header (correlations 0.988 to 0.999) and both carry the same
markers; in the 107 recordings with all 160 cue markers the card sequence is the task file's;
cue codes follow EEG_triggers.xlsx; on Go trials the response marker follows the cue marker by the
task file's RT plus a constant 992.8 ms (SD at most 3.5 ms per recording), so the EEG markers and the
logged responses share one clock; the deposited theta and pi tables cover the paper's 55; the
mixed model on the deposited table gives the paper's Satterthwaite df.
