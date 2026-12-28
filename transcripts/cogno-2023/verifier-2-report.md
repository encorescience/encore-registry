**Verifier report, round 2: cogno-2023-01**

Notebooks are abbreviated mec, checks, pv and np. Cell numbers are 0-based indices into each notebook.

## 1. Outcomes

The claims file has 46 claims. The attempt record has 46 outcomes: 14 reproduced, 13 partially reproduced, 18 not reproduced and 1 blocked. These counts match the README and the summary table (mec 135).

**I agree with 44 of the 46 outcomes.** On six claims I disagreed in round 1 only because 7 sessions stood in for 15: fig3b, edf7b, edf7c, edf7d, edf9gh and edf6g. I now accept the author's response on all six. Every criterion that can be met at n = 7 is met, and the 7-session deviation is stated and marked `assumed: true`. Two caveats:
- **fig3b:** 84.7% only just clears the lower bound of 84.3%.
- **edf6g:** the outcome rests on the window reading. The SD readings give ρ ≈ 0.3, p < 0.001.

I now also agree with "not reproduced" for **fig3fg**. The absolute-difference reading, which the Methods also run, gives 37–41 of 200 significant (mec 91).

**I disagree with two outcomes:**
- **fig1-oscillatory-cells-calcium (recorded: reproduced; I would say partially reproduced).** The count is met only under reading b (checks 13: 97.1%). The criterion also requires the other W rows to "fall with W", and those rows were run only under reading a, on one session (mec 46). Reading a fails the count (70.7%). No single reading meets the whole criterion.
- **fig1-primary-frequency-below-0p1 (recorded: partially reproduced; I would say not reproduced, as in round 1).** The criterion's condition for reproduced fails under both readings:
  - reading a: 1 of 7 per-session maxima in range (mec 49);
  - reading b: 4 of 7, with the lowest at 0.0246 Hz, below the range (checks 13).

  The part that holds, no cell at 0.1 Hz or above, is weak evidence: the largest per-session maximum is 0.033 Hz.

**Assumptions.** Every outcome except the blocked edf12 is marked `assumed: true` and states its deviations, apart from **fig1ef-neuropixels-oscillatory-units**. That outcome has no `assumed` key, yet it rests on an assumed unit set (1,030 units against the paper's 410). It should be marked assumed.

The three main assumptions are stated and are reasonable readings, but each carries weight the record understates:
- **SNR reading.** It decides which sessions count as oscillatory (see 3b).
- **Removing each Welch window's mean.** Under this assumption, circularly shuffled data score 1.0 (see 3a).
- **The example session.** The evidence for 2019-01-29 is presented as two facts but is one: a 15.12 s bin is 1/(10 × 0.0066 Hz). And under the code reading, 2019-01-28 also gives 15.12 s (mec 20). The edf9d note that the example session is "within tolerance" is circular, since the session was picked for that value; the note should say so.

## 2. Sentences the outputs do not support

- **Record, fig2h notes:** "Methods rule with SD width 121, 97.5%, 392 s". mec 28 prints a longest ISI of 354.5 s.
- **Record, fig2g notes:** "shortest 22 to 34 s". The other readings print 24.4–34.2 s (mec 23, 25). 22.7 s appears only in the plateau variant (checks 10).
- **Record, fig4b notes:** "Without the threshold 0.961 and 0.903." These are the > 0.5 cm/s variant. Without the threshold (speed > 0) the values are 0.941 and 0.997 (mec 115), so the note contradicts its own next sentence.
- **Record, edf7h notes:** "The round-1 example 2019-01-30 gave p = 0.0009 under the main reading". No current output prints this; mec 86 covers 2019-01-29 only.
- **mec 35:** "within sessions the change … reaches 14.7 to 26.1%, above the 19.8%". 14.7% is below 19.8%; 6 of 7 sessions are above.
- **mec 18:** "420 to 501 per session, inside the paper's 207 to 520". The criterion asks for each bound within 10%. The lowest session here, 420, is twice 207. The outcome is unaffected.
- **pv 21:** "The cell counts differ from the paper's … as the MEC sessions are 7 of the paper's 10". The PaS count (7,753 against 6,851 ± 685) and the VIS count (7,846 against 6,037 ± 604) are also out of tolerance, and the number of MEC sessions cannot explain either.
- **README, and the example-session deviation in the record:** "population frequency of 0.0066 Hz are the paper's". The paper gives 0.0066 Hz for example cells (Fig. 1c,d), not for the population. It is also the same fact as the 15.12 s bin.
- **Finding 2:** "did not show a peak at zero lag". In mec 113, 60585 2019-01-29 has its best lag at 0.0 s (r = −0.41) and 60355 at −1.9 s. The cell the finding names (mec 7) shows only stream lengths, not the correlation.

Everything else in the Result conclusions, the Summary (mec 135), the README and the notes matches the printed outputs.

**Round-1 reasons.** The record gives all 46 of my round-1 reasons faithfully, near-verbatim, with symbols spelled out.

## 3. Round-1 points

**Resolved:**
- B2: example session changed.
- B4: unit counts given by shank and quality. The 469 and 410 cannot be reconstructed from the files.
- B6: the missing readings were run, except the point in 1 above.
- B7: the n = 7 floors are stated.
- B8: edf8bc and edf9b were run.
- B9: the PI difference is taken as absolute.
- B10: forwarded to the questions file.
- B11–B15: accepted as stated.
- edf12: its reason is now given.

**Remaining, and bearing on conclusions:**

a. **B1, the oscillation score.** The per-bin results and the cross-correlation variants are now shown (checks 8), and none is bimodal. Still unanswered: circularly shuffled matrices of the example score 1.0 under every seed and both readings (mec 52). So the implemented score does not show that it rejects data whose cross-cell timing has been destroyed. Every claim on the oscillatory sessions rests on the 7-session classification it produces.

b. **B3, the SNR selection decides the oscillatory set.** Dropping the cells with no noise point gives 11 or 10 sessions (checks 4):
   - they include 2 sessions of 59914 and 4 of 60355;
   - they lose 60585 2019-01-29 and 2019-01-30.

   No downstream claim was run on that set. 60585 2019-01-30 is fragile in particular: 0.82 under the Methods reading, 0 under the code reading, and 0 with those cells dropped.

c. **B5, plateaus.** The plateau variant changes the sequence statistics sharply (checks 10): 49% of time in sequences, 54.5% of ISIs at 0 s, and 58 onsets instead of 23. But onset-in-running, fig4b (immobility median), fig4c and edf2f were not rerun on those sequences. The "not reproduced" for onset-in-running rests on 15 onsets.

d. **fig1-oscillatory-cells-calcium:** the W rows under reading b (see 1).

## 4. Critical findings

No finding in the attempt record is rated `critical`, and I see none that should be.
- Finding 3 (Neuropixels unit counts, `major`) is borne out by np 4 and fits `major`.
- Finding 2 (tracking clock, `minor`) is a fair rating, but its named cell (mec 7) does not show the correlation it states; that is in mec 113.
