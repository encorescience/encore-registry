I wrote `claims/lecca-2020.yaml` with 40 claims. It passes `tools/claims_check.py` with 0 problems, and nothing was committed.

**Text read**
- I read the version of record (Europe PMC, PMC7296347): main text and STAR Methods, Document S1 (Figures S1 to S4 with legends) and Document S2 (the article PDF).
- I viewed the pages with Figures 1 to 4 and S2 to S4. I did not view Videos S1 to S4.
- The paper links no analysis code. It says its data and code were not yet deposited. It links only CNMF-E, a general tool, which I did not read.
- For the dataset, I read only its title and description on Zenodo.

**Claims**

| | Claims |
|---|---|
| Total | 40 |
| With a quote | 40 |
| With statistics | 28 |
| With a criterion | 39 (`fig3a-neurons-imaged` rests on its expected values) |
| With expected values | 22 |

**Details the paper leaves open, with the readings named**
- **AUC window:** the whole plotted window, or from the event onward.
- **Repeated-measures ANOVA:** the same two windows. Greenhouse-Geisser correction is inferred from the printed p-values.
- **Action-locking "reduction":** a fall from the level at onset, or a fall below baseline.
- **Distance and zone of a trial:** taken at looming onset or at behavioural onset. Distance bins are rounded to 0.1 or have the label as upper edge. Zone borders are only drawn.
- **Speed and photon changes:** the 3 s baseline precedes looming or behaviour. The matched off-looming episode is the nearest in speed change or the first within 10%. The photon value is the peak, or the value at peak speed.
- **Jaws firing baseline:** the 10 s before the light, or the 2 to 3 min recording.
- **Single-cell classes:** the SD comes from single trials or the averaged trace, and the signal is a mean or an extreme. Leftover part-epochs are dropped or kept.
- **Runaway and action-locking correlation:** three averaging windows.
- **Clustering:** nearest-neighbour or Gaussian affinity. Seven components are kept, from Figure S4E. If the dataset has no cluster labels, clusters are matched to Figure 3C.
- **Decoding:** the intercept is at action onset or epoch start. Trials with missing samples are fitted on what is left or excluded. Gaussian likelihood and class priors are assumed.
- **Rostral/caudal line:** the middle of the pooled extent, or of each mouse's extent.
- **No test or limit given:** four cluster claims, "weak", "not influenced by locomotion", "recapitulated" and pre-action discrimination, use criteria marked as assumptions.

**Missing from the paper**
- The clustering procedure is cited to Namboodiri et al. (2019), which was not supplied. Its text or code could settle the clustering details.
- There is no rule for picking the spontaneous movement episodes of Figure S4H. That claim needs them marked in the dataset.

**Inconsistencies in the paper, recorded in the file header**
- **Figure S4B:** the categories sum to 250 cells, not 248, and the printed p does not fit its r.
- **Figure S4F:** three cluster and mouse pairs are empty, although the text says every cluster is in each animal.
- **Figure 4D:** the printed 247 degrees of freedom do not give the printed p-values. The Methods' two-sample test does, except for cluster 6 after the action.
- **Figures S2E and S2L:** one ANOVA in each has printed values that do not fit its trial count.
