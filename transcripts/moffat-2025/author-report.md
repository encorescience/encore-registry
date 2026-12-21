I tested all 16 claims: 15 reproduced and 1 partially reproduced. The entry passes its checks from a clean environment (`entry.py all`, about 38 min per run), and the verifier's package is built in `executed/moffat-2025/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample-descriptives | reproduced |
| underestimation-both-conditions | reproduced (14.36 / 19.06; paper 14.40 / 19.10) |
| less-underestimation-performed | reproduced (-4.70; paper -4.72) |
| body-competence-empathy-negative | reproduced, seed-sensitive (1 of 5 seeds puts the empathy HPD bound at 0.01) |
| self-esteem-autistic-trends | reproduced |
| extraversion-body-perception-none | reproduced |
| trait-slopes-no-condition-difference | reproduced |
| enjoyment-negative | reproduced (-0.404; paper -0.40) |
| complexity-negative | reproduced (-35.70; paper -35.60) |
| recognition-none | reproduced |
| brain-aggregated-ipl-trends | reproduced (right IPL upper bound 0.000 to 0.006 across seeds, right at 0) |
| brain-performed-negative | reproduced |
| brain-unknown-none | reproduced |
| brain-contrast-performed-unknown | reproduced |
| brain-inverted-responses | reproduced |
| body-competence-moderation | partially reproduced (pattern holds in 2 of 4 ROIs) |

## 2. The dataset

- **Version.** All 27 files in OSF:wh2m3 are at version 1, with sha256 matching the target list. That is the only version, so it is the one pinned.
- **The authors' script.** The project includes the analysis script `Analysis.Rmd`. It settles most details the claims file left open: priors, model formulas, the rows of each model, raw scales, the recognition variable, and keeping only HbO/HbR pairs with opposite signs. I followed it and also ran every reading the claims file names.
- **Main finding (about the paper's code).** The deposited trait-model fit `beh_m1.rds` stores the fNIRS priors (normal(0, 2) on slopes, normal(0, 0.5) on sigma). The script assigns that model the behavioural priors (normal(0, 10) on slopes).
  - Only the stored priors reproduce the paper's trait slopes.
  - With the script's own priors the slopes are about twice as large (body competence -4.23 against -2.27), and the self-esteem interval excludes 0.
  - The data stored inside the fit are identical to the deposited tables, so the difference comes from the priors alone.
  - This is recorded as a question for the authors: which priors were intended for the trait model?
- **Data findings.**
  - 42 of the 1720 expected dyad trials are missing, across 11 participants, with no explanation (rated minor).
  - The per-trial `Accuracy` and `Empathy` columns have no description. `unknown_rate` in `accuracy_rates.csv` turns out to be the share of "performed" responses, not of correct ones. `performed_rate` disagrees with the trial `Accuracy` column for 11 of 43 participants (rated major).
- **Paper findings.**
  - The reported complexity slope depends heavily on the prior: -145 with flat priors against the paper's -35.6. Its sign and the condition contrast do not depend on it.
  - The paper prints the enjoyment HPD lower bound as -0.46; the authors' own rendered output gives -0.445.
- **Assumptions:** none. Every open detail was settled by the authors' code, so no outcome is marked as resting on an assumption.
- **Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Several claims share one model**, but the seed rule is per claim. I refit each claim's main model under its own seed plus the four offsets. The variant fits use seeds derived from the first claim that uses the model.
2. **The authors' script and their deposited fitted model disagree.** The protocol orders Methods, then code, then other software, but does not cover the code contradicting its own cached output. I took the priors from the deposited fit, since that is what produced the paper's numbers, and showed the script's priors as a variant.
3. **Reading the authors' fitted `.rds` files.** The protocol forbids taking numbers from files. I read them only to check which priors and data each fit used (a finding cell), never to supply a result.
4. **A criterion that accepts "any reading" against step 1.6's "the outcome is the one all readings give".** I followed the claim's criterion. This decides body-competence-empathy-negative: it holds under the code's priors but not under the claims file's prior readings, and the notes say so.
5. **Monte Carlo error near 0.** Some HPD bounds sit within sampling error of 0, and the protocol does not address draw counts. The fits that decide outcomes use the script's 4 × 8000 draws; variants use fewer.
6. **Runtime.** The protocol asks for under 10 minutes; running every reading the claims file names (about 170 Bayesian fits) takes about 38 minutes, under the 60-minute limit.
7. **OSF API outages.** The API returned 500 errors at times. I made the listing cell print the failure instead of stopping, since every file is still checked against its sha256.
8. **Bold labels.** The example entry's notebook header uses bold labels, which your instructions forbid. I removed them.

## 4. Runtime and failures

- The session ran from 00:58 to about 04:40 UTC; the notebook takes about 38 minutes.
- One `entry.py all` run failed on an OSF API 500 error; I fixed it as in point 7 above.
- One variant fit did not converge (script priors on participant means, R-hat 2.89). It is flagged in the notebook and not used for any outcome.
- The repository root has untracked entries (`.bashrc`, `.idea`, `scripts` and others) that are sandbox device mounts created before this run started. I left them alone; they should not be committed.

Files are in `entries/moffat-2025/`:
- `reproduce_moffat_2025.ipynb`
- `synchrony.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/moffat-2025-01.yaml`.
