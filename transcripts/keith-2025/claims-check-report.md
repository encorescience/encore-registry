I checked and corrected `claims/keith-2025.yaml`, and it is ready for an attempt. Nothing was committed or pushed.

**Checker:** `claims/keith-2025.yaml: 43 claims, 43 quotes, 106 statistical values, 0 problems`. It also reported 0 problems before my edits, with 97 values. The extra values come from statistics I added or split into separate entries.

**Changes, by claim**
- **Shared methods at the top of the file:**
  - **I-O curves:** the file treated the measure as open, but the Methods' statistics sentence, the legends and the supplement panels all test fEPSP slope. Slope is now the measure, and fEPSP amplitude is shown only as a variant. The I-O criteria in fig3cd, fig4a, fig4f, fig6bc, fig6f, figs8ab and figs8cd now say this.
  - **Paired-pulse ratios:** amplitude and slope stay as two readings for positive claims. Claims of absence are now judged on one measure: amplitude from the Methods, or slope for fig. S8, whose legend names it.
  - **LTP windows:** the supplement panels label the windows 20–30 and 50–60 min, so I dropped the single-time-point variant. The header now says Tukey is taken from the legends that name it and applied where a legend names no post hoc test.
  - I removed the unsupported claim that a mixed-effects model "cannot change a main-effect sign".
- **fig1d, fig2c (cFos region counts):** I removed the statistics entries. "p < 0.05 per region" is the threshold used to count regions, not a result. fig1d now points to fig. S2A, which lists the 31 regions by name.
- **fig2c:** two details are now named as open: which cFos channel is used, and whether the 15 regions are counted among the 21 cortical regions or among all regions.
- **fig5b:** given the same channel note. Its "at least 8 of 15" threshold is now marked as the file's reading, not a number from the paper.
- **fig1b, fig4b, fig4cd, fig4hi, figs8ab, fig6hi, fig7de:** several entries had a second p-value written into the `n` field. I split each into two entries and noted where the paper does not say which day, interval or window a comparison belongs to.
- **fig1b:** noted that the legend does not name the days of its two genotype differences. Days 3 and 4 come from the Results text.
- **figs1ab:** added the female and male Scn2a+/+ Friedman tests and an unidentified # comparison in the fig. S1A legend.
- **figs3:** removed a Vip-Cre against SST-Cre condition from the criterion; the paper makes no such comparison.
- **fig3ef:** removed "both groups potentiated at both windows" from the statement. The paper does not say it, and the legend does not identify its comparisons with baseline.
- **fig4e:** added the day 2 and day 4 comparisons for Drd3-Cre knockdown mice that the Results report.
- **figs6:** the "normal LTP" part is now judged on the paper's own test (no condition effect). I also clarified that the legend marks only one comparison for VisAm and RSP together.
- **fig6de:** named Holm-Sidak as the post hoc test, following the Results, with Tukey from the legend as a variant.
- **fig6f:** replaced "two or more intensities", a number not in the paper, with "one or more".
- **fig6hi:** noted that the paper has no test for "comparable to wild types".

**Still open (recorded in the `checks` entry)**
- The baseline the LTP slope is normalized to (three readings are listed).
- What the legend colors and symbols mark for many post hoc comparisons; they are read as stated in each entry.
- Which groups "column 1 and 2" are in the Fig. 5B legend.
- The cell-count thresholds behind the Table 2 recombination scores.
- How the CNO spiking recordings were made; the Methods do not describe them.
- The in-house R pipeline for the cFos densities, which the paper cites without a URL.

All main findings have a claim, and none comes from outside the paper.
