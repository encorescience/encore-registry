I checked `claims/gurunandan-2020.yaml` against the paper and corrected it. **It is ready for an attempt** (`ready: true`).

**Checker result:** `32 claims, 32 quotes, 45 statistical values, 2 problems`. All quotes match. The two problems are p-values the paper misprints with a comma ("0.00,001" and "0.00,004"). I confirmed both by reading.

**Changes, by claim**
- **`exp1-groups-matched`**: added IQ, which the quoted sentence names. The paper prints no numbers or test for it, and the criterion now says so.
- **`exp1-accuracy-interaction`, `exp2-rt-training`**: averaging over modalities was cited to the Results, which do not state it. It is now an open detail inferred from the degrees of freedom.
- **`fig2a-modality-differences` and the shared modality-test block**: removed the claim that the printed W "requires" a rank-sum test. In Experiment I, W = 1998.5 would give p of about 0.08 under that test, not the printed 0.021.
- **`fig3a-l1-ln-correlation-reverses`, `fig3b-l1-ln-correlation-reverses`**: the criterion could pass with a negative production correlation at low proficiency, against the statement. It is now stricter.
- **`fig4a-ldi-increase`, `fig4b-ldi-increase`**: added the reason for pooling modalities. The printed W and V are too large for one value per subject.
- **Four Figure 5 dissociation and convergence claims**: the file overstated how well one unit of distance fits the printed statistics. I added a second reading that leaves out same-subject pairs.
- **`exp2-dissociation-maintained`**: removed a dependency on `fig4b-ldi-increase` that its criterion does not use.
- **Header**: now says where the paper is silent on contrasts, independence of points and sidedness. It also notes a t and p mismatch in Table 1 and two untested Discussion remarks left out of the claims.

Every main finding has a claim, and none comes from outside this paper.

**Still open**
- **Laterality statistics:** the printed W, V and p-values do not all agree under any reading I tried, so the exact tests and units cannot be settled from the paper.
- **Reading and speech convergence, Experiment I:** if groups were entered in the same order in both tests, W = 18073 points against the convergence the text reports. The paper does not give the order.
- **Figure-only values:** r, q, d and the joint distribution difference values were not supplied. The size claims rest on the paper's words and on Cohen's benchmarks, which it does not cite.
- **Unspecified methods:** the paper does not fix the t-map contrast, toolbox mean, MANOVA variant, ellipse estimator, divisor of d or the subjects missing from the behavioral tests. The file names readings for these.
- **Bounds chosen by the file:** "full range", "bilateral" and the untested Discussion claims are judged by the file's own rules.
