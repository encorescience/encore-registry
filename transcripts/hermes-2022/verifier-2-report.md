## 1. Outcomes

The claims file and the attempt record both hold the same 41 claims. The record has 30 reproduced, 8 partially reproduced, 1 not reproduced and 2 blocked. The summary (cell 153) and the README table agree with it, claim by claim.

**I agree with 40 of 41 outcomes.**

| Claim | Attempt | Mine | Reason |
|---|---|---|---|
| fig2de-csf-maximum | partially_reproduced (assumed) | not_reproduced | The criterion needs both voxels to be maxima and defines no partial outcome. One voxel meets it under (b) and none under (a). The record and cell 18 say this openly. The new tests show the rule cannot type the ventricle voxel (a maximum in 43% of draws, peak at 0 s, cell 17). I accept "partial" as a description, but not as the criterion's outcome. |

**Agreements that changed since round 1**
- **fig8-individual-differences and suppfig2-ecg-ppg-delay:** the author changed both to partially_reproduced. I agree.
- **signal-equation-t1-sensitivity:** I now accept reproduced. The claims file's checker calls the relative measure the best supported, responses are in percent, and the assumption is stated. It remains conditional, see section 2.

**Assumptions (`assumed: true`, 8 claims).** All are stated.
- **Reasonable:** fig3d-ventricle-maximum, fig5a, fig6a-arterial-minima-earlier, fig6b-ventricle-maxima-earlier, fig8-individual-differences, signal-equation and suppfig6.
- **Goes beyond the criterion:** fig2de, as above.

**Two outcomes should also be marked as assumed**
- **fig2fgh-arteries-early-minimum:** it is reproduced only under reading (b), earlier than the sinus minimum. The paper says "0.1–0.2 s earlier compared to the PPG peak". Reading (b) is a misreading in the claims file. Under (a) the outcome is partially_reproduced.
- **fig9b-resting-ventricle-maximum:** the criterion asks for readings (a) and (b), and only (a) could be run. The deviation says so, but the outcome is not marked.

I found no other misreading of the paper in the claims file. Three quotes are not in the main text. The claims file places them in the supplement, and I did not check them in the PDF.

## 2. Sentences the numbers do not support

**Affect how a conclusion reads**
- **Cell 153 and README, fig2fgh row:** "Artery voxels have a minimum 0.1 to 0.2 s before the peak … Reproduced". Cell 20 gives 0.05 to 0.15 s before the peak. The row should name reading (b) or carry a caveat.
- **Cell 81:** "The signs are clear in the subjects' own space". This holds for the ventricles' mean (−0.072). For the subarachnoid space, the plot in cell 80 shows one scan (S2) below zero and two near 0.004, within one grid step.
- **Cell 109:** "The right insula, which the code plots, gives a minimum at -0.115".
  - Cell 108 prints a tie (fall 0.0451, rise 0.0451), and four of five subjects are maxima.
  - The finding on `bb09` ("The result has the same sign for both") rests on this tie.
- **Cell 75:** it quotes the sinus at 0.016 under (i) in MNI as "after" zero. Cell 74 lists that value among those "whose sign is not resolved". The conclusion and the notes give this caveat only for the anterior cingulate.
- **Attempt record, signal-equation:** "Absolute signal change gives the claimed T1 order for gray matter only" and "Two published 3 T values are a variant with the same result". Under absolute change the published gray matter values also fail (0.154 against 0.164, cell 122). The second sentence is true only for the relative measure.

**Wording or precision**
- **Cell 65:** "The observed shares lie well above those values". Under (ii) this is 67.4 against 63.9%. Only averages over 200 shifts are printed, not their spread, so "well above" cannot be judged.
- **Cell 88:** "by 0.079 to 0.173 cycles, under both component readings". That range is reading (i). Reading (ii) gives 0.063 to 0.205 (cell 87).
- **Cell 78:** "on the code's axis … 8.3 to 12.3% in the subjects' own space". Variants on that axis reach 7.7% (code's filter) and 8.0% (five subjects) (cell 77).
- **Cell 97:** the later overlap is given as 0.052 and the chance as 0.016, but the 0.030 above chance uses 0.046 (segmented voxels only, cell 96). The record says this and the conclusion does not.
- **Cell 115:** "in both windows and in all five subjects". Cell 114 supports zone 1 above zone 4 in all five. Zone 1 is not the largest in IRIS 029 (ACA) or IRIS 009 (PCA).
- **Cell 153 and the zero-filled finding:** "three of the five". Cell 146 shows a fourth, IRIS 032, with up to 3% zeros at the last time point.
- **README:** "Vessel curves are stable". The regions and most voxels are. The PCA voxel is called a maximum in 10 to 13% of draws (cell 17).
- **Attempt record, fig2de:** the five separate seed values (43, 39, 42, 42, 43%) are not printed. Only the range is.
- **Attempt record, fig3d:** "A minimum in every one of 1000 draws", and the same in cell 39. The output is a rounded 0%.
- **Mislabelled-figures finding (minor):** cell 148 shows which files are identical. It does not show which one is wrong, or that the EPS files are distinct.

The README items described as done "while preparing, and not in the notebook" cannot be checked here. All other conclusions and notes match the outputs.

**My round-1 reasons.** They are stated faithfully, mostly verbatim and with light condensing. Two omissions:
- B11 also concerned fig6b-csf-separation, but its reason omits it. The response does address it.
- The cell numbers in the reasons are those of the first notebook, and the record does not say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 fig5a ceiling | Resolved. The ceiling (68.6–70.2%) and out-of-step values are printed. |
| B2 [SIGN] margin | Resolved as disclosure. The fig2de outcome is still disputed. |
| B3 fig2fgh reading (b) | Resolved in cell 21 and the notes. Not in the summary or README rows. |
| B4 circular split in fig7c | Resolved. White matter alone gives 211 and 142 ms. |
| B5 mean against median | Resolved. |
| B6 weak insula sign | Resolved. The right insula tie is new. |
| B7 chance overlap | Resolved, and the outcome changed. |
| B8 steps on the true axis | Resolved. Means now cover only the shared range. |
| B9 "misses some" | Resolved. |
| B10 alignment | Resolved. The text limits it to about half a second. |
| B11 voxel losses | Resolved. |
| B12 near-zero times | Mostly resolved. The sinus value of 0.016 is not flagged in the text. |
| B13 flow trace | Resolved. Only gray levels are set in the file (cell 44). |

**What remains and bears on a conclusion**
1. fig2de: partial or not reproduced.
2. fig2fgh: reading (b) needs a decision, because the paper's own wording gives partially_reproduced.
3. fig7c: the partial outcome rests on the circular reading alone. By anatomy, subject 2 leads by only 58–65 ms. This is disclosed.
4. fig6b: of 18587 fitted subarachnoid voxels in MNI, only 4399 have a mean slope of the maximum type (cell 72). The "later maxima" therefore describe about a quarter of that region, and no conclusion says so.
5. fig9a and fig9b: the mean curve changes type when one particular subject is left out. This is disclosed.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it.

- **Resting-state series missing (finding 1, `major`):** the rating is right, because it blocks a claim. Cell 145 shows no fMRI series or PPG, and the same files in 1.0.0 and 1.0.1.
- **Zero-filled averages (finding 2, `minor`):** the rating is fair. The zeros are visible in the curves, and no mean curve changes type when they are left out. Cell 146 shows them. Cell 2 shows the files are the same in both versions.
- **Other data findings:** `minor` is right for all of them.

## 5. Plots

I opened all 44 images. None contradicts the printed numbers.

**Misleading or hard to read**
- **Cell 20 (fig2fgh):** the green band shows reading (a), while the outcome rests on (b). The sinus minimum is not drawn.
- **Cell 23:** the bars are on a log axis with a cut base, so their lengths do not show the ratios. The legend covers the curves.
- **Cells 74 and 80 (maps):** most values lie near zero on a ±0.25 color scale, so they appear pale yellow or white. Early and late voxels can hardly be told apart, above all in cell 80.
- **Cells 74 and 80 (dot plots) and cell 50:** the scan colors have no legend.
- **Cell 136, right panel:** S1 and S2 are drawn but are not in the legend.
- **Cell 96, panel (b):** the late chance marker is for segmented voxels, while the late mean is for all voxels outside the ventricles.
- **Cell 6:** it plots only the 1 s shifts. The 0.25 s shifts that the text relies on are not shown.
- **Cells 29 and 100:** the legend covers data.

**Missing a reference or a plot**
- **Cell 64 (fig5a):** the deciding shares, their ceiling and the out-of-step values are not plotted.
- **Cell 77 (fig6a separation):** the paper's 20% is not marked.
- **Cell 117:** the comparison with means in both is not plotted.
- **Cell 122:** T2* and the absolute measure, which carry the caveats, are not plotted.
- **Cells 44 and 120 (blocked claims):** neither has a plot. The cingulate fall and the standard-error comparison could be shown.
- **Cell 145 (the `major` finding):** it has no plot and says why, which is appropriate.
