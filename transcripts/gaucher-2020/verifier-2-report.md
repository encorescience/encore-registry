## 1. Outcomes

The claims file and the attempt record both hold the same 53 claims: 8 reproduced, 6 partially reproduced, 1 not reproduced and 38 blocked (37 `data_missing`, 1 `metadata_insufficient`). I agree with all 53.

| Claim | Verdict | Basis |
|---|---|---|
| ferret-frequency-sensitive-fraction | agree, reproduced | 19.78%, inside 17.31–21.15 (cell 21) |
| gcamp6m-more-sensitive-neurons | agree, reproduced | 32.72% and 11.45% (cell 24) |
| **fig1cd-example-field** (changed) | agree, blocked | Two candidates remain, Harambe 6 and Naja 8, and they give different outcomes (cell 27). |
| fig2c-local-variance-by-class | agree, partial | Both tests hold in all 72 readings. At most 2 of 3 means are within tolerance (cell 30). |
| fig2c-peak2-variance-comparable | agree, reproduced | p = 0.155–0.208 (cell 33) |
| fig4c1-global-gradient-single | agree, partial | \|r\| is 0.455–0.587, above 0.44 in every Pearson reading (cell 39). |
| fig4c2-global-gradient-double | agree, partial | 0.342 in Hz (cell 42) |
| fig4c4-global-gradient-complex | agree, partial | 0.248–0.287 in every Pearson reading, below 0.288 (cell 45) |
| fig4c-double-more-variable-than-single | agree, reproduced | All six variants pass (cell 49). |
| fig4c-complex-most-variable | agree, reproduced | All six variants pass (cell 52). |
| fig4c3-peak2-not-ordered | agree, reproduced | p = 0.36 in Hz (cell 55) |
| fig4s2-peak-difference-not-ordered | agree, not reproduced | \|r\| = 0.200 and 0.217, both p < 0.05 (cell 58) |
| fig4s2d-peak-distance | agree, partial | Mean 1.872, p = 0.38. All 646 neurons give the same outcome (cell 61). |
| **fig5s4a-all-neurons-class-proportions** (changed) | agree, partial | The species difference holds (p = 1.2e-56), and so does the ferret rise in complex neurons. The mouse rise is untestable, and the record says so (cell 64). |
| **fig5s4bc-all-neurons-local** (changed) | agree, reproduced | Ferret means are 2.18 / 3.05 / 3.52, mouse means 2.98 / 3.29 / 4.35 (cell 67). |
| fig5s4dg-all-neurons-global | agree, reproduced | The order holds in all six variants (cell 70). |
| 37 claims blocked by `data_missing` | agree | Cells 11 and 13 show no responses, mouse BFs or microelectrode files. |

**Notes on fig5s4bc.**
- The decoding is well supported. The mouse classes sum to 1831, the count in the authors' curve for all neurons, and no class exceeds its number of classified neurons. The same decoding of the ferret curves returns the means computed from the plotted BFs.
- The criterion asks only for the order of the means. In mice the single-to-double step is not significant (p = 0.1), which the conclusion states.

**Assumptions.**
- `assumed: true` is set on fig4c2 and fig4c3. Both state that BF is taken in Hz, use one reading for both claims, and give the outcome in octaves. The assumption is reasonable.
- fig4c1 and fig4c4 do not need the flag, because Hz and octaves give the same outcome.
- `idx` as the paper's selection is called an "ASSUMPTION" in `a1maps.py`, but appears in the record only as a deviation. It is stated and reasonable. The record should be consistent, at least for ferret-frequency-sensitive-fraction and gcamp6m-more-sensitive-neurons, which rest on it directly.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Sentences against the outputs

All numbers I checked in the "Result" cells, the Summary, the README and the record's notes match the outputs. These sentences go beyond them; none changes an outcome.

- **Cell 28:** "neither Harambe nor Naja has them, and four other ferrets do". The same point is in the fig1cd note and finding 7. Cell 27 prints only image shape, data type and whether a separate confocal-tile file exists. That the four large uint16 images are in vivo surface images is an inference, and should be worded as one.
- **Record, fig4s2:** "The effect comes largely from one ferret (Naja, r = 0.42 over 65 neurons)". Cell 58 shows Naja is the only ferret with a clearly positive absolute r. It does not show the pooled r without Naja, or with ferret means removed, so differences between ferrets are not excluded.
- **Cell 35:** "the script passes `BFs`, in Hz, to both of its correlation lines". Cell 36 prints three such lines (Pearson, Kendall, Spearman), and the unit of `BFs` is not printed. The fits in Hz (cell 8) make Hz likely.
- **Cell 9:** "The authors' points match the neurons in number". The README's "one to one" makes the same point. This holds for 3595 of 3604 neurons. The nine with more than three peaks are not plotted, as the record says elsewhere.
- **Cell 75:** the mouse curves "pool all neurons, sensitive or not". They hold 1831 of the 1962 classified neurons (cell 67). The missing 131 are not explained, and cell 68 does not mention them.
- **Cell 40:** "each imaged in part of the map". No output shows position by ferret. The within-ferret r near zero is shown.

**My round-1 reasons.** They are given fairly, mostly in my words, sometimes shortened or merged with my numbered problems. Two points:
- "It reported no misreading in the claims file" drops my qualifier. I wrote "no misreading of the paper that changes an outcome", and I noted a gap in the "same reading" rule.
- The fig5s4bc reason omits my "Probably yes" on whether it could be tested. `agrees: true` is generous there, since I wrote "blocked as presented, not established".

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Choice of example field | Resolved: now blocked, with both candidates shown. |
| 2. Hz or octaves | Resolved: adopted before the tests, with reasons (cell 35). |
| 3. Mouse curves ignored | Resolved (cell 67). |
| 4. fig5s4a labelled fully blocked | Resolved (cells 63–65). |
| 5. The 20 extra neurons | Resolved: all three fig2c means fall within tolerance in 31–40% of draws, fig4c4 in 44–53% (cell 73). |
| 6. Pearson or Spearman | Resolved (cells 35 and 36). |
| 7. Axis direction | Resolved: the template figure and script line support it (cells 36 and 37). |
| 8. Gradient within ferrets | Resolved: r = -0.033 for single-peaked neurons, with a caveat. |
| 9. Elsa's fields | Resolved as far as the files allow: the list is Elsa's own (cell 6). |
| 10. Class agreement, widths, depth SD | Openly reported as mismatches, not explained. Complex neurons are now checked for 1386 of 2087. |
| 11. Stored and plotted BFs | Reported as a finding. No outcome depends on the source where both were run. |
| 12. All 646 double-peaked neurons | Resolved (cell 61). |

**What remains that bears on a conclusion:**
- Which ferret is ferret 1. Only the authors can settle this (fig1cd).
- Whether the correlations used Hz or octaves (fig4c2, fig4c3). Only the authors can settle this.
- The 20 extra flagged neurons, which leave fig2c and fig4c4 as close calls.
- The mouse half of fig5s4bc rests on the authors' own distances, which cannot be recomputed.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to `critical`.

- **Finding 3 (two sets of BFs) is the closest.** Cell 15 shows the difference: 1265 of 3595 neurons, in all fields of five ferrets and one field of Harambe. Nothing shows which set is wrong, and no outcome changes between them, so `major` is right. The file date and "The scripts never use the stored BFs" are not in any printed output.
- **Versions.** Findings that list version 68502 rest on the statement in cell 0 that both versions have the same digests. No output shows the 68502 digests. No finding gives `fixed_in`.
