# Wright, Weible, Estes & Wehr (2025) from dandisets 002037 and 002175

Tests the findings of [Wright et al. (2025)](https://doi.org/10.3389/fnagi.2025.1505908) on ketamine, gap detection and plaque load in 5XFAD mice.
[DANDI:002175](https://dandiarchive.org/dandiset/002175/0.261215.2105) holds 1136 startle sessions of 54 mice, and
[DANDI:002037](https://dandiarchive.org/dandiset/002037/0.261215.2105) the Abeta42 images of 24 5XFAD mice, without the paper's plaque counts.

| Claim | Outcome |
|---|---|
| Chronic, startle differs among the four groups | Reproduced, resting on an assumption |
| Chronic ketamine raises startle in 5XFAD mice | Reproduced, resting on an assumption |
| Chronic, startle of WT-Ket not significantly below WT-Sal | Reproduced |
| Chronic, startle grows with age in WT and not in 5XFAD | Reproduced, resting on an assumption |
| Chronic, startle declines with saline and not with ketamine in 5XFAD | Reproduced, resting on an assumption |
| Chronic, no group, genotype or treatment effect at 4 and 32 ms | Reproduced, resting on an assumption |
| Chronic, 256 ms detection differs among groups | Reproduced |
| Chronic, 256 ms deficit of 5XFAD mice worsens with age | Reproduced |
| Chronic ketamine does not change 256 ms detection in 5XFAD mice | Reproduced |
| Chronic, 256 ms detection lower in WT-Ket than WT-Sal, already at p45 | Partially reproduced |
| Chronic, body weight does not differ | Blocked (data missing) |
| No plaques in WT mice | Blocked (data missing) |
| Chronic ketamine does not change plaques in deep auditory cortex | Reproduced, resting on an assumption |
| Chronic ketamine enlarges plaques in PRNc | Not reproduced, resting on an assumption |
| Chronic ketamine does not change coverage or density in PRNc | Reproduced, resting on an assumption |
| Acute dosing does not change startle | Not reproduced |
| Acute, 256 ms detection differs among groups, by genotype | Partially reproduced, resting on an assumption |
| Acute, 32 ms detection lower in 5XFAD | Not reproduced |
| Acute, no change of 32 and 256 ms detection after injection | Reproduced |
| Acute, 4 ms detection improves after saline and ketamine | Reproduced, resting on an assumption |
| Acute, body weight does not differ | Blocked (data missing) |
| Acute ketamine does not change plaques in deep auditory cortex | Reproduced, resting on an assumption |
| Acute, more plaques in females in deep auditory cortex | Partially reproduced, resting on an assumption |
| Acute, no effect on plaques in PRNc | Reproduced, resting on an assumption |
| Power analysis asks for about 62 mice | Blocked (methods underspecified) |
| At p120 startle is larger with chronic ketamine (eta2 0.18), not with acute | Reproduced, resting on an assumption |
| At p120 startles of chronic 5XFAD-Ket match those of acute 5XFAD mice | Reproduced |
| At p120, 4 ms detection is better in chronic than acute mice | Partially reproduced, resting on an assumption |
| At p120, a genotype trend in acute mice only | Not reproduced |
| Chronic, 32 ms detection falls with ACtx coverage and plaque size | Partially reproduced, resting on an assumption |
| Acute, 4 and 32 ms detection fall with ACtx coverage and density | Not reproduced, resting on an assumption |
| Acute, gap detection and startle fall with PRNc coverage and density | Not reproduced, resting on an assumption |
| Chronic, no correlation with plaques in PRNc | Reproduced, resting on an assumption |
| Ketamine does not change the correlations | Blocked (methods underspecified) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The assumptions that matter most:

- Plaques were outlined by hand in the paper. Here they are found by a brightness threshold, and seven other thresholds are shown.
- The images carry no region labels. Auditory cortex and the pontine nucleus were chosen by eye. The area covered by the paper's own 200X images
  of the cortex gives the same outcomes.
- The files hold one more chronic 5XFAD-Ket mouse than the paper. Mouse 1465 is left out, and the results with it are shown. Four outcomes depend on this.
- Nine mice are recorded as "Cdh23 hom", which may be a genotype the paper excluded. They are kept, and eight of the 29 tested outcomes would differ without them.

Checks made on the data: counts of mice, sessions and trials; ages; repeated recordings; the stored startle areas and gap detection against the
traces; raw against processed files; the clock of the pulse times; image counts; and pixel sizes, by registering every image used on an
overview of the same section.

The attempt record, with the reasons, the differences from the paper's method and the findings about the data, is
[`attempts/wright-2025-01.yaml`](../../attempts/wright-2025-01.yaml).

- `reproduce_wright_2025.ipynb`: the analysis. It takes about twelve minutes, most of it streaming files and segmenting images.
- `gapdet.py`: loading the sessions and images, the startle and gap detection measures, the plaque segmentation and the tests. Other notebooks
  on these dandisets can import it.
