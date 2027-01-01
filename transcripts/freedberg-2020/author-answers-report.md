The reader's answer changed no outcome. The entry is locked and passes its check with 0 errors. It ran clean in 25 minutes, and the handover is built in `executed/freedberg-2020/handover/`. The earlier analysis printed the same numbers as before. I did not verify my own work, commit or push.

## The question

There was one question, on `fig1-sham-lower-amplitude`. It asked whether open detail O5 should also list the reading in which round 1 of ICA rejects by the pulse rule only (TMS-evoked muscle) and round 2 by all the rules.

**Answer:** the claims file stays as it was. The paper does not say which rules were on, so the reader left it to me to weigh the reading under step 1.6.

**What I did with it:**
- **For the reading:** the Methods say round 1 was "to remove large pulse-related artifacts". The example script of TESA, the toolbox the paper cites, turns on only the pulse rule in its first round and every rule in its second. I think this supports the reading better than the default rules in both rounds.
- **Why it decides nothing:** O5 does not list it, and it was proposed when its sham amplitudes were already known. A verifier may weigh this differently.
- **What I added:** a notebook section showing all 16 claims under both readings. The pulse-only reading was run under the first of the five seeds only.

## Outcomes

| Claim | Earlier | Now | With the pulse rule only (does not decide) |
|---|---|---|---|
| `fig1-sham-lower-amplitude` | partially reproduced | partially reproduced | reproduced (11.0, 12.5 and 17.3 uV) |
| `fig6-early-similarity-by-comparison` | not reproduced | not reproduced | partially reproduced |
| `fig6-m1-dlpfc-dissimilar-until-112` | reproduced | reproduced | partially reproduced (0 of 32 combinations in tolerance) |
| `fig5-repeatability-drop` | reproduced | reproduced | partially reproduced in the main combination (157 ms), reproduced with the Laplacian |

The other 12 claims keep their earlier outcomes, and the pulse-only reading would give the same ones:
- **Reproduced:** `fig4-topographies-converge`, `fig5-repeatability-peaks-early`, `fig6-similarity-decay`
- **Partially reproduced:** `fig1-active-amplitude`, `fig6-common-epochs`, `fig6-rise-onsets`, `fig6-no-common-early-epoch`, `fig6-first-onset-by-comparison-type`, `fig6-m1-ppc-early-similarity`, `hjorth-does-not-change-results`
- **Not reproduced:** `fig5-repeatability-duration`, `early-components-site-specific`

So the reading would move four outcomes, two in each direction. If clusters are also sized by the usual summed statistic, a variant that does not decide, it fits the paper's main conclusion worse. In 30 of 32 combinations some time point before 80 ms is then common to all six comparisons.

## Changes to the record

- Each claim's notes now say what the answer changed, and each claim has a deviation citing the Methods passage and the TESA script.
- The preprocessing question for the paper's authors now asks whether only the pulse rule was on in round 1.
- The README and the notebook summary describe the answer.

Two shell commands were denied. One only re-read earlier output, which I got another way. The other included deleting my scratch files, so those remain in the temporary directory, outside the repository.
