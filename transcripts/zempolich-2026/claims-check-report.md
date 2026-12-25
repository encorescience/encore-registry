**Checker:** `claims/zempolich-2026.yaml: 59 claims, 59 quotes, 46 statistical values, 0 problems`, run again after the edits.

I read the main text, Methods and all legends. I also viewed the main figures and most of the Extended Data figures as images; Extended Data Figures 1, 3, 6 and 10 I checked from their legends only. The recorded statistics, expected values and sources match the paper. Every main finding has a claim, and none comes from another source.

**Changes**
- **Header:**
  - +/- is read as a standard deviation only for values in parentheses, as the Methods say.
  - I added a slip in the paper: the M2 "N = 9" is called subjects, but Extended Data Figure 11a shows nine recordings from eight mice.
- **`fig2j-within-trial-correction-rates`:**
  - The statement now says "within about 70 ms", the paper's wording.
  - I added a reading in which 70 ms limits which turn-arounds count, since that can change the 58%.
  - The reasons for the tolerances are corrected.
- **`ed5c-within-trial-time-course`:** which neurons are used is now named as open, with two readings.
- **`ed7a-m2-activity-around-trial-start`:** the response windows are borrowed from the tone analyses, so they are now marked as an assumption.
- **`ed11-structure-in-single-mice`:** the 90% share is not in the paper, so it is now marked as an assumption.
- **`ed12-a1-deflections-delayed`:** it is now open whether the 75 ms undershoot shift applies to A1. The Methods state it only for M2, and it is about as large as the delay being measured.

**Still open** (recorded under `checks`)
- **`ed8-errors-spare-execution-axes`, `ed10-execution-axes-single-mice`:** the paper names no test of equivalence. Curves in its own Extended Data Figure 8j and 8l separate after trial start, so the interval-overlap reading may fail on the paper's own data.
- **`ed16ac-nonskilled-variance`:** it uses only the non-skilled recordings, and the paper names no deposit for them. I kept `with_inputs`.
- **`fig3e-m2-sustained-error-activity`, `ed7c-passive-tone-responses-gated`:** the paper gives no windows for the counts of 158 and 145, so both rest on the listed readings.

**Ready:** yes, the file is fit for an attempt (`ready: true`). No claim ids changed, and nothing was committed or pushed.
