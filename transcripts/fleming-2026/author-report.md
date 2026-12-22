All 25 claims were tested and all 25 reproduced. Three outcomes depend on the random seed and one rests on an assumption. The entry passes `entry.py all` (one real run, 36.9 min), and the handover is built in `executed/fleming-2026/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample-exclusions | reproduced (48 kept; 4 attention, 4 CGM) |
| table1-demographics | reproduced |
| model-fit-diagnostics | reproduced, depends on the seed (1-learning-rate model's split-Rhat is 1.118 under one of five seeds) |
| figs2-model-comparison | reproduced (difference over its standard error = 16.19) |
| figs3-parameter-recovery | reproduced (r = 0.948, 0.969, 0.841), depends on the seed (reward learning rate r is 0.82 under two of five seeds) |
| fig2c-iauc-age-primary, fig2c-iauc-age-combined | reproduced |
| fig2d-fasting-age, iauc-adiposity-none, fig2e-fasting-adiposity | reproduced (these and fig2c-combined also use OSF:rcusg) |
| tables2-fasting-iauc-correlation | reproduced (r = 0.154, p = 0.297) |
| fig3-reward-lr-iauc, loss-lr-iauc, sensitivity-iauc-none, fasting-lr-correlations | reproduced (r = 0.319, 0.233, −0.032; fasting 0.311 and 0.305) |
| accuracy-iauc-none | reproduced |
| winstay-iauc | reproduced, resting on an assumption (code's definition of a win) |
| fig4ab-reward-lr-phq9, reward-lr-shaps-aes, fig4cd-iauc-phq9 | reproduced |
| iauc-other-symptoms-none | reproduced, depends on the seed (AES 66% HDI lies above 0 under four of five seeds) |
| affect-decline, affect-engagement-reward-lr | reproduced (the interaction's HDI lower bound is −0.001 under one of five seeds) |
| figs4a-training-learning, figs4bc-test-phase | reproduced (F, t and d match exactly) |

## 2. Dataset, assumptions, questions

- **What is there:** `Data and code.zip` (version 1, SHA-256 checked) holds raw data for all 56 participants, a key marking the 8 exclusions, and the authors' R and Stan code. I pinned version 1 because it is the only version.
- **Findings about the data (all minor):**
  - There is no column codebook. The task files' `correct` column records whether a trial was rewarded, not whether the better symbol was chosen.
  - The CGM export holds 15-minute historic readings plus irregular scans, not the 2-minute readings the Introduction describes, and the drink time is not recorded.
  - `data/processed` is empty, so the code does not run as deposited.
- **Findings about the paper:**
  - The code's 2 h glucose window actually runs to about 2.2 h. Table S2's r = 0.15 is matched only with the code's window.
  - The code's adiposity model is age + height × weight, not "weight controlling for height".
  - The printed primary adiposity interval (0.01 to 0.04) has probably lost a minus sign; the data give −0.010 to 0.041.
- **Method details taken from the authors' code** (the Methods leave them open):
  - initial Q values;
  - the end of the glucose window;
  - the affect models' trial index and random effects;
  - questionnaire scoring;
  - how training blocks are formed.
- **Assumptions:**
  - Win-stay uses the code's definition (a win is a correct choice). Under the claims file's readings (a win is a rewarded trial), P(r > 0) is 0.95, which would make the claim only partially reproduced.
  - The 52 OSF:rcusg participants are those with an OGTT date who are not excluded in that study's key, which gives the paper's n = 52.
  - One rcusg height was entered as 1.7, so I read it in metres.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings): which win-stay definition was used; and how the parameter recovery, the fasting glucose analyses, the rcusg selection and the LOO "standardised units" were done, since none of these is in the deposited code.
- **Questions to a reader:** none.

## 3. Protocol points

1. The protocol has no rule for a method detail the code settles when the claims file lists other readings, as with win-stay. I took the code's reading as an assumption, showed the claims file's readings, and recorded a question for the authors.
2. Stan and rstanarm (R) cannot be locked in a Python entry. I replaced them with NumPyro and a Gibbs sampler that use the same likelihoods and priors, and recorded this as a deviation. The code's stan_lm R2 prior is not reproduced.
3. The five-seed rule is awkward when one model fit feeds many claims. I fitted the model five times under model-fit-diagnostics' seed plus 0 to 4000, and every claim that uses the parameters reports its range over those five fits.
4. The OSF instructions say to read a file at its version, but the time pinned in the record is the project's `date_modified`. I pinned the file versions and their SHA-256s in the notebook header and recorded the project time as `version`.

## 4. Runtime and failures

- The notebook takes about 37 minutes, mostly the Bayesian mixed models of the affect ratings; peak memory was 3 GB.
- My first development run died after 49 minutes: about 190 separately compiled NUTS regressions used too much memory. I replaced them with a Gibbs sampler and split the LOO computation into blocks, after which the full run passed. That run is the source of the earlier numbers; the final real run under `entry.py all` gave identical results.
- An `entries/fleming-2026/.claude/` folder (holding `.cc-writes`) was created by the harness, not by me. I left it in place; it should not be committed.
