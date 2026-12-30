Round 3 is settled. The verifier agreed with both proposed changes, so both outcomes changed and no proposal is left standing. The re-run passed in 51 minutes, and the entry's checks give 0 errors. Nothing is committed.

## Outcomes changed

| Claim | Was | Now | Deciding result, under the claim's own seed |
|---|---|---|---|
| `fig2c-occurrence-a-decrease` | reproduced | not reproduced | t = 1.86, p = 0.067 |
| `mood-change-no-correlation` | reproduced | not reproduced | positive affect with coverage of B, r = -0.33, p = 0.048 |

- **Occurrence of A:** this is a near miss, not evidence of no change. The fall is in the paper's direction under all 31 seeds, and 2 of them reproduce the claim. I dropped `seed_sensitive` because the claim's own five seeds agree. The proposal said this would follow, and the verifier found it consistent.
- **Mood:** this stays `seed_sensitive`. The 31 seeds split 14 not reproduced, 12 reproduced and 5 in part. The text now says it is weak evidence against the paper and does not show a link between mood and class B.

The record now has 16 claims reproduced, 1 partially reproduced, 12 not reproduced and 1 blocked.

## Other updates
- **Text and record:** the notebook, README and attempt notes match the new outcomes, and round 3 is recorded under `verifications`. For these two claims I also added to one deviation that the own-seed run decides the outcome.
- **Main values:** the own-seed values now lead for these two claims, and the shared-seed values are labelled as such.
- **Map labels:** they are now printed for each seed, as the verifier asked. Neither deciding seed has a label conflict.
- **Where the two conflicts are:** one is under the own seed of `occurrence-d-no-increase`, whose outcome is the same under all 31 seeds. The other is under one of the mood claim's follow-up seeds. The notebook output shows both, and the round-3 record explains them.

## For the commit
`tools/runner/chain.sh` was already modified when I started, and I left it alone. `git status` also lists untracked names I did not create, such as `.bashrc`, `.mcp.json` and `scripts`. Most look like sandbox placeholders, so the workflow should stage the three changed files by name:
- `attempts/bai-2025-01.yaml`
- `entries/bai-2025/README.md`
- `entries/bai-2025/reproduce_bai_2025.ipynb`
