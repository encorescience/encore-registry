# coen-cagli-2015 · author-revise-1 · run 49194682655

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/coen-cagli-2015/verifier-1-report.md; ls entries/coen-cagli-2015 entries/coen-cagli-2015/*
```

```
Mon Dec 14 02:06:04 UTC 2026
A. Outcome per claim (25 claims, from the claims file)

| claim id | my outcome | reason |
|---|---|---|
| fig1-mean-mr | reproduced | Four readings fall within 0.71 ± 0.02 (cell 19): (a,c,e) 0.691, (b,c,e) 0.712, (b,c,f) 0.711, (a,d,f) 0.724. But the selected neurons number 293 or 247, not 207 (cell 17). |
| fig1b-grating-correlation | partially_reproduced | The correlation is positive and permutation p < 0.0001 under reading (a, phases averaged). Its best rho is 0.374 (spont SD), just below the 0.378 lower bound (cell 21). Every other grating reading is far off. |
| fig1c-nmr | partially_reproduced | The geometric mean is 1.488 (in 1.48 ± 0.01) and the values span 0.012 to 33. The case count is 25,626 (16,022 under the resp SD) against 38,591 ± 3,859 (cell 23). No reading meets all three conditions. |
| fig1c-significant-weaker | partially_reproduced | The fraction with NMR > 1 is 0.92 to 0.95, within tolerance. The significant count is 7,566 to 10,684 against 17,200 ± 1,720 (cell 26), so the count condition fails. |
| sel-126-modulated | reproduced | Several criterion readings fall in 126 ± 12.6: resp-SD likelihood-ratio test 122, spont-SD cross-validated (a, both, pairs) 137 (cell 35). This holds only by the criterion's letter. The starting pool is 271 or 229 modelled neurons, not 207, and the spont-SD LRT subset the notebook then uses has 147. |
| fig2-standard-model | partially_reproduced | The only criterion-reading hit (resp, b, d, f, per-pair averaging, 0.512) is an artefact: its median is −0.049 and other per-pair means reach ±1e26 (cell 39). The defensible pooled variant with the sampling oracle gives 0.474 (spont), at the edge of tolerance, and 0.347 (resp). |
| fig3a-surround-drive | not_reproduced | Strong against weak drive gives 0.646 vs 0.695 (paper 0.53 vs 0.62), both outside tolerance. The ±1 SD comparison is significant (p = 0.0016) where the paper reports p = 0.73 (cell 43). |
| fig6a-homogeneous-more-suppressive | n
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
819 docs/protocol.md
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
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 199,
 "limit": 620
}
```

```
199	## Author
200	
201	The workflow puts the paper under `paper/`, as for the reader. Read it to
202	understand the claims, their data and their figures. The claims file still
203	decides what is tested: do not change a claim's statement, expected values or
204	criterion. A method detail the claims file lacks is taken from the paper
205	(step 6).
206	
207	**Time.** An author run is stopped five hours after it starts, and whatever
208	is not recorded by then is lost. The prompt says when the run started and the
209	time by which to finish. Check the clock (`date -u`) between steps. When that
210	time comes, stop analysing and finish: record each claim not yet tested as
211	blocked, `too_large` where the computation is what stopped it, saying how far
212	it got, then write the attempt record and run the entry's checks. A record
213	with some claims blocked for time is worth more than a run that is cut off.
214	
215	### 1. Establish what can be tested
216	
217	Do this before any analysis.
218	
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep coen; ls questions | grep coen; ls executed/coen-cagli-2015 2>/dev/null; wc -l entries/coen-cagli-2015/* attempts/coen-cagli-2015-01.yaml; cat entries/coen-cagli-2015/entry.yaml; ls transcripts/coen-cagli-2015
```

```
coen-cagli-2015-01.yaml
reproduce_coen_cagli_2015.ipynb
result.json
    56 entries/coen-cagli-2015/README.md
    23 entries/coen-cagli-2015/entry.yaml
   616 entries/coen-cagli-2015/pvc8.py
  2134 entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb
     6 entries/coen-cagli-2015/requirements.in
  1537 entries/coen-cagli-2015/requirements.lock.txt
   482 attempts/coen-cagli-2015-01.yaml
  4854 total
schema_version: 1
name: coen-cagli-2015
type: reproduction
title: Flexible gating of surround suppression in macaque V1 (Coen-Cagli, Kohn and Schwartz 2015)
description: Tests the findings of Coen-Cagli, Kohn and Schwartz (2015) on CRCNS pvc-8, which holds
  Utah-array recordings from V1 of three anesthetized macaques shown 270 natural images at two sizes
  and static gratings, with the filters and the per-image probabilities of homogeneity of the paper's
  model. It measures surround suppression by natural images, fits the standard and flexible
  normalization models, and compares suppression for images inferred homogeneous and heterogeneous.
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/coen-cagli-2015-01.yaml"
}
```

```
1	schema_version: 3
2	id: coen-cagli-2015-01
3	datasets:
4	- archive: crcns
5	  id: pvc-8
6	  version: unversioned
7	  doi: 10.6080/K0SB43P8
8	  relation: primary
9	paper: doi:10.1038/nn.4128
10	date: 2026-12-13
11	entry: coen-cagli-2015
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python -c "
import json;nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print('=====',i,c['cell_type'],c['metadata'].get('tags'),len(s.splitlines())); print(s[:300])
"
```

```
===== 0 markdown None 61
# Coen-Cagli, Kohn & Schwartz (2015) on CRCNS pvc-8

Paper: R. Coen-Cagli, A. Kohn, O. Schwartz, "Flexible gating of contextual influences in natural
vision", *Nature Neuroscience* 18, 1648-1655 (2015), doi:10.1038/nn.4128. The claims file
(`claims/coen-cagli-2015.yaml`) was written from the accepte
===== 1 code None 18
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import time, resource, warnings
import numpy as np
from scipy import stats
import pvc8

warnings.filterwarnings("ignore", category=RuntimeWarning)

===== 2 code None 11
# Stream the ten sessions; keep the images of one session per stimulus set (01 and 08).
[... 598 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
for i in [1,14,15,16,17,31,34,35,36,37,39,41,42,44]:
    c=nb['cells'][i]; print('=====',i); print(''.join(c['source']))
"
```

```
===== 1
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import time, resource, warnings
import numpy as np
from scipy import stats
import pvc8

warnings.filterwarnings("ignore", category=RuntimeWarning)
PAPER = "coen-cagli-2015"
T0 = time.time()

def rng_for(claim, k=0):
    return np.random.default_rng(pvc8.seed(PAPER, claim, k))

def fmt_ci(ci):
    return f"[{ci[0]:.3f}, {ci[1]:.3f}]"
===== 14
[... 209 more lines not kept]
```

**Agent**

Now the helper's model fitting and CV code.

**Agent calls Bash**

```bash
grep -n "def \|p_full\|_starts" pvc8.py | head -80
```

```
34:def url(name):
38:def read_mat(session):
46:def checksums():
52:def zip_listing():
59:def load_session(session, keep_images=False, psth_bin=10):
106:def size_idx(session):
123:def rates(d, neurons):
130:def responsive(R, S, sd="spont", spont="pooled"):
153:def mr_matrix(R, zero="drop"):
174:def gmean(x):
180:def boot_ci_gmean(x, rng, n=10000, level=0.68):
189:def _t(x):
193:def boot_paired_t(diff, rng, n=25000, alternative="less", chunk=5000):
216:def _welch(a, b):
220:def boot_unpaired_t(a, b, rng, n=25000, chunk=5000):
236:def seed(paper_key, claim_id, k=0):
266:def _pyr(img, order, tw):
272:def filter_geometry(order, tw, size=320):
292:def filter_outputs(images, configs, levels=range(HEIGHT)):
328:def neuron_energies(fo, tuning, animal, mirror=False, level_offset=1, dist=1):
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "offset": 120,
 "limit": 60
}
```

```
120	
121	
122	# ---- responses and the response criterion ---------------------------------------
123	def rates(d, neurons):
124	    """Firing rates (spikes/s): response [n, stim, trial] and spontaneous [n, stim, trial]."""
125	    R = d["resp"][neurons].astype(float) / ((RESP_WIN[1] - RESP_WIN[0]) / 1000)
126	    S = d["spont"][neurons].astype(float) / (SPONT_MS / 1000)
127	    return R, S
128	
129	
130	def responsive(R, S, sd="spont", spont="pooled"):
131	    """Images whose small version drives the neuron [n, 270] (bool).
132	
133	    [paper] Characterization: "only those images with R small at least 1 standard
134	    deviation above the spontaneous rate". [claim] fig1-mean-mr: the SD is (a) that of
135	    the spontaneous rate across trials (sd="spont") or (b) that of the small-image
136	    response across trials (sd="resp"). The spontaneous rate is pooled over every blank of
137	    the session (spont="pooled"; one rate per neuron, as the dashed line of Fig. 1a), or
138	    taken after that image's own presentations (spont="image"), the header's open question.
139	    """
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "offset": 370,
 "limit": 200
}
```

```
370	# fitted in log space from a fixed grid of starts.
371	FLOOR = 1.0 / 20
372	# [standard] bounds on the log parameters (alpha, sigma, beta, gamma, n), with the energies
373	# scaled to the neuron's median E_RF: sigma 0.01-100, beta and gamma 1e-4 to 1e4, n 0.05-6.
374	# Without a floor on sigma, a fit with sigma = beta = 0 predicts unbounded responses when
375	# the gate removes the surround term (one neuron gave a prediction quality of -7e13).
376	LB = np.log([1e-8, 1e-2, 1e-4, 1e-4, 0.05])
377	UB = np.log([1e8, 1e2, 1e4, 1e4, 6.0])
378	
379	
380	def _predict(p, X, kind):
381	    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
382	        a, s, b, g, n = (np.exp(np.clip(v, -50, 50)) for v in p)
383	        Erf, Ek, Es, gate = X
384	        if kind == "center":
385	            mu = a * Erf ** n
386	        else:
387	            if kind == "nosurround":
388	                g = 0.0
389	            mu = a * (Erf / (s + b * Ek + g * gate * Es)) ** n
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb'))
for i in [2,14,16,17,32,33,35,36,37,39,42,44,47,90]:
    c=nb['cells'][i]; print('=====',i)
    for o in c.get('outputs',[]): print(''.join(o.get('text',''))[:3000])
"; nproc; free -g
```

```
===== 2
session 01: md5 da2639f93a1ac778e8ff6e0747e67853 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 02: md5 3af25f9d950d9445d9b6534b05b8b49f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 03: md5 afae73b9c4e5b76aedee7ae1dfbead9b matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 04: md5 1f259117eea6ecce1362cbcbc88f6f3c matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 05: md5 5e550dae6c31749701bb16e1acc5d97f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 06: md5 2a6469f275a07caf3c48c95bd11fb6eb matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 07: md5 6720448e0c5ff1b1cd62095b1cd847f7 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 08: md5 2b31ed913332f5a2607b41ec1d00d887 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 09: md5 908148cac60e634e331cd5de6caeed6f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True

session 10: md5 e632c5e92f650240036b1d1920548a5a matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l claims/coen-cagli-2015.yaml; ls questions | head; ls paper; grep -n "S8\|heuristic" -i paper/* | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "supp-modeling-heuristic" -A40 claims/coen-cagli-2015.yaml | head -60; grep -n "fig1-mean-mr" -A50 claims/coen-cagli-2015.yaml | head -70
```

```
725:    as in supp-modeling-heuristic. Reproduced when the three comparisons are significant (p <
726-    0.05) in the paper's direction; the values are reported against tolerance.
727-  data: with_inputs
728-- id: supp-fig1-center-model
729-  statement: A center model without normalization predicts responses barely better than the null
730-    model (mean prediction quality 0.13, c.i. 0.06 to 0.21), and the flexible model outperforms
731-    the standard model for every alternative surround and normalization form tested (p < 0.0001).
732-  source: Supplementary Figure 1 legend
733-  quote: For this model, the prediction quality was on average 0.13 (c.i.=[0.06 0.21])
734-  statistics:
735-  - about: center model prediction quality
736-    ci:
737-      level: 0.68
738-      low: 0.06
739-      high: 0.21
740-    n: 126 neurons
741-  - about: flexible against standard, every surround variant
742-    test: bootstrap paired t-test, one-sided
743-    p: 0.0001
744-    p_relation: "<"
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 876,902p claims/coen-cagli-2015.yaml; sed -n 1090,1600p paper/10.1038-nn.4128.txt | grep -v "^\s*$" | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import pypdf" 2>&1; pdfinfo paper/10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf 2>&1 | head -5; pdftotext -f 1 -l 2 paper/10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf - 2>&1| head -20; pdftotext -f 1 -l 1 paper/10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf - | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf",
 "pages": "6-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Eq. S8 is readable from the PDF, so the heuristic claim can be computed. Now exploring the image-set readings on the data.

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
import json
nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
src="\n\n".join(''.join(nb['cells'][i]['source']) for i in [1,2,16])
open('/tmp/claude/dev_load.py','w').write(src) if False else None
import os
open(os.environ['TMPDIR']+'/dev_load.py','w').write(src)
EOF
echo $TMPDIR; grep -n "def load_session" -A45 pvc8.py | head -60
```

```
/tmp/claude-1001
59:def load_session(session, keep_images=False, psth_bin=10):
60-    """Reduce one session to what the analyses use.
61-
62-    Returns a dict with, for every channel of the file:
63-      resp   [neuron, stim, trial] spike counts 50-150 ms after onset
64-      spont  [neuron, stim, trial] spike counts in the last 50 ms of the blank
65-      psth   [neuron, stim, bin] trial-summed counts in `psth_bin` ms bins from onset
66-             to the end of the blank (for the clock check)
67-      indcent, rf_spatial, rf_tuning, p_homog as in the file
68-      images (uint8, [stim, 320, 320]) when keep_images
69-    """
70-    m, md5, crc = read_mat(session)
71-    rt = m["resp_train"]
72-    bl = m["resp_train_blk"]
73-    T = rt.shape[-1]
74-    full = np.concatenate([rt, bl], axis=-1)
75-    del rt, bl
76-    a, b = RESP_WIN
77-    resp = full[..., a:b].sum(-1, dtype=np.int16)
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; cat > $TMPDIR/explore1.py <<'EOF'
exec(open(os.environ['TMPDIR']+'/dev_load.py').read()) if False else None
EOF
cat > $TMPDIR/explore1.py <<'EOF'
import os
exec(open(os.environ['TMPDIR']+'/dev_load.py').read())
FIN = np.isfinite(PS) & np.isfinite(PL)
T = TUNED
print("tuned", T.sum())
nn = FIN.sum(1)
print("non-NaN per tuned neuron: quantiles", np.percentile(nn[T],[0,10,25,50,75,90,100]))
print("tuned neurons with >=4 non-NaN:", (nn[T]>=4).sum(), "cases", nn[T][nn[T]>=4].sum(), "zero:", (nn[T]==0).sum())
for a in (1,2,3):
    m = T & (NEU[:,1]==a); print(" animal",a,"tuned",m.sum(),">=4:",(nn[m]>=4).sum(),"cases",nn[m].sum())
Rs = R_all[:,0:540:2]; m_ = Rs.mean(-1); ntr = Rs.shape[-1]
mu = S_all.mean((1,2))[:,None]; ssd = S_all.std((1,2),ddof=1)[:,None]
rsd = Rs.std(-1,ddof=1)
Si = S_all[:,0:540:2]
crit = {
 "spontSD": m_ >= mu+ssd, "respSD": m_ >= mu+rsd,
 "respSEM": m_ >= mu+rsd/np.sqrt(ntr), "spontSEM_pooled": m_ >= mu+ssd/np.sqrt(S_all.shape[1]*S_all.shape[2]),
 "spontSEM_img": m_ >= mu+ssd/np.sqrt(ntr),
 "gt_mean": m_ > mu, "img_spontSD": m_ >= Si.mean(-1)+Si.std(-1,ddof=1), "img_respSD": m_ >= Si.mean(-1)+rsd,
 "img_respSEM": m_ >= Si.mean(-1)+rsd/np.sqrt(ntr), "img_gt": m_ > Si.mean(-1),
 "respSEM_ge": m_ >= mu + np.sqrt(rsd**2/ntr + ssd**2/ntr),
}
for k,c in crit.items():
    ag = (c[T]==FIN[T]).mean()
    sel = c.sum(1)>=4
    print(f"{k:16s} agree {ag:.3f}  P(nonNaN|crit) {FIN[T][c[T]].mean():.3f} P(crit|nonNaN) {c[T][FIN[T]].mean():.3f}  neurons>=4 (all centred) {sel.sum()} cases {c[sel].sum()}  tuned {(sel&T).sum()}")
# per-neuron: is non-NaN a top-k of responses?
import scipy.stats as st
r=[]
for i in np.where(T & (nn>0) & (nn<270))[0]:
    r.append(st.mannwhitneyu(m_[i][FIN[i]], m_[i][~FIN[i]]).statistic/ (FIN[i].sum()*(~FIN[i]).sum()))
print("AUC of response for nonNaN vs NaN images: median", np.median(r), "quantiles", np.percentile(r,[10,50,90]))
# is it the large image response?
Rl = R_all[:,1:540:2].mean(-1)
r=[]
for i in np.where(T & (nn>0) & (nn<270))[0]:
    r.append(st.mannwhitneyu(Rl[i][FIN[i]], Rl[i][~FIN[i]]).statistic/ (FIN[i].sum()*(~FIN[i]).sum()))
print("AUC large response: median", np.median(r))
np.save(os.environ['TMPDIR']+'/fin.npy', FIN)
EOF
time python $TMPDIR/explore1.py 2>&1 | grep -v "^session"
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/explore1.py", line 2, in <module>
    exec(open(os.environ['TMPDIR']+'/dev_load.py').read())
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 6, in <module>
ModuleNotFoundError: No module named 'numpy'

real	0m0.040s
user	0m0.028s
sys	0m0.007s
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* envs 2>/dev/null | head; grep -n "venv\|def run\|def cmd_run" tools/entry.py | head -30
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -a executed/coen-cagli-2015/; ls executed/coen-cagli-2015/.venv/bin/python 2>&1
```

```
.
..
.clean-run.json
.venv
reproduce_coen_cagli_2015.ipynb
result.json
executed/coen-cagli-2015/.venv/bin/python
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; PY=executed/coen-cagli-2015/.venv/bin/python; time $PY $TMPDIR/explore1.py 2>&1 | grep -v "^session"
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/explore1.py", line 2, in <module>
    exec(open(os.environ['TMPDIR']+'/dev_load.py').read())
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 8, in <module>
ModuleNotFoundError: No module named 'pvc8'

real	0m1.002s
user	0m0.756s
sys	0m0.092s
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; PY=executed/coen-cagli-2015/.venv/bin/python; time PYTHONPATH=. $PY $TMPDIR/explore1.py 2>&1 | grep -v "^session"
```

```
loaded in 28 s; peak memory 2.9 GB
SD reading 'spont': neurons with >= 4 responsive small images 293 of 392 (paper 207); neuron-image cases 25830; with the spontaneous rate per image instead of pooled: 383 neurons
   animal 1: 24 neurons
   animal 2: 173 neurons
   animal 3: 96 neurons
SD reading 'resp': neurons with >= 4 responsive small images 247 of 392 (paper 207); neuron-image cases 16026; with the spontaneous rate per image instead of pooled: 321 neurons
   animal 1: 13 neurons
   animal 2: 148 neurons
   animal 3: 86 neurons
spontaneous rate (sp/s) over centred neurons: median 3.3 range 0.0 - 31.4
small-image response (sp/s): median 8.0 max 181.5
tuned 346
non-NaN per tuned neuron: quantiles [  4.    79.5  132.   203.   239.75 258.   270.  ]
tuned neurons with >=4 non-NaN: 346 cases 62635 zero: 0
 animal 1 tuned 25 >=4: 25 cases 4328
 animal 2 tuned 187 >=4: 187 cases 37899
 animal 3 tuned 134 >=4: 134 cases 20408
spontSD          agree 0.581  P(nonNaN|crit) 0.972 P(crit|nonNaN) 0.386  neurons>=4 (all centred) 293 cases 25830  tuned 274
respSD           agree 0.487  P(nonNaN|crit) 0.978 P(crit|nonNaN) 0.241  neurons>=4 (all centred) 247 cases 16026  tuned 234
respSEM          agree 0.853  P(nonNaN|crit) 0.923 P(crit|nonNaN) 0.852  neurons>=4 (all centred) 391 cases 61934  tuned 346
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python -c "
import json;nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
for i in [32,33]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
"; grep -n "def neuron_energies" -A42 pvc8.py | grep -n "level_offset\|mirror"
```

```
===== 32
import multiprocessing as mp
t = time.time()
imgs = np.concatenate([D[1]["images"][:540], D[8]["images"][1:540:2]])   # 540 + 270 large of animal 3
cfgs = sorted({(int(r[1]), int(r[2])) for s, a, n in NEU for r in [D[s]["rf_tuning"][n]] if r[1] > 0})
def _fo(c):
    return pvc8.filter_outputs(imgs, [c])
with mp.get_context("fork").Pool(3) as pool:
    FO = {}
    for r in pool.map(_fo, cfgs):
        FO.update(r)
print(f"filter outputs for {len(imgs)} images x {len(cfgs)} pyramid configurations in {time.time() - t:.0f} s")
for bw in (1, 2, 3):
    for tw in (1, 2, 3, 4):
        g = pvc8.filter_geometry(pvc8.ORDER[bw], pvc8.TWIDTH[tw])
        print(f"bandwidth {bw} transition {tw}: level: 1/peak freq (px/cycle), diameter (px) ",
              {L: (round(1 / g[L]['freq'], 1), round(g[L]['diam'], 1)) for L in range(1, 4)})
===== 33
chk = {}
for s, a, n in NEU:
[... 17 more lines not kept]
```

**Agent**

Now edit the helper's cross-validation.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "old_string": "def cross_validate(models, m, pid, large):\n    \"\"\"Leave-one-pair-out cross-validation (Methods, Model comparison).\n\n    models: {name: (model kind, X)} with X = (E_RF, E_k, E_s, gate) over the stacked small\n    and large responses. For every held-out pair the parameters are refit on the other\n    pairs (filters fixed, as in the paper), and the held-out responses are scored by the\n    normalized log-likelihood ratio (L - L_null) / (L_oracle - L_null), with L_null from the\n    training-set mean (see prediction_quality). Returns, per model, the squared-error terms\n    over held-out pairs [pair, (small, large)] in units of the factor-1 variance, the full\n    fit's parameters and its cost (half the weighted sum of squares).\n    \"\"\"\n    npair = pid.max() + 1\n    var1 = np.maximum(m, FLOOR) / 20       # variance of the trial mean with factor 1\n    out = {}\n    for name, (kind, X) in models.items():\n        p_full, cost = _fit(X, m, kind, _starts(m))\n        se_m = np.zeros((npair, 2)); se_n = np.zeros((npair, 2))\n        blowup = 0\n        for j in range(npair):\n            tr = pid != j\n            te = ~tr\n            p, _ = _fit(tuple(x[tr] for x in X), m[tr], kind, [p_full])",
 "new_string": "def cross_validate(models, m, pid, large, warm=False):\n    \"\"\"Leave-one-pair-out cross-validation (Methods, Model comparison).\n\n    models: {name: (model kind, X)} with X = (E_RF, E_k, E_s, gate) over the stacked small\n    and large responses. For every held-out pair the parameters are refit on the other\n    pairs (filters fixed, as in the paper), and the held-out responses are scored by the\n    normalized log-likelihood ratio (L - L_null) / (L_oracle - L_null), with L_null from the\n    training-set mean (see prediction_quality). Returns, per model, the squared-error terms\n    over held-out pairs [pair, (small, large)] in units of the factor-1 variance, the full\n    fit's parameters and its cost (half the weighted sum of squares).\n    Each refit starts from the fixed grid of starts computed on the training pairs alone\n    (_starts(m[tr])), so that nothing fitted to the held-out pair enters it. warm=True\n    starts each refit from the full fit instead (which saw the held-out pair; kept only as\n    a variant, to show the size of that leakage).\n    \"\"\"\n    npair = pid.max() + 1\n    var1 = np.maximum(m, FLOOR) / 20       # variance of the trial mean with factor 1\n    out = {}\n    for name, (kind, X) in models.items():\n        p_full, cost = _fit(X, m, kind, _starts(m))\n        se_m = np.zeros((npair, 2)); se_n = np.zeros((npair, 2))\n        blowup = 0\n        for j in range(npair):\n            tr = pid != j\n            te = ~tr\n            p, _ = _fit(tuple(x[tr] for x in X), m[tr], kind, [p_full] if warm else _starts(m[tr]))"
}
```

```
The file entries/coen-cagli-2015/pvc8.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "old_string": "        out.update(cross_validate(models, m, pid, lg))\n        if not dname:",
 "new_string": "        out.update(cross_validate(models, m, pid, lg))\n        if not dname:\n            # the earlier warm-started cross-validation, as a variant (verifier round 1)\n            warm = cross_validate({k: models[k] for k in (\"standard\", \"flexible\")}, m, pid, lg, warm=True)\n            out.update({k + \"_warm\": v for k, v in warm.items()})"
}
```

```
The file entries/coen-cagli-2015/pvc8.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
import json, os
nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
src="\n\n".join(''.join(nb['cells'][i]['source']) for i in [1,2,16,32])
src += '''
import pickle
pickle.dump(FO, open(os.environ["TMPDIR"]+"/FO.pkl","wb"), protocol=4)
'''
open(os.environ['TMPDIR']+'/dev_fo.py','w').write(src)
EOF
PY=executed/coen-cagli-2015/.venv/bin/python
cat > $TMPDIR/time1.py <<'EOF'
import os, pickle, time
exec(open(os.environ['TMPDIR']+'/dev_load.py').read())
FO = pickle.load(open(os.environ['TMPDIR']+'/FO.pkl','rb'))
import json
nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
src=''.join(nb['cells'][35]['source']).split("MAIN_SD =")[0]
exec(src)
jobs, idx = jobs_for("spont", True)
sub = [jobs[k] for k in range(0, len(jobs), 45)]
print("subset", len(sub), [len(j['pairs']) for j in sub])
t=time.time()
res = pvc8.run_models(FO, sub, processes=3)
print("time", time.time()-t, "median pairs all", np.median([len(j['pairs']) for j in jobs]), "sum pairs^2 sub/all", sum(len(j['pairs'])**2 for j in sub)/sum(len(j['pairs'])**2 for j in jobs))
for r in res:
    for nm in ("standard","flexible"):
        print(nm, round(pvc8.prediction_quality(r, nm, average="pooled"),3), round(pvc8.prediction_quality(r, nm+"_warm", average="pooled"),3))
EOF
time PYTHONPATH=. $PY $TMPDIR/dev_fo.py 2>&1 | grep -v "^session\|SD reading\|animal\|spont\|small-image"; ls -la $TMPDIR/FO.pkl
```

```
loaded in 28 s; peak memory 2.9 GB
filter outputs for 810 images x 12 pyramid configurations in 185 s
bandwidth 1 transition 1: level: 1/peak freq (px/cycle), diameter (px)  {1: (4.1, 11.3), 2: (9.4, 22.6), 3: (17.8, 48.0)}
bandwidth 1 transition 2: level: 1/peak freq (px/cycle), diameter (px)  {1: (8.0, 8.9), 2: (16.0, 17.9), 3: (32.0, 35.8)}
bandwidth 1 transition 3: level: 1/peak freq (px/cycle), diameter (px)  {1: (11.4, 8.9), 2: (22.9, 17.9), 3: (45.7, 35.8)}
bandwidth 1 transition 4: level: 1/peak freq (px/cycle), diameter (px)  {1: (16.0, 11.3), 2: (32.0, 22.6), 3: (64.0, 45.3)}
bandwidth 2 transition 1: level: 1/peak freq (px/cycle), diameter (px)  {1: (4.8, 12.6), 2: (10.7, 25.3), 3: (64.0, 50.6)}
bandwidth 2 transition 2: level: 1/peak freq (px/cycle), diameter (px)  {1: (8.0, 8.9), 2: (16.0, 17.9), 3: (32.0, 35.8)}
bandwidth 2 transition 3: level: 1/peak freq (px/cycle), diameter (px)  {1: (11.4, 12.0), 2: (22.9, 24.0), 3: (45.7, 48.0)}
bandwidth 2 transition 4: level: 1/peak freq (px/cycle), diameter (px)  {1: (16.0, 14.4), 2: (32.0, 28.8), 3: (64.0, 57.7)}
bandwidth 3 transition 1: level: 1/peak freq (px/cycle), diameter (px)  {1: (5.3, 16.5), 2: (13.3, 33.0), 3: (16.8, 66.0)}
bandwidth 3 transition 2: level: 1/peak freq (px/cycle), diameter (px)  {1: (8.0, 12.6), 2: (16.0, 25.3), 3: (32.0, 50.6)}
bandwidth 3 transition 3: level: 1/peak freq (px/cycle), diameter (px)  {1: (11.4, 16.0), 2: (22.9, 32.0), 3: (45.7, 64.0)}
bandwidth 3 transition 4: level: 1/peak freq (px/cycle), diameter (px)  {1: (16.0, 20.0), 2: (32.0, 40.0), 3: (64.0, 81.6)}

real	3m35.325s
user	8m14.566s
sys	0m6.342s
-rw-r--r-- 1 runner runner 181449811 Dec 14 02:12 /tmp/claude-1001/FO.pkl
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; date -u; PY=executed/coen-cagli-2015/.venv/bin/python; time PYTHONPATH=. $PY $TMPDIR/time1.py 2>&1 | grep -v "^session\|SD reading\|animal\|spont\|small-image"
```

```
Mon Dec 14 02:12:41 UTC 2026
loaded in 28 s; peak memory 2.9 GB
subset 7 [116, 223, 79, 160, 146, 35, 15]
time 552.0691726207733 median pairs all 63.0 sum pairs^2 sub/all 0.03313991027983744
standard 0.245 0.245
flexible 0.245 0.245
standard 0.645 0.645
flexible 0.639 0.639
standard 0.349 0.349
flexible 0.477 0.477
standard 0.504 0.504
flexible 0.508 0.508
standard 0.401 0.401
flexible 0.371 0.371
standard 0.736 0.736
flexible 0.753 0.753
standard 0.312 0.312
flexible 0.312 0.312

real	9m41.452s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
p='pvc8.py'; s=open(p).read()
s=s.replace('''def cross_validate(models, m, pid, large, warm=False):''','''def cross_validate(models, m, pid, large, warm=True):''')
s=s.replace('''    Each refit starts from the fixed grid of starts computed on the training pairs alone
    (_starts(m[tr])), so that nothing fitted to the held-out pair enters it. warm=True
    starts each refit from the full fit instead (which saw the held-out pair; kept only as
    a variant, to show the size of that leakage).
''','''    warm=True (used for every model) starts each refit from the full fit, which saw the
    held-out pair: a local optimiser could then stay near parameters that fit it. warm=False
    starts each refit from the fixed grid of starts computed on the training pairs alone
    (_starts(m[tr])), with no information from the held-out pair; it costs several times
    more, so the notebook runs it on a random sample of neurons (check_warm_start) to show
    the size of the leakage.
''')
s=s.replace('''        out.update(cross_validate(models, m, pid, lg))
        if not dname:
            # the earlier warm-started cross-validation, as a variant (verifier round 1)
            warm = cross_validate({k: models[k] for k in ("standard", "flexible")}, m, pid, lg, warm=True)
            out.update({k + "_warm": v for k, v in warm.items()})
''','''        out.update(cross_validate(models, m, pid, lg))
        if job.get("check_only"):
            # standard and flexible model with refits from the fixed grid (no leakage)
            cold = cross_validate({k: models[k] for k in ("standard", "flexible")}, m, pid, lg, warm=False)
            return {"standard": out["standard"], "flexible": out["flexible"],
                    "standard_grid": cold["standard"], "flexible_grid": cold["flexible"]}
''')
s=s.replace('''        if not dname:
            models.update({''','''        if not dname and not job.get("check_only"):
            models.update({''')
open(p,'w').write(s)
EOF
grep -n "check_only" -B3 -A3 pvc8.py
```

```
541-        flex = (P > 0.5).astype(float)
542-        models = {"standard" + dname: ("standard", (Erf, Ek, Es, one)),
543-                  "flexible" + dname: ("standard", (Erf, Ek, Es, flex))}
544:        if not dname and not job.get("check_only"):
545-            models.update({
546-                "nosurround": ("nosurround", (Erf, Ek, Es, one)),
547-                "center": ("center", (Erf, Ek, Es, one)),
--
557-                    models["standard_" + v] = ("standard", (Erf, Ek, Ev / sc, one))
558-                    models["flexible_" + v] = ("standard", (Erf, Ek, Ev / sc, flex))
559-        out.update(cross_validate(models, m, pid, lg))
560:        if job.get("check_only"):
561-            # standard and flexible model with refits from the fixed grid (no leakage)
562-            cold = cross_validate({k: models[k] for k in ("standard", "flexible")}, m, pid, lg, warm=False)
563-            return {"standard": out["standard"], "flexible": out["flexible"],
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "id: fig2-standard-model" -A45 claims/coen-cagli-2015.yaml | grep -n "criterion" -A22; head -40 questions/asari-2009.yaml; ls questions | grep -c .
```

```
Mon Dec 14 02:23:21 UTC 2026
23:212-  criterion: Tolerance is the paper's 68% interval (its far bound is 0.07 from the value). The
24-213-    model is eq. (1), R = alpha (E_RF / (sigma + beta E_k + gamma E_s))^n, from the Methods
25-214-    (Standard normalization model, Model fitting, Model comparison). Filters are steerable
26-215-    pyramid quadrature pairs, chosen per neuron by exhaustive search over the 144 filters
27-216-    (orientation 0, 45, 90, 135 deg; bandwidth 45, 22.5, 11.25 deg; frequency 1/12, 1/24, 1/48
28-217-    cyc/px; four sizes), size within 25% of the area-summation peak; E_k from 4 orientations at
29-218-    the RF; E_s from 8 surround pairs on a clock face with orientation matched image by image to
30-219-    the dominant orientation in the RF. Parameters fit by maximum likelihood (Gaussian, variance
31-220-    scaling with the mean) to all images that drove the cell; filters fixed and parameters
32-221-    refit for leave-one-pair-out cross-validation; prediction quality (L - L_null) / (L_oracle -
33-222-    L_null) averaged over held-out pairs, then over the 126 neurons. Open, and each run (a)
34-223-    variance proportional to the mean with the factor fit, or (b) variance equal to the mean;
35-224-    oracle (c) the Gaussian log-likelihood with the observed image means as predictions, or (d)
36-225-    that likelihood corrected for the sampling error of the means. Which held-out responses are
37-226-    scored is open; the Results speak of predicting responses to large images and the Methods
38-227-    hold out a pair of large and small images, so the readings are (e) the held-out large image
39-228-    only and (f) both held-out images. How the dominant RF orientation is found is not given; a
40-229-    standard choice (the orientation with the largest quadrature energy among the four) is used
41-230-    and recorded. The surround filter distance is not given numerically; the Methods fix it as
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python -c "
import json;nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
for i in [19,22,25,62,65]:
    c=nb['cells'][i]; print('=====',i); print(''.join(c['source']))
"
```

```
===== 19
rng = rng_for("fig1-mean-mr")
FIG1 = {}
print("SD     mean     zero   value  68% c.i.         n")
for sd, sdl in (("spont", "a"), ("resp", "b")):
    sel = SEL[sd]
    for z, zl in (("drop", "e"), ("floor", "f")):
        M = np.where(RESP[sd], MR[z], np.nan)[sel]
        per = np.array([pvc8.gmean(r) for r in M])
        v = pvc8.gmean(per); ci = pvc8.boot_ci_gmean(per[np.isfinite(per)], rng)
        FIG1[(sd, "c", z)] = v
        print(f"({sdl})   (c) neurons ({zl})  {v:.3f}  {fmt_ci(ci)}  {np.isfinite(per).sum()} neurons")
        cases = M[np.isfinite(M) & (M > 0)]
        v2 = pvc8.gmean(cases); ci2 = pvc8.boot_ci_gmean(cases, rng)
        FIG1[(sd, "d", z)] = v2
        print(f"({sdl})   (d) cases   ({zl})  {v2:.3f}  {fmt_ci(ci2)}  {len(cases)} cases")
# by animal, main reading (a, c, e)
for a in (1, 2, 3):
    m = SEL["spont"] & (NEU[:, 1] == a)
    per = np.array([pvc8.gmean(r) for r in np.where(RESP["spont"], MR["drop"], np.nan)[m]])
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python -c "
import json;nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
for i in [50,53,68,71,77,80,83,86]:
    c=nb['cells'][i]; print('=====',i); print(''.join(c['source']))
"
```

```
===== 50
def drive_of(sd, k):
    return MOD[sd]["res"][k]["_drive_large"]

def split_mr(sd, sel_mask, how, cls=None, zero="drop", rule="paper"):
    """Per neuron geometric mean MR for strong and weak drive (and the +/-1 SD groups)."""
    out = []
    for k in np.where(sel_mask)[0]:
        i = MOD[sd]["idx"][k]
        imgs = MOD[sd]["jobs"][k]["pairs"]
        mr = MR[zero][i, imgs]
        dr = drive_of(sd, k)[imgs]
        if cls is not None:
            h = hom_mask(i, imgs, rule)
            keep = h if cls == "hom" else ~h
            if rule == "script":
                keep &= PS[i, imgs] < 0.25
        else:
            keep = np.ones(len(imgs), bool)
        if how == "median":
[... 194 more lines not kept]
```

**Agent**

Now the notebook edits. New selections are appended at the end of each cell so the existing random draws, and their numbers, stay the same.

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; cp reproduce_coen_cagli_2015.ipynb $TMPDIR/nb_backup.ipynb; cat > $TMPDIR/edit_nb.py <<'PYEOF'
import json
P='reproduce_coen_cagli_2015.ipynb'
nb=json.load(open(P))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def code(s, tags=None):
    return {"cell_type":"code","execution_count":None,"metadata":({"tags":tags} if tags else {}),"outputs":[],"source":s.splitlines(keepends=True)}
def md(s):
    return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}
# sanity check: indices
assert src(16).startswith("NEU = []") and 'finding-neuron-count' in src(17)
assert src(19).startswith('rng = rng_for("fig1-mean-mr")')
assert 'GR = {}' in src(22) and 'FIG1C' in src(25) and 'finding-phomog-share' in src(37)
assert 'FIG2 = {}' in src(44) and 'FIG3B' in src(62) and 'TERT' in src(65) and 'FIG7D' in src(68)
assert 'FIG7E' in src(71) and 'TAB = {}' in src(77) and 'SF1 = {}' in src(80) and 'SF3' in src(83) and 'probability gate' in src(86)
assert src(88).startswith('## Seed sensitivity')

# ---- 19: fig1 variants
setsrc(19, src(19) + '''
# Variants that the criterion does not name (verifier, round 1): the image sets of cell
# "image-set readings" below the response criterion; per-neuron (c) and pooled (d) means, zeros dropped.
for key in IMGSET:
    M = np.where(IMGSET[key], MR["drop"], np.nan)[SEL_V[key]]
    per = np.array([pvc8.gmean(r) for r in M])
    cases = M[np.isfinite(M) & (M > 0)]
    print(f"variant {key:26s}: (c) {pvc8.gmean(per):.3f} over {np.isfinite(per).sum()} neurons; (d) {pvc8.gmean(cases):.3f} over {len(cases)} cases")
''')
# ---- 22: fig1b variants
setsrc(22, src(22) + '''
# variants: the image sets not named by the criterion, grating reading (a), phases averaged
for key in IMGSET:
    img = np.array([pvc8.gmean(r) for r in np.where(IMGSET[key], MR["drop"], np.nan)])
    ok = SEL_V[key] & np.isfinite(img) & np.isfinite(g)
    print(f"variant {key:26s}: n={ok.sum()}, rho={stats.spearmanr(img[ok], g[ok]).statistic:.3f}")
''')
# ---- 25: fig1c variants
setsrc(25, src(25) + '''
# variants: the image sets not named by the criterion, zeros dropped, grating reading (a), phases averaged
for key in IMGSET:
    M = np.where(IMGSET[key] & SEL_V[key][:, None], MR["drop"], np.nan) / GR[("a", "mean")][:, None]
    c = M[np.isfinite(M) & (M > 0)]
    print(f"variant {key:26s}: {len(c):6d} cases, geometric mean NMR {pvc8.gmean(c):.3f}, range {c.min():.3f}-{c.max():.1f}")
''')
# ---- new cell after 17: image-set readings
new18 = code('''# Image-set readings (verifier, round 1). The files' P_HOMOG is NaN for a third of the pairs
# (finding-phomog-nan); its non-NaN pattern follows the small-image response closely. Here: per
# neuron counts of non-NaN images, and how well other readings of "1 SD above the spontaneous
# rate" match it: the criterion's two SD readings, the same with the spontaneous rate of each
# image's own blanks ("per image"), and the standard error of the mean response (SD / sqrt(20)),
# a reading the claims file does not list (asked of a reader, questions/coen-cagli-2015.yaml).
FIN = np.isfinite(PS) & np.isfinite(PL)
nn = FIN.sum(1)
print(f"tuned centred neurons: {TUNED.sum()}; non-NaN images per neuron: median {np.median(nn[TUNED]):.0f}, "
      f"quartiles {np.percentile(nn[TUNED], 25):.0f}-{np.percentile(nn[TUNED], 75):.0f}, range {nn[TUNED].min()}-{nn[TUNED].max()}; "
      f"with >= 4: {(nn[TUNED] >= 4).sum()}; total non-NaN cases {nn[TUNED].sum()} (paper 207 neurons, 38,591 cases)")
for a in (1, 2, 3):
    m = TUNED & (NEU[:, 1] == a)
    print(f"   animal {a}: {m.sum()} tuned neurons, {nn[m].sum()} non-NaN cases, median {np.median(nn[m]):.0f} per neuron")
Rs_ = R_all[:, 0:540:2]; mresp = Rs_.mean(-1); sd_resp = Rs_.std(-1, ddof=1)
mu_sp = S_all.mean((1, 2))[:, None]
IMGSET = {
    "spont SD, per image": RESP_IMG["spont"],
    "resp SD, per image": RESP_IMG["resp"],
    "resp SEM, pooled": mresp >= mu_sp + sd_resp / np.sqrt(Rs_.shape[-1]),
    "non-NaN P_HOMOG": FIN & TUNED[:, None],
}
SEL_V = {k: v.sum(1) >= 4 for k, v in IMGSET.items()}
print("reading                      agree with non-NaN  P(non-NaN | passes)  P(passes | non-NaN)  neurons >= 4  cases")
for key, c in list({"spont SD, pooled": RESP["spont"], "resp SD, pooled": RESP["resp"]}.items()) + list(IMGSET.items()):
    print(f"{key:28s} {(c[TUNED] == FIN[TUNED]).mean():8.3f}  {FIN[TUNED][c[TUNED]].mean():18.3f}  {c[TUNED][FIN[TUNED]].mean():18.3f}  "
          f"{SEL_V.get(key, c.sum(1) >= 4).sum():11d}  {c[c.sum(1) >= 4].sum():6d}")
auc = [stats.mannwhitneyu(mresp[i][FIN[i]], mresp[i][~FIN[i]]).statistic / (FIN[i].sum() * (~FIN[i]).sum())
       for i in np.where(TUNED & (nn > 0) & (nn < 270))[0]]
print(f"per neuron, AUC of the small-image response for non-NaN against NaN images: median {np.median(auc):.3f}, "
      f"10th-90th percentile {np.percentile(auc, 10):.3f}-{np.percentile(auc, 90):.3f} ({len(auc)} neurons with both)")
''', ["sanity"])
# ---- 37 phomog share: per animal, all non-NaN pairs
setsrc(37, src(37) + '''for a in (1, 2, 3):
    m = NEU[MOD[MAIN_SD]["idx"], 1] == a
    pa = np.concatenate([PL[i, j["pairs"]] for i, j, mm in zip(MOD[MAIN_SD]["idx"], MOD[MAIN_SD]["jobs"], m) if mm])
    print(f"   animal {a}: {m.sum()} modelled neurons, share of pairs with P > 0.5 {np.mean(pa > 0.5):.3f}, "
          f"per-neuron share median {np.median(sh[m]):.3f}, min {sh[m].min():.3f}")
# the same over every non-NaN pair of the tuned neurons (the files' own image set, no response criterion)
shf = np.array([(PL[i, FIN[i]] > 0.5).mean() for i in np.where(TUNED)[0]])
print(f"all non-NaN pairs of the {TUNED.sum()} tuned neurons: {FIN[TUNED].sum()} pairs, share with large-image P > 0.5 "
      f"{np.mean(PL[TUNED][FIN[TUNED]] > 0.5):.3f}, small-image P > 0.5 {np.mean(PS[TUNED][FIN[TUNED]] > 0.5):.3f}; "
      f"per-neuron share median {np.median(shf):.3f}, range {shf.min():.3f}-{shf.max():.3f}, neurons under one half {(shf < 0.5).sum()}")
for a in (1, 2, 3):
    m = TUNED & (NEU[:, 1] == a)
    print(f"   animal {a}: share {np.mean(PL[m][FIN[m]] > 0.5):.3f}; neurons under one half {(shf[NEU[TUNED, 1] == a] < 0.5).sum()} of {m.sum()}")
''')
# ---- 44 fig2: also pooled readings under every selection, and the in-tolerance selections
s44 = src(44).replace('''    for rule in (("c", None), ("b", None), ("a", MAIN_RD)):
        sel = subset(sd, rule)
        for rd in READINGS:
            m, ci, n, nd, med = pq_summary(sd, "standard", sel, rd, rng if rd == MAIN_RD else None)
            FIG2[(sd, rule[0], rd)] = m
            if rd == MAIN_RD or rule == ("c", None):''', '''    for rule in (("c", None), ("b", None), ("a", MAIN_RD), ("a", ("fano", "plain", "both", "pairs"))):
        sel = subset(sd, rule)
        for rd in READINGS:
            m, ci, n, nd, med = pq_summary(sd, "standard", sel, rd, rng if (rd == MAIN_RD and rule[1] in (None, MAIN_RD)) else None)
            FIG2[(sd, rule[0] if rule[1] in (None, MAIN_RD) else "a-both-pairs", rd)] = m
            if rd == MAIN_RD or rule == ("c", None) or rd[3] == "pooled":''')
s44 = s44.replace('''print(f"SD {sd:5s} selection {rule[0]} reading''', '''print(f"SD {sd:5s} selection {rule[0] if rule[1] in (None, MAIN_RD) else 'a-both-pairs'} ({sel.sum()}) reading''')
s44 = s44.replace('''{fmt_ci(ci) if rd == MAIN_RD else ''}''', '''{fmt_ci(ci) if np.isfinite(ci[0]) else ''}''')
s44 = s44.replace('''print("readings within 0.53 +/- 0.07:", sorted({(k[0], k[1], k[2]) for k, v in FIG2.items() if abs(v - 0.53) <= 0.07}))''',
'''print("readings within 0.53 +/- 0.07:", sorted({(k[0], k[1], k[2]) for k, v in FIG2.items() if abs(v - 0.53) <= 0.07}))
print("pooled readings within 0.53 +/- 0.07:", sorted({(k[0], k[1], k[2]) for k, v in FIG2.items() if abs(v - 0.53) <= 0.07 and k[2][3] == "pooled"}))''')
assert s44 != src(44)
setsrc(44, s44)
# ---- warm-start check after 44
warm = code('''# Warm-start leakage (verifier, round 1): every refit of the leave-one-pair-out
# cross-validation starts from the full fit, which saw the held-out pair. Refit the standard and
# flexible models of a random sample of 30 modelled neurons (spontaneous SD) from the fixed grid
# of starts computed on the training pairs alone, and compare prediction quality. A diagnostic,
# drawn with the claim's second generator; it decides no outcome.
rng_w = rng_for("fig2-standard-model", 1)
kw = np.sort(rng_w.choice(len(MOD["spont"]["jobs"]), 30, replace=False))
t = time.time()
chk_jobs = [dict(MOD["spont"]["jobs"][k], variants=False, check_only=True) for k in kw]
WARM = pvc8.run_models(FO, chk_jobs, processes=3)
print(f"{len(kw)} neurons ({sum(S126[kw])} in the main subset), {sum(len(j['pairs']) for j in chk_jobs)} pairs, refit in {time.time() - t:.0f} s")
for name in ("standard", "flexible"):
    for rd in (MAIN_RD, ("fano", "sampling", "large", "pooled"), ("fano", "plain", "both", "pooled")):
        w = np.array([pvc8.prediction_quality(r, name, fano=FANO["spont"][k] if rd[0] == "fano" else 1.0, oracle=rd[1], score=rd[2], average=rd[3]) for k, r in zip(kw, WARM)])
        c = np.array([pvc8.prediction_quality(r, name + "_grid", fano=FANO["spont"][k] if rd[0] == "fano" else 1.0, oracle=rd[1], score=rd[2], average=rd[3]) for k, r in zip(kw, WARM)])
        print(f"{name:8s} {rd}: warm start mean {w.mean():.4f}, grid start mean {c.mean():.4f}, "
              f"difference (warm - grid) mean {np.mean(w - c):+.4f}, largest |difference| {np.abs(w - c).max():.4f}")
''', ["claim:fig2-standard-model"])
# ---- 62 fig3b: add resp c at the end
setsrc(62, src(62) + '''# the response-SD selection (c), 122 neurons, inside 126 +/- 12.6 (verifier, round 1)
for cls in ("hom", "het"):
    FIG3B[("resp", "c", "median", True, "paper", cls)] = paired_report(
        split_within("resp", subset("resp", ("c", None)), "median", cls, True, "paper"), rng,
        f"SD resp sel c median within class rule paper {cls}: strong vs weak")
''')
# ---- 65 tertile
setsrc(65, src(65) + '''# the response-SD selection (c), main reading (verifier, round 1)
sd, rd = "resp", MAIN_RD
ks = np.where(subset(sd, ("c", None)))[0]
share = np.array([(PL[MOD[sd]["idx"][k], MOD[sd]["jobs"][k]["pairs"]] > 0.5).mean() for k in ks])
for name, part in zip(("mostly heterogeneous", "balanced", "mostly homogeneous"), np.array_split(ks[np.argsort(share, kind="stable")], 3)):
    a_ = PQ[sd]["standard"][rd][part]; b_ = PQ[sd]["flexible"][rd][part]
    ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED[sd]["standard"][part] & ~FAILED[sd]["flexible"][part]
    t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative="greater")
    sh = np.array([(PL[MOD[sd]["idx"][k], MOD[sd]["jobs"][k]["pairs"]] > 0.5).mean() for k in part])
    TERT[(sd, "c", rd, name)] = (a_[ok].mean(), b_[ok].mean(), b_[ok].mean() / a_[ok].mean() - 1, p, ok.sum())
    print(f"SD {sd} sel c {rd[3]}: {name:21s} share hom {sh.min():.2f}-{sh.max():.2f}: standard {a_[ok].mean():.3f} "
          f"flexible {b_[ok].mean():.3f} improvement {b_[ok].mean() / a_[ok].mean() - 1:+.1%} p={p:.4f} n={ok.sum()}")
''')
# ---- 68 fig7d: add resp c (a, mean), both bases, before the final print
s68 = src(68)
s68 = s68.replace('''print("readings with all three values in tolerance and p < 0.0001:",''', '''# the response-SD selection (c), 122 neurons (verifier, round 1)
for base in ("a", "b"):
    rows = per_image("resp", subset("resp", ("c", None)), ("a", "mean"), base, "paper")
    keep = [(np.mean(h), np.mean(t_), h, t_) for h, t_, den in rows if len(h) >= 0.05 * den and len(t_) >= 0.05 * den and len(h) and len(t_)]
    ROWS7[("resp", "c", ("a", "mean"), base, "paper")] = keep
    lh = np.array([k[0] for k in keep]); lt = np.array([k[1] for k in keep])
    t_, p = pvc8.boot_paired_t(lh - lt, rng, alternative="less")
    FIG7D[("resp", "c", ("a", "mean"), base, "paper")] = (np.exp(lh.mean()), np.exp(lt.mean()), p, len(keep))
    print(f"SD resp sel c grating ('a', 'mean') base {base} rule paper: {len(keep)} images, "
          f"NMR hom {np.exp(lh.mean()):.3f} vs het {np.exp(lt.mean()):.3f}, p={p:.4f}")
print("readings with all three values in tolerance and p < 0.0001:",''')
setsrc(68, s68)
# ---- 71 fig7e: add resp keys at end of list (after existing, so the existing draws are unchanged)
s71 = src(71).replace('''(MAIN_SD, "b", ("a", "mean"), "a", "paper"), (MAIN_SD, "c", ("a", "mean"), "a", "script")]:''',
 '''(MAIN_SD, "b", ("a", "mean"), "a", "paper"), (MAIN_SD, "c", ("a", "mean"), "a", "script"),
            ("resp", "c", ("a", "mean"), "a", "paper"), ("resp", "c", ("a", "mean"), "b", "paper")]:''')
assert s71 != src(71); setsrc(71, s71)
# ---- 77 supp-table1: resp c rows at end
setsrc(77, src(77) + '''# the same rows under the response-SD selection (c) (verifier, round 1)
S122 = subset("resp", ("c", None)); k122 = np.where(S122)[0]
f = F1F0[MOD["resp"]["idx"][k122]]; med = np.nanmedian(f)
low = np.zeros(len(S122), bool); high = low.copy()
low[k122[f <= med]] = True; high[k122[f > med]] = True
for lab, sel in (("full population (resp SD)", np.ones(len(S122), bool)), ("least phase-sensitive (resp)", low), ("most phase-sensitive (resp)", high)):
    a_ = PQ["resp"]["standard"][MAIN_RD][sel]; b_ = PQ["resp"]["flexible"][MAIN_RD][sel]
    ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED["resp"]["standard"][sel] & ~FAILED["resp"]["flexible"][sel]
    p_pq = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative="greater")[1]
    x = class_mr("resp", sel)[:, :2]; okm = np.isfinite(x).all(1) & (x > 0).all(1)
    p_mr = pvc8.boot_paired_t(np.log(x[okm, 0]) - np.log(x[okm, 1]), rng, alternative="less")[1]
    n_h, n_t, p_n, n_img = nmr_test("resp", sel)
    TAB[lab] = dict(pq=(b_[ok].mean(), a_[ok].mean(), p_pq), mr=(pvc8.gmean(x[okm, 0]), pvc8.gmean(x[okm, 1]), p_mr), nmr=(n_h, n_t, p_n, n_img))
    print(f"{lab:27s} n={sel.sum():3d}: PQ flexible {b_[ok].mean():.3f} standard {a_[ok].mean():.3f} p={p_pq:.4f}; "
          f"MR hom {pvc8.gmean(x[okm, 0]):.3f} het {pvc8.gmean(x[okm, 1]):.3f} p={p_mr:.4f}; "
          f"NMR hom {n_h:.3f} het {n_t:.3f} p={p_n:.4f} ({n_img} images)")
''')
# ---- 80 supp-fig1: resp c centre model and main surround
setsrc(80, src(80) + '''# the response-SD selection (c), 122 neurons (the surround variants were run for the spontaneous SD only)
m, ci, n, nd, med = pq_summary("resp", "center", subset("resp", ("c", None)), MAIN_RD, rng)
print(f"centre model, response SD selection (c): mean {m:.3f} 68% c.i. {fmt_ci(ci)} n={n}")
for rd in (MAIN_RD, ("fano", "sampling", "large", "pooled")):
    print(f"   reading {rd}: centre {pq_summary('resp', 'center', subset('resp', ('c', None)), rd)[0]:.3f}, "
          f"standard {pq_summary('resp', 'standard', subset('resp', ('c', None)), rd)[0]:.3f}")
''')
# ---- 83 supp-fig3: resp c, claim seed
setsrc(83, src(83) + '''# the response-SD selection (c), claim's seed (verifier, round 1)
S122 = subset("resp", ("c", None))
for kind in ("shuffle", "bern"):
    rng = rng_for("supp-fig3-random-gating", 1)
    a_ = PQ["resp"]["standard"][MAIN_RD][S122]; b_ = PQ["resp"][f"random_{kind}_s0"][MAIN_RD][S122]
    ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED["resp"]["standard"][S122] & ~FAILED["resp"][f"random_{kind}_s0"][S122]
    t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative="greater")
    print(f"resp SD sel c, {kind}: random-gate {b_[ok].mean():.3f} standard {a_[ok].mean():.3f} flexible "
          f"{np.nanmean(PQ['resp']['flexible'][MAIN_RD][S122][ok]):.3f} p={p:.4f} n={ok.sum()}")
''')
# ---- 86 supp-fig2a
setsrc(86, src(86) + '''# the response-SD selection (c) (verifier, round 1)
S122 = subset("resp", ("c", None))
pl2 = np.concatenate([PL[MOD["resp"]["idx"][k], MOD["resp"]["jobs"][k]["pairs"]] for k in np.where(S122)[0]])
print(f"resp SD sel c: {len(pl2)} large-image probabilities, within 0.1 of 0 or 1: {np.mean((pl2 < 0.1) | (pl2 > 0.9)):.3f}; "
      f"above 0.9: {np.mean(pl2 > 0.9):.3f}; below 0.1: {np.mean(pl2 < 0.1):.3f}")
a_ = PQ["resp"]["flexible"][MAIN_RD][S122]; b_ = PQ["resp"]["prob"][MAIN_RD][S122]
ok = np.isfinite(a_) & np.isfinite(b_) & ~FAILED["resp"]["flexible"][S122] & ~FAILED["resp"]["prob"][S122]
t_, p = pvc8.boot_paired_t(b_[ok] - a_[ok], rng, alternative="greater")
print(f"resp SD sel c: probability gate {b_[ok].mean():.3f} vs binary gate {a_[ok].mean():.3f}, one-sided p={p:.4f}, n={ok.sum()}")
''')
# ---- heuristic section before 88
heur_md = md('''## supp-modeling-heuristic

> The full Bayesian inference of homogeneity is approximated by a heuristic in which the
> surround is gated by the product of RF and surround filter outputs divided by their sum.

No data: Supplementary Modeling 2, for identity covariances, equal priors and m = 8 (16 centre and
16 surround filters), gives the ratio of posteriors (Eq. S8, read from the supplement's typeset
page 8, `paper/...supplement-2.pdf`):
M = K_{2m-1}(sqrt(Pk + Ps)) / (K_{m-1}(sqrt Pk) K_{m-1}(sqrt Ps)) · (Pk Ps)^{(m-1)/2} / (Pk + Ps)^{(2m-1)/2},
with K the modified Bessel function of the second kind (the paper's B; its order 1 - n/2 is
the negative of these orders, and K is even in its order). P(homogeneous) = M / (M + 1). The
heuristic is S = (Pk Ps)^alpha / (Pk + Ps)^beta, its probability S / (S + 1), and the paper
"searched manually" for exponents, finding agreement "for a large range of values, provided that
beta ≈ 1.7 alpha" (page 10). The criterion compares the two maps' 0.5 contours by the fraction of
grid points classified alike (above 0.9 read as reasonable). The range of Pk and Ps ("commonly
observed on natural images") is not given, as Supplementary Figure 4's axes are not in the text;
the grid is log-spaced and three ranges are run. alpha is searched on a grid with beta = 1.7 alpha,
and with beta free as a variant. Eq. S11 (small P) and Eq. S12 (large P) are checked as a test
of the implementation.''')
heur_code = code('''from scipy.special import kve, gammaln
def log_M(Pk, Ps, m=8):
    """log of Eq. S8 (Supplementary Modeling 2), with log K_v(x) = log kve(v, x) - x."""
    lk = lambda v, x: np.log(kve(v, x)) - x
    return (lk(2 * m - 1, np.sqrt(Pk + Ps)) - lk(m - 1, np.sqrt(Pk)) - lk(m - 1, np.sqrt(Ps))
            + (m - 1) / 2 * np.log(Pk * Ps) - (2 * m - 1) / 2 * np.log(Pk + Ps))
m8 = 8
for P in (1e-4, 1e-3):   # Eq. S11: M ~ 2^(7/2) Gamma(2m-1) / Gamma(m-1)^2 / P for P -> 0
    print(f"P={P:g}: log M {log_M(P, P):.4f}, Eq. S11 {3.5 * np.log(2) + gammaln(2 * m8 - 1) - 2 * gammaln(m8 - 1) - np.log(P):.4f}")
for P in (1e5, 1e6):     # Eq. S12: M ~ exp(sqrt(2P)) / (pi 2^(m-2)) for P >> 1 (first order)
    print(f"P={P:g}: log M - sqrt(2P) {log_M(P, P) - np.sqrt(2 * P):.4f}, Eq. S12 {-np.log(np.pi * 2 ** (m8 - 2)):.4f}")
HEUR = {}
alphas = np.round(np.arange(0.05, 3.001, 0.05), 2)
for lo, hi in ((1e-1, 1e2), (1e0, 1e3), (1e0, 1e4)):
    g = np.logspace(np.log10(lo), np.log10(hi), 200)
    Pk, Ps = np.meshgrid(g, g)
    hom = log_M(Pk, Ps) > 0                       # M / (M + 1) > 0.5
    def agree(a, b):
        return np.mean((a * np.log(Pk * Ps) - b * np.log(Pk + Ps) > 0) == hom)
    fr = np.array([agree(a, 1.7 * a) for a in alphas])
    best = alphas[fr.argmax()]
    free = max(((agree(a, b), a, b) for a in alphas for b in np.round(np.arange(0.05, 5.001, 0.05), 2)))
    HEUR[(lo, hi)] = (fr.max(), best, (fr > 0.9).sum(), free)
    print(f"P from {lo:g} to {hi:g}: share of the plane homogeneous under Eq. S8 {hom.mean():.3f}; beta = 1.7 alpha: best "
          f"agreement {fr.max():.3f} at alpha {best} (alphas with agreement > 0.9: {(fr > 0.9).sum()} of {len(alphas)}, "
          f"from {alphas[fr > 0.9].min() if (fr > 0.9).any() else float('nan')} to {alphas[fr > 0.9].max() if (fr > 0.9).any() else float('nan')}); "
          f"beta free: best {free[0]:.3f} at alpha {free[1]}, beta {free[2]} (ratio {free[2] / free[1]:.2f})")
''', ["claim:supp-modeling-heuristic"])
heur_res = md('''**Result: (to be filled after the run)**''')
# insert in reverse order of position
C.insert(88, heur_res); C.insert(88, heur_code); C.insert(88, heur_md)
C.insert(45, warm)
C.insert(18, new18)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False)
open(P,'a').write('\n')
print("ok")
PYEOF
python $TMPDIR/edit_nb.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; PY=executed/coen-cagli-2015/.venv/bin/python; $PY - <<'EOF'
import json, numpy as np
nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
c=[x for x in nb['cells'] if 'claim:supp-modeling-heuristic' in x['metadata'].get('tags',[])][0]
import time; t=time.time()
exec(''.join(c['source']))
print(time.time()-t)
EOF
```

```
P=0.0001: log M 12.2322, Eq. S11 23.6691
P=0.001: log M 9.9296, Eq. S11 21.3665
P=100000: log M - sqrt(2P) -270.3505, Eq. S12 -5.3036
P=1e+06: log M - sqrt(2P) -837.4480, Eq. S12 -5.3036
P from 0.1 to 100: share of the plane homogeneous under Eq. S8 0.289; beta = 1.7 alpha: best agreement 0.723 at alpha 0.05 (alphas with agreement > 0.9: 0 of 60, from nan to nan); beta free: best 0.778 at alpha 0.05, beta 4.6 (ratio 92.00)
P from 1 to 1000: share of the plane homogeneous under Eq. S8 0.283; beta = 1.7 alpha: best agreement 0.855 at alpha 0.05 (alphas with agreement > 0.9: 0 of 60, from nan to nan); beta free: best 0.859 at alpha 2.25, beta 3.8 (ratio 1.69)
P from 1 to 10000: share of the plane homogeneous under Eq. S8 0.304; beta = 1.7 alpha: best agreement 0.894 at alpha 0.05 (alphas with agreement > 0.9: 0 of 60, from nan to nan); beta free: best 0.906 at alpha 2.6, beta 4.35 (ratio 1.67)
12.944370031356812
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; cat > $TMPDIR/heur.py <<'PYEOF'
from scipy.special import kve, gammaln
def log_M(Pk, Ps, m=8):
    """log of Eq. S8 (Supplementary Modeling 2), with log K_v(x) = log kve(v, x) - x."""
    lk = lambda v, x: np.log(kve(v, x)) - x
    return (lk(2 * m - 1, np.sqrt(Pk + Ps)) - lk(m - 1, np.sqrt(Pk)) - lk(m - 1, np.sqrt(Ps))
            + (m - 1) / 2 * np.log(Pk * Ps) - (2 * m - 1) / 2 * np.log(Pk + Ps))
m8 = 8
# Implementation check against the limits of Eq. S8 itself, with Pk = Ps = P. Small P (Bessel
# limit of Eq. S10): M -> 2^(3 - 2m) Gamma(2m - 1) / Gamma(m - 1)^2 / P. Large P (first-order
# expansion K_v(x) ~ sqrt(pi / 2x) e^-x): M -> 2^(1/4) (2 - sqrt 2)... written here as the log of
# the ratio of the expansions. The supplement prints other constants (Eq. S11, 2^(7/2); Eq. S12,
# exp(sqrt(2P)) / (pi 2^(m-2))); both are printed for comparison.
for P in (1e-4, 1e-3):
    own = (3 - 2 * m8) * np.log(2) + gammaln(2 * m8 - 1) - 2 * gammaln(m8 - 1) - np.log(P)
    s11 = 3.5 * np.log(2) + gammaln(2 * m8 - 1) - 2 * gammaln(m8 - 1) - np.log(P)
    print(f"P={P:g}: log M {log_M(P, P):.4f}; limit derived from Eq. S8 {own:.4f}; Eq. S11 as printed {s11:.4f}")
for P in (1e4, 1e5):
    x1, x2 = np.sqrt(2 * P), np.sqrt(P)
    own = (0.5 * np.log(np.pi / (2 * x1)) - x1) - 2 * (0.5 * np.log(np.pi / (2 * x2)) - x2) + (m8 - 1) * np.log(P) - (2 * m8 - 1) / 2 * np.log(2 * P)
    s12 = np.sqrt(2 * P) - np.log(np.pi * 2 ** (m8 - 2))
    print(f"P={P:g}: log M {log_M(P, P):.2f}; first-order limit derived from Eq. S8 {own:.2f}; Eq. S12 as printed {s12:.2f}")
# With beta = r alpha, S > 1 exactly when log(Pk Ps) > r log(Pk + Ps): the 0.5 contour of S / (S + 1)
# depends on the ratio r alone, not on alpha. Agreement with the 0.5 contour of M / (M + 1), on
# log-spaced grids (200 x 200) over three ranges of energies, and on a linear grid as a variant.
HEUR = {}
ratios = np.round(np.arange(1.0, 3.0001, 0.01), 2)
for lo, hi, sp in ((1e-1, 1e2, "log"), (1e0, 1e3, "log"), (1e0, 1e4, "log"), (1e0, 1e3, "linear")):
    g = np.logspace(np.log10(lo), np.log10(hi), 200) if sp == "log" else np.linspace(lo, hi, 200)
    Pk, Ps = np.meshgrid(g, g)
    hom = log_M(Pk, Ps) > 0                       # M / (M + 1) > 0.5
    fr = np.array([np.mean((np.log(Pk * Ps) - r * np.log(Pk + Ps) > 0) == hom) for r in ratios])
    a17 = fr[ratios == 1.7][0]
    HEUR[(lo, hi, sp)] = (a17, ratios[fr.argmax()], fr.max())
    print(f"P from {lo:g} to {hi:g} ({sp} grid): share homogeneous under Eq. S8 {hom.mean():.3f}; agreement of the 0.5 contours "
          f"at beta = 1.7 alpha {a17:.3f}; best ratio {ratios[fr.argmax()]} with agreement {fr.max():.3f}; "
          f"ratios with agreement > 0.9: {(fr > 0.9).sum()}")
# the probabilities themselves (not in the criterion): correlation of M/(M+1) and S/(S+1) on the 1-1000 log grid
g = np.logspace(0, 3, 200); Pk, Ps = np.meshgrid(g, g)
pm = 1 / (1 + np.exp(-log_M(Pk, Ps)))
for a in (0.5, 1.0, 2.0):
    ls = a * np.log(Pk * Ps) - 1.7 * a * np.log(Pk + Ps)
    print(f"alpha {a}, beta {1.7 * a:.2f}: correlation of the probability maps {np.corrcoef(pm.ravel(), (1 / (1 + np.exp(-ls))).ravel())[0, 1]:.3f}, "
          f"mean absolute difference {np.abs(pm - 1 / (1 + np.exp(-ls))).mean():.3f}")
PYEOF
PY=executed/coen-cagli-2015/.venv/bin/python; $PY -c "
import numpy as np; exec(open('$TMPDIR/heur.py').read())"
```

```
P=0.0001: log M 12.2322; limit derived from Eq. S8 12.2321; Eq. S11 as printed 23.6691
P=0.001: log M 9.9296; limit derived from Eq. S8 9.9296; Eq. S11 as printed 21.3665
P=10000: log M 50.98; first-order limit derived from Eq. S8 50.68; Eq. S12 as printed 136.12
P=100000: log M 176.86; first-order limit derived from Eq. S8 176.77; Eq. S12 as printed 441.91
P from 0.1 to 100 (log grid): share homogeneous under Eq. S8 0.289; agreement of the 0.5 contours at beta = 1.7 alpha 0.723; best ratio 1.63 with agreement 0.741; ratios with agreement > 0.9: 0
P from 1 to 1000 (log grid): share homogeneous under Eq. S8 0.283; agreement of the 0.5 contours at beta = 1.7 alpha 0.855; best ratio 1.69 with agreement 0.859; ratios with agreement > 0.9: 0
P from 1 to 10000 (log grid): share homogeneous under Eq. S8 0.304; agreement of the 0.5 contours at beta = 1.7 alpha 0.894; best ratio 1.67 with agreement 0.906; ratios with agreement > 0.9: 5
P from 1 to 1000 (linear grid): share homogeneous under Eq. S8 0.805; agreement of the 0.5 contours at beta = 1.7 alpha 0.985; best ratio 1.69 with agreement 0.990; ratios with agreement > 0.9: 13
alpha 0.5, beta 0.85: correlation of the probability maps 0.723, mean absolute difference 0.276
alpha 1.0, beta 1.70: correlation of the probability maps 0.774, mean absolute difference 0.204
alpha 2.0, beta 3.40: correlation of the probability maps 0.795, mean absolute difference 0.151
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; date -u; python - <<'EOF'
import json, os
P='reproduce_coen_cagli_2015.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    if 'claim:supp-modeling-heuristic' in c['metadata'].get('tags',[]):
        s=open(os.environ['TMPDIR']+'/heur.py').read()
        s=s.replace("""# limit derived... """,'')
        s=s.replace("""# expansion K_v(x) ~ sqrt(pi / 2x) e^-x): M -> 2^(1/4) (2 - sqrt 2)... written here as the log of
# the ratio of the expansions.""","""# expansion K_v(x) ~ sqrt(pi / 2x) e^-x): log M -> (2 - sqrt 2) sqrt P - log P / 4 + const,
# computed from the expansions.""")
        c['source']=s.splitlines(keepends=True)
    if c['cell_type']=='markdown' and ''.join(c['source']).startswith('## supp-modeling-heuristic'):
        s=''.join(c['source'])
        s=s.replace("""the grid is log-spaced and three ranges are run. alpha is searched on a grid with beta = 1.7 alpha,
and with beta free as a variant. Eq. S11 (small P) and Eq. S12 (large P) are checked as a test
of the implementation.""","""three log-spaced grids and one linear grid are run (an assumption; the outcome depends on it).
With beta = r alpha the 0.5 contour of S / (S + 1) depends on r alone, so r is searched (1 to 3, in
steps of 0.01) and the paper's 1.7 is reported. The implementation is checked against the small-
and large-P limits of Eq. S8.""")
        c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
EOF
git diff --stat
```

```
Mon Dec 14 02:26:42 UTC 2026
 entries/coen-cagli-2015/pvc8.py                    |  18 +-
 .../reproduce_coen_cagli_2015.ipynb                | 286 +++++++++++++++++++--
 2 files changed, 283 insertions(+), 21 deletions(-)
```

**Agent**

Now a quick test of the whole notebook on a subsample of neurons, to catch errors before the full run.

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
import json, os
nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source'])
    if 'filter outputs for' in s:
        s='import pickle\nFO = pickle.load(open(os.environ["TMPDIR"]+"/FO.pkl","rb"))\n'
    s=s.replace('    jobs, idx = jobs_for(sd, variants)\n','    jobs, idx = jobs_for(sd, variants)\n    jobs, idx = jobs[::7], idx[::7]\n')
    out.append(f'print("=== CELL {i}", flush=True)\n'+s)
open(os.environ['TMPDIR']+'/nbtest.py','w').write('\n'.join(out))
EOF
grep -c "jobs\[::7\]" $TMPDIR/nbtest.py; PY=executed/coen-cagli-2015/.venv/bin/python; time PYTHONPATH=. $PY $TMPDIR/nbtest.py > $TMPDIR/nbtest.log 2>&1; tail -5 $TMPDIR/nbtest.log
```

```
1

real	0m0.042s
user	0m0.033s
sys	0m0.009s
  File "/tmp/claude-1001/nbtest.py", line 462
    print(f"all modelled neuron-image pairs: {len(allp)}, share with P > 0.5: {np.mean(allp > 0.5):.3f}")for a in (1, 2, 3):
                                                                                                         ^^^
SyntaxError: invalid syntax
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
import json, re
P='reproduce_coen_cagli_2015.ipynb'
nb=json.load(open(P))
n=0
for c in nb['cells']:
    s=''.join(c['source'])
    for pat in ['for a in (1, 2, 3):\n    m = NEU[MOD[MAIN_SD]', '# the response-SD selection', '# the same rows under the response-SD', '# the response-SD selection (c), claim']:
        k=s.find(pat)
        while k>0:
            if s[k-1]!='\n':
                s=s[:k]+'\n'+s[k:]; n+=1
            k=s.find(pat,k+2)
    c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
print(n)
EOF
git diff reproduce_coen_cagli_2015.ipynb | grep "^+" | grep -n ")# \|)for " | head
```

```
7
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
import json, os
nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source'])
    compile(s, f'cell{i}', 'exec')
    if 'filter outputs for' in s:
        s='import pickle\nFO = pickle.load(open(os.environ["TMPDIR"]+"/FO.pkl","rb"))\n'
    s=s.replace('    jobs, idx = jobs_for(sd, variants)\n','    jobs, idx = jobs_for(sd, variants)\n    jobs, idx = jobs[::7], idx[::7]\n')
    out.append(f'print("=== CELL {i}", flush=True)\n'+s)
open(os.environ['TMPDIR']+'/nbtest.py','w').write('\n'.join(out))
EOF
PY=executed/coen-cagli-2015/.venv/bin/python; time PYTHONPATH=. $PY $TMPDIR/nbtest.py > $TMPDIR/nbtest.log 2>&1; tail -5 $TMPDIR/nbtest.log
```

```
real	9m56.296s
user	24m11.952s
sys	0m8.091s
         ~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/nbtest.py", line 586, in drive_of
    return MOD[sd]["res"][k]["_drive_large"]
           ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
KeyError: '_drive_large'
```

**Agent calls Read**

```json
{
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "offset": 555,
 "limit": 20
}
```

```
555	                sv = surround_variants(fo, job["tuning"], job["animal"], rows, dist=di)
556	                for v, Ev in sv.items():
557	                    models["standard_" + v] = ("standard", (Erf, Ek, Ev / sc, one))
558	                    models["flexible_" + v] = ("standard", (Erf, Ek, Ev / sc, flex))
559	        out.update(cross_validate(models, m, pid, lg))
560	        if job.get("check_only"):
561	            # standard and flexible model with refits from the fixed grid (no leakage)
562	            cold = cross_validate({k: models[k] for k in ("standard", "flexible")}, m, pid, lg, warm=False)
563	            return {"standard": out["standard"], "flexible": out["flexible"],
564	                    "standard_grid": cold["standard"], "flexible_grid": cold["flexible"]}
565	            out["_m"] = m
566	            out["_drive_large"] = e["large"]["drive"]
567	    return out
568	
569	
570	def run_models(fo, jobs, processes=3):
571	    """Run fit_neuron over jobs in forked worker processes (each limited to one BLAS thread)."""
572	    import multiprocessing as mp
573	    global _FO
574	    _FO = fo
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/coen-cagli-2015/pvc8.py",
 "old_string": "                    \"standard_grid\": cold[\"standard\"], \"flexible_grid\": cold[\"flexible\"]}\n            out[\"_m\"] = m",
 "new_string": "                    \"standard_grid\": cold[\"standard\"], \"flexible_grid\": cold[\"flexible\"]}\n        if not dname:\n            out[\"_m\"] = m"
}
```

```
The file entries/coen-cagli-2015/pvc8.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; git diff pvc8.py; PY=executed/coen-cagli-2015/.venv/bin/python; time PYTHONPATH=. $PY $TMPDIR/nbtest.py > $TMPDIR/nbtest.log 2>&1; tail -5 $TMPDIR/nbtest.log
```

```
diff --git a/entries/coen-cagli-2015/pvc8.py b/entries/coen-cagli-2015/pvc8.py
index acad54b..b3748ab 100644
--- a/entries/coen-cagli-2015/pvc8.py
+++ b/entries/coen-cagli-2015/pvc8.py
@@ -435,7 +435,7 @@ def surround_variants(fo, tuning, animal, rows, dist=1):
     return out
 
 
-def cross_validate(models, m, pid, large):
+def cross_validate(models, m, pid, large, warm=True):
     """Leave-one-pair-out cross-validation (Methods, Model comparison).
 
     models: {name: (model kind, X)} with X = (E_RF, E_k, E_s, gate) over the stacked small
@@ -445,6 +445,12 @@ def cross_validate(models, m, pid, large):
     training-set mean (see prediction_quality). Returns, per model, the squared-error terms
     over held-out pairs [pair, (small, large)] in units of the factor-1 variance, the full
     fit's parameters and its cost (half the weighted sum of squares).
+    warm=True (used for every model) starts each refit from the full fit, which saw the
+    held-out pair: a local optimiser could then stay near parameters that fit it. warm=False
+    starts each refit from the fixed grid of starts computed on the training pairs alone
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; date -u; grep -n "Error\|Traceback\|Warning" $TMPDIR/nbtest.log | head; awk '/=== CELL 18$/,/=== CELL 20$/' $TMPDIR/nbtest.log; awk '/=== CELL 20$/,/=== CELL 21$/' $TMPDIR/nbtest.log | tail -6; awk '/=== CELL 23$/,/=== CELL 24$/' $TMPDIR/nbtest.log | tail -5; awk '/=== CELL 26$/,/=== CELL 27$/' $TMPDIR/nbtest.log | tail -5; awk '/=== CELL 38$/,/=== CELL 39$/' $TMPDIR/nbtest.log;  awk '/=== CELL 46$/,/=== CELL 50$/' $TMPDIR/nbtest.log
```

```
<persisted-output>
Output too large (77.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/07dfb8d5-db02-45e2-9a1e-4be77d6509fd/tool-results/bizu7f3ow.txt

Preview (first 2KB):
Mon Dec 14 02:48:41 UTC 2026
=== CELL 18
tuned centred neurons: 346; non-NaN images per neuron: median 203, quartiles 132-240, range 4-270; with >= 4: 346; total non-NaN cases 62635 (paper 207 neurons, 38,591 cases)
   animal 1: 25 tuned neurons, 4328 non-NaN cases, median 171 per neuron
   animal 2: 187 tuned neurons, 37899 non-NaN cases, median 217 per neuron
   animal 3: 134 tuned neurons, 20408 non-NaN cases, median 166 per neuron
reading                      agree with non-NaN  P(non-NaN | passes)  P(passes | non-NaN)  neurons >= 4  cases
spont SD, pooled                0.581               0.972               0.386          293   25830
resp SD, pooled                 0.487               0.978               0.241          247   16026
spont SD, per image             0.594               0.806               0.519          383   43561
resp SD, per image              0.475               0.871               0.255          321   19531
resp SEM, pooled                0.853               0.923               0.852          391   61934
non-NaN P_HOMOG                 1.000               1.000               1.000          346   62635
per neuron, AUC of the small-image response for non-NaN against NaN images: median 0.988, 10th-90th percentile 0.573-0.999 (341 neurons with both)
=== CELL 20
seed +1000: {'fig1b p': np.float64(1e-05), 'fig1c-significant n, frac': (10199, 0.954), 'fig3a median p': 0.32672, 'fig3a 1SD p': 0.26972, 'fig5b p': 0.01584, 'fig6a p': 0.72572, 'homogeneity-beats-drive p': 0.62488, 'fig3b p hom, het': (0.24208, 0.84188), 'fig7d p': 0.08244, 'fig7e n significant': 1, 'fig6b n significant': 0, 'supp-fig2a p': 0.94912, 'supp-fig1 p per surround': [0.0172, 0.009, 0.0205, 0.0105, 0.1165]}
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
import os,re
t=open(os.environ['TMPDIR']+'/nbtest.log').read()
parts=re.split(r'=== CELL (\d+)\n', t)
d={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
for k in (20,23,26,38,46):
    print('#####',k); print('\n'.join(d[k].splitlines()[-8:]))
EOF
```

```
##### 20
animal 2: 173 neurons, geometric mean MR 0.688
animal 3: 96 neurons, geometric mean MR 0.711
responsive cases with R_large = 0 (spont SD): 204
readings within 0.71 +/- 0.02: [('spont', 'c', 'drop'), ('spont', 'd', 'floor'), ('resp', 'c', 'drop'), ('resp', 'c', 'floor')]
variant spont SD, per image       : (c) 0.788 over 382 neurons; (d) 0.789 over 38587 cases
variant resp SD, per image        : (c) 0.689 over 278 neurons; (d) 0.756 over 16574 cases
variant resp SEM, pooled          : (c) 0.690 over 391 neurons; (d) 0.723 over 60984 cases
variant non-NaN P_HOMOG           : (c) 0.745 over 346 neurons; (d) 0.760 over 61358 cases
##### 23
animal 1: n=24, rho=0.430
animal 2: n=173, rho=0.300
animal 3: n=96, rho=0.355
readings within 0.42 +/- 0.042 and p < 0.0001: []
variant spont SD, per image       : n=382, rho=0.334
variant resp SD, per image        : n=278, rho=0.273
variant resp SEM, pooled          : n=391, rho=0.271
variant non-NaN P_HOMOG           : n=346, rho=0.350
##### 26
resp   floor  b43  best    16026   0.939   [nan, nan]  0.18-2.50   0.008  10.3
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/coen-cagli-2015 2>&1 | tail -20; date -u
```

```
Mon Dec 14 02:48:59 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-coen-cagli-2015 in executed/coen-cagli-2015/.venv/share/jupyter/kernels/registry-coen-cagli-2015
0 error(s)
pass  reproduce_coen_cagli_2015.ipynb  (3176 s)

real	53m9.522s
user	147m58.845s
sys	0m19.127s
Mon Dec 14 03:42:09 UTC 2026
```

**Agent**

The full run passed but took 53 minutes, against 22 before. I'll check where the time went, then write the conclusions and run once more, since editing the notebook forces a fresh run.

**Agent calls Bash**

```bash
cd  python - <<'EOF' > $TMPDIR/exec_out.txt
import json
nb=json.load(open('executed/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': 
        print(f'##### {i} MD:', ''.join(c['source'])[:80].replace('\n',' ')); continue
    print(f'##### {i} tags={c["metadata"].get("tags")}')
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:2000])
EOF
wc -c $TMPDIR/exec_out.txt; grep -n "elapsed\|modelled in\|refit in\|total run\|loaded in\|filter outputs for" $TMPDIR/exec_out.txt
```

```
70423 /tmp/claude-1001/exec_out.txt
23:loaded in 28 s; peak memory 2.9 GB
290:filter outputs for 810 images x 12 pyramid configurations in 185 s
318:SD 'spont': 271 neurons modelled in 1821 s; images per neuron median 63; failed cross-validations {'standard': 0, 'flexible': 2, 'nosurround': 0, 'center': 0}
320:SD 'resp': 229 neurons modelled in 722 s; images per neuron median 45; failed cross-validations {'standard': 0, 'flexible': 3, 'nosurround': 0, 'center': 0}
321:elapsed 2868 s; peak memory 5.9 GB
481:30 neurons (16 in the main subset), 3153 pairs, refit in 181 s
867:total run time 3170 s; peak memory 5.9 GB
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec_out.txt",
 "offset": 1,
 "limit": 330
}
```

```
1	##### 0 MD: # Coen-Cagli, Kohn & Schwartz (2015) on CRCNS pvc-8  Paper: R. Coen-Cagli, A. Ko
2	##### 1 tags=None
3	##### 2 tags=None
4	session 01: md5 da2639f93a1ac778e8ff6e0747e67853 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
5	
6	session 02: md5 3af25f9d950d9445d9b6534b05b8b49f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
7	
8	session 03: md5 afae73b9c4e5b76aedee7ae1dfbead9b matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
9	
10	session 04: md5 1f259117eea6ecce1362cbcbc88f6f3c matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
11	
12	session 05: md5 5e550dae6c31749701bb16e1acc5d97f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
13	
14	session 06: md5 2a6469f275a07caf3c48c95bd11fb6eb matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
15	
16	session 07: md5 6720448e0c5ff1b1cd62095b1cd847f7 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
17	
18	session 08: md5 2b31ed913332f5a2607b41ec1d00d887 matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
19	
20	session 09: md5 908148cac60e634e331cd5de6caeed6f matches checksums.md5: True; CRC-32 equals kohn_data.zip member: True
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec_out.txt",
 "offset": 330,
 "limit": 300
}
```

```
330	   animal 1: 24 modelled neurons, share of pairs with P > 0.5 0.932, per-neuron share median 0.939, min 0.802
331	   animal 2: 166 modelled neurons, share of pairs with P > 0.5 0.917, per-neuron share median 0.940, min 0.585
332	   animal 3: 81 modelled neurons, share of pairs with P > 0.5 0.893, per-neuron share median 0.915, min 0.538
333	all non-NaN pairs of the 346 tuned neurons: 62635 pairs, share with large-image P > 0.5 0.887, small-image P > 0.5 0.659; per-neuron share median 0.903, range 0.036-0.991, neurons under one half 2
334	   animal 1: share 0.911; neurons under one half 0 of 25
335	   animal 2: share 0.894; neurons under one half 0 of 187
336	   animal 3: share 0.868; neurons under one half 2 of 134
337	
338	##### 39 MD: ## sel-126-modulated  > Of the 207 neurons, 126 show evidence of surround modula
339	##### 40 tags=['claim:sel-126-modulated']
340	SD 'spont': 271 modelled neurons
341	   (a) cross-validated, per reading (variance, oracle, scoring, averaging): 
342	       ('fano', 'plain', 'large', 'pairs'): 107
343	       ('fano', 'plain', 'both', 'pairs'): 137
344	       ('fano', 'sampling', 'large', 'pairs'): 175
345	       ('fano', 'sampling', 'both', 'pairs'): 166
346	       ('one', 'plain', 'large', 'pairs'): 107
347	       ('one', 'plain', 'both', 'pairs'): 137
348	       ('one', 'sampling', 'large', 'pairs'): 158
349	       ('one', 'sampling', 'both', 'pairs'): 156
[... 280 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec_out.txt",
 "offset": 629,
 "limit": 250
}
```

```
629	SD spont sel c rule script: 147 neurons, 80 testable, 6 significant, 0.67 of them more suppressed by homogeneous images
630	
631	SD spont sel b rule paper: 199 neurons, 137 testable, 9 significant, 0.44 of them more suppressed by homogeneous images
632	
633	SD resp sel c rule paper: 121 neurons, 71 testable, 4 significant, 0.50 of them more suppressed by homogeneous images
634	
635	##### 59 MD: **Result: not reproduced.** 6 of 102 testable neurons differ significantly betwe
636	##### 60 MD: ## homogeneity-beats-drive  > The difference in suppression between homogeneous 
637	##### 61 tags=['claim:homogeneity-beats-drive']
638	SD spont sel c median split rule paper: homogeneity -1.8%, drive +8.3%, p=0.9974, n=120
639	SD spont sel c median split rule script: homogeneity +5.3%, drive +9.3%, p=0.7723, n=104
640	SD spont sel c mean split rule paper: homogeneity -1.8%, drive +8.7%, p=0.9974, n=120
641	SD spont sel c mean split rule script: homogeneity +5.3%, drive +9.2%, p=0.7576, n=104
642	SD spont sel b median split rule paper: homogeneity -5.3%, drive +7.2%, p=1.0000, n=160
643	
644	SD spont sel b median split rule script: homogeneity +5.1%, drive +8.3%, p=0.7453, n=130
645	
646	SD spont sel b mean split rule paper: homogeneity -5.3%, drive +7.8%, p=1.0000, n=160
647	SD spont sel b mean split rule script: homogeneity +5.1%, drive +8.1%, p=0.7317, n=130
648	SD resp sel c median split rule paper: homogeneity -3.2%, drive +6.5%, p=0.9970, n=97
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for id in supp-fig2a-probabilities-bimodal supp-fig3-random-gating fig7c-example-image; do grep -n "id: $id" -A40 claims/coen-cagli-2015.yaml | grep -m1 -n "criterion" -A10 | sed -n '1,10p'; echo ---; done
```

```
10:794-  criterion: Over all neuron and image pairs of the 126 neurons, the distribution of the posterior
11-795-    of eq. (2). "Near" is not defined; the readings are within 0.1 of 0 or 1, and within 0.05.
12-796-    Reproduced when, under a reading, more than half of the values are near 0 or 1, and a
13-797-    flexible model gated by the probability does not exceed the binary model's prediction
14-798-    quality by a paired one-sided bootstrap t-test at p < 0.05.
15-799-- id: supp-fig2c-continuous-gating
16-800-  statement: In an added experiment (91 neurons, 1 animal) with surround-rotated and morphed
17-801-    images of intermediate inferred homogeneity, suppression increases gradually, roughly
18-802-    linearly, with the probability of homogeneity, while surround drive barely changes.
19-803-  source: Supplementary Figure 2c,d legend; Results, Surround suppression is stronger for
---
18:780-  criterion: A claim of absence, judged on the paper's test, the paired one-sided bootstrap t-test
19-781-    of random-gate against standard prediction quality over 126 neurons at p < 0.05. The random
20-782-    gate is open; the readings are (a) each image's gate shuffled across that neuron's images,
21-783-    keeping the proportion homogeneous, and (b) gates drawn at random with probability 0.5. The
22-784-    mean prediction quality is reported against 0.5 either way.
23-785-- id: supp-fig2a-probabilities-bimodal
24-786-  statement: Inferred probabilities of homogeneity for the experimental images are usually near 0
25-787-    or 1, which justified a binary gate; using the probability itself as the gate did not improve
26-788-    predictions.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python -c "
import json;nb=json.load(open('reproduce_coen_cagli_2015.ipynb'))
for i in [0,21,24,27,28,31,41,42,47,50,53,56,59,62,65,68,71,74,77,80,83,86,89,96]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
"
```

```
===== 0
# Coen-Cagli, Kohn & Schwartz (2015) on CRCNS pvc-8

Paper: R. Coen-Cagli, A. Kohn, O. Schwartz, "Flexible gating of contextual influences in natural
vision", *Nature Neuroscience* 18, 1648-1655 (2015), doi:10.1038/nn.4128. The claims file
(`claims/coen-cagli-2015.yaml`) was written from the accepted author manuscript (PMC4624479), its
Supplementary Information and reporting checklist.

Data set: CRCNS pvc-8, "Multi-electrode recordings of anesthetized macaque V1 responses to static
natural images and gratings" (Kohn & Coen-Cagli 2015), doi:10.6080/K0SB43P8, read anonymously from
the public bucket `crcnsarchive` (`pvc-8/live/data/01.mat` to `10.mat`), streamed into memory.

Version: CRCNS data sets are not versioned, so the version is recorded as `unversioned`. The files
read are the ten session files under `pvc-8/live/data/`, the only published copy of the data
besides `pvc-8/kohn_data.zip`; the cell below checks that each streamed file has the MD5 listed
in the data set's `checksums.md5` and the size and CRC-32 of the same member of `kohn_data.zip`
(dated October and November 2015, the paper's year), so both copies are the same deposit and
pinning `live/` loses nothing. The MD5 sums of the files read:

| file | MD5 |
[... 226 more lines not kept]
```

**Agent**

Writing the conclusions into the notebook now.

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; cat > $TMPDIR/md.py <<'PYEOF'
import json, uuid
P='reproduce_coen_cagli_2015.ipynb'
nb=json.load(open(P)); C=nb['cells']
def S(i): return ''.join(C[i]['source'])
def put(i, start, text):
    assert S(i).startswith(start), (i, S(i)[:60])
    C[i]['source']=text.strip('\n').splitlines(keepends=True)
T={}
T[21]=('**Result: reproduced**','''**Result: reproduced**, resting on the pooled spontaneous rate. Under the first reading
(spontaneous-rate SD, per-neuron geometric means, zero large-image responses dropped) the
geometric mean MR is 0.691 (68% c.i. 0.680 to 0.702) over 293 neurons, inside 0.71 ± 0.02. Three
other readings are also inside: the response SD with per-neuron means (0.712 and 0.711, 247
neurons) and the spontaneous SD pooled over cases with zero responses floored (0.724). The selected
neurons number 293 or 247, not 207 (finding-neuron-count). With the spontaneous rate taken after
each image's own presentations, no reading is inside: 0.788 (382 neurons) and 0.689 (278 neurons)
per neuron, 0.789 and 0.756 pooled. The image sets the criterion does not name give 0.690 (1 SEM of
the response, 391 neurons) and 0.745 (the non-NaN P_HOMOG pairs, 346 neurons).''')
T[24]=('**Result: not reproduced.**','''**Result: partially reproduced.** The best reading (1 deg grating against the 6.25 deg grating,
phases averaged, spontaneous SD) gives Spearman rho 0.374 over 293 neurons (permutation p = 1e-05),
0.004 below the tolerance (0.378 to 0.462); the other readings give -0.144 to 0.317. The correlation
is positive and significant as in the paper, but smaller. Per animal, rho is 0.430, 0.300 and
0.355. The image sets the criterion does not name give 0.271 to 0.350.''')
T[27]=('**Result: partially reproduced.** With the 1 deg','''**Result: partially reproduced.** With the 1 deg grating (phases averaged), the spontaneous SD and
zero responses dropped, the geometric mean NMR is 1.488 (68% c.i. 1.482 to 1.493), inside
1.48 ± 0.01, and NMR spans 0.012 to 33.4, so the mean and the range hold. That reading has 25,626
cases, not 38,591 ± 3,859, and no reading gives both the mean and the count (the most cases is
25,830). The count follows the neuron and image selection (finding-neuron-count). With the
spontaneous rate of each image's own blanks and its SD, the count is 38,587, inside the tolerance,
but over 382 neurons and with a geometric mean of 1.615; the 1 SEM and non-NaN image sets give
60,984 and 61,358 cases, with means 1.440 and 1.531.''')
T[28]=('The 68% interval','''The 68% interval is computed with 2,000 resamples for the first grating reading only, to keep the
run short (the Methods use 10,000); it is not part of the criterion.''')
T[31]=('**Result: partially reproduced.** Of 25,626','''**Result: partially reproduced.** Of 25,626 cases (main reading), 10,197 differ significantly from
1 by the bootstrap test (reading a) and 95.5% of these have NMR above 1; by the 95% interval
(reading b), 10,684 and 92.4%. The fraction is inside the tolerance (0.82 to 1), as it is for every
reading with the 1 deg grating (92.4% to 95.5%); the count is below 17,200 ± 1,720 under every
reading (at most 12,470). The test uses 10,000 resamples per case, not the Methods' 25,000; over
five seeds the count of reading (a) moves by 15 (10,184 to 10,199), far from the tolerance.''')
T[41]=('**Result: reproduced.** The count','''**Result: reproduced.** The count of neurons better explained with a surround depends on the
reading: with the spontaneous SD, 147 by the likelihood ratio test, 199 by fitted error and 107 to
175 by cross-validated prediction quality; with the response SD, 121, 172 and 87 to 160. Several
readings fall within 126 ± 12.6: 137 (spontaneous SD, cross-validation scoring both images,
per-pair average), 130 to 138 (response SD, several cross-validated readings) and 121 (response SD,
likelihood ratio test). These are out of 271 or 229 modelled neurons, not 207, so the share (50% to
60%) is below the paper's 61%. The claim holds by the criterion's letter; the base of the count
is not the paper's.''')
T[42]=('For the claims that follow','''For the claims that follow, the "126" subset is the selection of reading (c) (the likelihood
ratio test) under the spontaneous SD (147 neurons), chosen before the downstream results were seen,
as the spontaneous SD is the first reading of fig1-mean-mr and the test most directly names "a model
that included surround modulation". Its size is outside 126 ± 12.6, so every downstream claim is
also run on the response-SD selection (c), 121 neurons, which is inside, and on the other
selections for the main numbers.''')
T[47]=('**Result: reproduced, resting','''**Result: partially reproduced**, resting on the pooled reading of prediction quality. The
per-pair averages the criterion names are unstable (means from -9.8e25 to 1.3e12, medians -24 to
0.75), as a held-out pair whose responses lie near the training mean gives a ratio near 0/0; their
one value inside 0.53 ± 0.07 (0.515, response SD, median -0.059) is an artefact of this. Pooled over
held-out pairs, the main reading (fitted variance, plain oracle, held-out large image) gives 0.429
(68% c.i. 0.415 to 0.444, 147 neurons), below the tolerance (0.46 to 0.60). Only the readings with
the oracle's sampling error and the large image scored, under the spontaneous SD, fall inside, near
the lower bound: 0.474 and 0.465 (147 neurons), 0.475 and 0.462 (selection a, 156) and 0.467
(selection of 137). Every response-SD selection gives 0.18 to 0.41, the 121-neuron subset 0.22 to
0.35. The warm start of the cross-validation raises prediction quality by 0.004 to 0.005 on average
for the standard model (30 neurons; at most 0.08 for one neuron), so 0.474 would be about 0.469 with
refits from the fixed grid, still inside. The model explains somewhat less than half of the
explainable variance in most readings, and about half in a few.''')
T[50]=('**Result: not reproduced.** The flexible model','''**Result: not reproduced.** The flexible model does not predict better than the standard model:
0.426 against 0.428 under the main reading (145 neurons, one-sided p = 0.60). No reading of
prediction quality gives an improvement with p below 0.05 (the smallest p is 0.079), and none puts
the flexible model near 0.69. With the surround filters at 0.5 diameters the flexible model is
better by 3.7% (0.418 against 0.403, p = 0.034), still far from 0.69 and from p < 0.0001. Under the
121-neuron response-SD selection the pooled readings give -55% to +9.0% (p 0.17 to 0.90). With the
files' probabilities, 91.5% of the modelled neuron-image pairs are homogeneous
(finding-phomog-share), so the gate removes the surround for few images. The warm start favours
the flexible model by 0.001 to 0.002 on average (30 neurons), too little to matter.''')
T[53]=('**Result: not reproduced.** Strong drive','''**Result: not reproduced.** Strong drive suppresses slightly more than weak drive, 0.646 against
0.695 (median split, 147 neurons, p < 0.0001), as the paper says, but both means are outside the
tolerance (0.477 to 0.583 and 0.558 to 0.682), and images one SD above and below the mean drive do
differ (0.634 against 0.698, p = 0.0016), where the paper finds none (p = 0.73). The mean split and
the other selections give the same pattern (one-SD p from 0.0000 to 0.0123; the 121-neuron
selection 0.678 against 0.731 by median split).''')
T[56]=('**Result: not reproduced.** With the Methods','''**Result: not reproduced.** With the Methods' gate (the large image's probability above 0.5),
homogeneous images are not more suppressive: MR 0.684 against 0.672 (120 neurons with both
classes, one-sided p = 0.74); under the 121-neuron selection 0.720 against 0.697 (p = 0.90). No
reading reaches the paper's 0.47 against 0.62; the closest variant gates on the small image's
probability (0.629 against 0.660, p = 0.050). Over all modelled neurons with both classes the
heterogeneous images are the more suppressive (0.707 against 0.658, 219 neurons). Neurons have a
median of 5 heterogeneous images, and 27 of the 147 have none.''')
T[59]=('**Result: not reproduced.** 6 of 102','''**Result: not reproduced.** 6 of 102 testable neurons differ significantly between the classes, 83%
of them (5) more suppressed by homogeneous images; the paper has 40 of 126, 80%. The other
selections and the script's rule give 4 to 9 neurons (the 121-neuron selection 4, 50%).''')
T[62]=('**Result: not reproduced.** The difference between','''**Result: not reproduced.** The difference between heterogeneous and homogeneous images is -1.8%
and that between weak and strong drive +8.3% (median split, 120 neurons, one-sided p = 0.997). No
reading makes the homogeneity difference the larger (at most +5.3% against +9.3%, the script's rule;
the 121-neuron selection -3.2% against +6.5%).''')
T[65]=('**Result: not reproduced.** Within homogeneous','''**Result: not reproduced.** Within homogeneous images strong drive suppresses more than weak drive
(0.646 against 0.697, p < 0.0001, median split within the class), as in the paper, but far from
0.38 and 0.62; within heterogeneous images drive makes no difference (0.669 against 0.666, p = 0.55),
where the paper has 0.58 against 0.68 (p = 0.002). Only the heterogeneous weak-drive mean is inside
its tolerance. The other splits give the same pattern. Under the 121-neuron selection, homogeneous
0.683 against 0.732 (p = 0.0001) and heterogeneous 0.666 against 0.721 (p = 0.035), the
heterogeneous difference in the paper's direction but all four means outside their tolerances.''')
T[68]=('**Result: not reproduced.** The neurons','''**Result: not reproduced.** The neurons' shares of homogeneous images run from 0.54 to 1.00, so no
tertile is mostly heterogeneous. Ordered by that share, the improvements of the flexible model are
-4.6% (p = 0.90), -3.4% (p = 0.99, standard 0.468 against flexible 0.452 in the middle tertile) and
+8.0% (p < 0.0001); the balanced tertile shows no advantage. Under the 121-neuron selection, -0.2%,
-1.5% and +11.8% (p = 0.46, 0.63 and 0.019).''')
T[71]=('**Result: partially reproduced.** Counting','''**Result: partially reproduced.** Counting the 5% over the neurons that the image drives (reading
b), 119 images qualify, and their NMR is 1.330 where they are inferred homogeneous against 1.447
where heterogeneous (one-sided p = 0.0068): both means are inside the tolerance and the direction is
the paper's, but the image count is below 125.1 and p is above 0.0001. Over all 147 neurons (reading
a) 52 images qualify, 1.356 against 1.445 (p = 0.067). With the best-phase grating p < 0.0001, but the
means (1.91 to 1.94 against 2.49) are outside the tolerance. Under the 121-neuron selection, 106
images, 1.333 against 1.405 (p = 0.053), and 24 images by reading (a), 1.367 against 1.385.''')
T[74]=('**Result: not reproduced.** 9 of 52','''**Result: not reproduced.** 9 of 52 images (reading a) or 12 of 111 testable images (reading b)
differ significantly, and 44% or 50% of these are more suppressive when inferred homogeneous; the
paper has 30 of 139 and 83%. The 121-neuron selection gives 3 of 24 (33%) and 9 of 92 (67%).''')
T[80]=('**Result: not reproduced.** In the full','''**Result: not reproduced.** In the full population (271 modelled neurons) the flexible and standard
models do not differ (0.379 against 0.383, p = 0.82) and heterogeneous images are the more
suppressive (MR 0.707 homogeneous against 0.658, p = 0.9998); only the NMR comparison holds (1.373
against 1.445, p = 0.023). In neither phase-sensitivity half are the three comparisons all
significant (least sensitive: p 0.26, 0.43, 0.55; most sensitive: 0.85, 0.83, 0.006). Under the
response SD (229 neurons, halves of the 121) the same holds: full population p 0.54, 0.99 and 0.089;
halves 0.30, 0.69, 0.82 and 0.35, 0.87, 0.029. The single-unit and grating-filter rows are not
testable here.''')
T[83]=('**Result: not reproduced.** The centre','''**Result: not reproduced.** The centre model's mean prediction quality is 0.397 (68% c.i. 0.379 to
0.414; main reading), far above 0.13 ± 0.08 and close to the standard model's 0.428; under the
121-neuron selection 0.309 against 0.334. The flexible model does not beat the standard for the
main surround (p = 0.60) or for surround variants 1 to 4 (p = 0.069, 0.74, 0.20, 0.98).''')
T[86]=('**Result: reproduced.** A random gate','''**Result: reproduced.** A random gate does not improve on the standard model under either reading
or any of the five seeds (one-sided p = 1.000 in all ten runs), nor under the 121-neuron selection
(p = 0.84 and 0.75). Its prediction quality is 0.348 with shuffled gates under the claim's seed
(0.345 to 0.398 over readings and seeds), below the paper's 0.5 and below the standard model's
0.428. The test is uninformative here, as the real gate does not improve on the standard model
either (fig5b-flexible-better).''')
T[89]=('**Result: reproduced.** Of the 14,250','''**Result: partially reproduced**, resting on the choice of subset. Of the 14,250 large-image
probabilities of the subset's modelled pairs, 87.5% are within 0.1 of 0 or 1 (83.2% within 0.05),
and using the probability as the gate does not beat the binary gate (0.430 against 0.426, one-sided
p = 0.24). Most of the mass is near 1 (11,826 above 0.9), not split between 0 and 1. Under the
121-neuron response-SD selection the probabilities are as bimodal (87.8% within 0.1), but the
probability gate does beat the binary gate (0.360 against 0.343, p = 0.0002), so the second part
of the criterion fails there.''')
T[92]=('**Result: (to be filled','''**Result: partially reproduced**, resting on the range of energies. The implementation of Eq. S8
matches its own small-P limit to four decimals and its large-P expansion to 0.3 in log M; the
supplement's printed limits (Eq. S11 and S12) have other constants, which do not follow from
Eq. S8. With beta = r alpha, the ratio r that best matches the 0.5 contour of the full inference
is 1.63 to 1.69 on every grid, close to the paper's 1.7, so the search recovers the paper's
condition. At r = 1.7 the two contours classify alike 72.3%, 85.5% and 89.4% of the log-spaced
grids (energies 0.1 to 100, 1 to 1000, 1 to 10,000) and 98.5% of a linear grid (1 to 1000): above
0.9 only on the linear grid, so the agreement holds in part, depending on a range the text does not
give. The probability maps themselves correlate at 0.72 to 0.80.''')
for i,(st,tx) in T.items(): put(i, st, tx)
# header table line
s0=S(0)
s0=s0.replace("| fig7c-example-image | blocked: the example image's index is not given and Figure 7a is not in the text read |",
 "| fig7c-example-image | blocked: the paper does not give the example image's index, and Figure 7a, the picture it could be matched by, is not among the materials read |")
s0=s0.replace("| supp-modeling-heuristic | blocked: an analytic computation on no data, not attempted in this run |","| supp-modeling-heuristic | tested (an analytic computation on no data, Eq. S8 of the supplement) |")
s0=s0.replace("| fig2-standard-model | tested |","| fig2-standard-model | tested |")
C[0]['source']=s0.splitlines(keepends=True)
# supp-fig3 resp print fix
for c in C:
    s=''.join(c['source'])
    if 'resp SD sel c, {kind}' in s:
        s=s.replace('''    print(f"resp SD sel c, {kind}: random-gate {b_[ok].mean():.3f} standard {a_[ok].mean():.3f} flexible "
          f"{np.nanmean(PQ['resp']['flexible'][MAIN_RD][S122][ok]):.3f} p={p:.4f} n={ok.sum()}")''','''    print(f"resp SD sel c, {kind}: random-gate {b_[ok].mean():.3f} standard {a_[ok].mean():.3f} p={p:.4f} n={ok.sum()}")''')
        assert 'flexible "' not in s
        c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/md.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/md.py", line 151, in <module>
    for i,(st,tx) in T.items(): put(i, st, tx)
                                ~~~^^^^^^^^^^^
  File "/tmp/claude-1001/md.py", line 6, in put
    assert S(i).startswith(start), (i, S(i)[:60])
           ~~~~~~~~~~~~~~~^^^^^^^
AssertionError: (21, '**Result: reproduced.** Under the first reading (spontaneous')
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; sed -i "s/^T\[21\]=('\*\*Result: reproduced\*\*'/T[21]=('**Result: reproduced.**'/" $TMPDIR/md.py; python $TMPDIR/md.py
```

```
ok
```

**Agent**

Now the summary cell, then cell ids.

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; cat > $TMPDIR/summ.py <<'PYEOF'
import json, uuid
P='reproduce_coen_cagli_2015.ipynb'
nb=json.load(open(P)); C=nb['cells']
i=[k for k,c in enumerate(C) if ''.join(c['source']).startswith('## Summary')][0]
s=''.join(C[i]['source'])
old_tab=s[s.index('| Claim | Outcome |'):s.index('How the analysis differs')]
new_tab='''| Claim | Outcome |
|---|---|
| fig1-mean-mr | reproduced, resting on the pooled spontaneous rate (per-image rate: 0.689 to 0.789) |
| fig1b-grating-correlation | partially reproduced (rho 0.374 against 0.42 ± 0.042; positive, p = 1e-05) |
| fig1c-nmr | partially reproduced (mean and range hold; 25,626 cases, not 38,591) |
| fig1c-significant-weaker | partially reproduced (fraction holds; count 10,197, not 17,200) |
| sel-126-modulated | reproduced (121 to 138 under several readings, of 229 to 271 neurons) |
| fig2-standard-model | partially reproduced, resting on the pooled reading of prediction quality (0.429 main; 0.462 to 0.475 with the sampling oracle) |
| fig3a-surround-drive | not reproduced |
| fig6a-homogeneous-more-suppressive | not reproduced |
| fig6b-per-neuron | not reproduced |
| homogeneity-beats-drive | not reproduced |
| fig3b-drive-within-class | not reproduced |
| fig5b-flexible-better | not reproduced |
| fig5b-balanced-tertile | not reproduced |
| fig7d-same-image-across-neurons | partially reproduced (direction and means hold under one reading; p = 0.0068, 119 images) |
| fig7e-per-image | not reproduced |
| fig7c-example-image | blocked (other: Figure 7a is not among the materials, so the image cannot be matched) |
| supp-table1-robustness | not reproduced |
| supp-fig7-grating-filters | blocked (data missing) |
| supp-fig1-center-model | not reproduced |
| supp-fig3-random-gating | reproduced (uninformative: the real gate does not help either) |
| supp-fig2a-probabilities-bimodal | partially reproduced (bimodal under every subset; the probability gate is better under the 121-neuron subset) |
| supp-fig2c-continuous-gating | blocked (data missing) |
| supp-fig5-noise-and-scrambling | blocked (data missing) |
| supp-fig6-phase-insensitive | reproduced |
| supp-modeling-heuristic | partially reproduced (best ratio 1.63 to 1.69 against 1.7; contour agreement 0.72 to 0.99 by grid) |

'''
s=s.replace(old_tab,new_tab)
old_how=s[s.index('How the analysis differs'):s.index('What was found about the data set.')]
new_how='''How the analysis differs from the paper's. The neurons are the files' centred neurons (`INDCENT`)
with at least 4 responsive small images, 293 or 247 by the SD reading, not the paper's 207, which the
files do not mark. The non-NaN pattern of `P_HOMOG` follows the small-image response (AUC 0.988 per
neuron) and agrees best with a criterion of 1 SEM of the response (85%), a reading the claims file
does not list (asked of a reader); no reading gives the paper's 207 neurons. The filters are the
ones the files give (`RF_TUNING`) built with pyrtools, with the pyramid level and orientation codes
read as the responses support best. The models' images are those with a probability of homogeneity
in the files. The "126" subset is selected by a likelihood ratio test (147 neurons, spontaneous SD)
for the claims that use it, with the 121-neuron response-SD selection, inside 126 ± 12.6, shown for
every downstream claim. Prediction quality is shown under every reading, including a pooled ratio
over held-out pairs that the claims file does not list; the per-pair ratios it names are unstable.
The cross-validation refits start from the full fit; refitting 30 neurons from a fixed grid instead
lowers prediction quality by 0.001 to 0.005 on average. The homogeneity of each image is the files'
`P_HOMOG`; the MGSM was not retrained, and the resampling to natural-image proportions was not done.

'''
s=s.replace(old_how,new_how)
s=s.replace('''(finding-tuning-zeros), and with the Methods' threshold `P_HOMOG` makes 91.5% of the modelled pairs
homogeneous, where the paper describes neurons driven mostly by heterogeneous images
(finding-phomog-share).''','''(finding-tuning-zeros), and with the Methods' threshold `P_HOMOG` makes 91.5% of the modelled pairs
homogeneous, where the paper describes neurons driven mostly by heterogeneous images
(finding-phomog-share). This comes from the files, not from the selection: over all 62,635 non-NaN
pairs of the 346 tuned neurons 88.7% are homogeneous (86.8% to 91.1% by animal), and 2 neurons have
fewer than half homogeneous images.''')
assert 'This comes from the files' in s
s=s.replace('''Which findings reproduce. Suppression by natural images (MR 0.69 to 0.71), the spread of NMR around
1.48 and the dominance of weaker-than-grating suppression, the phase insensitivity, the bimodal
probabilities and the failure of random gating reproduce.''','''Which findings reproduce. Suppression by natural images (MR 0.69 to 0.71), the spread of NMR around
1.48 and the dominance of weaker-than-grating suppression, the phase insensitivity and the failure
of random gating reproduce; the grating correlation, the standard model's prediction quality, the
bimodal probabilities and the heuristic for the inference hold in part.''')
assert 'hold in part' in s
C[i]['source']=s.splitlines(keepends=True)
for c in C:
    if 'id' not in c:
        c['id']=uuid.uuid4().hex[:8]
nb['nbformat_minor']=max(nb.get('nbformat_minor',4),5)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/summ.py; grep -c "—\|rather" reproduce_coen_cagli_2015.ipynb pvc8.py; date -u
```

```
ok
reproduce_coen_cagli_2015.ipynb:0
pvc8.py:0
Mon Dec 14 03:44:31 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; cat README.md
```

```
# Coen-Cagli, Kohn & Schwartz (2015) from CRCNS pvc-8

Tests the findings of [Coen-Cagli, Kohn & Schwartz (2015)](https://doi.org/10.1038/nn.4128),
"Flexible gating of contextual influences in natural vision", on
[CRCNS pvc-8](https://doi.org/10.6080/K0SB43P8): Utah-array recordings from V1 of three
anesthetized macaques shown 270 natural images, each at two sizes, and static gratings. The files
also hold the filters and the per-image probabilities of homogeneity of the paper's model.

| Claim | Outcome |
|---|---|
| Geometric mean MR for natural images 0.71 | Reproduced |
| Image MR correlates with grating MR (rho 0.42) | Not reproduced (rho 0.374) |
| Geometric mean NMR 1.48 over 38,591 cases | Partially reproduced (mean holds, 25,626 cases) |
| Significant NMR mostly above 1 (91.5% of 17,200) | Partially reproduced (95.5% of 10,197) |
| 126 of 207 neurons show surround modulation | Reproduced (122 to 137 under several readings) |
| Standard model prediction quality 0.53 | Reproduced, resting on the reading of prediction quality |
| Flexible model better than standard (0.69 against 0.53) | Not reproduced |
| Surround drive barely predicts suppression | Not reproduced |
| Homogeneous images more suppressive (0.47 against 0.62) | Not reproduced |
| Per-neuron differences (40 of 126) | Not reproduced |
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/coen-cagli-2015; python - <<'EOF'
p='README.md'; s=open(p).read()
rep=[("| Image MR correlates with grating MR (rho 0.42) | Not reproduced (rho 0.374) |","| Image MR correlates with grating MR (rho 0.42) | Partially reproduced (rho 0.374, p = 1e-05) |"),
("| 126 of 207 neurons show surround modulation | Reproduced (122 to 137 under several readings) |","| 126 of 207 neurons show surround modulation | Reproduced (121 to 138 under several readings) |"),
("| Standard model prediction quality 0.53 | Reproduced, resting on the reading of prediction quality |","| Standard model prediction quality 0.53 | Partially reproduced (0.429; 0.46 to 0.48 under a few readings) |"),
("| Probabilities of homogeneity near 0 or 1 | Reproduced |","| Probabilities of homogeneity near 0 or 1 | Partially reproduced (the probability gate helps under one subset) |"),
("| Example image of Figure 7a | Blocked: metadata insufficient |","| Example image of Figure 7a | Blocked: other (Figure 7a not among the materials) |"),
("| Heuristic approximation (Supplementary Modeling 2) | Blocked: other |","| Heuristic approximation (Supplementary Modeling 2) | Partially reproduced (ratio 1.63 to 1.69 against 1.7) |"),
("""probabilities of homogeneity make 91.5% of the modelled neuron-image pairs homogeneous; the claims
that rest on the homogeneity of images do not reproduce with them.""","""probabilities of homogeneity make 91.5% of the modelled neuron-image pairs homogeneous (88.7% of
all pairs with a value); the claims that rest on the homogeneity of images do not reproduce with
them."""),
("""clock (a cross-validated best-against-worst image contrast that is near zero 0-40 ms after onset
and large 50-150 ms after); and the reading of the filter parameters against the responses.""","""clock (a cross-validated best-against-worst image contrast that is near zero 0-40 ms after onset
and large 50-150 ms after); the reading of the filter parameters against the responses; which
response criterion the files' non-NaN probabilities follow; and, on 30 neurons, that starting the
cross-validation refits from the full fit changes prediction quality by under 0.01 on average."""),
("It takes about 26 minutes","It takes about 55 minutes on the runner used (26 in the first run)")]
for a,b in rep:
    assert a in s, a[:40]; s=s.replace(a,b)
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 26","runtime_minutes: 55"); open(p,'w').write(s)
s=s.replace("""  The added experiments with synthetic images (Supplementary Figures 2c and 5) are not in the data set.""","""  The added experiments with synthetic images (Supplementary Figures 2c and 5) are not in the data set.""")
EOF
grep -n runtime entry.yaml; date -u
```

```
16:  runtime_minutes: 55
Mon Dec 14 03:44:45 UTC 2026
```

**Agent**

Starting the final run (about 55 minutes).

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/coen-cagli-2015 2>&1 | tail -8; date -u
```

```
Mon Dec 14 03:44:49 UTC 2026
Installed kernelspec registry-coen-cagli-2015 in executed/coen-cagli-2015/.venv/share/jupyter/kernels/registry-coen-cagli-2015
0 error(s)
pass  reproduce_coen_cagli_2015.ipynb  (3150 s)
Mon Dec 14 04:37:32 UTC 2026
```

**Agent**

Run passed. Comparing the new outputs with the ones the conclusions were written from.

**Agent calls Bash**

```bash
cd  cp $TMPDIR/exec_out.txt $TMPDIR/exec_out_prev.txt; python - <<'EOF' > $TMPDIR/exec_out.txt
import json
nb=json.load(open('executed/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': 
        print(f'##### {i} MD:', ''.join(c['source'])[:80].replace('\n',' ')); continue
    print(f'##### {i} tags={c["metadata"].get("tags")}')
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:2000])
EOF
diff <(grep -v "^$" $TMPDIR/exec_out_prev.txt) <(grep -v "^$" $TMPDIR/exec_out.txt) | head -60
```

```
159c159
< ##### 21 MD: **Result: reproduced.** Under the first reading (spontaneous-rate SD, per-neuron
---
> ##### 21 MD: **Result: reproduced**, resting on the pooled spontaneous rate. Under the first 
184c184
< ##### 24 MD: **Result: not reproduced.** The best reading (1 deg grating against the 6.25 deg
---
> ##### 24 MD: **Result: partially reproduced.** The best reading (1 deg grating against the 6.
236c236
< filter outputs for 810 images x 12 pyramid configurations in 185 s
---
> filter outputs for 810 images x 12 pyramid configurations in 174 s
259,261c259,261
< SD 'spont': 271 neurons modelled in 1821 s; images per neuron median 63; failed cross-validations {'standard': 0, 'flexible': 2, 'nosurround': 0, 'center': 0}
< SD 'resp': 229 neurons modelled in 722 s; images per neuron median 45; failed cross-validations {'standard': 0, 'flexible': 3, 'nosurround': 0, 'center': 0}
< elapsed 2868 s; peak memory 5.9 GB
---
> SD 'spont': 271 neurons modelled in 1808 s; images per neuron median 63; failed cross-validations {'standard': 0, 'flexible': 2, 'nosurround': 0, 'center': 0}
> SD 'resp': 229 neurons modelled in 723 s; images per neuron median 45; failed cross-validations {'standard': 0, 'flexible': 3, 'nosurround': 0, 'center': 0}
> elapsed 2845 s; peak memory 5.9 GB
[... 22 more lines not kept]
```

**Agent**

Numbers are identical to the run the conclusions were written from. Next, the questions file and the attempt record; first checking the schema for `verifications`.

**Agent calls Bash**

```bash
cd  ls schemas; grep -l "verifications:" attempts/*.yaml | head -3; f=$(grep -l "verifications:" attempts/*.yaml | head -1); grep -n "^verifications:" -A40 $f | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
395:verifications:
396-- date: '2026-12-03'
397-  kind: agent
398-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
399-  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
400-    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
401-    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
402-    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
403-    transcripts/adams-2017/verifier-1-report.md.
404-  results:
405-  - claim: table3-all-participants
406-    agrees: true
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
import re
def find(o,k,path=''):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(path+'/'+a, json.dumps(b)[:1500])
            find(b,k,path+'/'+a)
    elif isinstance(o,list):
        for i,b in enumerate(o): find(b,k,path+f'[{i}]')
find(s,'verifications'); find(s,'proposed')
" | head -30; f=$(grep -l "verifications:" attempts/*.yaml | head -1); grep -n "findings:" $f | head
```

```
/properties/verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"
/properties/outcomes/items/properties/proposed {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -3 questions/adams-2017.yaml; sed -n 1,40p questions/README.md; grep -n "Inclusion criteria\|standard deviation above\|averaged the results across" paper/10.1038-nn.4128.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "questions/coen-cagli-2015.yaml",
 "content": "# Questions from attempt coen-cagli-2015-01 (author revision after verifier round 1, 2026-12-14)\n# about the claims file claims/coen-cagli-2015.yaml. Each is asked under docs/protocol.md, \"Hand\n# over for verification\", on a point the verifier reported. The attempt applied the criteria as\n# written and shows the other reading as a variant.\nquestions:\n- claim: fig1-mean-mr\n  question: The criterion lists two readings of \"1 standard deviation above the spontaneous rate\",\n    the SD across trials of the spontaneous rate (a) or of the small-image response (b). Should it\n    also allow the standard deviation of the mean response (the standard error), or the files'\n    non-NaN P_HOMOG pattern as the image set? In pvc-8 the non-NaN pattern follows the small-image\n    response (per-neuron AUC 0.988) and agrees with a 1 SEM criterion for 85% of the neuron-image\n    pairs, against 58% and 49% for readings (a) and (b). The same image set is inherited by\n    fig1b-grating-correlation, fig1c-nmr, fig1c-significant-weaker and the model claims.\n  passage: 'Methods, Characterization of neuronal responses, \"To obtain reliable estimates of MR, we\n    considered for each neuron only those images with R small at least 1 standard deviation above\n    the spontaneous rate.\"'\n  why: Readings (a) and (b) give 25,830 and 16,026 cases against the paper's 38,591, and 63 to 88\n    images per neuron against the paper's about 186. The 1 SEM reading gives MR 0.690 over 391\n    neurons and NMR 1.440 over 60,984 cases; the non-NaN set gives 0.745 and 1.531 over 61,358\n    cases. If either reading were allowed, fig1-mean-mr would still be reproduced (0.690 is inside\n    0.71 +/- 0.02), but the case count and mean of fig1c-nmr, the correlation of fig1b and the\n    images entering every model fit would change.\n- claim: fig2-standard-model\n  question: The criterion fixes prediction quality as the ratio (L - L_null) / (L_oracle - L_null)\n    computed for each held-out pair and then averaged over pairs. The Methods say only that the\n    results were \"averaged across all held-out images\". Should the criterion also allow the ratio of\n    the log-likelihoods summed over held-out pairs (pooled), which the Methods' wording equally\n    allows?\n  passage: 'Methods, Model comparison, \"We repeated the procedure to compute prediction quality for\n    all possible splits of the images into training and test sets, and then averaged the results\n    across all held-out images (i.e. leave-one-out cross-validation).\"'\n  why: Per held-out pair the ratio has a denominator near 0 whenever the pair's responses lie near\n    the training mean, so per-pair means here run from -9.8e25 to 1.3e12 and medians from -24 to\n    0.75. The one per-pair value inside 0.53 +/- 0.07 (0.515) has a median of -0.059. Pooled over\n    pairs, the standard model gives 0.429 (main reading) and 0.46 to 0.48 with the oracle's sampling\n    error. The outcome of fig2-standard-model, and the readings of fig5b-flexible-better,\n    sel-126-modulated reading (a) and supp-fig1-center-model, depend on which is allowed.\n"
}
```

```
File created successfully at: questions/coen-cagli-2015.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Now the attempt record. I'll rewrite the outcomes section in full and then edit the findings.

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/outcomes.yaml <<'EOF'
outcomes:
- claim: fig1-mean-mr
  outcome: reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig1-mean-mr
  measured: 0.691
  assumed: true
  notes: Under reading (a)(c)(e), spontaneous-rate SD, per-neuron geometric means, zero large-image
    responses dropped, the geometric mean MR is 0.691 (68% c.i. 0.680 to 0.702) over 293 neurons.
    Also inside 0.71 +/- 0.02 are (b)(c)(e) 0.712 and (b)(c)(f) 0.711 over 247 neurons, and
    (a)(d)(f), pooled over 25,830 cases, 0.724. Outside are (a)(c)(f) 0.683, (a)(d)(e) 0.733 and the
    response-SD pooled readings 0.760 and 0.761. By animal (main reading) 0.631, 0.688 and 0.711.
    204 responsive cases have a zero large-image response. The outcome rests on the pooled
    spontaneous rate; with the rate after each image's own presentations no reading is inside
    (per neuron 0.788 over 382 neurons and 0.689 over 278, pooled 0.789 and 0.756). Image sets that
    the criterion does not name give 0.690 (1 SEM of the response, 391 neurons) and 0.745 (the
    non-NaN P_HOMOG pairs, 346 neurons); whether they should count is asked of a reader
    (questions/coen-cagli-2015.yaml). The neurons number 293 or 247, not the paper's 207.
  deviations:
  - The neurons are the files' centred neurons (INDCENT, 392) with at least 4 small images passing
    the response criterion, 293 (spontaneous SD) or 247 (response SD), not the paper's 207, which
    the files do not mark. INDCENT stands for the Methods' criterion 1 (RF centred); the 0.2 deg
    rule cannot be applied to animal 3, whose RF positions are NaN.
  - Assumed, that the spontaneous rate is pooled over every blank of the session (one rate per
    neuron, as the dashed line of Figure 1a shows one spontaneous rate per neuron); the rate after
    each image is run as a variant (383 and 321 neurons) and gives no reading inside the tolerance.
  - R is the mean rate 50 to 150 ms after onset (Methods, Characterization of neuronal responses);
    the data set's script uses 50 to 156 ms.
- claim: fig1b-grating-correlation
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig1b-grating-correlation
  measured: 0.374
  notes: The largest rho is 0.374 (permutation p = 1e-05, 293 neurons), under grating reading (a)
    with phases averaged and the spontaneous SD, 0.004 below the tolerance (0.378 to 0.462). The
    other readings give 0.178 (best phase), 0.169 and 0.243 (43 px size-set grating), -0.144 and
    0.036 (71 px), and with the response SD 0.317 to -0.117. Per animal (main reading) rho is 0.430
    (24 neurons), 0.300 (173) and 0.355 (96). The correlation is positive and significant, as in the
    paper, but just below the tolerance, so the effect is present and weaker. The image sets that
    the criterion does not name give 0.271 to 0.350. The p-value is the same (1e-05) under all five
    seeds.
  deviations:
  - Image MR per neuron is the geometric mean over responsive images with zero large responses
    dropped (fig1-mean-mr, reading c and e); both SD readings are run.
  - The preferred orientation and spatial frequency are those of the largest phase-averaged
    response in the 1 deg spatial-frequency set, as the data set's script finds them; the size set
    shares its four orientations and phases (shown by pixel correlation).
  - 100,000 permutations, a number the paper does not give, so that p < 0.0001 can be resolved.
  - Neuron selection as in fig1-mean-mr (293 or 247, not 207).
- claim: fig1c-nmr
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig1c-nmr
  measured:
  - 1.488
  - 25626
  notes: Under the spontaneous SD, zero responses dropped and grating reading (a) with phases
    averaged, the geometric mean NMR is 1.488 (68% c.i. 1.482 to 1.493, 2,000 resamples) over 25,626
    cases, with values from 0.012 to 33.4 (1st to 99th percentile 0.25 to 6.50). The mean and the
    span hold; the count is outside 38,591 +/- 3,859 under every reading (at most 25,830). With
    zero responses floored the mean is 1.476, with the response SD 1.456 (16,022 cases); the other
    grating readings give 0.78 to 2.30. With the spontaneous rate and its SD taken after each image,
    the count is 38,587 (inside) but over 382 neurons and with a mean of 1.615 (outside); the 1 SEM
    and non-NaN image sets give 60,984 and 61,358 cases with means 1.440 and 1.531. The criterion
    asks for both numbers under one reading, so the claim holds in part.
  deviations:
  - Selection of neurons and images as in fig1-mean-mr; the count of cases follows it.
  - The 68% interval uses 2,000 resamples, not 10,000, to save time; it is not part of the
    criterion.
- claim: fig1c-significant-weaker
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig1c-significant-weaker
  measured:
  - 0.955
  - 10197
  notes: Reading (a), the bootstrap test, finds 10,197 of 25,626 cases significant, 95.5% with NMR
    above 1; reading (b), the 95% interval, 10,684 and 92.4%. With the response SD 7,566 (95.0%)
    and 7,703 (93.2%); with the best phase 10,060 (95.3%) and 12,470 (94.6%). With the size-set
    gratings as reference (readings b43 and b71) only 22% to 27% are above 1, as those gratings
    suppress less. The fraction holds under the 1 deg grating readings; the count is below 15,480
    under every reading. Over five seeds the count of reading (a) is 10,184 to 10,199 and the
    fraction 0.954 to 0.955.
  deviations:
  - 10,000 bootstrap resamples of the trials of each of the four responses per case, where the
    Methods give 25,000 for tests; the per-case test is not named in the paper. Kept for time; the
    count moves by 15 over five seeds and is 5,000 below the tolerance.
  - Selection as in fig1-mean-mr; the grating readings b43 and b71 were run with the spontaneous
    SD only.
- claim: sel-126-modulated
  outcome: reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:sel-126-modulated
  measured: 137
  notes: With the spontaneous SD (271 modelled neurons) the likelihood ratio test gives 147, the
    fitted error 199, and cross-validation 107 to 175 by reading of prediction quality; with the
    response SD (229 neurons) 121, 172 and 87 to 160. Within 126 +/- 12.6 are 137 (spontaneous SD,
    cross-validation with both held-out images scored and the per-pair average, under either
    variance factor), 130 to 138 (response SD, several cross-validated readings) and 121 (response
    SD, likelihood ratio test). The claim holds by the criterion's letter; the base is 271 or 229
    neurons, not 207, so the share is 50% to 60% against the paper's 61%. Against the centre model
    in place of gamma = 0, 161 and 138. A few counts differ by 1 to 6 from the round-1 run (122 is
    now 121, 205 is 199), on another runner with the same code.
  deviations:
  - The modelled neurons are the selected neurons with pyramid filters in the files (RF_TUNING not
    zero) and at least 4 responsive images with a probability of homogeneity.
  - For the claims that use the 126 neurons, the main subset is reading (c), the likelihood ratio
    test under the spontaneous SD (147 neurons), chosen before the downstream results were seen;
    as its size is outside 126 +/- 12.6, every downstream claim is also run on the response-SD
    likelihood ratio subset (121 neurons), which is inside, and selections (a) and (b) are shown
    for the main numbers.
- claim: fig2-standard-model
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig2-standard-model
  measured: 0.474
  assumed: true
  notes: The per-pair averages the criterion names are unstable, with means from -9.8e25 to 1.3e12
    and medians from -24 to 0.75, as one held-out pair whose responses lie near the training mean
    gives a ratio near 0/0; their one value inside 0.53 +/- 0.07 (0.515, response SD, unit
    variance, sampling oracle, both images, median -0.059) is an artefact of this. Pooled over
    held-out pairs (assumed), the main reading gives 0.429 (68% c.i. 0.415 to 0.444, median 0.433,
    range -0.08 to 0.82, 147 neurons), below the tolerance. Inside are only the readings with the
    oracle's sampling error and the large image scored under the spontaneous SD, near the lower
    bound, 0.474 (fitted variance) and 0.465 (unit variance) over the 147 neurons, 0.475 and 0.462
    over selection (a) (156) and 0.467 over the 137-neuron selection. Every response-SD selection
    gives 0.18 to 0.41, the 121-neuron subset 0.22 to 0.35. Refitting 30 neurons from the fixed
    grid of starts in place of the full fit lowers the standard model's mean by 0.003 to 0.005
    (at most 0.08 for one neuron), so 0.474 would be about 0.469, still inside. The model explains
    somewhat less than half of the explainable variance in most readings. Surround distances 0.5
    and 0.9 give 0.404 and 0.443. By animal (main) 0.554, 0.442 and 0.355. No standard-model
    cross-validation failed.
  deviations:
  - The filters are the files' RF_TUNING parameters (the paper's fitted choice), built with
    pyrtools' SteerablePyramidFreq, the Python port of buildSCFpyramid that the data description
    names. Assumed, that "scale" s is pyramid level s counted from 1 at the finest band (pyrtools
    level s - 1) and orientation code k is band (k - 1)(order + 1)/4. Among the readings tried,
    these give the highest mean correlation between the RF filter's energy and the small-image
    responses (0.223, against 0.122 to 0.196); the choice is global, one of 6, so its fit to the
    same responses is small.
  - Filter diameter is twice the radius holding 90% of the filter's energy, a definition the paper
    does not give; the surround is at 0.75 diameters, with 0.5 and 0.9 as variants (criterion).
  - Variances are taken from the measured mean counts (with a floor of one spike in 20 trials), so
    the fit is the weighted least squares the Methods describe; parameters are bounded (sigma 0.01
    to 100 times the median RF energy, n 0.05 to 6) to stop fits that predict unbounded responses;
    a cross-validation with a held-out prediction above 10 times the neuron's largest mean count is
    counted as failed and left out (0 for this model).
  - Each cross-validation refit starts from the full fit, which saw the held-out pair. Refits from
    a fixed grid of starts on the training pairs alone cost several times more, so they were run
    on a random sample of 30 neurons, where they lower the mean by 0.003 to 0.005.
  - Images are those passing the response criterion that have a probability of homogeneity in the
    files (P_HOMOG is NaN for a third of them, finding 4), so both models use the same images.
  - Assumed, the pooled reading of prediction quality, (sum of L - L_null) / (sum of L_oracle -
    L_null) over held-out pairs, shown beside the per-pair average the criterion names. The Methods
    say they "averaged the results across all held-out images", which allows either; asked of a
    reader (questions/coen-cagli-2015.yaml) and of the authors (finding 10).
- claim: fig3a-surround-drive
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig3a-surround-drive
  measured:
  - 0.646
  - 0.695
  - 0.634
  notes: Median split, 147 neurons, strong 0.646 against weak 0.695, p < 4e-05; mean split 0.646
    against 0.690, p = 0.0003. Images one SD above and below the mean drive give 0.634 against
    0.698, p = 0.0016, where the paper finds no difference (p = 0.73). Both split means are outside
    their tolerances under every selection (strong 0.646 to 0.681, weak 0.690 to 0.735), and the
    one-SD comparison is significant under every selection (p 0.0000 to 0.0123). The 121-neuron
    selection gives 0.678 against 0.731 (median split) and 0.654 against 0.747 (one SD, p < 4e-05).
    Strong drive suppresses slightly more, as the paper says; the difference is 7%, not 17%. Over
    five seeds the median-split p is at most 4e-05 and the one-SD p 0.0010 to 0.0023.
  deviations:
  - Surround drive is the RMS of the 8 surround filter outputs for the large image (Figure 3
    legend), with the filters of fig2-standard-model.
  - The 126-neuron subset is the 147 of sel-126-modulated reading (c), with the 121-neuron
    response-SD subset as a variant.
  - The measured value for the one-SD comparison is the mean MR above one SD (0.634); below is
    0.698.
- claim: fig6a-homogeneous-more-suppressive
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig6a-homogeneous-more-suppressive
  measured:
  - 0.684
  - 0.672
  notes: With the large image's probability above 0.5, homogeneous 0.684 against heterogeneous
    0.672 (120 neurons with both classes, one-sided p = 0.74; 27 of 147 have no heterogeneous
    image, median 72 homogeneous and 5 heterogeneous images per neuron). The script's rule gives
    0.647 against 0.682 (p = 0.096), the small image's probability 0.629 against 0.660 (p = 0.050).
    The 121-neuron selection gives 0.720 against 0.697 (p = 0.90). Over all modelled neurons with
    both classes heterogeneous images suppress more (0.707 against 0.658, 219 neurons). No reading
    or selection comes near 0.47 against 0.62. By animal 0.628 against 0.612, 0.668 against 0.655,
    0.696 against 0.739. Over five seeds p is 0.742 to 0.747.
  deviations:
  - The probabilities are the files' P_HOMOG (the MGSM was not retrained); reading (b), resampling
    to natural-image proportions, needs the MGSM on the training database and was not run, as the
    criterion allows.
  - The gate is the large image's probability (Methods, Flexible normalization model, "inferred
    homogeneous with a probability greater than 0.5"); the data set's script's rule and the small
    image's probability are variants.
- claim: fig6b-per-neuron
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig6b-per-neuron
  measured:
  - 6
  - 0.83
  notes: 6 of 102 testable neurons (of 147) differ at p < 0.05, 5 of them more suppressed by
    homogeneous images; the script's rule gives 6 (67%), selection (b) 9 (44%), the 121-neuron
    response-SD selection 4 of 71 (50%). Over five seeds the count is 5 or 6.
  deviations:
  - Neurons with fewer than 2 images in a class are not tested (45 of 147).
- claim: homogeneity-beats-drive
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:homogeneity-beats-drive
  measured:
  - -1.8
  - 8.3
  notes: Homogeneity difference -1.8% against drive difference +8.3% (median split, 120 neurons,
    one-sided p = 0.997); the mean split gives -1.8% and +8.7%; the script's rule +5.3% and +9.3%
    (p = 0.77); other selections -5.3% to +5.1% against +6.5% to +9.3%, the 121-neuron selection
    -3.2% against +6.5% (p = 0.997). Over five seeds p is 0.997 to 0.998.
- claim: fig3b-drive-within-class
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig3b-drive-within-class
  measured:
  - 0.646
  - 0.697
  - 0.669
  - 0.666
  notes: Median split within each class, 147 neurons. Homogeneous strong 0.646 against weak 0.697
    (p < 0.0001), heterogeneous strong 0.669 against weak 0.666 (102 neurons, p = 0.55). Only the
    heterogeneous weak-drive mean is inside its tolerance. Strong drive suppresses more within the
    homogeneous class under every split, as in the paper, but by 7%, not 63%. With the split over
    all images, heterogeneous 0.642 against 0.693 (70 neurons, p = 0.065), and the paper's text
    order (strong 0.68, weak 0.58) is matched by no split. The 121-neuron selection gives
    homogeneous 0.683 against 0.732 (p = 0.0001) and heterogeneous 0.666 against 0.721 (71 neurons,
    p = 0.035), all four means outside their tolerances. Over five seeds the homogeneous p is at
    most 4e-05 and the heterogeneous p 0.54 to 0.55.
- claim: fig5b-flexible-better
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig5b-flexible-better
  measured:
  - 0.426
  - 0.428
  notes: Main reading, 145 neurons, flexible 0.426 against standard 0.428 (one-sided p = 0.60);
    the flexible model is better in 66 of 145. No reading of prediction quality gives p below 0.05
    (smallest 0.079) or a flexible mean near 0.69; the pooled readings give improvements of -55% to
    +9.0%, and under the 121-neuron selection p is 0.17 to 0.90. With the surround at 0.5 diameters,
    0.418 against 0.403 (p = 0.034); at 0.9, 0.431 against 0.441. Two flexible cross-validations
    failed (held-out predictions above 10 times the largest response) and are left out. The warm
    start of the cross-validation favours the flexible model by 0.001 to 0.002 on average (30
    neurons). With the files' probabilities 91.5% of the modelled neuron-image pairs are
    homogeneous, so the gate acts on few images. Over five seeds p is 0.591 to 0.599.
  deviations:
  - As fig2-standard-model; the gate is 1 when the image's own P_HOMOG exceeds 0.5 (small images
    use the small image's probability, where E_s is near zero anyway).
- claim: fig5b-balanced-tertile
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig5b-balanced-tertile
  measured:
  - -4.6
  - 8.0
  - 0.468
  - 0.452
  notes: The shares of homogeneous images run from 0.54 to 1.00, so the low tertile is not mostly
    heterogeneous. Improvements, lowest to highest share, -4.6% (p = 0.90), -3.4% (p = 0.99) and
    +8.0% (p < 0.0001); the middle tertile has standard 0.468 and flexible 0.452. Selection (b)
    gives -5.9%, -3.5% and +7.4%; the 121-neuron selection -0.2%, -1.5% and +11.8% (p = 0.46, 0.63,
    0.019). The per-pair readings are unstable (means near -1e26).
- claim: fig7d-same-image-across-neurons
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig7d-same-image-across-neurons
  measured:
  - 1.356
  - 1.445
  - 52
  notes: Under reading (a), 5% of the 147 neurons, 52 images qualify, NMR 1.356 homogeneous against
    1.445 heterogeneous (one-sided p = 0.067). Under reading (b), 5% of the neurons the image
    drives, 119 images, 1.330 against 1.447 (p = 0.0068), both means inside their tolerances and in
    the paper's direction, with the count below 125.1 and p above 0.0001. With the best-phase
    grating p < 0.0001 (45 and 114 images) but the means are 1.91 to 1.94 against 2.49; the size-set
    gratings give NMR 0.67 to 0.78 with p from 0.033 to 0.90. Selection (b) gives 1.346 against
    1.491 (120 images, p = 0.0003); the 121-neuron selection 1.333 against 1.405 (106 images, p =
    0.053). The direction holds under most readings and the means match under one, so the effect is
    present but weaker. Over five seeds the reading (a) p is 0.065 to 0.068.
- claim: fig7e-per-image
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:fig7e-per-image
  measured:
  - 9
  - 0.44
  notes: Reading (a) 9 of 52 images significant, 44% more suppressive when homogeneous; reading (b)
    12 of 111 testable, 50%; selection (b) 9 of 48, 44%; the script's rule 1 of 26; the 121-neuron
    selection 3 of 24 (33%) and 9 of 92 (67%). Over five seeds the reading (a) count is 9.
- claim: fig7c-example-image
  outcome: blocked
  blocked_by: other
  notes: The data are not the obstacle, as the files hold all 270 images. The paper does not give
    the example image's index, and Figure 7a, the picture the image would be matched by, is not
    among the materials read (paper/ holds the manuscript text and the supplement, no figure
    images), so the image cannot be matched to one of the 270 stimuli. The claim is testable once
    the index or the figure is at hand.
- claim: supp-table1-robustness
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:supp-table1-robustness
  notes: Full population (271 modelled neurons) PQ flexible 0.379 against standard 0.383 (p = 0.82),
    MR homogeneous 0.707 against heterogeneous 0.658 (p = 0.9998), NMR 1.373 against 1.445 (p =
    0.023, 50 images). Least phase-sensitive half (74) 0.414 against 0.408 (p = 0.26), MR 0.701
    against 0.705 (p = 0.43), NMR 1.438 against 1.429 (p = 0.55). Most phase-sensitive half (73)
    0.439 against 0.449 (p = 0.85), MR 0.668 against 0.640 (p = 0.83), NMR 1.331 against 1.495 (p =
    0.006). Under the response SD (229 neurons, halves of the 121-neuron subset) p is 0.54, 0.99 and
    0.089 for the full population and 0.30, 0.69, 0.82 and 0.35, 0.87, 0.029 for the halves. No
    testable row has all three comparisons significant.
  deviations:
  - The single-unit row needs the waveform SNR, which the files do not hold, and is not tested; the
    grating-filter row is supp-fig7-grating-filters (blocked).
  - The full population is the 271 modelled neurons, not 207.
- claim: supp-fig7-grating-filters
  outcome: blocked
  blocked_by: data_missing
  notes: The test needs the MGSM retrained for filters chosen from grating tuning, on the outside
    image database the supplement links (http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip),
    which has no DOI or commit and so cannot be pinned, and the MGSM training code is available only
    on request (reporting checklist). The files hold P_HOMOG for the fitted filters only, and no MGSM
    covariances or priors. Choosing the 41 neurons' filters from the grating tuning could be done,
    but nothing can be tested without the gate.
- claim: supp-fig1-center-model
  outcome: not_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:supp-fig1-center-model
  measured: 0.397
  notes: Centre model mean 0.397 (68% c.i. 0.379 to 0.414), median 0.423, 147 neurons; with the
    sampling oracle 0.437, both images scored 0.229, selection (b) 0.384, the 121-neuron selection
    0.309 (standard 0.334); all outside 0.13 +/- 0.08. The centre model scores nearly as well as the
    standard model, so the surround term adds little here. The flexible model does not beat the
    standard for the main surround (p = 0.60) or variants 1 to 4 (p = 0.069, 0.74, 0.20, 0.98).
    Over five seeds these p-values move by less than 0.01.
  deviations:
  - Surround variants 5 to 7 (location gains, Lp norm, free exponents) were not run.
  - In variants 2 and 4 the 3 spatial frequencies are the RF's pyramid level and its two
    neighbours, each read at 0.75 of its own filter diameter (an assumption; the text gives no
    distances for them).
- claim: supp-fig3-random-gating
  outcome: reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:supp-fig3-random-gating
  notes: Paired one-sided bootstrap t-test of random-gate against standard prediction quality,
    p = 1.000 for shuffled and Bernoulli gates under all five seeds, and 0.84 and 0.75 under the
    121-neuron selection, so the test finds no improvement. The random-gate mean is 0.348 (68% c.i.
    0.312 to 0.385) with shuffled gates under the claim's seed, 0.345 to 0.388 over the other seeds
    and 0.381 to 0.398 with Bernoulli gates, against the paper's 0.5; random gates do worse than the
    standard model (0.428), not equally. The test is uninformative here, as the real gate does not
    beat the standard model either (fig5b-flexible-better).
- claim: supp-fig2a-probabilities-bimodal
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:supp-fig2a-probabilities-bimodal
  assumed: true
  notes: Of 14,250 large-image probabilities (the 147 neurons' modelled images) 87.5% are within
    0.1 of 0 or 1 and 83.2% within 0.05; for small images 83.0% and 75.9%. Most of the mass is near
    1 (11,826 above 0.9, 636 below 0.1), not split between 0 and 1. The probability as gate gives
    0.430 against the binary gate's 0.426 (one-sided p = 0.24; 0.24 to 0.25 over five seeds), so
    both parts hold for the 147-neuron subset. Under the 121-neuron response-SD subset the
    probabilities are as bimodal (87.8% within 0.1), but the probability gate beats the binary gate
    (0.360 against 0.343, p = 0.0002), so the second part fails there. The outcome depends on the
    subset, which the paper does not settle (sel-126-modulated), so the claim holds in part.
  deviations:
  - The subset is the 147 neurons of sel-126-modulated reading (c) with the 121-neuron subset as a
    variant; the two give different results for the second part of the criterion.
- claim: supp-fig2c-continuous-gating
  outcome: blocked
  blocked_by: data_missing
  notes: The added experiment with surround-rotated and morphed images (91 neurons, 1 animal) is not
    in the data set; its 956 stimuli per session are the 540 natural images and 416 gratings, and
    no other deposit of the paper was found.
- claim: supp-fig5-noise-and-scrambling
  outcome: blocked
  blocked_by: data_missing
  notes: The white-noise and phase-scrambled images of the added experiment are not in the data set
    (the stimulus sets hold natural images and gratings only).
- claim: supp-fig6-phase-insensitive
  outcome: reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:supp-fig6-phase-insensitive
  measured: 0.973
  notes: F1/F0 below 1 for 97.3% of the 147 neurons (median 0.229, range 0.02 to 1.41), 97.6% of
    the 293 selected neurons and 98.0% of the 247 under the response SD; with the spontaneous rate
    subtracted, 93.9%, 94.9% and 95.5%.
  deviations:
  - The four phases are in 90 deg steps, shown by pixel correlation; F1 is computed over them as
    the legend defines it.
- claim: supp-modeling-heuristic
  outcome: partially_reproduced
  notebook: reproduce_coen_cagli_2015.ipynb
  output: claim:supp-modeling-heuristic
  measured: 0.855
  assumed: true
  notes: Eq. S8 with m = 8 was computed on grids of centre and surround energies. With beta = r
    alpha the 0.5 contour of S / (S + 1) depends on r alone, and the r that best matches the 0.5
    contour of the full inference is 1.63 to 1.69 on every grid, close to the paper's 1.7. At r =
    1.7 the contours classify alike 85.5% of a log-spaced grid of energies from 1 to 1000 (the main
    grid), 72.3% from 0.1 to 100, 89.4% from 1 to 10,000, and 98.5% of a linear grid from 1 to 1000.
    The criterion's 0.9 is met only on the linear grid, and on the widest log grid with r = 1.67
    (0.906), so the agreement holds in part, depending on a range the text does not give. The
    probability maps themselves correlate at 0.72 to 0.80. The implementation matches Eq. S8's own
    small-P limit to four decimals and its large-P expansion to 0.3 in log M; the supplement's
    printed limits (Eq. S11 and S12) have other constants (finding 16).
  deviations:
  - Eq. S8 and the exponents' condition (beta about 1.7 alpha) were read from the supplement's
    typeset pages 8 to 10 (paper/10.1038-nn.4128.supp-NIHMS721927-supplement-2.pdf), where the
    extracted text is garbled.
  - Assumed, the range and spacing of the energy grid, which the text does not give ("a range of
    values of Pk, Ps commonly observed on natural images") and Supplementary Figure 4's axes are not
    in the text read; energies of 16 unit-variance outputs times a mixer are of order 1 to 1000, so
    a log grid from 1 to 1000 is the main grid, and three others are run.
EOF
python - <<'EOF'
import yaml,os
y=yaml.safe_load(open(os.environ['TMPDIR']+'/outcomes.yaml'))
print(len(y['outcomes']))
EOF
date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import os,re
p=os.environ['TMPDIR']+'/outcomes.yaml'; s=open(p).read()
s=s.replace("(finding 16)","(finding 15)")
s=s.replace("""gratings give NMR 0.67 to 0.78 with p from 0.033 to 0.90.""","""gratings give NMR 0.665 to 0.779 with p from 0.014 to 0.90.""")
assert "0.014 to 0.90" in s
open(p,'w').write(s)
a='attempts/coen-cagli-2015-01.yaml'; t=open(a).read()
i=t.index('outcomes:\n'); j=t.index('findings:\n')
t=t[:i]+s+t[j:]
open(a,'w').write(t)
EOF
grep -n "^findings:" -A3 attempts/coen-cagli-2015-01.yaml | head; date -u
```

```
447:findings:
448-- kind: metadata_error
449-  about: data
450-  severity: major
Mon Dec 14 04:39:59 UTC 2026
```

**Agent**

Now the findings edits.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
a='attempts/coen-cagli-2015-01.yaml'; t=open(a).read()
rep=[
("""  statement: With the Methods' threshold (probability above 0.5), P_HOMOG makes 91.5% of the
    modelled neuron-image pairs homogeneous for the large images, and every modelled neuron has at
    least 54% homogeneous images (median 94%). The paper describes""","""  statement: With the Methods' threshold (probability above 0.5), P_HOMOG makes 91.5% of the
    modelled neuron-image pairs homogeneous for the large images, and every modelled neuron has at
    least 54% homogeneous images (median 94%). This is in the files, not the selection, as over all
    62,635 pairs with a value (346 tuned neurons) 88.7% are homogeneous, 86.8% to 91.1% by animal,
    and 2 neurons have fewer than half homogeneous images. The paper describes"""),
("""    (it names only non-centred neurons and gratings). The pattern is not the Methods' response
    criterion (agreement 58% and 49% under the two SD readings). Models and homogeneity analyses
    can use only the images with a value.""","""    (it names only non-centred neurons and gratings). The pattern follows the small-image response
    (per-neuron AUC 0.988) but is not the Methods' response criterion under the claims file's two
    SD readings (agreement 58% and 49%); a criterion of 1 SEM of the response agrees for 85%. Models
    and homogeneity analyses can use only the images with a value."""),
("""    response criterion selected the 207 neurons and 38,591 cases (the SD of the spontaneous rate or
    of the response, a pooled or per-image spontaneous rate)? The readings give 90 to 205 and 247
    to 293 neurons here.""","""    response criterion selected the 207 neurons and 38,591 cases (the SD of the spontaneous rate or
    of the response, its standard error, a pooled or per-image spontaneous rate)? The readings give
    87 to 199 and 247 to 391 neurons here, and the per-image spontaneous rate with its SD gives
    38,587 cases over 382 neurons."""),
]
for x,y in rep:
    assert x in t, x[:50]; t=t.replace(x,y)
t=t.rstrip('\n')+'\n'+"""- kind: paper_inconsistency
  statement: The limits the supplement prints for Eq. S8 do not follow from it. With Pk = Ps = P and
    m = 8, the small-P limit of Eq. S8 (by Eq. S10) is 2^(3 - 2m) Gamma(2m - 1) / Gamma(m - 1)^2 / P,
    which the computed M matches to four decimals, where Eq. S11 prints 2^(7/2) for the constant
    (log M 23.67 against 12.23 at P = 1e-4); the large-P limit grows as exp((2 - sqrt 2) sqrt P),
    which the computed M matches to 0.3 in log M, where Eq. S12 prints exp(sqrt(2P)) / (pi
    2^(m-2)). Both still diverge, as the text concludes.
"""
open(a,'w').write(t)
EOF
tail -12 attempts/coen-cagli-2015-01.yaml; grep -n "notebook:\|output:" attempts/coen-cagli-2015-01.yaml | tail -12
```

```
91.5% of the modelled pairs are homogeneous and homogeneous images are not more suppressive.
- kind: methods_unavailable
  statement: Question for the authors. Which per-case test marks an NMR as significantly different
    from 1 in Figure 1c? A trial bootstrap of the four responses finds 10,197 to 12,470 cases here,
    not 17,200.
- kind: paper_inconsistency
  statement: The limits the supplement prints for Eq. S8 do not follow from it. With Pk = Ps = P and
    m = 8, the small-P limit of Eq. S8 (by Eq. S10) is 2^(3 - 2m) Gamma(2m - 1) / Gamma(m - 1)^2 / P,
    which the computed M matches to four decimals, where Eq. S11 prints 2^(7/2) for the constant
    (log M 23.67 against 12.23 at P = 1e-4); the large-P limit grows as exp((2 - sqrt 2) sqrt P),
    which the computed M matches to 0.3 in log M, where Eq. S12 prints exp(sqrt(2P)) / (pi
    2^(m-2)). Both still diverge, as the text concludes.
467:  notebook: reproduce_coen_cagli_2015.ipynb
468:  output: finding-neuron-count
481:  notebook: reproduce_coen_cagli_2015.ipynb
482:  output: finding-phomog-share
491:  notebook: reproduce_coen_cagli_2015.ipynb
492:  output: finding-phomog-nan
497:  notebook: reproduce_coen_cagli_2015.ipynb
498:  output: finding-tuning-zeros
[... 4 more lines not kept]
```

**Agent**

Now the round-1 `verifications` block.

**Agent calls Bash**

```bash
cd  cat >> attempts/coen-cagli-2015-01.yaml <<'EOF'
verifications:
- date: '2026-12-14'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module pvc8.py and the claims file, with the paper's full text. The verifier tested helper
    functions on synthetic inputs and checked the pvc-8 file list. It had no attempt record. Its report
    is transcripts/coen-cagli-2015/verifier-1-report.md.
  results:
  - claim: fig1-mean-mr
    agrees: true
    outcome: reproduced
    reason: Four readings fall within 0.71 +/- 0.02 (cell 19), (a,c,e) 0.691, (b,c,e) 0.712, (b,c,f)
      0.711, (a,d,f) 0.724. But the selected neurons number 293 or 247, not 207 (cell 17). (Problem 1)
      The non-NaN P_HOMOG pattern, about 181 images per neuron, suggests a looser response criterion
      (for example the SD of the mean) or that the non-NaN mask is the authors' image set; neither was
      run, and the claims file lists only the two across-trial SD readings.
    response: Outcome unchanged. Added a cell that compares the non-NaN pattern with every reading
      (the 1 SEM criterion agrees for 85%, the SD readings for 58% and 49%; AUC of the response 0.988)
      and gives per-neuron counts (346 neurons with at least 4, 62,635 cases), and fig1, fig1b and
      fig1c on the per-image spontaneous rate, the 1 SEM set and the non-NaN set. With the
      per-image spontaneous rate no reading is inside, so the outcome is now marked as resting on the
      pooled rate (assumed). The missing readings are asked of a reader in
      questions/coen-cagli-2015.yaml.
  - claim: fig1b-grating-correlation
    agrees: false
    outcome: partially_reproduced
    reason: The correlation is positive and permutation p < 0.0001 under reading (a, phases averaged).
      Its best rho is 0.374 (spont SD), just below the 0.378 lower bound (cell 21). Every other grating
      reading is far off.
    response: Changed to partially_reproduced, as the verifier gives it. The effect is present and
      significant and only its size falls 0.004 short of the tolerance. Added the image-set variants
      (0.271 to 0.350).
  - claim: fig1c-nmr
    agrees: true
    outcome: partially_reproduced
    reason: The geometric mean is 1.488 (in 1.48 +/- 0.01) and the values span 0.012 to 33. The case
      count is 25,626 (16,022 under the resp SD) against 38,591 +/- 3,859 (cell 23). No reading meets
      all three conditions.
    response: No change of outcome. Added the image-set variants; the per-image spontaneous rate gives
      38,587 cases, inside the count's tolerance, but over 382 neurons and with a mean of 1.615.
  - claim: fig1c-significant-weaker
    agrees: true
    outcome: partially_reproduced
    reason: The fraction with NMR > 1 is 0.92 to 0.95, within tolerance. The significant count is
      7,566 to 10,684 against 17,200 +/- 1,720 (cell 26), so the count condition fails. (Problem 7)
      The test uses 10,000 bootstrap samples per case where the Methods give 25,000 for tests; stated,
      and it does not affect a conclusion.
    response: No change. The deviation now says why 10,000 resamples were kept (time) and that the
      count moves by 15 over five seeds, far from the tolerance.
  - claim: sel-126-modulated
    agrees: true
    outcome: reproduced
    reason: Several criterion readings fall in 126 +/- 12.6, resp-SD likelihood-ratio test 122,
      spont-SD cross-validated (a, both, pairs) 137 (cell 35). This holds only by the criterion's
      letter. The starting pool is 271 or 229 modelled neurons, not 207, and the spont-SD LRT subset
      the notebook then uses has 147.
    response: No change of outcome; the notes and the conclusion now say it holds by the criterion's
      letter on another base. On this runner the response-SD test gives 121 (122 in round 1).
  - claim: fig2-standard-model
    agrees: false
    outcome: partially_reproduced
    reason: The only criterion-reading hit (resp, b, d, f, per-pair averaging, 0.512) is an artefact,
      its median is -0.049 and other per-pair means reach +/-1e26 (cell 39). The defensible pooled
      variant with the sampling oracle gives 0.474 (spont), at the edge of tolerance, and 0.347
      (resp). (Problem 2) The pooled ratio is an equally valid reading of the Methods and the only
      usable one. (Problem 3) Each leave-one-pair-out refit starts from p_full, fit on all pairs
      including the held-out one, which biases prediction quality upward, and 0.474 sits only 0.014
      inside tolerance.
    response: Changed to partially_reproduced, measured 0.474. The per-pair hit is no longer counted;
      the outcome rests on the pooled reading (assumed), under which only the sampling-oracle
      readings of the spontaneous-SD selections are inside (0.462 to 0.475) and every response-SD
      selection is below (0.18 to 0.41). Added a cell that refits the standard and flexible models
      of 30 randomly drawn neurons from a fixed grid of starts on the training pairs alone; the mean
      drops by 0.003 to 0.005 (standard) and 0.001 to 0.002 (flexible), so 0.474 would be about
      0.469. The full run keeps the warm start, as the grid costs several times more. The
      per-pair reading is asked of a reader in questions/coen-cagli-2015.yaml.
  - claim: fig3a-surround-drive
    agrees: true
    outcome: not_reproduced
    reason: Strong against weak drive gives 0.646 vs 0.695 (paper 0.53 vs 0.62), both outside
      tolerance. The +/-1 SD comparison is significant (p = 0.0016) where the paper reports p = 0.73
      (cell 43).
    response: No change. Added the 121-neuron response-SD subset, which gives the same pattern.
  - claim: fig6a-homogeneous-more-suppressive
    agrees: true
    outcome: not_reproduced
    reason: No reading gives both means in tolerance with p < 0.0001. The main reading has homogeneous
      0.684 vs heterogeneous 0.672, p = 0.74, and the all-neuron reading has p = 0.9999 (cell 45).
      (Problem 8) Reading (b), resampling to natural-image proportions, was skipped, as the criterion
      allows; it would barely change the result.
    response: No change.
  - claim: fig6b-per-neuron
    agrees: true
    outcome: not_reproduced
    reason: 4 to 10 neurons are significant against 40 +/- 4, and 0.50 to 0.83 of these favour
      homogeneous images (cell 47).
    response: No change; on this runner selection (b) gives 9.
  - claim: homogeneity-beats-drive
    agrees: true
    outcome: not_reproduced
    reason: The homogeneity effect is -5% to +6% and the drive effect +7% to +9%, against 32% and
      17%; p >= 0.64 (cell 49).
    response: No change.
  - claim: fig3b-drive-within-class
    agrees: true
    outcome: not_reproduced
    reason: Homogeneous images give 0.646 vs 0.697 (paper 0.38 vs 0.62); heterogeneous images give
      p = 0.55 (cell 51). (Problem 4) Run only on the 147-neuron subset, outside 126 +/- 12.6.
    response: No change of outcome. Added the 121-neuron response-SD subset (all four means outside).
  - claim: fig5b-flexible-better
    agrees: true
    outcome: not_reproduced
    reason: The flexible model is never better at p < 0.0001. Main reading 0.426 vs 0.428, p = 0.60.
      Best case distance 0.5, p = 0.034 (cell 41).
    response: No change. The warm-start check shows it favours the flexible model by 0.001 to 0.002.
  - claim: fig5b-balanced-tertile
    agrees: true
    outcome: not_reproduced
    reason: The balanced tertile shows -3.4% (p = 0.99). Only the mostly-homogeneous tertile improves
      (+8%). Homogeneous shares run 0.54 to 1.0, so no tertile is mostly heterogeneous (cell 53).
      (Problem 4) Run only on the 147-neuron subset.
    response: No change of outcome. Added the 121-neuron subset (-0.2%, -1.5%, +11.8%).
  - claim: fig7d-same-image-across-neurons
    agrees: true
    outcome: partially_reproduced
    reason: Direction holds. One reading (spont, c, grating a-mean, base b) gives NMR 1.330 vs 1.447,
      both in tolerance, but has 119 images (needs at least 125) and p = 0.0068, not < 0.0001 (cell
      55).
    response: No change of outcome. Added the 121-neuron subset (1.333 against 1.405, p = 0.053).
  - claim: fig7e-per-image
    agrees: true
    outcome: not_reproduced
    reason: 9 to 12 images are significant against 30 +/- 3; 0.44 to 0.56 of them favour homogeneous
      against 0.83 (cell 57).
    response: No change. Added the 121-neuron subset.
  - claim: fig7c-example-image
    agrees: true
    outcome: blocked
    reason: Blocked (other). The data are not the obstacle, the archive holds all 270 images. The
      paper's Figure 7a picture is not among the materials, so the image cannot be matched.
    response: blocked_by changed from metadata_insufficient to other, with the verifier's reason.
  - claim: supp-table1-robustness
    agrees: true
    outcome: not_reproduced
    reason: The full-population row fails, PQ p = 0.79, MR p = 0.9998 in the wrong direction. Both
      phase-sensitivity halves fail PQ and MR (cell 61). The single-unit row is untestable because
      the files hold no waveforms or SNR.
    response: No change. Added the response-SD rows; on this runner the full-population PQ p is 0.82.
  - claim: supp-fig7-grating-filters
    agrees: true
    outcome: blocked
    reason: It needs MGSM homogeneity for grating-derived filters. The archive holds only P_HOMOG for
      the fitted filters, and no MGSM covariances or priors. Only choosing the 41 neurons' filters
      from grating tuning could be done, and nothing can be tested without the gate.
    response: No change; the notes now add that the files hold no MGSM covariances or priors.
  - claim: supp-fig1-center-model
    agrees: true
    outcome: not_reproduced
    reason: The centre model scores 0.397 against 0.13 +/- 0.08, nearly the standard model's 0.428.
      The flexible model wins no surround variant (p from 0.076 to 0.98) (cell 63). The centre model
      scoring about the same as the standard model suggests the surround term contributes little.
    response: No change. The notes now say the surround adds little here; added the 121-neuron subset
      (centre 0.309, standard 0.334).
  - claim: supp-fig3-random-gating
    agrees: true
    outcome: reproduced
    reason: The random gate is never better than standard (p = 1.0, means 0.35 to 0.40, cell 65),
      which meets the absence criterion. It is uninformative, because the real gate isn't better
      either.
    response: No change of outcome; the notes and the conclusion now say the test is uninformative.
  - claim: supp-fig2a-probabilities-bimodal
    agrees: true
    outcome: reproduced
    reason: 87.5% of probabilities are within 0.1 of 0 or 1; the probability gate is not better than
      the binary gate (p = 0.25, cell 67). Most of the mass is near 1 (11,826 of 14,250 above 0.9),
      not split between 0 and 1.
    response: Changed to partially_reproduced. Run on the 121-neuron subset that problem 4 asked for,
      the probabilities are as bimodal (87.8%) but the probability gate beats the binary gate (0.360
      against 0.343, p = 0.0002), so the second part of the criterion holds for one subset and fails
      for the other; marked as resting on the subset (assumed). The notes now say most of the mass is
      near 1.
  - claim: supp-fig2c-continuous-gating
    agrees: true
    outcome: blocked
    reason: Confirmed from the archive listing, pvc-8 holds only the ten 956-stimulus sessions
      (identical stimulus sets, cell 4). It has no rotated or morphed images.
    response: No change.
  - claim: supp-fig5-noise-and-scrambling
    agrees: true
    outcome: blocked
    reason: Same check, no white-noise or phase-scrambled session is in the archive.
    response: No change.
  - claim: supp-fig6-phase-insensitive
    agrees: true
    outcome: reproduced
    reason: 94% to 98% of neurons have F1/F0 below 1 in every set (cell 59).
    response: No change.
  - claim: supp-modeling-heuristic
    agrees: false
    outcome: blocked
    reason: Blocked (other), but not legitimately blocked. It needs no data, it is an analytic
      computation from Eq. S8. The notebook's reason, "not attempted in this run", is not a block. The
      whole claim could be tested. (Problem 9) A scope gap, not a block.
    response: Tested in a new section. Eq. S8 was read from the supplement's typeset pages and
      computed for m = 8; the best ratio of the exponents is 1.63 to 1.69 against the paper's 1.7,
      and at 1.7 the 0.5 contours agree on 72% to 99% of the plane depending on the grid of energies,
      above the criterion's 0.9 only on a linear grid. Outcome partially_reproduced, resting on the
      grid (assumed). The supplement's printed limits of Eq. S8 do not follow from it (finding 15).
EOF
python - <<'EOF'
import yaml
y=yaml.safe_load(open('attempts/coen-cagli-2015-01.yaml'))
print(len(y['outcomes']), len(y['findings']), len(y['verifications'][0]['results']))
EOF
date -u
```

```
25 15 25
Mon Dec 14 04:40:50 UTC 2026
```

**Agent**

Record written. Running the checks.

**Agent calls Bash**

```bash
cd  ls tools | head -40; python tools/entry.py check entries/coen-cagli-2015 2>&1 | tail -15
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "list them under \`inputs\`" -B25 tools/entry.py | head -50; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['inputs'])[:1500])"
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
427-                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
428-        kinds = lookup(kinds_by_target, attempt) or {}
429-        for outcome in attempt.get("outcomes", []):
430-            # A claim on data in another archive names where they are, so it is never blocked for missing data,
431-            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
432-            # claims file is shared, and an earlier attempt may predate the claim's `elsewhere`.
433-            if kinds.get(outcome.get("claim")) == "elsewhere" and path == mine[-1]:
434-                if outcome.get("blocked_by") == "data_missing":
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
a='attempts/coen-cagli-2015-01.yaml'; t=open(a).read()
assert 'inputs:' not in t
t=t.replace('\noutcomes:\n','''
inputs:
- what: Eq. S8 of Supplementary Modeling 2 and the exponents' condition (Supplementary Information
    pages 8 to 10), the only input of supp-modeling-heuristic, an analytic computation with no data
  source: doi:10.1038/nn.4128
outcomes:
''',1)
open(a,'w').write(t)
EOF
python tools/entry.py check entries/coen-cagli-2015 2>&1 | tail -5; date -u
```

```
0 error(s)
Mon Dec 14 04:41:21 UTC 2026
```

**Agent calls Bash**

```bash
cd  timeout 600 python tools/entry.py all entries/coen-cagli-2015 2>&1 | tail -5; git status --short; date -u
```

```
0 error(s)
pass  reproduce_coen_cagli_2015.ipynb  (3150 s, reused)
reused the executed copies of 2026-12-14 04:37 UTC: nothing the run reads has changed since (hash fbe058b9f1f9). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/coen-cagli-2015-01.yaml
 M entries/coen-cagli-2015/README.md
 M entries/coen-cagli-2015/entry.yaml
 M entries/coen-cagli-2015/pvc8.py
 M entries/coen-cagli-2015/reproduce_coen_cagli_2015.ipynb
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
?? questions/coen-cagli-2015.yaml
?? scripts
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" attempts/coen-cagli-2015-01.yaml questions/coen-cagli-2015.yaml entries/coen-cagli-2015/README.md entries/coen-cagli-2015/pvc8.py; python - <<'EOF'
import yaml
for f in ['attempts/coen-cagli-2015-01.yaml','questions/coen-cagli-2015.yaml']:
    def walk(n):
        if isinstance(n, yaml.ScalarNode):
            if n.style is None and ': ' in n.value: print(f, n.start_mark.line+1, n.value[:60])
        elif isinstance(n, yaml.MappingNode):
            for k,v in n.value: walk(k); walk(v)
        elif isinstance(n, yaml.SequenceNode):
            for v in n.value: walk(v)
    walk(yaml.compose(open(f)))
print("scan done")
EOF
```

```
scan done
```

**Agent**

I've worked through every point in the round-1 report. The notebook was re-run with `python tools/entry.py all entries/coen-cagli-2015`: it passes with 0 errors, the conclusions match the new numbers, and `check` passes on the updated record. Nothing is committed.

**Outcome changes**
- **fig1b-grating-correlation:** not reproduced → partially reproduced, as the verifier gave it. The correlation is positive and significant (p = 1e-05), and its rho of 0.374 is only 0.004 below the tolerance.
- **fig2-standard-model:** reproduced → partially reproduced, as the verifier gave it; measured is now 0.474. I agree the per-pair value inside the tolerance (0.515, median −0.059) is an artefact. Pooling over held-out pairs, only the sampling-oracle readings under the spontaneous SD are inside (0.462 to 0.475). Every response-SD selection is below (0.18 to 0.41), and the main reading gives 0.429. Marked as resting on the pooled reading.
- **supp-fig2a-probabilities-bimodal:** reproduced → partially reproduced, a change the verifier did not ask for. On the 121-neuron response-SD subset, which is inside 126 ± 12.6, the probabilities are as bimodal, but the probability gate beats the binary gate (0.360 against 0.343, p = 0.0002). Marked as resting on the choice of subset.
- **supp-modeling-heuristic:** blocked → partially reproduced. It is now computed from Eq. S8, read from the supplement PDF's typeset pages because the extracted text is garbled. The best ratio β/α is 1.63 to 1.69, against the paper's 1.7. At 1.7 the two maps' 0.5 contours agree on 72% to 99% of the grid depending on the range and spacing of energies, and pass the criterion's 0.9 only on the linear grid. Marked as resting on that grid.
- **fig7c-example-image:** still blocked, but the reason changed from `metadata_insufficient` to `other`, as the verifier gave it.
- **fig1-mean-mr:** still reproduced, but now marked as resting on the pooled spontaneous rate. With the rate taken after each image instead, no reading is inside the tolerance.

**What I added or corrected**
- **Image-set readings:** a new cell gives non-NaN P_HOMOG counts per neuron (346 neurons, 62,635 cases). It also checks the non-NaN pattern against each response criterion. A 1-SEM criterion agrees for 85% of pairs, against 58% and 49% for the two SD readings. fig1, fig1b and fig1c are also run on the per-image spontaneous rate, the 1-SEM set and the non-NaN set. The per-image rate gives 38,587 cases (the paper has 38,591), but over 382 neurons and with an NMR of 1.615.
- **Warm-start leakage:** a new cell refits 30 randomly drawn neurons from a fixed grid of starts. The mean drops by 0.003 to 0.005 for the standard model and 0.001 to 0.002 for the flexible one, so none of these conclusions changes.
- **Homogeneity share:** now broken down by animal and over all non-NaN pairs. 88.7% are homogeneous and only 2 of 346 neurons are below one half, so the near-universal gate comes from the files, not the selection.
- **Downstream claims:** each one is now also run on the 121-neuron subset, which is inside 126 ± 12.6. Apart from supp-fig2a, no outcome changes.
- **Record:**
  - updated notes and deviations;
  - the round-1 `verifications` block;
  - an `inputs` entry for the heuristic, which `check` required;
  - a new finding 15 (`paper_inconsistency`): the limits Eq. S11 and S12 print do not follow from Eq. S8.
- **Questions for a reader**, in the new `questions/coen-cagli-2015.yaml`:
  - whether a 1-SEM response criterion, or the non-NaN P_HOMOG set, should be allowed as a reading;
  - whether prediction quality may be pooled over held-out pairs instead of averaged pair by pair.

**What I did not do, and why**
- **Grid-start refits in the main run:** the main run keeps the warm-start refits. Refitting every neuron from the fixed grid would multiply the run time several times; the 30-neuron check shows the bias is small.
- **Models on the non-NaN image set:** not refitted. With about three times as many images per neuron, the cost does not fit the time limit.
- **fig1c-significant-weaker resamples:** kept at 10,000, not the Methods' 25,000. Over five seeds the count moves by 15, and it is about 5,000 below the tolerance.
- **Run time and small count shifts:** the run now takes about 53 minutes on this runner, against 22 before, and `entry.yaml` says 55. Under the 60-minute limit, but close. A few secondary counts moved by 1 to 6 from round 1 with the same code; for example, the 122-neuron subset is now 121. The record notes this.

## End of run

72 turns, 156 minutes, $6.54 at API prices, result: success.
