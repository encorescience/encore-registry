I've worked through every point in the round-2 report. No outcome changed, I proposed no change, and so no third round is needed.

**Outcomes.** The verifier agreed with all 36. Two outcomes are newly tied to a choice of test statistic:
- **fig1e-distance-changes** is now marked `assumed: true`, since it rests on the difference of medians. With means it would be not reproduced.
- **fig1e-sine-proportion** holds only with means, which its criterion allows ("under one reading"), so I did not mark it assumed.

The deviations, the notebook 01 conclusion and Summary, and the README now say that no single statistic makes fig1e-distance-changes, fig1e-sine-proportion and extfig1g-control-years all hold.

**Corrections, all checked against the new outputs:**
- **Notebook 01:** the position range is now 2.1 to 42.8, and the speed criterion admits 2.0% (LC21) to 13.8% (LPLC2) of a type's frames.
- **Notebook 02:** test frames are now given as 2.6 to 4.8 min per LC type, in the header, the Summary and the fig1f deviation. The LC13 sentence now says it contributes to sine song under reading a only, and the LC13 part fails either way.
- **Notebook 03:** the conclusion now counts 12 pairs, not six.
- **Attempt record:**
  - The numpy and Keras evaluations differ by at most 4.1e-6.
  - The song-label finding now gives about 2 labels per frame, about 11.8 times the track duration, and notes the 0.98 to 0.998 agreement comes from one session.
  - The angular-jump finding now gives sessions with a frame above 90°/bin, and the smallest per-session maximum, 832 deg/s.
  - The round-1 note now says my own re-run was cut off in notebook 04, and the copies the verifier saw came from a later complete run.
  - The verifier's "Not attempted in any notebook" is restored to its round-1 extfig8a reason.
- **README and entry.yaml:** run times now come from the two complete runs.

**Outputs added:** notebook 01 cell 11 prints the number of distinct subject description texts (1 over 36 files), which backs the "same text in every file" statement. Notebook 02 cell 3 prints the test minutes for every type.

**Record and questions:** round 2 is recorded under `verifications`, with each claim's reason and my response. `findings` is empty because no finding is rated critical, and the verifier would keep all current ratings. I added a question to `questions/cowley-2024.yaml` asking whether the claims that use the open test statistic (shared detail T) should be judged under one reading together. The fig3a reading-b question stays open.

**Re-run:** `python tools/entry.py all entries/cowley-2024` ran twice, the second time because I edited the README after the first. The final run passed: notebook 01 341 s, 02 3,100 s, 03 1,933 s, 04 716 s. Every number the conclusions use is unchanged. `check` reports 0 errors, and `run` now reuses the stamped copies.

**Not done:** retraining the networks on a new split for fig1f (reading S b). It means training the 1-to-1 network with knockout, which this revision could not fit in its time. The verifier also judged the not-reproduced outcome sound without it. Nothing is committed.
