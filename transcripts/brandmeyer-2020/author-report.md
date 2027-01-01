The attempt is complete: 13 of the 23 claims are tested and 10 are blocked. The entry passes its checks, runs clean, and the handover package is built. Nothing is committed.

## 1. Outcomes

NF is the neurofeedback group.

| Claim | Outcome | Main result |
|---|---|---|
| `fig7-nback-rt-group-session-interaction` | not reproduced (assumed) | p = 0.119; direction as in the paper |
| `fig7-nback-rt-means` | partially reproduced | 3 of 4 means within tolerance, all 4 signs match |
| `nback-2back-rt-group-difference` | not reproduced (assumed) | interaction p = 0.056; groups after training p = 0.37 |
| `table1-nback-correct-condition` | reproduced | F = 105.2 (paper 127.36) |
| `table1-nback-correct-session` | reproduced | p = 0.030 |
| `table1-nback-correct-response-type` | reproduced | both effects p < 0.0001 |
| `table1-nback-correct-no-group-effect` | reproduced | smallest p = 0.066 |
| `sart-no-behavioural-change` | reproduced | smallest p = 0.090 |
| `localglobal-no-behavioural-change` | not reproduced | count interaction p = 0.0006, caused by missing trials; reaction time by session p = 0.0033 |
| `fig8-nf-gamma-increase-2back` | not reproduced | gamma falls, at 31 of 64 electrodes |
| `fig8-sham-gamma-no-change-2back` | reproduced | no electrode significant |
| `gamma-no-group-interaction-2back` | reproduced | smallest corrected p = 0.071, close to the threshold |
| `sart-localglobal-eeg-no-change` | reproduced (assumed) | no electrode significant |
| 9 training claims and `strategy-self-report` | blocked, `data_missing` | not in the dataset |

No outcome changed across the five seeds.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Critical:** two 2-back recordings from before training are filed under the wrong person. Sub-007's is sub-006's, and sub-012's is sub-009's. Checksums, signals and source-file dates show it. I left both out and also ran the affected tests with them in. With them in, `gamma-no-group-interaction-2back` would fail and `table1-nback-correct-no-group-effect` would be only partial.
- **Major:**
  - The training recordings are absent.
  - Ten recordings have missing or extra trials.
  - The "miss" label is also on 1,909 letters that were not targets.
- **Minor:**
  - Reaction-time units are wrong for two tasks.
  - The README says the signals were filtered, but they are raw.
  - The task settings differ from the paper's.
  - The authors' cleaning lists are not described.

**Assumptions**
- The reaction-time model uses one mean per participant, condition and session. Single trials give p < 0.0001.
- Responses after 1500 ms are not counted. Without that limit, the 2-back interaction has p = 0.030.
- The Figure 8 gamma test decides the SART and local-global EEG claim.

**Questions for the paper's authors** (in the record)
- What was the unit of the reaction-time model, were late responses dropped, and which test gave the Figure 7 p-values?
- What were the time range, spectral method and direction of change in Figure 8, and were the copied recordings used?
- Which EEG measure was tested in the SART and local-global tasks?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Copied recordings:** it says to count each once, but not what to do when the paper's own sample probably included them. I left them out and showed both versions.
2. **Cleaning lists in the dataset:** the claims file expected an automatic stand-in for the manual cleaning. I used the authors' lists. In 20 of 144 recordings the component maps were missing or did not fit, so only a blink component was removed.
3. **"Not reproduced" or "partially reproduced":** the protocol does not say which applies when the direction matches but the test misses significance and the criterion defines only "reproduced". I chose not reproduced.
4. **Claims of absence:** the local-global count effect comes from missing trials. I followed the rule to judge on the paper's test as written and showed the cleaner tests as variants.
5. **File ids in the header:** 388 files are too many to list, so the notebook prints one hash over all of them and the ids of four key files.
6. **Number of permutations:** the criterion asks for at least 2,000, but 10 participants allow only 1,024 sign flips. I ran all of them.
7. **Clock check:** it is clear for the local-global task and most SART recordings, but not for each 2-back recording. The whole-recording gamma measure does not depend on event times.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 2.6 minutes, and the work finished at 14:36 UTC.
- **Failed run:** one full run failed on a typo in a plot title, which I fixed.
- **Search for the training data:** OpenNeuro's text search returned nothing usable. I checked only ds001787 (the dataset the paper names, which is a different study) and Zenodo.
