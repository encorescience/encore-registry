I gave the one paper the archive links to OpenNeuro:ds006670 the verdict `partial`. The match file passes validation.

**doi:10.1093/braincomms/fcaf422** (Complement receptor *C3ar1* deficiency, Brain Communications): **partial**
- **What decided it:** the paper's Data availability section names this dataset as one cohort's data: "https://openneuro.org/datasets/ds006670/versions/1.0.0 (Cohort 2, ...)".
- **What this dataset holds:** the MRI of the second cohort, adult mice scanned in vivo with structural and diffusion MRI. That matches the archive metadata: 38 mouse subjects with T1w, T2w, PDw, MTw and DWI scans.
- **What can be tested here:** only the Cohort 2 results. These are the null genotype effect on regional brain volume and the adult sex differences in Supplemental Fig. 5. The paper leaves out Cohort 2 fractional anisotropy "for brevity (null results)".
- **Where the rest of the data are:** most of the paper's findings rest on Cohort 1, whose MRI is in OpenNeuro:ds006663. That covers the longitudinal adolescent and adult scans, the ex vivo structure, fractional anisotropy and BOLD connectivity. The behaviour videos are in Zenodo 17100928, 17107902, 17113481 and 17113949. All five are listed under `data_in`.

I kept the `checks` block the script wrote.
