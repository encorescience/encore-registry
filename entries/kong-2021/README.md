# Kong, Kim, Park, Zweifel, Huh, Cho & Kim (2021) from Dryad 2z34tmpn0

Tests the findings of [Kong et al. (2021)](https://doi.org/10.7554/elife.72040) that can be tested on
[DRYAD:2z34tmpn0](https://doi.org/10.5061/dryad.2z34tmpn0), version 142139. The dataset holds processed
tables of rats' basal amygdala (BA) and dorsal hippocampal (dHPC) cells recorded while they foraged near
a robot, and of place cells recorded during BA stimulation. It holds no spike times, tracking or
behaviour.

| Claim | Outcome |
|---|---|
| 1999 pairs, 714 eligible, 210 synchronous | Reproduced (rests on an assumption) |
| 80 pairs (11.2%) synchronous before the surge | Reproduced (rests on an assumption) |
| 130 pairs (18%) synchronous after the surge | Partially reproduced (rests on an assumption) |
| Seven pairs (3%) in both surge epochs | Reproduced (rests on an assumption) |
| Different pairs around the pellet (99, 80, 175, 29) | Reproduced (rests on an assumption) |
| dHPC-led and BA-led pairs about equal | Reproduced (rests on an assumption) |
| Correlated spikes peak in the selected epoch | Reproduced |
| Direction proportions equal in both epochs | Reproduced |
| 47 Robot, 37 Pellet, 25 both, 141 neither | Partially reproduced |
| 213 nest, 25 proximal, 81 distal cells | Reproduced (rests on an assumption) |
| Distal maps less correlated with the robot | Reproduced |
| Distal peaks move farther with the robot | Reproduced |
| Nest and proximal maps equally stable | Reproduced |
| Stability falls with distance from the nest | Reproduced |
| Same gradients, robot to post-robot | Partially reproduced |
| Pre to post, only peak distance has a gradient | Partially reproduced |
| Gradient only in Robot-paired place cells | Not reproduced (rests on an assumption) |
| Robot-paired distal cells remap more | Partially reproduced (rests on an assumption) |
| Nest and proximal cells unaffected by pairing | Reproduced (rests on an assumption) |
| Residual remapping after post-surge pairing | Reproduced (rests on an assumption) |
| Remapping whether distal cells lead or follow | Not reproduced (rests on an assumption) |
| More pairs after the surge in both directions | Partially reproduced (rests on an assumption) |
| Robot and distal cells peak at different times | Reproduced |
| Robot-paired place cells fire at similar rates | Reproduced |
| Robot cells fire alike whatever their partner | Reproduced |
| Paired Robot cells raise their firing | Reproduced |
| Among Robot-paired cells only distal ones change | Reproduced (rests on an assumption) |
| Robot + Pellet pairs synchronous only near the robot | Reproduced (rests on an assumption) |
| BA stimulation remaps distal cells | Partially reproduced (rests on an assumption) |
| Stimulation gradient with distance | Partially reproduced |
| No remapping without a behavioural effect | Reproduced |
| No gradient without a behavioural effect | Reproduced |
| Stimulation against post-stimulation | Partially reproduced |
| Pre- against post-stimulation | Partially reproduced |
| No gradients in the other sessions | Not reproduced |
| Speed changes unrelated to remapping | Reproduced |
| 19 claims on foraging, sustained Robot cell activity, theta, Figure 3, behaviour and direct cell responses under stimulation, and Appendix 1 except its speed analysis | Blocked: data missing |

Of 55 claims, 23 are reproduced, 10 partially reproduced, 3 not reproduced and 19 blocked.
16 outcomes rest on an assumption about a method the paper leaves open (10, 4 and 2 of the first three groups).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Three choices matter most. The peak distance is taken along the x-axis, as the paper's Methods define it,
while the paper's printed values come from the dataset's two-dimensional distance. Five claims would be
reproduced with that one. The synchronous pairs are selected on the Z-score exported by NeuroExplorer,
as the paper's program does, and several results on small groups of cells change with the selection. The
Kolmogorov-Smirnov test that chooses between parametric and nonparametric tests is corrected as Prism does it.
Without the correction the effect of BA stimulation on distal cells would be reproduced. The notebook shows
each reading.

The attempt record, with the reasons, the findings about the dataset and the questions for the paper's
authors, is [`attempts/kong-2021-01.yaml`](../../attempts/kong-2021-01.yaml).

Checks made on the data: file digests against Dryad's list, counts of cells by rat, type and class,
place cells deposited twice (by their spike counts, over the three tables), BA cells with the same histogram,
the selection limits of the place cells, rates against spike counts and time, and
the alignment of the BA and dHPC histograms with the correlogram epochs, repeated correlogram columns, and
the correlograms against their exported maximum, mean and peak position. The problems they found are in
the record. One wrong bin of one correlogram is left out of the analysis.

- `reproduce_kong_2021.ipynb`: the analysis. It takes about one minute.
- `kong.py`: loading the workbooks, selecting the synchronous pairs, classifying the BA cells, and the
  statistics. Other notebooks on this dataset can import it.

Dryad gives files only to holders of a token. The registry places the pinned version in a directory of
the runner (`docs/archives/dryad.md`), and the notebook reads it there.
