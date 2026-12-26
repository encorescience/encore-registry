The entry and the attempt record are revised for round 2. The notebook re-ran cleanly from a fresh environment in 99 s, and the entry's checks give 0 errors. Nothing is committed.

## Outcomes
No outcome changed: 51 reproduced, 12 partially reproduced, 7 not reproduced and 4 blocked.

- **One change is proposed.** For `figs2-2-faster-decrease-with-cutoff` I accept the verifier's view and propose `not_reproduced`; a third round has to review it.
    - The paper's sentence cites a figure of early-numbered sessions. In sessions 6 and 7 the area is larger with the 5-s limit, 1.04 or 0.94 against 0.63.
    - The test is weak, because the comparison group has 3 sessions. The cell now prints each session's trials.
- **Two outcomes are now marked as assumed.** `fig7n-steeper-initiation-curve` and `fig7n-share-by-5s` rest on deposited curves that hold all trials. Both texts now say that 8-lick curves would make them partial. The first also reports the contrary early-and-late result.

## Corrected or added
- I corrected every sentence the verifier found wrong, unsupported or incomplete, or removed it.
- Finding 2 (multi-unit rows) is lowered from critical to major, as the verifier rated it. The other five critical ratings stand.
- New outputs show:
    - the README's sentences on multi-units;
    - the split of rows without a file into 12 and 2;
    - the true count of wrong identities: 253 of 539 rows, where 197 was a lower bound;
    - the unusable slope fit for rat 47.

## Found beyond the report
- **Rat 31's session numbers (major, finding 29).** Its recordings are numbered 1 to 6 but are sessions 11 to 16 of the session table. The helper now corrects this. It changed only a variant of `figs2-1h-initiation-peaks-5s`, some check outputs and two figures quoted from them.
- **Late trials missing (major, finding 30).** The waiting-time file has none of the 4,166 late trials of the tasks with an upper limit.
- **Script names swapped.** The notebook credited the authors' session lists and area sums to the wrong scripts.
- Two questions for the paper's authors were added as findings 31 and 32.

## Not done
- No question for a reader was added, as the verifier found no misreading that changes an outcome.
- The other Dryad version (161133) was not read, so no finding says whether it applies there.
- The authors' scripts were read outside the notebook. The text now says so and gives line numbers.
- Findings 29 and 30 have not been seen by a verifier.
