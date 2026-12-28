I've answered every point in the round-2 report. No outcome changed and I proposed no change. The entry re-ran clean (pass, 426 s), every number matches the earlier outputs, and `tools/entry.py check` reports 0 errors.

**Outcomes:** all 17 stay as the verifier agreed in round 2.

**New outputs added to the notebook:**
- **fig3d-prc-type-one:** I added a simulated pacemaker that ignores each cell's recorded pulse trains, as a check that the negative PRC offset comes from the method. Run through the same regression, it gives a mean PRC of -0.017 proximal and -0.023 full-field. The data's offsets are -0.021 and -0.025. Subtracting it per cell gives offsets of -0.0038 and -0.0022, close to the paper's -0.0041 and -0.0053. Even then, 5 proximal bins (phases 0.13 to 0.25) stay below zero by more than their SEM, so the outcome under the criterion stands. The notes now name this cause, and I added a second question for a reader in `questions/tiroshi-2019.yaml` on what level the criterion should judge the PRC against.
- **fig4b-rates-similar-across-conditions:** the cell now prints the barrage file times. Each CellN's proximal and full-field recordings are on the same day, 6 to 17 min apart, and in 38 of 38 recordings the nearest file of the other condition belongs to the same CellN. The text now says this pairing is inferred from file times, since no identifier in the files confirms it.
- **fig5-current-entrainment:** the cell now lists the 7 trials that lock 1:1 at 1.27 to 1.95 times f0. I removed the unsupported sentence that "no trial was driven far from f0". The new text says either the current entrains these cells far from their natural rate, or the f0 estimate (circular) is wrong, and the data can't tell which.

**Text corrected:**
- **Cell 47:** the trimmed-variant p-value range is now 4e-19 to 9e-24.
- **fig6i-entrainment-efficacy:** the proximal locked fraction is now 0.64, in both the notebook and the record.
- **README:**
  - The fig3d-prc-distinct-earlier-peak row now says the difference is not significant at the level of cells. The notebook summary says the same.
  - Spike separation is now stated as checked in every barrage recording and in 95 of 97 entrainment trials. The notebook's barrage introduction is corrected the same way.
  - The run time is now five to seven minutes, most of it streaming the archive.
- **fig4c `measured`:** I dropped the two sigma values, since 0.05 is the fit's lower bound and not a measurement. It now lists the delay and the two thetas.

**Attempt record:**
- Finding 1 (entrainment trials filed as cells) is raised from major to critical, the verifier's rating.
- The questions for the authors now include the simulated-pacemaker result.
- Round 2 is recorded under `verifications`, with the verifier's agreement, reasons and my response for each claim, and its view of finding 1. I recorded `agrees: true` with `severity: critical`, because the verifier agreed the outputs show the finding and would rate it critical. The response says the record had rated it major.

**Not done:**
- I didn't mark fig5 or fig6i as `assumed` for grouping the trials into cells by file times. The verifier judged that acceptable because neither outcome depends on the grouping.
- I didn't record finding 7 under the round's findings, since only findings rated critical belong there. The verifier said its minor rating is right.

The working tree also has untracked files I didn't create (`.bashrc`, `.vscode`, `scripts`, and others). I left them alone.
