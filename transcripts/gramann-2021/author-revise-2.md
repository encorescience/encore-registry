# gramann-2021 · author-revise-2 · run 53218382478

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/gramann-2021/verifier-2-report.md; ls -la . entries/gramann-2021 entries/gramann-2021/* transcripts/gramann-2021 paper questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (42.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/b8u289b6f.txt

Preview (first 2KB):
Sat Jan  2 00:06:18 UTC 2027
# Verifier report, round 2

Counts from the claims file and attempt record: 43 claims; 16 reproduced, 11 partially reproduced, 13 not reproduced, 3 blocked. 29 outcomes are `assumed: true` (all 25 EEG claims and 4 on behaviour), and 10 are seed-sensitive. I read all printed outputs, the helper's selection, test and criteria functions, and all 43 plots. I ran no analysis code: numpy is not available here. Cell indices count from 0 over all cells.

## 1. Outcomes and assumptions

**I agree with 42 of 43 outcomes and disagree with one.**

**Disagree: `fig3-parietal-joyr`, recorded as partially reproduced. I judge it not reproduced.**
- The significance depends on the random draw of permutations. Cells 75 and 87 test the same parietal joyR maps of the main seed with different draws.
  - Cell 75: smallest corrected p 0.0071, with 41% of the 3-9 Hz bins and 66% of the 13-30 Hz bins significant.
  - Cell 87: smallest corrected p 0.0112, so no significant bin.
- With 12 participants the exact two-sided p cannot be below 2/4096 = 0.00049, almost the same as 1/2001. The chance that 2,000 flips never hit the observed or the mirrored sign pattern is about 38%.
- With 20,000 permutations, a closer estimate of the same test, the outcome is not reproduced (cell 75).
- All four check seeds fail, including the three with a cluster within 17.2 units.
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/b4c9klbv0.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/b8u289b6f.txt",
 "allow_large": true
}
```

```
1	Sat Jan  2 00:06:18 UTC 2027
2	# Verifier report, round 2
3	
4	Counts from the claims file and attempt record: 43 claims; 16 reproduced, 11 partially reproduced, 13 not reproduced, 3 blocked. 29 outcomes are `assumed: true` (all 25 EEG claims and 4 on behaviour), and 10 are seed-sensitive. I read all printed outputs, the helper's selection, test and criteria functions, and all 43 plots. I ran no analysis code: numpy is not available here. Cell indices count from 0 over all cells.
5	
6	## 1. Outcomes and assumptions
7	
8	**I agree with 42 of 43 outcomes and disagree with one.**
9	
10	**Disagree: `fig3-parietal-joyr`, recorded as partially reproduced. I judge it not reproduced.**
11	- The significance depends on the random draw of permutations. Cells 75 and 87 test the same parietal joyR maps of the main seed with different draws.
12	  - Cell 75: smallest corrected p 0.0071, with 41% of the 3-9 Hz bins and 66% of the 13-30 Hz bins significant.
13	  - Cell 87: smallest corrected p 0.0112, so no significant bin.
14	- With 12 participants the exact two-sided p cannot be below 2/4096 = 0.00049, almost the same as 1/2001. The chance that 2,000 flips never hit the observed or the mirrored sign pattern is about 38%.
15	- With 20,000 permutations, a closer estimate of the same test, the outcome is not reproduced (cell 75).
16	- All four check seeds fail, including the three with a cluster within 17.2 units.
17	- The notebook calls the outcome fragile, but never says that the draw alone can change it.
18	
19	**Agree by the criterion, but the evidence is weak**
20	
[... 628 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,480p docs/protocol.md
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,735p docs/protocol.md; sed -n 822,879p docs/protocol.md
```

```
outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

**Plots.** A plot is there to let a reader see the result or the problem
without working through the code. Draw one for each tested claim and for each
`critical` or `major` finding about the data, unless a plot would add nothing.
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gramann-2021; cat README.md entry.yaml; ls -la ~/.cache /data ../../executed ../../executed/* 2>/dev/null; nproc; free -g; df -h .; ls ../../attempts | grep gramann; wc ../../attempts/gramann*; which uv python
```

```
# Gramann, Hohlefeld, Gehrke & Klug (2021) on OpenNeuro ds004460

Tests the findings of [Gramann et al. (2021)](https://doi.org/10.1038/s41598-021-97749-8) on
[ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0. Participants turned
their whole body in virtual reality (physR) or a joystick-controlled view (joyR) after a moving sphere, and
turned back to the heading they started from, while EEG and motion were recorded.

| Claims | Outcome |
|---|---|
| Heading error, absolute (`fig1d-`, 7 claims) | all reproduced |
| Heading error, signed (`supp-relative-`, 5 claims) | 4 reproduced; the change of sign at about 110 degrees partially reproduced |
| Reaction time (`supp-reaction-time`, `supp-reaction-time-no-direction`) | reproduced |
| Duration of the rotation and its velocity bins (`supp-velocity-bins`) | not reproduced; the durations match, the bins do not |
| Presence and simulator sickness (`supp-presence`, `supp-sickness-increase`, `supp-sickness-same`) | blocked, data missing |
| Source clusters (`fig1e-`, 3 claims) | RSC partially reproduced; the two claims on the other clusters not reproduced |
| Amplitude and velocity (`fig2-`, 6 claims) | eye and brain amplitudes reproduced; neck, joyR distances and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
| Percentages of significant RSA fields (`supp-rsa-`, 5 claims) | eye, RSC, parietal and occipital partially reproduced; neck not reproduced |
| Spectral perturbations (`fig3-`, 11 claims) | 1 reproduced (no alpha desynchronization in physR), 2 partially reproduced, 8 not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
python3 $TMPDIR/show.py entries/gramann-2021/eeg.ipynb > $TMPDIR/eeg.txt; python3 $TMPDIR/show.py entries/gramann-2021/behaviour.ipynb > $TMPDIR/beh.txt; wc $TMPDIR/*.txt; ls $TMPDIR
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/show.py", line 2, in <module>
    nb=json.load(open(sys.argv[1]))
                 ~~~~^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/gramann-2021/eeg.ipynb'
Traceback (most recent call last):
  File "/tmp/claude-1001/show.py", line 2, in <module>
    nb=json.load(open(sys.argv[1]))
                 ~~~~^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/gramann-2021/behaviour.ipynb'
0 0 0 /tmp/claude-1001/beh.txt
0 0 0 /tmp/claude-1001/eeg.txt
0 0 0 total
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
beh.txt
eeg.txt
plugin-tool-staging
show.py
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT\n'+''.join(o['text']))
        elif 'data' in o: print('--- OUT '+str(list(o['data']))+ (''.join(o['data'].get('text/plain',''))[:500]))
        else: print('--- OUT', o.get('ename'))
E
python3 $TMPDIR/show.py executed/gramann-2021/eeg.ipynb > $TMPDIR/eeg.txt; python3 $TMPDIR/show.py executed/gramann-2021/behaviour.ipynb > $TMPDIR/beh.txt; wc $TMPDIR/*.txt; sed -n 1,420p $TMPDIR/eeg.txt
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/b7h4muh3k.txt

Preview (first 2KB):
  1162  11500  79664 /tmp/claude-1001/beh.txt
  1574  20287 146019 /tmp/claude-1001/eeg.txt
  2736  31787 225683 total

=== [0] markdown id=c000 tags=None
# Gramann et al. (2021), part 2: source clusters, velocity and amplitude, spectral perturbations

**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).

**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0), the newest published snapshot; the paper cites none. The EEG is streamed in byte ranges from that snapshot and nothing is written to disk.

**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement and the images of Figures 1 to 3. `behaviour.ipynb` holds the data checks and the claims on behaviour. M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`; BP is the authors' toolbox, bemobil-pipeline at commit 4161fd5f.

**What had to be substituted.** The dataset holds raw EEG only. The channels and segments the authors removed by hand, their AMICA decomposition and their clusters are not in it and not public. This notebook therefore makes a new decomposition (reading (b) of M4), with these steps in place of theirs:

| Paper | Here |
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gramann-2021/spotrot.py | sed -n 1,520p
```

```
"""Loading and measures for OpenNeuro ds004460 (Gramann et al. 2021, full-body and joystick rotation).

Where the parameters come from. "M1" to "M6" are the methods in the opening comment of
claims/gramann-2021.yaml, which cites the paper (doi:10.1038/s41598-021-97749-8) and its supplement. "BP" is the
authors' toolbox, github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f. "Substitution" marks a step the
paper did by hand or with software not run here. "Standard choice" marks a detail that the paper does not give
and that is not expected to change an outcome.

Nothing is written to disk. Files are read over HTTP from the pinned snapshot, EEG in byte ranges.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
# The clusters change with rounding, so every machine takes the same code path (AVX2, no AVX-512).
for _k, _v in (("OPENBLAS_CORETYPE", "Haswell"), ("NPY_DISABLE_CPU_FEATURES", "X86_V4 AVX512_ICL AVX512_SPR"),
               ("NUMBA_CPU_NAME", "haswell"), ("NUMBA_CPU_FEATURES", "+avx2,+fma,+bmi,+bmi2")):
    os.environ.setdefault(_k, _v)
import gzip
import io
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gramann-2021/spotrot.py | sed -n 520,1400p
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/b1170cot4.txt

Preview (first 2KB):
    f = np.stack([abs(mu).mean(0), mu.std(0), sd.mean(0), sd.std(0)])
    score = (f / np.median(f, 1, keepdims=True)).sum(0)
    return np.r_[np.repeat(score > np.quantile(score, 1 - frac), 250), np.ones(X.shape[1] - n * 250, bool)]


def infomax(Z, maxit=100, tol=2e-3, W=None, m=7, block=8192):
    """Substitution for AMICA: extended infomax ICA on whitened data by preconditioned L-BFGS (the algorithm of
    Picard, Ablin, Cardoso and Gramfort 2018), in float32 blocks. Deterministic; starts from the identity."""
    N, T = Z.shape
    I = np.eye(N)
    W, sgn = (I.copy() if W is None else W.copy()), np.ones(N)
    sub = Z[:, ::max(1, T // 30000)]

    def ev(W, sgn):
        G, W4, s4 = np.zeros((N, N)), W.astype("f4"), sgn[:, None].astype("f4")
        a2, y2, lc = np.zeros(N), np.zeros(N), np.zeros(N)
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 585,800p entries/gramann-2021/spotrot.py
```

```
s, r = -step * q, Gn - G
        if (s * r).sum() > 0:
            S, R = (S + [s])[-m:], (R + [r])[-m:]
        W, L, G, crit = Wn, Ln, Gn, cn
    return W, it, float(gn)


NF_CLUST, NF = 20, 40


def wavelets(nf, nfft):
    """M5: 3 to 100 Hz log spaced, 3 cycles at 3 Hz to 50 at 100 Hz (newtimef with cycles [3 0.5], log increase).
    Fourier transforms of Morlet wavelets with EEGLAB's width, SD = cycles / (2 pi f)."""
    f = np.geomspace(3, 100, nf)
    sd = np.geomspace(3, 3 * 100 / 3 * 0.5, nf) / (2 * np.pi * f)
    w = np.fft.fftfreq(nfft, 1 / FS)
    return f, np.exp(-0.5 * (2 * np.pi * (w[None] - f[:, None]) * sd[:, None]) ** 2).astype("f4")


def warp_times(tout, on, off, mon, moff):
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 800,1000p entries/gramann-2021/spotrot.py
```

```
S[o, a] -= X[i, a]
        if moved == 0:
            break
    d2 = np.zeros(n)
    for i in range(n):
        for a in range(m):
            d2[i] += (X[i, a] - C[a, lab[i]]) ** 2
    return lab, d2


@numba.njit(fastmath=True, cache=False)
def _kmeans(X, k, reps, seed, maxit=100):
    """Best of reps runs of Lloyd's algorithm from k-means++ starts (MATLAB's default start)."""
    np.random.seed(seed)
    n, m = X.shape
    best, bl, bd, bC = np.inf, np.zeros(n, np.int64), np.zeros(n), np.zeros((m, k), np.float32)
    for _ in range(reps):
        C, d = np.empty((m, k), np.float32), np.full(n, np.float32(np.inf), np.float32)
        j = np.random.randint(n)
        for c in range(k):
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1300p entries/gramann-2021/spotrot.py
```

```
for L, m in obs:
        p = np.array([(1 + (null >= x).sum()) / (n + 1) for x in m])
        M |= np.isin(L, 1 + np.flatnonzero(p < alpha))
    return M


# ---------------------------------------------------------------- velocity binning and RSA (M6)

def velocity_bins(a):
    """Mean baseline-corrected Hilbert amplitude of one participant in one cluster: (2 conditions, 9 bands,
    10 velocity bins), averaged over the cluster's components. EEG taken 100 ms after the motion sample."""
    r, comps, T, mot = a
    res, nep = np.zeros((len(comps), 2, 9, 10)), []
    for ci, c in enumerate(CONDS):
        d = T[T.c == c]
        du = d.off - d.on
        d = d[np.isfinite(d.on) & np.isfinite(d.off) & (d.on < d.t1) & (du > 0.5) & (du < 15)
              & ~d.mark & (d.r200 <= 5)]
        g, _, v = mot[c]
        seg = r["act"][comps, r["ofs"][ci]:r["ofs"][ci] + r["lens"][ci]].astype("f8")
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,260p $TMPDIR/eeg.txt | cut -c1-1800
```

```
=== [0] markdown id=c000 tags=None
# Gramann et al. (2021), part 2: source clusters, velocity and amplitude, spectral perturbations

**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).

**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0), the newest published snapshot; the paper cites none. The EEG is streamed in byte ranges from that snapshot and nothing is written to disk.

**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement and the images of Figures 1 to 3. `behaviour.ipynb` holds the data checks and the claims on behaviour. M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`; BP is the authors' toolbox, bemobil-pipeline at commit 4161fd5f.

**What had to be substituted.** The dataset holds raw EEG only. The channels and segments the authors removed by hand, their AMICA decomposition and their clusters are not in it and not public. This notebook therefore makes a new decomposition (reading (b) of M4), with these steps in place of theirs:

| Paper | Here |
|---|---|
| bad channels removed by hand (mean 17.6) | automatic rule on the correlation of each channel with its interpolation from its neighbours |
| bad segments removed by hand | the worst 10% of 1 s windows by amplitude |
| AMICA | extended infomax ICA (one model), 250 Hz, after PCA to the data's rank |
| DIPFIT | the same head model (DIPFIT's `standard_vol.mat`), lead field by MNE, one dipole per component |
| ICLabel in EEGLAB | the same network, through mne-icalabel; a component is kept when its summed brain and other score is above 0.7, as in BP's `bemobil_clean_with_iclabel.m` |

All outcomes here rest on this substitution.
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 260,560p $TMPDIR/eeg.txt | cut -c1-1800
```

**Agent calls Bash**

```bash
sed -n 560,860p $TMPDIR/eeg.txt | cut -c1-1800
```

```
-> not_reproduced
seed +1000 parietal : participants 16, components 21, ratio 1.31, RV 16.5%; centroid 59, -67, 30, 17.15 from the legend's; counts, ratio, RV within tolerance: [False, True, False]
seed +1000 occipital: participants 14, components 23, ratio 1.64, RV 10.0%; centroid 19, -73, 39, 22.66 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
seed +2000 parietal : participants 16, components 32, ratio 2.00, RV 23.9%; centroid 54, -71, 16, 14.58 from the legend's; counts, ratio, RV within tolerance: [False, False, False]
seed +2000 occipital: participants 16, components 30, ratio 1.88, RV 11.1%; centroid 15, -76, 43, 24.09 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
seed +3000 parietal : participants 14, components 20, ratio 1.43, RV 12.9%; centroid 14, -81, 37, 37.40 from the legend's; counts, ratio, RV within tolerance: [True, True, True]
seed +3000 occipital: participants 14, components 20, ratio 1.43, RV 12.9%; centroid 14, -81, 37, 17.25 from the legend's; counts, ratio, RV within tolerance: [True, True, False]
   -> not_reproduced
seed +4000 parietal : participants 15, components 24, ratio 1.60, RV 18.1%; centroid 53, -70, 32, 13.96 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
seed +4000 occipital: participants 15, components 27, ratio 1.80, RV 10.6%; centroid 9, -77, 44, 24.49 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
   -> not_reproduced
parietal: clusters nearest to the legend's centroid (44, -63, 23) in the main solution, with any number of participants
 n_sub  n_ic  ratio    rv     x      y     z     d
    12    15   1.25 17.66 61.27 -55.73 24.34 18.79
    12    18   1.50 11.70 32.77 -75.75 41.04 24.78
    13    32   2.46 26.48 51.92 -81.79  6.74 26.08
     7     8   1.14 13.99 32.48 -27.78 44.69 42.94
occipital: clusters nearest to the legend's centroid (9, -81, 20) in the main solution
[... 281 more lines not kept]
```

```
for ax, (n, c) in zip(axes[0], items):
        o = 90 * sr.CONDS.index(c)
        R = RSA[0, n]["rdm"][o:o + 90, o:o + 90].sum(1).reshape(9, 10) / 89
        g = sr.grading(RSA[0, n], c)
        im = ax.imshow(R, aspect="auto", origin="lower", cmap="viridis", extent=(.5, 10.5, -.5, 8.5))
        ax.set(yticks=range(9), yticklabels=[f"{b}{' *' if s else ''}" for b, s in zip(BL, g.graded)], xlabel="velocity bin", title=f"{TITLE[n]}, {'physR' if c == 'body' else 'joyR'}")
        fig.colorbar(im, ax=ax)
    axes[0, 0].set_ylabel("band (Hz); * graded")
    fig.suptitle("Mean ranked distance of each velocity bin to the other fields", fontsize=10)
    plt.tight_layout()
    plt.show()


gr = pd.DataFrame({f"{TITLE[n]} {c}": dict(here=sr.grading(RSA[0, n], b).graded.sum(), shuffled=np.mean([sr.grading(NULL[r, n], b).graded.sum() for r in range(NNULL)]),
                                           shuffled_max=max(sr.grading(NULL[r, n], b).graded.sum() for r in range(NNULL))) for n in NAMES for c, b in (("physR", "body"), ("joyR", "joy"))}).T
print("graded bands of 9 in the main solution, and with the velocity bins shuffled within participant, condition and band (mean and maximum of 40 draws):")
print(gr.round(1).to_string())
print(f"RSA done ({(time.time() - t_start) / 60:.1f} min so far)")
--- OUT
graded bands of 9 in the main solution, and with the velocity bins shuffled within participant, condition and band (mean and maximum of 40 draws):
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 860,1180p $TMPDIR/eeg.txt | cut -c1-1800
```

```
null_of("fig2-physr-narrow-distance")
grade_plot([(n, "body") for n in ("rsc", "parietal")])
--- OUT
rsc physR seed +0: graded bands ['4-6.5', '7-9.5', '22-24.5', '28-30.5']
         4-6.5  7-9.5  10-12.5  13-15.5  16-18.5  19-21.5  22-24.5  25-27.5  28-30.5
rho       0.28   0.16    -0.21    -0.85    -0.79    -0.87     0.75    -0.73     0.67
sig_pct   2.81  11.35     2.92     0.00     0.79     3.71     0.34     1.69     1.57
rsc physR seed +1000: graded bands ['4-6.5', '7-9.5', '22-24.5', '28-30.5']
rsc physR seed +2000: graded bands ['7-9.5', '22-24.5', '28-30.5']
rsc physR seed +3000: graded bands ['4-6.5', '7-9.5', '22-24.5', '28-30.5']
rsc physR seed +4000: graded bands ['4-6.5', '7-9.5', '10-12.5', '22-24.5', '28-30.5']
   band with most significant fields, by seed: ['7-9.5', '7-9.5', '7-9.5', '7-9.5', '7-9.5']
parietal physR seed +0: graded bands ['4-6.5']
         4-6.5  7-9.5  10-12.5  13-15.5  16-18.5  19-21.5  22-24.5  25-27.5  28-30.5
rho       0.92   0.15    -0.98    -0.98     0.88     0.38    -0.56     0.53    -0.64
sig_pct   0.34   0.00     0.00     0.34     0.00     0.00     0.00     0.00     0.00
parietal physR seed +1000: graded bands ['4-6.5', '7-9.5']
parietal physR seed +2000: graded bands ['4-6.5', '13-15.5', '19-21.5']
parietal physR seed +3000: graded bands ['4-6.5', '7-9.5', '10-12.5', '22-24.5', '25-27.5', '28-30.5']
parietal physR seed +4000: graded bands ['4-6.5', '7-9.5', '16-18.5']
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1180,1580p $TMPDIR/eeg.txt | cut -c1-2500
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/brcjg0lvd.txt

Preview (first 2KB):
   13-60 Hz, outward rotation (35% of the plane): -0.11 (0/0); -0.13 (0/0); -0.02 (0/0); -0.16 (0/0); -0.13 (0/0)
      variants, main seed: pre200 -0.12 (0/0); shift -0.07 (0/0); base_ersp -0.12 (0/0); avg_bp -0.21 (0/0); rank_time -0.11 (0/0); boot -0.11 (0/0); perm20k -0.11 (0/0); clust -0.11 (0/0); fdr05 -0.11 (0/0); artefact -0.11 (0/0); either -0.11 (0/0); n14 -0.11 (0/0); q_both -0.11 (0/0)
eye physR, smallest FDR-corrected p of any bin, by seed: [0.0106, 0.0061, 0.0079, 0.0149, 0.0093]
   4-7 Hz, outward rotation (12% of the plane): +1.49 (0/0); +1.56 (0/31); +1.42 (0/13); +1.53 (0/0); +1.61 (0/27)
      variants, main seed: pre200 +1.49 (0/17); shift +2.21 (0/34); base_ersp +1.63 (0/0); avg_bp +1.03 (0/0); rank_time +1.50 (0/0); boot +1.49 (0/0); perm20k +1.49 (0/14); clust +1.49 (0/46); fdr05 +1.49 (0/39); artefact +1.49 (0/0); either +1.49 (0/0); n14 +1.49 (0/0); q_both +1.51 (0/0)
   8-12 Hz, outward rotation (10% of the plane): +1.06 (0/0); +1.03 (0/23); +0.90 (0/17); +1.08 (0/0); +1.03 (0/19)
      variants, main seed: pre200 +0.99 (0/14); shift +1.49 (0/42); base_ersp +1.19 (0/0); avg_bp +0.76 (0/0); rank_time +1.05 (0/0); boot +1.06 (0/0); perm20k +1.06 (0/9); clust +1.06 (0/50); fdr05 +1.06 (0/51); artefact +1.06 (0/0); either +1.06 (0/0); n14 +1.06 (0/0); q_both +1.08 (0/0)
   22-30.5 Hz, outward rotation (6% of the plane): +0.14 (0/0); +0.15 (0/0); +0.11 (0/0); +0.18 (0/0); +0.27 (0/0)
      variants, main seed: pre200 +0.18 (0/0); shift +0.21 (0/0); base_ersp +0.11 (0/0); avg_bp +0.01 (0/0); rank_time +0.13 (0/0); boot +0.14 (0/0); perm20k +0.14 (0/0); clust +0.14 (0/0); fdr05 +0.14 (0/0); artefact +0.14 (0/0); either +0.14 (0/0); n14 +0.14 (0/0); q_both +0.16 (0/0)
   20-30 Hz, outward rotation (8% of the plane): +0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; f=$TMPDIR/eeg.txt; sed -n 1185,1300p $f | cut -c1-1500
```

```
Sat Jan  2 00:06:40 UTC 2027
   8-12 Hz, outward rotation (10% of the plane): +1.06 (0/0); +1.03 (0/23); +0.90 (0/17); +1.08 (0/0); +1.03 (0/19)
      variants, main seed: pre200 +0.99 (0/14); shift +1.49 (0/42); base_ersp +1.19 (0/0); avg_bp +0.76 (0/0); rank_time +1.05 (0/0); boot +1.06 (0/0); perm20k +1.06 (0/9); clust +1.06 (0/50); fdr05 +1.06 (0/51); artefact +1.06 (0/0); either +1.06 (0/0); n14 +1.06 (0/0); q_both +1.08 (0/0)
   22-30.5 Hz, outward rotation (6% of the plane): +0.14 (0/0); +0.15 (0/0); +0.11 (0/0); +0.18 (0/0); +0.27 (0/0)
      variants, main seed: pre200 +0.18 (0/0); shift +0.21 (0/0); base_ersp +0.11 (0/0); avg_bp +0.01 (0/0); rank_time +0.13 (0/0); boot +0.14 (0/0); perm20k +0.14 (0/0); clust +0.14 (0/0); fdr05 +0.14 (0/0); artefact +0.14 (0/0); either +0.14 (0/0); n14 +0.14 (0/0); q_both +0.16 (0/0)
   20-30 Hz, outward rotation (8% of the plane): +0.13 (0/0); +0.14 (0/0); +0.05 (0/0); +0.18 (0/0); +0.25 (0/0)
      variants, main seed: pre200 +0.17 (0/0); shift +0.20 (0/0); base_ersp +0.10 (0/0); avg_bp -0.00 (0/0); rank_time +0.12 (0/0); boot +0.13 (0/0); perm20k +0.13 (0/0); clust +0.13 (0/0); fdr05 +0.13 (0/0); artefact +0.13 (0/0); either +0.13 (0/0); n14 +0.13 (0/0); q_both +0.14 (0/0)
eye: participants by seed [14, 14, 15, 14, 12], distance of the cluster [7.5, 8.4, 5.0, 10.2, 10.6]
   joyR, main seed: no p below 0.0005 is possible, so FDR 0.01 marks a bin only when at least 5% of the plane has a p that small; smallest p found 0.0005, in 2.2% of the plane
   physR, main seed: no p below 0.0005 is possible, so FDR 0.01 marks a bin only when at least 5% of the plane has a p that small; smallest p found 0.0005, in 4.7% of the plane
outcome by the criterion, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+0': 'not_reproduced', '+1000': 'not_reproduced', '+2000': 'not_reproduced', '+3000': 'no
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
f=$TMPDIR/eeg.txt; sed -n 1300,1440p $f | cut -c1-1300
```

```
outcome by variant, seeds +1000 to +4000, where it differs from that seed's own: nowhere

--- OUT ['image/png', 'text/plain']<Figure size 480x290 with 2 Axes>

=== [73] markdown id=c069 tags=None
**Result: not reproduced.** In physR RSC power rises in theta (+0.22 dB) and from 8 to 30 Hz (+0.67 dB), most in alpha (+0.93 dB), as the paper says, but no bin is significant in any seed or variant, the cluster-based test and FDR 0.05 included. The test has little power here (see above). Assumed: the substituted decomposition and the ICLabel rule.

=== [74] markdown id=c070 tags=None
### fig3-parietal-joyr

> In parietal cortex, both movement conditions led to an initial synchronization in the theta band with onset of the sphere. In the joyR condition, this was followed by an early desynchronization of frequencies up to 9 Hz that later extended to higher frequencies including the beta and gamma band

=== [75] code id=c071 tags=['claim:fig3-parietal-joyr']
c = "fig3-parietal-joyr"
bands(c, "joyR", ["3-9", "beta", "gamma"], pre=["theta"])
_ = outcomes_ersp(c, ["joyR"])
ersp_plot(c, ["joyR"])
--- OUT
parietal joyR, smallest FDR-corrected p of any bin, by seed: [0.0071, 0.0952, 0.1428, 0.2499, 0.0762]
   3-9 Hz, outward rotation (27% of the plane): -1.32 (41/0); -0.59 (0/0); -0.24 (0/0); +0.48 (0/0); -0.66 (0/0)
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
f=$TMPDIR/eeg.txt; sed -n 1440,1580p $f | cut -c1-2500
```

```
=== [86] markdown id=c082 tags=None
### fig3-alpha-desync-joyr

> ERSPs over the entire time course of the outward rotation in the joyR condition displayed pronounced desynchronization of alpha oscillations in the occipital and parietal areas and, to a lesser degree, also in the RSC

=== [87] code id=c083 tags=['claim:fig3-alpha-desync-joyr']
c = "fig3-alpha-desync-joyr"
bands(c, "joyR", ["alpha", "alpha_b"])
_ = outcomes_ersp(c, ["joyR"])
ersp_plot(c, ["joyR"])
--- OUT
rsc joyR, smallest FDR-corrected p of any bin, by seed: [0.1071, 0.1111, 0.08, 0.0488, 0.0987]
   8-12 Hz, outward rotation (10% of the plane): -0.24 (0/0); -0.18 (0/0); -0.21 (0/0); -0.24 (0/0); -0.21 (0/0)
      variants, main seed: pre200 -0.22 (0/0); shift -0.35 (0/0); base_ersp -0.27 (0/0); avg_bp -0.57 (0/0); rank_time -0.23 (0/0); boot -0.24 (0/0); perm20k -0.24 (0/0); clust -0.24 (0/0); fdr05 -0.24 (0/0); artefact -0.32 (0/0); either -0.24 (0/0); n14 -0.24 (0/0); q_both -0.24 (0/0)
   7-12.5 Hz, outward rotation (12% of the plane): -0.23 (0/0); -0.15 (0/0); -0.18 (0/0); -0.20 (0/0); -0.19 (0/0)
      variants, main seed: pre200 -0.20 (0/0); shift -0.32 (0/0); base_ersp -0.26 (0/0); avg_bp -0.54 (0/0); rank_time -0.22 (0/0); boot -0.23 (0/0); perm20k -0.23 (0/0); clust -0.23 (0/0); fdr05 -0.23 (0/0); artefact -0.31 (0/0); either -0.23 (0/0); n14 -0.23 (0/0); q_both -0.23 (0/0)
parietal joyR, smallest FDR-corrected p of any bin, by seed: [0.0112, 0.1076, 0.2697, 0.2352, 0.0784]
   8-12 Hz, outward rotation (10% of the plane): -1.68 (0/0); -0.58 (0/0); -0.16 (0/0); +0.32 (0/0); -0.56 (0/0)
      variants, main seed: pre200 -1.73 (0/0); shift -1.92 (48/0); base_ersp -1.62 (0/0); avg_bp -2.28 (0/0); rank_time -1.65 (0/0); boot -1.68 (0/0); perm20k -1.68 (0/0); clust -1.68 (93/0); fdr05 -1.68 (90/0); artefact -1.60 (0/0); either -1.67 (0/0); n14 -0.97 (0/0); q_both -1.65 (0/0)
   7-12.5 Hz, outward rotation (12% of the plane): -1.58 (0/0); -0.61 (0/0); -0.19 (0/0); +0.33 (0/0); -0.59 (0/0)
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1180p entries/gramann-2021/spotrot.py | sed -n '/fig3-parietal-joyr/,$p'; grep -n "def judge_rsa" -A45 entries/gramann-2021/spotrot.py
```

```
1330:def judge_rsa(claim, Q, reading="paired"):
1331-    """Outcome of a fig2 or supp-rsa claim from Q = {cluster: rsa}."""
1332-    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
1333-    pick3 = lambda full, part: R if full else P if part else N
1334-    g = lambda n, c: grading(Q[n], c, reading)
1335-    if claim.startswith("supp-rsa-"):
1336-        n = claim[9:]
1337-        w = np.array(RSA_PAPER[n], float)
1338-        x = [np.array([Q[n]["pct"][r][c] for c in ("physR", "joyR", "between")]) for r in ("paired", "unpaired")]
1339-        tol = np.where(w == 0, 0.5, 0.1 * w)
1340-        return pick3(any((abs(v - w) <= tol).all() for v in x), any((np.argsort(v) == np.argsort(w)).all() for v in x))
1341-    if claim == "fig2-neck-amplitude-velocity":
1342-        a = amp_rho(Q["neck"])[:, 0] > 0
1343-        amp = a.sum() >= 5 and a[0] and a[3:8].sum() >= 3
1344-        return pick3(amp and g("neck", "body").graded[3:8].sum() >= 3 and not g("neck", "joy").graded.any(), amp)
1345-    if claim == "fig2-eye-amplitude-velocity":
1346-        a = amp_rho(Q["eye"])[0]
1347-        m = ss.spearmanr(np.arange(10), Q["eye"]["amp"][:, 0].mean(0)).statistic
1348-        d = g("eye", "body").graded.iloc[0] and g("eye", "joy").graded.iloc[0]
1349-        f = (a < 0).all() or m < 0
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p $TMPDIR/beh.txt | cut -c1-1500
```

```
=== [0] markdown id=c000 tags=None
# Gramann et al. (2021), part 1: dataset checks, heading error, reaction time and movement

**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).

**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0). The paper cites no dataset version. 1.1.0 (2024-02-08) is the newest published snapshot, the other being 1.0.0 (2023-02-02), and both are later than the paper. Its files are fixed. Files are read at the addresses that OpenNeuro's API gives for this snapshot (`spotrot.files`); nothing is written to disk.

**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement (PDF) and the images of Figures 1 to 3.

**Parts.** This notebook holds the data check, the findings about the dataset and the claims on behaviour. `eeg.ipynb` holds the claims on source clusters, velocity-related amplitudes (Figure 2) and spectral perturbations (Figure 3). M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`.

| Claim | Tested |
|---|---|
| `fig1d-physr-smaller-error`, `fig1d-eccentricity-effect`, `fig1d-interaction`, `fig1d-error-by-eccentricity`, `fig1d-joyr-increases`, `fig1d-physr-135-only`, `fig1d-physr-45-90-same` | here |
| `supp-relative-eccentricity`, `supp-relative-direction`, `supp-relative-interactions`, `supp-relative-joyr-larger`, `supp-relative-flip-110` | here |
| `supp-reaction-time`, `supp-reaction-time-no-direction`, `supp-velocity-bins` | here |
| `supp-presence`, `supp-sickness-increase`, `supp-sickness-same` | blocked, `data_missing`: the questionnaires are not in the dataset |
| all `fig1e-`, `fig2-`, `fig3-` and `supp-rsa-` claims | in `eeg.ipynb` |

=== [1] code id=c001 tags=None
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,560p $TMPDIR/beh.txt | cut -c1-1500
```

```
print("  ", ch.name[k], ch.type[k], round(float(x[:, k].std()), 3))
print("electrodes listed:", len(sr.read_tsv(sr.stem(3, "body") + "_electrodes.tsv")), "of", len(ch), "channels")
--- OUT
sub-03 physR, 20 s: channel, type, SD (microvolts)
   BrainVision RDA_N28 EEG 17.872
   BrainVision RDA_N29 EEG 0.739
   BrainVision RDA_N30 EEG 0.755
   BrainVision RDA_N31 EEG 0.74
   BrainVision RDA_N32 EEG 6.059

--- OUT
electrodes listed: 157 of 160 channels


=== [17] code id=c017 tags=['finding-motion-units']
import spotrot as sr
for c in sr.CONDS:
    d = sr.read_tsv(sr.motion_path(3, c).replace("motion.tsv", "channels.tsv"))
    print(c, d[["name", "units"]].to_string(index=False, header=False).replace("\n", " | "))
q = sr.load_motion(3, "body")[1]
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1040,1162p $TMPDIR/beh.txt | cut -c1-2500; sed -n 1,330p attempts/gramann-2021-01.yaml
```

```
ax.legend(fontsize=7)
plt.show()
--- OUT
quantile per condition, 5% of max      direction              F(1,18) = 0.08, p = 0.785, partial eta2 = 0.004
quantile per condition, 5% of max      condition x direction  F(1,18) = 3.52, p = 0.077, partial eta2 = 0.163
                                       clockwise minus anti-clockwise: physR +37 ms, joyR -29 ms
quantile over both, 5% of max          direction              F(1,18) = 0.15, p = 0.700, partial eta2 = 0.008
quantile over both, 5% of max          condition x direction  F(1,18) = 3.53, p = 0.077, partial eta2 = 0.164
                                       clockwise minus anti-clockwise: physR +39 ms, joyR -28 ms
quantile per condition, BP threshold   direction              F(1,18) = 0.05, p = 0.824, partial eta2 = 0.003
quantile per condition, BP threshold   condition x direction  F(1,18) = 9.28, p = 0.007, partial eta2 = 0.340
                                       clockwise minus anti-clockwise: physR +47 ms, joyR -55 ms
quantile over both, BP threshold       direction              F(1,18) = 0.03, p = 0.857, partial eta2 = 0.002
quantile over both, BP threshold       condition x direction  F(1,18) = 7.65, p = 0.013, partial eta2 = 0.298
                                       clockwise minus anti-clockwise: physR +47 ms, joyR -54 ms

--- OUT ['image/png', 'text/plain']<Figure size 420x320 with 1 Axes>

=== [63] markdown id=c063 tags=None
**Result: reproduced.** With the fine threshold of the Methods, under which the reaction times themselves match, neither the direction effect nor the interaction is significant. Assumed: that threshold. With the toolbox's threshold the interaction has p < 0.05 (a few tens of milliseconds), and the claim would not be reproduced.
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 330,720p attempts/gramann-2021-01.yaml
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41d4b7a3-2a6b-45e7-a34c-9efd66533e15/tool-results/bovw31njo.txt

Preview (first 2KB):
Sat Jan  2 00:06:46 UTC 2027
  outcome: partially_reproduced
  notebook: eeg.ipynb
  output: claim:fig2-neck-amplitude-velocity
  notes: In physR the amplitude rises in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz.
    The distance is graded in 4 of those five in physR, and in 5 bands in joyR, where the paper has none. By
    seed the bands that rise in physR are 7, 8, 9, 7 and 9, and the graded joyR bands 5, 2, 0, 4 and 3; +2000
    gives reproduced. The cluster (13 participants) is within 17.2 units in all five seeds. With shuffled velocity
    bins the claim comes out partially reproduced in 7 of 40 draws and never reproduced.
  deviations:
  - Source decomposition substituted (M4, reading b). The dataset holds raw EEG only, so channels (Methods,
    ICA, by hand) and segments were rejected by automatic rules, AMICA was replaced by extended infomax on
    250 Hz data, and dipoles used DIPFIT's head model with one dipole per component. Assumed to stand for the
    authors' decomposition because the steps, their order and the clustering follow the Methods.
  - Processor instructions are fixed (AVX2 for OpenBLAS, NumPy and numba), because the clusters change with
    rounding. ERSPs used for clustering average every second trial, for run time.
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 720,1060p attempts/gramann-2021-01.yaml
```

```
from the ERSP epochs, averaging before division, bootstrap test), with 20,000 permutations, FDR 0.05, a
    cluster-based permutation test (not the paper's) and, for the claim's seed, the other cluster and ICLabel
    rules.
  - The four check seeds use 1,000 clusterings each and the claim's seed 10,000, for run time. They cover the
    clustering and the permutation tests together.
  assumed: true
- claim: fig3-eye-ersp
  outcome: not_reproduced
  notebook: eeg.ipynb
  output: claim:fig3-eye-ersp
  notes: joyR theta -0.44, alpha -0.22, 13 to 60 Hz -0.11 dB, no significant bin (smallest corrected p 0.023).
    physR theta +1.49 and alpha +1.06 dB, alpha significant at FDR 0.01 with three check seeds. physR 22 to
    30.5 Hz +0.14 dB, no significant bin in any seed. Same outcome in all seeds and in all variants of the
    claim's seed. At FDR 0.05 the check seeds give reproduced (+1000) or partially_reproduced. No p can be
    below 1/2001, so FDR 0.01 marks a bin only when 5% of the time-frequency plane has a p that small. The
    result is a lack of detection and weak evidence against the paper.
  deviations:
  - Source decomposition substituted (M4, reading b). The dataset holds raw EEG only, so channels (Methods,
    ICA, by hand) and segments were rejected by automatic rules, AMICA was replaced by extended infomax on
    250 Hz data, and dipoles used DIPFIT's head model with one dipole per component. Assumed to stand for the
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1060,1519p attempts/gramann-2021-01.yaml
```

```
were selected with a threshold of 0.7 (Cluster cleaning with IClabel). bemobil_clean_with_iclabel.m of
    bemobil-pipeline (commit 4161fd5f) keeps a component when the summed score of the kept classes is above
    the threshold. Dropping only components with one artefact class above 0.7, and keeping only those with
    brain or other alone above 0.7, are run as variants.
  - The movement threshold (65% quantile, M1) is taken per condition; over both conditions together is run
    as a variant for the claim's seed.
  - The worst 10% of epochs are ranked as Supplement, Methods III says, on the activity averaged over time
    per component. A participant with a single component in the cluster has no SD across components, and the
    other two measures decide. The ranking used before round 1 is a variant.
  - Every open point of M5 was run as a variant for all five seeds (200 ms baseline rule, 100 ms shift, baseline
    from the ERSP epochs, averaging before division, bootstrap test), with 20,000 permutations, FDR 0.05, a
    cluster-based permutation test (not the paper's) and, for the claim's seed, the other cluster and ICLabel
    rules.
  - The four check seeds use 1,000 clusterings each and the claim's seed 10,000, for run time. They cover the
    clustering and the permutation tests together.
  assumed: true
- claim: fig3-no-alpha-desync-physr
  outcome: reproduced
  notebook: eeg.ipynb
  output: claim:fig3-no-alpha-desync-physr
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1037,1060p entries/gramann-2021/spotrot.py >/dev/null; sed -n '/claim == "fig3-parietal-joyr"/,/^def judge_rsa/p' entries/gramann-2021/spotrot.py; grep -n "fig3-parietal-joyr" -A25 claims/gramann-2021.yaml; cat questions/gramann-2021.yaml; sed -n 1,90p claims/gramann-2021.yaml; grep -n "verifications\|proposed" -A25 schemas/attempt*.json | head -150
```

```
if claim == "fig3-parietal-joyr":
        de = D("parietal", "joyR", "3-9") and D("parietal", "joyR", "beta")

        def first(b):
            m, s = E["parietal"]["joyR"]
            f = (FREQS >= EDGES[b][0]) & (FREQS <= EDGES[b][1])
            i = np.flatnonzero((s[f] & (m[f] < 0)).any(0))
            return tout[i[0]] if len(i) else np.inf
        return pick3(S("parietal", "joyR", "theta", pre) and de and first("3-9") < first("beta"), de)
    if claim == "fig3-parietal-physr":
        b = S("parietal", "physR", alpha) and S("parietal", "physR", "beta")
        a = S("parietal", "physR", "theta", pre) and S("parietal", "physR", alpha, pre)
        return pick3(a and b, b)
    if claim == "fig3-occipital-joyr":
        de = all(D("occipital", "joyR", b) for b in ("theta", alpha, "13-60"))
        return pick3(S("occipital", "joyR", "theta", pre) and de, de)
    if claim == "fig3-occipital-physr":
        t = tout[out]
        mid = (tout >= t[0] + (t[-1] - t[0]) / 4) & (tout <= t[-1] - (t[-1] - t[0]) / 4)
        th, al, ga = B("occipital", "physR", "theta", mid), B("occipital", "physR", alpha), B("occipital", "physR", "gamma")
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/gramann-2021/verifier-1-report.md | head -120; cat executed/gramann-2021/.clean-run.json executed/gramann-2021/result.json; ls -la ~/.cache/uv 2>/dev/null | head; executed/gramann-2021/.venv/bin/python -c "import numpy, mne; print(numpy.__version__)"; curl -sI https://openneuro.org | head -3; lscpu | grep Model
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; grep -n "agree\|proposed" -B2 -A8 tools/entry.py | sed -n 1,140p; sed -n 425,560p schemas/attempt*.json; sed -n 200,316p schemas/attempt*.json; ls tests tools | head -60
```

```
Sat Jan  2 00:07:53 UTC 2027
422-        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
423-        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
424:        agreed = {}
425-        for rnd in (attempt.get("verifications") or [])[1:]:
426-            for r in rnd["results"]:
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
428-        kinds = lookup(kinds_by_target, attempt) or {}
429-        for outcome in attempt.get("outcomes", []):
430-            # A claim on data in another archive names where they are, so it is never blocked for missing data,
431-            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
432-            # claims file is shared, and an earlier attempt may predate the claim's `elsewhere`.
433-            if kinds.get(outcome.get("claim")) == "elsewhere" and path == mine[-1]:
434-                if outcome.get("blocked_by") == "data_missing":
435-                    report.error(where, f"claim {outcome.get('claim')!r} has its data in another archive "
--
442-                report.error(where, f"claim {outcome.get('claim')!r} is blocked for a missing dataset; list the "
443-                                    "dataset under `missing_datasets`, with why it could not be used")
444:            verified = agreed.get(outcome.get("claim"))
445-            if verified and outcome.get("outcome") != verified:
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 560,1040p $TMPDIR/beh.txt | grep -n "=== \[45\]" -A45 | cut -c1-400; grep -ln "proposed:" attempts/*.yaml | head -5; sed -n 225,262p <(python3 - <<'E'
import json
nb=json.load(open('entries/gramann-2021/eeg.ipynb'));print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
E
)
```

```
164:=== [45] code id=c045 tags=['claim:supp-relative-direction']
165-anova_lines(AN_S, "direction")
166-for k in READ[:1] + READ[4:5]:
167-    m = SGN[k].mean((1, 3))
168-    print(f"{LAB[k]:34s} mean signed error clockwise {m[:, 0].mean():+.2f}, anti-clockwise {m[:, 1].mean():+.2f}; clockwise larger in {(m[:, 0] > m[:, 1]).sum()} of {len(m)}")
169-m = SGN[MAIN].mean((1, 3))
170-fig, ax = plt.subplots(figsize=(4.2, 3.2))
171-ax.plot([0, 1], m.T, color="0.7", lw=.8)
172-ax.plot([0, 1], m.mean(0), "ko-", label="mean")
173-ax.axhline(0, color="k", lw=.6)
174-ax.set(xticks=[0, 1], xticklabels=["clockwise", "anti-clockwise"], ylabel="signed heading error (degrees)", title="Each line is one participant", xlim=(-.3, 1.3))
175-ax.legend(fontsize=7)
176-plt.show()
177---- OUT
178-wrapped, start, abs 3 SD           F(1.00,18.00) = 8.39, p = 0.0096, partial eta2 = 0.32
179-wrapped, start, signed 3 SD        F(1.00,18.00) = 7.16, p = 0.015, partial eta2 = 0.28
180-wrapped, 200 ms, abs 3 SD          F(1.00,18.00) = 8.18, p = 0.01, partial eta2 = 0.31
181-wrapped, 200 ms, signed 3 SD       F(1.00,18.00) = 7.22, p = 0.015, partial eta2 = 0.29
182-unwrapped, start, abs 3 SD         F(1.00,18.00) = 8.28, p = 0.01, partial eta2 = 0.32
183-unwrapped, start, signed 3 SD      F(1.00,18.00) = 7.13, p = 0.016, partial eta2 = 0.28
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 318,360p schemas/attempt*.json; python3 - <<'E'
import yaml
for f in ["cavanagh-2018-01","gao-2018-02"]:
    d=yaml.safe_load(open(f"attempts/{f}.yaml"))
    for o in d["outcomes"]:
        if "proposed" in o: print(f,o["claim"],o["outcome"],o["proposed"]); break
E
cat > $TMPDIR/look.py <<'E'
import sys; sys.path.insert(0,"entries/gramann-2021")
import spotrot as sr, requests, json, io, pandas as pd
print(sr.fetch("README").decode())
q='{ snapshot(datasetId: "ds004460", tag: "1.0.0") { files(recursive: true) { filename size id urls } } }'
f={x["filename"]:x for x in requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()["data"]["snapshot"]["files"]}
print(len(f), f["participants.tsv"]["id"], sr.files()["participants.tsv"]["id"])
p=sr.read_tsv("participants.tsv"); print(p.to_string())
print(json.loads(sr.fetch(sr.motion_path(3,"body").replace(".tsv",".json"))))
ch=sr.read_tsv(sr.stem(3,"body")+"_task-Rotation_channels.tsv"); e=sr.read_tsv(sr.stem(3,"body")+"_electrodes.tsv")
print(list(ch.name)[:3],list(ch.name)[120:],list(e.name)[:3],list(e.name)[120:])
v=sr.read_tsv(sr.stem(3,"body")+"_task-Rotation_events.tsv").value.astype(str)
i=[k for k,x in enumerate(v) if "start_outward" in x][30]
print(v.iloc[i-4:i+4].to_list())
E
executed/gramann-2021/.venv/bin/python $TMPDIR/look.py
```

```
"description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
            "type": "object",
            "additionalProperties": false,
            "required": [
              "outcome",
              "reason"
            ],
            "properties": {
              "outcome": {
                "enum": [
                  "reproduced",
                  "partially_reproduced",
                  "not_reproduced",
                  "blocked"
                ]
              },
              "blocked_by": {
                "description": "Required when outcome is blocked.",
                "enum": [
                  "data_missing",
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/gramann-2021/spotrot.py"; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R('_FILES = None\n','_FILES = {}\n')
R('''def files():
    """{path: dict(url, size, id)} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    global _FILES
    if _FILES is None:''','''def files(tag=TAG):
    """{path: dict(url, size, id)} of a snapshot, the pinned one by default, from OpenNeuro's GraphQL API."""
    if tag not in _FILES:''')
R("% (DATASET, TAG))","% (DATASET, tag))")
R('''                _FILES = {f["filename"]: dict(''','''                _FILES[tag] = {f["filename"]: dict(''')
R('''                          for f in r["data"]["snapshot"]["files"] if f["urls"]}''','''                               for f in r["data"]["snapshot"]["files"] if f["urls"]}''')
R("    return _FILES\n","    return _FILES[tag]\n")
R('''def cluster_mask(D, rng''','''def flip_tests(D, rng, draws=200, n=2000, q=0.01):
    """The test of perm_p without and with its chance part. Exact: every one of the 2^N sign patterns of the N
    participants once. Draws: the same test with n random sign patterns, repeated. With the sum of squares fixed,
    |t| rises with |mean|, so the means are compared; a pattern and its mirror image give the same |mean|, so half of
    the patterns is enough, and a random flip picks each with equal chance. Returns the exact p, and for each draw
    the FDR mask and the smallest p."""
    N, M = len(D), 2 ** (len(D) - 1)
    X = D.reshape(N, -1).astype("f8")
    obs = np.abs(X.mean(0)) * (1 - 1e-10)
    C = np.stack([np.bincount(rng.integers(0, M, n), minlength=M) for _ in range(draws)]).astype("f4")
    exact, cnt = np.zeros(X.shape[1]), np.ones((draws, X.shape[1]))
    for i in range(0, M, 512):
        k = np.arange(i, min(i + 512, M))
        w = 1.0 - 2.0 * ((k[:, None] >> np.arange(N)) & 1)          # the last participant keeps the sign
        h = (np.abs(w @ X) / N >= obs).astype("f4")
        exact += h.sum(0)
        cnt += C[:, i:i + 512] @ h
    p = cnt / (n + 1)
    return (exact / M).reshape(D.shape[1:]), np.array([fdr_mask(x, q) for x in p]).reshape(draws, *D.shape[1:]), p.min(1)


def cluster_mask(D, rng''')
R('''def _rsa_job(a):''','''def _flip_job(a):
    key, D, claim, k = a
    return key, flip_tests(D, np.random.default_rng(seed(claim, k)))


def _rsa_job(a):''')
open(p,"w").write(s)
E
git diff --stat
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,"entries/gramann-2021")
import spotrot as sr, numpy as np, time
r=np.random.default_rng(0)
for N in (12,16):
    D=r.normal(size=(N,40,100))+np.linspace(0,1.2,100)
    t=time.time(); e,m,pm=sr.flip_tests(D,np.random.default_rng(1)); print(N,time.time()-t)
    p=sr.perm_p(D,np.random.default_rng(2),40000); print(np.abs(p-e).max(), np.corrcoef(p.ravel(),e.ravel())[0,1], e.min()*2**N, m.mean(), sr.fdr_mask(e).mean(), sr.fdr_mask(p).mean(), np.bincount((pm*2001).round().astype(int)))
    # draws agree with perm_p(2000)
    print(np.mean([sr.fdr_mask(sr.perm_p(D,np.random.default_rng(10+i))).mean() for i in range(40)]))
E
executed/gramann-2021/.venv/bin/python $TMPDIR/t.py
```

```
entries/gramann-2021/spotrot.py | 43 ++++++++++++++++++++++++++++++++---------
 1 file changed, 34 insertions(+), 9 deletions(-)
12 0.13073325157165527
0.007964022090854006 0.9999873642615767 2.0 0.032325 0.0 0.0 [ 0 82 72 35  8  3]
0.027549999999999998
16 1.528294324874878
0.00929853538939851 0.9999883996901064 2.0 0.250495 0.27075 0.2655 [  0 189  10   1]
0.24716875
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/code.py <<'PYEOF'
import json,subprocess
E="entries/gramann-2021/"
def load(n): return json.loads(subprocess.check_output(["git","show","HEAD:"+E+n]))
def src(c): return "".join(c["source"])
def setsrc(c,s): c["source"]=s.splitlines(True)
class NB:
    def __init__(s,n): s.n=n; s.nb=load(n); s.by={c["id"]:c for c in s.nb["cells"]}
    def rep(s,i,a,b,n=1):
        t=src(s.by[i]); assert t.count(a)==n,(i,t.count(a),a); setsrc(s.by[i],t.replace(a,b))
    def set(s,i,t): setsrc(s.by[i],t)
    def after(s,i,kind,new,t):
        k=[c["id"] for c in s.nb["cells"]].index(i)
        c=dict(cell_type=kind,id=new,metadata={},source=[])
        if kind=="code": c.update(execution_count=None,outputs=[])
        setsrc(c,t); s.nb["cells"].insert(k+1,c); s.by[new]=c
    def save(s):
        open(E+s.n,"w").write(json.dumps(s.nb,indent=1,ensure_ascii=False)+"\n")

e=NB("eeg.ipynb")
# ---- clusters used downstream
e.rep("c017",'''    CHAIN["n14", n] = chain(0, strict[n], n)
''','''    CHAIN["n14", n] = chain(0, strict[n], n)
    CHAIN["ica_ok", n] = [x for x in CHAIN[0, n] if log.grad[x[0]] < .003]   # without the participants whose ICA stopped early
''')
e.rep("c017",'''print("names that share one cluster''','''print("participants whose ICA met its tolerance, main seed:", {n: len(CHAIN["ica_ok", n]) for n in NAMES}, "; left out in the variant ica_ok:", [f"sub-{s:02d}" for s in log.index[log.grad >= .003]])
print("participants (components) that the eye and neck clusters would keep if they were cleaned with ICLabel like the others:")
art = {"sum": lab[:, 0] + lab[:, 6] > .7, "artefact": ~(lab[:, 1:6].max(1) > .7), "either": lab[:, [0, 6]].max(1) > .7}
print(pd.DataFrame([dict(seed=f"+{1000 * k}", cluster=n, before=m(CHAIN[k, n]), **{r: f"{len(np.unique(sub[i & a]))} ({(i & a).sum()})" for r, a in art.items()})
                    for k in range(5) for n in ("eye", "neck") for i in [SOL[k]["L"] == PICK[k, n].k]]).to_string(index=False))
print("names that share one cluster''')
e.after("c017","code","rev2-used-plot",'''def used_plot(names):
    """The components the later claims are tested on, main seed, and where the same cluster lies with the check seeds."""
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
    for ax, (a, b, t) in zip(axes, ((1, 2, "from the side"), (0, 2, "from behind"), (0, 1, "from above"))):
        ax.plot(H["skin"][:, a], H["skin"][:, b], ",", color="0.8")
        for n, c in zip(names, (BLUE, ORANGE)):
            i = SOL[0]["L"] == PICK[0, n].k
            kept = sr.members(SOL[0]["L"], PICK[0, n].k, lab, n)
            ax.plot(pos[kept][:, a], pos[kept][:, b], ".", ms=5, color=c, label=f"{TITLE[n]}: components used")
            if (i & ~kept).any():
                ax.plot(pos[i & ~kept][:, a], pos[i & ~kept][:, b], "o", ms=5, mfc="none", color=c, label=f"{TITLE[n]}: removed by ICLabel")
            q = np.array([PICK[k, n][["x", "y", "z"]].values.astype(float) for k in range(5)])
            ax.plot(q[1:, a], q[1:, b], "^", ms=5, color=c, mec="k", mew=.5, label=f"{TITLE[n]}: centroid, check seeds")
            ax.plot(q[0, a], q[0, b], "o", ms=9, color=c, mec="k", label=f"{TITLE[n]}: centroid, main seed")
            g = sr.LEGEND[n]
            ax.plot(g[a], g[b], "*", ms=12, color=c, mec="k", label=f"{TITLE[n]}: centroid in the paper, 17.2 units")
            ax.add_patch(plt.Circle((g[a], g[b]), sr.MAX_DIST, fill=False, color=c, lw=1.2))
        ax.set(title=t, xlabel=f"{'xyz'[a]} (Talairach)", ylabel=f"{'xyz'[b]} (Talairach)", aspect="equal")
    fig.legend(*axes[0].get_legend_handles_labels(), fontsize=7, loc="center left", bbox_to_anchor=(1, .5))
    fig.suptitle(f"Clusters used in the later claims: {TITLE[names[0]]} ({PICK[0, names[0]].d:.1f} units away) and {TITLE[names[1]]} ({PICK[0, names[1]].d:.1f})")
    plt.tight_layout()
    plt.show()


used_plot(["parietal", "occipital"])
used_plot(["eye", "neck"])
''')
# ---- RSA
e.rep("c019",'"q_both": "quantile of M1 over both conditions"}','"q_both": "quantile of M1 over both conditions",\n       "ica_ok": "without the participants whose ICA stopped early"}')
e.rep("c019",'''for v in ALT for n in NAMES if v == "q_both" or len(CHAIN[v, n]) > 1], chunksize=1))''','''for v in ALT for n in NAMES if v == "q_both" or len(CHAIN[v, n]) > 1]
                        + [(("draw", j, n), amps(0, n), "supp-rsa-" + n, 1000 * j) for j in range(1, 5) for n in NAMES], chunksize=1))''')
e.rep("c019",'''def q_of(k):
''','''def few(v, n, least):
    """A variant that leaves too few participants for its test to reach its threshold at all."""
    return v != "q_both" and len(CHAIN[v, n]) < least


def variant_rsa(claim, v):
    # below 5 participants no one-sided sign-flip p can be below 0.05; the claim on amplitudes uses no test
    return "too few participants" if claim != "fig2-brain-amplitude-falls" and any(few(v, n, 5) for n in RSA_NEED[claim]) else sr.judge_rsa(claim, q_of(v))


def q_of(k):
''')
e.rep("c019",'''    print("main seed, variants:", {v: sr.judge_rsa(claim, q_of(v)) if all((v, n) in RSA for n in ns) else "too few participants" for v in ALT})
''','''    print("main seed, variants:", {v: variant_rsa(claim, v) for v in ALT})
    print("main seed's clusters, other draws of the shuffles and permutations (+1000 to +4000):", [sr.judge_rsa(claim, {n: RSA["draw", j, n] for n in NAMES}) for j in range(1, 5)])
''')
t=src(e.by["c019"]); i=t.index("def grade_plot(items):"); j=t.index("gr = pd.DataFrame(")
setsrc(e.by["c019"],t[:i]+'''def grade_plot(items):
    """Mean ranked distance against the velocity bin, one panel per band, with what shuffled velocities give."""
    def rank(Q, c):
        o = 90 * sr.CONDS.index(c)
        return Q["rdm"][o:o + 90, o:o + 90].sum(1).reshape(9, 10) / 89
    fig, axes = plt.subplots(len(items), 9, figsize=(13, 2 * len(items) + .7), sharex=True, sharey=True, squeeze=False)
    for row, (n, c) in zip(axes, items):
        R, g = rank(RSA[0, n], c), sr.grading(RSA[0, n], c)
        Z = np.array([rank(NULL[r, n], c) for r in range(NNULL)])
        for b, ax in enumerate(row):
            ax.fill_between(range(1, 11), *np.percentile(Z[:, b], [5, 95], axis=0), color="0.85", lw=0)
            ax.plot(range(1, 11), R[b], "o-", ms=3, lw=1.2, color=ORANGE if g.graded.iloc[b] else BLUE)
            ax.set_title(f"{BL[b]} Hz\\nrho {g.rho.iloc[b]:.2f}, {g.sig_pct.iloc[b]:.1f}%", fontsize=8)
        row[0].set_ylabel(f"{TITLE[n]}, {'physR' if c == 'body' else 'joyR'}\\nmean ranked distance", fontsize=8)
    for ax in axes[-1]:
        ax.set_xlabel("velocity bin", fontsize=8)
    fig.suptitle("Distance of each velocity bin to the other fields (0 to 1). Orange: graded (rho > 0 and a significant field); %: significant fields; gray: 5th to 95th percentile with shuffled velocities", fontsize=9)
    plt.tight_layout()
    plt.show()


'''+t[j:])
# ---- occipital none
t=src(e.by["c042"]); i=t.index("fig, axes")
setsrc(e.by["c042"],t[:i]+'''null_of("fig2-occipital-physr-none")
z = np.array([NULL[r, "occipital"]["pct"]["paired"]["physR"] for r in range(NNULL)])
print(f"significant fields in physR with shuffled velocity bins: median {np.median(z):.2f}%, range {z.min():.2f} to {z.max():.2f}%")
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.3), layout="constrained")
for ax, o, t in zip(axes, (0, 90), ("physR", "joyR")):
    m = RSA[0, "occipital"]["masks"]["paired"][o:o + 90, o:o + 90]
    im = ax.imshow(np.where(m, RSA[0, "occipital"]["rdm"][o:o + 90, o:o + 90], np.nan), origin="lower", vmin=0, vmax=1)
    ax.set(title=f"occipital, {t}: {m[np.triu_indices(90, 1)].mean() * 100:.1f}% of fields", xticks=range(0, 90, 10), yticks=range(0, 90, 10))
    ax.set_xticklabels([b.split("-")[0] for b in BL], fontsize=7)
    ax.set_yticklabels([b.split("-")[0] for b in BL], fontsize=7)
    ax.set_xlabel("band start (Hz), velocity bins within")
    ax.set_ylabel("band start (Hz), velocity bins within")
fig.colorbar(im, ax=axes, label="mean ranked distance (0 to 1)")
fig.suptitle("Fields above the noise estimate (test II), main seed; white: not significant", fontsize=10)
plt.show()
''')
# ---- ERSP
e.rep("c054",'''c, 0, {}) for v in ALT if v == "q_both" or len(CHAIN[v, n]) > 1]''','''c, 0, {}) for v in ALT if not few(v, n, 8)]   # below 8 no two-sided p can be below 0.01''')
e.rep("c054",'''                print("      variants, main seed: "''','''                print("      check seeds +1000 to +4000, " + "; ".join(f"{v}: " + ", ".join(f(e_of(c, k, v), b, win) for k in range(1, 5)) for v in ("clust", "fdr05")))
                print("      variants, main seed: "''')
e.rep("c054",'''    fig, axes = plt.subplots(len(ns), len(conds), figsize=(4 * len(conds)''','''    lim = max(2, int(np.ceil(np.percentile([abs(ERSP[c, 0, n, "main"][x][0]) for n in ns for x in conds], 99))))
    fig, axes = plt.subplots(len(ns), len(conds), figsize=(4 * len(conds)''')
e.rep("c054","vmin=-2, vmax=2","vmin=-lim, vmax=lim")
e.rep("c054","{(abs(m) > 2).mean() * 100:.0f}% of bins beyond ±2 dB","{(abs(m) > lim).mean() * 100:.0f}% of bins beyond ±{lim} dB")
e.after("c054","markdown","rev2-draw-text","@@DRAW_INTRO@@")
e.after("rev2-draw-text","code","rev2-draw",'''COND = {c: ["joyR", "physR"] if c in ("fig3-neck-ersp", "fig3-eye-ersp") else ["diff"] if c.endswith("-difference") else ["joyR"] if c.endswith("joyr") else ["physR"] for c in NEED}
NDRAW = 200
Y = lambda k, n: 10 * np.log10(maps_in(k, n))
SIDE = {"physR": lambda y: y[:, 0], "joyR": lambda y: y[:, 1], "diff": lambda y: y[:, 1] - y[:, 0]}
with fork.Pool(4) as pool:
    FLIP = dict(pool.imap_unordered(sr._flip_job, [((c, k, n, x), SIDE[x](Y(k, n)), c, 1000 * k + 2) for c in NEED for k in range(5) for n in NEED[c] for x in COND[c]], chunksize=2))


def judged(c, k, mask):
    """Outcome of a claim with its maps and other masks of significant bins."""
    return sr.judge_ersp(c, {n: {x: (ERSP[c, k, n, "main"][x][0], mask(c, k, n, x)) for x in COND[c]} for n in NEED[c]}, PRE, OUT, T_)


SHORT = {R_: "reproduced", P_: "partial", N_: "not"}
EXACT = {(c, k): judged(c, k, lambda *a: sr.fdr_mask(FLIP[a][0])) for c in NEED for k in range(5)}
SHARE = {(c, k): pd.Series([judged(c, k, lambda *a: FLIP[a][1][r]) for r in range(NDRAW)]).value_counts(normalize=True).mul(100).reindex([R_, P_, N_]).fillna(0) for c in NEED for k in range(5)}
print(f"Percent of {NDRAW} draws of 2000 sign flips that give reproduced / partially / not reproduced, by clustering seed; then the outcome of the exact test; * where the claim's own draw gave another outcome than the exact test")
print(pd.DataFrame({c: {f"+{1000 * k}": "{:.0f}/{:.0f}/{:.0f} ".format(*SHARE[c, k]) + SHORT[EXACT[c, k]] + ("*" if EXACT[c, k] != verdict(c, k) else "") for k in range(5)} for c in NEED}).T.to_string())
p, M_, pm = FLIP["fig3-parietal-joyr", 0, "parietal", "joyR"]
n_ = len(CHAIN[0, "parietal"])
r_ = np.sort(p.ravel())
none = pm < 1.5 / 2001
print(f"parietal joyR, main seed, exact test over all {2 ** n_} sign patterns of {n_} participants: smallest p {p.min():.5f} (2/{2 ** n_}), in {100 * (p == p.min()).mean():.1f}% of the plane, where {p.min() / .01 * 100:.1f}% is needed; smallest corrected p {(r_ * len(r_) / np.arange(1, len(r_) + 1)).min():.4f}")
print(f"   draws in which some bin is never matched by a random pattern (p = 1/2001): {100 * none.mean():.0f}% (expected for one bin at the smallest p {100 * (1 - 2 / 2 ** n_) ** 2000:.0f}%); significant bins in {100 * M_[none].any((1, 2)).mean():.0f}% of those draws and in {100 * M_[~none].any((1, 2)).mean() if (~none).any() else 0:.0f}% of the others")
fig, axes = plt.subplots(1, 5, figsize=(12, 3.6), sharey=True)
for k, ax in enumerate(axes):
    left = np.zeros(len(NEED))
    for o, col in ((R_, BLUE), (P_, "#56B4E9"), (N_, "0.8")):
        w = np.array([SHARE[c, k][o] for c in NEED])
        ax.barh(range(len(NEED)), w, left=left, color=col, label=o.replace("_", " "))
        left += w
    for i, c in enumerate(NEED):
        ax.text(50, i, SHORT[EXACT[c, k]], ha="center", va="center", fontsize=7)
    ax.set(title=f"clustering seed +{1000 * k}", xlabel="percent of draws", xlim=(0, 100), yticks=range(len(NEED)), yticklabels=list(NEED))
axes[0].invert_yaxis()
fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=3, fontsize=8, bbox_to_anchor=(.5, 0))
fig.suptitle("Outcome of each claim over 200 draws of 2000 sign flips; the text in a bar is the outcome of the exact test")
plt.tight_layout()
plt.show()
print(f"{(time.time() - t_start) / 60:.1f} min so far")
''')

b=NB("behaviour.ipynb")
t=src(b.by["c008"]); i=t.index("p = sr.read_tsv"); 
setsrc(b.by["c008"],'''import re
import matplotlib.pyplot as plt
import spotrot as sr
p = sr.read_tsv("participants.tsv")
a, b = p.iloc[:10], p.iloc[10:]
for c in ("age", "sex", "handedness"):
    print(f"{c:10s} sub-01 to sub-10: {' '.join(map(str, a[c]))} | sub-11 to sub-20: {' '.join(map(str, b[c]))} | equal in order: {(a[c].values == b[c].values).all()}")
print(f"file: {(p.sex == 'F').sum()} women, age {p.age.mean():.2f} (SD {p.age.std():.2f}), {p.age.min()} to {p.age.max()}")
readme = " ".join(sr.fetch("README").decode().split())
print("README:", re.search(r"Data were collected from.*?ages \\d+ to \\d+\\)", readme)[0])
mean, sd = (float(re.search(x, readme)[1]) for x in (r"mean age of ([\\d.]+)", r"SD = ([\\d.]+)"))
old = int(re.search(r"ages \\d+ to (\\d+)", readme)[1])
ids = [v["id"] for n, v in sr.files().items() if n.endswith("_eeg.eeg")]
print(f"EEG recordings: {len(ids)}, with distinct content ids: {len(set(ids))}")
print("participants.tsv has the same content id in snapshot 1.0.0:", sr.files("1.0.0")["participants.tsv"]["id"] == sr.files()["participants.tsv"]["id"])
fig, (ax, tx) = plt.subplots(2, 1, figsize=(7.5, 4), sharex=True, height_ratios=(3, 1.3))
ax.plot(range(1, 11), a.age, "o", ms=11, mfc="none", color="#0072B2", label="sub-01 to sub-10")
ax.plot(range(1, 11), b.age, "x", color="#D55E00", label="sub-11 to sub-20 (number minus 10)")
ax.axhspan(mean - sd, mean + sd, color="0.9", zorder=0, label="README: mean ± SD")
ax.axhline(old, color="0.5", ls=":", label=f"README: oldest, {old}")
ax.set(ylabel="age (years)", title="Age, sex and handedness of the second ten participants repeat the first ten")
for y, (d, c, col) in enumerate(((a, "sex", "#0072B2"), (b, "sex", "#D55E00"), (a, "handedness", "#0072B2"), (b, "handedness", "#D55E00"))):
    for i, v in enumerate(d[c]):
        tx.text(i + 1, y, v, color=col, ha="center", va="center", fontsize=9)
tx.set(ylim=(3.6, -.6), yticks=range(4), xticks=range(1, 11), xlabel="participant number (second half: minus 10)")
tx.set_yticklabels(["sex, 01 to 10", "sex, 11 to 20", "hand, 01 to 10", "hand, 11 to 20"], fontsize=8)
ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, .5))
plt.show()
''')
b.rep("c013","from multiprocessing import get_context\n","import json\nfrom multiprocessing import get_context\n")
b.rep("c013",'''    return s, (len(t) - 1) / (t[-1] - t[0]), 1 / np.median(d), d.max(), t[d.argmax()]
''','''    meta = json.loads(sr.fetch(sr.motion_path(s, "body").replace("_motion.tsv", "_motion.json")))
    return s, (len(t) - 1) / (t[-1] - t[0]), 1 / np.median(d), d.max(), t[d.argmax()], meta["SamplingFrequency"], meta["SamplingFrequencyEffective"]
''')
b.rep("c013",'''longest gap {r[3]:.2f} s at {r[4]:.0f} s")
''','''longest gap {r[3]:.2f} s at {r[4]:.0f} s; motion.json: SamplingFrequency {r[5]:g}, SamplingFrequencyEffective {r[6]:.1f}")
print(f"largest difference between SamplingFrequencyEffective and the rate over the file: {abs(R[:, 6] - R[:, 1]).max():.3f} Hz")
''')
b.set("c014",'''from multiprocessing import get_context
import spotrot as sr


def strings(s):
    return s, *[sr.read_tsv(sr.stem(s, c) + "_task-Rotation_events.tsv").value.astype(str).str.startswith("posori").sum() for c in sr.CONDS]


with get_context("fork").Pool(4) as p:
    R = p.map(strings, range(1, 21))
print("position and orientation strings in events.tsv, physR and joyR:")
print("; ".join(f"sub-{s:02d} {a}, {b}" for s, a, b in R))
print("participants without any:", [f"sub-{s:02d}" for s, a, b in R if a + b == 0], "; with them in both sessions:", sum(a > 0 and b > 0 for _, a, b in R))
''')
b.rep("c015",'''print("examples:")
for x in v.iloc[60:72]:
    print("  ", x[:150])''','''print("one example of each kind of string that the analysis here reads (trial type, number, direction, speed profile, end angle; pose; angle and speed of the sphere):")
for k in ("start_outward_rotation:", "end_back_rotation:", "posori:", "current_angle:"):
    x = v[v.str.startswith(k)]
    print(f"   {len(x)} of {len(v)} events, e.g. {x.iloc[len(x) // 2][:200]}")''')
b.set("c016",'''from multiprocessing import get_context
import numpy as np
import spotrot as sr


def spare(a):
    """SD of each channel over 5 s in the middle of a recording, and the channels without an electrode."""
    s, c = a
    f = sr.stem(s, c) + "_task-Rotation_eeg.eeg"
    i = sr.files()[f]["size"] // 1280
    x = np.frombuffer(sr.fetch(f, 640 * i, 640 * (i + 5000)), "<f4").reshape(-1, 160)
    ch = sr.read_tsv(sr.stem(s, c) + "_task-Rotation_channels.tsv")
    short = lambda n: n.split("_")[-1][0].lower() + str(int(n.split("_")[-1][1:]))
    el = {short(n) for n in sr.read_tsv(sr.stem(s, c) + "_electrodes.tsv").name}
    k = np.array([short(n) not in el for n in ch.name])
    return s, c, [n.split("_")[-1] for n in ch.name[k]], set(ch.type[k]), x[:, k].std(0), np.sort(x[:, ~k].std(0))


sr.files()
with get_context("fork").Pool(4) as p:
    R = p.map(spare, [(s, c) for s in range(1, 21) for c in sr.CONDS])
print("SD in microvolts over 5 s in the middle of the recording")
for s, c, n, ty, v, o in R:
    print(f"sub-{s:02d} ses-{c}: no electrode for {n}, type {ty}, SD {v.round(2)}; the other {len(o)} channels: median {np.median(o):.1f}, lowest {o[0]:.2f}")
v = np.array([x[4].max() for x in R])
print(f"largest SD of a channel without an electrode, over recordings: {v.min():.2f} to {v.max():.2f}; above 1 microvolt in {(v > 1).sum()} of {len(v)}")
''')
b.rep("c045","ax.legend(fontsize=7)",'ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, .5))')
PYEOF
cat > $TMPDIR/w/build0.py <<'E'
exec(open(__import__("os").environ["TMPDIR"]+"/w/code.py").read())
e.save(); b.save()
E
python3 $TMPDIR/w/build0.py && git diff --stat
cat > $TMPDIR/w/run.py <<'E'
"""run notebook code cells as a script, with Agg figures saved; args: notebook outdir [ids...]"""
import sys,json,os,pickle
sys.path.insert(0,"entries/gramann-2021")
nb,out=sys.argv[1:3]; ids=sys.argv[3:]
os.makedirs(out,exist_ok=True)
import spotrot
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
cur=["x"]; cnt={}
def show(*a,**k):
    for f in plt.get_fignums():
        cnt[cur[0]]=cnt.get(cur[0],0)+1
        plt.figure(f).savefig(f"{out}/{cur[0]}-{cnt[cur[0]]}.png",dpi=90,bbox_inches="tight")
    plt.close("all")
plt.show=show
g={"__name__":"__main__"}
for c in json.load(open(nb))["cells"]:
    if c["cell_type"]!="code" or (ids and c["id"] not in ids): continue
    cur[0]=c["id"]; print("=====",c["id"],c["metadata"].get("tags"),flush=True)
    exec(compile("".join(c["source"]),c["id"],"exec"),g)
    if c["id"]=="c017":
        keep={k:g[k] for k in "H RL_log SOL pos rv lab sub ic F CHAIN PICK strict DONE DONE2 TR TR2 MON MOFF TOUT log B".split() if k in g}
        for s in keep["SOL"]: s.pop("Q0",None)
        pickle.dump(keep,open(f"{out}/state.pkl","wb"))
E
export PYTHONPYCACHEPREFIX=$TMPDIR/pyc
time executed/gramann-2021/.venv/bin/python $TMPDIR/w/run.py entries/gramann-2021/behaviour.ipynb $TMPDIR/b c001 c003 c008 c013 c014 c015 c016 c020 c045 2>&1 | tail -150 | cut -c1-260
```

```
entries/gramann-2021/behaviour.ipynb |  92 ++++++++++++++------
 entries/gramann-2021/eeg.ipynb       | 163 ++++++++++++++++++++++++++++++-----
 entries/gramann-2021/spotrot.py      |  43 +++++++--
 3 files changed, 243 insertions(+), 55 deletions(-)
===== c001 None
602 files in ds004460 1.1.0; 5320 test trials of 19 participants, loaded in 30 s
===== c003 ['sanity']
Test trials per participant: physR [np.int64(140)]  joyR [np.int64(140)]
Trials per participant, condition, direction and speed: min 35 max 35
Sphere end angles (degrees: trials), sub-01 physR: {30.0: 4, 33.0: 4, 36.0: 4, 39.0: 4, 42.0: 4, 45.0: 4, 48.0: 4, 51.0: 4, 54.0: 4, 57.0: 4, 60.0: 4, 67.0: 4, 75.0: 4, 78.0: 4, 81.0: 4, 84.0: 4, 87.0: 4, 90.0: 4, 93.0: 4, 96.0: 4, 99.0: 4, 102.0: 4, 105.0: 4,
sub-08 physR: 31 test trials started, 30 completed (the participant who stopped); joyR: 140
condition  outward_s  sphere_deg_per_s_min  sphere_deg_per_s_max  yaw_speed_median  yaw_speed_99  turned_deg_median  sphere_deg_median
    physR        7.2                 11.60                 13.08              7.55         94.20              75.54               90.0
     joyR        7.2                 11.61                 13.08              3.92         68.41              75.12               90.0
signed turn of the outward rotation (yaw at its end minus yaw at its start), by direction of the sphere:
   physR, anti-clockwise: median -76.3 degrees, positive in 0.0% of 1330 trials
   physR, clockwise: median +74.7 degrees, positive in 99.9% of 1330 trials
   joyR, anti-clockwise: median -75.4 degrees, positive in 0.3% of 1330 trials
   joyR, clockwise: median +74.7 degrees, positive in 99.4% of 1330 trials
EEG recordings: 40, with distinct content ids: 40; frames (160 channels, float32, 1000 Hz): 1098360 to 3886280
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/run.py"; s=open(p).read()
s=s[:s.index('g={"__name__"')]+'''_g=sys.modules["__main__"].__dict__
_nb=nb; _ids=ids; _out=out; _cur=cur
for _c in json.load(open(_nb))["cells"]:
    if _c["cell_type"]!="code" or (_ids and _c["id"] not in _ids): continue
    _cur[0]=_c["id"]; print("=====",_c["id"],_c["metadata"].get("tags"),flush=True)
    exec(compile("".join(_c["source"]),_c["id"],"exec"),_g)
    if _c["id"]=="c017":
        pickle.dump({k:_g[k] for k in "H SOL pos rv lab sub ic F CHAIN PICK strict DONE DONE2 TR TR2 MON MOFF TOUT log B".split()},open(f"{_out}/state.pkl","wb"))
'''
s=s.replace("def show(*a,**k):","_o=out\ndef show(*a,**k):").replace('f"{out}/{cur[0]}-{cnt','f"{_o}/{_cur[0]}-{cnt')
open(p,"w").write(s)
E
time executed/gramann-2021/.venv/bin/python $TMPDIR/w/run.py entries/gramann-2021/behaviour.ipynb $TMPDIR/b c001 c008 c013 c014 c015 c016 c020 c045 2>&1 | sed '1,/c013/d' | cut -c1-330
```

```
sub-01 physR: 89.3 samples per second over the file, 89.5 between neighbours, longest gap 1.97 s at 1886 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 89.3
sub-02 physR: 89.5 samples per second over the file, 89.5 between neighbours, longest gap 0.07 s at 206 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 89.5
sub-03 physR: 73.9 samples per second over the file, 89.5 between neighbours, longest gap 0.07 s at 736 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 73.9
sub-04 physR: 84.4 samples per second over the file, 89.5 between neighbours, longest gap 0.07 s at 0 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 84.4
sub-05 physR: 89.5 samples per second over the file, 89.5 between neighbours, longest gap 0.07 s at 1428 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 89.5
sub-06 physR: 78.1 samples per second over the file, 89.5 between neighbours, longest gap 26.27 s at 31 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 78.1
sub-07 physR: 87.5 samples per second over the file, 89.5 between neighbours, longest gap 0.22 s at 2308 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 87.5
sub-08 physR: 80.2 samples per second over the file, 89.5 between neighbours, longest gap 0.07 s at 739 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 80.2
sub-09 physR: 89.4 samples per second over the file, 89.5 between neighbours, longest gap 0.04 s at 0 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 89.4
sub-10 physR: 84.7 samples per second over the file, 89.5 between neighbours, longest gap 0.06 s at 1135 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 84.7
sub-11 physR: 89.0 samples per second over the file, 89.5 between neighbours, longest gap 0.08 s at 690 s; motion.json: SamplingFrequency 90, SamplingFrequencyEffective 89.0
sub-12 physR: 86.6 samples per second over the file, 89.5 between neighbours, longest 
[... 89 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/c008-1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/c045-1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls $TMPDIR/b; python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/run.py"; s=open(p).read()
i=s.index('    if _c["id"]=="c017"')
s=s[:i]+'''    if _c["id"]=="c003":
        with open(f"{_out}/store.pkl","wb") as _f: pickle.dump((sr.STORE,H,log),_f,protocol=4)
    if _c["id"]=="c006":
        with open(f"{_out}/sol.pkl","wb") as _f: pickle.dump(SOL,_f)
'''+s[i:]
open(p,"w").write(s)
E
date -u; free -g | head -2
```

```
c008-1.png
c013-1.png
c045-1.png
Sat Jan  2 00:12:14 UTC 2027
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
```

**Agent calls Bash**

```bash
cd  time executed/gramann-2021/.venv/bin/python $TMPDIR/w/run.py entries/gramann-2021/eeg.ipynb $TMPDIR/e > $TMPDIR/e.log 2>&1; tail -5 $TMPDIR/e.log; ls -la $TMPDIR/e | head -50; date -u
```

```
real	45m20.179s
user	150m14.156s
sys	4m30.064s
outcome by variant, main seed: {'pre200': 'reproduced', 'shift': 'reproduced', 'base_ersp': 'reproduced', 'avg_bp': 'reproduced', 'rank_time': 'reproduced', 'boot': 'reproduced', 'perm20k': 'reproduced', 'clust': 'reproduced', 'fdr05': 'reproduced', 'alpha_b': 'reproduced', 'artefact': 'reproduced', 'either': 'reproduced', 'n14': 'too few participants', 'q_both': 'reproduced', 'ica_ok': 'reproduced'}
outcome by variant, seeds +1000 to +4000, where it differs from that seed's own: {'clust': {'+2000': 'not_reproduced', '+4000': 'not_reproduced'}, 'fdr05': {'+4000': 'not_reproduced'}}
cluster-based test, 8-12 Hz in the rotation, percent of bins significantly below zero, seeds +0 to +4000: {'rsc': [0, 0, 0, 0, 0], 'parietal': [0, 0, 0, 0, 0], 'occipital': [0, 0, 18, 0, 13]}
===== c089 None
run time 45.3 min
total 3418608
drwxr-xr-x  2 runner runner       4096 Jan  2 00:57 .
drwx------ 10 runner runner       4096 Jan  2 00:12 ..
-rw-r--r--  1 runner runner      44088 Jan  2 00:45 c008-1.png
-rw-r--r--  1 runner runner      55416 Jan  2 00:45 c011-1.png
-rw-r--r--  1 runner runner      55459 Jan  2 00:45 c014-1.png
-rw-r--r--  1 runner runner      44313 Jan  2 00:54 c021-1.png
-rw-r--r--  1 runner runner     112127 Jan  2 00:54 c021-2.png
-rw-r--r--  1 runner runner      17131 Jan  2 00:54 c024-1.png
-rw-r--r--  1 runner runner      43557 Jan  2 00:54 c027-1.png
-rw-r--r--  1 runner runner      96641 Jan  2 00:54 c027-2.png
-rw-r--r--  1 runner runner      16958 Jan  2 00:54 c030-1.png
[... 25 more lines not kept]
```

**Agent**

The full pass finished with no errors. First I check that the earlier numbers came out the same, then look at the new outputs.

**Agent calls Bash**

```bash
L=$TMPDIR/e.log; grep '^outcome by the criterion' $L > $TMPDIR/n1; grep '^outcome by the criterion' $TMPDIR/eeg.txt > $TMPDIR/n0; diff $TMPDIR/n0 $TMPDIR/n1 && echo SAME outcomes
# lines of old outputs that are missing in new
python3 - <<'E'
import os,json
T=os.environ["TMPDIR"]
new=set(open(T+"/e.log").read().splitlines())
nb=json.load(open("executed/gramann-2021/eeg.ipynb"))
for c in nb["cells"]:
    for o in c.get("outputs",[]):
        for l in "".join(o.get("text",[])).splitlines():
            if l not in new and "variants" not in l and "min so far" not in l and "by variant" not in l: print(c["id"],l[:230])
E
sed -n '/===== c017/,/===== c021/p' $L | cut -c1-400 | grep -v "^ *+"
```

```
SAME outcomes
c001 5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (26 s)
c089 run time 47.4 min
===== c017 None
participants (components) of each cluster; distance is from the legend's centroid, * within 17.2 units; centroid and RV are before cleaning
 seed   cluster  before distance     centroid    RV after_ICLabel variant artefact variant either            variant n14
participants whose ICA met its tolerance, main seed: {'rsc': 12, 'parietal': 12, 'occipital': 13, 'eye': 12, 'neck': 11} ; left out in the variant ica_ok: ['sub-06', 'sub-12']
participants (components) that the eye and neck clusters would keep if they were cleaned with ICLabel like the others:
 seed cluster  before   sum artefact either
names that share one cluster under the rule of 14 participants, main seed: none
epochs per participant and cluster, physR and joyR: baseline set 111.2, 129.1 (paper 127.5, 131.9); ERSP set 96.8, 116.1 (104.4, 125.0); velocity 100.0, 106.4 (108, 111)
participants in the main solution's clusters: {'rsc': 14, 'parietal': 12, 'occipital': 15, 'eye': 14, 'neck': 13} (paper: RSC 15, parietal 14, occipital 15, eye 14, neck 16)
40.1 min so far
===== rev2-used-plot None
===== c019 None
graded bands of 9 in the main solution, and with the velocity bins shuffled within participant, condition and band (mean and maximum of 40 draws):
                 here  shuffled  shuffled_max
RSC physR         4.0       4.0           6.0
RSC joyR          4.0       4.4           8.0
parietal physR    1.0       0.4           2.0
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
L=$TMPDIR/e.log; sed -n '/===== rev2-draw/,/===== c056/p' $L; grep -n "other draws\|main seed, variants\|by variant, main" $L | cut -c1-900; sed -n '/===== c042/,/===== c045/p' $L | cut -c1-500; grep -n "main seed: no p\|check seeds +1000" $L | head -5; sed -n '/===== c017/,/===== rev2-used/p' $L | tail -32 | cut -c1-200
```

```
===== rev2-draw None
Percent of 200 draws of 2000 sign flips that give reproduced / partially / not reproduced, by clustering seed; then the outcome of the exact test; * where the claim's own draw gave another outcome than the exact test
                                                    +0               +1000               +2000               +3000               +4000
fig3-neck-ersp                             0/0/100 not         0/0/100 not     0/2/98 partial*         0/0/100 not         0/0/100 not
fig3-eye-ersp                              0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-rsc-difference                        0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-parietal-occipital-difference     4/56/40 partial    16/57/26 partial     0/87/13 partial     0/21/79 partial      8/90/2 partial
fig3-rsc-physr-synchronization             0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-parietal-joyr                     0/38/62 partial         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-parietal-physr                        0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-occipital-joyr                         0/5/94 not      2/98/0 partial  100/0/0 reproduced         8/18/74 not   94/6/0 reproduced
fig3-occipital-physr                       0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-alpha-desync-joyr                      0/4/96 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
fig3-no-alpha-desync-physr          100/0/0 reproduced  100/0/0 reproduced  100/0/0 reproduced  100/0/0 reproduced  100/0/0 reproduced
parietal joyR, main seed, exact test over all 4096 sign patterns of 12 participants: smallest p 0.00049 (2/4096), in 3.0% of the plane, where 
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edge.py <<'E'
import sys,os,pickle; sys.path.insert(0,"entries/gramann-2021")
import spotrot as sr, numpy as np
T=os.environ["TMPDIR"]; g=pickle.load(open(T+"/e/state.pkl","rb"))
P=np.array([g["DONE"][x][0]["main"][...,8:] for x in g["CHAIN"][0,"parietal"]]); D=10*np.log10(P[:,1])
c="fig3-parietal-joyr"; T_=g["TOUT"][8:]; PRE,OUT=T_<=g["MON"],T_>=g["MON"]; m=10*np.log10(P[:,1].mean(0))
p,M,pm=sr.flip_tests(D,np.random.default_rng(sr.seed(c,2)))
r=np.sort(p.ravel()); q=r*len(r)/np.arange(1,len(r)+1)
print("min q",repr(q.min()),"k",q.argmin()+1,"p there",r[q.argmin()]*4096, "one bin fewer q",np.sort(np.unique(q))[:5])
mk=sr.fdr_mask(p); J=lambda k: sr.judge_ersp(c,{"parietal":{"joyR":(m,k)}},PRE,OUT,T_)
print(mk.mean(), sr.band({"joyR":(m,mk)},"joyR","3-9",OUT), sr.band({"joyR":(m,mk)},"joyR","beta",OUT),J(mk))
for n in (20000,200000):
    _,M2,_=sr.flip_tests(D,np.random.default_rng(sr.seed(c,3)),n=n); print(n,np.mean([J(k)=="partially_reproduced" for k in M2]))
for tol in (1e-6,1e-8,1e-12,1e-13):
    X=D.reshape(12,-1); w=1.-2*((np.arange(2048)[:,None]>>np.arange(12))&1)
    obs=np.abs(X.mean(0))*(1-tol); e=(np.abs(w@X)/12>=obs).mean(0); print(tol,sr.fdr_mask(e).mean())
X=D.astype("f4"); print("input dtype",P.dtype)
E
executed/gramann-2021/.venv/bin/python $TMPDIR/w/edge.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e/rev2-used-plot-1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e/rev2-used-plot-2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e/rev2-draw-1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e/c036-1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e/c042-1.png"
}
```

```
min q np.float64(0.009990409207161126) k 782 p there 8.0 one bin fewer q [0.00999041 0.0100032  0.01001603 0.01002888 0.01004177]
0.1955 (-1.3150970935821533, 27.298311444652906, 0.0) (-1.3920881748199463, 52.574525745257446, 0.0) partially_reproduced
20000 0.23
200000 0.155
1e-06 0.1955
1e-08 0.249
1e-12 0.249
1e-13 0.249
input dtype float32
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e/c039-1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/mont.py <<'E'
import sys,os; from PIL import Image
d,o,*f=sys.argv[1:]; I=[Image.open(f"{d}/{x}.png").convert("RGB") for x in f]
W=max(i.width for i in I); M=Image.new("RGB",(W,sum(i.height for i in I)+5*len(I)),"white"); y=0
for i in I: M.paste(i,(0,y)); y+=i.height+5
M.save(o)
E
P=executed/gramann-2021/.venv/bin/python; cd $TMPDIR/../../$PWD 2>/dev/null || true
$P $TMPDIR/w/mont.py $TMPDIR/e $TMPDIR/m1.png c021-2 c027-2 c059-1 c062-1 && $P $TMPDIR/w/mont.py $TMPDIR/e $TMPDIR/m2.png c056-1 c071-1 c077-1 c068-1 && $P $TMPDIR/w/mont.py $TMPDIR/e $TMPDIR/m3.png c065-1 c083-1; pwd
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
L=$TMPDIR/e.log; grep -n "check seeds +1000 to" -B1 $L | grep -v "^--" | sed -n '20,60p' | cut -c1-330; grep -n "differs from that seed" $L | cut -c1-400; grep -n "===== " $L | sed -n '1,60p' | tr '\n' ' '
```

```
464:      check seeds +1000 to +4000, clust: +1.03 (0/50), +0.90 (0/54), +1.08 (0/51), +1.03 (0/93); fdr05: +1.03 (0/53), +0.90 (0/72), +1.08 (0/50), +1.03 (0/84)
466-   22-30.5 Hz, outward rotation (6% of the plane): +0.14 (0/0); +0.15 (0/0); +0.11 (0/0); +0.18 (0/0); +0.27 (0/0)
467:      check seeds +1000 to +4000, clust: +0.15 (0/0), +0.11 (0/0), +0.18 (0/0), +0.27 (0/0); fdr05: +0.15 (0/2), +0.11 (1/2), +0.18 (0/0), +0.27 (0/8)
469-   20-30 Hz, outward rotation (8% of the plane): +0.13 (0/0); +0.14 (0/0); +0.05 (0/0); +0.18 (0/0); +0.25 (0/0)
470:      check seeds +1000 to +4000, clust: +0.14 (0/0), +0.05 (0/0), +0.18 (0/2), +0.25 (0/0); fdr05: +0.14 (0/2), +0.05 (1/2), +0.18 (0/0), +0.25 (0/6)
481-   4-7 Hz, outward rotation (12% of the plane): -0.14 (0/0); -0.01 (0/0); -0.01 (0/0); +0.03 (0/0); -0.13 (0/0)
482:      check seeds +1000 to +4000, clust: -0.01 (0/0), -0.01 (1/0), +0.03 (0/0), -0.13 (5/0); fdr05: -0.01 (0/0), -0.01 (0/0), +0.03 (0/0), -0.13 (0/0)
484-   8-30 Hz, outward rotation (31% of the plane): -0.96 (0/0); -0.70 (0/0); -0.81 (0/0); -0.69 (0/0); -0.84 (0/0)
485:      check seeds +1000 to +4000, clust: -0.70 (56/0), -0.81 (58/0), -0.69 (57/0), -0.84 (55/0); fdr05: -0.70 (21/0), -0.81 (30/0), -0.69 (20/0), -0.84 (19/0)
487-   30-60 Hz, outward rotation (16% of the plane): -0.20 (0/0); -0.12 (0/0); -0.16 (0/0); -0.14 (0/0); -0.16 (0/0)
488:      check seeds +1000 to +4000, clust: -0.12 (0/0), -0.16 (0/0), -0.14 (0/0), -0.16 (0/0); fdr05: -0.12 (1/0), -0.16 (1/0), -0.14 (1/0), -0.16 (1/0)
498-   4-7 Hz, outward rotation (12% of the plane): -1.05 (0/0); -1.21 (0/0); -0.83 (0/0); +0.34 (0/0); -1.17 (0/0)
499:      check seeds +1000 to +4000, clust: -1.21 (69/0), -0.83 (48/0), +0.34 (0/0), -1.17 (84/0); fdr05: -1.21 (55/0), -0.83 (0/0), +0.34 (0/0), -1.17 (71/0)
501-   8-30 Hz, outward rotation (31% of the plane): -1.72 (0/0); -1.68 (0/0); -0.98 (0/0); -0.06 (0/0); -1.55 (0/0)
502:      check seeds +1000 to +4000, clust: -1.68 (89/0), -0.98 (36/0), -
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/w/code.py <<'PYEOF'
e.rep("rev2-draw",'title=f"clustering seed +{1000 * k}"','title=f"seed +{1000 * k}"')
e.rep("rev2-draw","Outcome of each claim over 200 draws of 2000 sign flips; the text in a bar is the outcome of the exact test","Outcome of each claim over 200 draws of 2000 sign flips, by clustering seed; the text in a bar is the outcome of the exact test")
e.rep("rev2-draw","fig, axes = plt.subplots(1, 5,",'''q_ = r_ * len(r_) / np.arange(1, len(r_) + 1)
i_ = int(q_.argmin())
print(f"   the exact test passes FDR 0.01 with {i_ + 1} of {len(r_)} bins at p <= {r_[i_]:.5f}, where {int(np.ceil(r_[i_] * len(r_) / .01))} are needed; corrected p with one bin fewer there {r_[i_] * len(r_) / i_:.6f}, with them all {q_[i_]:.6f}; other bin counts that would pass: {(q_ <= .01).sum() - 1}")
E_ = {"parietal": {"joyR": (ERSP["fig3-parietal-joyr", 0, "parietal", "main"]["joyR"][0], sr.fdr_mask(p))}}
print("   significantly negative bins in the exact test: " + ", ".join(f"{sr.EDGES[b][0]}-{sr.EDGES[b][1]} Hz {sr.band(E_['parietal'], 'joyR', b, OUT)[1]:.0f}%" for b in ("3-9", "beta", "gamma")))
for n in (20000, 200000):                                # more flips per draw come closer to the exact p
    mk = sr.flip_tests(SIDE["joyR"](Y(0, "parietal")), np.random.default_rng(sr.seed("fig3-parietal-joyr", 3)), n=n)[1]
    print(f"   {NDRAW} draws of {n} flips: {100 * np.mean([judged('fig3-parietal-joyr', 0, lambda *a: x) == P_ for x in mk]):.0f}% partially reproduced, the rest not reproduced")
fig, axes = plt.subplots(1, 5,''')
e.rep("c042",'''fig, axes = plt.subplots(1, 2''','''i, j = np.triu_indices(90, 1)
w = i // 10 == j // 10                                   # both velocity bins in one band: these tell velocities apart, the rest tell bands apart
for k in range(5):
    s = RSA[k, "occipital"]["masks"]["paired"][:90, :90][i, j]
    print(f"seed +{1000 * k}: of the {s.sum()} significant fields in physR, {(s & w).sum()} lie within one frequency band (out of {w.sum()} such fields)")
fig, axes = plt.subplots(1, 2''')
PYEOF
python3 $TMPDIR/w/build0.py
cat > $TMPDIR/w/part.py <<'E'
import sys,os,pickle
T=os.environ["TMPDIR"]; out=sys.argv[1]; ids=sys.argv[2:]
src=open(T+"/w/run.py").read()
sys.argv=["run","entries/gramann-2021/eeg.ipynb",out]+ids
src=src.replace('for _c in json.load','_st=pickle.load(open(os.environ["TMPDIR"]+"/e/state.pkl","rb"))\nfor _c in json.load',1)
src=src.replace('    exec(compile("".join(_c["source"])','    if _c["id"]!="c001": _g.update(_st); _g["OC3"]=["rsc","parietal","occipital"]\n    exec(compile("".join(_c["source"])',1)
exec(compile(src,"run","exec"),globals())
E
P=executed/gramann-2021/.venv/bin/python
($P $TMPDIR/w/part.py $TMPDIR/p1 c001 c019 c042 > $TMPDIR/p1.log 2>&1 &
 $P $TMPDIR/w/part.py $TMPDIR/p2 c001 c019 c054 rev2-draw > $TMPDIR/p2.log 2>&1 & wait)
tail -12 $TMPDIR/p1.log; tail -24 $TMPDIR/p2.log | cut -c1-500; date -u
```

```
outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['not_reproduced', 'reproduced', 'not_reproduced', 'not_reproduced', 'reproduced']
outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['not_reproduced', 'reproduced', 'not_reproduced', 'not_reproduced', 'reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: none
main seed, variants: {'artefact': 'not_reproduced', 'either': 'not_reproduced', 'n14': 'too few participants', 'q_both': 'not_reproduced', 'ica_ok': 'not_reproduced'}
main seed's clusters, other draws of the shuffles and permutations (+1000 to +4000): ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
with shuffled velocity bins (40 draws): {'not_reproduced': 40}
significant fields in physR with shuffled velocity bins: median 3.41%, range 2.60 to 4.44%
seed +0: of the 176 significant fields in physR, 0 lie within one frequency band (out of 405 such fields)
seed +1000: of the 9 significant fields in physR, 0 lie within one frequency band (out of 405 such fields)
seed +2000: of the 30 significant fields in physR, 0 lie within one frequency band (out of 405 such fields)
seed +3000: of the 95 significant fields in physR, 0 lie within one frequency band (out of 405 such fields)
seed +4000: of the 11 significant fields in physR, 0 lie within one frequency band (out of 405 such fields)
===== c054 None
710 ERSP tests done (7.0 min so far)
The lines below give, for each band, the mean in dB and (percent of bins significantly below / above zero), for the seeds +0 to +4000 and then for the variants.
===== rev2-draw None
Percent of 200 draws of 2000 sign flips that give reproduced / partially / not reproduced, by clustering seed; then the outcome of the exact test; * where the claim's own draw gave another outcome than the exact test
                                                    +0               +1000               +2000               +3000               +4000
fig
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "that small\|smallest possible\|5% of the\|5% is needed\|share of the plane\|little power" $TMPDIR/eeg.txt entries/gramann-2021/* | grep -v "no p below 0.0005" | cut -c1-260; grep -n "that small\|smallest possible\|5% of\|5% is needed\|that window" attempts/gramann-2021-01.yaml; sed -n '/===== c065/,/===== c068/p' $TMPDIR/e.log | grep outcome | cut -c1-900
python3 - <<'E'
import yaml
t=open("attempts/gramann-2021-01.yaml").read(); d=yaml.safe_load(t)
for w in (100,105,108,109,110,111,112,115,120):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
E
git log --oneline -3; grep -rn "runtime_minutes" schemas tools/entry.py | head
```

```
grep: entries/gramann-2021/__pycache__: Is a directory
/tmp/claude-1001/eeg.txt:929:**Result: not reproduced.** In physR 4.39% of the occipital fields exceed the noise estimate, above the 0.5% of the criterion. The share is small in every seed (0.22% to 4.39%), and with two of the four check seeds it is below 0.5%
/tmp/claude-1001/eeg.txt:1019:**What the test can see.** With 2000 permutations no p can be below 1/2001, and with n participants none below 2/2^n. Benjamini-Hochberg at 0.01 then marks a bin only when at least 5% of the whole plane (more with fewer than 12 pa
/tmp/claude-1001/eeg.txt:1071:            print(f"   {x}, main seed: no p below {f:.4f} is possible, so FDR 0.01 marks a bin only when at least {100 * f / .01:.0f}% of the plane has a p that small; smallest p found {p.min():.4f}, in {100 * (p == p.min()).mean(
/tmp/claude-1001/eeg.txt:1143:   13-60 Hz, outward rotation (35% of the plane): +0.13 (0/0); +0.26 (0/0); -0.55 (1/0); +0.13 (0/0); +0.19 (0/0)
/tmp/claude-1001/eeg.txt:1161:**Result: not reproduced.** In the main seed no bin is significant at FDR 0.01 in either condition. The means go the paper's way at low frequencies (joyR theta -0.38 dB, physR 3 to 10 Hz +0.58 dB), not above 13 Hz in joyR (+0.13 d
/tmp/claude-1001/eeg.txt:1180:   13-60 Hz, outward rotation (35% of the plane): -0.11 (0/0); -0.13 (0/0); -0.02 (0/0); -0.16 (0/0); -0.13 (0/0)
/tmp/claude-1001/eeg.txt:1202:**Result: not reproduced.** joyR has negative means in all three bands (-0.44, -0.22 and -0.11 dB) without a significant bin. physR has a strong increase in theta and alpha (+1.49 and +1.06 dB), whose alpha bins are significant in
/tmp/claude-1001/eeg.txt:1232:**Result: not reproduced.** Power from 8 to 30 Hz is 0.96 dB higher in physR than in joyR, and the difference is small in theta (0.14 dB) and above 30 Hz (0.20 dB). The alpha and beta part goes the paper's way, but no bin passes F
/tmp/claude-1001/eeg.txt:1305:**Result: not reproduced.** In physR RSC power rises in theta
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'PYEOF'
# ---- corrected statement of what FDR needs
e.rep("c054",'''            print(f"   {x}, main seed: no p below {f:.4f} is possible, so FDR 0.01 marks a bin only when at least {100 * f / .01:.0f}% of the plane has a p that small; smallest p found {p.min():.4f}, in {100 * (p == p.min()).mean():.1f}% of the plane")''','''            r = np.sort(p.ravel())
            i = int((r / np.arange(1, len(r) + 1)).argmin())
            print(f"   {x}, main seed: no p below {f:.4f} is possible and a share s of the plane needs p <= 0.01 s, so FDR 0.01 marks no fewer than {100 * f / .01:.0f}% of all bins at once; closest here {100 * (i + 1) / len(r):.1f}% of the plane with p <= {r[i]:.4f} (corrected p {r[i] * len(r) / (i + 1):.4f})")''')
e.rep("rev2-draw","in {100 * (p == p.min()).mean():.1f}% of the plane, where {p.min() / .01 * 100:.1f}% is needed; smallest corrected p","in {100 * (p == p.min()).mean():.1f}% of the plane; smallest corrected p")

ASS="Assumed: the substituted decomposition"
# ---- data check
e.rep("c004","The centroid rule of the claims (17.2 units) is of the same size as the error of a single noisy component.","The centroid rule of the claims (17.2 units) is wider than these median errors and about the size of the error of the worst tenth of components.")
e.rep("c016","The eye and neck","The eye and neck",0)
e.rep("c016","or is kept only when brain or other alone is above 0.7 (`either`).","or is kept only when brain or other alone is above 0.7 (`either`). The eye and neck clusters are not cleaned, because the rule would empty them: in the main seed it would leave 5 of 14 and 8 of 13 participants (table below), where the paper counts 14 and 16 after its cleaning.")
e.rep("c016","at any distance.\n","at any distance. In the main seed it changes three outcomes, `fig2-neck-amplitude-velocity`, `fig2-brain-amplitude-falls` and `fig3-neck-ersp`. Its parietal and occipital clusters keep 2 and 4 participants, too few for the tests to reach their thresholds, so for the other claims on these two clusters the variant reads \"too few participants\" and says nothing. The variant `ica_ok` leaves out sub-06 and sub-12, whose ICA stopped before its tolerance, and keeps the clusters as they are.\n")
e.after("rev2-used-plot","markdown","rev2-used-text","These are the clusters that the claims below are tested on. The plots in the section before show the clusters that the three `fig1e-` claims are judged on, which for parietal cortex, occipital cortex and neck are other clusters. The main parietal and occipital centroids lie above the paper's and outside the 17.2 units, the occipital one to the left of it. The eye and neck clusters lie within the limit in every seed.")
e.rep("c018","(`q_both`).","(`q_both`), and the main clusters without the two participants whose ICA stopped early (`ica_ok`). To tell the clustering from the random draws of the tests, the main seed's clusters are also tested with the shuffles and permutations of the other four seeds.")
# ---- fig2
e.rep("c022","In physR the amplitude rises","In physR the amplitude rises")
e.rep("c022","With shuffled velocity bins the amplitude part alone holds in 7 of 40 draws.","With shuffled velocity bins the amplitude part alone holds in 7 of 40 draws. With the plain cluster rule (`n14`) no joyR band is graded and the claim is reproduced.") if False else e.rep("c022",ASS,"With the plain cluster rule (`n14`) the claim is reproduced too. "+ASS)
e.rep("c028",ASS,"The random draws of the tests do not matter here: with the main clusters all four other draws give the same outcome. "+ASS)
e.rep("c031",ASS,"Without the two participants whose ICA stopped early the claim is not reproduced either. "+ASS)
e.rep("c037",ASS,"The plain cluster rule (`n14`) leaves too few participants to judge the claim. "+ASS)
e.rep("c040","In RSC the band with the most significant fields in physR is 7-9.5 Hz and it is graded, as the paper says, in every seed.","In RSC the band with the most significant fields in physR is 7-9.5 Hz, as in the paper, in every seed. It counts as graded, but only just: rho is 0.16 in the main seed, and the plot shows a U shape, with the largest distances in the slowest and the fastest bins, and not a rise.")
e.rep("c040","in 18 of 40 draws.","in 18 of 40 draws, so this outcome is weak evidence.")
e.rep("c043","No seed has an occipital cluster","This is weak evidence against the paper. None of the significant fields, in any seed, lies within one frequency band: they tell bands apart, not velocities within a band. With shuffled velocity bins, which hold no effect of velocity, 2.60% to 4.44% of the fields are significant and the criterion is never met in 40 draws. No seed has an occipital cluster")
e.rep("c043",ASS,"The plain cluster rule (`n14`) leaves too few participants to judge the claim. "+ASS)
# ---- fig3 intro
e.rep("c053","Benjamini-Hochberg at 0.01 then marks a bin only when at least 5% of the whole plane (more with fewer than 12 participants) has a p that small.","Benjamini-Hochberg at 0.01 marks a share s of the plane only when all its bins have p at or below 0.01 s. The smallest block it can mark is therefore 5% of the plane (more with fewer than 12 participants), and a larger block may have larger p.")
e.rep("c053","Each claim prints the share of the plane needed and the share found.","Each claim prints the smallest share that can pass and the share that comes closest to passing.")
e.rep("c053","and the four variants of the section above.","and the five variants of the section above (`n14` only where at least 8 participants are left, since with fewer no p can be below 0.01).")
e.rep("rev2-draw-text","@@DRAW_INTRO@@","""### How much the draw of permutations matters

A test with 2000 random sign flips gives slightly different p-values in each draw, and near the threshold the outcome can change with them. The five seeds change the clustering and the draw together. Here they are taken apart. For each clustering seed and claim the test is repeated with 200 independent draws of 2000 flips, and is also done exactly, with every possible sign pattern once (4096 for 12 participants). The exact test has no chance part; the draws are estimates of it. The outcome of a claim stays the one of its own seed.""")
e.after("rev2-draw","markdown","rev2-draw-result","""For seven of the eleven claims every draw gives the same outcome within each clustering seed, apart from 2% of draws for `fig3-neck-ersp` with seed +2000. The exceptions in the main seed are these.

- `fig3-parietal-joyr`: 38% of draws give partially reproduced and 62% not reproduced. The claim's own draw is one of the 38%. The exact test gives partially reproduced by the narrowest margin possible: 782 of 4000 bins have p at or below 0.00195, and 782 are needed. Draws of more flips pass less often (23% with 20,000 and 16% with 200,000), because the p-values they estimate scatter around a value that sits on the threshold. The result is on the edge of the test and neither outcome is firm.
- `fig3-parietal-occipital-difference`: 56% partially, 4% reproduced and 40% not reproduced; exact test partially reproduced, as in all five seeds.
- `fig3-occipital-joyr` and `fig3-alpha-desync-joyr`: 94% and 96% not reproduced, as is the exact test.

Over the clustering seeds `fig3-occipital-joyr` goes from not reproduced to reproduced in the exact test too, so there the clustering is what matters most. With seed +3000 the draw matters as well (8% reproduced, 18% partially, 74% not).""")
# ---- fig3 conclusions
e.rep("c057","The test has little power here (see above).","In the exact test that seed is partially reproduced as well. The test has little power here (see above).")
e.rep("c063","The smallest possible p is reached in 1.5% of the plane, where 5% is needed. With the cluster-based test, and at FDR 0.05, the 8 to 30 Hz difference is significant in all five seeds, which would make the claim partially reproduced.","With the cluster-based test 55% to 58% of the bins from 8 to 30 Hz are significant over the five seeds, and at FDR 0.05 14% to 30%, which would make the claim partially reproduced in each.")
e.rep("c066","The bootstrap test finds nothing,","The random draw matters: with the main clusters 40% of draws give not reproduced, while the exact test gives this outcome. The bootstrap test finds nothing, nor does the test without the two participants whose ICA stopped early;")
e.rep("c066","and FDR 0.05 find both.","and FDR 0.05 find both clusters' differences. The plain cluster rule (`n14`) leaves too few participants to judge the claim.")
e.set("c072","""**Result: partially reproduced, on the edge of the test.** During the rotation joyR desynchronizes from 3 to 9 Hz (-1.32 dB, 41% of bins significant) and from 13 to 30 Hz (-1.39 dB, 66%). Theta rises before movement onset (+0.44 dB) without a significant bin.

The outcome depends on the draw of permutations. The claim's own draw gives partially reproduced, and so do only 38% of 200 draws with the same clusters; the others give not reproduced, as does the variant with 20,000 permutations. The exact test, which has no draw, gives partially reproduced with no bin to spare (27% and 53% of bins significant). The bootstrap test gives not reproduced. The cluster matters more: the main one is 24.8 units from the paper's centroid, and the three seeds with a cluster within 17.2 units have no significant bin (3 to 9 Hz -0.24 to -0.66 dB) and do not reproduce the claim in any draw. The plain cluster rule (`n14`) leaves too few participants to judge it. The second verifier judges this claim not reproduced for these reasons. The outcome is kept because the protocol takes the claim's own seed and the exact test agrees with it, but it is no evidence that the paper's parietal source behaves this way. Assumed: the substituted decomposition, the cluster rule and the ICLabel rule.""")
e.rep("c078","The outcome depends on the seed: two check seeds reproduce the claim and one does in part.","The outcome depends on the seed: two check seeds reproduce the claim and one does in part. That comes mostly from the clusters, since with the main ones 94% of draws and the exact test give not reproduced. With seed +3000 the draw matters as well: there the alpha decrease is not significant in this claim's draw and is in that of `fig3-alpha-desync-joyr` below.")
e.rep("c078","The main cluster is 35.7","The plain cluster rule (`n14`) leaves too few participants to judge the claim. The main cluster is 35.7")
# ---- summary
e.rep("c088","| `fig3-parietal-joyr` | partially reproduced, seed-sensitive |","| `fig3-parietal-joyr` | partially reproduced, seed-sensitive, on the edge of the test |")
e.rep("c088","Few of them pass the paper's threshold, which needs 5% of the time-frequency plane at the smallest possible p.","Few of them pass the paper's threshold, which with this many participants marks nothing smaller than 5% of the time-frequency plane. Whether `fig3-parietal-joyr` and `fig3-parietal-occipital-difference` pass it also depends on the random draw of permutations.")
e.rep("c088","The clusters other than RSC move with the seed. In the main seed the parietal and occipital clusters are 24.8 and 35.7 units from the paper's centroids, so the claims on them are tested on sources near to, but not the same as, the paper's.","The clusters move with the seed. The eye and neck clusters used in the later claims stay within 17.2 units of the paper's in all five seeds, RSC in four (18.7 units with +3000), parietal in three and occipital in none. In the main seed the parietal and occipital clusters are 24.8 and 35.7 units away, beyond the limit, so by this notebook's own rule they are other sources than the paper's, and the claims on them say little about the paper's parietal and occipital cortex. No seed has both within the limit. How much the clusters would vary between searches of 10,000 solutions is not known.")
e.rep("c088","other clusters picked by a rule.","other clusters picked by a rule that was set after the first verification, when participant counts were known.")

# ---- behaviour
b.rep("c004","in 18 of 20 participants (`posori` strings)","in 18 of 20 participants (`posori` strings; counts under \"Findings\" below), 17 of them among the 19 analysed here")
b.rep("c018","The demographics cannot be right for 20 different people and do not match the README or the paper.","The demographics cannot be right for 20 different people and do not match the README or the paper. The EEG files are all different, so the recordings are not repeated. Snapshot 1.0.0 holds the same `participants.tsv`.")
b.rep("c018","it agrees with the values above.","it agrees with the values above to the third decimal.")
PYEOF
cat > $TMPDIR/w/build.py <<'E'
import os
T=os.environ["TMPDIR"]+"/w/"
exec(open(T+"code.py").read()); exec(open(T+"text.py").read())
e.save(); b.save()
E
python3 $TMPDIR/w/build.py && grep -n "—\| rather" entries/gramann-2021/*.ipynb entries/gramann-2021/spotrot.py entries/gramann-2021/README.md | head; grep -n "ICA_ok\|alpha-desync-joyr\b" $TMPDIR/e.log | head -3; sed -n '/===== rev2-draw/,/===== c056/p' $TMPDIR/p2.log | head -3; python3 - <<'E'
import json
for c in json.load(open("entries/gramann-2021/eeg.ipynb"))["cells"]:
    if c["id"] in("c022","c028","c084","c066"): print("".join(c["source"]),"\n")
E
```

```
418:fig3-alpha-desync-joyr                      0/4/96 not         0/0/100 not         0/0/100 not         0/0/100 not         0/0/100 not
632:===== c083 ['claim:fig3-alpha-desync-joyr']
===== rev2-draw None
Percent of 200 draws of 2000 sign flips that give reproduced / partially / not reproduced, by clustering seed; then the outcome of the exact test; * where the claim's own draw gave another outcome than the exact test
                                                    +0               +1000               +2000               +3000               +4000
**Result: partially reproduced.** In physR the amplitude rises with velocity in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz, and falls in all bands in joyR. The distance is graded in four of those five bands in physR, as in the paper, but also in five bands in joyR, where the paper has none. With shuffled velocity bins the amplitude part alone holds in 7 of 40 draws. The neck cluster is within 17.2 units in all five seeds; with one of them (+2000) no joyR band is graded and the claim is reproduced. With the plain cluster rule (`n14`) the claim is reproduced too. Assumed: the substituted decomposition and the cluster rule. 

**Result: reproduced.** Theta amplitude falls with velocity in each condition, and the 4-6.5 Hz distances are graded in both, with 87% of their fields significant. The outcome depends on the seed: with three of the four check seeds theta is not graded in physR, which makes the claim partially reproduced. With shuffled velocity bins the criterion is met in 6 of 40 draws, so the grading part is weak evidence. The fall is not restricted to theta, since 7-9.5 Hz and, in physR, further bands fall too. The random draws of the tests do not matter here: with the main clusters all four other draws give the same outcome. Assumed: the substituted decomposition and the cluster rule. 

**Result: partially reproduced.** In both clusters joyR is below physR from 8 to 30 Hz (-1.72 dB parieta
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep "ica_ok" $TMPDIR/e.log | sed -n '/8/p' | grep -o "ica_ok [^;]*" | head -40 | tr '\n' '|'; echo
cat >> $TMPDIR/w/text.py <<'PYEOF'
e.rep("rev2-draw-result","For seven of the eleven claims every draw gives the same outcome within each clustering seed, apart from 2% of draws for `fig3-neck-ersp` with seed +2000. The exceptions in the main seed are these.","For six of the eleven claims every draw gives the same outcome within each clustering seed, and for `fig3-neck-ersp` all but 2% of draws with seed +2000, where the exact test gives partially reproduced. In the main seed the draw matters for the other four.")
e.rep("rev2-used-text","which for parietal cortex, occipital cortex and neck are other clusters.","which in the main seed are other clusters for parietal cortex, occipital cortex and neck.")
e.rep("c084","The test has little power here","With seed +3000 the occipital decrease is significant in this draw and not in that of `fig3-occipital-joyr`. With the main clusters 96% of draws and the exact test give not reproduced. The plain cluster rule (`n14`) leaves too few participants to judge the claim. The test has little power here")
e.rep("c039",'''_ = outcomes_rsa("fig2-physr-narrow-distance")''','''print("RSC physR 7-9.5 Hz, mean ranked distance of the velocity bins, slow to fast, main seed:", (RSA[0, "rsc"]["rdm"][:90, :90].sum(1).reshape(9, 10)[1] / 89).round(3))
_ = outcomes_rsa("fig2-physr-narrow-distance")''')
PYEOF
python3 $TMPDIR/w/build.py
python3 - <<'E'
p="entries/gramann-2021/README.md"; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("In the main seed the parietal and occipital clusters lie 25 and 36 units from the paper's. Most spectral changes\nhave the paper's direction and do not pass its threshold, for which the test has little power here. The attempt\nrecord,",
"""The parietal and occipital clusters that the `fig2-`, `supp-rsa-` and `fig3-` claims are tested on lie 25 and 36
units from the paper's in the main seed, beyond the limit of 17.2, so these claims say little about the paper's own
sources. (The clusters that `fig1e-parietal-occipital-clusters` is judged on, by the plain rule of 14 participants,
are 43 and 25 units away.) Most spectral changes have the paper's direction and do not pass its threshold, for which
the test has little power here. `fig3-parietal-joyr` sits on that threshold: its partial outcome changes with the
random draw of permutations, and the second verifier judged it not reproduced. The attempt record,""")
R("about 40 minutes","about 45 to 50 minutes")
R("how often shuffled\nvelocities meet the criteria of Figure 2.","how often shuffled\nvelocities meet the criteria of Figure 2; how often another draw of permutations changes an outcome of Figure 3.")
open(p,"w").write(s)
p="entries/gramann-2021/entry.yaml"; s=open(p).read(); R("runtime_minutes: 40","runtime_minutes: 47"); open(p,"w").write(s)
E
rm -rf entries/gramann-2021/__pycache__; git status --short | head
P=executed/gramann-2021/.venv/bin/python
($P $TMPDIR/w/part.py $TMPDIR/p1 c001 c019 c039 > $TMPDIR/p1.log 2>&1 & $P $TMPDIR/w/run.py entries/gramann-2021/behaviour.ipynb $TMPDIR/b2 c001 c008 c013 > $TMPDIR/b2.log 2>&1 & wait); tail -14 $TMPDIR/p1.log | cut -c1-250; tail -2 $TMPDIR/b2.log; python tools/entry.py check entries/gramann-2021 | tail -5; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2/rev2-draw-1.png"
}
```

```
ica_ok -0.44 (0/0)|ica_ok -0.19 (0/0)|ica_ok +0.17 (0/0)|ica_ok +0.52 (0/0)|ica_ok +0.10 (0/0)|ica_ok -0.29 (0/0)|ica_ok +0.92 (0/0)|ica_ok +0.11 (0/0)|ica_ok +0.08 (0/0)|ica_ok -0.99 (0/0)|ica_ok -1.05 (0/0)|ica_ok -1.72 (0/0)|ica_ok -0.68 (0/0)|ica_ok -1.26 (0/0)|ica_ok -0.31 (0/0)|ica_ok +0.91 (0/0)|ica_ok +0.49 (0/0)|ica_ok +0.67 (0/0)|ica_ok -1.32 (41/0)|ica_ok -1.39 (66/0)|ica_ok -0.14 (3/0)|ica_ok +0.44 (0/0)|ica_ok -0.08 (0/0)|ica_ok +0.32 (0/0)|ica_ok +0.37 (0/0)|ica_ok -0.93 (0/0)|ica_ok -1.30 (0/0)|ica_ok -0.58 (0/0)|ica_ok +0.34 (0/0)|ica_ok -0.25 (0/0)|ica_ok +0.15 (0/0)|ica_ok +0.34 (0/0)|ica_ok -0.28 (0/0)|ica_ok -1.68 (0/0)|ica_ok -1.58 (0/0)|ica_ok -1.30 (0/0)|ica_ok -1.29 (0/0)|ica_ok +0.91 (0/0)|ica_ok +0.84 (0/0)|ica_ok +0.32 (0/0)|
 M entries/gramann-2021/README.md
 M entries/gramann-2021/behaviour.ipynb
 M entries/gramann-2021/eeg.ipynb
 M entries/gramann-2021/entry.yaml
 M entries/gramann-2021/spotrot.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
rho       0.92   0.15    -0.98    -0.98     0.88     0.38    -0.56     0.53    -0.64
sig_pct   0.34   0.00     0.00     0.34     0.00     0.00     0.00     0.00     0.00
parietal physR seed +1000: graded bands ['4-6.5', '7-9.5']
parietal physR seed +2000: graded bands ['4-6.5', '13-15.5', '19-21.5']
parietal physR seed +3000: graded bands ['4-6.5', '7-9.5', '10-12.5', '22-24.5', '25-27.5', '28-30.5']
parietal physR seed +4000: graded bands ['4-6.5', '7-9.5', '16-18.5']
   band with most significant fields, by seed: ['4-6.5', '10-12.5', '10-12.5', '10-12.5', '10-12.5']
RSC physR 7-9.5 Hz, mean ranked distance of the velocity bins, slow to fast, main seed: [0.586 0.545 0.521 0.503 0.507 0.522 0.524 0.536 0.552 0.582]
outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'reproduced', 'partially_reproduced']
[... 9 more lines not kept]
```

Result: no output.

**Agent**

Everything checks out on the partial runs. I'll write the attempt record next, since all its numbers are known, so that work is saved before the final full run.

**Agent calls Bash**

```bash
cat >> $TMPDIR/w/text.py <<'PYEOF'
e.rep("c040",ASS,"The plain cluster rule (`n14`) leaves too few participants to judge the claim. "+ASS)
for i in ("c049","c052"): e.rep(i,"The order is the paper's in every seed and variant","The order is the paper's in every seed and in every variant with enough participants to test (not `n14`)")
PYEOF
python3 $TMPDIR/w/build.py
cat > $TMPDIR/w/record.py <<'PYEOF'
import yaml,subprocess
F="attempts/gramann-2021-01.yaml"
d=yaml.safe_load(subprocess.check_output(["git","show","HEAD:"+F]).decode())
O={o["claim"]:o for o in d["outcomes"]}
def n(c,a,b):
    t=O[c]["notes"]; assert t.count(a)==1,(c,t.count(a),a); O[c]["notes"]=t.replace(a,b)
def add(c,s): O[c]["notes"]+=" "+s
OLD="No p can be below 1/2001, so FDR 0.01 marks a bin only when 5% of the time-frequency plane has a p that small."
NEW="No p can be below 1/2001, so FDR 0.01 marks no fewer than 5% of all time-frequency bins at once."
for c,o in O.items():
    if OLD in o.get("notes",""): n(c,OLD,NEW)
    for i,t in enumerate(o.get("deviations",[])):
        if t.startswith("Assumed cluster rule."):
            few=any(k in c for k in ("parietal","occipital","alpha-desync","joyr-broad","physr-narrow"))
            o["deviations"][i]=t+(" It leaves 2 and 4 participants in the parietal and occipital clusters of the claim's seed, too few for the tests, so that variant cannot judge this claim." if few else "")
        if t.startswith("The eye and neck clusters are not cleaned"):
            o["deviations"][i]=t+" In the claim's seed it would leave 5 of 14 participants in the eye cluster and 8 of 13 in the neck cluster."
DR="Of 200 draws of 2000 sign flips with the clusters of the claim's seed, "
add("fig2-neck-amplitude-velocity","The plain cluster rule of M4 (variant n14) gives reproduced.")
n("fig2-physr-narrow-distance","","") if False else None
add("fig2-eye-amplitude-velocity","With the clusters of the claim's seed, four other draws of the shuffles and permutations give the same outcome.")
add("supp-rsa-eye","Without sub-06 and sub-12, whose ICA stopped before its tolerance, the claim's seed gives not_reproduced.")
add("fig2-physr-narrow-distance","The graded RSC band has rho 0.16 and a U shape over the velocity bins (largest distances in the slowest and the fastest), not a rise.")
add("fig2-occipital-physr-none","None of the significant fields, in any seed, lies within one frequency band, so they tell bands apart and not velocities. With shuffled velocity bins 2.60% to 4.44% of fields are significant and the criterion is never met in 40 draws. The outcome is weak evidence against the paper.")
n("fig3-rsc-difference"," The smallest possible p is reached in 1.5% of the plane, where 5% is needed."," "+NEW)
n("fig3-rsc-difference","the 8 to 30 Hz difference is significant in all five seeds, which","the 8 to 30 Hz difference is significant in all five seeds (14% to 30% and 55% to 58% of its bins), which")
add("fig3-neck-ersp","The exact permutation test gives partially_reproduced with +2000 and not_reproduced with the other seeds. The plain cluster rule of M4 (variant n14) gives partially_reproduced.") if "n14" not in O["fig3-neck-ersp"]["notes"] else None
add("fig3-parietal-occipital-difference",DR+"56% give partially_reproduced, 4% reproduced and 40% not_reproduced. The exact test, with every sign pattern once, gives partially_reproduced in all five seeds. Without sub-06 and sub-12, whose ICA stopped before its tolerance, the claim's seed gives not_reproduced.")
add("fig3-occipital-joyr",DR+"5% give partially_reproduced and 94% not_reproduced, as does the exact test; with +3000 the shares are 8% reproduced, 18% partially and 74% not.")
add("fig3-alpha-desync-joyr",DR+"96% give this outcome, as does the exact test.")
o=O["fig3-parietal-joyr"]
o["notes"]=("In the rotation 3 to 9 Hz -1.32 dB (41% of bins significant), 13 to 30 Hz -1.39 (66%) and 30 to 60 Hz -0.14 dB (3%). "
 "Theta +0.44 dB between sphere and movement onset, without a significant bin. The outcome is on the edge of the test and changes with the random draw of "
 "permutations. Of 200 draws of 2000 sign flips on the same maps 38% give partially_reproduced, the claim's own draw among them, and 62% not_reproduced. "
 "The exact test over all 4096 sign patterns of the 12 participants gives partially_reproduced with no bin to spare (782 of 4000 bins at p of 0.00195 or less, "
 "782 needed). Draws of 20,000 and 200,000 flips give it in 23% and 16%. The four check seeds give not_reproduced in every draw, among them the three "
 "whose cluster is within 17.2 units (3 to 9 Hz -0.59, -0.24 and -0.66 dB). The cluster of the claim's seed is 24.8 units away with 12 participants. The bootstrap "
 "test gives not_reproduced. The second verifier judges the claim not_reproduced. The outcome is kept because it is that of the claim's own seed, which the protocol "
 "takes, and the exact test agrees; it is no evidence about the paper's parietal source. Changed from not_reproduced after round 1, with the new cluster.")
# findings
f=d["findings"]
f[0]["statement"]=("In participants.tsv the age, sex and handedness of sub-11 to sub-20 are an exact repeat of those of sub-01 to sub-10. The file gives 12 women, mean age 26.00 "
 "(SD 3.89, 21 to 34), where the paper and the README give 11 women, 30.25 (SD 7.68, 20 to 46). The rows of at least ten participants are therefore not their own, "
 "although a single value may be right by chance. The EEG recordings themselves are not repeated.")
f[0]["versions"]=["1.0.0","1.1.0"]
f[8]["statement"]=("Channels N29, N30 and N31 are typed EEG in every recording and hold no signal (SD of 1.02 microvolts at most over 5 s, below 1 in 39 of 40 recordings); "
 "the 157 electrodes listed leave them out.")
# round 1 responses that said more than was done
r1={r["claim"]:r for r in d["verifications"][0]["results"]}
def r(c,a,b): assert r1[c]["response"].count(a)==1,c; r1[c]["response"]=r1[c]["response"].replace(a,b)
r("fig2-neck-amplitude-velocity","is added for every fig2 claim;","is added for every fig2 claim but fig2-occipital-physr-none (added after round 2);")
r("fig3-rsc-difference","20,000 permutations are added as variants, as it suggested.","20,000 permutations are added as variants. The first is one of the two outputs it asked for; the second is this attempt's own addition.")
# round 2
GEN="I agree with 42 of 43 outcomes and disagree with one."
BEH="The behavioural outcomes are solid."
LOW="Other fig3 \"not reproduced\": Low power, as stated."
AGR="Agree by the criterion, but the evidence is weak. "
PO="The main-seed parietal and occipital clusters lie outside the limit, and no seed has both inside. Claims on them say little about the paper's sources."
ok="No change."
RES={}
for c,o in O.items():
    if o["outcome"]=="blocked": RES[c]=(GEN+" The three blocked claims are correctly blocked.",ok)
    elif o["notebook"]=="behaviour.ipynb": RES[c]=(GEN+" "+BEH+(" Wrapping modulo 360 degrees, a family of 3 comparisons and the Methods' fine threshold are all stated and reasonable. What changes without them is given." if o.get("assumed") else ""),ok)
    else: RES[c]=(GEN,ok)
RES["supp-relative-direction"]=(RES["supp-relative-direction"][0]+" The legend covers some participant lines (behaviour cell 45).","The legend is moved beside the plot.")
RES["fig1e-rsc-cluster"]=(GEN+" RSC itself leaves the limit with +3000. The ten blocks show that searches of 1,000 solutions vary widely. The spread at 10,000 remains unknown, as cell 18 says.","The summary now says that RSC leaves the limit with +3000, and that the spread between searches of 10,000 solutions is not known. Running four more would not fit the time limit.")
W=" The clusters judged in the fig1e claims are drawn. The parietal, occipital and neck clusters used in all later claims are different ones (cell 20) and are never drawn. This is the most useful missing plot."
RES["fig1e-parietal-occipital-clusters"]=(GEN+W+" The ones judged in this claim are 43.4 and 24.7 away. The README should say which it means.","Plots of the clusters used in the later claims are added, with the components removed by ICLabel and the centroids of the check seeds. The README gives both pairs of distances.")
RES["fig1e-eye-neck-clusters"]=(GEN+W,"Plots of the eye and neck clusters used in the later claims are added.")
S14=" The plain M4 rule (n14) changes this outcome. Conclusions and notes do not say so."
SC=" Each panel has its own colour scale, so panels cannot be compared. The star does not show rho or the share of significant fields."
LIN=" The plots are now lines of distance against velocity bin on one scale, with rho, the share of significant fields and the range with shuffled velocities."
NP=" Not cleaning the eye and neck clusters with ICLabel is reasonable, and the reason is in the record. No output shows that the cleaning would empty them."
RES["fig2-neck-amplitude-velocity"]=(GEN+S14+SC,"The conclusion and the notes now give the outcome under the plain rule. The response to round 1, which said that every fig2 claim had a test with shuffled velocities, is corrected."+LIN)
RES["supp-rsa-neck"]=(GEN+NP,"A table of the participants the eye and neck clusters would keep after cleaning is added (neck 8 of 13, eye 5 of 14 in the claim's seed).")
RES["fig2-eye-amplitude-velocity"]=(AGR+"Three of four check seeds give partial. Shuffled velocities reproduce it in 6 of 40 draws (cell 31)."+NP+SC,"Both numbers were in the conclusion. Added: other draws of the tests with the same clusters, which give the same outcome, and the table of participants after cleaning."+LIN)
RES["supp-rsa-eye"]=(GEN+" Two participants' ICA stopped short of tolerance (sub-06, sub-12). This is disclosed, and its effect is untested.","A variant without these two participants is added for every fig2, supp-rsa and fig3 claim. It changes this claim and fig3-parietal-occipital-difference to not reproduced, and no other. The clusters are kept in it, so the effect on the clustering stays untested.")
RES["fig2-brain-amplitude-falls"]=(GEN+" The plain M4 rule (n14) changes this outcome, and conclusions and notes say so. "+PO,"No change here. The summary now says how little the claims on these clusters say about the paper's sources.")
RES["fig2-joyr-broad-distance"]=(AGR+"Shuffling gives partial in 13 and reproduced in 3 of 40 draws (cell 40)."+S14+SC,"The plain rule leaves 2 and 4 participants in these clusters, so that variant now reads too few participants, and the conclusion says so."+LIN)
RES["fig2-physr-narrow-distance"]=(AGR+"Rests on RSC 7-9.5 Hz with rho 0.16 (cell 43). Shuffling gives the same outcome in 18 of 40 draws. \"it is graded, as the paper says\". The rho of 0.16 is not given, and the plot shows a U shape, not a rise.","The sentence is replaced. The conclusion gives the rho and the U shape and calls the outcome weak evidence, and the distances per bin are printed."+LIN)
RES["fig2-occipital-physr-none"]=(AGR+"Two of four check seeds reproduce it. No seed has a cluster within the limit (cell 46). The test with shuffled velocity bins is missing."+S14+" Colour stands for distance, but there is no colour bar, and the vertical axis has no label.","The test with shuffled velocities is added. It never meets the criterion, because differences between bands alone exceed the 0.5%. A count added with it shows that no significant field in any seed lies within one band, and the conclusion calls the outcome weak evidence against the paper. The plain rule now reads too few participants. Colour bar and axis label are added.")
RES["supp-rsa-parietal"]=(GEN+" "+PO,"The summary says so. The n14 variant now reads too few participants.")
RES["supp-rsa-occipital"]=RES["supp-rsa-parietal"]
RES["fig3-neck-ersp"]=(GEN+" "+LOW+" The plain M4 rule (n14) changes this outcome, and conclusions and notes say so.","No change of outcome. The exact permutation test is added and gives partially reproduced with seed +2000 only.")
RES["fig3-eye-ersp"]=(GEN+" "+LOW+" The colour scale saturates in theta and alpha (cell 63).","No change of outcome. The colour scale of each ERSP figure now covers its values.")
RES["fig3-rsc-difference"]=(GEN+" "+LOW+" \"the 8 to 30 Hz difference is significant in all five seeds\". Cell 66 prints the band result of these variants only for the main seed. For the others it prints only \"partially_reproduced\", which could also come from theta. 20,000 permutations were added \"as it suggested\". I suggested a cluster-based test or counts at the smallest p, not that.","The band results of the cluster-based test and of FDR 0.05 are now printed for all seeds and claims. The sentence holds (55% to 58% and 14% to 30% of bins) and gives these numbers. The response to round 1 is corrected.")
RES["fig3-parietal-occipital-difference"]=(AGR+"Carried only by an occipital cluster 35.7 units away. The bootstrap variant finds nothing (cell 69)."+S14,"Both points were in the conclusion. Added: the share of draws of permutations that give each outcome (40% give not reproduced) and the exact test, which gives this outcome in all five seeds. The n14 variant now reads too few participants.")
RES["fig3-rsc-physr-synchronization"]=(GEN+" "+LOW,ok)
RES["fig3-parietal-physr"]=(GEN+" "+LOW+" "+PO,"The summary says so. No change of outcome.")
RES["fig3-occipital-joyr"]=(AGR+"Two check seeds reproduce it and one does in part. The draw matters here too: seed +3000 alpha is 0% significant in cell 81 and 31% in cell 87.","The conclusion and the notes now say so. The share of draws with each outcome is given for every seed: with the clusters of the claim's seed 94% of draws and the exact test give not reproduced, with +3000 74% do.")
RES["fig3-occipital-physr"]=RES["fig3-parietal-physr"]
RES["fig3-alpha-desync-joyr"]=(GEN+" "+LOW,"No change of outcome. 96% of other draws of permutations and the exact test give it too.")
RES["fig3-no-alpha-desync-physr"]=(AGR+"The occipital part is only a non-detection, as stated.",ok)
J="fig3-parietal-joyr"
RES[J]=("The significance depends on the random draw of permutations. Cells 75 and 87 test the same parietal joyR maps of the main seed with different draws. Cell 75: smallest corrected p 0.0071, with 41% of the 3-9 Hz bins and 66% of the 13-30 Hz bins significant. Cell 87: smallest corrected p 0.0112, so no significant bin. With 12 participants the exact two-sided p cannot be below 2/4096 = 0.00049, almost the same as 1/2001. The chance that 2,000 flips never hit the observed or the mirrored sign pattern is about 38%. With 20,000 permutations, a closer estimate of the same test, the outcome is not reproduced (cell 75). All four check seeds fail, including the three with a cluster within 17.2 units. The notebook calls the outcome fragile, but never says that the draw alone can change it. \"without a significant bin, which this test cannot give for a window of 3% of the plane\" is wrong when broad effects elsewhere are significant.",
 "Disagreement kept, and no change is proposed. The verifier is right that the draw alone changes the outcome. A new section repeats the test with 200 draws (38% partially reproduced, 62% not) and does it exactly, with all 4096 sign patterns. The exact test, which 20,000 permutations only estimate, gives partially reproduced, with no bin to spare. The protocol takes the outcome of the claim's own seed, which is partially reproduced, and the exact test agrees with it, so there is no ground in the criterion to replace it. The conclusion, the summary, the README and the notes now say that the outcome is on the edge of the test, that most draws and all check seeds give not reproduced, and that it is no evidence about the paper's parietal source. The wrong sentence on the 3% window is removed from the notebook and the notes.")
d["verifications"]=d["verifications"][:1]+[dict(date="2027-01-02",kind="agent",
 by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)",
 reviewed=("The full executed notebooks of the first revision with their conclusions and summaries, all 43 plots, the helper module, the claims file and this record. Its report is "
 "transcripts/gramann-2021/verifier-2-report.md. It ran no analysis code. It found no place where the claims file misreads the paper. Cell numbers in its reasons are those of the copy it read. "
 "Points that belong to no single claim were answered as follows. Sentences the outputs did not support (its section 2) are corrected in both notebooks, the README and this record. "
 "The cells of findings 3, 6, 7 and 9 now show all that the findings state, over all participants. Clustering and permutation seeds are now taken apart (fig3 claims) or the draw is varied with the clusters fixed (fig2 and supp-rsa claims). "
 "The summary says that the cluster rule was set after participant counts were known, and the outcomes it changes are named. "
 "Found in this revision and not by the verifier, the statement that FDR marks a bin only when 5% of the plane has the smallest possible p was wrong and is corrected; the smallest block it can mark is 5% of the plane, and larger blocks may have larger p. "
 "Not done: five searches of 10,000 clusterings, which would not fit the time limit, and a longer ICA for sub-06 and sub-12."),
 results=[dict(claim=c,agrees=c!=J,outcome=o["outcome"] if c!=J else "not_reproduced",reason=RES[c][0],response=RES[c][1]) for c,o in O.items()],
 findings=[dict(finding=1,agrees=True,reason="Shown: age, sex and handedness of sub-11 to sub-20 equal those of sub-01 to sub-10, in order. Not shown by that cell: the README's figures are typed into a print statement, not read from the README; \"The EEG recordings themselves are not repeated\" is shown in cell 3, not cell 8; \"At least half of the demographics are wrong\" is an inference. It is sound for the rows as a whole, but single values could be right by chance. The finding gives neither versions nor fixed_in, and version 1.0.0 was not checked. critical is right. Each value looks plausible and nothing marks the repeat, so an analysis using age or sex as given comes out wrong. One point against it: the README's totals contradict the table, so a user who compares them would notice. No claim of the paper depends on it.",
 response="Rating kept. The cell now reads the README's figures from the README, prints the three columns for both halves and the number of distinct EEG files, and the plot shows sex and handedness too. The inference is reworded. Version 1.0.0 holds the same file, and both versions are listed.")])]
open(F,"w").write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105))
PYEOF
python3 $TMPDIR/w/record.py && python tools/entry.py check entries/gramann-2021 | tail; grep -n "—\|\brather\b" attempts/gramann-2021-01.yaml entries/gramann-2021/* ; git diff attempts | grep '^[-+]' | sed -n 1,60p | cut -c1-200; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/gramann-2021-01.yaml'))
for o in d['outcomes']:
    if o['claim'] in('fig3-neck-ersp','fig3-rsc-difference','fig3-parietal-physr'): print(o['notes'],'\n')
print(d['provenance'])"; date -u
```

```
0 error(s)
grep: entries/gramann-2021/__pycache__: Is a directory
--- a/attempts/gramann-2021-01.yaml
+++ b/attempts/gramann-2021-01.yaml
-    bins the claim comes out partially reproduced in 7 of 40 draws and never reproduced.
+    bins the claim comes out partially reproduced in 7 of 40 draws and never reproduced. The plain cluster
+    rule of M4 (variant n14) gives reproduced.
-    in them after cleaning, which a rule that keeps brain and other would leave nearly empty.
+    in them after cleaning, which a rule that keeps brain and other would leave nearly empty. In the claim's
+    seed it would leave 5 of 14 participants in the eye cluster and 8 of 13 in the neck cluster.
-    in them after cleaning, which a rule that keeps brain and other would leave nearly empty.
+    in them after cleaning, which a rule that keeps brain and other would leave nearly empty. In the claim's
+    seed it would leave 5 of 14 participants in the eye cluster and 8 of 13 in the neck cluster.
-    in 6 of 40 draws, so the grading part is weak evidence.
+    in 6 of 40 draws, so the grading part is weak evidence. With the clusters of the claim's seed, four other
+    draws of the shuffles and permutations give the same outcome.
-    in them after cleaning, which a rule that keeps brain and other would leave nearly empty.
+    in them after cleaning, which a rule that keeps brain and other would leave nearly empty. In the claim's
+    seed it would leave 5 of 14 participants in the eye cluster and 8 of 13 in the neck cluster.
+    Without sub-06 and sub-12, whose ICA stopped before its tolerance, the claim's seed gives not_reproduced.
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/record.py"; s=open(p).read()
a=''' The plain cluster rule of M4 (variant n14) gives partially_reproduced.") if "n14" not in O["fig3-neck-ersp"]["notes"] else None'''
assert s.count(a)==1; s=s.replace(a,'")'); s=s.replace('''n("fig2-physr-narrow-distance","","") if False else None\n''','')
open(p,"w").write(s)
E
python3 $TMPDIR/w/record.py; python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/gramann-2021-01.yaml'))
for o in d['outcomes']:
    for s in re.split(r'(?<=\.) ',o.get('notes','')):
        if re.search(r'variant|plain|n14',s): print(o['claim'],'|',s)
E
```

```
fig2-neck-amplitude-velocity | The plain cluster rule of M4 (variant n14) gives reproduced.
supp-rsa-neck | Over the five seeds 3.3 to 21.7, 0 to 4.1 and 19.5 to 27.3%, with the same outcome, also in every variant.
fig2-brain-amplitude-falls | With the plain cluster rule, whose parietal and occipital clusters keep 2 and 4 participants, the claim is partially reproduced.
supp-rsa-rsc | Same outcome in every seed and variant.
supp-rsa-parietal | Same outcome in every seed and variant, also in the three seeds whose cluster is within 17.2 units (+1000, +2000, +4000).
supp-rsa-occipital | Same outcome in every seed and variant.
fig3-neck-ersp | With +2000, the nearest (10.6 units), joyR has significant bins in all three ranges but not the order of the means; with 20,000 permutations, the 100 ms shift or FDR 0.05 it gives partially_reproduced, as does the claim's seed with the plain cluster rule.
fig3-eye-ersp | Same outcome in all seeds and in all variants of the claim's seed.
fig3-rsc-physr-synchronization | physR theta +0.22, alpha +0.93, 13 to 30 Hz +0.48 and 8 to 30 Hz +0.67 dB, all with the paper's sign, and no significant bin in any seed or variant, the cluster-based test and FDR 0.05 included (smallest corrected p 0.067).
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import os
p=os.environ["TMPDIR"]+"/w/record.py"; s=open(p).read()
s=s.replace('# findings\n','''for c in ("supp-rsa-parietal","supp-rsa-occipital"): n(c,"Same outcome in every seed and variant","Same outcome in every seed and in every variant with enough participants to test")
# findings
''',1)
open(p,"w").write(s)
E
python3 $TMPDIR/w/fix.py; python3 $TMPDIR/w/record.py
rm -f $TMPDIR/e/store.pkl; rm -rf entries/gramann-2021/__pycache__; unset PYTHONPYCACHEPREFIX
time python tools/entry.py all entries/gramann-2021 > $TMPDIR/all.log 2>&1; tail -15 $TMPDIR/all.log; date -u; ls -la executed/gramann-2021
```

```
real	47m19.599s
user	150m54.941s
sys	4m14.024s
Installed kernelspec registry-gramann-2021 in executed/gramann-2021/.venv/share/jupyter/kernels/registry-gramann-2021
0 error(s)
pass  behaviour.ipynb  (102 s)
pass  eeg.ipynb  (2713 s)
Sat Jan  2 01:59:04 UTC 2027
total 3944
drwxr-xr-x 3 runner runner    4096 Jan  2 01:59 .
drwxr-xr-x 3 runner runner    4096 Jan  2 00:06 ..
-rw-r--r-- 1 runner runner     457 Jan  2 01:59 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 01:12 .venv
-rw-r--r-- 1 runner runner  922173 Jan  2 01:13 behaviour.ipynb
-rw-r--r-- 1 runner runner 3092088 Jan  2 01:59 eeg.ipynb
-rw-r--r-- 1 runner runner     248 Jan  2 01:59 result.json
```

**Agent**

Both notebooks pass. Now I check the executed copies against the development run and every outcome in the record, and pull out the changed figures from the final copy.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/final.py <<'E'
import json,os,re,base64,yaml
T=os.environ["TMPDIR"]
dev=set(open(T+"/e.log").read().splitlines())|set(open(T+"/p1.log").read().splitlines())|set(open(T+"/p2.log").read().splitlines())
nb=json.load(open("executed/gramann-2021/eeg.ipynb"))
d=yaml.safe_load(open("attempts/gramann-2021-01.yaml")); O={o["claim"]:o for o in d["outcomes"]}
os.makedirs(T+"/f",exist_ok=True)
for c in nb["cells"]:
    k=0; txt=""
    for o in c.get("outputs",[]):
        if o["output_type"]=="error": print("ERR",c["id"])
        txt+="".join(o.get("text",[]))
        if "image/png" in o.get("data",{}): k+=1; open(f"{T}/f/{c['id']}-{k}.png","wb").write(base64.b64decode(o["data"]["image/png"]))
    for l in txt.splitlines():
        if l not in dev and "min so far" not in l and " min" not in l[:20] and "no p below" not in l and "s)" not in l[-3:]: print("NEW",c["id"],l[:260])
    for t in c["metadata"].get("tags",[]):
        if t.startswith("claim:"):
            m=re.findall(r"by the criterion(?:, paired permutation)?, seeds.*?: \['(\w+)'(.*)\]",txt)
            if m: 
                a=O[t[6:]]; five=[m[0][0]]+re.findall(r"'(\w+)'",m[0][1])
                print(t, a["outcome"]==m[0][0], bool(a.get("seed_sensitive"))==(len(set(five))>1))
print([ (c["id"],"".join(o["text"])) for c in nb["cells"][-1:] for o in c["outputs"]])
t="".join("".join(o.get("text",[])) for c in nb["cells"] for o in c.get("outputs",[]))
print("\n".join(l[:330] for l in t.splitlines() if "no p below" in l)[:3800])
b=json.load(open("executed/gramann-2021/behaviour.ipynb"))
old=json.load(open("/dev/stdin")) if 0 else None
print([c["id"] for c in b["cells"] for o in c.get("outputs",[]) if o["output_type"]=="error"])
from collections import Counter
print(Counter(o["outcome"] for o in d["outcomes"]), sum(x["agrees"] for x in d["verifications"][1]["results"]), len(d["verifications"][1]["results"]))
E
python3 $TMPDIR/w/final.py; git status --short | grep -v '^??'; python tools/entry.py check entries/gramann-2021|tail -1
executed/gramann-2021/.venv/bin/python - <<'E'
import json,re,os
# behaviour outputs unchanged outside edited cells?
T=os.environ["TMPDIR"]; old=open(T+"/beh.txt").read().splitlines(); s=set(old)
for c in json.load(open("executed/gramann-2021/behaviour.ipynb"))["cells"]:
    if c["id"] in ("c008","c013","c014","c015","c016"): continue
    for o in c.get("outputs",[]):
        for l in "".join(o.get("text",[])).splitlines():
            if l not in s: print(c["id"],l[:150])
E
executed/gramann-2021/.venv/bin/python -c "import PIL" && executed/gramann-2021/.venv/bin/python $TMPDIR/w/mont.py $TMPDIR/f $TMPDIR/m4.png rev2-draw-1 rev2-used-plot-1 rev2-used-plot-2 c042-1 c056-1 c071-1 && executed/gramann-2021/.venv/bin/python $TMPDIR/w/mont.py $TMPDIR/f $TMPDIR/m5.png c074-1 c080-1 c086-1
```

```
claim:fig2-neck-amplitude-velocity True True
claim:supp-rsa-neck True True
claim:fig2-eye-amplitude-velocity True True
claim:supp-rsa-eye True True
claim:fig2-brain-amplitude-falls True True
claim:fig2-joyr-broad-distance True True
claim:fig2-physr-narrow-distance True True
claim:fig2-occipital-physr-none True True
claim:supp-rsa-rsc True True
claim:supp-rsa-parietal True True
claim:supp-rsa-occipital True True
NEW rev2-draw parietal joyR, main seed, exact test over all 4096 sign patterns of 12 participants: smallest p 0.00049 (2/4096), in 3.0% of the plane; smallest corrected p 0.0100
claim:fig3-neck-ersp True True
claim:fig3-eye-ersp True True
claim:fig3-rsc-difference True True
claim:fig3-parietal-occipital-difference True True
claim:fig3-rsc-physr-synchronization True True
claim:fig3-parietal-joyr True True
claim:fig3-parietal-physr True True
claim:fig3-occipital-joyr True True
[... 33 more lines not kept]
```

**Agent**

Every outcome and seed-sensitivity flag in the record matches the final run, and the earlier numbers are unchanged. Last step is to look at the final copies of the changed plots.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m5.png"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 1250x2023, displayed at 1236x2000. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Bash**

```bash
rm -rf entries/gramann-2021/__pycache__ $TMPDIR/e $TMPDIR/p1 $TMPDIR/p2; git status --short | grep -v '^??'; timeout 60 python -m pytest -q tests/test_replicates.py tests/test_protocol_pin.py 2>&1 | tail -2; date -u
```

```
M attempts/gramann-2021-01.yaml
 M entries/gramann-2021/README.md
 M entries/gramann-2021/behaviour.ipynb
 M entries/gramann-2021/eeg.ipynb
 M entries/gramann-2021/entry.yaml
 M entries/gramann-2021/spotrot.py
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
Sat Jan  2 01:59:37 UTC 2027
```

**Agent**

The round-2 revision of `gramann-2021-01` is finished: no outcome changed, and I proposed no changes. Both notebooks pass in a clean run (102 s and 45 min), `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes
The count stays at 16 reproduced, 11 partially reproduced, 13 not reproduced and 3 blocked. The verifier agreed with 42 of 43.

**The one disagreement is `fig3-parietal-joyr`.** I kept it as partially reproduced and recorded the verifier's "not reproduced".
- **The verifier is right that the random draw of permutations decides it.** Only 38% of 200 repeated draws give partially reproduced; 62% give not reproduced.
- **An exact test gives partially reproduced, by the narrowest margin.** It uses all 4,096 sign patterns, so it has no random draw; 782 of 4,000 bins pass and 782 are needed.
- **Why I kept it:** the protocol uses the claim's own seed, and the exact test agrees with that seed.
- **How it is described now:** the text says the result is on the edge, that all four check seeds fail, and that it is no evidence about the paper's parietal source.

## Added
- **Permutation draws:** how often each Figure 3 outcome changes with the draw, separately from the clustering.
- **Plots:** the clusters the later claims actually use, and clearer plots of distance against velocity. I looked at the new and changed plots.
- **`fig2-occipital-physr-none`:** the missing shuffled-velocity test. No significant field lies within a single frequency band, so this "not reproduced" is weak evidence against the paper.
- **Two participants whose ICA stopped early:** leaving them out would turn `supp-rsa-eye` and `fig3-parietal-occipital-difference` into not reproduced.
- **Critical finding (repeated demographics):** the verifier agreed with the rating. The same file is in version 1.0.0, so both versions are now listed.

## Corrected
- I fixed the unsupported sentences the verifier listed in the notebooks, README and record, including two of my round-1 responses.
- I also fixed an error the verifier had not caught: the text misstated when the paper's significance threshold can mark a bin.

## Not done
- **Four more searches of 10,000 clusterings:** they would exceed the notebook time limit, so the spread at that size is still unknown.
- **Longer ICA for sub-06 and sub-12:** not run, so its effect on the clustering is untested.
- **Questions for a reader:** none added, because the verifier found no misreading in the claims file.

## End of run

69 turns, 114 minutes, $5.22 at API prices, result: success.
