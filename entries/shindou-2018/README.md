# Shindou, Shindou, Watanabe & Wickens (2018) from FIGSHARE:6121766

Tests the findings of [Shindou et al. (2018)](https://doi.org/10.1111/ejn.13921) on
[Figshare 6121766, version 1](https://doi.org/10.6084/m9.figshare.6121766.v1), four Excel workbooks
with per-cell values for Figures 1 to 5.

| Claim | Outcome |
|---|---|
| Pre-post pairing depresses EPSPs in D1 cells, not significantly in D2 cells; post-pre pairing changes neither (Figure 1c, four claims) | Reproduced |
| Nonlinearity of spine calcium is highest for D1 pre-post pairing (Figure 2c) | Reproduced |
| Nimodipine blocks t-LTD and APV does not (Figure 3a, two claims) | Reproduced |
| SKF 81297 reduces t-LTD (Figure 3b) | Partially reproduced, on an assumption |
| SKF 81297 with nimodipine gives t-LTP (Figure 3b) | Reproduced |
| APV does not block t-LTP (Figure 3c) | Reproduced |
| NAS blocks t-LTP (Figure 3c) | Partially reproduced, on an assumption |
| Nimodipine blocks supralinear calcium and APV does not (Figure 3e, two claims) | Reproduced |
| Rectification index rises at 2 and 4 s (Figure 4a) | Reproduced |
| Uncaged dopamine hyperpolarizes dopamine neurons, blocked by sulpiride (Figure 4c) | Reproduced |
| With nimodipine, dopamine at +2 s gives t-LTP (Figure 4e) | Partially reproduced, on an assumption |
| With nimodipine, dopamine at other times gives no t-LTP (Figure 4g) | Reproduced |
| Dopamine release by cortical stimulation in bicuculline, its reduction by APV, and none with the paper's protocol (Figure 5f, three claims) | Reproduced |
| Calcium signals (Figure 2b, two claims), uncaged dopamine profile (Figure 4b), uncaging without nimodipine (Figure 4f, two claims), theta stimulation (Figure 5d) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The three outcomes marked as resting on an assumption would be "reproduced" under another reading shown
in the notebook. For SKF 81297 and NAS the choice is which averaging window is the paper's 10 to 20 min
after pairing, as no sheet says from when its times count. Counted from the start of pairing (assumed) it
is "20-30 min". Counted from the end it would contain "12-15 min" and be close to "11-20 min". For Figure
4e it is which cells are the nimodipine control. The six used are headed only "control" and "no flash",
and that they were in nimodipine is inferred. The signals of Figure 2b are not deposited, but the ratios
of Figure 2c agree with their pattern.

Checks made on the data: file MD5s, the number of cells in every group against the paper, the ranges and
units of every variable, the labels beside the ranges, the summary pasted in the sheets for eleven
plasticity ranges, the averaging window of the one group deposited trial by trial, and which data give
each printed statistic. The attempt record, with the reasons, the differences from the paper's method and
the problems found, is [`attempts/shindou-2018-01.yaml`](../../attempts/shindou-2018-01.yaml).

- `reproduce_shindou_2018.ipynb`: the analysis. It takes about a minute.
- `striatum.py`: streams the workbooks, names where each group's per-cell values are, and has the
  tests. Other notebooks on this item can import it.
