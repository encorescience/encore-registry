# gramann-2021 · author-revise-1 · run 53193297860

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/gramann-2021/verifier-1-report.md; ls -R entries/gramann-2021 transcripts/gramann-2021 questions attempts 2>/dev/null | head -80; git ls-files | grep gramann; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bd3twpuyh.txt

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

```
Fri Jan  1 20:26:48 UTC 2027
## A. Outcomes

The claims file has 43 claims. My count is 15 reproduced, 9 partially reproduced, 16 not reproduced and 3 blocked. For EEG claims I judge the main seed (10,000 clusterings, as in the paper) and give the other four seeds where they differ. All EEG outcomes rest on the substituted decomposition, M4 reading (b).

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-physr-smaller-error | reproduced | F(1,18) = 25.9 to 32.5, p < 1e-4 in all 8 readings. physR is lower in 19 of 19 (cell 22). |
| fig1d-eccentricity-effect | reproduced | F about 26, p about 1e-5, largest error at 135° (cell 24). |
| fig1d-interaction | reproduced | p = 0.012 to 0.034 in all readings (cell 26). |
| fig1d-error-by-eccentricity | reproduced | 6/6 means within tolerance, all Wilcoxon p < 1e-5. SDs also match (cell 28). |
| fig1d-joyr-increases | reproduced | Means rise. All three tests pass 0.05/3 in every reading. At 0.05/9, 90 vs 135 fails narrowly (0.0062) with the wrapped absolute 3 SD rule and passes with the signed rule (0.0053) (cell 30). |
| fig1d-physr-135-only | reproduced | Both p < 3e-5 (cell 32). |
| fig1d-physr-45-90-same | reproduced | p = 0.066 to 0.16, mean difference about 1° (cell 32). |
| supp-relative-eccentricity | reproduced | +6.50 and −6.53 (tolerance 0.67), p about 4e-6. This needs the wrapped error; unwrapped gives +7.74 at 45° (cell 35). |
| supp-relative-direction | reproduced | p = 0.0096 to 0.016, clockwise more positive (cell 37). |
| supp-relative-interactions | reproduced | Both p < 0.05 in all wrapped readings. The 3-way effect fails in the two unwrapped signed-rule readings (0.08) (cell 39). |
| supp-relative-joyr-larger | reproduced | Only under reading (b)(i): cw 45 p = 0.0056, acw 135 p = 0.0019, threshold 0.0083. The cells named in the text show nothing (p = 0.24, 0.54) (cell 41). |
| supp-relative-flip-110 | partially_reproduced | 2/4 or 3/4 crossings within 110 ± 11 (cell 43). See B3. |
| supp-reaction-time | re
[... 191 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 150,
 "limit": 420
}
```

```
150	     4). Whether the dataset holds those data is the author's to find.
151	   - `depends_on`: the claims whose result this one uses, such as the cells
152	     another claim selects.
153	   - `datasets`: only when the paper is tested on more than one dataset (its
154	     `papers/datasets/<paper>.yaml` lists several): the folder names of the
155	     ones the claim rests on. With one dataset, leave it out; every claim
156	     rests on it. A claim on data in none of them is `data: elsewhere`, or
157	     rests on a dataset listed as not available.
158	   - A paper that reuses its datasets (`relation: reuses` in
159	     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
160	     its own findings, from its analysis of those data. Its findings on
161	     recordings of its own, or on other data, are `data: elsewhere` when they
162	     are public and blocked as `data_missing` when not; the claims the
163	     reused dataset can test are the ones the attempt is about.
164	
165	### 4. Data from outside the paper's own recordings
166	
167	Say, for each claim, what data the paper's test uses (`data`, above). When the
168	paper relies on outside data (a model, a reference dataset, measurements of
169	the same cells made by another method), or deposited part of its data in
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 570
}
```

```
570	
571	- **One outcome per claim**, including blocked ones. The outcome describes the
572	  result, not the method:
573	  - `reproduced`: the result matches the claim.
574	  - `partially_reproduced`: the effect is present but weaker, or holds only in
575	    part.
576	  - `not_reproduced`: the analysis ran and the result differs.
577	  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
578	    When the paper states a chance level or false-positive rate for a
579	    selection, compute it with your procedure. If yours is far from the
580	    paper's, the procedures differ, and the outcome is `blocked` with
581	    `methods_underspecified` even though the analysis ran.
582	
583	  The criterion decides the outcome. Where the claim's statement says more
584	  than the criterion tests (a p-value, a second condition), the notes say
585	  whether that part holds.
586	- **`deviations`**: every way the test differed from the paper's method or
587	  data. One session of four, a substituted model, a threshold the paper does
588	  not state. A method detail taken from the paper cites its passage (step
589	  1.6).
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/gramann-2021-01.yaml
```

**Agent calls Bash**

```bash
cat entries/gramann-2021/spotrot.py
```

```
<persisted-output>
Output too large (58KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/be3q7l4w0.txt

Preview (first 2KB):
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
import gzip
import io
[... 31 more lines not kept]
```

```
<persisted-output>
Output too large (54.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/betbdwnqi.txt

Preview (first 2KB):
schema_version: 3
id: gramann-2021-01
datasets:
- archive: openneuro
  id: ds004460
  version: 1.1.0
  doi: 10.18112/openneuro.ds004460.v1.1.0
  relation: primary
paper: doi:10.1038/s41598-021-97749-8
date: '2027-01-01'
entry: gramann-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gramann-2021/{README.md,entry.yaml,requirements.in}; ls -la entries/gramann-2021 data ~/.cache . 2>/dev/null; nproc; free -g; df -h .; cat transcripts/gramann-2021/author-report.md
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
| Amplitude and velocity (`fig2-`, 6 claims) | eye reproduced; neck, brain amplitudes, joyR and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
| Percentages of significant RSA fields (`supp-rsa-`, 5 claims) | eye, RSC, parietal partially reproduced; neck and occipital not reproduced |
| Spectral perturbations (`fig3-`, 11 claims) | 7 not reproduced, 4 blocked because the occipital cluster keeps too few participants for the test |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR executed | head -60; ls paper; lscpu | grep -i model; sed -n 60,700p attempts/gramann-2021-01.yaml
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bc14rt7c8.txt

Preview (first 2KB):
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Jan  1 20:26 .
drwxr-xr-x 21 runner runner 4096 Jan  1 20:26 ..
drwxr-xr-x  3 runner runner 4096 Jan  1 19:49 gramann-2021

executed/gramann-2021:
total 2988
drwxr-xr-x 3 runner runner    4096 Jan  1 19:49 .
drwxr-xr-x 3 runner runner    4096 Jan  1 20:26 ..
-rw-r--r-- 1 runner runner     456 Jan  1 19:49 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 19:17 .venv
-rw-r--r-- 1 runner runner  881734 Jan  1 19:18 behaviour.ipynb
-rw-r--r-- 1 runner runner 2150458 Jan  1 19:49 eeg.ipynb
-rw-r--r-- 1 runner runner     247 Jan  1 19:49 result.json

[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p entries/gramann-2021/spotrot.py
```

```
FM = 100.0                                       # common rate of the motion data (standard choice)
BANDS = [(4, 6.5), (7, 9.5), (10, 12.5), (13, 15.5), (16, 18.5), (19, 21.5), (22, 24.5), (25, 27.5), (28, 30.5)]
EEG_ROWS = np.r_[0:156, 159]                     # rows N29 to N31 are spare inputs with no electrode
LEGEND = {"rsc": (8, -42, 18), "parietal": (44, -63, 23), "occipital": (9, -81, 20), "eye": (4, 46, -28),
          "neck": (54, -85, -10)}                # cluster centroids, legend of Figure 1E (Talairach)
ROI = np.array([0, -45, 10.0])                   # Methods, Repetitive clustering approach
_FILES = None


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


# ---------------------------------------------------------------- files

def files():
    """{path: dict(url, size, id)} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    global _FILES
    if _FILES is None:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1100p entries/gramann-2021/spotrot.py
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bkeedh28z.txt

Preview (first 2KB):
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(one, range(0, n, step)))
    return out


def highpass(X):
    """Zero-phase Hamming FIR of order 826, pass-band edge 1 Hz (Methods, ICA; the paper prints order 827)."""
    h = sg.firwin(827, 0.5, fs=FS, pass_zero=False).astype("f4")
    for i in range(len(X)):
        X[i] = sg.oaconvolve(np.pad(X[i] - X[i].mean(), 413, mode="edge"), h, mode="valid")
    return X


def bad_channels(X, P, neck, thr=0.7, thr_neck=0.4):
    """Substitution for the manual choice of bad channels. A channel is bad when it is flat (SD below 1 uV), its
    log SD is more than 4 robust SDs from that of its group (scalp or neck), or its median correlation at
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/gramann-2021/spotrot.py",
 "offset": 455,
 "limit": 560
}
```

```
455	            nbs[i] = nb = [j for j in np.argsort(D[i]) if j != i and not bad[j]][:6]
456	            w = 1 / D[i, nb]
457	            y = np.tensordot(w / w.sum(), S[nb], 1)
458	            rel[i] = np.median((S[i] * y).sum(1) / np.sqrt((S[i] ** 2).sum(1) * (y ** 2).sum(1) + 1e-9)) - lim[i]
459	        new = [i for i in nbs if rel[i] < 0 and rel[i] <= min(rel[j] for j in nbs[i])]
460	        if not new:
461	            return bad
462	        bad[new] = True
463	
464	
465	def spline_matrix(src, dst, n=50, m=4):
466	    """Spherical spline interpolation (Perrin et al. 1989) from electrodes src to dst."""
467	    from numpy.polynomial.legendre import legval
468	    c = np.linalg.lstsq(np.c_[2 * src, np.ones(len(src))], (src ** 2).sum(1), rcond=None)[0][:3]
469	    u = lambda p: (p - c) / np.linalg.norm(p - c, axis=1, keepdims=True)
470	    co = np.r_[0, [(2 * k + 1) / (k * (k + 1)) ** m for k in range(1, n)]] / (4 * np.pi)
471	    G = legval(u(src) @ u(src).T, co) + 1e-5 * np.eye(len(src))
472	    N = len(src)
473	    A = np.block([[G, np.ones((N, 1))], [np.ones((1, N)), np.zeros((1, 1))]])
474	    return np.hstack([legval(u(dst) @ u(src).T, co), np.ones((len(dst), 1))]) @ np.linalg.pinv(A)[:, :N]
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3]); mode=sys.argv[4]
for i,c in enumerate(nb['cells']):
    if a<=i<b:
        print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')}")
        if 's' in mode: print(''.join(c['source']))
        if 'o' in mode:
            for o in c.get('outputs',[]):
                if 'text' in o: print('OUT:',''.join(o['text']))
                elif 'text/plain' in o.get('data',{}): print('OUT:',''.join(o['data']['text/plain'])[:3000])
E
cat executed/gramann-2021/.clean-run.json executed/gramann-2021/result.json; lscpu | grep Model; python $TMPDIR/show.py executed/gramann-2021/eeg.ipynb 0 15 so > $TMPDIR/e1.txt;python $TMPDIR/show.py executed/gramann-2021/eeg.ipynb 15 40 so > $TMPDIR/e2.txt;python $TMPDIR/show.py executed/gramann-2021/eeg.ipynb 40 99 so > $TMPDIR/e3.txt;python $TMPDIR/show.py executed/gramann-2021/behaviour.ipynb 0 99 so > $TMPDIR/b.txt; wc $TMPDIR/*.txt; ls $TMPDIR
```

```
{
 "entry": "gramann-2021",
 "hash": "d641759708d8775aed96613da731596ec630c48c2195b8003fa70096f4f981e0",
 "finished": 1798832979,
 "results": [
  {
   "notebook": "behaviour.ipynb",
   "ok": true,
   "seconds": 62,
   "sha256": "3edf315f530bc216a26ed800aff6a79bded44c9ead50520e1ab9ea0d96c4de0b"
  },
  {
   "notebook": "eeg.ipynb",
   "ok": true,
   "seconds": 1885,
   "sha256": "89ae0fc527b54c4d911c6950ad70312f631bde6ffdef903bb1cc2397b5796c30"
  }
 ]
}
{
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/e1.txt
```

```
=== 0 markdown 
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
| ICLabel in EEGLAB | the same network, through mne-icalabel |

All outcomes here rest on this substitution.
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,230p $TMPDIR/e2.txt
```

```
=== 15 markdown 
**Result: not reproduced.** An eye cluster with 14 participants is 7.5 units from the paper's centroid. The qualifying neck cluster is 22.3 units away, more than the 17.2 allowed; a cluster with 13 participants, one short of the rule, is 17.17 units away. With one of the four check seeds both are near enough and the claim is partially reproduced. Assumed: the substituted decomposition.
=== 16 markdown 
## The clusters used below

The later claims need a cluster for each source. Where the qualifying cluster lies more than 17.2 units from the paper's centroid it is another source, and testing a claim on, say, eye activity with it would say nothing about the claim. The rule used here, fixed before any result of Figures 2 and 3 was looked at, takes the nearest cluster with at least 10 participants in that case. It is an assumption. ICLabel then removes, from the three brain clusters, components that it gives an artefact class with more than 0.7 (Methods: classes "brain" and "other", threshold 0.7).

The permutation test of Figure 3 flips the sign of each participant's map. With n participants there are 2^n patterns, so with fewer than 8 no bin can reach p < 0.01, whatever the data. A claim of Figure 3 whose outcome depends on such a cluster cannot be tested and is marked blocked. This check was added after a first full run, which showed that the occipital cluster of the main seed keeps 6 participants.

For each of the five clustering solutions the whole chain is run, so the seeds below cover the clustering and the permutation tests together.
=== 17 code 
TOUT = np.r_[np.linspace(-.2, -.01, 8), np.linspace(0, MOFF, 100)]       # 8 baseline times, 100 warped times
CHAIN, PICK = {}, {}
for k in range(5):
    for n in NAMES:
        c = PICK[k, n] = sr.pick(SOL[k]["tab"], SOL[k]["ranked"], n)
        keep = sr.members(SOL[k]["L"], c.k, lab, n)
        CHAIN[k, n] = [(int(s), tuple(ic[keep & (sub == s)])) for s in sr.SUBJECTS if (keep & (sub == s)).any()]
  
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1014,1100p entries/gramann-2021/spotrot.py; sed -n 230,375p $TMPDIR/e2.txt
```

```
out[name] = (m, fdr_mask(p, q))
        out["p_" + name], out["minq_" + name] = p, float((r * len(r) / np.arange(1, len(r) + 1)).min())
    return out


def remask(E, q):
    """The same maps with another FDR level."""
    return {k: (v[0], fdr_mask(E["p_" + k], q)) for k, v in E.items() if k in ("physR", "joyR", "diff")}


def band(E, cond, b, win):
    """Mean dB and percent of bins significantly below and above zero in a band and a time window."""
    m, sig = E[cond]
    lo, hi = EDGES[b]
    f = (FREQS >= lo) & (FREQS <= hi)
    x, s = m[f][:, win], sig[f][:, win]
    return float(x.mean()), float((s & (x < 0)).mean() * 100), float((s & (x > 0)).mean() * 100)


def desync(b):
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,260p $TMPDIR/e3.txt
```

```
=== 40 markdown 
**Result: partially reproduced.** In RSC the band with the most significant fields in physR is 7-9.5 Hz and it is graded, as the paper says, in every seed. In parietal cortex the band is 10-12.5 Hz in the main solution but it is not graded. Theta (4-6.5 Hz), which the Discussion names for RSC, is graded with fewer significant fields. Assumed: the substituted decomposition and the cluster rule.
=== 41 markdown 
### fig2-occipital-physr-none

> without significant velocity-associated distance modulations in the occipital cortex
=== 42 code ['claim:fig2-occipital-physr-none']
for k in range(5):
    q = RSA[k, "occipital"]
    print(f"seed +{1000 * k}: significant fields in physR {q['pct']['paired']['physR']:.2f}% paired, {q['pct']['unpaired']['physR']:.2f}% unpaired (criterion below 0.5%); largest mean ranked distance {q['rdm'][:90, :90].max():.2f} (joyR {q['rdm'][90:, 90:].max():.2f})")
_ = outcomes_rsa("fig2-occipital-physr-none")
fig, axes = plt.subplots(1, 2, figsize=(7, 3.2))
for ax, o, t in zip(axes, (0, 90), ("physR", "joyR")):
    m = RSA[0, "occipital"]["masks"]["paired"][o:o + 90, o:o + 90]
    ax.imshow(np.where(m, RSA[0, "occipital"]["rdm"][o:o + 90, o:o + 90], np.nan), origin="lower", vmin=0, vmax=1)
    ax.set(title=f"occipital, {t}: {m[np.triu_indices(90, 1)].mean() * 100:.1f}% of fields", xticks=range(0, 90, 10), yticks=range(0, 90, 10))
    ax.set_xticklabels([b.split("-")[0] for b in BL], fontsize=7)
    ax.set_yticklabels([b.split("-")[0] for b in BL], fontsize=7)
    ax.set_xlabel("band start (Hz), velocity bins within")
plt.suptitle("Fields above the noise estimate (test II), colour: ranked distance", fontsize=10)
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 260,500p $TMPDIR/e3.txt
```

```
rsc: participants by seed [13, 15, 15, 12, 14]; smallest p the test can reach [0.0005, 0.0005, 0.0005, 0.0005, 0.0005]
outcome by the criterion, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
outcome by variant, main seed: {'pre200': 'not_reproduced', 'shift': 'not_reproduced', 'base_ersp': 'not_reproduced', 'avg_bp': 'not_reproduced', 'boot': 'not_reproduced', 'alpha_b': 'not_reproduced', 'fdr05': 'partially_reproduced'}

OUT: <Figure size 1280x290 with 6 Axes>
=== 63 markdown 
**Result: not reproduced.** Power from 8 to 30 Hz is 0.99 dB higher in physR than in joyR, and the difference is negligible in theta and small above 30 Hz. The alpha and beta part goes the paper's way, but no bin passes FDR 0.01 in any seed or variant (smallest corrected p 0.023 in the main seed). At FDR 0.05, 23% of the bins from 8 to 30 Hz are significant, which would make the claim partially reproduced. Assumed: the substituted decomposition.
=== 64 markdown 
### fig3-parietal-occipital-difference

> Pronounced differences in time-warped ERSPs between joystick and physical rotation conditions were also visible for all brain clusters
=== 65 code ['claim:fig3-parietal-occipital-difference']
c = "fig3-parietal-occipital-difference"
bands(c, "diff", ["theta", "alphabeta", "gamma"])
_ = outcomes_ersp(c)
ersp_plot(c, ["diff"])
OUT: parietal diff, smallest FDR-corrected p of any bin, by seed: [0.0939, 0.0141, 0.0255, 0.0877, 0.0367]
   4-7 Hz, outward rotation: -0.78 (0/0); -1.21 (0/0); -1.16 (0/0); -0.69 (0/0); -0.81 (0/0)  | variants pre200 -0.75 (0/0); shift -0.68 (0/0); base_ersp -0.74 (0/0); avg_bp -0.73 (0/0); boot -0.78 (0/0); fdr05 -0.78 (0/0)
   8-30 Hz, outward rotation: -1.02 (0/0); -1.19 (0/0); -1.49 (0/0); -0.93 (0/0); -1.09 (0/0)  | variants pre200 -0.96 (0/0); shift -1.25 (0/0); base_ersp -1.03 (0/0); avg_bp -0.99 (0/0); boot -1.02 (0/0); fdr05 -1.02 (0/0)
   30-60 Hz, outward rotation: -0.16 (0/0); -0.13 (0/0
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la paper; python - <<'E'
s=open('claims/gramann-2021.yaml').read()
i=s.find('\nclaims:')
print(s[:i][:24000])
E
```

```
Fri Jan  1 20:27:26 UTC 2027
total 1440
drwxr-xr-x  2 runner runner    4096 Jan  1 20:26 .
drwxr-xr-x 21 runner runner    4096 Jan  1 20:27 ..
-rw-r--r--  1 runner runner 1403753 Jan  1 20:26 10.1038-s41598-021-97749-8.supp-41598_2021_97749_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner   60965 Jan  1 20:26 10.1038-s41598-021-97749-8.txt
# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
[... 131 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/gramann-2021/spotrot.py",
 "offset": 1100
}
```

```
1100	    return d, m(d.on), m(d.off)
1101	
1102	
1103	def _eeg_job(a):
1104	    fd = os.open(os.devnull, os.O_WRONLY)        # onnxruntime prints a hardware notice from C++; errors still
1105	    os.dup2(fd, 2)                               # reach the notebook as exceptions through the pool
1106	    r = eeg_subject(a)
1107	    del r["E"]
1108	    return r
1109	
1110	
1111	def all_subjects(d, H, mon, moff, pool):
1112	    """eeg_subject for everyone. Long and short recordings alternate, to keep the memory of four workers low."""
1113	    todo = sorted(SUBJECTS, key=lambda s: -sum(eeg_len(s, c) for c in CONDS))
1114	    h = len(todo) // 2
1115	    todo = [x for p in zip(todo[:h], todo[::-1][:h]) for x in p] + todo[h:len(todo) - h]
1116	    for r in pool.imap_unordered(_eeg_job, [(s, d[d.s == s], H, mon, moff, (0.7, 0.4)) for s in todo]):
1117	        r["tal"] = mni2tal(r["pos"])
1118	        STORE[r["s"]] = r
1119	    return [STORE[s] for s in SUBJECTS]
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/b.txt | head -420
```

```
=== 0 markdown 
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
=== 1 code 
import json
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,995p $TMPDIR/b.txt
```

```
<persisted-output>
Output too large (43.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bznofpouw.txt

Preview (first 2KB):
wrapped, 200 ms, abs 3 SD          F(1.26,22.71) = 26.10, p = 1.3e-05, partial eta2 = 0.59
wrapped, 200 ms, signed 3 SD       F(1.23,22.21) = 26.07, p = 1.6e-05, partial eta2 = 0.59
unwrapped, start, abs 3 SD         F(1.22,22.01) = 21.83, p = 5.2e-05, partial eta2 = 0.55
unwrapped, start, signed 3 SD      F(1.21,21.79) = 22.21, p = 5e-05, partial eta2 = 0.55
unwrapped, 200 ms, abs 3 SD        F(1.22,21.91) = 21.59, p = 5.8e-05, partial eta2 = 0.55
unwrapped, 200 ms, signed 3 SD     F(1.21,21.72) = 22.14, p = 5.3e-05, partial eta2 = 0.55
paper: F(1.28,23.11) = 26.59, p < 0.001, partial eta2 = 0.60

OUT: <Figure size 420x320 with 1 Axes>
=== 26 markdown 
**Result: reproduced.** The main effect of eccentricity is significant in every reading and the error is largest at 135 degrees.
=== 27 markdown 
### fig1d-interaction

> as well as a significant interaction between both factors
=== 28 code ['claim:fig1d-interaction']
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "flip-110" $TMPDIR/b.txt; awk '/flip-110/{c++} c>=2' $TMPDIR/b.txt | head -230
```

```
15:| `supp-relative-eccentricity`, `supp-relative-direction`, `supp-relative-interactions`, `supp-relative-joyr-larger`, `supp-relative-flip-110` | here |
743:### supp-relative-flip-110
746:=== 54 code ['claim:supp-relative-flip-110']
979:| `supp-relative-flip-110` | partially reproduced |
### supp-relative-flip-110

> visual inspection of the relative heading errors in decimal steps revealed for both conditions and rotation directions a flip from "overshoot" to "undershoot" errors at about 110°
=== 54 code ['claim:supp-relative-flip-110']
CEN = np.arange(25, 146, 10)


def decades(wrapped, fill, rule):
    e = -np.where(B.dir == "clock", 1, -1) * (B.yaw3 - B.yaw0)
    d = B.assign(e=sr.wrap(e) if wrapped else e)
    d = d if fill else d[~d.ang.isin([67, 112])]
    x = d.e.abs() if rule == "abs" else d.e
    g = x.groupby([d.s, d.c])
    v = x - g.transform("mean")
    d = d[(v if rule == "abs" else v.abs()) <= 3 * g.transform("std")]
    d = d.assign(k=CEN[np.clip(((d.ang - 20) // 10).astype(int), 0, 12)])
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/gramann-2021.yaml'))
for c in d['claims']:
    if c['id'].startswith(('fig1e','fig2','fig3','supp-rsa','supp-relative-flip','supp-velocity')):
        print('##',c['id'],'|',c.get('statement'),'\n  CRIT:',c.get('criterion'),'\n  dep',c.get('depends_on'))
E
ls questions/gramann* ; ls questions | head -5
```

```
## supp-relative-flip-110 | In both conditions and directions the signed error changes from overshoot to undershoot at an eccentricity of about 110 degrees. 
  CRIT: Signed error as M2, in the 10 degree categories of Supplement Figure 2 (25 to 145 degrees, each +/- 5). The paper judged by eye. The sign change is taken where the line between category values crosses zero, last crossing from positive to negative. Open is the group value, (a) the median over participants, as the boxplots draw, or (b) the mean. Filler trials are excluded by the text and are needed for categories 65 and 115 to be full, so show both. Reproduced when, under one reading, the crossing is within tolerance in all four combinations of condition and direction; partially reproduced for two or three. 
  dep None
## fig1e-rsc-cluster | Source clustering gives a cluster in or near the retrosplenial complex (Talairach 8, -42, 18, BA30), with components from 15 of 19 participants. 
  CRIT: Judged on the expected values. Cluster as M4. The centroid is compared with the one in the legend of Figure 1E. It should lie within 17.2 units of it, the square root of the RSC spread of 296 (the average squared distance of a component from its centroid), the only measure of spread the paper gives; 10% of a coordinate near zero means nothing. The spread is open, (a) about the cluster centroid, as the Methods define it and BP computes it, or (b) about the ROI, as the sentence quoted goes on to say. Reproduced when, under one reading of the spread, the five values are within tolerance and the centroid is as close as stated. Partially reproduced when the centroid is and at least 14 participants (70%) contribute. Under reading (b) of M4 the outcome rests on that substitution. 
  dep None
## fig1e-parietal-occipital-clusters | The same solution holds a right inferior parietal cluster (Talairach 44, -63, 23, BA39; 20 components of 14 participants) and an occipital cluster (9, -81, 20, BA18; 22 components of 15 participant
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "iclabel\|decade\|Repetitive\|reject\|permutation\|Mahalanobis\|threshold" paper/*.txt | cut -c1-1800; pip list 2>/dev/null | grep -i pdf; which pdftotext uv python3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/BeMoBIL/bemobil-pipeline
curl -s "https://api.github.com/repos/BeMoBIL/bemobil-pipeline/git/trees/4161fd5f?recursive=1" | grep -o '"path": "[^"]*"' | grep -i "label\|reject\|epoch\|cluster\|motion" | head -60
curl -s "https://api.github.com/repos/BeMoBIL/bemobil-pipeline/git/trees/4161fd5f?recursive=1" | head -5
cd - >/dev/null
uv run --with pypdf python - <<'E'
import pypdf,os
r=pypdf.PdfReader([f'paper/{x}' for x in os.listdir('paper') if x.endswith('pdf')][0])
t='\n'.join(f'[p{i}] '+p.extract_text() for i,p in enumerate(r.pages))
open(os.environ['TMPDIR']+'/supp.txt','w').write(t); print(len(t))
E
grep -n -i "Methods III" -A45 $TMPDIR/supp.txt | head -150; grep -n -i "decimal\|Figure 2\|\b25\b" $TMPDIR/supp.txt | head -20
ls -la executed/gramann-2021/.venv/bin/python*; cat tools/entry.py | grep -n "OPENBLAS\|environ\|uv " | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://raw.githubusercontent.com/BeMoBIL/bemobil-pipeline/4161fd5fb8a72e9bae98c4c6e591457d2287ca75/AMICA_processing/bemobil_clean_with_iclabel.m | sed -n 1,140p; curl -s https://raw.githubusercontent.com/BeMoBIL/bemobil-pipeline/4161fd5fb8a72e9bae98c4c6e591457d2287ca75/misc/bemobil_reject_epochs.m | grep -v "^ *%" | head -150
sed -n 240,300p supp.txt; sed -n 365,400p supp.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/getfig.py <<'E'
import pypdf,os,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(r.pages):
    for im in p.images:
        if i>=9: 
            f=f"{os.environ['TMPDIR']}/p{i}_{im.name}"; open(f,'wb').write(im.data); print(f,len(im.data))
E
uv run --with pypdf --with pillow python $TMPDIR/getfig.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The authors' own toolbox settles the ICLabel question: a component is kept when its summed brain and other score exceeds 0.7. Next I'm checking Supplement Figure 2 for the decade bins.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p15_Image65.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p16_Image68.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "attempts/gramann-2021-01.yaml",
 "offset": 41,
 "limit": 420
}
```

```
41	  notes: Mean absolute error 8.87 degrees in physR and 18.90 in joyR, smaller in physR in all 19 participants.
42	    F(1,18) = 30.41, p = 3.1e-05, partial eta squared 0.63 (paper 33.78, 0.65). Over the eight readings
43	    F is 25.9 to 32.5.
44	  deviations:
45	  - Every reading of M2 was run (start yaw at the button press or over 200 ms, outliers on absolute or
46	    signed errors), with errors wrapped and unwrapped.
47	- claim: fig1d-eccentricity-effect
48	  outcome: reproduced
49	  notebook: behaviour.ipynb
50	  output: claim:fig1d-eccentricity-effect
51	  notes: Means over both conditions 10.52, 13.49 and 17.63 degrees at 45, 90 and 135. F(1.27,22.89) =
52	    26.43, p = 1.1e-05, partial eta squared 0.59 (paper F(1.28,23.11) = 26.59, 0.6). Over the eight readings
53	    F is 21.6 to 26.4.
54	  deviations:
55	  - Every reading of M2 was run (start yaw at the button press or over 200 ms, outliers on absolute or
56	    signed errors), with errors wrapped and unwrapped.
57	- claim: fig1d-interaction
58	  outcome: reproduced
59	  notebook: behaviour.ipynb
60	  output: claim:fig1d-interaction
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/gramann-2021-01.yaml",
 "offset": 461
}
```

```
461	  assumed: true
462	- claim: fig2-occipital-physr-none
463	  outcome: not_reproduced
464	  notebook: eeg.ipynb
465	  output: claim:fig2-occipital-physr-none
466	  notes: 2.75% of fields in physR are significant (unpaired 4.57%), above 0.5%. By seed 2.75, 0.22, 0.75,
467	    2.37 and 0.27%, so +1000 and +4000 give reproduced. Largest mean ranked distance 0.85. The cluster
468	    of the claim's seed keeps 6 participants.
469	  deviations:
470	  - Source decomposition substituted (M4, reading b). The dataset holds raw EEG only, so channels (Methods,
471	    ICA, by hand) and segments were rejected by automatic rules, AMICA was replaced by extended infomax
472	    on 250 Hz data, and dipoles used DIPFIT's head model with one dipole per component. Assumed to stand
473	    for the authors' decomposition because the steps, their order and the clustering follow the Methods.
474	  - Assumed cluster rule. Where the cluster with at least 14 participants nearest to the paper's centroid
475	    is more than 17.2 units away, the nearest with at least 10 participants is analysed, since the other
476	    is a different source. The paper does not say how clusters other than RSC were picked.
477	  - Assumed reading of "brain" and "other", threshold 0.7 (Methods, Cluster cleaning with IClabel). Components
478	    that ICLabel gives an artefact class with more than 0.7 are left out of the brain clusters.
479	  - The four check seeds use 1,000 clusterings each and the claim's seed 10,000, for run time. They cover
480	    the clustering and the permutation tests together.
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -l "^verifications" attempts/*.yaml | tail -3; f=$(grep -l "^verifications" attempts/*.yaml | tail -1); grep -n "^verifications" -A60 $f | head -90; cat questions/README.md | head -60; grep -n "verifications" -A60 schemas/*attempt*.json | head -120
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/zhu-2026-01.yaml
attempts/zhuang-2025-01.yaml
attempts/zynudheen-2026-01.yaml
375:verifications:
376-- date: '2026-12-12'
377-  kind: agent
378-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
379-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
380-    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
381-    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
382-    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
383-    transcripts/zynudheen-2026/verifier-1-report.md.
384-  results:
385-  - claim: methods-units-bees
386-    agrees: true
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; V=$OLDPWD/executed/gramann-2021/.venv/bin/python
NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" $V -W always -c "
import numpy as np,scipy,numba,onnxruntime,mne
print(np.__version__,scipy.__version__,numba.__version__,onnxruntime.__version__,mne.__version__)
np.show_config()
from numpy._core._multiarray_umath import __cpu_features__ as f, __cpu_dispatch__ as d, __cpu_baseline__ as b
print(d,b,[k for k in f if f[k]])
" 2>&1 | tail -60
OPENBLAS_CORETYPE=Haswell OPENBLAS_L2_SIZE=2048 NUMBA_CPU_NAME=haswell $V -c "
import numpy as np, scipy.linalg, threadpoolctl; print(threadpoolctl.threadpool_info())
import numba; print(numba.config.CPU_NAME)"
grep -rhoE "NPY_DISABLE_CPU_FEATURES[^)]*" $OLDPWD/entries/*/*.py | sort | uniq -c | head; grep -rhoE "NUMBA_CPU_NAME[^)]*" $OLDPWD/entries/*/*.py | sort | uniq -c | head
```

```
"linker": "ld.bfd",
      "version": "14.2.1",
      "commands": "c++"
    }
  },
  "Machine Information": {
    "host": {
      "cpu": "x86_64",
      "family": "x86_64",
      "endian": "little",
      "system": "linux"
    },
    "build": {
      "cpu": "x86_64",
      "family": "x86_64",
      "endian": "little",
      "system": "linux"
    }
  },
  "Build Dependencies": {
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
p='entries/gramann-2021/spotrot.py'
s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R('''os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
''','''os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
# The clusters change with rounding, so every machine takes the same code path (AVX2, no AVX-512).
for _k, _v in (("OPENBLAS_CORETYPE", "Haswell"), ("NPY_DISABLE_CPU_FEATURES", "X86_V4 AVX512_ICL AVX512_SPR"),
               ("NUMBA_CPU_NAME", "haswell"), ("NUMBA_CPU_FEATURES", "+avx2,+fma,+bmi,+bmi2")):
    os.environ.setdefault(_k, _v)
''')
R('''from scipy.optimize import least_squares, minimize
''','''from scipy.ndimage import label
from scipy.optimize import least_squares, linear_sum_assignment, minimize
''')
# dipole fit: lead matrix and residual variance
R('''    W, _ = project(E, H["skin"], H["tris"])
    S = W @ H["sol"][:len(H["skin"])] * H["mult"][None]
    S = S - S.mean(0)
    M = A - A.mean(0)''','''    S = electrode_matrix(E, H)
    M = A - A.mean(0)''')
R('''def fit_dipoles(A, E, H):''','''def electrode_matrix(E, H):
    """Average-referenced map from the potentials of the boundary elements to the electrodes."""
    W, _ = project(E, H["skin"], H["tris"])
    S = W @ H["sol"][:len(H["skin"])] * H["mult"][None]
    return S - S.mean(0)


def fit_dipoles(A, E, H):''')
R('''do; a soft bound keeps it near the head. Returns MNI positions (mm) and residual variances."""''','''do; a soft bound keeps it near the head. The bound's penalty steers the search only and is not part of the
    residual variance returned. Returns MNI positions (mm), residual variances and the share of fits it touched."""''')
R('''    ex, pos, rv = np.concatenate(ex), [], []
    for j in range(M.shape[1]):
        def cost(r):
            q = np.linalg.qr(lead_field(S, H, r)[0])[0]
            pen = max(0, np.linalg.norm((r - [0, -15, 0]) / [110, 130, 110]) - 1) * 10
            return 1 - ((q.T @ M[:, j]) ** 2).sum() + pen
''','''    ex, pos, rv, hit = np.concatenate(ex), [], [], []
    pen = lambda r: max(0, np.linalg.norm((r - [0, -15, 0]) / [110, 130, 110]) - 1) * 10
    for j in range(M.shape[1]):
        def resid(r):
            q = np.linalg.qr(lead_field(S, H, r)[0])[0]
            return 1 - ((q.T @ M[:, j]) ** 2).sum()

        def cost(r):
            return resid(r) + pen(r)
''')
R('''        pos.append(o.x)
        rv.append(o.fun)
    return np.array(pos), np.array(rv)
''','''        pos.append(o.x)
        rv.append(resid(o.x))
        hit.append(pen(o.x) > 0)
    return np.array(pos), np.array(rv), float(np.mean(hit))


def dipole_recovery(s, H, n=40, noise=0.1, rng_seed=0):
    """Check of fit_dipoles: n dipoles at random places inside the brain with random moments, seen by the electrodes
    of participant s with noise (share of the map's variance), are fitted again. Returns the location errors in mm
    and the residual variances. The same head model makes and fits the maps, so it tests the search and the
    electrode handling, not the model."""
    rng = np.random.default_rng(rng_seed)
    _, P, neck = electrodes(s)
    E, _ = coregister(P, neck, H)
    g = H["grid"]
    r = g[rng.choice(len(g), n, replace=False)] + rng.uniform(-4, 4, (n, 3))
    m = rng.normal(size=(n, 3))
    A = np.einsum("nec,nc->en", lead_field(electrode_matrix(E, H), H, r), m)
    A /= A.std(0)
    A += rng.normal(size=A.shape) * np.sqrt(noise / (1 - noise))
    pos, rv, _ = fit_dipoles(A, E, H)
    return np.linalg.norm(pos - r, axis=1), rv


def _recovery_job(a):
    return dipole_recovery(*a)
''')
R('''    pos, rv = fit_dipoles(A, E, H)
''','''    pos, rv, hit = fit_dipoles(A, E, H)
''')
R('''d = T[(T.c == c) & np.isfinite(T["on"]) & np.isfinite(T["off"])].iloc[::2]   # every second trial''','''d = T[(T.c == c) & np.isfinite(T["on"]) & np.isfinite(T["off"])].iloc[::2]   # every second trial, for time''')
R('''frames=len(idx), it1=it1''','''frames=len(idx), outside=hit, it1=it1''')
# epoch ranking
i=s.index('def epoch_sets('); j=s.index('def cluster_ersp(')
s=s[:i]+'''def epoch_sets(d, pre="r500", avg=None, sd=None):
    """Masks of the baseline and ERSP epochs of one condition. avg: |component activity| averaged over the epoch's
    time, trials x components of the cluster. The worst 10% go by the ranks of the Mahalanobis distance (weight
    3), the SD across components (1) and the mean (1), as Supplement, Methods III says. A participant with one
    component has no SD across components; the other two measures then decide. sd: another SD measure (a variant)."""
    moved = (d[pre] > 5) | (d["rmov"] > 5)
    base = (~moved & np.isfinite(d.on)).values
    ok = (~moved & ~d.first_off & np.isfinite(d.on) & np.isfinite(d.off)).values.copy()
    if avg is not None and ok.sum() > 10:
        i = np.flatnonzero(ok)
        x = avg[i]
        z = x - x.mean(0)
        maha = np.einsum("ij,jk,ik->i", z, np.linalg.pinv(np.atleast_2d(np.cov(x.T))), z)
        rank = 3 * ss.rankdata(maha) + ss.rankdata(x.std(1) if sd is None else sd[i]) + ss.rankdata(x.mean(1))
        ok[i[np.argsort(rank, kind="stable")[len(i) - int(round(0.1 * len(i))):]]] = False
    return base, ok


'''+s[j:]
i=s.index("        # the epoch's |activity|: mean over time"); j=s.index("        S = {sh: [spectrograms(x, d.t0.values, on, off, tout, mon, moff, NF, sh)")
s=s[:i]+'''        n = int(13 * FS)
        av, bins = [], []                       # |activity|: mean over the epoch per component, and in 1 s bins
        for o in d.t0:
            i = max(0, int((o - 1) * FS))
            x = np.abs(seg[:, i:i + n])
            x = np.pad(x, ((0, 0), (0, n - x.shape[1])))
            av.append(x.mean(1))
            bins.append(x.mean(0).reshape(13, -1).mean(1))
        av, bins = np.array(av), np.array(bins)
'''+s[j:]
R('''            base, ok = epoch_sets(d, v.get("pre", "r500"), av)
''','''            base, ok = epoch_sets(d, v.get("pre", "r500"), bins if v.get("rank") == "time" else av)
''')
s=s.replace(''', sd=None):
    """Masks of the baseline''','''):
    """Masks of the baseline''').replace('''The worst 10% go by''','''The worst 10% go by''').replace(''' sd: another SD measure (a variant)."""''','''"""''').replace('''ss.rankdata(x.std(1) if sd is None else sd[i])''','''ss.rankdata(x.std(1))''')
R('''dict(name="base_ersp", base="ersp"), dict(name="avg_bp", avg="bp")]   # the open points of M5''','''dict(name="base_ersp", base="ersp"), dict(name="avg_bp", avg="bp"),       # the open points of M5
            dict(name="rank_time", rank="time")]   # ranking over 1 s bins of the mean over components''')
# pick
i=s.index("def pick(tab, ranked, name):"); j=s.index("def _group_job(a):")
s=s[:i]+'''def pick_all(tab, ranked, strict=False):
    """The clusters used downstream, {name: row}. RSC: the cluster the ranking scored. The other four are assigned
    together, each to a cluster of its own, since the paper's are five different clusters. A cluster with 14 or
    more participants (M4) within 17.2 units of the legend's centroid comes first. Assumption: where there is none,
    the nearest cluster with at least 10 participants is analysed in its place. strict=True keeps the rule of 14
    participants whatever the distance, and lets two names share a cluster, as the fig1e claims are judged."""
    out = {"rsc": nearest(tab, "rsc").query("k == @ranked").iloc[0]}
    names = [n for n in LEGEND if n != "rsc"]
    if strict:
        return out | {n: nearest(tab, n).query("n_sub >= 14").iloc[0] for n in names}
    t = tab[(tab.n_sub >= 10) & (tab.k != ranked)].reset_index(drop=True)
    D = np.array([np.linalg.norm(t[["x", "y", "z"]] - np.array(LEGEND[n]), axis=1) for n in names])
    i, j = linear_sum_assignment(D + 1000 * ~((t.n_sub.values >= 14) & (D <= MAX_DIST)))
    return out | {names[a]: nearest(t.iloc[[b]], names[a]).iloc[0] for a, b in zip(i, j)}


def members(L, k, lab, name, rule="sum"):
    """Components of a cluster after ICLabel cleaning. The Methods keep the classes "brain" and "other" with a
    threshold of 0.7. rule "sum", the main one, is the authors' toolbox (BP, bemobil_clean_with_iclabel.m): kept
    when the summed score of the two classes is above 0.7. Variants: "either", one of the two is above 0.7;
    "artefact", dropped only when one artefact class is above 0.7. The eye and neck clusters are artefacts
    themselves and are not cleaned (assumption: the Methods count them after the cleaning, with 14 and 16
    participants, which this rule would empty)."""
    i = L == k
    if name not in ("rsc", "parietal", "occipital"):
        return i
    return i & {"sum": lab[:, 0] + lab[:, 6] > 0.7, "either": lab[:, [0, 6]].max(1) > 0.7,
                "artefact": ~(lab[:, 1:6].max(1) > 0.7)}[rule]


'''+s[j:]
# tests
R('''# ---------------------------------------------------------------- velocity binning and RSA (M6)
''','''def cluster_mask(D, rng, alpha=0.01, n=2000):
    """Not the paper's test; shown beside it because FDR needs many bins at the smallest p when participants are
    few. Cluster-based permutation test (Maris and Oostenveld 2007): neighbouring bins with an uncorrected
    two-sided p < 0.05 and the same sign, mass = summed |t|, against the largest mass under sign flips."""
    N = len(D)
    X = D.reshape(N, -1).astype("f8")
    q = (X * X).mean(0)
    t = lambda w: (lambda m: m / np.sqrt(np.maximum(q - m * m, 1e-12) / (N - 1)))(w @ X).reshape(D.shape[1:])
    thr = ss.t.ppf(0.975, N - 1)

    def masses(T):
        out = []
        for sgn in (1, -1):
            L, k = label(sgn * T > thr)
            out.append((L, np.bincount(L.ravel(), np.abs(T).ravel(), k + 1)[1:]))
        return out
    obs = masses(t(np.full(N, 1 / N)))
    null = np.array([max([m.max() for _, m in masses(t(rng.choice([-1.0, 1.0], N) / N)) if len(m)], default=0.0)
                     for _ in range(n)])
    M = np.zeros(D.shape[1:], bool)
    for L, m in obs:
        p = np.array([(1 + (null >= x).sum()) / (n + 1) for x in m])
        M |= np.isin(L, 1 + np.flatnonzero(p < alpha))
    return M


# ---------------------------------------------------------------- velocity binning and RSA (M6)
''')
R('''def ersp_maps(P, claim, k=0, boot=False, bp_avg=False, q=0.01):''','''def ersp_maps(P, claim, k=0, boot=False, bp_avg=False, q=0.01, n=2000, clust=False):''')
R('''        p = perm_p(D, rng, boot=boot)                                  # diff is joyR minus physR, as in Figure 3
''','''        p = perm_p(D, rng, n, boot)                                    # diff is joyR minus physR, as in Figure 3
''')
R('''float((r * len(r) / np.arange(1, len(r) + 1)).min())
    return out
''','''float((r * len(r) / np.arange(1, len(r) + 1)).min())
        if clust:                                                      # own generator: the tests above stay as they are
            out["clust_" + name] = (m, cluster_mask(D, np.random.default_rng(seed(claim, k + 1))))
    return out
''')
R('''    key, P, claim, k, boot, bp_avg = a
    return key, ersp_maps(P, claim, k, boot, bp_avg)
''','''    key, P, claim, k, kw = a
    return key, ersp_maps(P, claim, k, **kw)
''')
R('''    s, comps, full, d, mot, mon, moff, tout = a
    r = STORE[s]
    e = cluster_ersp((r, list(comps), d, mon, moff, tout, VARIANTS if full else VARIANTS[:1]))
''','''    s, comps, variants, d, mot, mon, moff, tout = a
    r = STORE[s]
    e = cluster_ersp((r, list(comps), d, mon, moff, tout, variants))
''')
R('''    key, W, claim, k = a
    return key, rsa(W, claim, k)
''','''    key, W, claim, k = a
    return key, rsa(W, claim, k)


def _null_job(a):
    """RSA of a cluster with the velocity bins shuffled within each participant, condition and band: what the
    grading rule of M6 finds when amplitude does not depend on velocity. Fewer draws than the claims use."""
    key, W, claim, k = a
    rng = np.random.default_rng(seed(claim, k))
    return key, rsa(rng.permuted(W, axis=-1), claim, k + 1, nperm=1000, nshuf=100)
''')
open(p,'w').write(s)
E
python $TMPDIR/edit1.py; grep -n "pick(\|members(" entries/gramann-2021/*.py; grep -n "def qualifying" -A4 $TMPDIR/e1.txt; date -u
```

```
1210:def members(L, k, lab, name, rule="sum"):
122:def qualifying(k, n):
123-    """The cluster each fig1e claim is judged on."""
124-    t = sr.nearest(SOL[k]["tab"], n)
125-    return t[t.k == SOL[k]["ranked"]].iloc[0] if n == "rsc" else t[t.n_sub >= 14].iloc[0]
126-
Fri Jan  1 20:29:25 UTC 2027
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/common.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,'entries/gramann-2021')
sys.dont_write_bytecode=True
from multiprocessing import get_context
import spotrot as sr, numpy as np, pandas as pd
fork=get_context("fork"); T0=time.time(); D=os.environ['TMPDIR']+'/dev/'
E
cat > $TMPDIR/dev/t1.py <<'E'
from common import *
with fork.Pool(4) as p: got=p.map(sr.behaviour, sr.SUBJECTS, chunksize=1)
pickle.dump(got,open(D+'got.pkl','wb')); B=pd.concat([g[0] for g in got],ignore_index=True)
TR,MON,MOFF=sr.eeg_trials(B); print(MON,MOFF,time.time()-T0)
H=sr.head_model(); t=time.time()
e,rv=sr.dipole_recovery(3,H,n=40); print('rec',np.median(e),np.percentile(e,90),e.max(),rv.mean(),time.time()-t)
e,rv=sr.dipole_recovery(18,H,n=40,noise=.25); print('rec',np.median(e),np.percentile(e,90),e.max(),rv.mean(),time.time()-t)
t=time.time(); r=sr.eeg_subject((9,TR[TR.s==9],H,MON,MOFF,(.7,.4))); print(r['log'],time.time()-t)
E
V=$PWD/executed/gramann-2021/.venv/bin/python; cd $TMPDIR/dev && $V t1.py 2>&1 | grep -v Warn; cd - >/dev/null; date -u
```

```
[0;93m2027-01-01 20:33:51.251500799 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
0.8485083075088626 4.712377064415997 18.288907527923584
rec 4.752600198830432 14.462568006173253 29.752860691165516 0.09390929863567103 3.5940358638763428
rec 9.708890965549767 29.4738600678249 50.29612787789729 0.23355149205181017 6.775195121765137
{'s': 9, 'bad': 7, 'bad_body': 5, 'bad_joy': 7, 'rank': 149, 'frames': 426500, 'outside': 0.014285714285714285, 'it1': 46, 'it2': 39, 'grad': 0.0029763724538394154, 'coreg_mm': 3.027591964947973, 'rv_median': 0.325833325569822, 'brain70': 3, 't_read': 28.9, 't_ica': 175.2, 't_dip': 7.0, 't_ersp': 11.9} 223.2609715461731
Fri Jan  1 20:33:57 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t2.py <<'E'
from common import *
got=pickle.load(open(D+'got.pkl','rb')); B=pd.concat([g[0] for g in got],ignore_index=True)
TR,MON,MOFF=sr.eeg_trials(B); H=sr.head_model()
with fork.Pool(4,maxtasksperchild=1) as p: RL=sr.all_subjects(TR,H,MON,MOFF,p)
pickle.dump(RL,open(D+'RL.pkl','wb'),protocol=4)
print(pd.DataFrame([r['log'] for r in RL]).round(4).to_string()); print(time.time()-T0)
E
cd $TMPDIR/dev && $OLDPWD/executed/gramann-2021/.venv/bin/python t2.py 2>&1 | grep -v Warn; cd - >/dev/null; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nbedit.py <<'E'
import json
class NB:
    def __init__(s,p): s.p=p; s.nb=json.load(open(p)); s.c=s.nb['cells']
    def find(s,t): 
        r=[i for i,c in enumerate(s.c) if t in ''.join(c['source'])]; assert len(r)==1,(t[:60],r); return r[0]
    def tag(s,t):
        r=[i for i,c in enumerate(s.c) if t in c['metadata'].get('tags',[])]; return r
    def src(s,i): return ''.join(s.c[i]['source'])
    def set(s,i,t): s.c[i]['source']=t.splitlines(True)
    def rep(s,i,a,b):
        t=s.src(i); assert t.count(a)==1,(t.count(a),a[:80]); s.set(i,t.replace(a,b))
    def ins(s,i,kind,t,tags=None,id=None):
        c=dict(cell_type=kind,metadata={'tags':tags} if tags else {},source=t.splitlines(True))
        if kind=='code': c.update(execution_count=None,outputs=[])
        if 'id' in s.c[0]: c['id']=id or f"rev1-{i}-{abs(hash(t))%10**6}"
        s.c.insert(i,c)
    def save(s): open(s.p,'w').write(json.dumps(s.nb,indent=1,ensure_ascii=False)+'\n')
E
cat > $TMPDIR/dev/edb.py <<'E'
from nbedit import NB
n=NB('entries/gramann-2021/behaviour.ipynb')
i=n.tag('sanity')[0]
n.rep(i,'''eeg = {p: v for p''','''turn = pd.Series([np.interp(b, *MOT[s][c][:2]) - np.interp(a, *MOT[s][c][:2]) for s, c, a, b in zip(B.s, B.c, B.t0, B.t2)])
print("signed turn of the outward rotation (yaw at its end minus yaw at its start), by direction of the sphere:")
for (c, d), x in turn.groupby([B.c, B.dir]):
    print(f"   {NAME[c]}, {'clockwise' if d == 'clock' else 'anti-clockwise'}: median {x.median():+.1f} degrees, positive in {(x > 0).mean() * 100:.1f}% of {len(x)} trials")
eeg = {p: v for p''')
i=n.find("Each of the 19 analysed participants has 140 test trials")
n.rep(i,"participants turn about as far as the sphere moved.","participants turn about as far as the sphere moved. Yaw rises in clockwise and falls in anti-clockwise trials, which is the direction that the signed heading error below relies on.")
i=n.tag('claim:supp-relative-flip-110')[0]
t=n.src(i)
a=t.index("def decades"); b=t.index("def crossing")
t=t[:a]+'''def decades(wrapped, fill, rule, right=True):
    """Signed error per 10 degree category. right=True: a category holds its upper edge, (20, 30] and so on."""
    e = -np.where(B.dir == "clock", 1, -1) * (B.yaw3 - B.yaw0)
    d = B.assign(e=sr.wrap(e) if wrapped else e)
    d = d if fill else d[~d.ang.isin([67, 112])]
    x = d.e.abs() if rule == "abs" else d.e
    g = x.groupby([d.s, d.c])
    v = x - g.transform("mean")
    d = d[(v if rule == "abs" else v.abs()) <= 3 * g.transform("std")]
    k = np.ceil((d.ang - 20) / 10) - 1 if right else np.floor((d.ang - 20) / 10)
    d = d.assign(k=CEN[np.clip(k.astype(int), 0, 12)])
    return d.groupby(["c", "dir", "k", "s"]).e.mean().unstack()


'''+t[b:]
a=t.index("for w in (True, False):"); b=t.index("fig, axes")
t=t[:a]+'''ang = np.sort(B.ang.unique())
for right in (True, False):
    print(f"\\ncategories that hold their {'upper edge, as the 25 degree category of Supplement Figure 2 needs (main)' if right else 'lower edge (variant; no trial falls at 25 degrees)'}")
    k = np.clip((np.ceil((ang - 20) / 10) - 1 if right else np.floor((ang - 20) / 10)).astype(int), 0, 12)
    print("   angles per category:", {int(CEN[j]): [int(x) for x in ang[k == j]] for j in range(13)})
    for w in (True, False):
        for fill in (False, True):
            for rule in ("abs", "signed"):
                g = decades(w, fill, rule, right)
                for how in ("median", "mean"):
                    z = np.array([crossing(getattr(g.loc[c, d], how)(axis=1)) for c, d in COMB])
                    print(f"   {'wrapped' if w else 'unwrapped':9s} {rule:6s} {'with' if fill else 'without'} fillers, {how:6s}: {z.round(1)}  within tolerance {(abs(z - 110) <= 11).sum()}/4")
g = decades(True, True, "abs")
print("\\nvalues per category (degrees), main categories, wrapped, absolute 3 SD rule, with fillers:")
for how in ("median", "mean"):
    print(pd.DataFrame({f"{NAME[c]} {d}": getattr(g.loc[c, d], how)(axis=1) for c, d in COMB}).T.round(1).to_string().replace("k ", how[:6] + " ", 1))
'''+t[b:]
n.set(i,t)
n.save()
E
cat > $TMPDIR/dev/runcell.py <<'E'
# run the notebook's code cells named on the command line (by substring or tag) in order, no plots shown
import sys,json,os
sys.path.insert(0,'entries/gramann-2021'); sys.dont_write_bytecode=True
import matplotlib; matplotlib.use('agg')
nb=json.load(open(sys.argv[1])); want=sys.argv[2:]
g={'__name__':'__main__'}
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='code' and (any(w in c['metadata'].get('tags',[]) or w in s for w in want)): exec(compile(s,'cell','exec'),g)
E
python $TMPDIR/dev/edb.py && executed/gramann-2021/.venv/bin/python $TMPDIR/dev/runcell.py entries/gramann-2021/behaviour.ipynb "files = sr.files()" "signed turn of" "claim:supp-relative-flip-110" 2>&1 | grep -v Warn
```

```
s  bad  bad_body  bad_joy  rank  frames  outside  it1  it2    grad  coreg_mm  rv_median  brain70  t_read  t_ica  t_dip  t_ersp
0    1   17        17       11   139  303063   0.0000   60   32  0.0026    3.4471     0.2199       12    63.7  269.5   13.2    26.2
1    2   11         6        6   145  326450   0.0000   40   37  0.0026    2.7160     0.2565        5    96.4  235.4   10.3    19.7
2    3   23        20       19   133  303688   0.0000   40   19  0.0026    3.2383     0.3177       14    57.9  146.5   10.9    19.7
3    4   27        27        8   129  314417   0.0000   44    5  0.0022    3.3361     0.2591        4    48.7   60.9   11.1    20.7
4    5   25         7       24   131  361167   0.0000   55   26  0.0024    3.1208     0.2445       15    59.2  149.3    9.7    18.1
5    6   10         8        5   146  344000   0.0000   37   59  0.0057    2.6177     0.2905        4    60.2  333.3    7.0    11.3
6    7   36        23       30   120  335667   0.0000   46    3  0.0021    2.6063     0.1906        8    53.9   47.7   16.6    30.2
7    9    7         5        7   149  426500   0.0143   46   39  0.0030    3.0276     0.3258        3    60.5  345.5   12.8    20.7
8   10   11         9        5   145  318250   0.0000   56   16  0.0016    3.0754     0.2146       13    64.3  110.7    9.6    19.1
9   11   36        28       13   120  430500   0.0000   47   21  0.0015    3.2837     0.3371        5    46.9  163.9   12.8    29.7
10  12   23        22        8   133  342750   0.0000   34   59  0.0065    2.6661     0.2407        5    50.5  348.6    7.1    12.0
11  13   20        18       12   136  362000   0.0000   44    6  0.0027    3.3995     0.2446        3    61.0   73.9   10.7    19.3
12  14   19        14       13   137  357813   0.0000   85   19  0.0023    3.3759     0.1938        9    88.9  237.7   10.6    20.9
13  15   35        34       10   121  398667   0.0000   38   13  0.0026    3.3368     0.2531        5    64.9   82.7   11.6    19.1
14  16   23        20    
[... 6 more lines not kept]
```

```
602 files in ds004460 1.1.0; 5320 test trials of 19 participants, loaded in 17 s
Test trials per participant: physR [np.int64(140)]  joyR [np.int64(140)]
Trials per participant, condition, direction and speed: min 35 max 35
Sphere end angles (degrees: trials), sub-01 physR: {30.0: 4, 33.0: 4, 36.0: 4, 39.0: 4, 42.0: 4, 45.0: 4, 48.0: 4, 51.0: 4, 54.0: 4, 57.0: 4, 60.0: 4, 67.0: 4, 75.0: 4, 78.0: 4, 81.0: 4, 84.0: 4, 87.0: 4, 90.0: 4, 93.0: 4, 96.0: 4, 99.0: 4, 102.0: 4, 105.0: 4, 112.0: 4, 120.0: 4, 123.0: 4, 126.0: 4, 129.0: 4, 132.0: 4, 135.0: 4, 138.0: 4, 141.0: 4, 144.0: 4, 147.0: 4, 150.0: 4}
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
crossing (degrees) for physR clockwise, physR anti-clockwise, joyR clockwise, joyR anti-clockwise; paper 110, tolerance 11

categories that hold their upper edge, as the 25 degree category of Supplement Figure 2 needs (main)
   angles per category: {25: [30], 35: [33, 36, 39], 45: [42, 45, 48], 55: [51, 54, 57, 60], 65: [67], 75: [75, 78], 85: [81, 84, 87, 90], 95: [93,
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
p='entries/gramann-2021/spotrot.py'
s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R('''def repeated_clustering(F, pos, sub, rv, n, rng_seed, pool):
    """BP's repeated clustering and ranking: in each solution the cluster nearest the ROI is scored, each measure
    divided by its maximum, with weights 2, -3, -1, -1, -3, -1 (Methods). Returns scores and seeds."""
''','''def solution_scores(Q):
    """BP's ranking of solutions: each measure of the cluster nearest the ROI divided by its maximum over the
    solutions, with weights 2, -3, -1, -1, -3, -1 (Methods)."""
    D = Q[:, 1:10]
    x = D - np.median(D, 0)
    maha = np.einsum("ij,jk,ik->i", x, np.linalg.pinv(np.cov(D.T)), x)
    M = np.c_[D[:, 0], D[:, 2], D[:, 3], D[:, 4], D[:, 8], maha]
    return (M / M.max(0) * np.array([2, -3, -1, -1, -3, -1])).sum(1)


def repeated_clustering(F, pos, sub, rv, n, rng_seed, pool):
    """BP's repeated clustering: n solutions, of each the cluster nearest the ROI. Returns scores, seeds and the
    measures of that cluster."""
''')
i=s.index('''    D = Q[:, 1:10]
    x = D - np.median(D, 0)''', s.index("def repeated_clustering")); j=s.index("# ---------------------------------------------------------------- ERSPs of a cluster")
s=s[:i]+"    return solution_scores(Q), seeds, Q\n\n\n"+s[j:]
open(p,'w').write(s)
E
python $TMPDIR/edit2.py
cat > $TMPDIR/dev/t3.py <<'E'
from common import *
RL=pickle.load(open(D+'RL.pkl','rb'))
pos=np.concatenate([r["tal"] for r in RL]); rv=np.concatenate([r["rv"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70)
F=sr.feature_space(RL); SOL=[]; seeds0=None
with fork.Pool(4) as pool:
    for k in range(5):
        sc,seeds,Q=sr.repeated_clustering(F,pos,sub,rv,10000 if k==0 else 1000,sr.seed("fig1e-rsc-cluster",1000*k),pool)
        b=int(sc.argmax()); L=sr.kmeans_labels(F,seeds[b])
        SOL.append(dict(L=L,tab=sr.cluster_table(L,pos,sub,rv),ranked=Q[b,0],sc=sc,Q=Q,b=b,seeds=seeds)); print(k,time.time()-T0,flush=True)
pickle.dump(SOL,open(D+'SOL.pkl','wb'))
for k in range(5):
    c=sr.pick_all(SOL[k]['tab'],SOL[k]['ranked'])
    print(k,{n:(int(x.n_sub),round(x.d,1)) for n,x in c.items()})
E
cd $TMPDIR/dev && $OLDPWD/executed/gramann-2021/.venv/bin/python t3.py 2>&1 | grep -v Warn; cd - >/dev/null; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ede.py <<'E'
from nbedit import NB
n=NB('entries/gramann-2021/eeg.ipynb')
# --- data check
i=n.tag('sanity')[0]
n.rep(i,'''print(log[["bad", "bad_body", "bad_joy", "rank", "frames", "coreg_mm", "rv_median", "brain70"]].round(2).to_string())''',
'''print(log[["bad", "bad_body", "bad_joy", "rank", "frames", "it1", "it2", "grad", "coreg_mm", "rv_median", "outside", "brain70"]].round(4).to_string())
print(f"ICA stops when the largest relative gradient is below 0.003 or after 60 iterations of the second pass: stopped by the gradient in {(log.grad < .003).sum()} of {len(log)}, largest final gradient {log.grad.max():.4f}")''')
n.rep(i,'''max {log.bad.max()} (paper 17.6, SD 9.5)")''','''max {log.bad.max()} (paper 17.6, SD 9.5); without sub-18 mean {log.bad.drop(18).mean():.1f}, SD {log.bad.drop(18).std():.1f}")
with fork.Pool(4) as pool:
    for (s, x), (e, v) in zip([(s, x) for s in (3, 12, 18) for x in (.1, .25)], pool.map(sr._recovery_job, [(s, H, 40, x, sr.seed("fig1e-rsc-cluster", 1)) for s in (3, 12, 18) for x in (.1, .25)], chunksize=1)):
        print(f"40 simulated dipoles fitted again, electrodes of sub-{s:02d}, {100 * x:.0f}% noise: location error median {np.median(e):.1f} mm, 90th percentile {np.percentile(e, 90):.1f}; residual variance {100 * v.mean():.1f}%")''')
# --- clustering
i=n.find("five repeated clusterings done")
n.rep(i,'''        SOL.append(dict(L=L, tab=sr.cluster_table(L, pos, sub, rv), ranked=Q[b, 0], sc=sc, Q=Q, b=b))''',
'''        SOL.append(dict(L=L, tab=sr.cluster_table(L, pos, sub, rv), ranked=Q[b, 0], sc=sc, Q=Q, b=b, seeds=seeds))''')
n.rep(i,'''def qualifying(k, n):
    """The cluster each fig1e claim is judged on."""
    t = sr.nearest(SOL[k]["tab"], n)
    return t[t.k == SOL[k]["ranked"]].iloc[0] if n == "rsc" else t[t.n_sub >= 14].iloc[0]
''','''def qualifying(k, n, sol=None):
    """The cluster each fig1e claim is judged on."""
    sol = sol or SOL[k]
    t = sr.nearest(sol["tab"], n)
    return t[t.k == sol["ranked"]].iloc[0] if n == "rsc" else t[t.n_sub >= 14].iloc[0]
''')
# --- clusters used below
i=n.find("TOUT = np.r_[np.linspace(-.2")
n.set(i,'''TOUT = np.r_[np.linspace(-.2, -.01, 8), np.linspace(0, MOFF, 100)]       # 8 baseline times, 100 warped times
OC3 = ["rsc", "parietal", "occipital"]
CHAIN, PICK = {}, {}


def chain(k, c, n, rule="sum"):
    keep = sr.members(SOL[k]["L"], c.k, lab, n, rule)
    return [(int(s), tuple(ic[keep & (sub == s)])) for s in sr.SUBJECTS if (keep & (sub == s)).any()]


for k in range(5):
    for n, c in sr.pick_all(SOL[k]["tab"], SOL[k]["ranked"]).items():
        PICK[k, n], CHAIN[k, n] = c, chain(k, c, n)
strict = sr.pick_all(SOL[0]["tab"], SOL[0]["ranked"], strict=True)
for n in NAMES:                                                          # variants of the main seed's clusters
    CHAIN["artefact", n], CHAIN["either", n] = (chain(0, PICK[0, n], n, r) for r in ("artefact", "either"))
    CHAIN["n14", n] = chain(0, strict[n], n)
m = lambda v: f"{len(v)} ({sum(len(x[1]) for x in v)})"
print("participants (components) of each cluster; distance is from the legend's centroid, * within 17.2 units")
print(pd.DataFrame([dict(seed=f"+{1000 * k}", cluster=n, before=f"{PICK[k, n].n_sub:.0f} ({PICK[k, n].n_ic:.0f})", distance=f"{PICK[k, n].d:.1f}{'*' if PICK[k, n].d <= sr.MAX_DIST else ''}",
                         after_ICLabel=m(CHAIN[k, n]), **({"variant artefact": m(CHAIN["artefact", n]), "variant either": m(CHAIN["either", n]),
                         "variant n14": f"{m(CHAIN['n14', n])}, distance {strict[n].d:.1f}"} if k == 0 else {})) for k in range(5) for n in NAMES]).fillna("").to_string(index=False))
q = {n: int(strict[n].k) for n in NAMES}
print("names that share one cluster under the rule of 14 participants, main seed:", [(a, b) for i, a in enumerate(NAMES) for b in NAMES[i + 1:] if q[a] == q[b]] or "none")
TR2 = sr.eeg_trials(B, "both")[0]                                        # M1, quantile over both conditions
core = {x for k in range(5) for n in NAMES for x in CHAIN[k, n]}
todo = [((s, c), (s, c, sr.VARIANTS if (s, c) in core else sr.VARIANTS[:1], TR[TR.s == s], MOT[s], MON, MOFF, TOUT)) for s, c in sorted({x for v in CHAIN.values() for x in v})]
todo2 = [(s, c, sr.VARIANTS[:1], TR2[TR2.s == s], MOT[s], MON, MOFF, TOUT) for s, c in sorted({x for n in NAMES for x in CHAIN[0, n]})]
with fork.Pool(4) as pool:
    DONE = dict(pool.map(sr._group_job, [x for _, x in todo], chunksize=1))
    DONE2 = dict(pool.map(sr._group_job, todo2, chunksize=1))
ep = np.array([np.r_[DONE[x][1], DONE[x][3]] for n in NAMES for x in CHAIN[0, n]])
print("epochs per participant and cluster, physR and joyR: baseline set {:.1f}, {:.1f} (paper 127.5, 131.9); ERSP set {:.1f}, {:.1f} (104.4, 125.0); velocity {:.1f}, {:.1f} (108, 111)".format(*ep.mean(0)[[0, 2, 1, 3, 4, 5]]))
print("participants in the main solution's clusters:", {n: len(CHAIN[0, n]) for n in NAMES}, "(paper: RSC 15, parietal 14, occipital 15, eye 14, neck 16)")
print(f"{(time.time() - t_start) / 60:.1f} min so far")
''')
# --- RSA
i=n.find("def outcomes_rsa(claim):")
n.rep(i,'''with fork.Pool(4) as pool:
    RSA = dict(pool.map(sr._rsa_job, [((k, n), np.array([DONE[x][2] for x in CHAIN[k, n]]), "supp-rsa-" + n, 1000 * k) for k in range(5) for n in NAMES], chunksize=1))
''','''ALT = {"artefact": "ICLabel, drop artefact class > 0.7", "either": "ICLabel, brain or other alone > 0.7", "n14": "nearest cluster with 14 participants", "q_both": "quantile of M1 over both conditions"}
amps = lambda key, n, D=None: np.array([(D or DONE)[x][2] for x in CHAIN[key, n]])
NNULL = 40
with fork.Pool(4) as pool:
    RSA = dict(pool.map(sr._rsa_job, [((k, n), amps(k, n), "supp-rsa-" + n, 1000 * k) for k in range(5) for n in NAMES]
                        + [((v, n), amps(0, n, DONE2) if v == "q_both" else amps(v, n), "supp-rsa-" + n, 0) for v in ALT for n in NAMES if v == "q_both" or len(CHAIN[v, n]) > 1], chunksize=1))
    NULL = dict(pool.map(sr._null_job, [((r, n), amps(0, n), "supp-rsa-" + n, 2 * r + 2) for r in range(NNULL) for n in NAMES], chunksize=2))
''')
n.rep(i,'''        print(f"outcome by the criterion, {r} permutation, seeds +0, +1000, ... +4000:", v)
''','''        print(f"outcome by the criterion, {r} permutation, seeds +0, +1000, ... +4000:", v)
    ns = RSA_NEED[claim]
    print("seeds whose clusters all lie within 17.2 units of the paper's centroids:", {f"+{1000 * k}": o["paired"][k] for k in range(5) if all(PICK[k, n].d <= sr.MAX_DIST for n in ns)} or "none")
    print("main seed, variants:", {v: sr.judge_rsa(claim, q_of(v)) if all((v, n) in RSA for n in ns) else "too few participants" for v in ALT})
''')
n.rep(i,'''def q_of(k):
    return {n: RSA[k, n] for n in NAMES}
''','''RSA_NEED = {"fig2-neck-amplitude-velocity": ["neck"], "fig2-eye-amplitude-velocity": ["eye"], "fig2-brain-amplitude-falls": OC3, "fig2-joyr-broad-distance": OC3,
            "fig2-physr-narrow-distance": OC3[:2], "fig2-occipital-physr-none": ["occipital"], **{"supp-rsa-" + n: [n] for n in NAMES}}


def q_of(k):
    return {n: RSA[k, n] for n in NAMES if (k, n) in RSA}


def null_of(claim):
    """How often each outcome comes up when the velocity bins are shuffled."""
    o = pd.Series([sr.judge_rsa(claim, {n: NULL[r, n] for n in NAMES}) for r in range(NNULL)]).value_counts()
    print(f"with shuffled velocity bins ({NNULL} draws): {o.to_dict()}")
''')
n.rep(i,'''print(f"RSA of 25 clusters done''','''gr = pd.DataFrame({f"{TITLE[n]} {c}": dict(here=sr.grading(RSA[0, n], b).graded.sum(), shuffled=np.mean([sr.grading(NULL[r, n], b).graded.sum() for r in range(NNULL)]),
                                           shuffled_max=max(sr.grading(NULL[r, n], b).graded.sum() for r in range(NNULL))) for n in NAMES for c, b in (("physR", "body"), ("joyR", "joy"))}).T
print("graded bands of 9 in the main solution, and with the velocity bins shuffled within participant, condition and band (mean and maximum of 40 draws):")
print(gr.round(1).to_string())
print(f"RSA done''')
for c in ("fig2-neck-amplitude-velocity","fig2-eye-amplitude-velocity","fig2-brain-amplitude-falls","fig2-joyr-broad-distance","fig2-physr-narrow-distance"):
    i=n.tag('claim:'+c)[0]; n.rep(i,f'_ = outcomes_rsa("{c}")\n',f'_ = outcomes_rsa("{c}")\nnull_of("{c}")\n')
# --- ERSP
i=n.find('NEED = {"fig3-neck-ersp"')
t=n.src(i)
t=t.replace('OC3 = ["rsc", "parietal", "occipital"]\n','')
a=t.index("def maps_in"); b=t.index("def ersp_plot")
t=t[:a]+'''def maps_in(k, n, v="main", D=None):
    return np.array([(D or DONE)[x][0][v][..., 8:] for x in CHAIN[k, n]])


M5V = ["pre200", "shift", "base_ersp", "avg_bp", "rank_time"]
jobs = []
for c, ns in NEED.items():
    for n in ns:
        for k in range(5):
            x = maps_in(k, n)
            jobs += [((c, k, n, "main"), x, c, 1000 * k, dict(clust=True)), ((c, k, n, "boot"), x, c, 1000 * k, dict(boot=True)), ((c, k, n, "perm20k"), x, c, 1000 * k, dict(n=20000))]
            jobs += [((c, k, n, v), maps_in(k, n, v), c, 1000 * k, dict(bp_avg=v == "avg_bp")) for v in M5V]
        jobs += [((c, 0, n, v), maps_in(0, n, D=DONE2) if v == "q_both" else maps_in(v, n), c, 0, {}) for v in ALT if v == "q_both" or len(CHAIN[v, n]) > 1]
with fork.Pool(4) as pool:
    ERSP = dict(pool.imap_unordered(sr._ersp_job, jobs, chunksize=2))
njobs = len(jobs)
del jobs
VNAMES = M5V + ["boot", "perm20k", "clust", "fdr05", "alpha_b"] + list(ALT)


def e_of(c, k=0, v="main"):
    """Maps of a claim's clusters in one variant, or None where a cluster has too few participants."""
    if v == "fdr05":
        return {n: sr.remask(ERSP[c, k, n, "main"], .05) for n in NEED[c]}
    if v == "clust":
        return {n: {x: ERSP[c, k, n, "main"]["clust_" + x] for x in ("physR", "joyR", "diff")} for n in NEED[c]}
    v = "main" if v == "alpha_b" else v
    return {n: ERSP[c, k, n, v] for n in NEED[c]} if all((c, k, n, v) in ERSP for n in NEED[c]) else None


def verdict(c, k=0, v="main"):
    e = e_of(c, k, v)
    return "too few participants" if e is None else sr.judge_ersp(c, e, PRE, OUT, T_, "alpha_b" if v == "alpha_b" else "alpha")


def outcomes_ersp(c, conds):
    """The outcome of every seed and variant, and how strong an effect has to be for the test to see it."""
    for n in NEED[c]:
        print(f"{n}: participants by seed {[len(CHAIN[k, n]) for k in range(5)]}, distance of the cluster {[round(float(PICK[k, n].d), 1) for k in range(5)]}")
        for x in conds:
            p = ERSP[c, 0, n, "main"]["p_" + x]
            f = max(2 / 2 ** len(CHAIN[0, n]), 1 / 2001)
            print(f"   {x}, main seed: no p below {f:.4f} is possible, so FDR 0.01 marks a bin only when at least {100 * f / .01:.0f}% of the plane has a p that small; smallest p found {p.min():.4f}, in {100 * (p == p.min()).mean():.1f}% of the plane")
    o = [verdict(c, k) for k in range(5)]
    print("outcome by the criterion, seeds +0, +1000, ... +4000:", o)
    print("seeds whose clusters all lie within 17.2 units of the paper's centroids:", {f"+{1000 * k}": o[k] for k in range(5) if all(PICK[k, n].d <= sr.MAX_DIST for n in NEED[c])} or "none")
    print("outcome by variant, main seed:", {v: verdict(c, 0, v) for v in VNAMES})
    print("outcome by variant, seeds +1000 to +4000, where it differs from that seed's own:", {v: d for v in VNAMES[:10] if (d := {f"+{1000 * k}": verdict(c, k, v) for k in range(1, 5) if verdict(c, k, v) != o[k]})} or "nowhere")
    return o


def bands(c, cond, names, pre=()):
    """Mean dB, and the percent of bins significantly below and above 0, for the seeds and the variants."""
    f = lambda e, b, w: "too few" if e is None else "{:+.2f} ({:.0f}/{:.0f})".format(*sr.band(e[n], cond, b, w))
    for n in NEED[c]:
        print(f"{n} {cond}, smallest FDR-corrected p of any bin, by seed: {[round(ERSP[c, k, n, 'main']['minq_' + cond], 4) for k in range(5)]}")
        for w, win, bs in (("outward rotation", OUT, names), ("sphere to movement onset", PRE, pre)):
            for b in bs:
                lo, hi = sr.EDGES[b]
                share = ((sr.FREQS >= lo) & (sr.FREQS <= hi)).mean() * win.mean() * 100
                print(f"   {lo:g}-{hi:g} Hz, {w} ({share:.0f}% of the plane): " + "; ".join(f(e_of(c, k), b, win) for k in range(5)))
                print("      variants, main seed: " + "; ".join(f"{v} {f(e_of(c, 0, v), b, win)}" for v in VNAMES if v != "alpha_b"))


'''+t[b:]
t=t.replace('print(f"{len(ERSP)} ERSP tests done','print(f"{njobs} ERSP tests done').replace("for the seeds +0 to +4000 and then the variants.","for the seeds +0 to +4000 and then for the variants.")
n.set(i,t)
CO={"fig3-neck-ersp":'["joyR", "physR"]',"fig3-eye-ersp":'["joyR", "physR"]',"fig3-rsc-difference":'["diff"]',"fig3-parietal-occipital-difference":'["diff"]',
"fig3-rsc-physr-synchronization":'["physR"]',"fig3-parietal-joyr":'["joyR"]',"fig3-parietal-physr":'["physR"]',"fig3-occipital-joyr":'["joyR"]',"fig3-occipital-physr":'["physR"]',"fig3-alpha-desync-joyr":'["joyR"]',"fig3-no-alpha-desync-physr":'["physR"]'}
for c,v in CO.items():
    i=n.tag('claim:'+c)[0]; n.rep(i,"_ = outcomes_ersp(c)",f"_ = outcomes_ersp(c, {v})")
# --- new cell: number of solutions
i=n.find("**Result: not reproduced.** An eye cluster with 14")
n.ins(i+1,'code','''TOP = []
for b in range(10):                        # the main seed's 10,000 solutions in ten blocks of 1,000, each ranked on its own
    x = slice(1000 * b, 1000 * (b + 1))
    Q = SOL[0]["Q"][x]
    j = int(sr.solution_scores(Q).argmax())
    L = sr.kmeans_labels(F, SOL[0]["seeds"][x][j])
    TOP.append(dict(tab=sr.cluster_table(L, pos, sub, rv), ranked=Q[j, 0]))
rows = []
for name, sols in (("main seed, best of 10,000", SOL[:1]), ("check seeds, best of 1,000", SOL[1:]), ("main seed in blocks, best of 1,000", TOP)):
    for s in sols:
        c = {n: qualifying(0, n, s) for n in NAMES}
        near = {n: c[n].d <= sr.MAX_DIST for n in NAMES}
        rows.append(dict(solutions=name, **{n: f"{c[n].d:.1f}{'*' if near[n] else ''}" for n in NAMES}, rsc_participants=int(c["rsc"].n_sub),
                         near_rsc=near["rsc"] and c["rsc"].n_sub >= 14, near_parietal_occipital=near["parietal"] and near["occipital"], near_eye_neck=near["eye"] and near["neck"]))
print("distance of each qualifying cluster (RSC: the ranked one) from the legend's centroid, * within 17.2 units; near_: the position and participant part of each fig1e claim holds")
print(pd.DataFrame(rows).to_string(index=False))
''')
n.ins(i+1,'markdown','''### How much the number of solutions matters

The check seeds use 1,000 solutions and the claim's seed 10,000. To see what that does, the 10,000 solutions of the main seed are split in ten blocks of 1,000 and the best of each is taken.''')
n.save()
E
cp entries/gramann-2021/eeg.ipynb $TMPDIR/dev/eeg.orig.ipynb; cd $PWD && PYTHONPATH=$TMPDIR/dev python $TMPDIR/dev/ede.py && echo ok
```

```
0 369.75175499916077
1 405.6808433532715
2 440.80182695388794
3 476.3569030761719
4 511.61916518211365
0 {'rsc': (15, np.float64(14.1)), 'parietal': (12, np.float64(18.8)), 'occipital': (15, np.float64(24.7)), 'eye': (14, np.float64(7.5)), 'neck': (13, np.float64(17.2))}
1 {'rsc': (16, np.float64(17.2)), 'parietal': (16, np.float64(17.2)), 'occipital': (14, np.float64(22.7)), 'eye': (14, np.float64(8.4)), 'neck': (11, np.float64(13.9))}
2 {'rsc': (16, np.float64(15.2)), 'parietal': (16, np.float64(14.6)), 'occipital': (16, np.float64(24.1)), 'eye': (15, np.float64(5.0)), 'neck': (15, np.float64(10.6))}
3 {'rsc': (16, np.float64(18.7)), 'parietal': (13, np.float64(20.8)), 'occipital': (14, np.float64(17.3)), 'eye': (14, np.float64(10.2)), 'neck': (13, np.float64(17.2))}
4 {'rsc': (15, np.float64(14.2)), 'parietal': (15, np.float64(14.0)), 'occipital': (15, np.float64(24.5)), 'eye': (12, np.float64(10.6)), 'neck': (12, np.float64(14.2))}
Fri Jan  1 21:06:44 UTC 2027
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t4.py <<'E'
from common import *
RL=pickle.load(open(D+'RL.pkl','rb')); SOL=pickle.load(open(D+'SOL.pkl','rb'))
lab=np.concatenate([r["lab"] for r in RL]); sub=np.repeat(sr.SUBJECTS,70)
print('kept share', (lab[:,0]+lab[:,6]>.7).mean())
for k in range(5):
    t=SOL[k]['tab'].copy()
    for rule in ('sum','either','artefact'): t[rule]=[len(np.unique(sub[sr.members(SOL[k]['L'],c,lab,'rsc',rule)])) for c in t.k]
    for n in ('parietal','occipital','neck'):
        u=sr.nearest(t,n); print(k,n); print(u[u.n_sub>=8][['k','n_sub','n_ic','ratio','rv','x','y','z','d','sum','either','artefact']].head(4).round(1).to_string(index=False,header=True))
    c=sr.pick_all(SOL[k]['tab'],SOL[k]['ranked']); print('picked',{n:(int(x.k),int(t[t.k==x.k]['sum'].iloc[0])) for n,x in c.items()})
E
cd $TMPDIR/dev && $OLDPWD/executed/gramann-2021/.venv/bin/python t4.py 2>&1 | grep -v Warn; cd - >/dev/null; date -u
```

```
kept share 0.2714285714285714
0 parietal
 k  n_sub  n_ic  ratio   rv    x     y    z    d  sum  either  artefact
31     12    15    1.2 17.7 61.3 -55.7 24.3 18.8    8       7         9
42     12    18    1.5 11.7 32.8 -75.7 41.0 24.8   12      12        12
23     13    32    2.5 26.5 51.9 -81.8  6.7 26.1    8       2         9
 0     14    26    1.9 29.8 69.8 -50.3 -9.5 43.4    2       1         7
0 occipital
 k  n_sub  n_ic  ratio   rv     x     y    z    d  sum  either  artefact
22     15    28    1.9 27.3  11.8 -99.6  4.1 24.7    4       1         6
42     12    18    1.5 11.7  32.8 -75.7 41.0 32.2   12      12        12
 9     15    26    1.7 12.5 -14.7 -74.7 46.0 35.7   15      15        15
23     13    32    2.5 26.5  51.9 -81.8  6.7 44.9    8       2         9
0 neck
 k  n_sub  n_ic  ratio   rv    x     y     z    d  sum  either  artefact
23     13    32    2.5 26.5 51.9 -81.8   6.7 17.2    8       2         9
29     16    38    2.4 28.0 36.7 -98.2 -14.8 22.3    3       1        10
38     15    34    2.3 36.0 42.2 -75.9 -38.0 31.7    6       3        12
 0     14    26    1.9 29.8 69.8 -50.3  -9.5 38.1    2       1         7
picked {'rsc': (37, 14), 'parietal': (31, 8), 'occipital': (22, 4), 'eye': (15, 5), 'neck': (23, 8)}
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
p='entries/gramann-2021/spotrot.py'
s=open(p).read()
i=s.index("def pick_all("); j=s.index("def members(")
s=s[:i]+'''def count_clean(tab, L, lab, sub):
    """tab with a column n_clean, the participants a cluster keeps after ICLabel cleaning."""
    return tab.assign(n_clean=[len(np.unique(sub[members(L, k, lab, "rsc")])) for k in tab.k])


def pick_all(tab, ranked, strict=False):
    """The clusters used downstream, {name: row}. RSC: the cluster the ranking scored. The other four are assigned
    together, each to a cluster of its own, since the paper's are five different clusters. Participants are
    counted as the analyses use them, after ICLabel cleaning for parietal and occipital cortex; the paper's
    clusters all keep 14 or more then (Methods, Cluster cleaning with IClabel). A cluster with at least 14 within
    17.2 units of the legend's centroid comes first. Assumption: where there is none, the nearest cluster with at
    least 10 is analysed in its place. strict=True is the plain rule of M4, by which the fig1e claims are judged:
    nearest cluster with 14 participants before cleaning, shared clusters allowed."""
    out = {"rsc": nearest(tab, "rsc").query("k == @ranked").iloc[0]}
    names = [n for n in LEGEND if n != "rsc"]
    if strict:
        return out | {n: nearest(tab, n).query("n_sub >= 14").iloc[0] for n in names}
    t = tab[tab.k != ranked].reset_index(drop=True)
    D = np.array([np.linalg.norm(t[["x", "y", "z"]] - np.array(LEGEND[n]), axis=1) for n in names])
    N = np.array([t.n_clean if n in ("parietal", "occipital") else t.n_sub for n in names])
    i, j = linear_sum_assignment(D + 1e3 * ~((N >= 14) & (D <= MAX_DIST)) + 1e6 * (N < 10))
    return out | {names[a]: nearest(t.iloc[[b]], names[a]).iloc[0] for a, b in zip(i, j)}


'''+s[j:]
open(p,'w').write(s)
import sys; sys.path.insert(0,sys.argv[1])
from nbedit import NB
n=NB('entries/gramann-2021/eeg.ipynb')
i=n.find("five repeated clusterings done")
n.rep(i,"tab=sr.cluster_table(L, pos, sub, rv), ranked=Q[b, 0], sc=sc","tab=sr.count_clean(sr.cluster_table(L, pos, sub, rv), L, lab, sub), ranked=Q[b, 0], sc=sc")
i=n.find("TOUT = np.r_[np.linspace(-.2")
n.rep(i,"distance is from the legend's centroid, * within 17.2 units","distance is from the legend's centroid, * within 17.2 units; z and RV of the cluster before cleaning")
n.rep(i,'''distance=f"{PICK[k, n].d:.1f}{'*' if PICK[k, n].d <= sr.MAX_DIST else ''}",''','''distance=f"{PICK[k, n].d:.1f}{'*' if PICK[k, n].d <= sr.MAX_DIST else ''}", centroid=f"{PICK[k, n].x:.0f}, {PICK[k, n].y:.0f}, {PICK[k, n].z:.0f}", RV=f"{PICK[k, n].rv:.1f}%",''')
n.rep(i,"; z and RV of the cluster before cleaning","; centroid and RV are before cleaning")
n.save()
E
python $TMPDIR/edit3.py $TMPDIR/dev
# dev runner: notebook code with cached decomposition and clustering
cat > $TMPDIR/dev/runeeg.py <<'E'
import sys,os,json,pickle,time
sys.path.insert(0,'entries/gramann-2021'); sys.dont_write_bytecode=True
import matplotlib; matplotlib.use('agg')
import matplotlib.pyplot as plt
D=os.environ['TMPDIR']+'/dev/'; mode=sys.argv[1]
n=[0]
def show(*a,**k):
    plt.savefig(D+f'fig_{g.get("_tag","x").replace(":","_")}_{n[0]}.png',dpi=70,bbox_inches='tight'); n[0]+=1; plt.close('all')
plt.show=show
nb=json.load(open('entries/gramann-2021/eeg.ipynb')); g={'__name__':'__main__'}
import spotrot as sr
def cached_all(*a):
    for r in pickle.load(open(D+'RL.pkl','rb')): sr.STORE[r['s']]=r
    return [sr.STORE[s] for s in sr.SUBJECTS]
sr.all_subjects=cached_all
_S=pickle.load(open(D+'SOL.pkl','rb')); _i=[0]
def rc(*a):
    s=_S[_i[0]]; _i[0]+=1; return s['sc'],s['seeds'],s['Q']
sr.repeated_clustering=rc
sr.behaviour_orig=sr.behaviour
got=pickle.load(open(D+'got.pkl','rb')); sr.behaviour=lambda s: got[sr.SUBJECTS.index(s)]
for c in nb['cells']:
    if c['cell_type']!='code': continue
    s=''.join(c['source']); t=c['metadata'].get('tags',[''])[0]; g['_tag']=t
    if mode=='upto' and sys.argv[2] in s: break
    print('=====',t,round(time.time()),flush=True); exec(compile(s,'cell:'+t,'exec'),g)
E
time executed/gramann-2021/.venv/bin/python $TMPDIR/dev/runeeg.py all > $TMPDIR/dev/out.txt 2>&1; tail -5 $TMPDIR/dev/out.txt | cut -c1-600; grep -n "=====" $TMPDIR/dev/out.txt; date -u
```

```
real	0m2.622s
user	0m2.141s
sys	0m0.500s
                     ~~~~~~~~~~~~~~~~~~~~~^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function <lambda> at 0x7f888a4334c0>: attribute lookup <lambda> on __main__ failed
1:=====  1798837651
4:    print('=====',t,round(time.time()),flush=True); exec(compile(s,'cell:'+t,'exec'),g)
Fri Jan  1 21:07:31 UTC 2027
```

**Agent calls Bash**

```bash
sed -i 's/^got=pickle.*/got=pickle.load(open(D+"got.pkl","rb"))\ndef _bh(s): return got[sr.SUBJECTS.index(s)]\nsr.behaviour=_bh/' $TMPDIR/dev/runeeg.py
time executed/gramann-2021/.venv/bin/python $TMPDIR/dev/runeeg.py all > $TMPDIR/dev/out.txt 2>&1; tail -5 $TMPDIR/dev/out.txt | cut -c1-600; grep -n "=====\|min so far" $TMPDIR/dev/out.txt; date -u
```

```
real	23m5.815s
user	84m1.162s
sys	0m53.068s
seeds whose clusters all lie within 17.2 units of the paper's centroids: none
outcome by variant, main seed: {'pre200': 'reproduced', 'shift': 'reproduced', 'base_ersp': 'reproduced', 'avg_bp': 'reproduced', 'rank_time': 'reproduced', 'boot': 'reproduced', 'perm20k': 'reproduced', 'clust': 'reproduced', 'fdr05': 'reproduced', 'alpha_b': 'reproduced', 'artefact': 'reproduced', 'either': 'reproduced', 'n14': 'reproduced', 'q_both': 'reproduced'}
outcome by variant, seeds +1000 to +4000, where it differs from that seed's own: {'clust': {'+2000': 'not_reproduced', '+4000': 'not_reproduced'}, 'fdr05': {'+4000': 'not_reproduced'}}
=====  1798839040
run time 23.0 min
1:=====  1798837657
3:===== sanity 1798837658
4:19 participants, 1330 components (0.2 min so far)
36:=====  1798837999
37:five repeated clusterings done (5.8 min so far)
38:===== claim:fig1e-rsc-cluster 1798838007
55:===== claim:fig1e-parietal-occipital-clusters 1798838007
84:===== claim:fig1e-eye-neck-clusters 1798838007
113:=====  1798838008
131:=====  1798838009
162:11.5 min so far
163:=====  1798838348
[... 27 more lines not kept]
```

**Agent**

Everything runs, but the whole notebook would take about 54 minutes, too close to the 60-minute limit. I'm profiling the three slow steps, each in its own process.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/p1.py <<'E'
from common import *
import threadpoolctl
print([ (x['num_threads']) for x in threadpoolctl.threadpool_info()])
H=sr.head_model(); t=time.time()
sr.dipole_recovery(3,H,40); print('serial',time.time()-t); t=time.time()
with fork.Pool(2) as p: p.map(sr._recovery_job,[(3,H,40,.1,1)]*2); print('pool2',time.time()-t)
E
cat > $TMPDIR/dev/p2.py <<'E'
from common import *
rng=np.random.default_rng(0); P=np.exp(rng.normal(size=(14,2,40,100))*.3).astype('f4')
import cProfile,pstats
for kw in ({},dict(n=20000),dict(clust=True),dict(boot=True)):
    t=time.time(); sr.ersp_maps(P,'x',**kw); print(kw,time.time()-t)
E
cd $TMPDIR/dev; V=$OLDPWD/executed/gramann-2021/.venv/bin/python; ($V p1.py & $V p2.py & wait); cd - >/dev/null
```

**Agent calls Bash**

```bash
sed -n 1,200p $TMPDIR/dev/out.txt | cut -c1-900
```

**Agent calls Bash**

```bash
sed -n 200,376p $TMPDIR/dev/out.txt | cut -c1-900
```

**Agent calls Bash**

```bash
sed -n 376,600p $TMPDIR/dev/out.txt | cut -c1-1100
```

```
{} 0.22209739685058594
{'n': 20000} 2.0948290824890137
{'clust': True} 1.6703171730041504
{'boot': True} 0.3302779197692871
[1, 1]
serial 3.6228959560394287
pool2 4.020745277404785
```

```
=====  1798837657
5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (1 s)
===== sanity 1798837658
19 participants, 1330 components (0.2 min so far)
recorded minutes, physR and joyR: ['sub-01 32+58', 'sub-02 57+64', 'sub-03 41+49', 'sub-04 27+42', 'sub-05 33+47', 'sub-06 37+40', 'sub-07 39+36', 'sub-09 31+33', 'sub-10 36+58', 'sub-11 31+33', 'sub-12 35+41', 'sub-13 37+43', 'sub-14 52+54', 'sub-15 38+50', 'sub-16 30+55', 'sub-17 29+32', 'sub-18 28+37', 'sub-19 62+42', 'sub-20 32+43']
SD of the first components' activity (unit variance by construction): [1. 1. 1.]
    bad  bad_body  bad_joy  rank  frames  it1  it2    grad  coreg_mm  rv_median  outside  brain70
s                                                                                                
1    17        17       11   139  303063   60   32  0.0026    3.4471     0.2199   0.0000       12
2    11         6        6   145  326450   40   37  0.0026    2.7160     0.2565   0.0000        5
3    23        20       19   133  303688   40   19  0.0026    3.2383     0.3177   0.0000       14
4    27        27        8   129  314417   44    5  0.0022    3.3361     0.2591   0.0000        4
5    25         7       24   131  361167   55   26  0.0024    3.1208     0.2445   0.0000       15
6    10         8        5   146  344000   37   59  0.0057    2.6177     0.2905   0.0000        4
7    36        23       30   120  335667   46    3  0.0021    2.6063     0.1906   0.0000        8
9     7         5        7   149  426500   46   39  0.0030    3.0276     0.3258   0.0143        3
10   11         9        5   145  318250   56   16  0.0016    3.0754     0.2146   0.0000       13
11   36        28       13   120  430500   47   21  0.0015    3.2837     0.3371   0.0000        5
12   23        22        8   133  342750   34   59  0.0065    2.6661     0.2407   0.0000        5
13   20        18       12   136  362000   44    6  0.0027    3.3995     0.2446   0.0000        3
[... 180 more lines not kept]
```

```
outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'reproduced', 'partially_reproduced', 'partially_reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+0': 'partially_reproduced', '+1000': 'partially_reproduced', '+2000': 'reproduced', '+3000': 'partially_reproduced', '+4000': 'partially_reproduced'}
main seed, variants: {'artefact': 'partially_reproduced', 'either': 'partially_reproduced', 'n14': 'reproduced', 'q_both': 'partially_reproduced'}
with shuffled velocity bins (40 draws): {'not_reproduced': 33, 'partially_reproduced': 7}
===== claim:supp-rsa-neck 1798838465
neck: percent of fields, physR, joyR, between (paper, test II: (39, 0, 30))
   test II, paired              [ 3.5  4.1 19.9]  range over seeds [ 3.3  0.  19.5] to [21.7  4.1 27.3]
   test II, unpaired            [ 4.   4.6 21.1]  range over seeds [ 4.   0.  21.1] to [22.9  4.6 29. ]
   test I, Benjamini-Yekutieli  [12.  13.2 35.6]  range over seeds [0.5 0.  2.2] to [77.8 15.9 80.3]
   test I, Benjamini-Hochberg   [69.2 62.2 89.9]  range over seeds [39.2 20.2 59.5] to [97.2 74.  99.1]
   test II, paired, by seed: +0 [ 3.5  4.1 19.9]; +1000 [ 5.5  0.1 21.7]; +2000 [21.7  0.  27.3]; +3000 [ 3.3  4.1 19.5]; +4000 [ 5.1  0.2 22.9]
outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+0': 'not_reproduced', '+1000': 'not_reproduced', '+2000': 'not_reproduced', '+3000': 'not_reproduced', '+4000': 'not_reproduced'}
main seed, variants: {'artefact': 'not_reproduced', 'either': 'not_reproduced', 'n14': 'not_reproduced', 'q_both': 'not_reproduced'}
===== cl
[... 161 more lines not kept]
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/beztlos1v.txt

Preview (first 2KB):
=====  1798838474
704 ERSP tests done (23.0 min so far)
The lines below give, for each band, the mean in dB and (percent of bins significantly below / above zero), for the seeds +0 to +4000 and then for the variants.
===== claim:fig3-neck-ersp 1798839035
neck joyR, smallest FDR-corrected p of any bin, by seed: [0.0134, 0.0845, 0.0092, 0.0222, 0.0555]
   4-7 Hz, outward rotation (12% of the plane): -0.38 (0/0); -0.25 (0/0); -0.55 (30/0); -0.38 (0/0); -0.25 (0/0)
      variants, main seed: pre200 -0.40 (0/0); shift -0.35 (0/0); base_ersp -0.36 (0/0); avg_bp -0.48 (0/0); rank_time -0.35 (0/0); boot -0.38 (0/0); perm20k -0.38 (0/0); clust -0.38 (0/0); fdr05 -0.38 (10/0); artefact -0.38 (0/0); either -0.38 (0/0); n14 -0.54 (23/0); q_both -0.38 (0/0)
   8-12 Hz, outward rotation (10% of the plane): -0.12 (0/0); +0.10 (0/0); -0.49 (12/0); -0.12 (0/0); +0.04 (0/0)
      variants, main seed: pre200 -0.08 (0/0); shift -0.31 (3/0); base_ersp -0.11 (0/0); avg_bp -0.31 (0/0); rank_time -0.08 (0/0); boot -0.12 (0/0); perm20k -0.12 (0/0); clust -0.12 (0/0); fdr05 -0.12 (8/0); artefact -0.12 (0/0); either -0.12 (0/0); n14 -0.49 (22/0); q_both -0.11 (0/0)
   13-60 Hz, outward rotation (35% of the plane): +0.13 (0/0); +0.26 (0/0); -0.55 (1/0); +0.13 (0/0); +0.19 (0/0)
      variants, main seed: pre200 +0.15 (0/0); shift +0.08 (0/0); base_ersp +0.15 (0/0); avg_bp -0.04 (0/0); rank_time +0.14 (0/0); boot +0.13 (0/0); perm20k +0.13 (0/0); clust +0.13 (0/0); fdr05 +0.13 (0/0); artefact +0.13 (0/0); either +0.13 (0/0); n14 -0.58 (25/0); q_both +0.13 (0/0)
neck physR, smallest FDR-corrected p of any bin, by seed: [0.123, 0.5192, 0.0192, 0.1016, 0.109]
   3-10 Hz, outward rotation (29% of the plane): +0.58 (0/0); +0.52 (0/0); +0.97 (0/0); +0.58 (0/0); +0.56 (0/
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
p='entries/gramann-2021/spotrot.py'
s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
R("""    i, j = linear_sum_assignment(D + 1e3 * ~((N >= 14) & (D <= MAX_DIST)) + 1e6 * (N < 10))
    return out | {names[a]: nearest(t.iloc[[b]], names[a]).iloc[0] for a, b in zip(i, j)}
""","""    cost = D + 1e3 * ~((N >= 14) & (D <= MAX_DIST)) + 1e6 * (N < 10)
    for _ in names:
        a, b = np.unravel_index(cost.argmin(), cost.shape)
        out[names[a]] = nearest(t.iloc[[b]], names[a]).iloc[0]
        cost[a], cost[:, b] = np.inf, np.inf
    return {n: out[n] for n in LEGEND}
""")
R("""The other four are assigned
    together, each to a cluster of its own, since the paper's are five different clusters. Participants""","""The other four get a
    cluster each, closest pair first, since the paper's are five different clusters. Participants""")
R("least_squares, linear_sum_assignment, minimize","least_squares, minimize")
open(p,'w').write(s)
E
python $TMPDIR/edit4.py; sed -i 's/^import sys,os,json,pickle,time/import sys,os,json,pickle,time\nfor _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[_k]="1"/' $TMPDIR/dev/runeeg.py
cp $TMPDIR/dev/out.txt $TMPDIR/dev/out1.txt
time executed/gramann-2021/.venv/bin/python $TMPDIR/dev/runeeg.py all > $TMPDIR/dev/out.txt 2>&1; tail -2 $TMPDIR/dev/out.txt | cut -c1-600; grep -n "min so far" $TMPDIR/dev/out.txt; date -u
```

**Agent calls Bash**

```bash
sed -n 379,478p $TMPDIR/dev/out1.txt | cut -c1-1000 | head -c 29000
```

**Agent calls Bash**

```bash
sed -n 478,600p $TMPDIR/dev/out1.txt | cut -c1-900 | grep -v "variants, main seed: pre200" | head -c 29000
```

```
real	10m34.875s
user	35m41.051s
sys	0m48.928s
=====  1798839734
run time 10.5 min
4:19 participants, 1330 components (0.2 min so far)
37:five repeated clusterings done (0.5 min so far)
162:6.2 min so far
176:RSA done (7.5 min so far)
377:704 ERSP tests done (10.5 min so far)
Fri Jan  1 21:42:15 UTC 2027
[This command modified 1 file you've previously read: entries/gramann-2021/spotrot.py. Call Read before editing.]
```

```
===== claim:fig3-neck-ersp 1798839035
neck joyR, smallest FDR-corrected p of any bin, by seed: [0.0134, 0.0845, 0.0092, 0.0222, 0.0555]
   4-7 Hz, outward rotation (12% of the plane): -0.38 (0/0); -0.25 (0/0); -0.55 (30/0); -0.38 (0/0); -0.25 (0/0)
      variants, main seed: pre200 -0.40 (0/0); shift -0.35 (0/0); base_ersp -0.36 (0/0); avg_bp -0.48 (0/0); rank_time -0.35 (0/0); boot -0.38 (0/0); perm20k -0.38 (0/0); clust -0.38 (0/0); fdr05 -0.38 (10/0); artefact -0.38 (0/0); either -0.38 (0/0); n14 -0.54 (23/0); q_both -0.38 (0/0)
   8-12 Hz, outward rotation (10% of the plane): -0.12 (0/0); +0.10 (0/0); -0.49 (12/0); -0.12 (0/0); +0.04 (0/0)
      variants, main seed: pre200 -0.08 (0/0); shift -0.31 (3/0); base_ersp -0.11 (0/0); avg_bp -0.31 (0/0); rank_time -0.08 (0/0); boot -0.12 (0/0); perm20k -0.12 (0/0); clust -0.12 (0/0); fdr05 -0.12 (8/0); artefact -0.12 (0/0); either -0.12 (0/0); n14 -0.49 (22/0); q_both -0.11 (0/0)
   13-60 Hz, outward rotation (35% of the plane): +0.13 (0/0); +0.26 (0/0); -0.55 (1/0); +0.13 (0/0); +0.19 (0/0)
      variants, main seed: pre200 +0.15 (0/0); shift +0.08 (0/0); base_ersp +0.15 (0/0); avg_bp -0.04 (0/0); rank_time +0.14 (0/0); boot +0.13 (0/0); perm20k +0.13 (0/0); clust +0.13 (0/0); fdr05 +0.13 (0/0); artefact +0.13 (0/0); either +0.13 (0/0); n14 -0.58 (25/0); q_both +0.13 (0/0)
neck physR, smallest FDR-corrected p of any bin, by seed: [0.123, 0.5192, 0.0192, 0.1016, 0.109]
   3-10 Hz, outward rotation (29% of the plane): +0.58 (0/0); +0.52 (0/0); +0.97 (0/0); +0.58 (0/0); +0.56 (0/0)
      variants, main seed: pre200 +0.59 (0/0); shift +0.59 (0/0); base_ersp +0.53 (0/0); avg_bp +0.47 (0/0); rank_time +0.58 (0/0); boot +0.58 (0/0); perm20k +0.58 (0/0); clust +0.58 (0/0); fdr05 +0.58 (0/0); artefact +0.58 (0/0); either +0.58 (0/0); n14 +1.07 (0/19); q_both +0.58 (0/0)
   10-60 Hz, outward rotation (41% of the plane): +0.20 (0/0); +0.11 (0/0); +0.41 (0/0); +0.20 (0/0); +0.20 (0/0)
      variants, main seed: pre200 +0.16 (0/0);
[... 87 more lines not kept]
```

```
===== claim:fig3-parietal-joyr 1798839037
parietal joyR, smallest FDR-corrected p of any bin, by seed: [0.0071, 0.0952, 0.1428, 0.0126, 0.0762]
   3-9 Hz, outward rotation (27% of the plane): -1.32 (41/0); -0.59 (0/0); -0.24 (0/0); -1.04 (0/0); -0.66 (0/0)
   13-30 Hz, outward rotation (18% of the plane): -1.39 (66/0); -0.35 (0/0); -0.19 (0/0); -1.18 (0/0); -0.39 (0/0)
   30-60 Hz, outward rotation (16% of the plane): -0.14 (3/0); +0.06 (0/0); +0.09 (0/0); -0.16 (0/0); +0.06 (0/0)
   4-7 Hz, sphere to movement onset (3% of the plane): +0.44 (0/0); +1.22 (0/0); +1.29 (0/0); +0.66 (0/0); +1.16 (0/0)
parietal: participants by seed [12, 12, 10, 14, 13], distance of the cluster [24.8, 17.2, 14.6, 37.4, 14.0]
   joyR, main seed: no p below 0.0005 is possible, so FDR 0.01 marks a bin only when at least 5% of the plane has a p that small; smallest p found 0.0005, in 6.1% of the plane
outcome by the criterion, seeds +0, +1000, ... +4000: ['partially_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+1000': 'not_reproduced', '+2000': 'not_reproduced', '+4000': 'not_reproduced'}
outcome by variant, main seed: {'pre200': 'partially_reproduced', 'shift': 'partially_reproduced', 'base_ersp': 'partially_reproduced', 'avg_bp': 'partially_reproduced', 'rank_time': 'partially_reproduced', 'boot': 'not_reproduced', 'perm20k': 'not_reproduced', 'clust': 'partially_reproduced', 'fdr05': 'partially_reproduced', 'alpha_b': 'partially_reproduced', 'artefact': 'partially_reproduced', 'either': 'partially_reproduced', 'n14': 'not_reproduced', 'q_both': 'partially_reproduced'}
outcome by variant, seeds +1000 to +4000, where it differs from that seed's own: {'shift': {'+3000': 'partially_reproduced'}, 'clust': {'+3000': 'partially_reproduced'}, 'fdr05': {'+3000': 'partially_reproduced'}}
===== claim:fig3-parietal-physr 1798839038
parietal physR, smallest FDR-corrected p of any bin, by 
[... 78 more lines not kept]
```

**Agent**

Results are stable between the two dev runs. Now I'm checking what the closest-pair rule changed, and looking at the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; diff <(sed 's/ 17988[0-9]*$//' out1.txt) <(sed 's/ 17988[0-9]*$//' out.txt) | grep "^[<>]" | grep -v "min so far" | cut -c1-420 | grep -n "+3000\|ccipital\|arietal\|outcome by the crit\|theta in\|^> with shuf\|seed +3000" | head -120; ls *.png | wc -l; ls *.png | head -40
```

```
3:< +3000  parietal 14 (20)     37.4  14, -81, 37 12.9%       14 (18)                                                       
4:< +3000 occipital 13 (21)     53.0 -38, -69, 42 11.6%       11 (17)                                                       
5:> +3000  parietal 12 (20)     80.3    17, 5, 57 14.1%       12 (18)                                                       
6:> +3000 occipital 14 (20)     17.3  14, -81, 37 12.9%       14 (18)                                                       
9:< parietal joyR seed +3000: graded bands ['4-6.5', '7-9.5', '10-12.5', '13-15.5', '16-18.5', '19-21.5']
10:> parietal joyR seed +3000: graded bands ['4-6.5']
11:< outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
12:< outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
13:> outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'not_reproduced', 'partially_reproduced']
14:> outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'not_reproduced', 'partially_reproduced']
15:< parietal physR seed +3000: graded bands ['4-6.5', '7-9.5', '16-18.5']
16:> parietal physR seed +3000: graded bands ['4-6.5', '7-9.5', '10-12.5', '22-24.5', '25-27.5', '28-30.5']
18:< outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
19:< outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep -n "+3000" out.txt | cut -c1-330 | head -40; grep -n "outcome by the criterion, seeds\|outcome by the criterion, paired" out.txt; grep "^fig\|=====" out.txt | head -3; awk '/claim:fig3-parietal-occ/,/claim:fig3-rsc-phys/' out.txt | grep -v "variants, main seed: pre"| cut -c1-700
```

```
42:seed +3000: participants 16, components 18, ratio 1.12, RV 5.7%, spread (a) 467, (b about the ROI) 910, distance to ROI 21.0; centroid -0, -25, 17, 18.7 from the legend's; within tolerance ['n_sub', 'ratio'] -> not_reproduced
65:seed +3000 parietal : participants 14, components 20, ratio 1.43, RV 12.9%; centroid 14, -81, 37, 37.40 from the legend's; counts, ratio, RV within tolerance: [True, True, True]
66:seed +3000 occipital: participants 14, components 20, ratio 1.43, RV 12.9%; centroid 14, -81, 37, 17.25 from the legend's; counts, ratio, RV within tolerance: [True, True, False]
94:seed +3000 eye      : participants 14, components 36, ratio 2.57, RV 16.6%; centroid -1, 38, -33, 10.22 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
95:seed +3000 neck     : participants 16, components 37, ratio 2.31, RV 28.4%; centroid 38, -97, -16, 21.22 from the legend's; counts, ratio, RV within tolerance: [True, False, False]
149:+3000       rsc 16 (18)     18.7  -0, -25, 17  5.7%       15 (17)                                                       
150:+3000  parietal 12 (20)     80.3    17, 5, 57 14.1%       12 (18)                                                       
151:+3000 occipital 14 (20)     17.3  14, -81, 37 12.9%       14 (18)                                                       
152:+3000       eye 14 (36)    10.2*  -1, 38, -33 16.6%       14 (36)                                                       
153:+3000      neck 13 (32)    17.2*   52, -82, 7 26.5%       13 (32)                                                       
189:neck physR seed +3000: graded bands ['13-15.5', '19-21.5', '22-24.5', '25-27.5', '28-30.5']
197:neck joyR seed +3000: graded bands ['7-9.5', '22-24.5', '25-27.5', '28-30.5']
201:seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+0': 'partially_reproduced', '+1000': 'partially_reproduced', '+2000': 'reproduced', '+3000': 'partially_reproduced', '+4000': 'partially_reproduced'}
210:   t
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "agrees" -B12 -A12 tools/entry.py | sed -n 1,140p; grep -rn "agrees" tools/*.py | grep -v "^tools/entry.py" | head; python - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml'))[::-1]:
    try: d=yaml.safe_load(open(f))
    except Exception: continue
    v=d.get('verifications') or []
    if len(v)!=1: continue
    o={x['claim']:x['outcome'] for x in d['outcomes']}
    for r in v[0]['results']:
        if not r['agrees'] or (r.get('outcome') and r['outcome']!=o.get(r['claim'])):
            print(f,r['claim'],r['agrees'],r.get('outcome'),'now',o.get(r['claim'])); n+=1
    if n>25: break
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig_claim_fig1e-parietal-occipital-clusters_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig_claim_fig3-parietal-occipital-difference_19.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig_claim_fig2-brain-amplitude-falls_9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig_claim_fig3-parietal-joyr_21.png"
}
```

```
415-            seen.add(number)
416-        # A verification round's review of a finding points at the finding by its number in the record.
417-        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
418-            for item in rnd.get("findings") or []:
419-                if item["finding"] > len(attempt.get("findings") or []):
420-                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
421-                                        f"has {len(attempt.get('findings') or [])} findings")
422-        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
423-        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
424-        agreed = {}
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
[... 15 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

Plots agree with the numbers. Before writing conclusions I need the last figures for the parietal and occipital claims from the current run.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 478,595p out.txt | grep -v "variants, main seed: pre\|^ *joyR, main\|^ *physR, main" | cut -c1-420; echo; sed -n 258,275p out.txt | grep "bands that"; sed -n 320,332p out.txt; sed -n 340,374p out.txt | grep -v seeds; sed -n 163,176p out.txt; sed -n 296,308p out.txt; grep -n "epochs per part" out.txt | cut -c1-330; grep -n "shuffled velocity" out.txt
```

```
===== claim:fig3-parietal-joyr 1798839731
parietal joyR, smallest FDR-corrected p of any bin, by seed: [0.0071, 0.0952, 0.1428, 0.2499, 0.0762]
   3-9 Hz, outward rotation (27% of the plane): -1.32 (41/0); -0.59 (0/0); -0.24 (0/0); +0.48 (0/0); -0.66 (0/0)
   13-30 Hz, outward rotation (18% of the plane): -1.39 (66/0); -0.35 (0/0); -0.19 (0/0); +0.13 (0/0); -0.39 (0/0)
   30-60 Hz, outward rotation (16% of the plane): -0.14 (3/0); +0.06 (0/0); +0.09 (0/0); -0.08 (0/0); +0.06 (0/0)
   4-7 Hz, sphere to movement onset (3% of the plane): +0.44 (0/0); +1.22 (0/0); +1.29 (0/0); +0.58 (0/0); +1.16 (0/0)
parietal: participants by seed [12, 12, 10, 12, 13], distance of the cluster [24.8, 17.2, 14.6, 80.3, 14.0]
outcome by the criterion, seeds +0, +1000, ... +4000: ['partially_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+1000': 'not_reproduced', '+2000': 'not_reproduced', '+4000': 'not_reproduced'}
outcome by variant, main seed: {'pre200': 'partially_reproduced', 'shift': 'partially_reproduced', 'base_ersp': 'partially_reproduced', 'avg_bp': 'partially_reproduced', 'rank_time': 'partially_reproduced', 'boot': 'not_reproduced', 'perm20k': 'not_reproduced', 'clust': 'partially_reproduced', 'fdr05': 'partially_reproduced', 'alpha_b': 'partially_reproduced', 'artefact': 'partially_reproduced', 'either': 'partially_
outcome by variant, seeds +1000 to +4000, where it differs from that seed's own: nowhere
===== claim:fig3-parietal-physr 1798839732
parietal physR, smallest FDR-corrected p of any bin, by seed: [0.8784, 0.0343, 0.1066, 0.0416, 0.0452]
   4-7 Hz, outward rotation (12% of the plane): -0.08 (0/0); +0.68 (0/0); +0.64 (0/0); +0.32 (0/0); +0.52 (0/0)
   8-12 Hz, outward rotation (10% of the plane): +0.32 (0/0); +1.49 (0/0); +1.03 (0/0); +0.36 (0/0); +1.31 (0/0)
   13-30 Hz, outward rotation (18% of the plane): +0.13 (0/0); +1.13 (0/0); +0.68 (0/0); +0.21 (0/0)
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
s=open('attempts/gramann-2021-01.yaml').read(); d=yaml.safe_load(s)
for w in (100,104,105,106,110):
    print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
E
python tools/entry.py 2>&1 | head -20; sed -n 625,720p tools/entry.py; cat transcripts/gramann-2021/author.md | grep -n "uv run --with" | head -5
```

```
100 False
104 False
105 False
106 False
110 False
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: the following arguments are required: command, entry
        for r in stamp["results"]:
            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
                return None
        return stamp
    except (OSError, ValueError, KeyError, TypeError):
        return None


def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
[... 89 more lines not kept]
```

**Agent**

Numbers are final from the dev run. Now I'm writing the conclusions, summary and README, then starting the real clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/txt.py <<'E'
from nbedit import NB
n=NB('entries/gramann-2021/eeg.ipynb')
def setmd(start,t): n.set(n.find(start),t)
i=n.find("**What had to be substituted.**")
n.rep(i,"| ICLabel in EEGLAB | the same network, through mne-icalabel |","| ICLabel in EEGLAB | the same network, through mne-icalabel; a component is kept when its summed brain and other score is above 0.7, as in BP's `bemobil_clean_with_iclabel.m` |")
n.rep(i,"All outcomes here rest on this substitution.","All outcomes here rest on this substitution.\n\n**Rounding.** The clusters change when the last digits of the decomposition change, and those depend on the processor. `spotrot.py` therefore fixes the instruction set that OpenBLAS, NumPy and numba use (AVX2). An earlier run without this, on another machine, gave other clusters and for some claims another outcome.")
setmd("`bad` is the number of channels interpolated","""`bad` is the number of channels interpolated in either condition, `frames` the samples the ICA used, `it1` and `it2` its iterations on every fourth sample and on all, `grad` the largest relative gradient when it stopped, `coreg_mm` the mean distance of the electrodes from the head model's skin after fitting, `rv_median` the median residual variance of the dipoles, `outside` the share of dipoles that met the soft bound near the head, `brain70` the components ICLabel calls brain with more than 0.7.

The ICA met its tolerance in 17 of 19 participants. sub-06 and sub-12 stopped at the iteration limit, with a gradient about twice the tolerance. There are 11 to 65 samples per squared channel and the median residual variances are 0.19 to 0.34, so many components are not well described by one dipole.

More channels are interpolated than in the paper (22.5 against 17.6 on average), largely because of sub-18, where 68 channels are rejected; without that participant the mean is 20.0.

The simulated dipoles test the search for the best position and the handling of the electrodes, not the head model, since the same model makes and fits the maps. They come back with a median error of 5 to 6 mm at 10% noise and about 11 mm at 25% noise, and one in ten is off by 14 to 30 mm. The centroid rule of the claims (17.2 units) is of the same size as the error of a single noisy component.""")
i=n.find("M4. 1330 components (19 × 70) are clustered")
n.rep(i,"The four check seeds use 1,000 each, to stay within the time limit.","The four check seeds use 1,000 each, to stay within the time limit; what that changes is shown below. The ERSPs used for clustering average every second trial, also for time.")
def res(c,t):
    i=n.tag('claim:'+c)[0]+1
    assert n.src(i).startswith("**Result"),c; n.set(i,t)
A="Assumed: the substituted decomposition."; B="Assumed: the substituted decomposition and the cluster rule."; C="Assumed: the substituted decomposition, the cluster rule and the ICLabel rule."
res("fig1e-rsc-cluster",f"**Result: partially reproduced.** The best solution has an RSC cluster with 15 participants and 1.13 components per participant, the paper's values, and a centroid at 2, -30, 15, 14.1 units from the paper's. The residual variance (6.4%) is lower than the paper's, and the spread (489, or 750 about the ROI) and the distance to the ROI (16.1) are larger. With one of the four check seeds (+3000) the centroid is 18.7 units away and the claim is not reproduced. {A}")
res("fig1e-parietal-occipital-clusters",f"**Result: not reproduced.** In the main solution the nearest clusters with 14 or more participants lie 43.4 units (parietal) and 24.7 units (occipital) from the paper's centroids, and both have a residual variance above 27%. With the check seeds a parietal cluster is near enough in three of four, and the occipital one in none (17.25 units at best, limit 17.2). All five seeds give the same outcome. {A}")
res("fig1e-eye-neck-clusters",f"**Result: not reproduced.** An eye cluster with 14 participants is 7.5 units from the paper's centroid. The qualifying neck cluster is 22.3 units away, more than the 17.2 allowed; a cluster with 13 participants, one short of the rule, is 17.17 units away. With one of the four check seeds (+2000) both are near enough and the claim is partially reproduced. {A}")
i=n.find("distance of each qualifying cluster (RSC: the ranked one)")
n.ins(i+1,'markdown',"""The best of 1,000 solutions varies a good deal. Over the ten blocks of the main seed the RSC cluster is near enough in five, the parietal and occipital pair in one, and the eye and neck pair in four. The differences between the five seeds are therefore largely those between searches of 1,000 solutions. With one search of 10,000 the spread at the paper's own number of solutions cannot be told.""")
setmd("The later claims need a cluster for each source.","""The later claims need a cluster for each source.

**ICLabel.** The Methods keep the classes "brain" and "other" with a threshold of 0.7. The authors' toolbox (BP, `AMICA_processing/bemobil_clean_with_iclabel.m`) sums the scores of the classes to keep and keeps a component when the sum is above the threshold. That is the rule here, for the three brain clusters. Two other readings are run as variants: a component is dropped only when one artefact class is above 0.7 (`artefact`), or is kept only when brain or other alone is above 0.7 (`either`).

**Which cluster.** A cluster far from the paper's centroid is another source, and testing a claim on, say, eye activity with it says little. The rule takes a cluster with at least 14 participants within 17.2 units where there is one, and if not the nearest with at least 10. Participants of parietal and occipital clusters are counted after the ICLabel cleaning, because the paper's clusters all keep 14 or more then (Methods, Cluster cleaning with IClabel). Each source gets a cluster of its own, closest pair first. The fallback to 10 participants is an assumption. The rule was revised after the first verification, when the participant counts of the clusters were known. Before, participants were counted before cleaning, which gave an occipital cluster of which ICLabel leaves 4 participants, and two sources could share a cluster. The variant `n14` is the plain rule of M4, the nearest cluster with 14 participants before cleaning, at any distance.

**Distance.** The table marks the clusters within 17.2 units. In the main seed these are RSC, eye and neck. The parietal cluster is 24.8 units away and the occipital one 35.7, left of the midline. With seed +3000 no parietal cluster is left and the one taken is frontal, 80 units away, so that seed says nothing about parietal cortex. Every claim below lists the seeds whose clusters all lie within the limit.

For each of the five clustering solutions the whole chain is run, so the seeds below cover the clustering and the permutation tests together.""")
i=n.find("M6. Each claim on the percentage of significant fields uses its own seed.")
n.rep(i,"Test II is run in both readings, paired and unpaired.","""Test II is run in both readings, paired and unpaired.

Variants for the main seed: the two other ICLabel rules (`artefact`, `either`), the plain cluster rule (`n14`), and the movement threshold of M1 taken over both conditions together (`q_both`).

The rule for a "graded" band in the claims file asks only for a positive rank correlation and one significant field. To show what it finds without any effect of velocity, the velocity bins are shuffled within each participant, condition and band, and the criterion is applied to 40 such data sets.""")
i=n.find("gr = pd.DataFrame({f")
n.ins(i+1,'markdown',"""With shuffled velocity bins 4 or 5 of 9 bands count as graded in most clusters, as many as in the data. A graded band is therefore weak evidence for an effect of velocity, and outcomes that rest on graded bands have to be read with the chance rates printed below.""")
res("fig2-neck-amplitude-velocity",f"**Result: partially reproduced.** In physR the amplitude rises with velocity in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz, and falls in all bands in joyR. The distance is graded in four of those five bands in physR, as in the paper, but also in five bands in joyR, where the paper has none. With shuffled velocity bins the amplitude part alone holds in 7 of 40 draws. The neck cluster is within 17.2 units in all five seeds; with one of them (+2000) no joyR band is graded and the claim is reproduced. {B}")
res("supp-rsa-neck",f"**Result: not reproduced.** The percentages are 3.5, 4.1 and 19.9 against the paper's 39, 0 and 30, and their order differs. All five seeds and all variants agree on the outcome, although physR ranges from 3.3% to 21.7% between seeds. {B}")
res("fig2-eye-amplitude-velocity",f"**Result: reproduced.** Theta amplitude falls with velocity in each condition, and the 4-6.5 Hz distances are graded in both, with 87% of their fields significant. The outcome depends on the seed: with three of the four check seeds theta is not graded in physR, which makes the claim partially reproduced. With shuffled velocity bins the criterion is met in 6 of 40 draws, so the grading part is weak evidence. The fall is not restricted to theta, since 7-9.5 Hz and, in physR, further bands fall too. {B}")
res("supp-rsa-eye",f"**Result: partially reproduced.** The percentages are 19.9, 21.4 and 23.6 against 20, 35 and 40. The order is the paper's and the physR value is within tolerance, the other two are too low. The differences are small, and with two of the four check seeds the order changes and the claim is not reproduced. {B}")
res("fig2-brain-amplitude-falls",f"**Result: reproduced.** Amplitudes fall with velocity in all nine bands in all six combinations of cluster and condition, occipital cortex in physR included, where the Discussion says there is no impact. All five seeds agree. With shuffled velocity bins the criterion is met in 2 of 40 draws. The parietal and occipital clusters lie 24.8 and 35.7 units from the paper's centroids. With the plain cluster rule (`n14`), whose parietal and occipital clusters keep 2 and 4 participants, the claim is partially reproduced. {C}")
res("fig2-joyr-broad-distance",f"**Result: partially reproduced.** In joyR the distance is graded in alpha in all three clusters and in beta in RSC and occipital cortex. Theta is graded in the parietal and occipital clusters and not in RSC. Four of five seeds agree; with +3000, whose parietal cluster is frontal, the claim is not reproduced. With shuffled velocity bins the claim comes out partially reproduced in 13 of 40 draws and reproduced in 3, so this outcome is weak evidence. {C}")
res("fig2-physr-narrow-distance",f"**Result: partially reproduced.** In RSC the band with the most significant fields in physR is 7-9.5 Hz and it is graded, as the paper says, in every seed. In parietal cortex hardly any field is significant (at most 0.34% in a band) and the top band is 4-6.5 Hz. In all four check seeds the parietal top band is 10-12.5 Hz, as in the paper, but it is graded only with +3000, whose cluster is frontal. Theta in RSC, which the Discussion names, is graded with fewer significant fields. With shuffled velocity bins the claim comes out partially reproduced in 18 of 40 draws. {C}")
res("fig2-occipital-physr-none",f"**Result: not reproduced.** In physR 4.39% of the occipital fields exceed the noise estimate, above the 0.5% of the criterion. The share is small in every seed (0.22% to 4.39%), and with two of the four check seeds it is below 0.5% and the claim is reproduced. No seed has an occipital cluster within 17.2 units, and the main one is the farthest. {C}")
res("supp-rsa-rsc",f"**Result: partially reproduced.** The percentages are 2.8, 9.0 and 19.1 against 7, 14 and 15. The order is the paper's in every seed and variant; the two values within conditions are lower and the comparison between conditions is higher. Assumed: the substituted decomposition and the ICLabel rule.")
res("supp-rsa-parietal",f"**Result: partially reproduced.** The percentages are 0.1, 30.5 and 43.2 against 5, 16 and 33. The order is the paper's in every seed and variant, also in the three seeds whose cluster lies within 17.2 units; the sizes are not. {C}")
res("supp-rsa-occipital",f"**Result: partially reproduced.** The percentages are 4.4, 28.2 and 38.0 against 0, 22 and 44. The order is the paper's in every seed and variant. Two check seeds have physR at 0.2 and 0.3%, within tolerance of the paper's 0. {C}")
i=n.find("M5. Each claim runs its own permutation tests")
t=n.src(i); a=t.index("Variants:")
n.set(i,t[:a]+"""Variants: the 5 degree rule over the 200 ms baseline (`pre200`) and not the 500 ms before the sphere; the 100 ms EEG shift of M6 (`shift`); the baseline from the ERSP epochs (`base_ersp`, BP); power averaged over participants before dividing (`avg_bp`, BP); the bootstrap test (`boot`, BP); alpha as 7 to 12.5 Hz (`alpha_b`); the ranking of epochs over one-second bins used before the first verification (`rank_time`); and the four variants of the section above. To show how much the threshold matters: 20,000 sign flips (`perm20k`), FDR 0.05 (`fdr05`), and a cluster-based permutation test at 0.01 (`clust`; Maris and Oostenveld 2007), which is not the paper's test.

**What the test can see.** With 2000 permutations no p can be below 1/2001, and with n participants none below 2/2^n. Benjamini-Hochberg at 0.01 then marks a bin only when at least 5% of the whole plane (more with fewer than 12 participants) has a p that small. The window before movement onset holds only 3% of the plane in theta and 2% in alpha, so an early burst alone can never be significant here. Broad effects can. A claim that is not reproduced below because no bin is significant shows a lack of detection, not a lack of the effect, and the same holds for a claim of absence. Each claim prints the share of the plane needed and the share found.""")
L="The test has little power here (see above)."
res("fig3-neck-ersp",f"**Result: not reproduced.** In the main seed no bin is significant at FDR 0.01 in either condition. The means go the paper's way at low frequencies (joyR theta -0.38 dB, physR 3 to 10 Hz +0.58 dB), not above 13 Hz in joyR (+0.13 dB). All five seeds give this outcome, all with a cluster within 17.2 units. The nearest to the paper's centroid (+2000, 10.6 units) has significant joyR bins in theta, alpha and a few above 13 Hz and misses the partial outcome only by the order of the means; with 20,000 permutations or FDR 0.05 it is partially reproduced. So is the main seed with the plain cluster rule. {L} {B}")
res("fig3-eye-ersp",f"**Result: not reproduced.** joyR has negative means in all three bands (-0.44, -0.22 and -0.11 dB) without a significant bin. physR has a strong increase in theta and alpha (+1.49 and +1.06 dB), whose alpha bins are significant in three of the check seeds, and no significant bin from 22 to 30.5 Hz in the main seed. All seeds and all variants of the main seed give the same outcome. At FDR 0.05 all four check seeds are at least partially reproduced. {L} {B}")
res("fig3-rsc-difference","**Result: not reproduced.** Power from 8 to 30 Hz is 0.96 dB higher in physR than in joyR, and the difference is small in theta (0.14 dB) and above 30 Hz (0.20 dB). The alpha and beta part goes the paper's way, but no bin passes FDR 0.01 in any seed (smallest corrected p 0.034 in the main seed, 0.018 over the seeds). The smallest possible p is reached in 1.5% of the plane, where 5% is needed. With the cluster-based test, and at FDR 0.05, the 8 to 30 Hz difference is significant in all five seeds, which would make the claim partially reproduced. The difference is thus likely there, and the paper's test does not show it with these components. Assumed: the substituted decomposition and the ICLabel rule.")
res("fig3-parietal-occipital-difference",f"**Result: partially reproduced.** In both clusters joyR is below physR from 8 to 30 Hz (-1.72 dB parietal, -1.13 dB occipital). The occipital difference has significant bins (16% of that range), the parietal one has none at FDR 0.01. All five seeds give this outcome. The bootstrap test finds nothing, the cluster-based test and FDR 0.05 find both. No seed has both clusters within 17.2 units; the main ones are 24.8 and 35.7 away. {C}")
res("fig3-rsc-physr-synchronization",f"**Result: not reproduced.** In physR RSC power rises in theta (+0.22 dB) and from 8 to 30 Hz (+0.67 dB), most in alpha (+0.93 dB), as the paper says, but no bin is significant in any seed or variant, the cluster-based test and FDR 0.05 included. {L} Assumed: the substituted decomposition and the ICLabel rule.")
res("fig3-parietal-joyr",f"**Result: partially reproduced.** During the rotation joyR desynchronizes from 3 to 9 Hz (-1.32 dB, 41% of bins significant) and from 13 to 30 Hz (-1.39 dB, 66%). Theta rises before movement onset (+0.44 dB) without a significant bin, which this test cannot give for a window of 3% of the plane. The outcome is fragile. The main cluster is 24.8 units from the paper's centroid, and the three seeds with a cluster within 17.2 units have no significant bin (3 to 9 Hz -0.24 to -0.66 dB) and do not reproduce the claim, nor does the main seed with 20,000 permutations or the bootstrap test. {C}")
res("fig3-parietal-physr",f"**Result: not reproduced.** In the main seed the changes in physR are small (alpha +0.32, beta +0.13 dB during the rotation) and no bin is significant. In the three seeds whose cluster lies within 17.2 units the means follow the paper's pattern (theta +1.20 to +1.36 and alpha +0.95 to +1.12 dB before movement onset, alpha +1.03 to +1.49 and beta +0.68 to +1.13 dB after it), also without a significant bin at FDR 0.01. With two of them (+1000 and +4000) the claim is reproduced by the cluster-based test and at FDR 0.05. The failure is therefore weak evidence against the paper. {L} {C}")
res("fig3-occipital-joyr",f"**Result: not reproduced.** In the main seed joyR desynchronizes in all three ranges (-0.77, -1.06 and -0.49 dB) after a rise in theta (+0.54 dB), the paper's pattern, but no bin passes FDR 0.01 (smallest corrected p 0.027). The outcome depends on the seed: two check seeds reproduce the claim and one does in part. At FDR 0.05 the main seed reproduces it, and with the cluster-based test it does in part. The main cluster is 35.7 units from the paper's centroid, farther than in every check seed (17.3 to 24.5). {C}")
res("fig3-occipital-physr",f"**Result: not reproduced.** Theta falls in the middle half of the rotation (-0.26 dB) and gamma rises (+0.14 dB), the paper's directions, but both are small and no bin is significant in any seed. With the cluster-based test two check seeds reproduce the claim in part. {L} {C}")
res("fig3-alpha-desync-joyr",f"**Result: not reproduced.** Alpha falls in the parietal (-1.68 dB) and occipital clusters (-1.06 dB) and less in RSC (-0.24 dB), the paper's order, but in this claim's tests no bin passes FDR 0.01 in the main seed (smallest corrected p 0.011 parietal, 0.016 occipital). In the check seeds the occipital decrease is significant and the parietal one is not. At FDR 0.05 and with the cluster-based test the main seed is partially reproduced, since RSC has no significant bin. {L} {C}")
res("fig3-no-alpha-desync-physr",f"**Result: reproduced.** No cluster has a significant negative alpha bin in physR in any seed, and the means of the main seed are positive in RSC (+0.93 dB), parietal (+0.32 dB) and occipital cortex (+0.15 dB). For RSC and parietal cortex the positive means support the absence. For occipital cortex, with means of -0.05 to +0.18 dB over the seeds, it is a lack of detection: with the cluster-based test two check seeds do have negative alpha bins. {C}")
i=n.find("**What the results say together.**"); t=n.src(i)
R="reproduced"; P="partially reproduced"; N="not reproduced"; S=", seed-sensitive"
O=[("fig1e-rsc-cluster",P+S),("fig1e-parietal-occipital-clusters",N),("fig1e-eye-neck-clusters",N+S),("fig2-neck-amplitude-velocity",P+S),("supp-rsa-neck",N),("fig2-eye-amplitude-velocity",R+S),("supp-rsa-eye",P+S),("fig2-brain-amplitude-falls",R),("fig2-joyr-broad-distance",P+S),("fig2-physr-narrow-distance",P+S),("fig2-occipital-physr-none",N+S),("supp-rsa-rsc",P),("supp-rsa-parietal",P),("supp-rsa-occipital",P),("fig3-neck-ersp",N),("fig3-eye-ersp",N),("fig3-rsc-difference",N),("fig3-parietal-occipital-difference",P),("fig3-rsc-physr-synchronization",N),("fig3-parietal-joyr",P+S),("fig3-parietal-physr",N),("fig3-occipital-joyr",N+S),("fig3-occipital-physr",N),("fig3-alpha-desync-joyr",N),("fig3-no-alpha-desync-physr",R)]
n.set(i,"## Summary\n\n| Claim | Outcome |\n|---|---|\n"+"".join(f"| `{c}` | {o} |\n" for c,o in O)+'''
"Seed-sensitive" means that the five seeds do not all give the same outcome. All outcomes here are assumed in the protocol's sense, since they rest on the substituted decomposition.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**What the results say together.** A cluster near RSC with the paper's number of participants is found, and its velocity bins are told apart better in joyR than in physR, as in the paper. Amplitudes fall with velocity in all three brain clusters, in every seed. The spectral changes mostly have the paper's direction: alpha and beta are higher in physR than in joyR in all three brain clusters. Few of them pass the paper's threshold, which needs 5% of the time-frequency plane at the smallest possible p. In RSC the difference between conditions is significant with a cluster-based test in every seed.

**What limits them.** The clusters other than RSC move with the seed. In the main seed the parietal and occipital clusters are 24.8 and 35.7 units from the paper's centroids, so the claims on them are tested on sources near to, but not the same as, the paper's. Clusters also change with the rounding of the machine, which is fixed here. The rule for velocity-graded distances is met about as often with shuffled velocities. The claims on the EEG cannot be settled without the authors' own decomposition.

**Differences from the paper.** Automatic rejection of channels and time windows; extended infomax in place of AMICA; 250 Hz; dipoles that may leave the brain, with a bound near the head; 1,000 and not 10,000 clusterings for the four check seeds; every second trial in the ERSPs used for clustering; other clusters picked by a rule.

**The dataset.** It holds raw EEG only. The cleaned data, the lists of rejected channels and segments and the decomposition are not deposited, and the claims on EEG rest on them. The other findings are in `behaviour.ipynb`.''')
n.save()
b=NB('entries/gramann-2021/behaviour.ipynb')
i=b.find("In all four combinations the error changes from overshoot to undershoot")
b.set(i,"**Result: partially reproduced.** In all four combinations the error changes from overshoot to undershoot, at 96 to 127 degrees by the median and 98 to 129 by the mean (wrapped errors, fillers in). The crossing is within 11 degrees of 110 in two of the four combinations in every reading. Supplement Figure 2 has data at 25 degrees, so its categories must hold their upper edge, and that is the main choice here; with the lower edge the count is two, or three in one reading, and never four. In physR clockwise the median first turns negative in the 115 degree category, and it is the small positive value at 125 (+0.3 degrees) that puts the last crossing, which the criterion takes, at 127.")
i=b.find("The printed edges would fit if the joyR velocity")
b.rep(i,"That is a hypothesis about the paper's processing, which the files cannot settle.","That factor was looked for after the mismatch was seen, nothing in the paper supports it, and the files cannot settle it. It stays a conjecture and does not bear on the outcome.")
b.save()
p='entries/gramann-2021/README.md'; s=open(p).read()
a=s.index("| Source clusters (`fig1e-`"); e=s.index("A failure to reproduce here")
s=s[:a]+"""| Source clusters (`fig1e-`, 3 claims) | RSC partially reproduced; the two claims on the other clusters not reproduced |
| Amplitude and velocity (`fig2-`, 6 claims) | eye and brain amplitudes reproduced; neck, joyR distances and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
| Percentages of significant RSA fields (`supp-rsa-`, 5 claims) | eye, RSC, parietal and occipital partially reproduced; neck not reproduced |
| Spectral perturbations (`fig3-`, 11 claims) | 1 reproduced (no alpha desynchronization in physR), 2 partially reproduced, 8 not reproduced |

"""+s[e:]
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
a=s.index("decomposition from the raw EEG, by automatic steps"); e=s.index("The attempt record, with the reasons")
s=s[:a]+"""decomposition from the raw EEG, by automatic steps, and its clusters change with the random seed and with
rounding, so the helper fixes the processor instructions used. Nine of the EEG outcomes differ between seeds.
In the main seed the parietal and occipital clusters lie 25 and 36 units from the paper's. Most spectral changes
have the paper's direction and do not pass its threshold, for which the test has little power here. """+s[e:]
r("It takes about 36 minutes, most of it","It takes about 40 minutes, most of it")
r("the units of the motion files; electrodes against channels.","the units of the motion files; electrodes against channels; that yaw rises in clockwise trials; that\nsimulated dipoles are found again by the dipole fit; how often shuffled velocities meet the criteria of Figure 2.")
open(p,'w').write(s)
p='entries/gramann-2021/entry.yaml'; s=open(p).read(); r("runtime_minutes: 36","runtime_minutes: 40"); open(p,'w').write(s)
E
python $TMPDIR/dev/txt.py && grep -rn "rather\|—" entries/gramann-2021/{README.md,entry.yaml,spotrot.py,eeg.ipynb,behaviour.ipynb} | cut -c1-160; cat entries/gramann-2021/README.md; uv run -q --with pyyaml --with nbformat --with jsonschema --with requests python tools/entry.py check entries/gramann-2021 | tail; date -u
# samples per squared channel; variant checks quoted in the text
python - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/dev/out.txt').read()
rows=[l.split() for l in t.split('\n') if re.match(r'^\d+ +\d+ +\d+ +\d+ +\d+ +\d+ ',l)]
v=[int(r[5])/int(r[4])**2 for r in rows]; print(min(v),max(v),len(v))
E
grep -n "fdr05\|clust" $TMPDIR/dev/out.txt | grep "outcome by var\|8-30\|8-12" | cut -c1-120 | head -3; grep -n "B\[\|unused" /dev/null
```

```
Exit code 1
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

[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/fix1.py <<'E'
from nbedit import NB
n=NB('entries/gramann-2021/eeg.ipynb')
i=n.find("There are 11 to 65 samples per squared channel"); n.rep(i,"There are 11 to 65 samples per squared channel","There are 15 to 57 samples per squared number of components")
i=n.tag('sanity')[0]
n.rep(i,'largest final gradient {log.grad.max():.4f}")','largest final gradient {log.grad.max():.4f}; samples per squared number of components {(log.frames / log["rank"] ** 2).min():.0f} to {(log.frames / log["rank"] ** 2).max():.0f}")')
i=n.tag('claim:fig3-no-alpha-desync-physr')[0]
n.rep(i,'_ = outcomes_ersp(c, ["physR"])\n','''_ = outcomes_ersp(c, ["physR"])
print("cluster-based test, 8-12 Hz in the rotation, percent of bins significantly below zero, seeds +0 to +4000:", {n: [round(sr.band(e_of(c, k, "clust")[n], "physR", "alpha", OUT)[1]) for k in range(5)] for n in NEED[c]})
''')
n.save()
b=NB('entries/gramann-2021/behaviour.ipynb')
i=b.find("In all four combinations the error changes from overshoot to undershoot")
b.rep(i,"in two of the four combinations in every reading.","in two of the four combinations, whatever the error, outlier rule, group value and fillers.")
b.save()
p='entries/gramann-2021/README.md'; s=open(p).read()
s=s.replace("Nine of the EEG outcomes","Ten of the EEG outcomes")
s=s.replace("""have the paper's direction and do not pass its threshold, for which the test has little power here. The attempt record, with the reasons and the
differences from the paper's method, is""","""have the paper's direction and do not pass its threshold, for which the test has little power here. The attempt
record, with the reasons and the differences from the paper's method, is""")
s=s.replace("""electrodes against channels; that yaw rises in clockwise trials; that
simulated dipoles are found again by the dipole fit; how often shuffled velocities meet the criteria of Figure 2.""","""electrodes against channels; that
yaw rises in clockwise trials; that simulated dipoles are found again by the dipole fit; how often shuffled
velocities meet the criteria of Figure 2.""")
open(p,'w').write(s)
E
python $TMPDIR/dev/fix1.py; date -u
uv run -q --with pyyaml --with nbformat --with jsonschema --with requests python tools/entry.py all entries/gramann-2021 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml,copy
p='attempts/gramann-2021-01.yaml'; d=yaml.safe_load(open(p))
import os
base=os.environ['TMPDIR']+'/dev/rec.orig.yaml'
if os.path.exists(base): d=yaml.safe_load(open(base))
else: open(base,'w').write(open(p).read())
O={o['claim']:o for o in d['outcomes']}
ROUND="2021" # marker unused
SUB=[x for x in O['fig1e-rsc-cluster']['deviations'] if x.startswith('Source decomposition')][0]
SEED=[x for x in O['fig1e-rsc-cluster']['deviations'] if x.startswith('The four check seeds')][0]
SHARE=[x for x in O['fig2-neck-amplitude-velocity']['deviations'] if x.startswith('Amplitudes and distances')][0]
NUM="Processor instructions are fixed (AVX2 for OpenBLAS, NumPy and numba), because the clusters change with rounding. ERSPs used for clustering average every second trial, for run time."
CL=("Assumed cluster rule. The paper does not say how clusters other than RSC were picked. Each source gets a cluster of its own, closest pair first, with at least 14 participants within 17.2 units of the paper's centroid where there is one, and if not the nearest with at least 10. Participants of parietal and occipital clusters are counted after ICLabel cleaning, since the paper's clusters keep 14 or more then (Methods, Cluster cleaning with IClabel). The rule was revised after round 1, when participant counts were known. The plain rule of M4 (14 participants before cleaning, any distance) is run as a variant.")
IC=('ICLabel rule taken from the authors\' toolbox. The Methods say only that the classes "brain" and "other" were selected with a threshold of 0.7 (Cluster cleaning with IClabel). bemobil_clean_with_iclabel.m of bemobil-pipeline (commit 4161fd5f) keeps a component when the summed score of the kept classes is above the threshold. Dropping only components with one artefact class above 0.7, and keeping only those with brain or other alone above 0.7, are run as variants.')
Q="The movement threshold (65% quantile, M1) is taken per condition; over both conditions together is run as a variant for the claim's seed."
RANK="The worst 10% of epochs are ranked as Supplement, Methods III says, on the activity averaged over time per component. A participant with a single component in the cluster has no SD across components, and the other two measures decide. The ranking used before round 1 is a variant."
V5="Every open point of M5 was run as a variant for all five seeds (200 ms baseline rule, 100 ms shift, baseline from the ERSP epochs, averaging before division, bootstrap test), with 20,000 permutations, FDR 0.05, a cluster-based permutation test (not the paper's) and, for the claim's seed, the other cluster and ICLabel rules."
def dev(c):
    out=[SUB,NUM]
    brain={'rsc','parietal','occipital','brain','joyr','physr','alpha'}
    fig1=c.startswith('fig1e'); eyeneck=('eye' in c or 'neck' in c); rsconly=c in('supp-rsa-rsc','fig3-rsc-difference','fig3-rsc-physr-synchronization')
    if not fig1:
        if not rsconly: out.append(CL)
        if not eyeneck: out.append(IC)
        else: out.append("The eye and neck clusters are not cleaned with ICLabel. Assumed, because the paper counts 14 and 16 participants in them after cleaning, which a rule that keeps brain and other would leave nearly empty.")
        out.append(Q)
    if c.startswith('fig3'): out+=[RANK,V5]
    out.append(SEED)
    if c.startswith('fig2'): out.append(SHARE)
    return out
R,P,N='reproduced','partially_reproduced','not_reproduced'
LOW="No p can be below 1/2001, so FDR 0.01 marks a bin only when 5% of the time-frequency plane has a p that small. The result is a lack of detection and weak evidence against the paper."
E={
'fig1e-rsc-cluster':(P,1,[15,1.13,6.4,489,16.1],"15 participants, 17 components (1.13 per participant), RV 6.4%, spread 489 about the centroid (750 about the ROI), 16.1 from the ROI, centroid 2, -30, 15, 14.1 units from the paper's. By seed (claim's, +1000 to +4000) the centroid is 14.1, 17.2, 15.2, 18.7 and 14.2 units away with 15 or 16 participants; +3000 is over 17.2 and gives not_reproduced. When the 10,000 solutions of the claim's seed are split in ten blocks of 1,000, the best of a block is near enough in five of ten, so much of the spread between seeds comes from the smaller search. Clusters also change with the rounding of the machine. Open question for the authors, whether the decomposition and the rejected channels and segments can be shared."),
'fig1e-parietal-occipital-clusters':(N,0,[14,1.86,29.8,15,1.87,27.3],"The nearest clusters with 14 or more participants are 43.4 units (parietal, RV 29.8%) and 24.7 units (occipital, RV 27.3%) from the paper's centroids. By seed the parietal distance is 43.4, 17.2, 14.6, 37.4 and 14.0, and the occipital 24.7, 22.7, 24.1, 17.25 and 24.5, so the outcome is the same in all five. Both are near enough in one of ten blocks of 1,000 solutions of the claim's seed."),
'fig1e-eye-neck-clusters':(N,1,[14,2.29,16.8,16,2.38,28.0],"The eye cluster (14 participants) is 7.5 units from the paper's centroid. The neck cluster with 14 or more participants is 22.3 units away; one with 13 participants is 17.17 away. By seed, eye 7.5, 8.4, 5.0, 10.2 and 47.2, neck 22.3, 21.0, 10.6, 21.2 and 22.0; seed +2000 gives partially_reproduced. Both are near enough in four of ten blocks of 1,000 solutions of the claim's seed."),
'fig2-neck-amplitude-velocity':(P,1,None,"In physR the amplitude rises in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz. The distance is graded in 4 of those five in physR, and in 5 bands in joyR, where the paper has none. By seed the bands that rise in physR are 7, 8, 9, 7 and 9, and the graded joyR bands 5, 2, 0, 4 and 3; +2000 gives reproduced. The cluster (13 participants) is within 17.2 units in all five seeds. With shuffled velocity bins the claim comes out partially reproduced in 7 of 40 draws and never reproduced."),
'supp-rsa-neck':(N,0,[3.5,4.1,19.9],"Test II 3.5, 4.1 and 19.9% (unpaired 4.0, 4.6, 21.1). Test I by Benjamini-Yekutieli 12.0, 13.2 and 35.6% (paper 92, 28, 94). Over the five seeds 3.3 to 21.7, 0 to 4.1 and 19.5 to 27.3%, with the same outcome, also in every variant. The cluster is within 17.2 units in all five seeds."),
'fig2-eye-amplitude-velocity':(R,1,None,"Theta (4-6.5 Hz) falls with velocity in both conditions (rho -1.00 in physR, -0.59 in joyR) and is graded in both (rho 0.49 and 0.92, 87% of fields significant). By seed theta falls in every one and is graded in joyR in every one, in physR in the claim's seed and +3000 only; the others give partially_reproduced. \"Restricted to\" theta does not hold, 7-9.5 Hz falls too. With shuffled velocity bins the criterion is met in 6 of 40 draws, so the grading part is weak evidence."),
'supp-rsa-eye':(P,1,[19.9,21.4,23.6],"Test II 19.9, 21.4 and 23.6% (unpaired 20.3, 21.7, 24.0), the paper's order. Test I by Benjamini-Yekutieli 42.3, 45.8 and 61.5% (paper 51, 68, 82). By seed (physR, joyR, between) 19.9, 21.4, 23.6; 20.8, 20.9, 24.4; 17.9, 17.9, 20.3; 20.4, 21.1, 25.4; 18.2, 14.2, 24.2%. +2000 and +4000 change the order and give not_reproduced."),
'fig2-brain-amplitude-falls':(R,0,None,"Amplitudes fall in all nine bands in all six combinations of cluster and condition, and in more than half of the bands in every seed (at most 3 bands rise). Occipital cortex in physR, on which the Discussion and the Results disagree, falls in all nine bands. With shuffled velocity bins the criterion is met in 2 of 40 draws. The parietal and occipital clusters are 24.8 and 35.7 units from the paper's centroids. With the plain cluster rule, whose parietal and occipital clusters keep 2 and 4 participants, the claim is partially reproduced. Changed from partially_reproduced after round 1, when the occipital cluster with few brain components was replaced."),
'fig2-joyr-broad-distance':(P,1,None,"In joyR alpha is graded in all three clusters, beta in RSC and occipital cortex, theta in parietal and occipital cortex and not in RSC. By seed partially_reproduced in all but +3000, which gives not_reproduced and whose parietal cluster is frontal (80 units away). With shuffled velocity bins the claim comes out partially reproduced in 13 and reproduced in 3 of 40 draws, so the outcome is weak evidence."),
'fig2-physr-narrow-distance':(P,1,None,"In RSC the band with most significant fields in physR is 7-9.5 Hz (11.35%) and it is graded, in every seed. In parietal cortex it is 4-6.5 Hz with 0.34% of fields. In the check seeds it is 10-12.5 Hz, the paper's band, but not graded except with +3000, which gives reproduced with a cluster 80 units away. RSC theta, named in the Discussion, is graded with 2.81% of fields. With shuffled velocity bins the claim comes out partially reproduced in 18 of 40 draws, so the outcome is weak evidence."),
'fig2-occipital-physr-none':(N,1,None,"4.39% of fields in physR are significant (unpaired 4.77%), above 0.5%. By seed 4.39, 0.22, 0.75, 2.37 and 0.27%, so +1000 and +4000 give reproduced. Largest mean ranked distance 0.72. No seed has an occipital cluster within 17.2 units; the distances are 35.7, 22.7, 24.1, 17.3 and 24.5."),
'supp-rsa-rsc':(P,0,[2.8,9.0,19.1],"Test II 2.8, 9.0 and 19.1% (unpaired 3.3, 9.5, 20.4), the paper's order. Test I by Benjamini-Yekutieli 28.5, 30.3 and 56.8% (paper 52, 62, 65). Over the five seeds 2.8 to 7.6, 8.9 to 12.2 and 18.5 to 20.3%. Same outcome in every seed and variant."),
'supp-rsa-parietal':(P,0,[0.1,30.5,43.2],"Test II 0.1, 30.5 and 43.2% (unpaired 0.1, 31.9, 44.8), the paper's order with other sizes. Test I by Benjamini-Yekutieli 6.9, 44.7 and 60.5% (paper 33, 44, 67). By seed (physR, joyR, between) 0.1, 30.5, 43.2; 2.3, 18.2, 32.9; 0.7, 20.1, 21.5; 5.2, 10.2, 12.8; 2.3, 21.6, 32.4%. Same outcome in every seed and variant, also in the three seeds whose cluster is within 17.2 units (+1000, +2000, +4000). The claim's seed has one 24.8 units away with 12 participants."),
'supp-rsa-occipital':(P,0,[4.4,28.2,38.0],"Test II 4.4, 28.2 and 38.0% (unpaired 4.8, 28.8, 38.6), the paper's order. Test I by Benjamini-Yekutieli 48.5, 73.1 and 77.0% (paper 39, 72, 80). By seed (physR, joyR, between) 4.4, 28.2, 38.0; 0.2, 27.9, 40.0; 0.7, 30.9, 41.6; 2.4, 30.7, 37.0; 0.3, 31.5, 42.8%. Same outcome in every seed and variant. The cluster is 35.7 units from the paper's centroid with 15 participants. Changed from not_reproduced after round 1, when the occipital cluster with few brain components was replaced."),
'fig3-neck-ersp':(N,0,None,"No significant bin at FDR 0.01 in the claim's seed (smallest corrected p 0.0134 in joyR, 0.123 in physR). joyR theta -0.38, alpha -0.12, 13 to 60 Hz +0.13 dB. physR 3 to 10 Hz +0.58 and 10 to 60 Hz +0.20 dB. Same outcome in all five seeds, all with a cluster within 17.2 units. With +2000, the nearest (10.6 units), joyR has significant bins in all three ranges but not the order of the means; with 20,000 permutations, the 100 ms shift or FDR 0.05 it gives partially_reproduced, as does the claim's seed with the plain cluster rule. "+LOW),
'fig3-eye-ersp':(N,0,None,"joyR theta -0.44, alpha -0.22, 13 to 60 Hz -0.11 dB, no significant bin (smallest corrected p 0.023). physR theta +1.49 and alpha +1.06 dB, alpha significant at FDR 0.01 with three check seeds. physR 22 to 30.5 Hz +0.14 dB, no significant bin in any seed. Same outcome in all seeds and in all variants of the claim's seed. At FDR 0.05 the check seeds give reproduced (+1000) or partially_reproduced. "+LOW),
'fig3-rsc-difference':(N,0,None,"joyR minus physR is -0.14 dB in theta, -0.96 in 8 to 30 Hz and -0.20 in 30 to 60 Hz, so the alpha and beta part has the paper's sign, but no bin passes FDR 0.01 (smallest corrected p 0.034; 0.018 to 0.039 over the seeds). The smallest possible p is reached in 1.5% of the plane, where 5% is needed. At FDR 0.05 and with a cluster-based permutation test the 8 to 30 Hz difference is significant in all five seeds, which would be partially_reproduced. Over the seeds 8 to 30 Hz is -0.96 to -0.69 dB. The outcome follows the paper's test and is a lack of detection."),
'fig3-parietal-occipital-difference':(P,0,None,"joyR minus physR in 8 to 30 Hz is -1.72 dB (parietal, no significant bin, smallest corrected p 0.016) and -1.13 dB (occipital, 16% of bins significant), the paper's sign. Same outcome in all five seeds, through the occipital cluster. The bootstrap test gives not_reproduced; FDR 0.05 and the cluster-based test give reproduced. The clusters are 24.8 and 35.7 units from the paper's centroids, and no seed has both within 17.2. Theta is -1.05 and -0.64, 30 to 60 Hz -0.21 and -0.30 dB. Changed from blocked after round 1, since the occipital cluster now keeps 15 participants."),
'fig3-rsc-physr-synchronization':(N,0,None,"physR theta +0.22, alpha +0.93, 13 to 30 Hz +0.48 and 8 to 30 Hz +0.67 dB, all with the paper's sign, and no significant bin in any seed or variant, the cluster-based test and FDR 0.05 included (smallest corrected p 0.067). Over the seeds theta is +0.22 to +0.27 and 8 to 30 Hz +0.40 to +0.67 dB. "+LOW),
'fig3-parietal-joyr':(P,1,None,"In the rotation 3 to 9 Hz -1.32 dB (41% of bins significant), 13 to 30 Hz -1.39 (66%) and 30 to 60 Hz -0.14 dB (3%). Theta +0.44 dB between sphere and movement onset, not significant; that window is 3% of the plane, too small for this test. The four check seeds give not_reproduced with no significant bin, among them the three whose cluster is within 17.2 units (3 to 9 Hz -0.59, -0.24 and -0.66 dB). The claim's seed has one 24.8 units away with 12 participants, and gives not_reproduced with 20,000 permutations, the bootstrap test or the plain cluster rule. The outcome is fragile. Changed from not_reproduced after round 1, with the new cluster."),
'fig3-parietal-physr':(N,0,None,"Before movement onset theta +0.37 and alpha +0.01 dB, in the rotation alpha +0.32 and 13 to 30 Hz +0.13 dB, no significant bin. In the three seeds whose cluster is within 17.2 units the means follow the paper (theta +1.20 to +1.36 and alpha +0.95 to +1.12 dB before onset, alpha +1.03 to +1.49 and 13 to 30 Hz +0.68 to +1.13 dB after it) without a significant bin at FDR 0.01; with +1000 and +4000 the cluster-based test and FDR 0.05 give reproduced. "+LOW),
'fig3-occipital-joyr':(N,1,None,"In the rotation theta -0.77, alpha -1.06 and 13 to 60 Hz -0.49 dB, and theta +0.54 dB before it, the paper's pattern, with no significant bin (smallest corrected p 0.027). By seed not_reproduced, partially_reproduced, reproduced, not_reproduced and reproduced, with alpha at -1.06, -1.80, -1.57, -1.48 and -1.73 dB. At FDR 0.05 the claim's seed gives reproduced, with the cluster-based test partially_reproduced. Its cluster (15 participants) is 35.7 units from the paper's centroid, the farthest of the five. Changed from blocked after round 1, since the occipital cluster now keeps enough participants. "+LOW),
'fig3-occipital-physr':(N,0,None,"Theta in the middle half of the rotation is -0.26 dB, alpha +0.15 and gamma +0.14 dB in the rotation, and no bin is significant (smallest corrected p 0.19). Same outcome in all five seeds, with theta at -0.26 to -0.38 dB. With the cluster-based test +2000 and +4000 give partially_reproduced. Changed from blocked after round 1, since the occipital cluster now keeps 15 participants. "+LOW),
'fig3-alpha-desync-joyr':(N,0,None,"Alpha (8 to 12 Hz) is -0.24 dB in RSC, -1.68 in the parietal and -1.06 in the occipital cluster, the paper's order, and no bin passes FDR 0.01 (smallest corrected p 0.107, 0.011 and 0.016). In the check seeds the occipital decrease is significant and the parietal one is not. At FDR 0.05 and with the cluster-based test the claim's seed gives partially_reproduced. Same outcome in all five seeds and with alpha as 7 to 12.5 Hz. "+LOW),
'fig3-no-alpha-desync-physr':(R,0,None,"No significant negative alpha bin in any cluster or seed, with 8 to 12 or 7 to 12.5 Hz. Alpha is +0.93 dB in RSC, +0.32 in parietal and +0.15 in occipital cortex; over the seeds occipital alpha is -0.05 to +0.18 dB. For RSC and parietal cortex the positive means support the absence, for occipital cortex it is a lack of detection with a test of little power. With the cluster-based test +2000 and +4000 have significant negative occipital bins and would give not_reproduced. Changed from blocked after round 1, since the occipital cluster now keeps 15 participants."),
}
for c,(out,ss,me,no) in E.items():
    o=O[c]; old=o['outcome']
    n={'claim':c,'outcome':out,'notebook':'eeg.ipynb','output':'claim:'+c}
    if me: n['measured']=me
    n['notes']=no; n['deviations']=dev(c); n['assumed']=True
    if ss: n['seed_sensitive']=True
    o.clear(); o.update(n)
o=O['supp-relative-flip-110']
o['notes']="Crossing for physR clockwise, physR anti-clockwise, joyR clockwise and joyR anti-clockwise, wrapped errors with fillers. By the median 127.1, 95.8, 108.7 and 101.9 degrees, by the mean 110.2, 97.8, 128.5 and 105.5, each with two within 11 of 110. Two are within tolerance in all 16 readings. With categories that hold their lower edge the count is two, or three in one of 16 readings. In physR clockwise the median first turns negative at 115 and is +0.3 at 125, which puts the last crossing at 127. No single value is given as measured, since there are four."
o['deviations'].append("The 10 degree categories hold their upper edge, (20, 30] and so on. Supplement Figure 2 shows data at 25 degrees, where only the 30 degree trials can fall. The other edge is shown as a variant.")
O['supp-velocity-bins']['notes']=O['supp-velocity-bins']['notes'].replace("That is a hypothesis and a question for the authors.","That factor was looked for after the mismatch was seen and nothing in the paper supports it, so it is a conjecture and a question for the authors.")
assert "conjecture" in O['supp-velocity-bins']['notes']
# findings text that describes revised assumptions
for f in d['findings']:
    if f['statement'].startswith('How were the parietal, occipital'):
        f['statement']=('How were the parietal, occipital, eye and neck clusters picked in the solution optimised for RSC, and how was the ICLabel threshold of 0.7 for "brain" and "other" applied? It was assumed that the cluster near each printed centroid was meant, and that a component was kept when its summed brain and other score was above 0.7, as the toolbox does. Were the eye and neck clusters cleaned too? It was assumed that they were not.')
    if f['statement'].startswith('Can the authors share the cleaned EEG'):
        f['statement']=f['statement'].replace("and with small details of the decomposition","and with the rounding of the decomposition")
        assert 'rounding' in f['statement']
# ---------------- verification round 1
V=dict([
('fig1d-physr-smaller-error',(R,"F(1,18) = 25.9 to 32.5, p < 1e-4 in all 8 readings. physR is lower in 19 of 19 (cell 22).","No change.")),
('fig1d-eccentricity-effect',(R,"F about 26, p about 1e-5, largest error at 135 degrees (cell 24).","No change.")),
('fig1d-interaction',(R,"p = 0.012 to 0.034 in all readings (cell 26).","No change.")),
('fig1d-error-by-eccentricity',(R,"6/6 means within tolerance, all Wilcoxon p < 1e-5. SDs also match (cell 28).","No change.")),
('fig1d-joyr-increases',(R,"Means rise. All three tests pass 0.05/3 in every reading. At 0.05/9, 90 vs 135 fails narrowly (0.0062) with the wrapped absolute 3 SD rule and passes with the signed rule (0.0053) (cell 30).","No change. The dependence on the number of comparisons is in the notes.")),
('fig1d-physr-135-only',(R,"Both p < 3e-5 (cell 32).","No change.")),
('fig1d-physr-45-90-same',(R,"p = 0.066 to 0.16, mean difference about 1 degree (cell 32).","No change.")),
('supp-relative-eccentricity',(R,"+6.50 and -6.53 (tolerance 0.67), p about 4e-6. This needs the wrapped error; unwrapped gives +7.74 at 45 degrees (cell 35).","No change of outcome. For the check it asked for on the direction of positive yaw, the data check now prints the signed outward turn. Yaw rises in 99.9% (physR) and 99.4% (joyR) of clockwise trials and in 0.0% and 0.3% of anti-clockwise ones.")),
('supp-relative-direction',(R,"p = 0.0096 to 0.016, clockwise more positive (cell 37).","No change. The sign of yaw it rests on is now shown in the data check.")),
('supp-relative-interactions',(R,"Both p < 0.05 in all wrapped readings. The 3-way effect fails in the two unwrapped signed-rule readings (0.08) (cell 39).","No change.")),
('supp-relative-joyr-larger',(R,"Only under reading (b)(i): cw 45 p = 0.0056, acw 135 p = 0.0019, threshold 0.0083. The cells named in the text show nothing (p = 0.24, 0.54) (cell 41).","No change.")),
('supp-relative-flip-110',(P,"2/4 or 3/4 crossings within 110 +- 11 (cell 43). Decade categories use an unstated bin edge that contradicts the paper's figure. Supplement Figure 2 shows data at 25 degrees, which requires 30 to fall there, i.e. (20,30]. The count of 2 to 3 of 4 could change either way (B3).","Fixed. Categories now hold their upper edge, as the figure needs, and the former edge is a variant. The count is 2 of 4 in all 16 readings with the new edge. The medians and means per category that it asked for are printed. Outcome unchanged.")),
('supp-reaction-time',(R,"0.479 and 1.134 s, F = 71.2 (cell 47).","No change.")),
('supp-reaction-time-no-direction',(R,"Direction p = 0.79, interaction p = 0.077. The toolbox-threshold variant gives an interaction (p = 0.007), but its trial counts do not fit the paper (cell 49).","No change.")),
('supp-velocity-bins',(N,"Durations match (3.80, 3.98 s), but 0/10 edges do in the main reading. The toolbox threshold gives 5/10 with durations of about 1.6 s (cell 51). The \"joyR times 1.5\" explanation is post hoc; nothing in the paper supports it. It must stay a conjecture (B10).","Outcome unchanged. The conclusion and the notes now call the factor a conjecture that was looked for after the mismatch was seen.")),
('supp-presence',('blocked',"No questionnaire data in the archive. The OpenNeuro API lists 602 files for 1.1.0, with no questionnaire, phenotype, derivative or sourcedata file. No part of the three claims can be tested.","No change.")),
('supp-sickness-increase',('blocked',"As above: no questionnaire data in the archive.","No change.")),
('supp-sickness-same',('blocked',"As above: no questionnaire data in the archive.","No change.")),
('fig1e-rsc-cluster',(P,"14 participants, centroid 9.3 units away. Ratio 1.43, RV 7.5% and spread 609 are out. Three of four other seeds fail (cell 8). Clustering is unstable, and the check seeds use 1,000 solutions, not 10,000, so part of the spread may come from that (B5).","Outcome unchanged. A new section ranks the claim's 10,000 solutions in ten blocks of 1,000. The best of a block is near enough in five of ten, so the smaller search explains much of the spread. Five searches of 10,000 would not fit the time limit. The residual variance no longer includes the out-of-head penalty (B12). ICA iterations and gradients and a recovery test with simulated dipoles are printed, as it asked (median error 5 to 6 mm at 10% noise, about 11 mm at 25%).")),
('fig1e-parietal-occipital-clusters',(N,"Qualifying clusters are 20.4 and 33.8 units away (limit 17.2). Seeds +2000 and +4000 are partial (cell 10).","Outcome unchanged, now the same in all five seeds.")),
('fig1e-eye-neck-clusters',(N,"Eye is 9.8 away, neck 23.0. All seeds fail (cell 12).","Outcome unchanged. Seed +2000 is now partially reproduced.")),
('fig2-neck-amplitude-velocity',(P,"The amplitude part holds (5 bands rise), but two joyR bands are graded. Seeds +2000 to +4000 give reproduced (cell 18). In the main seed \"parietal\" and \"neck\" are the same cluster (B1). On pure noise, the grading rule marked about 40% of bands as graded (B9).","Each source now gets a cluster of its own, and the neck cluster is within 17.2 units in all five seeds. Outcomes are listed for the seeds whose clusters are near enough. A test with shuffled velocity bins is added for every fig2 claim; about 4 of 9 neck bands count as graded by chance. Outcome unchanged.")),
('supp-rsa-neck',(N,"6.1 / 0.8 / 23.2% against 39 / 0 / 30%. The order is wrong in every seed (cell 20).","Outcome unchanged, with a neck cluster that is no longer the parietal one.")),
('fig2-eye-amplitude-velocity',(P,"Theta amplitude falls (rho -1.00, -0.43). Distance is graded in joyR only (cell 22).","Disagreement kept. With the processor instructions fixed, theta is graded in physR too (rho 0.49) with the claim's seed, and the criterion then gives reproduced. Three of four check seeds give the verifier's outcome, so the outcome is marked seed-sensitive. Shuffled velocities meet the criterion in 6 of 40 draws, and the conclusion says the grading part is weak evidence.")),
('supp-rsa-eye',(P,"20.5 / 21.8 / 25.7%: right order, two values out (cell 24).","No change.")),
('fig2-brain-amplitude-falls',(R,"6/6 combinations in every seed (cell 26).","Changed to reproduced. The occipital cluster that gave the earlier outcome holds mostly artefact components and is no longer used. All five seeds agree.")),
('fig2-joyr-broad-distance',(P,"Alpha is graded in all three clusters. RSC theta is not, in any seed (cell 28). \"Graded\" bands with rho 0.03 to 0.15 carry little evidence; this is a limit of the criterion, not a coding error (B9).","Outcome unchanged. With shuffled velocity bins it comes out partially reproduced in 13 and reproduced in 3 of 40 draws, and the conclusion says so.")),
('fig2-physr-narrow-distance',(N,"Top bands are 28-30.5 Hz (RSC) and 4-6.5 Hz (parietal) (cell 30).","Disagreement kept. With the processor instructions fixed, the RSC top band is 7-9.5 Hz and graded in every seed, which the criterion counts as partially reproduced. The parietal part fails as the verifier found. Shuffled velocities give the same outcome in 18 of 40 draws, and the conclusion calls it weak evidence.")),
('fig2-occipital-physr-none',(N,"1.05% of fields against a limit of 0.5%; 0.65 to 6.9% over seeds. A near miss (cell 32). The occipital cluster used downstream does not meet M4, with 13 participants, below the 14 required (B4).","Outcome unchanged. The occipital cluster now has 15 participants after cleaning in the claim's seed, and is 35.7 units from the paper's centroid, which the conclusion states.")),
('supp-rsa-rsc',(P,"2.0 / 10.9 / 22.2%: order right, values out (cell 34).","No change.")),
('supp-rsa-parietal',(N,"3.9 / 2.6 / 20.5%, wrong order. The other four seeds are partial (cell 36).","Disagreement kept. With a parietal cluster that is no longer the neck one, the order is the paper's in all five seeds and in every variant, which the criterion counts as partially reproduced.")),
('supp-rsa-occipital',(P,"1.0 / 29.7 / 37.5%, order right (cell 38).","Changed to partially reproduced, with the new occipital cluster. All five seeds agree.")),
('fig3-neck-ersp',(N,"No FDR-significant bins in the main seed. Seed +2000 is partial and +3000 reproduced (cell 42). The neck cluster is within 17.2 units only in those two seeds, so the \"not reproduced\" outcomes are weak evidence against the paper (B1).","Outcome unchanged. The neck cluster is now within 17.2 units in all five seeds, and all give not reproduced. The conclusion describes the result as a lack of detection with low power (B2).")),
('fig3-eye-ersp',(N,"joyR has no significant bins. physR high beta has none (cell 44).","Outcome unchanged. Described as low power.")),
('fig3-rsc-difference',(N,"Right sign (-0.99 dB, 8-30 Hz), no significant bins, smallest q 0.037 (cell 46). The testability check ignores FDR; the share of bins that must sit at the smallest possible p is 5% of the plane for 12 or more participants, and the fig3 null results should be described as low power (B2).","Outcome unchanged, since the criterion names the paper's test. Each fig3 claim now prints the share of the plane that FDR needs and the share at the smallest p. The former testability rule is gone. A cluster-based permutation test and 20,000 permutations are added as variants, as it suggested. With the first the 8 to 30 Hz difference is significant in all five seeds, and the conclusion says the effect is likely there.")),
('fig3-parietal-occipital-difference',(N,"Right sign (-1.02, -1.47 dB), no significant bins. Two seeds are partial through occipital (cell 48).","Changed from blocked to partially reproduced, and the disagreement is recorded. The occipital cluster now keeps 15 participants and has significant bins from 8 to 30 Hz, in all five seeds.")),
('fig3-rsc-physr-synchronization',(N,"Positive means, smallest q 0.20 (cell 50).","Outcome unchanged. Described as low power.")),
('fig3-parietal-joyr',(N,"No significant bins (cell 52).","Changed to partially reproduced, so the outcome now differs from the verifier's. With the new parietal cluster the desynchronization is significant in both ranges in the claim's seed. None of the four check seeds shows it, among them the three with a cluster within 17.2 units, so the conclusion calls the outcome fragile and it is marked seed-sensitive.")),
('fig3-parietal-physr',(N,"Positive means (+1.25 dB alpha), none significant (cell 54).","Outcome unchanged. The conclusion gives the seeds with a cluster near enough, whose means follow the paper, and describes the result as low power.")),
('fig3-occipital-joyr',(P,"Broad desynchronization (82 / 71 / 41% of bins). The early theta rise is not significant (cell 56). The pre-movement theta window is only 2.7% of the plane, so an isolated early burst cannot pass (B2).","Changed from blocked to not reproduced, and the disagreement is recorded. With the claim's seed the same desynchronization is present in the means and misses FDR 0.01 (smallest corrected p 0.027). Two check seeds give reproduced and one partially reproduced, so the outcome is marked seed-sensitive. The size of the early window is stated.")),
('fig3-occipital-physr',(N,"Theta is -0.45 dB mid-rotation, no significant bins (cell 58).","Changed from blocked to not reproduced, since the occipital cluster now keeps 15 participants.")),
('fig3-alpha-desync-joyr',(N,"Occipital only. Parietal is -0.05 dB and not significant (cell 60).","Outcome unchanged. Parietal alpha is now -1.68 dB and misses FDR 0.01 (0.011).")),
('fig3-no-alpha-desync-physr',(R,"No negative significant bins in any seed or variant. RSC and parietal means are positive. Occipital (-0.13 dB) is only a non-detection (cell 62).","Changed from blocked to reproduced. The conclusion says that the occipital part is a lack of detection, and that the cluster-based test finds negative occipital bins in two check seeds.")),
])
orig={o['claim']:o['outcome'] for o in yaml.safe_load(open(base))['outcomes']}
assert set(V)==set(orig) and len(V)==43
d.pop('verifications',None)
ver=[dict(date='2027-01-01',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 reviewed=("The first executed notebooks with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. Its report is transcripts/gramann-2021/verifier-1-report.md. It tested the ANOVA, the movement detector, infomax, k-means, the spectrograms, the noise RDM and the RSA on synthetic data, and queried the archive's file list. It did not run the head model, the dipole fits or ICLabel. "
 "Agreement is with the outcome the record held at the time. The EEG numbers in the executed copy it read differ from those of that record, because the clusters change with the rounding of the machine; the helper now fixes the processor instructions. Its remaining points were answered as follows. ICLabel cleaning under one reading only (B6): the rule is now the one in the authors' toolbox, with two variants. Epoch ranking (B8): now follows Supplement, Methods III. Open points not run (B11): the quantile over both conditions is run for the EEG claims, and the M5 variants for all five seeds. Undisclosed steps and wording (B7, B12): corrected in the text."),
 results=[dict(claim=c,agrees=v[0]==orig[c],outcome=v[0],reason=v[1],response=v[2]) for c,v in V.items()])]
out={}
for k,v in d.items():
    out[k]=v
out['verifications']=ver
order=list(out)
open(p,'w').write(yaml.safe_dump(out,sort_keys=False,width=105,allow_unicode=True))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes'])); print([c for c,v in V.items() if v[0]!=orig[c]])
print('now differ from verifier:',[c for c,v in V.items() if v[0]!=O[c]['outcome']])
E
uv run -q --with pyyaml python $TMPDIR/dev/rec.py; grep -n "—\|rather" attempts/gramann-2021-01.yaml | head; git diff --stat; python - <<'E'
s=open('attempts/zhuang-2025-01.yaml').read(); import re
print(re.findall(r'^(\w+):',s,re.M))
E
```

```
Fri Jan  1 21:46:06 UTC 2027
Installed kernelspec registry-gramann-2021 in executed/gramann-2021/.venv/share/jupyter/kernels/registry-gramann-2021
0 error(s)
pass  behaviour.ipynb  (48 s)
pass  eeg.ipynb  (2514 s)
Fri Jan  1 22:29:12 UTC 2027
```

```
Counter({'reproduced': 16, 'not_reproduced': 13, 'partially_reproduced': 11, 'blocked': 3})
['fig2-eye-amplitude-velocity', 'fig2-brain-amplitude-falls', 'fig2-physr-narrow-distance', 'supp-rsa-parietal', 'supp-rsa-occipital', 'fig3-parietal-occipital-difference', 'fig3-occipital-joyr', 'fig3-occipital-physr', 'fig3-no-alpha-desync-physr']
now differ from verifier: ['fig2-eye-amplitude-velocity', 'fig2-physr-narrow-distance', 'supp-rsa-parietal', 'fig3-parietal-occipital-difference', 'fig3-parietal-joyr', 'fig3-occipital-joyr']
 attempts/gramann-2021-01.yaml        | 1548 ++++++++++++++++++++++++----------
 entries/gramann-2021/README.md       |   20 +-
 entries/gramann-2021/behaviour.ipynb |   38 +-
 entries/gramann-2021/eeg.ipynb       |  344 +++++---
 entries/gramann-2021/entry.yaml      |    2 +-
 entries/gramann-2021/spotrot.py      |  205 +++--
 6 files changed, 1511 insertions(+), 646 deletions(-)
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications', 'findings_review']
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the author of reproduction attempt `gramann-2021-01` (entry `entries/gramann-2021`) in ` (branch `attempt/gramann-2021`). An independent verifier reviewed it in round 1 (`transcripts/gramann-2021/verifier-1-report.md`). The task is the round-1 revision (`author-revise-1`), following `docs/protocol.md` step 6 (protocol `pilot-21`):
- For each point of the report: fix it, or say why not. Add any output/plot asked for, and look at each plot added or changed.
- Where the verifier disagrees with an outcome: change it and say why, or keep it and record the disagreement. Round 1 revision MAY change outcomes (round 2 may not).
- Re-run with `python tools/entry.py all entries/gramann-2021` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/gramann-2021-01.yaml`: for each claim `agrees`, the outcome the verifier would give, its reason in its own words (quote/close paraphrase, add nothing), and `response` (what I changed). (Round-level `findings` reviews are only for round 2.)
- Keep findings in order, add new ones at the end.
- Final message: a short report with what changed in the outcomes, what I added or corrected, and anything not done and why.

Constraints: do not commit or push. Do not change a claim's statement, expected values or criterion. Claims-file misreadings go to `questions/gramann-2021.yaml` (the verifier found none, so no file needed). Plain prose: no em dashes, never the word "rather"; YAML plain scalars must not contain ": ". Run every command in the foreground. Time a subset before long commands.

**Time:** run started 20:13 UTC, hard stop 01:13 UTC; at **00:28 UTC stop analysing and finish**. Last clock: 21:45:43 UTC. Check `date -u` between steps.

## 2. Key Technical Concepts
- EEG chain: infomax ICA, dipole fits, ICLabel, 50-cluster k-means (10,000 solutions for the main seed, 1,000 for each of 4 check seeds), ERSP permutation tests with FDR 0.01, RSA. Seeds are `zlib.crc32("gramann-2021/<claim>")` +0/+1000/.../+4000.
- Clusters depend on rounding, i.e. on the CPU. The executed copy the verifier read gave different clusters from my record. On this machine (AMD EPYC 7763, no AVX-512) cluster distances match my original record. Instruction set now pinned.
- Round 1 is not binding in `tools/entry.py check` (only rounds 2+ constrain outcomes). I decided: `agrees` = the verifier's outcome equals the outcome my record held when it was reviewed (the old record), with `response` stating the outcome now.

## 3. Files and Code Sections

**`entries/gramann-2021/spotrot.py`** (edited):
- env pins: `OPENBLAS_CORETYPE=Haswell`, `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"`, `NUMBA_CPU_NAME=haswell`, `NUMBA_CPU_FEATURES`.
- `electrode_matrix`; `fit_dipoles` returns (pos, rv without the out-of-head penalty, share touching the bound); `dipole_recovery`, `_recovery_job`; log has `outside`.
- `epoch_sets`/`cluster_ersp`: epoch ranking now per Supplement Methods III (time average per component, SD/Mahalanobis/mean across components); old ranking is variant `rank_time`.
- `solution_scores` split from `repeated_clustering`.
- `count_clean`, `pick_all(tab, ranked, strict)` replaces `pick` (distinct clusters, closest pair first, ≥14 within 17.2 first, otherwise nearest ≥10, parietal/occipital counted after ICLabel cleaning; `strict` = plain M4 rule).
- `members(..., rule="sum")`: toolbox rule brain+other summed > 0.7 (BP `AMICA_processing/bemobil_clean_with_iclabel.m`, commit 4161fd5f); variants `either`, `artefact`.
- `cluster_mask` (cluster-based permutation), `ersp_maps(..., n=2000, clust=False)`, `_ersp_job` takes a kwargs dict, `_group_job` takes a variants list, `_null_job` (shuffled velocity bins).

**`entries/gramann-2021/behaviour.ipynb`** (edited): signed outward turn printed in the sanity cell; `decades` with upper-edge bins (20,30] as main and lower-edge as variant, angles per category and medians/means printed; flip-110 and velocity-bins conclusions reworded.

**`entries/gramann-2021/eeg.ipynb`** (edited): convergence and recovery output, cell on number of solutions (10 blocks of 1,000), new cluster-choice cell and table, `ALT` variants (`artefact`, `either`, `n14`, `q_both`), null draws (40), outcomes for seeds with clusters within 17.2, all M5 variants for all seeds, `perm20k`, `clust`, power printout, no more blocking by participant count; all markdown/conclusions/summary rewritten.

**`entries/gramann-2021/README.md`, `entry.yaml`** (edited): outcome table, text, runtime 40 min. README has two over-long lines (cosmetic; editing it changes the run hash).

**`attempts/gramann-2021-01.yaml`**: NOT yet edited. `yaml.safe_dump` with sort_keys=False at widths 100/104/105/106/110 does not round-trip it byte for byte (formatting only). Each outcome has claim, outcome, notebook, output, measured, notes, deviations, assumed, seed_sensitive, blocked_by.

Dev files (mine, in `$TMPDIR/dev` = `/tmp/claude-1001/dev`): `nbedit.py` (NB helper: find/tag/rep/ins/set/save), `runeeg.py` (runs the eeg notebook with cached `RL.pkl`, `SOL.pkl`, `got.pkl`; ~10.5 min), `runcell.py`, `out.txt` (latest full dev output, source of all numbers), `out1.txt` (earlier), `fig_*.png`, `txt.py`, `eeg.orig.ipynb`. `/tmp/claude-1001/show.py <nb> a b so` prints notebook cells; `supp.txt` is the supplement text.

Nothing was changed that is outside my own entry; no commits.

### New outcomes (dev run) with old record → now, verifier's outcome in brackets
Behaviour outcomes are all unchanged and equal the verifier's (fig1d 7 R; supp-relative 4 R + flip-110 P; RT 2 R; velocity-bins N; 3 blocked `data_missing`).
- fig1e-rsc P→P ss [P]; fig1e-parietal-occipital N→N [N]; fig1e-eye-neck N→N ss [N]
- fig2-neck P→P ss [P]; supp-rsa-neck N→N [N]; fig2-eye R→R ss [P]; supp-rsa-eye P→P ss [P]; fig2-brain P→R, not ss [R]; fig2-joyr-broad P→P now ss [P]; fig2-physr-narrow P→P now ss [N]; fig2-occipital-none N→N ss [N]; supp-rsa-rsc P→P [P]; supp-rsa-parietal P→P [N]; supp-rsa-occipital N→P, not ss [P]
- fig3-neck N→N [N]; fig3-eye N→N [N]; fig3-rsc-difference N→N [N]; fig3-parietal-occipital-difference blocked→P, not ss [N]; fig3-rsc-physr-sync N→N [N]; fig3-parietal-joyr N→P ss [N]; fig3-parietal-physr N→N [N]; fig3-occipital-joyr blocked→N ss [P]; fig3-occipital-physr blocked→N [N]; fig3-alpha-desync-joyr N→N [N]; fig3-no-alpha-desync-physr blocked→R [R]

Totals now: 16 reproduced, 11 partial, 13 not, 3 blocked. Seed-sensitive EEG claims listed: 10 (rsc, eye-neck, fig2-neck, fig2-eye, rsa-eye, joyr-broad, physr-narrow, occipital-none, parietal-joyr, occipital-joyr). **The README says "Nine of the EEG outcomes differ between seeds": must be corrected to ten** (before the clean run).

Verifier counts: 15 R, 9 P, 16 N, 3 B.

### Key numbers for the record (main seed; by seed +0..+4000)
- Flip-110, upper edge, wrapped, abs, fillers (physR cw, physR acw, joyR cw, joyR acw): median 127.1, 95.8, 108.7, 101.9; mean 110.2, 97.8, 128.5, 105.5; 2/4 in all 16 readings; lower edge 2/4, 3/4 in one. Signed turn: clockwise positive in 99.9%/99.4% of trials, anti-clockwise 0.0%/0.3%.
- ICA: 17 of 19 stopped by tolerance (sub-06 0.0057, sub-12 0.0065). Interpolated 22.5 (SD 14.7), 20.0 (SD 10.0) without sub-18. Recovery: median 5.2-6.1 mm at 10% noise, 10.7-11.1 at 25%; 90th percentile 14-30.
- RSC: 15 participants, 1.13, RV 6.4, spread 489 (750), distance 16.1; centroid distances 14.1, 17.2, 15.2, 18.7, 14.2.
- Parietal (qualifying) 14, 1.86, 29.8%, 43.4 away; occipital 15, 1.87, 27.3%, 24.7; by seed parietal 43.4, 17.2, 14.6, 37.4, 14.0; occipital 24.7, 22.7, 24.1, 17.25, 24.5. Eye 14, 2.29, 16.8%, 7.5; neck 16, 2.38, 28.0%, 22.3; eye 7.5, 8.4, 5.0, 10.2, 47.2; neck 22.3, 21.0, 10.6, 21.2, 22.0. Blocks of 1,000: near in 5/10 (RSC), 1/10 (parietal+occipital), 4/10 (eye+neck).
- Clusters used downstream, participants after cleaning / distance: rsc 14,15,15,15,14 / 14.1,17.2,15.2,18.7,14.2; parietal 12,12,10,12,13 / 24.8,17.2,14.6,80.3,14.0; occipital 15,14,16,14,15 / 35.7,22.7,24.1,17.3,24.5; eye 14,14,15,14,12 / 7.5,8.4,5.0,10.2,10.6; neck 13,11,15,13,12 / 17.2,13.9,10.6,17.2,14.2. Old occipital pick keeps 4 participants under the sum rule.
- RSA test II (physR, joyR, between): neck 3.5, 4.1, 19.9 (unpaired 4.0, 4.6, 21.1; test I BY 12.0, 13.2, 35.6); eye 19.9, 21.4, 23.6 (20.3, 21.7, 24.0; BY 42.3, 45.8, 61.5); rsc 2.8, 9.0, 19.1 (3.3, 9.5, 20.4; BY 28.5, 30.3, 56.8); parietal 0.1, 30.5, 43.2 (0.1, 31.9, 44.8; BY 6.9, 44.7, 60.5); occipital 4.4, 28.2, 38.0 (4.8, 28.8, 38.6; BY 48.5, 73.1, 77.0). By-seed values are in `out.txt`.
- Occipital-none: 4.39% (unpaired 4.77), seeds 4.39, 0.22, 0.75, 2.37, 0.27; largest mean ranked distance 0.72.
- Shuffled bins (40 draws): neck P 7; eye R 6, P 15; brain R 2, P 26; joyr-broad R 3, P 13; physr-narrow P 18. Graded bands about 4-5 of 9 by chance.
- fig3 dB (main): neck joyR theta -0.38, alpha -0.12, 13-60 +0.13, physR 3-10 +0.58 (min q 0.013/0.123); eye joyR -0.44, -0.22, -0.11, physR theta +1.49, alpha +1.06, 22-30.5 +0.14; RSC diff -0.14, -0.96, -0.20 (min q 0.034; range 0.018-0.039); parietal/occipital diff 8-30 Hz -1.72 / -1.13 (occipital 16% significant; min q 0.016 / 0.0086); RSC physR theta +0.22, alpha +0.93, 8-30 +0.67 (min q 0.067); parietal joyR 3-9 -1.32 (41%), 13-30 -1.39 (66%), early theta +0.44 (min q 0.0071); parietal physR alpha +0.32, beta +0.13; occipital joyR -0.77, -1.06, -0.49, early theta +0.54 (min q 0.027; seeds N, P, R, N, R); occipital physR mid theta -0.26, gamma +0.14; joyR alpha rsc -0.24, parietal -1.68, occipital -1.06; physR alpha +0.93, +0.32, +0.15.
- FDR power: floor p 1/2001, so ≥5% of the plane is needed.
- Epochs: baseline 111.2/129.1, ERSP 96.8/116.1, velocity 100.0/106.4.

## 4. Errors and fixes
- Dev harness imported matplotlib before the thread limits were set: 4 workers oversubscribed (23 min). Fixed by setting thread env vars first (10.5 min). Artefact of the harness only.
- Pickling a lambda in the harness: replaced by a function.
- First assignment rule (minimum sum) gave seed +3000's occipital cluster to parietal; changed to closest pair first. This changed only seed +3000 (its parietal cluster is now 80 units away, frontal; disclosed in the notebook).
- System notes repeated several times: make slow commands finish sooner, run independent parts in parallel in one tool call, still run all needed checks, do not overload the machine, measuring scripts about a minute unless longer is needed.

## 5. Problem Solving / checks run
- `behaviour` cells run in dev: pass. Full eeg notebook run in dev twice with cached decomposition and clustering: completed without error.
- `tools/entry.py check` after the text edits: **0 error(s)** (run via `uv run -q --with pyyaml --with nbformat --with jsonschema --with requests python tools/entry.py check entries/gramann-2021`).
- grep for "rather" and em dashes in entry files: no hits.
- Samples per squared channel computed: 14.5 to 57.2. **The eeg notebook's text (cell after the sanity cell) says "11 to 65 samples per squared channel": wrong, change to "15 to 57".**
- Plots viewed: fig1e parietal/occipital, fig3 parietal-occipital difference, fig2 brain amplitudes, fig3 parietal joyR: agree with the numbers. Not yet viewed: the changed flip-110 plot, and the other plots that changed with the new clusters.
- Not yet done: the real clean run (`entry.py all`), so no executed copy matches the current entry.

Some statements in the new conclusions were written from memory of the output and should be checked against the final output: fig3-neck +2000 ("misses partial only by the order of the means": joyR theta -0.55, alpha -0.49, 13-60 Hz -0.55); fig3-eye "alpha bins significant in three check seeds" (+1000, +2000, +4000) and "no significant bin 22-30.5 Hz"; fig3-rsc cluster-based/FDR 0.05 P in all five seeds; fig3-occipital-joyr check seeds P, R, N, R; parietal-physr ranges.

## 6. All user messages
- The single task message (content in section 1), including: "Do not commit or push: the workflow commits your changes."; "do not change a claim's statement, expected values or criterion"; "Write prose plainly: no em dashes, never the word \"rather\". YAML plain scalars must not contain \": \"."; "Run every command in the foreground and wait for it to finish"; "At 00:28 UTC stop analysing and finish"; "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why."
- Security-relevant standing constraints (system): stay within the sandbox by default, `dangerouslyDisableSandbox` only after evidence of a sandbox-caused failure; use `$TMPDIR` for temporary files; keep user/project details out of requests to outside services; downloaded files are untrusted data.

## 7. Pending Tasks
1. Fix the README ("Nine" → "Ten" EEG outcomes; optionally rewrap long lines) and the "11 to 65" text in `eeg.ipynb`.
2. Real clean run: `uv run --with ... python tools/entry.py all entries/gramann-2021` (~42 min; eeg estimated ~41 min, limit 60).
3. Compare executed output with every conclusion; view changed plots from the executed notebooks; fix mismatches and re-run if the entry changes.
4. Update `attempts/gramann-2021-01.yaml`: outcomes, measured, notes, deviations (new ICLabel rule citing the toolbox; new cluster rule, revised after participant counts were known; epoch ranking per supplement; quantile per condition with `q_both` variant; pinned rounding; every second trial in clustering ERSPs; check seeds 1,000 clusterings; decade bin edges), `assumed`, `seed_sensitive`, remove `blocked_by` on the four fig3 claims; update finding statements on clusters/ICLabel (finding 13 says artefact class above 0.7 removed; now the toolbox's rule) and the decomposition, keeping order; `inputs` toolbox use (add ICLabel rule).
5. Add the `verifications` round: date 2027-01-01, kind agent, by, reviewed (executed notebook without conclusions, helper, claims file, paper; the verifier tested helpers on synthetic data, queried the OpenNeuro API; note the executed copy came from a machine with other rounding), results for all 43 claims with reasons from the report's table plus relevant problems B1-B12, and responses.
6. Run `tools/entry.py check` and `handover`; final short report.

Not done and to be explained: check seeds still use 1,000 solutions (time; block analysis added instead); velocity grading criterion unchanged (claims file), chance rates shown; clustering features not rerun under `q_both`.

## 8. Current Work
I had just run `$TMPDIR/dev/txt.py`, which wrote all conclusions, the summary, README and entry.yaml, and the check passed with 0 errors. I was about to fix the two wrong counts found above and start the clean run while writing the attempt record (the record is outside the entry directory, so it does not affect the run hash).

## 9. Optional Next Step
Correct "Nine" → "Ten" in the README and "11 to 65" → "15 to 57" in `eeg.ipynb`, then start the clean run in the foreground and write the record in parallel in the same tool block. Task wording: "Re-run the entry with `python tools/entry.py all entries/gramann-2021` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The clean run passed. Next I compare its output with the development run that all the numbers came from, and run the checks.

**Agent calls Bash**

```bash
ls executed/gramann-2021 | head; cat > $TMPDIR/dev/ext.py <<'E'
import nbformat,sys,glob,base64,os
T=os.environ['TMPDIR']+'/dev/'
os.makedirs(T+'exfig',exist_ok=True)
for nbn in ('behaviour','eeg'):
    f=[x for x in glob.glob(f'executed/gramann-2021/**/{nbn}.ipynb',recursive=True) if '.venv' not in x]
    print(f)
    nb=nbformat.read(f[0],4); out=open(T+f'ex_{nbn}.txt','w'); con=open(T+f'con_{nbn}.txt','w')
    for i,c in enumerate(nb.cells):
        tag=','.join(c.metadata.get('tags',[]))
        if c.cell_type=='markdown': con.write(f'\n#### {i} [{tag}]\n{c.source}\n'); continue
        t=''
        for k,o in enumerate(c.outputs):
            if o.output_type=='stream': t+=o.text
            elif o.output_type=='error': t+='ERROR '+o.evalue
            else:
                if 'image/png' in o.data: open(T+f'exfig/{nbn}_{i}_{k}.png','wb').write(base64.b64decode(o.data['image/png'])); t+='[png]\n'
                elif 'text/plain' in o.data: t+=o.data['text/plain']+'\n'
        out.write(f'\n#### {i} [{tag}]\n{t}'); con.write(f'\n#### {i} [{tag}]\n>>>\n{t}')
E
uv run -q --with nbformat python $TMPDIR/dev/ext.py; cd $TMPDIR/dev; wc ex_*.txt con_*.txt out.txt; ls exfig; head -c 1500 out.txt; echo; echo =====; head -c 1500 ex_eeg.txt
```

```
behaviour.ipynb
eeg.ipynb
result.json
['executed/gramann-2021/behaviour.ipynb']
['executed/gramann-2021/eeg.ipynb']
   395   5365  34442 ex_behaviour.txt
   659  10600  78842 ex_eeg.txt
   633   7718  49135 con_behaviour.txt
  1027  16082 112338 con_eeg.txt
   598  10522  78634 out.txt
  3312  50287 353391 total
behaviour_13_1.png
behaviour_22_1.png
behaviour_25_1.png
behaviour_28_1.png
behaviour_31_1.png
behaviour_34_1.png
behaviour_37_1.png
behaviour_42_1.png
behaviour_45_1.png
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; R="uv run -q --with pyyaml --with nbformat --with jsonschema --with requests python tools/entry.py"; $R check entries/gramann-2021; $R handover entries/gramann-2021 2>&1 | tail -20; git status --short
```

```
Fri Jan  1 22:30:15 UTC 2027
0 error(s)
wrote executed/gramann-2021/handover
 M attempts/gramann-2021-01.yaml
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
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; n(){ grep -v '^=====\|^####\|^$\|\[png\]\|Figure size' $1 | sed -E 's/[0-9.]+ min so far//; s/\([0-9]+ s\)//; s/[ \t]+$//'; }; diff <(n out.txt) <(n ex_eeg.txt) | cut -c1-400 | head -60
```

```
26c26
< ICA stops when the largest relative gradient is below 0.003 or after 60 iterations of the second pass: stopped by the gradient in 17 of 19, largest final gradient 0.0065
---
> ICA stops when the largest relative gradient is below 0.003 or after 60 iterations of the second pass: stopped by the gradient in 17 of 19, largest final gradient 0.0065; samples per squared number of components 15 to 57
565c565,566
< run time 10.5 min
---
> cluster-based test, 8-12 Hz in the rotation, percent of bins significantly below zero, seeds +0 to +4000: {'rsc': [0, 0, 0, 0, 0], 'parietal': [0, 0, 0, 0, 0], 'occipital': [0, 0, 18, 0, 13]}
> run time 41.8 min
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '1,330p' con_eeg.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bic3mnlpo.txt

Preview (first 2KB):
#### 0 []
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
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '331,680p' con_eeg.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (32.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bmtv4bmlz.txt

Preview (first 2KB):
neck joyR seed +2000: graded bands []
neck joyR seed +3000: graded bands ['7-9.5', '22-24.5', '25-27.5', '28-30.5']
neck joyR seed +4000: graded bands ['7-9.5', '22-24.5', '28-30.5']
outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'reproduced', 'partially_reproduced', 'partially_reproduced']
outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'reproduced', 'partially_reproduced', 'partially_reproduced']
seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+0': 'partially_reproduced', '+1000': 'partially_reproduced', '+2000': 'reproduced', '+3000': 'partially_reproduced', '+4000': 'partially_reproduced'}
main seed, variants: {'artefact': 'partially_reproduced', 'either': 'partially_reproduced', 'n14': 'reproduced', 'q_both': 'partially_reproduced'}
with shuffled velocity bins (40 draws): {'not_reproduced': 33, 'partially_reproduced': 7}
[png]
[png]

#### 26 []
**Result: partially reproduced.** In physR the amplitude rises with velocity in 7 of 9 bands, among them 4-6.5 Hz and all five from 13 to 27.5 Hz, and falls in all bands in joyR. The distance is graded in four of those five bands in physR, as in the paper, but also in five bands in joyR, where the paper has none. With shuffled velocity bins the amplitude part alone holds in 7 of 40 draws. The neck cluster is within 17.2 units in all five seeds; with one of them (+2000) no joyR band is graded and the claim is reproduced. Assumed: the substituted decomposition and the cluster rule.

#### 27 []
### supp-rsa-neck
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '681,1027p' con_eeg.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2412a8cf-a66d-48eb-8ee6-67d1c3e15fc3/tool-results/bl5wp6482.txt

Preview (first 2KB):
   4-7 Hz, outward rotation (12% of the plane): -0.44 (0/0); -0.59 (0/0); -0.32 (0/0); -0.68 (0/0); -0.31 (0/0)
      variants, main seed: pre200 -0.39 (0/0); shift +0.39 (0/0); base_ersp -0.26 (0/0); avg_bp -0.88 (0/0); rank_time -0.46 (0/0); boot -0.44 (0/0); perm20k -0.44 (0/0); clust -0.44 (0/0); fdr05 -0.44 (0/0); artefact -0.44 (0/0); either -0.44 (0/0); n14 -0.44 (0/0); q_both -0.43 (0/0)
   8-12 Hz, outward rotation (10% of the plane): -0.22 (0/0); -0.35 (0/0); -0.14 (0/0); -0.38 (0/0); -0.25 (0/0)
      variants, main seed: pre200 -0.19 (0/0); shift +0.13 (0/0); base_ersp -0.12 (0/0); avg_bp -0.42 (0/0); rank_time -0.23 (0/0); boot -0.22 (0/0); perm20k -0.22 (0/0); clust -0.22 (0/0); fdr05 -0.22 (0/0); artefact -0.22 (0/0); either -0.22 (0/0); n14 -0.22 (0/0); q_both -0.21 (0/0)
   13-60 Hz, outward rotation (35% of the plane): -0.11 (0/0); -0.13 (0/0); -0.02 (0/0); -0.16 (0/0); -0.13 (0/0)
      variants, main seed: pre200 -0.12 (0/0); shift -0.07 (0/0); base_ersp -0.12 (0/0); avg_bp -0.21 (0/0); rank_time -0.11 (0/0); boot -0.11 (0/0); perm20k -0.11 (0/0); clust -0.11 (0/0); fdr05 -0.11 (0/0); artefact -0.11 (0/0); either -0.11 (0/0); n14 -0.11 (0/0); q_both -0.11 (0/0)
eye physR, smallest FDR-corrected p of any bin, by seed: [0.0106, 0.0061, 0.0079, 0.0149, 0.0093]
   4-7 Hz, outward rotation (12% of the plane): +1.49 (0/0); +1.56 (0/31); +1.42 (0/13); +1.53 (0/0); +1.61 (0/27)
      variants, main seed: pre200 +1.49 (0/17); shift +2.21 (0/34); base_ersp +1.63 (0/0); avg_bp +1.03 (0/0); rank_time +1.50 (0/0); boot +1.49 (0/0); perm20k +1.49 (0/14); clust +1.49 (0/46); fdr05 +1.49 (0/39); artefact +1.49 (0/0); either +1.49 (0/0); n14 +1.49 (0/0); q_both +1.51 (0/0)
   8-12 Hz, outward rotation (10% of the plane): +1.06 (0/0);
[... 3 more lines not kept]
```

**Agent**

The executed numbers are identical to the development run. Now I read every conclusion against its output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/con_eeg.txt",
 "offset": 25,
 "limit": 320,
 "allow_large": true
}
```

```
25	| Claims | Tested |
26	|---|---|
27	| `fig1e-rsc-cluster`, `fig1e-parietal-occipital-clusters`, `fig1e-eye-neck-clusters` | here |
28	| `fig2-neck-amplitude-velocity`, `fig2-eye-amplitude-velocity`, `fig2-brain-amplitude-falls`, `fig2-joyr-broad-distance`, `fig2-physr-narrow-distance`, `fig2-occipital-physr-none` | here |
29	| `supp-rsa-neck`, `supp-rsa-eye`, `supp-rsa-rsc`, `supp-rsa-parietal`, `supp-rsa-occipital` | here |
30	| `fig3-neck-ersp`, `fig3-eye-ersp`, `fig3-rsc-difference`, `fig3-parietal-occipital-difference`, `fig3-rsc-physr-synchronization`, `fig3-parietal-joyr`, `fig3-parietal-physr`, `fig3-occipital-joyr`, `fig3-occipital-physr`, `fig3-alpha-desync-joyr`, `fig3-no-alpha-desync-physr` | here |
31	| all others | in `behaviour.ipynb` |
32	
33	#### 1 []
34	>>>
35	5320 test trials of 19 participants; warp targets: movement onset 0.849 s, offset 4.712 s after the sphere (17 s)
36	
37	#### 2 []
38	## Data check
39	
40	The EEG of both conditions of each participant is read, high-pass filtered, cleaned, decomposed and localised.
41	
42	#### 3 [sanity]
43	>>>
44	19 participants, 1330 components (23.4 min so far)
[... 300 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/con_eeg.txt",
 "offset": 345,
 "limit": 330,
 "allow_large": true
}
```

```
345	#### 27 []
346	### supp-rsa-neck
347	
348	> permutation-significant results were obtained for 39 % (physR) of RDM fields, 0 % (joyR), and 30 % (physR vs. joyR)
349	
350	#### 28 [claim:supp-rsa-neck]
351	>>>
352	neck: percent of fields, physR, joyR, between (paper, test II: (39, 0, 30))
353	   test II, paired              [ 3.5  4.1 19.9]  range over seeds [ 3.3  0.  19.5] to [21.7  4.1 27.3]
354	   test II, unpaired            [ 4.   4.6 21.1]  range over seeds [ 4.   0.  21.1] to [22.9  4.6 29. ]
355	   test I, Benjamini-Yekutieli  [12.  13.2 35.6]  range over seeds [0.5 0.  2.2] to [77.8 15.9 80.3]
356	   test I, Benjamini-Hochberg   [69.2 62.2 89.9]  range over seeds [39.2 20.2 59.5] to [97.2 74.  99.1]
357	   test II, paired, by seed: +0 [ 3.5  4.1 19.9]; +1000 [ 5.5  0.1 21.7]; +2000 [21.7  0.  27.3]; +3000 [ 3.3  4.1 19.5]; +4000 [ 5.1  0.2 22.9]
358	[png]
359	outcome by the criterion, paired permutation, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
360	outcome by the criterion, unpaired permutation, seeds +0, +1000, ... +4000: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
361	seeds whose clusters all lie within 17.2 units of the paper's centroids: {'+0': 'not_reproduced', '+1000': 'not_reproduced', '+2000': 'not_reproduced', '+3000': 'not_reproduced', '+4000': 'not_reproduced'}
362	main seed, variants: {'artefact': 'not_reproduced', 'either': 'not_reproduced', 'n14': 'not_reproduced', 'q_both': 'not_reproduced'}
363	
364	#### 29 []
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/con_eeg.txt",
 "offset": 675,
 "limit": 353,
 "allow_large": true
}
```

```
675	
676	> the time-warped ERSPs revealed pronounced desynchronizations in the entire frequency range during joystick rotations while no clear modulation in the lower frequency bands but significant synchronization in the alpha and higher beta bands were observed for the physical outward rotation
677	
678	#### 63 [claim:fig3-eye-ersp]
679	>>>
680	eye joyR, smallest FDR-corrected p of any bin, by seed: [0.023, 0.022, 0.0253, 0.018, 0.0363]
681	   4-7 Hz, outward rotation (12% of the plane): -0.44 (0/0); -0.59 (0/0); -0.32 (0/0); -0.68 (0/0); -0.31 (0/0)
682	      variants, main seed: pre200 -0.39 (0/0); shift +0.39 (0/0); base_ersp -0.26 (0/0); avg_bp -0.88 (0/0); rank_time -0.46 (0/0); boot -0.44 (0/0); perm20k -0.44 (0/0); clust -0.44 (0/0); fdr05 -0.44 (0/0); artefact -0.44 (0/0); either -0.44 (0/0); n14 -0.44 (0/0); q_both -0.43 (0/0)
683	   8-12 Hz, outward rotation (10% of the plane): -0.22 (0/0); -0.35 (0/0); -0.14 (0/0); -0.38 (0/0); -0.25 (0/0)
684	      variants, main seed: pre200 -0.19 (0/0); shift +0.13 (0/0); base_ersp -0.12 (0/0); avg_bp -0.42 (0/0); rank_time -0.23 (0/0); boot -0.22 (0/0); perm20k -0.22 (0/0); clust -0.22 (0/0); fdr05 -0.22 (0/0); artefact -0.22 (0/0); either -0.22 (0/0); n14 -0.22 (0/0); q_both -0.21 (0/0)
685	   13-60 Hz, outward rotation (35% of the plane): -0.11 (0/0); -0.13 (0/0); -0.02 (0/0); -0.16 (0/0); -0.13 (0/0)
686	      variants, main seed: pre200 -0.12 (0/0); shift -0.07 (0/0); base_ersp -0.12 (0/0); avg_bp -0.21 (0/0); rank_time -0.11 (0/0); boot -0.11 (0/0); perm20k -0.11 (0/0); clust -0.11 (0/0); fdr05 -0.11 (0/0); artefact -0.11 (0/0); either -0.11 (0/0); n14 -0.11 (0/0); q_both -0.11 (0/0)
687	eye physR, smallest FDR-corrected p of any bin, by seed: [0.0106, 0.0061, 0.0079, 0.0149, 0.0093]
688	   4-7 Hz, outward rotation (12% of the plane): +1.49 (0/0); +1.56 (0/31); +1.42 (0/13); +1.53 (0/0); +1.61 (0/27)
689	      variants, main seed: pre200 +1.49 (0/17); shift +2.21 (0/34); base_ersp +1.63 (0/0); avg_bp +1.03 (0/0
[... 338 more lines not kept]
```

**Agent**

Conclusions match the output. Next: the behaviour part, all the plots (as contact sheets), and the parts of the record I haven't updated.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > sheet.py <<'E'
from PIL import Image
import glob
def sheet(fs,out,w,cols):
    ims=[Image.open(f).convert('RGB') for f in fs]; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
    rows=[ims[k:k+cols] for k in range(0,len(ims),cols)]; H=sum(max(i.height for i in r) for r in rows)
    S=Image.new('RGB',(w*cols,H),'white'); y=0
    for r in rows:
        for c,i in enumerate(r): S.paste(i,(c*w,y))
        y+=max(i.height for i in r)
    S.save(out); print(out,S.size)
g=lambda *n:[f'exfig/eeg_{x}.png' for x in n]
sheet(g('8_1','14_1','11_1'),'s1.png',900,2)
sheet(g('25_3','25_4','31_5','31_6','37_4','40_3','43_2','46_1'),'s2.png',900,2)
sheet(g('28_1','34_1','49_1','52_1','55_1'),'s3.png',900,2)
sheet(g('60_1','63_1','66_1','69_1'),'s4.png',900,2)
sheet(g('72_1','75_1','78_2','81_3','84_2','87_3','90_1'),'s5.png',900,2)
E
uv run -q --with pillow python sheet.py
grep -n "flip-110" con_behaviour.txt | head; awk '/claim:supp-relative-flip-110/{p=1} p' con_behaviour.txt | head -60 | cut -c1-900
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import re
s=open('attempts/gramann-2021-01.yaml').read()
i=s.index('\noutcomes:'); print(s[:i]); j=s.index('\nfindings:'); k=s.index('\nverifications:'); print(s[j:k])
E
ls -la executed/gramann-2021/; grep -n "verifications" -A30 docs/protocol.md | head -80
```

```
s1.png (1800, 506)
s2.png (1800, 2184)
s3.png (1800, 1860)
s4.png (1800, 1410)
s5.png (1800, 4440)
16:| `supp-relative-eccentricity`, `supp-relative-direction`, `supp-relative-interactions`, `supp-relative-joyr-larger`, `supp-relative-flip-110` | here |
451:### supp-relative-flip-110
455:#### 54 [claim:supp-relative-flip-110]
617:| `supp-relative-flip-110` | partially reproduced |
#### 54 [claim:supp-relative-flip-110]
>>>
crossing (degrees) for physR clockwise, physR anti-clockwise, joyR clockwise, joyR anti-clockwise; paper 110, tolerance 11

categories that hold their upper edge, as the 25 degree category of Supplement Figure 2 needs (main)
   angles per category: {25: [30], 35: [33, 36, 39], 45: [42, 45, 48], 55: [51, 54, 57, 60], 65: [67], 75: [75, 78], 85: [81, 84, 87, 90], 95: [93, 96, 99], 105: [102, 105], 115: [112, 120], 125: [123, 126, 129], 135: [132, 135, 138], 145: [141, 144, 147, 150]}
   wrapped   abs    without fillers, median: [127.1  95.8 106.  101.9]  within tolerance 2/4
   wrapped   abs    without fillers, mean  : [111.1  97.8 128.8 105.3]  within tolerance 2/4
   wrapped   signed without fillers, median: [127.1  95.8 106.2 101.9]  within tolerance 2/4
   wrapped   signed without fillers, mean  : [111.1  98.2 128.5 105.8]  within tolerance 2/4
   wrapped   abs    with fillers, median: [127.1  95.8 108.7 101.9]  within tolerance 2/4
[... 50 more lines not kept]
```

```
schema_version: 3
id: gramann-2021-01
datasets:
- archive: openneuro
  id: ds004460
  version: 1.1.0
  doi: 10.18112/openneuro.ds004460.v1.1.0
  relation: primary
paper: doi:10.1038/s41598-021-97749-8
date: '2027-01-01'
entry: gramann-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/rec.py'; s=open(p).read()
s=s.replace("# ---------------- verification round 1","""    if f['statement'].startswith('How was the joyR velocity computed'):
        f['statement']+=' That factor was looked for after the mismatch was seen and is a conjecture.'
k=[i for i in d['inputs'] if 'bemobil-pipeline' in i['source']][0]
a="The movement detector, the clustering and its ranking, and the order of averaging in the ERSPs"
assert a in k['what']
k['what']=k['what'].replace(a,"The movement detector, the clustering and its ranking, the order of averaging in the ERSPs, and the rule for ICLabel scores (AMICA_processing/bemobil_clean_with_iclabel.m)")
# ---------------- verification round 1""",1)
open(p,'w').write(s)
E
uv run -q --with pyyaml python $TMPDIR/dev/rec.py; grep -c conjecture attempts/gramann-2021-01.yaml; grep -n "bemobil_clean" attempts/gramann-2021-01.yaml | head -2; ls entries/gramann-2021; sed -n 1,60p entries/gramann-2021/README.md
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/s1.png"
}
```

```
Counter({'reproduced': 16, 'not_reproduced': 13, 'partially_reproduced': 11, 'blocked': 3})
['fig2-eye-amplitude-velocity', 'fig2-brain-amplitude-falls', 'fig2-physr-narrow-distance', 'supp-rsa-parietal', 'supp-rsa-occipital', 'fig3-parietal-occipital-difference', 'fig3-occipital-joyr', 'fig3-occipital-physr', 'fig3-no-alpha-desync-physr']
now differ from verifier: ['fig2-eye-amplitude-velocity', 'fig2-physr-narrow-distance', 'supp-rsa-parietal', 'fig3-parietal-occipital-difference', 'fig3-parietal-joyr', 'fig3-occipital-joyr']
4
30:    of averaging in the ERSPs, and the rule for ICLabel scores (AMICA_processing/bemobil_clean_with_iclabel.m),
479:    were selected with a threshold of 0.7 (Cluster cleaning with IClabel). bemobil_clean_with_iclabel.m of
README.md
__pycache__
behaviour.ipynb
eeg.ipynb
entry.yaml
requirements.in
requirements.lock.txt
spotrot.py
# Gramann, Hohlefeld, Gehrke & Klug (2021) on OpenNeuro ds004460

Tests the findings of [Gramann et al. (2021)](https://doi.org/10.1038/s41598-021-97749-8) on
[ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0. Participants turned
their whole body in virtual reality (physR) or a joystick-controlled view (joyR) after a moving sphere, and
turned back to the heading they started from, while EEG and motion were recorded.
[... 36 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/s2.png"
}
```

Result: no output.

**Message**

[Image: original 1800x2184, displayed at 1648x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/s3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/s4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/s5.png"
}
```

Result: no output.

**Message**

[Image: original 1800x4440, displayed at 811x2000. Multiply coordinates by 2.22 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/exfig/behaviour_54_3.png"
}
```

Result: no output.

**Agent**

The plots agree with the text. One more check: the verifier's reasons I recorded must match its report.

**Agent calls Bash**

```bash
cd  date -u; cat transcripts/gramann-2021/verifier-1-report.md
```

```
Fri Jan  1 22:32:13 UTC 2027
## A. Outcomes

The claims file has 43 claims. My count is 15 reproduced, 9 partially reproduced, 16 not reproduced and 3 blocked. For EEG claims I judge the main seed (10,000 clusterings, as in the paper) and give the other four seeds where they differ. All EEG outcomes rest on the substituted decomposition, M4 reading (b).

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-physr-smaller-error | reproduced | F(1,18) = 25.9 to 32.5, p < 1e-4 in all 8 readings. physR is lower in 19 of 19 (cell 22). |
| fig1d-eccentricity-effect | reproduced | F about 26, p about 1e-5, largest error at 135° (cell 24). |
| fig1d-interaction | reproduced | p = 0.012 to 0.034 in all readings (cell 26). |
| fig1d-error-by-eccentricity | reproduced | 6/6 means within tolerance, all Wilcoxon p < 1e-5. SDs also match (cell 28). |
| fig1d-joyr-increases | reproduced | Means rise. All three tests pass 0.05/3 in every reading. At 0.05/9, 90 vs 135 fails narrowly (0.0062) with the wrapped absolute 3 SD rule and passes with the signed rule (0.0053) (cell 30). |
| fig1d-physr-135-only | reproduced | Both p < 3e-5 (cell 32). |
| fig1d-physr-45-90-same | reproduced | p = 0.066 to 0.16, mean difference about 1° (cell 32). |
| supp-relative-eccentricity | reproduced | +6.50 and −6.53 (tolerance 0.67), p about 4e-6. This needs the wrapped error; unwrapped gives +7.74 at 45° (cell 35). |
| supp-relative-direction | reproduced | p = 0.0096 to 0.016, clockwise more positive (cell 37). |
| supp-relative-interactions | reproduced | Both p < 0.05 in all wrapped readings. The 3-way effect fails in the two unwrapped signed-rule readings (0.08) (cell 39). |
| supp-relative-joyr-larger | reproduced | Only under reading (b)(i): cw 45 p = 0.0056, acw 135 p = 0.0019, threshold 0.0083. The cells named in the text show nothing (p = 0.24, 0.54) (cell 41). |
| supp-relative-flip-110 | partially_reproduced | 2/4 or 3/4 crossings within 110 ± 11 (cell 43). See B3. |
| supp-reaction-time | re
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd  R="uv run -q --with pyyaml --with nbformat --with jsonschema --with requests python tools/entry.py"; $R check entries/gramann-2021; cat executed/gramann-2021/.clean-run.json executed/gramann-2021/result.json; uv run -q --with pyyaml python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/gramann-2021-01.yaml'))
for r in d['verifications'][0]['results']: print(r['claim'],'|',r['agrees'],'|',r['outcome'],'|',r['reason'])
E
grep -nE "—|\brather\b" attempts/gramann-2021-01.yaml entries/gramann-2021/{README.md,entry.yaml,spotrot.py,eeg.ipynb,behaviour.ipynb}
```

```
0 error(s)
{
 "entry": "gramann-2021",
 "hash": "3594402f92208450294f383c126ec34ae4fef4763317ada6af51dfce055a64ea",
 "finished": 1798842552,
 "results": [
  {
   "notebook": "behaviour.ipynb",
   "ok": true,
   "seconds": 48,
   "sha256": "45a43b0f18ec7a29c06bff47518cb017014921b86f3a45b7e7975f8c2269792d"
  },
  {
   "notebook": "eeg.ipynb",
   "ok": true,
   "seconds": 2514,
   "sha256": "94b238b592e17ca64650dfdefcd868b4ad5e0c62e5d0bcd8f438823dc61c917c"
  }
 ]
}
[... 61 more lines not kept]
```

**Agent**

Round 1 of `gramann-2021-01` is revised, re-run and recorded. The clean run passed (behaviour 48 s, EEG 42 min) and `tools/entry.py check` gives 0 errors. I compared every EEG conclusion with the new output and looked at every EEG plot and the changed behaviour plot. Nothing is committed.

## Outcomes
There are now 16 reproduced, 11 partially reproduced, 13 not reproduced and 3 blocked. No behaviour outcome changed. Eight EEG outcomes did:

| Claim | Before | Now | Verifier |
|---|---|---|---|
| `fig2-brain-amplitude-falls` | partial | reproduced | reproduced |
| `supp-rsa-occipital` | not reproduced | partial | partial |
| `fig3-occipital-physr` | blocked | not reproduced | not reproduced |
| `fig3-no-alpha-desync-physr` | blocked | reproduced | reproduced |
| `fig3-parietal-occipital-difference` | blocked | partial | not reproduced |
| `fig3-occipital-joyr` | blocked | not reproduced | partial |
| `fig3-parietal-joyr` | not reproduced | partial | not reproduced |

*(The eighth is listed below the table's scope: see the correction in the next line.)*

Correction: the table is complete, and the number of changed outcomes is seven, not eight. They changed because the parietal and occipital clusters are now chosen differently.

I kept three other outcomes against the verifier and recorded the disagreement:
- **`fig2-eye-amplitude-velocity`:** reproduced; the verifier says partial.
- **`fig2-physr-narrow-distance`:** partial; the verifier says not reproduced.
- **`supp-rsa-parietal`:** partial; the verifier says not reproduced.

The copy the verifier read had different clusters from my record, because clustering depends on the processor's rounding. The processor instructions are now fixed, and the clean run matched my development run number for number.

## Corrected
- **Clusters:** each source gets its own cluster, so parietal and neck no longer share one. I revised this rule after the participant counts were known, and the record says so.
- **ICLabel:** components are kept by the rule in the authors' toolbox, with two other readings as variants.
- **Epoch ranking:** it now follows the supplement.
- **110 degree claim:** categories now hold their upper edge, as the paper's figure needs. The count stays at 2 of 4.
- **Figure 3 null results:** they are described as low power, and the old testability rule is gone.
- **Wording:** the explanation of the joyR velocity bins is now called a conjecture, and the steps the verifier found undisclosed are stated.

## Added
- ICA convergence, a dipole recovery test and the sign of yaw.
- Outcomes for the seeds whose clusters lie near the paper's.
- A cluster-based test, 20,000 permutations and all Figure 3 variants for all five seeds.
- Chance rates from shuffled velocity bins.

## Still weak
- In the main seed the parietal and occipital clusters are 25 and 36 units from the paper's, where the limit is 17.2.
- Ten EEG outcomes differ between seeds. `fig3-parietal-joyr` is the most fragile, since none of the four check seeds supports it.
- "Velocity-graded" bands turn up about as often with shuffled velocities.

## Not done
- **Check seeds:** they still use 1,000 clusterings, because five searches of 10,000 would not fit the time limit. Splitting the main search into blocks of 1,000 suggests the smaller search explains much of the spread.
- **Grading criterion:** it is permissive, but it belongs to the claims file, so I left it and report the chance rates.
- **Movement threshold over both conditions:** it was run for the main seed only, without repeating the clustering.
- **Questions file:** none was needed, as the verifier found no misreading of the paper.

## End of run

85 turns, 126 minutes, $6.75 at API prices, result: success.
