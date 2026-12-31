**Round 2 revision of `gurunandan-2020-01`**

**Outcomes:** none changed and none are proposed for change. The verifier agreed with all 32: 17 reproduced, 7 partially reproduced, 4 not reproduced and 4 blocked. It also agreed that finding 1 (`Ln_ses-02` in ds003545) is `critical`, so that rating stays. A third verification round is not needed.

**Corrected text**
- **Selection used in Experiment I (cell 16):** the notebook no longer says `marked+rule` is probably what the authors used. `rule` gives the same Figure 4A W and Figure 5 F, so the printed values cannot tell the two apart. The `fig2a-modality-differences` conclusion and notes now say this too.
- **Five selections:** the notebook and README now say these are run for the 23 laterality claims, not for every claim.
- **Missing images:** the summary now says ds003545 lacks some session 1 runs of four subjects.
- **`fig5iia-reading-speech-converge`:** the distances between points do not show convergence, but the group centroids are closer (0.104 against 0.229).
- **`fig2b-modality-differences`:** the text now notes that the printed p for reading against speech is matched as well (0.0123 against 0.012).
- **`fig5ib-comprehension-production-dissociate`, round 1 entry:** it now says the agreement recorded there was with the earlier outcome.

**Added output**
- **Critical finding (cell 9):** the cell now shows everything the finding states. It also shows that the five affected subjects would need a mean of 53.8 after training to give the printed 62.89.
- **Scanner:** every session is now checked. There are 22 Prisma sessions, two for each of 11 subjects, so "both sessions" holds. The finding now names its cell.
- **Smaller additions:** the notebook prints the `derivatives/README` text, the subjects without an Ln score, the `rule` tables for Figures 4A and 5I, and the run time.

**Question for a reader:** I added one, on the claims file's remark that the printed p for reading against speech in Experiment II follows from neither test. It affects no outcome. The two questions from round 1 are still open.

**Checks:** the entry re-ran cleanly in 22 s with 0 errors. Each tested outcome matches the notebook's output, its conclusion, the summary and the README. Round 2 is recorded for all 32 claims and the critical finding.

**Not done:** the laterality indices were not recomputed from the images, as before. One of my shell commands hung for an hour, but it changed nothing and cost no analysis.
