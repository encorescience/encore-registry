**Verifier report, round 2: Tuna et al. 2026 on DANDI:002092 (0.261119.2120)**

**1. Outcomes**

The claims file has 24 claims, and the attempt record has 24 outcomes covering the same IDs: 12 blocked, 8 reproduced, 3 partially reproduced and 1 not reproduced. All 12 tested outcomes are marked `assumed: true`, and each states its assumption in `deviations`.

- **The 12 behaviour and grooming claims (blocked, data_missing).** I agree. Cell 10 shows only baseline and extinction sessions, no freezing or grooming data, and FP64 in the two cohort‑1 rats only.
- **fig2gi and fig3gi (reproduced).** I agree that the criterion is met as written (cells 33 and 35). The assumptions (majority of channels; segment permutation as the claims file reads it) are stated. The calibration in cell 33 weakens what the result means. Without light, the ChR2 group‑median z is above 1.68 on 31/31 channels in laser‑off segments and on 26/31 in pre‑stimulation segments. The mCherry median is above 1.68 on 5/7 IL channels in the pre‑stimulation segments. So this null does not isolate the stimulation. The record says so in the notes and in the shuffle_esc finding.
- **fig2jl‑chr2‑higher (partially reproduced).** I agree (cell 19). The outcome is the same under all readings except "every channel".
- **fig2jl‑no‑difference‑off (reproduced).** I agree under the stated majority rule (cell 22). It is fragile: under the any‑channel and region‑average readings it becomes not reproduced. This is disclosed.
- **fig3jl (reproduced).** I agree under ART reading a (cell 29). That reading treats the blocks of one animal as independent; under reading b (animal as the repeated factor) it holds on 0/7, 0/8 and 1/16 channels. The assumption is stated. It is reasonable only because it is the claims file's reading.
- **psd‑8hz‑peak (not reproduced).** I agree under the criterion as written (cell 25: 0/31 channels).
- **fig4kl‑chr2‑higher (reproduced).** I agree under PLV reading b (cell 39).
- **fig4kl‑no‑difference‑off (reproduced).** I agree under the majority rule (cell 42). IL‑dHPC laser‑off is 49/112, and the region average gives p = 0.021. Fragile and disclosed.
- **fig5kl (reproduced).** I agree (cell 46). It is robust: it also holds under ART b with PLV b.
- **fig4ij (reproduced).** I agree (cell 50). It holds under both shuffle readings.
- **fig5ij (partially reproduced).** I agree, and the circular‑shift assumption is reasonable and now stated. One correction to the reasoning: the notebook's "ChR2 part" (cell 49, `chr2_part`) leaves out the claims file's condition "while the mCherry z does not exceed 1.68". Strictly, IL‑dHPC has 48/112 pairs meeting the full condition and 94 − 48 = 46/112 meeting the partial clause, so neither alone is a majority. 94/112 pairs are at least partial, so the median pair is partial and partially reproduced still follows. But "the ChR2 part holds … the criterion's partial clause" (cell 53, and the record's notes) describes this inexactly.
- **figs4 (partially reproduced).** I agree under reading b, PL‑dHPC only (cell 55). Using "partially" when the criterion has no partial clause is stated and reasonable.

**2. Sentences not supported by the outputs**

- **Cell 7:** "so that on the file's own clock the signals end before the first event. Read that way, no event falls inside any recording." Cell 6 contradicts this. TTFM7‑2 extinction spans −1694.3 to 440.9 s, and its bouts start at 176.2 s. The same error appears in:
  - Cell 59 (Summary): "no stimulation event falls inside any recording".
  - README: "every signal states a negative starting time that puts all events outside the recording".

  Finding 1 in the record states this correctly.
- **Cell 13:** "In every ChR2 session the 8‑Hz phase becomes consistent across trials in the first second of light and stops being so in the first second after it … in mCherry sessions it does not change". The README repeats it: "exactly while the light is on, in every ChR2 session". Cell 12 shows otherwise in the baseline session:
  - TTFM2: first second 0.40 against 0.43 before.
  - TTFM10: first second after the light 0.57 against 0.43 before.
  - TTFM11: first second after the light 0.48 against 0.42 before.
  - mCherry TTFM1: 0.54 after against 0.41 before. mCherry TTFM9: first second 0.53 against 0.36 before.

  The pattern is clear in all four ChR2 extinction sessions (45 trials) but noisy in the 5‑trial baseline sessions. For TTFM2 baseline the clock evidence is weak (light on 0.51 against 0.43).
- **Finding 1:** "no stimulation event (1 to 1960 s)". Cell 6 prints bouts from 176.2 s; no output shows an event near 1 s.
- **Statements with no supporting output** (not contradicted, but not shown):
  - Cell 9 and finding 2: the file says "Complete available source recording preserved".
  - Cell 15: the 0.99999 correlation (cell 14 prints 1.0000), "in its extinction session they do not", and the recording dates May 2024 and April 2025.
- **README:** "about 30 minutes: 5 to stream the files". Cells 3 and 58 print 6.2 min to load and 22.1 min in total.
- **Cell 53 and the fig5ij notes:** "the criterion's partial clause". See section 1.

Everything else checks against the printed numbers, including the other "**Result:**" cells (20, 23, 26, 30, 34, 36, 40, 43, 47, 51, 56), the Summary table (cell 58 against the record), the README outcome table and the record's notes.

The record's `verifications` section gives my round‑1 reasons accurately and in my own terms. Problems 9 (the mCherry clock is assumed) and 10 (a summary in the notebook) appear in no claim's reason. Problem 9 is acknowledged in cell 59; problem 10 is moot in this round.

**3. Round‑1 points**

Resolved:
- 3: figs4 is now compared per animal against its own pre‑stimulation PLV.
- 4: the circular shift is adopted as a stated assumption, and fig5ij is now partially reproduced.
- 5: the code‑rows variant is removed.
- 6: the observed value and the null now use the same estimator.
- 10: moot.
- 1: resolved as a disclosure; the readings are run and reported.

What remains that bears on a conclusion:
- **Majority rule (1).** fig2jl‑off and fig4kl‑off become not reproduced under the any‑channel and average readings. fig5ij and figs4 become reproduced under them. The adopted outcomes rest on an unconfirmed rule; this is disclosed.
- **psd‑8hz‑peak (2).** The possible misreading by the claims file (global maximum instead of local peak) is still open. Under the local‑peak reading: IL 7/7, PL 8/8, dHPC 11/16 in extinction, so reproduced. The outcome depends on it. It has been sent to a reader as a question.
- **ART independence (7).** fig3jl rests only on reading a.
- **Power null calibration (8).** It now shows the null gives z > 1.68 without stimulation in ChR2 rats, and in mCherry IL on 5/7 channels in the pre‑stimulation segments. The "reproduced" for fig2gi and fig3gi meets the criterion but is weak evidence for the claim.
- **New: fig5ij partial‑clause counting** (section 1). It does not change the outcome.
- **Problem 9 (mCherry clock).** Still assumed. Low impact.

**4. Critical findings**

No finding is rated `critical`. Findings 1 to 3 are `major`, finding 4 is `minor`, and findings 5 to 9 have no severity.

Finding 1 (signal starting time) is a clock problem, but the files make it evident. Read on the file's own clock, every event in 15 files falls outside the recording, and TTFM7‑2 extinction loses most of its trials. A user would notice, so `major` is right. Its tagged cell (cell 6) shows what the finding states.
