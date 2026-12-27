**Round 1 verification: Medina-Aguinaga 2023, SPARC:338 v1**

`docs/protocol.md` and `docs/archives/` are not in the directory, so I worked from the task text. I did not download recordings or re-run the notebook. I read the outputs and figures, queried the archive's metadata, and tested helper functions on synthetic inputs.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| baseline-sham-cystometry | partially_reproduced (setting-dependent) | ICI is 107.6 s and opening pressure 20.1 mmHg, both within. Burst duration is 2.82 s (outside) at the chosen setting. It is within (2.93, 3.06, 3.26 s) at three other settings that also meet the notebook's 95% detection rule (cell 14). That gives 3 of 5; volume and ratio are missing. At the chosen setting only 2 values are within. |
| baseline-sham-phasic-eus | reproduced (borderline) | All 8 shams have detected bursts, lower EUS in filling, and a void/fill pressure oscillation ratio of 3.0 to 18 (cell 20). IF16 and IF19 are weak: 4 of 5 voids each, and no clear silent periods in the IF19 trace. |
| fig2ef-burst-frequency | partially_reproduced | Shams reach 7.5 Hz in 27 of 38 single voids. STxF27 is faster than the sham mean (7.99 vs 6.67 Hz) with shorter silence (72 vs 87 ms). It never reaches 10.8 Hz (maximum 9.7). |
| sci-three-patterns | partially_reproduced | Three patterns are seen, but the counts are 1, 6 and 2 in 9 rats, not 1, 4 and 2 in 7. The DSD count fails. |
| sci-filling-phase | partially_reproduced | Pressure is raised in 9 of 9 rats, and contractions are larger in DSD (7.8 vs 3.7 mmHg). The EUS part is not secure (B5). |
| baseline-partial-burst-values | partially_reproduced | 5 of 7 values are within. Contractions (1.2 vs 3) and bursts (9.8 vs 7.5) are outside. |
| baseline-dsd-values | partially_reproduced | 3 of 5 are within on all 6 rats. No choice of 4 rats gives more than 4. |
| baseline-overflow-values | partially_reproduced | 4 of 5 are within; the ratio is 1.04 vs 0.86 ± 0.12. Volume and ratio come from one rat. |
| fig3a-sham-void-volume | blocked (data_missing) | No sham volume exists. |
| fig3b-sham-ici | reproduced (fragile) | At 30 Hz/300 uA the ICI is above baseline, Šídák p = 0.0484 (family of 25) and 0.0099 (family of 5). It is not significant when no-void blocks are dropped (0.55, 0.15) or without sphericity (0.71, 0.22). See B1. |
| discussion-ici-parameter-dependent | reproduced | Under reading (b), the four largest increases are at 300 uA and 10 to 60 Hz. Intensity rank correlation is 0.90; frequency is only 0.20. |
| fig3c-sham-burst-duration-ns | reproduced (weak) | No combination is significant with the pooled error. Cells at 300 uA hold only 1 to 4 rats, and voids without bursts are excluded (B2). |
| fig3d-sham-in-out-ratio-ns | blocked (data_missing) | Needs sham volume. |
| fig3cd-sham-high-parameters-reduce | partially_reproduced | The criterion gives partial when only one measure falls. Burst duration does: 1.50, 2.43 and 2.26 s against 2.82 s. |
| discussion-frequency-dependent-increase | partially_reproduced | The criterion gives partial when one measure rises. Burst duration rises from 5 to 60 Hz at 75 and 100 uA (2.95 to 4.26 s; 3.26 to 4.41 s, monotonic). |
| fig4-sham-burst-disruption | reproduced | The EUS follows the trains in 6 of 7 shams, and in 5 of 6 at 30 Hz. The response starts about 2 ms after the pulse, beyond the artifact. |
| fig4-sham-bladder-oscillations | reproduced | At 30 Hz/300 uA, IF19, IF20, IF21 and IF23 show a one-for-one pressure rise of 0.8 to 4.2 mmHg. |
| supptable2-sham-5hz-300ua | partially_reproduced | ICI (92.5 s) and opening pressure (14.9 mmHg) are within. Bursts (11.5) are outside and volume is missing. n = 7. |
| fig5-partial-burst-5hz-150ua | partially_reproduced | ICI is 22.56 s (within). Ratio is 7.22 and volume 0.68 ml (both outside). Both directions hold. |
| fig5-partial-burst-immediate-voids | partially_reproduced | ICI is shorter at all five frequencies and the ratio higher at four. Endogenous bursting appears only at 5 Hz and in the second 45 Hz void. |
| supptable2-partial-burst-5hz-150ua | partially_reproduced | Opening pressure is within (27.2 mmHg). Burst duration is outside at every setting shown. |
| fig6-dsd-eus-follows-trains | partially_reproduced | The EUS follows in all 6 rats at their highest intensity, and pressure in 4 of 6. Fluid is not timed to the trains in most frequencies in any rat. |
| fig6b-8b-dsd-void-volume | partially_reproduced | Volume is 0.245 ml (within) and falls from 0.40 ml in the one rat measured. It is not significant (p = 0.54 to 1.0). |
| supptable2-dsd-5hz-300ua | partially_reproduced | ICI and opening pressure are within (n = 2). Ratio is 0.66 (outside, n = 1). |
| fig8a-partial-burst-void-volume-trend | reproduced (weak) | Reading (a): 0.604 ml at 50 uA against 0.457 ml at 150 uA, rank correlation -0.80. Most of the fall is one cell (B7). |
| fig7-overflow-eus-follows-trains | partially_reproduced | The EUS part holds in both rats. STxF14 lacks timed drops at 4 of 5 frequencies, and STxF24 lacks a pressure rise above its null. |
| fig7-overflow-immediate-voids | partially_reproduced | Reading (b): latency is 0.16 to 2.2 s in both rats. The ratio is above baseline at all five frequencies in STxF24. STxF14 has no volume. |
| fig8c-overflow-void-volume | partially_reproduced | Volume rises at all five frequencies (0.50 to 0.92 vs 0.083 ml), in one rat. Only 1 of 4 values at 5 Hz is within. |

**Blocked claims, checked in the archive.** The manifest lists 17 `.smrx` files plus metadata, and no balance spreadsheets. `subjects.xlsx` labels rats only as intact or transected, with no subgroup or exclusion note. The voided volume of the shams is absent.
- fig3a and fig3d are truly blocked.
- baseline-sham-cystometry, fig3cd and discussion-frequency-dependent-increase can reach "partially reproduced" on the data present.

## B. Problems

1. **[affects a conclusion]** `stimulated`, `voids`, cell 36 (fig3b). Reading (a), time to overflow, is not what is computed.
   - The paper defines overflow as a leak of drops *without* detrusor contraction, but `voids` discards drop runs that have no contraction. In my synthetic test, 8 such drops were ignored.
   - A no-void block instead gets the time to the next contraction void *after* stimulation ends.
   - IF13 and IF19 enter the 30 Hz/300 uA cell this way, and p = 0.0484 depends on them. IF19's blocks were mostly a fixed 2 min, so "no void" there is not overflow.
2. **[affects a conclusion]** `cycle`, `condition_table`, cells 40 and 46 (fig3c). Voids with no phasic activity get a duration of NaN and drop out.
   - At 300 uA, 12 of 30 rat-by-frequency cells remain, and only one rat each at 30 and 45 Hz.
   - The abolished bursting the paper describes is therefore removed from the test. A reading with duration 0 was not run and could produce significance.
   - In cell 46 the same NaN makes `shorter` False for abolished bursting. That does not change fig4, which rests on `follows`.
3. **[affects a conclusion]** Cells 0, 17, 42 and 43. Three claims are marked blocked although their criteria allow a partial result on available data. supptable2-sham-5hz-300ua also lacks volume, yet is marked tested.
4. **[affects a conclusion]** Cells 43 and 44. Only reading (b), the mean over intensities, was run. Reading (a), each intensity separately, is required by the criterion and gives a rise at 75 and 100 uA in the cell 40 table. For endogenous bursts, 60 Hz exceeds 5 Hz at all five intensities.
5. **[affects a conclusion]** Cell 26 (sci-filling-phase).
   - The DSD increase in EUS (3.07 vs 2.21 uV) rests on STxF22 at 8.99 uV. Without it the DSD mean is 1.89 uV, below the shams.
   - Overflow `p_fill` and `eus_fill` start 60 s *after* the first drop, so they do not measure filling. `eus_early`, taken before it, is 1.52 and 1.40 uV, below the sham mean.
   - No filling traces are shown, so reading (a), inspection, was not done.
6. **[does not affect a conclusion]** Cells 13, 14 and 22. The burst rule was tuned to find bursts least often in the 8 transected rats other than STxF27, which presupposes the classification it then supports.
   - Groups are hard-coded in cell 15. STxF26 has 4 to 10 "bursts" in all five voids, and is separated only by rhythm share (0.15 vs 0.34).
   - The rule also fires in 10 of 15 filling windows for both IF20 and STxF27.
   - STxF27's identity is well supported by its ICI and volume.
7. **[does not affect a conclusion]** Cells 55 and 59. The first "void" at 45 Hz/150 uA has a volume of -0.01 ml, so it is probably a false detection.
   - It causes the only "not effective" frequency and drives the fig8a drop.
   - Without 45 Hz the fall is only 0.603 to 0.573 ml.
8. **[does not affect a conclusion]** `bursts`, default sd 0.018. In synthetic tests it found no bursts at 12 Hz with 25 ms silences, the pattern the paper describes for the partial burst rat. sd 0.012 and the spectrum recover it. Those give 8.7 to 9.2 Hz for STxF27, so the outcome stands.
9. **[does not affect a conclusion]** Cell 24. The "shorter silence" direction depends on the mean, which IF16 and IF19 inflate. At the default setting the median sham is 69 ms, below STxF27's 72 ms.
10. **[does not affect a conclusion]** `follow`, cell 48. `p_rise` is peak to trough and ignores sign. IF13 is counted as following at 30 Hz, but its average pressure *falls* by 3.8 mmHg during the train. Four other rats show a rise.
11. **[does not affect a conclusion]** Cell 50. Bursts per void counts absent bursting as 0 while duration drops it. Counting only phasic voids gives 23.0 bursts, within tolerance. The claim stays partial.
12. **[does not affect a conclusion]** Cell 40. The `significant` column uses only the pooled error. The corrected minimum p is 0.038, 0.006 and 0.030 in three endogenous-only variants, and this is not remarked on.
13. **[does not affect a conclusion]** Cell 62. The 500 ms ± 10% test cannot be met at 5 Hz, where three pulses span 400 ms. The notebook does show `length_of_train` beside it. The Rayleigh test often has fewer than 10 drops, so absent timing is weak evidence.
14. **[does not affect a conclusion]** `LABEL_FIX`. Sixteen intensities are set by hand. The reasons are stated only in general terms, and the neighbouring sequence is printed only for IF16.

**Checks that passed**
- `mixed_sidak` matched statsmodels REML estimates on synthetic unbalanced data.
- `bursts` recovered 5 to 12 Hz at 50% duty and gave no false positives on tonic noise.
- Units, hashes, fill rate and pulse rates are consistent.
- There is no train/test analysis, and the paper states no chance level.
- I found no place where the claims file misreads the paper.

## C. Could not check

- **fig3b:** whether the no-void cycles reached overflow. Needed: for each no-void block, all drop times, block end and pressure trace, and the test re-run with time to first contraction-free leak.
- **fig3c:** the effect of abolished bursting. Needed: the per-rat table with void present, bursts present and duration, and the test with 0 for absent bursts.
- **sci-filling-phase:** needed: full fill-void traces per rat on common scales, and overflow measures from before the first drop.
- **sci-three-patterns:** which two transected rats the paper left out. Nothing in the archive says.
- **Phasic EUS in IF16, IF19 and STxF26:** needed: 1 s zooms of the raw EMG with detected bursts marked.
- **STxF24 drops at 300 uA:** whether the ringing is fluid or stimulus-locked movement. Needed: the volume trace with train onsets.
- **`LABEL_FIX`:** needed: each rat's ordered block list around the corrected entries.
