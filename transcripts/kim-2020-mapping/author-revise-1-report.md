The round 1 revision is done. `entry.py all` finished with 0 errors and the notebook passed in 223 s. The conclusions match the new numbers, and all 65 claims are recorded under `verifications`. Nothing is committed or pushed.

**Outcomes that changed (4)**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3e-tac1-no-size-difference` | not reproduced | reproduced | With corrected diameters, adjusted p is 0.17 under the ANOVA reading adopted before the review. The strictest reading gives 0.74 and the most lenient 0.047, so it still depends on the reading. |
| `fig13a-pirt-nts-subnuclei` | blocked | reproduced | Brightness can be measured on the 2x sections, as the verifier noted. |
| `fig13b-5ht3-nts-subnuclei` | blocked | partially reproduced | The group order holds, but one subnucleus (SolM) is labelled in only 1 of 3 mice. |
| `fig13c-trpv1-nts-subnuclei` | blocked | partially reproduced | The group order holds, but the neuron part is not confirmed without a Nissl stain. |

The tally is now 14 reproduced, 10 partially reproduced, 11 not reproduced and 30 blocked.

**Corrected**
- **Diameters:** each soma is now outlined at half its own peak, tested on discs of known size. Most size differences between neurons with and without TRPV1 disappear among equally bright neurons, except in TRPV1-tdT.
- **Medulla:** a structure counts as labelled only if it is brighter than the adjacent reticular formation, and Sp5 is now its superficial band. The Sp5 failure in `fig11-tac1-medulla-widespread` is still there, so it is not a placement error.
- **Neurons in DMX and 12N:** these are now found at full resolution and shown in crops.
- **Fig. 12C:** the overlay is redone at true section size, with the by-eye reading recorded.
- **Wrong statements:** for example, a stricter TRPV1 limit does bring the Pirt-tdT shares into the paper's range.

**Added**
- Results from the 20x TRPV1 fields and the whole 10x ganglia; `fig6a-trka-jugular-trkb-nodose` now rests on the whole ganglia.
- Stricter second-label limits and one-to-one double-label counts.
- Overlays of all 24 ganglion images and all 19 medulla mice.
- Medulla results without the obex offset. Without it, `fig12ab-pirt-5ht3-throughout-nts` and `fig13a-pirt-nts-subnuclei` would both be not reproduced.

**Not done, and why**
- **Full count by eye:** I counted only six small crops, knowing the paper's percentages. The automatic rule found 70% of the clear neurons and called more of them TRPV1+ than I did (85% against 56%). I kept the rule because it was fixed before testing.
- **Neuron identity:** this cannot be confirmed without Nissl-stained sections, so `fig13a-pirt-intrinsic-neurons` and `fig13d-tac1-intrinsic-neurons` stay blocked.
- **Questions file:** none was added, because the verifier found no misreading of the paper. The two criteria it called ambiguous are noted in the record.
