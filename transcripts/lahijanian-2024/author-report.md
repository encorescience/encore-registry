All 27 claims in `claims/lahijanian-2024.yaml` were tested on ds005048 1.0.1: 18 reproduced, 7 partially, 2 not, none blocked. The entry passes its checks and a clean run, and the handover package is built. I have not verified my own work, and nothing is committed.

**Please act on this first:** the EEGLAB `history` field in all 35 `.set` files contains a word that looks like a person's surname, possibly the participant's. I left it out of the entry, the record and the findings. At least one was printed in this session's output, so clean the transcript before publishing it, and consider telling the dataset's owners privately.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1a-psd-peak-40hz | Reproduced | +3.94 dB, p = 7.9e-08 |
| fig1b-topography | Reproduced | score 2.80 against 1.67 |
| discussion-temporal-lower | Reproduced | T7 and T8 0.78, other regions at least 2.55 |
| fig1c-es-fz-stimulus-vs-rest | Reproduced | t = 6.39 (paper 6.95) |
| fig1c-es-variability | Reproduced* | range -0.28 to 8.27 |
| fig2b-rest-f2p-highest | Reproduced | t = 6.44 and 7.41 |
| fig2b-f2p-increase | Reproduced | t = 4.35 (paper 4.90) |
| fig2b-p2p-increase | **Not reproduced*** | t = 1.97, p = 0.057 (paper 3.53) |
| fig2b-f2f-no-increase | Reproduced | p = 0.89 |
| fig2c-order-of-enhancement | Reproduced* | 0.068, 0.010, 0.001 |
| fig2c-only-40hz | Partial* | P2P peak only 1.36 times the next largest |
| fig2c-rest-f2p-all-bins | Reproduced | 89 of 89 bins |
| fig2c-theta-alpha-peaks | Reproduced* | 6 of 6 peaks in band |
| fig2d-er-f2p-correlation | Reproduced* | r = 0.845 (paper 0.894) |
| fig2d-er-p2p-correlation | Reproduced* | r = 0.544 (paper 0.595) |
| fig2d-er-f2f-no-correlation | Reproduced | r = 0.017 |
| fig3-sources-overlap-dmn | Partial* | named regions 1.63 times the rest of cortex; default network 0.75 times the others |
| fig3-majority-parietal | Reproduced* | 12 of 33 sources, the largest share |
| fig4a-stimulus-above-rest-each-trial | Reproduced* | 6 of 6 trials, both sets |
| fig4a-f2p-highest-throughout | Reproduced* | all 1701 windows |
| fig4a-no-cumulative-effect | Reproduced* | no rising slope |
| fig4b-onset-latency | **Not reproduced*** | 2.8 and 2.6 s (paper 5 and 4 s) |
| fig4b-offset-decay | Partial | 6.6 and 14.6 s (paper 10 and 5 s) |
| fig4b-p2p-faster | Partial* | faster rise, slower return |
| fig4b-f2f-separates-ad | Partial* | AD separates from MCI, not from Normal |
| fig4b-f2p-p2p-separate-mci | Partial* | holds for P2P only |
| fig4b-group-order | Partial* | in F2P, AD is above Normal |

## 2. Dataset, assumptions and questions

**Findings about the data** (one major, the rest minor)
- **Major:** the README says bad dipoles were rejected, but every IC is still in the signals. Rejecting them lowers the P2P t from 1.97 to 0.81.
- The ASR cutoff ranges from 3 to 10 across participants, although the paper says preprocessing was identical.
- All signals are low-passed near 45 Hz, which the sidecars do not mention.
- sub-06 has a group label in its `.set` file that `participants.tsv` leaves blank.
- The one-minute rest before the task and the raw recordings are not deposited.
- The channel files give no units.

**Main assumptions**
- The signals are used as deposited, without rejecting dipoles.
- The filter passes 0.5 Hz on each side of the centre and runs once forward.
- The entrainment score is computed per trial, then averaged.
- Figure 4b uses all trials of a session.

**The passband matters most.** With 0.25 Hz on each side, the results come close to the paper: t = 4.70 and 3.42 (paper 4.90 and 3.53), and r = 0.893 and 0.614. The P2P rise would then be reproduced. I kept the claims file's main reading and recorded this as evidence.

**Questions for the authors**
- Which passband and filter direction were used?
- Were bad dipoles removed before computing phase locking?
- How was the spectrum behind the entrainment score computed, and was the score taken per trial?
- Which trials enter Figure 4b, and how were its times found?
- How were the Figure 3 sources chosen, and with which atlas and network map?

I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Version:** the protocol says to pin the version the paper cites (1.0.0), but the task pins 1.0.1. I used 1.0.1 and showed that only two text files differ.
2. **Already-cleaned data:** O1 says to use preprocessed files as deposited, but not what to do when a described step was never applied. I used them as deposited and ran the rejection as a second reading.
3. **Evidence for a reading:** nothing says what to do when a reading other than the favoured one matches the printed numbers. I kept the favoured one.
4. **Crossing readings:** it is unclear whether all combinations must be run. I crossed most, but ran the 89-bin spectrum after rejection with the main filter only.
5. **Clock check:** the suggested check needs a response, and some participants show none. It holds for the group and for 19 of 35 recordings.
6. **Personal data:** there is no rule for possible identifiers in a public dataset. I kept them out of the record and told you here.
7. **Handover:** the tool removes only "Result" cells and the summary, so a conclusion in a method cell would reach the verifier. I moved one.

## 4. Runtime and failures

- The notebook takes about 5.3 minutes and roughly 1 GB per process. The work ended at 09:27 UTC.
- About an hour was lost to a faulty wait loop of mine around a background run, which should have been in the foreground. I repeated that run properly.
- `git status` lists untracked dotfiles such as `.bashrc`, which look like sandbox placeholders, and a `scripts` folder I did not create. Stage only `entries/lahijanian-2024/` and `attempts/lahijanian-2024-01.yaml`.
