I've re-run the affected claims with the amended binning readings. The entry passes its checks (0 errors) and the notebook runs clean in about 10 minutes. The handover is built in `executed/wang-2021/handover/`. Nothing is committed, and I did not verify my own work.

**The question (fig6-scatter-trend, also covering every claim that involves binning).** I had asked whether binning by Tref should be one of the main readings, not only a variant. The reader agreed the claims file had misread Section 2.5. The file now has two binning readings, (a) bins of Tref and (b) bins of Tskin, each 0.1, 0.2 or 0.5 C wide. They apply to every claim that involves binning. The fig6 criterion now requires all its parts to hold under the same binning reading.

**What I changed:**
- **Notebook and helper:** both binning variables are now readings, and each binning claim prints its outcome under each.
- **Choice where the readings disagree:** I adopt bins of Tref, marked as an assumption (`assumed: true`). Section 2.5 introduces binning "Since the distribution of T r e f values is not uniform…", and the paper's own binning results match bins of Tref.
- **Bin width:** where the width also matters, I adopt 0.1 C. It is the smallest width in the claims file, closest to the paper's "small intervals", and it is also an assumption.
- **Record:** each affected claim's notes say what the answer changed. The binning finding for the paper's authors now names the claims that rest on this choice.

| Claim | Before | Now |
|---|---|---|
| fig6-scatter-trend | not reproduced | **reproduced** (assumed). Every part holds with bins of Tref at every width, under both round readings and all five seeds. Bins of Tskin still fail. |
| fig9-difference-vs-reference | reproduced | **partially reproduced** (assumed). With bins of Tref the binning correlation is about zero (r −0.02 to 0.04), so 3 of 4 methods pass. Bins of Tskin give 4 of 4. |
| table5-6-diagnostic-zone | partially reproduced | partially reproduced, now assumed. Bins of Tref at 0.1 or 0.2 C give 3 of 4 cases. At 0.5 C they give 2 of 4, and under reading r1 2 of 4 at every width. |
| sec351-irt-vs-ncit-accuracy | partially reproduced | partially reproduced, now assumed. The IRT-1 binning values move from 0.168 ± 0.316 to −0.034 ± 0.382 C, close to the paper's −0.09 ± 0.41. The bias is 0.006 C outside tolerance at 0.1 C; at 0.2 and 0.5 C all four values match. |
| sec32-repeatability | reproduced (assumed, rested on the segmented reading) | reproduced, now resting on the binning variable. With bins of Tref it holds under every segmented reading (mean 0.132 to 0.136 C). |
| table7-best-diagnostic-methods | partially reproduced (6 of 9 values) | partially reproduced (7 of 9). The IRT-2 TCEmax binning dSeSp, 0.156, is now in tolerance. |
| sec34-zone-metrics-predict-diagnosis | not reproduced | not reproduced. The measured value goes from 0.905 to 0.773. |
| sec41-inverse-regression | reproduced (0 of 16 improve) | reproduced. With bins of Tref at 0.1 C, 4 of 16 improve, exactly the criterion's limit. |
| table5-6-segmented-full-range, table7-segmented-worst, fig8-optimal-cutoff, sec351-irt-vs-ncit-diagnosis, sec352-forehead-vs-canthus-bias, sec352-forehead-diagnosis, sec42-performance-requirements | as before | Unchanged. Their notes say so and give the bins-of-Tref numbers where they differ. |

The width choice is the weakest point. table5-6-diagnostic-zone would come out not reproduced with 0.5 C bins of Tref, and sec351-irt-vs-ncit-accuracy would come out reproduced with 0.2 or 0.5 C bins. Both claims are marked as resting on the 0.1 C assumption.

`tools/authors.py` was already modified before this run, and I left it alone.
