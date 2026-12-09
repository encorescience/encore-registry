I tested all 31 claims on DANDI:000540: 16 reproduced (1 of them resting on an assumption), 6 partially reproduced, 9 not reproduced, none blocked. I pinned 0.230515.0530 because the paper cites no version and it is the only published one; the draft has the same 990 assets. The entry is in `entries/liao-2023/` and the record in `attempts/liao-2023-01.yaml`. Its last clean run passed with outputs identical to development, and the handover is built in `executed/liao-2023/handover/`. Nothing is committed.

**1. Outcome per claim**

| Claim | Outcome |
|---|---|
| methods-cohort | reproduced |
| fig1f-pitch-three-gaussians | not reproduced (thresholds −31 and +19°, against −16.5 and 43.5°) |
| fig1g-yaw-single-gaussian | reproduced (SD 18.9°) |
| fig1h-sniff-frequency-by-state | partially reproduced (means match, SDs 1.14 against 1.5 and 1.4 Hz) |
| fig1i-foraging-near-food | reproduced (1,189 trials, 10 rats) |
| fig1j-rearing-near-wall | reproduced |
| fig2abc-yaw-breathing-coherence | reproduced |
| fig2d-yaw-locked-both-states | not reproduced (the CW+CCW sum is also locked in foraging) |
| fig2d-yaw-lag-difference | partially reproduced (+1.5 ms, against 11) |
| fig2d-cw-ccw-balance | reproduced |
| fig2e-pitch-phase-shift | not reproduced (0.67 to 0.83 π) |
| fig2d-roll-state-dependent | reproduced |
| figs1-neck-locked-to-head | reproduced |
| fig3e-neck-onset-modulation | reproduced |
| fig4d-orofacial-timing | reproduced |
| fig5a-neck-subgroups | not reproduced |
| fig5b-neck-coherence-significant | reproduced, resting on an assumption |
| fig5b-neck-phase-shifts | not reproduced |
| fig5c-orofacial-activation-phase | not reproduced |
| fig5d-orofacial-phase-shifts | partially reproduced |
| figs2ab-dn-unilateral | reproduced |
| figs2c-dn-ct-order | reproduced |
| figs2d-ipsilateral-whisk-nose | reproduced |
| fig6bc-two-yaw-clusters | partially reproduced |
| fig6de-inward-on-inspiration | reproduced (15 of 17 rats) |
| figs3ab-rearing-less-evident | partially reproduced |
| figs3cdef-other-features | not reproduced |
| figs3f-expiratory-turns-faster | reproduced |
| figs3g-bilateral-coactivation | not reproduced |
| model-neck-three-oscillators | reproduced (Γ_B 19.19, Γ_N −13.33) |
| model-nose-two-oscillators | reproduced (Γ_B 11.79) |

**2. The dataset, assumptions and questions**

The dataset holds 33 rats and 495 NWB files, each with a video. Subjects, the 17 torso-sensor rats, the 6 rats at 40 kHz and the rats per muscle all match the paper. No recording was deposited twice. Problems found:
- **Unnamed columns (major).** The processed 36-column matrix has no column names or units. I identified the columns from their values. In files without a torso sensor, the "head-torso" columns hold the allocentric head velocity.
- **Missing trials and tracking (major).** Trial epochs exist for 12 of 33 rats and DeepLabCut tracking for 19.
- **EMG labels (minor).** Two rats (SLR107, SLR108) have an RCM label on an empty column, though the raw RCM channels are there; the dataset therefore has 2 bilateral CM rats where the paper reports 4. SLR100 has an "LNS" channel the paper does not name, and two columns labelled RDN.
- **Percentile labels (minor).** The per-rat peak thresholds are stored under undocumented prefixes that differ between rats.
- **Arena ellipse (minor).** The ellipse is stored undocumented: its X0 and Y0 are in a rotated frame, the image-coordinate centre is under separate fields, and 11 files have none.
- **Tracking clock (not established).** I could not confirm that the 20 Hz tracking shares the clock of the 2 kHz signals. The correlation is weak and peaks at +0.65 s. This bears on fig1i, fig1j and figs3cdef.

One assumption: in fig5b-neck-coherence-significant, a 4 s segment's state is taken from its mean pitch. Under the stricter reading (every sample in the state), SM in rearing fails, and the paper's segment counts fall between the two readings.

The questions for the paper's authors are recorded as a finding:
- How is a segment assigned to a state?
- Which 29 rats are in Figure 1F?
- Which test gives p < 0.001 in 32 of 33 rats in Figure 1H?
- Was the EMG filter a 300 to 9,999 Hz band-pass?

The second finding about the paper is that the Results give the Figure 2E phase shift as π while the legend gives π/2. I asked readers no questions.

**3. Where the protocol was unclear**
1. Step 2's clock check assumes a trial table or continuous annotations. Here the tracking is on a separate video clock, with nothing to decode against. I correlated tracking speed with head angular speed and stated the result as not established.
2. Step 3's "Develop on a subset" does not cover per-file reductions that need the whole archive. A 190 MB matrix has to be read whole for each file. I measured one file, then ran all 495 files in parallel and cached the results outside the entry for development. The notebook recomputes everything from the archive.
3. Some readings were added late. The first draft left three readings unrun (5 s segments in Fig 2E, cross-correlation in Fig 2D, per-rat in Fig 5C). The protocol requires every reading, so I added all three; none changed an outcome.
4. Processed signals in place of raw ones. The protocol does not say whether an analysis may use a dataset's own processed signals in place of re-processing the raw ones as the Methods do. I used the processed signals and recorded that as a deviation.

**4. Runtime and failures**
- The notebook runs in about 13 minutes with 2.8 GB peak memory, most of it streaming 94 GB. The session took about 2 h 50 min.
- Lost time:
  - My first metadata survey stalled for 30 minutes on threads, because h5py serialises them.
  - The first full reduction failed on the 193 files that have no tracking module.
  - EMG peaks came out empty in 92 files whose percentiles carry the other label prefix. Both were fixed and the files re-run.
- Two unrelated sets of items are untracked in the checkout. The repo root has empty character devices from the sandbox (`.bashrc`, `scripts` and others, created at 05:19, before this run started). `tools/api_schemas/` and the edits to `tools/build_site.py` and `tools/site_assets/app.css` were already there when the run began. I left all of these alone.
