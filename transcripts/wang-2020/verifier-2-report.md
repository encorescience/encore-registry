I read every printed output, the README and the attempt record. I re-ran nothing. `docs/protocol.md` is not in the directory, so I worked from your instructions. Cell numbers are 0-based notebook indices, with markdown cells counted.

## 1. Outcomes and assumptions

**I agree with all 61 outcomes.** The attempt record has 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked. Its claim ids match the claims file one to one. The outcomes agree across the record, the "Result" cells, the Summary (cell 227) and the README. None changed since round 1.

**Assumptions.** Nine outcomes carry `assumed: true`. Each assumption is stated and acceptable.

| Claim | Assumption | View |
|---|---|---|
| fig3s2b, fig3k | n counts all trials after the switch | Reasonable. It gives 6.43 for Figure 1J (paper 6.41); the other reading gives 4.21 (cell 38). |
| fig3s2d | log SF, asymptotes up to 0.5 | Reasonable, but the least favourable of the four readings. It matches fully under 1 of 5 seeds, against 5, 3 and 3 for the others (cell 104). The notes say so. |
| fig3s7, fig5s3 | Same-period baseline (fig5s3 also assumes the matching block type) | Acceptable, but not free of the recovery artifact (see section 3). |
| fig4d, fig4c | Mean latency over all SF4 trials | Reasonable. The other readings and error terms are shown. |
| fig4h | Effect of treatment is judged | Reasonable. The interaction would give not reproduced, as stated. |
| fig4s7d | Last block of a session left out | Reasonable, and consistent with Figure 1E. |

**Claims file.** I found no misreading of the paper that changes a test. The "by trial 15" endpoint in fig4h is the claims file's own reading, and model 1's result depends on it.

## 2. Sentences the numbers do not support

The numbers in the "Result" cells match the printed outputs. The following wording does not:

1. **README and Summary (cell 227), Figure 4H:** "Between trials 2 and 14 its DC also moves more slowly with CNO."
   - Cell 144 shows that model 1's DC has moved less *since trial 1* at trials 2 to 14.
   - Between trials 2 and 14 it moves more with CNO: 0.92 to −0.50 (1.42), against 0.76 to −0.51 (1.27) with saline.
   - The lag builds up to trial 5 and then closes. Cell 145's "has moved less by trials 2 to 14" is correct.
2. **README and Summary (cell 227), Figure 5L:** "neurons that code only the choice give the same correlation."
   - In the stable period the recorded r is −0.830. The choice-only value is −0.881, with a 95% range of −0.916 to −0.848 (cell 176).
   - The recorded value is weaker and outside that range. Cell 177's "no stronger" is correct.
3. **README, Summary (cell 227) and finding 7:** leaving out the seven duplicate units "changes no outcome".
   - Cell 224 repeats only Figures 5K to 5M, 6A and 6B. It does not repeat Figure 5, figure supplement 6, or the time courses of Figure 6C to 6H.
   - It prints decoding accuracies without p-values.
   - Cell 225 and the deviations word the scope correctly.
4. **README and Summary (cell 227):** "Where the paper leaves a choice open, every reading is run."
   - DC at the start of a session, reading (b), is not run for fig3s3 (cell 107) or for the all-trial fits of fig3s4to6 (cell 110). Neither record entry says so.
5. **README only:** "It takes about 24 minutes on 4 CPUs, most of it the cross-validated fits under five seeds."
   - Cell 226 prints 30.1 min. The five-seed fits take 678 s, about 11 min (cell 41).

**Loose wording:**
- **Cell 145 and the fig4h notes:** "Taking each block type apart gives the same" is true of the outcome. For model 1 in low-boundary blocks, however, treatment has p = 0.0961 (0.0422 aligned).
- **README and Summary heading:** "Results that hold by the criterion" lists Figure 4H, which is only partially reproduced.

**Round-1 reasons.** All 61 are stated in my own words. Each starts with my table entry, and the relevant B or C points are added, condensed but not distorted. B11, B12 and most of B10 (switch criterion, stimulus share, starting DC) are not attached to any claim there. The notebook covers them.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 decoding p-values | Resolved. Shuffled labels and draws of neurons and mice were added (cells 192–204). |
| B2 bias baseline | Resolved, and my round-1 statement is corrected. I reported about 0 for reading (a, c) with no history effect. On the mice's own trial sequences it gives +0.070 and −0.069 (cell 93). |
| B3 boundary fits | Resolved. All four readings are run under five seeds. |
| B4 crossings outside the data | Resolved. They are counted, and the unusable means are named. |
| B5 latency and error term | Resolved. All ANOVAs are printed. |
| B6 number of neurons | Open, and disclosed. Six more rules were tried and the cause is still unknown. |
| B7 choice and history confounded | Resolved, apart from the README wording in item 2 above. |
| B8 seed dependence, B9 narrow margins | Resolved. Marked and reported. |
| B10 data differ from Methods | Resolved as disclosure. |
| B11 duplicates | Resolved for Figures 5K to 5M, 6A and 6B only. |
| B12 warm start, B13 outlier | Resolved. |
| C: raw values, DC by trial, fits at a bound | Resolved (cells 5, 144, 42). |

**What remains that bears on a conclusion:**

- **fig3s7.** With no history effect, the assumed reading still gives p < 0.05 in the claimed direction in 100 of 100 draws (cell 93).
  - Meeting the criterion is therefore no evidence of a history effect. The conclusion gives the null means but not this rate, and should.
  - At matched trial positions p = 0.0645.
  - The switching period of fig5s3 has the same null rate (cell 169), but its matched comparison holds in 11 of 11 mice.
- **fig5k.** The outcome may reflect a different set of neurons. The 96 neurons that also pass for the previous stimulus give r = 0.452 and 0.420 (cell 173), which the notes do not mention.
- **Decoding.**
  - The ranges over neurons also include zero for fig6a-choice-correct-over-wrong (−0.022 to +0.209 and −0.040 to +0.164), for the onset window of fig6c, and for the extra fall in fig6gh.
  - The notes give these ranges, but the README cautions only about the switching-over-stable comparison.
- **Simulations.** The simulator draws stimuli at random from the first trial, whereas in the data the first two trials after a switch are always SF4 (cell 16). This could affect simulated against actual comparisons just after a switch, fig3s2b above all. It is not stated as a limitation.
- **Starting DC of 20%.** Mice outside the Figure 1 group are at 27 to 35% on the first switching trial (cell 12). Following the paper is right, but no fit with another start tests how much this matters for Figure 4.

## 4. Findings

**No finding is rated `critical`, and I would rate none so.** None gives `versions` or `fixed_in`. I saw no sign in the outputs of misfiled data, a session deposited twice or misaligned clocks. No trial sequence occurs in two files (cell 3). All 2144 unit-sessions match a behaviour file of the same mouse, and the choice signal is strongest when spikes and trials are aligned (cell 7).

I agree with the ratings given:

- **Findings 1 to 3, `major`:** hemisphere, CNO recordings and neuron counts.
- **Findings 4 to 8 and 17, `minor`.** The seven possible duplicate pairs (finding 7) are detectable from the files. Leaving them out does not change the outcomes that were retested.

**Cells the findings name:**
- **Finding 3** names cell 18, which shows 150 and 96. The nearest alternatives it quotes (111 and 76, 107 and 75) are in cell 19.
- **Finding 7** names cell 22, which shows the pairs. Its "changes no outcome" rests on cell 224 and is too broad (section 2, item 3).
- **Finding 8** names the tag `sanity`, which seven cells share. Cell 3 is the one that shows it.
- **Finding 18** has no severity. Cell 93 supports its numbers for the Figure 1 mice. It should add that in the recorded mice the bias remains at matched positions (cell 169), since it also asks about that figure.
