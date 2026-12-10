I ran the blind repeat attempt on dard-2022 through step 6. The entry is at `entries/dard-2022`, the record is `attempts/dard-2022-02.yaml` and the verifier's package is in `executed/dard-2022/handover`. Both notebooks pass `tools/entry.py all` from a clean environment and the checks report 0 errors. I came across no earlier attempt.

**1. Outcomes (28 claims)**

| Claim | Outcome |
|---|---|
| session-table-link | reproduced: 62 sessions, 35 pups, 33,412 cells, every count exact |
| fig1b-sce-fraction-decreases | reproduced: 55.0 / 55.1 / 33.4%, r2 0.780 |
| fig1c-transient-frequency-minimum-p10 | reproduced: r2 0.295, minimum at P10.3 |
| fig1s1a-cell-count-no-age-effect | reproduced: KW 11.45, p 0.12 |
| fig1s1e-activity-stable | partially reproduced: 0.069 transients/min, 32 mice |
| fig1s1b-active-sleep-74 | reproduced: 75.9% |
| the three fig1s1c LFP/eSW claims | blocked, data_missing |
| fig1s1f-limb-movements-both-sides | blocked, metadata_insufficient (imaged hemisphere unknown) |
| fig2a-pmth-switch-at-p9 | reproduced, assumed (judged bin by bin) |
| fig2s1a-dff-pmth-switch | not reproduced, assumed (judged by the window mean) |
| fig2s1b-twitches-complex-no-difference | not reproduced, assumed (the claims file's test) |
| fig2s1c-rem-and-wake-movements | reproduced |
| fig2b-post-movement-activity | reproduced; 3 expected values outside: the P9 to P10 drop, the mean decrease P5 to P9, and F |
| fig2c-inhibiting-movements-sigmoid | partially reproduced: V50 9.026, r2 0.819, 3 medians outside |
| fig2d-immobility-cells-sigmoid | partially reproduced: V50 8.59, r2 0.289 |
| fig3a, fig3b, fig3s1e, fig4d | reproduced |
| fig3s3, fig4b, fig4s1 | blocked, data_missing |
| fig5c-crosscorrelogram-asymmetry | partially reproduced: the drop at P9-12 holds; the P5-8 peak is at +0.17 s, not centred |
| fig5s1a-movement-durations-lognormal | reproduced |
| fig5b-model, fig5c-model | blocked, not_runnable (LIF model); the rate model agrees with both |

**2. The dataset, assumptions, questions**
- **What it holds:** all 62 sessions with activity rasters, cell types (in `control_description`; no cell is labelled noise), raw traces and movement epochs. There is no DF/F series, no electrophysiology and no histology. EMG and a hypnogram exist for only 2 sessions of one P5 pup, and the axon imaging is P9 to P10 only.
- **Findings about the data:**
  - 35 undocumented behaviour labels stand for the paper's 3 movement types (major).
  - The imaged hemisphere is not recorded anywhere (major).
  - The electrophysiology, histology and pre-P9 axon imaging are missing (major).
  - Two epochs end before they start (minor).
  - Wrong units: rasters and traces are in "lumens", and frame-trigger sample indices are labelled seconds (minor).
  - The dandiset says 8 Hz; the files run at 5.1 to 10.8 Hz (minor).
- **No duplicate recordings.** The behaviour shares the imaging clock: movement onsets raise P5-8 activity in 33 of 33 sessions, and onsets shifted by 60 s do not.
- **Finding about the paper's code:** CICADA's immobility test uses at-or-above (line 505), not "above" as the Methods say. At-or-above gives the paper's V50 and r2 (9.019, 0.540).
- **Assumptions:**
  - fig2a is judged bin by bin, as the legend's asterisks are.
  - fig2s1a is judged by the mean over 0 to 2 s, because bin by bin every group except P8 is both above and below the surrogate median.
  - Movements are all non-sleep labels, merged where they overlap, following the paper's model code.
- **Questions for the authors (in the findings):** which hemisphere was imaged, and how the 3.4% chance level was computed; how the DF/F decrease was judged; and the unpublished CICADA configuration files.
- I asked readers no questions.

**3. Protocol points**
1. `docs/archives/dandi.md` says to list assets with the REST API. The API returned 503 for over 30 minutes, then 403 on its signed download URLs. I list assets from the pinned version's published manifest in the archive's bucket and stream from the public blob URLs (`dard.list_assets` says so).
2. The rule on chance levels ("for a selection") does not say whether it covers a PMTH chance level. I blocked fig1s1f on the missing hemisphere instead and recorded the chance-level gap in its notes.
3. A criterion's "exceeds after onset" leaves open how a window is judged, and the readings give different outcomes. I treated this under step 1.6 and ran both readings.
4. The protocol does not say how to apply the five-seed check to costly surrogates. I computed the DF/F surrogates only in the 0 to 2 s window the criteria test, so all five seeds fit in the time limit.
5. I transcribed Supplementary files 1 and 2 into the helper, since `paper/` is not available at run time, and checked the copy cell by cell against the .docx.

**4. Runtime and failures**
- The session took about 3 h 20 min (17:47 to 21:05 UTC). The notebooks take 10 min (`reproduce_dard_2022.ipynb`) and 23 min (`reproduce_dard_2022_dff.ipynb`); peak memory was 3 GB.
- Failed runs before the final one:
  - A missing `toml` dependency (now in the requirements).
  - The DANDI API outage, which cost about an hour.
- The LIF model would not build: it needs the system library libconfig++, which pip cannot install.
- I could not remove an empty harness folder, `entries/dard-2022/.claude/.cc-writes`; deleting it needed a permission this session cannot grant. It should be left out of the commit.
