# Karimi-Rouzbahani & McGonigal (2025) from OpenNeuro ds004100

Tests the findings of [Karimi-Rouzbahani & McGonigal (2025)](https://doi.org/10.1162/netn_a_00454) on
[ds004100](https://openneuro.org/datasets/ds004100/versions/1.1.3), version 1.1.3, the intracranial EEG of
57 patients with focal epilepsy. 14 claims are reproduced, 6 partially reproduced and 15 not reproduced.

| Claim | Outcome |
|---|---|
| In the interictal period in strength is higher in SOZ than in non-SOZ contacts for five of the 13 directed connectivity measures (ANM, DI, DTF, DCOH and PDCOH), which supports the "sink SOZ" hypothesis. | Not reproduced |
| In the interictal period CDS is the only measure with evidence for the opposite, a higher in strength in non-SOZ than in SOZ contacts. | Reproduced |
| For the other seven measures (IGCI, RECI, CCE, GD, PSI, SGC and LMFIT) there is insufficient evidence either way for a difference in interictal in strength. | Not reproduced |
| In the ictal period out strength is higher in SOZ than in non-SOZ contacts for two measures, ANM and SGC, which supports the "source SOZ" hypothesis. | Partially reproduced |
| For the other 11 measures there is insufficient evidence either way for a difference in ictal out strength, so none speaks against the "source SOZ" hypothesis. | Not reproduced |
| ANM is the only one of the 13 measures that supports both the interictal sink and the ictal source hypothesis. | Partially reproduced |
| Seizure-free (Engel I) and non-seizure-free (Engel II-IV) patients, analysed apart, show similar patterns of interictal in strength and ictal out strength. | Reproduced |
| The pattern of interictal in strength is similar in the early, mid and late 2 s epochs. | Not reproduced |
| The pattern of ictal out strength is similar in the early, mid and late 2 s epochs and resembles the average over epochs. | Not reproduced |
| Interictal out strength, tested as the non-hypothesised opposite, is higher in non-SOZ than in SOZ contacts for CDS only, and higher in SOZ for ANM and SGC. | Not reproduced |
| Ictal in strength, tested as the non-hypothesised opposite, is higher in non-SOZ than in SOZ contacts for CDS only, and higher in SOZ for ANM. | Reproduced |
| Across patients, the SOZ minus non-SOZ difference in interictal in strength correlates positively with the same difference in ictal out strength for 8 of the 13 measures, five of them at p < 0.01; for the other five the correlation is negative and not significant. | Partially reproduced |
| Across the SOZ contacts within a patient, interictal in strength correlates positively with ictal out strength for nine of the 13 measures, so contacts that receive more between seizures send more during them. | Reproduced |
| The four measures with negative within-patient correlations are all frequency-domain measures, and their correlations are not significant. | Not reproduced |
| In the interictal period first passage time is higher in SOZ than in non-SOZ contacts for five measures (ANM, DI, DTF, DCOH and PDCOH), with no measure showing the opposite. | Not reproduced |
| In the interictal period eccentricity is higher in SOZ than in non-SOZ contacts for five measures (ANM, RECI, DI, SGC and LMFIT), so the SOZ sits apart from the rest of the network. | Not reproduced |
| In the interictal period the clustering coefficient gives mixed results, higher in SOZ than in non-SOZ for ANM, DI and DCOH and lower for CDS. | Reproduced |
| In the interictal period betweenness centrality gives mixed results, higher in SOZ than in non-SOZ for ANM, RECI and LMFIT and lower for CDS. | Not reproduced |
| In the ictal period eccentricity is higher in SOZ than in non-SOZ contacts for five measures (ANM, RECI, PSI, SGC and LMFIT), much as in the interictal period. | Not reproduced |
| In the ictal period betweenness centrality is higher in SOZ than in non-SOZ contacts for RECI, DCOH and SGC and lower for IGCI. | Partially reproduced |
| In the ictal period first passage time and clustering coefficient are less consistent, with two measures higher for SOZ and one higher for non-SOZ. | Partially reproduced |
| A random forest on the six node metrics of the 13 measures tells SOZ from non-SOZ contacts above chance from interictal data, at the group level. | Reproduced |
| The same classifier tells SOZ from non-SOZ contacts above chance from ictal data, at the group level. | Reproduced |
| Localisation varies widely between patients, from around the chance level of 0.5 to above 0.9. | Reproduced |
| Interictal activity gives as much localisation power as ictal activity. | Reproduced |
| There is insufficient evidence for an effect of surgical outcome, region of resection or pathology on localisation performance, in interictal or ictal data; Figure S4 shows the same for recording modality. | Reproduced |
| Trained and tested within single recordings and epochs, classifiers localise the SOZ above chance in every interictal and ictal recording and epoch, with median AUCs of 0.67 to 0.80. | Reproduced |
| Localisation performance does not differ between the early, mid and late interictal epochs. | Reproduced |
| In several ictal recordings localisation is better in the early epoch, at seizure onset, than in the mid and late epochs. | Not reproduced |
| Localisation is better when classifiers are trained and tested separately for each time window than on all windows together. | Reproduced |
| In the interictal period eccentricity contributes more to localisation than first passage time and clustering coefficient, and has the highest median contribution of the six node metrics, above in strength and out strength. | Not reproduced |
| In the interictal period betweenness centrality contributes less than each of the other five node metrics. | Reproduced |
| In the interictal period DI and ANM contribute more to localisation, and SGC less, than several other connectivity measures. | Not reproduced |
| In the ictal period eccentricity has the highest and betweenness centrality the lowest contribution of the six node metrics, as in the interictal period. | Partially reproduced |
| In the ictal period DI and ANM contribute more to localisation than the other connectivity measures. | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Much depends on how the matrices of four spectral measures (DTF, DCOH, PDCOH, SGC) were oriented. The
PySpi releases of the time returned them transposed. Read as the paper's Methods define in and out
strength, several of its main effects do not hold here. Read with the transposed matrices, its
interictal sink and ictal source results do. The notebook shows both. So where such a claim is not
reproduced, it is under the claims file's main reading, and not evidence against the paper.

Other choices also matter.
- Path lengths. The paper does not say whether weights or their inverses were used as lengths. The
  outcomes for interictal eccentricity and ictal betweenness change with it.
- The AUC. The Methods call it "threshold-free", which favours class scores, and the paper's code computes
  it from predicted classes, which is followed here. From class scores the claim of no effect of outcome,
  region or pathology would be not reproduced, and two claims on single recordings and time windows would
  be partially reproduced.
- Random draws. Two outcomes are not the same under all five seeds, the one on interictal betweenness
  centrality and the one on no effect of outcome, region or pathology.

Checks made on the data: counts of patients and recordings, sampling rates, durations, channel names and
units against the metadata; a rise in activity at the marked seizure onsets, larger in SOZ contacts;
duplicate recordings, duplicate contacts and constant traces; the spacing of contacts; and the filter's
effect at the start of the files. Ten of the rewritten measures are compared with cdt and
spectral_connectivity on a real epoch. All claims are repeated without the two patients with duplicate
contacts, with the duplicate seizure, with the 203 ictal recordings the paper's code names, without the
filter's edge effect and over all 50 draws of
contacts. The problems found are in the attempt record,
[`attempts/karimi-rouzbahani-2025-01.yaml`](../../attempts/karimi-rouzbahani-2025-01.yaml).

- `reproduce_karimi_rouzbahani_2025.ipynb`: the analysis, about 40 minutes on four processors.
- `seeg_flow.py`: streaming the files, contacts, node metrics and Bayes factor tests.
- `pairwise.py`: the 13 directed measures.
- `study.py`: group values, correlations and the classification under each reading.
- `forest.py`: the random forest and its cross-validation.
- `reference.py`: runs cdt and spectral_connectivity as PySpi calls them, for the comparison.
