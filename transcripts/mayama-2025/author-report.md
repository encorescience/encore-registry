I've finished the author steps 1 to 5, and the entry passes `check` and a clean `run`. The notebook ran in 736 s (12.3 min), so the analysis is done and nothing was cut short for time. The handover is built in `executed/mayama-2025/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key number |
|---|---|---|
| sourcedata-link (with inputs) | reproduced | 27 of 27 experiments equal the paper's Source Data in 100 of 100 sessions, under the code's preferring rule |
| fig2b-psth-peak | reproduced | late maxima at 96 and 112 ms (all electrodes; the curve is identical to the Source Data) |
| preferring-electrode-counts | reproduced | 352.0 / 353.1 / 287.7 |
| fig2c-kld-increase | reproduced | n = 7,613, p = 2.66e-144 |
| fig2d-s1-selective-growth | reproduced | p = 0.00247 |
| fig3bcd-vfe-down-bs-acc-up | reproduced | p = 0.0014 / 0.0006 / 1.5e-08 |
| fig3e-source-specific-surprise | reproduced | k = 1,712 and 1,487 |
| fig3fg-iqr-tracks-surprise | reproduced | pooled rho 0.777 [0.679, 0.848] |
| 15 Φ_mc / main-complex / coreness claims (Fig. 4, 5, S1–S4, Table S1) | blocked, `too_large` | ΦR alone about 15.2 h; one hierarchical partition about 3.4 h, and 18,900 graphs need one |
| theory-shared-critical-mode (elsewhere, no data) | reproduced | numerical check of the algebra; B/(2A*Φ) goes to 0.993 as λ* goes to 0.998 |
| theory-hill-shaped-eigenvalue (elsewhere, no data) | reproduced | the 1-D example peaks at J = 1 |

## 2. What was found about the dataset

**Version.** I pinned 0.260611.0634, the only published version. The paper cites none.

**Content.** All 27 experiments, 2,700 sessions and 12 cultures are there. The `EXP` number in each file's identifier is the paper's experiment number. No recording is deposited twice. Six pairs of experiments started at the same minute on different cultures; they are separate parallel recordings, not copies. The trial table and the spikes share one clock.

**Findings in the record:**
- **Times in milliseconds (minor).** Trial and spike times are in milliseconds, but the trial table says "in seconds" and NWB defines spike times in seconds.
- **Subject age (minor).** The age is P0D for cultures from E18 tissue recorded at 8 to 35 days in vitro.
- **Preferring rule differs from the Methods (code_mismatch).** The paper's numbers follow its code's rule for preferring electrodes, which adds a condition Methods 5.3 does not state. Under the Methods' rule only 4 of 27 experiments match the Source Data, and the (0,1) result of Fig. 3e fails (p = 0.63).
- **Stimulation electrodes counted (about the paper).** The 287.7 "non-preferring or inactive" electrodes include the 32 stimulation electrodes, which the Methods say were not recorded. Counting recorded electrodes only gives 255.7.

**Assumptions:** none. Where the claims file names two readings (the preferring rule, and which electrodes the PSTH uses), I ran both. For the non-preferring count I used the total of about 993 that the criterion itself states, and recorded that as a deviation.

**Questions for the authors:** none. **Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Theory claims.** The claims file marks the two derivation claims `data: elsewhere` with no data. The protocol says to test such a claim or block it, but not how to handle a claim that has no data at all. I tested both numerically, as their criteria allow, and recorded that as a deviation.
2. **Where to show a `too_large` estimate.** The protocol says to record the estimate and not run the claim, but not whether the notebook must show the timing. I added a timing cell (`too-large-phi`) and pointed all 15 blocked outcomes at it.
3. **Too large in any run.** Even a full five-hour run could not have computed Φ_mc, so this is not a "blocked for time" case. I recorded it as `too_large` with the per-unit timings.
4. **Outside code read but not run.** The protocol does not say whether code that was only read, or used only to time a step, belongs under `inputs`. I listed it with that stated.

## 4. Runtime and failures

- **Runtime.** About 52 minutes of the 5-hour budget. The full streaming pass was timed during development first: 10 min, 3.8 GB peak memory.
- **Failures.** None in the final run. One development run hit a MemoryError because I passed the wrong array shape to the KLD function; I fixed it before the clean run.
- **Stray files at the repository root.** `.bashrc`, `.idea`, `scripts` and similar are untracked character-device stubs created when the run started. I did not create them and left them alone.
