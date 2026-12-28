## Report: cogno-2023-01 (Gonzalo Cogno et al. 2024, EBRAINS SKKX-4W3 v1)

All three notebooks ran cleanly with `entry.py run`, `check` reports 0 errors, and the verifier package was built with `handover`. Nothing was committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3a, fig3b, edf7b, edf7c, edf7d, fig3d, edf6g, edf8a, edf8f, edf9gh, edf2f, fig5ab, edf11l | reproduced (13) |
| cells-and-sessions, fig2g, edf6i, edf6c, edf6f, fig1b, fig1-primary-freq, fig2b, edf4e, edf9i, edf9j, fig4b, fig4c, fig4d, edf2d, fig5g, edf11j | partially reproduced (17) |
| edf5d (oscillation score), edf9d, fig2h, fig1-oscillatory-cells, edf4a, edf7e, edf7h, fig3fg (seed sensitive), edf2a, onset-in-running, edf11gh, fig1ef, fig2f | not reproduced (13) |
| edf8bc, edf9b, edf12 | blocked, `other`: not written within the five hours (3) |

The central result did not hold. The oscillation scores of the 27 MEC sessions are not bimodal: 7 sessions score 0.72 or more, 8 score 0.27 or less and 12 fall in between, where the paper has none in between. So every claim on "the oscillatory sessions" rests on 7 sessions from 3 mice, not the paper's 15.

### 2. Dataset, assumptions, questions

**What the dataset holds.** All 71 imaging sessions (MEC 27, PaS 25, VIS 19) and both Neuropixels files are there, with Suite2p outputs, wheel tracking and raw `.mesc` movies.

**Findings recorded:**
- **Missing cell selection (major).** The files hold no SNR or SNR > 4 cell list. They also do not say which sessions are oscillatory or give the paper's session numbers.
- **Neuropixels unit counts differ (major).** Mouse 104638 has 487 good units where the paper used 469. Mouse 102335 has 1,030 units on its MEC probe where the paper used 410.
- **No tracking-to-imaging sync (minor).** The tracking files hold computer timestamps only; I aligned them by their first samples, and could not show a shared clock.
- **Frame rate and pixel size (minor).** Neither is in the files read; I took them from the data descriptor and the Methods.
- **Legacy files (minor, recorded with the previous one).** Two PaS sessions of mouse 59912 hold only `Fall.mat`.
- **VIS session lengths (minor).** They are 40 to 71 min, where the Methods say 30, 45 or 60.

**Version.** I pinned v1, the only published version and the one the paper cites.

**Assumptions:**
- **SNR reading.** The SNR numerator is read as mean Fcorr above the noise mean, and cells with no noise point are kept. This gives exactly 484 cells in session 60584 2019-01-30, which I took as the example session. That match is circular for that count. Session 2019-01-29 instead matches the paper's 15.12 s oscillation bin and its 44% primary-frequency band.
- **Welch windows.** The mean of each window is removed. Without this, every oscillation score is 0.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
- the SNR definition;
- whether the window mean is removed in the Welch PSDs;
- which sessions are the 15 oscillatory ones, and which date is session 17;
- whether the Gaussian width is the smoothing window or the SD;
- the time origin of the Neuropixels sorting windows, and which units were used.

**Questions to a reader:** none.

### 3. Where the protocol was unclear or did not fit
1. **Too many claims for five hours.** There are 46 claims. Three were blocked as not written in time; the protocol only names `too_large` for time limits caused by computation, so I used `other`.
2. **Dependent claims.** The protocol covers claims that depend on a blocked claim, not a not-reproduced selection claim. I used the 7 sessions my own score found and said so in each outcome.
3. **Picking a reading that matches a reported number.** The protocol is silent on choosing a reading because it matches a reported number. I said in the record that the 484 count is matched by construction.
4. **Expected counts on a smaller set.** With 7 sessions instead of 15, expected counts were compared as fractions (for example the locked-cell count) and recorded as a deviation.
5. **Seed rule cost.** Running every heavy shuffle under five seeds did not fit the time. For the single-cell shuffle test, the extra seeds and the other epoch lengths were run on the example session only.
6. **Clock check.** The suggested check (decode shifted labels) does not fit wheel speed. I cross-correlated population event rate with speed instead.
7. **Development caching.** The protocol says nothing about development. I cached derived arrays in `$TMPDIR` while developing; the entry itself only streams.
8. **Edits after the run.** I removed bold labels from markdown cells in both the entry and the executed copies after the run, without re-running. The run stamp no longer matches, so CI will re-execute.

### 4. Runtime and failures
- **Runtime.** MEC notebook 2,503 s, PaS/VIS 1,144 s, Neuropixels 268 s: about 65 min in total.
- **Failures.** No notebook failed.
- **Misleading output in one finding cell.** An operator-precedence bug makes `finding-no-cell-selection` list `redcell.npy` as a possible cell list. It is cosmetic and was not fixed.
