I've completed steps 1 to 6 for brys-2023 and nothing is committed. The final `all` run passed: notebook 1 took 30.4 min, notebook 2 took 17.3 min. The handover package was built in `executed/brys-2023/handover/`. Of the 31 claims, 6 reproduced, 6 partially reproduced, 15 did not reproduce and 4 were blocked.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-nmda-hyperlocomotion-ataxia | blocked, data_missing |
| fig1c-5ht2a-head-twitch | blocked, data_missing |
| fig1c-amphetamine-hyperlocomotion-stereotypy | blocked, data_missing |
| fig1-no-shared-psychedelic-behavior | blocked, data_missing |
| fig2-fraction-modulated-units | not reproduced (57.6/9.4, 22.4/50.0, 19.0/61.9%) |
| fig2g-5ht2a-inhibition-each-structure | partially reproduced |
| fig2g-nmda-in-excited-pc-inhibited | reproduced (assumed) |
| fig2-thalamus-psychedelic-vs-amphetamine | not reproduced |
| fig2i-bhattacharyya-distances | not reproduced (assumed) |
| fig3-hfo-increase-psychedelics-not-amphetamine | reproduced (assumed) |
| fig3-amphetamine-gamma | not reproduced |
| figs8-no-difference-between-psychedelics | not reproduced (DOI vs LSD, p = 0.046) |
| fig3g-identical-prevalence-pattern | partially reproduced (assumed) |
| intro-hfo-structures | not reproduced |
| hfo-frequency-5ht2a-lower | reproduced (130.0 / 146.7 / 143.2 Hz) |
| fig5d-frequency-comodulation | reproduced |
| fig4-entrained-fraction | not reproduced (at most 11.6% vs 37%) |
| fig4g-preferred-phase | not reproduced |
| fig4g-kappa-increase | partially reproduced (86 to 357% vs 17%) |
| fig4g-kappa-no-class-difference | reproduced |
| table-s3-vstr-taa-pc-kappa | not reproduced |
| fig5b-spindle-length | not reproduced (72.3 ms vs 50 ± 18) |
| fig5c-amplitude-correlation-within-between | not reproduced |
| fig5c-strong-between-structure-pairs | not reproduced |
| fig5f-near-zero-phase | partially reproduced |
| fig5f-phase-inversion | not reproduced |
| fig5g-ob-phase-lags-small | reproduced (assumed) |
| fig5i-granger-peak-shift | not reproduced |
| fig5-granger-hfo-increase | partially reproduced (+77.5%, gamma unchanged) |
| fig5k-vstr-to-mpfc-strongest | partially reproduced (ranked 2nd) |
| summary-hfo-network | not reproduced (decided from the claims it depends on) |

### 2. Dataset, assumptions, questions
**Version:** v1, the only published version and the one the paper cites.

**Data findings:**
- **No behaviour data (major):** no video, tracking, behaviour scores or accelerometer signals.
- **9 sessions without LFP files (major):** 4 of them are in the paper (73, 86, 90 ketamine; 100 LSD).
- **5 extra amphetamine sessions (minor):** animal EA has sessions the paper does not list. The data descriptor's summary says 10 amphetamine sessions; its Methods say 15.
- **Unit count (minor):** 354 units where the paper reports 365.
- **No dose column (minor):** ketamine was given at 25 or 50 mg/kg, which only the paper records.
- **Waveform units undocumented (minor):** waveform time axes are in µs for Neuralynx units and in seconds for OpenEphys units, and amplitudes are on different scales.
- **Clock check passed:** spike entrainment drops when spikes are shifted by 0.5033 s, consistent with spikes and LFPs sharing a clock.

**Assumptions:**
- **HFO detector:** each hemisphere is taken apart, and IRASA averages sub-windows within each 8-s window as the original code does. I read that from a comment in FieldTrip's `ft_specest_irasa.m`, commit ca6a597.
- **Cell classes:** I used the dataset's labels, which the data descriptor says are the authors' fuzzy k-means output. Re-clustering the waveforms gives a split: it supports the claim with standardized features and not with raw ones.
- **fig5g:** all bulb pairs are used, as Figure 5g plots them.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- The HFO detector: the missing equations, IRASA settings, fit range and whether structures are taken per hemisphere.
- Whether waveform features were standardized before clustering.
- How one spike phase was taken from several electrodes, and in which band.
- How `one_bi_ga` was windowed over the 30-min recordings.

**Paper inconsistency:** the Figure 2i legend says NMDA causes IN inhibition and PC excitation; the Results say the opposite three times. The data show the Results' pattern.

**Questions to a reader:** none.

### 3. Where the protocol was unclear, wrong or missing something
1. **Two full runs needed.** The run stamp hashes every file in the entry, README included. Conclusions can only be written from a full run, so any edit forces a second one. I wrote the conclusions from a first full run, ran notebook 2's pass separately in the entry's environment, then did one final `all`.
2. **Scale against time limits.** The LFP is 116 GB, beyond "aim for 10 minutes". The protocol does not say whether to test on a subset of channels or block as `too_large`. I tested on up to 4 wires per structure and hemisphere with a reduced IRASA, and recorded these as deviations.
3. **Criterion with no partial outcome.** fig5f-near-zero-phase matches 2 of its 4 values but its criterion only defines "reproduced". I recorded it as partially reproduced, as the protocol defines that term.
4. **Absence claim whose criterion lists readings.** The protocol says absence is judged on the paper's test alone, but the figs8 criterion names two readings. I judged on the paper's model (with its Hemisphere factor) and reported every reading.
5. **EBRAINS listing is undocumented beyond 500 files.** `docs/archives/ebrains.md` shows `limit=500`, but the proxy returns at most 1000 per page and needs `marker` pagination for 10,331 files.
6. **Transient server errors.** The proxy returned HTTP 500 once for a valid file, which a retry served. The docs say nothing about retries. I added bounded retries in the helper; a read that still fails raises an error.
7. **Labels already in the dataset.** The protocol does not say whether derived labels shipped with a dataset count as the paper's method output. I treated them as an assumption and ran re-clustering as variants.
8. **Clock-check shift.** A 0.5 s shift is a whole number of 50 Hz mains cycles, so it cannot rule out mains-locked artefacts. I used 0.5033 s; the protocol could warn about this.
9. **Claims decided from other claims.** summary-hfo-network has no notebook cell of its own; its `output` points to a cell of a claim it depends on. The protocol does not say what to give here.
10. **Tool dependencies.** `tools/entry.py` needs pyyaml, which the system Python here lacks; I used a separate environment.

### 4. Runtime and failures
- **Final run:** 47.9 min (30.4 + 17.3).
- **Failures, both fixed:** the first full run of notebook 2 failed on the transient HTTP 500. A dev run then failed on the 4 sessions without LFPs, which notebook 1's HFO pass had skipped silently.
- **Losses:** about 30 min of reruns.
- **Not part of this work:** untracked dotfiles in the repo root (`.bashrc`, `.idea`, `scripts/` and others) were already there; I left them alone.
