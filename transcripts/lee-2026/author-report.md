The reproduction attempt on Lee et al. 2026 is finished and handed over: 23 of 29 claims reproduced, 5 partially, 1 not, none blocked. All four notebooks ran in the locked environment, `check` gives 0 errors, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Result |
|---|---|---|
| recorded-neurons | reproduced | 1262 V1 and 429 CA1 units |
| figs1b-dark-active-fraction | reproduced | 73.4% |
| fig1b-visual-example | reproduced | all conditions met |
| figs1c-tuning-stability | reproduced | 0.58 in V1, 0.68 in CA1 (first of four readings) |
| fig1c-path-invariant-examples | reproduced | both cells |
| fig1d-same-turn-sequences | reproduced | 800 units |
| fig1e-beyond-motor | reproduced, seed sensitive | 98.3%, median 0.077 bits/spike |
| fig1f-beyond-allocentric-place | reproduced | 92.7%, median 0.050 |
| fig1f-beyond-distance | reproduced | 94.8%, median 0.033 |
| fig1g-cross-path-decoding | reproduced | 0.052, 0.223, 0.119 |
| fig2a-gain-examples | reproduced | 7 of 8 cells |
| fig2b-tuning-location-preserved | reproduced | median 0.460 |
| fig2c-pii-correlated | reproduced | R squared 0.368 |
| fig2c-pii-lower-in-light | reproduced | 88.1% of neurons |
| figs4a-cross-path-worse-in-light | **partially** | right direction in every rat, but p = 0.006 in L19 (bound 1e-4) |
| figs4a-place-decoding-better-in-light | reproduced | p = 1e-5 in every rat |
| figs4b-dimensionality-higher-in-light | reproduced | 4 of 4 rats |
| figs5b-motor-similar | reproduced, assumed | median correlations 0.48 to 0.99 |
| fig3c-multiplicative-vs-independent | **partially** | 74.2% fits, median 0.082 is above tolerance |
| fig3c-multiplicative-vs-additive | **partially**, seed sensitive | 91.9% fits, median 1.21 against 0.90 |
| figs6ab-consistent-across-animals | **partially** | 31 of 32 combinations |
| figs6c-three-way | reproduced, seed sensitive | 56%, 25%, 19% of neuron and path pairs |
| figs7ab-ripple-modulation | reproduced | 0.400 in CA1, -0.007 in V1 |
| fig4a-distinct-coactive-subsets | reproduced, assumed | pattern present, but absent in a split-half check |
| fig4d-ca1-predicts-v1 | reproduced | 54.4% of 992 units |
| figs7c-vector-beats-mean | reproduced | p = 1e-5 |
| fig4e-dark-active-enriched | **not reproduced** | 87.6% fits, but no enrichment (p = 0.28) |
| fig4e-dark-active-better-predicted | **partially**, seed sensitive | p = 0.017 (bound 0.01) |
| fig4f-predictable-more-path-invariant | reproduced | p = 0.0004 |

## 2. Findings, assumptions and questions

**Dataset**
- **Critical:** L14 units 0 and 144 are one neuron deposited twice, and L12 units 131 and 142 share 72 to 80% of their spikes.
- **Major:**
  - Fifteen more unit pairs share over 30% of the smaller unit's spikes.
  - L12's session file does not say which run epoch was light, swapped or dark.
  - Seven epochs have no position, including L15's first dark epoch.
- **Minor:**
  - L12's dark video runs at 30 frames/s, not 15, and run epochs last 20 to 28.5 min, not 25.
  - The dandiset does not link the paper as a related resource.

**Paper and code**
- The stated mean of 316.5 V1 units does not fit the paper's own total of 1262, which gives 315.5.
- The code differs from the Methods or text in three places:
  - the Figure 3 gain
  - the units used for light decoding in S4A
  - what S6C counts
- The comparison groups of Figures 4E and 4F include 270 units that were never entered in the ripple model, and the paper does not say so.

**Assumptions**
- S5B: "similar" means a median correlation of at least 0.5.
- 4A: the groups drawn in the panel are the measure of "distinct subsets".

**Questions for the authors**
- What is the denominator of the S1C fractions?
- How were the ridge and solver settled for Figure 3?
- What measure supports "similar" in S5B?
- What measure supports "distinct subsets" in 4A?

**Question for a reader** (`questions/lee-2026.yaml`): should fig4e-dark-active-enriched compare with all V1 units, as the code does? With that group p is 1e-5 and the claim would be reproduced.

## 3. Protocol points

1. **Shared fits:** the protocol gives no seed rule when several claims use one fit. I used the first claim's seeds and recorded it.
2. **Several notebooks:** it does not say where the summary goes. The full table is in the last notebook, and the required sentence is in all four.
3. **Partly overlapping units:** the severity table covers only a unit deposited as two. I rated the two strongest pairs critical and the rest major.
4. **Files that differ from the paper's stated rates:** no finding kind fits, so I used `other`, about the data.
5. **Incomplete criteria:** some leave gaps between outcomes, such as one number fitting and the other not. I followed the wording and explained it in the notes.
6. **Authors' deposited results:** using them is not covered. I used them only as cross-checks, never to decide an outcome.
7. **`assumed`:** it is unclear whether this applies when the claims file makes the assumption. I set it.
8. **Reruns:** any edit to the entry forces every notebook to run again, even after a failure in one. I reran all four.

## 4. Runtime and failures

- **Runtime:** the final run took 49 min (10, 19, 15 and 5 min per notebook). `entry.yaml` still has my estimates of 22 and 16 min for notebooks 2 and 3, because changing it would force another full run.
- **Failure:** in the first full run, notebook 1 stopped when the DANDI API sent a reply that was not JSON. I added retries, tested them against simulated failures, and the second run passed.
- **Repeatability:** all tagged outputs of the final run match my earlier exploratory runs.
- **Before committing:** `git status` lists empty sandbox placeholders in the repository root (such as `scripts`, `.bashrc` and `.mcp.json`). Stage only `entries/lee-2026/`, `attempts/lee-2026-01.yaml` and `questions/lee-2026.yaml`.
