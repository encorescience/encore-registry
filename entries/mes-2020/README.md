# Mes et al. (2020) from Figshare 11447811

Tests the findings of [Mes et al. (2020)](https://doi.org/10.1098/rsos.191640) on
[Figshare 11447811, version 2](https://doi.org/10.6084/m9.figshare.11447811.v2), the workbook of body
measurements and qPCR values of exercised and control Atlantic salmon.

**Read the four growth rate (SGR) results with care.** They are reproduced on the deposited SGR column,
which is not the paper's SGR: it is the log mass gain times 0.21 for every fish, whatever the time elapsed.
With SGR as the paper defines it, and 21 and 56 days, exercised fish still grow faster overall and there
is still no interaction, but there is no time effect, and the treatments differ at three weeks and not at
eight. The last three results depend on the exact sampling days, which the paper does not give, and the
last two also on which values are taken as outliers. The notebook shows both forms of SGR.

Each treatment was one tank, so no result here separates exercise from tank. Several of the gene
expression results depend on which values are taken as outliers; the notebook's robustness table shows
the 27 tested claims under every reading.

| Claim | Outcome |
|---|---|
| At the start of the experiment the exercise and control groups did not differ in body size | Reproduced |
| Body mass differed between the three-week and eight-week time points | Reproduced |
| There was no overall effect of exercise treatment on body mass | Reproduced |
| The effect of exercise on body mass depended on time, and exercised fish were heavier than controls at eight weeks | Reproduced |
| At three weeks exercised and control fish did not differ in body mass | Reproduced |
| Exercised fish had a higher specific growth rate (SGR) than controls, with a significant treatment effect and a significant difference at eight weeks | Reproduced |
| At three weeks exercised and control fish did not differ in SGR | Reproduced |
| SGR differed between the three-week and eight-week time points | Reproduced |
| The effect of exercise on SGR did not depend on time | Reproduced |
| In the dorsolateral pallium (Dl), syt expression depended on treatment and on its interaction with time, with control fish at three weeks showing higher expression than all other groups | Reproduced |
| There was no effect of time on syt expression in the dorsolateral pallium (Dl) | Reproduced |
| Neither time nor exercise affected syt expression in the dorsomedial pallium (Dm) | Reproduced |
| Exercised fish had higher syt expression than controls in the ventral part of the ventral telencephalon (Vv), across the two time points | Reproduced |
| There was no effect of time on syt expression in the ventral part of the ventral telencephalon (Vv) | Reproduced |
| Neither time nor exercise affected bdnf expression in the dorsolateral pallium (Dl) | Reproduced |
| Neither time nor exercise affected bdnf expression in the dorsomedial pallium (Dm) | Reproduced |
| Exercised fish had higher bdnf expression than controls in the ventral part of the ventral telencephalon (Vv), across the two time points | Reproduced |
| There was no effect of time on bdnf expression in the ventral part of the ventral telencephalon (Vv) | Reproduced |
| Exercised fish had higher pcna expression than controls in the dorsolateral pallium (Dl), across the two time points | Reproduced |
| The higher pcna expression of exercised fish in the dorsolateral pallium (Dl) is present at both three and eight weeks | Reproduced |
| There was no effect of time on pcna expression in the dorsolateral pallium (Dl) | Reproduced |
| Neither time nor exercise affected pcna expression in the dorsomedial pallium (Dm) | Reproduced |
| Neither time nor exercise affected pcna expression in the ventral part of the ventral telencephalon (Vv) | Reproduced |
| In the dorsomedial pallium (Dm), neurod expression was higher at three weeks than at eight weeks | Reproduced |
| There was no effect of exercise on neurod expression in the dorsomedial pallium (Dm) | Reproduced |
| Neither time nor exercise affected neurod expression in the dorsolateral pallium (Dl) | Reproduced |
| Neither time nor exercise affected neurod expression in the ventral part of the ventral telencephalon (Vv) | Reproduced |
| Whole-telencephalon expression profiles at eight weeks separate exercised from control fish in a multi-dimensional scaling plot | Blocked: data missing |
| After eight weeks of exercise 1772 of 27 171 analysed genes were differentially expressed in the telencephalon, 923 higher in exercised fish and 849 higher in controls | Blocked: data missing |
| Exercise upregulated several genes of synaptic trafficking and plasticity signalling pathways, namely synaptotagmin, syntaxin, CAMK-II, MAPK, PKC and CREB related transcripts and two IGF receptor transcripts | Blocked: data missing |
| Exercise increased the expression of several glutamate receptor transcripts, and its effects on GABA receptor transcripts were mixed, some reduced and some increased | Blocked: data missing |
| Of the GO categories tested, 194 were overrepresented among the genes upregulated by exercise and 271 among those downregulated | Blocked: data missing |
| Genes upregulated by exercise are overrepresented in GO categories of neural plasticity, cell proliferation, and learning and cognition | Blocked: data missing |
| Genes downregulated by exercise are also overrepresented in GO categories of neuroplasticity and of cell proliferation | Blocked: data missing |
| Genes downregulated by exercise are overrepresented in several GO categories related to apoptosis | Blocked: data missing |
| The expression of selected neuroplasticity-related genes groups the samples by treatment | Blocked: data missing |

Checks made: both versions of the item hold the same file; mean start mass and length agree with
the paper's in grams and millimetres, though lengths spread more than it states (SD 6.5 against 5 mm); 207 fish have end measurements, as the paper's degrees of freedom
imply; no fish number or tag repeats; each expression group has 10 fish.

The attempt record, with the reasons, the assumptions and the differences from the paper's method, is
[`attempts/mes-2020-01.yaml`](../../attempts/mes-2020-01.yaml).

- `reproduce_mes_2020.ipynb`: the analysis. It takes under a minute.
- `mes.py`: loading the workbook, the outlier readings, the ANOVAs and the Tukey-Kramer comparisons.
