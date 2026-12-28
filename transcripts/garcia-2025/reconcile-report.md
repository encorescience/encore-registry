# Reconciliation of `garcia-2025-02` with `garcia-2025-01`

The `reconciliation` block is in `attempts/garcia-2025-02.yaml`. All nine earlier findings are still present, and 22 of 39 outcomes differ. I added three findings (26 to 28) marked `on_prompt`. The blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged.

I also added `earlier_findings.ipynb`, with its line in `entry.yaml` and in the README. The entry is locked, all five notebooks ran from a clean environment in about 14 minutes, and `entry.py check` reports 0 errors. Nothing is committed.

## 1. Was the author blind?
Yes, so `blind: true`. The lines the audit prints are links to the protocol's pilot notes, the clone of the paper's own code, the run's own address, and the prompt quoted in a summary. The claims file's header holds no earlier results.

## 2. Earlier findings

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | Tracing dandisets hold images only | still present | 8 |
| 2 | 001344 does not give the injected layer; 19 mice, not 18 | still present | 6 |
| 3 | Two TRIO mice without cochlear nucleus images | still present | 10 |
| 4 | Small crops in 001353 | still present | 9 |
| 5 | Slice thickness 45 against 40 um | still present | 17 |
| 6 | Pixel sizes and missing sidecars | still present | 7 (also 16, and 26 added) |
| 7 | Cell counting settings | still present | 20 |
| 8 | Definitions in the recording analyses | still present | 27 (added) |
| 9 | Sample and tone trials of the L6 preference index | still present | 28 (added) |

For MG220818, the blind attempt divided the wrong image scale by 4, while the TIFF's calibration implies 7.4. The tracer depth becomes 187 um and not 371 um. The mouse stays in the L4 group, so the layer groups do not change.

## 3. New findings
1, 2, 3, 4, 5, 11, 12, 13, 14, 15, 18, 19, 21, 22, 23, 24, 25. Finding 16 is not new: it covers part of earlier finding 6.

## 4. Outcomes that changed

| Claims | Earlier to now | Cause |
|---|---|---|
| `figs5-mgv-amplitude-rate` | partial to reproduced | `data_used` |
| `figs8-cn-sparse` | not reproduced to blocked | `label` |
| `fig1jm-tone-latency`, `fig4fi-mgm-two-populations`, `figs6-bic-mgv-mgd-waveforms` | blocked to partial | `label` |
| 17 tracing claims of Figures 3, 5 and 7 | blocked to reproduced (14) or partial (3) | `reading` |

- **`figs5-mgv-amplitude-rate`:** the earlier attempt left out channels without a unit and corrected for 15 pairs, giving p 0.0565 for rate against BIC. This one kept the paper's channel counts and corrected for 6, giving p 1.5e-4. Either change alone moves the outcome, and the evidence supports reproduced.
- **`figs8-cn-sparse`:** both find about 1% against the paper's 0.3%. With two mice and many sections missing, the evidence supports blocked.
- **The three half-testable claims:** spike timing cannot be tested in either attempt. The earlier one blocked them; this one recorded the half that holds.
- **Tracing claims:** the earlier attempt blocked them because borders, positions and layers are not in the files. This one made them again from the images. I gave a supported outcome for seven: `fig3bd`, `fig3g`, `fig5c-mgd-shell`, `fig5c-caudal-mgv-like-mgd`, `fig5f`, `fig5g-mgm-l6-ecic` and `fig7-cn-to-all-ic`. The other ten depend more on the assumptions or have small margins, so I left `supports` out.

## 5. Where the protocol did not fit
1. **The earlier entry was not where the prompt says.** `earlier-entry/` was empty, and the shallow clone's `git show` returns the new entry. I took the earlier one from commit `897236c1`, using a separate clone of the public repository. `yang-2025-02` met the same problem.
2. **`garcia-2025-01` was not verified.** Its record has no `verifications`, and its only commit is titled "author (failure)". The prompt says both attempts were verified.
3. **Claims that are only half testable have no rule.** This alone explains three changed outcomes.
4. **It is not settled when a missing annotation blocks a claim.** `metadata_insufficient` and the rule for assumed choices both fit the 17 tracing claims.
5. **`now` takes one number.** Earlier finding 6 maps to three findings, so the other two are in its note.
6. **An error behind an unchanged outcome has no place in the block.** The earlier attempt grouped mice by wrong electrode labels (37 A1 and 8 A2, not 31 and 16) in `fig1g` and `fig1pq`. The outcomes agree, so I could only mention it under `fig1jm`.
