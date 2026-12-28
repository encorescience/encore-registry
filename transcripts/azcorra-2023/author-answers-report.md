I took up the reader's answer and re-ran the entry. No claim changed outcome, and every number reported before came out the same. The lock, check, full run (about 5 minutes) and handover all passed. I did not verify my own work, and nothing is committed or pushed.

## The question and its answer

There was one question, on `recording-counts-locomotion`, in two parts:

- **Should the running time and artifact flag be the values stored in the files, or recomputed?** The reader kept them recomputed, because neither the paper nor its code settles this. The only new reason to prefer the stored values is that they give the paper's counts, which is a result. They stay a variant, and the notes say they give the legend counts (42, 22, 47, 74, 75).
- **Is a second fiber judged by the first fiber's artifact flag?** Yes. The claims file's opening comment now says so. It also names the Methods' rule as a variant: each recording's own 405 nm trace, with the maximum noise as the bound.

## What changed in the attempt

- The Methods' rule is now run as a fourth selection for all 14 claims that use the locomotion selection.
- `recording-counts-locomotion` and `fig5ab-transient-scaling` are no longer marked as resting on an assumption, because the claims file now sets the rule. The notes still say that both outcomes depend on it.
- I updated the notebook, README, claim notes, deviations and the question for the paper's authors to match.

## Outcomes of the affected claims

| Claim | Earlier | Now | By the Methods' rule (variant) |
|---|---|---|---|
| `recording-counts-locomotion` | partially reproduced (assumed) | partially reproduced | 50, 28, 81, 93, 85; would be not reproduced |
| `fig5ab-transient-scaling` | reproduced (assumed) | reproduced | 241, 246, 243%; would be partially reproduced |
| `fig2f-xcorr-direction` | reproduced | reproduced | same outcome |
| `fig2i-trough-lag` | partially reproduced | partially reproduced | same outcome |
| `fig2jk-pca-variance` | reproduced | reproduced | same outcome |
| `fig2l-pc-angles` | reproduced | reproduced | same outcome |
| `fig2g-event-counts` | reproduced | reproduced | same outcome |
| `ed7f-prob-transient-after-event` | reproduced | reproduced | same outcome |
| `ed6f-dec-peak-timing` | partially reproduced | partially reproduced | same outcome |
| `fig6c-kmeans` | reproduced | reproduced | same outcome |
| `ed9k-snc-variance-explained` | reproduced | reproduced | same outcome |
| `ed1h-aldh1a1-depth` | reproduced | reproduced | same outcome |
| `ed1i-aldh1a1-reward-locomotion` | reproduced | reproduced | same outcome |
| `fig3a-overlap-locomotion` | reproduced | reproduced | same outcome |

The judged counts are still 42, 22, 43, 64 and 73. Only DAT is outside tolerance, at 64 against 74.

The other 14 claims do not use this selection, and their records are unchanged. Two of them are still blocked as not runnable (`snrna-clusters` and `scrna-meta-integration`).

I asked no new question of a reader. Whether second fibers were meant to be judged by the first fiber's flag is still open for the paper's authors, and is recorded as a finding.
