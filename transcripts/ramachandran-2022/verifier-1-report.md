**A. Outcomes** (23 claims in the claims file)

| claim id | outcome | reason |
|---|---|---|
| fig3a-psth-shape | not_reproduced | At 5, 10 and 20 ms bins the baseline-subtracted average never drops to or below baseline within 0.5 s (cell 21: at 10 ms the minimum is 0.005 after a 0.15 peak, then about 0.01 to 0.024 up to 0.5 s). So there is no quiet period and no return to baseline as the criterion defines them. 39.5% of units have the shape at 10 ms. |
| fig3b-ultrasound-increase-vs-sham | reproduced | Main analysis (cell 25): all five SRF means are above 0 and above sham (−0.092), with corrected p < 0.05 under both B1 and B2. Only 100 Hz has p < 1e-13. |
| fig3b-sham-no-increase | reproduced | Sham mean is −0.092 and median −0.058. Outliers with a decrease come from 3 sessions under O1 and 4 under O2 (cell 27). F1 flags 54% of sham units as changed, F2 flags 1.8%. |
| fig3b-10hz-highest | not_reproduced | 10 Hz has the highest mean (0.299), but 10 vs 75 Hz has p = 0.47 uncorrected. 10 vs 125 Hz has corrected p = 0.52 (B1) and 0.049 (B2) (cell 29). Neither branch of the criterion holds. |
| fig3b-75hz-least | not_reproduced | The lowest SRF mean is 50 Hz (0.032), not 75 Hz (0.178). 75 Hz differs from 50 Hz and not from 10 Hz (cell 31). In the all-sessions variant 75 Hz is not lowest either (cell 19). |
| fig3b-control | blocked (data_missing) | No session is labelled control (cell 10). Archive metadata gives `variableMeasured` = Units for all 118 assets and no control label. |
| control-vs-sham-firing | blocked (data_missing) | Same reason. |
| fig3c-increase-duration | reproduced | Median duration over sessions with an elevated first bin is 10 min (E1, 22 sessions) or 20 min (E2, 29). Both fall within 9 to 22 min, and 10 (E1) or 15 (E2) sessions stay elevated to the end (cell 33). Under E2, sham also has an elevated first bin in 9/22 sessions (median 25 min), so E2 is not specific. |
| fig4a-correlation-vs-sham | not_reproduced | In the main analysis 10 Hz differs from sham (corrected p 0.043 under B1, 0.010 under B2) and 75 Hz does not (p = 0.55) (cell 37). This misses both the full and the partial criterion. |
| fig4a-control-only-100hz | blocked (data_missing) | No control sessions. |
| fig4a-100hz-highest | partially_reproduced | 100 Hz has a higher mean and median than every testable group and differs from 4 of 5 (not 125 Hz: corrected p 0.87 under B1, 0.25 under B2). Control cannot be tested (cell 39). |
| fig4a-50hz-lowest | partially_reproduced | 50 Hz is lower than, and differs from, sham, 75, 100 and 125 Hz, and does not differ from 10 Hz (cell 41). That is 4 of the 5 required; control cannot be tested. |
| fig4a-direction-by-srf | reproduced | The signs of the pooled means are as stated for all 5 SRFs (cell 43). The effects are tiny (10 Hz median −0.002, 75 Hz median 0.0008), and per-session means have the stated sign in only 3/8, 3/8 and 3/6 sessions at 10, 50 and 75 Hz. |
| fig4b-significant-change-ratio | reproduced | Under P1, all six S readings give 5 of 5 SRFs with the stated majority (cell 45). 10 Hz under S1_10 is marginal (0.491). |
| fig4-mixed-changes | partially_reproduced | All six testable conditions hold under reading (b), S1_5 and S2_5 (cell 47). Control is missing, so 6 of 7 conditions are tested. |
| fig4ce-correlation-duration | reproduced | Reading (b), S1_10, 5-min bins, E1: fraction lasting to the end 0.508, median of the others 10 min (cell 49). Only 6 of 48 combinations meet the full criterion. Under reading (a), the 50 Hz sessions, none reach even the partial range (0.67 to 0.87). |
| fig4fh-few-neurons-drive-changes | reproduced | Under S3 there are hub sessions with more than half of the significant pairs at 100 Hz (4) and at 50 Hz (1) (cell 51). If "in those sessions" means every hub session, it fails: two of three 50 Hz hub sessions are at 0.44 and 0.36. Sham also has hubs (3/22). |
| correlation-75hz-least | partially_reproduced | 75 Hz has the least correlation change under both (a) and (b), but the lowest firing change is 50 Hz (cell 53). |
| large-correlation-change-with-firing-change | reproduced | Holds under F1 for all six S readings, e.g. 0.557 vs 0.454 for S1_10 (cell 55). It fails under F2. F1 is an assumption (claims file), and it flags 54% of sham units, so the threshold is loose and the margin over 0.5 is thin. |
| fig5-condition-levels-kept | blocked (data_missing) | There is no electrodes table and the units table has only id and spike_times (cell 4, all 118 files). Archive asset metadata lists only Units. |
| fig5b-100hz-l3-above-l5 | blocked (data_missing) | Same reason. |
| fig5c-50hz-no-layer-difference | blocked (data_missing) | Same reason. Note that the variance part (L4 largest) also needs depth. |
| fig5d-sham-l5-not-significant | blocked (data_missing) | Same reason. |

Blocked claims, checked against the archive: the API metadata for the dandiset and for each of the 118 assets lists `variableMeasured` = Units only. Every asset has the same `wasGeneratedBy` ("Rat SEP induction"), with no condition or control label. The dandiset description mentions only true and sham conditions. No part of the layer claims can be tested. For the control claims, several files have 10 to 33 min of unaccounted recording before the shared sham part (BH243_100sham, BH270_75sham, BH275_75sham; cell 12). These segments are too short to be whole control sessions and are unlabelled, so blocked stands. The notebook does not discuss these segments.

**B. Problems**

1. [affects a conclusion] Cell 16 and `analyse_session`, session selection. Excluding sessions with fewer than 120 trials or less than 10 min on a side is the author's choice. For fig4a-correlation-vs-sham it decides the outcome: the all-sessions variant (cell 19, B1) gives 10 Hz not different from sham (corrected p 0.11) and 50, 75, 100 and 125 Hz all different, which would be reproduced. The main analysis gives not_reproduced. I judge the main analysis the faithful one, because the paper fixes 120-trial windows and the variant is contaminated (item 2). The 10 Hz result rests on 549 pairs from 8 sessions at corrected p = 0.043, so it is fragile.
2. [does not affect a conclusion] `analyse_session`: `sttc_before` and `sttc_after` always use offset ± 600 s, not clipped to the session's blocks. In the all-sessions variant (cell 19), STTC windows therefore cross into the neighbouring block or the other session, e.g. BH253_100sham sham with a 3.9 min pre-block and BH248 with a 4.6 min post-block. The variant is not a clean sensitivity check.
3. [affects a conclusion] Cells 12, 14 and 16: there is no quality gate on stimulus-time recovery. Some kept sessions show no locking: BH272_75sham us (response 0.80 vs shifted 3.48) and BH301_100sham us (19.8 vs 21.7). Others show a doubtful join: BH243_100sham us (pre-phase 4.7 < post-phase 5.6) and BH270_75sham sham (39.3 < 55.8). Their elicited-spike values are noise. With 75 Hz at 6 sessions, this can move the group means the firing claims rank (fig3b-75hz-least, fig3b-10hz-highest, correlation-75hz-least). Whether it flips an outcome is unchecked.
4. [does not affect a conclusion] `stimulus_times` places the stimulus at the response onset minus 5 ms, separately for the pre and post blocks. Any latency change after ultrasound is absorbed. The 0.5 s windows make this minor. Synthetic test: the onset was recovered within 1 ms.
5. [does not affect a conclusion] `significant` and `_bins`: spurious joins truncate pre-blocks (e.g. BH250_100sham, joins at 6.6 and 19.6 min). That leaves one 10-min baseline bin, so the SD is NaN and the pair is silently non-significant under S1_10 and S2_10. The number of sessions affected is not reported.
6. [does not affect a conclusion] Cell 33 `durations`: `post[np.isfinite(post)]` drops NaN bins wherever they fall, which shifts later bins earlier in time. Cell 49 does the same.
7. [does not affect a conclusion] Data versus paper: kept sessions are 8/8/6/12/7 at 10/50/75/100/125 Hz and 22 sham, against the paper's 10/15/10/15/10 and 30 sham. BH249 has three ultrasound files where the paper describes two per animal. Pooling pairs over sessions as independent observations inflates p-values. It follows the paper, but it means the p-value thresholds (1e-13, 1e-7) are not comparable.
8. [does not affect a conclusion] Helpers I tested on synthetic inputs give correct results. `sttc_matrix` matches a brute-force STTC to 4 decimals, including at the window edges. `elicited` equals the PSTH baseline-subtract-and-sum at 5, 10 and 20 ms bins. Bonferroni ×21 with only 6 groups is conservative, as the claims file specifies.
9. I found no place where the claims file misreads the paper. One weakness: the fig3b-sham O1 rule (below the 1st percentile) always yields about 1% of units, so the outlier test is close to automatic.

**C. Not checked, and the output that would have let me**

- Whether the join is the true ultrasound boundary in each kept session. A per-session plot or table of the phase track around the join, with a pass/fail flag, would show this.
- Whether the firing outcomes survive dropping poorly locked sessions. Cell 23/29/31 rerun excluding sessions with response ≤ 1.5× shifted, or with pre_at_pre < pre_at_post, would answer it.
- Robustness of fig4a 10 Hz vs sham. A session-level test (one mean per session) and a leave-one-session-out p for 10 Hz would show it.
- fig3a: the minimum of the average PSTH relative to the baseline SD, and the PSTH per session. This would show whether the missing "quiet period" is a mixing effect or a property of the data.
- fig4fh: the S3 hub table lists every hub session, but the criterion's "in those sessions" needs one stated reading. A count of all hub sessions per condition with share > 0.5 would settle it.
- fig3c and fig4ce: per-session durations with session IDs and post-block lengths, to see how "to the end" depends on truncated blocks.
