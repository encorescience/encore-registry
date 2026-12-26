I wrote `claims/blackwell-2020.yaml`. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from PubMed Central (PMC7062464): main text, Methods, Table 1 and the figure-supplement legends. The text names no other supplement.
- No PDF was supplied, so I saw no figure images.
- The analysis code is only inside the Dryad deposit. I did not open it, because readers may not look at the dataset's files. From the archive I read only the title, abstract, version number and date.

**Counts**
- There are 49 claims, all with a quote and a criterion.
- 28 claims have statistics (60 p-values), and 32 have expected values.
- One claim (Figure 1D, opsin expression) rests on histology, so spike data cannot test it.

**Details the paper leaves open** (readings are named in the file; the deposited code may settle some)

| Detail | Readings |
|---|---|
| Unit selection, "2 standard deviations" | over trials; over time bins |
| Which trials rank the top 7 frequencies | laser-off trials; all trials; each condition's own |
| Sparseness | raw rate or minus spontaneous rate; 3 loudest or all 8 intensities (PV and SST cohorts) |
| Subsets, "> 1 standard deviation" | the unit's own trials; over all units |
| Laser-alone windows | during the pulse or a fixed window; laser-off rate from before the pulse or from no-laser trials |
| Laser-alone normalization | the changes themselves; each unit's laser-off trials; laser-off rates over units |
| Click windows | three for the response, with or without subtracting spontaneous rate; three for spontaneous rate |
| Noise correlations | three ways of handling the tone's own effect; each laser onset or pooled |
| "Ranked" linear fits | paired by frequency or each sorted; three rate scales |
| Random chord stimulus | how units count as increased or decreased; which lobes form the denominator; the unit of frequency width |
| "Affected" across cortical layers | direction of the mean change; also significant |

These have no reading the text favors, so they must come from the code or be stated as assumptions:
- the upsampling factor for the receptive fields
- the length of the average before a spike
- the pixel significance level

The paper also gives no rule for "putative excitatory" units. The criteria use all tone-responsive cortical units, or the deposit's own label if it has one.

**Contradictions in the paper, noted in the criteria**
- **Figure 6C:** the text says the response decreased, but the printed means rise with laser. Figure 3A suggests the ON and OFF values were swapped. Both directions are named as readings.
- **Figure 9I:** the Results say "reduced", but the legend and the numbers show an increase, which I followed.
- **Figures 2D and 3B:** the legends say ChR2 where the Results say ArchT, which I followed.
- **"Little effect" with p < 0.05 (Figures 2D and 4B):** I judged these by effect size. The 0.7 Hz bound for Figure 2D is my inference from the paper's smallest reported ChR2 effect. For Figure 4B I read "<0.04%" as a proportion.
- **Below-40 Hz analysis:** several printed means disagree with Figure 5A, so only the tests decide that claim.
- **Awake units with PV activation:** the Figure 8 supplement gives 57, and Table 1 gives 85.

**Missing from the paper**
- statistics for the 25 ms ChR2 pulse, although the text says the effect persisted there
- p-values for most of the "no effect" findings
- the number of units in the dorsal cortex, central nucleus and sparseness subsets
- Methods for the laser-alone recordings
