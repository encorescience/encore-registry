I've added the `reconciliation` block to `attempts/tang-2025-02.yaml` and created `entries/tang-2025/earlier_findings.ipynb`, which is listed in `entry.yaml`. The lock file did not change. Both notebooks ran in a clean environment and passed, and `python tools/entry.py check entries/tang-2025` reports 0 errors. Nothing is committed.

The earlier attempt's notebooks were not available. `earlier-entry/` is empty, and the git history is one squashed commit (00e6087), so `git show $c:entries/tang-2025/...` returns this attempt's entry. I diagnosed the outcome differences from both records, the claims file and `questions/tang-2025.yaml`. The confidence stays high because in every case the two records report the same numbers.

**1. Blind: yes (`blind: true`).** The audit's hits are links to the registry's site in the prompt's own protocol and README text, plus this attempt's own runner URL in its record. The author transcripts contain no web tool calls and no mention of tang-2025-01.

**2. Earlier findings**

| Earlier | Status | Now | Subject |
|---|---|---|---|
| 1 | still_present | 1 | No stall-o-grams in the NWB files |
| 2 | still_present | 1 | Stroke, 1-hour, control-mouse and branch-order data missing |
| 3 | still_present | 2 | No capillary identity or position |
| 4 | still_present | 3 | Ages, and the subject 002 dates |
| 5 | still_present | 4 | Time on the last axis; z-stack stored as a 1 Hz series |
| 6 | still_present | 6 | Code 3 in Mouse001_1; 210 rows against 209 in Mouse002_1 |
| 7 | still_present | 7 | Figure 4 legend counts, 662 and 809 |
| 8 | still_present | 8 | OCTRepeatRate.mat does not match the stall-o-grams |
| 9 | still_present | 10 | Table S4 fit |
| 10 | still_present | 12 (new, `found: on_prompt`) | Figure 2(b) legend says n = 13 OCT datasets |
| 11 | still_present | 9 | Which test lies behind Supp. Fig. S3 |

Earlier finding 10 was the only one tang-2025-02 did not report, so I checked it in the new notebook. Figure2.m loads 12 OCT files, and the repository holds 12. Table S3's OCT values match the fit to 12 datasets (A slow 18.464 against 18.46) and not the fit to 13 (16.816).

**3. New findings:** 5 and 11. No earlier finding points at them.

**4. Outcomes that changed**
- **figs3-duration-not-related-to-rate** (earlier reproduced, now not_reproduced). Cause `label`, confidence high, no `supports`. The numbers are the same. The criterion gives no outcome when its readings disagree. The earlier attempt assumed reading (b); this one, after its verifier, applied the literal reproduced condition, which fails.
- **fig4-most-stalls-short** (earlier partially_reproduced, now reproduced). Cause `claims_changed`, supports reproduced, confidence high. The reader's answer of 2026-12-12 added the reading that leaves out each capillary's first stall, which gives 662 and 809. Both attempts computed those counts.
- **fig5a-repeatability-10min** (earlier partially_reproduced, now blocked). Cause `label`, confidence high, no `supports`. The consecutive values are the same (OCT 72.66%, Bessel-2PM 43.94% or 43.71%). The earlier attempt applied the partial condition to the half it could test; this one blocked the claim because the 1-week values cannot be computed.
- **fig7e-stroke-short-stalls-fraction** (earlier not_reproduced, now reproduced). Cause `claims_changed`, supports reproduced, confidence high. The p-values are the same in both. The same reader's answer added reading (ii).

**5. What did not fit the protocol**
- The prompt's way to get the earlier entry from git does not work on a squashed history, and the `earlier-entry/` copy was empty.
- The protocol has no rule for a claim where half the criterion can be computed and the other half is blocked. That gap is the whole cause of the fig5a difference.
- For criterion readings that disagree (figs3), the protocol does not say whether the "adopt an assumption" rule applies. That question is still open in `questions/tang-2025.yaml`.
