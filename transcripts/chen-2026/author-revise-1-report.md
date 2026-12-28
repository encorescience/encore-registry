The round 1 revision of `chen-2026-03` is done, and no outcome changed. The verifier gave the same outcome as the record on all 18 claims: 10 reproduced, 6 partially reproduced, 2 not reproduced. The entry's clean run passes in 400 s with 0 check errors, and all earlier results came out the same.

**Corrected**
- **Calb1 recordings:** the text said the dandiset's Calb1 recordings "are not the ones behind" Supplementary Figure 8, which was more than had been shown. It now says the published traces are not in the files and probably come from other recordings, which the files cannot prove.
- **Spontaneous measure:** the notebook now quotes the legends' "normalized integral". It says which three outcomes depend on not dividing by duration.
- **`supp8c-calb1-spontaneous-not-reduced`:** "reproduced" now carries its caveats, mainly that p is 0.051 against a threshold of 0.05.
- **`fig4d-fewer-active-zones`:** the image re-analysis gives more than twice the published percentages. The text now calls its null result weak evidence against the effect.
- **`fig1d-lrrk2-enriched-vulnerable`:** two different tests round to the paper's p = 0.0008, and both are now named.
- **Stale note:** I removed the remark about a failed clean run.

**Added output**
- **Calb1 traces:** 0 of 384 have an exact copy in any file, against 479 of 480 for Anxa1. Their median correlation with the raw signal at the matched train is 0.941, against 0.9999 for the files' own dF/F.
- **Other requests:**
  - train durations for all 27 files
  - source-data header rows
  - the lines of the paper's code the notebook relies on
  - Figure 4D percentages by mouse and on unsubtracted images
  - mouse-level tests for Figures 5D and 5E
- **Reader question:** I added one on whether RIM1 and RILPL2 in Figure 3D should be judged by the paper's linear model.

**Still open**
- **Vehicle and MLi-2 labels:** I could not tell whether the column names or the plot is reversed. PRIDE's sample annotation covers only the protein runs. The paper's own Supplementary Data 1 has the same conflict.
- **Figures 5G and 5H:** there is no mouse-level test, because the source data do not say which G2019S mouse each section came from.
- **Which Calb1 recordings were used:** only the authors can say.

**Re-run risk:** the BioImage Archive server sometimes sends a cut-off copy of one Figure 4 image, which failed two of my runs. The download now retries over both HTTPS and HTTP and checks the file size. If the full file never arrives, the run still fails.
