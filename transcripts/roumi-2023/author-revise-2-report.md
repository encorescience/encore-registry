The round-2 reply is finished, but the full re-run with `python tools/entry.py all` did not pass. The fMRI notebook passed in 26.5 minutes. The MEG notebook hit the one-hour limit on a single cell, and there was no time to run it again.

The MEG numbers come from all of its cells run outside `entry.py`, on the same machine and locked packages, with the participants already reduced by the same code. I then split the long cell and changed some of the reduction code. Seven participants re-reduced from the raw recordings gave the same kept epochs and matching values, one of them with the final version of the code. I estimate about 70 minutes for a full run here, over the protocol's 60 but under the 80 allowed for the verifier. `entry.py check` reports 0 errors.

## Outcomes
No outcome changed. This run was on a different processor from the one probably used for the verified run, and rounding differs. The previously reviewed code gives the shifted values here too, in the participants I checked. Four claims now come out differently, so I recorded each under `proposed`:

| Claim | Verified | Proposed | Why |
|---|---|---|---|
| `fig6s2-complexity-controlled-standard` | reproduced | partially reproduced | positive cluster p = 0.050, was 0.048 |
| `fig7b-delay-with-complexity` | partially reproduced | reproduced, on weak evidence | r = 0.84, was 0.53 |
| `fig3s1-standard-trials-network` | not reproduced | reproduced by the criterion | network slightly smaller, not "much smaller" |
| `fig3b-ips-chunk-number` | partially reproduced | reproduced | left side p = 0.042, was 0.054 |

Both notebooks now fix the processor-specific code the libraries use, so later runs should agree. I could not test that on a second processor.

## Added
- **Epoch rejection:** the `autoreject` package now runs as a check. It drops more sounds than my method (26.1% against 15.8%; the paper lost 4.6%), so the cause of the excess is still unknown.
- **Decoding claims:** they now have the no-rejection and `autoreject` checks too.
- **False alarms:** there is now a reading that follows the Methods' wording. My count goes against that wording for 128 second presses and rests only on matching the printed values; the text now says so.
- **Other outputs:** maps of the removed ICA components, movement measures for the excluded participant, a field-map direction check, and left and right voxel counts.

## Corrected
- All 16 unsupported sentences are fixed, including findings 6, 7 and 12, and four missing deviations are added.
- The tables now mark every claim whose outcome depends on the seed.
- `questions/roumi-2023.yaml` is new and holds the verifier's three looser points, as four questions.
- Round 2 is recorded for all 54 claims. No finding is rated critical, so there were none to review.

## Not done
- `autoreject`'s repair of epochs was not run.
- The fMRI pipeline was not compared with SPM12 or TOPUP, which cannot be installed in this environment.
