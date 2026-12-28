# Meyer, Qi, Stanford & Constantinidis (2011) from CRCNS pfc-3

Tests the findings of [Meyer et al. (2011)](https://doi.org/10.1523/jneurosci.6798-10.2011) on
[CRCNS pfc-3](https://doi.org/10.6080/K0ZW1HVD), single neurons in dorsal and ventral prefrontal cortex
of four monkeys before and after training in working memory tasks.

| Claim | Outcome |
|---|---|
| fig3a-visual-incidence-pre | Partially reproduced |
| spatial-incidence-pre | Reproduced |
| fig5a-spatial-si-pre | Reproduced |
| latency-no-difference-pre | Blocked: methods underspecified |
| shape-incidence-no-difference-pre | Not reproduced |
| fig5a-shape-si-pre | Reproduced |
| shape-si-pre-spatially-selective | Partially reproduced |
| shape-si-pre-fovea | Partially reproduced |
| fig4-example-neuron | Reproduced |
| integrative-neurons-all-monkeys | Reproduced |
| fig3a-delay-incidence-pre | Partially reproduced |
| delay-spatial-incidence-pre | Partially reproduced |
| delay-spatial-si-pre | Partially reproduced |
| delay-shape-incidence-pre | Partially reproduced |
| fig3b-visual-incidence-spatial-training | Blocked: data missing |
| fig6-stimulus-rate-spatial-training | Blocked: data missing |
| spatial-incidence-spatial-training | Blocked: data missing |
| fig5ab-spatial-si-spatial-training | Blocked: data missing |
| fig5ab-shape-si-spatial-training | Blocked: data missing |
| si-decrease-multiunit-snr | Blocked: data missing |
| fig7-generalized-increase | Blocked: data missing |
| fig3b-delay-incidence-spatial-training | Blocked: data missing |
| fig6-delay-rate-spatial-training | Blocked: data missing |
| fig6-delay-rate-feature-spatial-training | Blocked: data missing |
| delay-spatial-incidence-spatial-training | Blocked: data missing |
| delay-shape-incidence-spatial-training | Blocked: data missing |
| behavioral-performance | Blocked: data missing |
| response-bias | Blocked: data missing |
| fig3c-visual-incidence-post | Reproduced |
| fig8-stimulus-rate-post | Reproduced |
| fig8-baseline-erodes-contrast | Reproduced |
| fig9-selective-proportions-decline | Reproduced |
| spatial-incidence-post | Reproduced |
| fig9a-both-selective-dorsal-decrease | Reproduced |
| hemisphere-control | Blocked: metadata insufficient |
| selective-proportions-multiunit-snr | Blocked: metadata insufficient |
| fig5c-si-decrease-post | Reproduced |
| fig5c-spatial-si-region-post | Reproduced |
| fig5c-shape-si-no-difference-post | Reproduced |
| fig10a-conjunction-spatial-contrast | Blocked: metadata insufficient |
| fig10b-conjunction-shape-contrast | Blocked: metadata insufficient |
| delay-incidence-post | Partially reproduced |
| fig8-delay-rate-post | Reproduced |
| delay-spatial-selectivity-post | Partially reproduced |
| delay-shape-incidence-post | Reproduced |
| delay-both-selective-pre-post | Partially reproduced |
| principal-superior-incidence-pre | Blocked: metadata insufficient |
| principal-superior-si-pre | Blocked: metadata insufficient |
| fig11-rate-principal-superior-post | Blocked: metadata insufficient |
| superior-lateral-selectivity-unchanged | Blocked: metadata insufficient |
| shape-no-region-difference-trained | Partially reproduced |
| recruitment-ventral-delay | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The paper leaves open how a responsive neuron is defined, how unstable recordings are cut, and what
the percentages are taken over. The notebook runs every reading the claims file names. The data set
also holds the authors' own lists of responsive neurons. With them most percentages match the paper;
they are shown beside each claim and do not decide outcomes. Seven claims that are partially or not
reproduced here would be reproduced with them, so those shortfalls reflect a test the paper does not specify
more than a conflict with the data. For the one that is not reproduced (shape-incidence-no-difference-pre) this
holds only in part, since the lists also hold fewer neurons. Two claims would no longer be met with the lists
(fig5a-spatial-si-pre and shape-si-pre-spatially-selective).

A claim counts as reproduced when one combination of readings matches. Nine of the 17 reproduced outcomes do not
hold under the main reading and depend on the reading. From the smallest share of matching combinations up
they are recruitment-ventral-delay (7 of 96), spatial-incidence-pre and fig5a-spatial-si-pre (4 of 48 each),
spatial-incidence-post (6 of 48), delay-shape-incidence-post (8 of 48), fig8-delay-rate-post (18 of 96),
fig3c-visual-incidence-post (3 of 12), fig9-selective-proportions-decline (14 of 48) and fig5a-shape-si-pre
(23 of 48). The notebook's summary gives the number for each claim.

Checks made on the data: counts of neurons by monkey, stage and area; the timing of trials; the
stored rates against the spike times; selectivity before and after stimulus onset, to show that
spikes and events share a clock; duplicated units; trials without a reward time; the share of simulated
neurons without a response that each test selects; and the authors' lists against the paper's counts.

- `reproduce_meyer_2011.ipynb`: the analysis, one to two minutes, about half of it streaming the files.
- `pfc3.py`: loading, the measures of each neuron, and the grid of readings. Other notebooks on this data
  set can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/meyer-2011-01.yaml`](../../attempts/meyer-2011-01.yaml).
