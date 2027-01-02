The round-2 revision of `ntoumanis-2024-01` is done. All 34 outcomes stand, and no change is proposed. The final full run took 42 minutes and passed with 0 check errors. Every analysis number printed in the round-1 version came out the same. Nothing is committed.

**Outcomes**
- The verifier agreed with all 34 outcomes, and all 34 are recorded in the second verification round.
- `figs1-isc-negative-correlation` stays not reproduced, but is now marked `assumed: true`. It rests on the 207-volume window; with 204 volumes it would be partially reproduced. The window length is now a question for the paper's authors.
- `tables3-significant-rois` stays partially reproduced, but the record now says it is fragile. 11 of 20 regions are significant. With the paper's own noise components the count is 7 to 10 depending on the seed, which would be not reproduced.

**Added analyses**
- **figs2 and figs5:** these were run with 208 volumes, with 204 volumes and one TR later. The outcomes hold in all three.
- **Spatial ISC group difference:** it was also run with 204 volumes, and the K2 reading was repeated over five seeds. The conclusion now says the absence of a difference is weak evidence, because the spatial ISC is close to zero.
- **Paper's own noise components:** these were added to the tSNR results, and run over five seeds for two ISC claims.

**Plots**
- New plots show the field of view, the Anna Karenina result by model form, and the corrected P-values for the vmPFC.
- The spatial ISC plot now shows what is actually tested. The axis, scale and readability problems are fixed, and I looked at every plot I added or changed.

**Corrected text**
- All 14 sentences the verifier listed are fixed. These include the wrong statement about Holm's correction and the count of regions out of view, which is 12, not 11.
- The finding on late onsets no longer treats even onset times as evidence.

**Not done**
- The claims file still misreads `crop.py`. That is already a question for a reader, and I updated its reason.
- The extra figs5 seeds cover 16 of 115 regions, to save time.
- The dark occipital pole in sub-4 is described, but its cause is not settled.
- That the analysis choices were fixed before the results were seen still cannot be shown.

No finding is rated `critical`, so the round has no entries under `findings`.
