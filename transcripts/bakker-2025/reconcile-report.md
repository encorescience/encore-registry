The author of bakker-2025-02 was blind, so I set `blind: true`. All seven earlier findings are still present. Two of them, which the blind attempt had not reported, are now its findings 7 and 8 with `found: on_prompt`. Three outcomes changed, all for the same reason: the attempts measured nearly the same numbers and applied the protocol's chance-level rule differently. `python tools/entry.py all entries/bakker-2025` passed with 0 errors, and both notebooks ran clean (1416 s and 88 s). Nothing is committed.

**1. Blind.** Yes. The audit flagged four lines: three are links to `docs/pilot-notes.md`, and the fourth is the author writing its own `bakker-2025-02.yaml`. The author looked only at an unrelated record (`fouke-2025-01`). Its report says "I did not come across any earlier attempt's results."

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Only 2 of 34 mice, first acquisition only | still_present | 1 |
| 2 | Red camera not coregistered with camera 1 | still_present | 2 |
| 3 | No brain mask, atlas, ROIs, seeds, bregma or lambda | still_present | 3 |
| 4 | Movement mask stored as a position in meters | still_present | 4 |
| 5 | Saturated green pixels in M32 | still_present (checked in `earlier_findings.ipynb`: 51 pixels, 11 reach 65535) | 7 (on_prompt) |
| 6 | Methods use 0.08 Hz; code uses 0.3 Hz and 1/120 Hz | still_present (checked: code line 213 and HemoCompute.m line 152) | 8 (on_prompt) |
| 7 | Hand-drawn brain mask neither described nor deposited | still_present | 3 |

**3. New findings in bakker-2025-02:** 5 (GCaMP emission given as 567 nm) and 6 (Beer-Lambert parameters, correction form and filter details not given).

**4. Outcomes that changed.** All three Figure 8 claims went from not_reproduced to blocked (methods_underspecified). The cause for each is `label`, and the evidence supports blocked:

| Claim | Earlier value | Now | Paper | Confidence |
|---|---|---|---|---|
| fig8cd-detection-matches, preceded / followed | 59.81% / 34.42% | 63.3% / 31.1% | 50.5% / 10.8% | high |
| fig8ef-random-matches, chance level for followed | 10.39% | 9.92% | 5.1% | high |
| fig8ab-gcamp-more-events, GCaMP to HbO ratio | 2.09 | 2.57 | about 10 | medium |

- **Why they differ:** both attempts computed a chance level about twice the paper's. The blind attempt applied the protocol rule that this means the procedures differ, and blocked. The earlier attempt did not apply it and recorded not_reproduced.
- **Why fig8ab is medium:** blocking it stretches the chance-level rule from the event matches to the event counts.
- **A likely source of the gap:** in the earlier attempt's variant using the code's cutoffs, the chance level for followed comes out at 4.9%.

**5. What did not fit the protocol**
- **The earlier attempt never went through verification.** `bakker-2025-01` was only ever committed by one run, "author (failure)", on Dec 9. No verifier rounds followed it, so the brief's "both have been through their verification rounds" is wrong for the earlier one.
- **The earlier entry had to be recovered by hand.** `earlier-entry/` was empty and the clone is shallow, so `git log -1 -- attempts/bakker-2025-01.yaml` returned HEAD, which holds the blind attempt's entry. I deepened the branch history by 30 commits and took the earlier entry from commit `6ab1a623`. The earlier record has not changed since then.
- **Two earlier findings point at the same new one.** Earlier findings 3 and 7 both map to the blind attempt's finding 3. Finding 7 asks the authors a methods question about the mask; finding 3 only says the mask is missing from the files. I counted them as the same problem.
- **Earlier finding 6 is about the paper and its code, not the data.** The dataset version cannot change it, so "check on this version" meant reading the code at the pinned commits.
- **The code answers part of the blind attempt's finding 6.** That finding asks whether the filters run forwards only. umIT `HemoCompute.m` uses `filtfilt` (forwards and backwards), which may matter for its Figure 8 discussion. I did not change its statements.

Files changed:
- `attempts/bakker-2025-02.yaml`: findings 7 and 8, and the `reconciliation` block
- `entries/bakker-2025/earlier_findings.ipynb`: new
- `entries/bakker-2025/entry.yaml` and `README.md`: list the new notebook
