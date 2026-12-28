The attempt on hartoyo-2020 is complete: all 20 claims were tested and none is blocked. The final run passed in 52 min, `check` reports 0 errors, and the handover is built. Nothing is committed.

The spectra computed from the dataset equal the authors' deposited spectra to rounding error (2.5e-16). The paper's main result comes out much weaker. The slope of p_ei (excitatory input to the inhibitory population) on alpha blocking is 0.11 here, against 0.58 in the paper.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| link-spectra | reproduced | D_JS agrees for 82 of 82 subjects |
| fig1-djs-values | reproduced | all five match to four decimals |
| fig1-degrees-of-blocking | reproduced | band power ratios 1.02, 0.65, 0.30 |
| figa-variability | reproduced | 0.0090 to 0.312 |
| djs-tracks-alpha-blocking | reproduced | Spearman 0.975 |
| fig2-good-fits | not reproduced (seed sensitive) | 49% of bins, more than half needed |
| fig3-pei-distributions | not reproduced (seed sensitive) | no steady rise; p_ee is larger |
| fig3-other-distributions | not reproduced (seed sensitive) | p_ee 0.025, p_ei 0.022 |
| fig4-pei-slope | partially reproduced | 0.109 ± 0.038, paper 0.58 |
| fig4-no-response | not reproduced | Gamma_e -0.038, limit 0.011 |
| fig4-pee-weak-trend | partially reproduced | -0.108, paper -0.24 |
| fig4-pei-dominant | not reproduced | p_ei clearly exceeds 5 of 8 |
| figb-unregularized | reproduced | all nine parameters |
| figb-slopes | partially reproduced | 7 of 9; 9 of 9 with the code's labels |
| figc-manhattan-distance | partially reproduced | 0.553, paper 1.2 |
| figd-optimal-lambda | reproduced | 0.1 |
| fig5-pei-most-sensitive | partially reproduced (seed sensitive) | sign holds; p_ei is second to p_ee |
| fig5-pee-reversed | partially reproduced (seed sensitive) | sign holds; effect is not smaller |
| fig5-gamma-frequency | reproduced (seed sensitive) | 0.675 and 0.650 Hz, p_ei 0.250 Hz |
| gamma-i-identifiable-eyes-open | partially reproduced (assumed) | holds only when eta is fitted |

## 2. Findings, assumptions and questions

**Dataset (both minor)**
- 213 of the 218 baseline runs last 61 s, and 215 end in undocumented zeros.
- Both baseline runs of S089 are annotated T1, a movement code. They also have a different header range and the smallest Oz amplitude of all subjects.

**Paper**
- **Swapped labels:** Fig 4 and Fig B exchange γ and Γ relative to the authors' code and deposited fits.
- **Halved penalty:** the code applies half the penalty of Eq 12. With the code's penalty the p_ei slope is 0.26.
- **Deposited regularized fits:** they give 0.58 by my calculation, but don't look like output of the published code. My fits with that code reach lower costs more often than expected (13.2% against 10%). Without a penalty the two agree (9.7%).

**Assumption:** the gamma_i claim uses the swarm settings of ref 33. With the 2020 code's swarm it would be reproduced, narrowly.

**Questions for the authors**
- How were the regularized fits run?
- For the eyes-open gamma_i fits, was eta fitted, which swarm was used, and what counted as a detectable peak?
- How many seeds were used per lambda?

I asked a reader nothing.

## 3. Protocol points

1. **Seeds for shared fits:** the protocol doesn't say which seed to use when claims share one computation. I used the seed of `fig4-pei-slope` for all of them.
2. **Five seeds against the time limit:** five full sets of 1000 fits don't fit in 60 min. The claim's own seed has 200 fits per subject (1000 for the five example subjects) and the others 100, always keeping the best 10%.
3. **No partial outcome in some criteria:** for both Fig 5 sensitivity claims and gamma_i I gave "partially reproduced" when one part held.
4. **Ambiguous "that" in fig3-other-distributions:** I read it as covering both comparisons. The other reading would give a partial outcome.
5. **Two full runs needed:** conclusions must match the executed numbers, and any text edit forces a new run. I used a cached development copy first.
6. **Reading (b) of the lambda claim:** 1000 seeds at 19 values would take many hours. I ran 600 seeds at 0.1 and 250 at 0.5, and the result held.

## 4. Runtime and failures

- The first full run failed after 45 min, when one seed's best fit lost its stable fixed point under perturbation. I fixed this by using the next-best fit, and the record says so.
- My fast model engine classed 1 of 3000 random parameter sets differently from a plain port of the authors' code. The largest relative cost difference was 3.7%.
- **Known error left in:** the docstring of `alphafit.py` says the window choice changes no value by more than 0.1%. For D_JS it is 0.2%, as the notebook and record state. Fixing it would force another 52 min run, so it should go into the first revision.
