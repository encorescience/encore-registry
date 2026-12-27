I've written the reconciliation block in `attempts/yang-2026-electrophysiological-02.yaml`. The entry check passes with 0 errors, and both notebooks ran in the entry run. One result matters beyond this pair: all four outcomes that changed trace to mistakes in -02's code, not to the data or the paper.

**1. Blind.** Yes, `blind: true`. The audit found only two kinds of line: the prompt's link to `pilot-notes.md`, and the runner URL inside the author's own record. The author used no web tools, never opened an earlier record, and only looked at files that belong to other papers.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Same recording deposited twice under two genotypes | still_present | 1 |
| 2 | No driver-line field; genotype parsing | still_present | 3 |
| 3 | Sweeps that stop early and are filled with zeros | still_present (checked directly) | 12, added `found: on_prompt` |
| 4 | Checks that passed (rated none) | not_checked: not a problem; its checks still pass | — |
| 5 | Two stimulus sets in the dandiset | still_present | 4 |
| 6 | Long-pulse sweeps and cells not stated in the paper | still_present | 5 |
| 7 | Spike detection, windows and features not given | still_present | 6 (also 8) |
| 8 | Balanced resampling and null not specified | still_present | 9 |
| 9 | Rule for keeping a driver line not stated | still_present | 7 |
| 10 | Figure 1D says 7 shared lines, the data give 8 | still_present | 10 |

The new notebook `earlier_findings.ipynb` checks findings 3 and 4 on version 0.210913.1639:
- **Finding 3:** the voltage ends in exact zeros before the stimulus ends in 8983 of 71466 long square sweeps (12.6%, the earlier attempt had 13%). By the earlier attempt's ramp check, 2393 of 14602 ramp sweeps fail (16.4%, against 16%).
- **Finding 4:** units, sampling rates, the 25.0 pA/s ramp slope and the clock check all still pass (-9.3 and +17.98 mV after onset, 0.0 mV before it).

**3. New findings in -02:** 2 and 11. Finding 12 was added on prompt, so it does not count as found blind.

**4. Outcomes that changed:** four, all with cause `error` and `error_in: this`. I streamed the full dataset with -02's own reader, which reproduced its recorded numbers exactly (22.4/20.1/70.1 and 30.3/18.0/83.2), then removed one problem at a time.

| Claim | Outcome (-01 → -02) | What went wrong in -02 | Supports | Confidence |
|---|---|---|---|---|
| fig2d-longpulse-loadings | reproduced → not_reproduced | Long-pulse features in `patchseq.long_cell` take in hyperpolarizing steps (34% of them) and 8614 steps cut to zeros, each read as a spike. With those removed, PC2 holds (7 of 8) and PC1 has 5 of 8; -01 got 6 of 8, a difference that comes down to how the response fractions are defined. | left out | medium |
| fig2e-longpulse-pc2-pvalb-high-vip-low | reproduced → partially_reproduced | Same cause. With either fix, Pvalb is highest and Vip lowest without command bins, as -01 found. | reproduced | high |
| fig3a-ramp-variance | reproduced → partially_reproduced | In `patchseq.ramp_sweep`, 5060 ramp sweeps keep their zero tails: the jump to 0 mV counts as a spike, and rates and means include the zeros. With each trace cut where the recording ends, -02's own code gives 36.0 / 20.5 / 84.7 (-01 had 36.2 / 21.1 / 85.4), all within tolerance. | reproduced | high |
| fig3d-ramp-loadings | reproduced → partially_reproduced | Same ramp cause. With the traces cut, both PCs hold under dV/dt detection, with PC1 at 60.7%, as in -01. | reproduced | high |

The same mistakes probably affect -02 claims whose outcome did not change. With both fixes, fig2a moves to 42.5 / 17.8 / 85.3. I did not test the others, and I recorded nothing about them, since the block only covers outcomes that differ.

**5. Protocol.** `docs/pilot-notes.md` has no section after pilot-14, so there was nothing under the headings the task names. I took the pilot-19 and pilot-20 changes from the version notes in `docs/protocol.md`. Pilot-19 asks each data finding for its notebook cell; pilot-20 stops recording passed checks as findings. Neither caused a difference in outcome. Earlier finding 4 is a passed check with no status that fits it; I used `not_checked`, as earlier reconciliations did. The git history is squashed to one commit, so I could not confirm that the claims file was unchanged between the two attempts.

The sandbox left device placeholders (`.bashrc`, `.gitconfig`, `scripts`, and others) at the repo root, dated before this run started. I left them alone, and they should not be committed. My changes are the record, `entry.yaml`, the new `earlier_findings.ipynb` and its lock refresh. Nothing is committed.
