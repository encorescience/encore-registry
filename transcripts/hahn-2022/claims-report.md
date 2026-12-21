I wrote `claims/hahn-2022.yaml`. The quote checker reports 32 claims, 30 quotes, 58 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC8860438, open access), including the main text, Methods, all figure legends with the figure supplements, and Supplementary file 1 (Tables 1 to 8). There was no PDF, so I saw no figures. The three equations for slope, intercept and task proficiency were lost when the text was extracted. The Figure 2C legend and the sentences around them fix what they compute: a least-squares line over the blocks of a test, with task proficiency as its value at the first block.

**Code:** the paper links no repository. It says its scripts are in the Dryad dataset itself, and I may not open the dataset's files, so I read no code. The author may read them and say which open details they settle.

**Claims:** 32 in total.
- **Quotes:** 30 have a quote. The other 2 are marked `inferred` because they come only from Supplementary Tables 1 and 2.
- **Statistics:** 21 claims carry the paper's statistics.
- **Expected values:** 21 claims have expected values. Where the paper gives a confidence interval or a standard deviation, that is the tolerance; otherwise it is 10%.
- **Criteria:** all 32 have one.
- **Coverage:** the claims cover the juggling ANOVAs and mixed models (Figure 2, Tables 3 to 6), the PVT checks, and the spectral, spindle-frequency, co-occurrence and coupling-strength comparisons between age groups (Figure 3 and its supplement 1). They also cover the coupling–behaviour correlations (Figure 3D, 3E) and their controls (per age group, NREM2 included, outlier removal, partial correlations, resampling, trait vs state).

**Details the paper leaves open, with the readings named:**
- **Sphericity correction** behind the fractional degrees of freedom: Greenhouse-Geisser or Huynh-Feldt.
- **Electrode neighbourhood for cluster tests:** a 10-20 neighbour template, or no neighbours (each electrode its own cluster).
- **Co-occurrence window:** an SO within ±2.5 s or ±1.25 s of the spindle peak.
- **Figure 2F sample:** the first retention interval for all 69 participants, or each participant's sleep interval.
- **Outlier rule:** 3 scaled median absolute deviations, 1.5 interquartile ranges, or 3 SD.
- **Electrode for Figure 3B, the time–frequency maps and the co-occurrence ANOVA:** Cz or C4, and C4 or the mean over electrodes for the ANOVA.
- **Sample for the proficiency vs first-block correlation:** all 69 participants, or the 67 in the ANOVAs.
- **Resampling in Figure 3–figure supplement 4B:** with or without replacement.
- **"Highly similar effects" in each age group:** the same sign only, or the same sign plus a significant cluster.
- **Covariates in Figure 3–figure supplements 3 and 4A:** read as the Table 7 measures, each partialled out in turn.
- **Filter types and orders** for the spindle band-pass and the 2 Hz low-pass are not given.

**Inconsistencies in the paper, noted in the claims:**
- Table 6 prints p = 0.011 for t(202) = 2.252, which gives a two-sided p near 0.025.
- The t(23) in Figure 3–figure supplement 2A implies 25 adolescents, and the paper does not say who was left out.

**Missing from the paper:** nothing that stops a claim. The figures themselves could not be seen. Three things a claim needed are not given:
- the covariates of Figure 3–figure supplement 3, shown only in the figure;
- the outlier rule;
- the scripts, which sit in the dataset.
