Round 2 is answered. No stated outcome changed, and I propose changes to four of them for a third round. The entry was re-run in full with `python tools/entry.py all`: it passes with 0 errors in about 28 minutes. All the numbers match the previous run on this machine.

## Why the text and outputs disagreed
The cause was rounding. Two processors differed by about 1e-7 mm in the positions of the T2 scans. The nonlinear registration enlarged that difference, and the group ICA then settled on different networks. I reproduced both versions on this machine: the numbers the verifier saw and the ones in the old text.

- **Pinned arithmetic:** calculations are now held to one instruction set, and the text, record and outputs all come from one run.
- **Six repeats:** I re-ran the route from the registration on, with shifts of that same size, and judged every claim that depends on it in all seven runs. Each run finds 7 to 10 of the 15 networks, and only three networks are found in every run.

## Outcomes
The tally is still 2 reproduced, 12 partially reproduced, 6 not reproduced and 20 blocked. Before looking at the repeats, I set the rule that an outcome needs more than half of the seven runs. Four claims fail it:

| Claim | Stated | Proposed | Why |
|---|---|---|---|
| `fig2a-fifteen-networks` | partially reproduced | not reproduced | 5 of 7 runs give this |
| `fig3-acc-lapc-connectivity` | partially reproduced | blocked | no outcome has a majority |
| `fig3-pcc-rsc-lapc` | reproduced | blocked | 4 of 7 runs cannot test it |
| `fig3-cgcn-mgb-negative` | not reproduced | blocked | 5 of 7 runs cannot test it |

**For the third round:** the `fig2a` proposal depends on this attempt's labelling rule. The two highest peaks are in the same places in all seven runs, and only the label of the posterior one changes.

The verifier disagreed with five outcomes:
- **`fig3-cgcn-mgb-negative`:** I propose the verifier's outcome.
- **`fig3-pcc-rsc-lapc`:** I propose blocked, where the verifier gave not reproduced.
- **Correlation counts, the auditory networks and the left networks:** I kept the stated outcomes and recorded the disagreement, because 5, 7 and 6 of the 7 runs support them.

## Added or corrected
- **New tables:** networks found per run, per ICA seed and per distance limit, including the single label left at 1.0 mm in the run the verifier reviewed.
- **Bat counts:** how "seven of nine" and "seven of eight" bats are read for smaller samples is now stated as an assumption, with the other reading shown.
- **Omissions now in the text:** the third noise cluster, the 21% false-positive rate, and the scan that registration did not improve.
- **Attempt record:** round 2 is entered for all 40 claims, with the verifier's reasons and my replies. Thirteen outcomes are marked seed-sensitive because the repeats disagree, although the five ICA seeds agree.

## Not done
- **Other machines:** I could not test whether the pinned run gives the same numbers on another machine. The README says so.
- **tSNR:** the gap to the paper's values is still unexplained.
- **Critical findings and questions file:** none were needed. The verifier rated no finding critical and found no misreading of the paper that changes an outcome.

Nothing was committed or pushed.
