I wrote `claims/fontenele-2024.yaml` with 43 claims. It passes the quote checker with 0 problems. Nothing was committed.

## Text read
- **Main text:** the version of record (PMC11051676), with legends and full Methods.
- **Supplement:** `paper/` names it but does not hold it. I fetched the PDF (Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4 from PubMed Central's open access bucket and read them. The URL and the supplement's md5 are in the opening comment. Please add the PDF to `paper/` so the second reader has it.
- **Code read:** the Hawkes model script `mhpSim.m` (Figshare 24530434 v1).
- **Code not read:** the paper's analysis code, because it is inside Figshare 25451788, which I was told not to open. The author should read it first, since it may settle many of the open details below.
- **Seen of the dataset:** only its archive record in this repository, which showed its title, file count and two file names.

## Counts

| | Claims |
|---|---|
| With a quote (main text) | 41 |
| `inferred` (stated only in the supplement) | 2 |
| With `statistics` | 0 |
| With a criterion | 43 |
| With expected values | 10 |

The paper reports no p-value, test or confidence interval, so no claim has statistics. By data source, 36 claims use the dataset, 6 are `elsewhere` (5 model simulations and Table S1), and 1 is `with_inputs`.

## Details left open, with the readings named
- **Power-law fit:** continuous or discrete likelihood, and no stated minimum number of avalanches.
- **Scaling-law slope:** fitted to single avalanches or to the mean size at each duration.
- **Critical dimension at other time bins:** held at its 50 ms value or found again.
- **Stability between halves:** 50 or 500 ms bins, with the dimension taken from the whole recording or the second half.
- **Cortical state measures:** what the minimum and maximum are taken over, and whether interspike intervals are merged or per unit.
- **Top 2% loadings:** absolute or signed, rounded down or up.
- **Neurons engaged with the subspace:** original or rebuilt counts.
- **Zero threshold:** a count of zero or the 0th percentile.
- **Signal for Fig. S5 and the interspike-interval analyses:** full population sum or critical subspace.
- **Log-normal fit:** one or two parameters.
- **Wheel speed:** which signals are filtered.
- **Model:** noise rate per unit or in total, the time bin for Figure 3I, how autocorrelation time is measured, and lattice edges and self-connections.
- **Smaller choices:** the average for the firing rate, the summary of the size exponent above 10 ms, and the bins compared for consistency between recordings.

Cut-offs for words such as "wide", "rarely", "nearly every", "good agreement" and "low skewness" are mine or the registry's 10% default. The criteria say so. Three claims have no test or measure in the paper, so their outcomes rest on an assumption:
- `figs2-unrelated-to-running`
- `fig3gh-isi-units-more-consistent`
- `figs6-model-subsampling`

## Inconsistencies in the paper, for the second reader
- The text says the stability correlation is above 0.9 for nearly every recording, but several 50 ms points in Fig. S1D lie below that.
- "45 ± 0.05%" is probably a fraction printed beside a percentage.
- The Fig. S3 legend excludes 23 neurons, but the top 4 for each of 5 components gives at most 20.
- Fig. S2 shows 18 recordings, not 19.
- The shading in Table S1 does not plainly give the 13 negative cases the text counts.

## Missing for a claim
The connectivity function that Fig. S7 needs (`getLocCon`) is not in the model deposit, so that criterion rebuilds it from the legend.
