No outcome changed after the round-1 review: 1 claim reproduced and 26 blocked, which matches the verifier on all 27. The entry re-ran cleanly with 0 errors in about 2 minutes, and the round is recorded under `verifications`.

**What I added or corrected**
- **Bars of Supplementary Figure 3C and 3D (problem 1):** I compared every allowed choice of control cells with the drawn means and SEMs, over 192 ways of reading a response.
  - No choice gives back the bars within the precision of the drawing.
  - Within 0.1 percent dR/R0 there are 0 choices for Epac2, 8 different ones for CAAX and 6 for MyrPalm, and matches that close are common by chance.
  - The three claims stay blocked, and the notebook says that labels fitted to the bars would be circular.
- **Shares of label choices with p < 0.05 (problem 2):** The text now says these are about what random labels give and support no claim of absence. I removed a sentence that suggested otherwise.
- **Epac2 cells without Iso plus IBMX (problem 3):** Leaving out these two cells is now stated as an assumption, and the 3 nM Iso tests are also run with all 14 cells.
- **MyrPalm counts (problem 4):** The check that at least 8 of the paper's cells are not deposited is now shown.
- **`2017_05_22_0003` (problem 5):** The trace is plotted with its event markers. Its ratio returns to baseline before the washout marker, for a reason the files do not give, so its end level may not be a drug response.
- **End window (problem 6):** End levels are also shown with 3 and 10 frames.
- **Image check (problem 7):** The r = 0.475 recording is `2017_05_22_0005`, and the low value came from my rough choice of cell pixels. The check now uses the outlines stored in the files, which reproduce the stored intensities exactly in all 45 recordings.
- **`2017_05_08` pair (problem 8):** The two measured regions share no pixel and lie in different parts of the image, consistent with two cells.
- **Label search (problem 9):** It now covers all the dataset's spreadsheets, records and text documents, and every byte of the 45 recordings. No treatment label was found.
- **New finding about the paper (problem 11):** For MyrPalm in Iso plus IBMX, the bars and counts give p of about 0.02, where the legend says p < 0.001.

Problem 10 needed no change. I also updated the entry's README and the notes of the three blocked Supplementary Figure 3 claims.

**Not done**
- The treated cells could not be identified. That needs a list from the data owners.
- I did not search the text of the paper's PDF that is deposited with the dataset.
- I added no question for a reader, because the verifier found no place where the claims file misreads the paper.
- Nothing was committed or pushed.
