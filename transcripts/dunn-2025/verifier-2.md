# dunn-2025 · verifier-2 · run 52334809601

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; cat round-1-report.md; cat README.md; ls *.y*ml *.json *.md
```

```
.:
total 564
drwxr-xr-x 6 runner runner    4096 Dec 28 16:52 .
drwxr-xr-x 8 runner runner    4096 Dec 28 16:52 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 16:19 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 16:19 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 28 16:52 .claude
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.development
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.local
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.production
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.test
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .env.test.local
drwx------ 2 runner runner    4096 Dec 28 16:52 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 16:19 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 16:19 .github
-rw-r--r-- 1 runner runner       0 Dec 28 16:52 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 16:19 .idea
[... 207 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "dunn-2025-02.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: dunn-2025-02
3	datasets:
4	- archive: dandi
5	  id: '001623'
6	  version: 0.251015.0312
7	  doi: 10.48324/dandi.001623/0.251015.0312
8	  relation: primary
9	paper: doi:10.1016/j.cub.2025.10.018
10	date: 2026-12-28
11	entry: dunn-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 988 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; python3 - <<'E'
import json,os
nb=json.load(open('reproduce_dunn_2025.ipynb'))
out=open(os.environ.get('TMPDIR','/tmp/claude')+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n===== [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        out.write('--- OUT\n'+t+'\n')
print(out.name)
E
wc $TMPDIR/nb.txt
```

```
total 6500
drwxr-xr-x 2 runner runner    4096 Dec 28 16:52 .
drwxr-xr-x 6 runner runner    4096 Dec 28 16:52 ..
-rw-r--r-- 1 runner runner 6558779 Dec 28 16:52 10.1016-j.cub.2025.10.018.supp-mmc2.pdf
-rw-r--r-- 1 runner runner   83103 Dec 28 16:52 10.1016-j.cub.2025.10.018.txt
/tmp/claude-1001/nb.txt
  2885  33917 223704 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "dunn-2025.yaml",
 "allow_large": true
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
[... 1006 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	===== [0] markdown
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
[... 2866 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "dunn.py",
 "allow_large": true
}
```

```
1	"""Analysis helpers for the reproduction of Dunn et al. (2025), doi:10.1016/j.cub.2025.10.018.
2	
3	"Code" below is github.com/focolab/2025-dunn-et-al-curr-biol at COMMIT; "Methods" is the STAR
4	Methods of the paper. Recordings are read by zenodo_recs.py. Times are in volumes (frames) unless a
5	name ends in _s. Command state codes (stored per recording): 1 low (FWD), 2 rise and 3 high (REV),
6	4 fall1 (ventral TURN), 5 fall2 (dorsal TURN).
7	"""
8	import ast
9	import json
10	
11	import numpy as np
12	import requests
13	import scipy.signal
14	import scipy.stats
15	from scipy.ndimage import gaussian_filter1d
16	from scipy.optimize import minimize
17	
18	COMMIT = "98016334b89ef087bdf39de938dad52a2cc8a47a"
19	CODE = "https://raw.githubusercontent.com/focolab/2025-dunn-et-al-curr-biol/" + COMMIT + "/20250915_paper_submission/"
20	GLOBALS = CODE + "shared_globals_and_stylization_paper_20250915.py"
[... 619 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "dandi_link.py"
}
```

```
1	"""Pixels of DANDI:001623 at the neuron positions stored with the Zenodo recordings of Dunn et al. (2025).
2	
3	Each DANDI file holds a CalciumImageSeries (time, x, y, z) and no traces. `pixel_check` streams the
4	images around a neuron at a few time points and correlates their brightness with the dF/F the
5	authors deposited for that neuron, reading the z axis as labelled (planes) and as time.
6	"""
7	import time
8	
9	import h5py
10	import numpy as np
11	import remfile
12	import requests
13	
14	import zenodo_recs
15	
16	DANDISET, VERSION = "001623", "0.251015.0312"
17	API = "https://api.dandiarchive.org/api"
18	
19	
20	def assets():
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import json,re,sys,yaml,collections
nb=json.load(open('reproduce_dunn_2025.ipynb'))
tags={}
for i,c in enumerate(nb['cells']):
    for t in c['metadata'].get('tags',[]): tags.setdefault(t,[]).append(i)
a=yaml.safe_load(open('dunn-2025-02.yaml')); c=yaml.safe_load(open('dunn-2025.yaml'))
print(tags)
print(len(c['claims']),len(a['outcomes']),collections.Counter(o['outcome'] for o in a['outcomes']),[x['id'] for x in c['claims'] if x['id'] not in {o['claim'] for o in a['outcomes']}])
for i,f in enumerate(a['findings'],1): print(i,f.get('severity'),f['kind'],f['output'],tags.get(f['output']),f.get('versions'),f.get('fixed_in'))
for o in a['outcomes']: print(o['claim'],o['outcome'],o.get('assumed'),tags.get(o.get('output')))
# conclusions vs notes
for o in a['outcomes']:
    t=tags.get(o.get('output'))
    if not t: continue
    for i in range(t[0],len(nb['cells'])):
        s=''.join(nb['cells'][i]['source'])
        if s.startswith('**Result'):
            b=s.split('** ',1)[1].strip(); n=' '.join(o['notes'].split())
            if not n.startswith(' '.join(b.split())): print('DIFF',o['claim'],i)
            else: print('same+',o['claim'],n[len(' '.join(b.split())):])
            break
E
python3 $TMPDIR/t.py
grep -n -i -E "round|1 ?s\b.*state|rise|167|ramp|exponential|scaled to|minimum|at least|trials|Bad|exclu" paper/*.txt | cut -c1-900 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, dunn as d
a0=np.array([1,1,1,-1,-1,-.5,-.5]); rng=np.random.default_rng(0)
t=np.arange(-40,0,1/1.04)
for name in("table 1215","criterion","table 0131"):
    c=d.FITS[name]
    print(name,[ (w,round(float(d.sine_fit(t,np.outer(np.sin(w*t+2),a0*.8),a0,c['w'],c['amp'])[0]),4)) for w in (.1,.13,.16,.2,.23,.26)])
    bad=[0,0]
    for i in range(80):
        w,p=rng.uniform(.1,.26),rng.uniform(0,6.28)
        y=np.outer(np.sin(w*t+p),a0*.8)+rng.normal(0,.5,(len(t),7))
        cost=lambda r:((y-np.outer(np.sin(r[0]*t+r[1]),r[2]))**2).sum()
        A,B=[cost(d.sine_fit(t,y,a0,c['w'],c['amp'],s)) for s in(False,True)]
        bad[0]+=A>1.05*B; bad[1]+=B>1.05*A
    print(' default >5% worse than best start:',bad[0],'of 80; reverse',bad[1])
# mechanical correlation of plateau-type fits: noise-only traces of varied length
from scipy.optimize import curve_fit
import scipy.stats as st
f=lambda t,a,tau,c:a*np.exp(-t/tau)+c
T=rng.gamma(4,8,400)+10; out=[]
for L in T:
    n=int(L); x=np.arange(n)*1.; y=np.convolve(rng.normal(size=n+20),np.ones(8)/8,'same')[10:10+n]; y=d.minmax(y); fs=[]
    for s in(1,-1):
        try: fs.append(curve_fit(f,x,y,p0=(s,n/3,.5),bounds=((-50,1e-3*n,-50),(50,100*n,50)))[0])
        except RuntimeError: pass
    if fs:
        p=min(fs,key=lambda p:((f(x,*p)-y)**2).sum()); out.append((p[1],n))
o=np.array(out); m=o[:,0]<o[:,1]
print('noise plateau: all r %.2f'%st.pearsonr(*o.T)[0],'tau<T r %.2f'%st.pearsonr(*o[m].T)[0],'n',len(o),m.sum(),'spearman %.2f'%st.spearmanr(*o.T)[0], 'at bound',np.mean(o[:,0]/o[:,1]>99))
E
python3 $TMPDIR/s.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/s.py", line 2, in <module>
    import numpy as np, dunn as d
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  pip install -q --target $TMPDIR/pk numpy scipy requests 2>&1 | tail -3; PYTHONPATH=$TMPDIR/pk python3 $TMPDIR/s.py
```

**Agent calls Bash**

```bash
cd paper; f=*.txt; sed -n '83p;153p;183p' $f; grep -n -i -E "threshold|loading|linear predictive|SVM|state transition" $f | cut -c1-1800 | tail -22; sed -n '520,900p' $f
```

```
table 1215 [(0.1, 0.1), (0.13, 0.1352), (0.16, 0.16), (0.2, 0.1913), (0.23, 0.1429), (0.26, 0.1253)]
 default >5% worse than best start: 42 of 80; reverse 0
criterion [(0.1, 0.1), (0.13, 0.1474), (0.16, 0.2058), (0.2, 0.2276), (0.23, 0.2724), (0.26, 0.1044)]
 default >5% worse than best start: 36 of 80; reverse 0
table 0131 [(0.1, 0.1), (0.13, 0.13), (0.16, 0.16), (0.2, 0.2), (0.23, 0.23), (0.26, 0.26)]
 default >5% worse than best start: 18 of 80; reverse 0
noise plateau: all r 0.19 tau<T r 0.23 n 400 233 spearman 0.10 at bound 0.255
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4026a701-3855-45f5-9b21-572c963c4c73/tool-results/bh10clv4u.txt

Preview (first 2KB):
We fit an exponential to the command state projection during REV ( Figure 5K , Figure S6B ) and found that the time constant of command state projection ramping is correlated with reversal duration, the timescale over which the memory must be maintained, suggesting that the command complex may function as a reliable time reference. The decay in activity of positive loading neurons such as the mechanosensory neuron OLQ, the oxygen sensing neuron URX, the interneuron AIB or the ramping of neurons with negative loading such as RME, could potentially function as behavioral timers in conjunction with other sensory or motor roles previously proposed ( Figure S6B ). 38 , 39 , 40 Command state complex neurons OLQV and RME, and URX, individually show high accuracy for predicting immediate reversal terminations, i.e. immediate TURN initiations ( Figure 5I ), suggesting they may play a role in integration of dynamics exhibited by the two complexes. Notably, AVA, the command state complex neuron that signals body motor neurons to execute sinusoidal reversal crawling motor patterns, was not strongly predictive of the reversal termination, substantiating its role as a command state output gate rather than a lone driver of the decision to initiate reversals. 22
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd paper; f=10.1016-j.cub.2025.10.018.txt; sed -n '187,197p' $f | cut -c1-3500; echo ------; sed -n '520,640p' $f | cut -c1-600
```

```
We implemented a model with two connected half-center oscillators (HCOs). 42 Each HCO is composed of two Morris-Lecar neurons with graded conductances. 41 Each Morris-Lecar neuron consists of two voltage dependent conductances, a leak current, and an inhibitory synaptic current, using parameter names as described in 42 : C d t d V 1 = I e x t - g L V 1 - V L + g C a M ∞ 1 V 1 - V C a + g K N 1 V 1 - V K + g s y n S ∞ 1 V 1 - V s y n d N 1 d t = λ N 1 N ∞ 1 - N 1 N ∞ 1 V 1 = 1 + t a n h ⁡ V 1 - V 3 V 4 M ∞ 1 V 1 = 1 + t a n h ⁡ V 1 - V 1 V 2 λ N 1 V 1 = ϕ N c o s h ⁡ V 1 - V 3 2 V 4 S ∞ 1 V 2 = 1 2 1 + t a n h ⁡ V 2 - V thresh V stope We define two HCOs, one to model the dynamics seen in the command state projection, and one for the headswing projection. We simulated this system using a 5th-order Runge-Kutta solver or, for expediency, the Euler method, which did not affect the qualitative results. In this study, we extend this model by adding a noise process and interaction term to the external applied current to one unit in the slow HCO: I ext = I HCO + O U + κ V 1 fast - V 2 fast

Where I(HCO) is external applied voltage, OU is an Ornstein–Uhlenbeck random process, and V1 and V2 are the voltages of the two units in the fast HCO. Together these equations produce a distribution of spontaneous state durations, which exhibit nesting at k>0. For all model parameters, please see accompanying code.

## Table of statistical comparisons

See Table S2 for details of statistical comparisons made in this study.

## Supplementary Material

Worms make directed turns in a virtual olfactory environment (A) Schematic of closed-loop optogenetic stimulation of the chemoattractant sensory neuron AWA with respect to instantaneous head curvature during forward crawling. [Inset] stereotypical motor command state sequence during foraging. (B) Angle of post-reversal turn following closed-loop stimulation, colored by whether stimulation was triggered by dorsal or ventral head bending during
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.1016-j.cub.2025.10.018.txt; grep -n -E "^## |Evaluating" $f | tail -20; sed -n '165,175p' $f | cut -c1-2500; echo -----; sed -n '640,1000p' $f | cut -c1-200 | paste -sd'|' | cut -c1-9000
```

```
155:## QUANTIFICATION AND STATISTICAL ANALYSIS
157:## Linear predictive modeling framework
161:## Region of interest (ROI) detection and time series extraction from volumetric Ca2+ imaging data
165:## Neural time series derivatives and embeddings
169:## Correlation to linear projection analysis
173:## Evaluating the effect of neuron stimulation on global state transition
177:## Proj(command) ramping and phase analysis
181:## Sinusoid fitting
185:## Dynamical model of nested oscillators
191:## Table of statistical comparisons
195:## Supplementary Material
199:## Worms make directed turns in a virtual olfactory environment
205:## Discovery of a distributed neural complex encoding fictive head swings
211:## Decoding deferred, sensory-driven action in immobilized worms
217:## Internalized headswing oscillation phase is reset at REV onset
223:## Headswing complex neurons terminate the REV command state
229:## Dynamical systems model of interacting nested oscillators reproduces neural complex activity traces and nesting phenomenon
345:## Highlights:
355:## ACKNOWLEDGMENTS
367:## REFERENCES
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.1016-j.cub.2025.10.018.txt; sed -n '221p' $f | cut -c900-3500; grep -n -o -i -E ".{200}(correlation magnitude|spontaneous|frame rate).{250}" $f | head -12
```

```
imulating various DOR/VEN neurons (SMDV/SMDD/RIV or nrV/nrD subcompartments of RIA) on time after stimulation until REV termination. Inset: expansion of timescale immediately after stimulation. (I) Balanced accuracy of decoding REV termination after activation of RIA nrV or nrD subcompartments, based on neuron features at the time of stimulation correlates with proj(command state) loading (Avg N=45 (halt), 40 (cont.), 23 neurons, r=0.517, p=0.0113). URX, OLQV, and RMEV, which have moderate correlations to both command state and headswing projections ( Figure 2D and 2F ), are highlighted for high predictive performance. See also Figure S6B . (J) Balanced accuracy of decoding successful REV termination, by fitting a decoder on activity prior to stimulation. Same data as (I). (K) The rise constant of the REV command state correlates with the reversal duration (N=167, worms=25, r=0.62, p<0.0001). (L) Average evoked SMDV activity on trials where stimulation was immediately followed by dorsal (purple) or ventral (blue) TURN. Phase-timed stimulation had no effect on biasing future turn identity (see Supplementary Information). Shaded bands indicate 95% CI. Note that given future D/V turn identity, SMDV activity has already diverged prior to stimulation. Following stimulation, SMDV shows prolonged and sustained depolarization for ventral but not dorsal TURNs, where depolarization is confined to light-on period (M) Balanced accuracy of decoding TURN direction from various headswing complex neurons, or the headswing projection, following activation of RIA nrV or RIA nrD, by fitting a classifier on neural activity leading up to stimulation. See also Figure S3 and Table S2 .
89:imonious computational model that could recapitulate the observed period nesting phenomenon and also capture qualitative features of the observed time series of the neural complexes. The emergence of spontaneous, robust oscillations, without the need for fine tuning, from two cross-inhibiting neurons or 
[... 7 more lines not kept]
```

**Agent**

**Round 2 verifier report, dunn-2025-02**

Counts from the claims file and the attempt record: 30 claims and 30 outcomes. There are 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. The Summary and README tables match the record. Cell numbers are those of the current notebook. I did not re-run the notebook. I did run `sine_fit` on synthetic data.

## 1. Outcomes

**I agree with 29 of 30.**

| Claim | View | Reason |
|---|---|---|
| fig2f-headswing-complex | **Disagree: not_reproduced** | The criterion has no partial branch. Its only expected quantity, 6 ± 1 classes, fails with 3 in every reading (cell 37). The record applies partial branches strictly for fig4jk, but not here. |
| fig3ef-awa-shifts-rev-timing | Agree, partially reproduced (I withdraw my round-1 "reproduced") | The one passing D (0.317) has 252 trials, outside the expected 213 ± 21.3 (cell 52). This criterion has no partial branch either, so the record should say the outcome is a judgement. |
| fig5cg-stimulation-terminates-rev | Agree, reproduced by the letter, weak | All four D values and p-values pass with the code's list and timing (cell 97). The criterion's reading without the list fails. |
| fig5i-termination-loading | Agree, reproduced on assumptions | r 0.508, p 0.002 (cell 109). See below. |
| fig4bc-fwd-rev-amplitude-frequency | Agree, partially reproduced | One correlation passes per reading (cell 79). |
| fig4d, fig4jk, fig6c | Agree, not reproduced | All three now match my round-1 outcomes (cells 82, 89, 121). |
| fig1b-directed-turns | Agree, blocked | No freely crawling recordings are deposited. |
| The other 21 | Agree | The printed outputs meet, or fail, the criteria as stated. |

**Assumptions (`assumed: true`)**
- **fig5l (manual turn labels):** stated and reasonable, because the stored FC121 directions are unusable (cell 10).
  - The conclusion gives p 0.020 for listed RIA stimulations with stored states. It omits p 0.028 for every RIA stimulation in a REV (cell 104).
- **fig5i (size of the standardized loading):** stated and well supported. It equals the deposited loadings (r 1.00, AVA 0.159 in both).
- **fig5i (at least 20 trials):** stated, but weaker.
  - It gives 34 classes against the expected 23 ± 2.3, and the record does not say this quantity misses.
  - A 40-trial minimum satisfies both quantities (24 classes, r 0.558).
  - The paper's own neurons give 0.60, above tolerance, which is stated.

**Claims file against the paper**
- **fig5k:** the file quotes only the Results. The Figure 5K legend says "The **rise constant** of the REV command state correlates with the reversal duration". This supports fitting from REV onset, and neither the file nor the notebook mentions it.
- **fig2f:** the criterion fixes "correlation magnitude" as |mean r| without marking it as a choice. The mean of |r| is also plausible.
- **Headswing projection:** the Methods also allow filtering neurons by normalized covariance to SMDV (0.3 to 0.5) "in some cases". The file does not list this as a reading. It resembles the third projection that was not run for Figure 5M.
- I found no other misreading.

## 2. Sentences checked

Every number I checked in the conclusions and notes matches the outputs, apart from the points below. The notes repeat the conclusions word for word, some with an added seed sentence.

**Not supported, or overstated**
1. **Cell 119 and the fig5k notes:** "Fits to the plateau alone, where the projection ramps or decays slowly".
   - Median tau is 3.7 s and 3.2 s from the high state, and 4.6 s for dF/F from 5 s later (cell 118). Those are as fast as the onset fits. Only one of the four variants is slow (555.9 s).
   - Tau exceeds the REV's duration in 14 to 61% of these fits, and sits at a bound that scales with duration in 5 to 19%. The text gives this caution only for the growing exponential.
   - "The paper may have fitted the slow part" also runs against the legend's "rise constant".
2. **fig5k response:** "none singles out the 167". Cell 118 prints 180 REVs over 30 s, inside the claims file's 167 ± 16.7. No correlation is printed for that subset.
3. **Cell 59 and the fig3h notes:** "The null log-likelihood … equals the paper's, so the trials and turns are the same". That value depends only on the counts (36 dorsal of 132), so it does not show that the trials are the same.
   - The text also omits a close match. The box-smoothed, integrated Methods projection gives log-likelihood -74.55 and p 0.018, both equal to the paper's, with beta -1.013 against -0.724 (cell 58).
4. **Cell 53 and the fig3ef notes:** "The shift is present". This is shown for curated trials. With all trials and every onset against the AWA control, D is 0.062 (p 0.055), with 0.15 against 0.16 within 5 s (cell 52). The conclusion does not say so.
5. **Cell 99 and the fig5cg notes:** SMDD and nrV differ "without more early ends". For nrV there are half as many early ends, 0.10 against 0.21 (cell 98). That is the opposite of the claim and should be stated.
6. **Cell 87 and the fig4fgh notes:** the rotation test "cannot show that phase is kept". This holds for its p-value. But the paper's r of 0.52 exceeds the random-pairing 95th percentile of 0.48 at n 57 (cell 86). Finding 9 gives both numbers without drawing this out.
7. **Link deviation:** "Pixels were compared at 40 samples per neuron, two neurons in four recordings and one neuron in each of the 95". The code uses fewer time points for the 95-recording check (cell 1: `n_times` 12, or 4 for half-brain). With the chunk size implied by cell 8, that is about 24 samples, or 8 time points for half-brain files.
8. **Cell 67 and the fig3j notes:** "all within tolerance" includes set 5 minus set 2, which has no tolerance.
9. **README:** "AVA is higher in reversal than in forward states" holds in 91 of 92 recordings (cell 4).

**Omissions**
- **Cell 116 (fig5m):** with halts labelled by timing, SMDV is at chance (0.49), while the headswing projection rises to 0.85 (cell 115).
- **Cell 64 (fig3i):** AVA is given as 0.004 (p 0.193). The four other seeds give 0.011 to 0.016, all p ≤ 0.010 (cell 63).
- **Cell 81 (fig4bc):** "Amplitude thus correlates in every setting" holds only with the trial filters. Without them the table settings give r 0.038 and 0.066 (cell 79).
- **Cell 83 (fig4d):** without smoothing, the unfiltered correlation is still significant (r 0.123, p 0.012; cell 82).
- **figs1 notes:** the 1279 turns are not compared with the paper's 945 ± 94.5, although the worm counts nearly match (85 against 84).

**My round-1 reasons** are stated faithfully, slightly condensed, with two gaps:
- B12 (undeclared detrending) is cited in the fig2h response, but its text appears nowhere.
- The second half of B13 (table settings asserted without showing how they were recovered) is not recorded, though it was fixed.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 frozen frequency | Resolved: 0% of fits stay at 0.18 (cell 76). A local-optimum problem remains, see below. |
| B2 standardized PCA | Resolved (cell 109) |
| B3 frame-rate rounding | Resolved (cell 97). Rounding and the 1 s rule are only tested together. |
| B4 mean of \|r\| | Resolved as a variant: 4 and 5 classes (cell 37). The outcome is still disputed. |
| B5 weak fig3ef reading | Resolved |
| B6 halts after REV end | Resolved, except the nrV wording |
| B7 fig5k readings | Partly resolved. Plateau fits were added but are described wrongly. |
| B8 +0.5 in the plotted histogram | Resolved (cell 121) |
| B9, B10, B11 | Resolved; stated in the conclusions |
| B12, B13 | Resolved in the analysis (cell 75 shows the recovered settings) |
| Section C checks | Fit agreement, empty curation columns, SMDD rounding, fig5i loadings, fig2f count and the 95-recording pixel check are all done. The projection scale behind the 0.05 prominence cannot be settled. |

**What remains that bears on a conclusion**
1. The fig2f outcome.
2. **Sine fits from the paper's start values often stop short of the best fit.**
   - In my noisy synthetic test (80 cases, one window length), their cost was over 5% above the best-start fit in 42 cases (table 1215), 36 (criterion) and 18 (table 0131).
   - Against the deposited fits, only 30% and 45% of the table 1215 frequencies agree within 1% (cell 77).
   - The Figure 4 outcomes therefore depend on the optimizer. The record says so for fig4bc and fig4d.
3. The fig5k plateau description, the missing legend wording and the untested subset of 180 REVs.
4. The fig5cg support for SMDD, nrV and nrD rests on the manual list. This is stated, apart from the nrV reversal.
5. The fig5i class count, 34 against 23 ± 2.3.

## 4. Critical findings

One finding is rated `critical`: **number 2** (`metadata_error`, z axis holds time). It names cell 8 (`finding-z-axis-holds-time`), which is the right cell.

**Shown by cell 8**
- Time points × 12 equal the Zenodo volumes in 27 of 27 half-brain files. The other 68 files match directly.
- The six files printed have 250 or 375 time points at 3.125 Hz, so 80 or 120 s against 960 or 1440 s.
- Median r is 0.998 with z read as time and 0.159 as labelled.

**Not fully shown**
- "Brightness at one neuron's position in each of the 27 follows the deposited dF/F" is too strong. The lowest r is 0.348, and reading z as time is better in only 25 of 27. The finding should give both numbers.
- The 0.159 rests on very few time points per file (about 8, by the code).
- The cell prints array shapes, not the file's own axis label.

**Rating:** I agree with `critical`. By the printed metadata the files look valid, and an analysis that takes them as given gets wrong planes and a time base 12 times too short. The case for `major` is that 80 to 120 s recordings look implausible beside the paper's 16 to 24 minutes, and the fix is a simple reshape once known.

The finding gives no `versions` or `fixed_in`, so there is nothing to check there.

## End of run

15 turns, 4 minutes, $2.51 at API prices, result: success.
