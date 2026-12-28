**1. Outcomes and assumptions**

I agree with all 16 stated outcomes. Cell numbers are those of the current `reproduce_racz_2025.ipynb`; "controls" is `preprocessing_controls.ipynb`.

| Claim | Outcome in record | Agree | Basis |
|---|---|---|---|
| table1-groups-matched | reproduced | yes | Cell 29 |
| table1-clinical-characteristics | reproduced | yes | Cell 32 |
| methods-rejected-components | partially_reproduced | yes | Cell 38: no group difference, all three means out of tolerance |
| fig1-representative-slopes (assumed) | not_reproduced | yes | Cell 45: F5 is significant in all ten runs, 0 of 8 slopes in tolerance |
| fig3-bimodality-hc | not_reproduced | yes | Cell 41: 55 channels, not 36 |
| fig3-bimodality-sz | not_reproduced | yes | Cell 41: 55 channels, not 35 |
| fig3-bimodality-topography (assumed) | not_reproduced | yes | Cell 48: fraction 1.00 in every region |
| mean-slopes-no-group-difference | reproduced | yes | Cell 51 |
| broadband-no-group-difference | reproduced | yes | Cell 54 |
| fig4-da-variability-reduced | partially_reproduced | yes, fragile | Cell 57: unadjusted p above 0.05 in 4 of 10 runs |
| fig4-vn-tendency | reproduced | yes | Cell 60: one of ten runs disagrees |
| fig4-sm-tendency | not_reproduced | yes | Cell 63: p above 0.05 in all ten runs |
| fig4-val-fp-dmn-not-significant | partially_reproduced | yes | Cell 66: DMN mean in SZ out of tolerance in all ten runs |
| fig4-topography (assumed) | partially_reproduced | yes, under reading (a) | Cell 69 |
| figs1-low-range-variability-no-difference | reproduced | yes | Cell 72 |
| fig5-da-variability-panss-positive | not_reproduced | yes | Cell 75 |

Assumptions:
- **Outcomes marked `assumed: true`.** All three assumptions are stated in the record and are reasonable:
  - the Figure 3 test stands for "roughly equal";
  - regions are read from 10-10 names;
  - for fig4-topography, filter reading (a) is adopted. The record says (b) would give reproduced.
- **Marking in the notebook.** Only fig4-topography is marked as assumed there. The conclusions in cells 46 and 49 and the summary table in cell 77 do not mark fig1-representative-slopes or fig3-bimodality-topography. The claims file asks for this.
- **Figure 5 mean filling.** It is now stated. Complete cases give the same outcome, so leaving `assumed` unset is defensible.

I found no place where the claims file misreads the paper.

**2. Sentences the outputs do not support**

The other numbers I checked in the conclusions, summary, README and notes match the outputs. The exceptions are below.

*Bearing on an explanation*

1. **Cell 64:** "so the difference lies in the components removed."
   - With the authors' filters and this attempt's own ICA, SM has p = 0.0096 (cell 63). The SZ median is 0.0815, just out of tolerance.
   - Controls cell 9 gives SM p = 0.0032 to 0.2825 over five seeds.
   - Own ICA therefore does not by itself remove the SM tendency. Neither cell 64 nor the record's SM note mentions this.
2. **README:** "With the filter's gain taken out, the raw EEG shows the paper's pattern, at more channels."
   - This holds only when the components are found on the Butterworth-filtered epoch (46/45 and 43/43 channels, cell 41).
   - With the authors' filters throughout and own ICA, 0 channels are significant, the Figure 1 pattern fails and the topography is not reproduced (cells 41, 45, 48; controls cell 9).
   - The Summary (cell 77) discloses the loss of bimodality; the README does not. Cells 46 and 49 and the record's notes for Figure 1 and the topography also omit it.
3. **Cell 39:** the 0.49 agreement with the authors' epochs is set against 0.997 between two seeds.
   - The printed value is 0.998 (cell 38), which the record admits.
   - It is also the wrong comparison, because 0.998 is for filter (a). The like-for-like figure is 0.850 (controls cell 9), which the record uses.
4. **Cell 43:** "so the paper's count depends on counting that recording twice", and the same in the record.
   - The fall from 35 to 29 is shown (cell 41).
   - No run drops a different patient, so the outputs do not separate the duplicate from the loss of one patient.
5. **Record, DA note:** "With the raw EEG no network is significant after adjustment."
   - This is true only of the ten main runs.
   - Raw EEG with the authors' components has significant networks (cell 57), as the same note says. Filtering the whole recording under (a) gives VN adjusted p = 0.0442 (controls cell 6).

*Minor*

6. **README, record finding 7 and cell 77:** these say the paper's statistics follow "to the printed digits" or "for every test". The Figure 5 p is 0.0290 against the printed 0.0298 (cell 75).
7. **README run times:** "about 53 minutes" and "about 42 minutes". The outputs print 49.3 (cell 75) and 32.3 (controls cell 9).
8. **README:** "Use one of each." Cell 7 says the files do not show which participant owns the recording. The retained one may carry the wrong clinical data, and the README should say so.
9. **Cell 24 (not a Result cell):** the filter bias "does not by itself create or hide a group difference." The noise control measures mean slopes only, not sigma or groups.

*My round-1 reasons in the record*

They are faithful and essentially in my words, with points from my problem list merged in.
- The two `agrees: false` entries correctly reflect the earlier partial outcomes.
- The cell numbers quoted are those of the round-1 notebook and do not match the current one. The record should say so.
- My point that neither exclusion was run for the component counts, Figure 1 or the topographies is missing from those reasons. The responses do address it.

**3. Round-1 points**

| Point | Status |
|---|---|
| 1. Filter creates bimodality | Resolved. Cell 23 measures a bias of 0.55 (a) and 0.73 (b), and the outcomes are described as failures of the described preprocessing |
| 2. Stated filter does not match the authors' files | Resolved (cells 20, 21, 77) |
| 3. Dependence on components; one seed and step limit | The seed and convergence question is resolved: 0 channels in five seeds and after convergence. The cause remains open |
| 4. Seed dependence | Resolved: stated first in the conclusions and flagged |
| 5, 6. Duplicate recording and exclusions | Resolved: both exclusions are now run in every claim section |
| 7. Log interpolation | Resolved: shown for all six networks |
| 8. Missing confounders | Resolved: stated as an assumption |
| 9. CPZ shift | Resolved: reported as a finding |
| 10. MARA and Infomax ports | Open, but disclosed |
| Edge effects and full-recording filtering | Resolved as a control; one seed only |

What remains that bears on a conclusion:
- **The ports may not remove what EEGLAB and MARA remove, and the strongest evidence is not discussed.**
  - In cell 38, with the authors' filters, the attempt's cleaned epochs correlate with the authors' at 0.490. With no component removed the correlation is 0.822.
  - The same holds under (a), 0.785 against 0.822, and (b), 0.778 against 0.823. The port's cleaning moves the data away from the authors' result.
  - The conclusion and notes quote only the 0.49. They should give the 0.822 beside it.
  - This limits what can be drawn from the DA (after FDR), SM and PANSS results. The text rightly says the cause is not settled.
- **The SM explanation** in cell 64 needs correcting (item 1 above).
- **The README sentence** on the filter's gain needs its condition (item 2 above).

None of these changes an outcome.

**4. Critical findings**

One finding is rated `critical`: **number 1**, two recordings each deposited under two participants.

- **Named cell:** `finding-duplicate-recordings` is cell 6, and it supports the core statement:
  - `sch_002`/`sch_021` and `sch_108`/`sch_110` are byte-identical, with equal header start times.
  - The workbook rows differ in age for both pairs.
  - `sch_002` and `sch_021` are both in the final sample, with epochs 5–35 s and 6–36 s, a 29 s overlap.
  - The 75 distinct recordings follow from 77 (cell 3) less two duplicates.
- **Not in the named cell:** the fall from 35 to 29 bimodal channels is printed in cell 41. The finding should cite that cell too.
- **Wording:** "one participant of each pair has another person's EEG" is an inference. "At least one" is safer, since the files do not show who was recorded.
- **Rating:** `critical` is right. One recording is deposited as two participants, no note in the record flags it, and an analysis that takes the files as given counts a person twice with wrong clinical data.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.
