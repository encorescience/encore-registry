I've finished steps 1 to 5 of the Author protocol for tiroshi-2019 and run the handover (step 6). The entry is in `entries/tiroshi-2019/` and the record in `attempts/tiroshi-2019-01.yaml`. `entry.py all` passes with 0 errors; the notebook ran in 410 s with a peak of 2.7 GB. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| soma-diameter | Blocked, data_missing (the dataset has no two-photon images) |
| fig2e-phase-shift-full-field-larger | Reproduced (ANCOVA p 4e-7 to 1e-14) |
| fig2f-amplitude-comparable | Reproduced, rests on an assumption (comparison made per cell) |
| figs1-voltage-independence | Reproduced, rests on an assumption; the optional test with holding potential as a factor does find a voltage effect |
| table1-cable-fit | Not reproduced (tau 8.9 and 11.5 ms match; rho 0 and 0.315 do not) |
| figs1-rho-minus60 | Not reproduced (0.321 at -60 mV, 0.720 at -50 mV) |
| fig3c-rise-time-larger-full-field | Reproduced (1.48 vs 3.64 ms, p 7e-5) |
| figs2-decay-not-different | Reproduced |
| fig3d-prc-distinct-earlier-peak | Reproduced (peaks at 0.818 and 0.733) |
| fig3d-prc-type-one | Not reproduced (the whole curve sits on an offset of about -0.02) |
| fig4b-barrage-raises-rate | Partially reproduced (tests hold; increases are 40 to 67% and 30 to 55%, not 33% and 19%) |
| fig4b-rates-similar-across-conditions | Reproduced |
| fig4c-psth-peak-delayed | Reproduced, rests on an assumption (PSTH aligned on the 3.0 s barrage start; aligned on the first pulse it would be partial) |
| fig5-current-entrainment | Not reproduced (all 17 current-injection trials are locked) |
| fig6-model-locking-phases | Reproduced (0.536 and 0.599) |
| fig6i-full-field-locks-later | Reproduced, but only with the amplitude-weighted circular mean |
| fig6i-entrainment-efficacy | Reproduced |

## 2. Dataset, assumptions, questions

**Dataset:** one 2.6 GB `data.tar.gz` holding four MATLAB 7.3 files, streamed once. The version is recorded as `unversioned`: there is only `live/`, and the paper cites no version.

Findings about the data:
- **Entrainment "cells" are trials (major):** the file lists 97 "cells", but they are trials of 6 cells. There is no cell identifier and no stimulus frequency in the metadata; I grouped the trials by file times.
- **Barrages differ between cells:** the proximal recordings hold three different pulse trains (mean intervals 1.95, 2.21 and 3.00 ms). The paper says every cell got the same set, at 2.17 ms.
- **Other, minor:**
  - The barrage structure is named `Figure3D`, not `BarrageStimulation` as documented.
  - Four ChR2 recordings have fewer than 25 repetitions.
  - Six entrainment trials are at 1.5 or 2 Hz, below the paper's 2.5 to 21 Hz.
  - Channel order differs between files, and the current-injection trials hold a fourth channel the description doesn't list.
  - The same cells appear at -60 and -50 mV under different names.
  - One -70 mV recording is split across two files.
  - The two-photon images are missing.

**Assumptions:**
- Fig 2F amplitudes are compared one value per cell.
- The PSTH is aligned on the barrage start at 3.0 s, following the Methods' "step-like onset".
- The trials are grouped into 6 cells by file times; no outcome depends on this.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- At what level and with what test Fig 2F amplitudes were compared.
- Whether the PSTH was aligned on the barrage start or the first pulse.
- How the mean locking phase was averaged, and how the natural rate was measured.
- How the PRC offset and the rate percentages were obtained, and how rho was fitted.

I also recorded one paper inconsistency: Table 1 gives sigma in (ms)^-1/2, which can't work in Eq 8 if t is in ms.

**Questions to a reader:** none.

## 3. Protocol gaps

1. The claims file needs equations the extracted text lost and gives no source for them. I read them from the PLoS JATS XML and listed it under `inputs`. The protocol doesn't say whether the paper's own typeset text counts as an input.
2. When a test the criterion requires can't be run (fig5 has no unlocked trials), the protocol doesn't say whether that is `not_reproduced` or `blocked`. I chose `not_reproduced`, because the data contradict the statement.
3. It is unclear whether the "several readings" rule applies to how a claim of absence is pooled (fig2f). I adopted one level as an assumption and showed the other.
4. If a criterion runs a test only "as a variant" and that test contradicts the statement (figs1, voltage effect), the protocol only says to put it in the notes. I did that, and the outcome stays reproduced.
5. `measured` can't hold values that aren't defined (lambda is infinite when rho is 0). I listed only the four fitted parameters and said so in the notes.
6. The protocol forbids writing data to disk but not cached reductions used during development. I pickled reduced arrays to `$TMPDIR` while developing; the entry itself streams.

## 4. Runtime and failures

- The work took about 1.5 h (05:11 to 06:42 UTC). Streaming the data takes 4.5 to 7 min per run.
- Nothing failed in the final runs. During development I fixed a 0/0 in Eq 2 at rho = 0, and switched the phase model from Euler to adaptive Runge-Kutta because S1 Appendix sets `METH=qual`.
- The working tree has untracked dotfiles in the repo root (`.bashrc`, `.gitconfig` and others). They are device files the sandbox created at 05:10, before I started, and I left them alone.
