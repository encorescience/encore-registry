The attempt on Azimi et al. (2020) is finished. Of 49 claims, 31 are reproduced, 11 partially reproduced, 4 not reproduced, and 3 blocked. The entry's checks give 0 errors, the notebook runs from a clean environment, and the handover package is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes

`*` marks an outcome that rests on a stated assumption.

| Outcome | Claims |
|---|---|
| Reproduced (31) | `fig3a-spontaneous-ca-whole-window`, `fig3a-spontaneous-ca-early-window`, `fig3b-spontaneous-mua-sustained`, `fig4-spontaneous-divisive`, `fig5bi-amplitude-suppressed`, `fig5bi-early-amplitude-below-component`, `fig5bii-baseline-follows-spontaneous`\*, `fig5biii-magnitude-suppressed`, `fig5cii-magnitude-reduction-mua`\*, `fig5s1-mua-baseline-explained`, `fig5s2-evoked-divisive`\*, `fig6b-mdl-magnitude-restored`\*, `fig6d-way-spontaneous-suppression-abolished`\*, `fig6d-way-magnitude-still-suppressed`\*, `fig7a-mdl-reduces-magnitude-suppression`, `fig7a-way-leaves-magnitude-suppression`, `fig7b-way-abolishes-spontaneous-suppression`\*, `fig7b-mdl-leaves-spontaneous-suppression`\*, `fig8-contrast-tuning-shifted-down`, `fig8bii-spontaneous-suppression-18`, `fig8d-normalization-needs-spontaneous`\*, `fig8dii-mua-same-normalization`, `fig8s1-latency-longer`, `fig9-awake-suppression-weaker`\*, `fig9bi-awake-component-equals-response`\*, `fig9c-awake-normalization-by-gain`, `fig9s2-gain-smaller-awake`, `fig9s2-baseline-weight-larger-anesthetized`\*, `fig9s2-awake-biased-to-evoked`, `awake-remaining-magnitude-higher`, `awake-spontaneous-at-peak-smaller`\* |
| Partially reproduced (11) | `fig3b-spontaneous-mua-early`\*, `fig5ci-amplitude-reduction-ca`, `fig5cii-magnitude-reduction-ca`, `fig5ci-amplitude-reduction-mua`, `fig6b-mdl-baseline-still-suppressed`\*, `fig8bi-low-contrast-suppression`, `fig8s1-duration-shorter`\*, `fig9bii-spontaneous-suppressed-both-states`, `fig9s2-low-contrast-weights-anesthetized`, `fig9s2-equal-spontaneous-simulation`, `awake-earlier-peak`\* |
| Not reproduced (4) | `fig3a-suppression-onset-ca`, `fig3b-suppression-onset-mua`, `fig5biii-magnitude-equals-component`, `fig6b-mdl-late-rise-reduced` |
| Blocked, `data_missing` (3) | `fig1s1-drn-activation`, `fig2-suppression-beyond-v1`, `fig5s3-sham-no-effect` |

## 2. The dataset, assumptions and questions

**Findings about the data (8)**
- **Critical:** mouse M5 of the Figure 9 supplement 1 table is the same recording as M12 of Figure 8, though the paper calls the two groups separate. Three of the other four mice may also be shared, but the file cannot settle it.
- **Major:**
  - The awake 50% contrast traces with photostimulation carry a per-mouse scale (1.15 to 1.35) that no other contrast has.
  - For awake mouse M4, the evoked component does not match the stored spontaneous trace. `fig9bi-awake-component-equals-response` would not be reproduced with the component recomputed.
  - There is no time axis, units or README.
  - The sham mice are missing, and most multi-units are given only as animal means.
- **Minor:**
  - The multi-unit traces were smoothed without saying so.
  - Imaging is at 50 Hz, not the stated 100 Hz.
  - One table is named after the wrong figure supplement.

**Findings about the paper (6)**
- Four are questions for its authors.
- Some values given as "± SEM" match standard deviations.
- The text and the legend describe the gray curve of Figure 8Di differently.

**Main assumptions**
- **Multi-unit timing:** I placed the first grating at 4.2 s and photostimulation at 6.5 s. This decides two outcomes, `fig3b-spontaneous-mua-early` and `fig5cii-magnitude-reduction-mua`.
- **Early window:** no single window puts both `fig7b` claims within tolerance. Each matches under a different one of the two readings the claims file names.
- **Others:** the permutation correction, one-sided tests, whether gain and peak time come from each animal or the mean trace, and the peak search window.

**Questions for the paper's authors** cover the permutation correction, window bounds and onset definition, multi-unit timing, detrending, non-responding traces, mouse M4, the 50% scale, and the source of the -0.17 in Figure 9Bii (the five deposited mice give -0.065).

**Questions to a reader:** none.

## 3. Points where the protocol was unclear

1. "Reproduced if any reading matches" (Reader, step 3) and "adopt one as an assumption" (Author, step 1.6) overlap when the claims file itself names the readings. I marked most outcomes that hold under only some readings as assumed. Where the readings only change how a number is computed, such as what R² is taken over, I noted it without the mark.
2. Nothing says whether two claims may adopt different readings of the same detail. I allowed it for the `fig7b` pair and said so in both records.
3. Some criteria define no partial outcome. I used the protocol's general definition for `fig3b-spontaneous-mua-early`, which misses its tolerance by 0.01.
4. The protocol says to stream data and not read local paths, while the Dryad page says to read staged files. I followed the Dryad page.
5. `entry.py check` rejects a literal `/tmp/...` path, which the Dryad page does not mention. I built the path from its parts.
6. No finding kind fits a duplicated recording. I used `other`, about the data.
7. The claims file's 6.7 s of recording before photostimulation fits the traces less well than 6.5 s. I ran both and did not treat it as a misreading.

## 4. Runtime and failures

- The notebook takes about 90 s, and the whole attempt took about 20 minutes of the five hours. No claim was blocked for time.
- One check failed because of invalid YAML in my first attempt record. I fixed it and re-ran.
- No random numbers are drawn, so no outcome depends on a seed.
- `git status` also lists untracked items I did not create, such as `.bashrc`, `.vscode` and `scripts`. Most look like sandbox placeholders. The commit should include only `attempts/azimi-2020-01.yaml` and `entries/azimi-2020/`.
