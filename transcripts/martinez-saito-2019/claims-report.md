I wrote `claims/martinez-saito-2019.yaml` with 31 claims. It passes the schema, and the checker finds all 31 quotes word for word. It still exits non-zero on two p-values, 6e-08 and 5.4e-06. The paper prints these as "6*10 ‐8" and "5.4*10 ‐6", a form the checker does not parse; I confirmed both by reading.

**Text read**
- I read the version of record (PMC6899836): main text, Methods, Tables 1 to 4 and figure legends.
- The one supplement supplied is the peer-review file, which I read in full.
- I read the paper's code at commit 6c4b22a: the README and `src/` only. It has no fMRI code and no scripts for the behavioural statistics.
- I did not open the repository's behavioural tables, except that one command printed the column header line of `data/data.csv`. No criterion uses it.

**Counts**

| Item | Number |
|---|---|
| Claims | 31 |
| With quotes | 31 |
| With criteria | 31 |
| With statistics | 17 (28 entries) |
| With expected values | 12 |

**Details the paper leaves open, with the readings named**
- **Subjects:**
  - The Methods say 27, but the transaction counts and the ANOVA imply 47, and the correlations and Table 1 imply 29.
  - Readings: 27, 29, or every subject in the dataset.
- **Update rule of the best model:** the printed equation contradicts the paper's own account. Readings: the code's rule, or the rule as printed.
- **DS signal:** the sign of the pseudo-RPE, or accepted against rejected.
- **Z-scoring:** over all subjects pooled, or within subject.
- **DL compliance:**
  - It is never defined, so three readings are named.
  - The two conditional counts sum to 2015 trials, not the 2115 used for the overall rate.
- **Cluster extent:** the Methods set 10 voxels, but the tables list smaller clusters. Readings: 10 voxels, or no extent.
- **Behavioural measures:**
  - time variable in the mixed models
  - first-trial definition
  - profit average
  - handling of trials with no bid
- **fMRI choices:**
  - SPM orthogonalization
  - sign of the preferred bid value effect
  - direction of the Figure 4C contrast
  - model-comparison mask and pooling
  - ANOVA error term
  - GLM for Figure 6

Some decision rules are my own because the paper gives none, and each is marked as such in the file. They cover matching clusters by atlas label, skewness signs, simulated learning speed, the parietal t test and the anterior/posterior striatum split.

**Missing from the paper**
- **Pilot buyers:** no test is named for the claim that they behaved "indistinguishably", so it is marked `methods_underspecified`.
- **Striatal masks:** the manual masks are not in the sources I read, so atlas labels stand in as an assumption.
- **Files not supplied:** three of the four supporting files and the article PDF. Figures were read from legends only, and no claim rests on the missing files.
- **Dataset accession:** the paper cites OpenNeuro ds001966, while the registry lists ds003012. Someone should confirm these are the same data.

**One caution for the author:** the DL fits use probability densities and the RL fits use bin probabilities, which favours DL in the BIC comparison. The file asks for a corrected comparison as a variant.
