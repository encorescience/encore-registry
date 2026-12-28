I've finished the round-2 revision of `soda-2019-01`. No outcome changed: the verifier agreed with all 38, and all stay blocked (31 `data_missing`, 7 `metadata_insufficient`). Nothing is `proposed`, so no third round is needed. The clean re-run passed in 113 s with 0 errors, and nothing is committed.

## Corrected or added, by the verifier's point numbers
1. **HFS recordings:** the summary now says that no recording is *documented* as before or after HFS.
2. **S01-004:** I repeated the comparison without the electrode shadow. Its response (0.49%) is still not above the values before it (up to 0.61%). Both versions are now given.
3. **"The two orders look alike":** removed. The notebook, record and summary now say that which order shows more surrounds depends on the time zero, and the notebook and record give the counts for all three choices.
4. **Control without a surround:** the slight dip below zero under one of the five seeds is now stated.
5. **Largest-frame map:** I added controls at 3% and 5%.
   - Searched to the end of the sweep, the map misses the invented surround at 2% and 3% under all five seeds, and only just finds it at 5%.
   - The real responses are about 2.0% as a 40 ms mean and 2.9% in the largest frame, so the map's null result still carries no evidence.
6. **"Slices":** changed to "recordings" where the paper counts recordings.
7. **DataCite search:** now run in the notebook. It found no other dataset linked to the paper.
8. **PDF image:** now shown; it is a plain banner.
9. **Hidden labels:** every byte of each file is now searched. The only readable text is the file name and the clock.

Finding 4 now names the Brain Vision software, and findings 1, 2 and 5 were reworded to match. Round 2 is recorded for every claim, and I added two points missing from the round-1 reasons. No finding is rated `critical`, so that review is empty.

## Not done
- **The laboratory's other EBRAINS datasets:** I could not list the files of six older ones, five of them patch-clamp sets that include granule cells. Their descriptions are too short to rule out cells shared with this paper, and the notes now say so.
- **EBRAINS Knowledge Graph:** it timed out again.
- **Independent check of the `.dml` decoding:** still open.
- **Whether Subject 03a and 03b are one slice:** only the dataset's authors can confirm this. The verifier would reconsider `critical` for finding 3 if they do.
- **"The sign is the same in both":** this question about the claims file was already in `questions/soda-2019.yaml`, so I left it and the claim unchanged.
