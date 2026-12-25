## A. Outcomes

The claims file has 23 claims. The notebook tests 5 and treats 18 as blocked. No attempt record was supplied, so the counts come from the claims file and the notebook's status table (cell 0).

| Claim | My outcome | Reason |
|---|---|---|
| fig2c-burst-duration | partially_reproduced | Juvenile median is higher: 23.5 vs 19.5 ms, p = 0.055 (cell 19). Permitted readings split: p = 0.016 to 0.037 with stored wire, order 5880, no edge bursts or pooled bursts; p = 0.055 to 0.75 for the primary, other cuts, days (b), order 256 or second motif. The direction holds in every reading. |
| fig2d-burst-rate | partially_reproduced | Adult median is higher: 24.4 vs 22.0 Hz, p = 0.078; p = 0.025 with the onset-interval definition (cell 22). The readings disagree on significance. The direction reverses slightly with the second motif (24.8 adult vs 25.1 juvenile) and with onset interval at cut 0.7, days (b). |
| burst-threshold-robust | not_reproduced | With the primary reading and bursts per motif duration, 0 of 4 tests reach p < 0.05 (median: 0.078, 0.055; mean+SD: 0.873, 0.423; cell 24). No reading shown gives a duration effect at mean+SD (p ≥ 0.26). Some readings pass one to three tests (onset-interval rate, stored wire), so a literal "some do" gives partially_reproduced there. |
| canonical-motif-longer-in-adults | partially_reproduced | Only the adult median is longer: 0.75 vs 0.66 s for motif 1, 0.73 vs 0.50 s for motif 2 (cell 26). Ranges overlap in both sets (shortest adult 0.65 s, longest juvenile 0.72 s). The result rests on picks by eye. |
| supfig3-second-juvenile | not_reproduced | No juvenile, electrode or cut passes both p < 0.05 and the sign rule in any of 5 seeds (cell 28). Confidence is low; see B3 to B5. |
| fig1-activity-outlasts-vocalization | blocked (data_missing) | Files hold only 0.5 s around a song. Neither baseline can decide the claim (B6). |
| near-vocalization-rms | blocked (data_missing) | There are no 2 s silences (longest 1.53 s) and no µV scale (cell 15). The deviating test on short silences supports the direction: ratio 1.33 to 1.48, p ≤ 0.0025 (cell 39). |
| implant-day6-comparison | blocked (data_missing) | Blue-70 starts at implant day 25. The adult side matches: 22.4 ms and 22.3 Hz vs 23.1 and 22.2, both within tolerance (cell 32). |
| implant-day7-comparison | blocked (data_missing) | Blue-81 day 7 is one file with 2 matches; the paper has 41 motifs. Adult duration is in tolerance (22.2 ms). Adult rate is not (17.4 vs 24.1 Hz), on 48 usable motifs. |
| fig3d-duration-falls-with-age | blocked (data_missing) | Blue-70 is present only at 93 to 111 days, so nothing before 80 days exists. |
| fig3e-rate-rises-with-age | blocked (data_missing) | As fig3d. |
| fig3de-transition-and-plateau | blocked (data_missing) | The transition is untestable. Both plateau parts are testable and hold (cell 34; B7). |
| fig4a-entropy-variance-falls | blocked (data_missing) | The period of decline is absent. Within 93 to 111 days, entropy variance rises (r = 0.59, p = 0.008), which does not test the claim. |
| fig4b-burst-duration-entropy-variance | blocked (data_missing) | Only plateau days exist: r = 0.19, p = 0.45. |
| supfig4-similarity-correlation | blocked (data_missing) | Reading (a), Blue-70, lacks days 72 to 92. Reading (b) could be run and does not support the claim (B4). |
| table1-pre-and-postmotor-neurons | blocked (data_missing) | No single-unit recordings. |
| table1-interneurons-premotor-projection-not | blocked (data_missing) | Same. |
| table1-spike-width-same | blocked (data_missing) | Same. Only the paper's printed means exist. |
| prepostmotor-neurons-auditory | blocked (data_missing) | No single units and no playback. |
| prepostmotor-phasic-all-stimuli | blocked (data_missing) | Same. |
| fig6j-tutor-song-strongest | blocked (data_missing) | Same. |
| fig6j-conspecific-similarity-trend | blocked (data_missing) | Same. |
| fig6k-projection-neuron-inhibited | blocked (data_missing) | Same. |

**Archive check.** I listed the bucket and read the file names in all 11 bird zips.
- It holds nine birds, ToolBox.zip and documents. There is no triode, playback or call file set.
- Blue-70 has 26,510 files, all at 93 to 111 days (implant days 25 to 43).
- Blue-81 has 1 file at implant day 7.
- Blue-15 has 1 file at 82 days and 583 at 95 days.
- Files per day match cell 4 for every bird, so the blocks are real.

## B. Problems

1. **[affects a conclusion] Two juveniles are too old for the group test (cells 19, 22, 24).**
   - The paper compares juveniles of 62 to 72 days. Blue-70 enters at 93 days and Blue-15 at 95, when the paper says bursts have reached adult values. They have the two shortest juvenile durations (20.0 and 20.95 ms).
   - Without them, p = 0.033 for both duration and rate (4 vs 6 electrodes).
   - The missed significance in fig2c and fig2d may therefore reflect missing data. The conclusion must say so. The threshold claim was not run without these birds.

2. **[affects a conclusion] Some electrode values rest on 2 or 3 motifs (cell 19).**
   - Both Red-87 values come from 2 motifs and both Blue-81 values from 3, because the Black-161 cut (0.853) is applied to every bird.
   - That cut also moves Blue-81 from 67 to 81 days and Red-87 from 141 to 145.
   - Requiring 10 motifs gives p = 0.033 for duration and 0.055 for rate, but drops Red-87.
   - The cut does not transfer even within Black-161: day 7 gives 203 matches against the paper's 103.

3. **[affects a conclusion] supfig3 was not run under all open readings (cell 28).** Only the cut and the seed vary. Stored wire, order 5880, the second motif, edge bursts and pooled bursts are missing, although O3, O4, O6 and O7 change significance in fig2c.

4. **[affects a conclusion] supfig3 and supfig4 are treated inconsistently (cells 0, 27 to 30).**
   - Both allow a second juvenile and both replace Sound Analysis Pro with a reimplementation. One is called tested, the other blocked.
   - For supfig4 the second-juvenile reading is computable. Blue-81 gives r = -0.18 to -0.68, with 1 of 5 seeds passing on each electrode. Blue-57 and Blue-46 never pass.
   - Blocked is defensible only because Blue-70 could still satisfy the criterion. The notebook should say this.
   - The supfig3 bird may be Blue-15, whose younger days are missing. "Not reproduced" covers only Blue-46, Blue-57 and Blue-81.

5. **[affects a conclusion] The supfig3 sign rule deserves a caveat (cell 28, claims file).**
   - Blue-81 electrode 1 has r = 0.59 to 0.75, p < 0.03, in all seeds at cuts 0.8 and 0.7. It fails only because entropy variance rises with age while duration does not fall.
   - The paper gives no sign, and its phrase is "regardless of the direction". The rule is the claims file's inference.
   - Electrode 2 of the same bird is not significant at these cuts, so support would still be weak.

6. **[does not affect a conclusion] The fig1 baselines are uninformative by construction (cell 37, `_edges`).**
   - Baseline (a) is the mean of the same padding being tested, so a crossing is nearly guaranteed.
   - Baseline (b) is the minimum 100 ms running mean, so lead and lag run to about 500 ms in nearly every bird, adults included.
   - These numbers should not be read as evidence for or against the claim.

7. **[does not affect a conclusion] fig3de is partly testable.** Read literally, "partially reproduced when some of the four hold" is met by the two plateau parts. I keep blocked because the transition is the core of the claim. The notebook should state this choice.

8. **[does not affect a conclusion] Blue-70 day 99 is an artifact kept in the correlations (cells 12, 30, 34).**
   - The wire level doubles mid-day, so a day-wide threshold gives 43.6 ms and 7.5 Hz. The paper's Figure 3D shows about 22 ms at that age.
   - From the printed, rounded tables, dropping day 99 moves duration vs entropy variance from r = 0.20 to 0.00. Duration vs similarity moves from -0.11 to +0.19.
   - The Blue-70 negative sign in supfig4 is therefore one outlier. The ANOVA F values are inflated too.

9. **[does not affect a conclusion] The similarity measure is a weak proxy (cell 30).** It matches only 25% of stretches between motifs of the same bird, against 5% between birds. It is not comparable to Sound Analysis Pro percentages.

10. **[does not affect a conclusion] The primary reading is under-specified and was chosen late (cell 18).**
    - It was fixed after all readings had been seen on a subset. This is disclosed, and the choice does not favor the paper.
    - It does not name the O5 choice, which decides whether fig2d is significant. Bursts per motif duration is the better-supported one: it gives 22.3 Hz against the paper's 22.2 for Black-161 at day 6.

11. **[does not affect a conclusion] Rank-sum p values use the normal approximation (`compare`).** Exact values for 6 vs 6 are 0.065 for 0.055, 0.041 for 0.037 and 0.026 for 0.025. For 4 vs 6, 0.033 becomes 0.038. None crosses 0.05.

12. **[does not affect a conclusion] The validity rule is the author's own (`motifs`).** The factor-of-3 rule is stated as an assumption and is reasonable. It removes dead or overloaded sessions, but also 331 of 673 Black-161 matches, mostly on day 7.

13. **[does not affect a conclusion] near-vocalization-rms omits reading (b), three random days (cell 39).** Only the youngest days were read (`PAD_DAYS` = 6). Juveniles have 16 days, not 18, because Blue-15 has one usable day.

14. **[does not affect a conclusion] Blue-57 is younger than any bird in the paper.** Its first motifs are at 59 days; the paper's youngest is 62. Cell 14 prints both facts without comment.

**Helper checks.** On synthetic inputs, burst detection, burst rate, template correlation and zero-phase filtering behave correctly. Orders 2940 and 5880 are 0.5 at 50 Hz and about zero at 75 Hz. Order 256 still passes 0.94 at 50 Hz and 0.32 at 200 Hz, so giving its 6 ms bursts little weight is fair. Blue-70 at 111 days gives 19.0 ms and 26.4 Hz, close to Figure 3 (about 18.8 and 26.6). This supports the pipeline.

**Claims file.** I found no misreading that changes an outcome. "Mean plus one SD" is confirmed on the PDF page. The sign rule in B5 is an inference, not a statement of the paper.

## C. What I could not check

- **Motif picks.** I could not check that they were fixed before durations were compared, or that they are each bird's repeated sequence. Sonograms of whole songs with both candidate boundaries marked would help. Only motif 1 is drawn.
- **Match quality.** No output shows aligned song and neural envelopes of extracted motifs. A Figure 2-style raster per bird, at 0.853 and 0.6, would let me judge the cut.
- **Group tests at matched age.** Missing outputs are the threshold tests without Blue-15 and Blue-70, and all group tests with juveniles limited to 62 to 72 days.
- **Combined readings.** Readings were mostly varied one at a time. A full grid would show how often p < 0.05 occurs.
- **supfig3 robustness.** I would need the table under stored wire, order 5880 and the second motif, plus tracked-syllable sonograms on early and late days. The fixed time window is assumed to capture the same syllable throughout.
- **Day 99.** I used rounded printed values. Blue-70 correlations and ANOVA without day 99, or with a per-session threshold, would settle it.
- **Supplement and archive page.** Supplementary Figures 1 to 6 and `docs/archives/` were not in my materials. I queried the public bucket directly.
