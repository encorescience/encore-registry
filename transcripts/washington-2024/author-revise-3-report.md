Round 3 is recorded: three outcomes changed and one proposal stands. The final full run passed in 37 minutes with 0 errors, and every earlier result matches the previous run. Nothing was committed or pushed.

## Outcomes that changed (verifier agreed)

| Claim | Before | Now |
|---|---|---|
| `fig2a-fifteen-networks` | partially reproduced | not reproduced |
| `fig3-pcc-rsc-lapc` | reproduced | blocked (other) |
| `fig3-cgcn-mgb-negative` | not reproduced | blocked (other) |

The two newly blocked claims no longer carry `assumed`, because the schema does not allow it on a blocked outcome. The tally is now 1 reproduced, 11 partially reproduced, 6 not reproduced and 22 blocked.

## Proposal that stands (verifier disagreed)
`fig3-acc-lapc-connectivity` stays partially reproduced. The proposal to block it remains in the record with the verifier's view added: 4 of 7 runs give partial or better, so the claim can be tested. I find that argument sound and say so there.

## `fig2a-fifteen-networks` is a close call
The verifier noted that the position of the weaker posterior component was not printed for each repeat, so I added that table. It shows that the label is close to a tie in repeats 2 and 5, at 0.11 mm of total distance. If both went the other way, 4 of 7 runs would give partial, and so would the outcome under the majority rule. The verifier had not seen these numbers when it agreed. I applied the rule as written, and the notebook, record and README all say how close it is.

## Other changes
- **Notes on two claims not under review:** at the verifier's request, I added notes to `fig3-icsc-bghpclac-connectivity` and `fig3-acc-pcc-rsc-connectivity`. Their outcomes are unchanged.
- **The majority rule:** the record now says it is this attempt's own, and that two earlier executions had been seen when it was written.
- **Memory fix:** my first run this session failed when a worker process was killed, most likely for lack of memory in the noise fit. `batfmri.py` now frees large arrays earlier there. Its results were bit-identical on synthetic data, and the lowest free memory rose from 2.0 to 4.4 GB.
- **Runtime:** the README and `entry.yaml` now give the longer time, 30 to 40 minutes and 37 minutes.
