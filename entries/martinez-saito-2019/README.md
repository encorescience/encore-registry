# Martinez-Saito et al. (2019) from OpenNeuro ds003012

Tests the findings of [Martinez-Saito et al. (2019)](https://doi.org/10.1111/ejn.14492), "Action in auctions: neural and
computational mechanisms of bidding behaviour", on [ds003012](https://openneuro.org/datasets/ds003012/versions/1.0.4),
snapshot 1.0.4. The dataset holds the logs and images of 29 subjects who bid as buyers in three kinds of market: two sellers
(SC), no competition (NC) and two buyers (BC).

| Claim | Outcome |
|---|---|
| Accepted bids: 72% overall, most in SC, fewest in BC | Reproduced |
| First bids differ between markets | Reproduced |
| Reaction times are similar across markets | Not reproduced (depends on the definition of reaction time) |
| Bids fall in SC | Reproduced |
| Bids rise in BC | Reproduced |
| Bids fall slightly in NC | Reproduced |
| Bids go down after acceptance and up after rejection | Reproduced |
| The same rule holds in all markets | Reproduced |
| Better market discrimination goes with more profit | Reproduced |
| Directional learning (DL) fits better than reinforcement learning (RL) | Reproduced |
| Parameters of the best DL model | Reproduced |
| About three quarters of trials comply with DL | Not reproduced, by a likely misprint in the paper |
| Compliance goes with more profit | Reproduced |
| Simulated DL learns faster and earns more than RL | Partially reproduced |
| Simulated DL bids resemble human bids | Reproduced, but fragile (depends on the seed and the fit) |
| Prerecorded buyers behave like this study's | Blocked: methods underspecified |
| Losing the lottery has the same response in all markets | Not reproduced, weak evidence (assumption) |
| Superior parietal cortex, BC above NC | Not reproduced |
| Left superior parietal cortex, SC above NC | Reproduced |
| The parietal response is not value | Reproduced (for SC above NC only) |
| No other market contrast differs | Reproduced (assumption; not with boxcars) |
| Preferred bid value in left superior parietal cortex | Reproduced by the letter, on a single voxel; opposite sign to Table 2 (assumption) |
| Market discrimination and prefrontal outcome response | Not reproduced |
| Bayesian model comparison favours the DL signal | Partially reproduced (assumption) |
| Directional signature (DS) in putamen and caudate | Partially reproduced |
| Pseudo reward prediction error (RPE) in accumbens and putamen | Partially reproduced |
| DS beyond the pseudo-RPE in posterior putamen | Reproduced |
| Pseudo-RPE beyond DS in ventral striatum and caudate | Reproduced |
| Region by signal interaction in the striatum | Reproduced (assumption) |
| Both signals in parietal cortex | Reproduced |
| Next bid change after acceptance, prefrontal and striatal | Partially reproduced |
| Next bid change after rejection, right putamen | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The paper used SPM12, which needs MATLAB. Here its steps are done in Python, starting from the authors' own motion parameters and
normalizations. The readout time that the field maps need is not in the paper or the files and is assumed; the main reading of every
imaging claim is also computed without unwarping, and only the outcome for the preferred bid value changes. The paper's bias correction of the EPI is left out, and slice timing comes before realignment, where the paper
lists it after. The results were not compared with SPM12's own output.

In three sessions of one day (two of them analysed) the event clock runs 0.12% slow against the scanner. All event times are put on the scanner's clock. The log's own times
give the same outcomes but one: the single voxel behind the preferred bid value claim does not pass with them, and that claim
would be not reproduced.

The bids fix the learning rate of the best model only loosely: values from 0.50 to 0.61 fit about equally, and where the optimizer
stops depends on the processor's linear-algebra kernels. The notebooks fix the kernels, which gives 0.545, and the imaging claims are
shown for five other values, with the same outcomes.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/martinez-saito-2019-01.yaml`](../../attempts/martinez-saito-2019-01.yaml).

Checks made on the data: the logs against the authors' table (bids and outcomes), the motion parameters against the image
headers, the run lengths against the logs, the pulse interval of the logs against the TR, the clock of the logs against activity of visual cortex and the left hand area, the rebuilt
onsets of the choice stage against the task program, and the mean normalized EPI against the atlas.

- `behaviour_and_models.ipynb`: bids, learning models and simulations. About two minutes.
- `imaging.ipynb`: preprocessing in memory and the fMRI claims. About 35 minutes with four processes, each using up to about 3 GB.
- `auction.py`: loading the logs and the authors' table, the bidding models, their fits and simulations.
- `auction_fmri.py`: preprocessing, first-level and group analysis, and region summaries.
