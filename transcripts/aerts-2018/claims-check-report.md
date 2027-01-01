**Checker result:** `claims/aerts-2018.yaml: 31 claims, 31 quotes, 32 statistical values, 0 problems` (same result before and after my edits).

I checked every claim against the full text, and against the authors' two code repositories at the commits the file cites. The statistics, expected values and tolerances are the paper's, or have their basis stated. The paper's main findings each have a claim. No claim's id, expected value or statistic was changed, and no pass/fail rule changed.

**Changes, by claim**
- **`j-tumor-not-related-to-efficiency`**: the source is paragraph 6 of that Discussion section, not paragraph 5.
- **`fig5-g-global-efficiency`**: "need a lower coupling" is now "have a lower optimal coupling", because the Results report an association.
- **`tr-simulated-fc-similar`**: "nearly the same" is now "highly similar". The rule for runs shorter than 180 volumes is now marked as this file's own.
- **`fig6-reaction-time-j-tumor`**: only the reaction time panels of Figure 6 leave out PAT31, not the whole figure.
- **`fig6-j-nontumor-no-cognition`**: I added the variant without PAT31, since the code leaves that patient out of this panel too.
- **`link-participants`**: it is now described as a registry check, with margins (1 year, three patients) set by this file and not by the paper.
- **Header notes**:
  - Added the missing step that segments glioma tumors.
  - Corrected an overstated remark on degrees of freedom for G.
  - Named the two patients with missing scores (PAT22 and PAT02), worked out from the code.
  - Noted code evidence that favors one reading of the average control parameters.
  - Listed `SanChecks_Ji.R` and two descriptive remarks that have no number.

**Still open**
- **Methods the paper and code leave unsettled:** the file lists the possible readings for each of these.
  - the simulator, whose binary is not public
  - how region size was measured
  - the units of the tumor against non-tumor tests
  - the average control parameters
  - the TR used with the average matrix
  - the motion measure
- **Contradiction in the paper:** the Results and Discussion disagree on the direction of the reaction time association. The file follows the Results.
- **`no-working-memory-association`:** the paper's sentence names the same measure twice. It may have meant planning accuracy, which is kept as a variant.
- **Figures not seen:** no PDF was supplied, so the figures and Table 1-1 could not be checked.

**Ready for an attempt:** yes (`ready: true`). The check entry is at the end of the file, and nothing was committed or pushed.
