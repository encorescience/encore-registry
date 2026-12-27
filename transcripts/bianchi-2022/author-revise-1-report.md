The round-1 revision is done. The entry re-ran cleanly (both notebooks pass, about 1.5 and 2 minutes) and `tools/entry.py check` reports 0 errors. Nothing is committed.

**Outcome changes**
- **fig6-cells-differ-dbl-range**: changed from reproduced to **partially_reproduced**, marked as resting on an assumption. The verifier was right that the result depends on which currents the DBL range is taken over, so I now run both readings across 8 variants (two ways of choosing the minima, the single file 170518_4e or the cell's mean over five repeats, and the full 500 ms step or its first 400 ms):
  - Over the currents where both cells have a DBL (150 to 350 pA), the ranges differ by only 1.7 to 2.9 mV, below the 5 mV bar.
  - Over each cell's own currents, the gap is 5.6 to 6.8 mV and the criterion holds. That gap comes entirely from 203030003_R's DBL at 100 pA, where 170518_4e does not fire.
  - In all 16 cases the cell with the higher firing rate has the larger range.
  
  I adopted the first reading because it compares the two cells at the same currents. I added a finding asking the paper's authors which currents they compared.
- All other outcomes are unchanged, and the verifier agreed with them.
- The verifier would have blocked the four unpublished-model claims (Figures 3, 4 and 9) as `data_missing`. I kept `methods_underspecified`, because the protocol does not allow `data_missing` for claims whose data are held outside the dataset. The verifications record notes this.

**Added or corrected**
- **Cells of 170529_2 at 400 to 450 pA**: a plotted trace and the peak and trough of every spike show these are full action potentials (peaks of 17 to 27 mV, rising 37 to 57 mV from the preceding trough).
  - This check also found one split action potential in 170518_3a at 400 pA that is counted twice. It raises that trace's DBL by 2.9 mV and changes no outcome.
- **Identifiers the verifier asked for**:
  - The 3 traces without eFEL `AP_amplitude` are all from cell 170529_2 (repeats c, d, e).
  - The file whose spike count falls with the sweep index is 170529_3e.ABF.
  - The eFEL version is 5.7.34.
- **Spike threshold at 20 mV/ms**: the first-spike onset now has its own check against eFEL at that setting (median difference 0, largest 3.97 mV). A full eFEL run at 20 mV/ms gives the same fig2b outcome (a rise in all 7 cells, 9.0 to 20.8 mV).
- **ModelDB deposit**: the model notebook now lists every file at the pinned commit and searches the code. There is only the one model and no synaptic or persistent Na+ mechanism.
- **fig8**: two added readings use starting concentrations matched to the model's own reversal potentials (71 and -104 mV). The outcome stays not reproduced: K+ changes by 12.5 to 15.1 mM against an expected 20.
- **Questions for a reader**, in a new `questions/bianchi-2022.yaml`:
  - whether fig8's expected values belong to cell 170518_4e, the other modelled cell, which cannot be run here;
  - the claims file's statement that the model uses a 500 ms step, where the model's session file sets 400 ms.
- **Smaller fixes**: the stale -67.6 mV in the `dbl.py` docstring is now -68.0 mV, and `step_window` documents its 0.4 ms early bias on an ideal step. The conclusions, summaries, README table, notes and the round-1 `verifications` block now match the new numbers.

**Not done**
- I did not compare the laboratory 1 spike counts with the paper's Figures 5 and 6, or check which cell Figure 6 shows with the larger range. Both need the figures, which this run could not render.
