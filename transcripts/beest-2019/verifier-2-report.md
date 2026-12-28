**Verifier report: van Beest et al. (doi:10.2139/ssrn.3441090), EBRAINS VKV1-X9C v1, round 2**

Both the claims file and the attempt record have 30 entries. The record has 18 tested outcomes and 12 blocked ones (`data_missing`). No outcome carries `assumed: true`.

### 1. Outcomes

- **I agree with 29 of the 30 outcomes as stated.** The two-photon, electrophysiology, higher-area and blocked outcomes match the printed outputs (cells 43–82, 3, 7, 13, 16). That covers the 12 blocked claims, fig1b, fig1fg, fig1hi (partial), fig1jk and the 14 claims from fig2c to fig6c.
- **fig1d-prf-size-range (reproduced): I now agree; in round 1 I did not.** My main objection was B1: that the authors' example hemisphere shows the reduced Gaussian set shifting sizes. Cell 23 answers it. The fitted session's binned V1 sizes are 12.6° below Vincent hemisphere 1 (the `examplepRF` hemisphere). They sit within 2.3–3.4° RMS of several other mice (Happy, Lumiere, Jules, CaptainKoons). So the deposited hemisphere is most likely another mouse, and no general size shift is visible.
  - The criterion's reading (a) holds as written: the 1st percentile is 44.0 and the 99th is 119.0 (cells 22 and 23).
  - The pass is on the bound itself, and the grid is coarse. The 1st percentile can only take grid values (41, 44, 47), so 44 is the last passing value.
  - The authors' own deposited hemisphere fails the low end (54.5). The pooled sample is 91% the fitted session (33,817 of 37,044 pixels).
  - These are caveats, not grounds for a different outcome.
- **Assumptions:** none is flagged as assumed. One should have been. The fig1d pooling "over the two mice whose pixels are deposited" assumes the unnamed session is not Vincent. Cell 23 supports that only by resemblance (Vincent's other side is 4.52 RMS away), and the record states it as fact.

### 2. Sentences the numbers do not support

- **Cell 24, record notes for fig1d, and the response to my round-1 point:** "The deposited Gaussian set has FWHM values every 3 deg (41, 44, 47), so a low end of 44.0 is one [grid] step inside the bound."
  - Cell 23 shows 44 is the bound itself (36–44, inclusive). The value one step inside is 41; the next value, 47, fails.
  - The sentence overstates the margin. It should say 44.0 equals the upper limit.
- **Cell 24 and record notes for fig1d:** "The fitted session is not that mouse" and "it is not the mouse of the example hemisphere".
  - Cell 23 shows resemblance only (RMS of bin means), not identity. "Most resembles Jules or CaptainKoons, unlike Vincent hemisphere 1" is what is shown, as the README itself words it.
- **Cell 37 and record notes for fig1-minimum-fit-location (not a conclusion):** "the azimuths 9 to 10 deg from its -1".
  - That holds for the code's fit (8.9 and −10.0). The interpolated minimum at +10 (cell 36) is 11° from −1.
- **Summary, cell 84:** "Null distributions use 10,000 scrambles". The least-squares variants use 2,000 draws and the full-bootstrap variant 1,000 (cells 58–59). This is a minor imprecision.
- **Everything else checks:**
  - The other "**Result:**" cells (20, 31, 34, 40, 44, 47, 50, 53, 56, 60, 63, 66, 70, 73, 76, 79, 82) match their outputs.
  - So do the README rows and its list of checks: 91 deposited penetrations, 89 after selection (cell 8); no duplicates; 764 px/mm; descriptor printed; run time 16.3 min.
  - So do all other record notes, including fig4i's "8 of 12" and the inner-window variant, figs6's ratio ranges, and fig4e's matched-sample and full-procedure p-values.
- **My round-1 reasons** are restated faithfully in the record, with the B/C points attached to the right claims. B17 is mapped to finding 4. The cell numbers in my reasons refer to the round-1 notebook (for example "Cell 15" for fig1b), which is now cells 18–20. This is harmless, but readers should know the indices have shifted.

### 3. Round-1 points

- **Resolved:**
  - B1, as far as the reduced-set shift goes (cell 23).
  - B3: the mean over mice and the result without the +5 bin (cell 30).
  - B4: stated in cell 40.
  - B5 and B6: code lines printed in cell 16.
  - B7: fit lines printed.
  - B8: matched-sample and full-procedure variants (cell 59).
  - B9 and B10: stated in cells 63 and 66.
  - B11: the inner-window variant keeps the outcome (cell 69).
  - B12 (cell 78) and B13 (cell 76).
  - B14: partial tests shown, not decided (cells 26 and 36); figs3b's 0.810 is now judged.
  - B15: patch table and cortical-side split, identical 4,479 pixels (cell 19).
  - All of section C: descriptor, code lines, segmentation table, session identity.
- **Accepted as stated:** B2 and B16.
- **What remains that bears on a conclusion:**
  1. fig1d: the "one grid step inside the bound" wording should be corrected.
  2. fig1d: "is not the mouse" should be softened to resemblance, and the two-mouse pooling marked as resting on that assumption.
  - Neither changes the outcome. The margins of fig2d (p = 0.0502), fig4h (0.2735), fig5d (54.7) and fig1jk (argmax at 35) are already disclosed.

### 4. Critical findings

No finding in the attempt record is rated `critical`, and I agree none should be:

- **Finding 3** (copied `eN`): visible in the values (cell 6). Minor is right.
- **Finding 4** (MouseID against name): the disagreement is visible inside the file (cell 9), and the main analyses pool sites. Minor is right.

Side notes on the findings list:
- Findings 6 and 7 (`code_mismatch`) have no `severity` or `about`.
- Finding 5 names no notebook cell. Its content is shown in cell 12 (no mouse column) and cell 51 (no r² or BVI).
