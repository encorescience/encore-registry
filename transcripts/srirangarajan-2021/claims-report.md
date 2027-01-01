I wrote `claims/srirangarajan-2021.yaml`. The quote checker passes with 0 problems.

**Text read**
- **Main text:** the PubMed Central full text (PMC8626533), with Methods, legends and Tables 1 to 3.
- **Supplement:** NIHMS1756243, Tables S1 and S2 and the images of Figures S1 to S5.
- **Code:** four R Markdown files in OSF project `pef8g`. I did not open that project's data folder or look at the dataset's data.

**Claims**

| | Count |
|---|---|
| Total | 27 |
| With a quote | 26 |
| With an `inferred` note (Table S2 values) | 1 |
| With statistics | 18 |
| With expected values | 11 |
| With a criterion | 27 |

Eighteen claims rest on the 12-subject experiment. Nine are meta-analysis claims, marked `data: elsewhere`.

**Points the code or supplement settled**
- The MPFC "gain versus nongain outcome" is +$5 hits minus +$5 misses.
- Multi-band factor is a numeric predictor, tested by likelihood ratio.
- The mediation uses detrended temporal signal-to-noise ratio (TSNR).
- I read the printed "std. ß" values as t values, so they are recorded but not required to match.

**Details left open, with the readings named**
- **Group Cohen's d:** condition SDs or paired-difference SD. Table S2 supports the first.
- **Per-subject d in the mediation:** SD over single samples or over trial averages.
- **Outcome contrast:** two alternatives to hits minus misses.
- **Run order:** a number or a category.
- **Three-SD rule:** per run or over all subjects.
- **1 mm motion rule:** combined motion or any one translation.
- **First 100 volumes:** before or after the calibration volumes are dropped.
- **Detrending before TSNR:** with or without, for the maps and the mediation.
- **NAcc mask:** most likely label or probability above 0.5.
- **Filter model:** coding of the filter, and contrast or d as the outcome.
- **Meta-analysis:** weighting, form of the band test, which outcome regions count, how the Egger slopes are compared, and type of correlation.
- **Findings judged by eye:** the 1 Hz peak and the Figure 4 maps have no stated rule. My rules for them are operational, so those outcomes rest on an assumption.

**Missing or inconsistent in the paper**
- The images of Figures 1 to 5 were not supplied, so no values were read from them.
- The preregistration page was behind a browser check and was not read.
- There is no code for preprocessing, effect sizes, whole-brain maps, filtering, downsampled mediation or the meta-analysis.
- The peak coordinates behind one meta-analysis claim are not in the paper or supplement.
- The sentence on the direct effect repeats the total effect (−3.25). Only Figure S5 gives a direct effect, −0.62, and that is for downsampled TSNR.
- The printed r and t for voxel size disagree, so that r is not a target.
