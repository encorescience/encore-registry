Cell indices count from 0 over all cells. I checked the printed outputs, the source and `tgf344.py`, and did not re-run the notebook.

## 1. Outcomes and assumptions

**I agree with all 28 stated outcomes.** The attempt record has 14 reproduced, 11 partially reproduced, 3 not reproduced and 0 blocked. They cover all 28 claims in the claims file, and each follows from its criterion and the printed values.

The `seed_sensitive` marks (10 claims) match the printed seed results.

**Assumptions (13 outcomes have `assumed: true`):**

| Assumption | Claims | Stated? | Reasonable? |
|---|---|---|---|
| Phase averaged over channels, reading (a) | fig3b-gamma-phase | Yes, with the result of (b) | Yes |
| Pairs of units, reading (a) | fig5-isi-es-similar | Yes, with the result of (b) | Yes |
| Tridesclous version and settings | methods-unit-counts and the 11 other spike claims | Yes | Yes, since the paper gives none |
| `auto` (geometrical) detector instead of the Methods' global one | The same 12 | Yes, but incompletely | Acceptable as a disclosed fallback; its stated reason leaves out sorter crashes |

**What the detector assumption leaves out.** The record says the global detector "keeps 1 to 4 TG units over the seeds ... too few to test the claims below".
- Cell 71 shows that the three untestable global seeds (0, 1 and 4) are exactly those with extra crashes: 4, 3 and 5 failed sessions.
- The two testable seeds (2 and 3) have only the two failures that `auto` also has.
- The extra failures are all in TG sessions: TG3_D1, TG2_D2, TG2_D1 and TG2_D3. They count as zero units.
- Cell 72 prints the seed-0 messages for TG3_D1 and TG2_D2 (a `TypeError`), without a cause.
- So "too few units" is partly a software failure, not only what the detector finds.

## 2. Sentences the numbers do not support

The other sentences I checked agree with the outputs, including the Summary's outcome table and the README's.

**Wrong**
- **Cell 74 and the methods-unit-counts notes:** "The authors' notebook configuration comes closest (40 and 17 found, 26 and 11 kept), with three of its four counts outside tolerance." All four are outside:

  | Count | Notebook configuration | Allowed range |
  |---|---|---|
  | TG found | 40 | 32.4 to 39.6 |
  | WT found | 17 | 17.1 to 20.9 |
  | TG kept | 26 | 26.1 to 31.9 |
  | WT kept | 11 | 16.2 to 19.8 |

- **Cells 5 and 113, and finding 18:** "one channel becomes noisy" in TG2_D2. Cell 10 shows channel 5 noisy from about 360 s, but from 1050 s the largest channel is channel 1, at about 138 uV. At least two channels are affected.

**Incomplete or overstated**
- **Cell 74, cell 113, README and the methods-unit-counts notes:** the global detector "leaves too few units to test the claims under three of five seeds". None of them mentions the crashes described in section 1.
- **Cell 107 and its notes:** "Without the two units above 50 Hz the total falls to 65.0% or less. Without TG2_D2 it is 80.0% or less, and the outcome is reproduced."
  - This holds only for the mean over sessions. Over units, cell 106 prints up to 72.7% and 89.5%.
  - The unit totals decide both outcomes: 72.7% gives "partially reproduced", and 84.2% gives "reproduced".
  - Cell 113's "falls from 100% to 65% or less" needs the same qualifier.
- **Cell 92 and its notes:** "The lead of the van Rossum distance comes from the separate PCA and from units that are probably noise".
  - The outcome does change to not reproduced, but the lead does not vanish. Without TG2_D2, VR-d still has the highest mean at every tau (73.3 against 56.4 and 45.8 at 0.05 s; cell 91).
  - Without the units above 50 Hz it still leads at two of three tau values.
- **Cell 86, its notes and finding 14:** "the paper's number fits the code better than the formula in Data S2". This is true for TG only. For WT (paper 57.2%) the formula's 70.3% is closer than the code's 82.9% (cell 85), and this is not said.
- **Cells 104 and 113, and the disc-vrd notes:** the random forest averages "about 87%" on shuffled genotypes. This holds for tau of 0.05 s and 10 s. At 10 ms it is 77.9% (cell 77).
- **Cell 69:** "The Methods and the authors' notebook disagree on the detector". The same cell says the notebook "names no detector". The difference is only in what the sorter picks by default.
- **README:** "The low-frequency findings hold, with some means outside the paper's SEM." Delta is not reproduced and slow gamma's phase fails. The notebook Summary does mention delta.
- **Finding 1:** "The band power results barely change without these channels". Outcomes and gamma hold, but theta p goes from 0.246 to 0.596 (cell 27).

**Not printed**
- **Cell 59 and its notes:** "(RF 88.9%)". Cell 58 prints only that RF is not highest under seed 1, not its accuracy.
- **Finding 2:** muscle channels "typed EEG in the rows shown". Cell 8 shows only E_E1 to E_E3, none of which is a muscle channel.

**Round-1 reasons.** All 28 are in my words, and the outcomes match.
- 20 are verbatim.
- 8 add a shortened version of a point from my problem list, and the record discloses this.
- The record also says that the spike numbers in those reasons predate the new sorts.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Detector | Mostly resolved: `global` runs in its own mode over five seeds, with steps shown (cells 71 and 72). The crashes remain. |
| 2. Noise units | Resolved: units are described (cell 73), and there are runs without units above 50 Hz and without TG2_D2. |
| 3. PCA per genotype | Resolved: stated in the conclusions, Summary and README. |
| 4. Instability | Resolved as disclosure (cells 111 and 112). The weakness itself remains. |
| 5. Adopted readings | Resolved (cells 44 and 82). |
| 6. TG3 failures | Resolved for `auto`: cause given, and a clean sort leaves no unit within the limits. |
| 7. Filter | Resolved as far as Python allows (cells 13 and 14). MATLAB is untested, and this is stated. |
| 8. TG2_D2 seeds | Resolved: sorted under every seed. |
| 9. Video | Resolved (cells 5 and 8). |
| 10. Sessions within rats | Resolved: tests per rat added. |
| 11. Claims file | Open. The record says it was put to a reader in `questions/moradi-2023.yaml`, which I do not have. Section (D) still omits the global detector. |

**What remains that bears on a conclusion:**
1. State that the global detector's low TG counts coincide with crashes, and explain or fix the `TypeError`. The choice of `auto` rests on those counts.
2. Correct "three of its four counts" to all four. The outcome does not change.
3. Say which accuracy (sessions or units) the table1-hfs figures use.
4. Correct the claim about the van Rossum lead in cell 92.
5. The spike outcomes remain weak evidence:
   - They rest on 6 WT units from 3 sessions.
   - 12 of the 24 units have over 10% of intervals under 2 ms.
   - Under the two testable global seeds, 7 and 9 of the 11 outcomes that depend on the units differ from the stated ones.

   The entry says the evidence is weak, so this needs no change of outcome.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** No finding gives `versions` or `fixed_in`.

The two closest candidates are correctly `major`:
- **Finding 1 (TG3 channels):** cell 6 shows the SDs and the 14.7% of samples at the limit. The sorter failures are in cells 71 and 72, and the band powers in cells 24 to 33, not in the cell it names.
- **Finding 18 (TG2_D2 noise):** cell 10 shows the noise, but its statement should cover the second channel.

Both change the spike analysis but are visible in the signals. Neither is misfiled, duplicated or mislabelled data.
