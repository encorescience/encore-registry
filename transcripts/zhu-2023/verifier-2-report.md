**Verifier report, round 2: Zhu et al. 2023 on DANDI:000572 (0.230826.0140)**

Cell indices below refer to the re-executed notebook (74 cells), so they differ from round 1. The claims file has 42 claims. The attempt record gives 42 outcomes: 8 reproduced, 3 partially_reproduced, 7 not_reproduced and 24 blocked. The README and the Summary match these counts. I found no place where the claims file misreads the paper.

**1. Outcomes**

| Claim | Record | Agree? | Assumption (`assumed`) |
|---|---|---|---|
| methods-recording-yield | reproduced | Yes (cell 20) | One penetration per shank. Stated and reasonable. |
| methods-expert-performance | reproduced | Yes (cell 23) | none |
| 8 anatomy claims, ed6g, ed2-mouselight | blocked | Yes | none. The reason for not running the MouseLight query is sound. |
| ed2ei-functional-alm-input | partially_reproduced | Yes, under region reading b (cell 71) | Stated. The outcome depends on the region reading: under reading a every test holds, so only the median ordering, which is shown only in a figure, would stand between it and reproduced. One mouse of two. |
| fig2e-selective-counts | partially_reproduced | Yes (cell 26) | none |
| ed4c-preference-counts | not_reproduced | Yes (cell 29) | The intermingling part rests on regions by site, but the record has no `assumed: true`, although the response says it is now marked. The outcome is decided by the counts either way. |
| fig2e-selectivity-dynamics | reproduced | Yes, with reservations (cell 32) | It holds only under T b. Under T a with the claim's seed all three parts fail, and part 2 fails in 4 of 5 seeds. Part 3 rests on the site assumption, the margin is 0.068 against 0.059 with no test, and it fails under seed +4000. The `seed_sensitive` and `assumed` flags are appropriate. |
| fig2e-response-collapse | reproduced | Yes (cell 35) | Lobules by site, reasonable. |
| ed4fg-ramping | reproduced | Yes (cell 38) | none |
| ed5, fig4/ed8 (8 claims), fig6 (3 claims), fig3e, ed7d | blocked | Yes | none |
| ed6a-fraction-conjunction, fig3c-selectivity-conjunction | not_reproduced | Yes (cells 41, 44) | Both fail under every region reading, so the assumption does not decide them. |
| fig5c-cerebellar-selectivity-abolished | not_reproduced | Yes (cell 68) | Stated. The outcome does not rest only on the power-class choice: with a held-out control (preference c) the criterion fails under all 36 readings, and n is at most 65 against 88. |
| methods-purkinje-count | reproduced | Partly | The count 249 is reproduced. The region split (104/74/71) matches only under reading b, and reading b was chosen because it matches, so the split is not a test. The record says so. I would rate the claim partially_reproduced, or mark the region part as untested. |
| fig7b-ss-selectivity | partially_reproduced | Yes, under reading b (cell 50) | Under region reading a with E b, both tests hold (reproduced). Under seeds +1000 and +2000 the correct-trial test fails too. |
| fig7b-cs-no-selectivity | not_reproduced | Yes, under the adopted reading (cell 53) | Fragile: it rests on 8 cells and 0.20 Hz, and with E b, T b or region reading a no test is significant. |
| ed9b-few-cs-selective | not_reproduced | Yes (cell 56) | none |
| fig7c-six-cs-types | not_reproduced | Yes (cell 59) | none |
| fig7c-cs-correct-error-same | reproduced | Yes, but weak (cell 62) | The six types are imposed, one type holds a single cell, and the outcome is seed-sensitive. |
| fig7d-cs-types-not-localized | reproduced | Yes (cell 65) | It holds under all region readings and seeds. |

Region reading b is stated, and the Purkinje counts support it. Two points against it:
- The paper's Methods (four-spot experiment) and the Fig. 4a legend call the 4.1/0.5 mm spot "lobule VII (a conjunction region)", which supports reading a for the vermis site.
- `site_lobule` labels the 2.5/3.0 site "Crus 1" (used in cell 35), while reading b treats it as lateral Crus 2. This inconsistency does not change an outcome.

**2. Text against the printed outputs**

Nearly every number in the conclusions, the Summary, the README and the record's notes matches the outputs. The exceptions:

- **Cell 69:** "late-delay selectivity after delay photostimulation is 8.81 Hz against 7.71 Hz in control (P = 0.79), so it is not abolished; this holds under all five seeds." The outputs do not support "not abolished" for every seed. Under seeds +1000 to +4000 the delay-photostimulation value is not above 0 (P 0.20 to 0.54), which meets the criterion's "abolished" part. What fails in every seed is the comparison with control. The record's notes word this correctly ("the criterion fails under all five seeds").
- **README:** "It takes about 28 minutes, 13 of them streaming the files." Cell 2 prints 527 s (about 9 minutes) for loading all files.
- **Record, ed2ei deviation:** "the laser trace shows 10 pulses of 5 ms at 20 Hz ending 455 ms later (read from the trace of two trials while preparing)". No output in the notebook shows this.
- **Record, fig4a notes and other blocked claims:** "the 183 task files with photostimulation stimulate the recording site itself". 183 is the number of files whose experiment type names photostimulation (cell 4). Cell 18's same-site check covers the 161 task files that have photostimulation trials.
- **Record, findings:** the second `methods_unavailable` entry about Figure 5c is stale from round 1. Its "only the simplex, Crus and lobule VII sites, and found 39 to 63 cells" matches no current output (cell 68 gives 4 to 65). It duplicates the first entry.

My round-1 reasons are recorded in my own words, including the problems attached to each claim. Two of my qualifiers were dropped: "not_reproduced (marginal)" for ed9b and "reproduced (weak)" for fig7c-cs-correct-error-same.

**3. Round-1 points**

All ten are resolved:
- Problems 1 to 3 (fig5c power, region and selection bias): a power-class reading, a site table, region readings a/b/c and a held-out control were added.
- Problem 4: every region claim is now run by site.
- Problem 5: the duplicate cell's CS is not delay-selective, so the fraction is 13/249.
- Problem 6: the laser windows are checked against the trace's timestamps (cell 14).
- Problem 7: my direction was wrong. The impulse test in cell 32 shows the old label was 5 ms after the window's centre, not before, and the correction leaves the T a failure in place.
- Problems 8 and 9: the requested variants were run.
- Problem 10: the penetration count and the CueTime columns are now printed. That 50 files cannot be clock-checked remains, and is disclosed.

What remains and bears on a conclusion:
- **Region reading b decides three outcomes.** fig7b-ss-selectivity, fig7b-cs-no-selectivity and ed2ei-functional-alm-input would be reproduced, or nearly, under reading a. Reading b was chosen to fit methods-purkinje-count, and the paper's own labelling of the 4.1/0.5 spot points to reading a.
- **methods-purkinje-count:** the region split is fitted, not tested (see section 1).
- **fig2e-selectivity-dynamics:** the "reproduced" outcome holds only under T b, and part 3 has a small, seed-sensitive margin.
- **fig5c:** 13 task files with photostimulation trials have no laser reading. Cell 13 counts 148 files, cell 18 counts 161, and cell 13 warns of an all-NaN slice. These files drop out of fig5c without being reported. This does not change the outcome, but it bears on the cell count.

**4. Critical findings**

- **Finding 1 (finding-duplicate-files):** Cell 9 shows what it states. Both pairs have identical spike times (293,938 and 317,353 spikes), identical trial start times and the same session_id. The 29 duplicated cells are printed as a fixed number in cell 20, but cell 71 confirms it (265 − 236). One recording deposited as two is the defining case, so critical is the right rating. The finding gives no `versions` or `fixed_in`.
- **Finding 2 (finding-duplicate-unit):** Cell 10 shows what it states. 99.6% of unit1SS spikes (374,845) and 98.0% of unit1CS spikes (4,138) fall within 0.5 ms of a spike of unit2, and both units are labelled DefinedPC. One unit deposited as two, with nothing in the files to show it, so critical is the right rating. The finding gives no `versions` or `fixed_in`.
