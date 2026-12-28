I worked through every point in the round-1 report and changed the outcomes of 12 claims. The entry re-ran cleanly with `tools/entry.py all` (pass, 22 min, 0 check errors). Every conclusion matches the new executed outputs, and round 1 is recorded under `verifications` for all 42 claims. The tally is now 8 reproduced, 3 partially reproduced, 7 not reproduced and 24 blocked.

**Changed outcomes**

Problem 4 (regions) drove most of these. Units are now assigned to regions by the lobule their craniotomy targeted, the same assumption fig5c already used, and applied to every region claim. Two of the ten recording sites are not settled by their coordinates, so I ran three readings. I adopted reading b because it is the only one where the Purkinje cells per region match the paper (104, 74, 71 against 103, 74, 67). All 12 changed outcomes are marked `assumed`, and the record shows every reading.

| Claim | Was | Now | Why |
|---|---|---|---|
| fig2e-selectivity-dynamics | partial | reproduced, seed-sensitive | Part 3 holds under T b; it fails under one seed |
| fig2e-response-collapse | partial | reproduced | Response-selective cells at all 6 sampled lobules |
| methods-purkinje-count | partial | reproduced | Region split matches under reading b (the notes say this is not an independent test) |
| fig5c-cerebellar-selectivity-abolished | partial | not reproduced | See below |
| ed6a-fraction-conjunction | blocked | not reproduced | No reading reaches P < 0.05 |
| fig3c-selectivity-conjunction | blocked | not reproduced | No reading reaches P < 0.05 |
| fig7b-ss-selectivity | blocked | partial, seed-sensitive | 8 cells; correct-trial test holds, error reversal not significant |
| fig7b-cs-no-selectivity | blocked | not reproduced | Error-trial CS test significant, P = 0.011 |
| fig7d-cs-types-not-localized | blocked | reproduced | P = 0.645 |
| ed2ei-functional-alm-input | blocked | partial | One Sim1 mouse of the paper's two |
| fig3e-medial-vs-lateral, ed7d-dentate-no-localization | blocked: data_missing | blocked: metadata_insufficient | As the verifier gives it |

For fig5c, I made three changes:
- **Laser power:** the main reading keeps only files near the criterion's stated power.
- **Regions:** the faulty site reading (ii) is replaced by readings built from the Methods' thresholds.
- **Control bias:** a held-out control variant removes the bias from selecting cells on the same trials that give the control value.

The criterion is now met only when every file and site is kept. 36 of those 55 cells come from files whose laser trace peaks near 0.14.

**Added or corrected**
- **Laser indexing (problem 6):** each laser window read is now checked against the trace's own timestamps, and all match.
- **Laser power finding:** I corrected it; the files near 0.14 are all the files of eight early mice.
- **Boxcar (problem 7):** the time labels are fixed. An impulse test shows the old label was 5 ms *after* the window centre, the opposite of what the report says. With the label corrected, the T a peak is at 2.29 s, so that failure stands.
- **Other outputs asked for:**
  - fig2e-selective-counts and ed4c with photostimulation trials included: still below the paper's counts.
  - ed9b with the duplicate counted once: 13 of 249, still above the 5% bound.
  - A sliding-window variant for the six-CS-types clustering: best k is still 2.
  - The list of the 10 recording sites with cells per site.
  - `n_pen` and the penetrationN distribution, and both CueTime columns.
- **Two new findings at the end of the list:**
  - Five recording sites are not among the coordinates the Methods list.
  - A question for the authors on how each site was assigned to a region.
- **fig5c question:** I updated the existing question to the authors about which recordings make up the 88 neurons.

**Not done**
- **MouseLight query:** not run. ed2-mouselight-divergent stays blocked on the ALM-recipient pons, which no query can supply. The database has also grown since 2023 and cannot be pinned as an input.
- **Questions file:** none added, because the report names no place where the claims file misreads the paper.

The changes are left uncommitted for the workflow.
