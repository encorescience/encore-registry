The attempt on martinez-caballero-2024 is finished: of 27 claims, 23 are reproduced, 4 partially reproduced, and none blocked or failed. The entry passes its checks with 0 errors and runs clean, and the handover package is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| defeat-threat-declines | reproduced |
| defeat-threat-lower-7ni12 | reproduced |
| defeat-avoid-latency-shorter-7ni12 | reproduced |
| defeat-welch-latencies-ns | reproduced |
| defeat-coping-times-no-difference | reproduced |
| fig1a-open-arm-entries | **partially reproduced** |
| fig1b-open-arm-entries-percent | **partially reproduced** (assumption) |
| fig1c-open-arm-time | reproduced |
| fig1d-open-arm-time-percent | reproduced |
| epm-latency-total-entries-ns | reproduced |
| fig2-social-interaction | **partially reproduced** (assumption) |
| fig3a-tst-immobility | reproduced |
| fig3b-tst-latency | reproduced |
| short-term-7ni-no-rescue | reproduced |
| ort-no-effect | reproduced |
| fig4b-cpp-score | reproduced |
| cpp-score-7ni-vs-vehicle-ns | reproduced |
| fig4a-cpp-time-anova | reproduced |
| fig4a-cpp-only-vehicle-defeated | reproduced |
| table3-open-arm-time-defeat-behaviour | reproduced |
| table3-isi-defeat-behaviour | **partially reproduced** |
| table3-defence-immobility-cpp | reproduced |
| table3-immobility-isi | reproduced |
| cpp-open-arm-latency | reproduced |
| table3-open-arm-entries-isi | reproduced |
| table3-open-arm-measures-intercorrelated | reproduced (assumption) |
| table2-defeat-behaviours-correlated | reproduced |

This is the paper's own data. The printed F and r values I compared come back to rounding, except the F for `%EOA`, and so do all 48 group means of Table 1.

**Why four are partial:**
- **fig1a:** the 7-NI7 group does not differ from control even without correction (p = 0.15), but the paper prints p < 0.05.
- **fig1b and fig2:** vehicle mice miss significance when Bonferroni covers all six pairs.
- **table3-isi:** the correlation with attack is +0.369, as in Table 3. The Results text calls it negative.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** `LDIPS` (hole-board latency) holds the same 12 values, in the same order, in both 7-NI groups. The files do not say which group they belong to. The paper does not report this test.
- **Major:** `PEOA` (`%EOA`) does not follow from the entry counts in two mice.
- **Minor:**
  - Three splash-test values of one mouse are the means of the four mice above it.
  - Five mice have no place preference score and no reason is given.
  - Two mice that were analysed fall below the paper's 33% bound, taken over a 900 s session.
  - One mouse with no threat has a latency of 0 s, where other absent behaviours have 300 s.
  - The readme has gaps and misnames two columns.

**Assumptions**
- **Bonferroni covers all six pairs.** This decides fig2, which would be reproduced with three pairs. The support is not decisive: six pairs match 15 of the 22 printed significance levels and three pairs match 16. Only six pairs give all the levels printed for latency to immobility.
- **`%EOA` is used as deposited.** It gives the paper's Table 3 correlations; the recomputed values do not. fig1b rests on both assumptions, and table3-open-arm-measures on this one.

**Questions for the paper's authors**
- Which pairs did Bonferroni cover, and was another test used for `EOA`, `%EOA` and `ISI`? Games-Howell gives every printed level for `%EOA` and `ISI`, and two of three for `EOA`.
- Which pre-conditioning day is `PREC`, how was the 33% to 66% rule applied, and why do five mice lack a score when three were excluded?

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **Two rules for multiple readings.** Under Reader, a match under any reading counts for an ambiguous number; for a method detail, all readings must agree. I treated the Bonferroni family as a method detail.
2. **Data that contradict themselves.** Nothing says which to use when a deposited column disagrees with its own source columns. I used the deposited one, showed both, and marked it as an assumption.
3. **Severity of an error in an unreported measure.** The scale does not consider whether the paper uses the column. I rated `LDIPS` critical because nothing in the files shows the error.
4. **Paper contradicted by its own data.** No finding kind fits when the files are sound but a printed p value cannot follow from them. I used `other`, about the paper.
5. **Evidence for an assumption reaches the verifier.** Handover removes only "Result" cells and the summary, so my post-hoc comparison section stays in. I left it, since the verifier has to judge the assumption.

## 4. Runtime and failures

The notebook runs in 12 s, and the work ended at 13:40 UTC. No analysis failed. `git status` lists untracked dotfiles in the repository root, such as `.bashrc` and `.mcp.json`. They look like sandbox placeholders, so the workflow should stage files by name.

The files to commit are `entries/martinez-caballero-2024/` and `attempts/martinez-caballero-2024-01.yaml`.
