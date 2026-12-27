`claims/curic-2024.yaml` is ready for an attempt. I marked it `ready: true` and logged every change under `checks`. No claim ids changed, and nothing was committed.

**Checker:** `51 claims, 50 quotes, 5 statistical values, 0 problems` (50 claims before the check). I also read the paper's code at the recorded commit and the supplement's figures. The figure values used as expected values match.

**Changes by claim**
- **`table1-surgical-not-scale-free`**: added. The loss of scale-free statistics under surgical-plane isoflurane and ketamine is a headline result and had no claim.
- **Four scaling-relation claims**: "standard error" is now "sigma", the paper's word.
- **`lowdose-scaling-relation`**: the counts 6/6, 5/7 and 3/3 are now expected values. The criterion had accepted any "most, but not all" result for ketamine.
- **`fig2d-lowdose-ks-distance`**: no longer requires quiet wakefulness to rank below isoflurane, which the paper calls similar.
- **`fig2b-lowdose-pcf-unchanged`, `isoflurane-larger-radius-no-change`**: wording now matches the paper ("no significant").
- **`fig4-ketamine-maps`**: the low-dose half of the statement is now quoted and judged.
- **`fig4-pentobarbital-maps`**: the share of initiations in the secondary somatomotor area is now reported.
- **`table1-lognormal-comparison`**: the note on its source is corrected, and the single awake-like ketamine recording is judged on sign only.
- **`tables2-exponential-alternatives-worse`**: I replaced an ordering the paper never states with its stated finding that the log-normal is the closest alternative.
- **`tables1-concatenated-exponents`, `pentobarbital-dose-independent`**: rules that are not in the paper are now called assumptions.
- **`figs8-anesthetic-ei-balance`, `figs13b-box-scaling-conditions`**: parts of the findings missing from the statements were added.
- **Header**:
  - Added readings for the exponent errors of a single recording, the minimum avalanche size where no power law fits, and the pixel grid of the 100-pixel limits.
  - Added a 256 x 256 grid variant and two more inconsistencies within the paper.

**Still open**
- The main text's figures were not supplied, so claims on Figures 1 to 5 were checked against text and legends only.
- The paper does not name the pentobarbital dose behind p = 0.004, so both readings stay.
- The paper and code do not give these details, so the file lists the possible readings:
  - which comparisons the Bonferroni-Holm correction covers
  - the common domain for the KS distances
  - how the partial correlation is regularised
  - a numerical rule for awake-like recordings
- Findings the paper judges by eye rest on this file's own working rules, such as phase-space shapes, shuffled distributions and map resemblance.
