# Verifier report, round 2: Lakhani et al. 2024 on DANDI:001171

**Main result.** The conclusions, summary, README and attempt record do not describe the notebook I was given. Every unit-based conclusion (cells 35 to 191) reports unit counts or statistics from a different sort. In six claims the outcome differs too.

| | Reproduced | Partially | Not | Blocked |
|---|---|---|---|---|
| Attempt record (52 claims, 52 outcomes) | 21 | 8 | 23 | 0 |
| This notebook's outputs, by the claims file | 21 | 7 | 24 | 0 |

Cell numbers are 0-based.

## 1. Outcomes and assumptions

I agree with 46 of the 52 stated outcomes and disagree with 6. Agreement is with the outcome only; the numbers in the notes are wrong almost throughout (section 2).

**Disagree**

| Claim | Stated | Printed outputs give | Reason |
|---|---|---|---|
| overlap-units-robust | partially | **reproduced** | Cell 37: all four comparisons stay on the same side of 0.05 (0.888→0.979, 0.248→0.453, 0.068→0.063, 0.177→0.059). All four keep their direction. |
| fig3g-ko-responsive-vrc-increase-p16 | reproduced | **partially** | Cell 72: main effect p = 0.062, interaction p = 0.066. Tukey is significant at 195 and 326 only. |
| table1-threshold-same-p16 | not | **partially** | Cell 97: (a) p = 0.084. The WT mean is out of tolerance under both unit readings. |
| fig5-ko-wd-weaker-low-velocities-p21 | partially | **not** | Cell 134, deciding reading: KO WD is higher at 326 (+1.28 Hz). |
| fig6a-fs-overall-vrc-ko-p16 | reproduced | **not** | Cell 141: KO is higher at 195 and 797, so it is not lower at all six velocities. |
| figs2c-ko-bw-vrc-same-p16 | partially | **reproduced** | Cell 181: main effect p = 0.45, and no velocity is significant (0 deg/s: p = 0.09). |

**Agree**

| Claim | Outcome | Reason from this notebook |
|---|---|---|
| session-label-link | reproduced | Cell 11: 62 of 62 mice match, 0.0 ms. |
| fig1c-rs-fs-boundary | partially | Cell 34: crosses at 0.688 ms; overlap 25.4%, or 12.7% weighted against a limit of 12.5%. |
| fig2a-spontaneous-same-p16 | reproduced | p = 0.136. |
| fig2b-overall-vrc-lower-ko-p16 | reproduced | p = 0.0039; KO lower at 65 to 456. |
| fig2c-responsive-vrc-same-p16 | not | p = 0.0031; 7 and 11 units. |
| fig2d-proportion-lower-ko-p16 | reproduced | 58% against 44%, p = 0.41; power 0.14. |
| figs1a-any-whisker-lower-ko-p16 | not | 67% against 55%, p = 0.45. |
| figs2a-bw-vrc-same-p16 | not | p = 0.029. |
| fig3a-wt-spontaneous-decrease-p16 | reproduced | p = 0.009. Two variants change it. |
| fig3b-wt-overall-vrc-increase-p16 | not | WD lower by 5.4 Hz, p = 0.16. |
| fig3c-wt-responsive-vrc-increase-p16 | not | WD lower by 9.8 Hz, p = 0.033. |
| fig3d-wt-recruitment-p16 | not | 58% to 61%, p = 0.89. |
| fig3e-ko-spontaneous-decrease-p16 | reproduced | p = 0.0075; 14 of 16 WD units from one mouse. |
| fig3f-ko-overall-vrc-increase-p16 | reproduced | p = 0.046, very fragile. Six variants change it, including leaving out the re-timed mice. |
| fig3h-ko-recruitment-p16 | partially | 44% to 62.5%, p = 0.25; both shares out of tolerance. |
| fig3dh-ko-wd-recruits-less-p16 | not | 62.5% against 60.7%, p = 0.91. |
| fig3bf-ko-increase-smaller-p16 | not | (a) p = 0.95. (b) KO +4.4 Hz, WT −5.4 Hz. |
| fig4a-spontaneous-same-p21 | reproduced | p = 0.88. |
| fig4b-overall-vrc-shape-p21 | not | Interaction p = 0.28; no low velocity significant. |
| fig4c-responsive-vrc-low-velocities-p21 | reproduced | Interaction p = 0.0044; significant at 195 only. |
| table1-threshold-higher-ko-p21 | not | p = 0.31 (a) and 0.77 (b). |
| table1-threshold-lower-wt-wd-p16 | not | p = 0.46 and 0.63; WD higher. |
| table1-threshold-lower-ko-wd-p21 | not | p = 0.0996 and 0.092. |
| fig4d-proportion-same-p21 | reproduced | 20% against 31%, p = 0.22; power 0.14. |
| fig5a-wt-spontaneous-decrease-p21 | not | p = 0.78. |
| fig5b-wt-overall-vrc-increase-p21 | not | +2.5 Hz, p = 0.11. |
| fig5c-wt-responsive-vrc-same-p21 | partially | Main effect p = 0.60; significant only at 0 deg/s (p = 0.0115). |
| fig5d-wt-recruitment-p21 | not | 20% to 36%, p = 0.068. |
| fig5e-ko-spontaneous-same-p21 | reproduced | p = 0.165. |
| fig5f-ko-overall-vrc-increase-p21 | reproduced | p = 0.0064; higher at 195 to 797, in all variants. |
| fig5g-ko-responsive-vrc-increase-p21 | not | p = 0.14; no velocity significant. |
| fig5h-ko-recruitment-p21 | reproduced | 31% to 47%, p = 0.18; power 0.10. |
| fig5bf-ko-increase-smaller-p21 | not | KO +5.0 Hz, WT +2.5 Hz. |
| fig6b-fs-proportion-ko-p16 | reproduced | 55% against 48%, p = 0.72; four variants change it. |
| fig6c-fs-wt-overall-vrc-increase-p16 | not | −1.1 Hz, p = 0.76. |
| fig6d-fs-wt-recruitment-p16 | not | 55% to 46%, p = 0.64. |
| fig6e-fs-ko-overall-vrc-increase-p16 | not | +0.25 Hz, p = 0.97. |
| fig6f-fs-ko-recruitment-p16 | reproduced | 48% to 67%, p = 0.22. |
| figs1b-wt-any-whisker-same-p16 | reproduced | 67% to 82%, p = 0.23. |
| figs1cf-ko-any-whisker-same | partially | p = 0.025 at P16, 0.091 at P21. |
| figs1d-any-whisker-same-p21 | reproduced | 29% against 43%, p = 0.13. |
| figs1e-wt-any-whisker-increase-p21 | reproduced | 29% to 55%, p = 0.002, in all variants. |
| figs2b-wt-bw-vrc-increase-p16 | not | p = 0.013, WD lower. |
| figs2d-bw-vrc-low-velocities-p21 | not | Interaction p = 0.78. |
| figs2e-wt-bw-vrc-same-p21 | reproduced | p = 0.95. |
| figs2f-ko-bw-vrc-increase-p21 | partially | Main effect p = 0.12; significant at 195 (p = 0.014). |

**Assumptions** (51 outcomes carry `assumed: true`)
- The sort, layer rule, re-timing, ANOVA term, Tukey form, direction rule and Table 1 readings are stated. Apart from the sort they are reasonable.
- The sort is said to be "Assumed to sample the same cells", and the record itself doubts this. I agree with the doubt; the outputs do not support the assumption.
- Not stated: the best-whisker reading (most significant response against highest rate) is missing from the deviations of the figs2 claims. The claims file calls it open, and it changes figs2c here.
- Not stated: the sort depends on the run (section 3, N1).

**Claims file.** I found no misreading of the paper.

## 2. Sentences the outputs do not support

**All conclusions from cell 35 to 191.** Unit counts, p values, mean differences and medians come from another run. In 28 of them the list of variants that change the outcome is also wrong. The attempt record's notes repeat the same text, and its `measured` values for fig1c, fig3d, fig3h, fig3dh, fig5d and Table 1 do not all match either.

Quotes that bear on an outcome:

| Cell | Quoted | Printed |
|---|---|---|
| 38 | "fig5h 20% of 35 against 50% of 28, p = 0.012 (was 0.11). 3 of 4 comparisons keep their side" | Cell 37: 26% of 31, 50% of 26, p = 0.059; 4 of 4 |
| 73 | "Main effect of condition p = 0.021, condition by velocity p = 0.019" | Cell 72: 0.062, 0.066 |
| 98 | "121 against 473 degrees/s … Mann-Whitney p = 0.006" | Cell 97: 177 against 376, p = 0.084 |
| 135 | "the KO WD curve is lower at all three slow velocities" | Cell 134: +1.28 Hz at 326 |
| 142 | "the P16 KO curve is 1.0 Hz lower on average"; "Reproduced" | Cell 141: −0.27 Hz, and higher at two velocities |
| 182 | "0 (lower)"; "1.3 Hz higher on average" | Cell 181: nothing significant; −1.62 Hz |

Other sentences:

| Cell | Quoted | Printed |
|---|---|---|
| 10 | "A noise of about 4" | Cell 9: 4.97 |
| 27 | "99 L5/6 RS units at P16 … 265 at P21" | Cell 24: 98 and 249 |
| 27 | "20 single units shared more than half of their spikes" | Cell 24: 809 − 785 = 24 |
| 27 | "34% at P21" (FS share) | 145 of 394, 37% |
| 27 | "The other two (230822 and 240221) … have more pairs of spikes within 1 ms than they have on average at 20 to 50 ms" | Cell 25: true for 230822 (6 against 3.6), false for 240221 (1 against 9.4) |
| 27 | "Four of the six example units show the gap" | 240509 has 46 pairs at 1 to 2 ms against a mean of 26.5 |
| 35 | "793 units"; "4 of the 5 seeds" | Cell 34: 785; 3 of 5 |
| 192 | "20 findings of the paper are reproduced, 8 partially and 23 not" | 20, 7 and 24 |
| 192, README | "55 P21 WT units" | Cell 24: 52 |
| 192, README | "the code's version of the missed-spike criterion changes 13 outcomes" | Cell 31: 11 |
| 192, README | "10 of the 11 P16 KO WD RS units in a barrel come from one mouse" | Cell 69: 14 of 16 |

- The six wrong outcomes are repeated in the summary table and the README table.
- README: "takes about 50 minutes". Cell 193 prints 38.8. This is minor, as run time varies.

**Sentences that hold.** These match the outputs:
- 15 P16 WT RS units, and FS at 52% at P16.
- 70 of 72 marks.
- "20 of 49" claims unchanged by any variant.
- Sort variants changing 3 and 15 outcomes.
- 44 P21 WT WD units from 3 mice.
- The time offsets, the duplicate file, the units and dates, and day 230718.

**Attempt record: my round-1 reasons.** All 52 are given verbatim, with the right outcomes.

**Attempt record: the author's responses.** Several do not match these outputs:
- "11 outcomes changed". Against this notebook, 8 differ from round 1.
- fig3g, table1-threshold-same-p16, fig5-ko-wd-weaker and figs2c are said to have changed. Here they equal round 1.
- overlap-units-robust is said to be kept. Here it changes to reproduced.
- fig6a is said to have become reproduced. Here it becomes not reproduced.
- figs2f: "with the error pooled over velocities the outcome would still be not reproduced". Cell 31, column Q, gives partially.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, units are not the paper's | Disclosed in the text and conclusions. The limit itself remains. |
| B2, spontaneous rate | Resolved. Cell 23 uses every deflection for all mice; the step 3 variant changes nothing. |
| B3, Tukey error term | Resolved. The form is chosen from the paper's own curves (cell 29) and the others are shown. |
| B4, missed-spike criterion | Disclosed, not removable. 1655 of 5297 clusters pass it; the code's rule changes 11 outcomes. |
| B5, sort settings | Resolved as asked: five variants, quality output, and an honest statement on tuning. They show strong dependence (3 to 15 outcomes change). |
| B6, layer limits | Resolved. 200 µm and each recording's own sign change alter nothing; 21.65 µm is shown to be unusable. |
| B7, low power | Resolved; stated in each share conclusion. |
| B8, few mice | Resolved in form; the counts are stale. |
| B9, mixture solutions | Resolved; the seed count is stale. |
| B10, direction rule | Resolved; stated, with a variant (changes fig3c and figs2b). |
| B11, re-timed mice | Resolved; the variant changes fig3f, fig6a and figs1cf. |

**What remains and bears on conclusions**

- **N1. The text and the executed notebook come from different sorts.**
  - `wd.sort_all` says "the sort has no random step, so a session gives the same units". The two sets of numbers contradict this, unless the text was written from older code, which I cannot tell.
  - A likely cause is floating-point rounding that differs between machines (`fastmath` float32 filters, PCA). In a synthetic test, isosplit6 0.1.4 gave identical labels for identical input, but different labels, and once a different number of clusters, after a relative change of 1e-6. I did not test this on the recordings.
  - If the code is the same, a re-run alone changes 6 of 52 outcomes. That must be disclosed, and those six treated as unstable.
- **N2. All conclusions, the summary, README, notes, `measured` values and responses must be regenerated from one execution.** Deriving them from the printed results would prevent a repeat.
- **N3. The limits of B1 and B4 stand.** "Not reproduced" cannot be read as a failure of the paper.

## 4. Critical findings

One finding is rated critical: **number 1, trial times of three mice.**

- **Named cell.** `finding-trial-clock` is the tag of cell 14, which shows the mismatch:
  - 240131: step 3 starts at 608.3 s, before step 2 ends at 716.6 s.
  - 240209: step 3 ends at 4669.5 s in a recording of 4078.4 s, 591 s too late.
  - Response ratios at the stated times are 1.2 to 1.7 in the four blocks. The other tested blocks have at least 3.3.
- **Not in the named cell.** The offsets (+203.13, −599.46, +7.06 s) and the restored response (17.8 to 41.4 times baseline) are in **cell 16**, whose figure confirms them. The finding should name that cell too.
- **Rating.** Critical is right: signals and trial times are on different clocks. It is clearest for 240629, where nothing in the table shows the error. In 240131 and 240209 the block times give it away to a user who checks them.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.

**A rating I would change.** Finding 4 (recording 221005 deposited as two files) is rated major. Cell 7 supports it: same trial table, signal samples and SHA-256. "One recording deposited as two" is the protocol's own example of critical, and an analysis that loops over files would count the units twice without warning. I would rate it critical. The argument for major is that both files carry the same subject ID and checksum.
