`claims/willett-2016.yaml` is ready for an attempt (`ready: true`). I corrected six criteria and two passages in the opening comment.

**Checker, after the edits:** `claims/willett-2016.yaml: 24 claims, 20 quotes, 58 statistical values, 0 problems`

All expected values, tolerances, p-values, intervals and n match Tables 1 and 2. I recomputed the nine t tests from the printed means and SEMs. This confirms the file's notes that the printed t for capacitance and rheobase, and the mEPSC amplitude interval, do not fit their own rows. Every main finding has a claim, and no claim comes from another source.

**Changes, by claim**
- **Opening comment:**
  - It now says the mEPSC neurons come from a subset of the recordings.
  - It no longer says the normality test chose which test was used. It gives the pairing the tables show.
- **`table1-resting-potential`:** I added the 1 to 2 min allowed for the potential to stabilize after break-in.
- **`fig4c-ancova-rectification`:** The statement gives a direction, but the criterion did not judge it. An opposite direction now counts as not reproduced. What "more rectification" means in voltage is marked as an inference from Table 1.
- **`fig4c-driven-by-male-minority`:**
  - Two cases had no sensible outcome: an ANCOVA that is not significant with all neurons, and one that loses significance only when half or more of the males are left out. Both now have one.
  - That Figures 4D and 4E show individual neurons is now worded as a reading.
- **`fig5b-mepsc-frequency`, `fig5c-mepsc-amplitude`, `fig5d-mepsc-decay`:** I added the 10 blocks of baseline noise, the software, the visual validation of events and the 20% resistance limit.
- **`no-bimodal-distribution`:** "Not normal" is now the table's own "Normality not assumed" (ten rows). The figures cover 14 of the 19 properties.

**Still open**
- No PDF was supplied, so I could not check the figures, including the axes of Figure 4C.
- The paper does not name the test, variables or effect behind the F of Figure 4C. The ANCOVA is an assumption with two readings.
- The paper does not say which male neurons drive Figure 4C. The cut at the highest female value is the file's choice.
- Several definitions rest on Dorris et al. (2015) and Belleau and Warren (2000), which I did not read. They matter only if properties must be measured from recordings.
- The paper gives no method for assessing bimodality, so that claim may end up blocked as `methods_underspecified`.
