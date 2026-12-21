# Li et al. (2021) from Dryad dataset 8931zcrq7

Tests the findings of [Li et al. (2021)](https://doi.org/10.7554/elife.67638) on
[Dryad 8931zcrq7](https://doi.org/10.5061/dryad.8931zcrq7), version id 124618, the paper's source
data: one Excel workbook per figure or figure supplement, with one value per animal. The
histology counts, images and slice recordings are not in it.

| Claim | Outcome |
|---|---|
| Figure 1: optogenetic inhibition of DR 5-HT neurons lowers allogrooming, chasing and sociability; activation and the open field show no change (10 claims) | Reproduced |
| Figure 2: inhibition of ACC 5-HT terminals lowers allogrooming, chasing and sociability; activation raises female sociability (8 claims) | Reproduced |
| Activation of ACC 5-HT terminals does not change chasing or selfgrooming (female chasing p = 0.028 by the paper's own test) | Not reproduced |
| Figure 3: chemogenetic inhibition lowers allogrooming and sociability; no open-field or control-behaviour effect (4 claims) | Reproduced |
| Figures 4 and 5: DR activity and ACC 5-HT release rise at the onset of social behaviours and fall before their end; no change in controls (12 claims) | Reproduced |
| Metergoline blocks the 5-HT sensor response | Partially reproduced |
| 8-OH-DPAT prevents the CNO effect on allogrooming and sociability | Partially reproduced |
| 8-OH-DPAT reduces the CNO drop; MDL 100907 does not; no control-behaviour effects (3 claims) | Reproduced |
| Histology and slice electrophysiology (7 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most of the paper's statistics come out of these files exactly. The files also hold values that
cannot belong to the separate animals they are filed under: the female mCherry and eNpHR3.0
columns of Figure 2H share most of their values, the male 24 h allogrooming times of Figure 2
supplement 2 are another group's values, open-field distances and centre times recur across animals and
experiments far more often than chance allows, some photometry values are other values plus a
whole number, and a few Figure 3 values belong to two animals. Each is shown in its own cell of the
notebook (tags `finding-...`). 16 of the 40 tested claims use such a panel (cell
`integrity-by-claim`); for them, reproduced means that the deposit gives the paper's statistics, not
that independent measurements support the claim. In Figure 6, 52 of the 60 printed F values come out
exactly. The other 8 are two of the three male F values of 6C (about 2 percent off), the three
male F values of 6D and the three female distance F values of Figure 6 supplement 2B.

Checks made: the file digests against Dryad's list; the animals per group in every panel against
the paper's n; the range of every measure; that the copies of a panel in two workbooks are equal;
that the 24 h light-on values are the main figures' values; and that the differences of Figure 6
supplement 1 are the row-paired values of Figure 6. There are no time series, so no clock to check.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/li-2021-01.yaml`](../../attempts/li-2021-01.yaml).

- `reproduce_li_2021.ipynb`: the analysis, a few seconds.
- `li2021.py`: loaders for every sheet layout of the dataset, and the paper's tests (t-tests,
  mixed and two-way ANOVA, Tukey). Other notebooks on this dataset can import it.

Dryad's files need a token, so they are staged in `/tmp/dryad/8931zcrq7/124618/` before a run
(docs/archives/dryad.md) and read there.
