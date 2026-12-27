The round-1 revision of `volfart-2020-01` is finished, and one outcome changed: `exp2-roi-noise-equal`. The entry passes its checks with 0 errors and runs in about 52 seconds. Nothing is committed or pushed.

## Outcomes
The record now has 26 reproduced, 4 partially reproduced and 9 blocked, the same outcomes the verifier gave.

- **`exp2-roi-noise-equal` changed from reproduced to partially reproduced.** I had measured the noise on the summed harmonics. The paper's wording better supports measuring it around 0.571 Hz alone, so that is now the stated assumption.
- **Result under that reading:** there is no left-right difference in Face Name, but there is one in Face Only and Name Only, in all four versions. The criterion defines no partial outcome, and the record says so.

## Corrected
- **Patient P6:** the Z-scores were at the wrong frequencies. I removed them, along with the statement that TM'2 and TM'3 do not respond. Values at the true sampling rate are shown, but the paper's measure cannot be applied to such a short recording.
- **`exp2-task-equal`:** a cell printed fixed text about the event fields. It now compares every value in the three condition headers of each participant and finds no differences, so the claim stays blocked.

## Added
- **Whole-scalp Z-scores:** I added versions with the EOG channels included, and with Z-scores averaged per channel or per participant. None gives all the printed significance levels, so that difference stays unexplained.
- **Comments on three data points:** the ICA step listed in every header, the swapped coordinates and the 30 Hz filter.
- **The verifier's round-1 results** for all 39 claims, with my responses.

## Not done
- **Averaging by identity (detail A, reading b):** the dataset holds only one average per participant and condition.
- **Matching sequences to conditions:** outside the notebook, I tried to do this from the colour-change responses in the EEG. The signal was too weak to rely on, so it is not used.
- **Questions for a reader:** there are none, because the verifier found no misreading that changes a test. No finding is rated critical.

## For you to decide
The file name stored in 63 of the 93 dataset headers has two letters after the participant code that look like initials. I kept this out of the entry and the record, but you may want to tell the data owners privately. One example was printed in this session's output, so check the transcript before it is archived.
