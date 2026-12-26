Round 2 is recorded for `scarano-2023-01`. **No outcome changed and none is proposed to change:** 27 claims are reproduced and 5 partially reproduced, and the verifier agreed with all 32. The full re-run and the entry check pass. The verified model results I spot-checked are unchanged.

**Outputs added**
- **Averaging windows:** the four neighbouring windows are now shown for the five imaging claims that lacked them, and for the geosmin response that vanishes at 10^-3. No outcome changes. For geosmin against the floral odours that rests on reading (b); under reading (a), which is at noise level, geosmin ties with a floral odour.
- **Receptor reset (figs7):** the variant is now run, and every part gives the same result. The finding now says that the projection neuron claims were not rerun with it.
- **Code's averaging window (fig4e):** every part gives the same result in all ten runs.
- **Stinging days:** all 32 days have equal numbers of dyads in every group, so that sentence stands.
- **Duplicates:** the check now covers the EAG and stinging files. Eight stinging rows from 17 August 2020 match another row exactly. The file cannot show whether they are true repeats, and they are outside the main sample.

**Text corrected**
- Glomerulus 43 leaves the tolerance in three of the four neighbouring windows.
- Part (iii) of fig4e holds in 7 of 10 runs with the strongest 8 or 10 glomeruli.
- The README now lists three partial outcomes that depend on a choice the paper leaves open, not two.
- I also fixed the statement on frames 30 to 60, the decimals in figs1f and the run times.

**Simulator change you didn't ask for:** the first full run failed because the 100-odour notebook passed the 60-minute limit on this slower machine. I made `alsim.py` about 1.4 times faster. Its results were identical to the old version on 200 trials and on the receptor counts I compared. The notebook now takes 56 minutes here, still close to the limit. The README says about 50, and the record gives the measured time.

**Not done, and why**
- **fig4e wording:** whether the claims file misreads the paper's sentence is still a question for a reader. I updated it in `questions/scarano-2023.yaml`.
- **Limits of the deposited data:** the three EAG ties and the 4 bees against 7 for glomerulus 43 cannot be settled from the files.
- **Critical findings:** none is rated critical, so there were none to record for this round.

Nothing was committed or pushed.
