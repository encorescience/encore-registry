I wrote `claims/kobayashi-2022.yaml` with 25 claims. The checker finds all quotes and statistical values and reports 0 problems. Nothing was committed.

**Text read**
- **Paper:** version of record from PubMed Central (PMC9295729), with Methods, and the SI Appendix (Figures S1 and S2, Table S1). The supplement came only as a PDF, so I extracted its text to a temporary file for the checker. To re-check the SI quotes, that text has to be extracted again.
- **Code:** the OSF project's code folder holds one script, `choicecorr_permutation.m`, which makes Figure 1C. There is no code for the fMRI analyses. I did not open the OSF data folder or the dataset.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With a quote | 24 (Table S1's numbers are `inferred`) |
| With statistics | 21 |
| With a criterion | 25 |
| With expected values | 8 |

All 25 are `with_inputs`, because every analysis uses warmth and competence ratings from an earlier online sample.

**Details left open, with the readings named**
- **Rating consistency (S1):** raw averages, or ratings z-scored within each participant.
- **Permutation tail:** the Methods do not state it. The printed P values are one-tailed, but the code as posted counts the opposite tail for negative correlations. The criteria follow the printed values. For the equal-allocation trials, one-tailed and two-tailed are both named.
- **Trait searchlight:**
  - character count of the whole line or the group name
  - residual covariance from both runs or the training run
  - gray-matter and group masks
  - whether the temporal derivative's coefficients are used
  - how near a cluster must lie to the printed peak (contains it, or within 10 mm)
  - the shrinkage target and weight, which are open with no readings named
- **Table S1:** whether T is the cluster's largest or the value at the TFCE maximum; 2 mm voxels are assumed.
- **Absence in medial prefrontal cortex and hippocampus:** the paper gives no region bounds. Harvard-Oxford labels are an assumption, with two readings for the prefrontal region.
- **Neural and choice correlation (Figure 3B):**
  - character count partialled out or not
  - whether a participant can be paired with their own data
  - missed trials
  - participants with constant choices
  - what to do if no OFC cluster is found

**Missing from the supplied material**
- The reference list, so the distance formula (ref. 42) and shrinkage method (ref. 94) could not be identified.
- The ratings file `wc.txt`, which is not in the code folder.
- The main figures as images, so the mean correlations in Figure 3B are not recorded.
- Any statement of which archive holds the choice data.

**Inconsistencies in the paper, noted in the file**
- The equal option is on the left in the Methods, but the code reads the alternative from the left-hand columns.
- The S2a legend gives one payoff as $20-$6, where the Methods and code have $20, $5.
- The values printed for the 14-6 payoff are identical to those for all advantageous trials together.
- The S2b legend says the competence effect was stronger than warmth for all three payoffs, but P is below 0.05 only for 5-20.
