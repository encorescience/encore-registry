**Round 2 verification: doi:10.1162/netn_a_00367 on PHYSIONET:siena-scalp-eeg 1.0.0**

I read the printed outputs, checked the record, summary and README against each other by script, and read `siena.py`. I re-ran nothing.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold the same 26 claims: 14 not reproduced, 4 partially reproduced, 8 reproduced. 19 are marked `assumed: true`. The outcomes and assumption flags agree across the record, the summary (cell 112) and the README.

**I agree with all 26 outcomes.** Each follows from its criterion under the adopted reading (model A, cluster rule i).

**Assumptions.** Each of the 19 has at least one stated assumption, and each is reasonable. The main ones are:
- **Model A:** the claims file calls it the best supported.
- **60 s smoothing of heart rate variability (HRV) power:** this is MATLAB's default.
- **Power computed after cutting the windows:** the quoted Methods sentence is in the paper.

The seven unmarked outcomes are the same under every named reading and every variant shown, so leaving them unmarked is right.

One assumption is misplaced. For figs1-short-windows-weaker, the first listed assumption is "When the readings of the criterion disagree…". Cell 79 prints that the named readings agree. The outcome rests only on the second assumption, running the model anew on each window.

**Claims file.** I found no misreading of the paper's text.

## 2. Sentences the outputs do not support

**Bearing on what a reader concludes**

1. **Cell 72 and the fig1-right-lateralization note:** "the two sides are equal (52 and 52), so the margin there comes from EEG amplitude."
   - With the EEG level removed, all 29 channels are significant in all four pairs (cells 23 and 26). Both sides are therefore full (13 × 4 = 52).
   - The equality is a ceiling effect and does not show where the margin comes from.

2. **Cell 111, the figs4b note and the matching response:** "so the outcome holds for the 2019 code only."
   - Cell 110 shows Bii reproducing the claim under rule (i) when the far window starts 1 h before onset, with both event counts (3 and 4 pairs).
   - It is true only for the adopted far window. The summary's "in most combinations" is correct.

3. **Cell 112:** "Its direction shows in some channels (at most 16 of 29 for a pair) only when 2 s EEG band power is combined with HRV power smoothed over 30 s or less."
   - **README:** "Heart-to-brain differences from LF appear, at a few channels, only with 2 s EEG power and lightly smoothed HRV power."
   - Cells 23 and 35 show LF to beta higher before seizures at 2 channels in Bi and 6 in Bii, both with default smoothing. "Only" holds for model A, or for delta, theta and alpha.
   - The README's "a few channels" also understates 16 of 29 for alpha.

4. **README:** "The outcomes marked as resting on an assumption change with the version of the model or with how the power series are computed."
   - This is false for two of the 19.
   - fig1-right-lateralization is reproduced under every model and power variant (cell 71). It rests on the choice of maps.
   - figs1-short-windows-weaker is partial under every model and power variant shown (cell 79). It changes only when parts of the 10-min estimates are used.

5. **Cell 112:** "The effect comes mainly from the heartbeat term of the model, which all channels share, and not from EEG amplitude."
   - This is too strong. Cell 27 itself says amplitude "adds to the effect" in delta (p 3.7e-5 with the level, 5.6e-4 without, cell 26).
   - "Not from EEG amplitude alone", as in the fig1-bth-hf-central note, is supported.

**Incomplete or minor**

6. **Cell 112 and README, whole-recording power:** both list the Figure 3 changes but omit that fig1-bth-hf-central would become reproduced (cell 53). The claim's own note does say so.
7. **Cell 11:** "The EEG surge and the rise in heart rate come within a minute of the listed onset in 45 of 47 seizures." Cell 10 counts only the EEG doubling. No such count is printed for heart rate.
8. **Cell 112, "the filter settings in the headers were not applied to the signals", and finding 8:** cell 18 tests three of the 41 recordings, but both statements are general.
9. **Finding 9:** "at least 48% of the intervals of the best lead need correction." The value is 48% for the lead chosen by total score (lead 2). Lead 1 has 34% corrected but more misshapen beats (cell 20). "At least" should go.

All other numbers in the result cells, summary, README and notes match the outputs.

**My round-1 reasons in the record.** They are stated faithfully, shortened, with my numbers unchanged. Three small points:
- The Problem 1 text "These negatives should be described as dependent…" is attached to fig3-hf-theta-recovery, which is a reproduced outcome. My specific point there was that it becomes not reproduced or partial at 10 s.
- For fig1-htb-lf-beta-regions, my specific point (partial at 15 s only) is left out.
- "Those two checks stay open" omits two other items I could not check: the disagreement rule in `docs/protocol.md` and the images of Figures 1 to 3.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. HRV smoothing | Resolved. Wigner-Ville EEG variants at 30 to 5 s were added, and the dependence is stated. |
| 2. Models A and B disagree | Resolved, apart from the figs4b wording (item 2 above). |
| 3. EEG amplitude | Resolved by the test in cell 26, apart from the wording in items 1 and 5. |
| 4. Weak support for recovery | Resolved. Cell 100 says "weak evidence" and that there is no drop to recover from. |
| 5. Seizure set | Disclosed, with variants. It cannot be resolved without the paper's list. |
| 6. Seizures treated as independent | Disclosed. The one-value-per-subject variant changes no Figure 1 outcome. |
| 7. One-sample slip | Resolved, from reading the code. |
| 8. Lag window | Resolved as far as possible. The old length is a variant and changes no outcome. MATLAB's behaviour is unconfirmed. |
| 9. 20 s timing | Resolved. The shifted variant changes only fig3-theta-hf-time-course, in four of six combinations, and this is stated. |

The ECG traces I asked for are shown (cell 8). The beats are mostly well placed, with doubtful stretches during artifact bursts.

**What remains that bears on a conclusion**
- The wording in items 1 to 5. None changes an outcome.
- The whole-recording variant changes five outcomes: fig1-bth-hf-central and four Figure 3 claims. Its smoothing window (12 min for a 2 h recording) reaches across the seizure, so it mixes the periods being compared. Cell 21 says this, but the summary and README do not.
- The model version, the power settings and the 38 seizures can be settled only by the authors.

## 4. Critical findings

**No finding is rated `critical`.** The record has 15 findings: one `major`, eight `minor` and six about the paper with no severity. None gives `versions` or `fixed_in`.

I agree that none should be critical:
- **Finding 1 (PN14-3 start, `major`):** cell 12 shows what it states. The EDF header contradicts the list and agrees with the listed end time, so the files do reveal the error. `major` is right.
- **Finding 3 (PN10's ten channels, `minor`):** cell 14 shows the common signal. The seizure list leaves these channels out, and the shared signal is evident from the values. `minor` is acceptable.
- **The other `minor` ratings** are appropriate. Each names a cell that exists and shows the problem, with the wording limits in items 8 and 9.
