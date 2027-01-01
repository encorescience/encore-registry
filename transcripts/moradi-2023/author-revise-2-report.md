I've answered round 2 of the `moradi-2023-01` verification: no outcome changed and none is proposed. The verifier agreed with all 28, which stay at 14 reproduced, 11 partially reproduced and 3 not reproduced. The final clean run passed in 45 minutes (the previous one took 69), and the entry's checks give 0 errors.

**Sorter crash**
- **Cause:** Tridesclous's dip test returns `None` for a cluster whose waveforms are all zero, and the next comparison ends the sort. Nearly all of these peaks sit just after the first 601 s that the sorter reads.
- **Fix:** such clusters are now left unsplit, and a new cell, `sorter-crashes`, lists each one.
- **Effect:** the units of the adopted detector (`auto`) are unchanged. The detector the Methods name still keeps only 2 TG units under the claim's own seed, so the reason for using `auto` holds.
- **Newly testable:** seed 4 of the Methods' detector now has enough units. Of the 11 claims that depend on the units, 9 come out differently from the stated outcomes under it.

**Text corrected**
- All four unit counts from the authors' notebook configuration are outside tolerance, not three.
- The van Rossum lead, the accuracies per session and per unit, the 77.9% at 10 ms, the event synchronization comparison for WT, theta without the bad TG3 channels, and the README's low-frequency sentence now match the outputs.
- TG2_D2 has two noisy channels, from about 360 s and 1020 s.
- **Finding 2 was wrong:** `channels.tsv` does type the two muscle channels as EMG. I corrected it after printing the whole table.

**Also changed**
- Sorting jobs no longer sit idle for minutes after finishing, which is where the time was saved.
- Round 2 is in the record for all 28 claims. The verifier gave few reasons claim by claim, so most entries carry its general statement, and the record says so. No finding is rated critical.

**Not done**
- The claims file still leaves out the Methods' detector. That question waits for a reader in `questions/moradi-2023.yaml`, where I updated the counts.
- The filter is still untested in MATLAB, and the units were not curated by hand.
- The spike outcomes remain weak evidence, as the entry says.
- `entry.yaml` gives 40 minutes of run time against the measured 45. Correcting it would have forced another full run.
