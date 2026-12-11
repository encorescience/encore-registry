I wrote `claims/joshi-2026.yaml`. The quote checker reports 29 claims, 29 quotes, 28 statistical values and 0 problems. Nothing is committed.

**Text read:** the eLife Reviewed Preprint v1 (January 15, 2026, "Not revised"), taken from the publisher's HTML. It has the Results, Discussion, Methods, the legends of Figures 1 to 5, and the legends of Supplementary Figures S1 to S5. The supplement is only those legends. There was no PDF. Two equations did not survive extraction (the chance distribution of outbound repeats, and posterior entropy); I took both definitions from the code.

**Code read:** github.com/LorenFrankLab/ms_stim_analysis at commit 4c959d5. It holds the analysis tables, one notebook per figure panel, and the W-track logs of the four control rats taken from Joshi et al. 2023.

**Counts:**
- 29 claims, all with quotes, none inferred.
- 18 carry statistics, 9 carry expected values, and all 29 have a criterion.
- 28 claims use the dataset alone. One claim uses outside data (`with_inputs`): fig3b, outbound learning, which needs the 2023 control rats' logs from the code repository. A test on this study's 4 against 4 rats is named as a variant. fig3d (inbound learning) uses the same 8 against 4 comparison but is not marked `with_inputs`; it probably should be.

**Details the paper leaves open, and the readings named for each:**
- **Performance accuracy (Fig 3B, D):** the code's fraction correct over the first 100 trials, or the fraction over all trials.
- **The R2 = 0.10 in Fig 2D:** whether it belongs to the targeted or the control group.
- **Place-field unit selection for the cross-correlations:** the Methods' coverage limit (50% HPD within 40 cm on the linear track, 100 cm on the W-track), or the code's parameter sets.
- **Which interval the R2 values of S3D/E belong to:** stimulation-off, stimulation-on, or both pooled.
- **Speed and occupancy medians (Fig 3F):** outbound trials only, or all trials. The control occupancy is printed as median 0.7 s with IQR 1 to 1.7, which is impossible. The readings are 0.7 s as printed, or 1.0 s with the bounds swapped.
- **Fig 1G:** how the onset of the theta reduction is defined (two envelope readings).
- **The Fig 5B mixed models:** the stim-on minus stim-off difference against group, or rate (or length) against group times interval. No such model exists in the code.
- **Fig 5D:** whether "concentration around 10 m/s" means the median or the mode.
- **Fig 4C, D, G, H:** "modulation" is read as the peak-to-trough range of the mean trace.
- **S3G:** max |distance| (Methods) or max minus min (code). The paper names no test, so a t-test is used.
- **S2A:** the paper names no test; the readings are the Rayleigh test or the code's formula.
- **S4:** the spectral peak must lie within 1 Hz of the drive frequency, set by the 1 s Welch window.
- **Fig 5C:** no test is given; the criterion uses overlapping per-animal ranges plus a chi-square or mixed-model check.
- **Running velocity:** whether slow samples are included.
- **SWR length:** the legend says paired t-tests, the code uses unpaired ones.

**Where the paper contradicts itself or its code:**
- **Theta-peak bands (Fig 4I):** the legend gives 8–12 against 4–8 and 12–15 Hz; the Methods and code give 6–10 against 2–6 and 10–14 Hz. The criterion follows the Methods and names the legend's bands as a variant.
- **Speed main-effect p (Fig 3F):** the text gives 0.68 and the legend 0.61.
- **Choice-point occupancy model:** the code groups by treatment, not by animal, which makes the model degenerate.
- **Chance band resamples (Fig 3E):** the paper says 1000, the code uses 10000.
- **Notebook bugs:**
  - S1 prints the 10 Hz result at every frequency.
  - The 2023 rats' epochs are reordered by an in-place sort.
  - The Fig 4 bootstrap p-values come from a variable the notebook never defines.
  - The Fig 5B model p-values (0.929, 0.426) cannot be traced in the code.
  - The Fig 5D model prints 0.384, not 0.253.

  Each is named as a variant; none is used as the main method.

**Missing from the paper:**
- There is no code for the running-velocity t-test.
- No equations survived extraction.
- The tenth rat (Rat D) and the four Joshi et al. 2023 control rats are not in DANDI:001634, which lists 9 subjects.

No claim needed a missing Methods section or supplement.
