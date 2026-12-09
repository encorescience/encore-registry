# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) on
[DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218), version 0.240418.2218. The dandiset holds the
459 courtship sessions of the paper (tracks, song, male velocities and the reconstructed visual input of every frame)
and 36 two-photon imaging files. The trained networks, simple stimulus sequences and simulations come from the paper's
repository, [murthylab/one2one-mapping](https://github.com/murthylab/one2one-mapping) at commit 211e498.

| Claim | Outcome |
|---|---|
| Session counts by LC type | Reproduced |
| Share of courtship frames | Not reproduced |
| Distance changes with LC10a, LC9, LC6, LC26 silenced | Not reproduced |
| Distance change values (LC10a +1.03, LC6 -2.15 mm) | Not reproduced |
| Blind CSTul males | Blocked |
| More sine song for six LC types | Reproduced |
| Less song for LC10a and LC9 | Reproduced |
| Less time with the female in front | Reproduced |
| Control years differ only in Pfast | Reproduced |
| Network R2 for movement | Not reproduced |
| Predicted type means correlate with real ones | Reproduced |
| KO beats DO and noKO on type means | Partially reproduced |
| KO beats DO and noKO per run | Not reproduced |
| Single-unit inactivation changes little | Partially reproduced |
| CLIP contributors | Partially reproduced |
| Units respond to female parameters | Reproduced |
| No single-unit code, a population code | Reproduced |
| One-hot maximisation | Not reproduced |
| Simple sequences: size encoders | Partially reproduced |
| Simple sequences: distributed code | Reproduced |
| Simple sequences: sufficient and necessary units | Reproduced |
| Simple sequences: Pslow needs all but LC11 and LC25 | Not reproduced |
| Simple sequences: contributors | Not reproduced |
| Consistency of model LC responses over runs | Reproduced |
| Consistency of inactivation effects over runs | Partially reproduced |
| Linear-network simulations | Reproduced |
| Static tuning maps: variance shares, examples | Not reproduced (two claims) |
| Imaging claims (seven) | Blocked: metadata insufficient |
| Connectome | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

The imaging files name no LC type and hold no stimulus presentation times, so none of the imaging claims can be
tested. The network claims rest on the paper's released networks; the test split is not published, so the frames used
were very likely training frames for them. The record, with the reasons and the differences from the paper's method, is
[`attempts/cowley-2024-01.yaml`](../../attempts/cowley-2024-01.yaml).

Checks made: session counts per type against the Methods; the stored velocities against the tracks; the reconstructed
visual input against the tracks, frame by frame; units and ranges of positions, velocities and song; the song labels
against the tracking length; the imaging files' metadata, stimulus timing, ROI masks and duplicates; the network rebuilt
from the released weights against the repository's simple-sequence images.

- `reproduce_cowley_2024.ipynb`: the behavioural claims and the data checks (about 6 minutes).
- `network_courtship.ipynb`: KO_model0 on 15 min of courtship frames per type (about 21 minutes).
- `network_runs.ipynb`: the 30 released networks on 90 s per type (about 40 minutes).
- `network_simple.ipynb`: the networks on the repository's simple sequences, a drawn static bank, and the linear-network
  simulations (about 6 minutes).
- `cowley.py`: loading, courtship frames, permutation tests, the network rebuilt from its weights, and drawing.
