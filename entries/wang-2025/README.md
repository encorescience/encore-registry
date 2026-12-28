# Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025) from dandiset 000363

Tests the findings of [Wang et al. (2025)](https://doi.org/10.1038/s41593-025-02114-x) that can be
tested on [DANDI:000363](https://dandiarchive.org/dandiset/000363/0.230822.0128), the Mesoscale
Activity Map Dataset, at the version the paper cites (0.230822.0128). That version holds the
Neuropixels units, the trials and the DeepLabCut jaw, nose and tongue tracking of 174 sessions from
28 mice, but no video. The paper's main analyses predict activity and choice from an autoencoder
embedding of the raw video, or from networks trained end to end on it. The newest version
(0.231012.2129) has video for only 34 of the paper's 106 sessions, so those analyses are blocked.

| Claim | Outcome |
|---|---|
| The authors' processed-data deposit links to the dataset (areas and sessions) | Reproduced |
| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label, and reads "sessions with video" as the paper's 106 sessions) |
| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced (rests on assumptions about the trial set and the session AUC; with the pooled out-of-fold AUC, one of the claims file's readings reproduces it) |
| The 27 claims on the video embedding or end-to-end networks (Figs. 2 to 7, Extended Data, Supplementary) | Blocked: data missing (the authors' embeddings are on a Google Drive folder that is not pinned) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Labels come from the authors' Zenodo deposit (doi:10.5281/zenodo.16740783): the paper's grouping of
CCF names into areas, the names of its 106 sessions with the trial counts of their Fig. 6 and 7
trial groups, the trial numbers of one example session, and the Allen hierarchy table. From these the
notebook reconstructs the authors' trial selection, which adds three rules to the exclusions the
Methods state: trials flagged `auto_water` are kept, only trials with the 1.2 s delay are used, and
the first 10 trials of a session are left out. Every measurement comes from the dataset.

Checks made on the data (in the notebook): the counts of subjects, sessions, trials, units and tracking
series; the CCF coordinates; the 3.4 ms frame interval of the tracking; that the tracking shares the
trial clock (tongue visibility rises at the go cue in all 106 sessions, and not with the go cue
shifted 1 s); and, on the one session and probe the authors exported, that the export and the NWB
file agree on the trials kept and on the unit quality labels; and that the choice decoder agrees
with scikit-learn and is at chance on shuffled labels and before the sample epoch. What the checks found about the
dataset: no video in the cited version, and none for 72 of the paper's sessions in any version; CCF
annotations only for the units whose `classification` is "good" (69,453) and for the 1,852 units of
the one session whose `classification` is NaN (71,305 of 272,227), where the
authors' export annotates every unit; one session whose `classification` is a column of NaN; and
trial columns without descriptions, among them two water flags that the authors' own selection
treats differently, and a delay duration that differs between trials and that no column names.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/wang-2025-02.yaml`](../../attempts/wang-2025-02.yaml).

- `reproduce_wang_2025.ipynb`: the analysis. It takes about 45 minutes, about 30 of them decoding
  choice from the markers in 106 sessions on four processes, and about 7 reading the metadata of the
  174 files.
- `map_video.py`: streaming the files, the session metadata, the paper's trial exclusions and the
  authors' trial selection as reconstructed, the marker windows around the go cue, the L2 logistic decoder with nested selection of the penalty,
  and the Calinski-Harabasz test. Other notebooks on this dandiset can import it.
