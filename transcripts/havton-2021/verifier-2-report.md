**Round 2 verifier report: Havton et al. 2021, SPARC:225 v1**

Counted from the claims file and the attempt record, there are 30 claims: 7 reproduced, 1 partially reproduced and 22 blocked (18 `data_missing`, 4 `metadata_insufficient`). Cell indices are 0-based positions in the round-2 notebook.

## 1. Outcomes and assumptions

I agree with all 30 stated outcomes.

| Claim | Verdict | Basis |
|---|---|---|
| fig2-cervical-em-preservation | agree, partially reproduced | Cell 45: three of five structures in 027-2 and 021-1. I see no lamellae and no distinct basal lamina in the new crops. |
| fig2d-cervical-unmyelinated-interspersed | agree, reproduced | Cell 29 |
| fig3abc-abdominal-sparse-myelinated | agree, reproduced | Cell 32 |
| fig3kl-abdominal-em-unmyelinated-dominate | agree, reproduced, on a reading of "compact myelin" | Cell 48 |
| fig5d-ratio-higher-abdominal | agree, reproduced | Cell 35 |
| fig5e-g-ratio-no-difference | agree, reproduced | Cell 38 |
| fig5f-remak-ratio-no-difference | agree, reproduced, on an assumption | Cell 41 |
| majority-unmyelinated | agree, reproduced | Cell 26 |
| 18 claims blocked, `data_missing` | agree | Cells 18 and 20 |
| 4 Figure 4 claims blocked, `metadata_insufficient` | agree | Cell 23 |

**fig5f, the only outcome with `assumed: true`.** The assumption is stated and reasonable, and it follows the criterion. I looked at the panels for all 233 nuclei within 0.5 µm of a sheath, and the "yes" answers are generally convincing. Three limits remain:
- The agreement with Table 1 is not independent support, because the judge had seen the implied counts. The record says so.
- The upper margin is thin. With doubtful nuclei also left out, the cervical mean is 24.42 against a limit of 24.7.
- By my arithmetic from cell 41, leaving out the doubtful nuclei and also using one cervical sample per donor gives about 25.0. That would be partially reproduced. The notebook runs these two variants only separately. The finding of no difference is firmer than the match of the means.

**fig3kl.** The outcome depends on taking "compact myelin" as a dense sheath, and the record says it would be partial otherwise. This is stated and reasonable. Since it decides the outcome, it should also carry `assumed: true`, or the README should mention it.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Text against the printed outputs

The numbers in the "**Result:" cells, the Summary, the README and the record's notes agree with the outputs, except for the points below. None changes an outcome.

1. **Cell 46:** "The other five cervical samples show the same three."
   - I cannot identify a mitochondrion in the 025-2 window or crops of cell 45, although the table there says "yes".
   - The table is one hard-coded list applied to all seven samples, so it is not a separate printed reading per sample.
   - The criterion needs only 027-2 and 021-1.
2. **Cell 44:** the border crops are taken "where the border faces the extracellular space".
   - Several crops in cell 45 do not show this. The first 021-1 border crop runs off the image, and others lie inside dense tissue.
   - The basal lamina result therefore means "not seen in these crops". Cell 46 words it that way.
3. **Record, finding 10:** "so the printed values are standard deviations".
   - This is too strong. Cell 39 says "probably an SD", and cell 38 shows only that the values are close.
4. **Record, finding 4:** "which would mean that its scale was changed" (cell 14 has a similar sentence).
   - A differently drawn ROI would also explain the area. The outputs do not separate the two.
5. **Record, finding 1:** "no file records another scale for 008-3".
   - The outputs cover the contour file, the OME-TIFF, the burned-in bar and the primary TIFF (cells 8, 10, 17). They do not cover the JP2 metadata or the readme.
6. **Summary (cell 52) and README:** 008-3's scale makes every structure "two to three times too small".
   - This holds for the median of the other samples (2.5 to 2.8, cell 8). Against single samples the factor runs from 2.0 to 4.1.
7. **Record, finding 7:** "The rectangular region of interest is a contour named Fascicle".
   - In 008-3 this contour has 122 points (cell 13), and `hvn.py` calls it an irregular outline.
8. **Record, notes on the light microscopy claims:** "The version's file list has 12 images".
   - Cell 18 prints 24 TIFF and 12 JP2 files. The meaning is 12 micrographs, each in three copies.
9. **Cell 40 and the fig5f deviations:** the shuffling, the hidden names and gaps, and "The list was fixed before any ratio was computed from it".
   - No output shows these; they are the author's statements. The panels shown in cell 42 are sorted by gap and labelled with the sample, gap and answer.
   - The 233 near nuclei were judged as a separate first batch, so the judge knew that those gaps were at most 0.5 µm.

**My round-1 reasons.** The record states them in my words, and "weakly supported" is kept for fig5f. Two small points:
- The cell numbers quoted in my reasons are those of the round-1 notebook and no longer match (for example, 38 is now 45 and 35 is now 41). A note should say so.
- The record says I found the text on the scales of "008-3 and 027-2" too strong. I said that of 008-3. For 027-2 I said the inference rested on two numbers and one assumption, and was labelled as an inference.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Nucleus cutoff in fig5f | Resolved in method: each nucleus is judged on the image, and the cutoff is only a variant. Blindness to Table 1 was not achieved, which is disclosed. |
| 2. Cutoff set on cervical samples only | Resolved. All 12 samples are shown, and 008-3 now has 100 nuclei against 100.9 implied. |
| 3. No per-donor record in fig2 | Resolved, apart from the 025-2 entry above. |
| 4. Lamellae not resolved | Resolved by disclosure in fig2 and fig3kl. |
| 5. Origin of the 008-3 scale | Resolved. TIFF metadata is printed (cell 10) and the text is reworded. |
| 6. Scale of 027-2 | Mostly resolved. The ROI alternative is not mentioned. |
| 7. Figure 4 search | Resolved. Clipped contours, G-ratio, thickness and 5 µm windows were added, and the remaining limits are named. |
| 8. The 3.19 µm fiber | Resolved (cell 24). |
| 9. One sample per donor | Resolved for fig5e (p = 0.548) and fig5f (p = 0.841). |
| 10. SD or SE in fig5e | Resolved in the notebook. Finding 10 overstates it. |
| 11. Hull is a weak measure | Resolved (cell 30). |

**What remains that bears on a conclusion:**
- fig5f: the judgement was not blind to Table 1, the authors' rule is unknown, and the cervical mean has a thin upper margin.
- fig3kl: the outcome depends on the reading of "compact myelin".

## 4. Critical findings

No finding is rated `critical`, so there is none to check against a cell.

I considered whether finding 1 (scale of 008-3, `major`) should be `critical`. Cell 8 shows what it states about sizes, image width and scale bar, cell 10 shows the shared preset, and cell 13 shows the match to the paper's ROI area. The metadata and the burned-in bar both repeat the wrong scale, and the paper used it. However, the error shows in the values: the median nucleus is 0.82 µm against 1.87 to 3.16, and unmyelinated axon density is 1.404 per µm² against at most 0.270. Counts, count ratios and G-ratios are unaffected. I would keep `major`.

I would not raise any other finding to `critical`. No finding gives `versions` or `fixed_in`, and the notebook states that version 1 is the only published version.

**Not checked:** I did not re-run the notebook or download data, as instructed. I did not inspect the small panels of the 395 nuclei farther than 0.5 µm from a sheath. `docs/protocol.md` was not in the working directory, so I followed the request.
