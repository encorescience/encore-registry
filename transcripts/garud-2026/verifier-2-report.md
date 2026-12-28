**Round 2 verifier report: garud-2026-02 (Garud & Morris 2026, DANDI:001552 0.250828.1728)**

The claims file has 18 claims, and the attempt record has 18 outcomes: 3 reproduced, 2 partially reproduced, 12 blocked as not_runnable and 1 blocked as methods_underspecified.

## 1. Outcomes and assumptions

| Claim | Record | Agree? |
|---|---|---|
| floeder-subjects-sessions | reproduced | Yes. Cell 22: 18 mice, 16 to 24 sessions each, every count in 14.4 to 26.4, both classes in every mouse. |
| fig4a-lick-short-above-long | reproduced | Yes. Cell 25: 2.393 vs 1.600 licks/s, t(17) = 4.15, p = 0.00067 / 0.00068. |
| fig4b-long-iti-dip-below-baseline | partially_reproduced | Yes, under the claims file's reading of baseline as ΔF/F of zero. Cell 28: 18/18 mice below zero in all 8 readings. Cell 29: the short-ITI last bin is −0.0056 to −0.0067 in all 4 readings. See §3 for the caveat. |
| fig4d-dip-deepens-with-training | partially_reproduced | Yes, as in round 1. Cell 34: slope < 0 in 16/16 readings, p < 0.05 in 8, none at p < 0.001, r out of tolerance wherever p < 0.05. The outcome comes from 8 of 16 readings; under aaa p = 0.64. The criterion allows a result under one reading. |
| fig4c-lick-rate-rises-with-training | reproduced | Yes. Cell 40: p = 1.2e-5, r_pooled 0.648. |
| 12 Krausz claims | blocked, not_runnable | Agree it is blocked. Cell 43: file list 200, download 403 with `cf-mitigated: challenge`. In round 1 I gave the reason as "other". The author's protocol-based not_runnable is reasonable; I cannot check docs/protocol.md, and the label does not bear on a conclusion. |
| figs2-no-velocity-coupling-without-goal | blocked, methods_underspecified | Yes. |

- **Assumptions:** no outcome carries `assumed: true`. The `assumed` on fig4d was removed, correctly. The fig4b rule "if the readings differ, adopt one as an assumption" is not triggered, because all 8 readings agree on both parts.
- **Claims-file reading (report only):** fig4b and fig4d read "baseline" as ΔF/F of zero. Both ΔF/F formulas reference the whole session, so zero is the session mean and not a physiological baseline. Cell 31 shows the consequence:
  - The long-ITI part is close to guaranteed to pass, because the session outside the trial windows averages −0.0043.
  - The short-ITI "unresolved response" test (last bin > 0) is close to guaranteed to fail.
  - This is not a misquote of the paper, which never defines baseline, but the reading decides fig4b's outcome. The author has rightly referred it to a reader.

## 2. Text against the printed outputs

Nearly every sentence checks against cells 3–43. These do not, or not fully:

- **Cell 44 (Summary), README and finding 1 on the 1000× time base.** Summary and README say "The photometry time base of the FP mice is 1000 times too fast". Cells 4 and 13 show this in 64 of the 144 FP files; 80 FP files store 130 Hz. Finding 3 states it correctly.
- **Cell 44 (Summary), on the variants.** It says "the dLight-ramp2 mice alone, and a trial-level model, come closer to the paper's values". The trial-level model is closer on p only. Its r is −0.03 to −0.06 (cell 37), further from −0.29 than the session-level r of −0.11 to −0.15.
- **Cell 32, attempt record fig4b notes, README.** They say "the dip below zero … is thus largely set by the normalisation" and that the measure "does not differ from the session's mean outside the trial windows (p = 0.30)". The comparison is partly circular: in long sessions the "outside" region (cell 31, `window_means`) contains the late ITI it is compared with. The cell 31 trace also shows a real fall, from +0.0024 at 7 s to −0.0052 at 50 s after reward. That the level of zero is set by normalisation is supported; "largely set" understates the within-ITI fall the outputs show.
- **README, finding 1 and cell 5, on ttl1.** They say "ttl1 rises once at the behaviour start". No printed output shows this; `ttl1_edge` is stored but never printed. The ttl2 part is shown (cell 6: pulses of 8.00 s, every cue matched).
- **Attempt record, fig4b response on the 60 sessions.** It says "57 have a positive response at the cue, the other 7 have small peaks". That is two different subsets: 3 sessions are not positive at the cue, and 7 peak at a shift other than 8 (cell 11). Cell 10 words it correctly ("the 7 that peak elsewhere").
- **Statements I could not trace to any printed output:**
  - Finding 1's "rates up to 0.16% apart" can only be derived from cells 4, 13 and 14 together.
  - The fig4a deviation's "codes 1 and 3 … in two sessions only": cell 4 gives 38 events but no per-session count.
  - The fig4b notes' "Under reading aaa 5 … sessions have no bin": the same holds under baa (cell 28).

**My round-1 reasons in the attempt record:** they are faithful, close paraphrases. My point 7 (the FP-only fit that did not converge) appears only in the author's response, not in my reason. That is acceptable.

## 3. Round-1 points

**Resolved:**
- **Point 2 (blocks, not alternation):** now in the notes and a paper finding, which adds the confound with session number. Cell 19.
- **Point 3 (ramp2-only fit):** shown under all readings (cell 37), and asked in the methods_unavailable finding.
- **Point 4 (light-off samples):** cell 7 counts 7 sessions. Cells 31 and 37 recompute fig4b and fig4d without them; no change.
- **Point 5 (60 sessions not peaking at 0 or +9 s):** cell 11 lists them. 57 respond at the cue, and their residuals are 1.9 to 3.4 ms. The +8 s peak with a dip at +9 is not explained, but it does not bear on the late-ITI measures.
- **Point 6 (F4 shared start time):** cell 20 prints the dates, and the fit without F4 is shown.
- **Point 7 (non-converged fit):** refitted with lbfgs, p = 0.81.
- **"Could not check" items:** all were addressed.

**Remaining, bearing on conclusions:**
1. **fig4b:** the outcome depends on reading baseline as the session-mean zero (point 1). The new outputs disclose this, but the "largely normalisation" conclusion rests on a partly circular test. The reader question is still open.
2. **fig4d:** "partially reproduced" rests on 8 of 16 readings, while p = 0.64 under aaa. The trend comes only from the ramp2 mice, and session number is confounded with the condition blocks. The questions to the authors are still open.

## 4. Critical findings

**Finding 1: photometry and events on different clocks.**
- **What the outputs show:** cell 14 shows the offset (3.56 to 251.35 s, median 13.16) and the cue-response peak at 12 s on the files' own clock against 0 s aligned. Cells 6 and 9 support it (aligned clock: 298 of 358 sessions peak at 0 or +9 s; own clock: 25).
- **Gaps:** the ttl1 statement is not shown, and the 0.16% rate figure is only derivable.
- **Versions:** cell 3 shows the same blobs in 0.250828.1728 and 0.250903.1802, so the problem is in both. No `fixed_in` is given.
- **Rating:** critical is right. These are signals on different clocks, related only by undocumented TTL channels.

**Finding 2: two recordings each deposited twice.**
- **What the outputs show:** cell 15 shows identical 470 nm hashes, start times and events for F2 Day3/Day4 and F4 Day5/Day6. The date table supports the dating and the F4 off-by-one for Day6 to Day8; "up to Day9" means through Day8, since Day9 matches the cohort. "Identical photometry" is shown for the 470 nm channel only.
- **Versions:** cell 3 shows the same blobs in both versions. No `fixed_in` is given.
- **Rating:** critical is right. One recording is deposited as two, under the wrong day.

No other finding is rated critical. I would keep finding 4 (shared start time) as minor, because the duplicated start value is visible.
