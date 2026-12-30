All 20 claims were tested and all 20 are reproduced, one of them on an assumption about how R² is defined. The entry passes its checks with 0 errors, the clean run succeeded, and the handover package is built. The work is not committed or verified.

The claims were tested on the authors' own deposited networks. The structural networks can't be rebuilt because the images are not in the dataset, so these outcomes cover the analysis from the networks onward.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `network-density` | reproduced | medians 0.200 and 0.240 (0.20, 0.23); the mean effective density, 0.276, is outside tolerance |
| `ji-median` | reproduced | 0.252, quartiles 0.213 to 0.284 (0.25, 0.20 to 0.29) |
| `fig4a-ji-above-chance` | reproduced | 13 of 13 patients, largest p 1.3e-20 |
| `fig4b-seeg-more-effective` | reproduced | 8 of 8; patient 8 is close to zero |
| `fig4b-ecog-ratio-varies` | reproduced | three positive, two negative |
| `fig5-example-patients` | reproduced | 0.365 and 0.213 (0.36, 0.21) |
| `fig6-degree-correlation` | reproduced | 9 of 13, with the same four exceptions |
| `figs5-betweenness-correlation` | reproduced | 4 patients, 3 after correction |
| `fig7-icc` | reproduced | 0.372 (0.37) |
| `fig7b-ecd-predicts-scd` | reproduced | 0.125, p = 0.0055 (0.13, p = 0.0054) |
| `fig7b-np-predicts-scd` | reproduced | -0.133, t = -3.47 (-0.13, -3.47) |
| `fig7b-model-r2` | reproduced, assumed | 0.036 and 0.421 (0.04, 0.42) |
| `fig7a-soz-vea-not-predictors` | reproduced | p = 0.40 and 0.96; same order of removal |
| `fig7a-final-model-eleven-patients` | reproduced | 0.144 and -0.133, both p < 0.05 |
| `figs1-np-structural-degree` | reproduced | 10 negative, 1 positive (10, 1) |
| `figs2-np-effective-degree` | reproduced | 12 negative (12) |
| `figs3-vea-distribution` | reproduced | 81% of areas are 48 to 64 mm³ |
| `figs4-vea-structural-degree` | reproduced | 11 uncorrelated (11) |
| `soz-share-of-nodes` | reproduced | 18.0%, quartiles 6.6 and 23.4 (18%, 7 to 25) |
| `soz-low-node-proximity` | reproduced | 8 of 11 patients; 69% of the onset zone nodes |

## 2. Dataset, assumptions and questions

**Checks that passed**
- The effective networks rebuild exactly from the deposited, visually checked responses.
- For one stimulated pair in each of the 18 runs, the response amplitudes come back from the raw recordings with no difference.
- The refitted models return the authors' deposited t-values to within 1e-7.

**Problems in the data**
- **Major:** the diffusion MRI, T1 and CT images are missing.
- **Major:** patients 9 and 13, whose seizure onset zone was not determined, have every electrode marked "no".
- **Major:** sex is reversed against Table 1 for patients 12 and 13. Age is also one year lower for patients 2, 5 and 10.
- **Minor:** 12 contact areas exceed the stated 64 mm³ maximum, and one is 0.
- **Minor:** the low and high filter cutoff columns are swapped.
- **Minor:** the response files of seven patients name another patient's recording inside.
- **Minor:** the derivatives have no description, and the structural files have no electrode names.

**Problems in the paper**
- The p < 0.0001 printed for node proximity is 0.00055, including in the authors' own output.
- The Figure S5 legend counts three positive correlations, but one of the three is negative.
- The table given to the model counts each electrode's zero distance to itself. This changes no outcome.
- The 18% onset zone share counts patients 9 and 13 as having none.

**Assumption, and the question for the authors:** how were the marginal and conditional R² computed? I assumed the usual variance ratios. Under another definition, squared correlation, the marginal value would be 0.006, outside tolerance.

**Questions to a reader:** none.

## 3. Protocol points

1. **Deposited results.** The protocol does not say how to treat authors' result files such as `output_LMM_model.csv`. I computed everything again and used that file only for comparison.
2. **Derived data as the starting point.** There is no outcome label for claims that can only be tested from derived data. I recorded this as a deviation on each claim it affects and in the README.
3. **Conflicts between file and paper.** The severity table does not cover a conflict where neither source can be shown right (the sex and age mismatch). I used the "at most major" rule.
4. **Readings that disagree.** "The outcome is the one they all give" sits awkwardly with criteria that accept a match under any one reading (`network-density`, `soz-share-of-nodes`). I followed the criterion and showed every reading.
5. **Variants listed only in the claims file's header.** It is unclear whether these must be run. I ran the network from the detector alone. I did not rerun the detector with the Methods' baseline and reference, which means streaming most of the 48 GB; the notebook summary says so.
6. **R packages.** Nothing says how to handle a method that exists only in R when the environment is Python only. I wrote the Jaccard test and the mixed model in Python. The Jaccard code agreed with the package's compiled source on moderate p-values, but differed in one extreme tail (2.7e-8 against 7.3e-8). That comparison was done outside the notebook.

## 4. Runtime and failures

The notebook runs in 93 s, and the session ended at about 23:45 UTC, well inside the limit. These failed and were fixed:
- The first full run stopped on a wrong column name.
- The first attempt record was invalid YAML.
- The recording check first missed patient 7, because I averaged ten pulses per pair where the authors' code uses that run's median of 12.
