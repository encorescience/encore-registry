The round-1 revision of `meng-2026-01` is finished, and one outcome changed. The final `python tools/entry.py all entries/meng-2026` run passed (26, 19 and 1 minutes). I checked the V1 and M1 conclusions against its outputs. Nothing is committed.

## Outcomes
The record now has 52 reproduced, 9 partially reproduced, 8 not reproduced and 9 blocked.

| Claim | Change |
|---|---|
| `fig4a-gene-counts` | Partially reproduced to **not reproduced**, as the verifier found. The counts are 274, 217 and 57, against 322, 269 and 53. |
| `v1-nemo-link` | Kept as reproduced, where the verifier gave partial. All 13 T-types are now shown, and 12 are within 10%, which meets the 90% rule. |
| `figs4g-cge-stronger-dadap`, `figs7-cacna1h-only-lva-gene` | Same outcome, now marked as resting on an assumption. |
| `figs8de-bk-genes` | Same outcome, no longer marked as resting on an assumption. One variant sits just under the limit (R2 0.2997 against 0.3). |

For the two `fig6e` claims we agree on blocked but not on the reason. I kept `other`, because the data exist at CNGB but could not be reached.

## An error of mine
The verifier's numbers differed slightly from my record because of a fault in my code. In 54% of V1 cells several sweeps have the same current, and my sort left their order to the computer. The first recorded sweep is now used, and all V1 numbers were regenerated. The paper's V1 script has the same weakness, so I added it as a finding.

## Corrected or added
- **VIP and SNCG cells (B2):** the notebook now says these are not the paper's cells (177 and 56, against 38 and 11).
    - With the paper's cell numbers, all five relations in `figs4a-f-four-subtypes` are significant in every random draw, which would be partially reproduced.
    - I kept not reproduced, because the paper does not say how its cells were chosen. This is a new finding.
- **M1 onset bursting (B3):** I added the script's missing limit of 4 times rheobase. The script reading now gives 21.3, 13.3 and 12.3%, close to the paper's 18.7, 12.4 and 13.0%. The main reading is still partially reproduced.
- **Prevalence filter (B4):** the version in the Methods is now the main reading, with the per-class filter shown beside it. No outcome depends on which is used.
- **Duplicate recordings (B9):** the search now runs in the notebooks over every file of both dandisets. It finds only the four known pairs.
- **Smaller points (B5 to B8, B10):** the script port, the check against lmfit and the notes are corrected. The searches for the blocked data are now shown.
- **Figures:** example voltage traces and fitted bursting curves are added.
- **Questions for a reader (B11):** two are in `questions/meng-2026.yaml`.

## Not done
- I could not find out why the paper has fewer VIP and SNCG cells, or why its script gives about three times (SST) and eight times (PV) the printed V1 bursting fractions. Both are recorded as questions for the authors.
- The S1 and macaque claims stay blocked. DANDI:001776, from the same laboratory, holds only marmoset cells.
- `tools/build_site.py` and `tools/site_assets/list.js` were already modified before I started, and I left them alone. Check them before the workflow commits.
