**Verification report, round 2: Reichmann et al. 2022 on EBRAINS VTP5-8J9 v1**

Counts come from the files themselves. The claims file has 44 claims and the attempt record has 44 outcomes: 11 reproduced, 3 not_reproduced and 30 blocked (`too_large`). Two outcomes are marked `assumed: true`: fig1-haz-increase-over-generations and fig9df-stripes.

### 1. Outcomes

I agree with all 44 stated outcomes.

- **The 14 tested claims.** Each outcome matches its cell output: cells 17, 20, 23–25, 28, 31, 34, 37, 40, 43, 46, 49, 52, 55–56 and 59.
- **fig9df-stripes is now not_reproduced.** I agree. This is the change I asked for in round 1.
- **The 30 blocked claims.** I agree. Cells 1 and 6 show only FASTQ files, sample sheets and PDFs. Cell 9 times reading the reads at 11.8 h for one stream and 3.0 h for four. The claims file's header says RNAseq claims use the dataset.
- **Assumption for fig1-haz-increase-over-generations (the 25% band for "stable").** It is stated in the deviations and in cell 38. It is reasonable, because the claims file's criterion sets the band itself.
- **Assumption for fig9df-stripes (lower grayscale is darker).** It is stated in the deviations, in cell 57 and in findings 7–8. It is reasonable: cell 56 puts the 1D and 2D stripes (means 49.07 and 46.60) far below the whole body (114.34). One point against it is printed and should stay visible: the 2V panel S9h, also a stripe, has a mean of 130.00, above the whole body. The notes mention this, but do not say that it weakens the inference.
- **fig1b-f0-variation.** The criterion says "among the 40 F0 fish", but only 39 exist in the sheet. The outcome is on the 39, and cells 25–26 state that it depends on the missing male. I agree.

### 2. Sentences the printed outputs do not support

1. **The streaming rate.** Cell 11 says: "the streaming rate measured above (4.4 to 5.7 MB/s per stream over the runs made …) puts 181.5 GB at about 11 h for one stream". Cell 9 prints 3.94, 4.39 and 4.53 MB/s, 4.3 MB/s overall, and 11.8 h. The rate in this run is below the stated range, and the range itself appears in no output. The same "4.4 to 5.7 MB/s … about 11 h" wording is in the sequencing-depth notes and in all 29 other blocked notes of the attempt record. It does not change any outcome.
2. **Exact against asymptotic P.** The figs3-cohort1-similar-aggression notes say: "Exact and asymptotic P agree to two decimals." Cell 17 prints 0.17965 against 0.17349, which round to 0.18 and 0.17. The Summary (cell 63) says "the exact and asymptotic values agree where printed", which is also not true for cell 17. In every other table the two columns are identical, so they do not show agreement between two methods either.
3. **"The stripes" in the README.** The README says: "the stripes score far below the whole body, so higher values are lighter". In cell 56, panel S9h (2V, mean 130.00) scores above the whole body (114.34). "The dorsal stripes" is what the data support. Finding 7 lists the panels, so it is accurate.
4. **Lighter and darker in cell 60.** Cell 60 says: "Females are lighter in the stripes of panel h … and darker in those of panel i". This uses the lower-is-darker scale without saying so. The attempt record's figs9 notes use neutral wording ("higher grayscale values"), which is correct.
5. **"Untrimmed" for all samples.** Cell 63 says: "150 bp reads (every read of the smallest sample, so untrimmed)". Cell 10 supports this for F0_LAZ7 only. For the other samples, cell 4 covers only the first 180–183 reads of each file. Calling all the deposited files untrimmed is an extrapolation; the README carries the same wording.

Everything else in the conclusions, the Summary, the README and the notes matches the outputs, including the 14.5 s sensitivity threshold and the P values at 0, 10, 15 and 180 s (cell 25), all r and P values (cell 46), and all F, Tukey and group means (cells 55–56 and 59).

**My round-1 reasons in the attempt record.** They are stated faithfully and close to my wording, and fig9df correctly carries `agrees: false`. One small misattribution: the sentence "the cohort 2 claims could have been tested in part" is attached as the reason for every blocked claim, including the F0, F4 baseline and cohort 1 claims, where I did not make that point.

### 3. Round-1 points

| Point | Status |
|---|---|
| B1: sheets of Additional file 2 not listed | Resolved. Cell 14 lists them, cell 15 states the decision, and it is asked of a reader. |
| B2: 2D stripe direction never tested | Resolved. Cell 56 tests it, the outcome changed and is marked assumed. |
| B3: dependence on the missing 40th fish | Resolved (cells 25–26). |
| B4: sign word in fig2el | Resolved as far as an attempt can go. Cell 46 prints both readings, and it is in a finding and a reader question. |
| B5: raw or trimmed reads | Resolved for one sample (cell 10). |
| B6: fig8a `depends_on` | Resolved (cell 61). |
| C: the 60-minute limit | Now cited in cell 0. I still cannot check `docs/protocol.md`. |

Remaining points that bear on a conclusion:

- **fig9df-stripes** turns on the grayscale scale, which neither the paper nor the claims file sets. The 2V panel lying above the whole body (cell 56) is the one point in the data against the assumed scale.
- **fig2el-aggression-anxiety-correlation** turns on the claims file encoding "negative" without noting that the paper contradicts itself. This is a claims-file reading issue, which I report and do not correct.
- **fig1b-f0-variation** turns on a fish that is missing from Additional file 2.
- **Cohort 2 RNAseq claims:** whether they may be tested on Additional file 2 is left to a reader. The claims file header still misdescribes that file as holding only behavioural, morphometric and qPCR values.

A new observation that does not change an outcome: cell 10 shows the smallest sample has 16.0 million reads before trimming, counting both files. The descriptor gives a minimum of 19.8 million after trimming, so its numbers cannot describe this sample's deposited files. This supports finding 3, and the notebook prints both numbers without comment.

### 4. Critical findings

No finding in the attempt record is rated `critical`. Findings 1–3 are rated `minor`, and findings 4–8 have no severity. One rating I would change: finding 1 (the dataset holds only raw reads, no counts) blocks every main RNAseq analysis in a way the user would notice. By the stated definitions that is `major`, not `minor`.
