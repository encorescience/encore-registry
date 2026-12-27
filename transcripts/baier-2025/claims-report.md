I wrote `claims/baier-2025.yaml` with 60 claims; it is ready for the second reader's check. All 60 quotes match the paper word for word.

**Text read**
- **Paper:** the version of record (PMC12422964): main text, Methods, and all legends, including Extended Data Figs. 1 to 10.
- **Supplement:** it is only the Nature Reporting Summary, which adds no results.

**Counts**

| | Claims |
|---|---|
| With a quote | 60 |
| With a criterion | 60 |
| With statistics (136 values) | 45 |
| With expected values | 12 |

The checker exits with 10 "value not found" reports and no other problems. All ten are P values printed as `4*10 −5` in the Extended Data legends, a form it does not recognise. I confirmed each by reading.

**Settled from the paper's own numbers**
- **Chi-squared tests:** they use Yates's correction, which the paper never says. The corrected test gives all eight P values that have printed counts; the uncorrected test gives none.
- **Escape into the hut:** a logistic Wald test gives the printed P = 0.017.

**Details the paper leaves open, with the readings named**
- **Escape and freezing:**
  - the time window: expansion only or the whole stimulus
  - whether a mouse that escapes can also count as freezing
  - which mice enter the onset tests: those that escaped or all
- **Twofold threshold:** where escape crosses freezing, or where half the mice escape.
- **FOS models:** the formula, the unit (section or mouse), how the 1.5-fold was computed, and the axis and correction for the dPAG ranges.
- **smFISH:** which contrasts are adjusted together.
- **Recordings:**
  - selectivity indices outside −1 to 1
  - the shuffled pairing for escape cells
  - the unnamed multiple-comparison correction
  - for spontaneous escape, Pearson or Spearman, and cell-event or cell as the unit
- **Optogenetics:** separate or cumulative laser power bins, the ANOVA design, the speed index baseline and the definition of "still". Trials were classed partly by eye, so the authors' labels are needed.
- **Chemogenetics:** all trials or the first only, and which control group.

**Missing or not read**
- **Code:** it exists only inside the Dryad deposit, which I was told not to open. It may settle several open details, so the author should read it.
- **Figure images:** they were not supplied, and downloads from Nature and PubMed Central were blocked. P values for Fig. 5j, 5k and 5n and Extended Data Fig. 7d are not in the text. Those claims are judged on the paper's named test at 0.05.
- **Extended Data:** the Reporting Summary says the deposit covers "key panels of figures 1-5", so data for the Extended Data claims may be absent.

One command was denied because it included deleting temporary files. I made its edit and checks separately, and the files remain in the temp directory outside the repository.
