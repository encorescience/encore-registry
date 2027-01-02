The file is **ready for an attempt**, and I marked it `ready: true`. No statement, claim id or reported value needed changing.

**Checker:** `claims/yang-2025-differential.yaml: 38 claims, 38 quotes, 70 statistical values, 0 problems`

I also compared all 48 z and p pairs with Tables 1 and 2 by script, and none differ. `paper/` has no PDF, so I fetched the publisher's to check Figures 1 to 5 and Equation 6. The electrode groups, significance marks and directions of the means match the file. The main findings all have a claim, and every claim comes from this paper.

**Changes**
- **Opening comment, Readings (affects outcomes):** it let a claim of presence pass if it held under any one combination of the open method details. The protocol allows that only for readings of a reported number. The outcome must now hold under all readings, rest on a stated assumption, or be blocked. Either direction still counts for `fig3b-high-alpha-older-middle-change` and `fig3c-offset-older-change`, where the text and figure disagree.
- **Opening comment, Readings:** it now says the grades of partial reproduction are the registry's, not the paper's.
- **Opening comment, M3:** Figure 2b was cited as support for dividing the spectrum by the aperiodic fit. Its baseline fits that, but its peak of about 1.2 does not; the curves beside it imply a ratio near 9.
- **Opening comment, M8:** it now says where the two thresholding references are cited. Van den Heuvel 2017 is cited for the efficiency metrics, not for the threshold range.
- **`table1-low-alpha-interaction`:** the source now includes Discussion 4.1, paragraph 2, which states the direction.
- **`fig4g-high-alpha-wpli-age-pre`:** `n` now says pre only, not pre and post.

**Still open (only the paper's authors can settle these)**
- **Alpha power:** the formula for 1/f-corrected power is not given, and no listed reading explains both Figure 2b and the levels in Figure 3.
- **Other methods:** the paper does not fix the rescaling for the beta model, the contrast coding, the Bonferroni families, the wPLI segments or the meaning of the network threshold. It links no code. The file lists the readings for each.
- **Contradictions within the paper:**
  - the direction of change in older adults for offset and middle high-alpha power
  - the direction of the exponent interaction
  - high-alpha efficiency in older adults
  - the same age z values printed for offset and exponent

Nothing was committed or pushed.
