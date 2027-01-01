# Reproduction of Reteig et al. (2022) on OPENNEURO:ds001810, snapshot 1.1.0

Steps 1 to 6 are done. 26 of the 27 claims are reproduced, one is partially reproduced and none is blocked. The entry passes its check with 0 errors, ran from a clean environment, and the handover package is built. I committed nothing and did not verify my own work.

## 1. Outcomes

| Claim | Data | Outcome | Main numbers (paper in brackets) |
|---|---|---|---|
| trial-counts | dataset | reproduced | 129.6 and 65.0 (130 and 65) |
| table1-t2-accuracy | dataset | reproduced | 24 of 24 means, largest difference 0.0022 |
| t2-lag-effect | dataset | reproduced | F = 432.55 (432.11) |
| t2-no-group-tdcs-effect | dataset | reproduced | p = .084 (.076) |
| t2-four-way-interaction | dataset | reproduced | p = .0024 (.002) |
| t2-learning-across-sessions | dataset | reproduced, baseline reading only | p = .020 (.021) |
| t2-learning-stronger-anodal-first | dataset | reproduced | 3 of 4 readings fit |
| t2-session-order-by-stimulation | dataset | reproduced | p = .023 (.024) |
| t1-mean-accuracy | dataset | reproduced | 81.9% (82%) |
| t1-lag-effect | dataset | reproduced | F = 28.62 (29.23) |
| t1-block-effect | dataset | reproduced | p = .003 (.003) |
| t1-decrease-across-sessions | dataset | reproduced | p = .002 (.002) |
| t1-no-group-tdcs-effect | dataset | reproduced | p = .776 and .724 (.777 and .718) |
| t1-order-block-stimulation | dataset | reproduced | p = .0002 (< .001) |
| fig4-no-correlation-tdcs | dataset | reproduced | r = .07, p = .661 (.02, .899) |
| fig4-no-correlation-post | dataset | reproduced | r = .09, p = .582 (.08, .616) |
| no-signal-inconsistent | dataset | reproduced | CI -.25 to .38 (-.30 to .33) |
| equivalence-inferiority | dataset | reproduced | p = .019 (.038) |
| prediction-interval | with inputs | reproduced | -.82 to -.05 (same) |
| **replication-bayes-factor** | with inputs | **partially reproduced** | 13.6 (9.66) |
| meta-analysis | with inputs | reproduced | r = -.18, p = .148 (-.20, .094) |
| pooled-correlation | with inputs | reproduced | r = -.16 (-.18) |
| pooled-lag3-comparable | with inputs | reproduced, both-lags reading only | 0.654 and 0.637 (0.65 and 0.64) |
| fig5-larger-spread-study1 | with inputs | reproduced | larger in both sessions |
| overall-not-replicated | with inputs | reproduced | 6 of 6 decisions hold |
| study1-negative-correlation | elsewhere (OSF) | reproduced | r = -.45, p = .009 (same) |
| s1-side-effects | elsewhere (OSF) | reproduced | 35 and 38 (same) |

**Why the Bayes factor differs:** 0.6% of trials have no answer code in the event files. That moves the study 2 correlation from .02 to .07, and the Bayes factor changes quickly with it. With the authors' own task logs, the same code gives 9.81.

## 2. The dataset, assumptions and questions

The event codes are right: no trial with both answer codes disagrees with the authors' logs in any of the 240 blocks. The paper's exclusion rule, applied to the codes, keeps its 40 participants.

**Problems in the data (all rated minor):**
- 311 of 51,144 letter streams lack an answer code, 200 of them the last in their block.
- The sub-39 anodal baseline recording starts late and misses the first 37 trials. The sub-23 cathodal tDCS event file lacks two logged trials.
- The sub-07 cathodal post block has no BIDS files. I read it from its source BDF file.
- Two acquisition times are wrong (sub-04 and sub-22). The others are near the end of the recording, not its start.
- The seven participants outside the paper's sample are not marked, and S14 is absent. sub-03 has both visits but is not in the sample.
- The dataset does not name its paper.

**Problems in the paper:**
- The accuracies given "at lag 3" for the two studies are means over both lags.
- The decline at lag 8 across sessions holds only in the baseline block, and is 0.003 there.
- The text gives sample sizes of 34 and 40, while the code uses 33 and 39.

No outcome rests on an assumption. I have no questions for the paper's authors or for a reader.

**For the registry:** the paper should also be listed on OSF Y6HSF, where the authors deposited its behavioural data. OSF is an archive the registry reads.

## 3. Points where the protocol was unclear or missing something

1. **Authors' second deposit:** step 1.4 calls it "one of the paper's datasets, not outside data", but also says to list it under `inputs`. I listed it there and let no study 2 outcome rest on the OSF logs.
2. **Link claims:** it does not say whether a trial-by-trial check against outside logs needs one. No claim depends on the match, so I made it a data check.
3. **Severity:** a small loss of trials fits both "trials missing" (major) and "small difference in counts" (minor). I chose minor and stated the effect on the correlation.
4. **`measured` with several readings:** the rule says to record the first reading listed when several match. For pooled-lag3-comparable only the second matches, so I recorded that one and said so in the notes.
5. **Rate-limited sources:** there is no guidance on these. The OSF loader waits and retries for up to 12 minutes, then fills any missing blocks from the event codes and reports them. None were missing in the final run.

## 4. Runtime and failures

- **Runtime:** the notebook took 393 s in the final run, about 360 s of it waiting on OSF. The whole attempt took about 45 minutes.
- **Failure, fixed:** the first full notebook run failed on OSF's request limit (HTTP 429), which led to the slower loader.
- **Remaining risk:** a verifier's re-run depends on OSF for the two required files (study 1 and the questionnaire).

The new files are `entries/reteig-2022/` and `attempts/reteig-2022-01.yaml`. `git status` also lists `scripts` and several dotfiles that I did not create. They look like sandbox placeholders and should not be committed.
