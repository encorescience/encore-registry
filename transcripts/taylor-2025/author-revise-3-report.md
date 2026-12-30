**No outcomes changed in round 3 for `taylor-2025-01`.** The verifier agreed with none of the ten proposed changes, so every outcome stays as verified and all ten proposals stand.

The reason is the same for all ten: the authors' server refused the re-execution (HTTP 403), so no executed output shows the analysis behind the changes. The verifier called this a lack of evidence, not evidence that the proposals are wrong. The server refused my run too, so I could not add the missing output.

| Claim | Outcome (kept) | Proposal that stands |
|---|---|---|
| fig4-jaccard-correlation | not reproduced | partially reproduced |
| fig4-partial-wasserstein | partially reproduced | reproduced |
| fig4-h2-wasserstein-above-jaccard | not reproduced | partially reproduced |
| supp-f-prior-sensitivity | not reproduced | reproduced |
| supp-d-no-phonological-effect | reproduced | not reproduced |
| supp-d-all-channels-similar | partially reproduced | reproduced |
| fig7-invariance-no-gain-poi | not reproduced | reproduced |
| fig8-anns-similar-to-wasserstein | blocked (other) | reproduced |
| fig8-architectures-compared | blocked (other) | reproduced |
| fig8-deep-not-final-layers | blocked (other) | reproduced |

**What I changed**
- **Record:** round 3 is under `verifications` with ten results, and each proposal's reason now carries the verifier's view.
- **Unsupported statements:** the outcome notes no longer cite results from the paper's own font or the authors' neural RDMs.
- **Findings:** the mislabelled letters and the two-font distance table are now marked as not confirmed. The averaging and excluded-epochs findings now point to cells that did run.
- **Notebooks and README:** both say the ten changes were reviewed and not agreed. In the fourth notebook, the numbers in the text are labelled as seen in the third author run only.

**Run:** all four notebooks passed with `entry.py all`, and the entry's checks give 0 errors. The fourth notebook computed nothing, because the server refused.

**Still open**
- Two figures in the notebook text differ slightly from this run: a Bayes factor of 508 (now 504) and a Roboto Light count of 57 bins (now 56). No outcome is affected, and the record gives both values.
- The round 2 responses that say the paper's own font "gives the same outcome" are left as written. The round 3 entry says that no executed output shows this.
- Settling the proposals needs a run in which the server answers, or a public copy of the authors' files at the cited commit.
