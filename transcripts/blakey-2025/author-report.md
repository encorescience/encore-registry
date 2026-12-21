I tested 21 of the 22 claims: 20 reproduced and 1 was partially reproduced. The inter-rater reliability claim is blocked because the data aren't in the project. The entry passes `tools/entry.py check`, ran cleanly from a fresh environment (18.4 min) and the handover is built. Nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| sample-inclusion, follow-full-null, follow-no-informant-effect, follow-species-action-interaction, follow-decline-per-species, follow-decline-species-contrasts, follow-dogs-pigs-level, follow-sound-chance | reproduced |
| first-follow-full-null, first-follow-no-informant-effect, first-follow-action-decline, first-follow-species | reproduced |
| latency-full-null, latency-peeking, peeking-counts, first-latency-full-null, first-latency-no-informant-effect | reproduced |
| transfer-no-preference, transfer-reliable-rate | reproduced |
| sample-demographics | reproduced; dog and pig ages are not in the data, so they could not be tested |
| first-latency-species | partially reproduced: estimates and F are within tolerance, but children against pigs gives p = 0.040, where the criterion needs p ≥ 0.05 (paper 0.052) |
| coding-reliability | blocked, `data_missing` |

**(2) Dataset, assumptions and questions**
- **Why I wrote my own model fitting:** R can't go in the locked environment, so `mixed.py` reimplements, in JAX, the lme4, lmerTest and Kenward-Roger calculations the paper's script uses.
  - The data are rebuilt from the trial table, because the script starts from objects saved in its R workspace (`.RData`), which Python can't parse.
  - Ten of the 14 model log-likelihoods the script prints match within 0.01.
- **latency-full-null:**
  - My refit of the null model reaches a higher likelihood than the script's lme4 fit, which stopped short of the maximum.
  - So χ² is 17.50 (p = 0.094) against the paper's 19.48. That is just outside the tolerance, but the criterion decides on p, so the outcome stands.
  - Of the two readings of which trials count, the trials-with-a-choice one is the script's: its full-model likelihood matches exactly. The other reading would give p = 0.037.
- **first-latency-species:** my Kenward-Roger standard errors are 4–6% below the paper's. The p = 0.040 may come from my implementation and not the data.
- **Data findings, all minor:**
  - Dog and pig ages are empty.
  - The second raters' codings are not deposited.
  - 4 of 284 first Unreliable trials were not misleading, though the paper says all were; one trial is mislabelled "misleading".
  - The Begging-approach columns have trailing spaces ("Left ").
  - Two latencies are near zero (0.001 s and 0.005 s).
  - The data dictionary doesn't say that "Reliable A" is the Demonstrator.
- **Paper findings:**
  - The script's row-count comments (548/549) are out of date; 561 trials reproduce its likelihoods exactly.
  - The script's latency null model didn't converge to its maximum.
  - The Results print an F value as a χ².
- **Assumptions, questions for authors, questions to a reader:** none.

**(3) Protocol gaps**
1. The protocol assumes the paper's software can run. R/lme4 can't be installed here, and reimplementing it isn't covered. I wrote my own implementation, said so in deviations, and checked it against the script's printed log-likelihoods.
2. Fitting mixed models from several fixed starting points instead of random ones isn't addressed by the seed rules. With no random draws, I set no seeds.
3. Nothing says how to treat an expected value that is off because the paper's own fit didn't converge. I followed the criterion's p-value and explained the χ² in the notes.
4. There is no rule for reading model data the deposited code builds only in a binary R workspace. I rebuilt the data from the CSV and validated it against the code's printed likelihoods.
5. The OSF API returned intermittent 500 errors, which the file-reading guidance doesn't anticipate. I added retries.

**(4) Runtime and failures**
- The notebook takes about 18.4 min, over the 10-minute aim but within the 60-minute limit.
- Two things failed and were not used: parsing the R workspace in Python (`rdata` and `pyreadr` both failed), and the script's lmerTest Type III F tests for terms inside interactions, which I did not implement.

The record is `attempts/blakey-2025-01.yaml`; the entry is in `entries/blakey-2025/`.
