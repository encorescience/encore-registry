## Verification, round 3: doi:10.7554/elife.59816 (Dryad 8cz8w9gnj, version 89894)

The claims file has 71 claims and the attempt record has 71 outcomes. One outcome carries a `proposed` change, so this report covers only that one. I read the notebook's code and printed outputs, the record, the claims file and the paper. I did not open the data or re-run the notebook. Cell numbers are indices in the notebook.

| Claim | Proposed outcome | Agree? | Different outcome | Reason |
|---|---|---|---|---|
| fig4i-hemispheric-bias | blocked, metadata insufficient (now partially reproduced, assumed) | **Yes** | None | Cell 44: the criterion needs a contralateral majority, which depends on which angle each `borderMap` row stands for. Neither the file nor the paper settles that. Plausible layouts give all three outcomes. |

### Checks

**The numbers derive from the data.**
- Cell 44 takes each cell's preferred row from the maximal bin of `borderMap` and computes the means, tests and shares from it.
- Every figure in the proposal's reason matches the output.
- The sixteen readings on the mean map divide as stated: one reproduced, three partially reproduced and twelve not reproduced.
- The means and shares agree with each other under the shifts and reversals of the axis.

**The criterion is now applied as written.**
- `verdict` requires Kuiper p < 0.05 and more than 50% contralateral in both hemispheres for "partially reproduced". It adds both Rayleigh tests and both means for "reproduced".
- Midline cells count against the majority. The even split I objected to in round 2 no longer decides anything.
- On row 8 the left has 33 of 66 cells, which gives not reproduced.

**The outcome depends on the undocumented axis.** These are the mean-map results under the adopted reading of the seven days:

| Row straight ahead | As stored | Reversed |
|---|---|---|
| 8 | -154 and 41 degrees, 50 and 63% contralateral: not reproduced | 35 and 24%: not reproduced |
| 12 | 116 and -49 degrees, 24 and 19%: not reproduced | -116 and 49 degrees, 59 and 67%: reproduced |
| 4 | -64 and 131 degrees, 59 and 67%: partially reproduced | 24 and 19%: not reproduced |

**The change was not made to reach a result.**
- It does remove a likely "not reproduced", so I checked for that motive.
- The doubt about the axis dates from round 1, before the literal criterion was applied.
- The proposal also declines the one mean-map reading that gives "reproduced".
- My round-2 "not reproduced" was conditional on row 8, an axis I called poorly supported. It is not a sound verdict on the paper.
- I see no field in the file, as the notebook describes it, that would fix the axis. It has no positions, head directions or preferred head directions.

### Corrections to the reasoning

None of these changes my agreement.

1. **"Neither the paper nor the file gives the sense" is too strong.**
   - Methods, "Border rate maps", gives "0° for the east wall, 90° for the north wall", so allocentric angles grow counterclockwise.
   - The order of the subtraction between heading and wall is not stated, so the egocentric sense stays open.
   - The natural reading, wall minus heading, makes positive angles left. That favours the maps "as stored".
   - On that reading, rows 8 and 12 give not reproduced and row 4 gives partially reproduced. The outcome is still not determined.
   - It also counts against row 12 reversed, the only mean-map reading that gives "reproduced". Cell 45 and the record should cite this passage.
2. **"No passage behind it" for row 8 needs a qualification.**
   - The printed means and the paper's statement of a contralateral bias imply that the printed angles have 0 ahead and positive to the left.
   - Row 8 is right if the file uses that same frame. Its right-hemisphere mean of 41 degrees equals the printed 41.
   - This is not independent support, because it uses the result being tested. It should still be mentioned.
3. **"The parts that need no axis hold" is true only under the adopted reading of the seven days.** With those days left out, the last map gives Kuiper p = 0.13 and left Rayleigh p = 0.51. The notes and cell 45 say so, but the proposal's reason does not.
4. **The empty bins point to a row the text does not discuss.**
   - The gap centres on row 6.1 (cell 13). If it marks "behind", then row 14 is ahead.
   - Cell 44 gives partially reproduced for row 14 reversed and not reproduced as stored. The sense again decides the outcome.

### Claims file

- **Misreading:** I found none that affects this claim.
- **Omission:** the criterion derives its sign convention from the paper's statement that the bias is contralateral. It does not mention the Methods sentences on east, north and the 90 degree shift, which bear on how the deposited maps are laid out.

### If the change is accepted

- The record will have 10 tested and 61 blocked claims: 43 data missing and 18 metadata insufficient.
- The counts in cell 0, the summary in cell 53 and the README table need updating.
- The axis-free results should stay in the notes.
- The two questions to the authors, on the angle of each row and the sense of the angles, are the right ones. The answers would let the claim be tested without new data.
