The verifier agreed with both proposed changes, so I applied both and no proposals are left. `python tools/entry.py all entries/racz-2025` finished with 0 errors and all three notebooks passing. Nothing is committed.

## Outcomes changed

| Claim | Before | Now |
|---|---|---|
| `fig4-da-variability-reduced` | partially reproduced | **not reproduced** |
| `fig4-vn-tendency` | reproduced | **partially reproduced**, now marked as resting on an assumption |

The other 14 outcomes are unchanged. Both changed claims now point to `ica_learning_rate.ipynb`, which decides them. Round 3 is recorded under `verifications` with one result for each claim.

## What the verifier asked for
- **Dorsal attention network (DA):** the notebook now shows which test was selected and gives the t-test beside it.
    - The Mann-Whitney test was selected in every run, as the verifier inferred. It gives p = 0.082 with filter (a) and 0.054 with (b).
    - **The t-test the paper reports gives p = 0.037 and 0.023, which would be partially reproduced.** The claims file's rule selects the test, so the agreed outcome stands. The notebook, record and README all say this.
- **Visual network (VN):** the record lists the outcome under each of the five seeds, and "not reproduced" is the most common. It also says that filter (b) would give reproduced.
- **Both claims:** the text says filter (b) has only one seed at the corrected learning rate, and that the authors' preprocessed EEG still gives the paper's results.
- **Restart factor:** the change from 0.8 to 0.9 is now stated in the notebooks, the helper and the deviations of these two claims. I did not add it to the deviations of the 12 other ICA claims, because you asked for no other changes there.

## Also worth knowing
- **Last digits moved:** this run was on a different processor, which shifted some ICA results slightly. I updated the numbers in the notes, some `measured` values and the notebook conclusions to match, including for claims whose outcome did not change. A run on another processor may shift them again.
- **Not my changes:** the edits to `tools/build_site.py` and `tools/site_assets/list.js` were there before I started, and I left them alone.
