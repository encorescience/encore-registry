# Calvigioni, Fuzik, Le Merre et al. (2023) from dandiset 000473

Tests the findings of [Calvigioni et al. (2023)](https://doi.org/10.1038/s41593-023-01367-8) that
can be tested on [DANDI:000473](https://dandiarchive.org/dandiset/000473/0.261121.1750), which holds
the Neuropixels recordings in the mPFC of 25 head-fixed mice (Figure 4 and Extended Data Figures 7
to 9). The patch-clamp, Patch-seq, anatomy and behaviour of the rest of the paper are not in it;
the Patch-seq expression data are read from the paper's BioStudies deposit (S-BSST1069) for one claim.

| Claim | Outcome |
|---|---|
| The units and GLM outputs of the paper's code link to the dataset | Not reproduced |
| 4,152 units in the four mPFC subregions | Reproduced |
| Light modulates mPFC units in Vglut2 and Esr1 mice, not Npy; sounds and air puffs in all | Partially reproduced (assumed, seed-sensitive) |
| Similar response latency to tone and air puff across groups | Reproduced (assumed) |
| 1,945 GLM-fitted units | Not reproduced |
| Counts of light-tuned units per group | Partially reproduced (assumed) |
| Mean light tuning score above Ctl in Vglut2 and Esr1 | Not reproduced |
| 564 narrow and 3,418 wide-spiking units, both tuned | Reproduced |
| Conditioned units in Vglut2 and Esr1 mice | Reproduced |
| More light and air-puff comodulated units than chance | Reproduced |
| Population trajectories diverge in block 2 for Vglut2 and Esr1 | Reproduced |
| Opto clusters made of Vglut2 and Esr1 units | Reproduced |
| Five state clusters | Reproduced |
| Activity modes | Partially reproduced |
| PL concentration in Esr1, spread in Vglut2 | Reproduced (assumed) |
| Baseline PL activity decodes block 1 against 2 better in Vglut2 and Esr1 | Reproduced |
| No decoding difference in the other subregions | Not reproduced |
| Pupil and eye-closing claims (three) | Blocked: data missing |
| Optotagged LHA units | Blocked: data missing |
| Patch-seq markers (data in BioStudies S-BSST1069) | Partially reproduced (assumed) |
| Patch-clamp, anatomy and behaviour (eleven claims) | Blocked: data missing |

A third verification round agreed to two changes: the light claim is now partially reproduced,
taken under its own seed, and the opto clusters reproduced, with the criterion's PCA loadings as
features (see the attempt record).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The genotype of each session comes from the session table of the paper's code
([PierreLeMerre/Esr1_NPX_code](https://github.com/PierreLeMerre/Esr1_NPX_code) at commit 85187f3):
two control mice are labelled Vglut2-cre in the files. The attempt record, with the reasons, the
differences from the paper's method and the findings about the data, is
[`attempts/calvigioni-2023-02.yaml`](../../attempts/calvigioni-2023-02.yaml).

Checks made on the data (shown in the notebook's `sanity` cells): counts of files, units, trials
and blocks per session and group; the timing of tone, light and air puff against the trial table;
the shared clock of spikes and trials (tone and light responses at true against shifted trial
starts); the processed assets and the genotype labels in the version the paper cites; the unit order of the files against the code's Mean_FR and GLM outputs; the region labels of the electrodes; the units' quality and waveform columns.

- `reproduce_calvigioni_2023.ipynb`: the analysis. It took 25 minutes in the last run, most of it
  the GLM shifts and the decoding under five seeds.
- `esr1npx.py`: loading the files, the unit selection, the GLM with circular-shift tuning scores,
  peri-event rates, the decoding and the Patch-seq tables. Other notebooks on this dandiset can import it.
