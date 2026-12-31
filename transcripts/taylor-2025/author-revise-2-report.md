Round 2 is written up for `taylor-2025-01`, and no outcome changed. The verifier agreed with all 33. Ten claims now carry a `proposed` outcome for round 3 to review. `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes
The authors' repository, which refused every request in the first two author runs, answered this time. It holds the paper's own font (Arial Light), the authors' phoneme data and the RDMs of all six networks. I repeated the affected tests with these:

| Claim | Verified outcome (kept) | Proposed |
|---|---|---|
| fig4-jaccard-correlation | not reproduced | partially reproduced |
| fig4-partial-wasserstein | partially reproduced | reproduced |
| fig4-h2-wasserstein-above-jaccard | not reproduced | partially reproduced |
| supp-f-prior-sensitivity | not reproduced | reproduced |
| supp-d-no-phonological-effect | reproduced | not reproduced |
| supp-d-all-channels-similar | partially reproduced | reproduced |
| fig7-invariance-no-gain-poi | not reproduced | reproduced |
| the three fig8 claims | blocked | reproduced |

Two proposals are weak:
- **supp-d-all-channels-similar:** passes by 0.0002 or less, and half of the draws fall on the other side.
- **fig8-deep-not-final-layers:** holds in 8 of 12 cases, but only 2 of 6 in the later window.

## Added
- **New notebook:** `arial_light_and_networks.ipynb`, with its helper `authors_repo.py`, shows the analysis behind every proposal.
- **Averaged samples:** the authors' neural RDMs match samples averaged over time, with four letters mislabelled, in all 15 participants. The Methods say the samples are concatenated.
- **Two new findings:** the mislabelled letters, and a stored Jaccard variant that mixes two fonts.

## Corrected
- The wording and numbers the verifier flagged are fixed, and the stand-in font is now named as a second cause of the failures.
- Some figures move by about 0.001 between runs with the same code; the Jaccard peak, for example, is 0.1204 or 0.1205. The text gives this run's values and says that they move.

## Not done as asked
- **`entry.py all` did not finish as one command.** It needs about 2 h 50 min, over the 2-hour limit for one command, and my background attempt was killed. I ran the four notebooks separately with the same command, in the environment `entry.py` had built. All passed, in 33 to 52 minutes each.
- **The next `entry.py` run will execute everything again.** There is no clean-run stamp, and I wrote `executed/taylor-2025/result.json` by hand from the real results.
- **I edited text after the run.** The number corrections changed only notebook text; the code is identical to what was executed.
- **The code's ICA variant (V3) was not run with Arial Light.** The new notebook says so.

`tools/runner/chain.sh` was already modified when I started, so check it before committing.
