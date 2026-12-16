**Verifier report, round 2: rizza-2021-01**

### 1. Outcomes and assumptions

The claims file has 25 claims and the attempt record has 25 outcomes: 12 tested and 13 blocked.

| Claim | Record | Agree? |
|---|---|---|
| passive-properties | not_reproduced | Yes. Only Rin is within tolerance (1.211 GΩ), and only with the two leaky cells included (cell 22). |
| spike-shape | reproduced | Yes (cell 28). |
| supp-table45-features | partially_reproduced | Yes. At most 6 of 9 values under one reading (cell 42). |
| spontaneous-firing | partially_reproduced | Yes (cell 31). |
| fig2b-isi-peak | not_reproduced | Yes (cell 34). |
| fig2c-no-amplitude-threshold-correlation | reproduced | Yes, but fragile: under (a) Pearson p = 0.065 and Spearman p = 0.037 (cell 37). |
| fig3a-sag-rebound | reproduced | Yes (cell 45). |
| fig3b-sag-delay-isi | partially_reproduced | Yes (cell 48). |
| fig3d-fi-slope | not_reproduced | Yes (cell 51). |
| fig3d-pause-increases | reproduced | Yes (cell 54). |
| fig4-epsc-facilitation-depression | partially_reproduced | Yes. It holds most cleanly under w2 with base (b): all means ≥ 1.37 at 200 Hz, and only the ranking fails. It still holds under the 3 SD variant with base (b) (cell 58). |
| fig6b-burst-delay | not_reproduced, `assumed: true` | Yes, but weak: one sweep from a degraded recording (cells 19, 62). |
| fig6a-burst-frequency-increase | blocked, data_missing | Yes. |
| 5 model claims | blocked, data_missing | Yes. |
| 7 `elsewhere` claims | blocked, other | Yes. The reason given (the registry check) is stated. |

**Assumptions.**
- fig6b is the only outcome marked `assumed: true`. The −30 mV threshold is stated, and it is reasonable: −20 mV finds no spike, and detection by rate of rise gives the same delays (11.7, 20, 20 ms).
- spontaneous-firing and fig2b-isi-peak also rest on an assumption that is not flagged: that the 9 firing gap-free cells are the paper's 9. The record itself says this is doubtful. It is stated as a deviation and is reasonable, but both outcomes should carry `assumed: true`.

**Correction to my round 1.** I said the claims file misreads Fig. 6B by averaging over cells. The same legend ends "Data in B and D are reported as mean ± SEM (n = 4)" (paper text, Fig. 6 legend). So the criterion's averaging over cells is supported, and I withdraw the point. The record's note on fig6b ("this is asked of a reader") rests on that point. I found no other place where the claims file misreads the paper.

### 2. Sentences the outputs do not support

**Cell 60 (the fig4 conclusion, repeated in the record's notes):**
- "the floor holds under base (b)". Under w1 with base (b), the 200 Hz mean normalized amplitudes reach −27.54, and the last pulse is −16.87 (cell 58). The floor passes only because the SEM is inflated by Subject06's negative first EPSC (−0.3 pA).
- "the means are set by trains whose first EPSC is at noise level (Subject08 …; Subject15 …; Subject14 …)". This leaves out Subject06 at 200 Hz. Its first EPSC is −1.7 pA (w1a) and −0.3 pA (w1b), and 11.1 and 5.6 pA under w2, which is ≤ 2 SD of the noise. That train produces the negative means.
- "at 200 Hz window w1 gives each response to the next stimulus". This is not true for Subject08, whose latency is 3.54 ms, less than the 5 ms interval.

**Attempt record:**
- fig4 notes: under the 3 SD rule, "facilitation fails at 200 Hz under base (a), which would make the claim not reproduced". Cell 58 shows the 3 SD variant still gives partially reproduced under w1 and w2 with base (b).
- fig4 reply to my round 1: "Subject06, measured correctly, holds EPSCs of 25 to 60 pA". That is true only of the 100 Hz train; the 200 Hz train is at noise level, as above (cell 58).
- spike-shape notes: "The −20 mV rule misses no spike". Cell 26 shows 233 spikes at −30 mV against 232 at −20 mV in Subject03-B, and 2 spikes found by rate of rise that peak below −20 mV. The miss is 1–2 of 2256: negligible, but not none. The README's "(none in the cells used)" has the same problem.

**Cell 23 (passive) and the record's passive notes:** the 30 ms charge variant ("Cm 17.86 pF … 6.11 pF without the two leaky cells, outside 6.2 to 7.2") averages in two negative capacitances: Subject01 −3.30 pF and Subject16 −0.77 pF (cell 22). That variant is not a valid measurement, though the outcome does not depend on it.

**README:** "about four minutes" for the run; cell 69 prints 2.5 min. This is minor.

Every other "**Result:**" sentence, the Summary, and the rest of the README and record notes match the printed outputs.

**My round-1 reasons in the record.** The `verifications.results` reasons restate my round-1 points accurately and in substance in my words. That includes the fig6b point I now withdraw.

### 3. Round-1 points

**Resolved:**
- (2) stim_times: the synthetic test now finds onsets 0 samples off, and the first EPSC is 92.0 against a true 92.9 pA (cell 57).
- (3) second_peaks.
- (4) the 7-cell variant is labelled as not counting.
- (5) the fig6b threshold, checked by rate of rise.
- (6) passive: fits and telegraph fields are shown.
- (7) spike counts at −20 mV, −30 mV and by rate of rise.
- (8) eFEL version and its reasons for missing values.
- (9) gap-free holding command, as far as the files allow.
- (10) supp-table45 counted per reading.
- (11) Subject14's trains: the first-train variant changes no verdict.
- Section C: the descriptor is printed whole, and the ModelDB 2018019 file list is read in cell 68.

**Partly resolved:**
- (1) fig4. The 3 SD variant was added, and the claim of "strong" facilitation is withdrawn. Subject06's 200 Hz train is still in the main set, with a noise-level or negative first EPSC. Under w1 with base (b) it makes the floor pass spuriously. This changes no outcome, but the floor conclusion should rest on w2.

**What remains that bears on a conclusion:**
- fig4: the floor and facilitation verdicts under w1 depend on noise-level and negative denominators. Only the w2 base-(b) reading is clean.
- fig6b: the outcome rests on one sweep of a degraded cell. The paper's n = 4 averaging means this attempt cannot match its design.
- spontaneous-firing and fig2b-isi-peak: both depend on the unflagged choice of cells described in section 1.

### 4. Critical findings

No finding in the attempt record is rated `critical`, and I agree none should be:
- The Subject06 file named 100 Hz is shown to hold 200 Hz by its own protocol field and its artefact spacing (cell 13).
- Subject08's folder date mismatch is visible in the file headers (cell 16) and affects no analysis.
- Subject04's degraded spikes are evident from the values (cell 19).

One rating I would change: Subject13's pA label on voltage recordings (finding 1) should be `minor`, not `major`. It is a wrong unit label that the values make evident (cell 4). Dropping that cell still leaves the paper's gap-free and CC step counts (9 and 5, cell 20), so no analysis is blocked.
