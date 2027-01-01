# Verifier report, round 2: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

Cell indices count from 0 in the current notebook. Counts from the files: 36 claims and 36 outcomes (8 reproduced, 13 partially reproduced, 11 not reproduced, 4 blocked).

## 1. Outcomes and assumptions

**I agree with all 36 outcomes.** This includes the three source claims blocked by `not_runnable`, where I had written "other". The record now says the data exist and the limit is one of tools and time. The protocol text is not among my materials, so I rely on the author's account of what that reason covers.

Every `assumed: true` outcome states its assumptions, and they are reasonable. These rest most heavily on them:

| Claim(s) | What decides the outcome |
|---|---|
| `corr-better-predictor-than-lag` | Refitted time constants. Under Table 1's constants the difference is not significant (stated). |
| `suppfig2-rt-faster-causality` | Raw, not log, reaction times (stated). |
| `fig3c-activity-not-predict-order-report` | Base p = 0.051, but 0.006 without the four doubtful participants (stated). |
| `suppfig7-stable-across-halves` | Fitting each half alone. The other reading gives partial (stated). |
| `suppfig4-late-cluster` | No baseline. With a baseline it would be partial. The notes say the right side "alone meets the criterion" but do not say "partial". |
| `fig4b-causality-mcda`, `-mcdv`, `fig4b-order-mcda`, `-mcdv` | TRF base settings decide partial against full (stated). |
| `fig4b-causality-mcdcorr`, `fig4b-order-mcdcorr`, `fig4b-order-mcdlag` | TRF base settings decide not reproduced against partial. **This is not stated** (see 3, point A). |

I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences against the printed outputs

Apart from the "Open for the paper's authors" lines and one sentence under `corr-better-predictor-than-lag`, the notes repeat the notebook's text word for word. Each point below on a Result therefore applies to both. The Summary and README tables match the record. Everything not listed is supported.

**Not supported, or contradicted**

1. **Cell 27, `fig2b`:** "with p far below 0.001 under every allowed reading". Cell 26 prints p = 0.002 for refitted constants with random slopes, a variant the criterion names.
2. **Record, `fig2b` and `fig2c` deviations:** "eight readings are shown". Cell 26 prints six R² values per set of time constants (four per participant, two over all 78).
3. **Cell 28, `fig2c`:** "Only R2 as 1 - SSE/SST of the mixed model, averaged over participants, is lower". Under Table 1, R² over all 78 is 0.728, just below the lower limit of 0.729.
4. **Cell 24, `table1`:** "at nearly the same likelihood … The judgments therefore do not fix these constants well".
   - Totals with wide bounds run from 5195.9 to 5217.1, against 5202.3 to 5204.8 with the base bounds.
   - Wider bounds cannot have a worse optimum, so the worse totals are failed searches. Seed 2 is 12 units worse for Jl150443 and 9 for Cc160310. Lb160367 is 6 units worse in three of five seeds.
   - Seed 2 alone supplies the "10 of 13", the 77 ms and the 80 ms.
   - Dependence on the bounds is shown. The size of the range is partly non-convergence.
5. **Cells 60 and 116:** "An earlier version of this analysis, not run here, … gave no significant interaction …, so the result depends on the cleaning", and "its task clusters were longer and its links between activity and responses differed". No output shows this. It is labelled as not run, but the conclusion drawn from it cannot be checked.
6. **Cell 99, `order-mcdlag`:** "Several other readings give small significant clusters". Some are not small: 34 sensors at penalty 1, and 28 and 23 with sequences 2 and 6 exchanged (cell 98).
7. **README:** "It takes about 52 minutes, 20 of them streaming". The notebook prints 42.5 min in all (cell 112) and 16.5 min for loading (cell 2). "About 80 GB" and "about 11 GB" are not printed.
8. **README:** "The photodiode links every trigger code to a sequence". Cell 7 covers the CJ, TOJ and V codes only. The auditory codes are inferred from their last digit, with indirect support in cell 72 (ρ 0.249 against 0.204 when exchanged).
9. **Cell 116 and finding 1:** "EOG062 follows frontal sensors as an eye channel does", and trusting the types "leaves the blinks in". See section 4.

**Incomplete in a way that matters**

10. **Cell 54, `fig3b`:** "With sequences 2 and 6 exchanged the slope is 1.88 (p = 0.041)" holds for Table 1's constants. With constants fitted to the exchange it is 1.06, p = 0.26 (cell 53).
11. **Cell 43, `fig3a`:** the result omits that without the 1 Hz high-pass the left cluster is marginal (p = 0.047) and the right is not significant (p = 0.063; cell 41).
12. **Cells 84 and 96, `mcdv`:** two sentences sit badly together.
    - They say the settings decide "between partial and full", and also that "a posterior place is not shown", which full reproduction needs.
    - By the criterion's own rule (mean position behind the centre), the base clusters just qualify, at y = −0.2 and −0.3 cm.
    - The text should say the formal rule is met but the topography is not convincing.
13. **Cell 51, `suppfig6`:** in the participant by sequence analysis, the finger cluster (1248 to 1284 ms) overlaps a task cluster at 1264 to 1312 ms (cell 50). This is not mentioned.

**My round-1 reasons** are stated faithfully in the record. Two of the author's responses overstate:
- "with a reason for each": cell 71 gives no reason for the 0 to 1000 ms span, the 78-fold test or Table 1's constants.
- For `suppfig6`, "The notes say that the early clusters come from the sequences": the notes say only that they "cannot be taken as an effect of the finger". That wording is the right one, because the balanced analysis also loses the task effect.

## 3. Round-1 points

| Round-1 problem | Status |
|---|---|
| 1. R8 artefact | Resolved. 499 of 504 directions are kept, a second solver agrees to 0.0012, and the result equals the base (cell 72). The false clusters are gone. |
| 2. Finger confound | Resolved. Counts, balanced cells and participant by sequence were added. The outcome holds under both readings. |
| 3. TRF base not stated as assumed | Resolved in the main (cell 71 and deviations), except point A below. |
| 4. Search bounds and convergence | Mostly resolved. The wording in item 4 above remains. |
| 5. Exchange of sequences 2 and 6 | Resolved. It was carried into the fit, fig3b and the TRFs, and does not recover the paper's MCD_CORR. |
| 6. Absolute response on the right | Resolved. |
| 7. Topography | Resolved, except for item 12. |
| 8. Cross-validation design | Resolved. It is stated, and a variant leaves the sequence out in everyone. |
| 9. Smaller points | Resolved: rejection window, removal per run, scoring by half, and blink doubts with variants. |
| 10. Code statement in the claims file | No change needed. Covered by finding 5. |

**What remains that bears on a conclusion**

- **A. `fig4b-causality-mcdcorr`, `fig4b-order-mcdcorr` and `fig4b-order-mcdlag`.** Their criteria give *partially reproduced* for any significant positive cluster with the wrong ρ or place. Readings that do this:
  - **CORR in CJ (cell 86):** unisensory-free responses, T2, no high-pass, and penalties 1, 100 and 10,000.
  - **CORR in TOJ (cell 101):** those, plus lags −100 to 400 ms and the test over participants.
  - **LAG in TOJ (cell 98):** lags 0 to 1000 ms, 0 to 1800 ms, zero at the trigger, T2, no high-pass, and penalties 1, 100 and 10,000.

  The base outcomes stand. The notes should say that the settings decide between "not" and "partially", as they do for MCD_A and MCD_V.
- **B. Cell 98 uses the wrong matching rule for MCD_LAG.** It asks for sensors on both sides, but the claim is one-sided and frontal. The printed "none" hides that penalty 10,000 gives ρ = 0.109, within tolerance, in 9 right sensors (p = 0.0015). That cluster lies behind the centre (y = −1.8 cm), so it would be partial, not full.
- **C. `suppfig4-late-cluster-no-behavior-link` is sensitive to a few epochs.** The CJ p-value moved from 0.047 to 0.0016 with the new rejection window, which judges only 4 epochs differently (cell 36). The outcome holds through TOJ either way, but the response says only "the numbers are those of the new run".

The wording fixes in section 2 change no outcome.

## 4. Findings rated critical

**Finding 1, EOG/ECG channel labels (`finding-channel-labels`, cell 11). Partly shown. I would rate it `major`.**
- **Shown:** EOG063 is the most regular channel in 11 of 11, is most correlated with MEG2541 in 7 of 11, and ECG064 is the most regular in nobody. In Al150424 the regularity is weak (0.23).
- **Weakly shown:** that EOG062 follows frontal sensors. Its best sensor is in the MEG03xx or MEG05xx groups in only 5 of 11, with correlations of 0.09 to 0.36 overall.
- **Not shown:** that trusting the types "leaves the blinks in". No such run is printed. EOG062 is an eye channel by the finding's own account, so a routine that searches both EOG channels would still use it. The cell also does not print the type of each channel.
- **Rating:** the heartbeat is visible in the trace of EOG063, so a user can notice it. It does change a main preprocessing step.
- No `versions` are given.

**Finding 2, exchanged stimulus names (`finding-stimulus-names`, cell 10). Shown. `critical` is right.**
- Code 12 is DC and code 15 is AV in the events file, and the reverse in the behavior file. The crosstab shows this holds for every behavior trial. Agreement by numeric code is in cell 4 (1.0 of 11,243 trials).
- **Gaps:** the cell prints one events file and CJ codes only. Its label says "events.tsv and README", but the README is not read there.
- **Rating:** a join by name fails silently and mixes two of six stimuli. The numeric codes in both files give a way out, but nothing warns the user.
- No `versions` are given.

**Finding 3, duplicated run (`finding-duplicate-run`, cell 9). Shown. `critical` is right.**
- Run-03 and run-05 have the same size and MD5, and the behavior file has three TOJ blocks.
- **Gaps:** only the first three events are compared, so "the same events" is not fully shown. The 150 trials and the four MEG blocks are not printed there. They follow from cells 4 and 12, which count three blocks with the copy left out.
- **Versions:** the checksums match in both 1.0.0 and 1.0.1, as stated. No `fixed_in` is given, which is correct.
