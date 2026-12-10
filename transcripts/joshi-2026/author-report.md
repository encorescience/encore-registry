I've finished steps 1 to 5 and the handover. `tools/entry.py all` reports 0 errors and the notebook passes in 2936 s (49 min); the handover is in `executed/joshi-2026/handover/`. Nothing was committed or pushed.

**1. Outcomes** (DANDI:001634 version 0.260826.2320, the only published version)

| Claim | Outcome |
|---|---|
| group-labels-link (link claim I added) | reproduced |
| wtrack-trial-counts | reproduced on group means (574 control, 532 targeted); one rat, Winnie, has 202 trials |
| fig3b-outbound-learning-impaired (with the 2023 rats) | reproduced, p = 0.0024 |
| fig3d-inbound-learning-spared (with the 2023 rats) | reproduced, p = 0.26 |
| fig3e-outbound-repeats-at-chance | partially reproduced: targeted rats are also below the chance band |
| fig3f-running-speed | reproduced: 36.7 and 44.5 cm/s; interaction p < 0.001 |
| fig1f-rhythmic-entrainment-10hz | reproduced, p = 1.4e-5 (assumed) |
| figs1-entrainment-other-frequencies | reproduced at 6, 12.5 and 20 Hz (assumed) |
| fig1i-phase-specific-suppression | reproduced, p = 2.5e-12 (assumed) |
| running-velocity-unchanged | not reproduced: slower by 2 to 3 cm/s during stimulation in both groups (p < 0.001 and p = 0.010) |
| figs2a-phase-targeting-accuracy | not reproduced: mean vector length 0.149; 26360 pulses against 9275 |
| fig1g-theta-reduction-after-onset | partially reproduced: onset 393 ms, not about 200 ms |
| fig5b-swr-rate-unchanged, fig5b-swr-length-unchanged | reproduced, on ripples I detected from the stored LFP |
| fig3f-choice-point-occupancy | blocked: metadata_insufficient |
| 15 claims on units, cross-correlations, place fields, decoding and replay | blocked: metadata_insufficient |

**2. Dataset**
- **Missing labels:** the files do not store which stimulation protocol each epoch got, which part of an epoch was stimulation-on, or which rats are targeted. Only the epoch names of Banner and Odins carry the protocol.
- **Unlabelled analysis files:** about 16,650 analysis files say nothing about what they hold. Sorted units are stored one per file, with no sorting, curation or epoch, and some spike trains appear twice.
- **Stored results for two rats:** ripple times, place fields, cross-correlation delays and decode distances exist only for Bilbo and Frodo.
- **Missing raw files:** 11 days have analysis files but no raw file. One is a W-track day the paper uses (Bilbo, 2023-08-04); its poke events survive in a stored table.
- **Smaller problems:**
  - The LFP holds microvolts but is labelled volts.
  - There is no W-track geometry.
  - Bilbo's and Frodo's days are named `ses-N` instead of by date.
  - Rat D is absent.
  - On one Bilbo epoch, position and pokes do not line up.
- **Assumptions:**
  - The stimulation-off interval is the longest gap between laser pulses when longer than 60 s.
  - Laser power is 77 mW and the closed-loop target phase is 90 degrees, unless the epoch name says otherwise.
  - A new pulse train starts after more than 0.5 s without pulses.
- **Questions for the authors** (one `methods_unavailable` finding):
  - How were the stimulation intervals defined?
  - How was the Figure 1G onset measured?
  - Which pulses, filter and phase convention give Figure S2A?
  - Which samples enter the trial velocity average?
- **Questions to a reader:** none.
- **Repository:** the group names come from the paper's code, so I added a link claim and marked 9 claims `data: with_labels`, all depending on it. fig3b and fig3d now also depend on it; no statement, expected value or criterion was changed.

**3. Where the protocol was unclear**
1. Taking subject groups from the paper's code fits `with_labels` only loosely. I added a link claim and edited `data` and `depends_on` in the claims file, which the protocol implies but does not state.
2. It does not say whether intermediate results deposited in the dataset may replace recomputation. They covered two rats, so I re-detected ripples and did not use them.
3. For claims blocked for two reasons (metadata and size), it does not say which comes first. I used `metadata_insufficient` and put the size in the notes.
4. The clock check assumes trial tables. I used head position at pokes against pokes moved by 3 s, and LFP phase at laser pulses against moved pulses.
5. Editing only a conclusion cell forces a full re-run, which cost 40 to 50 minutes each time. I re-ran.
6. It does not say whether several questions for authors go in one finding or one each. I used one.

**4. Runtime and failures**
- The run took 3 h 56 min, 21:12 to 01:08 UTC; analysis finished before 01:27.
- The notebook's own run time was 23 to 49 min, depending on streaming speed. `entry.yaml` says 40 minutes and the README says about 40, but the final run took 49. That is under the 60 min limit but tight against the verifier's 80.
- Peak memory was 4.3 GB.
- A background survey process was killed, so I re-ran it in the foreground. No notebook cell failed.
- `git status` shows untracked dotfiles and `scripts` in the repo root. They are character devices (sandbox mounts) that existed before the run; I left them alone, but make sure the commit workflow doesn't pick them up.
