No outcome changed. The verifier agreed with all 34 outcomes (20 reproduced, 2 partially reproduced, 12 not reproduced, 0 blocked), so nothing went under `proposed`. The entry passed `python tools/entry.py all entries/sippel-2020` twice, the second time after the last edit, and the numbers came out the same as in the run the verifier reviewed. The entry check reports 0 errors. Nothing was committed.

**Text corrected to match the outputs**
- **Trial-level p-values (Summary and mwm-learning deviation):** these no longer say the p-values "equal the paper's". They now give 0.214, 0.045, 0.033 beside the paper's 0.212, 0.045, 0.033.
- **Finding 7:** now gives this run's numbers: trial-level 0.214, 0.045, 0.033, and mouse means 0.093 and 0.211.
- **fig3a notes and cell 41:** they now say a drop position fixed per day leaves the tests unchanged, and the first-tracked-point reading moves them slightly (0.092 and 0.216).
- **suppfig2 notes and cell 133:** they now name the second reading that shows the pattern: EEG2 per-recording density over all NREM (day 2 Bonferroni p = 0.046).
- **Rounding:** p ≥ 0.080 for fig5e (cell 106 and notes) and p ≥ 0.084 for fig5c-baseline.
- **Round-1 reasons:** the verifier's Problem 4 (arousal definition) is now attached to fig5e, fig5f and fig5g, as its round-1 report gave it.

**Added**
- **File source:** the files are read from the storage bucket because the dataset's versioned v1 endpoint still times out (504). The EBRAINS Knowledge Graph record of v1 lists 524 files, and every one has an address in that bucket. The notebook now compares the two lists: same paths, and sizes agree to the record's rounding for all 524. File contents still could not be compared with the versioned endpoint.
- **Finding 2:** the clock-check cell (cell 23) now carries the finding's tag, as the verifier asked.
- **Finding 4:** raised from minor to major, as the verifier rated it. The seven strategy classes of Fig. 3C cannot be recovered from the deposit.
- **Questions file (`questions/sippel-2020.yaml`):**
  - A new question asks whether the linked code's SO detection, as written, should be a reading. Under it, fig5ab and fig5a-learning-so would be reproduced.
  - The test-unit and spindle questions now carry this run's numbers.
- **Verification record:** round 2 is recorded under `verifications`, with per-claim results in the verifier's words and the responses. Findings 2 and 3 are recorded as agreed and finding 4 as rated major. No finding is rated critical, so none needed a critical review.

**Not done**
- **Claims file:** the test unit for the water maze, and code against Methods detection, still decide several outcomes. These are left to the reader through the questions file, so no claim was changed.
- **Stray files:** untracked files such as `.bashrc`, `.vscode` and `scripts` are in the repository root. I did not create them and left them alone.
