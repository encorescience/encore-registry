All 20 claims were tested: 17 reproduced, 2 partially reproduced, 1 not reproduced, none blocked. The entry passes its checks and ran from a clean environment in 14.5 minutes. The handover package is built, and nothing is committed.

With the order of steps and random seed in the paper's code, the dataset gives 10 of the 11 printed Bayes factors (BF) after rounding. The exception is 16,098 against a printed 16,028. It also repeats all 160 decoding accuracies the authors stored for pair 1. The main results follow the order in the Methods, as the claims file requires, and that order differs from the code's.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| fig1c-winner-loser-close | reproduced | medians 35.07 / 31.72 / 33.48% |
| fig1d-rock-most-played | reproduced | 32 / 21 / 9 of 62 participants |
| fig1d-response-bias-spread | reproduced | medians 35.65 / 33.61 / 30.74% |
| fig1d-scissors-under-selected | reproduced | most played by 9, least played by 27 |
| fig1e-bias-to-change | reproduced | 75.5 / 72.7 / 72.9% |
| fig1f-markov-above-chance | reproduced | 35.5% (5 games), 39.6% (100 games) |
| fig2a-own-response-decision | reproduced | BF 64.5 (paper 57) |
| fig2a-own-response-response | reproduced | BF 1.23 million (paper 729,735) |
| fig2a-own-response-feedback | reproduced | BF 17,494 (paper 16,028) |
| fig2b-opponent-response-absent-before-feedback | reproduced | largest BF 0.0009 |
| fig2b-opponent-response-feedback | reproduced | BF 95,107 (paper 87,847) |
| fig2c-own-previous-decision | reproduced, assumed | BF 7.44 (paper 8) |
| fig2c-own-previous-response-anecdotal | **partially reproduced** | BF 9.53 (paper 4), so stronger than "anecdotal" |
| fig2d-opponent-previous-decision | reproduced | BF 38,644 (paper 16,659) |
| fig2-topographies | reproduced, assumed | small effect; 95% intervals include zero |
| fig3a-own-response-both-groups | reproduced, seed sensitive | 57 of 100 seeds reproduce it |
| fig3b-opponent-response-feedback-only | reproduced | 99 of 100 seeds |
| fig3c-own-previous-losers-only | reproduced, seed sensitive | 70 of 100 seeds |
| fig3d-opponent-previous-losers-only | **partially reproduced**, assumed | winners also reach BF 6.59 |
| fig3-no-group-difference | **not reproduced**, seed sensitive | one of 80 bins at BF 5.47; 83 of 100 seeds reproduce it |

All three claims that are not fully reproduced are reproduced with the code's order and seed 1.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** the players are numbered the other way round in the EEG. Channels labelled "1-" belong to player 2 of the events file, and "2-" to player 1. Only a comment in the paper's code says so. The evidence is for the group and for seven pairs with visibly noisy channels, not for every pair.
- **Minor:**
  - There is no channel or electrode file.
  - The sub-22 recording date disagrees with its BDF header.
  - 15 games have a response recorded with the "no response" time of 100 s.
  - The Response and Feedback screens are not described.

**Paper finding:** statements about winners or losers alone depend on the random draw of pseudo-trials. Winners also show the opponent's previous response in 90 of 100 draws.

**Assumptions**
- A Bayes factor of 4.5 or more counts as evidence. This is the claims file's low cut.
- The scalp maps are compared by posterior minus other channels.

**Questions for the paper's authors**
- Which Bayes factor counts as evidence?
- Which order of re-referencing and channel repair was intended?
- How were the searchlight neighbours chosen, and how were the maps compared?
- Do winners still show no encoding of previous responses when the pseudo-trials are redrawn?

I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Seeds.** The protocol computes a seed from the claim's name, but the claims file names seed 1, the code's own. I used seed 1 as the main seed, plus four offsets, and showed the protocol's seed and seeds 1 to 100 as variants.
2. **Outcome under an unlucky seed.** The outcome must follow the main seed even when most seeds disagree, as in fig3-no-group-difference. I kept the rule, set the seed-sensitive flag and gave the counts.
3. **Methods against code.** The Methods' order is the main result even where the printed numbers clearly come from the code's order. I followed the rule and reported both.
4. **Authors' files as inputs.** The protocol does not say whether their stored output may be used to check an implementation. I used it for that only, and listed it under `inputs` with the electrode positions their code loads.
5. **File ids in the notebook header.** With 62 recordings and event files this is unwieldy, so the first check cell prints them.
6. **Finding cells that load "only what they need".** The player-number finding needs all the EEG, so its cell uses the recordings already loaded.

## 4. Runtime and failures

- The notebook streams from 84 GB of recordings in about 7.5 minutes, and the decoding takes most of the rest.
- No recording failed, and no game was lost in loading.
- My cached debug run and the final run differ by a few single predictions from rounding. No quoted number or outcome changed.
