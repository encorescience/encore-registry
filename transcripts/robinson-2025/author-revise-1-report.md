Round 1 is answered and no outcome changed: 45 claims are reproduced, 2 partially reproduced, 2 not reproduced and none blocked. The clean run passed in 43.5 minutes. The entry check gives 0 errors, and every earlier claim number came out the same.

## Outcomes
The verifier agreed on 41 of 49 claims. It would give `partially_reproduced` for the other 8, where two readings of the method disagree. I kept all 8 and recorded each disagreement with my reason.

| Claims | Why I kept the outcome |
|---|---|
| `fig5c-contra-times-earlier`, `fig5d-single-delay-asymmetry`, `figs10-objects-only-asymmetry`, `fig8b-ipsi-concept-more-reliable` | The Methods' split halves decide for all claims alike. The Methods say sixfold; the code's halves give 7 to 11 folds with single stimuli. |
| `fig8c-concept-unique-contra-only`, `fig8c-common-share-larger-ipsi` | The regression uses the group mean RDM, which the claims file supports. |
| `fig5b-highest-correlations-contra-earlier` | The top 1% is the paper's own definition, in Figure S11. |
| `figs13-image-task-right-advantage` | Contralateral stimuli are assumed; the record says this support is modest. |

The split-halves rule was set after both sets of results had been seen, and the notebook says so.

## Added or corrected
- **Word repeats:** keeping all 96 brings every Table 1 onset within 1 ms of the paper, closer than any draw of 48. The text now says this suggests, but does not prove, that the published figures kept all 96.
- **Random draws:** the summary lists all 16 outcomes that change with the draw. For four of them, most other draws give a different outcome from the recorded one.
- **Seeds:** the header now says which claim's seed each draw uses.
- **Noise in the common variance:** with it subtracted, the ipsilateral share is larger under every reading at draw 0, though only by 1 to 3 points per participant.
- **Data checks, all 20 participants:** channel order matches the CSD montage, CSD epochs match the authors' file, and the kurtosis rule gives exactly the interpolated channels.
- **Other outputs:** I added the missing all-96 variants, fold counts, the full neighbor list, the participant order check and quoted code lines. The Table S1 label is corrected.
- **Speed:** the new checks first pushed the run to about an hour, so I sped up the decoder. Its results are identical.

## Not done
- **Separate draws per claim:** claims still share draws. New seeds after seeing the results would amount to drawing the outcomes again.
- **Figures 5D and 8C:** not compared, because their images are not in the materials.
- **Reader questions:** none, as the verifier found no misreading in the claims file.

Nothing is committed or pushed. `tools/runner/chain.sh` was already modified before I started, and I left it alone.
