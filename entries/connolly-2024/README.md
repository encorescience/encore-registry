# Connolly et al. (2024) from dandiset 001054

Looks for the data behind [Connolly et al. (2024)](https://doi.org/10.1016/j.heliyon.2024.e34257) in
[DANDI:001054](https://dandiarchive.org/dandiset/001054/0.240701.1903), the version the paper cites. It
holds raw field potentials of one of the paper's four monkeys, with no seizure marks, stimulation times
or setting names, so all 20 claims are blocked.

| Claim | Outcome |
|---|---|
| The EPC cohort had 16 sessions and 48 blocks in 2 animals | Blocked: data missing (26 blocks counted for the one animal present) |
| Blocks, seizure metrics and tests of the GIN cohort (nine claims) | Blocked: data missing |
| Seizure metrics and tests of the EPC cohort (five claims) | Blocked: data missing |
| Findings across both cohorts (two claims) | Blocked: data missing |
| Penicillin volume, behaviour, electrode placement (three claims) | Blocked: data missing |

The stimulation blocks can be found from their artifacts. For the animal present there are 26, on 8 of
18 recording days, and 23 of them have the pulse rate of one of the paper's settings: 6 Full ADMES, 4 Ring
ADMES and 13 at 31 Hz. Wide Ring and Dual Ring blocks cannot be told apart without a contact map. The
paper's tables imply 21 to 25 blocks for this animal.

Checks made: sampling rate, units and channels of every file; that files do not overlap in time, counting the gaps inside split files; the
period of the stimulation trains, searched from 9 to 12 s and compared with an analog input that pulses with the
stimulator in these blocks, though not in every file with stimulation; every other file with strong artifacts; and how the counts change with each cut.

The attempt record, with the reasons and the findings about the dataset, is
[`attempts/connolly-2024-01.yaml`](../../attempts/connolly-2024-01.yaml).

- `reproduce_connolly_2024.ipynb`: the analysis. It takes about six minutes, most of it streaming.
- `stimblocks.py`: listing and streaming the files, and finding the blocks and their settings. Other
  notebooks on this dandiset can import it.
