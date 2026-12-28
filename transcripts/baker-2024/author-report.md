## Report: baker-2024, attempt 01

I did Author steps 1 to 5 and ran `handover`. The entry is locked and checked, and `entry.py all` passed with 0 errors: `reproduce_baker_2024.ipynb` took 472 s and `bayesian_models.ipynb` took 2042 s. Every result is computed again from the trial CSVs. That includes the 396 psignifit fits, the simplex fits of the two-stage model, and the paper's Stan models, which I ported to NumPyro.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| trial-counts | reproduced |
| fig3-isoluminance-settings | reproduced |
| fig4a-achromatic-summation | reproduced |
| fig4a-achromatic-dipper-pattern | reproduced |
| fig4bc-chromatic-summation | reproduced |
| fig4-facilitation-and-handle-slopes | reproduced |
| fig4bc-chromatic-dichoptic-masking | reproduced |
| fig4def-psychometric-slopes | **not reproduced**: detection beta is 3.50, 3.89 and 4.86; slopes at high pedestals are 1.32 to 1.93; only the dichoptic part holds |
| fig5-threshold-elevation-pattern | reproduced, rests on an assumption |
| fig5h-dichoptic-slopes | reproduced |
| fig6-disc-dippers | reproduced |
| fig6b-disc-slopes | reproduced |
| summation-range-all-stimuli | reproduced |
| table1-simplex-fits | reproduced |
| table1-simplex-s-exponents | **partially reproduced**, and the outcome changes with the seed (p = 19.96 against 16.01; q and m are within tolerance) |
| fig7-bayesian-omega | reproduced |
| table1-m-range | reproduced |
| figa3-disc-one-participant | reproduced, rests on an assumption |
| fig8-cross-pathway-weights | reproduced (MAP 1.20 against 1.11 ± 0.111) |
| fig8-swan-prediction | reproduced |

### 2. Dataset, assumptions and questions

**Dataset.**
- I pinned `published_version` 2025-01-03T20:11:50. Every file has a single version, which is also the current one, and all hashes match the target list.
- The trial counts match the paper exactly, and no recording was deposited twice.
- My fitted thresholds agree with the derived files the paper's code deposited: median difference 0.003 dB. One poorly constrained Experiment 1 point differs by 2.7 dB.
- One minor `metadata_insufficient` finding: there is no codebook. The Condition codes (including which code is which target eye), the contrast units, the Phase codes and the ResponseTime units are documented only through the paper's code. There is no block, repeat or date column, and no license.

**Findings about the paper.**
- `code_mismatch`: in the cross-pathway Stan model, condition 9 uses S where it should use q. Correcting it moves the weight from 1.20 to 1.14 and changes no outcome.
- `other`: the simplex p and q for S-(L+M) are not pinned down by the data. Equally good fits give p from 8.2 to 20 and q from 1.8 to 11.9.

**Assumptions, each with a question for the authors (recorded as `methods_unavailable`).**
- fig5: I read "weakest between achromatic and chromatic" as the group means. One cell fails the cell-by-cell reading, by 0.11 dB.
- figa3: I used P7's normalised dichoptic thresholds (the paper's Figure A3c). P7 has the lowest participant omega, but the other two participants are also below 0.98, so the omega reading holds only in part.

**Questions to a reader:** none.

### 3. Where the protocol was unclear

1. **Several readings.** Reader step 3 says a claim is reproduced if any reading matches, while Author step 1.6 says the readings must agree or the author adopts one as an assumption. I followed 1.6.
2. **Deposited derived files.** The protocol does not say whether the paper's derived files (RData) may be used. I used them only as a consistency check, in a `sanity` cell, never for an outcome.
3. **Seed rule against MCMC cost.** Running five seeds of a 1-million-draw sampler does not fit the time limit. I ran five seeds with 10,000 kept draws each and recorded the smaller sample as a deviation.
4. **Paper's software not installable.** The paper used an unreleased psignifit branch and R's pracma optimiser. The protocol has no rule for substituting the closest released equivalent; I did that and recorded it as a deviation, without blocking.
5. **Clock check.** The step 2 clock check does not apply to data that are only trial tables. I said so in the README.
6. **Bold in notebooks.** The "no bold" rule collides with the protocol's own notebook header style. I removed the bold, which meant rerunning both notebooks.

### 4. Runtime and failures

The run took about 2 h 50 min, from 08:21 to 11:10 UTC. Two things failed, and neither affected the result:
- The first `entry.py all` was launched from the wrong virtual environment and stopped at once on `yaml` missing; the rerun passed.
- Reading `stanfit*.RData` with the `rdata` package failed. Those files were not needed.

Device-file placeholders from the sandbox (`.bashrc`, `scripts` and others) show as untracked files at the repository root. I did not create them and left them alone; they should not be committed.
