The round-1 revision is done. The entry re-ran cleanly in 288 s, `entry.py check` reports 0 errors, and I checked the conclusions against the new outputs. Nothing is committed or pushed.

## Outcomes
One outcome changed. `figs1a-shadow-strategy` goes from not reproduced to **partially reproduced**, as the verifier proposed. My first verdict rested on one border and one time point.

With the border that gives about the printed number of trials outside the shadow, the test holds at the looming (p = 0.0073) and at the behaviour (p = 0.0031). The shares still miss tolerance.

The totals are now 19 reproduced, 9 partially reproduced, 2 not reproduced and 10 blocked.

## Added or corrected
- **Missing data:** all 24 files of the record are now searched, not 10. None holds the frontal looming, Jaws, firing, start/stop or cell-position data, so the 10 blocks stay, now with support.
- **Photometry:**
  - The ANOVAs use 71 time points, as the criterion asks.
  - The unmatched traces and the bias in reaction times are shown.
  - The Figure 2B area test depends on the baseline and on a few traces, not on the trials left out.
- **Speed (Figure 1C):** peaks of every runaway trial are listed. The size of the change depends on the limit for tracking jumps.
- **Speed changes without looming:** the claims file's readings were run on continuous recordings of 7 mice. The old statement that they could not be run is corrected.
- **Single cells:** the baseline of 3 s before the looming was run and does not give the printed classes. `figs4b-response-categories` stays reproduced on the baseline in the authors' sheets, stated as an assumption.
- **Clusters and decoding:**
  - The authors' code and their cluster numbering rule are shown.
  - All five seeds are printed for every reading.
  - A shuffle by trial shows that the evidence for prediction before the action is weak.
- **New finding, added last:** in 4 of 8 sets, the averaged miniscope traces are not the mean of the deposited single trials.
- **Record:** the round is under `verifications` for all 40 claims. The README, run time and existing findings are updated.

## Not done
- Two binary Prism files were searched only through their readable strings, because their tables cannot be read here.
- Two things remain unexplained: which trials the authors' speed table uses, and why most of the 18 photometry traces have no match.
- Clusters were not matched to Figure 3C trace by trace, because its traces exist only as an image. The authors' numbering rule and the general shape of the traces were used instead.
- I could not view Figure S1A here, so the shadow border remains an assumption.
- There is no questions file, because the verifier found no misreading of the paper.
