Round 3 of `huang-2025-01` is recorded: one outcome changed and no proposals are left open. All five notebooks re-ran without errors, `entry.py check` gives 0 errors, and nothing is committed.

## Outcome changed
**`figs6efg-cno-topography-unchanged`** (CNO leaves topography unchanged) goes from not reproduced to **reproduced**. The verifier agreed on two conditions, and both are met: the outcome is marked `assumed: true`, and it is still called undetermined everywhere.
- **Why it is undetermined:** only 11 of 20 k-means seeds reproduce the claim. The first seed does not, and the 9 failures all come from two male mice.
- **It depends on the adopted reading:** the other three readings give not reproduced with 13 to 16 of 20 seeds.

The attempt now has 22 reproduced, 7 partially reproduced, 10 not reproduced and 7 blocked.

## Text corrected to match
- **Assumed outcomes:** there are now 14, and 13 of them differ from the claims file's main reading. The README, Summary and findings say so.
- **Seed rule:** this claim's deviation now says the outcome is the one most of the 20 seeds give, with the first seed's result kept in the note.
- **Overstated sentences:** two statements about the failures now apply only to the adopted reading, and the sentence on bootstrap seeds is fixed.
- **Claim's notebook:** the record now points to `kmeans_seeds_dreadd.ipynb`, because the outcome comes from its 20 seeds.
- **Run times:** I updated these in the README, `entry.yaml` and the main notebook to match the last full run.

## How the re-run was done
I did not use `python tools/entry.py all` as one command. The notebooks take about 2 h 38 min in total, and a single command here is limited to 2 h. I ran `entry.py`'s own run code in three parts, in one freshly built environment, with the entry files unchanged throughout.

Because of the split there is no clean-run stamp, so a later `entry.py run` will execute everything again. I also set the per-notebook limit to 75 minutes, but none went over the usual 60; the longest took 56.
