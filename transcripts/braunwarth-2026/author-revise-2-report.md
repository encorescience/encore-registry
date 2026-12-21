Round 2 is answered. **No outcome changed and nothing is proposed.** The verifier agreed with all 21 outcomes: 10 tested and 11 EEG claims blocked as `data_missing`. No finding is rated `critical`, so the round has no `findings` entries, and the verifier judged the existing ratings right. The entry was re-run with `python tools/entry.py all entries/braunwarth-2026`: it passed with 0 errors in about 3 minutes. Every number that was already in the notebook came out the same.

**Added or corrected, by verifier point:**
1. **rt-age "F above it" was not shown.** The near-tie re-run (cell 38) now prints the rt-age F. The 3 samples that drop older 357 and 360 give 52.61, 52.94 and 57.19, above the tolerance of 42.01 to 51.35. Cell 63 and the record's notes now give these values.
2. **"Most of all" wording.** The summary (cell 71) and the questions-for-authors finding now give, for each claim, how many of the 15 near-tie samples give the recorded outcome: 14, 12, 11, 10, 9 and 3.
3. **"23 German" in the older group.** The sample notes and the first-language finding now say the files give 21. The count reaches Table 1's 23 only if questionnaire rows 168 and the second 357 are participants 368 and 375.
4. **"Chance level" was not quantified.** Cell 18 now runs the same event-channel check with the onsets of ten other participants (302 to 311), whose logs cannot belong to 301's recording:
   - They match at most 24 to 28 onsets, with a median of 21 or 22. 301's own onsets give 27, so 27 is chance level.
   - Between 4 and 14 channels share one offset under these onsets, against 7 under 301's own. So the shared −202.16 s offset of channels 30 and 37 is chance too.
   - Cell 19, the frn-age notes and the EEG finding now cite this check. It raised the run time from about 1 to 3 minutes, and `entry.yaml` and the README now say 3.
5. **README overstatement.** It now says the eight behavioural claims after cognitive-tests are re-run on the near-tie samples, not every analysis. It also lists the new check.
6. **Repeated sentence** in the acc-age-by-block notes is removed.

Round 2 is recorded under `verifications`, with the verifier's reasons for all 21 claims in its own words and my reply to each under `response`.

**Not done:** I checked only one of the 53 EEG files (301.eeg) for an event channel. Checking all of them would mean reading about 8.5 GB, roughly 20 minutes, beyond the notebook's ten-minute aim, and the verifier said it cannot change the blocked outcomes. The finding still says the other 52 were not checked. No question was added for a reader, because the verifier reported no place where the claims file misreads the paper.
