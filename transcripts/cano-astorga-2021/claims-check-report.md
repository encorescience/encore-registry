**The claims file is ready for an attempt (`ready: true`).** I made corrections to seven claims and the opening comment, and some method details stay open because the paper doesn't settle them.

Checker: `claims/cano-astorga-2021.yaml: 32 claims, 26 quotes, 22 statistical values, 0 problems`

No statement, expected value, tolerance, quote or id needed changing. The values from Supplementary Tables 1 to 4 match the PDF. All seven major results listed in the Discussion have a claim, and no claim comes from outside this paper.

**Changes, by claim**
- **`sample-stacks-and-synapses`**: the shrinkage correction of the total volume was called open. The Methods' image dimensions give the printed 452 to 553 µm³ per stack only after dividing by 0.90, so one reading is left.
- **`table3-as-larger-than-ss`**: stack means are no longer a reading of the test's unit. Seven autopsy stacks can't give P < 0.0002 in an exact test, so the unit must be individual synapses.
- **`table2-as-ss-ratio`**: P > 0.05 with a percentage outside tolerance had no outcome. It is now partially reproduced.
- **`fig4c-perforated-more-as-autopsy`**: I added the P values that the paper's own counts give under each reading.
- **`fig4d-no-shape-preference-biopsy`**: the tie-break relied on `fig4c`, which can't separate the two readings. It now uses the comparison with macular synapses, as the Results word it.
- **`fig8ab-sas-distribution-as-vs-ss`**: the synapse numbers are printed in the figure, not in its legend as the criterion said.
- **`size-frequency-higher-density`**: whether the 1.04 is corrected for shrinkage is now named as open.
- **Opening comment**: it now explains the total volume and notes two more inconsistencies in the paper: the H18 nearest-neighbor pair and the shares of AS on spines in the Discussion.

**Still open**
- **Perforated synapses, AS against SS**: the paper prints P = 0.028 in the Results and 0.0028 in the Figure 4 legend. Its counts give 0.006 to 0.011, so the claim is judged against 0.05 only.
- **Spatial randomness**: the paper gives no rule for when a stack fits, and doesn't say which centroids and volume were used.
- **Unnamed tests and units**: the pairwise test after Kruskal-Wallis is not named, and neither is the unit of the Mann-Whitney test on AS size.
- **Fixation artifact**: its volume is given only as a range, 0 to 9.4%, not for each stack.
- **Not checked**: the main figure images were not available. I also could not check the opening comment's account of the EBRAINS description, because it is not in the paper.

Nothing was committed or pushed.
