## Report: kim-2024-combinatorial, attempt 02 (blind)

The entry is at `entries/kim-2024-combinatorial/` and the record at `attempts/kim-2024-combinatorial-02.yaml`. `entry.py check` gives 0 errors, `all` passes in 34 min, and the handover package is built. I did not verify my own work, commit or push. I did not see any earlier attempt's results.

**(1) Outcomes on DANDI:001188 version 0.240912.1925, the version the paper cites**

| Claim | Outcome |
|---|---|
| methods-imaging-cohort | partially_reproduced: 14 mice, as expected, but 76 fields of view (FOVs) against 78 |
| fig6-rnn-reuses-cd | not_reproduced, resting on assumptions (`assumed: true`): mean CD dot product −0.11, against a criterion of absolute value above 0.8 |
| fig1f, ed1c, fig1i, ed1ab | blocked, `data_missing`: the dandiset has no home-cage logs, photoinhibition sessions or videos |
| fig3-performance and the 28 other imaging claims | blocked, `data_missing`: no trial outcomes in this version, no task context, no co-registration |
| ed10d | blocked, `data_missing`: it depends on fig1f and ed6 |
| fig6-aff-new-and-reactivated-cd | blocked, `methods_underspecified` |

**(2) What was found about the dataset**
- **No trial outcomes (major).** In the cited version every outcome flag is False on all 71,870 trials. Version 0.251008.1146 fills them except for subject JH035, and 0.251010.2006 fills them in all files.
- **No task context or pole position (major).** No session records its task context and no trial its pole position, in any version. All 233 sessions are labelled "tactile", although the paper has auditory sessions.
- **Broken ROI footprint index (major, all versions).** `voxel_mask_index` is stored as uint8 and wraps at 256. In 31 files the ROI boundaries cannot be recovered from it.
- **Hidden trial columns (major).** Five trial columns, including the pole and cue times, are missing from `colnames`, so pynwb does not show them. In 52 sessions from 6 mice the pole enters at 2.57 s, not 1.57 s; selectivity onset in the newest version confirms the later time.
- **Fluorescence time base (major).** The fluorescence series starts at 0 s at 6 Hz but holds only the imaged trials' frames. Trials can be matched to frames only through the undocumented `frames per trial` array.
- **Wrong imaging metadata (major).** Location is V1 and excitation 600 nm; fixed in 0.260213.1642. I rated this major, not critical, with the reason recorded.
- **Minor:** two files have more trials in the table than were imaged; 76 FOVs where the paper says 78; the fluorescence series has the neuropil series' description.
- **Check that passed:** the per-mouse imaging span (26 to 233 days, mean 96.86) matches the Methods (95.86).

Assumptions: the RNN dynamics form, time step, weight scales, ramp amplitude, loss and optimizer, all listed in `rnn_model.py`. Every reading I ran gives the same outcome. The question for the paper's authors (a `methods_unavailable` finding) asks for the model equations and training details. I asked no questions of a reader.

**(3) Where the protocol was unclear**
1. **Pinning the cited version blocks almost everything.** The protocol says to pin the cited version, and in that version nearly every claim is blocked; a later version has the outcome flags. I pinned the cited version and recorded `fixed_in`.
2. **Block reason for data that a later version has.** `data_missing` is defined as "not public anywhere", but the outcomes are public in a later version of the same dataset. I used `data_missing` and said so in the notes.
3. **Clock check without trial types.** The cited version has no trial types, so I could not run the required contrast on it. I ran the within-trial check on the newest version and named the cited version as not established.
4. **Severity table versus a uniform placeholder.** The table puts "Data filed under the wrong area" under critical. Every file says V1 uniformly while the dandiset's own description names ALM, so I rated it major and gave the reason.
5. **Simulation claims.** No `data` value fits a simulation. I kept the default.

**(4) Runtime and failures**
- The notebook takes 34 min. Most of that is opening 4 × 233 files; the RNN section takes about 9 min. Peak memory is 1 GB.
- Nothing failed.
- One leftover: I could not remove an empty `.claude/.cc-writes` folder that the harness created inside the entry directory, because the command needed approval that nobody could give here. It should be deleted before commit.
