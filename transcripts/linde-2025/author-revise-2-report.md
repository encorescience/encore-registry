Round 2 of `linde-2025-01` is answered and recorded. The final full run passes on all three notebooks (22 s, 112 s and 729 s), and the entry check gives 0 errors. Nothing is committed or pushed.

## Outcomes
No outcome changed, and none is proposed for change. The verifier agreed with all 56: 38 reproduced, 4 partially reproduced, 6 not reproduced and 8 blocked. No finding is rated `critical`.

## Corrected
- **Figure 1b, PV firing rate:** the main reading is now the Methods' rule for PV cells, with a binomial test of the pulse response within 1.5 mm. It gives p = 0.010 with 25 control and 9 KO cells. The rule from the authors' code is now a variant.
- **Two KO recordings (Figure 1h):** the text no longer says they have no evoked response. It now says the LFP (local field potential) falls to the end of the window, with baseline drift as a likely but unproven cause. Finding 5 is reworded to match.
- **Figure 1i, j:** the conclusion now gives both small KO peaks (66 and 71 Hz) and says the peak rule fails at a prominence of 1 point.
- **Assumptions:** those for Figure 1f, the water maze and task learning are now stated in full in the notebook and the record.
- **Other wording:** I corrected the README and data-check sentences on depth, responding recordings, the laser and duplicate files. Finding 3 now cites the cells that support it.

## Added
- **Processor test:** the clustering is repeated with an older processor's instructions, and all 22,292 nuclei stay in the same clusters under all five seeds. This covers one machine only and starts after the filters and doublet scores, so the claim that "every machine" gives the same clusters is gone.
- **Other outputs:** a response test for each recording, LFP dips and slopes before onset, and more depth ranges.

## For the next reader
The added depth ranges showed that two reproduced claims depend on taking V1 as the top 1.5 mm:

| Claim | Over the whole probe |
|---|---|
| Figure 1f, lower visual peak in KO | No difference (p = 0.67) |
| Extended Data Figure 1c, lower ROC area in KO | Reversed, KO higher (p = 0.0034) |

My earlier note that Figure 1f did not depend on depth was wrong and is corrected. Both outcomes stand because the claims are about V1.

## Not done
- **CellChat port:** it is still not run against the R package, because R is not available here.
- **Verifier's round-1 numbers:** why they differed is now described as likely due to processor arithmetic, but not shown.
- **LFP amplitude:** the fivefold difference from Figure 1h is still unexplained.
- **`questions/linde-2025.yaml`:** not created, because the verifier found no place where the claims file misreads the paper.
