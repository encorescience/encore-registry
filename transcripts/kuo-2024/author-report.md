The kuo-2024 attempt is finished: of 22 claims, 9 are reproduced, 1 is partially reproduced and 12 are blocked. The blocked claims need test scores that the dataset does not hold. The entry passes its checks, the handover package is built, and I have not verified or committed anything.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| artifact-rejection-rates | partially reproduced | mean 6.40% (6.8); 11 excluded (16) |
| fig2-acceptability-semantics | reproduced | 11.93 points (11.66) |
| fig2-acceptability-syntax | reproduced | 50.84 points (50.67) |
| fig3a-n400-semantics | reproduced | -1.71 uV (-1.71) |
| fig3b-n400-syntax | reproduced | 1.40 uV (1.40) |
| n400-no-semantics-by-syntax | reproduced, assumed | p = 0.111 (0.112) |
| n400-electrode | reproduced | -1.18 uV (-1.18) |
| fig3b-p600-syntax | reproduced | 2.97 uV (2.97) |
| p600-no-semantics | reproduced, assumed | p = 0.761 and 0.089 (0.761 and 0.088) |
| p600-electrode-differences | reproduced, assumed | 0.62 and 1.50 uV (0.62 and 1.50) |
| python-test-scores | blocked, data_missing | labels give 27 experts and 18 novices, as in the paper |
| fig2-acceptability-syntax-by-expertise, fig2-acceptability-semantics-by-expertise, acceptability-other-effects-absent | blocked, data_missing | |
| p600-expertise, fig4-p600-syntax-by-expertise, p600-no-semantics-by-expertise | blocked, data_missing | |
| n400-syntax-by-expertise, n400-semantics-independent-of-expertise | blocked, data_missing | |
| model-explained-variance | blocked, data_missing | |
| english-proficiency-no-better-fit, english-models-expertise-effects | blocked, data_missing | |

## 2. Findings, assumptions and questions

**Dataset**
- **Missing scores (major):** the Python test and Nelson-Denny scores are absent. Only an Expert or Novice label is given.
- **Events (major):** the labels in `events.tsv` are undocumented, and the Yes/No answers are not in it. I recovered the answers from the trigger codes in the `.set` files and the timing in the stimulus script.
- **Recording (minor):** the data are at 256 Hz and filtered from 0.1 to 30 Hz. The paper says 200 Hz and 0.01 to 30 Hz.
- **Channels (minor):** channel types and units are missing, and the eye electrodes are not declared.

**Paper**
- The artifact rules in the Methods differ from the authors' code in the dataset.
- The printed rejection rates differ from those of the authors' saved flags (7.25% overall, against 6.8%). Averages over the unflagged epochs still give the printed semantics, syntax, interaction and electrode estimates to two decimals.
- The text reverses the P600 electrode order. The data give Pz > Cz > Fz, as in Table S8.

**Assumptions, which are also the questions for the authors**
- Were the averaged epochs those left unflagged in the `.set` files?
- Was the amplitude the mean over the window?

Three outcomes depend on the answers and are marked `assumed`.

With the Expert or Novice label in place of the score, the expertise effects the paper reports go the same way. This is shown as a variant and decides no outcome.

I asked a reader no questions.

## 3. Protocol points

1. **Code inside the dataset.** The protocol covers code the paper links, not code deposited with the data. I treated it as the paper's code, and marked an outcome as assumed where the readings disagreed.
2. **Methods contradicting themselves.** "Methods first, then code" fails when the literal rule contradicts the Methods' own rates (36 participants excluded, not 16). I ran every reading and adopted the authors' flags.
3. **Coarser version of a missing variable.** The protocol does not say whether a label can replace a score. I blocked those claims and showed the label as a variant.
4. **Missing variable that cannot change an estimate.** I tested the semantics, syntax and electrode effects with the label standing in. I also gave the p-value without expertise terms and a bound over all possible scores.
5. **Claims that are half testable.** For acceptability-other-effects-absent, I blocked the claim and put the testable half in the notes.
6. **`measured` when no reading fully matches.** I recorded the first listed reading with the overall mean in tolerance.
7. **File checksums in the header.** The archive guide wants the `id` of every file read, which here is more than 120 lines. I printed them in a cell below the header.
8. **Several readings and claims of absence.** The protocol says the several-readings rule does not apply to absence claims, but the claims file names open readings for them. I ran them all and used step 1.6.

## 4. Runtime and failures

- The notebook runs in about 45 s, and nothing failed in the final run.
- Reapplying the authors' artifact rules matched their flags on 9,677 of 9,737 epochs, not all of them. I did not find the cause of the rest.
- The acceptability estimates are close to the paper's but not identical, and I did not find out why.
