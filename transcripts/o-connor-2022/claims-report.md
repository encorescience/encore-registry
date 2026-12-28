I wrote `claims/o-connor-2022.yaml`, and the quote checker reports 0 problems. The paper's supplement was not supplied. I went ahead without it, and you may want to overrule that.

**Text read**
- I read the version of record (Europe PMC, PMC9808917): main text, Methods, the legends of Figures 1 to 7, and the tables.
- No PDF was supplied, so I saw no figures.
- **Why I did not stop:** the directions, test and threshold for Figures 3 to 7 are all in the main text. Earlier claims files in the registry proceeded the same way.
- **Case for stopping:** the paper puts all its test results in Supplementary Table 1. If you count that as "a supplement the results rest on", hold this file until it is supplied.

**Code read**
- `YaleMRRC/calPrep` at `a28fb39`, and the `calcium` branch of `bisweb` at `b7b5c5a`, which its container recipe uses.
- Both hold preprocessing only. Neither linked repository has code for the atlas, connectomes, graph measures, statistics or spectra.

**Claims:** 28 in total.

| Part | Claims |
|---|---|
| Quote | 28 |
| Criterion | 28 |
| Statistics | 1 (Figure 3) |
| Expected value | 1 (Figure 3, T = 26.73) |

All 28 are marked `with_inputs`, because each needs the Allen atlas.

**Details the paper leaves open** (O1 to O16 in the file's opening comment, where (a) is the best-supported reading)
- **Atlas and regions:** the authors' 2D atlas or a projection of the Allen atlas; 56 regions per hemisphere or 56 in total.
- **Signal:** whether dF/F is applied, the filter order and phase, and how the global signal is defined (a standard choice is used).
- **Figure 6 tests:** runs or mice as the unit, and which comparisons the Bonferroni correction covers.
- **Graphs:**
  - percentile per connectome or pooled
  - absolute or signed correlation
  - the community method for modularity
  - the path-length definition, and how split graphs are handled
- **Seed maps:** centroid pixel or region mean, what "anterior" and "posterior" cover, and how maps are averaged.
- **Spectra and runs:** the normalization of the spectra, and which four runs were left out for motion.
- **Within single criteria:** the observations in the Figure 3 test, measures of map and connectome similarity, and the cutoffs for partial reproduction. Where a cutoff or measure is my choice, most criteria say so, but the partial cutoffs are generally not labelled.

**Missing for specific claims**
- **Supplementary Table 1 and Figure 6:** the p-values for the graph measures. `fig6-pv-vip-band-dependent` also cannot name which comparisons differ.
- **Supplementary Figures 1 to 4 and 6 to 8:** six claims rest only on the main-text sentences that cite them.
- **The 2D atlas and the run counts per group:** the paper gives neither.

**Inconsistencies in the paper, noted in the file**
- The Figure 3 test is printed with two p-values, 1.31e-58 in the Results and 1.35e-60 in the legend.
- The Results and Discussion disagree on whether PV cells differ from excitatory cells in delta-band power. I followed the Results.
