# Verifier report, round 2

Cell indices count from 0 over all cells of the current notebook. I did not re-run the notebook or download data. From the claims file and the attempt record: 28 claims, with 9 reproduced, 3 partially reproduced, 6 not reproduced and 10 blocked.

## 1. Outcomes and assumptions

**I agree with all 28 outcomes.** The three I disputed in round 1 (fig2a-spns-transient-not-sham, fig2a-magnitude-duration-intensity, fig2b-qo-spns-intensity) are now `not_reproduced`, as the criteria require for 1 of 2 animals.

One criterion is ambiguous. For figs1a-eo-spleen it gives a partial result "when only one of the two parts holds or can be tested". I read that as needing the testable part to hold, and it does not (0.912 V, cell 37). So `not_reproduced` stands.

**Assumptions marked `assumed: true` (8 claims).** All are stated.

| Claims | Assumption | Reasonable? |
|---|---|---|
| fig1c-io-dose, fig1d-detection-threshold | The NE labels are the paper's three doses, in order | Yes. The ratios match, and so does the 2 mL argument (cell 17). |
| fig2a-spns-transient-not-sham, fig2a-magnitude-duration-intensity, fig2b-qo-spns-intensity | No valid window counts as zero, even for an unfinished signal | Yes, as a literal reading of the Supplementary Methods. It decides these outcomes, and the record says so. |
| fig2d-lidocaine-reduces | Segments joined without gaps, padding as in main.m, deposited pair used | Yes |
| fig3f-splanchnic-elicits | 3 to 10 Hz and 20 s trains can stand for the criterion's | Acceptable. The strict reading is given. |
| fig4c-eo-similar | Vehicle animals left out, no gaps | Yes. The outcome flips under either alternative (p = 0.066 and 0.057), and this is stated. |

**One flag is missing.** fig3b-qo-vns-intensity should also be `assumed: true`.
- With trains from sweep 101, the Qo slope of VNS-DoseResponse2 is -10.9 (cell 70), which would change the outcome.
- The onset at sweep 61 comes from one recording per animal in the authors' table and is extended to the rest. That table has another vagus session at sweeps 141 to 220 (cell 6, row 19), so the timing is not uniform across sessions.
- The assumption is reasonable, and it is listed as a deviation.

fig3e also assumes a timing, but its outcome is the same with sweep 101, so it needs no flag.

**Claims file.** Every quote is present in the paper's text. I found no misreading.

## 2. Text against the printed outputs

The numbers in the "Result" conclusions, the Summary, the README and the notes match the outputs, except for these points.

**Not supported, or stated too strongly**

1. **figs1bc notes:** "The stored value is the integral of the trace up to sweep 703". Cell 41 has "so it seems to belong to an earlier, shorter window".
   - Cell 40 picks the sweep whose running integral is closest to 19.84. The integral rises to about 52, so some sweep will match almost any value.
   - The match is therefore no evidence of a shorter window. The mismatch is still unexplained. The outcome is not affected.
2. **Finding 10:** "The choice moves windows by up to 5 s" and "are rebuilt to 0.002 nA only without them". No cell prints either. Eight 5-sweep gaps in 1800 sweeps add up to about 4 s. The p-values 0.057 and 0.044 are supported (cell 85).
3. **Finding 14:** "The authors' algorithm finds no end of the signal in any of the four, and Qo cannot be measured as the paper defines it."
   - Cell 27 shows this for whole, unpadded recordings.
   - As deposited, with padding, the algorithm gives Lidocaine2-Stim2 a window (101 to 1648) and a Qo of 43.39 (cells 24 and 28).
4. **Finding 15:** "The Supplementary Methods allow only a trough or a zero value as a bound." They also allow the stimulus start. The point about upper bounds is right.
5. **Cells 21 and 94:** "The dataset holds responders only". This is what the readme says. The dataset includes two Vglut2-ChR animals with no window (cell 73), so it should be worded as the readme's statement about stimuli expected to work.
6. **README:** "Those of the vagus and splanchnic recordings do not show the timing, which rests on the table." The table has none of the dataset's splanchnic or optogenetic recordings, as cell 13 says. For those, the timing is an assumption by analogy.
7. **Finding 4:** the `master.m` timing is not printed in the cell it names (cell 9).

**Selective reporting in conclusions**

8. **Cell 86 (fig4c):** "The result is not firm" lists only the variants that raise p (0.083, 0.066, 0.057). Cell 85 also prints 0.0065 with the whole recording and 0.0139 with windows closed at the end. The notes give 0.0065. The conclusion should too.
9. **Cell 59 (fig2a magnitude):** it lists the readings that turn the slopes positive. It omits that they stay negative with the whole recording (-7.6 nA and -17.2 s, cell 58). The notes include this.

**Missing caveat**

10. **Reading (b) of fig2d, p = 0.16 (cells 35 and 68, and the notes):** the criterion asks for the same intensity before and after. Cell 34 says the intensities of the extra recordings are not given, but neither cell 68 nor the notes repeat it.

**My round-1 reasons.** The record states them faithfully, in my words or close to them, with my numbered points merged in correctly.
- The `agrees: false` entries are right.
- The cell numbers quoted there refer to the round-1 notebook. For example, "cell 26" is now cell 37. The record should say so.
- The figs1bc response repeats the sweep 703 claim (point 1 above).

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 Unfinished signals scored as zero | Resolved. Stated in the conclusions, Summary, README and notes, with a fixed-window check (cell 33). |
| B2 Padding of short recordings | Resolved. Shown on four real recordings (cell 28). The p = 0.008 variant is no longer offered as support. |
| B3 Selection of responders | Resolved (cell 20, finding 13), apart from the wording in point 5. |
| B4 Latency has little content | Resolved (cell 56) |
| B5 Splanchnic parameters | Resolved (cells 76 and 77) |
| B6 Highest Qo is a coincidence | Resolved (cell 90) |
| B7 Frequency confound | Resolved (cell 74) |
| B8 Dose labels as an assumption | Resolved |
| B9 Example recordings not used | Resolved (cell 35). The sham Qo of 5.58, against my 5.75, is explained by the Eo used. |
| B10 Mismatch in reserpine5 | Disclosed, but the explanation is not established (point 1). |
| B11 Qo of the NE shams | Resolved (-0.80 and 3.16 uC, cell 40) |
| B12 Negative Qo | Resolved (cells 28, 29 and 90) |

**What remains that bears on a conclusion**
- The three splenic claims still depend on how unfinished signals were scored, which only the authors can answer. The record asks them.
- fig2d depends on Lidocaine2, and on which recording after the drug the authors used. The record asks this too.
- fig3b depends on the vagus onset and lacks the `assumed` flag.
- The conclusion of fig4c should report the variants in both directions.

None of these changes an outcome.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the sham recording labelled as 1000 uA.

**Do the outputs show it?** Yes. It names `finding-sham-label`, which is cell 15, and that cell shows:
- SplenicNS-DoseResponse1-Stim1 has file name `sham1` and label 1000 uA.
- It has 0 artefact sweeps in the train, against 15 in Stim4 at the same label.
- Its largest similarity to NE after onset is -5617, against 64409.

That it is a sham is an inference from these three facts together, and a well-supported one. A lack of artefacts alone would not prove it, since the 50 uA recording has none either (cell 10).

**Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.

**Is `critical` right?** No. I would rate it **`major`**.
- `critical` requires that nothing in the files shows the error. Here the deposited file is itself named `sham1`, and the trace has no artefact and no response.
- It does matter to an analysis. With the label as given, DoseResponse1 has no sham, and fig2a-spns-transient-not-sham would rest on DoseResponse2 alone, where the contrast holds (cell 52). That would change the outcome.
- The effect on the intensity slopes is small. The Qo slope goes from -1.65 to -1.33, and no sign changes (cell 58).
