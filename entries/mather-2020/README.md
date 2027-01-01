# Mather et al. (2020) from OpenNeuro ds002647

Tests the findings of [Mather et al. (2020)](https://doi.org/10.1016/j.neuroimage.2020.116560) on
[OPENNEURO:ds002647](https://openneuro.org/datasets/ds002647/versions/1.0.1), snapshot 1.0.1, which holds the
MRI scans and event files of 91 women. The pupil, saliva and subject tables are in the authors' companion
project, [OSF 2y47s](https://osf.io/2y47s/), which the dataset's README names.

| Claim | Outcome |
|---|---|
| Accuracy and response times by hormone group and handgrip (five claims) | Reproduced |
| Estradiol, progesterone and alpha-amylase (seven claims) | Reproduced |
| Pupil size rises more when the ball is squeezed | Reproduced |
| Time at which the pupil courses of the two groups diverge (Figure 2) | Blocked: other (the traces are not deposited) |
| No overall effect of handgrip on baseline pupil size | Reproduced, on an assumption |
| Smaller baseline pupil after handgrip in the first 40 trials | Reproduced, on an assumption; depends on six of 56 participants |
| No hormone group effect on baseline pupil size | Reproduced |
| Pupil dilation largest to oddballs, then novel, then standard tones | Reproduced |
| Dilation by tone type depends on handgrip; marginal effect over all tones (two claims) | Reproduced, on an assumption |
| Larger dilation to oddballs after handgrip, not to novel or standard tones (two claims) | Reproduced |
| LC contrast by group; LC contrast and response time; pupil and response time (three claims) | Reproduced |
| LC contrast and oddball-evoked dilation | Reproduced, on an assumption |
| A component matches the right frontoparietal network (r = .47, next .20) | Partially reproduced, on an assumption |
| The component responds to oddball and novel sounds, not to standards | Partially reproduced, on an assumption |
| It responds to oddballs more than to novel sounds, and least to standards | Partially reproduced, on an assumption |
| Handgrip raises the loading on the component | Reproduced, on an assumption |
| Postmenopausal women load less | Reproduced, on an assumption, seed sensitive (p = .075 under one seed of five); depends on the preprocessing |
| Younger groups alike; no interaction; older handgrip like young control (three claims) | Reproduced |
| No group or handgrip effect on LC connectivity; LC contrast correlates with LC connectivity (two claims) | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Saliva, LC contrast and the handgrip pupil are deposited only as the authors' values, so those tests repeat
the statistics and not the measurements. The network claims use a new tensor ICA of the scans. The paper gives
no preprocessing for it, so the preprocessing and the choice of the component are assumptions, made with the help of
the authors' deposited loadings, so the tests of the loadings are not fully independent of theirs. The ICA reached
slightly different solutions in different runs of the notebook, probably because of the machine, so the network numbers can change when it is run again. The LC
connectivity scores could not be rebuilt without the raters' positions. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/mather-2020-01.yaml`](../../attempts/mather-2020-01.yaml).

Checks made on the data: the event files agree with the authors' trial table on every shared trial, response
times and accuracy recomputed from them equal the authors' values, the exclusions match the paper's, the pupil
trial table gives back the authors' participant means and exclusions, alpha-amylase secretion follows from
concentration and collection time, no BOLD image other than sub-108's is deposited twice, and the scans and
events share a clock. Maps of the registration and of the components are in the notebook.

- `reproduce_mather_2020.ipynb`: the analysis. Most of its time goes to streaming and preprocessing 86
  participants' scans.
- `mather.py`: loading from OpenNeuro and OSF, the unbalanced ANOVAs, the MRI preprocessing, a tensor ICA after
  FSL's MELODIC, dual regression, the LC search and the pupil measures. Other notebooks can import it.
