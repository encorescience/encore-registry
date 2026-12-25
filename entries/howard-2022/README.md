# Howard et al. (2022) from dandisets 000292 and 000293

Tests the findings of [Howard et al. (2022)](https://doi.org/10.1093/gigascience/giac108) on
[DANDI:000292](https://dandiarchive.org/dandiset/000292/0.220708.1652) (11 mouse recordings) and
[DANDI:000293](https://dandiarchive.org/dandiset/000293/0.220708.1652) (121 human recordings), whole-cell current-clamp
recordings of cortical neurons.

| Claim | Outcome |
|---|---|
| Every file matches a row of the paper's metadata table | Reproduced |
| 118 human neurons from 35 people | Partially reproduced |
| 11 mouse neurons from 5 mice | Partially reproduced |
| 132 recordings; counts of Table 1 and Figure 1; ages (4 claims) | Reproduced |
| Seven reconstructions at NeuroMorpho.org | Reproduced |
| Baseline drift within 10 mV in every recording | Partially reproduced |
| Current steps of 600 to 1,000 ms | Not reproduced |
| Three example cells first spike at 100 pA (Figure 2) | Not reproduced |
| Recording solution, species and cutting solution (Figures 3 and 4, 9 claims) | Reproduced |
| Resection location and sex (Figure 5, 4 claims) | Reproduced |
| Frontal and parietal cells labelled epileptogenic | Not reproduced |
| Age and seizure duration (Figure 6, 4 claims) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Points to know before using the data: five patients have two patient ids each (the first part of `subject_id`), four cells are deposited twice under
different ids, and four mouse recordings of 2018 have a voltage scale twice too large. The voltage and current gains of all 2018 recordings were
inferred by the authors, and all NMDG recordings are among them. The notebook has a short cell
for each problem, tagged `finding-...`.

Checks made on the data: units and ranges of voltage and current, sampling rates against the 60 Hz mains frequency and its harmonics, the voltage scale of the 2018
recordings against the resting potential and offset typed at the rig, patient ids against the lab's list of surgeries, stimulus
times against the lab's table, identical traces, and age, sex, solution, layer and baseline drift against the paper's table.

The cortical layer and other labels are not in the files. They come from the metadata table in the paper's repository. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/howard-2022-01.yaml`](../../attempts/howard-2022-01.yaml).

- `reproduce_howard_2022.ipynb`: the analysis. It takes about two minutes, most of it reading the files and running IPFX.
- `patchclamp.py`: loads a recording, finds the current step, and runs IPFX. Other notebooks on these dandisets can import it.

The entry runs on Python 3.8, which IPFX 1.0.3 needs. Later versions of IPFX compute input resistance and sag differently.
