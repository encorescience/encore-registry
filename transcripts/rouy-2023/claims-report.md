I wrote `claims/rouy-2023.yaml` with 29 claims. It passes the schema, and all 29 quotes are found word for word, but only when the supplement's text is given to the checker too.

With only `paper/10.1038-s41537-023-00333-4.txt`, the checker reports 3 problems:
- **Two quotes:** the time-frequency claims, which appear only in the supplement PDF.
- **One interval bound:** -0.09, for confidence history.

With text extracted from that PDF added, it reports 0 problems. The workflow should supply that text as well.

**Text read**
- **Article:** the PubMed Central version (PMC9950441), including Methods and Table 1. No main-article PDF was supplied, so I viewed Figures 2 to 4 as images in the code repository.
- **Supplement:** the 3-page PDF.
- **Code:** the GitLab repository at commit 95875fb, plus the preregistration. I opened no data files.

**Counts**

| | Claims |
|---|---|
| Total | 29 |
| With quotes | 29 |
| With statistics | 22 |
| With criteria | 29 |
| With expected values | 24 |

The 14 EEG claims rest on ds004368, which the code names as the input to the EEG statistics. The 15 demographic and behavioural claims list both datasets.

**Details left open, with the readings named**
- **Electrode search:** whether the false discovery rate (FDR) correction runs within each electrode or over all electrodes from 0 to 500 ms; whether one significant sample or a run over 50 ms counts; and whether the region includes frontal electrodes.
- **Movement-onset baseline:** -1 to -0.5 s (Figure 4 and the code) or -700 to -200 ms (Methods).
- **Bayesian model for movement onset:** the code's single model on the confidence electrodes, or a model on the movement-onset cluster. The tested direction for the late interaction is also open.
- **Behavioural trials:** three possible trial sets, plus the denominators for changes of mind and for correct trials.
- **Confidence variability:** SD or variance.
- **Confidence against movement onset:** the model with or without stimulus signal.
- **Confidence history:** movement onset or click time, and the priors.

**Where the code departs from the Methods**
- The code keeps trials with confidence under 50% in the correctness analysis.
- It uses different priors for confidence.
- Its reason for excluding S04 (age) matches none of the paper's.

For the first two, the criteria follow the Methods and name the code's choice as a variant. The S04 mismatch is only noted in the opening comment.

The printed evidence ratios of 12000 and 16000 cannot come from the 4000 draws the Methods describe. Evidence ratios are therefore judged against the threshold of 3, not the printed value.

**Missing from the paper or its code**
- There are no scripts for this cohort's behavioural results or for the confidence-history model.
- The code says the questionnaire data are not shared, so the two Table 1 claims may be blocked.
- The README puts the full behavioural files and mouse trajectories on a separate server (mycore.core-cloud.net). Claims that need every trial before rejection may depend on them.
