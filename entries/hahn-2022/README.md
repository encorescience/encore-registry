# Hahn et al. (2022) from Dryad qfttdz0gh

Tests the findings of [Hahn et al. (2022)](https://doi.org/10.7554/elife.66761) that can be tested on
[Dryad qfttdz0gh](https://doi.org/10.5061/dryad.qfttdz0gh) (version 164296), which holds the source
data of the main figures: juggling performance of 28 adolescents and 41 adults, and the coupling of
sleep spindles to slow oscillations in 53 of them.

| Claim | Outcome |
|---|---|
| Sample and group sizes | Reproduced |
| Adolescents and adults improve, with no group difference (Figure 2A, B) | Reproduced |
| Estimated proficiency matches the first block | Reproduced |
| Learning curve steeper after sleep, no other effects (Figure 2D) | Reproduced |
| Proficiency, condition by age interaction (Figure 2E) | Reproduced |
| Mixed models of time of day and sleep (Supplementary file 1, Tables 5 and 6) | Reproduced |
| Changes in proficiency and learning curve correlate negatively (Figure 2F) | Reproduced |
| Spindle-locked amplitude, adolescents and adults (Figure 3B) | Reproduced, on an assumption |
| Stronger coupling in adults (Figure 3C) | Reproduced |
| Coupling predicts proficiency gain (Figure 3D) | Reproduced, on the threshold, depends on the seed |
| Coupling predicts a flatter learning curve (Figure 3E) | Partially reproduced |
| Both correlations in each age group | Partially reproduced |
| Both correlations after outlier removal | Partially reproduced, on an assumption |
| Wake-first adolescents more proficient after sleep | Reproduced |
| Same coupling in both adolescent groups | Reproduced |
| Vigilance, spectra, sleep architecture, event counts, NREM2, adaptation night (14 claims) | Blocked: data missing |

Cluster tests are judged by the two-sided p that the paper's Methods and legends state. The p values
the paper prints are per tail, half as large. Both are shown in the notebook.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the deposited line fits, pre and post values, changes and coupling subsets
agree with each other; every row looked for in another file is found there once (two sleep-first adolescents
have no block counts in Figure2A.mat, and the 16 wake-first adults have no coupling data); and the authors'
test statistics are recomputed from the deposited values. The test deposited for Figure 3B matches only with three
adolescents counted as adults; it is run again here with the right groups. The electrode of Figure 3B is
Cz in the Readme and Fz in the statistics file. Three of four measures of the size of the traces follow the
coupling strength at Cz best, and the fourth, the value at 0 s, does not. The claim is tested on the assumption
that the traces are from Cz.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hahn-2022-01.yaml`](../../attempts/hahn-2022-01.yaml).

- `reproduce_hahn_2022.ipynb`: the analysis. It takes under a minute.
- `juggling.py`: loading the files, line fits, mixed ANOVA, the random-intercept model and the cluster
  tests. Other notebooks on this dataset can import it.
