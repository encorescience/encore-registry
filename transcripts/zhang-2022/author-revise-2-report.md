The round-2 revision of `zhang-2022-01` is finished. No recorded outcome changed; I propose one change for a third verification round. `python tools/entry.py all entries/zhang-2022` passes with 0 errors, and the conclusions I edited match the new outputs. Nothing is committed.

## Outcomes
The verifier agreed with 40 of the 41 outcomes. The exception is `fig4c-wc-bd-rotates-180`, recorded as reproduced, and **I propose changing it to not reproduced**.

- **Why:** the criterion takes preferred directions from the smoothed curve. That gives a mean change of 168.6°, just below the accepted 169.2 to 206.8°. The recorded outcome used the deposited, unsmoothed directions (180.4°) without saying so.
- **How close it is:** numbering the same bins in exact 6° steps gives 169.3°, just inside the range. For the related BC-BD cells, the paper's own statistic matches the unsmoothed directions. Both points are in the proposal for the third round to weigh.

## Added
- **BC-TD threshold:** the untested population threshold (0.15) picks the same six cells, so no claim that uses them changes.
- **`isi_fwhmx`:** I withdrew the "longer window" explanation. The column is the distance between two stored crossings, and for 51 of the 106 cells with a 50 ms density the later crossing lies beyond 50 ms. How the column was made is still unresolved.
- **Compartment hierarchy:** the one TD cell showing the pattern with both odours in each trial is weakly tuned (vector lengths 0.02 to 0.08).
- **Figure 5B:** the arena outline does not explain why the spike-heading medians miss. The deposited measure inside the same outline is within tolerance.
- **Doubled and quadrupled vector lengths:** binning headings before multiplying them accounts for 18 of the 20 largest differences in each.

## Corrected
- I fixed all five unsupported statements, the misapplied "per cell" quotation, the missing dark-trial deviations for Figures 3B and 3C, and the cell pointers in three findings.
- Two round-1 details now follow the verifier's account.
- I added one finding, a question for the paper's authors about which curve the preferred directions come from.

## Not done
- **Questions file:** I made none, because the verifier found no misreading of the paper in the claims file.
- **Review of critical findings:** there is none to record, because no finding is rated critical.
- **Running time in the README:** I left "about two minutes" as it is. The last run took 126 s, but the notebook does not print its running time.
