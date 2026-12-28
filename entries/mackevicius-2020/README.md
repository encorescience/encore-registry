# Mackevicius, Happ & Fee (2020) from CRCNS am-4

Tests the findings of [Mackevicius et al. (2020)](https://doi.org/10.1038/s41467-020-18732-x) that
can be tested on [CRCNS am-4](https://doi.org/10.6080/K0GQ6W0K), which holds 310 sorted units from
Nucleus Interface of juvenile zebra finches with syllable annotations and the unit spreadsheet: 89
single units recorded during singing and 103 during tutoring, 29 HVC projectors in each, as the paper
reports. The HVC side of Fig. 3d is taken from [CRCNS am-3](https://doi.org/10.6080/K01N7Z2Z), the data
set of Okubo et al. 2015, and the model claims (Figs. 7 to 9) are rerun from a Python port of the
paper's Supplementary Code 1.

| Claim | Outcome |
|---|---|
| Projector population peak 19 ms before onset, above all controls (Fig. 2e) | Partially reproduced |
| 19 of 29 projectors song-locked (Fig. 2e) | Reproduced |
| Projector latencies -41 to +25 ms, median -16 ms (Fig. 2e) | Reproduced |
| Non-identified population peak at +15 ms (Supp. Fig. 2) | Reproduced |
| 35 of 60 non-identified neurons locked, 19 after and 16 before onset (Supp. Fig. 2) | Reproduced |
| Six neurons, four projectors, recorded in subsong, bursting at onset (Fig. 3a-c) | Reproduced |
| 80%, 79% and 83% of latencies before onset by stage (Fig. 3c) | Partially reproduced |
| NIf latencies earlier and tighter than HVC (Fig. 3c,d) | Reproduced, resting on an assumption |
| No correlation of latency with position, R2 = 0.15 (Supp. Fig. 3) | Partially reproduced |
| Isolate and parent-raised birds do not differ (Methods) | Partially reproduced |
| 6 of 8 locked projectors syllable-selective during singing (Fig. 4f) | Reproduced |
| Example neuron, F = 83.6 across six syllable types (Fig. 4d,e) | Reproduced |
| Tutoring population peaks at 14, 2 and 15 ms (Fig. 5g) | Partially reproduced |
| 51 of 103 neurons (8 projectors) tutor-locked, median 14 ms (Fig. 5) | Reproduced |
| 6 neurons with a dip, -7 Hz against +22 Hz (Fig. 5) | Partially reproduced |
| Locking of the 24 neurons recorded in both contexts | Partially reproduced |
| No offset response; 2 of 103 neurons (Supp. Fig. 4) | Partially reproduced |
| 6 of 8 tutor-locked projectors syllable-selective, mean F 13 (Fig. 6e) | Reproduced |
| Example neuron, F = 8.5 over 351 tutor syllables (Fig. 6d) | Partially reproduced |
| Model forms the right ensembles in 98, 81 and 79 of 100 runs (Fig. 7) | Reproduced |
| Combined model splits HVC chains by NIf ensemble (Fig. 8a) | Partially reproduced |
| Rhythmic and irregular input set syllable durations (Fig. 8b-d) | Partially reproduced |
| Model deletes, improvises and duplicates syllables (Fig. 9) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's analysis code is in the data set (`code.zip`), and the method details the claims file
leaves open are taken from it; the claims file's own readings are run beside it. The authors' own
per-unit results in the spreadsheet agree with this attempt's for 189 of 192 tests. After the first verification the single-unit
controls are counted in float64 (float32 had rounded ties below the true statistic). The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/mackevicius-2020-01.yaml`](../../attempts/mackevicius-2020-01.yaml). Three questions
this attempt asked of a reader were answered and the claims file amended
([`questions/mackevicius-2020.yaml`](../../questions/mackevicius-2020.yaml)); the four claims they
bear on were re-run under the amended criteria. Rounds 1 and 2 of verification are recorded in the
attempt record, with what changed in reply; round 2 changed no outcome.

Checks made on the data: counts of units, projectors, birds and units in both contexts against the
paper; folder names against the spreadsheet; audio, neural and annotation file counts per folder;
sampling rates; spikes and segments inside their files; duplicate spike trains (none); syllable
locking with true and displaced onsets (52 units against 2 of 89); rows that share a recording
site, for shared spikes (two pairs, two units each); the HVC spike events of am-3 (one sorted
event per neuron); the authors' per-unit results.

- `reproduce_mackevicius_2020.ipynb`: the analysis of the recordings, with the HVC comparison
  from CRCNS am-3. It takes 40 to 60 minutes, of which 10 to 30
  stream the 16.7 GB data.tar.gz once to read the annotation files.
- `nif.py`: streaming and reading the annotation files (MATLAB 5 and 7.3), syllable selection,
  rasters, PSTHs, the single-unit and population tests and the ANOVA counts. Other notebooks on
  this data set can import it.
- `models_mackevicius_2020.ipynb` and `nifmodel.py`: the model claims, from a Python port of
  Supplementary Code 1 (streamed from the publisher and checked against its sha256), checked
  against the saved runs the code ships. It takes 15 to 25 minutes.
