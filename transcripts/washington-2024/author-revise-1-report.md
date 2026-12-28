I've revised the attempt to answer the round-1 report. The final `entry.py all` run passed in 23 minutes with no errors, and the conclusions match its output. Nothing is committed or pushed.

**Totals:** 2 reproduced, 12 partially reproduced, 6 not reproduced, 20 blocked. In round 1 these were 1, 10, 5 and 24.

## Outcomes that changed

| Claim | Round 1 | Now |
|---|---|---|
| `fig3-correlation-counts` | not reproduced | partially reproduced |
| `fig3-pcc-rsc-lapc` | partially reproduced | reproduced |
| `fig3-dmln-auditory-networks` | blocked | partially reproduced |
| `figs24-seed-occipital-control` | blocked | partially reproduced |
| `fig3-left-networks-not-interconnected` | blocked | not reproduced |
| `fig3-cgcn-mgb-negative` | blocked | not reproduced |

The last four are the outcomes the verifier proposed.

**Disagreement kept:** I left `fig3-acc-pcc-rsc-connectivity` as reproduced, where the verifier would say partially. It now holds under the paper's own normalization route (Z 0.351, P 0.030).

## What was corrected or added
- **Normalization:** the main analysis now follows the paper's route, using a template rebuilt from the deposited T2 scans of 13 bats. I adopted it before seeing any network from it. The two earlier approaches are kept as variants.
- **Networks:** slow drifts are now removed voxel by voxel, as the paper describes. The position I had used for IC-SC was wrong and is corrected, and Te-OC-IC may now match on either side.
- **Noise runs:** the deposited runs are neither smoothed nor normalized, so nothing is smoothed twice, and their maps are now carried to the template. Cluster P values at T = 1 are not valid: pure noise passed in 78% of maps. No outcome relies on them now.
- **Requested outputs:** I added the headers, maps, distance tables, seed results for the variants, and FDR over 55 pairs. The round is recorded under `verifications`, and one new question for the authors is at the end of the findings.

## For round 2 to look at
- **Both reproduced claims are fragile.** The posterior component they rest on may blend PCC-RSC-IC-Hpc with MidCC-Amy. For `fig3-pcc-rsc-lapc`, P is 0.0405 and no variant agrees.
- **Seven claims use a network that only the variants find.** I set the rule for this before seeing the outcomes, but chose how to apply it afterwards. The other reading would block `fig3-left-networks-not-interconnected` and `fig3-cgcn-mgb-negative`.

## Not done
- The tSNR gap is still unexplained: about a third of the paper's value.
- The 16 s silent start of the noise runs is still an assumption, and the direction of all three noise results depends on it.
- Regions cannot be named without the authors' delineations.
- I added no question file, because the verifier found no misreading of the paper that changes an outcome.
