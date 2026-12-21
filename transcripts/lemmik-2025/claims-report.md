I wrote `claims/lemmik-2025.yaml`, and the quote checker passes with 0 problems: 22 claims, 22 quotes, 21 statistical values checked.

**Text read**
- **Paper:** the version of record, open access from Europe PMC (PMC12646079), including Methods, figure legends and Tables 1 to 3.
- **Supplement:** the full 19-page PDF (supplemental methods, Supplemental figures 1 to 12, Supplemental tables 1 to 6). I extracted its text with pypdf, which I installed in the temp directory. I looked at Supplemental figure 5 as an image; its regions are not labelled.
- **Code:** the GitHub repository hannalemmik/C3ar1_longitudinal_MRI_paper_2025 at commit 5eb7c86. It holds the figure notebooks with their printed outputs, which I read. It does not hold the MRI preprocessing, template, Jacobian or FSL randomise steps; the paper says those scripts are "available upon request".

**Which claims the dataset can test.** ds006670 holds only Cohort 2: adult in vivo structural and diffusion MRI, 38 subjects. Three claims use it (`data: dataset`):
- `c2-tbm-no-genotype`: no genotype difference in regional volume.
- `c2-sex-regional-volume`: sex differences in regional volume (Supplemental figure 5).
- `c2-fa-null`: fractional anisotropy (FA) shows no genotype difference ("null results").

The other 19 are `data: elsewhere`:
- Cohort 1 MRI is on OpenNeuro ds006663, which the registry does not list for this paper.
- The behaviour data are videos on Zenodo.
- The qPCR and PPI (prepulse inhibition) tables are in the code repository.

**Counts:** 22 claims, all with quotes; 13 with statistics, 20 with criteria.

**Details the paper leaves open, and the readings named**
- **Cohort 2 statistical design** (structural claims): the paper does not say which covariates the genotype and sex contrasts used.
  - Genotype: genotype alone with sexes pooled (Cohort 2 was powered "with sexes combined"), or genotype with sex as a covariate.
  - Sex: sex alone, or sex with genotype as a covariate.
- **Smoothing of the Jacobian maps:** not stated. The main reading is none; a one-voxel Gaussian is a variant. TFCE parameters are taken as the FSL defaults, a standard choice.
- **Test for Cohort 2 FA:** the paper names none. I used the two Cohort 1 tests together: voxel-wise randomise with 5000 permutations, and a mixed ANOVA on the 12 white-matter region medians listed in the code. The paper's in-house 72-region atlas is not public, so mapping those regions to the nearest Allen atlas regions is an assumption.
- **Sex-separated connectivity model** (Supplemental table 2): it is not stated whether the model runs on the area under the curve or on the ten sparsity values; both are named.
- **Disagreements between sources:**
  - The Methods name NetworkX for the graph metrics, but the code uses bctpy.
  - For the network analysis, the Methods name t tests with BH correction, but the Figure 5C legend names mixed models with Bonferroni.
  - In each case the criterion follows one source and names the other as a variant.
- **Likely typo:** Figure 2B prints the interaction as P = 0.76, which does not fit F = 3.26 on 1 and 65 degrees of freedom; the code prints 0.076.

**Missing from the paper**
- **Cohort 2 total brain volume:** the paper reports no test. The genotype ANOVA printed by the code (F = 1.31, p = 0.26) is named only as a variant in the criterion, not as an expected value.
- **Sex-difference regions in Cohort 2:** Supplemental figure 5 does not label its regions, so the claim is judged on whether significant regions appear in each direction, not on which regions they are.
- **Behaviour claims:** they need CleverSys tracking, which cannot be rerun from the videos as they are.
