# Verifier report, round 2: Mantas et al. 2024, DANDI:001828 v0.261203.1528

The claims file has 38 claims. The attempt record gives 4 reproduced, 7 partially reproduced, 1 not reproduced and 26 blocked. The conclusion cells and the record's notes match word for word, so a quote from a conclusion applies to both.

## 1. Outcomes and assumptions

I agree with all 38 outcomes. My round-1 opening line said 5 reproduced and 6 partially reproduced. My own table had 4 and 7, and the table was right.

| Claim | Outcome | Comment |
|---|---|---|
| figs2-evoked-da-dcp-ccp | reproduced, agree | The assumption (all powers pooled) is stated and reasonable. It is one of the criterion's two readings, and reading (b) fails only at 2 mW (cell 23). |
| fig3d | not_reproduced, agree | See 2.2 for an omission. |
| fig3e | partially, agree | "The cCP half holds" is too strong, see 2.3. |
| fig3fg | partially, agree | The header asks for both z-scores, and only one passes. |
| fig4b-dcp, fig4b-ccp-negative | partially, reproduced, agree | |
| fig5c, fig5e | reproduced, agree | The claims header allows immobility to be judged only where the data or the paper give a value. Fig6c follows this and fig5c does not, and neither says why. Fig5c's immobility direction is the same at all four thresholds, and fig5e passes on the two speeds alone. |
| fig6c-maze-locomotion | partially, on an assumption, agree | The assumption (tail base) is stated and reasonable. The argument against the six-point mean needs correcting, see 2.1. |
| fig6d-maze-preference-learning | partially, agree under the criterion as written | The criterion appears to misread the paper, see below. |
| fig6d-maze-efficiency | reproduced, on an assumption, agree | Fragile, and the notes say so. The 60 px zone is well supported by Figure S6. Reading (b) equals the rewarded "every move" count plus at most one first visit to the centre, so it is the reading that fits S6A. The notes could say this. |
| fig6j-reaching-accuracy | partially, agree | |
| fig1b | blocked, other, agree | I accept the author's reason. The protocol text it cites is not in my materials. |
| Other 25 | blocked, data_missing, agree | |

**Where the claims file misreads the paper: fig6d-maze-preference-learning.** The criterion defines transitions as centre to left and centre to right. The paper gives no such definition.
- I read the per-mouse lines of Figures S6A and S6B from the vector graphics in the supplement PDF. All 18 control lines are readable in each panel.
- For rewarded transitions, the control counts under "every move" (cell 62, last table) pair with the figure's lines to within 1 count on each day.
- For error transitions they pair to within 2.
- The figure's extremes are also reproduced, for example 4 to 36, 14 to 39 and 19 to 19.
- This goes well beyond the axis reading in cell 61 and makes the "every move" definition very likely the paper's own.
- Under it every part of the criterion holds in all six variants. The reader should be told this. If the criterion is corrected, the outcome becomes reproduced.

**Other claims-file points:**
- The claims file does not mention that the Methods report 47 motifs before merging. This bears on the motif claims, see 2.4.
- The round-1 points on S1I, S5H and S2L/S2O still stand. The record says they are with a reader.

## 2. Sentences the outputs do not support

**2.1 [affects a conclusion] Cells 66 and 72, six-point mean.**
> "that distance is inflated by tracking jumps of the paws, as shown for fig6c"

> "The six-point mean holds the paws, whose tracking jumps."

- The inflation also comes from this attempt's own processing. The speed of a mean of six points cannot exceed the mean of the six points' speeds.
- From the per-point table in cell 64, that mean is 60.5 to 64.4 px/s for controls and 47.4 to 54.6 for Anxa1-TeTx. The six-point speeds printed are 71.6 to 97.6 and 66.9 to 125.1.
- The cause is in `load_session` and `track_speed`. The points are averaged first and the 1500 px/s cap is applied afterwards. A jump in one paw is divided by six, falls under the cap and stays in. In the per-point table the same jump is removed.
- The claims file's reading (b) for speed has therefore not been fairly run. "The mean of six points shows no group effect (p = 0.5625)" and "no variant meets the criterion" for efficiency may be artefacts. With the per-point means, Anxa1-TeTx is slower on both days.
- Needed: apply the cap to each point before averaging, then repeat cells 64, 65 and 71.

**2.2 [affects a conclusion] Cell 34, fig3d.**
> "none meets the half for either group"

- This is true for the eight readings with the 6 to 4 s baseline. Cell 28 shows the Anxa1 half met with a 10 to 8 s baseline, in two readings (every contact, 1 s and 2 s windows).
- The baseline is this attempt's choice, so the conclusion should say this. The outcome stands, because the session z-score and the DAT half still fail.

**2.3 [affects a conclusion] Cell 37, fig3e.**
> "The cCP half holds."

- It holds in 2 of 8 readings. Two results that weaken it are not mentioned.
- In that window and event reading, three of the six other baselines lose it (cell 28: 5 to 4, 5 to 2 and 4 to 2 s).
- Leaving out the sessions of unequal length also loses it (cell 36, second against first p = 0.0915).
- The ANOVA and the third-above-first result are robust. The second-above-first result is not.

**2.4 [affects the reason for ten blocked claims] README and cell 79, motif labels.**
> README: "the files hold the labels before the paper's merging step"

> Cell 79: "as the files hold the labels before the paper's merging step"

- The Methods say clustering "identified 47 relevant behavioral motifs", of which 10 were merged to give 37. Motif numbers up to 46 fit this. The files hold 42 clusters.
- The deposited labels are therefore not the set the paper says it merged, and the dandiset description and the paper disagree. No file in the attempt mentions 47.
- The block stands, on firmer ground. My round-1 point 10 missed this and pushed the wording the wrong way.

**2.5 Cell 79 and finding 2.**
> "come from another segmentation than those of the other 160 open field sessions"

- Cell 12 does not show this. The other 160 sessions use 39 of 42 labels, and the three they lack (11, 28, 40) are exactly the ones special to this session.
- That fits one 42-cluster model in which this session is an outlier with clusters of its own at least as well.
- The bout length is weak evidence: 72 ms, against a minimum of 88 ms elsewhere.
- Supported wording: the session's labels are not comparable with the others, cause unknown.

**2.6 Cell 76, fig6j.**
> "The mice are the paper's. The left-paw fractions of the 17 mice agree with Figure S6C, most of them closely"

- Cell 75 prints only the files' fractions, not the figure's. I read the S6C bars from the PDF and the statement is correct for these 17. The Arch bar at 0.50, then 1, has no counterpart.
- The figure values should be printed beside the files' values. "The mice are the paper's" should say 17 of the figure's 18.

**2.7 Cell 45, fig4b.**
> "The clocks do not explain the small r."

- The scaling test covers one alternative clock and leaves out the sessions that differ by more than 5%. Four of these are in the two groups of this claim. The deviations admit those clocks "could not be checked independently".
- Cell 6 does rule out a common offset. "No sign that the clocks explain it" would be supported.

**2.8 Attempt record, `reviewed`.**
> "is lost when the photometry is scaled"

- Cell 8 shows the response smaller and later (1.29 z at 0.85 s, 0.75 z at 1.02 s), not lost. Cell 9 words it correctly.

**2.9 README.**
> "It takes about three minutes, most of it streaming the files and the RNA-seq test"

- Cell 80 prints 1.5 min and cell 2 prints 25 s for loading.

I found no other unsupported number in the conclusions, the Summary, the README or the notes.

**My round-1 reasons in the record.** They are given in my words, with light joining and trimming, and 37 of 38 agreements is correct. Two trims matter slightly:
- **figs2:** it keeps my remark that the test is weak but drops "Responses of about 1.4 z over 144 or more trains make it safe here."
- **fig6d-maze-efficiency:** it drops my point that the borderline interaction may come from the reconstruction.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Low maze counts | Resolved. The definition explains them, and my reading of S6A and S6B confirms it. |
| 2. Distance point for efficiency | Resolved for the tail base. The six-point variant is unsound (2.1). |
| 3. Pre-event baseline | Resolved for fig3fg. Results are missing from the fig3d and fig3e conclusions (2.2, 2.3). |
| 4. Clocks | Resolved for dLight-cCP. Open for single recordings of the other groups, which cell 9 says. |
| 5. Pose settings | Resolved. |
| 6. Single exclusions in fig6j | Resolved. |
| 7. Six-point speed | Examined, but the explanation is incomplete (2.1). |
| 8. Arch laser label on day 1 | Resolved. |
| 9. Peak minus mean | Resolved. |
| 10. Motif label wording | Changed as I asked, but the 47 against 42 conflict remains (2.4). |
| 11. Library as sample | Resolved. |
| 12. Claims-file points | Passed to a reader, according to the record. I cannot see the questions file. |

**What remains and bears on a conclusion:**
1. The six-point speed and distance, rerun with the cap applied per point (fig6c, fig6d-efficiency).
2. The baseline and exclusion results, stated in fig3d and fig3e.
3. The criterion of fig6d-preference, for the reader, with the per-mouse match to Figure S6.
4. The 47 against 42 motif count, in the README, the Summary and finding 1.
5. The Figure 3D window edges and the recordings the paper used, which only the authors or the main figures can settle.

## 4. Findings

No finding is rated `critical`. None gives `versions` or `fixed_in`.

I checked whether any should be `critical`. The numbers are positions in the `findings` list.

| No. | Finding | Cell | Shown? | My rating |
|---|---|---|---|---|
| 2 | Motif labels of 816510 | 12 | The odd labels are shown. "Another segmentation" is not (2.5). | Keep major. It would be critical if a separate segmentation were confirmed, since nothing in the file marks it. |
| 6 | Late response in 776769, 0.1 mW | 16 | Yes: 0.80 s, against 0.05 to 0.15 s. | Keep major. It would be critical if a clock offset were confirmed. The finding says the files do not settle it. |
| 7 | Unequal photometry and video | 17 | Yes. The 842395 check is in cell 8. | Major. The lengths show the problem. |
| 21 | Pose with twice the video's frames | 21 | Yes, for all eight sessions. | Major. Pose and video are on different clocks, but the frame counts show it. |

Finding 1 is correct as far as it goes and should add the 47 motifs of the Methods. I would not change any other rating.
