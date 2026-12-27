The claims file is **ready for an attempt**. I made corrections to eight claims and the header, and left four points open.

**Checker:** `claims/chowdhury-2020.yaml: 19 claims, 19 quotes, 2 statistical values, 0 problems` (same result before and after my edits)

I checked every claim against the paper text, the authors' code at the cited commits, and the published figures behind the by-eye readings. All expected values, tolerances and statistics stand. The paper's main findings each have a claim, and none comes from outside the paper.

**Changes, by claim**
- **Header:**
  - Moving the origin to the shoulder is harmless only if the shift is fixed, so subtracting a moving shoulder marker is now a variant.
  - The code's search for bump onset starts 50 ms before the bump; this was missing.
  - Limits the paper does not give (10%, half, a quarter, one standard deviation, medians) are now labelled as this file's own.
- **`fig1-receptive-field-maps`:** the file said only Figure 1 gives the array orientation, but the code does too, and its comment disagrees with the figure by 180 degrees. Direction now counts when the orientation can be fixed.
- **`fig4-whole-arm-fits-better`, `fig6-tuning-curves`:** the statements now say "significantly", since the paper counts significant differences.
- **`fig5-consistent-across-workspaces`, `fig8-hand-speed-similar`:** added the outcome for when only one of the two readings holds.
- **`fig9-whole-arm-fits-better`, `fig11-separability-vs-consistency`:** added how the code treats infinite pseudo-R2 values.
- **`app1-fig1-hand-only-beats-egocentric`:** the code skips the shift to the shoulder that the Methods state, and the Methods do not define the spherical velocity. Both are now stated with variants, and the size of the predicted shifts is reported.

**Still open**
- The paper does not say which marker is the shoulder, or whether the stored markers are already centred on it.
- The 180-degree disagreement in `fig1-receptive-field-maps` needs the mapping files, which I did not open.
- "Just as much", "similar", "many", "comparable" and "generally small" have no measure in the paper, so outcomes that depend on them rest on assumptions.
- The text assigns the Figure 8D session to Monkey C and the legend to Monkey H. No claim depends on it.

I added the `checks` entry. Only the claims file was edited, and nothing was committed or pushed.
