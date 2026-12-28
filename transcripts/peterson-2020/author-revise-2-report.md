The round-2 revision of `peterson-2020-01` is finished, and **no outcome changed**. The verifier agreed with all 16, and I found no reason to propose a change. The tally stays at 6 reproduced, 1 partially reproduced, 4 not reproduced and 5 blocked.

The full re-run passed in 1,483 s with 0 check errors. Every earlier analysis number came out the same; only the added outputs and the archive searches differ. Nothing is committed.

**Corrected**
- **31.25 Hz line:** its effect on the accuracies is now given as at most 0.50 points, not 0.51, in the conclusion and in finding 2.
- **Summary:** it now gives each average with its distance from the paper's value. "The gain is not found" is limited to the adopted reading, since 13 of 32 readings do show a gain.
- **`fig9-time-frequency-improves`:** the conclusion and notes now cover all three ways of choosing three filters.
    - On the filtered signals, only the "3 furthest" choice puts PTFBCSP above CSP, by 0.31 points.
    - On the signals as recorded, all three choices do, by 1.54 to 1.90 points. The report did not mention this.
- **Sentence on the 3 filters:** the paper's full wording, "as recommended in [28]", is now quoted in the notebook, record and README.
- **Round-1 reasons:** the parts of the first report that the verifier said were left out are now in the record.

**Added**
- **Evidence for findings 1, 3 and 4:** the notebook now prints the README sentence on the EMG, the file sizes in the linked repository, the demo notebook's cue lines and the empty EDF unit field.
- **Archive searches:** they now show how many records are listed out of the stated total, and repeat if some are missing. All 4 "Ant Neuro" records appear, and by title none is the clinical-grade recordings.
- **Finding 11:** it now warns anyone aligning the S09 EMG file to the cues to correct for the offset.
- **Round 2:** it is recorded under `verifications`. No finding is rated critical, so there are no finding reviews to record.

**Not done**
- **Reference [28] not read:** this is Lotte and Guan (2011), which may settle whether "3" means pairs or single filters. The open copy on HAL is behind a bot check, which I did not try to get around. The existing question in `questions/peterson-2020.yaml` now asks a reader to check it; the answer could change `fig9-csp-accuracy` and `fig9-subject9-below-mcat`.
- **Reference [26] not read:** I found no accessible copy, so the GSDA settings remain an assumption.
- **Paper's figures:** they were not supplied, so per-subject values and maps could not be compared.
- **Finding 11 has no severity:** it concerns the linked repository, not the dataset, and the protocol rates only findings about the data. The verifier's suggested `minor` is noted in the record.
