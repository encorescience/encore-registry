**Verifier report, round 2: moriguchi-2018-01**

**1. Outcomes**

The claims file has 17 claims and the attempt record has 17 outcomes: 12 reproduced and 5 blocked. I agree with all 17.

- **The six pressure claims (fig1 PP ×3, fig2 PTI ×3):** I agree they are reproduced. In all nine rows (three versions of the data × three contact readings) post is below pre, with t-test P at most 0.0032, 0.008, 0.00028, 0.021, 0.0093 and 0.04 respectively. Both means are within tolerance in every row (cells 15, 18, 21, 24, 27, 30). They do not depend on the data cleaning.
- **fig12-midfoot-unchanged:** I agree it is reproduced. No row reaches P < 0.05 by the t-test or the O5 variant; the lowest are 0.06 and 0.057 (cell 33).
- **table1-rom-unchanged:** I agree it is reproduced (cell 36). The P-values (0.61 and 0.79) still differ from the paper's 0.49 and 0.68, and the record says so.
- **table2-gait-parameters-unchanged (`assumed: true`):** I agree it is reproduced. The assumption is stated, and I find it reasonable: the Summary sheet gives exactly Table 2's stance and swing P-values (0.21 and 0.07, cell 39).
  - The support the record takes from stance and swing computed from the P-file events, as deposited or with only the duplicates dropped (P 0.36 to 0.98), comes from data that include subject 016's inconsistent pre-ES walks. That subject has the largest differences from the Summary sheet (0.088 s stance, 0.185 s swing), and those rows are strongly non-normal (Shapiro P from 0.00077 down to 1.2e-06).
  - On the cleanest data the event-based stance time does shorten (P = 0.023). So the outcome rests wholly on the Summary-sheet assumption.
  - The record also leaves out that the Summary sheet's own stance values for the same 17 subjects give Wilcoxon P = 0.045 (cell 39). It reports only the t-test P of 0.081.
- **fig3-hsff-up-ff-down and fig3-forefoot-contact-decrease:** I agree they are reproduced. Both hold under the complete-contacts reading in all three versions of the data (cells 42, 45).
- **fig3-rearfoot-contact-decrease:** I agree it is reproduced. With only the 007/009 copies dropped, complete contacts give P = 0.029 (cell 48). As deposited, the t-test P is 0.15 to 0.44, which would make it partially reproduced.
  - This outcome rests on counting the 007/009 recording once. Cell 49 and the record's deviations say so, but the outcome is not marked `assumed: true`. It should be. The assumption itself is reasonable, given finding 1.
- **The five EMG claims:** I agree they are blocked (data_missing). There is no heel-strike signal or MVC recording (cell 8), and the evidence that the clocks differ (cell 9: R = 0.021; GM weaker inside the contacts than overall in 26 of 72 walks) is now sound.

**2. Text against the outputs**

Nearly every number in the "**Result:" cells, the Summary, the README and the record's notes matches the outputs. Exceptions:

- **Cell 54 (Summary):** "in ten walks the total-surface peak pressures match no area's peak". Cell 7 shows nine walks at 0.00 and P_019_pre1 at 0.29, which is 2 of 7 contacts. Finding 3 states this correctly.
- **Finding 1:** "(only an area label differs)" for P_007_post2 against P_009_pre2. Cell 5 shows the bytes differ and the tables match, but no output shows what differs.
- **Cell 54 and finding 6:** "saturate near 3.34". Cell 10 shows only the fraction of samples at or above 3.3, and cell 3 the maximum of 3.343. No output shows a plateau or pile-up at one value, so the word "saturate" is an inference.
- **Table 2 note and cell 40:** both say the event-based values "follow the Summary sheet's values". Swing time before ES has r = 0.457 (cell 39). Cell 40 prints this; the record's note gives only the stance r values.

The README's "three more pairs of walks share most of their tables" is true, but it omits the 005/006 pair that shares a forefoot table.

On how my round-1 reasons are recorded: the `verifications` entries reproduce them faithfully, mostly in my wording with "≤" written out, and attribute them correctly. Two parts of my round-1 Problem 2 are not recorded:
- "all contacts" is an extra reading beyond O2's two;
- O1 reading (b) cannot be run.

Neither affects a conclusion.

**3. Round-1 points**

All six are resolved:

- **B1:** the duplicates-only reading has been added (cells 13, 48), and the per-file match fractions are printed (cell 7: 150 unflagged files, minimum 0.75).
- **B2:** the O5 variant is now applied in every table.
- **B3:** the lag scan now takes the best lag within half a stride as a phase, and the "within 0.1 s" statement is withdrawn (cell 9).
- **B4:** GM onset during TA activity is run on the EMG alone (cells 51–52).
- **B5:** stance and swing are computed from the P-file events (cell 39).
- **B6:** the xlsx has one sheet and the same values as the txt (cell 8).

All the items under C in my round-1 report are now addressed.

What remains that bears on a conclusion:

- **fig3-rearfoot-contact-decrease** depends on dropping the 007/009 duplicate walks and should carry `assumed: true`.
- **table2-gait-parameters-unchanged** depends only on the Summary-sheet assumption. On the cleanest event data stance time shortens, and the support from the deposited and duplicates-only event data leans on subject 016's inconsistent walks.

No misreading of the paper by the claims file found.

**4. Critical findings**

Two findings are rated critical. Neither gives `versions` or `fixed_in`; only version 1.0.0 exists.

- **Finding 1 (007 post-ES = 009 pre-ES).** Cell 5 (`finding-duplicate-subjects`) shows it: post1, post3 and post4 are byte-identical to pre1, pre3 and pre4 (the hashes in cell 1 match too), and all four pairs have identical tables. The "only an label differs" detail is not shown. `critical` is right: one recording is filed under two subjects, nothing in the files says which subject it belongs to, and taking the data as given changes fig3-rearfoot from reproduced to partially reproduced (cell 48).
- **Finding 2 (other shared tables).** Cell 6 (`finding-duplicate-walks`) shows exactly the stated pairs:
  - 015 pre2/pre3, 016 pre1/pre2 and 019 post1/pre1 share their rear, mid and total tables and differ in the forefoot;
  - 005 post2 and 006 post2 share only the forefoot table.

  `critical` is right. These are recordings deposited twice, including one shared between a pre-ES and a post-ES walk (a wrong condition label) and one table shared across two subjects. They can be seen only by comparing files. The outputs do not isolate what this finding alone does to an outcome, because the cleaned reading combines it with finding 3, but the rating does not require that.
