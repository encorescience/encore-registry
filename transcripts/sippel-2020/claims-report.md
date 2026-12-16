I wrote `claims/sippel-2020.yaml`. The quote checker passes it: 34 claims, 34 quotes, 38 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record from Europe PMC (PMC7536189, open-access JATS), with Methods, Results, Discussion and the figure legends. The supplement (MOESM1 docx) is appended to the same text file. It holds the legends for Supplementary Figures 1 and 2 and a note on pooling days 1 to 3. There was no PDF, so I saw no figures, and values shown only as figure stars are not recorded.

**Code read.**
- MedPsych/LongTermMemory_Sleep, commit e543705: the slow oscillation (SO) and spindle detection.
- jusjusjus/phac-python, tag v0.0.1 (commit 355c2b9): the modulation index (MI) for SO-spindle coupling.
- jusjusjus/edfView, tag v0.1.8: the scoring viewer, which holds no analysis.

The detection code differs from the Methods in several places: filter order and band edges, which zero crossing cuts an SO, the SO percentile rule, and a 200-sample smoothing window where the Methods say 200 ms. I followed the Methods and listed the code's choices as variants. Where the Methods are silent, the code settles that detection uses only artefact-free NREM samples and that density is per minute of artefact-free NREM.

**Claims.**
- 34 claims, all with quotes and none inferred.
- 26 have `statistics`, and 14 have `expected` values.
- All 34 have a criterion.
- 7 are claims of absence: day-1 performance, baseline REM and NREM/REM ratio, baseline densities, PAC change with learning, the "no other correlations" claim, and the knockout (KO) parts of Fig. 7A and 7B.

**Details the paper leaves open, with the readings named**
- **EEG channel** for SOs, spindles and MI: EEG1, EEG2, or the mean of the two.
- **Pool for the detection thresholds:** each 24 h recording, or each animal's four recordings together.
- **Density denominator:** artefact-free NREM minutes, or all NREM minutes.
- **Arousal index:** the paper never defines an "arousal." Readings are sleep-to-wake transitions per minute of total sleep time, or per minute of the 24 h recording.
- **Test behind the arousal p = 0.042:** the group comparison during learning, or a test of the change between baseline and learning.
- **How NREM stretches combine into one MI per recording:** pooled samples, a length-weighted mean of per-stretch MIs, or an unweighted mean.
- **Between-group test for a single water-maze day:** an unpaired t-test, with or without Bonferroni adjustment over the 3 days.
- **"6.2% / 8.7% less efficient":** a difference in percentage points, or relative to WT.
- **WT day-1 strategy ranking printed as 0.7 ± 0.04:** read as 0.07 or 0.7.
- **Sample and recording for the Fig. 5E–G correlations:** the p-values fit 20 mice pooled across groups, not 40. The recording is open: baseline, learning mean, or all four.
- **Learning NREM/REM ratio:** the mean of daily ratios, or the ratio of means.
- **NREM and REM fraction in Fig. 6A:** a fraction of total sleep time, or of 24 h.
- **Days of the strategy measure** in the NREM–strategy correlation: days 2–3 or days 1–3.
- **Target-quadrant boundaries:** the pool's fixed quadrant grid, or a sector centred on the platform.
- **Parameter set for "no other correlations":** the learning means of the Fig. 4 and 5 parameters. The outcome rests on this choice.
- **Supplementary Fig. 2:** which group, and whether spindle count or spindle density.

**Missing from the paper**
- No code is published for sleep macrostructure, the arousal index, route efficiency, search-strategy classification or the statistics. The strategy classification is only cited, to Garthe et al. 2009 and 2014.
- The Results cite "Suppl. Figure 1" for SO and spindle density, but that figure shows water-maze readouts, so the SO density result has no figure in the text.
- The Ki67 counts (Fig. 2 and Fig. 6 claims) come from histology that the dataset description does not mention.
