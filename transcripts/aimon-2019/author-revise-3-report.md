One outcome changed and no proposals remain open.

**Outcome changed:**
- **methods-photobleaching** goes from `blocked` (`too_large`) to `reproduced`. The verifier agreed with the proposal. I removed `blocked_by` and `proposed`, and added `measured`: 14.5% for GCaMP6 (18 flies) and 11.7% for ArcLight (5 flies), under the reading that uses 1 s means from the start.
- The notes now say ArcLight is inside tolerance under only one of the four readings, at about half the paper's 20%, and that the paper's N were 12 and 6. The verifier asked for both caveats.

**The verifier's one correction:** my reason said both halves run "in about ten minutes", but the run it reviewed took 73.4 minutes, over the 60-minute limit. I removed that claim from both notebooks, the README and the record notes. The notebook's result cell now says the read times printed above depend on download speed from the archive. The README gives the 73-minute run and says it went over the limit, and the record notes give both runs' times.

**Proposals still standing:** none. That was the only proposal. The verifier noted that the README's line saying it would rate fig5-v-precedes-lag partially reproduced is not a proposal, so it did not review it. That claim stays `reproduced`, with the round-2 disagreement on record.

**Other updates:**
- Both notebooks' headers and the main notebook's summary table now show the new outcome.
- Round 3 is recorded under `verifications`, with the verifier's reason in its own words and my response.

**Re-run:** `python tools/entry.py all entries/aimon-2019` passed with 0 check errors. The main notebook took 625 s and `photobleaching.ipynb` took 794 s; downloads were much faster this time (GCaMP6 half 10.5 min, against 69.0 before). All photobleaching values came out the same as before. Nothing is committed.
