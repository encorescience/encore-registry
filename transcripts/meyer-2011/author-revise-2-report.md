The round-2 revision of `meyer-2011-01` is finished. The final `entry.py all` run passed with 0 errors, and nothing is committed.

## Outcomes
- **No outcome changed, and none is proposed for change.** The verifier agreed with all 52: 17 reproduced, 11 partially reproduced, 1 not reproduced and 23 blocked.
- **Earlier numbers:** every number from the version the verifier reviewed came out the same in the re-run.

## Corrected
- **`measured` values:** four outcomes gave the main reading's values, which do not meet the criterion. They now give the adopted reading's:

| Claim | Was | Now |
|---|---|---|
| `fig3a-delay-incidence-pre` | 47.0, 43.6 | 33.1, 24.7 |
| `delay-spatial-si-pre` | 0.524, 0.492 | 0.506, 0.456 |
| `shape-si-pre-spatially-selective` | 32.7 | 53.9 |
| `shape-si-pre-fovea` | 14.6 | 18.2 |

- **`delay-spatial-si-pre`:** I recorded the first matching combination, as the protocol asks, and not the verifier's example (0.491, 0.431). The notes give both. The adopted reading named in the deviation changed to match.
- **`shape-si-pre-spatially-selective`:** the record now says the outcome depends on Student's test.
- **Weakest outcomes:** the summary and README now list all nine reproduced outcomes that fail under the main reading, in the right order.
- **`shape-incidence-no-difference-pre`:** the conclusion now says the disagreement comes "at least in part" from which neurons count as responsive.
- **Other wording:** I also corrected the sentences the verifier quoted on Figure 9, delay shape selectivity, behavioural performance and session SCR001. The README now names the two claims that would fail with the authors' own neuron lists.
- **Finding 4 (duplicate units):** raised from major to `critical`, as the verifier rated it. All 186 pairs match in every trial that could be compared. The verifier reviewed it as major, so its answer is recorded as `agrees: false`, and the site will not present it as a checked critical finding.

## Added outputs
- The SCR001 neuron missing from the table.
- How exact the duplicate files are.
- The p value the verifier calculated (0.028).
- The authors' lists under every combination for `delay-shape-incidence-post`.
- The ranking of reading-dependent outcomes.
- The tests behind the 18 significant combinations of `shape-si-pre-spatially-selective`.

## Not done
- **No `questions/meyer-2011.yaml`:** the verifier found no place where the claims file misreads the paper.
- **Conjunction set layout:** still unproved, because the dataset does not label those sets. The two claims that need it stay blocked.
