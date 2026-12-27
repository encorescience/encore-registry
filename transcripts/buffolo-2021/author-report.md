I tested 4 of the 42 claims: 2 are reproduced and 2 are not. The other 38 are blocked because the Zenodo record does not hold their data. The entry passes `tools/entry.py all`, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `fig1e-neuron-rest-protein-up` | not reproduced | 1.267 vs 1.000, n = 6 and 6; t test p = 0.054, Mann-Whitney 0.11 to 0.13 (paper prints p < 0.05) |
| `fig1h-neuron-nuclear-bcatenin-up` | reproduced, on an assumption | 1.551 vs 1.000, n = 30 and 26; t test p = 0.0004 |
| `fig6b-control-excitatory-density-down` | not reproduced, on an assumption | 0.518 vs 1.203; uncorrected p = 0.157, Bonferroni 0.31 to 0.94 |
| `fig6b-rest-ko-occludes-excitatory-density` | reproduced, on an assumption | uncorrected p = 0.143, Bonferroni 0.29 to 0.86; interaction p = 0.75, so weak support for occlusion |
| `fig3a`, `fig3b`, `fig3c`, `fig3d`, `fig6bd` | blocked, `data_missing` | some of their groups are deposited; those comparisons are shown but decide nothing |
| the other 33 | blocked, `data_missing` | no data in the record |

Both claims that were not reproduced go in the paper's direction.

## 2. Dataset, assumptions and questions

**Dataset**
- **Contents:** the record is one 15 kB workbook with five measures, behind parts of Figures 1e, 1h, 3a to 3d and 6b. It has only one version, which I pinned.
- **Missing identifiers:** no value is tied to an experiment, preparation, coverslip or cell, and nothing says how values were normalised.
- **Blank control cells:** four cells are blank in the ΔCre vehicle column of the VGLUT sheet. The normalisation implies counts of 1, 0, 0 and 0 there. Without them the control mean is 1.20 instead of 1. Filling them in does not change either Figure 6b outcome.
- **Figure labels:** two sheets carry figure numbers that differ from the published ones.
- **Fixed controls:** most IL-1β controls are set to one fixed value, so their spread is lost.
- **About the paper:** the Figure 6b values are not normal in three of four groups, where the Methods call for Kruskal-Wallis and Dunn's tests. The legend names a two-way ANOVA. Both give the same outcomes.

**Assumption:** each deposited value is one data point. For Figure 1h this matters: with one mean per normalisation block (2 vs 2), p = 0.19.

**Questions for the paper's authors:**
- What is one data point in Figures 1h and 6b, and which values share a coverslip or preparation?
- Were values left out of the ΔCre vehicle group?

I asked a reader no questions.

## 3. Points on the protocol

1. **Unit differs from the figure.** The claims file takes the plotted point as the unit, but the record has 26 and 30 values where it reads four points per group. I used each value and marked the outcome as assumed.
2. **Partly present data.** The protocol does not say what to do when only some groups of a claim are deposited. I blocked those claims and showed the possible comparisons in a separate section.
3. **Absence claims that depend on a failed claim.** The occlusion claim counts as reproduced even though the effect it should abolish was not found. I followed the criterion and said so in the notes.
4. **Deposited values that miss the printed p-value.** No finding kind fits this. I used `other`, about the data.
5. **Mapping columns to panels.** The protocol does not say how to record a mapping inferred from sheet headings. I recorded it as a deviation for Figures 1e and 1h; for Figure 6b it is only in the notebook's data check.
6. **No figures under `paper/`.** It holds only text and the supplement. The publisher's image server returned 503, so I relied on the claims file's description of the figures.
7. **`docs/design.md` is out of date.** It describes DANDI only and lists fewer blocking reasons than the protocol.

## 4. Runtime and failures

The notebook runs in about 14 seconds from a clean environment, and the whole session took about 10 minutes. Apart from the figure download, the only failure was an error in an exploratory script, which I fixed. A harmless SciPy precision warning remains in the output for the REST protein controls that are all 1.

The files are in `entries/buffolo-2021/` and `attempts/buffolo-2021-01.yaml`.
