No outcome changed. The verifier agreed with all 44 (11 reproduced, 3 not_reproduced, 30 blocked as `too_large`), so nothing is under `proposed`. The entry was re-run with `python tools/entry.py all`; the checks report 0 errors and the notebook passes in about 4 minutes. The final executed copy matches the committed notebook. Apart from the streaming rate, every number is the same as in the verified run.

**Corrections, one per point in the report:**
1. **Streaming rate.** This run measured 3.7 MB/s per stream, which puts the reads at 13.5 h for one stream and 3.4 h for four. The rate changes from run to run, so cell 11 now points to the printed times and gives a bound that holds for any rate below 6 MB/s: more than 8 h for one stream and more than 2 h for four. The sequencing-depth notes and the other 29 blocked notes in the record give this run's numbers and say the rate varies.
2. **Exact against asymptotic P.**
   - The figs3 notes now give 0.180 exact and 0.173 asymptotic, both above 0.05.
   - The Summary now says scipy uses the exact test only for small samples without ties. Fig. S3 is the only table where the two values differ; in every other table the columns are equal.
3. **"The stripes" in the README** now reads "the dorsal stripes". The README also says that the 2V panel S9h scores above the whole body, which weakens the inference.
4. **Cell 60** now gives the grayscale values without calling them lighter or darker: females are higher in panel h (137.46 against 122.55) and lower in panel i (83.06 against 100.00).
5. **"Untrimmed"** now applies only to F0_LAZ7 in the Summary, README and notes. For the other samples, only the first 180 to 183 reads of each file were read.

**Added:**
- **Fig9df-stripes:** the conclusion, notes, assumption deviation and finding 7 now say that panel S9h (mean 130.00, above the whole body) is the one value against the assumed scale and weakens the inference.
- **Descriptor read numbers:** the smallest sample has 16.0 million reads before trimming. That is below the descriptor's minimum of 19.8 million after trimming, so the descriptor's numbers cannot describe this sample's files. This is now stated in cell 11, the sequencing-depth notes and finding 3.

**Record:**
- I changed finding 1 (only raw reads, no counts) from `minor` to `major`, as the verifier proposed. No finding was rated `critical`, so no critical rating needed review.
- I added round 2 under `verifications`: all 44 claims marked as agreed, with the verifier's reasons in its own words, my responses, and its view on finding 1 under `findings`.
- I fixed the misattribution in the round-1 record. The verifier's sentence that "the cohort 2 claims could have been tested in part" is now removed from the 16 blocked claims it did not name. It stays on the six cohort 2 claims it did name.

**Not done:** Two remaining points are claims-file questions. The fig2el sign ("negative" against the paper's own interpretation) and the header's description of Additional file 2 were already asked in `questions/reichmann-2022.yaml` after round 1, so I added no new question. The fig1b result still depends on the 40th fish, which is missing from Additional file 2. The grayscale scale question stays with the paper's authors (finding 8).

Nothing was committed or pushed.
