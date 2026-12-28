The round-2 revision is finished. No outcome changed, and nothing is written under `proposed`. The verifier agreed with all 78 outcomes: 52 reproduced, 9 partially, 8 not, 9 blocked. The full re-run passed on all three notebooks, the entry check gives 0 errors, and the conclusions match the new outputs. Nothing is committed.

**Assumption added**
- `figs4-lamp5-exception` stays partially reproduced but is now marked as resting on an assumption. Four of the five genes differ on all cells. With the paper's cell numbers, 0 to 2 differ over five random draws.

**Analyses added**
- **Onset bursting:** the fractions are now also given without fits stopped at the lower bound of the decay rate. These are 129 of the 203 bursting calls in PV and SST cells of the visual cortex. The bursting rates per class are set beside Table S1.
- **fig4a:** with Table S1's half-widths, dAdap and cell numbers, all three counts fall within tolerance.
- **figs12:** the model is also run with a total current of 2, which gives the same result.
- **Critical findings 1 and 2:** the other fields of the duplicate files are now compared, and they do not show which cell was recorded. Both ratings are kept.
- **Blocked claims:** the notebook now shows searches naming V1, LIP and PFC, the people on each macaque dandiset, and the error replies from the sequence server.
- **Motor cortex against Table S5:** half-widths measured by the Methods' rule agree for only 8 of 19 types. They agree for all 19 when sweeps past the one with the most spikes are left out. This is new finding 23, and no outcome changes with it.

**Corrected**
- The wording the report flagged is fixed in the notebooks, README and record.
- The record has the round-2 verification, and there are three new questions about the claims file (entry E, figs1b, figs1a).

**To know**
- One fewer SST cell is called bursting than in the round-1 copy, because fits at a bound vary between computers. This changed which genes the four-subtype model keeps, so LVA is no longer the lowest family in `fig3d`. The notes for `fig3d` and `figs7-cacna1h` say so.

**Not done**
- `entry.yaml` gives run times of 45 and 25 minutes for the first two notebooks, and this run took 52 and 33. Editing it would have needed another full run.
- Why the paper has so few VIP and SNCG cells is only partly explained, and remains a question for the authors.
- The macaque matrices need credentials that were not provided.
