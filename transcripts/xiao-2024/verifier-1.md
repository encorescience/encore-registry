# xiao-2024 · verifier-1 · run 52427975132

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -50 | xargs ls -la; cat *.yaml *.yml 2>/dev/null | head -c 60000
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b536ffc6-8c40-4781-931c-3123f921ff55/tool-results/bcvvg2z4z.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner 664281 Dec 29 03:04 ./01_claims.ipynb
-rw-r--r-- 1 runner runner  14876 Dec 29 03:04 ./02_seeds.ipynb
-rw-r--r-- 1 runner runner  33368 Dec 29 03:04 ./freeview.py
-rw-r--r-- 1 runner runner  87515 Dec 29 03:19 ./paper/10.1038-s41593-024-01631-5.txt
-rw-r--r-- 1 runner runner  30201 Dec 29 03:04 ./passes.py
-rw-r--r-- 1 runner runner   4428 Dec 29 03:04 ./population.py
-rw-r--r-- 1 runner runner  50941 Dec 29 03:04 ./xiao-2024.yaml
# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
# responses in macaque visual cortex follow eye movements during natural vision",
# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
find . -name '*.py' -not -path './.*' | xargs wc; cat $(find . -name '*.py' -not -path './.*')
```

```
<persisted-output>
Output too large (66.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b536ffc6-8c40-4781-931c-3123f921ff55/tool-results/bo82e9c4y.txt

Preview (first 2KB):
  103   534  4428 ./population.py
  614  3865 30201 ./passes.py
  737  4043 33368 ./freeview.py
 1454  8442 67997 total
"""Population statistics for each claim, from the tables the passes return (claims C)."""
import numpy as np
import pandas as pd

import freeview as fv
from freeview import REGIONS, T25


def stack(results, get):
    """Per-unit columns of all sessions side by side; sessions without the result are skipped."""
    return np.concatenate([get(o) for o in results if get(o) is not None], axis=-1)

[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "xiao-2024.yaml"
}
```

```
1	# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
2	# responses in macaque visual cortex follow eye movements during natural vision",
3	# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
8	# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
9	# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
10	# result rests on it. No PDF was provided and no figure page was opened; no number below is read
11	# from a figure.
12	#
13	# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3
14	# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with
15	# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared
16	# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed
17	# tables (db/: per-unit latency and RF, unit lists, array regions, eye-tracker lags, face ROIs per
18	# image) and one summary notebook per figure panel (Summary/). Its test_data folder holds dataset
19	# files; they were not opened.
20	#
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "freeview.py"
}
```

```
1	"""Load DANDI:000628 (Xiao et al. 2024, macaque free viewing) and measure return-fixation
2	self-consistency.
3	
4	Where the parameters come from. "Claims F, U, L, S, V, C, T" are the shared methods in the header of
5	claims/xiao-2024.yaml, which cite the paper's Methods and its code
6	(https://github.com/willwx/free_viewing at commit CODE_COMMIT, called "the code" below).
7	
8	- Fixations (claims F; Methods, Fixation detection and selection; code script_0a and script_0c):
9	  tracker lag subtracted, fixations overlapping a presentation kept, the zeroth fixation clipped to
10	  image onset, then a minimum of 100 ms, inside the image, and 500 ms away from the recording's ends.
11	- Units (claims U): Methods, Neuron selection (halves compared with each other); the code's rule
12	  (second half compared with the whole session) is `stable_code`.
13	- Rates: 50-ms bins centred every 25 ms from -375 to 375 ms (Methods, Return-fixation
14	  self-consistency; the 31 time points are those of Methods, Adjusting model fit). The code's grid is
15	  the same bin sampled every 10 ms from -375 to 365 ms.
16	- Self-consistency (claims S): Pearson r over at most 10,000 return pairs, drawn at random without
17	  replacement (lib/self_consistency.py). The code puts the two fixations of a pair in random order;
18	  here each pair is counted in both orders, which is the average over those orders (a standard
19	  choice, it cannot change a result by more than the noise of the random order).
20	- Decorrelated pairs: the nonpaired fixations are at least 4 dva apart (Results, "To further control
[... 718 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "passes.py"
}
```

```
1	"""The two passes over the sessions. Pass one needs no latency: scale, design, eye movements, unit
2	stability, time courses, bootstraps for the latency estimates, trial-level self-consistency. Pass two
3	uses the latencies of all sessions: visually selective neurons, gaze specificity, precision, match
4	control, face neurons."""
5	import hashlib
6	import io
7	import re
8	import warnings
9	
10	import numba
11	import numpy as np
12	import scipy.fft as sfft
13	import pandas as pd
14	
15	import freeview as fv
16	from freeview import T10, T25, self_consistency, sample_pairs
17	
18	EDGE4C = np.arange(-100, 1551, 50)      # script_3a: bin centres (ms), 200-ms bins
19	EDGE1G = np.arange(-500, 2000, 50)      # script_3b
20	T_STIM = np.arange(-200, 376, 25)       # script_2c window, Methods step
[... 595 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "population.py"
}
```

```
1	"""Population statistics for each claim, from the tables the passes return (claims C)."""
2	import numpy as np
3	import pandas as pd
4	
5	import freeview as fv
6	from freeview import REGIONS, T25
7	
8	
9	def stack(results, get):
10	    """Per-unit columns of all sessions side by side; sessions without the result are skipped."""
11	    return np.concatenate([get(o) for o in results if get(o) is not None], axis=-1)
12	
13	
14	def region_test(cur, prev, units, gen, side="one", valid=True, n=10000):
15	    """Per region: neurons, monkeys, mean courses, and the bins where current is above previous and the
16	    reverse (sign-flip test, monkeys weighted equally, FDR 0.01 over the bins of a region). side 'one':
17	    one-tailed in each direction; 'two': one two-sided test, the sign giving the direction."""
18	    out = {}
19	    ok = np.isfinite(cur).all(0) & np.isfinite(prev).all(0) & valid
20	    reg, sub = units.region.values, units.subject.values
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/o; python3 - <<'E'
import json,os
for f in ['01_claims.ipynb','02_seeds.ipynb']:
    nb=json.load(open(f)); out=[]
    for i,c in enumerate(nb['cells']):
        out.append(f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: out.append('--out:\n'+''.join(o['text']))
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: out.append('--data:\n'+''.join(d['text/plain'])[:6000])
                if 'image/png' in d:
                    import base64; p=f"{os.environ['TMPDIR']}/o/{f[:2]}_{i}.png"; open(p,'wb').write(base64.b64decode(d['image/png'])); out.append('IMG '+p)
            else: out.append(str(o)[:3000])
    p=os.environ['TMPDIR']+'/o/'+f[:2]+'.txt'; open(p,'w').write('\n'.join(out)); print(p,len('\n'.join(out)))
E
```

```
/tmp/claude-1001/o/01.txt 93706
/tmp/claude-1001/o/02.txt 10081
```

**Agent calls Bash**

```bash
head -c 48000 $TMPDIR/o/01.txt > $TMPDIR/o/a; tail -c +48001 $TMPDIR/o/01.txt >$TMPDIR/o/b; wc -l $TMPDIR/o/a $TMPDIR/o/b; ls $TMPDIR/o; echo $TMPDIR
```

```
824 /tmp/claude-1001/o/a
  690 /tmp/claude-1001/o/b
 1514 total
01.txt
01_21.png
01_29.png
01_37.png
01_51.png
02.txt
a
b
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/a"
}
```

```
1	
2	=== [0] markdown
3	# Free viewing in macaque visual cortex (Xiao et al. 2024) from DANDI:000628
4	
5	Tests the claims of Xiao, Sharma, Kreiman and Livingstone (2024), "Feature-selective responses in macaque
6	visual cortex follow eye movements during natural vision", Nature Neuroscience,
7	[doi:10.1038/s41593-024-01631-5](https://doi.org/10.1038/s41593-024-01631-5), on
8	[DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912) version 0.240501.1912, which holds spike
9	rasters, eye movements and image presentations of 679 sessions in 13 monkeys. The paper cites no version. This
10	is the latest published one, and all four published versions list the same 2,037 files.
11	
12	The claims are in `claims/xiao-2024.yaml`, written from the open access full text of the version of record and
13	the paper's code ([willwx/free_viewing](https://github.com/willwx/free_viewing) at commit 8b0c4af). The tables
14	in the code's `db` folder supply what the dandiset lacks: the area of each array, the eye-tracker lag of each
15	session, RF centres and sizes, and the outlines of faces in the images.
16	
17	| | Claims |
18	|---|---|
19	| Tested here | `code-db-link`, `dataset-scale`, `areas-per-monkey`, `presentation-design`, `fig1cde-eye-movements`, `fig1g-fr-follows-presentation`, `fig2b-face-neurons`, `fig2b-fsi-correlated`, `fig2b-few-fsi-differ`, `fig2e-face-responses-follow-fixation`, `fig2e-face-adaptation`, `ed1-large-saccades`, `fig3b-visually-selective`, `fig3c-gaze-specific`, `fig3e-example-neuron`, `fig3h-gaze-specific-dynamics`, `ed2a-within-between`, `ed2bc-zeroth-vs-nonzeroth`, `fig4a-spatial-precision`, `fig4c-no-integration`, `fig5ab-latency`, `fig5c-fixation-faster-than-image`, `fig5f-no-individual-face-prediction`, `fig5hi-no-individual-feature-prediction` |
20	| Blocked, too large for this machine | `fig6b-models-predict-free-viewing`, `fig6d-example-rf`, `fig6f-rf-follows-saccade`, `fig7d-no-expansion-limited-prediction`, `ed9b-well-fit-prediction`
[... 805 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/b"
}
```

```
1	hi = (v[:, inside] for v in pop.ci(d["boot"]))
2	        order = (c[0] > c[1]) & (c[1] > c[2])
3	        apart = (lo[0] > hi[1]) & (lo[1] > hi[2])
4	        line.append(f"{r} {apart.mean():.2f}")
5	        if e == 0:
6	            tb = t4[inside]
7	            peak = c.argmax(1)
8	            print(f"{r}, return - distant per monkey:", {m: round(float((v[0] - v[2])[inside].mean()), 3) for m, v in d["each"].items()})
9	            print(f"{r}: n = {d['n']}/{d['monkeys']}; return > same image > distant in {order.sum()} of {len(order)} bins, not at "
10	                  f"{pop.bins(~order, tb)} ms; CIs apart in {apart.sum()}; peaks {np.round(c.max(1), 2)} at {tb[peak]} ms, "
11	                  f"last bin {np.round(c[:, -1], 2)}; return - distant mean {np.mean(c[0] - c[2]):.3f}")
12	            for j, (name, col) in enumerate((("return", "purple"), ("same image", "k"), ("distant", "orange"))):
13	                ax.fill_between(tb, lo[j], hi[j], color=col, alpha=.2)
14	                ax.plot(tb, c[j], color=col, label=name)
15	            ax.set_title(f"{r}, n = {d['n']}/{d['monkeys']}", fontsize=9)
16	            ax.set_xlabel("ms from image onset")
17	    print(f"seed +{e}, share of bins with all CIs apart:", ", ".join(line))
18	axs[0].set_ylabel("self-consistency, r")
19	axs[0].legend(fontsize=7)
20	plt.show()
[... 671 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/02.txt"
}
```

```
1	
2	=== [0] markdown
3	# How much the seed and the time step matter (DANDI:000628, Xiao et al. 2024)
4	
5	`01_claims.ipynb` runs both passes once, under each claim's own seed, because they take most of an hour. Here
6	every fifteenth session goes through the same passes under that seed and four more (+1000 to +4000), so the
7	spread from the random choice of return pairs, bootstraps, match saccades and permutations can be read against the
8	tolerances. The numbers describe these sessions only, not the paper's claims. The latency estimates are also repeated on
9	the code's 10-ms steps, to see whether the step explains the larger number of latencies in `01_claims.ipynb`.
10	
11	=== [1] code
12	import warnings
13	
14	import numpy as np
15	import pandas as pd
16	
17	import freeview as fv
18	import passes
19	import population as pop
20	from freeview import T25
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.1038-s41593-024-01631-5.txt; wc -l $f; grep -n -i -E "self-consist|permut|match(ed|ing)? sacc|FSI|nonface|FDR|signed-rank|Mann|fixation dot|latenc" $f | cut -c1-1800 | head -c 70000
```

```
<persisted-output>
Output too large (55.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b536ffc6-8c40-4781-931c-3123f921ff55/tool-results/bv9v1k78r.txt

Preview (first 2KB):
326 10.1038-s41593-024-01631-5.txt
11:In natural vision, primates actively move their eyes several times per second via saccades. It remains unclear whether, during this active looking, visual neurons exhibit classical retinotopic properties, anticipate gaze shifts or mirror the stable quality of perception, especially in complex natural scenes. Here, we let 13 monkeys freely view thousands of natural images across 4.6 million fixations, recorded 883 h of neuronal responses in six areas spanning primary visual to anterior inferior temporal cortex and analyzed spatial, temporal and featural selectivity in these responses. Face neurons tracked their receptive field contents, indicated by category-selective responses. Self-consistency analysis showed that general feature-selective responses also followed eye movements and remained gaze-dependent over seconds of viewing the same image. Computational models of feature-selective responses located retinotopic receptive fields during free viewing. We found limited evidence for feature-selective predictive remapping and no viewing-history integration. Thus, ventral visual neurons represent the world in a predominantly eye-centered reference frame during natural vision.
...
</persisted-output>
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && curl -sL -m 600 https://codeload.github.com/willwx/free_viewing/tar.gz/8b0c4af8e93d2855696dd46644ba107660038ae3 -o c.tgz; ls -la; tar tzf c.tgz | grep -v -E "ROIs/|\.png|\.jpg" | head -150
```

**Agent calls Bash**

```bash
python3 -c "
import numba,scipy,statsmodels,h5py,pandas,numpy;print('ok')"; nproc; free -g|head -2
```

Result: the fetched text is not kept.

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numba,scipy,statsmodels,h5py,pandas,numpy;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numba'
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v 2>&1 | tail -1; v/bin/pip install -q numba scipy statsmodels h5py pandas 2>&1 | tail -2; v/bin/python -c "import numba;print('ok')"; cd code; mkdir -p x; tar xzf c.tgz -C x --strip 1 --wildcards '*/Analysis' '*/Summary/*.ipynb' '*/lib' ; ls x
```

**Agent calls Bash**

```bash
grep -n -E "^(Methods|Neuron selection|Fixation|Statistic|Face-specific|Return-fixation|Center|Response latency|Per-neuron|Eye|Data)" paper/*.txt; awk 'NR>=40' paper/*.txt | cut -c1-2600 | grep -n -i -E "nonface|face ROI|neuron selection|visually selective|per analysis|match" | head -40
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbdump.py <<'E'
import json,sys
for f in sys.argv[1:]:
    print('#####',f)
    for i,c in enumerate(json.load(open(f))['cells']):
        print(f'--[{i}]'); print(''.join(c['source'])[:3500])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            if t: print('  >>',t[:900])
E
cd $TMPDIR/code/x; python3 $TMPDIR/nbdump.py "Summary/Fig 5hi - RSC neuron-level stats.ipynb" | head -c 22000; cat lib/self_consistency.py | head -c 24000
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
ok
Analysis
Summary
lib
Shell cwd was reset to
```

Result: not kept, because it reads the paper's text.

```
##### Summary/Fig 5hi - RSC neuron-level stats.ipynb
--[0]
import sys
from pathlib import Path

import h5py as h5
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import palettable
import pandas as pd

sys.path.append('../lib')
from hier_group import unpack_hier_names
from local_paths import analysis_dir, database_dir, mplstyle_path
from summary_utils import verified_update, annotate_unit_df, select_units, summarize_results_per_region, region_palette
from stats_utils import get_bootstrap_spread, fdr_correction
from plot_utils import annotate_per_region_axes, axis_off_save_labels
--[1]
plt.style.use(mplstyle_path)
[... 652 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sim.py <<'E'
import sys,itertools; sys.path.insert(0,'
import numpy as np, freeview as fv
def masked_p(g,f0,f1,n=10000,ties=1e-6):
    n0=f0.shape[1]; t0,t1=f0.sum(1,dtype=float),f1.sum(1,dtype=float)
    obs=fv.r_from_sums(*t0,n0)-fv.r_from_sums(*t1,n0)
    w=g.integers(0,2,(n,n0)).astype(float)
    S0=np.einsum('pn,fnc->fpc',w,(f0-f1).astype(float))+t1[:,None]; S1=(t0+t1)[:,None]-S0
    d=fv.r_from_sums(*S0,n0)-fv.r_from_sums(*S1,n0)
    v=np.isfinite(d)
    ge=(d>=obs-ties); 
    return obs,np.maximum(ge.sum(0)/np.maximum(v.sum(0),1),1/(v.sum(0)+1)),v.mean(0)
g=np.random.default_rng(1)
for npair in (20,90,380):
  for lam in (.02,.1,.5,2):
    nc=400
    x=[g.poisson(lam,(npair,nc)) for _ in range(4)]
    f0,f1=fv.feats(x[0],x[1]),fv.feats(x[2],x[3])
    o,p=fv.perm_two_conditions_p(g,f0,f1,True)
    o2,q,v=masked_p(g,f0,f1,4000)
    k=np.isfinite(p)
    if k.sum()==0: print(npair,lam,'none valid'); continue
    print(npair,lam,'valid',k.sum(),'| fft frac p<.01 %.3f <.001 %.4f min %.1e | direct masked <.01 %.3f <.001 %.4f | max |dp| %.3f, valid null share min %.2f; n fft<.001 & direct>.01: %d'%((p[k]<.01).mean(),(p[k]<.001).mean(),p[k].min(),(q[k]<.01).mean(),(q[k]<.001).mean(),np.abs(p-q)[k].max(),v[k].min(),((p<.001)&(q>.01)&k).sum()),flush=True)
E
timeout 240 $TMPDIR/v/bin/python -I $TMPDIR/sim.py 2>&1 | tail -30 || true
```

```
20 0.02 valid 109 | fft frac p<.01 0.000 <.001 0.0000 min 1.6e-01 | direct masked <.01 0.000 <.001 0.0000 | max |dp| 0.492, valid null share min 0.48; n fft<.001 & direct>.01: 0
20 0.1 valid 390 | fft frac p<.01 0.010 <.001 0.0000 min 5.3e-03 | direct masked <.01 0.013 <.001 0.0000 | max |dp| 0.496, valid null share min 0.50; n fft<.001 & direct>.01: 0
20 0.5 valid 400 | fft frac p<.01 0.013 <.001 0.0025 min 1.0e-04 | direct masked <.01 0.013 <.001 0.0025 | max |dp| 0.024, valid null share min 1.00; n fft<.001 & direct>.01: 0
20 2 valid 400 | fft frac p<.01 0.005 <.001 0.0000 min 2.5e-03 | direct masked <.01 0.007 <.001 0.0000 | max |dp| 0.023, valid null share min 1.00; n fft<.001 & direct>.01: 0
90 0.02 valid 376 | fft frac p<.01 0.000 <.001 0.0000 min 2.9e-02 | direct masked <.01 0.000 <.001 0.0000 | max |dp| 0.488, valid null share min 0.49; n fft<.001 & direct>.01: 0
90 0.1 valid 400 | fft frac p<.01 0.003 <.001 0.0000 min 9.4e-03 | direct masked <.01 0.003 <.001 0.0000 | max |dp| 0.026, valid null share min 1.00; n fft<.001 & direct>.01: 0
90 0.5 valid 400 | fft frac p<.01 0.005 <.001 0.0025 min 5.0e-04 | direct masked <.01 0.005 <.001 0.0000 | max |dp| 0.026, valid null share min 1.00; n fft<.001 & direct>.01: 0
90 2 valid 400 | fft frac p<.01 0.010 <.001 0.0000 min 2.4e-03 | direct masked <.01 0.005 <.001 0.0000 | max |dp| 0.030, valid null share min 1.00; n fft<.001 & direct>.01: 0
380 0.02 valid 400 | fft frac p<.01 0.003 <.001 0.0000 min 6.8e-03 | direct masked <.01 0.003 <.001 0.0000 | max |dp| 0.020, valid null share min 1.00; n fft<.001 & direct>.01: 0
380 0.1 valid 400 | fft frac p<.01 0.007 <.001 0.0025 min 9.7e-04 | direct masked <.01 0.007 <.001 0.0000 | max |dp| 0.025, valid null share min 1.00; n fft<.001 & direct>.01: 0
380 0.5 valid 400 | fft frac p<.01 0.020 <.001 0.0025 min 3.9e-04 | direct masked <.01 0.020 <.001 0.0025 | max |dp| 0.024, valid null share min 1.00; n fft<.001 & direct>.01: 0
380 2 valid 400 | fft frac p<.01 0.005 <.001 0.0000
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sim2.py <<'E'
import sys; sys.path.insert(0,'
sys.modules['cv2']=type(sys)('cv2')
import numpy as np, freeview as fv, passes, population as pop
from scipy import stats
g=np.random.default_rng(0)
x,y=g.poisson(1.,(60,30)),g.poisson(1.3,(45,30))
print('MWU',np.abs(passes.mannwhitney_greater(x,y)-stats.mannwhitneyu(x,y,alternative='greater',method='asymptotic').pvalue).max())
x,y=g.poisson(1.,(60,30)),g.poisson(1.3,(60,30))
w=np.array([stats.wilcoxon(x[:,i],y[:,i],alternative='greater',method='approx').pvalue for i in range(30)])
print('Wilcoxon',np.abs(passes.wilcoxon_greater(x.astype(np.uint8),y.astype(np.uint8))-w).max())
# crossing
ts=np.arange(-375,376,25.); 
for t in (-30.,10,80,140): print('crossing',t,fv.crossing(ts,np.tanh((ts-t)/60),0.))
# self consistency vs symmetrised pearson
R=g.poisson(3,(200,5)).astype(np.uint8); p=np.c_[np.arange(100),np.arange(100,200)]
a=np.r_[R[p[:,0]],R[p[:,1]]]; b=np.r_[R[p[:,1]],R[p[:,0]]]
print('r',fv.self_consistency(R,p),[np.corrcoef(a[:,i],b[:,i])[0,1].round(6) for i in range(5)])
# sample_pairs brute
im=g.integers(0,4,150);x,y=g.uniform(-3,3,(2,150));x2,y2=g.uniform(-6,6,(2,150));tr=g.integers(0,30,150)
for w in('any','same','different'):
  q,n=fv.sample_pairs(g,im,x,y,within=1,other=(x2,y2),far=4,trial=tr,which=w)
  s={(i,j) for i in range(150) for j in range(i+1,150) if im[i]==im[j] and np.hypot(x[i]-x[j],y[i]-y[j])<=1 and np.hypot(x2[i]-x2[j],y2[i]-y2[j])>=4 and (w=='any' or (tr[i]==tr[j])==(w=='same'))}
  print(w,n,set(map(tuple,q))==s)
# match pairs rules
sx,sy,ex,ey=g.uniform(-3,3,(4,600));im=g.integers(0,2,600)
src,_=fv.sample_pairs(g,im,ex,ey,within=1,n=400)
a,m=fv.match_pairs(g,src,im,sx,sy,ex,ey)
print('match',len(a),max(np.hypot(sx[a]-sx[m],sy[a]-sy[m]).max(),0),np.hypot(ex[a]-ex[m],ey[a]-ey[m]).min(),np.hypot(ex[m[:,0]]-ex[m[:,1]],ey[m[:,0]]-ey[m[:,1]]).min(),(im[a]==im[m]).all(),'distinct match pairs',len(np.unique(np.sort(m,1),axis=0)))
o,n=fv.signflip({'a':g.normal(0,1,(3,50)),'b':g.normal(.5,1,(3,50))},g); print('signflip',o,fv.p_of(o,n,'greater'))
E
timeout 200 $TMPDIR/v/bin/python -I $TMPDIR/sim2.py 2>&1 | tail -30
```

```
MWU 0.0
Wilcoxon 0.0
crossing -30.0 (-30.13655043923327, 344.86344956076675)
crossing 10 (10.068086701434405, 364.9319132985656)
crossing 80 (80.13655043923328, 294.86344956076675)
crossing 140 (139.9319132985656, 235.0680867014344)
r [ 0.1256422   0.1690636  -0.10607708 -0.17602864 -0.01827001] [np.float64(0.125642), np.float64(0.169064), np.float64(-0.106077), np.float64(-0.176029), np.float64(-0.01827)]
any 154 True
same 3 True
different 151 True
match 337 0.9997931500448116 4.0002451200121065 1.0007515902788517 True distinct match pairs 333
signflip [0.19060359 0.2969205  0.29222116] [0.0623 0.0028 0.0026]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x; python3 $TMPDIR/nbdump.py Analysis/script_1b_face_specific_match_control.ipynb > $TMPDIR/o/1b; python3 $TMPDIR/nbdump.py Analysis/script_2b_self_consistency_match_control.ipynb > $TMPDIR/o/2b;  python3 $TMPDIR/nbdump.py Analysis/script_1a_face_specific.ipynb > $TMPDIR/o/1a; python3 $TMPDIR/nbdump.py "Summary/Fig 1g - Mean PSTH.ipynb" > $TMPDIR/o/1g; python3 $TMPDIR/nbdump.py "Summary/Fig 4a - RSC precision.ipynb" > $TMPDIR/o/4a;python3 $TMPDIR/nbdump.py "Summary/Fig 2b - Face selectivity.ipynb" > $TMPDIR/o/2bs; python3 $TMPDIR/nbdump.py "Summary/Fig 4c, x3 - Trial-level SC.ipynb" > $TMPDIR/o/4c
grep -n -i -E "sacc_sel|match|alternative|dva|deg" $TMPDIR/o/1b | head -70; echo ======2b; grep -n -i -E "thres|dist|match" $TMPDIR/o/2b | head -70
```

```
1:##### Analysis/script_1b_face_specific_match_control.ipynb
26:# saccade-matching
28:min_sep = 4  # for non-matched fixation
42:match_tests = (
59:output_dir = analysis_dir + 'face_specific_match_control'
89:analysis_name = 'face_specific_match_control'
112:save_results(group+'tests', str(match_tests))
138:# Find match for saccades
143:    sacc_sel = f['saccade_selection/fixation_indices'][()]  # shape (n, 2)
150:        if not k in {v[1] for v in match_tests}: continue
159:non_zeroth = fix_ords[sacc_sel[0]] != 0
172:byscond_bytest_match_sacc_df = {}
175:    matched_frac = []
183:    byscond_bytest_match_sacc_df[scond] = {}
184:    for test in match_tests:
185:        byscond_bytest_match_sacc_df[scond][test] = {}
186:        match_sacc_df = []
189:        match_cat = test[0][ofix].lower()  # category of matched fixation
190:        match_other_cat = test[0][1-ofix].lower()  # category of the other fixation in sacc
191:        assert f'Is {match_cat}' in cat_df.columns
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i -E "folder|dir_|roi|image" o/1a | head -60; echo ====2bs; tail -c 9000 o/2bs; echo ===4a; grep -n -E ">>|Selected|valid|csv" -A6 o/4a | head -60; echo ===4c; grep -n -E "Selected|valid" o/4c | head; echo ==1g; grep -n -i -E "percentile|norm|Selected|time" o/1g | head -30
```

```
17:import roi_utils
28:# ROI-based categorization
64:rois_dir = '../db/ROIs'
97:print('Using ROIs in', rois_dir)
98:rois_dir = Path(rois_dir).expanduser()
99:assert rois_dir.is_dir()
119:    im_root = f['stimulus/folder'][()].decode()  # scalar bytes -> str
123:# check ROIs are available
124:print('Using ROIs in')
125:bydir_rois_dir = {}
127:    rois_dir_ = rois_dir / im_dir.replace('/', '__')
128:    print(f'-\t{im_dir+":":<20}\t{rois_dir_}')
130:    # check for ROIs
131:    if rois_dir_.is_dir():
132:        # check for face ROIs
135:            if (rois_dir_ / n).is_dir() or (rois_dir_ / f'{n}.csv').is_file():
139:            bydir_rois_dir[im_dir] = rois_dir_
141:            print('\tNo face ROIs available for', im_dir)
144:        print('\tNo ROIs available for', im_dir)
146:assert len(bydir_rois_dir), f'No face ROIs available for any of the {len(set(im_dirs))} image dirs'
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; A=https://api.dandiarchive.org/api; curl -s -m 60 "$A/dandisets/000628/versions/0.240501.1912/" | python3 -c "
import json,sys; d=json.load(sys.stdin); print({k:d.get(k) for k in('name','description','license','relatedResource','assetsSummary')})"; curl -s -m 60 "$A/dandisets/000628/versions/" | python3 -c "
import json,sys; print([(v['version'],v['asset_count'],v['size']) for v in json.load(sys.stdin)['results']])"
python3 - <<'E'
import json,urllib.request,collections,re
u='https://api.dandiarchive.org/api/dandisets/000628/versions/0.240501.1912/assets/?page_size=1000';c=collections.Counter();s=collections.Counter();ses=set();ex=set()
while u:
    p=json.load(urllib.request.urlopen(u,timeout=60))
    for a in p['results']:
        k=re.search(r'(_image|_behavior)?\.(\w+)$',a['path']).groups();c[k]+=1;s[k]+=a['size'];ex.add(a['path'].split('.')[-1])
        ses.add(re.match(r'sub-\w+/sub-\w+_ses-\w+?T\d{6}',a['path'])[0])
    u=p['next']
print(c,s,len(ses),ex)
E
curl -s -m 60 "https://api.osf.io/v2/nodes/sde8m/files/osfstorage/" | python3 -c "
import json,sys; [print(f['attributes']['name'],f['attributes']['kind'],f['attributes']['size']) for f in json.load(sys.stdin)['data']]"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/01_51.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/01_21.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 262,280p o/1b; sed -n 318,400p o/1b; echo ===2b; sed -n 112,186p o/2b; echo ==1a; sed -n 100,150p o/1a; sed -n 205,220p o/1a; tar tzf code/c.tgz | grep ROIs/ | awk -F/ '{print $3"/"$4"/"$5}' | sort | uniq -c | sort -rn | head -12
```

```
--[17]
for scond, sacc_cat_df in byscond_sacc_cat_dfs.items():
    for test in match_tests:
        match_sacc_df = byscond_bytest_match_sacc_df[scond][test]
        ofix = ['previous', 'current'].index(test[1])
        match_cat = test[0][ofix].lower()  # category of matched fixation
        match_other_cat = test[0][1-ofix].lower()  # category of the other fixation in sacc

        for igroup, mdf in tqdm(match_sacc_df.groupby('Group')):
            df1 = sacc_cat_df[sacc_cat_df['Group']==igroup]

            src_ifixs = df1.loc[mdf.index][['Fix 1 index', 'Fix 2 index']].values  # (n, 2)
            match_ifixs = sacc_sel[:,mdf['Match saccade index'].values].T  # (n, 2)

            # zeroth fixations should not be included
            assert not (fix_ords[src_ifixs[:,0]] == 0).any()
            assert not (fix_ords[match_ifixs[:,0]] == 0).any()

            # matched fixations must be close
byscond_pvals = {}
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/x; python3 $TMPDIR/nbdump.py Analysis/script_2c_fix0_self_consistency.ipynb | grep -n -i -E "dot|error|exclude|fixation_|trial" | head -20; python3 $TMPDIR/nbdump.py Analysis/script_2e_rsc_precision.ipynb | grep -n -i -E "thres|decorr|min_sep|trial|time" | head -30; python3 $TMPDIR/nbdump.py "Summary/Fig 6b - Model fit.ipynb" | grep -A25 ">>" | head -60;  python3 $TMPDIR/nbdump.py "Summary/Fig 1g - Mean PSTH.ipynb" | grep -A14 "Selected"
```

```
94:                raise RuntimeError(f'{sess_name} has already been processed')
95:        except KeyError:
102:    fix_sel = f['fixation_selection/fixation_indices'][()]
103:fix_df = pd.read_hdf(proc_path, 'fixation_dataframe', 'r')
127:# Exclude trials showing fixation point unless all did
129:Rationale: If only a subset of trials showed fixation, it may be spuriously correlated with image identity, leading to self-consistency in the fixation-point responses, thus resulting in incorrect (early) latency. If all trials showed the fixation point, there would be no spurious correlation. (Self-consistency depends on differential responses to images.)
132:    trial_ids = f['intervals/trials/id'][()]
133:    trial_t0s = f['intervals/trials/start_time'][()]
134:    trial_t1s = f['intervals/trials/stop_time'][()]
140:trial_df = pd.DataFrame({
141:    'Trial': trial_ids,
142:    'Start time': trial_t0s * 1e3,
143:    'End time': trial_t1s * 1e3,
144:}).set_index('Trial')
146:fix_itrs = fix_df.index.get_level_values(fix_df.index.names.index('Trial'))
158:    tt0, tt1 = trial_df.loc[itr, ['Start time', 'End time']] + [-50, 50]
166:    # clip off trial header if any
172:    # exclude any trial containing fix on or off event(s)
176:        # validate integrity; exclude any suspicious trials
183:                    f'Cannot infer {name} time for trial {itr}! Found '
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 125,200p paper/*.txt | cut -c1-2200
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/01_37.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code; mkdir -p d; tar xzf c.tgz -C d --strip 1 --wildcards '*/db/per_unit_rf.csv.gz' '*/Postprocessing/RF/*.ipynb'  '*/Postprocessing/Latency/summary/*.gz' '*/Summary/unit_sel/fig5i.csv.gz'; $TMPDIR/v/bin/python -I - <<'E'
import pandas as pd
d=pd.read_csv('d/db/per_unit_rf.csv.gz'); print(d.head()); print(d.r.describe()); print(d.r.round(3).value_counts().head(5)); print([ (c,d[c].value_counts().head(8).to_dict()) for c in d.columns if d[c].dtype==object and d[c].nunique()<20])
E
python3 $TMPDIR/nbdump.py "d/Postprocessing/RF/Impute RF fit.ipynb" | grep -n -i -E "default|'r'|radius|sigma|2\.355|diam|sqrt" | head -30
python3 $TMPDIR/nbdump.py "d/Postprocessing/RF/Summarize RF fit.ipynb" | grep -n -i -E "'r'|radius|sigma|2\.355|diam|sqrt|astd|bstd" | head -30
sed -n 28,64p $TMPDIR/o/1a; sed -n 228,300p $TMPDIR/o/1a; cat x/lib/roi_utils.py | head -120
```

```
Session Name     x    y     r   Source
0  Pa191024_1    1 -1.75  1.0  1.50     Unit
1  Pa191024_1   1a -1.75 -3.0  1.75     Unit
2  Pa191024_1   1b -1.00  1.0  2.00     Unit
3  Pa191024_1   1c -1.25 -3.5  2.50     Unit
4  Pa191024_1    2  0.25 -0.5  1.25  Channel
count    66745.000000
mean         2.271880
std          0.705247
min          0.000000
25%          2.000000
50%          2.000000
75%          2.750000
max          6.500000
Name: r, dtype: float64
r
2.00    19348
3.00     6414
2.25     5677
1.75     4530
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "s\.d\.|FWHM|full width|diameter" paper/*.txt | grep -i -E "RF|gauss" | cut -c1-900 | tail -8; grep -n -i "Extended Data Fig. 2\|zeroth and nonzeroth" paper/*.txt | cut -c1-900 | tail -5; sed -n 200,232p paper/*.txt | cut -c1-1500; cd $TMPDIR; sed -n 125,200p <(python3 nbdump.py code/x/Analysis/script_2c_fix0_self_consistency.ipynb)
```

Result: not kept, because it reads the paper's text.

**Agent**

**Scope.** I read both executed notebooks, the three helper modules, the claims file and the paper. I ran the statistical helpers on synthetic data, read the paper's code at the pinned commit, and queried the DANDI and OSF APIs. I did not re-run the notebook or download the dataset.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| code-db-link | reproduced | All 679 sessions and 66,745 of 66,745 units match. The stability rule returns exactly `db/units.csv.gz`. 94.8 to 98.8% of the code's selective units are selected here (needs 90%). |
| dataset-scale | reproduced | 679 sessions, 883.4 h, 13 subjects, and 4,564,834 fixations overlapping a presentation. The post-selection count, 3.72 M, is outside tolerance, but the criterion accepts either. |
| areas-per-monkey | partially_reproduced | V1, V2, V4 and PIT match exactly. CIT has 9 monkeys (paper 8) and AIT has 8 (paper 7), with zero tolerance. |
| presentation-design | reproduced | 418 sessions at 1.5 s (410 ± 41) and 487 at 16 x 16 dva (487). |
| fig1cde-eye-movements | reproduced | 275.8 ± 48.5 ms, 49.7 ± 4.7 ms and 5.42 ± 0.93 dva, all within tolerance. |
| fig1g-fr-follows-presentation | partially_reproduced | The mean rises in all six areas, but CIs separate only in V2 and PIT, plus CIT in 2 of 5 seeds. V1, V4 and AIT fail, and V1 does not return to baseline. |
| fig2b-face-neurons | partially_reproduced | Main reading: 7,584 neurons (limit 6,943) fails, 2,901 face neurons passes, and 38.25% sits on the lower limit. All three pass only when restricted to the code's 127 sessions with the `half` reading (6,268; 2,655; 42.4%). |
| fig2b-fsi-correlated | reproduced | r = 0.626 to 0.645 with P < 1e-4 under the criterion's two readings. It fails under the Methods' nonface rule (r = 0.51; problem 1). |
| fig2b-few-fsi-differ | partially_reproduced | Counts miss under every reading (64 to 164 against 39; 193 to 506 against 108). Both fractions are below 5% only under `half` (2.1 to 3.0%); `1sd` gives 5.4% of all neurons. |
| fig2e-face-responses-follow-fixation | reproduced | Nonface-to-face is higher after onset in M1 to M3, with significant bins before 0 ms in all three (M3 from -95 ms), under every reading and seed. |
| fig2e-face-adaptation | reproduced | The 0 to 200 ms median is lower for face-to-face in all monkeys, with significant bins from about 85 ms. M1 is marginal (0.524 against 0.540) and reverses under the Methods' nonface rule (0.543 against 0.540). |
| ed1-large-saccades | reproduced | Significant bins lie before 0 ms in all three monkeys (M3 from -65 ms; only -5 ms under the Methods' nonface rule). |
| fig3b-visually-selective | reproduced | 63,735 units, 26,448 selective, 41.5%. All latency and stability readings are within tolerance. |
| fig3c-gaze-specific | reproduced | 96.3% higher and 62.7% significant with the test the criterion names. The equal-split variant gives 75.5%, so the second figure depends on the code's pair allocation. |
| fig3e-example-neuron | reproduced | With all pairs, 0.556, 0.288, 0.593 and 0.338 are all within tolerance. |
| fig3h-gaze-specific-dynamics | reproduced | Every area has significant bins in both directions, under both tests, both time grids and all seeds. |
| ed2a-within-between | reproduced | Holds for both pair types when pooled. Per area, between-presentation PIT (n = 173) shows none. |
| ed2bc-zeroth-vs-nonzeroth | partially_reproduced | Return r = 0.293 and median difference +0.029 pass. Same-image r = 0.256 (0.35 ± 0.035) and difference 0.063 to 0.068 (0.08 ± 0.008) fail. Return P = 8e-11 misses 1e-156, and the return mean difference is negative (-0.017). |
| fig4a-spatial-precision | partially_reproduced | Holds to 0.25 dva in V2, V4 and AIT, but only to 0.5 dva in V1, PIT and CIT, under all seeds. |
| fig4c-no-integration | partially_reproduced | The ordering holds in 23 to 29 of 30 bins, never all, so (a) fails strictly in every area. CIs separate in 0 to 12 of 30 bins, so (b) fails. Return minus distant is positive in every monkey. |
| fig5ab-latency | partially_reproduced | Under the code's input rule, V1, AIT and PIT pass and latency increases to AIT. The V2 negative latency is -9.4 ms (interval -41 to -23), from 5 neurons. |
| fig5c-fixation-faster-than-image | partially_reproduced | The difference (23.3 ms) and both P values pass. The count (1,864 against 787) and r (0.339 against 0.27 ± 0.027) fail. |
| fig5f-no-individual-face-prediction | reproduced | Under reading (b), unmatched exceeds chance before onset in M1 to M3, and matched does so only after onset. Chance is 0.01, as in the criterion. The code's alignment breaks this in M1. |
| fig5hi-no-individual-feature-prediction | not_reproduced | With FDR per bin and area (the code's family), 24 of 19,158 neurons (0.13%) are significant before onset, and the criterion fails on any. The all-bins family gives 385; the per-bin family gives 0. |
| fig6b-models-predict-free-viewing | blocked (too_large) | Not run. A reduced test looks feasible (problem 3). |
| fig6d-example-rf | blocked (too_large) | Needs a dense 2 x 2 dva patch grid. |
| fig6f-rf-follows-saccade | blocked (too_large) | Needs the RF grid for each time bin and anchor. |
| fig7d-no-expansion-limited-prediction | blocked (too_large) | Same reason, plus match-saccade models. |
| ed9b-well-fit-prediction | blocked (too_large) | Depends on fig6b and fig7d. |

**Blocked claims, checked at the source.**
- **DANDI:** the version holds 2,037 NWB files (679 raster, 679 image, 679 behaviour) and no images or model features.
- **OSF sde8m:** lists `Stimuli.z01` (4.29 GB), `Stimuli.zip` (1.82 GB) and `ttl_events.zip` (90 MB), so the inputs are public and compute is the only limit.

## B. Problems

1. **[affects a conclusion] The Methods' nonface rule is only a side variant (cells 42 to 57; claims file, fig2b-face-neurons).** The Methods say "we considered only nonface fixations on images containing faces". The criterion cites that section but uses "images from folders with face ROIs", which is the code's rule, and does not flag the conflict. This looks like a misreading in the claims file. Under the Methods' rule:
   - Face neurons fall to 2,009 (26.5%).
   - FSI r falls to 0.512.
   - 8.0% of face neurons differ in FSI.
   - M1 adaptation reverses.

2. **[affects a conclusion] Fixation-dot trials are kept for image-onset latency (cell 40).** The notebook says the dataset does not mark them. That is true of the NWB files, but `script_2c` excludes them using event files, and the claims file's header says the TTL events are on OSF. The code keeps 2,400 image-onset estimates against 5,593 here (strict rule), so this may explain part of the failed count and r.

3. **[affects a conclusion] fig6b was blocked without a reduced attempt (cells 60 to 62).** The notebook's own output gives 0.4 h for a median session, against a 5 h limit and about 50 min used by the main passes. One session per area is about 2.4 h of matrix products. That would not meet the full criterion, but it would test whether fits are above zero and similar for zeroth and nonzeroth fixations.

4. **[affects a conclusion] The fig5hi result depends on the FDR family (cell 59).** The paper says only "per analysis". The hits come from five V2 or V4 sessions, mostly in bins from -375 to -175 ms, not just before onset. Neurons in a session share the same matched pairs, so these are not 24 independent findings. The violation is small.

5. **[affects a conclusion] The extra monkeys in areas-per-monkey come from the counting rule (cell 15).** The code's summaries drop AIT/Ot and CIT/Re as rare, which gives the paper's 8 and 7. The notebook's version of the rule also drops CIT/Ve, giving 7 for CIT. The criterion counts all units, so the mismatch stands, but it does not indicate different data.

6. **[does not affect a conclusion] The blocked text contradicts its own output (cell 62 against cell 61).** The text says about 300 h and 20 h; the output says 145 h and 10 h.

7. **[does not affect a conclusion] Undefined null draws are miscounted (`perm_two_conditions_p`).** Undefined draws count as non-exceedances but stay in the denominator, while the paper's code masks them. In my simulations this could halve P for very sparse units (as few as 48% of draws valid). It created no false positives at P < 0.001. The notebook's own check (cell 9) used 1,500 pairs and 12 units, so it could not reveal this.

8. **[does not affect a conclusion] fig1g windows are wider than stated (cell 21).** Bins are 200 ms wide and selected by centre, so "before" reaches +50 ms and "during" covers 0 to 1,600 ms. The failures in V1, V4 and AIT come mainly from spread between monkeys.

9. **[does not affect a conclusion] The fig4c drop is not the one the criterion asks for (cell 37).** The notebook prints peak to last bin; the criterion asks for first to last. The 0 ms bin precedes the response, so the figure shows a rise by that measure. The criterion's first bin is a poor choice.

10. **[does not affect a conclusion] The fig5f alignment departs from the code (cells 56 and 57).** Match responses are aligned to the second fixation. I confirmed that `script_1b` indexes the first. The notebook's choice fits the paper's description, is disclosed, and is shown both ways.

11. **[does not affect a conclusion] The 4-dva match rule is not in the code (cell 58).** I confirmed that `script_2b` never checks it. The paper states it, so applying it is right, and it is disclosed.

**Helpers that passed synthetic checks.** `mannwhitney_greater` and `wilcoxon_greater` equal SciPy. `self_consistency` equals the symmetrised Pearson r. `sample_pairs` matches brute force, `match_pairs` obeys its distance rules, and `crossing` recovers known latencies. I found no invented values. Model train/test leakage does not arise, because no model was fitted.

## C. What I could not check

- **NWB contents.** I relied on printed outputs for unit counts, lags and rates. Array regions and tracker lags come only from the code's tables, so the files cannot confirm them.
- **Effect of the fixation-dot trials.** Needed: cell 41 repeated with those trials removed using the OSF events.
- **Whether the 24 fig5hi neurons are robust.** Needed: their P values, valid-null share, number of distinct match pairs, and results under full-data seeds and the code's 10-ms grid.
- **Why 31 more sessions have valid FSI than the code analysed.** Needed: those sessions' image sets, and the counts for the 127-session subset under latency a.
- **ed2bc same-image mismatch.** Needed: r and differences restricted to the code's own selected units.
- **Model claims.** Needed: fig6b fits for at least one session per area.
- **fig6d conventional RFs.** Needed: a statement of whether any session in the dandiset is a flashed-stimulus mapping session. The notebook does not say.

## End of run

31 turns, 3 minutes, $2.23 at API prices, result: success.
