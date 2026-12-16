I made every change the round-1 report asked for, but the final full re-run did not happen. The EBRAINS data proxy stopped responding at about 02:25 UTC and was still down at 03:36. So the executed notebook in `executed/modi-2019/` is stale and `result.json` records a failed run. The entry's checks pass with 0 errors. The notebook needs one more run once the proxy is back.

**What the numbers rest on.** One full run of the new analysis finished (00:57 to 02:00). It took 63 minutes, over the 60-minute limit, so it counts as failed. Every number in the conclusions, record and README comes from that run. Two later runs used the same seeds:
- **First:** stopped after 21 minutes when the proxy reported a file missing four times in a row.
- **Second:** failed after 68 seconds because the proxy did not answer.

Since that complete run, the code changed in four ways:
- the file listing and file reads now retry for up to about five minutes;
- the check decompositions are batched, which should bring the run under 60 minutes (not confirmed on a full run);
- the 10 kHz check now also runs reading (c) without the pA files, which has never run;
- the inline text has been edited.

**Outcome changes**
- **figs3-theta-low-gamma-occurrence-unchanged:** not reproduced → blocked, `too_large`. The report's first problem was the decimation to 1 kHz, so I added a check: the first 5 s of each file decomposed at 10 kHz and at 1 kHz. At 10 kHz, low-gamma occurrence does not differ between genotypes (CA2 p = 0.40, CA3 p = 0.47). The same 5 s at 1 kHz give CA2 p = 0.035. Per-file occurrence does not agree between the two rates (r = 0.08). The paper's method, CEEMDAN on whole 10 kHz files, would take about 38 CPU hours.
- **fig3d-ca3-power-reduced:** partially reproduced → blocked, `too_large`. On the same 5 s, CA3 high gamma is lower in KO at p = 0.003 at 1 kHz, but no band differs at 10 kHz (p = 0.24 to 0.43). The 10 kHz version of reading (c) without the pA files never ran. If it does show a band lower in KO, the outcome should go back to partially reproduced.
- The other seven tested outcomes stand. fig3b gamma, fig3b theta and figs3 high-gamma occurrence give the same answer at 10 kHz. The two fig4 outcomes, figs3 high-gamma and the fig3b pair are marked as resting on an assumption.

**Added or corrected, by the report's problem number**
1. The decimation is now labelled an assumption. The new check also reports the mean IMF frequency in each band, at both rates and per file.
2. The direction of each test now comes from the ranks; the mean-based direction is shown beside it.
3. Reading (c) is now also run without the four pA files. In CA3 all three bands are then lower in KO, with means outside tolerance.
4. Pre-spike power is now also computed in mV² (normalization (iii)). fig4a now has one reading with all three bands lower; means are still outside tolerance, so it stays partial.
5. The spike counts are now discussed in the notebook.
6. The note on animal 19211 (possibly two animals) is in the notebook and the record.
7. `FILTER_ORDER` is relabelled an assumption, and `within()` now computes the tolerance of every mean.
8. wave_clus's artifact ceiling is added, taken from its code at the pinned commit. It removes up to 11% of events in a group.

From section C of the report:
- The notebook now prints the behaviour descriptor's usage notes from the archive's PDF, which confirms the quote on manual scoring. This added `pypdf` to the requirements; it was the only change to the lock file.
- The Figure 1 claims stay blocked. ANY-maze's own FAQ says it has a built-in converter from .szv to standard formats. That needs a licensed ANY-maze installation, and the exploration times would still have to be scored again.

The `verifications` round is recorded for all 31 claims, quoting the report, with a `response` for each. The report found no misreading of the paper, so nothing went to `questions/modi-2019.yaml`.

**Not done**
- The final full run, because of the outage. It is needed to confirm the runtime is under 60 minutes, fill in the 10 kHz reading (c) for fig3d, and refresh the executed copy.
- CEEMDAN on whole 10 kHz files. It is too large for the run, which is why two claims are blocked.

The attempt record was re-written with a YAML dump, so its diff also includes re-wrapped lines whose content did not change.

Sources:
- [What format does ANY-maze use to save video files? (ANY-maze FAQ)](https://www.any-maze.com/support/faqs/what-format-does-any-maze-use-to-save-video-files/)
- [Converting ANY-maze videos to a standard format (Stoelting Europe)](https://www.linkedin.com/pulse/converting-any-maze-videos-standard-format-stoelting-europe)
