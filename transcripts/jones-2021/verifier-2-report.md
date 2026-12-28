**Verifier report, round 2: jones-2021-02**

**1. Outcomes**

The claims file has 42 claims and the attempt record has 42 outcomes: 22 blocked (19 metadata_insufficient, 3 data_missing), 2 reproduced, 5 partially_reproduced and 13 not_reproduced.

- **Blocked (22):** I agree with all of them. I now also accept blocked for figs6-double-unlike-sst and sex-stratified-effects. For both, the criterion's partial outcome depends on run tests, and those come from cohort 3.
- **tables2-rest-sg-pv (not_reproduced):** I now agree. The criterion defines only "reproduced", so my round-1 "partially_reproduced" was not available. On cohort 2 the PV-Cre CA1 mean also fails (cell 48, p 0.057 and 0.056).
- **I agree with every other outcome:** fig2ef, fig3b, fig3c, swr-longer, fig3f, fig3g, fig4e, figs2cd, figs3-ca3, figs3c, figs3-dentate, tables4 and tables6.
- **The six `assumed: true` outcomes** are fig3d, fig3e, figs2a, tables2-detection, fig4d and ca3-swr-overlap.
  - Each states its assumption. Judging on cohort 2 is reasonable given cells 10 and 112. The highest-MUA CA3-pyr site follows the Methods.
  - fig3d (reproduced) and fig4d (partially_reproduced) are fragile.
    - On all mice, both come out not_reproduced (cells 27 and 51).
    - fig4d holds only with cross-session z-scoring. With own-session z-scoring nothing is left (cell 51, smallest p 0.048).
    - Both rest on cohort 2 labels and dates, which have their own problems (section 3).
  - One deviation for fig4d is stated incorrectly. It says CNO sessions are z-scored against "the most recent earlier vehicle session (Methods, 'the day before')". Cell 51 prints cohort 2 gaps from −13 to 6 days. So "earlier" means earlier by session number, and in one case (TPol) the reference session was recorded 13 days after the CNO session.

**2. Sentences the printed outputs do not support**

- **Cell 67, and the record's notes for figs3-dentate-spikes:** "DS MUA unchanged (PV p = 0.44 …)". Cell 66 prints cohort 2 `ds_mua` PV p = 0.531. The outcome does not change.
- **Cell 64, and the record's notes for figs3c:** "cohort 2: p = 0.010, a decrease" and "0.393 to 0.364 Hz". Cell 63 prints no cohort-2 CA3-rate fit under CA3 reading (a), only the all-mice tables and parts lists. Cell 64's "two of the six … under CA3 reading (a) with log reading (a)" rests on a parts list with no cohort-2 p-values printed.
- **Cell 25, and the record's notes for fig3c:** "SST p >= 0.13". Cell 24 prints 0.1276. This is trivial.
- **README:** "in 572 home cage and linear track sessions". Cell 5 shows 572 files but 571 sessions kept, because of the duplicate.
- **README, Summary (cell 126) and finding 1:** "offset … up to 1.5 s" and "lags reach 1.5 s". The lag search stops at ±1500 ms (`mua_clock(maxlag=1500)`), and cell 7's minimum and maximum sit exactly on that edge. 1.5 s is the search limit, not a measured maximum.
- **The record's finding-session-dates:** "The treatment labels alternate by session number in all cohort 2 mice with both treatments". Cell 12 lists Rain, a cohort 2 mouse with both treatments, among the mice whose labels do not alternate. Rain's labels hold by odd/even session number, but the printed check says otherwise.
- **The fig4d deviation** is covered in section 1.
- **Everything else I checked matches the printed outputs.** That covers the rest of the "Result:" cells, the Summary's counts and "same outcome under both log readings" (cell 127), the README table counts (2 + 5 + 13 + 19 + 3 = 42), and the record's notes.
- **My round-1 reasons** appear in the record in my own words, close to verbatim from my round-1 table.

**3. Round-1 points**

Resolved:
- Problem 1: run claims are blocked and rest claims are judged on cohort 2.
- Problem 2: the four CNO-only mice are excluded from the main analysis and shown as a variant.
- Problem 3: realigned variants were run for fig3b, CA3 MUA and DS MUA, and the outcomes do not change. The LFP `starting_time` is 0, so not reading it is not the cause.
- Problems 5 to 12: each is fixed, printed or explained. Problem 7 is resolved only as far as the metadata go: the files say conversion 1.0 µV. SW amplitude of about 3000 against Table S6's 357 to 416 µV is still unexplained, but no conclusion depends on it.
- Section C of my round-1 report: everything I asked to see is now printed.

Still open and bearing on conclusions:
- **Position and LFP clocks (problem 4):** not corrected and no variant run. In home cage sessions only 93 of 402 have |lag| ≤ 1 s, and the 10% to 90% range is −100 to 91 s (cell 5). This could move rest periods in every rest claim.
- **Cohort 2 dates (new):** 7 of the 21 cohort 2 mice have dates out of order. Two mice have a vehicle and a CNO session on the same date: Garrett (2C and 5V on 07-24) and Bashir (4C and 7V on 07-26) (cell 12). No variant without these 7 mice was run, although all rest outcomes, including fig3d (reproduced) and fig4d, are now judged on cohort 2. The finding is rated minor; I would rate it major.
- **Session count:** cohort 1 and 2 mice have 7 home cage sessions where the paper says 6, and no 6-session variant was run. This is minor.

**4. Critical findings**

- **Finding 1 (finding-mua-clock), cell 7:**
  - Cell 7 shows what the finding states: Bones02 lag −618 ms (r 0.399, 0.004 at lag 0); 316 sessions with a clear peak; median −121.5 ms (stated as −122); 286 sessions above 20 ms and 176 above 100 ms; median r 0.352 at the peak against 0.027 at lag 0; 22 of 170 track sessions with a clear peak.
  - The starting_time, first-spike and last-spike values are printed in cell 5, not cell 7. The 0.44 and 2.01 SD values are in cell 21.
  - "Lags reach 1.5 s" is the search edge (section 2).
  - Critical is the right rating: the signals are on different clocks and nothing in the files shows it.
  - No `versions` or `fixed_in` is given.
- **Finding 2 (finding-duplicate-session), cell 8:**
  - Cell 8 shows the two files with the same shape (3701569 × 32), the same start time and the same Vehicle label. It compares only the first 100 s of four sites, so "identical samples" goes slightly beyond cell 8. Cell 5's check, which reports one file matching another, supports it.
  - Critical is the right rating: one session is deposited as two. The impact is small (one vehicle session).
  - No `versions` or `fixed_in` is given.
