I wrote `claims/bierlich-2024.yaml` with 18 claims. The quote checker passes: 18 claims, 18 quotes, 9 statistical values, 0 problems. Nothing is committed.

**What I read**
- **Paper:** the version of record, as the open access text from Europe PMC (PMC11502411). That covers the main text, Methods, Tables 1 and 2 and the figure legends.
- **Supplement:** Data S1 (sections S1 to S8, with Tables S4.1, S7.1 and S8.1). I opened no PDF or figure.
- **Code:** the paper's scripts on OSF cw7n4, read on 2026-12-21. These are the subject-level FEAT setup files, the randomise scripts for every group test, and the brms rating model. OSF has no commit to record, so the file identifiers stand in. I opened no data files.
- **Shared code settings:** the code fixes things the Methods leave out, and the criteria use them:
  - the cluster-forming threshold is t = 3.1;
  - contrast 1 is the synchrony modulation, contrast 2 is the task, contrast 3 is motion quantity;
  - the synchrony value is centered within each subject;
  - which statistical mask each test uses;
  - the group coding of the rating model.

**Claims**
- All 18 have quotes; none rests on an inferred reading alone.
- 9 carry statistics. These are the randomise cluster-mass tests, at corrected p < 0.05, and the FDR-corrected structural comparison. The Bayesian rating results are posterior probabilities, not p-values, so they are recorded as expected values.
- All 18 have criteria, and 15 have expected values.
- Six are claims of absence, each judged on the paper's own test:
  - no group difference in synchrony modulation, in the region-of-interest (ROI) analysis and in the whole brain;
  - no region more active in autistic participants;
  - no effect of dyad composition;
  - no link between brain responses to observed synchrony and the synchrony participants produced themselves;
  - no structural differences.

**Details the paper leaves open, and the readings named**
- **Cluster matching:** a reported cluster counts as found if (a) its peak lies inside a significant cluster, or (b) a found peak lies within 8 mm of it.
- **Permutation seed:** randomise's default, as a standard choice. Corrected p is reported for every cluster so borderline ones are visible.
- **Voxel grid:** 2 mm, implied by the even-numbered coordinates and fMRIPrep's default output.
- **Methods against code:** the Methods say cluster mass for every group test, but the dyad-composition scripts use TFCE. Cluster mass is the main test and TFCE is run as a variant.
- **Brain responses against produced synchrony:** there is no script for this analysis. Readings are (a) the produced-synchrony value as a covariate on its own, with a separate slope per group for the group comparison, or (b) the same with group means added. Which per-dyad value enters is not stated.
- **Table 1 statistics:** the JASP priors aren't stated, so the defaults are used. The sampled Mann-Whitney Bayes factors get a tolerance of 0.15 log units, a choice of mine with the reason given in the file.
- **Structural comparison:** the FDR level isn't stated (Benjamini-Hochberg at q = 0.05 is used as a standard choice). The intracranial-volume correction has two readings: (a) divide by intracranial volume, or (b) regress it out.
- **TFCE leakage table (S4.1):** the paper doesn't say which contrast it comes from. I read it as the whole-brain synchrony test, because its maximum (6.29) matches that test's peak. Its caption says one cluster while the table lists three rows; the claim follows the largest.
- **Inconsistencies in the paper itself:**
  - The Results say all modulations were bilateral, but Table 2 shows the superior temporal cluster on the right only. The claim follows the table.
  - One coordinate in Table S8.1 (17, 76, 49 for left IFG) is not plausible, so that cluster is matched by label only.

**Missing data claims need**
- **Produced synchrony:** the brain-versus-produced-synchrony claim needs each participant's synchrony from the conversation task of Bierlich, Scheel et al. (2024). The paper gives no archive for it, so the claim is marked `data: elsewhere`.
- **Raw data on request only:** the paper says the full dataset is shared only on request. So these claims may lack inputs in the archive:
  - the Table 1 demographics;
  - the structural comparison, which needs the T1 scans or the pipeline outputs;
  - any analysis that needs the scans themselves rather than the subject-level maps.

  Whether the dataset holds them is for the author to check.
