# Round 1 revision: `cui-2013-01`

I answered every point in the verifier's report. No outcome changed, and none was in dispute: 7 claims reproduced, 6 partially reproduced, 7 not reproduced and 9 blocked. All three notebooks ran cleanly (34, 26 and 34 min), the entry check gives 0 errors, and nothing is committed.

## What changed in how outcomes are reported
- **`fig5c-suppression-delayed`** stays not reproduced, now marked `seed_sensitive`. Latency is timed at each kernel's largest lobe, whatever its sign.
    - With the paper's 40 lags, no way of taking the peak reproduces the claim on any split.
    - With 24 lags it is partial on the first split and fails on the other four.
- **`fig7b-dssup-drives-divergence`** and **`fig7c-mo-follows-translation`** are now stated to hold on the first split only, and **`fig5d-nssup-farther`** on two of five.
- **`fig8c-nssup-no-further-gain`** now states its assumption: it would be reproduced if responses were read at the kernel's peak.

## What I added
- **`fit_checks.ipynb`** is a new notebook of checks on the fit:
    - The velocity field matches the dataset's own script.
    - In simulated responses, the fit misses NS-Sup in 7 of 8 cases when antagonistic DS-Sup is also present. This makes `fig6a-antagonistic-with-nssup` weak evidence against the paper.
    - The claims are repeated under other penalty strengths and with the fit run to convergence. Nine claims change outcome under at least one setting.
- **Main notebook:**
    - a table of component signs and latencies for each unit
    - Figure 7A on all the data
    - decoding tested on held-out motions with noise
    - the claims without doubtful files
    - an outcome table for the five splits
- **Four new findings:**
    - Cell77 is not a single unit (major).
    - `GetVelField.m` flips the grid but not the vertical velocity (major).
    - The flow amplitudes have no stated unit (minor).
    - A question for the authors on the sign of the kernels.

## Not done, and why
- **Drift speed** stays blocked with the rest of its claim, because it is defined outside microsaccades, which can't be found at 60 or 75 Hz. The approximation is shown.
- **Values read from the paper's figures** were not re-measured against the PDF.
- **No reader question** was added, as the verifier found no misreading of the paper.

## For round 2
- **Round 1 was not blind.** The summary shared a cell with other text, so the handover tool left it in. It now has its own cell.
- **Decoding errors** shift by up to about 0.1 points between machines.
- **Untracked files** at the repository root (such as `.bashrc` and `scripts`) and `entries/cui-2013/.claude` are not part of this work. Those I looked at are sandbox placeholders. The commit should add files by name.
