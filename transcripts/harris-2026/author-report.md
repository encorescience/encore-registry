I finished steps 1 to 6. The entry is `entries/harris-2026/` (helper `harris.py` and one notebook), the record is `attempts/harris-2026-01.yaml`, `entry.py check` reports 0 errors, `entry.py all` passed in 37 min, and the handover is built in `executed/harris-2026/handover/`. Nothing is committed.

The session filter runs on all 153 sessions. Every other claim was tested on 9 of the 58 sessions the filter keeps, because one session takes 8 to 10 min to analyse.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| session-selection | reproduced, assumed (58 sessions, 37 mice) |
| theta-negative-frequency-rare, fig3a, fig3b, fig3c, fig3d-onset, fig3f-lda-pre-offset, fig3f-lda-post-offset, fig3f-lda-order-parameter-beats-lfp, fig3g, fig5d, fig6ab | reproduced |
| fig2ab, fig2-gamma, fig3d-offset-hierarchy, supp3, fig5e, fig6eg | partially reproduced |
| fig2c, fig2h | partially reproduced, assumed (knee fit) |
| fig2e, fig2f | not reproduced, assumed (knee fit) |
| supp1, fig3e, fig5a, fig5b-packet-width, fig5c, fig6c, fig6d | not reproduced |
| fig5b-width-hierarchy | not reproduced, seed sensitive |
| fig4b, fig4d, supp16, supp13-15 | blocked, too_large: 9 sessions cannot reach the BH-corrected significance the criteria require; the effects point the way the claims say |
| supp2, supp9 | blocked, too_large (not computed) |

### 2. Dataset, assumptions, questions

**Dataset.** Version 0.240702.1725 is the one the paper cites and the only published version.
- The session files list 905 probes with LFP, but only 869 LFP files exist (major).
- The electrode labels have no cortical layers, though the paper says the dataset provides them. I took layers from the Allen CCF annotation and depth from the CCF Laplacian field.
- The abnormal histology and activity flags are only in the Allen session table outside the NWB files.
- The LFP files are named "ses-None", and `session_id` is empty in the session files.
- 837 cortical channels have a CCF coordinate of 0.
- Every area shows a 60 Hz mains peak. It falls inside the fig2ab gamma window, which is why that claim is only partial.
- Clocks: the LFP time stamps are regular to within 0.17 ms, and the evoked responses line up with the stimulus table.
- I found no other deposit of the paper's data in the archives the registry reads.

**Assumptions** (each run under every reading, recorded as a deviation):
- **Session filter:** layer boundaries are compared per area. Pooling them over areas gives 43 sessions and 30 mice, outside tolerance.
- **FOOOF model:** I used the Methods' knee model for every spectral claim. The code's fixed model would reproduce fig2f and give partial results for fig2e and fig2h.
- **Functional hierarchy file:** I assumed its area order and how its distances are oriented.

**Questions for the paper's authors** are recorded as `methods_unavailable` findings: the filter's boundary rule and d-prime, which FOOOF fit made Figure 2, the normalisation in Eq. 15 (it gives values beyond ±1), and how bursts are merged into gamma packets (mine are 30 ms and 118 µm wide, against 40 ms and 457 µm).

**Questions to a reader:** none.

### 3. Where the protocol was unclear, wrong or missing something
1. **Conclusions force a second run.** They are markdown cells written after the numbers exist, and any edit invalidates the run stamp. I ran the notebook twice (37 min each); the numbers were identical.
2. **No rule for testing on a subset of sessions** when the full set is too large. I used 9 evenly spaced sessions and recorded it as a deviation on every claim.
3. **Underpowered tests.** The protocol says to judge a claim of absence on the paper's test, but with 9 sessions that test could never find anything, so a "reproduced" would mean nothing. I blocked supp16 and the claims that depend on these tests as too_large, and reported the effect sizes.
4. **One open choice shared by several claims.** The FOOOF model is open for fig2c, 2e, 2f and 2h. I adopted the Methods' model for all of them instead of choosing per claim.
5. **Inconsistent criteria.** fig5c calls the code's stimulus "a variant" while fig5d calls it "a reading", so the same data reproduce one claim and fail the other. I followed each criterion as written.
6. **Pinning outside inputs.** The Allen CCF files are only available at "current-release" URLs, with no DOI or commit. I recorded their ETags.
7. **Thread limits.** The protocol only mentions limiting linear-algebra threads for many small fits. Running sessions in parallel processes without that limit was badly oversubscribed; I set one thread per process.
8. **Unit counts.** Expected counts made over 53 sessions (fig6eg) cannot be compared with a subset, and there is no scaling rule. I reported the counts as they are.
9. **Clock check.** With continuous LFP the suggested decoding test does not fit well. I used the evoked response and the spike histogram latency instead.

### 4. Runtime and failures
- The run took about 2 h 50 min, ending around 15:55 UTC, well before the 17:18 cutoff.
- The notebook takes 37 min, peak memory about 5 GB per worker.
- Two development runs were lost (about 35 min): a 3-session timing test slowed by thread oversubscription, and a test that crashed on a probe without an LFP file.
- Not run: supp2 (Prony fits) and supp9 (comodulograms), per-trial exponent fits in supp1, and trial pooling across sessions in fig5e.
- An empty harness folder, `entries/harris-2026/.claude/.cc-writes`, sits inside the entry; I left it alone.
