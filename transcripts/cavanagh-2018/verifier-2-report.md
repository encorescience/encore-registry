# Verifier report, round 2: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0

I checked the executed notebook against the claims file and the attempt record. I did not re-run it or download the dataset. Counts are mine, from those two files: 35 claims, of which 23 are reproduced, 8 partially reproduced and 4 not reproduced. Cell 150 prints the same outcomes.

**Main point.** I agree with all 35 outcomes. However, the text and record for the three Figure 7 claims do not match the numbers this executed copy prints. They need correcting before publication.

## 1. Outcomes and assumptions

**I agree with every stated outcome**, including the three I disputed in round 1:

- **fig2c-off-habituation-years-dx, not reproduced.** Cell 73 now prints rho = 0.39, p = 0.054. The criterion needs p < 0.05 for partial.
- **fig2c-off-correlation-frontal-midline, not reproduced.** Fz has p = 0.054 and FCz p = 0.771, so neither reading nor the partial case holds (cell 79).
- **fig6c-off-correlation-grows, reproduced.** The correlations are 0.20, 0.35 and 0.52, with 0.14 for the difference (cell 131). All five seeds and 93% of further draws agree (cell 135).

**Assumptions.** The record marks 18 outcomes `assumed: true`. Each assumption is stated, and I find each reasonable:

| Assumption | Assessment |
|---|---|
| VEOG blink rule (O1) | Reasonable, as it is one of the two rules in the authors' script. It is weak in some recordings (section 3). |
| `participants.tsv` for sub-018 | Well supported: it agrees with the spreadsheet and gives the paper's 13 patients ON first. |
| Amplitude as the feature (O3) | Follows the code, and the claims file prefers it. |
| Time order of trials (O8), difference of mean spectra (O7) | Both follow the claims file. |
| Spearman decides Figure 6C (O6) | Reasonable and now explained (cell 110). For fig6c-on, Pearson would give reproduced. |
| Target counts are from the first visit | Plausible from the column order. The second argument, that the values then match the paper, is circular. It is disclosed, and the authors are asked. |

The assumption and seed flags in the README and the Summary table match the record for all 35 claims.

**Claims file.** All 35 quotes are in the paper, and I found no misreading that changes a test. One passage it does not mention bears on fig2a to fig2c. The paper says that "the alternating polarities of ERP features can obscure whether a lower voltage reflects a diminished response … or an enhanced response", and turns to phase consistency for that reason.

## 2. Text against printed outputs

### Figure 7: text and record hold numbers from another run

| Place | Text or record says | This copy prints |
|---|---|---|
| Cell 142, record: overall median | 29.5 | **29.0** (cell 141) |
| Cell 142, record: ON, all novel trials | 34.5 | **32.5** |
| Cell 142, record: five seeds | 29.5, 24, 21.5, 27, 29 | **29, 24, 23, 27, 29** |
| Cell 149: range over seeds | "between 21.5 and 29.5" | **23 to 29** |
| Cell 142, record: code's medication labels | 21.5; the record adds "not reproduced" | **21.0, partially reproduced** |
| Record: check with VEOG at 1 to 20 Hz | "25.5 (reproduced)" | **24.5, partially reproduced** |
| Cell 145, record: delta shares, all novel trials | 1.50 and 1.84% | **1.54 and 1.88%** (cell 144) |
| Cell 145: highest other band | "at most 1.68%" | **1.63%** |
| Cell 148, record: midline higher in | "two of four contrasts" | **3 of 4** (cell 147) |
| Cell 148: OFF, all novel trials | 2.08 against 1.44% | **2.08 against 1.48%** |
| Cell 148: ON, all novel trials | "1.75 against 1.85%", midline lower | **2.25 against 1.84%**, midline higher |
| Cell 148, record: five seeds | 2, 4, 3, 2, 2 | **3, 4, 3, 2, 2** |

- **A conclusion that fails.** Cell 148 says "Pz is below the mean of the other sites in three of the four contrasts, so parietal midline is not heavily represented here." Cell 147 shows Pz below in two contrasts and above in two (2.50 against 1.48%, 2.00 against 1.84%).
- **The record also needs correcting** in `measured: 29.5`, in the notes on Fz, Cz and Pz, and in the responses to fig7-about-thirty-features and fig7-midline-features.
- **The three main outcomes are unaffected.**

### Other sentences the outputs do not support

- **Cell 13:** the filtered rule "changes the outcome of six". Cell 150 lists **seven**; fig7-about-thirty-features is missing.
- **Cell 5:** "`oddball.py` now fixes the instruction set, so that machines give the same numbers." The Figure 7 mismatch contradicts this, as it does the record's "so that every machine should give the same numbers". Outside Figure 7 I found no number that differs.
- **Cell 13:** in 12 of the 26 weak recordings "the low value comes from drift and the choice was right". This fails for `sub-045_ses-01`. There the Fp-VEOG correlation stays at 0.79 after removal, and both other rules remove something else (cell 12). The record's "In 12 of 26 it does" has the same problem.
- **Cells 68 and 149, README:** the ERP "rises over the task in controls". The rise is +0.86 with p = 0.146 (cell 60). The group difference and the fall ON medication are significant; the rise in controls is not. The text should say so.
- **Cell 149:** "OFF medication, more years since diagnosis go with a larger drop of the ERP". This is stated as a finding, but p = 0.054 and the claim is not reproduced.

The other "**Result:" conclusions, README statements and record notes agree with the outputs, apart from trivial rounding (for example, PO7 0.46 against a printed 0.45).

### My round-1 reasons in the record

They are in my own words. Every sentence is verbatim from my report, apart from connecting labels such as "Problem 8." Some are shortened. For fig4c, fig6c-off, fig6c-on and fig7-delta, the record leaves out my point that the outcome changed with the blink rule. For fig7-delta it also omits that the `.mat` labels change it.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Blink-component selection | Addressed: diagnostics, a filtered-VEOG check and two ICA restarts were added. The uncertainty itself remains. |
| 2. Direction of the change | Resolved. Cells 68, 71, 74, 108 and 149 and the README state it. |
| 3. Seed dependence of fig6c-on | Resolved, with shares over 100 draws. |
| 4. Correlation readings | Resolved (cell 110). |
| 5. Weak evidence for fig5c | Resolved. The limits and a bootstrap are in cell 121. |
| 6. Medication label | Resolved. |
| 7. Instability of fig7-about-thirty | Stated, but with wrong numbers. |
| 8. Target counts | Resolved. |
| 9. Weak evidence for fig3d | Resolved. 72% of label shuffles meet the criterion (cell 101). |
| 10. Text not matching output | The two original mismatches are fixed. **The problem recurs in Figure 7.** |
| 11, 12, 13. PCA limit, optimistic accuracies, trial counts | Resolved. |
| Section C: script lines | Mostly resolved (cell 15). `CLASSIFY_DECREMENT.m` prints no line, so the 95% rule is not shown. |
| Section C: whether ON and OFF differ | Resolved for fig5c. For fig6c only the change within each state was tested. |

**What remains that bears on a conclusion:**

1. **Figure 7 text and record.** Correct them to the executed copy, or re-execute and update both together.
2. **Figure 7 reproducibility.** The removal procedure still gives different numbers between runs. I did not establish the cause. Each removal depends on the ones before it, so one borderline classification could change the rest of a run. Either fix it or withdraw the claim that machines agree.
3. **Blink removal.** Eight outcomes change under the template rule, alone or with squared amplitude in the case of fig7-about-thirty and fig5c being further ones. habituation-novel-only is the most fragile: the template rule and both ICA restarts give not reproduced.
4. **fig6c-on.** The conclusion (cell 136) omits that the difference measure correlates positively ON medication (0.43, p = 0.036, cell 134). The Figure 6 legend says ON had the opposite pattern to OFF, so this counts against the claim. The record's notes do give the value.

## 4. Critical findings

**No finding is rated `critical`,** and I would not raise any to it. None gives `versions` or `fixed_in`. The six data findings each name a cell, and it shows the core of what they state:

| No. | Finding | Cell | Rating | My view |
|---|---|---|---|---|
| 1 | Cut recording, sub-009 session 1 | 18 | major | Agree. The trial count reveals it. The cell does not print the statement that the README and `participants.tsv` are silent. |
| 2 | Medication label, sub-018 | 20 | major | Agree. The files visibly disagree. The six affected claims are listed in cell 150, and that list is correct. |
| 3 | 450 ms sound delay | 22 | major | Agree. It is the closest to critical, since onsets taken as given are wrong for two of three sounds. But the dataset's own Step2 script shows the 450 ms, and the late responses would be noticed. The 128 to 140 ms peaks are in cell 9, not cell 22. |
| 4 | Target counts | 24 | minor | Agree. |
| 5 | Task name and channel table | 26 | minor | Agree. |
| 15 | VEOG channel in 10 recordings | 12 | minor | Agree. The finding rightly leaves open whether the channel failed or the people blinked little. |
