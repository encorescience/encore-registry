The round 2 revision is finished, and no outcome changed or is proposed for change. The verifier agreed with all 53 outcomes: 26 reproduced, 9 partially reproduced, 10 not reproduced and 8 blocked. The final clean re-run passed in 724 s and the entry checks give 0 errors. Every result text matches its note in the record.

## Analysis added
- **TTX amplitude (`fig6c-ttx-amplitude-unchanged`):** the verifier suspected that another dip could stand in for a shrinking peak.
  - With each peak held within 0.5 ms of its control time, the subthreshold ratio in 10 nM falls to 0.869 (ANOVA p = 0.029).
  - The second control, without TTX, also falls, to 0.903, so most of the drop is not due to TTX.
  - The outcome stands by its criterion. The text now says a modest fall is not excluded.
- **First electrode amplitude (`fig1f-first-electrode-peak-scaled`):** the p values are printed in more detail. With ties in label order, two of the four comparisons fail, one of them only just (0.0005001). With ties reversed, all four fail.

## Text corrected
- **TTX slowing (`fig6f`):** all three peak windows, the FIND (a) reading and the omitted means are now given. The summary says slowing across signals is not established here.
- **Temperature (`fig4c`):** the "common rising line" sentence is gone. The text now gives r2 above 0.6 in 15 of 22 signals at 36 C, but only 6 of 22 at 33 C.
- **Signal lifetimes (`fig7f`):** "gone" is withdrawn, and the other 45 missing days are explained.
- **Wrong reason in four claims:** the deviations no longer say the paper prints no map for Figures 3A and 7C, and the README statement is corrected.
- **Smaller points:** I also corrected items 7 to 12 of the report, including finding 10.

Round 2 is recorded for all 53 claims, with the verifier's reasons and my responses. I also corrected my round 1 response on `fig1f`, which had the omission the verifier pointed out.

## Not done
- **No new reader questions:** the verifier found no new misreading of the paper, and the Figure 3A point is already in `questions/tovar-2018.yaml`.
- **No review of critical findings:** none is rated critical.
- **Still undecided:** `fig4c` and `fig6f` cannot be settled as tests of the paper until its authors say which electrodes they fitted. The record already asks them.

The changed files are the attempt record and, in `entries/tovar-2018/`, the notebook, `README.md` and `entry.yaml`. Untracked sandbox placeholders such as `.bashrc` are in the working tree and should not be committed.
