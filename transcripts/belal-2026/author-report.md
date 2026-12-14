I've done steps 1 to 5 of the Author protocol and built the handover (step 6). `python tools/entry.py check` passes with 0 errors, and the final clean run (`entry.py all`) passed in 39 min, with outputs identical to the run before it. Nothing is committed.

Files: `entries/belal-2026/` (notebook, `belal.py` with the port of the paper's R code, `belal_settings.py`, README, lock), `attempts/belal-2026-01.yaml`, and the handover in `executed/belal-2026/handover/`.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1ef, fig2d, fig3d (both), fig8d, fig9e, fig9f, figs5-independent-6ohda-reduced, fig10ef, fig11f | reproduced; W, V and p match the paper's printed values exactly |
| fig2f, disc-relative-amplitudes-similar, fig3e, fig3f, fig3jl, fig8e, fig8f, fig9g, fig9h, figs5-independent-kinetics-unchanged, fig10g, fig10h | reproduced, under all five seeds |
| fig7c, fig7b, fig11b, figs6-beta2-reduced-th, figs6-beta2-reduction-similar-th-ndnf | reproduced (fig7c, fig11b and figs6-th use lmer instead of rlmer) |
| fig11-ngfi-currents-decay-faster | reproduced on reading (a), charge over peak (p = 0.027); `assumed: true`. Reading (b) gives p = 0.056 |
| disc-fast-slow-decay-order-of-magnitude | partially reproduced; `seed_sensitive: true` (iSPN ratio 27 under the main seed, inside the range under three other seeds) |
| fig2e-slow-component-larger | not reproduced: slow larger than fast in only 4 of 10 dSPNs, under every seed |
| fig3l-ngfi-slow-matches-chi-slow | not reproduced: NGFI slow decay 295 ms against 150 ms for ChI, p = 0.018 |
| fig8a (TH images), fig9-cylinder-test-lesion | blocked, `data_missing` |
| 11 simulation claims (Figures 4 to 6, S1 to S4) | blocked, `not_runnable`; not tried for lack of time |

### 2. Dataset, assumptions and questions

**Dataset.** Pinned 0.260611.2102, the only published version; the draft differs only in its title. The recordings, group membership and counts match the paper's code exactly, and no recording is deposited twice. My peak amplitudes match the paper's per-cell tables to within 1% in every cell but one.

**Findings recorded:**
- TH images and cylinder-test scores are absent (major).
- No animal identifier in the icephys files; each file is its own subject (minor).
- Electrode metadata say a 5 kHz filter; the session notes and Methods say 2 kHz (minor).
- Figure 3 files name their level "intensity 20 %" and give the genotype without A2a-eGFP (minor).
- Imaging frame rate is 19.465 Hz in the files, 21.26 in the Methods (minor).
- The NDNF RNAscope table has 77 and 90 cells per side; the Methods say 39 to 45 (minor).
- About the paper: the Figure S5 code takes its baseline from the 100 ms after the stimulus (`code_mismatch`).
- About the paper: the two-component fits are not unique; 33 cells change decomposition across seeds.

**Assumptions:**
- fig11 decay: reading (a) adopted.
- fig11 reading (b): fit settings taken from the code's defaults.
- Python cannot run `rlmer`, so the same model is fitted by REML (lmer), recorded as a deviation.

**Questions for the paper's authors:** which measure of decay Figure 11 means (`methods_unavailable` finding). **Questions to a reader:** none.

### 3. Protocol gaps
1. **Seeds for shared fits.** Each fit's random starts feed several claims, but the protocol takes seeds per claim. I seeded each group's fits from the first claim that uses them.
2. **Cost of five seeds.** Repeating expensive multi-start fits under five seeds made the run five times longer (fits are 24 of the 39 min). The protocol gives no guidance for optimiser starts.
3. **README forces a rerun.** Any edit to the entry, including the README, invalidates the executed copy. Adding the README cost a full 39-min rerun.
4. **Substituted model.** When the paper's software (R `robustlmm`) has no equivalent, the protocol doesn't say whether a substitute model counts as an assumption, a deviation, or a block. I recorded a deviation and did not set `assumed`.
5. **Blocking for agent time.** No blocking category fits claims left untested because the run ran out of time (`too_large` is for computation). I used `not_runnable` and said so.
6. **Data in a code repository.** The paper's code repository holds two example TH TIFFs. The protocol doesn't say whether that counts as a deposit by the authors; I did not use them.
7. **Clock check.** The clock-check guidance assumes spikes and trial tables. For voltage-clamp averages I compared the current before and after the stored stimulus time, with a shifted control.
8. **Files agree with code, not paper.** When the files and the paper's own code agree but the Methods text disagrees (the RNAscope cell count), the rule "about data" seems wrong. I filed it as about data, minor.

### 4. Runtime and failures
- Run from 09:19 to about 12:57 UTC. Three full notebook runs of 39 min each (the notebook limit is 60), peak memory 0.74 GB.
- An early timing run of the fits took 38 min, so I added a coarse-then-full search before writing the notebook.
- One fit (sub-m23316014) fails under one of the five seeds and is left out for that seed. No other errors.
