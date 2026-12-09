**Verification report, round 2: Zhong, Katkov & Tsodyks 2026 on DANDI:000207 0.220216.0323**

The claims file has 13 claims: 1 link claim and 12 paper claims. The attempt record has 13 outcomes, one per claim. No outcome carries `assumed: true`.

### 1. Outcomes

| Claim | Record | Agree? | Note |
|---|---|---|---|
| link-zheng-table-s2 | reproduced | yes | Cell 14: 19 of 19 subjects match on CBID, age and sex, and every file has units ≤ all cells. |
| methods-subjects-included | partially_reproduced | yes | Cells 21 and 22. The criterion gives no rule for a partial outcome, but "14 kept, the reason for the 4 exclusions matches, and the 18 does not" is a fair reading. See point A below on `measured`. |
| fig3a-dip-after-boundary | blocked, metadata_insufficient | yes | Reading (1a) cannot be run. Reading (1b) fails the chance-level comparison (cell 19). |
| fig3b-individual-subjects | blocked, metadata_insufficient | yes | Depends on fig3a. |
| fig3c-onset-control | blocked, metadata_insufficient | yes | Depends on fig3a. The ramp test is degenerate here (cell 35). |
| fig1d-basic-capacity-four, fig1d-chunking-retrieves-six, eq1-new-magic-number, fig2b-hierarchical-retrieval, figs2-delayed-hebbian-binding | blocked, other | yes | These are simulations and a derivation. |
| fig4a-universal-slope, fig4b-plateau-near-eight, fig4b-three-languages | blocked, other | yes on blocked | I gave data_missing in round 1. The record keeps "other" because the claims file marks these claims `data: elsewhere`, and it records that we disagree. I accept that; I did not have docs/protocol.md to check the rule it cites. |

**Assumptions.** None are flagged. The one outcome that is not blocked and rests on a choice is methods-subjects-included. It rests on reading (a), using [41]'s counts as labels, and on setting TWH138 aside. Both are stated in the notes and deviations, and both are reasonable.

### 2. Sentences the printed numbers do not support

- **A. Attempt record, methods-subjects-included, `measured: [19, 14]`.** The two numbers come from different subject sets.
  - Cell 21 gives 19 subjects with 15 kept, or 18 subjects with 14 kept.
  - Pairing 19 with 14 matches no single analysis. It should be [19, 15], or [18, 14] with the TWH138 exclusion stated.
- **B. Cell 30 (fig3a Result), the Summary in cell 39, and the fig3a notes say the chance rate is "about a tenth of" [41]'s.**
  - Cell 19 prints 0.02% against 2.11% for boundary cells, about 1/100, and 0.25% against 2.26% for event cells, about 1/9.
  - "About a tenth" holds only for event cells. My round-1 "about 10 times stricter" made the same error for boundary cells.
- **C. The chance rate was computed for the paired reading only** (cell 19, `paired=True`).
  - Cell 30, the fig3a notes and the methods_unavailable finding present it as the chance rate of "the selection" or of "reading (1b)", which also has two unpaired variants.
  - The conclusion is not at risk, because the unpaired variants also find only 8 to 9 cells (cell 17). The text should still say "paired reading".
- **D. Finding (kind other), last sentence:** "The encoding start_time equals the stimulus-on marker of the event channel in every clip, so no constant offset relates the spikes and the encoding table there."
  - The "so" does not follow. The marker match (cell 3) ties the table to the event channel, not to the spikes. The "no constant offset" result comes from the offset scan (cell 9). Cell 10 states this correctly.
  - The record also leaves out evidence of its own. The table matches all 450 markers per session (cell 3), and TWH101, TWH110 and TWH113 respond at recognition onsets (cell 7). Together these suggest that in those 3 sessions the spikes do share the event clock and the population simply does not respond at clip onset.
- **E. Cell 26 says the NB boundary trace "peaks near 1 s".** In 12 of 32 readings it peaks at 713 to 725 ms (cell 27). The Result in cell 30 says "700 ms or later", which is correct.
- **F. fig3a deviation, "Sorting changed no printed result."**
  - The notebook has no unsorted run to compare against, so this cannot be checked from its outputs.
  - It is consistent with my round-1 numbers, which are unchanged: 5 of 128 reproduced, lags 75 to 490 ms, chance rates 0.02% and 0.25%, onset r 0.15 to 0.17, NB dip in 32 of 32. Since only 3 spikes in 1 unit were out of order, I accept it.
- **G. Cannot be checked from the notebook, and stated as such:**
  - The by-eye recheck of the Table S2 transcription (link notes).
  - The quote from [41], "analyzed across 19 subjects" (methods-subjects-included notes).

Every other sentence I checked matches the printed outputs: the "**Result:" cells 15, 22, 30, 33 and 36, the Summary in cell 39, the README, and the outcome notes and findings. Spot checks:

- 8 to 10 cells against 76.
- Dip and ramp in 64 of 64 readings over the included subjects and 50 of 64 over the clock-shown subjects.
- Dip at the edge of its window in 8 readings and in 1.
- Rank-matched variant 16 of 16 at cuts, 4 of 8 at NB.
- Onset cells 100 to 101 against 70.
- Onset peak at 700 ms or later in 75 of 80 readings; ramp window under 150 ms in 78, no fit in 32.
- Highest |t| over shifts within ±12 s in the 11 non-clock sessions: 3.82, which the record rounds to 3.8.
- Scan maxima 4.61 against 12.72 to 43.96.
- 0.67 for TWH117.
- TWH120: 323033 against 328693 spikes, 135 NaN.

**My round-1 reasons in the record.** The record gives them faithfully and in my wording, with problems 1, 2, 4, 5, 6 and 9 folded into the matching claims. Two omissions:

- Problem 2's point that the notebook still counts all sessions as "included" although the clock is shown in only 7.
- My note that the (1b) partial verdicts are not evidence either way (problem 3). The author's conclusions now say this themselves.

### 3. Round-1 points

**Resolved:**

1. Unsorted spikes. Spike times are now sorted on load (`chunking.py:142-152`). Only TWH116 unit 8 was affected (3 spikes, at most 4.1 ms).
2. Onset clock. The scan now covers the whole session, start_time is checked against the markers, and a time-locking test is added (cells 3 and 9). Results are reported separately over the clock-shown subset. The question is characterised but not settled, which is acceptable because Fig. 3 is blocked.
3. Reading (1b) is no longer used as evidence (cell 30).
4. The NB reference's weakness is now counted and stated (cells 27 and 30).
5. The degenerate onset ramp window is counted (cell 35). The late peak is explained as a sustained rise (cell 9).
6. The 943 against 985 is attributed to the table in [41]. I cannot check this from here.
7. and 8. These needed no change, and none was made.
9. The 18 against 19 question is passed to a reader. This is still open on the claims-file side.

**Remaining that bears on a conclusion:**

- Point A: `measured` for methods-subjects-included mixes the 19-subject and 18-subject analyses.
- Point B, and to a lesser degree C: the chance-level wording behind the fig3a blocking reason. The blocking itself stands under either wording.

Nothing remaining would change any outcome.
