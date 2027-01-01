I wrote `claims/feng-2021.yaml` with 39 claims. The checker reports 0 problems: the schema is valid, all quotes were found, and so were all 47 p-values.

**Text read**
- I read the PubMed Central version (PMC8785192, author manuscript): main text, Methods, legends of Figures 1 to 6, and Table 1. No PDF or figure images were supplied.
- **The supplement is missing** (Figures S1 to S6, `NIHMS1769641-supplement-Supplementary_Material.docx`). Europe PMC did not serve it.
- I did not stop, because the main findings, their statistics and the Methods are all in the main text. If you count this supplement as one the results rest on, hold the file until it is supplied.
- The paper links no code, so I read none. The registry's own target index lists what look like analysis scripts (searchlight RSA) inside the dataset. I did not open them; if they are the authors', they may settle some of the open details below.

**Counts**

| | Claims |
|---|---|
| Quote | 39 |
| Criterion | 39 |
| Reported statistics | 26 |
| Expected values | 9 |

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| Trials with no response, in accuracy | counted as wrong; left out |
| Behavioural mixed-model random effects | intercept; intercept and block slope |
| Response time trials | all with a response; correct only |
| Strategy models and stimulus space | all models or only those in the Figure 3 legend; normalized or log space |
| Voxel threshold (given only for Figure 5) | 0.005; 0.001 |
| Group ANOVA | with or without a subject factor; five windows or six blocks; joint or one-group contrasts |
| Combining two blocks for RSA | averaged 40 by 40; all trials 80 by 80 |
| Searchlight radius | 3 voxels; the radius averaging 90 voxels |
| STG and IFG regions in Figures 4B and 4C | mean over the cluster; one RDM per cluster |

- Smaller open points are named in the header or the claim itself: composite motion measure, contrast shown in Figure 3B, AAL parts making up the IFG, correlation type, and no-response feedback.
- The paper gives no rule for when brain maps agree. The region rule (all named regions, or at least half for partial) and some of the partial grades are mine; the file says so for the region rule and one direction claim, but not for every partial grade.

**Problems in the paper's numbers, noted in the header**
- The strategy statistics imply exact counts: II learners 92 II, 46 RB, 42 random; RB learners 14 II, 106 RB, 60 random. The printed SE of 0.391 should then be about 0.350.
- The FDR values fit a correction over 18 tests. The putamen is called significant at q = 0.067.
- The left STG peak in the slope analysis has y = 34, which should be -34. The z sign for the left middle occipital peak is also doubtful.

**Missing for specific claims**
- Five claims about whole-brain maps (Figures S4 and S5) and the behavioural RSA block effect (Figure S2B) rest on sentences in the Results only.
- The dorsal auditory pathway regions in Figure S5B are inferred from the Discussion.
- The inverted-U variants in Figure S6B have no claim, because the text does not state their results.
