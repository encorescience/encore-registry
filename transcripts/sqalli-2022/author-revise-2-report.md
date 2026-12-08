No outcomes changed. The round-2 verifier agreed with all nine, so nothing needed to go under `proposed`. No finding is rated critical, so there were no critical findings for it to review, and it agreed with the existing ratings. Its report pointed to no place where the claims file misreads the paper, so I added no question.

I fixed the five things it found:
- **Why consultants have fewer fixations (cell 23 and notes):** these said the consultants' low totals come from shorter viewing. They now say shorter viewing explains most of it, not all, because over displays of 29 s or more the consultants are still lowest (2071, against 2365 to 2652 for the others).
- **"About half" (notes):** with only the 12 standard leads, the medians are 0.46 (students) to 0.72 (consultants) of the medians over all lead areas. The notes now give that range.
- **Heatmap claim (cell 42 and notes):** I dropped "mainly through the technicians' wider spread" and said that no post hoc test was run.
- **Gender counts (cell `finding-groups`):** the cell printed "51 male, 12 female" as a fixed string. It now prints the whole text of `Table_1_Demographics.pdf`, which shows Male n = 51 and Female n = 12, so finding 3 stands as written.
- **Run time:** the notebook's last code cell now prints the run time from loading the data, which was 6.1 to 6.5 s across the two re-runs. The README now says "about 6 s" in place of "about ten seconds".

I re-ran `python tools/entry.py all entries/sqalli-2022`: 0 errors and the notebook passes. Apart from the new run-time line, every number in the outputs is unchanged, and the conclusions match them. Round 2 is recorded under `verifications` in `attempts/sqalli-2022-01.yaml`, with the verifier's reasons in close paraphrase and what I changed under each claim's `response`.

I did not touch `tools/authors.py`, which was already modified before I started, and I did not commit, as instructed.
