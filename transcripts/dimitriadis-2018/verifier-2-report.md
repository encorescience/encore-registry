# Verifier report, round 2: dimitriadis-2018-01

I agree with all 27 outcomes. One conclusion must be rewritten: `fig7b-example-peaks` describes an earlier run and contradicts the printed output. The record's statement that `acute_cmos.ipynb` has no executed copy is also out of date.

Notebooks are abbreviated S (`ultradense_survey`), A (`acute_cmos`) and R (`reproduce_dimitriadis_2018`), followed by the cell index. I worked from the printed outputs, not the figure images. I did not re-run any notebook.

## 1. Outcomes and assumptions

The claims file has 27 claims and the record has 27 outcomes with matching ids. They are 18 reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked.

| Claim | Agree | Basis |
|---|---|---|
| fig7a-survey-18-recordings | yes | S11: 18, 4, 5, both orientations |
| fig7a-13-fold-density | yes | S14: 255 electrodes, 12.75 |
| fig7b-adjacent-electrodes | yes | S21: rule (a) is met in all three regions, also by the stricter units; random times give 0 |
| fig7b-example-peaks | yes, but the text is wrong | S24: at most **3** of 4 panels, still inside "one to three panels" |
| suppfig5-impedance, ultradense-noise-saline | yes, blocked | S8, R3 |
| noise-active-groups | yes, paper's scale only | A7: 10.15 and 12.01 |
| noise-reference-type | yes, paper's scale only | A10: 11.65 and 12.54 |
| noise-in-vivo-similar | yes, paper's scale only | A13: 11.65 and 10.40 |
| fig1-spikes-three-regions | yes | A18: 3, 3 and 9 sources |
| noise-saline-cmos-vs-passive, probe-recovery-four-of-five | yes, blocked | R3 |
| table1-units-per-session | yes | R8: all within 3.8% |
| units-seven-regions | yes, marginal | R14: zona incerta has 3 and 1 units |
| chronic-stability-10-days | yes | R17 |
| probe-reuse-same-quality | yes | R20 |
| spike-rate-per-session | yes | R23 |
| spike-spread-40-electrodes | yes, not reproduced | R26: 0 of 72 rows meet even the looser rule |
| fig4-poke-clusters | yes | R29: both one-sided readings hold in all seeds |
| fig4-poke-time-and-regions | yes, partial | R32 |
| fig4-order-across-animals | yes, not reproduced | R35 |
| fig5-density-16-fold-loss | yes | R38 |
| table2-density-losses | yes | R41: 12 of 12 |
| pca-variance-explained | yes, partial | R44; on the two values alone it would be not reproduced, as the text says |
| fig6b-self-similar-regions | yes, weakly | R49 |
| fig6c-six-of-72-clusters | yes, fragile | R55: seeds give 6, 5, 5, 6, 5 |
| suppfig4-cluster-spread | yes | R52 |

**Assumptions (three outcomes have `assumed: true`):**
- **fig7b-adjacent-electrodes and fig7b-example-peaks:** Kilosort4 and its "good" label stand in for Kilosort 1 with manual curation. This is stated in S16 and in the record. It is reasonable for the first claim, helped by the stricter unit set. For the second it is a weak basis, and the text says so.
- **fig6b-self-similar-regions:** the video's DBSCAN rule is applied to the firing-rate embedding. This is stated in R50 and in the record, is reasonable, and is what the claims file prescribes.

**Claims file:** I found no misreading of the paper that changes an outcome.

## 2. Sentences the outputs do not support

### Must be corrected: fig7b-example-peaks (S24)

The main reading prints `'both': 3`: Cortex 1 (Co2 unit 1, 125.7 uV), Cerebellum and Striatum. All five clustering seeds also give 3.

**S25 (conclusion):**
- "two panels of four have a unit that fits in amplitude and place in one mirror image". The output shows three.
- "No good unit from cortex is within 10% of the 115 uV of the two cortical panels in that reading." There are two: Co4 unit 30 (109.0 uV) and Co2 unit 1 (125.7 uV).
- "The unfiltered mean gives a third panel, Cortex 2." The unfiltered reading also matches three panels, with Cortex 2 in place of Cortex 1. It adds nothing to the count.
- "two or more are matched in about a third of the draws". The output gives 65.6 to 68.2%. The figure that fits the result is three or more, at 11.6 to 14.0%.

**S26 (Summary):**
- "random places match as well in about a third of draws". For three panels it is 12 to 14% in the main reading, and 25 to 27% for the best of the four readings.

**Record notes for this claim:**
- "two panels of four are matched in one mirror image".
- "no good unit from cortex is within 10% of 115 uV".
- "Cortex 2 at 106.7 uV". The output gives 104.0.
- "The main reading matches two under all five clustering seeds". The output gives three.
- "two or more are matched in 33 to 36% of draws in the main reading".
- "three or more in the best of the four readings in 8 to 11%". The output gives 25.2 to 27.0%.

**Record response for this claim:**
- "no more panels match in the main reading than before". Round 1 had at most 2, and there are now 3.

The evidence is still weak and the outcome is unchanged. The panel count, however, depends on the sorting run, and the text should say so.

### Must be corrected: fig7b-adjacent-electrodes record notes (S21, S18)

The conclusion in S22 is supported. These numbers in the notes are not:

| Notes | Output |
|---|---|
| "9 in Co4, 6 in Co3 and 2 in Co2, 15 in St2" | 11, 5, 3 and 16 |
| "111 of 116" in CR | 111 of 116 (correct) |
| "5 of 5 in Co, 97 of 102 in CR and 16 of 16 in St" (stricter units) | 8 of 8, 94 of 99 and 17 of 17 |
| "7 to 11 (Co4)" and "12 to 15 (St2)" over seeds | 9 to 12 and 12 to 16 |
| "up to 72%" short intervals | 71.34% |

The deviation blames run-to-run differences on "the earlier code". The mismatches above suggest that holding the instruction set at AVX2 did not remove them.

### Must be corrected: the acute notebook's status (record)

- The notes of the four acute claims say `acute_cmos.ipynb` "did not finish in the clean run" and "has no executed copy yet".
- Their four responses say "round 2 needs a new run of acute_cmos.ipynb".
- The copy I was given is executed in full (A1 to A21, stamped 2026-12-25). Its values equal those in the notes and, where they overlap, those I saw in round 1.

### Smaller points that change no conclusion

- **Record, fig4-poke-time-and-regions:** "Timing holds" leaves out the one-sided decrease reading in Animal 3. There the share is 0.44 with the first seed and 0.00 with the second, so it holds in 3 of 5 seeds (R32). R33 says "in most cases", which is right.
- **Record, units-seven-regions:** the day 10 counts sum to 1164, not the 1147 stated beside them. R14 includes the 17 units with mark 7 ("unspecified").
- **R2:** "These are all the files of the authors' deposits outside hdr-1" is too strong. R3 lists EBRAINS only down to each session's Data and Analysis folders, and prints only part of that.
- **Record, blocked claims:** "Also looked for in figshare and DataCite (a Zenodo search failed)" has no printed output behind it.
- **Record, fig4-poke-clusters:** Animal 3's 100 pokes are drawn "from 205". R30 and R57 say 206. The code drops one first, so 205 is right.
- **R42 and the Sparse long finding:** 360 of 1440 electrodes holds for Animals 1 and 2. Animal 3 keeps 296 (R38).
- **A5:** "almost all of their variance at low frequency" is generous for 18_26_30, where the lowest LFP channel has 0.71 (A4).

All other result sentences, the A20 and R57 summaries, and the README agree with the outputs. The README's outcome table matches the record.

### My round-1 reasons

The record states them faithfully for all 27 claims, with the relevant problems attached.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. CMOS scale | Resolved. The caveat is in A8, A11, A14, A20, the README and the notes, and the gain statement is printed (A4). |
| 2. PCA variant | Resolved (R45). |
| 3. Six clusters | Resolved. 0.53976 is printed and "fragile" is stated (R55, R56). |
| 4. DBSCAN share | Resolved as a caveat. The largest-cluster share is printed (R49, R50). |
| 5. Unsorted recordings | Analysis resolved: all ten are sorted (S17). **The conclusion was not updated to the new output.** |
| 6. Variant regions | Resolved (R32). |
| 7. Noise reading | Resolved. All three animals use their own noise (R26). |
| 8. Joining distance | Resolved. 25 and 33 um are shown (R26). |
| 9. 88 against 83 pokes | Resolved as far as the deposit allows (R29). |
| 10. RMS | Resolved (A7, A10, A13). |
| 11. Split units | Resolved by the stricter set (S18). |
| 12. Channels, rate, extent | Resolved (S11, S14). |
| 13. Archive listings | Resolved, apart from the depth of the EBRAINS listing. |
| C. `.nsk` order and electrode lists | Resolved (A4). |
| C. Figure 1 group limits | Printed (A4), but read from the figure by eye. |

**What remains that bears on a conclusion:**
1. Rewrite S25, the S26 row, and the record's notes and response for fig7b-example-peaks to match S24. Say that the panel count varies between runs.
2. Update the counts in the fig7b-adjacent-electrodes notes.
3. Remove the "no executed copy" text from the four acute claims.

**Limits that stay open and are disclosed:**
- Kilosort 1 was not compared with Kilosort4.
- The t-SNE was not re-run.
- The authors' manual labels are taken as deposited.

**One limit is not discussed:** in Animal 1 only 74% of units have their average-waveform peak within 50 um of the template peak, against 89% and 93% in the others (R26). The noise reading is less secure there, but all three animals give the same result.

## 4. Critical findings

No finding in the record is rated `critical`, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

- **Finding 1 (non-functional electrodes, `major`)** comes closest. S5 supports it: the listed channels have medians of 4.0 to 5.4 uV, against 8.3 to 14.6 for the others. It is missing metadata, not wrong data, and the low noise is visible in the files, so `major` is right.
- **Finding 4 (Animal 1 day 7 sorting, `major`)** is supported by R10: 102 labelled units against 840. A user would notice the shortfall, so `major` is right.
