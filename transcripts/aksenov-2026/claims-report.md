I wrote `claims/aksenov-2026.yaml`. The quote checker passes it: 18 claims, 18 quotes, 9 statistical values, 0 problems.

**Text read:** the version of record, open access, from Europe PMC (PMC12863138): main text, Methods, Table 1 and the legends of Figures 1 to 5. There was no PDF, so I didn't see the figures themselves.

**Code read:** github.com/eddoubov/AssessingChanceinNeuroVascularInteractions at commit cb6269c: `NeuronVasomotionFunc.py` and the two notebooks. The repository also holds data files, which I did not open.

**Claims:** 18 findings, all with quotes.
- **With statistics:** 9. These are the binomial tests for the single units and the seven LFP bands, and the Figure 5I comparison (p < 0.0009).
- **With criteria:** all 18. Six are claims of absence (theta, alpha, beta and the three gamma bands, judged at p ≥ 0.05/7), and one more is Figure S4, judged by a paired t-test at p > 0.05.
- **What they cover:** the 638 neurons; the 15 correlated experiments with p_null 0.124; the 20 significant neurons and about 10% of recording time; the r = 0.53 and r = 0.42 examples; Table 1 band by band; surrogate correlations in every band; the 22% histogram value; the Figure S4 synchronization result; bulk activity in Figure 3; the Figure 4 MUA model at 30% and 50%; Figure 5I; the Figure 5 examples.

**Details left open, and the readings named:**
- **Which window defines a correlated single-unit experiment.** The Methods say the Lasso best-fit window is not used; the code tests only that window. Main reading: any window (Methods). Variant: the best-fit window only (code).
- **Size of surrogate experiments.** The Methods use all units when an experiment has 15 or fewer; the code skips draws with fewer than 15.
- **Lasso penalty.** The Methods' objective with λ = 0.1 equals sklearn alpha 0.05; the code uses alpha 0.1.
- **Synchronization index threshold.** The Methods use 0.05/M with 1000 surrogates; the code uses 0.05/M² with 100.
- **Participation index threshold.** The Methods say 0.15; the code uses 0.3.
- **Per claim:**
  - How the "10% of recording time" is measured: three readings.
  - Which experiments are the unnamed examples in Figures 2, 3 and 4.
  - What the Figure 5 fit is "better" than: the best single neuron, or the non-participating cluster.
  - How to treat an empty cluster: leave the experiment out, or set R to 0.
  - The correlations in the 75/25 MUA model, taken as +0.5 within each part and −0.5 between them.
  - Outlier handling, only if the dataset holds raw signals: removed or clipped.

**Problems in the paper itself:**
- **Single-unit p-value.** The printed p = 6.53e-6 does not follow from 15 of 43 experiments with p_null 0.124; those give about 1.2e-4. The printed value equals the probability of 17 or more. The claim does not use it as a target and reports the computed p beside it.
- **Theta MAP.** Table 1 prints 0.110, but its surrogate mean gives 0.0988. Both lead to p ≈ 0.094, so the outcome is unaffected.
- **Code gaps.** The code has no MAP or binomial step, no t-tests and no MUA model. The Table 1 arithmetic confirms the Methods' Bayesian step for the LFP bands.

**Missing from the paper:** the supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso) is not under `paper/`. Only the Figure S4 claim rests on it. Its finding is stated in the main text, but its statistics are not, so that claim has none. The Methods give the Lasso details, so nothing else needed the supplement.
