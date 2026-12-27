**Verifier report, round 1: agarwal-2018 on SPARC:159 v1**

My runs used the notebook's printed outputs, the supplement PDF in `paper/`, and the archive's manifest, small sheets and CSV records. I downloaded no recordings and did not re-run the notebook.

## A. Outcomes

The claims file has 27 claims. I find 1 reproduced and 26 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| link-figs3-example-traces | **reproduced** | Cell 16: panel A matches 2017_05_25_0004 (r 0.999999, residual 0.0067, next best 0.754, 113 times larger). Panel B matches 2017_05_15_0005 (r 1.000000, residual 0.0054, next best 0.565, 104 times larger). Both are MyrPalm with the right drugs, so r > 0.999 and the tenfold margin are met. |
| figs3c-iso3nm-similar-across-probes | **blocked**, metadata_insufficient | The criterion needs the control cells, and nothing in the deposit marks them. The pooled tests (cell 23, p 0.155 to 0.361) mix treated and untreated cells and cannot decide it. |
| figs3-mbcd-reduces-myrpalm-responses | **blocked**, metadata_insufficient (also data_missing) | Treatment is known for only two MyrPalm cells, through the figure match. The paper has 23 cells and the deposit 15. |
| figs3-mbcd-spares-epac2-and-caax | **blocked**, metadata_insufficient | The counts fit the full groups (12 = 6 + 6 and 16 = 9 + 7), but there are no labels. Cell 24 shows the p-values depend on the assignment (0.0002 to 1.000). |
| fig1b-probe-distribution, figs1-culture-preserves-morphology | **blocked**, data_missing | No confocal images. |
| fig2c-mobile-fraction, fig2d-recovery-half-time, figs2-mbcd-slows-myrpalm, figs2-mbcd-no-caax-change | **blocked**, data_missing | No FRAP recordings. |
| fig3d-iso-similar-across-probes | **blocked**, data_missing | Cell 8: no exposure to 1 uM Iso without IBMX. |
| fig4d-pge1-greater-in-nonraft, fig4-pge1-transient-cytosolic, pge1-camp-concentration | **blocked**, data_missing | No PGE1 marker. |
| fig5-mdl-lowers-basal-camp, fig5d-mdl-greatest-in-nonraft, basal-camp-concentration, figs4-mdl30-greatest-in-nonraft | **blocked**, data_missing | No MDL marker. |
| iso-3nm-camp-concentration | **blocked**, data_missing | Rmin needs 100 uM MDL, which is absent. The control labels are missing too. |
| fig6d-forskolin-greater-in-nonraft | **blocked**, data_missing | The only forskolin exposure is 10 uM with IBMX, in one recording. There is no 0.1 uM step. |
| fig7-all-pde-isoforms-detected, fig7d-pde2-greater-near-membrane, fig7e-pde3-similar-across-probes, fig7f-pde4-greater-near-membrane, fig7-pde-raft-nonraft-equal, fig7-pde3-dominant-in-cytosol, fig7-transient-pde-responses | **blocked**, data_missing | No EHNA, cilostamide or rolipram marker. |

**Archive check of the blocked claims**
- The manifest lists 116 `.cxd` files. The rest are sheets, records, a protocol, the paper's PDF, a readme and a banner. There is no derived table, confocal file or FRAP file.
- I searched `samples.xlsx`, `subjects.xlsx`, `dataset_description.xlsx`, the three `manifest.xlsx` files, the protocol `.docx`, five metadata CSVs (sample, animal_subject, summary, protocol, term) and the readme. None mentions cyclodextrin, MbCD or cholesterol.
- The readme mentions confocal imaging and calls the dataset complete, but no confocal image files are present.
- No part of a blocked claim can be decided from the deposit as labelled. Problem 1 gives one untried route.

## B. Problems

1. **[does not affect a conclusion]** Cells 20 to 25: an available route to the missing labels was neither tried nor mentioned.
   - Supplementary Figure 3C and 3D are vector drawings in the PDF the notebook already parses. They give mean and SEM for control and MbCD. My readings, in percent:

     | Probe | 3 nM Iso, control | 3 nM Iso, MbCD | Iso + IBMX, control | Iso + IBMX, MbCD |
     |---|---|---|---|---|
     | Epac2 | 5.65 ± 0.95 | 4.82 ± 0.56 | 11.01 ± 1.63 | 10.22 ± 1.04 |
     | CAAX | 4.06 ± 0.32 | 3.40 ± 0.60 | 7.82 ± 0.75 | 6.64 ± 0.74 |
     | MyrPalm | 5.39 ± 0.66 | 2.09 ± 0.40 | 12.38 ± 1.05 | 7.79 ± 1.20 |

   - The n-weighted figure means sit just below the notebook's peak means. Epac2 is 5.24 and 10.62 against 5.53 and 11.01. CAAX is 3.77 and 7.31 against 4.13 and 7.65. This supports pooling of the two groups and a response read near the peak, not at the end.
   - I matched the notebook's per-cell peaks to these bars, allowing a common offset. This did not single out an assignment: 24 of 630 Epac2 choices and 151 of 875 CAAX choices fit within 0.35 percentage points.
   - Labels chosen to fit the paper's own means would also be circular unless the match were exact and unique. The claims therefore stay blocked, but the notebook should say this.

2. **[does not affect a conclusion]** Cells 23 and 24: the shares of label choices with p < 0.05 (0.002 to 0.066) are close to what random labelling gives. They show that the outcome depends on the labels. They must not be read as support for either claim of absence.

3. **[does not affect a conclusion]** Cell 23: `by` drops the two Epac2 cells without Iso + IBMX (2017_05_26_0004 and _0005), including for the 3 nM Iso test, which does not need that exposure. Cell 22 implies the reason but does not state it as an assumption.

4. **[does not affect a conclusion]** Cells 22 and 25: the deposit's MyrPalm count, 15 cells from 6 animals, equals the legend's MbCD count of 15/6. The notebook does not discuss this.
   - One reading is that 15/6 is the total, 8 control plus 7 treated. The bars contradict it. Seven treated cells that include the panel B cell would average at least 10.63 (peak) or 9.23 (end), against 7.79 in the figure.
   - "At least 8 are not deposited" therefore stands, but the notebook does not show this check.

5. **[does not affect a conclusion]** Cell 21: 2017_05_22_0003 (CAAX) has an Iso + IBMX peak of 6.42 and an end level of -0.04. The exposure window may include a washout with no marker. This was not checked, and it enters the `max_end` rows of cell 24.

6. **[does not affect a conclusion]** `END_FRAMES = 5` is the author's own choice. It is stated as such, but no other value was run.

7. **[does not affect a conclusion]** Cell 5: agreement between the stored ratio and the images is weak for at least one CAAX recording (r = 0.475). The notebook reports it but does not name or inspect the recording.

8. **[does not affect a conclusion]** Cells 10 and 11: 2017_05_08_0001a and _0001b share images in the three frames compared. "Two cells of one field" is inferred only from different mean intensities.

9. **[does not affect a conclusion]** Cell 18: the MbCD text search leaves out `dataset_description.xlsx` and the protocol `.docx`. I searched both and found nothing.

10. **[does not affect a conclusion]** Claims file, link claim: the criterion was written after a first look at the match, which it discloses. The margins of over 100 times make the threshold unimportant. I found no place where the claims file misreads the paper in the claims tested or blocked on metadata.

11. **[does not affect a conclusion]** Paper, not notebook: the legend gives p < 0.001 for the MyrPalm Iso + IBMX comparison. The bars with n of 8 and 15 give about p = 0.02 by Student's t-test. For 3 nM Iso they give p = 0.0002. The claim's p < 0.05 criterion absorbs this, but it is worth recording.

**Checks that passed**
- The local supplement has the SHA-256 in the helper, and `figure_traces` returns 70 and 64 points with the printed ranges.
- On synthetic recordings, `match_trace` found the correct recording, offset and R0, and `response` cut the exposure windows correctly.
- My count of allowed label choices agrees for Epac2 (630) and CAAX (875).
- `FRET_Corr` = ECFP / (EYFP - 0.25 ECFP) is supported by cell 5.
- The 10-frame baseline gives R0 within 0.002 of the value the figure implies for both traces.
- Cell 26 lists 23 claims, which with the other 4 makes 27. No model is trained, so leakage does not arise.

## C. What I could not check

- **Contents of the recordings.** Event markers, stored measures and file comments are known to me only through the notebook. Only the `Comments` stream and the event markers were searched for treatment notes. A list of every text stream in one `.cxd`, with a search of all of them for the 45 recordings, would settle whether a label is hidden there.
- **Whether the bars identify the treated cells.** This needs the per-frame `FRET_Corr` series of the 45 recordings, or per-cell responses under a few near-peak measures (for example the mean of 3 or 5 frames around the peak), to at least 3 decimals. The number of assignments that reproduce the bars within drawing precision should be printed beside them.
- **The -0.04 end level of 2017_05_22_0003.** A plot of that trace with its event markers would show whether the window is wrong.
- **The recording with r = 0.475.** Its name and an overlay of the stored and image-derived ratios would let me judge it.
- **The two-cells reading of the 2017_05_08 pair.** The stored region outlines, if the files hold them, would confirm it.
