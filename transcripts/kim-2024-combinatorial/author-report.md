Steps 1 to 6 are done. The entry passed `check` and a clean `all` run (notebook 1577 s), and the handover is built in `executed/kim-2024-combinatorial/handover/`. Nothing is committed. Only one claim of 37 could be tested; the other 36 are blocked.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| methods-imaging-cohort | partially reproduced: 14 mice match; 76 fields of view (FOVs) against the 78 reported |
| fig1f-faster-reversals, ed1c-context-specific-saving, fig1i-alm-photoinhibition, ed1ab-movements-consistent, ed10d-distinct-cd-faster-relearning | blocked, data_missing (no home-cage logs, photoinhibition mice or video) |
| fig3-performance-similar-across-contexts | blocked, metadata_insufficient |
| methods-matched-neurons-within-context, methods-matched-neurons-across-contexts, and the 26 imaging claims that depend on them | blocked, metadata_insufficient |
| fig6-rnn-reuses-cd, fig6-aff-new-and-reactivated-cd | blocked, methods_underspecified |

**2. Dataset, assumptions, questions**

I pinned 0.240912.1925, the version the paper cites. All four published versions have the same 233 files from 14 GP4.3 mice. Each notebook cell named below prints the evidence.
- **Critical:** in 0.240912.1925, 0.251008.1146 and 0.251010.2006, every Fluorescence and Neuropil matrix is the correct matrix transposed and reshaped. The values match exactly after reordering; nothing in the file shows the problem. Fixed in 0.260213.1642. Cell `finding-fluorescence-scrambled`.
- **Major:**
  - All trial outcome columns are empty in the cited version; they are filled from 0.251010.2006.
  - No version says which task context (1, 2, 1', 2', auditory 3) or experiment a session belongs to, and none gives the pole position. The stimulus field says "tactile" in every file. This alone blocks every claim that compares sessions or contexts, in every version.
  - The ROI series' own time base does not match the trial table. Trials can only be cut with the undocumented `frames per trial` array, which in two files covers fewer trials than the table. Cutting by the time base drops delay-epoch decoding from 0.99 to 0.45.
  - GoodTrials, StimTrials and PhotostimulationType hold one value on every trial; PhotostimulationType=1 reads as "photoinhibition of left ALM".
- **Minor:**
  - The ROI mask index is stored as uint8 and wraps around; it can be recovered.
  - The imaging location reads V1 until 0.260213.1642.
  - Session start times are the conversion date, and each mouse has one age across sessions months apart.
  - 76 FOVs where the paper reports 78.
  - 52 sessions start the sample at 2.57 s (cue at 5.17 s), which the paper does not describe.
- **Clock check:** in four sessions of 0.260213.1642, lick-direction decoding is at chance before sample onset and 0.91 to 0.99 in the delay. Shifted labels give 0.56 to 0.63 in the delay. It could not be run on the cited version, which has no trial outcomes.
- **Assumption:** none that an outcome rests on. The FOV count uses the session-id label, recorded as a deviation; mean images back it loosely.
- **Question for the paper's authors:** the model equations, optimiser, learning rates and code for the two network claims (a `methods_unavailable` finding).
- **Questions to a reader:** none.

**3. Protocol gaps**
1. The cited version is unusable, but the protocol says to pin it anyway. I pinned it and used the newest version only to check findings and run the clock check; outcomes would be the same either way.
2. The clock check needs trial labels the pinned version lacks. I ran it on the newest version, after showing that its fluorescence equals the pinned one once reordered.
3. ed2l-error-trials-predict-lick needs no matching, but its `depends_on` blocks it by rule. I blocked it and noted that it could be run on 0.260213.1642.
4. There is no data category or rule for simulation-only claims. I blocked both as methods_underspecified.
5. `blocked_by: data_missing` excludes data that is public elsewhere, which includes a later version of the same dataset. I used metadata_insufficient as the main reason, since context labels are missing in every version.
6. The protocol asks to show that a unit is the same across sessions, but has no method for whole FOVs. I compared mean images and reported the result as "consistent with", not shown.

**4. Runtime and failures**
- The notebook takes about 26 min, almost all of it streaming. Each fluorescence dataset is stored as one chunk, so any read pulls the whole matrix.
- Peak memory was 1.4 GB. Nothing failed.
- The survey of FOV mean images is slow (about 7 min) and only weakly separates fields.
- Untracked dotfiles that I did not create (`.bashrc`, `.idea`, `.mcp.json` and others) are at the repo root. The workflow should not commit them.
