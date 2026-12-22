Steps 1 to 6 are done. The entry passes `tools/entry.py all`: the clean run took 18 min with 3.3 GB peak memory. The handover package is in `executed/lawlor-2018/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper's reach set, Methods widths) |
|---|---|---|
| code-reach-set-link (link I added) | reproduced | The 368 reaches rebuilt from the dataset are identical to the paper's own MM file in its code repo |
| units-after-exclusion | reproduced | 48 and 38 units |
| fig7-single-reach-corrections | reproduced | LNP+DTW fits better in 251 of 368 reaches; the example reaches show a shift, a stretch and a briefer response |
| fig8-warp-paths | not reproduced | Reach 28 has the least diagonal path of the four, not the most; with the code's widths all three tests pass |
| fig9-basic-sig-neurons | partially reproduced | 24–25 of 48 and 23 of 38 significant (paper 28 and 28) |
| tab1-basic-time-warp-median | partially reproduced | 0.0057 and 0.0078 (paper 0.0052 and 0.0060) |
| tab1-shuffle-control | partially reproduced | All medians negative; MM −0.0084 (paper −0.0099); counts 1 and 0 as in the paper |
| tab1-comprehensive-time-warp | partially reproduced | 0.0046 and 0.0052 (paper 0.0041 and 0.0047); 24 and 23 significant (paper 23 and 20) |
| tab1-spike-history | partially reproduced | Medians 0.0130 and 0.0137 match; MT count 31 (paper 36) |
| tab1-directional-tuning | partially reproduced (assumed) | 0.0105 and 0.0114 (paper 0.0086 and 0.013); counts 32 and 29 within tolerance |
| tab1-effect-ordering | reproduced (assumed) | Holds with the code's untuned model |
| prior-selection | reproduced | Uniform prior is best by summed log likelihood |
| lambda-insensitivity | not reproduced | Median pseudo-R2 halves at λ = 0.5 |
| figs3-gain | reproduced | MT mean 1.000, s.d. 0.093 (MM s.d. 0.103 is outside tolerance) |
| figs4-speed-threshold | reproduced | |
| figs5-bin-duration | reproduced | Raw files rebinned with a port of `clean_data.m`, which rebuilds the processed file exactly |
| figs6-convergence | partially reproduced | Stops at iteration 7; training log likelihood dips once, by 1.5e-6 |
| 4 simulation claims (Figs S1, S2) | blocked, not_runnable | Simulated data not deposited; Matlab code; about 3 h of fits estimated |

Every claim was also run on reach set (i), the Methods' exclusions read literally. That set keeps only 81 of 496 MM reaches and the main results do not hold on it.

## 2. Dataset, assumptions and questions

**Dataset:**
- The MD5 matches `checksums.md5`, and counts, columns, units and the clock between spikes, kinematics and trial table all check out.
- Findings:
  - MM holds 94 PMd units where the paper says 95. The paper's own data file also has 94, so I recorded this against the paper.
  - Crosstalk duplicate units are not mentioned in the description (MT_S1 units 19–22 share most of their spikes). Rated minor, because the deposit ships a script that removes them.
  - `reach_st` holds the cue time, not the reach start.
  - The raw files have fields the description doesn't list.

**Assumptions:**
- For directional tuning, the untuned model is the code's model_num 10, which also drops velocity and acceleration. With only the 40 direction-tuned columns dropped, the effect is 0.0016 instead of 0.0105.
- For reach set (i), I chose the span over which speed peaks are counted (onset until speed next falls to the threshold); the paper gives none.

**Questions for the paper's authors** (recorded as a methods_unavailable finding):
- Which untuned model produced Table 1's directional tuning effect?
- How is a "speed peak" defined for the multiple-peak exclusion?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. The archive notes assume zip files, but pmd-1 is a single tar.gz. I streamed it with `tarfile` in stream mode, hashing it as it was read; this means reading all 385 MB on every run (about 20 s).
2. A link claim for using the paper's code-repo data file purely to confirm reach numbering isn't clearly covered. I added it as `kind: link`, `data: with_inputs`, and added it to `depends_on` of the Fig 7 and Fig 8 claims.
3. Many criteria define only "reproduced". Where the effect was present but values were outside tolerance (fig9, spike history, figs6), I used `partially_reproduced` from the protocol's general definition and said so in the notes.
4. The criterion names model_num 10 but describes a different model. I treated this as two readings plus an assumption, not a question to a reader, because it is about the code, not the paper.
5. Running five seeds on every variant would have been slow, so I ran five seeds on the main readings and only the claim seed on the code-width variants.
6. For `data: elsewhere` data that exist nowhere, the protocol forbids `data_missing`. I used `not_runnable`.
7. The severity table lists "a spike train that holds another unit's spikes" as critical, which conflicts with the deposit shipping the removal script. I rated it minor.
8. The claims header says the code doesn't implement the reach exclusions, but the dataset's own `visualize_data.m` does. I ran both reach sets and recorded this as a deviation, not a question, since it isn't a misreading of the paper.

## 4. Runtime and failures

- The notebook takes 18 min. The session ran 22:28–23:43 UTC.
- `jupyter nbconvert` wasn't installed in my development environment, so I ran smoke tests with nbclient instead.
- 12 of 37,430 GLM fits warned of slow convergence.
- Nothing else failed.
