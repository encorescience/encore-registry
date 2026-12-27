I wrote `claims/feierstein-2006.yaml` with 39 claims. The schema and quote checker reports 0 problems.

**Text read:** the version of record (Neuron 51:495-507), including the Methods, and the full Supplemental Data (16 pages, Figures S1 to S5). I also viewed Figures 1, 3 to 9, S1 and S4 in the PDF; the few values read off a figure are marked as such. The paper links no code, and I did not look at the dataset's data.

**Counts**

| | Claims |
|---|---|
| With a quote | 38 |
| With an `inferred` note (the example-cells claim) | 1 |
| With statistics (the only between-group test printed, chi-square p > 0.5) | 1 |
| With a criterion | 39 |
| With expected values | 28 |

**Details left open, with the readings named**
- **Trials used:** correct trials only, or correct and error, where a panel does not say.
- **Denominators:** units with fewer than ten trials in a condition are kept as non-selective or dropped. For 133/463, it is all eligible units or only the modulated ones.
- **Epoch modulation:** the 250 ms windows sit at the epoch start, at the epoch end, or cover the whole epoch. The baseline is pooled or per trial type.
- **Return movement (41/221):** the Methods define no initiation window. Readings are goal port exit to odor port entry, or the last 250 or 500 ms before entry.
- **Choice probability:** the raw ROC area or the preferred-side area, and whether units with enough trials for only one stimulus count.
- **Choice-history regression:** with or without an intercept (the printed equations have none), how the SEM is computed, and how the 10% subsets are drawn.
- **Multiple odors:** which units make up the 39 and 36, and whether either side or only the preferred side counts.
- **Joint location and outcome coding (36/106):** which sets of units are meant.
- **Smaller ones:** timing of the stimulus rise, PSTH normalization, what counts as a trial or a session span, and how grand averages are taken.
- **No test or bound given:** choice bias, recording depth, average coefficients, choice-history drift and "roughly balanced" rates. The stand-ins I chose are named in each criterion. Those for drift, balance and the average coefficients are marked as deviations; those for bias and depth use the paper's only correlation test.

**Inconsistencies in the paper** (the first three are noted in the file header)
- 598 units less 8% gives about 550, not 544.
- The text says 8 of 221 cells depend on past choices; Figure 7B suggests about 18.
- The joint location and outcome count is 40 in one sentence and 36 in the next.
- The example rat in Figure 1 has 15 sessions, but no rat in the archive's description does (22, 7, 13, 12, 13). This one is not in the file.

**Missing from the paper:**
- The names of most example cells.
- The test used for the "no correlation" findings.
- The definition of spike width.

**Not cleaned up:** a command that included deleting my temporary files was denied. A PDF renderer and page images remain in `/tmp/claude-1001`, outside the repository.
