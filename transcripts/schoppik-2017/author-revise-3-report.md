Round 3 is applied. One outcome changed and no proposals stand.

**Outcome changed**
- `text-ascending-only` goes from not reproduced to **blocked (`metadata_insufficient`)**. The verifier agreed with this, the only proposed change, so I removed `proposed`.

The record now stands at 23 reproduced, 0 not reproduced and 9 blocked. No other outcome was touched.

**Wording corrected after the verifier's report** (notebook and record, and the README where it applies)
- **Cell 15:** the untraced fibre is now called a probable branch, with the reasons for doubt. It could be a second neuron's axon.
- **"Nothing joined":** the text now says the measure looks only at the elbow and was not tested on a known branch. The statement that most neurons only ascend carries the same limit.
- **Cells 24 and 25:** the notebook now prints what `c099.tif` and `c101.tif` hold. They contain only 0 and 255, and their 705 and 646 lit voxels are exactly those of the `.traces` files. They are masks of the tracing, so the finding that these cells have no raw stack holds.
- **Inclusion rule:** the Methods sentence that axons had to be traceable "unambiguously throughout its entirety" is now quoted beside the questions to the authors.

I also removed the sentence "A failure to reproduce here may be a failure of this attempt" from the README and the notebook summary. The protocol asks for it only when an outcome is not or partially reproduced, and none is now.

**Record and run**
- Round 3 is recorded under `verifications` with one result for the claim reviewed.
- `python tools/entry.py all entries/schoppik-2017` passed with 0 errors; the notebook took 22 minutes. The main numbers I spot-checked in the new outputs match the conclusions.
- Nothing was committed or pushed.
