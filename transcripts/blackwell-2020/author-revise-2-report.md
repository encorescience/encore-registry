The round 2 revision is finished and recorded, and no outcome changed. Of 49 claims, 32 are reproduced, 10 partially reproduced, 6 not reproduced and 1 is blocked. The verifier agreed with all 49, and I propose no changes, so a third round isn't needed.

`python tools/entry.py all entries/blackwell-2020` passes with 0 errors in 266 s. All results from the earlier version came back the same. Nothing is committed.

## Corrected conclusions
- **fig8c:** "no evidence for an effect of the laser" was wrong. The rise in sparseness in the magnitude increase units (+0.043) is larger than in any of 200 random swaps of the laser labels. All 196 units together also rise at all 8 sound levels (p = 0.019). The text now says there is weak evidence for a small rise.
- **fig9e:** the evidence is now called weak and inconsistent, with both split halves given.
- **fig4b:** "no evidence" now covers only the two magnitude subsets. The spontaneous increase subset shows weak evidence for a small rise.
- **fig4a (decrease) and fig5c:** without mouse M3222 the falls hold at -20 and +8 ms but not at -100 ms.
- **Other wording:** I fixed the remaining sentences the verifier quoted, including those on fig2c, fig3s1 and both fig7c claims. The absence claims now say where they would fail under reading (a).

## Added
- **Checks:**
  - Observed changes are compared with the label swaps.
  - fig4b is also checked in the 75 ms window.
  - Four other frequency rankings were tried on the PV and SST data; none rebuilds the authors' arrays better.
- **Shared spikes (finding 5):** now rated critical, as the verifier advised. The screen covers every unit with raw tone recordings except two example units. It found the same five pairs above 20%, and six more at 11 to 18%.
- **Other findings:** the verifier agreed that findings 1 to 3 are critical. I made the wording of several findings more exact.
- **Question for a reader:** the claims file gives two conflicting rules for ranking frequencies in claims of absence. The questions on the 75 ms window and on testing by subset were already there.

## Not done
- **fig7b:** the outcome still depends on the random seed and on how spike trains are scrambled, which the paper doesn't say.
- **STRFs:** I still don't know why mine correlate with the deposited ones at only 0.92.
- **PV and SST arrays in IC:** the ranking used rebuilds only 43 to 72% of them exactly, and the files don't show why.

The changes in `tools/build_site.py` and `tools/site_assets/` were there before this run, and I left them alone.
