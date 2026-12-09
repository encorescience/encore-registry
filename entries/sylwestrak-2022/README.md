# Sylwestrak, Jo et al. (2022) from dandiset 000302 and the paper's photometry repository

Tests the findings of [Sylwestrak, Jo, Vesuna et al. (2022)](https://doi.org/10.1016/j.cell.2022.08.019)
that can be tested on [DANDI:000302](https://dandiarchive.org/dandiset/000302/0.260825.0031),
which holds the Neuropixels recordings of Figures 5, S5 and 7 (18 MHb-targeted sessions with
optotagging, 10 septum-targeted sessions and 4 perturbation sessions, from 12 mice). The fiber
photometry of Figures 2 to 4 is not in the dandiset; it is tested on the processed data the paper
deposited in [SylwestrakLab/HbRewardCellTypes](https://github.com/SylwestrakLab/HbRewardCellTypes)
at commit a4e5ad1, and those claims are counted apart. The STARmap, in situ hybridization,
two-photon imaging, models and inhibition behaviour are not deposited where they could be used.

| Claim | Outcome |
|---|---|
| Region ids of the units name CCF structures (link claim) | Reproduced |
| 6099 Hb units from 7 mice in 18 sessions, 29 tagged Tac1 MHb and 25 Tac1 LHb | Reproduced |
| 2181 septal units from 10 mice in 10 sessions | Reproduced |
| Tagged Tac1 MHb baseline ramps up across rewarded trials (p = 4.6e-16) | Reproduced |
| Tagged Tac1 LHb baseline does not ramp (p = 0.10) | Reproduced |
| Ramping-up units outnumber ramping-down units among tagged Tac1 MHb | Reproduced |
| Perturbation: tagged units excited, other units diverse and slow to recover | Reproduced |
| Rewarded trials integrate in perturbation sessions | Not reproduced |
| Unrewarded and perturbation trials do not integrate | Not reproduced |
| Baseline ramps across the session despite perturbations | Reproduced |
| Photometry, Figures 2 to 4 (12 claims, data on GitHub) | 6 reproduced, 4 partially reproduced, 2 not reproduced |
| STARmap, in situ hybridization, imaging, models, other behaviour (14 claims) | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The unit, session and tagged-unit counts match the paper exactly, and the ramping p-values match
to two digits. Within-trial integration on rewarded trials, the test of Figure 7H, is not found in
the perturbation sessions, and unrewarded trials there change where the paper says they do not.
Checks made: counts against the paper's session list, the reward timestamps against the trials
table, the optotagging spike probability recomputed from the stimulation tables, the perturbation
pulses against the perturbation trials, spikes against the trials table by contrasting rewarded and
unrewarded trials around cue onset, and duplicate recordings. The attempt record, with the reasons
and the differences from the paper's method, is
[`attempts/sylwestrak-2022-01.yaml`](../../attempts/sylwestrak-2022-01.yaml).

- `reproduce_sylwestrak_2022.ipynb`: the Neuropixels claims. It takes about six minutes, most of
  it streaming the files.
- `photometry_sylwestrak_2022.ipynb`: the photometry claims of Figures 2 to 4. It takes under a
  minute.
- `habenula.py`: loading the NWB files, the code's unit selection, tagging, z-scoring, ramping
  fits, hierarchical bootstrap and recovery times. Other notebooks on this dandiset can import it.
- `photometry.py`: reading the photometry files and the figure code's windows.
