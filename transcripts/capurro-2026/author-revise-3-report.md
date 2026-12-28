Round 3 is recorded for `capurro-2026-01`: one outcome changed and no proposals stand.

**Outcome changed**
- `ds2-shorter-trains` goes from not reproduced to **partially reproduced**. The verifier agreed with this, the only proposal. `proposed` is removed, `measured` is now 0.691 and 0.859, and `assumed: true` stays.

The attempt now has 8 claims reproduced, 4 partially reproduced, 0 not reproduced and 45 blocked.

**What the verifier asked the record to say**
- **The grade depends on one recording.** The paper gives no basis for my cutoff of 60 noisy epochs for switching from C3 to C4. Any cutoff from 78 to 143 keeps sub-5 on C3 and gives the full claim, with p = 0.042 at length 7 instead of 0.073. Every higher cutoff also gives the full claim.
- **Where this is shown.** I added a table of these cutoffs to the claim's notebook cell. It matches the verifier's numbers and adds the version that runs up to the longest train length. The notes, conclusion, summary and README all state the dependence on the cutoff.
- **The 78% and 82% are conditional.** These are the shares of elderly channel choices under which the claim holds at least in part. The notes and conclusion now say they apply with the young adults' channels fixed by the rule.
- **Not repeated in the notebook.** The verifier also drew the young adults' channels at random, and about 84% of those draws failed. The round 3 entry records this as the verifier's own result.

**Checks:** the final `python tools/entry.py all entries/capurro-2026` passed with 0 errors, and the notebook ran in 410 s. No other claim's outcome entry changed, and I did not commit or push anything.
