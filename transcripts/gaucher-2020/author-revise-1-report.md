The round-1 revision of `gaucher-2020-01` is finished. The entry re-ran clean (0 errors, notebook passes in about 50 s), and the conclusions match the new numbers. Nothing is committed.

The record now has 8 claims reproduced, 6 partially reproduced, 1 not reproduced and 38 blocked.

**Outcomes changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig1cd-example-field` | partially reproduced | blocked (`metadata_insufficient`) | The verifier was right that my choice of Harambe 6 had no good basis. Tone range, depth, field width and placement images don't identify ferret 1. Both candidate fields are now shown, and they would give different outcomes. |
| `fig5s4bc-all-neurons-local` | blocked | reproduced | `miceCumulativeDistribution.svg` holds one step per neuron or tie: 810 + 331 + 690 neurons, matching the 1831 in its all-neurons curve. Mean scatter rises 2.98, 3.29, 4.35 oct/mm in mice. These are the authors' own distances, and in mice the single-to-double step is not significant (p = 0.1). |
| `fig5s4a-all-neurons-class-proportions` | blocked | partially reproduced | The species difference and the ferret condition hold. The share of complex neurons among sensitive mouse neurons cannot be tested, and the notes say so. |

The verifier had given "blocked" for the last two as they were presented, so round 2 should look at those changes closely.

**Added or corrected**
- **Hz or octaves:** Hz is now stated as the adopted assumption before any correlation is tested. It applies to both `fig4c2` and `fig4c3`.
- **Global gradient:** with each ferret's mean taken out, the gradient disappears for single-peaked and complex neurons. This is now a stated caveat.
- **The 20 extra flagged neurons:** removing 20 at random would make `fig2c` reproduced in 31–40% of draws. It puts `fig4c4` within tolerance in 44–53% of draws. Both outcomes stay partial and are described as fragile.
- **Other output the verifier asked for:**
  - evidence for the direction of the tonotopic axis;
  - the script lines the analysis relies on;
  - the full contents of `utils.zip`;
  - Elsa's block in `goodAreas.m`;
  - all 646 double-peaked neurons for `fig4s2d`;
  - what `FRA_proportions.svg` shows (all neurons, so it doesn't help the blocked claims).
- **Findings:** I added three at the end of the list: Elsa's unlisted third field, the spread of field depths, and inconsistent ferret numbers in the paper. None is rated critical.

**Not done**
- **Unresolved mismatches:** the 20 extra neurons, the low agreement between automatic and visual classes, the field widths and the depth spread can't be explained from the deposited files. They are reported as they stand.
- **Reader question:** I added none, because the verifier found no misreading in the claims file.
