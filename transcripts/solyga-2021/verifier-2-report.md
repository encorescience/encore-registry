# Round-2 verification report, solyga-2021-01

I read the stored outputs only; I re-ran nothing and downloaded nothing. "[n]" is a cell of `reproduce_solyga_2021.ipynb` and "[Dn]" a cell of `decode_solyga_2021.ipynb`, in the current numbering. The questions file was not in my directory.

## 1. Outcomes and assumptions

The claims file and the record hold the same 52 claims: 29 reproduced, 7 partially reproduced, 3 not reproduced and 13 blocked. The notebook summary, the README and the record agree on every outcome and assumption mark.

**I agree with all 52 outcomes.** Two of them differed from mine in round 1:

- **fig8-single-neuron-components, now partially reproduced.** I agree. With the SD over 5 ms bins, 32.7% of AAF cells respond to all three removals, and the MGB half holds [126].
- **fig7s2-noise-no-duration-increase, not reproduced.** I now agree.
  - The legend says "across all ISI", and the Methods give six intervals.
  - Readings with one mean per cell do not fit the printed p-value [111].
  - On the adopted reading, AAF rho is +0.022 with p = 0.027, which the criterion makes not reproduced.

**Assumptions.** All ten outcomes marked `assumed: true` state their assumption, and each is reasonable. Three need a fuller statement:

- **fig7-noise-rebound.** The outcome rests on taking the highest bin, while the criterion asks for "a local peak within tolerance". The text understates the other reading (section 2, item 2).
- **fig5e-aaf-projecting-mgb-cells.** The rule was set after looking at the PSTHs, and this is disclosed. One sentence on it is incomplete (item 6).
- **fig4s1-nine-clusters.** A range starting at four clusters puts five among the two lowest values in the 20–100 ms window under all five seeds [51]. That would be partially reproduced. The note says only that such a range "would not give five and nine either".

**Claims file against the paper.** I found one misreading, already known from round 1. The header and fig6g say "the code" splits layers at 350 µm, but the Figure 6 script leaves out the cells at 350 µm. The record reports this and does not correct the claims file.

## 2. Sentences the outputs do not support

Numbers not listed here match the printed outputs, apart from rounding.

1. **[112] and the fig7s2 notes:** "so the data support what the claim says even though the criterion is not met."
   - In [111], AAF rho per interval is 0.109, 0.090, 0.010, 0.064, 0.071 and −0.212.
   - With 1,710 values per interval, four of the six are positive at p < 0.01 (my calculation from the printed rho values).
   - The small pooled rho averages these with the negative value at 2000 ms. The sentence should go, and the per-interval values should be stated.
2. **[109] and the fig7-noise-rebound notes:** "Small local peaks within 180 to 220 ms exist without smoothing … and are not separate from the bin to bin noise."
   - [108] also prints such peaks after smoothing: 192.5 ms with the 3-bin mean in both scalings, and 187.5 ms with the Methods' Hann kernel (normalized).
   - No output tests them against noise.
   - The Method line ("the unsmoothed PSTH would have one") has the same gap.
3. **[D13]:** "so the choice of sessions explains most of their gap", for the first four windows. The record's response on fig3c-offset-late-decode-better repeats it. The table compares each mean's distance from the paper before and after matching ([D15], seed +0). The claim holds for sustained, is about half for onset, fails for spontaneous, and is reversed for offset.

   | Window | Gap, kept sessions | Gap, matched 48 |
   |---|---|---|
   | Spontaneous | 2.4 | 1.3 |
   | Onset | 1.3 | 0.65 |
   | Sustained | 1.7 | 0.6 |
   | Offset | 0.2 | 0.4 |

4. **[D16]:** "the advantage of the offset window rests on which trials were deposited."
   - Only the offset window was drawn again. Spontaneous and sustained activity stay on the deposited trials.
   - If those trials carry the same slow drift, their accuracies could fall too. The comparison is one-sided, and the text should say so.
5. **[D4], [D16], [D19], [D22] and the notes of the three decoder claims:** "no field marks the laser or the duration of a trial."
   - No output lists the fields of the Figure 3 files.
   - The same gap affects "Only the antidromic file names the animal of a cell" ([7], [128] and finding 5). [11] does not check the Figure 3 files.
6. **[62]:** "The split turns on one cell, column 2636" (also in the notes). This holds for the 2 and 2.5 SD thresholds. At 5 SD the cell that changes is column 958 (4.09 and 4.6 SD) [61].
7. **[D10]:** "n being the smaller of the two numbers", said of every session. [D3] prints this for 57 of 59 sessions.
8. **[128]:** "the text of the Results swaps the MGB shares." This is stated as fact, while [55] and the finding say "appears to". The Figure 4b legend prints the same assignment as the Results, so the finding should mention it.
9. **Finding 2 (laser during the sound):** two statements.
   - "An offset response read at bin 251 of this file is not one." Tones last 1, 1.5 or 2 s, so with onset at bin 51 the 2 s tones end at bin 251. [9] shows a rise there, from 4.23 to 6.04/s. The bin mixes the ends of 2 s tones with silence after shorter ones.
   - The laser "acts in bins 71 to 90." The cell it names, [9], prints a mean change of −0.03/s there, the same as before the laser. The effect shows only in [21], once cells are split or medians are used.
10. **[115] (an omission):** it discusses the 11 AAF cells without an offset response but not the 248 MGB onset-only cells in [114]. Those show no significant drop after long tones (ratio 0.90, p = 0.40) or after short ones (0.85, p = 0.15). The outcome does not change.

**README.** Its outcome table and other sentences are supported.

**My round-1 reasons.** They are given in my own words. The only wording changes are "By sign only" for fig2d and dropped code formatting. My two disagreements are recorded as such. The cell numbers in those reasons follow the round-1 numbering (for example, [83] is now [114]), and the record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Decoder readings not run | Mostly resolved: random draws were run for the offset window, and two of four comparisons hold under all five seeds. Still open: the Figure 3 field list (item 5). |
| 2. SD for single neurons | Resolved: outcome changed. |
| 3. Class rule for fig5e | Resolved, except for item 6. |
| 4. Offset tail in the onset window | Resolved: two corrections, and both strengthen the suppression. |
| 5. Weak session filter | Resolved: 19.0% of permuted sessions are kept [D12]. The added explanation is overstated (item 3). |
| 6. Shuffled accuracy above 50% | Resolved. |
| 7. Paired decoder sessions | Resolved: stated, and the variant is kept. |
| 8. Dunn p-values, Figure 6 | Resolved: stated beside both outcomes. |
| 9. Correction for three comparisons | Resolved: 0.00108 [117]. |
| 10. Swapped MGB shares | Resolved, except for the wording in item 8. |
| 11. Layer border at 350 µm | Resolved in the analysis; the claims file is left to a reader. |
| 12. Cells treated as independent | Resolved: stated in the summary. |
| 13. Latency window | Resolved: other windows agree [96]. |

**What remains that bears on a conclusion:**

- Item 1, the interpretation of fig7s2.
- Item 2, the local-peak reading of fig7-noise-rebound. A literal reading of the criterion could give reproduced.
- Items 4 and 5, what the decoder's random-draw reading shows and why the laser-off and 1 s readings were not run.

None of these changes an outcome I agree with.

## 4. Findings rated `critical`

One finding is rated critical.

**Finding 1 (region codes in `Figure4/kmeansResults.mat`).**

- **Do the outputs show it?** Yes. It names `finding-region-codes`, which is [8], and that cell shows every part:
  - README.txt says 1 is AAF and 2 is MGB.
  - Region 1 has 779 units and region 2 has 346.
  - The cluster counts match `cellNumberMGB` and `cellNumberAAF` only the other way round.
  - Cluster 6 has 184 labels against 183.
- **Versions:** it gives no `versions` or `fixed_in`, so there is nothing to check.
- **Is `critical` right?** No, I would rate it **major**. The data are consistent and only README.txt is wrong. The same file exposes the error through `cellNumberMGB`, `cellNumberAAF` and the unit counts. Following README.txt would swap the regions in the main Figure 4 result, but a user would notice.

**A finding I would rate higher: finding 6 (decoder sessions, now major).** [D7] shows 11 pairs of sessions with the same units, and no trial in common in the six pairs that could be compared. This fits the definition's "one recording, session or unit deposited as two". By the record, README.txt does not mention it, so I would rate it **critical**. The case for major is that the variant with each set of units once gives the same outcome [D15].
