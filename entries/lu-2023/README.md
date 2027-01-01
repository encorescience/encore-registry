# Lu and Ku (2023) from OpenNeuro ds002718

Tests the findings of [Lu and Ku (2023)](https://doi.org/10.1016/j.isci.2023.108501) on
[OPENNEURO:ds002718](https://openneuro.org/datasets/ds002718/versions/1.1.0), snapshot 1.1.0: the EEG of 18
participants who saw familiar, unfamiliar and scrambled faces, each new, repeated at once or repeated after several
trials.

| Claim | Outcome |
|---|---|
| New against immediate repeats decoded from 200 to 1500 ms, familiar and unfamiliar faces | Reproduced (assumption) |
| The same for scrambled faces, 360 to 1500 ms | Partially reproduced |
| Better for familiar than unfamiliar faces, 620 to 1220 ms | Partially reproduced |
| Better for faces than for scrambled faces | Partially reproduced |
| New against delayed repeats, familiar faces, limited intervals | Partially reproduced (assumption) |
| New against delayed repeats, none for unfamiliar and scrambled faces | Reproduced |
| New against delayed, better for familiar than scrambled faces, 580 to 800 ms | Partially reproduced (assumption) |
| Immediate against delayed repeats, all three face types | Partially reproduced (assumption, depends on the seed) |
| Immediate against delayed, better for faces than scrambled faces | Reproduced (assumption, depends on the seed) |
| Across times, new against immediate differ the most | Reproduced |
| Across times, new against delayed differ little | Reproduced (assumption) |
| Across times, familiar faces show the largest differences | Reproduced (assumption) |
| The suppression effect diminishes with delay | Reproduced |
| VGG-Face layer 2 reduces to 307 components | Not reproduced (assumption) |
| Fatigue model, layer 16, similar to the EEG from 200 to 1320 ms | Partially reproduced (assumption) |
| Fatigue model, layer 14, 160 to 1000 ms | Partially reproduced (assumption) |
| Fatigue model, layers 2 and 4 | Partially reproduced (assumption, depends on the seed) |
| Fatigue model, layers 10 and 12 | Partially reproduced (assumption) |
| Fatigue model, nothing in layers 6 and 8 | Not reproduced (assumption) |
| Sharpening model, almost nothing in any layer | Not reproduced (assumption) |
| Fatigue model, layer 16, strong and extensive across times | Partially reproduced (assumption) |
| Sharpening model, layer 16, weak across times | Reproduced (assumption) |
| Fatigue is closer to the EEG than sharpening | Reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

"Assumption" marks an outcome that rests on a method detail the paper leaves open. The main ones are how the EEG
was filtered and how ICA was used to clean it, and everything about the networks that was in scripts the authors did not deposit. The notebooks show
the result under each other reading that can be computed.

The filter was changed after the first verification round, from EEGLAB's default to one that keeps nothing outside 0.1 to 30 Hz. It
decides three outcomes, which are partially reproduced with the default filter and reproduced with this one: new against immediate repeats
of familiar and unfamiliar faces, immediate against delayed for faces over scrambled faces, and the largest differences across times for familiar faces.
It was chosen because the authors' own epochs match it and not the default, but by then two of the three were already known to be reproduced on those epochs.
 The record, with the reasons and the questions for the paper's authors, is
[`attempts/lu-2023-01.yaml`](../../attempts/lu-2023-01.yaml).

Checks made on the data: the trial tables agree with the image names, with the events in the recordings and with the
order of the images; no participant is deposited twice; the recordings and images are the same files as in the
snapshots of the time of the paper's code; faces against scrambled faces are decoded from 140 ms after onset and not before
onset; the authors' own epochs match the recordings, filtered with a sharp edge at 0.1 Hz and with no ICA component removed.

- `reproduce_lu_2023_fig2.ipynb`: the data checks and the decoding of Figure 2, about 25 minutes.
- `reproduce_lu_2023_fig4.ipynb`: the networks and their similarity with the EEG, Figure 4, about 55 minutes. It needs
  about 10 GB of memory, which it prints.
- `facerep_eeg.py`: reads and preprocesses the recordings, and holds the decoding, the smoothing and the cluster tests.
- `facerep_net.py`: VGG-Face and untrained VGG-16 without a deep learning framework, the Fatigue and Sharpening models,
  the RDMs and the similarity with the EEG.

Outside the dataset the notebooks read the VGG-Face weights (Hugging Face) and the authors' epochs (OSF unhzm). OSF limits
how often it is asked. It refused a run made while preparing the entry (not shown in the notebooks), so `facerep_eeg.py` reads each participant in as few requests as it can.
