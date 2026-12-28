The verifier agreed with the one proposed change, and I've applied it. But the required re-run did not finish, because the EBRAINS archive went down partway through it.

**Outcome changed**
- **fig3f-x-not-significant**: not reproduced → blocked (`not_runnable`), and the `proposed` key is removed.
  - The verifier agreed that the registration does not recover X shifts at the data's own noise, so a claim of absence can't be judged.
  - I also removed `assumed`, because the schema doesn't allow it on a blocked outcome. I removed `seed_sensitive` too, because the block doesn't depend on the seed. The measured values and the deviation stay.
  - The notes now cover the verifier's remarks: the block rests on the check with known shifts, NoRMCorre itself (available in Python through CaImAn) was not run, and restricting to acquisitions where X is recovered is only possible at 0.5 Hz.
- No other outcome changed.

**Proposals still standing:** none. This was the only claim with a proposal.

**Also updated:** the conclusion of cell 34 and the summary table in `sls_pixel_analysis.ipynb`, the README row, the claim's notes, and a round-3 entry under `verifications` in `attempts/brondi-2020-01.yaml`. That entry gives the verifier's result (agrees, blocked), its reason in its own words, and my response. `python tools/entry.py check entries/brondi-2020` reports 0 errors.

**The re-run with `python tools/entry.py all entries/brondi-2020` did not complete:**
- `survey_and_rates.ipynb` passed, but took 2135 s, against 337 to 494 s in earlier runs.
- The data-streaming cell of `sls_pixel_analysis.ipynb` hit the 3600 s per-cell limit, so that notebook failed.
- The EBRAINS data proxy then returned HTTP 504 to every request from 03:08 to 04:13 UTC. After that, a full run (33 to 58 minutes in earlier runs) would not have finished before 05:24, so I didn't start one.

My edits touch only markdown cells, so the code and the numbers are the same as in the round-2 run the verifier reviewed. The round-3 response in the record says the re-run did not complete. When the archive is back, the run still needs to be done.

Nothing is committed, as instructed.
