# Masís Obando, Musslick & Cohen (2025) from OSF w46ev

Tests the findings of [Masís Obando, Musslick and Cohen (2025)](https://doi.org/10.1073/pnas.2416720122)
on [OSF w46ev](https://osf.io/w46ev/), the project the paper's Data Availability names. It holds the
raw jsPsych files of the 197 online participants, the same data as one CSV, the trial tables
prepared for the drift diffusion model (DDM) fits, the HDDM-LAN fits with their posterior samples,
an earlier pilot, and the paper's analysis code.

| Claim | Outcome |
|---|---|
| Exclusions leave 159 participants (58, 50, 51) | Reproduced |
| Signal detection times, mean 310 ms | Reproduced |
| Block 1 accuracy and decision time regressions (Tables S1, S2) | Reproduced |
| Block 1 learning curves (Fig. 3A) | Reproduced |
| Block 1 DDM: drift scales with coherence, thresholds similar at start and falling (Figs. 3E, 3F) | Reproduced, on the deposited posteriors |
| Block 2 decision time rises with Block 1 coherence (Fig. 3B) | Reproduced |
| EVCL fits Block 2 decision times better than greedy (Fig. 3D) | Reproduced |
| Model threshold policies (Fig. 4A, B) | Reproduced |
| Block 2 threshold regression and its variants (Figs. 4C, S11, S12, S14, S15) | Reproduced, on the deposited posteriors |
| Block 2 log decision time regressions (Tables S6, S7; four claims) | Reproduced |
| DDM fit sanity and collapsing bound DIC (Table S11) | Reproduced, on the deposited fits |
| Change in drift predicted by decision time (Tables S3 to S5) | Reproduced |
| Accuracy near chance above 1.5 s (Fig. S6) | Partially reproduced |
| Pilot study without confidence growth (Fig. S2) | Blocked: data missing |
| Model results (Figs. S17 to S20) | Reproduced |
| Decaying threshold model matches Block 2 (Fig. S21) | Partially reproduced, resting on a looser reading of "near 0.5" (the paper's own model gives the same mismatch in the order of conditions); not reproduced is proposed for a third verification round |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The HDDM-LAN fits were not re-run; claims on their posteriors are tested on the posterior samples
the authors deposited, after checking that the fits' input table is the one rebuilt here from the
raw data and that the Block 1 estimates carried into Block 2 are the means of those samples.
Details the claims file left open (what counts as a completed trial, the trial scale, centring,
the model's timing) are taken from the paper's code in the project. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/obando-2025-01.yaml`](../../attempts/obando-2025-01.yaml).

Checks made in the notebook: the project's file list and hashes against the pins; the combined
CSV against all 197 raw files; duplicate recordings (none); trial counts, conditions,
coherences and motion axes per participant; the response limits; the jsPsych clock (RT against
the time between trials); the deposited DDM input table against the trials rebuilt from the CSV
(identical); the Block 1 estimates against the posterior samples (identical); the deposited fits'
specification (formulas, data, bounds, sampler settings), printed from the paper's fit notebooks;
and the numpy model against the paper's own model functions, run with numpy in place of torch
(identical), and against the code's stored outputs.

Problems found: signal detection response times above the 500 ms limit; Block 1 trial 200 coded
as the first trial in the DDM input tables; the Fig. S2 pilot not deposited; recruitment-platform
worker ids in the public files.

- `reproduce_obando_2025.ipynb`: the analysis, about six minutes, most of it streaming files
  from OSF (which may answer bursts of requests with 429; the helper waits and retries).
- `obando.py`: loading with pinned versions and hashes, the trial selection of the paper's code,
  posterior summaries, and a numpy port of the paper's EVCL-LDDM. Other notebooks on this project
  can import it.
