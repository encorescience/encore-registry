I wrote `claims/chehade-2026.yaml` and did not commit it. The quote checker reports 32 claims, 32 quotes, 15 statistical values and 0 problems.

**Text read.** The bioRxiv preprint, version 1, from PubMed Central (PMC13252005): main text, Methods, figure legends, Supplement 1 (Key Resource Table) and Supplement 2 (legends for Supplementary Figures 1 to 7). There was no PDF, so I never saw the figures; what each panel shows comes from the text, the legends and the Source Data Table.

**Code and source data read.** Zenodo record doi:10.5281/zenodo.20213678, the version the Key Resource Table cites. I read its 4 MATLAB scripts, 3 R scripts and the summary and statistics rows of the two Source Data workbooks. I did not open its traces, reach timestamps or images. The paper's data-availability DOI (10.5281/zenodo.18295485) now resolves to a later version, 24798336, made for a revised manuscript with a different title. The DANDI description cites that revised title, so the dataset may have been prepared for the revised version, not the text I read.

**Claims.**
- 32 claims, all with quotes and criteria.
- 15 have statistics. Exact p-values are in the text only for the two group effects in Fig. 2N and 2O (p = 0.0003) and for Supp. Fig. 1I (p < 0.0001). Elsewhere I recorded the legend's significance bounds and put the Source Data Table's exact values in the criteria.
- 10 have expected values.
- 2 claims, TH loss and lens position, use data on Zenodo (`data: elsewhere`).

**Details the paper leaves open, with the readings named:**
- **Outlier cut-off for event statistics:** the Methods say outliers were removed by median absolute deviation but give no threshold. Readings: 3 MADs, with 2.5 and 3.5 as variants.
- **What the peri-event shuffle test compares:** (a) the mean over the ±1 s window, or (b) post minus pre.
- **Modulation magnitude:** (a) difference of window means, or (b) the value at +1 s minus the value at −1 s.
- **Variability:** (a) the across-trial SD at each time point, then averaged, or (b) the SD of each trial's pre-grasp mean.
- **Percent reductions:** (a) the ratio of per-cell means, which matches the Source Data numbers, or (b) the model-estimated means.
- **Reach-epoch duration:** mean or total per session.
- **RUSBoost shuffle:** each cell shuffled separately (Methods), or all cells with one permutation (code).
- **Fig. 5 stable fraction:** three possible denominators.
- **Fleiss kappa:** cells present at all four ages (code), or cells present at 3 or more ages.
- **Number of clusters:** the Methods pick it by silhouette score; the code computes the silhouette and then fixes K = 7.
- **Fig. 7 non-reach segments:** drawn from non-reach epochs or from any window clear of reaches. Also whether a mouse with fewer than 5 reaches is dropped entirely or only for that age.
- **Denominator for "proportion of PCs" (Fig. 7B):** not stated.
- **Fig. 7C:** whether the weights are normalised, and whether "divergence" means a significant group term or a difference band that excludes zero.
- **Supp. Fig. 3:** no multiple-comparison correction is named, and the quantile-model code is not in the deposit.
- **Lens coordinates:** no test is named.
- **Legend tests against code:** the legends name chi-square tests for Fig. 4D and 4L; the code fits beta-binomial mixed models. I followed the legends and named the code's models as variants.

**Places where the paper's own numbers do not fit its text:**
- The Source Data Table's summary rows for Fig. 7B put controls above MitoPark, the reverse of the text; its per-mouse values agree with the text, and the criterion compares against those.
- It gives a significant 18-week difference in Supp. Fig. 6A, where the legend says there is none, and one in Supp. Fig. 4D, where the text says there are no robust alterations.
- It lists uncorrected p < 0.05 for IT cells at a few quantiles in Supp. Fig. 3, where the text says no group differences.
- The text says impairment starts at 16 weeks, but the Source Data show that holds only for success rate; the number of reaches does not differ significantly until 18 weeks.

The criteria handle each of these.

**Missing.** Nothing a claim needed is missing from the paper. The paper itself supplies no code for the IDEAS steps (event detection, peri-event classification, denoising) or for the quantile mixed models; the claims take those methods from the Methods text.
