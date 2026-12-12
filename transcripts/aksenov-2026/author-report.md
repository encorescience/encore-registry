All four notebooks ran with `python tools/entry.py all` (checks pass, 0 errors), and the handover is built in `executed/aksenov-2026/handover/`. I did not commit or push. Of the 20 claims, 15 were reproduced, 3 partially reproduced and 2 not reproduced; none was blocked.

## 1. Outcomes

L-a and L-b below are the claims file's two readings of the Lasso penalty (the Methods' value and the code's value).

| Claim | Outcome | Key numbers (paper) |
|---|---|---|
| su-neuron-count | reproduced | 638 units, 43 experiments (638, 43) |
| su-bonferroni-experiments | partially reproduced | 13 (L-a) or 16 (L-b) of 43 experiments (15); surrogate mean 5.13 or 5.92 (about 5); p_null estimate 0.119 or 0.138 (0.124); binomial p 1e-3 or 1e-4 |
| su-significant-neurons | partially reproduced | 20 or 21 neurons (20); share of recording time 6.0 to 7.4% (10%) |
| fig2ab-example-correlations | reproduced | correlations of 0.527 and 0.454 found among the significant neurons |
| lfp-band-order-link (link claim I added) | reproduced | all 43 LFP files equal the code repository's CSVs |
| lfp-delta-exceeds-chance | not reproduced | 9 or 10 of 43 (16); p 0.091 or 0.037, not below 0.05/7 |
| theta, alpha, beta, gamma 1, gamma 2, gamma 3 not above chance (6 claims) | reproduced | p 0.23 to 0.99 |
| fig1b-surrogates-correlate-every-band | reproduced | 3.2 to 5.5 per 43 in every band |
| fig1c-delta-surrogate-histogram | reproduced, seed sensitive | 0.18 (0.22 ± 0.041) |
| figs4-no-total-synchronization | reproduced | p 0.098 to 0.436 |
| fig3-bulk-activity-does-not-track-po2 | reproduced | mean single-unit activity only; the dandiset has no MUA |
| fig4-mua-model-synchrony-needed | not reproduced (rests on an assumption) | thresholds 0.233 and 0.444 (0.30 and 0.50) |
| fig5i-participating-clusters-predict-po2 | reproduced | p 0.015 and 0.048 with the Methods' threshold 0.15 (paper p < 0.0009); the code's 0.3 reverses the direction |
| fig5-example-clusters-fit-better | reproduced under readings (a) and (c), not (b) | |

## 2. Dataset, assumptions, questions

- **Pinned version:** 0.251225.2239. It is the version the paper cites and the only published one.
- **What the files hold:** processed 2 Hz series only. These are identical to the CSVs in the paper's code repository.
- **Findings about the data:**
  - Critical: the LFP and single-unit files are numbered differently. LFP `sub-exp-k` holds the recording of the k-th single-unit experiment in text order (1, 10, 11, …), so only experiment 1 matches in both folders.
  - Major: the band series carry no band names.
  - Major: `subject_id` is an experiment (43 subjects); the paper reports 11 rabbits, and nothing maps experiments to animals.
  - Major: spike times, raw signals and MUA are not in the dandiset.
  - Major: the recorded LFP counts are far from Table 1, while the surrogate side matches the table.
  - Minor: session start times are placeholders.
- **Findings about the paper:**
  - The code differs from the Methods in four places: the Lasso penalty, the participation threshold (0.15 vs 0.3), the synchronization-index threshold, and the rule for surrogate experiments with 15 or fewer units.
  - The printed p of 6.53e-6 equals P(≥17), not P(≥15).
  - Table 1's theta row duplicates alpha's surrogate mean.
- **Assumption:** in the MUA model, one surrogate set serves every sample size within an iteration (fig4 is marked `assumed`).
- **Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
  - Does a correlated experiment need a significant unit at the best-fit window, or in any window? The two give 13 to 16 and 42 of 43 here.
  - How was the 10% of recording time measured?
  - Which correlation matrix and surrogates does the mixed MUA model use?
  - Were the deposited LFP series the ones analysed for Table 1?
- **Questions to a reader:** none.

## 3. Protocol gaps

1. The rule for testing several seeds was too costly here: five full surrogate runs would take over an hour per notebook. I ran the four extra seeds with 10 (single units) or 25 (LFP) iterations instead of 100 and recorded this as a deviation. fig2ab and the every-window test ran under one seed only.
2. Any edit to an entry, including markdown or the README, invalidates the stamp and forces a full re-run (about 93 min here). The protocol wants conclusions written from the executed numbers, which costs a second full run. I did it, and the numbers came out identical.
3. A claims-file reading can be too costly to run in full. The every-window reading needs 4300 surrogate experiments, estimated at over 12 hours. There is no rule for recording a reading that was only half run. I ran the recorded side and gave the estimate in the notes.
4. Neither "with_labels" nor "kind: link" says who sets `data:` on existing claims. I added the link claim and set `data: with_labels` and `depends_on` on the 9 LFP claims, without touching any statement, expected value or criterion.
5. A data finding that affects no claim (the file numbering) has no stated way to be rated. I rated it critical by the "filed under the wrong subject" example, and the statement says no outcome depends on it.

## 4. Runtime and failures

- **Full runs:** the first full run took 93 min (main 44, LFP 21, every-window 18, MUA 9). The second, after the conclusions were written, gave identical numbers.
- **Memory:** under 1 GB.
- **Failures:** nothing failed.
- **Files I did not make:** `git status` shows untracked dotfiles (`.bashrc`, `.gitconfig`, `.mcp.json`, and others) and a `scripts/` folder. I left them alone.
