There was one question, and the reader's answer left the claims file unchanged. All 17 claims it covers keep their earlier outcomes. The link claim `stimulus-code-link` moves from partially reproduced to reproduced, because OSF served the stimulus movies again.

The entry is locked, its check gives 0 errors, the clean-environment run passed in about 31 minutes, and the handover is built. Nothing is committed or pushed.

## The question
**Did the claims file swap the door sides of codes 12 and 14?** No. The reader confirmed that it follows the paper's Figure 2. They asked me to state the mismatch with the movies and to show Figure 2's sides as a variant.

- **The movies contradict Figure 2 in all eight rooms.** Code 12 turns right toward an open door, and code 14 turns right toward the painting. The notebook now measures this and shows the frames.
- **The main reading keeps the movies' sides**, since those are what participants saw. Figure 2's sides are run as a full variant.
- **The paper's Figure 6C result fits the movies.** OPA responds more to contralateral turns toward a door in 256 of 256 readings with the movies' sides, and in 0 with Figure 2's.
- **New finding about the paper:** it asks the authors whether panels 12 and 14 are exchanged and which sides their analysis used.

## Affected claims
Figure 2's sides would change 8 of the 17 outcomes, shown in bold.

| Claim | Earlier | Now | With Figure 2's sides |
|---|---|---|---|
| `stimulus-code-link` | partial | reproduced | fits 0 of 8 rooms |
| `fig3b-egomotion-generalize-opa-ppa` | partial | partial | **not reproduced** |
| `fig3b-egomotion-generalize-mpa-absent` | reproduced | reproduced | reproduced |
| `fig3b-egomotion-generalize-regions-no-difference` | reproduced | reproduced | reproduced |
| `fig3b-egomotion-generalize-evc-absent` (seed-sensitive) | reproduced | reproduced | reproduced |
| `fig3b-egomotion-opa-evc-no-difference` | reproduced | reproduced | reproduced |
| `fig6b-conflict-opa-ppa` | partial | partial | **reproduced** |
| `fig6b-conflict-mpa-evc-absent` | reproduced | reproduced | **partial** |
| `fig6b-conflict-regions-no-difference` | reproduced | reproduced | **partial** |
| `fig6c-contralateral-opa` | reproduced | reproduced | **not reproduced** |
| `fig6c-ipsilateral-opa-absent` | reproduced | reproduced | reproduced |
| `fig6c-contralateral-ppa-mpa` | reproduced | reproduced | **not reproduced** |
| `fig6c-ipsilateral-ppa-mpa-absent` | reproduced | reproduced | reproduced |
| `fig6c-field-by-region-absent` | not reproduced | not reproduced | **reproduced** |
| `fig6c-contralateral-evc-reversed` | not reproduced | not reproduced | not reproduced |
| `fig6c-ipsilateral-evc-absent` | reproduced | reproduced | reproduced |
| `supp-consistent-overall-regions` | not reproduced | not reproduced | not reproduced |
| `supp-consistent-overall-opa-evc` | reproduced | reproduced | **not reproduced** |

The paper's 53 claims still stand at 27 reproduced, 9 partially reproduced and 17 not reproduced.

## Other changes
- **Repeatability fixed:** the earlier record said its numbers varied slightly between runs for an untraced reason. The tissue segmentation was starting from a random seed. It now has a constant one, and the final run matched my preparatory run on every claim's statistics.
- **Small shifts everywhere:** because of that fix, statistics moved slightly in most claims, including those the question did not touch, and I updated all the texts. No outcome changed.
- **Seed sensitivity:** `fig4b-forward-scene-regions` is now marked as seed-sensitive. `fig3b-egomotion-overall-regions-no-difference` and `figs4-affordance-forward-vs-backward-absent` no longer are.
- **Two findings about the data corrected:**
  - The README finding now warns that the README points to Figure 2, which would mislabel codes 12 and 14.
  - The byte-order-mark finding now lists two malformed movie names, not one.
