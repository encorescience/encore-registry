I've answered every point in the round-1 report. No outcome changed, because the verifier agreed with all nine. The entry was re-run with `python tools/entry.py all entries/sqalli-2022`, which passes, and its checks report 0 errors.

**Outcomes:** the same nine as before: three blocked for missing data, one reproduced, four partially reproduced, one not reproduced. The one record change is that total-fixations-kruskal-wallis is now marked `assumed: true`. Its result depends on which category each participant is placed in, and the files can't rebuild the paper's groups exactly.

**What I added or corrected, by report item:**
- **Problem 1 (ANOVA on visited cells only):** the ANOVA now also runs over visited cells. Of 56 designs, 48 are significant at 0.05, including all 32 on the 12 leads. None has F and eta squared both within tolerance. Over visited cells both values are smaller than over all cells in every design.
- **Problem 2 (where the general doctors and the resident go):** I noted that the fellows' median under mapping A (2128.5) is closer to the paper's 2135. Mapping B stays as the stated assumption.
- **Problem 3 and C2 (spread for the reproducing pairing):** the notebook now prints the spread for mapping B, grid cells, mean over cells. As IQR/1.349 it is 2.62 to 5.94 by category, against the paper's 1.27 to 5.01.
- **Problem 4 (short displays):** consultants viewed for a median of 179.7 s, against about 301 s for every other category. With fixations scaled to the same viewing time, the categories no longer differ (Kruskal-Wallis p = 0.53). Consultants are still lowest and fellows become highest. So the consultants' low totals come from shorter viewing. The criterion is on raw totals, so the outcome stands, and this is now in the notes and conclusion.
- **Problem 5 (fixation filter):** I checked the dataset's PhysioNet page and it does give the filter settings. The deviation and the notebook header now state them. I added no question for a reader, since the verifier found no misreading of the paper.
- **C1 (other ways to assign categories):**
  - Moving one nurse to the students, which would match the paper's counts, never brings p below 0.05 with the grid's lead areas (smallest 0.051). With the 12 standard leads, 5 of 15 such moves do.
  - Moving one student to the nurses brings p below 0.05 in 2 of 18 cases with the lead areas and 5 of 18 with the 12 standard leads.
  - The paper's six groups give p = 0.097 to 0.149.

  I kept the outcome at not reproduced and recorded how close it is to the threshold.
- **C3 (the ECG table):** the notebook now prints the full text of `Tables/Table_2_ECG_abnormalities.pdf`, checked against its SHA-256. It holds ECG definitions only, no answers.
- **Record:** I added the round-1 `verifications` block, with the verifier's reasons in its own words and my response to each. I also brought the notes, the display-duration finding and the conclusion and summary cells into line with the new numbers.

**Not done:** there is no round-2 `findings` review, since this was round 1 and no finding is rated critical. No question was added to `questions/sqalli-2022.yaml`, since the verifier reported no misreading. I left the pre-existing edit to `tools/authors.py` alone because it isn't part of this entry. Nothing is committed, as instructed.
