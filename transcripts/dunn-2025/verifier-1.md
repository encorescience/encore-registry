# dunn-2025 · verifier-1 · run 52299061595

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100; wc -c $(find . -type f \( -name '*.py' -o -name '*.y*ml' -o -name '*.ipynb' -o -name '*.md' \) -not -path './.claude/*')
```

```
./.bashrc
./dunn-2025.yaml
./.idea
./bunfig.toml
./.bash_profile
./package.json
./.yarnrc.yml
./.npmrc
./.env.test
./.env.production
./paper/10.1016-j.cub.2025.10.018.txt
./paper/10.1016-j.cub.2025.10.018.supp-mmc2.pdf
./dandi_link.py
./.env.test.local
./dunn.py
./.github
./.vscode
./.env.production.local
./package-lock.json
./.gitmodules
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 33000 dunn-2025.yaml
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bb0f92de-917f-4f35-89f9-9cac540cce97/tool-results/bhkj8evjs.txt

Preview (first 2KB):
# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current
# Biology 35, "Short-term memory by distributed neural network oscillators in a simple nervous
# system" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),
# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The
# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its
# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every
# statistical comparison, with exact p-values and n). Figure-internal text that the extraction
# kept (S1B "84 worms, 945 turns", S1C "worms 124, total V 927, total D 403", the S6A counts
# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF
# renderer was available) and is settled below from the counts. Table S1 numbers the figures as
# an earlier draft did (FC121 "Figure 4" is the SMD/RIV stimulation of Figure 5, FC128 "Figure
# 3" the RIA stimulation of Figure 5, FC134 "Figure 1b, Figure 2" the AWA strain of Figures 1B
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +33001 dunn-2025.yaml
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bb0f92de-917f-4f35-89f9-9cac540cce97/tool-results/bohhm9gul.txt

Preview (first 2KB):
erence 0.0086
    p: 0.0376
  expected:
  - quantity: balanced accuracy gain over shuffled labels, AWA at stimulation
    value: 0.088
    tolerance: 0.0088
  - quantity: balanced accuracy gain over shuffled labels, AWA plus proj(headswing)
    value: 0.153
    tolerance: 0.0153
  - quantity: balanced accuracy gain over shuffled labels, proj(headswing) at stimulation (Table S2
      set 4)
    value: 0.135
    tolerance: 0.0135
  depends_on:
  - fig2f-headswing-complex
  criterion: The Methods (Linear predictive modeling framework) and figure_3.ipynb cells 13 to
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat dunn.py
```

```
"""Analysis helpers for the reproduction of Dunn et al. (2025), doi:10.1016/j.cub.2025.10.018.

"Code" below is github.com/focolab/2025-dunn-et-al-curr-biol at COMMIT; "Methods" is the STAR
Methods of the paper. Recordings are read by zenodo_recs.py. Times are in volumes (frames) unless a
name ends in _s. Command state codes (stored per recording): 1 low (FWD), 2 rise and 3 high (REV),
4 fall1 (ventral TURN), 5 fall2 (dorsal TURN).
"""
import ast

import numpy as np
import requests
import scipy.signal
import scipy.stats
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize

COMMIT = "98016334b89ef087bdf39de938dad52a2cc8a47a"
GLOBALS = ("https://raw.githubusercontent.com/focolab/2025-dunn-et-al-curr-biol/" + COMMIT +
           "/20250915_paper_submission/shared_globals_and_stylization_paper_20250915.py")
LOW, RISE, HIGH, VENTRAL, DORSAL = 1, 2, 3, 4, 5
[... 568 more lines not kept]
```

**Agent calls Bash**

```bash
cat dandi_link.py zenodo_recs.py; ls -la scripts docs 2>&1
```

```
Exit code 2
"""Pixels of DANDI:001623 at the neuron positions stored with the Zenodo recordings of Dunn et al. (2025).

Each DANDI file holds a CalciumImageSeries (time, x, y, z) and no traces. `pixel_check` streams the
image chunks around a neuron at a few time points and correlates their brightness with the dF/F the
authors deposited for that neuron, reading the z axis as labelled (planes) and as time.
"""
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import remfile
import requests

import zenodo_recs

DANDISET, VERSION = "001623", "0.251015.0312"
API = "https://api.dandiarchive.org/api"
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_dunn_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT', [k for k in o.get('data',{})]); print(t)
E
wc $TMPDIR/nb.txt; head -c 30000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bb0f92de-917f-4f35-89f9-9cac540cce97/tool-results/bkqh97v7v.txt

Preview (first 2KB):
  2358  23864 160961 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Dunn et al. (2025) from dandiset 001623

Paper. Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile and Kato (2025), Short-term memory by distributed neural network oscillators in a simple nervous system, Current Biology 35, doi:10.1016/j.cub.2025.10.018.

Dataset. DANDI:001623, version 0.251015.0312, the only published version (its draft holds the same files). It has the calcium and NeuroPAL images of 95 whole-brain recordings of immobilized worms (774 GB) and nothing derived from them.

Also used. The authors' processed recordings of the same 95 sessions and their result tables, Zenodo record 17353307 (doi:10.5281/zenodo.17353307): dF/F, regularized derivatives, neuron identities, command states and stimulation times. The claims are tested on these, after a check that they are the same recordings (first claim). Tracing the neurons anew from 774 GB of images was not attempted. Recording lists, manual label dictionaries and parameters come from the paper's code (github.com/focolab/2025-dunn-et-al-curr-biol, commit 98016334). The MD5 of every Zenodo file read is printed below.

Claims file. `claims/dunn-2025.yaml`, written from the accepted manuscript on PubMed Central (PMC12829590), its supplement and the code. State names: FWD is `low`, REV is `rise` and `high`, TURN is `fall1 (V)` and `fall2 (D)`.

Random numbers. Each claim has its own seed, the CRC-32 of its name, and results that depend on it are repeated under four more.

| Claim | Where | Tested |
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "dunn-2025.yaml",
 "limit": 480
}
```

```
1	# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current
2	# Biology 35, "Short-term memory by distributed neural network oscillators in a simple nervous
3	# system" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),
8	# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The
9	# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its
10	# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every
11	# statistical comparison, with exact p-values and n). Figure-internal text that the extraction
12	# kept (S1B "84 worms, 945 turns", S1C "worms 124, total V 927, total D 403", the S6A counts
13	# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF
14	# renderer was available) and is settled below from the counts. Table S1 numbers the figures as
15	# an earlier draft did (FC121 "Figure 4" is the SMD/RIV stimulation of Figure 5, FC128 "Figure
16	# 3" the RIA stimulation of Figure 5, FC134 "Figure 1b, Figure 2" the AWA strain of Figures 1B
17	# and 3). Table S2 likewise labels the Figure 5I regression "4 I" and the Figure 4J/K tests "4 J",
18	# "4 K".
19	#
20	# Code read. github.com/focolab/2025-dunn-et-al-curr-biol at commit
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "dunn-2025.yaml",
 "offset": 481
}
```

```
481	    the time of stimulation
482	  statistics:
483	  - about: AWA at stimulation against shuffled labels
484	    test: permutation test on cross-validated balanced accuracy
485	    statistic: difference 0.088
486	    p: 1.0e-05
487	  - about: AWA plus proj(headswing) at stimulation against shuffled labels
488	    test: permutation test on cross-validated balanced accuracy
489	    statistic: difference 0.153
490	    p: 1.0e-05
491	  - about: AWA plus proj(headswing) against AWA alone
492	    test: permutation test on cross-validated balanced accuracy
493	    statistic: difference 0.0737
494	    p: 2.0e-05
495	  - about: AVA at stimulation against shuffled labels
496	    test: permutation test on cross-validated balanced accuracy
497	    statistic: difference 0.0086
498	    p: 0.0376
499	  expected:
500	  - quantity: balanced accuracy gain over shuffled labels, AWA at stimulation
[... 526 more lines not kept]
```

**Agent calls Bash**

```bash
pwd; echo $TMPDIR; cp $TMPDIR/nb.txt ./nb.txt; wc -l nb.txt
```

```
/tmp/claude-1001
2358 nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "limit": 620
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Dunn et al. (2025) from dandiset 001623
4	
5	Paper. Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile and Kato (2025), Short-term memory by distributed neural network oscillators in a simple nervous system, Current Biology 35, doi:10.1016/j.cub.2025.10.018.
6	
7	Dataset. DANDI:001623, version 0.251015.0312, the only published version (its draft holds the same files). It has the calcium and NeuroPAL images of 95 whole-brain recordings of immobilized worms (774 GB) and nothing derived from them.
8	
9	Also used. The authors' processed recordings of the same 95 sessions and their result tables, Zenodo record 17353307 (doi:10.5281/zenodo.17353307): dF/F, regularized derivatives, neuron identities, command states and stimulation times. The claims are tested on these, after a check that they are the same recordings (first claim). Tracing the neurons anew from 774 GB of images was not attempted. Recording lists, manual label dictionaries and parameters come from the paper's code (github.com/focolab/2025-dunn-et-al-curr-biol, commit 98016334). The MD5 of every Zenodo file read is printed below.
10	
11	Claims file. `claims/dunn-2025.yaml`, written from the accepted manuscript on PubMed Central (PMC12829590), its supplement and the code. State names: FWD is `low`, REV is `rise` and `high`, TURN is `fall1 (V)` and `fall2 (D)`.
12	
13	Random numbers. Each claim has its own seed, the CRC-32 of its name, and results that depend on it are repeated under four more.
14	
15	| Claim | Where | Tested |
16	|---|---|---|
17	| The Zenodo recordings are the sessions of the dandiset | Link | yes |
18	| 39 AWA worms, 16 to 24 min, 10 to 30 sequences, 45 to 140 neurons | Recordings | yes |
19	| AWA stimulation timed to head bends biases the turn (freely crawling) | Figure 1B | no, blocked |
20	| More ventral turns; the turn ratio varies more than binomial | Figure S1B, S1C | yes |
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 621,
 "limit": 600
}
```

```
621	cmd int: REV above FWD at p < 0.05 in 50 of 50 recordings; AUROC median 0.978, min 0.777, largest p 6.7e-58
622	AUROC per recording (cmd dff): [0.7  0.82 0.91 0.94 0.95 0.95 0.95 0.95 0.95 0.95 0.96 0.96 0.96 0.96
623	 0.96 0.96 0.96 0.96 0.97 0.97 0.97 0.97 0.97 0.97 0.97 0.98 0.98 0.98
624	 0.98 0.98 0.98 0.98 0.98 0.98 0.99 0.99 0.99 0.99 0.99 0.99 1.   1.
625	 1.   1.   1.   1.   1.   1.   1.   1.  ]
626	
627	
628	##### [25] markdown
629	## Correlations with the projections
630	
631	Correlations of every identified neuron with the projections, shared by the next two claims (figure_2.ipynb, cell 12).
632	
633	##### [26] code
634	rows = []
635	for n in FIG2:
636	    r, p, w = R[n], P[n], round(R[n].fps, 2) * 5
637	    fwd = r.state == d.LOW
638	    cmd = {k: d.minmax(d.detrend(p[k])) for k in ("cmd int", "cmd dff")}
639	    hs = {h: d.plus_minus_one(d.detrend(p["hs deriv " + h])) for h in ("methods", "code")}
640	    y = d.minmax(d.detrend(d.fastsmooth(r.dff, w)))
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 1221,
 "limit": 600
}
```

```
1221	--- OUT []
1222	   set 0: n 104 (30 dorsal), accuracy 0.502, gain +0.008, p 0.086
1223	   set 2: n 104 (30 dorsal), accuracy 0.601, gain +0.104, p 1.0e-05
1224	
1225	--- OUT []
1226	   set 4: n 132 (40 dorsal), accuracy 0.600, gain +0.105, p 1.0e-05
1227	
1228	--- OUT []
1229	   set 8: n 132 (40 dorsal), accuracy 0.521, gain +0.015, p 0.002
1230	   set 2 minus set 0: +0.0989, p 1.0e-05
1231	own, methods, curated
1232	
1233	--- OUT []
1234	   set 0: n 104 (26 dorsal), accuracy 0.580, gain +0.088, p 1.0e-05
1235	   set 2: n 104 (26 dorsal), accuracy 0.526, gain +0.021, p 1.0e-04
1236	
1237	--- OUT []
1238	   set 4: n 132 (36 dorsal), accuracy 0.505, gain +0.005, p 0.170
1239	
1240	--- OUT []
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 1821
}
```

```
1821	
1822	##### [70] code
1823	Q = pd.DataFrame([t for k in ("FC121_recs", "FC128_recs") for n in G[k] for t in d.rev_trials(R[n], G)])
1824	CONTROL = np.array([(v["off"] - v["on"]) / R[n].fps for n in G["FC111_recs"] if R[n].state is not None for v in R[n].revs() if v["complete"]])
1825	print("stimulations by target and the code's manual label:\n", pd.crosstab(Q.target.fillna("none"), Q.label.fillna("not listed")))
1826	print(f"control: {len(CONTROL)} REVs of {sum(R[n].state is not None for n in G['FC111_recs'])} of the 13 FC111 recordings (3 have no states), median {np.median(CONTROL):.1f} s")
1827	
1828	
1829	def rev_test(target, listed):
1830	    q = Q[(Q.target == target) & (Q.label.notna() if listed else Q.state.isin([2, 3])) & (Q.since > 0) & (Q.after < 80)]
1831	    x = d.control_durations(CONTROL, q.since)
1832	    k = st.ks_2samp(q.after, x)
1833	    boot = [st.ks_2samp(q.after, d.control_durations(np.delete(CONTROL, slice(i, None, 10)), q.since)).statistic for i in range(10)]
1834	    return f"n {len(q)}, {q.rec.nunique()} worms, D {k.statistic:.3f} p {fmt(k.pvalue)}; ended within 5 s {np.mean(q.after < 5):.2f}, control {np.mean(x < 5):.2f}; D with a tenth of the control REVs left out {min(boot):.3f} to {max(boot):.3f}"
1835	--- OUT []
1836	stimulations by target and the code's manual label:
1837	 label   continue  halt  not listed
1838	target                            
1839	               0     1           0
1840	RIV            9     4          13
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.1016-j.cub.2025.10.018.txt; wc $f; grep -n -i "exponential\|scaled to each\|turn direction\|sinusoid\|nelder\|cross-valid\|SVM\|support vector\|zscore\|z-score\|HCO\|half-center\|unstimulated\|freely" $f | cut -c1-900 | head -80
```

```
876 12466 83103 10.1016-j.cub.2025.10.018.txt
33:In worms foraging on a 2D agar surface, we optogenetically stimulated the AWA olfactory sensory neuron timed with either dorsal or ventral head bends to mimic the natural temporal oscillation in odor concentrations at the worm’s nose tip expected during sinusoidal crawling on a chemical gradient ( Figure 1A ). 18 , 19 AWA is necessary for chemotaxis to certain attractive bacterial metabolites, 20 and can fire bursts of all-or-none action potentials at up to 10 Hz mediated by calcium conductances. 19 In the absence of explicit sensory cues, when crawling on an agar surface, worm post-reversal turns are biased 60–75% towards their ventral side. 21 After posture-timed optogenetic stimulation during bouts of forward crawling, individuals showed a strong preference for finishing the following reversal bout with a turn in the stimulation-biased direction before resuming forward locomotion (
39:Studies across the animal kingdom have established a universal phenomenon that high-level (organismal) motor commands are encoded in the low-dimensional state space of broadly distributed neural dynamics. 9 , 13 , 15 , 22 , 23 , 24 , 25 We asked whether lower-level behavioral commands may also be encoded across many neurons, such as the sinusoidal movement of head swings in C. elegans exhibited during forward locomotion. Previous studies have observed several neurons which correlate with dorsal or ventral head bending; however, to what extent these signals reflect head musculature proprioception, motor commands, causal decision processes, or any combination thereof, is unresolved. 22 , 26 , 27 , 28 , 29
45:Since the command state signal dominates the variance of brain-wide neuronal activity, we then performed PCA on the residuals of the command state projection, while restricting time series data to periods of fictive forward locomotion only, which yielded a second strong, stereotyped network oscillation ( Figure 2E ). We found this f
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
B=https://api.dandiarchive.org/api/dandisets/001623/versions; curl -s "$B/" ; echo; curl -s "$B/0.251015.0312/assets/?page_size=200" > $TMPDIR/a.json; curl -s "$B/0.251015.0312/" | head -c 5000; echo; python3 -I - <<E
import json,collections
r=json.load(open("$TMPDIR/a.json"));print(r.get('count'),r.get('next'));x=r['results']
print(sum(a['size'] for a in x)/1e9)
print([ (a['path'],a['size']) for a in x[:3]])
print(collections.Counter(a['path'].split('_',1)[-1] if '_' in a['path'] else '' for a in x).most_common(5))
E
curl -s "https://zenodo.org/api/records/17353307" | python3 -c "import json,sys;r=json.load(sys.stdin);f=r['files'];print(len(f),[x['key'] for x in f if not x['key'].startswith('20')]);print(r['metadata'].get('description','')[:1500])"
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; C=98016334b89ef087bdf39de938dad52a2cc8a47a; curl -sL https://codeload.github.com/focolab/2025-dunn-et-al-curr-biol/tar.gz/$C | tar xz; ls */ */20250915*;
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The archive has 95 imaging files and nothing from the behaviour rig, so Figure 1B does look blocked. Next I'm comparing the notebook's method choices with the paper's code.

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/20250915*; python3 - <<'E' > $TMPDIR/figs.txt
import json
for n in ("figure_1","figure_2","figure_3","figure_4","figure_5","figure_6","figure_supplemental"):
    nb=json.load(open(n+'.ipynb'))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        o=''.join(''.join(x.get('text',[]))[:1500] for x in c.get('outputs',[]))
        print(f"\n@@@@ {n} [{i}] {c['cell_type']}\n{s}\n--OUT {o}")
E
grep -n "@@@@" $TMPDIR/figs.txt; wc $TMPDIR/figs.txt; ls data ../data analysislib ../lib
```

```
2:@@@@ figure_1 [0] code
11:@@@@ figure_1 [1] code
17:@@@@ figure_1 [2] code
93:@@@@ figure_1 [3] code
97:@@@@ figure_2 [0] code
139:@@@@ figure_2 [1] code
145:@@@@ figure_2 [2] code
183:@@@@ figure_2 [3] code
329:@@@@ figure_2 [4] code
458:@@@@ figure_2 [5] code
466:@@@@ figure_2 [6] code
545:@@@@ figure_2 [7] code
672:@@@@ figure_2 [8] code
679:@@@@ figure_2 [9] code
765:@@@@ figure_2 [10] code
848:@@@@ figure_2 [11] code
1146:@@@@ figure_2 [12] code
1393:@@@@ figure_2 [13] code
1433:@@@@ figure_2 [14] code
1476:@@@@ figure_2 [15] code
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_4 \[/{p=1} /@@@@ figure_5 \[0\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-400 | head -c 29000
```

```
@@@@ figure_4 [0] code
# imports
import os, sys, importlib, random, string, time, copy
import matplotlib.pyplot as plt
from datetime import datetime
import seaborn as sns
import numpy as np
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages
from mpl_toolkits.mplot3d import Axes3D
from lmfit import Parameters, minimize, fit_report, Model
import scipy.stats as stats

# import custom modules and packages
sys.path.append('../../')
sys.path.append('../20230519 analysis/')
sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
import shared_globals_and_stylization_paper_20250915 as sg
importlib.reload(sg)
import wbliveDataClass
[... 669 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_2 \[11\]/{p=1} /@@@@ figure_2 \[15\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-300 | head -c 29000
```

```
@@@@ figure_2 [11] code
# 20250318 code for computing phase nesting of pc1 and pcdv
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

# figsize = [3.7, 1.8]
figsize = [3.7, 2.3]

def get_phase_and_peaks(trace, frames, sigma, prominence=0.05, do_plot=True):
    
    # smooth all traces with a gaussian filter
    trace_filt = gaussian_filter1d(trace, sigma=sigma)

    # use peaks and valleys and linear interpolation to get the phase of the trace at each frame
    peaks_trace, _ = find_peaks(trace_filt, prominence=prominence)
    valleys_trace, _ = find_peaks(-trace_filt, prominence=prominence)

    # get the phase of the trace at each frame
    phase_trace = np.zeros(len(frames)) -1
    for i, f in enumerate(frames):
[... 607 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_5 \[3\]/{p=1} /@@@@ figure_5 \[4\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-300 | head -c 20000; cat $TMPDIR/code/*/20250915*/analysislib/linear_modeling_haltcont_dv.py | head -c 9000
```

```
@@@@ figure_5 [3] code
# 20250216 rev duration after stim with control
# adapted from pre_post_plot.ipynb

# iterate our neuron stims
neuron_id_list = ['SMDV', 'SMDD', 'RIV', 'nrV', 'nrD', ]
stim_to_plot_list = []
control_to_plot_list = []
for neuron_id in neuron_id_list:
    # neuron_id = 'SMDV'

    rec_list = sg.FC111_recs
    rec_data = wbliveAggregateDataFunctions.load_rec_data(resources_dir=sg.resources_dir, raw_datadir=sg.raw_datadir, ops={"pre_post_frames": 20, "baseline_window":3, 'rec id': rec_list})
    df_all = wbliveAggregateDataFunctions.get_expr_data_summary(rec_data)

    # can we generate a mariginal distribution of reversal duration?
    # computing this from state duration data for e.g. FC111
    importlib.reload(wbliveDataClass)

    rev_dict_list = []
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_3 \[6\]/{p=1} /@@@@ figure_3 \[16\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-300 | head -c 29000
```

```
@@@@ figure_3 [6] code
# 20240804 grab fwd duration data after stim onset
# look at revs with stim during prev state
rev_df = pd.read_csv('./data/20241129_rev_df_fastsmooth.csv')
mdf = pd.read_csv('./data/20241108_rev_code_labeling.csv')
acceptable_turns = mdf.copy()
acceptable_turns = acceptable_turns[acceptable_turns['Possibly rejectable'] == 0]
acceptable_turns = acceptable_turns[acceptable_turns['Bad activity'] != np.nan]
rev_codes_to_examine = acceptable_turns['REV code'].values
stim_before_rev_df = rev_df[rev_df['rev_code'].isin(rev_codes_to_examine)]
view = stim_before_rev_df.copy()
recs_to_plot = view['rec'].unique()

# iterate recs
time_to_fwd_term_dict_list = []
for rec in recs_to_plot:

    # get info about rec
    dc = rec_data[rec]
    stim_df = dc.get_stim_dataframe()
[... 729 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_6 \[2\]/{p=1} /@@@@ figure_6 \[3\]/{p=0} /@@@@ figure_6 \[4\]/{p=1} /@@@@ figure_6 \[9\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-250 | head -c 20000
```

```
@@@@ figure_6 [2] code
# 20250327 dynamical model!


#######################

def euler_simulator(ode_system, initial_conditions, t_span, dt):
    """
    Run an Euler simulation of a system of ODEs.
    
    Parameters:
    -----------
    ode_system : callable
        Function that takes (t, y) as arguments and returns the derivatives dy/dt
        The function should return an array of derivatives matching the dimension of initial_conditions
    initial_conditions : array-like
        Initial values of the state variables
    t_span : tuple
        (t_start, t_end) - the time interval to simulate
    dt : float
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_5 \[4\]/{p=1} /@@@@ figure_6 \[0\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-400 | head -c 16000; grep -n -i "embedding\|exp(\|curve_fit\|ramp" $TMPDIR/figs.txt | cut -c1-250 | head -40
```

```
@@@@ figure_5 [4] code
# 20250318(???) cumsum plot
fig = plt.figure(constrained_layout=True, figsize=(3, 2))
ax = plt.gca()
for i in range(len(neuron_id_list)):
    neuron_id = neuron_id_list[i]

    # plot data
    to_plot = stim_to_plot_list[i]
    # sns.hist(to_plot, normed=True, cumulative=True, label=neuron_id, histtype='step', alpha=0.8, color='k')
    sns.ecdfplot(to_plot, label=neuron_id, ax=ax)

    # also plot the accompanying control
    control_to_plot = control_to_plot_list[i]
    # plt.hist(control_to_plot, normed=True, cumulative=True, label='control', histtype='step', alpha=0.8, color='grey')
    sns.ecdfplot(control_to_plot, label='control', ax=ax, color='grey')
    ax.set_xlim([0, 60])
    ax.set_xticks([0, 15, 30, 45])

# decorate
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/; tail -c +9000 20250915*/analysislib/linear_modeling_haltcont_dv.py | cut -c1-260 | head -c 24000
```

```
e_label = 'continue'
                        stim_response_turn_label = ''
                        turn_label = ''
                    else:
                        continue
                except Exception as err:
                    print('{}> error getting stim response label for stim_ndx {} and localization {}'.format(dc.fname_root, stim_ndx, stim_localization_label))
                    continue

                # get stim deets
                stim_type, stim_event = dc.get_stim_event_params(stim_ndx)
                stim_on = (stim_event['stim_on'] // dc.get_zsize()) - 1

                # get when rise started (prior to stim)
                tracestate = dc.get_refn_tracestate(neuron_id='AVA' + dc.get_worm_side_near_objective())
                last_low = np.argwhere(tracestate[:stim_on] == 1)[-1][0]
                rise_start = last_low + 1
                frames_since_rise_at_stim = stim_on - rise_start

                # normalize across entire trace
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/lib; grep -n "def pca_wrapper" -A150 useful_scripts/analysis_utils.py | cut -c1-260 | head -170; grep -n "def piecewise_pca_wrapper" -A190 useful_scripts/analysis_utils.py | cut -c1-260; grep -n "butter\|sosfilt" -B3 -A6 wbliveDataClass.py | head -80
```

```
65:def pca_wrapper(
66-    dc,
67-    n_components=6,
68-    datasource="derivs",
69-    xstart=None,
70-    xend=None,
71-    normalize="none",
72-    smooth_traces=False,
73-    smooth_window_size=3,
74-    trace_dynr_filter=None,
75-    FLIP_PCS=True,
76-    PCA_ON_STATE_ENUM=None,
77-    DETREND=True,
78-    deriv_type='spectraldiff',
79-    deriv_ops={},
80-    smooth_type='fastsmooth',
81-    smooth_args={},
82-    precompute_derivs=False,
83-    USE_STANDARD_SCALER=True,
84-    RETURN_TRACE_ARRAY=False,
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/@@@@ figure_6 \[3\]/{p=1} /@@@@ figure_6 \[4\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-250; awk '/@@@@ figure_supplemental \[4\]/{p=1} /@@@@ figure_supplemental \[5\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-250|head -150;  awk '/@@@@ figure_supplemental \[8\]/{p=1} /@@@@ figure_supplemental \[12\]/{p=0} p' $TMPDIR/figs.txt | cut -c1-250; grep -n "FC111_recs\b\|FC111_recs =" -A18 $TMPDIR/code/*/20250915*/shared_glob*.py | head -50
```

```
@@@@ figure_6 [3] code
# function to run a simulation of two loosely coupled HCOs
def run_sim(t_span, initial_conditions, param_dict, random_seed=None):

    # reproducible randomness
    if random_seed is not None:
        np.random.seed(random_seed)

    # Generate time array
    dt = param_dict["dt"]
    t = np.arange(t_span[0], t_span[1] + dt, dt)

    # Generate OU process for Iext0
    iext0_mu = param_dict["iext0_mean"] * 1e-6
    iext0_sigma = param_dict["iext0_std"] * 1e-6
    iext0_tau = param_dict["iext0_tau"]
    iext0 = generate_ou_process(t, dt, iext0_mu, iext0_sigma, iext0_tau)

    # Generate sinusoidal input - not used in coupled model
    sin_amp = param_dict["sin_amplitude"] * 1e-6
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Figure S6\|S6A\|S6B\|Figure S4\|S1D\|S5" -A14 paper/*.txt | sed -n '1,400p' | cut -c1-700 | tail -150; sed -n 155,185p paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, dunn as d, scipy.stats as st
rng=np.random.default_rng(0)
# phase
t=np.arange(0,400.);tr=np.cos(2*np.pi*t/40+1)
ph,p,v=d.extrema_phase(tr,2.7); tru=(2*np.pi*t/40+1)%(2*np.pi)
e=np.angle(np.exp(1j*(ph-tru)));print('phase max err interior',np.abs(e[40:-40]).max())
# permutation
a,b=rng.integers(0,5,60)/4,rng.integers(0,5,80)/4
D,pv=d.permutation_p(a,b,20000,np.random.default_rng(1));x=np.r_[a,b]
print('perm',D,pv,np.mean([(lambda q:q[:60].mean()-q[60:].mean())(rng.permutation(x))>=D-1e-9 for _ in range(20000)]))
# control
print(d.control_durations([5,10,3],[4,1]))
# sine fit recover
t=np.arange(-60,0)/1.04
y=np.column_stack([np.sin(.2*t+2),-np.sin(.2*t+2)*.8])+rng.normal(0,.1,(60,2))
print('sine',d.sine_fit(t,y,np.array([1.,-1.]),(.5,2.5),(.25,1.5)))
# knn vs sklearn
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score,StratifiedKFold
X=rng.normal(size=(100,2));Y=(X[:,0]+rng.normal(size=100)>.8).astype(int);print(Y.sum())
acc,_=d.knn_cv(X,Y,0,n_iter=30)
s=[cross_val_score(KNeighborsClassifier(5),X,Y,cv=StratifiedKFold(20,shuffle=True,random_state=r),scoring='balanced_accuracy').mean() for r in range(30)]
print('knn',acc.mean(),np.mean(s))
# KS sensitivity to fps rounding (1.04 vs 1.0417) as the paper's Fig 5 code does
fps=1500/1440.
for r in range(6):
    dur=rng.gamma(3,9,160).astype(int)+3; since=rng.integers(1,30,45)
    after=np.where(rng.random(45)<.15,0,rng.gamma(1.5,9,45)).astype(int)
    k1=st.ks_2samp(after/fps,d.control_durations(dur/fps,since/fps))
    k2=st.ks_2samp(after/1.04,d.control_durations(dur/fps,since/1.04))
    print('exact D %.3f p %.3f | code rounding D %.3f p %.3f'%(k1.statistic,k1.pvalue,k2.statistic,k2.pvalue))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, dunn as d, scipy.stats as st
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy scikit-learn requests 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
phase max err interior 0.05752220392307095
perm -0.005208333333333259 0.5579721013949303 0.5571
[1 6 4 9 2]
sine (np.float64(0.19971097082766937), np.float64(1.994265410399013), array([ 1.00484829, -0.79199676]))
32
knn 0.6936805555555555 0.690625
exact D 0.376 p 0.000 | code rounding D 0.383 p 0.000
exact D 0.358 p 0.000 | code rounding D 0.367 p 0.000
exact D 0.251 p 0.006 | code rounding D 0.267 p 0.003
exact D 0.249 p 0.006 | code rounding D 0.263 p 0.003
exact D 0.313 p 0.000 | code rounding D 0.323 p 0.000
exact D 0.222 p 0.021 | code rounding D 0.232 p 0.014
```

**Agent calls Bash**

```bash
sed -n 1,96p $TMPDIR/figs.txt | cut -c1-600; $TMPDIR/v/bin/python - <<'E'
import json;x=json.load(open('/tmp/claude-1001/a.json'))['results']
print(len(x),min(a['size'] for a in x)/1e9,max(a['size'] for a in x)/1e9,all('ses-' in a['path'] and a['path'].endswith('.nwb') for a in x))
E
grep -n -i "freely\|behav\|blocked\|1B" nb.txt | cut -c1-200 | head
```

```
@@@@ figure_1 [0] code
# import custom modules and packages
import os, sys, importlib, os.path, random, string, copy, time
from datetime import datetime
sys.path.append('../../')
sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
import shared_globals_and_stylization_paper_20250915 as sg
--OUT 

@@@@ figure_1 [1] code
todays_date = datetime.now().strftime('%Y%m%d')
fig_num = 1
# fig.savefig(os.path.join(sg.FIGURE_DIR, '{}_fig{}xyz.pdf'.format(todays_date, fig_num)), dpi=300)
--OUT 

@@@@ figure_1 [2] code
import matplotlib.pyplot as plt
import numpy as np
importlib.reload(sg)

[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, dunn as d, scipy.stats as st
fps=1500/1440.; f3=4500/1440.
rng=np.random.default_rng(0); dD=[];flip=0;m=0
for r in range(400):
    dur=np.where(rng.random(160)<.2, np.rint(rng.gamma(3,9,160)*f3)/f3, np.rint(rng.gamma(3,9,160)*fps)/fps)+3/fps
    since=rng.integers(1,30,45); after=np.where(rng.random(45)<.13,0,rng.gamma(1.6,10,45)).astype(int)
    a=st.ks_2samp(after/fps,d.control_durations(dur,since/fps)); b=st.ks_2samp(after/1.04,d.control_durations(dur,since/1.04))
    dD.append(b.statistic-a.statistic)
    if .05<=a.pvalue<.06: m+=1; flip+=b.pvalue<.05
print('D change, code rounding minus exact: median %.3f, 5-95%% %.3f to %.3f; p .05-.06 falls below .05 in %d of %d'%(np.median(dD),*np.quantile(dD,[.05,.95]),flip,m))
# dF/F headswing projection with and without detrending the residuals first (code detrends)
class R:
    pass
T=1500;t=np.arange(T)
X=np.outer(np.sin(2*np.pi*t/200),rng.normal(size=20))*2+np.outer(np.sin(2*np.pi*t/37),rng.normal(size=20))+np.outer(t/T,rng.normal(size=20))*2+rng.normal(0,.1,(T,20))
r=R();r.T=T;r.fps=fps;r.stims=[];r.index=lambda c:0
seg=[(i,i+80) for i in range(100,1400,200)];r.segments=lambda codes:seg
a=d.headswing_pca(X,r,'code',scale_segments=True)[0];b=d.headswing_pca(d.detrend(X),r,'code',scale_segments=True)[0]
diff=a-b;print('dF/F projection raw vs detrended first: r %.3f; difference is a line: r2 %.4f'%(np.corrcoef(a,b)[0,1],np.corrcoef(t,diff)[0,1]**2))
E
$TMPDIR/v/bin/python $TMPDIR/u.py
```

```
D change, code rounding minus exact: median 0.004, 5-95% -0.004 to 0.012; p .05-.06 falls below .05 in 4 of 10
dF/F projection raw vs detrended first: r 0.999; difference is a line: r2 1.0000
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, dunn as d
from scipy.ndimage import uniform_filter1d
rng=np.random.default_rng(0)
a0=np.array([1.,1,-1,-.5])
for wb,amp in (((.5,2.5),(.25,1.5)),((.5,1.5),(.25,1.5)),((.25,3),None)):
    out=[]
    for r in range(80):
        t=np.arange(45)/1.04
        s=uniform_filter1d(uniform_filter1d(rng.normal(size=65),9),9)[10:55]
        y=np.column_stack([d.plus_minus_one(s*np.sign(a)+rng.normal(0,.03,45)) for a in a0])
        w,p,A=d.sine_fit(t,y,a0,wb,amp)
        c=((y-np.outer(np.sin(w*t+p),A))**2).sum()
        # multi-start reference: grid over w, phi with bounded amplitudes
        best=np.inf
        for ww in np.linspace(.18*wb[0],.18*wb[1],60):
            for pp in np.linspace(0,2*np.pi,48,endpoint=False):
                q=np.sin(ww*t+pp);A2=y.T@q/(q@q)
                if amp: lim=np.sort(np.outer(a0,amp),1);A2=np.clip(A2,lim[:,0],lim[:,1])
                e=((y-np.outer(q,A2))**2).sum()
                if e<best:best,bw,bp=e,ww,pp
        out.append((w/.18,bw/.18,c/best,abs(np.angle(np.exp(1j*(p-bp))))))
    o=np.array(out);print(wb,amp,'at bound',d.at_bound(o[:,0]*.18,wb).mean(),'grid at bound',np.mean((o[:,1]<=wb[0]*1.001)|(o[:,1]>=wb[1]*.999)),'cost>1.05x best',np.mean(o[:,2]>1.05),'phase off >1 rad',np.mean(o[:,3]>1))
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/w.py
```

```
(0.5, 2.5) (0.25, 1.5) at bound 0.1125 grid at bound 0.2125 cost>1.05x best 0.3875 phase off >1 rad 0.25
(0.5, 1.5) (0.25, 1.5) at bound 0.0 grid at bound 0.25 cost>1.05x best 0.875 phase off >1 rad 0.4875
(0.25, 3) None at bound 0.05 grid at bound 0.0625 cost>1.05x best 0.225 phase off >1 rad 0.625
```

**Agent**

The optimiser seems to stall when a parameter starts exactly mid-bounds. I'm confirming that, because it affects the Figure 4 "table settings" fits.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, dunn as d
a0=np.array([1.,1,-1,-.5]);t=np.arange(45)/1.04
for wb in ((.5,1.5),(.5,1.5001),(.5,2.5)):
    print(wb)
    for w0,p0 in ((.10,1.),(.14,5.),(.18,.5),(.22,2.),(.26,4.5)):
        y=np.outer(np.sin(w0*t+p0),a0)
        w,p,A=d.sine_fit(t,y,a0,wb,(.25,1.5))
        print('  true w %.2f phi %.2f -> fit w %.4f phi %.3f  cost %.3f'%(w0,p0,w,p,((y-np.outer(np.sin(w*t+p),A))**2).sum()))
E
timeout 60 $TMPDIR/v/bin/python $TMPDIR/x.py
```

```
(0.5, 1.5)
  true w 0.10 phi 1.00 -> fit w 0.1800 phi 5.599  cost 57.814
  true w 0.14 phi 5.00 -> fit w 0.1800 phi 4.161  cost 10.063
  true w 0.18 phi 0.50 -> fit w 0.1800 phi 0.500  cost 0.000
  true w 0.22 phi 2.00 -> fit w 0.1800 phi 2.822  cost 19.286
  true w 0.26 phi 4.50 -> fit w 0.1800 phi 6.067  cost 49.780
(0.5, 1.5001)
  true w 0.10 phi 1.00 -> fit w 0.1800 phi 5.598  cost 57.837
  true w 0.14 phi 5.00 -> fit w 0.1400 phi 5.000  cost 0.000
  true w 0.18 phi 0.50 -> fit w 0.1798 phi 0.503  cost 0.000
  true w 0.22 phi 2.00 -> fit w 0.2200 phi 2.000  cost 0.000
  true w 0.26 phi 4.50 -> fit w 0.1814 phi 6.052  cost 48.482
(0.5, 2.5)
  true w 0.10 phi 1.00 -> fit w 0.1373 phi 6.281  cost 12.542
  true w 0.14 phi 5.00 -> fit w 0.1400 phi 5.000  cost 0.000
  true w 0.18 phi 0.50 -> fit w 0.1652 phi 0.910  cost 2.425
  true w 0.22 phi 2.00 -> fit w 0.2200 phi 2.000  cost 0.000
  true w 0.26 phi 4.50 -> fit w 0.0900 phi 4.426  cost 72.910
```

**Agent**

**A. Outcomes**

| Claim | My outcome | Reason |
|---|---|---|
| zenodo-recordings-link | reproduced | 95 of 95 names match. Frame counts agree, 27 of them only as time points × 12. Pixel against dF/F r is 0.990 to 0.999 in all 8 neurons checked (cells 8, 18). Only 4 recordings were pixel-checked. |
| awa-recording-sample | reproduced | The curated set has 39 worms. 100% / 92% / 100% fall in the widened ranges for minutes, sequences and neurons (cell 20). All 50 FC134 recordings miss on count and on sequences (86%). |
| fig1b-directed-turns | blocked (data_missing) | No freely crawling recordings are deposited (see "Blocked claim" below). |
| figs1-ventral-turn-bias | reproduced | Without FC121 the ventral share is 0.650 (p 1.6e-23), chi-square p is 1.1e-25, and variance is 0.066 against a simulated 95th percentile of 0.026. FC111 alone also passes (cell 22). Counts are not comparable with the paper's. |
| fig2c-command-projection | reproduced | REV is above FWD in 50 of 50 recordings under both readings (cell 24). |
| fig2d-command-complex | reproduced | 9 or 11 classes exceed 0.77, all 8 named classes are in the top 12, and OLQ and URY are positive (cell 28). Three to five of the counted classes have 3 neurons or fewer. |
| fig2f-headswing-complex | not_reproduced | Only 3 classes have \|mean r\| > 0.45, against 5 to 7 required. SMDD is top, SMDV is −0.77, and the 12+ part holds (cell 30). See B4. |
| fig2h-turn-split | reproduced | Headswing AUROC is 0.092 (dF/F) and 0.071 (derivative), against 0.517 and 0.257 for command (cell 32). |
| fig2j-period-nesting | reproduced | D is 0.162 (code) or 0.142 (methods), p < 1e-4, and the near-integer share is above the shuffle (cell 34). See B9. |
| figs1d-nesting-correct-trials | not_reproduced | No named reading reaches p < 0.05: COMBINED gives 0.102 and 0.085, own decoder at best 0.063 (cell 53). Two rescaled variants give 0.038 and 0.046. The test is underpowered (0.62). |
| fig3c-awa-response | reproduced | t = −8.123, 189 trials, 35 worms (cell 37). |
| fig3ef-awa-shifts-rev-timing | reproduced (by the letter, weak) | One combination of 20 passes: `low` start, all trials, last onset, AWA-worm control, D 0.317 (cell 41). See B5. |
| fig3g-turn-delay | reproduced | Medians are 45 to 54 s, with 78 to 88% of trials inside 27 to 99 s (cell 43). |
| fig3h-phase-biases-turn | not_reproduced | No reading has both beta in −0.652 to −0.796 and LLR p < 0.05. The nearest is −0.662 at p 0.080 (cell 45). The table the paper used is not deposited. |
| fig3i-decode-at-stim | reproduced (paper's trial table only) | Gains are 0.086, 0.158 and 0.143, and set 2 beats set 0 by 0.077 (cell 49). Features computed from the recordings fail: set 4 gains 0.005 or less on curated trials. |
| fig3j-decode-with-rev-onset | reproduced (paper's trial table only) | Gains are 0.188 and 0.260, the difference is 0.081, and set 5 beats set 2 (cell 51). It fails from own features and with the curation table's turn labels. |
| figs4a-reversal-delay | not_reproduced | COMBINED trials give 0.247 and 0.299, against 0.19 and 0.44. No reading has both shares in tolerance (cell 55). |
| fig4bc-fwd-rev-amplitude-frequency | partially_reproduced | Frequency r is 0.252, p 0.026 (criterion, methods). Amplitude is at best 0.407, below 0.423 (cell 59). This rests on one reading. |
| rev-headswing-internalized | reproduced | All three measures hold for criterion/methods, filtered and unfiltered, and criterion/code filtered (cell 68). Attenuation fails in the paper's own fits (p 0.27). |
| fig4d-fwd-rev-phase-uncorrelated | not_reproduced (fragile) | The criterion's fits give r +0.36 (p 3.5e-06) and +0.27 (p 3.3e-04) (cell 61). The passing "table settings" fits are invalid (B1). The no-smoothing and cropped variants pass at p 0.60 and 0.66. |
| fig4fgh-early-late-rev | not_reproduced | At most one of the three r values is in tolerance under any reading: amplitude 0.433, table settings/code (cell 63). |
| fig4jk-phase-stratifies-turn | not_reproduced | REV statistics of 1.41 to 1.75 and FWD of 0.94 to 1.18 are all outside tolerance. Both p < 0.05 and REV > FWD hold in every reading (cell 66). |
| fig5cg-stimulation-terminates-rev | partially_reproduced | SMDV, nrV and nrD pass. SMDD has D 0.198 in tolerance but p 0.053 (cell 72). See B3. |
| fig5g-riv-terminates-rev | not_reproduced | D is 0.365 against 0.248 ± 0.025 (cell 75). It does match the 0.368 printed by the paper's own notebook, so the published D looks like an error. |
| fig5l-no-turn-bias | reproduced | Manual labels give p 0.298 (cell 77). Stored states for RIA alone give p 0.020, which the conclusion should state. |
| fig5i-termination-loading | not_reproduced | Best r is about +0.3 (loading size) with p > 0.05, and signed loading gives about 0 (cell 81). See B2. |
| fig5ij-command-neurons-predict-halt | partially_reproduced | OLQV 0.805 and RMEV 0.773 pass. URX 0.476 fails, and AVA 0.609 is just over 0.6 (cell 83). |
| fig5k-ramp-time-constant | not_reproduced | Readings (a) and (b) give r −0.04 to −0.08 on 461 REVs (cell 87). See B7. |
| fig5m-headswing-predicts-turn | reproduced | Main decoder at onset: headswing (methods) 0.67, SMDV 0.85 (cell 85). The code projection gives 0.44. |
| fig6c-model-nesting | not_reproduced | D is 0.343 only with the code's +0.5 shift, and 0.188 without it. Coupled ratios cluster at half-integers: 0.35 lie within 0.25 of an integer, against 0.50 if flat (cell 89). See B8. |

**Blocked claim (fig1b).**
- I queried the DANDI API. Version 0.251015.0312 has 95 NWB assets totalling 774 GB, one per session. All 95 match whole-brain recordings on Zenodo.
- Zenodo holds the 95 matching pickles and one zip of tables. Neither archive has tracking data.
- One part could be tested without raw data. `figure_1.ipynb` cell 2 contains the binned angle counts (148 V, 159 D) and prints 77.33. Those counts would allow the statistic and a corrected label permutation. The notebook has no section for this claim and does not say so.

**B. Problems**

1. **[affects a conclusion] Frozen frequency in the "table 1215" fits** (`dunn.sine_fit`, `FITS["table 1215"]`, cells 57, 59, 61).
   - With bounds of 0.5 to 1.5 × 0.18, the start value sits at the midpoint. The arcsine transform makes it about 1e-16, so Nelder-Mead's 5% step is effectively zero.
   - On noiseless synthetic sines with true w of 0.10 to 0.26, the fit returned w = 0.1800 every time. Moving the bound to 1.5001 freed it.
   - The notebook's "w at a bound 0%", against 5% for the paper's fits, fits this.
   - Figure 4C and 4D results under "table settings" are therefore invalid. Figure 4D has no other passing evidence except the extra variants.
   - The other settings also often miss the optimum. In 80 noisy synthetic cases, 23 to 39% had a cost more than 5% above a grid search.

2. **[affects a conclusion] Unscaled PCA for the Figure 5 loadings** (`dunn.command_pca`, cells 15, 79, 81).
   - `pca_wrapper` defaults to `USE_STANDARD_SCALER=True`, and the Figure 5 decoder code calls it that way. Only Figure 2 switches it off.
   - The notebook never runs the standardized version.
   - Its AVA loading is 0.423 against the deposited 0.159, and loading sizes correlate with the paper's at only 0.60. Fig5i was therefore not tested with the loadings the code implies.

3. **[affects a conclusion] Frame-rate rounding in the Figure 5 KS test** (`dunn.rev_trials`, cell 70).
   - The paper's code divides stimulation times by the frame rate rounded to 2 decimals, but control durations by the exact rate. This breaks ties. The notebook uses the exact rate throughout.
   - In synthetic data the rounding usually raised D slightly. It moved p from 0.05–0.06 to below 0.05 in 4 of 10 cases.
   - The paper has SMDD D 0.213, p 0.030, and the notebook has 0.198, p 0.053. This detail may decide between partially reproduced and reproduced, and it was not run.

4. **[affects a conclusion] One reading of "correlation magnitude" missing** (cell 30, and the claims file).
   - The paper's "correlation magnitude threshold of 0.45" could mean mean |r| rather than |mean r|.
   - `abs_r` is computed but its count above 0.45 is not printed. RIV (−0.40) and RMDD (0.39) could cross.

5. **[affects a conclusion] The passing fig3ef reading is weak** (cell 41).
   - It has 252 trials and 48 worms, against 213 and 39.
   - Taking only the last onset before a REV shortens times by construction, and the control has no such selection.
   - The set closest to the paper's (209 trials, 39 worms, every onset) gives D 0.15 to 0.24, outside tolerance.

6. **[affects a conclusion] Half of the "halt" stimulations came after the REV had ended** (cell 73).
   - 73 stimulations listed as halts begin in a TURN state and are scored as 0 s.
   - Without them, nrD is not significant (p 0.43), and nrV and SMDD end within 5 s less often than control. This supports only a weak conclusion for fig5cg.

7. **[affects a conclusion] Figure 5K readings are narrow** (cell 87, and the claims file).
   - Fits start at REV onset, so the fast rise dominates (tau about 5 s). The paper describes slow ramping or decay during the REV. A fit to the plateau alone was not tried.
   - The growing-exponential variant gives r +0.60, inside tolerance. But tau exceeds the REV duration in every case, so the correlation is largely mechanical.
   - The paper's 167 REVs are not identified; the notebook uses 461.

8. **[affects a conclusion] The claims file misses part of the Figure 6 offset.** `figure_6.ipynb` cell 7 adds +0.5 to the coupled ratios in the plotted histogram too, but not in the KS test. The published integer peaks therefore depend on the offset, and the KS D compares unshifted with shifted data. The notebook (cell 89) mentions only the k = 0 shift.

9. **[does not affect a conclusion] Figure 2J nesting is only partly specific** (cell 35). With time-shifted peaks, the near-integer share is not exceeded for the code projection (p 0.279). KS D is not exceeded for the methods projection (p 0.083).

10. **[does not affect a conclusion] Decoder p-values** (cells 47 to 51). The permutation treats 2,000 fold accuracies from about 100 trials as independent. This follows the paper but makes p ≈ 1e-5 uninformative. Set 0's gain also falls to 0.076, below tolerance, under one seed.

11. **[does not affect a conclusion] Figure 4H rotation search** (cell 64). It gives p < 0.05 in 100% of random pairings, so the paper's test cannot support that part of the claim.

12. **[does not affect a conclusion] Undeclared deviation** (`dunn.headswing_pca`). The code detrends dF/F before computing the projection; the helper projects undetrended data. On synthetic data the difference is a pure linear ramp (r 0.999).

13. **[does not affect a conclusion] Unsourced choices** (cells 57, 79). The decoder's use of the volume before onset does match the code, but no passage is cited. The "recovered" table settings are asserted without showing how they were recovered.

Helper checks that passed on synthetic input: `extrema_phase`, `permutation_p`, `control_durations`, and `knn_cv` (0.694 against 0.691 from scikit-learn). By reading, the model equations and parameters match `figure_6.ipynb`. I did not run the model.

**C. What I could not check**

- **Fit agreement:** whether the notebook's sine fits match the paper's per REV. A table correlating w, phase and amplitude with the deposited fits would show it, along with the spread of fitted w per setting.
- **Figure 4 curation:** whether the deposited curation table holds usable "Bad activity" or "head lift" columns. The paper's filter reduces 25 worms to 15 or 16. Printing that table's columns and non-empty counts would settle it.
- **SMDD with the code's rounding:** needs one extra line in cell 72.
- **Fig5i with standardized PCA loadings:** needs a second loading column in cell 81.
- **Fig2f by mean |r|:** needs the count of classes with `abs_r` > 0.45 in cell 30.
- **Projection scale for Figures 2J and S1D:** the projections table is not deposited, so the units behind the 0.05 prominence cannot be confirmed.
- **Pixel link beyond 4 of 95 recordings:** `pixel_check` on one neuron in each remaining recording would show it.

## End of run

34 turns, 5 minutes, $3.16 at API prices, result: success.
