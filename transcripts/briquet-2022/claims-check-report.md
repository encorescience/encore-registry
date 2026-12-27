**Checker:** `claims/briquet-2022.yaml: 40 claims, 40 quotes, 28 statistical values, 0 problems`, the same before and after my edits.

I checked every claim against the article text and the supplement PDF, including its two figures. I also recomputed the P values of the one sample t tests from the printed mean, SD and n. The file's notes on the paper's misprints hold. Each main finding has a claim, and no claim comes from outside the paper. No id, expected value, tolerance or recorded statistic changed.

**Changes to claims**
- **`supptable2-passive-mouse`**: the criterion said the Results place the table with the wild-type cells, but they name no genotype. It is now open, with two readings (WT only, or WT and KO together) and a rule for choosing between them.
- **`fig5b-sepsc-interval-rat`**: the statement gave a direction (longer intervals) that the paper does not state for this panel. I removed it. The criterion keeps the direction and says it is read from Figure 5(c).
- **`suppfig2-organotypic-calcium`** (and header O4): the figure marks baseline against washout as not significant, a pair that Dunnett against 3Cl-HBA does not test. The file now says so, and says the post hoc comparisons do not decide the claim.

**Changes to the header**
- **Software:** pCLAMP does have a version in the paper (10).
- **O5:** the axis of Supplementary Figure 2 reads "Spiking frequency" with no unit.
- **O8:** the note in Supplementary Table 2 that all parameters were tested in all cells used for analysis is now included.
- **Inconsistencies in the paper:** 57% male and 43% female cannot be shares of 17 patients. This bears on `fig6a-no-correlation-age-gender`.

**Still open**
- The main article's PDF is not under `paper/`, so no panel of Figures 1 to 6 was seen. The n per region in Figure 1(a), and any post hoc marks or axis units in Figure 6(j), could not be checked.
- The paper does not settle these points, and the file names them as open:
  - what the K-S tests were run on
  - the n of Figure 5(e), which is 7 in the legend but probably 13
  - the measure of sEPSC kinetics
  - the test behind the absent correlation with age and gender

**Ready:** yes. The `checks` entry is added with `ready: true`. Nothing was committed or pushed.
