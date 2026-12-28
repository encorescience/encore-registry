The round-1 revision of `wang-2020-01` is finished, and no outcome changed. The verifier agreed with all 61: 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.

The entry re-ran cleanly in 24 minutes and passes its check. Every earlier result came out the same, and each number in the conclusions traces to a printed output, a value from the paper or simple arithmetic. The round is recorded under `verifications`, with the verifier's reason and my reply for each claim. No finding is rated critical.

**Where I disagree with the verifier**
- **Right choice bias (`fig3s7`):** the verifier said the reading I use gives no bias when there is no history effect. On the mice's real trial order it gives +0.070 / -0.069, against +0.078 / -0.108 recorded.
    - **Cause:** the first two trials after every switch are always the reversing stimulus, which the paper does not describe.
    - **At matched trial positions:** the bias is +0.020 / -0.029 (p = 0.0645). In the recorded mice (`fig5s3`) it holds (p = 0.001).
    - **Record:** the claim still meets its criterion. The caveat is in the conclusion, and I added two findings at the end of the list.
- **Reversal fits on reversing-stimulus trials only (`fig3s2b`):** this reading is not purely an artifact of invalid fits, and the notes say so.

**What I added**
- **Decoding:** shuffled labels, and neurons and mice drawn with replacement. The choice advantage in the switching period (`fig6a`) could vanish with other neurons (95% range -0.029 to +0.104).
- **Choice and history (`fig5l`):** neurons that code only the choice give the same correlation in correct trials, so it does not show separate history coding.
- **Simulated boundary (`fig3s2d`):** all four fits under all five seeds. A linear frequency scale matches the paper every time. I kept the log scale, because a better match is not a reason to choose a reading.
- **Decision criterion with CNO (`fig4h`):** its value at each trial. Model 1 is slower midway but catches up by trial 15, where the criterion reads it.
- **Other outputs:** raw values, a per-neuron table, fits at a bound, crossings outside the data, latency ANOVAs, and a check without the seven duplicate units, which changes no outcome.

**Not done**
- The cause of 150 and 96 neurons against the paper's 113 and 72 is still unknown. No selection rule I tried gives both.
- Comparison with the paper's per-mouse values was not possible, because the figure source data were not supplied.
- I added no reader question, as the verifier found no misreading in the claims file that changes a test.
