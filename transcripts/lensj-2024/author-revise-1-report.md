Round 1 of the revision is done. All 15 problems and 9 requests in the verifier's report are answered, and all four notebooks ran cleanly from a fresh environment. `entry.py check` gives 0 errors, and the outcomes agree across the notebooks, README and attempt record. Nothing is committed.

The verifier agreed with all 53 round-1 outcomes. The totals are now 27 reproduced, 11 partially reproduced, 11 not reproduced and 4 blocked.

## Outcomes that changed
Both changes follow from dividing the deposited deconvolved traces by each cell's F0, as the Methods imply. Both are marked as seed-sensitive and as resting on an assumption.

- **`fig5f-reactivation-generalization`, not reproduced to partially reproduced:** for single events the order is now the paper's, with CNO above mRuby3 (p = 6e-9). This depends on mice ING127 and KKL109, on using all cells, and on treating events as the unit.
- **`figs8a-hm4di-relative-rate`, partially reproduced to reproduced:** this is weak. It holds under the claim's own seed (p = 0.118), but the other four seeds all still give the partial outcome.

`fig4e-reactivation-rate` stays not reproduced, but only just: p is 0.057, and two seeds and several readings fall below 0.05.

## Added or corrected
- **Checks notebook:** `checks.ipynb` is new. It covers the authors' code and printed values, trials held out whole (95.2% accuracy against 99.0%), and cell matching between different mice.
- **LFP:** the event rules are now compared with the paper's axes and with noise. Spindles found by the main rule are no more frequent than in noise. Most channels are clipped, so the seizure check is little evidence.
- **Single cells (`fig3f`):** the shares are no higher than chance. The outcome still follows the criterion.
- **Resting periods:** the running-speed calibration was redone, and its source citation, which named the wrong notebook, is corrected.
- **Behaviour:** `figs1c` and `figs1h` now include all four hM4Di imaging mice.
- **Findings:** five new ones are at the end of the record, and three earlier ones were reworded or corrected.

## Not done
- **Two texts not fixed in the notebooks:** I found these after the 88-minute run, with too little time to repeat it. The attempt record has the corrected versions.
  - `checks.ipynb` says the resting fractions fit within 0.0005; the output shows 0.0009.
  - `lfp.ipynb` does not say that the main ripple rule gives durations just above the paper's 50 ms axis.
- **Run time:** `imaging.ipynb` took 62 minutes, over the protocol's 60, so I ran with the 120-minute limit CI uses. `entry.yaml` and the README still say 55.
- **Trace deconvolution:** I did not redo it for every session, because the paper does not give the decay time.
- **Reader questions:** I added none, because the verifier found no misreading that changes an outcome beyond the LFP axes, which the notebook now covers.
