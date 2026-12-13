# Sylwestrak, Jo, Vesuna et al. (2022) from dandiset 000302

Tests the findings of [Sylwestrak et al. (2022)](https://doi.org/10.1016/j.cell.2022.08.019) that
can be tested on [DANDI:000302](https://dandiarchive.org/dandiset/000302/0.260825.0031), which
holds the paper's Neuropixels recordings: 32 sessions of head-fixed mice in a cue-reward task, 18
targeted to the medial habenula, 10 to the septum and 4 with transient optogenetic perturbation.
`reproduce_sylwestrak_2022.ipynb` tests them. The fiber photometry of the standard task and
withheld reward sessions of Figures 2 to 4 is not in the dandiset; the paper deposited its processed
data in its GitHub repository (SylwestrakLab/HbRewardCellTypes at a4e5ad1), and
`photometry_elsewhere.ipynb` tests 12 claims there. The STARmap, in situ hybridization, histology,
two-photon imaging, behaviour and model claims have no public data and are blocked, as are four
photometry claims whose sessions are not in the repository: the elevated plus maze (Figure S2J),
the free reward, reward size and reversal sessions (Figures S3 and S3B) and the reward probability
sessions of Tac1 MHb mice (Figure 7K).

| Claim | Outcome |
|---|---|
| The units' region ids link to the Allen CCF structure tree | Reproduced |
| 7 mice, 18 sessions, 6099 Hb neurons, 29 tagged Tac1 MHb and 25 Tac1 LHb | Reproduced |
| 2181 septal neurons from 10 mice in 10 sessions | Reproduced |
| Tagged Tac1 MHb baseline ramps up across rewarded trials | Reproduced |
| Tagged Tac1 LHb baseline does not ramp | Reproduced |
| Ramping-up neurons outnumber ramping-down ones in Tac1 MHb | Reproduced |
| Perturbation evokes diverse responses with seconds-long recovery | Reproduced |
| Rewarded trials integrate within the trial (perturbation sessions) | Not reproduced |
| Unrewarded and perturbation trials do not integrate | Not reproduced |
| Baseline ramps across the session despite perturbations | Reproduced |
| Photometry, Figures 2 to 4 (12 claims, data elsewhere) | 8 reproduced (3 resting on an assumed method), 3 partially, 1 not |
| STARmap clusters (NeMO collection lists no files) | Blocked: other |
| Other claims without public data (13) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the counts of mice, sessions and units against the paper's; the region
ids against the electrode locations and the CCF tree; the stored optotagging metrics, re-computed
from the pulse tables; the reward and lick timestamps against the trials' response times; the
perturbation pulses against the perturbation trials' onsets; and the shared clock of spikes and
trials, by the rewarded against unrewarded contrast after the response lick and before the cue.

The DANDI REST API returned server errors when the entry was written, so the helper lists the
assets from the published version's manifest on the archive's S3 bucket and streams each file from
its blob URL.
