I've worked through every point in the round-2 report. No outcome changed: the verifier agreed with all 17 (13 reproduced, 2 partially reproduced, 1 not reproduced, 1 blocked), and nothing I found calls for a `proposed` change. The entry was re-run and `entry.py check` passes, but `model.ipynb` took 66 minutes, over the 60-minute limit, so the run is marked as failed.

**Corrected against the printed outputs**
- **README:** the model notebook's run time now matches the printed figure (66 minutes in this run, 62 in the one reviewed). The RBI/PBS tables match "to within 5e-07", not "exactly".
- **Trigger workbook:** a new cell reads `EEG_triggers.xlsx` and prints which card each cue code maps to. The README now notes that block 3 files also use codes that Sheet1 does not list for block 3; all of them fall within Sheet3's ranges.
- **Finding 2 (EDF exports):** cell 38 now prints the EDF header, which records a 0.1 Hz high-pass in µV, and the channel means of both formats. The `.easy` channels keep offsets of about −8,200 to −20,000 µV, so they are not high-passed.
- **Finding 3 (participant 1):** a cell now prints that participant 1 is the only one read from EDF, with two EDF and two `.info` files and no `.easy` files. The finding points to that cell.
- **Finding 4 (participant 27):** it now points to the cell that prints the 93 of 160 epochs.
- **Model Summary:** the sham-group change in pi is now "close to" the deposited one (−0.369 against −0.386), and the Summary notes that the block 3 coefficient's HDI includes zero. I made the same "equal" to "close to" change in the model-pi notes and finding 7.
- **Other wording:** the GG df are now described as matching "to rounding". The eeg-theta-null notes now give the d CI [−0.224, 0.818] against the paper's [−0.206, 0.82] instead of saying every number comes out.

**Added**
- **Finding 13 (minor):** the task file's `time` column is not the cue time, as the verifier suggested.
- **Finding 14 (major), which I found myself:** the EDF exports hold exactly half the amplitude of the `.easy` files, although the EEG README calls the two formats identical. The ratio is 0.500 in 9 of 10 recordings compared and 0.52 to 0.71 in the tenth. Which scale is correct can't be told from the files.
- **Variant cell:** participant 1, the only one read from EDF, is recomputed at the `.easy` scale. No p of the theta ANOVA falls below 0.05 (smallest 0.211), so eeg-theta-null is unaffected.
- **Round 2 under `verifications`:** one result per claim, with the verifier's reasons and my responses. There are no critical findings, so the round records none.

**Not done**
- **Run time:** `model.ipynb` ran without error in 66 minutes, but that is over the 60-minute limit. Its code is unchanged from the version the verifier reviewed, which already took 62 minutes, and every figure the record cites is unchanged. A re-run would take about 100 minutes and could not bring it under the limit, so there is no clean-run stamp.
- **Markdown edited after the run:** I changed the behaviour Summary and added two cell tags after the run. I made the same edits to the executed copy, so the two still match.
- **Task-file README line:** finding 13 quotes the README's description of the `time` column ("time in seconds elapsed since start of the task-script"), but no cell prints it, because adding one would need another full run.
- **Questions file:** the accuracy-d misreading the verifier names was already in `questions/sedlinska-2023.yaml`, so nothing new was added.
