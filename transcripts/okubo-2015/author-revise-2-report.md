The round-2 revision of `okubo-2015-01` is finished: no outcome changed, and one change is proposed for a third round. The final clean run passed in 1,019 s with 0 check errors. Every number the verifier reviewed is unchanged; only added outputs, timings and warning line numbers differ. Nothing is committed.

## Outcomes
- **Totals:** still 23 reproduced, 9 partially reproduced, 6 not reproduced and 4 blocked.
- **Proposed change:** `ed2qr-pairs-independent`, from partially reproduced to not reproduced. The verifier's argument holds: both medians miss tolerance and the criterion has no partial condition. A new shuffle test also finds 6 of the 10 pairs more dependent than chance.
- **Blocked reason corrected:** `ed5-shared-acoustic-difference` is now `other` instead of `not_runnable`, because the acoustic features were never computed.

## Added
- **Sensitivity of the double-detection rule:** I changed its settings 22 ways and counted how often each criterion stays met.

| Claim | Criterion met (of 22) |
|---|---|
| `ed4j-bias` | 22 |
| `fig3h-bird1-shared-decrease` | 19 |
| `fig4i-bird2-shared-decrease` | 17 |
| `fig3g-bird1-shared-specific` | 15 |

- **Where the rule fails:** `fig3g`, `fig3h` and `fig4i` all fail when only 10 or 15 ms either side of the burst is cut out. `ed5-shared-ra-x-proportion` is also fragile to the rule.
- **Bird 2 before beta:** all 4 bout-onset neurons belong to the protosequence, so the paper's "different subset" does not hold here. The criterion tests only counts, so `fig4-bird2-before-beta` stays reproduced, and the notes, notebook and README say this.
- **Other listings:**
  - every adjusted window behind the claims
  - the two neurons whose class depends on alignment
  - pre-bout totals under each reading
  - the paper's 4 birds against 3 here for coverage

## Corrected
All ten text errors in the report are fixed, along with its points on the summary and README. The record now lists the rule's settings as part of the assumption, including the 3 ms `EDGE`.

## Not done
- **Acoustic features:** not computed, because the protocol leaves an analysis not yet run to a new attempt.
- **Reader question:** none added, because the verifier found no misreading that changes an outcome.
- **Model name:** the record's provenance still says `claude-opus-5-5`, but this revision ran on `claude-opus-5-6`. I left it for you to decide.
