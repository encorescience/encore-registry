The round-2 revision is finished and no outcome changed: 29 claims reproduced, 2 partially reproduced, 1 not reproduced, none blocked. The verifier agreed with all 32 outcomes, so nothing is under `proposed` and no third round is needed. The final `entry.py all` run passed with 0 errors (notebook 487 s). In the revised notebook, the numbers that were already printed are the same as before.

**Outputs added**
- **`.seg` archives:** every archive that differs from the tables is now listed; the old code hid those missing a single synapse. This turned up a fourth stack that differs, AB1 layer II stack 3: both its archives have a synapse 7 where the tables have a 6. The notebook text and finding 2 are corrected.
- **Fragmented AS between layers:** the t-test that the Methods' own rule would pick is now printed beside the claim (P = 0.043 for area, 0.046 for perimeter). `as-size-by-shape-layers-similar` is now called fragile in the notebook, the README and the record.
- **Raw stack volumes:** the notebook now shows that they are 0.7% and 0.6% above the paper's totals. I don't know why.
- **Running time:** the notebook prints it, and the README now says seven to eight minutes.

**Text corrected**
- Layer II density is 0.412, not 0.411.
- The Summary sentences on SS size by shape and on synapses per spine head no longer overstate the result.
- The counts of fragmented AS and of synapses without a target tag are now right for each layer.
- The round-1 reasons for `spatial-random` and `neck-as-smaller-layer2` now include what they had left out.
- I also found one the verifier missed: for `target-as-size-similar-layer3`, P is 0.895, where the text said 0.90.

**Not done, and why**
- **Comparison with spatstat:** it is still not shown, because the locked environment has no R. I removed the statements that spatstat agrees, and kept the note that its F function is computed differently.
- **Questions for a reader:** none added, since the verifier found no misreading that changes a test.
- **Critical findings:** none is rated `critical`, so the round has no `findings` entries.
- **Open questions:** only the paper's authors can say which synapses and volume the spatial analysis used, and which unit the ANOVAs used. Both are recorded as findings.

Nothing is committed. `git status` also shows untracked names such as `.bashrc`, `.idea` and `scripts`; these are sandbox placeholders, not my files, and should not be committed.
