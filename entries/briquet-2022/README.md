# Briquet, Rocher, Chatton et al. (2022) from Zenodo record 6372562

Tests the findings of [Briquet et al. (2022)](https://doi.org/10.1177/0271678X221080324) on
[Zenodo record 6372562](https://zenodo.org/records/6372562), which holds the values per cell or sample
behind the paper's figures and the images of Figures 2 and 3. It holds no recordings, so the
statistics and printed numbers are checked, not the detection of the events.

| Claim | Outcome |
|---|---|
| HCAR1 mRNA is present in the hippocampus, cortex, brain stem and cerebellum of 1-month-old wild-type mice. | Reproduced |
| HCAR1 transcript levels in mouse hemi-brains do not differ between P7, P14 and P31. | Reproduced |
| HCAR1 mRNA is detected in wild-type mouse brain (2.8 relative to GAPDH) and not in HCAR1 KO brain (0). | Reproduced, on two assumptions |
| In fresh slices of HCAR1 reporter mice, endogenous mRFP signal is found in the granule cell layer and hilus of the dentate gyrus, in CA3, and in the cerebellum (Purkinje cell layer). | Reproduced, on an assumption, with low confidence |
| By anti-mRFP immunostaining, HCAR1 reporter expression in the hippocampus is highest in the hilus and in CA3 pyramidal cells, and in the cerebellum in the Purkinje cell and molecular layers. | Partially reproduced |
| By in situ hybridization, HCAR1 transcripts are found throughout the dentate gyrus, more abundantly in the hilus, and in CA3, and in the granule cell and Purkinje cell layers of the cerebellum. | Reproduced |
| mRFP-positive cells of the dentate gyrus are neurons (NeuN positive) and do not colocalize with the GABAergic marker GAD67 or the astroglial marker GFAP. | Reproduced |
| In the hilus, mRFP-positive cells colocalize with GluR2/3, a marker of mossy cells. | Reproduced |
| In mouse organotypic hippocampal slices 3Cl-HBA lowers spontaneous calcium spiking by 42% (means 44.41 at baseline, 25.99 with the agonist), and it returns to 44.44 on washout. | Reproduced |
| In granule cells of WT mice 3Cl-HBA shifts the cumulative distribution of sEPSC interevent intervals to the right. | Reproduced |
| In granule cells of HCAR1 KO mice 3Cl-HBA does not change the distribution of sEPSC interevent intervals. | Reproduced, on an assumption |
| 3Cl-HBA lowers the sEPSC frequency of WT mouse granule cells by 36%, to 63.97% of baseline. | Reproduced |
| 3Cl-HBA does not change the sEPSC frequency of HCAR1 KO granule cells (103% of baseline). | Reproduced |
| 3Cl-HBA does not change sEPSC amplitude in WT (99.22% of baseline) or HCAR1 KO (100.1%) mouse granule cells. | Reproduced |
| In granule cells of WT mice 3Cl-HBA shifts the cumulative distribution of mEPSC interevent intervals towards longer intervals. | Reproduced |
| In granule cells of HCAR1 KO mice 3Cl-HBA does not change the distribution of mEPSC interevent intervals. | Reproduced, on an assumption |
| 3Cl-HBA lowers the mEPSC frequency of WT mouse granule cells by 53%, to 46.5% of baseline. | Reproduced |
| 3Cl-HBA does not change the mEPSC frequency of HCAR1 KO granule cells (103.9% of baseline). | Reproduced |
| 3Cl-HBA does not change mEPSC amplitude in WT (96.34% of baseline) or HCAR1 KO (108.1%) mouse granule cells. | Reproduced |
| 3Cl-HBA lowers the maximum number of action potentials evoked in WT mouse granule cells by about 20% (36 to 29). | Reproduced |
| The current needed to reach the maximum firing of WT mouse granule cells is not changed by 3Cl-HBA (184.3 against 162.9 pA). | Reproduced |
| In HCAR1 KO granule cells 3Cl-HBA changes neither the maximum number of action potentials (36.75 against 38.75) nor the current that reaches it (202.5 against 198.8 pA). | Reproduced |
| 3Cl-HBA does not change the rheobase, resting membrane potential or input resistance of mouse granule cells. | Reproduced |
| In rat granule cells 3Cl-HBA significantly alters the frequency of sEPSCs, as shown by their cumulative probability distributions. | Reproduced |
| 3Cl-HBA lowers the sEPSC frequency of rat granule cells by 27%, to 72.77% of baseline. | Reproduced, on an assumption |
| 3Cl-HBA does not change the sEPSC amplitude of rat granule cells (103.2% of baseline). | Reproduced |
| 3Cl-HBA does not significantly change the maximum number of action potentials of rat granule cells (51.69 against 47). | Reproduced |
| 3Cl-HBA lowers the current at which rat granule cells reach their maximum firing (327.7 to 270 pA). | Reproduced |
| 3Cl-HBA does not change the rheobase, resting membrane potential or input resistance of rat granule cells. | Reproduced |
| HCAR1 mRNA is present in all 17 cortical samples from epileptic patients. | Reproduced |
| Three of the 17 human samples have HCAR1 levels on average about nine fold higher than the average, and all three come from the temporal region. | Partially reproduced |
| HCAR1 mRNA level in the human samples does not correlate with the patients' gender or age. | Blocked (data missing) |
| In human cortical pyramidal neurons 3Cl-HBA shifts the cumulative distribution of sEPSC interevent intervals to the right. | Reproduced |
| 3Cl-HBA lowers the sEPSC frequency of human cortical pyramidal neurons by about 40%, to 62.54% of baseline. | Reproduced |
| 3Cl-HBA does not significantly change the sEPSC amplitude of human cortical pyramidal neurons (87.65% of baseline). | Reproduced |
| 3Cl-HBA does not significantly change the kinetics of sEPSCs in human cortical pyramidal neurons. | Blocked (data missing) |
| 3Cl-HBA lowers the number of action potentials evoked by a 540 pA step in human cortical neurons by about 12% (26.67 to 23.5). | Reproduced |
| 3Cl-HBA reversibly lowers spontaneous calcium spiking of human cortical neurons (means 2.6 at baseline, 1.04 with the agonist, 2.21 on washout). | Reproduced, on an assumption |
| About 20% of the human neurons imaged show a moderate increase of calcium activity under 3Cl-HBA. | Reproduced |
| 3Cl-HBA does not change the rheobase, resting membrane potential or input resistance of human cortical pyramidal neurons. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made: every file against its MD5; each workbook against its CSV copy, where it has one (the two `f06_c` workbooks have none, and two values of `f06_a` have no match in its CSV); numbers of cells against
the legends; event counts read back from the cumulative curves against the frequency tables and the recording times;
the cells of all workbooks, the CSV copies, the `.inf` files and the README, for words on patients. The parts embedded in the human qRT-PCR workbook are printed, not searched.

The last revision (2026-12-27) could not re-run the notebook, because Zenodo refused access (HTTP 403). The numbers in the
conclusions are those of the run before it. The outputs that the revision added (the raw rows of `f06_f` and `sf01`, the text of each table, the block means of `f01_b`, the strings
inside the human qRT-PCR workbook, the README's lines on `f06_c` and `f06_d`, a second pair of CA3 boxes) have not been seen yet.

The attempt record is [`attempts/briquet-2022-01.yaml`](../../attempts/briquet-2022-01.yaml).

- `reproduce_briquet_2022.ipynb`: the analysis. It takes about two minutes, most of it spent reading the
  files within Zenodo's limit on requests.
- `hcar1.py`: loading the record's tables, curves and images, the paper's tests under each reading, and
  the image measures. Other notebooks on this record can import it.
