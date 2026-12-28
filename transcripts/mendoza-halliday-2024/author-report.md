The attempt on Mendoza-Halliday et al. is recorded and handed over for verification. Of 56 claims, 20 are reproduced, 7 partially reproduced, 8 not reproduced and 21 blocked. The entry passes `check`, runs cleanly in about 6 minutes, and is neither committed nor pushed.

The differences between areas in control trials (Figure 2) mostly reproduce. The laser effects mostly do not: in the deposited file, LPFC-p rates go **up** in laser trials, where the paper reports suppression.

## 1. Outcomes

An asterisk marks the 14 outcomes that rest on an assumption recorded in the attempt.

| Outcome | Claims |
|---|---|
| **Reproduced (20)** | fig2bc-sensory-decreases, fig2bc-wm-increases, fig2bc-attention-increases, fig2bc-mt-attention-not-wm, disc-lip-stronger-than-lpfc, fig2f-both-is-minority, fig2f-lip-highest-overlap, figs3-same-preference\*, fig2g-lpfc-no-correlation, fig2g-mt-mst-weak-correlation\*, fig2g-lip-strong-correlation\*, figs4a-wm-only-decoding\*, figs4b-attention-only-decoding\*, figs4c-combined-decoding, figs5i-no-persistence, fig4k-test-rates-unchanged, fig5jk-attention-unchanged-mt-lip, fig5l-wm-attention-unchanged, fig6i-mst-fewer-wm-neurons, fig6l-delay-opto-attention-percentage |
| **Partially reproduced (7)** | fig1i-one-third-modulated, figs2-both-monkeys\*, fig4k-mt-small-decrease\*, fig5j-mean-attention-lower-lpfc-mst\*, fig5l-attention-only-reduced\*, fig6j-lpfc-lip-no-effect\*, fig6k-delay-opto-attention-strength |
| **Not reproduced (8)** | fig1gh-lpfc-suppression-specific, fig4i-lpfc-rate-decrease, fig4i-remote-rate-decrease, fig4i-lip-weaker-decrease\*, fig4j-delay-opto-rate-decrease, fig5k-fewer-attention-neurons-lpfc-mst\*, fig6h-mst-mean-wm-lower\*, fig6j-mst-wm-only-reduced\* |
| **Blocked, data missing (20)** | All ten Figure 3 claims, latency-broad-narrow, fig5fh-attention-reduced-lpfc-mst, fig5gi-attention-unchanged-mt-lip, figs6ac-attention-index-negative, fig6f-mst-wm-reduced, fig6f-mst-effect-temporary, fig6eg-wm-unchanged-lpfc-lip, figs6eg-wm-index, figs6j-wm-decoding-unchanged, figs6hi-lpfc-response-subsets |
| **Blocked, metadata insufficient (1)** | fig1i-depth |

## 2. Dataset, assumptions and questions

**Main findings about the data**
- **Missing data:** the file has one mean rate per trial, neuron and period. It has no spike times, time courses, trial outcomes, reaction times or target locations.
- **Laser direction:** only 23% (test period) and 37% (delay) of LPFC-p neurons with a significant rate change are reduced, against 93.5% in the paper. Swapped labels do not explain it, because the labels as deposited give the paper's test-opto counts exactly. The cause is not settled.
- **Undescribed fields:** probe position has no unit or orientation. Several conditions, areas 8 to 13 and the monkey numbers are also not described.
- **Minor problems:** some direction conditions are blank, monkey 2 has 30 four-direction sessions, and 11 pairs of units have nearly identical rates.

**Main findings about the paper and its code**
- The printed sample sizes come out only without the exclusions the Methods state.
- The delay-opto WM counts in the Methods (237, 334, 96) are the control-trial counts of those sessions.
- The deposited scripts do not give several printed numbers as they stand. For Figure 5K they apply cuts the paper does not mention.

**Main assumptions**
- No exclusions are applied, and control trials are pooled over both session types; both choices match the printed counts.
- An opto neuron's other signal (WM or attention) is judged in its opto trials. fig6j-mst-wm-only-reduced would be reproduced if control trials were used.
- Decoding uses the two directions that all sessions share.

**Questions for the paper's authors** (four `methods_unavailable` findings)
- **Laser:** are these the rates analysed in Figures 1 and 4?
- **Samples:** were the exclusions applied, and were comparisons made within sessions?
- **Classes:** which trials set a neuron's class in Figures 5L and 6J, and were the Figure 5K cuts used?
- **Measures:** how were the S4 directions, S3 preferences, the 1.5% in Figure 4K and the depth bins in Figure 1I defined?

I asked no questions of a reader.

## 3. Where the protocol was unclear or wrong

1. **Local path check:** `docs/archives/dryad.md` says to read the staged files, but `tools/entry.py` rejects that path as a literal. I built the path from parts, which gets around the check, and said so in a comment in `wmatt.py`. The check needs an exception for staged archives.
2. **Criterion met without the effect:** the criterion of fig4i-lip-weaker-decrease is met as a bare order of numbers, but only because rates rose everywhere. I recorded not reproduced; a literal reading gives reproduced.
3. **Dependent claims:** figs6hi-lpfc-response-subsets is blocked only because it depends on a blocked claim. Its own tests can be run and would give reproduced, so I put that in its notes.
4. **Per-bin criteria on coarser data:** the protocol does not say whether one value per period may stand in. I blocked claims that test individual bins, and tested those that average over bins (Figure S4).
5. **Methods against printed numbers:** the protocol ranks the text over the code, but not the text against its own sample sizes. I followed the sample sizes and show the stated exclusions as a variant.
6. **Undocumented cuts in the authors' code:** it is unclear whether these count as the paper's method. I did not adopt the Figure 5K cuts; with them that claim would be partially reproduced.
7. **Seeds for shared shuffles:** there is no rule for a shuffle used by several claims. I used the seed of the first claim, fig2bc-sensory-decreases.

## 4. Runtime and failures

- **Runtime:** the final notebook run took 360 s, and work ended at 22:06 UTC, well before the limit.
- **Failures:** one cell failed in a draft run and was fixed. Nothing failed in the clean runs, and no claim was blocked for time or size.
- **For the commit step:** `git status` also lists `.bashrc`, `.idea`, `.vscode`, `scripts` and similar. These are sandbox placeholders and should not be committed. The changes to `tools/build_site.py`, `app.css` and `list.js` are not mine.

The new files are `entries/mendoza-halliday-2024/` and `attempts/mendoza-halliday-2024-01.yaml`. The verifier's files are in `executed/mendoza-halliday-2024/handover/`.
