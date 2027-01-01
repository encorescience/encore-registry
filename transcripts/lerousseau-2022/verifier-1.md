# lerousseau-2022 · verifier-1 · run 53088934250

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | head -100; wc -c $(find . -name '*.py' -o -name '*.ipynb' -o -name '*.y*ml' -o -name '*.md' | grep -v '/\.')
```

```
./mcd.py
./reproduce_lerousseau_2022.ipynb
./paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM1_ESM.pdf
./paper/10.1038-s41467-022-29687-6.txt
./paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM3_ESM.pdf
./paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM2_ESM.pdf
./meg_io.py
./meg_stats.py
./lerousseau-2022.yaml
 12207 ./mcd.py
836013 ./reproduce_lerousseau_2022.ipynb
 18832 ./meg_io.py
     0 ./pnpm-lock.yaml
 22323 ./meg_stats.py
 58266 ./lerousseau-2022.yaml
947641 total
```

**Agent calls Bash**

```bash
cat lerousseau-2022.yaml
```

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e98cfc3d-d210-410e-aa71-7b02ec798f45/tool-results/bf8bkssvy.txt

Preview (first 2KB):
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat mcd.py meg_io.py
```

**Agent calls Bash**

```bash
cat meg_stats.py
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e98cfc3d-d210-410e-aa71-7b02ec798f45/tool-results/bueu31ddq.txt

Preview (first 2KB):
"""The Multisensory Correlation Detector, its fit to behavior, and the mixed models.

Equations 1 to 7 and the fitting procedure are the paper's (Methods, Multisensory correlation
detector model; Methods, Multisensory Correlation Detector model fitting). Choices of this attempt
are marked as such where they are made.
"""
import numpy as np
import pandas as pd
from numba import njit
from scipy import optimize, stats
from scipy.special import expit, log_ndtr, ndtr

# Supplementary Table 1, ms, (sound, flash). The photodiode confirms the second row as the flashes.
SEQ = {1: ((53, 194, 372, 511, 800), (288, 494, 601, 731, 834)),
       2: ((118, 214, 693, 752, 807), (163, 364, 524, 614, 940)),
       3: ((338, 397, 534, 734, 844), (104, 188, 262, 442, 807)),
[... 31 more lines not kept]
```

```
"""Evoked responses, unisensory removal, cluster permutation tests and temporal response functions.

Each function follows the claims file's shared methods, which cite the paper; the argument names carry
the readings (zero of the epoch, baseline, permutation scheme, TRF readings R1 to R8).
"""
import mne
import numpy as np
from numba import get_num_threads, njit, prange
from scipy import stats
from threadpoolctl import threadpool_limits

from mcd import CODE_SEQ, FIRST

SF, PRE, NT = 250, 50, 501              # epoch -200 to 1800 ms at 250 Hz
TIMES = (np.arange(NT) - PRE) * 4       # ms
TASKS = ("CJ", "TOJ", "A", "V")         # tens digit of the event code: 1, 2, 4, 5
TENS = {1: 0, 2: 1, 4: 2, 5: 3}
THR = 2.6                               # Methods, MEG spatio-temporal clusters
# Peak-to-peak limits (Methods, MEG data processing): 2e-11 T; 9e-9 read as T/m and as T/cm.
LIM_MAG, LIM_GRAD = 2e-11, {"T/m": 9e-9, "T/cm": 9e-7}
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open('reproduce_lerousseau_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}');print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: t=''.join(o['text'])
        elif 'data' in o: t=''.join(o['data'].get('text/plain',''))+str([k for k in o['data']])
        else: t=str(o)[:3000]
        print('--- out');print(t[:9000])
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e98cfc3d-d210-410e-aa71-7b02ec798f45/tool-results/bxi4nqnq8.txt

Preview (first 2KB):
  2130  25948 164560 /tmp/claude-1001/nb.txt

##### [0] markdown
# Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922

Tests the claims of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022), "Multisensory correlation computations in the human brain identified by a time-resolved encoding model", Nature Communications, [doi:10.1038/s41467-022-29687-6](https://doi.org/10.1038/s41467-022-29687-6).

Dataset: OpenNeuro ds003922, snapshot 1.0.1, [doi:10.18112/openneuro.ds003922.v1.0.1](https://doi.org/10.18112/openneuro.ds003922.v1.0.1). It is the latest snapshot and the one whose README gives the paper. Snapshot 1.0.0 differs only in the source data tables, README, CHANGES and dataset description. Every file is read by its version in this snapshot and kept in memory; the next cell prints the identifiers of the tables used, and the identifiers of two recordings are printed with the duplicate found below.

The claims file was written from the version of record as served by PubMed Central (PMC9072402), the Supplementary Information, the Peer Review File and the Reporting Summary. No code was available.

Thirteen people saw and heard the same six sequences of five sounds and five flashes and judged whether the two streams had a common cause (causality judgment, CJ) or which came first (temporal order judgment, TOJ). The Multisensory Correlation Detector (MCD) turns each sequence into a correlation signal (MCD_CORR) and a lag signal (MCD_LAG).

| Claim | Status |
|---|---|
| `judgments-weakly-correlated` | tested |
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 lerousseau-2022.yaml
```

**Agent calls Bash**

```bash
tail -c +29001 lerousseau-2022.yaml
```

```
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
# CODE. The paper says its custom codes are deposited in the OpenNeuro dataset itself (Data
# availability) and names no other repository. They are among the dataset's files, which a reader
# does not open, so NO CODE WAS READ. They may settle details called open below. The author should
# read them first and say what they fix; where they disagree with the Methods, the Methods come
[... 436 more lines not kept]
```

```
ion adopted there. Partially reproduced when the slope is larger
    in CJ and p < 0.05 only under other combinations.
  depends_on:
  - fig3a-task-cluster
- id: cluster-no-mcdlag-effect
  statement: Activity in the first cluster is not related to MCD_LAG.
  source: Results, second section, paragraph 4
  quote: The regression with MCD LAG was not significant (p > 0.05)
  statistics:
  - test: linear regression
    p: 0.05
    p_relation: ">"
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test, the regression of fig3b-cluster-tracks-mcdcorr-causality
    with z-scored MCD_LAG as predictor and the choices adopted there. The sentence does not say which task;
    it is tested in each task, and in both together as a variant. Reproduced when p >= 0.05 in both tasks,
    partially reproduced when p < 0.05 in one, not reproduced when p < 0.05 in both.
  depends_on:
  - fig3a-task-cluster
- id: fig3c-activity-predicts-causal-report
[... 454 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "mcd.py"
}
```

```
1	"""The Multisensory Correlation Detector, its fit to behavior, and the mixed models.
2	
3	Equations 1 to 7 and the fitting procedure are the paper's (Methods, Multisensory correlation
4	detector model; Methods, Multisensory Correlation Detector model fitting). Choices of this attempt
5	are marked as such where they are made.
6	"""
7	import numpy as np
8	import pandas as pd
9	from numba import njit
10	from scipy import optimize, stats
11	from scipy.special import expit, log_ndtr, ndtr
12	
13	# Supplementary Table 1, ms, (sound, flash). The photodiode confirms the second row as the flashes.
14	SEQ = {1: ((53, 194, 372, 511, 800), (288, 494, 601, 731, 834)),
15	       2: ((118, 214, 693, 752, 807), (163, 364, 524, 614, 940)),
16	       3: ((338, 397, 534, 734, 844), (104, 188, 262, 442, 807)),
17	       4: ((65, 184, 238, 646, 883), (117, 184, 322, 413, 469)),
18	       5: ((108, 298, 489, 739, 900), (128, 278, 505, 783, 879)),
19	       6: ((64, 165, 491, 587, 645), (58, 130, 363, 624, 788))}
20	FIRST = {k: min(a + v) for k, (a, v) in SEQ.items()}
[... 266 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "meg_io.py"
}
```

```
1	"""Stream and preprocess the MEG of OPENNEURO:ds003922, snapshot 1.0.1, without writing files to disk.
2	
3	Every recording is read from the address the snapshot gives (an S3 object version), in pieces, and is
4	reduced as it arrives. Steps and where they come from ("Methods" is the paper's):
5	
6	* Maxwell filter (SSS), then ICA for blinks and heartbeat, then 1 to 40 Hz, then 250 Hz
7	  (Methods, MEG data preprocessing). Here the data are brought to 250 Hz first, with an
8	  anti-alias filter that is flat to 45 Hz, and the other steps follow. All but the ICA fit are
9	  linear, so the order changes the result only within the filters' ripple.
10	* SSS with MNE's maxwell_filter in place of MaxFilter, with the dataset's own fine calibration
11	  and cross-talk files. Noisy sensors are found with MNE's find_bad_channels_maxwell, because
12	  the files mark none. Origin 0, 0, 40 mm in head coordinates is MaxFilter's default. Head
13	  positions are not aligned between blocks, as the paper mentions no alignment.
14	* ICA. The number and choice of components are not in the paper. A standard automatic choice is
15	  used: components for 99% of the variance, fitted outside stretches that exceed the paper's
16	  peak-to-peak limits, and the components that correlate with the heartbeat and with blinks (MNE's
17	  default thresholds), at most two of each. The labels of the auxiliary channels do not match what
18	  they hold: the channel named EOG063 carries the heartbeat and EOG062 follows the frontal sensors,
19	  while ECG064 is the clearest heartbeat in nobody. The channels are used for what they hold
20	  (ROLE). Blinks are also sought with the frontal magnetometers MEG0121 and MEG1411, in everyone.
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/nb.txt
```

```
##### [0] markdown
# Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922

Tests the claims of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022), "Multisensory correlation computations in the human brain identified by a time-resolved encoding model", Nature Communications, [doi:10.1038/s41467-022-29687-6](https://doi.org/10.1038/s41467-022-29687-6).

Dataset: OpenNeuro ds003922, snapshot 1.0.1, [doi:10.18112/openneuro.ds003922.v1.0.1](https://doi.org/10.18112/openneuro.ds003922.v1.0.1). It is the latest snapshot and the one whose README gives the paper. Snapshot 1.0.0 differs only in the source data tables, README, CHANGES and dataset description. Every file is read by its version in this snapshot and kept in memory; the next cell prints the identifiers of the tables used, and the identifiers of two recordings are printed with the duplicate found below.

The claims file was written from the version of record as served by PubMed Central (PMC9072402), the Supplementary Information, the Peer Review File and the Reporting Summary. No code was available.

Thirteen people saw and heard the same six sequences of five sounds and five flashes and judged whether the two streams had a common cause (causality judgment, CJ) or which came first (temporal order judgment, TOJ). The Multisensory Correlation Detector (MCD) turns each sequence into a correlation signal (MCD_CORR) and a lag signal (MCD_LAG).

| Claim | Status |
|---|---|
| `judgments-weakly-correlated` | tested |
| `fig2b-mcdcorr-predicts-causality` | tested |
| `fig2c-mcdlag-predicts-order` | tested |
| `corr-better-predictor-than-lag` | tested |
| `table1-time-constants` | tested |
| `suppfig2-rt-faster-causality` | tested |
| `epochs-kept` | tested |
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/nb.txt | head -c 29500
```

```
### [17] code
f2 = M.read_table(files["sourcedata/fig2b-c.csv"], ",")
lab = ["DD", "DC", "CC", "AA", "AV", "VV"]
mine = beh.groupby(["task", "sub", "stimulus"]).y.mean().unstack()[lab]
for t, b in enumerate(("Causality", "Temporal")):
    x = f2[f2.bloc == b].pivot_table(index="suj", columns="stim", values="p").values
    print(b, "largest difference between fig2b-c.csv and the behavior file, README order:", np.abs(x - mine.loc[t].loc[SUBS].values).max().round(4),
          "; participants.tsv order:", np.abs(x - mine.loc[t].loc[sorted(SUBS)].values).max().round(2))
def total(order, kk=k, nn=n): return sum(K.nll(K.TABLE1[i], kk[j], nn[j]) for i, j in enumerate(order))
rng = np.random.default_rng(seeds("table1-time-constants")[0])
al_o = [SUBS.index(s) for s in sorted(SUBS)]
rnd = [total(rng.permutation(13)) for _ in range(200)]
print(f"-log likelihood of the responses under Table 1: README order {total(range(13)):.1f}, participants.tsv order {total(al_o):.1f}, 200 random orders {min(rnd):.1f} to {max(rnd):.1f}")
print(f"with the responses to sequences 2 and 6 exchanged: README order {total(range(13), k[..., sw], n[..., sw]):.1f}")
--- out
Causality largest difference between fig2b-c.csv and the behavior file, README order: 0.0 ; participants.tsv order: 0.76
Temporal largest difference between fig2b-c.csv and the behavior file, README order: 0.0 ; participants.tsv order: 0.6

--- out
-log likelihood of the responses under Table 1: README order 5797.1, participants.tsv order 5882.5, 200 random orders 5807.4 to 5987.9
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/nb.txt | head -c 29500
```

```
lt.subplots(2, 3, figsize=(13, 7), gridspec_kw=dict(width_ratios=[1, 2, 2]))
for r, s in enumerate(("left", "right")):
    c = FIRST_CL[s]; w = slice(c["on"], c["off"] + 1); q = c["mask"].any(1)
    v = G.tmap(Dm)[:, w].mean(1)
    h = ax[r, 0].scatter(pos[:, 0], pos[:, 1], c=v, cmap="RdBu_r", vmin=-4, vmax=4, s=40, edgecolor=np.where(q, "k", "none"))
    plt.colorbar(h, ax=ax[r, 0], label="mean t, CJ - TOJ"); ax[r, 0].set(title=f"{s}, {c['ms'][0]}-{c['ms'][1]} ms", xlabel="x, m", ylabel="y, m", aspect="equal")
    for j, (e, x, nm) in enumerate(((U, G.TIMES, "1 to 40 Hz"), (G.remove_uni(LOW), np.arange(125) * 16 - 192, "without the high-pass"))):
        qq = q if j == 0 else FIRST_LOW[s]["mask"].any(1)
        for t, col in ((0, "tab:blue"), (1, "tab:red")):
            y = e[:, t].mean(1)[:, qq].mean(1); a, b = y.mean(0), 2 * y.std(0, ddof=1) / 13 ** .5
            ax[r, 1 + j].plot(x, a, color=col, label=G.TASKS[t]); ax[r, 1 + j].fill_between(x, a - b, a + b, color=col, alpha=.2, lw=0)
        ax[r, 1 + j].axvspan(*(c["ms"] if j == 0 else FIRST_LOW[s]["ms"]), color="0.9", zorder=0)
        ax[r, 1 + j].set(title=f"{s} sensors, {nm}", xlabel="ms from the first event", ylabel="fT"); ax[r, 1 + j].legend()
        print(f"{s}, {nm}: plotted means from {np.min([e[:, t].mean(1)[:, qq].mean((0, 1)).min() for t in (0, 1)]):.1f} to {np.max([e[:, t].mean(1)[:, qq].mean((0, 1)).max() for t in (0, 1)]):.1f} fT")
plt.tight_layout(); plt.show()
--- out
left, 1 to 40 Hz: plotted means from -30.8 to 25.4 fT
left, without the high-pass: plotted means from -7.8 to 54.9 fT
right, 1 to 40 Hz: plotted means from -39.4 to 30.7 fT
right, without the high-pass: plotted means from -53.7 to 11.6 fT
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/nb.txt | head -c 29500
```

```
with get_context("fork").Pool(4) as pool: GL = pd.DataFrame([r for r in pool.map(_glmm3, jobs, chunksize=1) if r])
show = lambda q: print(q.drop(columns=["cluster", "band"]).round(4).to_string(index=False))
f1 = GL[(GL.cluster == "first") & (GL.band == "1-40")]
print("coefficients are log odds per SD of activity (sd_fT gives the SD); inter is the CJ slope less the TOJ slope\nBASE:"); show(f1.iloc[:1])
print("all readings, 1-40 Hz:"); show(f1); print("variant without the 1 Hz high-pass:"); show(GL[(GL.cluster == "first") & (GL.band == "low")])
--- out
coefficients are log odds per SD of activity (sd_fT gives the SD); inter is the CJ slope less the TOJ slope
BASE:
 removed sensors  measure  slope   sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ    TOJ  se_TOJ  p_TOJ
    True    both rms_time  False 75.7074 0.0984   0.0138         0.0136          0.0003 0.0962 0.0373 0.0099 0.0805  0.0415 0.0523
all readings, 1-40 Hz:
 removed sensors  measure  slope    sd_fT  inter  p_inter  p_LR_no_inter  p_LR_task_only     CJ  se_CJ   p_CJ     TOJ  se_TOJ  p_TOJ
    True    both rms_time  False  75.7074 0.0984   0.0138         0.0136          0.0003 0.0962 0.0373 0.0099  0.0805  0.0415 0.0523
    True    both rms_time   True  75.7074 0.1055   0.0088            NaN             NaN 0.0962 0.0373 0.0099  0.1707  0.0932 0.0668
    True    both  rms_all  False  88.5530 0.1116   0.0048         0.0047          0.0003 0.0971 0.0364 0.0077  0.0701  0.0398 0.0782
    True    both  rms_all   True  88.5530 0.1159   0.0037            NaN             NaN 0.0971 0.0364 0.0077  0.1446  0.0840 0.0849
    True    both   signed  False  81.0251 0.1247   0.0015         0.0015          0.0001 0.1208 0.0285 0.0000 -0.0140  0.0277 0.6128
    True    both   signed   True  81.0251 0.1302   0.0010            NaN             NaN 0.1208 0.0285 0.0000 -0.0246  0.0444 0.5798
    True    left rms_time  False  76.6035 0.0831   0.0365         0.0361          0.0035 0.0673 0.0344 0.0502  0.
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +118001 $TMPDIR/nb.txt | head -c 29500
```

```
005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.428, all sensors 0.414, best sensor 0.735
   R4 single trials: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.128, all sensors 0.124, best sensor 0.315
   R5 0 to 1800 ms: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.382, all sensors 0.371, best sensor 0.688

--- out
   R8 unscaled signals: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.428, all sensors 0.415, best sensor 0.729
   zero at the trigger: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.429, all sensors 0.416, best sensor 0.728

--- out
   baseline: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.428, all sensors 0.415, best sensor 0.729
   T2 time constants: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.403, all sensors 0.391, best sensor 0.706

--- out
   no 1 Hz high-pass: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.357, all sensors 0.345, best sensor 0.630
   R2, penalty 1e-06: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.428, all sensors 0.415, best sensor 0.729

--- out
   R2, penalty 0.0001: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.428, all sensors 0.415, best sensor 0.729
   R2, penalty 0.01: largest positive cluster p = 0.0005, 99 sensors (left 46, right 51), centre x 0.0, y -0.2 cm; rho in it 0.419, all sensors 0.406, best sensor 0.712

[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147501 $TMPDIR/nb.txt
```

```
r 0.088
   R1 lags 0 to 1000: largest positive cluster p = 0.2269, 1 sensors (left 0, right 1), centre x 10.2, y -3.6 cm; rho in it 0.051, all sensors -0.015, best sensor 0.051

--- out
   R3 unisensory-free: largest positive cluster p = 0.0085, 7 sensors (left 0, right 7), centre x 9.2, y -3.3 cm; rho in it 0.052, all sensors -0.007, best sensor 0.058
   R4 single trials: largest positive cluster p = 0.0760, 3 sensors (left 0, right 3), centre x 10.1, y -3.6 cm; rho in it 0.013, all sensors -0.011, best sensor 0.015

--- out
   R5 0 to 1800 ms: largest positive cluster p = 0.1699, 1 sensors (left 0, right 1), centre x 10.6, y 4.7 cm; rho in it 0.088, all sensors -0.031, best sensor 0.088
   R8 unscaled signals: largest positive cluster p = 0.0005, 91 sensors (left 44, right 46), centre x 0.0, y 0.5 cm; rho in it 0.112, all sensors 0.102, best sensor 0.208

--- out
   zero at the trigger: largest positive cluster p = 0.2159, 1 sensors (left 0, right 1), centre x 6.4, y 12.5 cm; rho in it 0.050, all sensors -0.028, best sensor 0.050

--- out
   baseline: largest positive cluster p = 0.2214, 1 sensors (left 1, right 0), centre x -1.7, y -11.0 cm; rho in it 0.053, all sensors -0.034, best sensor 0.053
   T2 time constants: largest positive cluster p = 0.0495, 3 sensors (left 1, right 2), centre x 1.6, y -10.6 cm; rho in it 0.051, all sensors -0.026, best sensor 0.066

--- out
   no 1 Hz high-pass: largest positive cluster p = 0.0135, 5 sensors (left 0, right 5), centre x 5.7, y 11.3 cm; rho in it 0.084, all sensors -0.040, best sensor 0.109
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "untouched|ridge|temporal response function|tmin|lag |scal|normaliz|z-scor|fold" paper/*.txt | cut -c1-1500 | head -60; grep -n "1-40 Hz, .*combinations" $TMPDIR/nb.txt; python3 - <<'E'
import json
nb=json.load(open('reproduce_lerousseau_2022.ipynb'))
t=''.join(''.join(o.get('text',[])) for o in nb['cells'][42]['outputs']);print(t[-900:])
print(nb['metadata'])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/arch; cat > $TMPDIR/q.py <<'E'
import json,urllib.request,collections,re
q='{snapshot(datasetId:"ds003922",tag:"1.0.1"){size description{Name License} files(recursive:true){filename size annexed}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","User-Agent":"Mozilla/5.0"})
d=json.load(urllib.request.urlopen(r,timeout=120))["data"]["snapshot"]
f=d["files"];print(d["size"],len(f))
c=collections.Counter(re.sub(r"sub-[A-Za-z0-9]+","sub-X",re.sub(r"run-\d+","run-N",x["filename"])) for x in f)
for k,v in sorted(c.items()):print(v,k)
for x in f:
  if re.search(r"T1w|emptyroom.*fif|anat|coordsystem|deriv|code|surf|free",x["filename"]): print(x["filename"],x["size"])
E
python3 -I $TMPDIR/q.py; python3 -c "import mne,numba;print(mne.__version__)"; nproc
```

```
81285134094 680
1 .gitattributes
1 CHANGES
1 README
1 dataset_description.json
1 participants.json
1 participants.tsv
1 sourcedata/behavioral_data.txt
1 sourcedata/fig2b-c.csv
1 sourcedata/fig3b.csv
1 sourcedata/fig3c.csv
1 sourcedata/fig4.csv
13 sub-X/ses-01/anat/sub-X_ses-01_T1w.json
13 sub-X/ses-01/anat/sub-X_ses-01_T1w.nii.gz
13 sub-X/ses-01/meg/sub-X_ses-01_acq-calibration_meg.dat
13 sub-X/ses-01/meg/sub-X_ses-01_acq-crosstalk_meg.fif
13 sub-X/ses-01/meg/sub-X_ses-01_coordsystem.json
130 sub-X/ses-01/meg/sub-X_ses-01_task-mcd_run-N_channels.tsv
130 sub-X/ses-01/meg/sub-X_ses-01_task-mcd_run-N_events.tsv
130 sub-X/ses-01/meg/sub-X_ses-01_task-mcd_run-N_meg.fif
[... 90 more lines not kept]
```

**Agent**

Archive check: the T1s, coordinate files and empty-room recordings are all there, and no code is deposited. Next I'll read the paper's methods and run synthetic tests of the helpers.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('reproduce_lerousseau_2022.ipynb'))
t=''.join(''.join(o.get('text',[])) for o in nb['cells'][42]['outputs']);print(t[-700:])
x=open('paper/10.1038-s41467-022-29687-6.txt').read()
i=x.find('Model-based temporal response'); 
for m in re.finditer('emporal response function',x): pass
for k in ('MEG data preproc','MEG spatio-temporal clusters','Model-based temporal response functions','Multisensory Correlation Detector model fitting','MEG x behavior','MRI-MEG','source recon'):
    for m in list(re.finditer(k,x,re.I))[-1:]:
        print('\n=====',k,m.start());print(x[m.start():m.start()+3800])
E
python3 -c "
import numpy,scipy,pandas;print('ok')
import numba"; pip download mne==99 2>&1 | tail -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
x=open('paper/10.1038-s41467-022-29687-6.txt').read()
i=x.find('The dynamics of the MCD'); print(x[i:i+9000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
x=open('paper/10.1038-s41467-022-29687-6.txt').read()
i=x.find('MCD CORR is silent'); 
import re
for k in ('to zero','set to 0','two halves','single-trial'):
    for m in re.finditer(k,x): print('==',k,m.start(),x[max(0,m.start()-900):m.start()+500],'\n')
E
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install mne numba pandas scipy threadpoolctl statsmodels requests pypdf 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import mne;print(mne.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  export NUMBA_CACHE_DIR=$TMPDIR/nc PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
cat > $TMPDIR/ta.py <<'E'
import sys;sys.path.insert(0,'.')
import numpy as np,mcd as K,meg_stats as G,statsmodels.formula.api as smf,pandas as pd
# units vs direct convolution
tv,ta,tav=.13,.084,.519
t=np.arange(4200)/1000;f=lambda tau:t*np.exp(-t/tau);c=lambda a,b:np.convolve(a,b)[:4200]
I=K._IMP;u=K.units((130,84,519))
for q in range(6):
    A,V=c(I[q,0],f(ta)),c(I[q,1],f(tv));s1=c(A,f(tav))*V;s2=c(V,f(tav))*A
    assert all(np.allclose(a*b,d*b,rtol=1e-4,atol=1e-9+1e-6*np.abs(d*b).max()) for a,b,d in zip((A,V,s1*s2,s2-s1),(1e-3,1e-3,1e-6,1e-6),(u[q][0]/1,u[q][1],u[q][2],u[q][3]))) or print('mismatch',q,[np.abs(a-d).max()/np.abs(d).max() for a,d in zip((A,V,s1*s2,s2-s1),u[q])])
Z=np.array([K.zmeans(x) for x in K.TABLE1]);print('zCORR mean',Z[:,0].mean(0).round(2),'zLAG',Z[:,1].mean(0).round(2))
print('unit sd over 0-1s (A,V,CORR,LAG) unscaled:',G.mcd_250(K.TABLE1)[...,250:500].std((0,1,3)))
M=G.mcd_250(K.TABLE1)[...,250:500].transpose(2,0,1,3).reshape(4,-1);print('unit corr\n',np.corrcoef(M).round(2))
rng=np.random.default_rng(0);g=np.repeat(np.arange(13),60);x=rng.normal(size=780);b=rng.normal(0,.7,13)[g]
y=1+.3*x+b+rng.normal(size=780);r=K.lmm(y,np.c_[np.ones(780),x],g);m=smf.mixedlm('y~x',pd.DataFrame(dict(y=y,x=x,g=g)),groups='g').fit(reml=True)
print('lmm',r['beta'],r['se'],r['df'],'sm',m.params.values[:2],m.bse.values[:2])
# glmm coverage
bs=[];ses=[]
for s in range(60):
    b=rng.normal(0,.7,13)[g];yy=rng.random(780)<1/(1+np.exp(-(.2+.5*x+b)));r=K.glmm(yy,np.c_[np.ones(780),x],g);bs.append(r['beta'][1]);ses.append(r['se'][1])
print('glmm true .5',np.mean(bs),'sd',np.std(bs),'mean se',np.mean(ses))
# cluster FWER
nb,_=G.adjacency();fp=[];fF=[]
pos=rng.normal(size=(102,3))
for s in range(60):
    D=np.apply_along_axis(lambda v:np.convolve(v,np.ones(5),'same'),2,rng.normal(size=(26,102,40)))
    fp.append(min([c['p'] for c in G.clusters(G.tmap(D),nb,G.flip_null(D,nb,s,200),pos,pmax=1.01)]+[1])<.05)
    fF.append(G.f_clusters(D[:13],nb,s,200)[0][0][0]<.05)
print('FWER P1',np.mean(fp),'F13',np.mean(fF))
E
cat > $TMPDIR/tb.py <<'E'
import sys;sys.path.insert(0,'.')
import numpy as np,mcd as K,meg_stats as G
rng=np.random.default_rng(1);M=G.mcd_250(K.TABLE1);lg=np.arange(126)
sd=M[...,250:500].std((0,1,3));H=lambda p,w:np.exp(-.5*((lg*4-p)/w)**2)
def resp(u,h): # participant, seq, time(-200..1800)
    o=np.zeros((13,6,501))
    for i in range(13):
        for q in range(6): o[i,q,50:]=np.convolve(M[i,q,u]/sd[u],h)[250:250+451]
    return o
hp=lambda p:H(p,25)-H(p+70,35)
base={'A':resp(0,hp(100)),'V':resp(1,hp(130)),'C':resp(2,hp(150))}
def mk(w):
    s=sum(k*base[n]/base[n][...,50:300].std() for n,k in w.items());s=s*(1+.3*rng.normal(size=(13,1,1)))
    Y=np.repeat(s[:,:,None],6,2)
    n=rng.normal(size=(13,6,6,540));n=np.apply_along_axis(lambda v:np.convolve(v,np.hanning(20),'valid'),3,n)[...,:501]
    return Y+1.0*n/n.std()*Y[...,50:300].std()
for nm,w in (('A+V',dict(A=1,V=1)),('A+V+CORR',dict(A=1,V=1,C=1)),('CORR only',dict(C=1))):
    Y=mk(w)
    for sc in ('z',None):
        R,l=G.trf(Y,M,lam='grid',scale=sc)
        for a in (0,2,3,4,5): print(nm,'scale',sc,'lam %g'%l[a],'mean rho A,V,CORR,LAG',R[a].mean((0,1)).round(3),flush=True)
E
( timeout 300 $TMPDIR/v/bin/python $TMPDIR/ta.py > $TMPDIR/a.out 2>&1 & timeout 300 $TMPDIR/v/bin/python $TMPDIR/tb.py > $TMPDIR/b.out 2>&1 & wait ); cat $TMPDIR/a.out $TMPDIR/b.out
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > pd.py <<'E'
import pypdf,re,sys
t={n:'\n'.join(p.extract_text() for p in pypdf.PdfReader(f'paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM{n}_ESM.pdf').pages) for n in (1,2)}
print(t[1][:9000])
for m in re.finditer(r'baseline|regulari|lambda|tmin|lags|normali[sz]|FreeSurfer|finger',t[2]): print('##',t[2][max(0,m.start()-150):m.start()+200].replace('\n',' '))
E
v/bin/python pd.py
```

```
mismatch 0 [np.float64(0.9990000000000001), np.float64(0.999), np.float64(1.0), np.float64(0.9999999989999999)]
Traceback (most recent call last):
  File "/tmp/claude-1001/ta.py", line 9, in <module>
    assert all(np.allclose(a*b,d*b,rtol=1e-4,atol=1e-9+1e-6*np.abs(d*b).max()) for a,b,d in zip((A,V,s1*s2,s2-s1),(1e-3,1e-3,1e-6,1e-6),(u[q][0]/1,u[q][1],u[q][2],u[q][3]))) or print('mismatch',q,[np.abs(a-d).max()/np.abs(d).max() for a,d in zip((A,V,s1*s2,s2-s1),u[q])])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
A+V scale z lam 1e-06 mean rho A,V,CORR,LAG [ 0.512  0.51  -0.239  0.115]
A+V scale z lam 0.01 mean rho A,V,CORR,LAG [ 0.512  0.51  -0.245  0.118]
A+V scale z lam 1 mean rho A,V,CORR,LAG [ 0.511  0.511 -0.258  0.12 ]
A+V scale z lam 100 mean rho A,V,CORR,LAG [ 0.51   0.513 -0.29   0.136]
A+V scale z lam 10000 mean rho A,V,CORR,LAG [ 0.51   0.516 -0.293  0.132]
A+V scale None lam 1e-06 mean rho A,V,CORR,LAG [-0.039  0.104  0.315 -0.005]
A+V scale None lam 0.01 mean rho A,V,CORR,LAG [-0.039  0.104  0.315 -0.005]
A+V scale None lam 1 mean rho A,V,CORR,LAG [-0.039  0.104  0.315 -0.005]
A+V scale None lam 100 mean rho A,V,CORR,LAG [-0.039  0.104  0.315 -0.005]
A+V scale None lam 10000 mean rho A,V,CORR,LAG [-0.039  0.104  0.315 -0.005]
A+V+CORR scale z lam 1e-06 mean rho A,V,CORR,LAG [0.443 0.424 0.208 0.123]
A+V+CORR scale z lam 0.01 mean rho A,V,CORR,LAG [0.443 0.424 0.209 0.124]
A+V+CORR scale z lam 1 mean rho A,V,CORR,LAG [0.444 0.425 0.209 0.127]
A+V+CORR scale z lam 100 mean rho A,V,CORR,LAG [0.447 0.427 0.216 0.156]
[... 16 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  export NUMBA_CACHE_DIR=$TMPDIR/nc PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python3 - <<'E'
import os
T=os.environ['TMPDIR'];s=open(T+'/ta.py').read().split('\n')
i=[k for k,l in enumerate(s) if 'assert all' in l][0]
s[i]="    e=[np.abs(a*w-d).max()/np.abs(d).max() for a,w,d in zip((A,V,s1*s2,s2-s1),(1e3**0,1,1,1),u[q])]; r=[float(np.median(d[500:900]/a[500:900])) for a,d in zip((A,V,s1*s2),u[q])]; e=[float(np.abs(a*k-d).max()/np.abs(d).max()) for a,d,k in zip((A,V,s1*s2),u[q],r)]; print(q+1,'scale',r,'residual',e)"
j=[k for k,l in enumerate(s) if l.startswith('rng=')][0]
open(T+'/ta1.py','w').write('\n'.join(s[:j]))
open(T+'/ta2.py','w').write('\n'.join(s[:5]+s[j:]))
b=open(T+'/tb.py').read();b=b[:b.index("for nm,w in")]
open(T+'/tc.py','w').write(b+'''
src=open('meg_stats.py').read()
assert 'ev[-1] * 1e-12' in src
import types
G2=types.ModuleType('G2');exec(compile(src.replace('ev[-1] * 1e-12','-np.inf').replace('@njit(cache=False, parallel=True)','').replace('@njit(cache=False)',''),'G2','exec'),G2.__dict__)
M1=M[:,:,:,250:500];print('unit sd A,V,CORR,LAG',sd,'max variance ratio',(sd.max()/sd.min())**2)
X=[]
for cut in (1e-12,):
    k=250+np.arange(250)[:,None]-np.arange(126)[None];X=M[...,k].transpose(0,1,3,2,4).reshape(78*250,-1);X=X-X.mean(0)
    for nm,Q in (('unscaled',X),('z',X/np.repeat(sd,126))):
        ev,W=np.linalg.eigh(Q.T@Q);keep=ev>ev[-1]*cut;P=(W[:,keep]**2).sum(1).reshape(4,126).sum(1)
        print(nm,'directions kept',keep.sum(),'of 504; share of each unit lag space kept (of 126)',P.round(1))
Y=mk(dict(A=1,V=1))
L=np.zeros(1)
# exact unscaled ridge = z-scored ridge with penalty lam/sd^2 per unit: solve in z coordinates
Z=X/np.repeat(sd,126);y=Y[...,50:300].transpose(0,1,3,2).reshape(78,250,6);Zf=Z.reshape(78,250,504);ym=y-y.mean((0,1))
GG=np.einsum('fti,ftj->fij',Zf,Zf,optimize=True);HH=np.einsum('fti,fts->fis',Zf,ym,optimize=True)
for lam in (1e-6,1e4):
    R=np.zeros((78,6,4))
    for f in range(78):
        tr=np.arange(78)!=f;B=np.linalg.solve(GG[tr].sum(0)+np.diag(np.repeat(lam/sd**2,126)+1e-7),HH[tr].sum(0))
        for u in range(4):
            s=slice(u*126,u*126+126);p=Zf[f][:,s]@B[s]
            R[f,:,u]=[np.corrcoef(p[:,c],y[f][:,c])[0,1] for c in range(6)]
    print('exact unscaled ridge, A+V data, lam',lam,R.mean((0,1)).round(3),flush=True)
print('helper unscaled, lam 1e-6',G.trf(Y,M,lam=1e-6,scale=None)[0].mean((0,1)).round(3),'; helper z',G.trf(Y,M,lam=1e-6)[0].mean((0,1)).round(3))
''')
E
P=$TMPDIR/v/bin/python
(for t in ta1 ta2 tc; do timeout 240 $P $TMPDIR/$t.py > $TMPDIR/$t.out 2>&1 & done; wait); for t in ta1 ta2 tc; do echo "== $t"; tail -25 $TMPDIR/$t.out; done
```

```
== ta1
1 scale [999.9999999999925, 999.9999999999894, 9.999999999999707e+17] residual [2.980994422534436e-15, 6.042011755922306e-15, 7.522701586846647e-15]
2 scale [999.9999999999893, 999.9999999999876, 9.999999999999638e+17] residual [6.292147577825683e-15, 4.936735893404762e-15, 7.202870343525562e-15]
3 scale [999.999999999993, 999.9999999999833, 9.999999999999629e+17] residual [3.734549656437363e-15, 9.379760554666088e-15, 3.679953469177439e-15]
4 scale [999.9999999999905, 999.9999999999818, 9.999999999999589e+17] residual [5.1093623202036754e-15, 8.333422804333596e-15, 6.841389287726029e-15]
5 scale [999.9999999999932, 999.9999999999857, 9.999999999999642e+17] residual [2.885910349131704e-15, 4.442218584792541e-15, 4.524015198163624e-15]
6 scale [999.9999999999948, 999.9999999999857, 9.999999999999644e+17] residual [2.817007543306986e-15, 8.011811560533738e-15, 4.30769253740175e-15]
zCORR mean [-1.06  0.32  0.39 -1.18  1.65 -0.12] zLAG [-1.76 -0.04  1.63  0.45 -0.15 -0.12]
unit sd over 0-1s (A,V,CORR,LAG) unscaled: [1.91087586e+02 3.80098092e+02 2.14782837e+21 2.30368939e+10]
unit corr
 [[ 1.    0.2   0.45  0.32]
 [ 0.2   1.    0.26 -0.4 ]
 [ 0.45  0.26  1.    0.03]
 [ 0.32 -0.4   0.03  1.  ]]
== ta2
lmm [0.75808399 0.36328538] [0.18527499 0.03441505] [ 11.99904121 766.30238297] sm [0.75808399 0.3632855 ] [0.18528786 0.03441687]
glmm true .5 0.5180680724377026 sd 0.08804681854151356 mean se 0.08279382604389629
FWER P1 0.03333333333333333 F13 0.05
== tc
unit sd A,V,CORR,LAG [1.91087586e+02 3.80098092e+02 2.14782837e+21 2.30368939e+10] max variance ratio 1.2633805912854797e+38
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q2.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds003922",tag:"1.0.1"){files(recursive:true){filename urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","User-Agent":"Mozilla/5.0"})
f={x["filename"]:x["urls"][0] for x in json.load(urllib.request.urlopen(r,timeout=120))["data"]["snapshot"]["files"]}
n=0
for k,u in f.items():
    if k.endswith("T1w.json"):
        t=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read().decode()
        n+="AnatomicalLandmarkCoordinates" in t; last=t
print(n,"T1w.json with landmarks");print(last)
E
timeout 100 python3 -I $TMPDIR/q2.py
```

```
13 T1w.json with landmarks
{
    "AnatomicalLandmarkCoordinates": {
        "LPA": [
            198.25612873774816,
            160.24354393893807,
            129.80440956067895
        ],
        "NAS": [
            133.32723432437948,
            124.66611047760784,
            224.18442475954336
        ],
        "RPA": [
            58.005088814392224,
            155.21564265624139,
            127.33325007790418
        ]
    }
}
```

**Agent**

# Verifier report, round 1: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

**Rule used for the TRF claims.** I judged each claim on the notebook's stated base, with R7 free, as the criteria say ("under one reading of R7"). Where another reading would change the outcome, I say so.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| judgments-weakly-correlated | reproduced | TOJ on CJ, raw proportions: β = 0.267 ± 0.076, p = 0.0008, in both the mixed and the ordinary model (cell 19). |
| fig2b-mcdcorr-predicts-causality | partially_reproduced | β is positive with p far below 0.001. T1 gives β 1.63 (within tolerance) but R² 0.67–0.71. T2 gives R² 0.93 but β 2.16. No allowed combination matches both (cell 23). |
| fig2c-mcdlag-predicts-order | reproduced | T1 gives β 0.994 and per-participant R² 0.763–0.771. T2 gives 1.014 and 0.778–0.784. Both are within tolerance. It fails if R² is 1 − SSE/SST from the random-intercept model (0.49). |
| corr-better-predictor-than-lag | partially_reproduced | T2: CORR is higher with p < 0.05 in every R² variant, but the differences (0.169–0.426) exceed 0.158. T1: no significant difference. The 0.151–0.153 match comes only from exchanging sequences 2 and 6, which is not an allowed reading. |
| table1-time-constants | partially_reproduced | τV > τA in 13 of 13. The means are 98.7, 69.5 and 991 ms, so only τA is within tolerance, under both links (cell 21). |
| suppfig2-rt-faster-causality | reproduced | CJ is faster by 0.111 s, p = 1e-31; over 13 means p = 0.012. The log-RT variant is not significant (p = 0.19). |
| epochs-kept | reproduced | 99.91% kept under both gradiometer units (tolerance 97.8–100). |
| fig3a-task-cluster | partially_reproduced | Left + cluster at 736–876 ms (p = 0.001) and right − cluster at 712–832 ms (p = 0.0007), with the right polarity and sides. Neither covers 700 ms and no limit is within tolerance. Mean absolute field on the right is larger in TOJ (26.0 against 24.0 fT). |
| suppfig5-cluster-without-removal | partially_reproduced | Both sides are significant (732–876 and 708–832 ms), but no limit matches in the base. |
| suppfig6-no-finger-effect | not_reproduced | Finger p = 0.024 and task × finger p = 0.008, with 3 clusters each, stable over seeds (cell 40). See problem 2. |
| fig3b-cluster-tracks-mcdcorr-causality | partially_reproduced | Base β = 1.82 fT, p = 0.049. None of 36 combinations is within 9.66 ± 4.03 with p < 0.05; 10 are positive with p < 0.05. |
| fig3b-no-mcdcorr-effect-order | reproduced | Base β = 0.37 fT, p = 0.64. 7 of 36 other combinations have p < 0.05, all with the signed measure. |
| fig3b-mcdcorr-by-task-interaction | not_reproduced | Base p = 0.23; none of 36 combinations is significant. |
| cluster-no-mcdlag-effect | partially_reproduced | CJ p = 0.50, but TOJ p = 0.012 (β = −1.99). |
| fig3c-activity-predicts-causal-report | reproduced | Interaction p = 0.014; CJ coefficient +0.096, p = 0.0099. The full model beats the simpler ones. |
| fig3c-activity-not-predict-order-report | reproduced | TOJ p = 0.052, which is borderline and far from the printed 0.90. |
| fig3d-cluster-sources | blocked (other) | Individual FreeSurfer and BEM reconstruction was not run. The data exist (see below). |
| suppfig4-late-cluster | not_reproduced | Left 1648–1752 ms has its onset out of tolerance. Right 1600–1712 ms has its onset in tolerance. Neither lasts to 1800 ms, and neither is joined to the first cluster. Only the variant without the paper's 1 Hz high-pass matches (1480 and 1448 ms, to the end). |
| suppfig4-late-cluster-no-behavior-link | not_reproduced | CJ p = 0.047, TOJ p = 0.009. In the variant without the high-pass, CJ p = 0.002. |
| suppfig4-late-cluster-reaction-time | not_reproduced | (a) p = 0.56, (b) p = 0.74, (c) p = 0.41. In the variant without the high-pass the sign is opposite to the claim. |
| suppfig4-late-cluster-sources | blocked (other) | As fig3d. |
| fig4b-audio-localizer-mcda | partially_reproduced | Bilateral cluster of 97 sensors, p = 0.0001. ρ is 0.261, 0.249 and 0.500 (cluster, all sensors, best sensor) against 0.15. It does match the deposited fig4.csv (0.256). |
| fig4b-visual-localizer-mcdv | partially_reproduced | Bilateral cluster of 99 sensors, p = 0.0001. ρ is 0.428, 0.415 and 0.729 against 0.11. |
| fig4b-causality-mcda | partially_reproduced | Significant and bilateral; ρ 0.193, 0.188 and 0.440 against 0.14 or 0.16. R3, R4, R5 and T2, each varied alone, give a matching ρ. |
| fig4b-causality-mcdv | partially_reproduced | Significant and bilateral; ρ 0.384, 0.372 and 0.689 against 0.18. Penalty 100 would match (0.170). |
| fig4b-causality-mcdcorr | not_reproduced | No significant positive cluster (p = 0.41); mean ρ = −0.034. R3, T2 and penalties of 1 or more give only 5–9 sensors. The R8 "match" is an artefact (problem 1). |
| fig4b-causality-no-mcdlag | not_reproduced | A positive cluster of 11 right frontal sensors, p = 0.0026, significant over all seeds. |
| fig4b-order-mcda | partially_reproduced | Significant and bilateral; ρ 0.186, 0.179 and 0.380 against 0.13. T2 and R4 would match. |
| fig4b-order-mcdv | partially_reproduced | Significant and bilateral; ρ 0.391, 0.383 and 0.684 against 0.16. Penalty 100 would match. |
| fig4b-order-mcdlag | not_reproduced | Base cluster p = 0.11 (2 sensors), best ρ 0.072. Significant frontal clusters appear in other readings (lags 0–1000, penalties 1 and 100), with ρ below tolerance. |
| fig4b-order-mcdcorr | not_reproduced | Base p = 0.16 (2 sensors); mean ρ = −0.032. The R8 result is the same artefact. |
| fig4c-unit-sources | blocked (other) | As fig3d. |
| fig4c-mcdlag-no-source | blocked (methods_underspecified) | No test is named, and no code is in the archive. |
| suppfig7-stable-across-halves | not_reproduced | MCD_CORR is not significant in either half in either task. |
| suppfig8-stable-ambiguous-stimuli | not_reproduced | MCD_CORR is absent in both tasks, and MCD_LAG is present in CJ and absent in TOJ. |
| suppfig9-sensitivity | reproduced | All 22 combinations above the line are significant in all five seeds. The analysis is circular, uncorrected, and uses this attempt's narrower cluster. |

**Blocked claims, checked against the archive.**
- **Available:** the file list has a T1w image for all 13 participants, and every T1w.json has fiducial coordinates. Coordsystem files for all 13 and 8 empty-room recordings are also there.
- **Missing:** there are no FreeSurfer derivatives and no code.
- **What follows:** the source claims are not blocked by missing data. "Not runnable" is a tooling and time limit. An approximate test on MNE's fsaverage template was possible, but it would depart from the Methods.

## B. Problems

1. **[affects a conclusion] `meg_stats.trf`, "R8 unscaled signals" (cells 52–72).** This variant is a numerical artefact and not a ridge fit on unscaled signals.
   - **Cause:** the helper drops directions with `ev > ev[-1] * 1e-12`. Unscaled, the units' standard deviations are about 2e2 (A), 4e2 (V), 2e21 (CORR) and 2e10 (LAG). I found that 126 of 504 directions survive, all from MCD_CORR, so A, V and LAG are removed.
   - **Test:** on synthetic data driven by A and V only, the helper's unscaled mode gives MCD_CORR ρ = +0.32. An exact unscaled ridge gives −0.24, the same as the z-scored fit.
   - **Consequence:** the 91–92 sensor MCD_CORR clusters in cells 62 and 72 must not be cited as support, and the R8 rows for MCD_A, MCD_V and MCD_LAG in AV blocks are also invalid. R8 was in effect never tested. At these penalties a correct version should be close to the base.

2. **[affects a conclusion] Cell 40, `suppfig6-no-finger-effect`.**
   - The criterion leaves the observations open (13 participants, or participant by sequence where all cells exist). Only the first was run.
   - Cells are averaged over trials without balancing sequences. Response depends strongly on sequence, so "finger" is confounded with the stimulus. Without unisensory removal, the smallest-p finger cluster is at 48–84 ms (68 sensors), which looks sensory.
   - The not_reproduced outcome follows the base criterion, but it may not reflect a finger effect.

3. **[affects a conclusion] TRF base settings (cell 52, `trf` defaults).** Lags 0–500 ms, nested penalty and z-scoring are the author's choices, but the notebook never states them as assumptions. For MCD_A and MCD_V the choice decides between partial and full reproduction (see A).

4. **[does not affect a conclusion] `fit_tau` and `BOUNDS`, cell 21.**
   - 3–4 participants sit at the author's search bounds (τA = 10 ms or τAV = 3000 ms), so the means of τV and τAV depend on those bounds.
   - The search is not fully converged: seed 3 gives other means, and the ten repeats differ by up to 69 log-likelihood units.
   - The partial outcome stands. All T2 readings inherit these values.

5. **[does not affect a conclusion] Sequences 2 and 6, cells 9, 17 and 23.**
   - Exchanging them lowers the negative log likelihood under Table 1 from 5797 to 5325. It also brings R² and the R² difference close to the paper's.
   - This suggests the authors' fit used exchanged labels. The photodiode supports the notebook's mapping.
   - The exchange was not carried into the time-constant fit, fig3b or the TRFs, so its effect there is unknown.

6. **[does not affect a conclusion] Cell 33.** The criterion requires a larger absolute response in CJ. This fails on the right side and should be stated with the outcome.

7. **[does not affect a conclusion] Topography.** "Posterior" is judged against y = 0 without showing the mean sensor position. The MCD_V clusters cover 98–100 of 102 sensors, with centres at y = −0.2 to −0.3 cm. Their score-weighted centres are at y = +0.9 to +1.0 cm, in front. "Posterior" is not demonstrated.

8. **[does not affect a conclusion] Cross-validation design (the paper's own).** The left-out sequence is still in the training set from 12 other participants. The scores therefore show reproducible stimulus-locked responses, not generalisation to new sequences.

9. **[does not affect a conclusion] Smaller points.**
   - Peak-to-peak rejection uses −200 to 1800 ms from the trigger, not from the first event (`load_subject`).
   - TRF variants fix the penalty at 1e-6 as "the base's choice in most folds", but CJ chose 1e-4 in all 78. The R2 grid shows no difference.
   - Unisensory removal per run, and scoring only within each half for suppfig7, are named in the claims file but were not run.
   - The blink component left participant Cb140229's EOG correlation unchanged (0.26 to 0.29).

10. **[does not affect a conclusion] Claims file.** It repeats the paper's statement that the code is in the dataset. The archive holds none, as cell 13 shows. I found no misreading of the paper that changes an outcome.

**Helper checks that passed on synthetic input.**
- Model units equal direct convolution, up to a constant scale.
- `lmm` matches statsmodels.
- `glmm` recovers a known slope with correct standard errors.
- The sign-flip and F cluster tests hold their error rate (0.03 and 0.05 over 60 null runs each).
- The z-scored `trf` recovers MCD_CORR when it is present (ρ = 0.21) and gives a negative score when it is absent.

## C. What I could not check

- **SSS, ICA and filtering on real data.** `check_sss` is described as run outside the notebook. Its printed value and the ICA maps would have helped.
- **A correct R8.** Needed: the unscaled fit without the eigenvalue cutoff, with the number of directions kept, the unit standard deviations and the penalty chosen.
- **The finger confound.** Needed: the participant by sequence ANOVA, or sequence-balanced cell averages, with cell counts per sequence.
- **Whether exchanging sequences 2 and 6 explains Table 1, fig3b and the MCD_CORR TRF.** Needed: those three analyses with the exchange.
- **How far the time constants depend on the bounds.** Needed: a fit with wider bounds and the log likelihood for each seed.
- **Topography.** Needed: the mean sensor position and the cluster maps with significant sensors marked. Cell 74 shows scores only.
- **Source claims.** No source output exists to check.

## End of run

25 turns, 4 minutes, $2.25 at API prices, result: success.
