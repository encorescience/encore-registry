The attempt on moerel-2022 is finished: 15 of the 16 claims are reproduced, one is not, and none is blocked. The entry passes its checks, runs from a clean environment, and has its handover package. Nothing is committed.

## 1. Outcomes

| Claim | Paper | Here | Outcome |
|---|---|---|---|
| behaviour-hit-rate | 60.96 / 58.06% | 60.33 / 57.01% | reproduced |
| behaviour-foil-false-alarms | 11.12 / 9.89% | 9.22 / 8.33% | **not reproduced** |
| behaviour-nontarget-false-alarms | 0.34 / 0.34% | 0.338 / 0.338% | reproduced |
| behaviour-discriminate-colours | hits above foils | 20 of 20 participants | reproduced |
| fig2a-cued-onset | 84 ms | 84 ms | reproduced |
| fig2a-uncued-onset | 80 ms | 80 ms | reproduced |
| fig2b-attention-onset | 232 ms | 232 ms | reproduced |
| fig2-initially-equal | no difference | no two consecutive points | reproduced |
| fig2a-cued-maintained-uncued-decreases | in words | both readings hold, (b) narrowly | reproduced |
| fig3a-constant-varied-onsets | 88 / 84 ms | 88 / 84 ms | reproduced |
| fig3b-no-expectation-effect | most points without an effect | 110 of 124 points | reproduced |
| fig3b-few-points-constant-stronger | a few | 14 of 124 points | reproduced |
| fig4a-attention-onset-constant | 248 ms | 248 ms | reproduced |
| fig4b-attention-onset-varied | 232 ms | 240 ms | reproduced |
| fig4c-no-interaction | none consecutive, most BF < 1/10 | none consecutive, 179 of 225 points | reproduced |
| fig4c-few-points-varied-larger | a few | 2 points (BF > 10), the minimum accepted | reproduced |

Some reproduced outcomes are weaker than the label suggests:
- **Maintained coding:** cued decoding also falls after 300 ms. The uncued drop is the larger one in only 11 of 20 participants.
- **Temporal expectation:** averaged after 300 ms, constant ISI still has a small advantage (0.34 points, 95% interval 0.16 to 0.52).
- **Constant-ISI attention onset:** it moves to 260 ms in 10 of 20 leave-one-out runs, which is still within tolerance.

## 2. The dataset

The analysis starts from the raw EEG. My preprocessing correlates with the authors' files at 0.99998 or more in every channel. Decoding their files gives the same outcomes, with fig4b at exactly 232 ms.

**Problems in the data**
- **Major:** `onset` is in 250 Hz samples and `duration` in milliseconds, where BIDS requires seconds.
- **Major:** `rt` follows stimulus onsets, so it does not give key-press times to better than about one stimulus.
- **Minor:** there are no column descriptions, participants file or channel status file.
- **Minor:** channels PO8 and AF8 of participant 20 have very noisy stretches.
- **Minor:** the foil false alarm rates from the files are lower than those printed.

Participant 14 shows no orientation decoding. The match between marker times and the event table still confirms that recording's timing.

**Assumptions:** no outcome is marked as resting on one.

**Question for the paper's authors:** how were button presses assigned to foils? The paper's code does not cover behaviour, and no scoring rule I tried gave the printed foil rates.

**Also recorded about the paper:** the RGB values printed for blue and orange look swapped.

**Questions to a reader:** none.

## 3. Protocol points

1. **Preprocessed files in the dataset:** the protocol does not say whether to start from raw or from the authors' files. I used raw for the outcomes and theirs as a check and variant.
2. **Whole recordings:** "read only the parts needed" does not fit a 0.1 Hz filter, which needs the full recording. I streamed each one into memory.
3. **Coarse press times:** the criterion's 2000 ms window assumes exact press times. I used the experiment's own scoring, with stimulus onsets as a variant.
4. **Participants who fail the decoding check:** the protocol says to name them but not whether to keep them. I kept them, as the paper excludes nobody.
5. **Paper's code as an input:** it is unclear whether code read only for method details belongs under `inputs`. I listed it.
6. **Mismatch with the paper's numbers:** a small count difference fits both the data and the paper. I recorded a minor data finding plus a `methods_unavailable` question.

## 4. Runtime

The notebook takes 7.5 minutes and streams about 21 GB. Work ended at 15:09 UTC. The final run had no failures; earlier slips were small script errors, fixed before it.

The main files are `entries/moerel-2022/` and `attempts/moerel-2022-01.yaml`. The verifier's package is in `executed/moerel-2022/handover/`.
