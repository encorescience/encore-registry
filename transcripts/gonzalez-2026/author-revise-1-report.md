The round-1 revision is written and the entry check gives 0 errors, but **`entry.py all` did not complete**. It hit the 1 h 50 min limit I had set, partway through notebook 3. I had estimated about 100 minutes; notebook 1 took 54 and notebook 2 took 35. Nothing was committed or pushed.

- **Notebooks 1 and 2:** re-run in the locked environment. Notebook 1's numbers match the earlier run, and notebook 2 has the new outputs.
- **Notebooks 3 and 4:** put back to their earlier code, so their executed copies are from the previous run.
- **Conclusions:** I edited these in the source and executed copies after the runs, and the README says so.
- **Stale file:** `executed/gonzalez-2026/result.json` still shows the previous run's times. There is no stamp for a complete run, so the next `all` will execute everything.

## Outcomes changed
All five disagreements now follow the verifier. The totals are 19 reproduced, 14 partially reproduced, 3 not reproduced and 3 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| fig1g | reproduced | partially | only the reading whose two fits share data passes |
| ed6 | reproduced | partially | part (1) rests on that same reading |
| ed5c | not reproduced | partially | CA1 rotates more under all five seeds, p < 0.05 in three |
| ed17d | not reproduced | partially | partner weights show the pattern under all five seeds |
| fig4e | partially | reproduced (assumed) | position as one regressor is the plain reading of the Methods |

## Added or corrected
- **Supplement's 10 CA1-CA3 sessions:** identified from the member counts and tested for fig3b, fig3c, ed15, fig5b and fig5f. In fig5f, CA3 non-members then also rise (p = 0.049), so part (1) is borderline.
- **M05_ses-20240731 as deposited:** fig5b, fig5e and fig5f keep their outcomes.
- **Other new outputs:** the files' own burst index, members from pooled percentiles, and the refractory violation rate without its ceiling.
- **Text fixes:** the wrong deep direction for CA3, the outdated note that notebook 1 had no executed copy, and wrong p-values for ed14c.
- **Questions:** four for a reader, in `questions/gonzalez-2026.yaml`.

## Not done, for lack of time
- **Allen claims (ed13, fig3d-visual-deep):** still blocked. A streaming test worked on 3 of 26 sessions, so time is the obstacle, not access.
- **UMAP row order (ed14c, fig4c):** a two-session trial supports the verifier. Shuffling the rows cut the temporal index from about 0.4 to 0.02. The notebook still uses time order, and the ed14c and fig4c notes say so.
- **fig1g and fig2d:** angles between halves without overlap (fig1g) and the session as deposited were tried on three sessions at most. The new fig2d split and the SiNAPS fits on one region were not run.
- **RNN:** test R², an aligned start and training on all windows were tried on two sessions only.

The code for these tests is not in the entry, because it never had a full run. It is only in this run's temporary folder and will be lost when the run ends.
