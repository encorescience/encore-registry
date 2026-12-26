# Lenz et al. (2023) from Dryad v15dv420w

Tests the findings of [Lenz et al. (2023)](https://doi.org/10.3389/fnmol.2023.1148219) on
[Dryad v15dv420w](https://doi.org/10.5061/dryad.v15dv420w), version id 234802, which holds the source
data of Figures 1 to 7 as GraphPad Prism files.

| Claim | Outcome |
|---|---|
| `fig1b-scl-microglia-increase` | Reproduced, on an assumption |
| `fig1b-ecl-microglia-increase-lcm` | Reproduced |
| `fig1b-microglia-unchanged-elsewhere` | Reproduced |
| `fig2b-scl-asymmetric-degeneration` | Reproduced |
| `fig2b-ecl-asymmetric-degeneration-lcm` | Reproduced |
| `fig2b-asymmetric-unaffected-elsewhere` | Reproduced |
| `fig2c-symmetric-unaffected` | Reproduced |
| `fig3c-control-stable-rad-lcm` | Reproduced |
| `fig3c-control-increase-sor` | Reproduced |
| `fig3c-spine-loss-all-layers` | Reproduced |
| `fig3c-rad-scl-stronger-than-ecl` | Reproduced, on an assumption |
| `fig3c-lcm-only-ecl-below-control` | Reproduced, on an assumption |
| `fig4c-deg-overlap` | Reproduced |
| `fig4d-no-discordant-genes` | Reproduced |
| `fig4e-common-mitochondrial-oxidative` | Reproduced, on an assumption |
| `fig4f-synapse-terms-ecl-only` | Reproduced, on an assumption |
| `fig4f-oxidative-terms-scl` | Reproduced, on an assumption |
| `figs1-synapse-terms-both` | Reproduced, on an assumption |
| `fig5cd-ecl-sepsc-increase` | Reproduced |
| `fig5cd-scl-sepsc-unchanged` | Reproduced |
| `fig6bc-ca3-silencing-no-change` | Reproduced |
| `fig6c-ca3-amplitude-frequency-no-change` | Not reproduced, on an assumption |
| `fig6ef-ec-silencing-mepsc-increase` | Reproduced |
| `fig6f-ec-amplitude-frequency` | Reproduced |
| `fig7b-oxrna-increase-all-layers` | Reproduced |
| `fig7b-oxrna-rad-scl-above-ecl` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The one claim not reproduced depends on the variance used by Sidak's test. The criterion takes the pooled
variance; the authors' stored test for that figure uses each bin's own, which finds no difference, as the
paper says. With the treatment labels shuffled, the pooled test finds a bin in over 40% of shuffles, so its result
is no evidence of an effect.

The synapse terms of Figures 4F and S1 and the oxidation term of the SCL-only genes (Figure 4F) are enriched with
g:Profiler's default background only, not against the genes in the paper's DESeq2 tables. The endpoint findings of
Figure 3C hold for normalized spine density only.

Checks made on the data: the files match Dryad's digests and are the same in both public versions, the units
are those of the README, the group sizes are those of the legends, no recording is repeated, the normalized spine densities follow from the raw
ones, and the 202 p-values stored in the Prism files for Dunn's, Wilcoxon, Mann-Whitney and Sidak's tests match those here
when run the same way.

- `reproduce_lenz_2023.ipynb`: the analysis. It takes about three minutes, most of it waiting for g:Profiler.
- `denervation.py`: reads Prism files, with the authors' stored test results, and holds the tests and the
  g:Profiler query. Other notebooks on this dataset can import it.

The attempt record is [`attempts/lenz-2023-01.yaml`](../../attempts/lenz-2023-01.yaml).
