Round 2 of `mishra-2022-01` is revised, re-run and recorded, and **no outcome changed**. The verifier agreed with all 15: one reproduced (`trials-with-clicks`, resting on an assumption) and 14 blocked for missing data. Nothing is under `proposed`, so no third round is needed.

`python tools/entry.py all entries/mishra-2022` passes with 0 errors; the notebook took about 33 minutes. Comparing the new output with the copy the verifier reviewed, every analysis number is the same. Only timings, log lines and the lines I changed or added differ.

**Corrected**
- **"Any reading":** the conclusions, summary and record notes now say "the 16 readings", and give what the fuller runs on the deleted ECG recordings show:
  - The ECG main effect reaches p < 0.05 in 21 of 253 sets, always with the opposite sign to the paper's.
  - The Figure 4b and three-way signs do not hold in every set, while Figure 4c's does.
  - Figure 4d's smallest p is 0.059.
- **Three deleted segments:** the README now gives 261 trials for three trials deleted, and 261 to 264 for three click segments.
- **Short signal files:** "in every snapshot" now says 31 of 40 files, or 30 of 38 in snapshots 1.0.0 to 1.0.3.
- **Right parietooccipital theta:** the change in p from 0.042 is now "consistent with" the channel rejection fix, because the linear algebra setting changed in the same revision.
- **README:** it now says the preprocessing uses stand-ins for the paper's unstated rules.
- **Record:** the claim that three runs gave the same output is marked as not shown in the notebook. The dropped round-1 remark on one clip under two labels is restored.

**Added outputs**
- The number of short files in each snapshot.
- A ratings-file check across all seven snapshots; the six missing files are absent from each, which supports finding 2 as listed.
- The trial count when three click segments are deleted.

**Not done, and why**
- **Fuller ECG-deletion runs:** they still cover only seven key tests, and the notebook now says so. The verifier did not ask for more, and those claims are blocked anyway.
- **ICA instability:** it remains and is disclosed; it comes with the short signals.
- **Question for a reader:** none was added, because the verifier found no misreading that changes a criterion.
- **Critical findings:** no finding is rated `critical`, so the round has no `findings` block.
- **Questions for the paper's authors:** only they can say which three ECG recordings were deleted and how 40 subjects remain. Both stay in the record as open questions.
