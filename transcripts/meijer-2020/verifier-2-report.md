# Round 2 verification: Meijer et al. 2020, HT6M-VF v1

Cell indices: **A** = `reproduce_meijer_2020.ipynb`, **D** = `decoding_and_model.ipynb`. I worked from the printed outputs and re-ran nothing. I searched the paper's methods and legends for specific points but did not reread it in full.

## 1. Outcomes and assumptions

The claims file has 52 claims and the attempt record 52 outcomes: 26 reproduced, 12 partially reproduced and 14 not reproduced. Of these, 34 are `assumed` and 7 are `seed_sensitive`.

**I agree with 51 of the 52 outcomes and disagree with one.**

- **`fig5f-audiovisual-reportability-stronger-in-al`: stated reproduced, I give partially reproduced.**
  - In its own cell (A147), the five seeds give reproduced, reproduced, partial, not, partial.
  - A144 and A150 print the same test under the same main reading. All ten of those runs are partial (FDR p 0.079–0.173, uncorrected p < 0.05).
  - Together that is 2 reproduced, 12 partial and 1 not, out of 15 draws.
  - The second matching hit-neuron reading gives "not" in 14 of 15 draws and partial in 1. The files' own flags give "not".

**Agreed, with remarks:**

- **`fig5e-hit-neuron-count` (reproduced):** the main reading (bab/a/c) is not what secures this. Over the 20 draws in A130, A134, A137 and A140, it puts both areas within tolerance in 10, one area in 9 and none in 1. The second matching reading (aab/b/c) does so in 20 of 20.
- **Choice of the main hit-neuron reading:** the tie-break by the Figure 1M fractions is stated and defensible. It is still post hoc, and it mixes per-day selection with a pooled AUC. Four outcomes rest on it. Under the steadier second match:
  - Figure 5E both areas is partial in 4 of 5 seeds.
  - Figure 5E audiovisual is partial in 3 of 5.
  - Figure 5F audiovisual is "not".
  - Figure 5G is partial in 5 of 5.
- **`fig5g` (reproduced):** fragile, holding in 4 of 5 seeds with p from 0.011 to 0.057.
- **`fig5e-more-both` and `fig5f-visual` (not reproduced):** I agree under the new main reading. Both depend on it: the bootstrap rule gives partial for the first, and reproduced in 13 of 15 draws for the second.
- **`figs2hi` (not reproduced):** the printed threshold p is 0.050, coded as not below 0.05. That is a coin flip against partial.
- **`fig4e` (not reproduced):** the test fails in 3 of 5 seeds, and the percentage is outside tolerance in all five.
- **`fig4h-weaker`, `fig4f-varies`, `fig4h-same`:** the criteria are met, but shuffled labels also meet them in 40, 33 and 37 of 40 runs (A122). These outcomes carry little evidence, and the notes say so.

**Assumptions:** every assumption behind an `assumed: true` outcome is stated and reasonable. I found no misreading of the paper in the claims file that changes a test.

## 2. Sentences against the printed outputs

The text of each "Result:" conclusion is repeated in the record's note, so each error in a conclusion below is also in the record. Statements and outcomes in the README and A's Summary table match the claims file and record.

**The text and the deposited outputs come from different executions.** No outcome changes, but the text or the outputs should be replaced so that they match.

| Cell | Text says | Output prints |
|---|---|---|
| A66 (outputs A65) | AL median "5.5%" | 5.631 (5.6%) |
| A66 | "p = 0.003" | 0.004 |
| A66 | "22 V1 and 17 AL fits did not converge" | 21 V1 (149 − 128), 17 AL |
| A66 | "p is 0.003 to 0.007" | 0.002 to 0.007 |
| A72 (outputs A71) | "medians 8.2% and 11.1%, p = 0.056" | 8.1% and 11.1%, p = 0.050 |
| A72 | "p = 0.024" with every converged fit | 0.021 |
| A72 | noise "p from 0.032 to 0.095, below 0.05 in 11 of 20 repeats" | 0.034 to 0.079, 7 of 20 |

The record's responses on `fig2e` and `figs2hi` have the same problem. They describe a re-run giving "5.5% and p = 0.003", "p = 0.056" and "11 of 20", but the supplied notebook prints 5.6%, 0.004, 0.050 and 7 of 20.

**Other unsupported or overbroad sentences:**

- **D17 (output D16): "The same holds with responsive neurons only."** The criterion is met, but the pattern of signs differs. Before the stimulus, Naive Bayes F1 is +0.022 and forest AUC +0.041. The other four are negative: NB AUC −0.014, logistic AUC −0.031, logistic F1 −0.033 and forest F1 −0.027.
- **D17 (output D19): shuffled labels put "AL in none".** AL leads before the stimulus in 1 of 20 shuffles; during the stimulus it is 0. Minor.
- **Finding 21 and both Summaries (A169, D26): "A significant area difference by this test is therefore no evidence of a difference in what the areas encode."** This is too broad. In D19, shuffles give a V1 lead before the stimulus in only 1 of 20 (visual) and 0 of 20 (audiovisual), as D8 and D11 themselves say. The sentence holds for AL leads only.
- **D14: "because F1 for misses follows the share of misses".** This rests on correlations of 0.42 and 0.47 over nine recordings, measured before the stimulus. "Because" is too strong.
- **A167 and the record's `reviewed` text: "repeats every result that uses them with other cuts".** A168 does not repeat three sets of results: the per-day (O1 b) readings of Figures 1M–2 and of the stimulus decoders, `figs4hk`, and the within-day decoding of Figure 5H.
- **A84 (output A83): "Leaving blank trials out of the fits gives p = 0.16".** This is true for O7 a only; O7 b gives 0.031. Minor.
- **Finding 9 and the Summary: "seven of them change with it".** This is true across the three featured readings. Over all 64, `fig5f-AL-AV-above-V` and `figs5ad` change too, so the count is at least nine.
- **Findings 1, 5 and 6:** what they say the data descriptor states (9 mice, ranges, 25% shares) is not printed in either notebook, so I could not check it. The dataset facts are printed (A7, A19, A11).
- **README:** seed-sensitive claims appear as "Reproduced (assumed)" with no seed mark, which misleads most for `fig5f-audiovisual`. I could not check the stated run times.

**Omissions that bear on conclusions:**

- **Other day cuts (A168)** are printed without comment and are missing from the hit-neuron notes:
  - Hit-neuron count: partial at 3 and 6 days, "not" by block and by file.
  - Figure 5E audiovisual: "not" at second-best, 5 and 6 days; reproduced by block.
  - Figure 5E visual: reproduced at 4 and 5 days.
  - Figure 5F audiovisual: FDR p 0.133 (3 days), 0.076 (6 days) and 0.072 (block).
- **A107:** with split trials, both AL ANOVAs stay significant (p = 0.012 and 0.0038). The note does not say so.

I compared all other conclusion sentences with their outputs, and they are supported.

**My round-1 reasons:** the record gives all 52 outcomes and reasons in my own words, with my numbered problems appended. "49 of 52 agree" is correct. The `reviewed` summary names only problems 1, 2, 3, 5, 6 and 10; the others appear in the per-claim reasons.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Hit-neuron reading | Resolved; all 64 readings are printed. The new main reading creates the `fig5f-audiovisual` and choice-of-reading issues in section 1 |
| 2. Modulated neurons near chance | Resolved (A121–122, finding 20) |
| 3. Figure 5H | Resolved (D18–19), apart from the overbroad wording of finding 21 |
| 4. Staircase-only fits | Resolved |
| 5. Seeds | Mostly resolved; remains for `fig5f-audiovisual` |
| 6. Decoder directions | Resolved (A74–89, A116, A119) |
| 7. Index scale | Resolved (A101) |
| 8. Means against ranks | Resolved (A58, A61) |
| 9. Early licks | Resolved (A166) |
| 10. Inferred days | Mostly resolved (A168); the gaps and unreported changes in section 2 remain |
| 11. Wrong description | Resolved |
| 12. Reduced runs | Unchanged, and stated |

**What remains that bears on a conclusion:**

1. Change `fig5f-audiovisual` to partially reproduced.
2. State in the hit-neuron notes how the results depend on the day cut and on the choice between the two matching readings.
3. Narrow finding 21 to AL leads.
4. Bring the text of A66 and A72, and the matching record entries, into line with the outputs.

## 4. Findings rated critical

**None of the 21 findings is rated `critical`, and I would rate none critical.** There is therefore no `versions` or `fixed_in` to check, and none is given.

The outputs show no sign of silently wrong data. In A3, no recordings are duplicated (at most 13.5% identical trials among the first 200), the clocks are aligned, every hit has a lick and no miss has one.

I agree with the other ratings:

- **Findings 1–3, major:** missing recordings (A7), missing day markers (A9) and undocumented fields (A15). Each blocks or changes a main analysis, and a user would notice.
- **Findings 4–7, minor:** evident from the values or easy to work around (A17, A19, A11, A13).
- **Findings 8–21:** no severity given, and I propose none.
