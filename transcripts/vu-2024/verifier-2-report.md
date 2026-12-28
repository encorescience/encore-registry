## 1. Outcomes

The claims file has 26 claims and the attempt record has the same 26: 16 reproduced, 9 partially_reproduced, 1 not_reproduced. "Main" is `reproduce_vu_2024.ipynb`, "zenodo" is `zenodo_vu_2024.ipynb` and "jaw" is `jaw_vu_2024.ipynb`. Numbers in brackets are cell indices.

**I agree with all 26 outcomes**, including `fig7ef-single-ventral-fiber`, now partially_reproduced. With 5 million draws, fiber 13 of OptoD1_10 has a one-sided p of 0.01046 to 0.01063 (jaw [9]). I read the new helper functions (`bootstrap_p`, `missing`, `moves`) and found no error, but I did not run them.

Four outcomes hold only on a stated reading:

| Claim | What it depends on |
|---|---|
| `figs5-isosbestic-no-pattern` | The light ratio is 0.550 as stamped and 0.507 with the paper's onsets. The paper's own estimates give 0.499 (0.00205/0.00411, zenodo [11]). |
| `figs4eh-patterns-not-movement` | The measure is raw DF/F. With the pre-stimulus mean removed, both stimuli pass (main [43]). |
| `fig6g-dorsal-spread` | Fibers 8, 9 and 21 are kept. Without them the interval excludes 0 (main [72]). |
| `fig7ef-single-ventral-fiber` | The threshold is p < 0.01. At p < 0.05, the level in the Figure S7B legend, exactly one fiber per mouse passes. |

**Assumptions**
- `fig3-freely-moving-signals` is the only outcome with `assumed: true`. The rule (a peak above the 95th percentile of random windows, in every approach) is stated and reasonable.
- `figs1-no-tissue-damage` also has no criterion in the claims file. The tip test is the paper's, but the rank test between fibers is the author's choice. This is disclosed under `deviations`; consider whether it also needs `assumed: true`.

## 2. Sentences checked

The numbers in the conclusions, summaries, README and notes match the printed outputs, except as follows.

**Bearing on a conclusion**

1. **jaw [10], "'Medial' does not".** The record's notes say the same ("so the medial part does not").
   - The ranks are correct (7th of 8 and 6th of 10 from the midline), but they do not contradict the paper.
   - The paper's next sentences say most ventral fibers without an effect "were located more anteriorly and medially". The effective fibers being more posterior and more lateral than the others is what the paper reports.
   - "Posterior medial striatum" names a region. A rank among ventral fibers does not test it.

2. **jaw [10], "which fibers of that mouse the code left out, could not be checked".** Finding 21 repeats this.
   - The Figure S7B legend gives 11, 10, 7, 10 and 8 trials for the single fibers of the second mouse.
   - jaw [9] prints 11, 9, 10, 7, 9, 9, 10 and 8 for fibers 1, 10, 12, 13, 15, 43, 44 and 49.
   - Dropping the three nines gives the legend's list in order. The paper therefore kept 1, 12, 13, 44 and 49, and left out 10, 15 and 43.
   - This also ties the printed p = 0.012 to fiber 13. Only the position of fiber 13 remains uncheckable.

3. **main [47], "even a 415 nm channel with no response at all would give a ratio above 0.5".**
   - This is true as stamped: 0.00226/0.00433 = 0.52 for the light.
   - With the paper's onsets the 470 nm light median is 0.00470 (zenodo [13]), and the ratio would be 0.48.
   - "The criterion could hardly be met" is sound for the tone and too strong for the light. The notes make the same argument.

4. **main [47] and the `figs5` notes.** They say the paper's estimates fail for the tone, and the notes add that they pass for the light "by a hair". Neither says the consequence: on the paper's own estimates the claim would be partially_reproduced.

5. **main [44], "so the tone would meet the criterion".** This is correct but incomplete.
   - The light also passes under that variant (r = 0.799), so the whole claim would be reproduced.
   - The Figure S4E legend describes the measure as the "largest amplitude mean ∆F/F change", which leaves room for that reading.

**Not bearing on a conclusion**

6. **main [80] and jaw [11], "partially reproduced (seed sensitive)", and `seed_sensitive: true`.** The test that now decides gives the same answer under all five seeds (jaw [9]). Only the 10,000-draw version is seed sensitive.

7. **README, jaw notebook "About 25 minutes, nearly all of it reading from Zenodo".** Reading took 252 s (jaw [1]), and the cell timestamps span under 5 minutes. The zenodo notebook, given as 7 minutes, took a little over 4.

8. **Finding 10, "the published estimates correlate with those at 0.99 or more".** This holds pooled over mice. DL29 alone is 0.979 for the light and 0.987 for the tone (zenodo [5]). The `fig4-link-published-results` notes do not mention this.

9. **main [4], the fluorescence rises "hardly at the same times moved 3 s earlier, in all seven mice".** This is weak for DL30, at +0.0014 against +0.0006 (main [3]).

10. **zenodo [23], "after which DF/F stays below 0.013".** The output covers only the 5 s from consumption on (zenodo [22]).

**My round-1 reasons.** All 26 are in my words or close to them, with points from my sections B and C merged in. Nothing is misattributed. Three omissions matter somewhat:
- `fig1d`: that the week range was fixed after week 13 was known to fail. The notes do say it.
- `figs5`: that the paper's own estimates also fail.
- `fig7ef`: that exactly one fiber per mouse holds at p < 0.05 under every seed.

**Claims file against the paper**
- `fig7ef` follows the main text (eight fibers, p < 0.01), which conflicts with the Figure S7B legend. The record says this is asked.
- `fig6-tdtomato` says 13 sessions each, while the paper gives only a total of 26. The record says this is asked.
- The header calls DL18's 14 tones "its 14 tones of 12 kHz", implying the other 30 differ. The paper's text does not say so, and finding 17 rightly asks.

## 3. Round-1 points

**Resolved**

| Round-1 point | How it was resolved |
|---|---|
| B1, `fig1d` | The alternative reading of the weeks is stated next to the outcome. |
| B3, `fig7ef` | More draws and a two-sided test were run, and the outcome changed. The location part is still open (below). |
| B4, `figs1` | Limited to the paper's test everywhere. |
| B5, `fig3` | The untested half is named in main [0], the summary and the README. |
| B6 and B7, claims file | Recorded as asked in the questions file, which I was not given. |
| B8, `fig6-inclusion-counts` | Both readings were run. The counts are 24, 16 and 22, still partial. |
| B9, `fig6gh` and `fig6g` | The variants were run, and the dependence of `fig6g` is stated. |
| B10, tdTomato | A detection limit is given: 60% of tests would find the median Opto2 rise. |
| B11, `figs3` | The 0.04 mm shift was run and all three parts hold. |
| B12, `figs4eh` | The baseline variant was run. |
| B13, null test | The printed p is explained, and finding 19 covers it. |
| Section C, DL18's 14 tones | All tone claims were rerun and no outcome changes (main [61]). |

**Partly resolved**
- **B2, `figs5`:** the alignment was tested and does not change the outcome. The wording needs items 3 and 4 above.
- **Section C, MATLAB equivalence:** MATLAB was not run. Single trials agree at 0.9999 or more in six mice. DL18 is lower (0.985 and 0.973), and the cause was not found, as stated.

**What remains that bears on a conclusion**
1. `fig7ef`: withdraw or reword the "medial" verdict, and use the legend's trial counts to identify the fibers the paper kept.
2. `figs5`: say that the light sits on the threshold and that the paper's own estimates would give partially_reproduced.
3. `figs4eh`: say that the baseline variant would make the whole claim reproduced.

None of these changes a stated outcome.

## 4. Critical findings

**No finding is rated `critical`.** Of the 21 findings, the first 8 carry a severity: 4 major and 4 minor. None gives `versions` or `fixed_in`.

I would not raise any of them to critical on the present evidence. The closest is **finding 1** (DL18's 44 tones, rated major):
- zenodo [7] shows 44 tones, 14 of them used by the paper, one label, and a session description that says 12 kHz.
- Nothing printed shows that the other 30 are mislabelled. The two response patterns correlate at 0.95 across fibers, and no outcome changes with the 14.
- Major is right for now. If the authors confirm that the 30 were not 12 kHz tones, it becomes a wrong label that the files do not reveal, and I would rate it critical.

The other seven ratings are reasonable. Three findings state something that their named cell does not show:
- **Finding 2:** the 9 rewards the paper used are printed in zenodo [8], not main [6].
- **Finding 4:** the 22 responding locations are printed in main [66], not main [8].
- **Finding 5:** main [9] lists the subjects only. It does not show what the Zenodo deposit holds.
