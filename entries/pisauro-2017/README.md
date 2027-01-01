# Pisauro, Fouragnan, Retzler & Philiastides (2017) from OpenNeuro ds002734

Tests the findings of [Pisauro et al. (2017)](https://doi.org/10.1038/ncomms15808) on
[OPENNEURO:ds002734](https://openneuro.org/datasets/ds002734/versions/1.0.2), which holds the
behaviour, pre-processed EEG and pre-processed fMRI of 22 people choosing between snacks. The
paper's reward task and its control EEG experiment are not in it.

| Claim | Outcome |
|---|---|
| Accuracy rises with value difference (t = 15.7) | Reproduced |
| RT falls with value difference (t = -3.95) | Reproduced |
| Mean RT 772 ms | Reproduced |
| Lost trials under 1% | Not reproduced |
| Leaky model fits accuracy and RT (r = 0.96, 0.91) | Reproduced |
| Mean model parameters | Partially reproduced |
| Leaky model has the lowest BIC | Partially reproduced |
| One cluster of nine centroparietal electrodes | Reproduced |
| Cluster EEG follows the model (r = 0.68) | Reproduced |
| Best electrode follows the model (r = 0.90) | Reproduced |
| Slower build-up in slow trials | Reproduced |
| Slower build-up in difficult trials | Reproduced |
| RT modulates the build-up more than difficulty | Reproduced |
| Traces converge at the decision | Reproduced |
| Steeper participants are more accurate (r = 0.53) | Reproduced |
| No build-up in passive viewing | Blocked: data missing |
| Build-up in a perceptual task | Blocked: data missing |
| Single-trial slopes weakly related to RT (r = -0.13) | Partially reproduced |
| That relation absent in short, present in long RT trials | Partially reproduced |
| Slopes not explained by the preceding four (R2 = 0.019) | Not reproduced |
| Slopes independent of alpha power (R2 = 0.008) | Reproduced |
| pMFC follows the EEG regressor (Z = 3.71) | Not reproduced |
| EEG regressor in lingual and precentral gyrus | Partially reproduced |
| In pMFC the EEG regressor explains more than the others | Not reproduced |
| pMFC alone without VD and RT regressors | Not reproduced |
| pMFC in short and in long RT trials | Not reproduced |
| EEG regressor better than a boundary regressor | Not reproduced |
| Negative pMFC coupling with vmPFC and striatum | Partially reproduced |
| vmPFC and striatum modulated by value difference | Not reproduced |
| Map of value difference | Not reproduced |
| Map of RT | Partially reproduced |
| Map of stimulus onset | Reproduced |
| Build-up in the reward task | Blocked: data missing |
| pMFC in the reward task | Blocked: data missing |

Three outcomes rest on one of the readings the criterion allows: the cluster of nine electrodes (ten under the other alignment),
the model parameters (only the leak is within tolerance when slow simulated trials are kept) and the stimulus map (partial with
demeaned regressors). The pMFC claim fails on position: a weaker medial frontal cluster survives, 10 mm from the printed peak.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: trial counts, RT, value difference and accuracy against the times and
ratings; events files against the EEG events; EEG sampling rate, length and missing values; the order
of the EEG channels (inferred, not established); the alignment of the EPI images with the template; the clock of BOLD and events in each run; copies among the runs; volumes, voxel
sizes and headers. Problems found: the first BOLD file of sub-05 holds sub-04's
recording, processed or saved differently; both runs of sub-14 are about 5 s off their events; 39 of 44 BOLD headers carry
an identity matrix as their sform, so software that reads the sform first gets a wrong geometry; the EEG channels have no
names and two could not be placed; run 2 of sub-20 is cut short; the reward task, the control EEG experiment and the field
maps are missing; the dataset has one participant more than the paper analyses and does not say which; 172 responses after
the 1.25 s limit are kept unmarked.
For run 2 of sub-15 the shared clock could not be established.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/pisauro-2017-01.yaml`](../../attempts/pisauro-2017-01.yaml).

- `reproduce_pisauro_2017.ipynb`: the analysis. It takes about 41 minutes on 4 CPUs, most of it the
  model grids, the registration and the fMRI models.
- `vbd.py`: loading the files, the sequential sampling model and its grid fit, the EEG measures, and the
  fMRI models (registration, run-level, group and coupling), and the Harvard-Oxford labels, read from
  TemplateFlow by checksum, that name the coupling clusters. Other notebooks on this dataset can
  import it.
