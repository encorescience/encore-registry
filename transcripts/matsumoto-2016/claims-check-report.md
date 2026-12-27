`claims/matsumoto-2016.yaml` is **ready for an attempt** (`ready: true`). I made corrections to eight claims and the header, and nothing is committed.

**Checker result:** `42 claims, 42 quotes, 48 statistical values, 2 problems`

The two problems are the same before and after my edits, and they are not errors in the claims. The checker does not find p = 0.0002 (`fig2h-mixed-cs-population`) or p = 0.0007 (`fig6-anticipatory-blinking`, animal F). I confirmed both by reading: the legends print 2.0 × 10⁻⁴ and 7.0 × 10⁻⁴. The command will still report problems for this file.

**Changes**
- **Header:** the paper used 15 mice, 14 with spike recordings and 8 with video. I read the linked code again and added a second way it differs from the Methods, in how it fills holes in the eye patch.
- **`fig1-identified-neurons`:**
  - Added the 176 recorded neurons to `expected`.
  - Added the Methods' second inclusion rule (same tetrode, in or between sessions with identified neurons).
  - Named the SALT windows as not given in the paper.
  - Corrected the panels in the source.
- **`fig2fg-mixed-cs-intermediate-neurons`:** the paper does not define "intermediate" for a neuron. It is now named as open, with two readings.
- **`fig5s1g-inhibited-share-by-context` and `fig5s1h-air-puff-below-nothing-share`:** the legends do not state the direction. The criteria now say it is read from the Results, which the sources cite.
- **`fig5s2-late-inhibition-below-baseline`:** "most" is now "many", as the paper says.
- **`fig6-anticipatory-blinking`:** the Methods and the code differ on the eye threshold. The Methods now come first, with the code's threshold as a variant.
- **`fig6s4-licking-by-reward-probability`:** the direction rested on a sentence that compares licking with blinking. It now rests on the Figure 6F legend.

I found no main finding without a claim, and no claim from outside this paper. The printed t-test and correlation p-values I recomputed agree with uncorrected two-sided tests within rounding. The chi-square values match the counts given.

**What remains open**
- There was no PDF, so anything shown only in the figures is unchecked. This includes which bracket carries which t value in Figures 2E and 2H and in Figure 6, figure supplement 2I.
- The 75% cut-off for "vast majority" and the rules for partial outcomes are the file's own choices, not the paper's.
- The paper does not say where Bonferroni correction was applied, so the criteria use none.
