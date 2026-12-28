I wrote `claims/mughrabi-2023.yaml` with 28 claims. The quote checker found every quote and reported one problem, so it exits non-zero. The problem is p = 0.026 (blood against PBS), which is printed only inside the Figure S1a image; I confirmed it by reading that image.

**Text read**
- I read the version of record from Europe PMC (PMC10583388), including Methods, legends and the Discussion.
- I also read Additional file 1: the Supplementary Methods and the Figure S1 image.
- I read the MATLAB files of the linked repository, `mgerber000/SpleenFSCV`, at commit cc9ae17. It holds the pipeline from raw sweeps to oxidation charge (Qo), but no code for the statistics, the fits or the vagotomy comparisons.
- I did not open the SPARC files, or the data and parameter files in that repository.

**Counts**

| Field | Claims |
|---|---|
| Quote | 28 |
| Criterion | 28 |
| Expected values | 5 |
| Statistics | 3 |

The p = 0.010 for spleen against blood was also read from the Figure S1a image. The checker passes it only because the text prints 0.01 for another test.

**Missing from what was supplied**
- **Main figures:** there was no PDF, and my attempts to fetch one from the publisher and Europe PMC failed (503 and 403). Any p and r² values printed only in Figures 2b–d, 3b, 3g, 4c–e, 5b and 5c are therefore not recorded. The criteria use the tests the paper names, and none depends on those values.
- **Sham animals in Figure 5b:** the text does not give their number.

**Details the paper leaves open, with the readings named**
- **Recording that stands for an animal:** highest intensity or largest signal, the mean over recordings, or (for reserpine) the intensity common to both groups. For lidocaine, the recordings next to the application or the means before and after.
- **Post hoc test after ANOVA:** Tukey-Kramer (the MATLAB default) or Bonferroni.
- **Unpaired t test:** equal variances (the MATLAB default), with Welch as a variant.
- **n in Figure 3g:** animals or recordings.
- **Conditions in the Figure 4 ANOVA** (peak current and Qo): with or without saline.
- **Peak oxidation current:** the maximum trough-to-peak current (Methods) or the current at the oxidation potential (code).
- **Sub-threshold injections in Figure 1d:** entered as zero or left out.
- **Heart rate and breathing responses:** the mean change or the largest change during the 10 s train.
- **"Within seconds":** under 10 s or under 60 s.
- **TNF "similar to sham":** at or above the lowest sham value, or at or above the sham mean minus one SD.
- **Power fit for the 40% of variance:** a·Qo^b + c, a·Qo^b, or the square of Spearman's rho.

**Points for the second reader**
- **Method and code disagree:** the supplement smooths the current over 10 s before integrating and sets Qo to zero when no signal is found. The code does not smooth, and returns NaN. The criteria follow the supplement, with the code's choices as variants.
- **My own choices:** the paper gives no fraction of animals for several claims, so the "most animals" rules are mine. So is the 2 SD rule for a change in breathing, which the file marks as such.
