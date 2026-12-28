# Verifier report, round 2: doi:10.1093/cercor/bhaa233 on EBRAINS 3GMJ-FEZ v1

I read the printed outputs and did not re-run anything. Cell numbers are those of the present notebook. Both the claims file and the attempt record have 32 claims, with the same ids. The record gives 29 reproduced, 2 partially reproduced and 1 not reproduced. Five outcomes are marked `assumed: true`.

## 1. Outcomes and assumptions

**I agree with all 32 stated outcomes.** Each follows from its criterion and the printed output. These need comment:

| Claim | Outcome | Comment |
|---|---|---|
| spatial-random | partially reproduced, assumed | Agree (cells 36–38). The assumption (orthogonal counting frame) is stated and reasonable, because the descriptor sentences in cell 34 support it. It departs from the reading the claims file finds better supported. That reading gives 11 of 24 (`imaged`) or 1 of 24 (`enclosing`) with the first corrections, both not reproduced. The record and cell 39 say so. |
| ss-shape-size-not-significant | not reproduced | Agree (cell 82). Both units give a significant ANOVA, so no assumption is needed. It is marginal on case means. |
| as-size-by-shape-layers-similar | reproduced | Agree on the criterion's test (MW, smallest P 0.114, cell 85). The Methods' own rule would pick a t-test for fragmented AS, giving P = 0.043 and 0.046 (cell 133), so this outcome is fragile too. |
| targets-layer2, joint-type-target-layer2 | reproduced, assumed | Agree (cells 91, 105). The assumption (note-based spine heads) is stated and reasonable. Without it both are partially reproduced. |
| neck-as-smaller-layer2 | reproduced, assumed | Agree (cell 121). The unit assumption (case means) is stated and comes from the claims file. The record says the printed P < 0.0001 for perimeter speaks against it. |
| target-as-size-similar-layer3 | reproduced, assumed | Agree (cell 124). Same assumption. The outcome depends on it and on one neck synapse, and both are stated. |
| spine-head-multiplicity | partially reproduced | Agree (cells 114, 116, 117). The "dos cabezas" reading is stated as an assumption. The outcome is the same without it, so the missing `assumed` flag is right. |

The other target claims also use the note-based heads. They pass with tags only where that is shown (cells 94, 98, 101, 108, 111, 121, 124, 137), so they are correctly unflagged.

**Claims file against the paper:** I found no misreading that changes a test.

## 2. Sentences the outputs do not support

None of these changes an outcome.

**Notebook**
1. **Cell 139 (Summary):** "SS sizes do differ between shapes by the paper's test, in at least one of four comparisons."
   - The record itself says the paper names no test for SS.
   - Cell 83 says one variant has no significant comparison.
   - Better: "by the ANOVA of the same paragraph, marginally on case means".
2. **Cell 139 (Summary):** "The percentages of synapses per spine head match counts of synapses, not of heads." Only seven of nine values match (cell 116). It should say "mostly match".
3. **Cell 10:** "The synapses in the `.seg` archives are those of the tables, with the same types, except in the adaptive-frame archives of three stacks." The code in cell 9 hides any archive that lacks only one synapse, so exact agreement is not shown. The same applies to "The orthogonal-frame archives of the same stacks agree with the tables."
4. **Cell 21:** "The mean density is 0.411 (II)". Cell 20 prints 0.4115 and cell 23 prints 0.412. The record's `measured` value and notes repeat 0.411.
5. **Cell 86:** "(both for fragmented synapses, 13 and 14 of them)". Layer III has 15 fragmented AS (cell 58), of which 14 have an area. The record words this correctly.
6. **Cell 33:** The sentences on the comparison with spatstat ("G and K agree closely", "gave the same outcome as here") rest on work outside the notebook. They are labelled as such, but no output shows them. The record's notes and response repeat them.

**README**
- "Three outcomes are fragile." This leaves out `as-size-by-shape-layers-similar`, which changes under the Methods' own rule (cells 133–134).
- "the section counts and stack volumes against the Methods". The section counts match exactly. The raw volumes do not: totals are 5482 and 5501 against 5445 and 5466 um3 (cell 5). The gap is under 1%, but no text mentions it.
- "It takes about seven minutes" is not printed. Cells 1 and 36 show 23 s and 287 s.

**Attempt record notes**
- Apart from 0.411 and the spatstat sentences, the numbers match the outputs.
- "Three AS and two SS of the counting frame without a target tag" is repeated as a deviation under single-layer claims, but it is the total of both layers. Layer II has one AS and two SS, and layer III has two AS (cell 13).

**My round-1 reasons in the record**
- They are mostly verbatim or fair condensations, and all 32 agreements are recorded correctly.
- **`spatial-random` needs correcting:**
  - It omits that the claims file prefers all synapses in the stack's box, and that this reading, taken literally, is not reproduced.
  - It omits that most of that misfit is built in by the blank borders, and that `imaged` straddles the boundary of 12.
  - It drops "This is my inference" from the remark on Supplementary Figure 2.
- **`neck-as-smaller-layer2`** omits that the preference for case means is the claims file's assumption. This is minor.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 spatial readings | Resolved. All four readings, the chance probabilities, the per-stack failures and the descriptor sentences are shown (cells 34, 36–39). |
| B2 SS size by shape | Resolved in cells 82–83 and the notes. The Summary sentence still overstates it. |
| B3 note-based targets | Resolved. Cell 14 says the match with Table 5 is not independent support. |
| B4 ANOVA unit | Resolved. The variant without the AB3 neck synapse is added (cell 124) and the conflict between units is stated. |
| B5 "dos cabezas" and links | Resolved. Links are counted and a joined-heads variant is run (cells 114, 117). |
| B6 fixation artifact | No action was needed. It is stated. |
| B7 test choice | Resolved (cells 133–134). |
| B8 the 154 matches | Resolved. The other 23 stacks give 98 to 187 (cell 11). |
| B9 spatstat equivalence | Partly resolved. The comparison is described but not shown. |

**What remains that bears on a conclusion**
- **`spatial-random`:** which points and window the authors used. Only the authors can settle this.
- **`neck-as-smaller-layer2` and `target-as-size-similar-layer3`:** the unit of the ANOVA. Only the authors can settle this.
- **`as-size-by-shape-layers-similar`:** its dependence on Mann-Whitney over the t-test should be in the README's list of fragile outcomes, and ideally in cell 86.
- **Summary, cell 139:** the SS sentence should be reworded.

## 4. Critical findings

**No finding is rated `critical`.** Of the 14 findings, two are `major`, four are `minor` and eight have no severity. I would not raise any to `critical`:

- **Finding 1 (uncorrected sizes and volumes, `major`):** cell 5 shows the constant ratios of 0.93 and about 0.966. The deposited values are valid raw measurements, and the size claims pass uncorrected. `major` is acceptable.
- **Finding 2 (`.seg` versions, `major`):** cell 9 shows the counts for all three archives and the six type differences. Comparing with the tables exposes the problem. `major` is right.
- **Finding 3 (misnamed tables, `minor`):** cell 11 shows it. The folder and the frame file both give the right layer, so the error is evident. `minor` is acceptable.
