I wrote `claims/widge-2019.yaml` with 37 claims, and nothing is committed. All 37 quotes pass the checker, and the file fits the schema. The checker still exits non-zero because 0.86, 0.51 and 0.88 are printed only inside Figure 5a and 5b. I confirmed them there, and the file's opening comment says so.

## Text read
- **Paper:** the version of record from Europe PMC (PMC6449385), with main text, Methods, legends and Table 1.
- **Supplement:** the one Supplementary Information PDF (Figures 1 to 7, Table 1).
- **Main figures:** `paper/` has no main-text PDF, so I downloaded the figure files from the same Europe PMC record.
- **Code:** the authors' GitHub repository `EMOTE-afMSIT` at commit `16347125`.
- **Not opened:** the dataset and the peer review file.

## Counts
| Claims | Quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 37 | 37 | 20 | 37 | 15 |

## Details the paper leaves open, with the readings named
- **224 ms and 34 ms response time effects:** the model coefficient, or the difference in raw means.
- **72 ms valence effect:** the coefficient over four rating steps, or the observed means.
- **Error rate:** wrong answers only, or wrong plus missed.
- **EEfRT (second task):**
  - The 66.1 ms median difference is either pooled or per subject.
  - The per-subject plot uses either medians or means.
- **Theta above baseline:** all trials together, or each DBS state separately.
- **79.93% and 87.73% cluster shares:** summed cluster mass, as the text says, or mean share of cluster duration, as the code does.
- **"Unchanged" resting theta per subject:** a per-subject test, or by eye.
- **"Around the response" for alpha and beta:** the span seen in the figure, or within 200 ms.
- **Brain region SFG:** the supplement gives it the same parcels as pMFG 1, and the code does not define it.

**Set by the registry, not the paper:**
- "Nearly the entire" decision period is judged at 90% coverage.
- Cluster start and end times get a 50 ms tolerance, the shortest cluster the paper keeps.

## Points for the second reader
- **Sign error:** the supplement prints a cluster at Fz as "-614 to 295 ms", but its figure shows it ending near -295 ms. I used -295.
- **Resting-state p = 0.072:** this matches a one-sided test; two-sided it is about 0.14.
- **Error-rate p = 0.48:** the test is not described. A one-sided exact binomial test on 35 and 34 errors out of 2016 trials gives this value.
- **Theta and depression score (r = 0.76):** the sign means a larger theta increase went with less improvement. The Discussion says this, but the Results wording suggests the opposite.
- **Methods and code differ:** they disagree on power normalisation and on the response time model's link function. The Methods are the main result and the code is a variant.

## Missing from the paper
- Hypomania history per subject is not listed; the paper takes it from its reference 28.
- No deposit is named for the epilepsy control data.
- The repository lacks the code for the main response time model and the error-rate test.
