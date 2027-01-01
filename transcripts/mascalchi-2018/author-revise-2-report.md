I changed nothing and recorded no verification round. The report I was given reviews a different attempt: `verifier-2-report.md` is about `mascalchi-2018-01`, and this attempt is `mascalchi-2018-02`. I found no verifier report for `-02`, in round 1 or round 2.

## How I know
- **Record reviewed:** the round-2 verifier's transcript opens `mascalchi-2018-01.yaml` and `sca2.py`. This entry has `sca2dti.py` and no `sca2.py`.
- **Round 1:** `verifier-1` and `author-revise-1` also worked with `sca2.py`, and the `author-revise-1` report names `-01`. The `-02` record has no `verifications` block.
- **Notebook:** the report cites cells up to 70, but this notebook has 61 (0 to 60). It discusses CSF cuts and an adopted reading M5 c, which this notebook doesn't use.
- **Results:** the numbers differ throughout, and so do two outcomes:

| Claim | Report (`-01`) | This attempt (`-02`) |
|---|---|---|
| `rate-bc-md-median` | partially reproduced | reproduced |
| `srm-bc-md-median` | reproduced (1.17 and 1.25) | not reproduced (1.56 and 1.53) |

## Why I stopped
Recording this round would show `-02` as independently verified when nobody has reviewed it. The report's corrections also concern sentences, cells and variants of the other attempt. Using them here would bring `-01`'s results into an attempt that is meant to be blind.

## State of `-02`
- All 16 outcomes stand as the author run left them: 10 reproduced, 2 partially reproduced, 2 not reproduced and 2 blocked. They are **unverified**.
- `entry.py check` gives 0 errors. I did not re-run the notebook, because nothing in the entry changed.
- I added no reader question, as the report found no misreading in the claims file.

## What needs to be done
1. **Move the old transcripts.** `-01`'s verifier and `author-revise-1` files are still at the top of `transcripts/mascalchi-2018/`, where `-02`'s runs look for theirs. They probably belong in `transcripts/mascalchi-2018/attempt-01/`, as for other papers.
2. **Start `-02` at `verifier-1`.** Its handover is already built in `executed/mascalchi-2018/handover/`. Then run `author-revise-1`, `verifier-2` and `author-revise-2`.
3. **Note the break in blindness.** This run read `-01`'s reports, including its outcomes and numbers. None of that went into `-02`, but the reconcile step should know, and later author runs should start from a fresh context.
4. **Check a privacy point about `-01`.** Its revision report says the public image headers may contain people's names, and that its first author transcript prints some of them. It asked for OpenNeuro and the data owner to be told privately, and for the transcript to be redacted. I did not check whether either was done.

One error to fix in `-02`'s next revision: its `README.md` says the cerebrum claim would have "the other outcome" only under the cruder masks. The record shows it also changes when voxels without a diffusion value are left out (corrected p 0.045).
