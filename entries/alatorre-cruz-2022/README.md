# Alatorre-Cruz et al. (2022) from OpenNeuro ds004019

Tests the findings of [Alatorre-Cruz et al. (2022)](https://doi.org/10.3389/fnhum.2022.760234) on
[OPENNEURO:ds004019](https://openneuro.org/datasets/ds004019/versions/1.0.0), the raw EEG of 62 obese and
non-obese preteens in an arithmetic task.

| Claim | Outcome |
|---|---|
| clustering-four-groups | Reproduced |
| fig3a-cas-weight | Blocked: data missing |
| fig3a-cas-skill | Blocked: data missing |
| table2-age-ses-no-difference | Blocked: data missing |
| table2-bmi | Blocked: data missing |
| table2-sex-no-difference | Reproduced |
| accuracy-no-differences | Reproduced |
| rt-no-weight-difference | Reproduced |
| rt-skill-addition | Reproduced |
| rt-skill-subtraction | Reproduced |
| table4-tm-weight | Blocked: data missing |
| table4-wrat-weight | Blocked: data missing |
| table4-wrat-skill | Blocked: data missing |
| table4-other-tests-no-difference | Blocked: data missing |
| accepted-segments | Partially reproduced |
| erp-components-present | Not reproduced |
| erp-addition-no-differences | Reproduced |
| p150-subtraction-no-differences | Reproduced |
| fig4a-p300-latency | Not reproduced |
| fig4b-n400-latency-right-central | Not reproduced |
| fig4b-n400-latency-central | Not reproduced |
| fig5a-n400-amplitude-left-parietal | Not reproduced |
| fig5b-n400-amplitude-centroparietal | Not reproduced |
| source-low-skill-no-differences | Reproduced |
| source-p300-left-spl | Not reproduced |
| fig7a-bmi-tm-correlation | Blocked: data missing |
| fig7b-bmi-n400-correlation | Not reproduced |
| fig7c-tm-n400-correlation | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The groups, BMI and response times match the paper nearly exactly. The group effects in the subtraction ERPs were not
found, and the parietal amplitude at 300 to 500 ms is positive here where the paper has a negative N400. The paper cleaned
the EEG by eye; an automatic substitute is used here, so every ERP outcome rests on that assumption.

Checks beside the main analysis add the problems with two operators, leave out four children whose event timing could not be confirmed, account
for the two versions of the task, and move the windows and time zero. With time zero about 400 ms after the onset of the answer choices, some of the
paper's results come nearer, but no single offset gives them all, and the two claims of absence (addition, and the P150 in subtraction) then fail,
as one test of each passes the FDR correction. The addition claim also fails when the four children are left out. When the averages were locked is a question for the paper's authors.

Checks made that passed: group sizes, sexes and BMI against Table 2, the sampling rate, RT against the response events in the
EEG files, and the alignment of events and EEG across children (four children's averages were too unlike the others to
confirm it). The problems found are in the attempt record,
[`attempts/alatorre-cruz-2022-01.yaml`](../../attempts/alatorre-cruz-2022-01.yaml).

- `reproduce_alatorre_cruz_2022.ipynb`: the analysis. It takes 20 to 30 minutes, most of it reading and cleaning 18.5 GB of EEG
  as a stream.
- `mathtask.py`: reading the recordings and their embedded events, cleaning, ERP measures, the ANOVA, and sLORETA. Other notebooks
  on this dataset can import it. It documents where every parameter comes from.
