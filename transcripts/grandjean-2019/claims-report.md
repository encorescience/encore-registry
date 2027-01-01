I wrote `claims/grandjean-2019.yaml` with 33 claims. It matches the schema and every quote is found word for word. The checker still exits non-zero, because it can't find 9 p-values in the article text. They appear only in the supplement (3 in the Supplementary Fig. 8 legend, 6 inside the Supplementary Fig. 12 image), and I confirmed each by reading.

## Text read
- **Article:** the PubMed Central full text (PMC6341094), including the Methods.
- **Supplement:** the 16-page Supplementary Information and the Reporting Summary.
- **Figures:** the article PDF was not under `paper/`, so I downloaded the open-access version from the publisher to read Figures 2 to 5.
- **Correction:** the 2021 correction changes authorship, funding and a permit number, not results.
- **Code:** the paper links no analysis code of its own. I read BROCCOLI, the fMRI tool it names, at commit `90da158` (2015-09-11). It fixes the response function, the detrending, a cluster-defining threshold of t = 2.5 and one-directional tests.

## Counts

| Item | Claims |
|---|---|
| Quotes | 30 (the other 3 are marked `inferred`, stated only in supplement legends) |
| Statistics | 14 |
| Criteria | 22 |
| Expected values | 10 |
| Need outside data (`with_inputs`: region atlas or Allen maps) | 19 |

The 11 claims without a criterion are histology or electrophysiology. By its archive description, the dataset holds only fMRI.

## Details the paper leaves open
- **Region masks:** none are given. Use deposited masks if there are any, otherwise Allen atlas structures.
- **Region-wise test:** not named. Either a two-sample t-test or a permutation test with gender as covariate.
- **The 10 ChR2 mice in Figure 2:** either the 4 controls plus the 6 laser-power mice, or every eligible mouse.
- **Scans in ChR2 against eYFP:** either averaged per session or all entered.
- **"Non-responder" exclusion:** no rule is given. Either all deposited mice, or without those the dataset marks as excluded.
- **Percent-change baseline:** either the volumes before the first block or the scan mean.
- **First-level contrast:** the block weights and percent scaling are not given. The criteria use the mean of the six blocks.
- **Frame-wise displacement:** no formula or set of scans is given. There are two readings of each, and the 5 mm radius is my assumption.
- **2.6% to 1.7% adaptation:** the protocol, region and baseline are not stated, with two readings of each. Figure 2a favours the short protocol.
- **Rebound overshoot:** no measure or window is given. The baseline is my assumption, and it is read on each protocol.
- **Allen expression measure:** energy, density or intensity.
- **"Responding" regions in Figure 4c:** either all 39 or only those with a significant control response.
- **Smaller choices:** the BOLD map threshold, the test for the eYFP mice, the form of the laser-power ANOVA, the test on normalised responses and the extent of "peri-hippocampal" cortex. Each is handled in its claim.

## Inconsistencies in the paper
- **CBV against BOLD:** the gain is "seven-fold" in the Results and "nearly 10 fold" in the supplement, while the drawn traces suggest about 4.5. The criterion accepts 7 or 10, each ±10%.
- **5-HT2C:** its correlation is positive, opposite to 5-HT1F and 5-HT2A. Only Supplementary Fig. 12 shows this.
- **Fluoxetine contrast:** the direction is printed as "<" in Figure 5 and ">" in Supplementary Fig. 15. I followed Figure 5.

## Missing
No text a claim needed was missing. The paper does not supply the region masks, the exclusion rule or its analysis scripts. I left out the comparison with the chemogenetic maps of reference 8, because the paper gives no measure or test for it.
