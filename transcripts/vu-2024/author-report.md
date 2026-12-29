The repeat attempt on `vu-2024` is finished: all 26 claims are tested and none is blocked. 16 are reproduced, 9 partially reproduced and 1 not reproduced. The entry passes `check` with 0 errors, all three notebooks ran, and the handover is written. Nothing was committed, pushed or verified by me.

I saw no earlier attempt's results.

Files:
- `entries/vu-2024/`
- `attempts/vu-2024-02.yaml`
- `questions/vu-2024.yaml`

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1c-isosbestic-control | reproduced | SD ratio 3.01, above 1 in 61 of 61 fibers |
| figs2d-correlation-distance | reproduced | r with distance -0.190 |
| figs2ef-no-bundle-crosstalk | reproduced | p = 0.77 |
| fig1d-chronic-reward-stability | partial | in band, but qualifying sessions end in week 8 |
| fig4-link-published-results | reproduced | r 0.996 and 0.993; significance agrees in 97.1% |
| fig4e-light-increases-widespread | reproduced | 240 of 280 fibers |
| fig4e-light-anterior-posterior-gradient | partial | increases smaller in the tail, but not rarer (p = 0.38) |
| fig4f-tone-tail-increase-anterior-decrease | reproduced | 10 of 10 largest in the tail; 103 decreases, 59 increases |
| fig4f-decreases-lateral-ventral | partial | ventral p = 0.0012, lateral p = 0.63 |
| figs4ac-patterns-consistent-across-mice | partial | light 4 of 7 mice, tone 7 of 7 |
| figs4eh-patterns-not-movement | partial | light r = 0.84, tone r = 0.24 |
| figs5-isosbestic-no-pattern | not reproduced | 415/470 nm ratios 0.55 and 0.72; the limit is 0.5 |
| fig5ab-response-latencies | partial | 187, 276 and 392 ms; the light latency is 15.5% low |
| fig5g-light-latency-gradient | reproduced | rho = -0.265 |
| fig5h-tone-latency-gradient | reproduced | rho = +0.236 |
| figs6cd-gradients-individual-mice | reproduced | 5 of 7 and 6 of 7 mice |
| fig6-inclusion-counts | partial | 22, 14 and 20; the paper has 24, 18 and 22 |
| fig6gh-release-decays-with-distance | reproduced | b = -1.06 per mm |
| fig6g-dorsal-spread | partial | difference +0.44, interval -0.09 to +1.00 |
| fig6-tdtomato-control-no-response | reproduced | 0 increases in 505 tests |
| figs7a-photoswitch-confined | reproduced | 3 of 3 sessions, no other fiber |
| figs1-no-tissue-damage | reproduced | inside the band at 41 of 41 depths |
| figs3-targeting-errors | reproduced, assumed | medians 0.15 to 0.42 mm |
| fig3-freely-moving-signals | partial, assumed | dopamine half holds; calcium half has no public data |
| fig7d-ventral-not-dorsal-jaw | reproduced | interaction p = 1e-06 |
| fig7ef-single-ventral-fiber | reproduced, seed sensitive | one mouse loses its fiber under 3 of 5 seeds |

- **`figs5`:** the data support the paper more than this outcome suggests. The 415 nm values are about the size random onsets give, and at most 1 of 96 fibers is significant per stimulus. The paper's own estimates give 0.50 and 0.66.
- **`fig5ab`:** the paper's code counts the onset frame as 33 ms. With that extra frame, all three latencies are within 1.1% of the printed values.

## 2. Dataset, assumptions and questions

**Dataset, major**
- DL18 has 44 tones. The paper used 14 of them, and the file does not say which.
- The behaviour of DL15 2021-09-21 ends before its imaging starts.
- Fewer fibers are flagged as included than the paper counts: 22 against 24 in Opto2, and 41 against 48 in the tdTomato mice.
- The recordings for Figures 3, 7 and S5A to D are not in the dandiset.

**Dataset, minor**
- DL15 has no session of 2021-10-16.
- Behaviour ends 14 to 22 frames early in six DL15 sessions.
- Event times in DL31 and DL32 follow the 415 nm frames only.
- The light source is described as alternating at 100 Hz, but frames are at 18 Hz per channel.

**Paper**
- The locomotion lag code does not shift the traces at negative lags. This changes no outcome.
- The Figure S1E density test cannot detect a reduction, because its band starts at 0. A stricter comparison gives 26% lower density below the tips (p = 0.027), with positions not matched.
- Figure 7D prints a ventral p of 0.0002; the deposited data and code give 2.8e-06.

**Assumptions**
- `figs3`: I took target positions from grid hole and fiber length, with holes 0.22 mm apart, and supplied a criterion.
- `fig3`: I took "reliably associated" to mean above the 95th percentile of random windows in every approach.

**Questions for the paper's authors**
1. What were the planned fiber positions, and can the `calib` files be shared?
2. How was the association with the approach to food judged, and over how many sessions and mice?
3. What boundary defines the tail of the striatum?
4. Which locations does Figure 6 count?
5. How were DL18's 14 tones chosen, and what were the other 30?

**Questions for a reader**
1. `fig1d`: should the criterion use the code's rule for larger sessions? The medians then stay in the band through week 12 and leave it in week 13 (1.39), so the outcome could change.
2. `figs2d` and `figs2ef`: is the session 2022-11-18? It gives the printed values, and the outcomes stay the same.
3. `figs3`: should its data be marked as elsewhere (Zenodo), with a criterion added?

## 3. Protocol points

1. Three claims have no criterion. I used the paper's own test for `figs1` and stated assumptions for `figs3` and `fig3`.
2. There is no rule for a claim with one untestable half (`fig3`). I used partially reproduced.
3. `figs3` counts as dandiset data, but the data it needs are on Zenodo. I tested it there and asked a reader.
4. The `fig1d` criterion says the files lack signals that this version has. I applied it as written and ran the code's rule as a variant.
5. The `figs5` threshold ignores the noise floor of a largest-point measure. I applied it and reported the floor.
6. "This holds" in `figs4eh` is ambiguous for the light. I required only the correlation there.
7. The flagged stimulated fiber and the largest artefact differ in 6 of 25 tdTomato sessions. I ran both, with the same outcome.
8. The claims file was written without the supplementary PDF, which is in the checkout. I used its legends.
9. The protocol does not say whether an outcome that changes with the seed can stand as reproduced. I kept the claim's own seed for `fig7ef` and set `seed_sensitive`.

## 4. Runtime and failures

- **Final run:** about 21 minutes (573, 312 and 382 s). Zenodo's speed varies, and the jaw notebook took 1538 s in an earlier run.
- **Fixed on the way:** the DANDI download address began refusing one type of request, so the loader now uses each file's public S3 address with retries. The first version of the record was invalid YAML.
- **Denied:** one read of a saved tool-output file was refused. I did not retry it, and it had no effect on the results.
