# boran-2019 · verifier-1 · run 52196190114

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; python3 -c "
import json,glob
for f in glob.glob('**/*.ipynb',recursive=True):
    n=json.load(open(f)); print(f,len(n['cells']))"
```

**Agent calls Bash**

```bash
for f in $(find . -maxdepth 3 -name '*claims*' -type f); do echo "== $f"; cat $f; done
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.github
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 01:04 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 28 02:07 ./.yarnrc
[... 19 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Read**

```json
{
 "file_path": "boran-2019.yaml",
 "allow_large": true
}
```

```
1	# Claims for Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science
2	# Advances 5, eaav3687, on dandiset 000574.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
4	# protocol pilot-10 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC6436923), in
7	# paper/10.1126-sciadv.aav3687.txt, with its Results, figure legends and Methods, and the
8	# supplement aav3687_SM.pdf (figs. S1 to S6, table S1 and table S2, the statistics checklist)
9	# extracted into the same file. Table S1 is garbled by the extraction; it was read by its column
10	# order (subject, diagnosis, age, hemisphere of the hippocampal electrode with maximal PLV,
11	# tissue SOZ or non-SOZ, scalp electrode with maximal PLV, PLV peak frequency, individual PLV
12	# band, maximal PLV, PLV workload dependent and its band, PLV maintenance against encoding,
13	# EEG workload dependent, iEEG workload dependent, then the median band limits), and the
14	# medians it prints (6.0 to 11.5 Hz, 7.8 to 10.0 Hz) were recomputed from the rows to confirm
15	# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
16	# The data descriptor for the deposit (Boran et al. 2020, Sci Data 7, 30,
17	# doi:10.1038/s41597-020-0364-3, paper/10.1038-s41597-020-0364-3.txt) was read for the
18	# description of the deposited data; it repeats the behavior and spike sorting numbers.
19	#
20	# Code read: the paper links no analysis code ("Additional data related to this paper may be
[... 1181 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "sternberg.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for dandiset 000574 (human MTL units, scalp EEG and iEEG, Sternberg task).
2	
3	Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science Advances 5,
4	eaav3687, doi:10.1126/sciadv.aav3687. Files are streamed from the archive at the pinned
5	version with remfile and h5py; nothing is written to disk.
6	
7	Each NWB file holds one session of 50 trials. Only the 8 s of each trial are stored (trial
8	start = fixation onset, probe onset at +6 s, trial end at +8 s), so all times here are made
9	relative to probe onset, as in the paper ("Times are relative to probe onset"). Trial periods
10	are from the paper (Methods, Task): fixation [-6, -5] s, encoding [-5, -3] s, maintenance
11	[-3, 0] s, probe at 0 s.
12	
13	Where the parameters come from:
14	
15	- Regions of units: the units' `electrodes` column points at macroelectrode rows of the
16	  electrodes table; the microwire bundle is named by that row's label without its contact
17	  number (AHL, PHR, ECL, AL...). The claims file (neurons-recorded criterion, as amended after
18	  the question of 2026-10-30) takes the region of a unit from the tip contact of its
19	  electrode, where the microwires protrude: (a) its anatomical label as updated after visual
20	  inspection of MRI, (b) its Brainnetome label. That contact 1 is the tip is established from
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
n=json.load(open(sys.argv[1]))
for i,c in enumerate(n['cells']):
    print(f"\n#### [{i}] {c['cell_type']}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        im='image/png' in o.get('data',{})
        print('--> '+t+(' [IMG]' if im else ''))
E
python3 $TMPDIR/d.py reproduce_boran_2019.ipynb > $TMPDIR/main.txt
python3 $TMPDIR/d.py reproduce_boran_2019_regions_b.ipynb > $TMPDIR/b.txt
python3 $TMPDIR/d.py reproduce_boran_2019_sfc.ipynb > $TMPDIR/s.txt
wc $TMPDIR/*.txt; echo $TMPDIR
```

```
615   4072  32274 /tmp/claude-1001/b.txt
  3006  25299 198333 /tmp/claude-1001/main.txt
   233   3474  21842 /tmp/claude-1001/s.txt
  3854  32845 252449 total
/tmp/claude-1001
```

**Agent calls Bash**

```bash
head -c 68000 $TMPDIR/main.txt
```

```
<persisted-output>
Output too large (66.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ad052635-2baf-4de1-a6dd-70476027e095/tool-results/b0f78b3x2.txt

Preview (first 2KB):
#### [0] markdown
# Reproducing Boran et al. (2019) from dandiset 000574

Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.

Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
dandiset (it predates it and points to the authors on request), so the most recent published
version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
more than once under `obj-` names; it matches the claims file's description no better.

Claims file: `claims/000574/10.1126-sciadv.aav3687.yaml`, written from the version of record
(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +68001 $TMPDIR/main.txt | head -c 66000
```

```
<persisted-output>
Output too large (64.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ad052635-2baf-4de1-a6dd-70476027e095/tool-results/b2jkmdlcu.txt

Preview (first 2KB):
  null_mean  null_95     P  P_499
hippocampus 446        37 8.2960      1.526      4.0 0.002  0.002
 entorhinal 456        27 5.9211      1.556      4.0 0.002  0.002
   amygdala 585        40 6.8376      1.546      4.0 0.002  0.002
   chi-square entorhinal against the other two: 1.16 (P = 0.28); Yates 0.94 (P = 0.33)


#### [31] markdown
### fig3-probe-onset-not-movement

> Peak firing of probe neurons was higher when aligned to probe onset than when aligned to the
> button press (5.47 +/- 4.97 Hz against 4.28 +/- 4.37 Hz), so their firing reflects the probe
> stimulus more than movement preparation.

Probe neurons of fig3e under each of its readings (the claim depends on it). Per neuron, the
maximum of the trial-averaged rate in 200 ms windows at 20 ms steps, correct trials, after
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +134001 $TMPDIR/main.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/b.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/s.txt
```

```
<persisted-output>
Output too large (62.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ad052635-2baf-4de1-a6dd-70476027e095/tool-results/b28kj5kkg.txt

Preview (first 2KB):
         NaN                           NaN

--> == trials correct, range (1, 40): subjects 2 to 9 with a significant increase at the maximal-PLV electrode: 3
subject electrode                                                   increase                       decrease                   Pz_increase                   Fz_increase
     02        F4                             [(1.0, 37.5, 325.3, 0.000999)]                             []                           NaN                           NaN
     03        F4                                                         [] [(9.5, 14.5, -30.8, 0.008991)]                           NaN                           NaN
     04        O2                                                         []                             []                            []                            []
     05        F4                               [(4.5, 7.5, 24.2, 0.032967)]                             []                            []  [(4.0, 7.5, 28.8, 0.035964)]
     06       Fp1 [(1.0, 5.5, 59.2, 0.002997), (10.5, 15.5, 39.8, 0.013986)]                             []                           NaN                           NaN
     07        O2                                                         []                             []                           NaN                           NaN
     08        Cz                                                         []                             [] [(6.0, 12.0, 32.7, 0.025974)] [(1.0, 10.0, 43.3, 0.020979)]
     09        C4                                                         []                             []                           NaN                           NaN

--> == trials all, range (4, 30): subjects 2 to 9 with a significant increase at the maximal-PLV electrode: 4
subjec
[... 2 more lines not kept]
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ad052635-2baf-4de1-a6dd-70476027e095/tool-results/bh11ik493.txt

Preview (first 2KB):
#### [0] markdown
# Unit regions by reading (b): decoding and dPCA claims, Boran et al. (2019), dandiset 000574

Third notebook of the entry. The claims file (`neurons-recorded` criterion, amended 2026-10-30)
takes the region of a unit from the tip contact of its depth electrode, (a) by the anatomical
label updated after visual inspection of MRI, (b) by the Brainnetome label, for every claim
that groups neurons by region. The first notebook runs reading (a) for every claim and reading
(b) for the selection claims; this notebook reruns the decoding and dPCA claims under reading
(b), which would take the first notebook over its time limit. Dataset version 0.250815.1108
(see the first notebook's header for why).

Reading (b) differs from (a) only for units on the four tip contacts whose label the G-Node
deposit (doi:10.12751/g-node.d76994, commit 0b27b34) flags as entered by hand: their
Brainnetome label is in neither deposit, so they are left out (link claim `electrode-labels-gin`
in the first notebook). Each section reruns the main reading of its claim with the same code
as the first notebook, with its own generator; the outcomes are judged in the first notebook
[... 24 more lines not kept]
```

```
#### [0] markdown
# Spike-field coherence, Boran et al. (2019), dandiset 000574

Second notebook of the entry: the claim `sfc-maintenance-over-encoding`, kept apart because
it streams the microwire LFP (32 kHz). Dataset version 0.250815.1108 (see the first notebook's
header for why). It repeats the selection of hippocampal maintenance neurons of the first
notebook (paired permutation t test, maintenance against fixation, correct trials) with the
same generator. Regions are those of the claims file (`neurons-recorded` criterion, amended
2026-10-30): the tip contact of the unit's electrode, (a) by its updated anatomical label (the
dandiset's `location` of contact 1, main), (b) by its Brainnetome label, which leaves out the
units of the four tip contacts the G-Node deposit flags as labelled by hand (link claim
`electrode-labels-gin` in the first notebook). Reading (b) is the subset of the (a) neurons
not on those contacts, so it needs no further LFP.

#### [1] code
import time
import numpy as np
import pandas as pd
import sternberg as S
pd.set_option("display.width", 200)
[... 211 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "limit": 820,
 "allow_large": true
}
```

```
1	
2	#### [0] markdown
3	# Reproducing Boran et al. (2019) from dandiset 000574
4	
5	Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
6	hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
7	load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.
8	
9	Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
10	0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
11	dandiset (it predates it and points to the authors on request), so the most recent published
12	version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
13	earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
14	more than once under `obj-` names; it matches the claims file's description no better.
15	
16	Claims file: `claims/000574/10.1126-sciadv.aav3687.yaml`, written from the version of record
17	(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
18	Sci Data 7, 30). Its `neurons-recorded` criterion was amended on 2026-10-30, after a question
19	to a reader (`questions/000574.yaml`): the region of a unit is that of the tip contact of its
20	depth electrode, (a) by the anatomical label updated after visual inspection of MRI, (b) by the
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "offset": 821,
 "limit": 1000,
 "allow_large": true
}
```

```
821	   amygdala 398        23  5.7789      9.060     15.0 0.001  0.002
822	   chi-square hippocampus against the other two: 47.93 (P = 4.4e-12); Yates 46.85 (P = 7.7e-12); table [[126, 489], [65, 754]]
823	== regions region_atlas_b, unpaired test
824	     region   n  selected     pct  null_mean  null_95     P  P_499
825	hippocampus 615       122 19.8374     13.170     20.0 0.001  0.002
826	 entorhinal 421        42  9.9762      8.749     14.0 0.001  0.002
827	   amygdala 398        22  5.5276      7.834     12.0 0.001  0.002
828	   chi-square hippocampus against the other two: 44.98 (P = 2e-11); Yates 43.92 (P = 3.4e-11); table [[122, 493], [64, 755]]
829	== regions region_bundle, paired test
830	     region   n  selected     pct  null_mean  null_95     P  P_499
831	hippocampus 446        99 22.1973     10.254     16.0 0.001  0.002
832	 entorhinal 456        42  9.2105     10.551     16.0 0.001  0.002
833	   amygdala 585        56  9.5726     13.315     19.0 0.001  0.002
834	   chi-square hippocampus against the other two: 44.39 (P = 2.7e-11); Yates 43.29 (P = 4.7e-11); table [[99, 347], [98, 943]]
835	== regions region_bundle, unpaired test
836	     region   n  selected     pct  null_mean  null_95     P  P_499
837	hippocampus 446        96 21.5247      9.738    15.00 0.001  0.002
838	 entorhinal 456        42  9.2105      9.549    15.00 0.001  0.002
839	   amygdala 585        53  9.0598     11.518    17.05 0.001  0.002
840	   chi-square hippocampus against the other two: 42.88 (P = 5.8e-11); Yates 41.78 (P = 1e-10); table [[96, 350], [95, 946]]
[... 980 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "offset": 1821,
 "limit": 1200,
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "allow_large": true
}
```

```
1	
2	#### [0] markdown
3	# Unit regions by reading (b): decoding and dPCA claims, Boran et al. (2019), dandiset 000574
4	
5	Third notebook of the entry. The claims file (`neurons-recorded` criterion, amended 2026-10-30)
6	takes the region of a unit from the tip contact of its depth electrode, (a) by the anatomical
7	label updated after visual inspection of MRI, (b) by the Brainnetome label, for every claim
8	that groups neurons by region. The first notebook runs reading (a) for every claim and reading
9	(b) for the selection claims; this notebook reruns the decoding and dPCA claims under reading
10	(b), which would take the first notebook over its time limit. Dataset version 0.250815.1108
11	(see the first notebook's header for why).
12	
13	Reading (b) differs from (a) only for units on the four tip contacts whose label the G-Node
14	deposit (doi:10.12751/g-node.d76994, commit 0b27b34) flags as entered by hand: their
15	Brainnetome label is in neither deposit, so they are left out (link claim `electrode-labels-gin`
16	in the first notebook). Each section reruns the main reading of its claim with the same code
17	as the first notebook, with its own generator; the outcomes are judged in the first notebook
18	and the attempt record, which say whether reading (b) changes them.
19	
20	| Claim | Run here |
[... 596 more lines not kept]
```

```
1821	     01  PHL-O2  (4.0, 11.5) 163             0.315    True
1822	     02  PHR-F4 (13.0, 18.0) 273            -0.046   False
1823	     03  AHR-F4 (29.5, 30.0) 124            -0.143   False
1824	     04  AHR-O2   (4.0, 6.0)  89             0.024   False
1825	     05  AHL-T5   (4.0, 8.0) 121             0.139    True
1826	     06 PHL-Fp1   (4.0, 5.0) 319            -0.080   False
1827	     07  AHR-O2   (4.0, 9.5) 177             0.115    True
1828	     08  PHL-Cz  (7.0, 17.0) 193             0.137    True
1829	     09  PHL-O1   (4.0, 8.0)  82             0.049   False
1830	
1831	--> == trials correct, range (1, 40), set sizes (8,): subjects with maintenance PLV above encoding: 5 of 9
1832	subject    pair         band  n  max_diff_in_band  counts
1833	     01  PHL-O2  (2.5, 12.0) 55             0.558    True
1834	     02  PHR-F4 (13.0, 17.0) 75             0.040   False
1835	     03  AHR-F4 (29.5, 34.0) 38             0.031   False
1836	     04  PHR-O2   (1.0, 6.0) 24             0.359    True
1837	     05  PHR-F4 (29.5, 34.0) 29             0.202    True
1838	     06 PHL-Fp1   (1.5, 5.0) 95             0.161    True
1839	     07  AHR-O2   (1.5, 9.5) 54             0.303    True
1840	     08  PHL-Cz  (7.0, 17.5) 50             0.176   False
[... 1167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=paper/10.1126-sciadv.aav3687.txt; grep -n -i -E "dPCA|demix|smooth|kernel|PPC|phase consisten|tapers|bipolar|HFO|high-frequency osc|Brainnetome|entorhinal cortex \(|fusiform|parahipp|N = 94|at least 100|noise|scrambled|resampl|deepest|lambda|regulari|mastoid|cross-valid|incorrect responses" $P | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np
try:
    import sternberg as S
except Exception as e:
    print('import fail',e)
    import types
    for m in ('remfile',): sys.modules[m]=types.ModuleType(m)
    import sternberg as S
rng=np.random.default_rng(0)
# ppc2 vs reference ppc1/ppc2 with unequal counts
def ref(Z,t):
    tr=[Z[t==k] for k in np.unique(t)]
    n1=d1=n2=0;c=0
    for a in range(len(tr)):
        for b in range(len(tr)):
            if a==b: continue
            q=np.real(np.outer(tr[a],np.conj(tr[b])))
            n1+=q.sum();d1+=q.size;n2+=q.mean();c+=1
    return n1/d1,n2/c
t=np.repeat(np.arange(6),[1,2,3,10,20,40]); ph=np.r_[rng.normal(0,2,16),rng.normal(1,.3,60)]
Z=np.exp(1j*ph)
print('helper ppc2',S.ppc2(Z[:,None],t),'ref (ppc1,ppc2)',ref(Z,t))
# spike retention by period with NaN any-frequency exclusion
fs=1000; x=rng.normal(size=(30,8000)); F=np.arange(1,41)
for cyc in (3,5):
    Zc=S.spike_phases_setup(x,fs,F,cyc)
    for nm,(lo,hi) in dict(maint=(-2,0),enc=(-5,-3)).items():
        i=np.arange(int((lo+6)*fs),int((hi+6)*fs))
        print(cyc,nm,'fraction of time points kept',np.isfinite(Zc[0,i]).all(1).mean())
# effect: same coupling & rate in both periods -> % significant
f0=12; T=8000; ntr=45
def frac(cyc,reps=60,rate=2.5,k=0.6):
    hit={'maint':0,'enc':0}
    ks=[7,11,19]
    for r in range(reps):
        phs=rng.uniform(0,2*np.pi,ntr)[:,None]
        tt=np.arange(T)/fs
        X=np.sin(2*np.pi*f0*tt+phs)+rng.normal(size=(ntr,T))*1.5
        lam=rate/fs*(1+k*np.sin(2*np.pi*f0*tt+phs))
        sp=rng.random((ntr,T))<lam
        Zc=S.spike_phases_setup(X,fs,F,cyc)
        for nm,(lo,hi) in dict(maint=(-2,0),enc=(-5,-3)).items():
            a,b=int((lo+6)*fs),int((hi+6)*fs)
            tr,ix=np.nonzero(sp[:,a:b]); ix=ix+a
            o=S.ppc2(Zc[tr,ix],tr)
            nul=np.array([S.ppc2(Zc[p[tr],ix],tr) for p in (rng.permutation(ntr) for _ in range(100))])
            hit[nm]+=(o>np.nanpercentile(nul,95,axis=0))[f0-1]
    return {k:100*v/reps for k,v in hit.items()}
for c in (3,5): print('cycles',c,'% significant at 12 Hz, identical coupling and rate:',frac(c))
# smoothing edge: constant-rate neurons
TT=np.round(np.arange(-6,2,.02)+.01,4); s=(1/6)/.02; kern=np.exp(-.5*(np.arange(-25,26)/s)**2); kern/=kern.sum()
c=np.convolve(np.ones(400),kern,mode='same'); print('flat rate after smoothing, first/last bins',c[:3].round(3),c[-3:].round(3))
N=600; rates=rng.gamma(1,2.5,N)+.3; X=np.zeros((N,3,400)); X2=X.copy()
for j in range(N):
    ntr=[18,14,13]
    for q,n in enumerate(ntr):
        b=rng.poisson(rates[j]*.02,(n,400)).astype(float)
        X[j,q]=np.array([np.convolve(v,kern,mode='same') for v in b]).mean(0)/.02
        w=np.convolve(np.ones(400),kern,mode='same'); X2[j,q]=X[j,q]/w
    sd=np.sqrt(rates[j]); X[j]=(X[j]-rates[j])/sd; X2[j]=(X2[j]-rates[j])/sd
PER={"fix":(-6,-5),"enc":(-5,-3),"maint":(-3,0),"ret_a":(0,1),"ret_b":(0,2)}
for nm,Y in (('as notebook',X),('edge-normalised',X2)):
    cs,Xf,tot=S.dpca(Y,15,0.)
    Zz=np.array([[k["z"][q] for k in cs] for q in range(3)]); V=np.sqrt((np.diff(Zz,axis=2)**2).sum(1))/15/.02
    print(nm,'pure-noise constant-rate: ev3 %.1f'%S.cumulative_ev(cs,Xf,tot,3),{k:round(V.mean(0)[((TT>=a)&(TT<b))[1:]].mean(),3) for k,(a,b) in PER.items()})
# perm_t false positives
ps=[S.perm_t(rng.normal(size=20),rng.normal(size=30),500,rng=rng)[1] for _ in range(400)]; print('perm_t FPR',np.mean(np.array(ps)<.05))
# decoder chance
E
python3 -I -c "import numpy,scipy,h5py,pandas" ; python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,h5py,pandas
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
curl -sS -m 60 "https://api.dandiarchive.org/api/dandisets/000574/versions/0.250815.1108/assets/?page_size=200" | python3 -c "
import json,sys
r=json.load(sys.stdin)['results'];print(len(r),sum(a['size'] for a in r)/1e9,'GB')
for a in r: print(a['path'],a['size'])
print(r[0]['asset_id'])"; curl -sS -m 60 "https://api.dandiarchive.org/api/dandisets/000574/versions/0.250815.1108/" | head -c 3500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v >/dev/null 2>&1; (v/bin/pip install -q numpy scipy h5py pandas remfile requests scikit-learn || uv venv v2 && uv pip install --python v2/bin/python numpy scipy h5py pandas remfile requests scikit-learn) 2>&1 | tail -5; PY=v/bin/python; $PY -c "import numpy" 2>/dev/null || PY=v2/bin/python; time $PY t.py
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('paper/10.1126-sciadv.aav3687.txt').read()
for k in ['dPCA of firing','Gaussian kernel','Neural decoding of firing','Phase-locking value','Frequency spectra','Spike-field coherence','HFO','high-frequency oscill','bipolar','SD of the noise','Depth electrode loc','anatomical','leave-one-out','permuted labels','36 sessions','sessions']:
    for m in list(re.finditer(re.escape(k),t))[:4]:
        print('##',k,m.start(),':',t[max(0,m.start()-250):m.start()+1300].replace('\n',' '),'\n')
E
sed -n 395,530p paper/10.1126-sciadv.aav3687.txt
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
error: No virtual environment or system Python installation found for path `v2/bin/python`; run `uv venv` to create an environment
sternberg.py:715: RuntimeWarning: invalid value encountered in divide
  Z = Z / np.abs(Z)
helper ppc2 [0.44138553] ref (ppc1,ppc2) (np.float64(0.44138552963441263), np.float64(0.3648183496474786))
3 maint fraction of time points kept 1.0
3 enc fraction of time points kept 0.75
5 maint fraction of time points kept 0.75
5 enc fraction of time points kept 0.25
cycles 3 % significant at 12 Hz, identical coupling and rate: {'maint': np.float64(100.0), 'enc': np.float64(98.33333333333333)}
cycles 5 % significant at 12 Hz, identical coupling and rate: {'maint': np.float64(100.0), 'enc': np.float64(80.0)}
flat rate after smoothing, first/last bins [0.524 0.572 0.618] [0.618 0.572 0.524]
as notebook pure-noise constant-rate: ev3 16.7 {'fix': np.float64(1.75), 'enc': np.float64(0.629), 'maint': np.float64(0.702), 'ret_a': np.float64(0.801), 'ret_b': np.float64(1.272)}
edge-normalised pure-noise constant-rate: ev3 9.2 {'fix': np.float64(0.763), 'enc': np.float64(0.622), 'maint': np.float64(0.656), 'ret_a': np.float64(0.748), 'ret_b': np.float64(0.742)}
perm_t FPR 0.0575

real	1m15.265s
user	1m5.497s
sys	0m13.867s
[... 1 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('paper/10.1126-sciadv.aav3687.txt').read()
def show(k,a,b,n=1):
    for m in list(re.finditer(k,t))[:n]: print('##',k,':',t[max(0,m.start()-a):m.start()+b].replace('\n',' '),'\n')
show('dPCA of firing rates',0,3000)
show('Neural decoding of firing rates',0,2600)
show('Phase-locking value',0,2600,1)
show('Frequency spectra',0,1300)
show('Spike-field coherence',300,1800,2)
show('Depth electrode localization',0,1600)
show('Only one bipolar',900,600)
show('clinically relevant',900,500)
show('signal-to-noise|SD of the noise',300,500,2)
E
sed -n 440,530p paper/10.1126-sciadv.aav3687.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, sternberg as S
rng=np.random.default_rng(1)
# weaker coupling, so detection isn't at ceiling: equal rate and coupling in both periods
fs=1000;T=8000;ntr=45;f0=12;F=np.arange(1,41);tt=np.arange(T)/fs
for cyc in (3,5):
    hit={'maint':0,'enc':0}; R=60
    for r in range(R):
        ph=rng.uniform(0,2*np.pi,ntr)[:,None]
        X=np.sin(2*np.pi*f0*tt+ph)+rng.normal(size=(ntr,T))*1.5
        sp=rng.random((ntr,T))<2.0/fs*(1+.3*np.sin(2*np.pi*f0*tt+ph))
        Zc=S.spike_phases_setup(X,fs,F,cyc)
        for nm,(lo,hi) in dict(maint=(-2,0),enc=(-5,-3)).items():
            a,b=int((lo+6)*fs),int((hi+6)*fs); tr,ix=np.nonzero(sp[:,a:b]); ix+=a
            o=S.ppc2(Zc[tr,ix],tr); nul=np.array([S.ppc2(Zc[p[tr],ix],tr) for p in (rng.permutation(ntr) for _ in range(100))])
            hit[nm]+=(o>np.nanpercentile(nul,95,axis=0))[f0-1]
    print(cyc,{k:round(100*v/R) for k,v in hit.items()},flush=True)
E
cat > t3.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, sternberg as S
rng=np.random.default_rng(2)
# kernel width -> variance explained on a synthetic population; edges normalised
N=500;K=400;TT=np.arange(-6,2,.02)+.01
def g(sd,h):
    x=np.arange(-h,h+1)*.02;k=np.exp(-.5*(x/sd)**2);return k/k.sum()
r=rng.gamma(1,2.5,N)+.3; amp=rng.normal(0,.25,(N,3))
base=np.stack([np.exp(-.5*((TT+4)/.8)**2),((TT>-3)&(TT<0))*1.,np.exp(-.5*((TT-.5)/.4)**2)])
raw=[[rng.poisson(np.clip(r[j]*(1+amp[j]@base)*.02,0,None),(n,K)).mean(0) for n in (18,14,13)] for j in range(N)]
for nm,k in {'SD 167 ms (notebook)':g(1/6,25),'SD 250 ms':g(.25,25),'FWHM 1000 ms (SD 425)':g(.4247,75)}.items():
    w=np.convolve(np.ones(K),k,mode='same')
    X=np.array([[np.convolve(v,k,mode='same')/w/.02 for v in q] for q in raw]);X=(X-r[:,None,None])/np.sqrt(r)[:,None,None]
    c,Xf,t=S.dpca(X,15,0.);print(nm,'ev3 %.1f ev15 %.1f'%(S.cumulative_ev(c,Xf,t,3),S.cumulative_ev(c,Xf,t,15)),flush=True)
E
export OMP_NUM_THREADS=2; v/bin/python t2.py 2>/dev/null & v/bin/python t3.py & wait
```

```
SD 167 ms (notebook) ev3 39.8 ev15 60.4
SD 250 ms ev3 47.6 ev15 71.1
FWHM 1000 ms (SD 425) ev3 59.8 ev15 88.6
3 {'maint': 82, 'enc': 58}
5 {'maint': 70, 'enc': 25}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t4.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, sternberg as S
rng=np.random.default_rng(3)
F=[rng.normal(size=(45,2)) for _ in range(80)];L=[rng.permutation(np.r_[np.zeros(20,int),np.ones(25,int)]) for _ in F]
a=S.decode(F,L,10,12,rng,workers=2);F2=[f+.5*l[:,None] for f,l in zip(F,L)]
b=S.decode(F2,L,10,12,rng,workers=2);n=S.decode(F2,L,10,12,rng,scramble=True,workers=2)
print('decoder: no signal %.2f, signal %.2f, signal scrambled %.2f'%(a.mean(),b.mean(),n.mean()))
p=[S.cluster_test(np.cumsum(rng.normal(size=(40,60)),1)*.2+rng.normal(size=(40,60)),np.arange(40)<18,200,rng) for _ in range(300)]
print('cluster_test one-direction FPR',np.mean(np.array(p)<.05))
E
cat > t5.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, sternberg as S
rng=np.random.default_rng(4); n=40; R=60
def co(): return S.mt_fourier(rng.normal(size=(n,400)),200.)
f=co()[1]; k=(f>=4)&(f<=30); anyb=0; band=0; wl=0
for r in range(R):
    A,B=co()[0][...,k],co()[0][...,k]
    s=S.plv(A,B)>np.percentile([S.plv(A,B[:,rng.permutation(n)]) for _ in range(200)],95,axis=0); anyb+=s.any()
    d=S.plv(A[:,:20],B[:,:20])-S.plv(A[:,20:],B[:,20:]); nul=[]
    for _ in range(200):
        p=rng.permutation(n); nul.append(S.plv(A[:,p[:20]],B[:,p[:20]])-S.plv(A[:,p[20:]],B[:,p[20:]]))
    q=d>np.percentile(nul,95,axis=0); wl+=q[4:19].any()
print('unrelated noise: pair "significant" in 4-30 Hz %.0f%%; workload test positive in a 7.5 Hz-wide band %.0f%%'%(100*anyb/R,100*wl/R))
E
cat > q.py <<'E'
import requests
from concurrent.futures import ThreadPoolExecutor
B="https://api.dandiarchive.org/api"
r=requests.get(B+"/dandisets/000574/versions/0.250815.1108/assets/?page_size=200",timeout=60).json()['results']
def g(a):
    m=requests.get(f"{B}/assets/{a['asset_id']}/",timeout=60).json()
    return a['path'],m.get('variableMeasured'),m.get('numberOfUnits'),[x.get('name') for x in m.get('measurementTechnique',[])]
for x in sorted(ThreadPoolExecutor(8).map(g,r)): print(x)
print([ (v['version'],v['asset_count']) for v in requests.get(B+"/dandisets/000574/versions/",timeout=60).json()['results']])
E
export OMP_NUM_THREADS=1; v/bin/python t4.py & v/bin/python t5.py & v/bin/python q.py & wait
```

**Agent calls Bash**

```bash
cd  sed -n 520,800p paper/10.1126-sciadv.aav3687.txt | tr '\n' ' ' | cut -c1-6000; echo; ls paper; python3 - <<'E'
t=open('paper/10.1126-sciadv.aav3687.txt').read()
import re
for m in re.finditer('maintenance neurons that|individual frequency band',t): print(t[max(0,m.start()-300):m.start()+300].replace('\n',' '),'\n')
E
```

```
('sub-01/sub-01_ses-01.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'Units', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey': 'PropertyValue'}], None, ['spike sorting technique', 'multi electrode extracellular electrophysiology recording technique', 'surgical technique'])
('sub-01/sub-01_ses-02.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'Units', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey': 'PropertyValue'}], None, ['spike sorting technique', 'multi electrode extracellular electrophysiology recording technique', 'surgical technique'])
('sub-01/sub-01_ses-03.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey': 'PropertyValue'}], None, ['multi electrode extracellular electrophysiology recording technique', 'surgical technique'])
('sub-01/sub-01_ses-04.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey': 'PropertyValue'}], None, ['multi electrode extracellular electrophysiology recording technique', 'surgical technique'])
('sub-02/sub-02_ses-01.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'Units', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey': 'PropertyValue'}], None, ['spike sorting technique', 'multi electrode extracellular electrophysiology recording technique', 'surgical technique'])
('sub-02/sub-02_ses-02.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'Units', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey': 'PropertyValue'}], None, ['spike sorting technique', 'multi electrode extracellular electrophysiology recording technique', 'surgical technique'])
('sub-02/sub-02_ses-03.nwb', [{'value': 'ElectricalSeries', 'schemaKey': 'PropertyValue'}, {'value': 'Units', 'schemaKey': 'PropertyValue'}, {'value': 'ElectrodeGroup', 'schemaKey'
[... 35 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

## A. Outcomes

These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
| fig3-probe-neurons-few-task-specific | partially_reproduced | IN/OUT count is 8 in one reading (b/paired, 0–2 s). Workload count is 4 to 8 everywhere, never 0 to 2. |
| fig4a-dpca-workload-separation | not_reproduced (provisional) | 32.2% and 64.3% against 44.7% and 79%. Set sizes 6 and 8 do not separate from shuffled data (P = 0.68). See B2, B3, B4. |
| fig4b-speed-lowest-maintenance | partially_reproduced (provisional) | Maintenance is lowest (P = 0.0005), but retrieval is highest, not encoding. See B2. |
| fig4c-distance-largest-maintenance | reproduced (weak) | 2000 runs: 7.67 against 7.49, P = 0.0005, largest period. With 200 runs, P = 0.74 (a) and 0.04 (b). |
| fig4d-encoding-decodes-correct | not_reproduced | Hippocampus 51.4%, P = 0.47. The Gaussian and unnormalized variants also fail. |
| fig4e-maintenance-decodes-workload | reproduced | Hippocampus 81.4%, corrected P = 0.048. Entorhinal 0.53, amygdala 1. |
| fig4e-workload-decoding-leave-one-subject-out | reproduced | 71.6 to 81.4% (a); 71.4 to 81.8% (b). |
| fig4e-maintenance-neurons-carry-workload | reproduced | Maintenance neurons only: 81.8% (+0.5 points, corrected P = 0.048). Without them: 71.6%. |
| fig4e-no-decoding-6-vs-8 | reproduced | 57.7%, P = 0.16. |
| fig4f-retrieval-decodes-response | not_reproduced | No single area is significant (raw P 0.14 to 0.22). All neurons reach 80%, below the 81% bound, and corrected P passes in only 1 of 8 runs. |
| figs3d-hippocampus-loadings | reproduced | Hippocampus is above entorhinal at 197 to 200 of 200 ranks and above amygdala at 200. The "first three ranks" exception in the statement is not seen. |
| fig5-subject1-eeg-power-workload | partially_reproduced (provisional) | Subject 1 holds at Pz and Fz in every reading. Two to four other subjects show increases, but at electrodes the criterion does not name (B5). |
| fig5-subject1-hippocampal-power-workload | reproduced | PHL 7.5–9.5 Hz, P = 0.033. All trials: 7.5–10 Hz, P = 0.010. One reading gives 0.061 and then 0.046 on a rerun. |
| fig5-subject1-neurons-workload | partially_reproduced | Significant clusters cover encoding and maintenance, but there are 14 or 15 neurons, not 5. |
| fig5-subject1-plv-hippocampus-pz | partially_reproduced | PHL–Pz passes the maintenance, workload, topography and Fz tests. The maximal pair is PHL–O2 or PHL–F7, not Pz. |
| fig6-plv-all-subjects | partially_reproduced | 9 of 9 are significant, but no reading has both median band limits in tolerance. |
| tables1-plv-per-subject | not_reproduced | 0 of 9 match in every reading. |
| fig6-plv-workload-eight-of-nine | partially_reproduced | 5, 7, 5 and 8 subjects count. The reading with 8 has medians 10.75 to 11.0 Hz and a range up to 34 Hz. |
| fig6-plv-maintenance-over-encoding | not_reproduced | 4 to 6 of 9 in all eight combinations. |
| fig6-power-unchanged-individual-band | partially_reproduced | iEEG holds in all four readings (5 to 8 of 9). EEG holds in one (6 of 9) and fails in three (4 of 9). The criterion has no partial outcome and does not say how to combine readings. |
| fig6i-plv-posterior-gradient | not_reproduced | 31 pairs, not 34. R² is at most 0.045, and both tests have P > 0.13. |
| fig6i-no-left-right-difference | reproduced | P = 0.33 to 0.78. |
| soz-plv-no-difference | reproduced | All 16 tests have P ≥ 0.12. Power is low for the nine-pair reading (4 against 5). |
| hfo-rates-unaffected | blocked (methods_underspecified) | See the archive check below. |
| sfc-maintenance-over-encoding | partially_reproduced (provisional) | LFP: maintenance is above encoding in 26 or 27 of 27 bins. The iEEG part fails (up to 41% of neurons), and N is 73, not 94. See B1. |

**Archive check for the blocked claim.** The API lists 37 NWB assets (107 GB), all with `ElectricalSeries`. The notebook's own output shows 2 kHz iEEG for every session, so data are not the obstacle. The missing piece is the detector of reference 27, a published paper the claims file says was not read. With that detector, both comparisons in the criterion could be run on the stored 8 s trials. Nothing can be tested without choosing a detector.

## B. Problems

1. **[affects a conclusion]** The spike-field test is biased towards maintenance (`ppc2`, `spike_phases_setup`; SFC notebook cell 9).
   - `ppc2` drops a spike if its window leaves the trial at any frequency, including 1 Hz. On synthetic data, encoding keeps 75% of time points at 3 cycles and 25% at 5 cycles. Maintenance keeps 100% and 75%.
   - With identical rate and coupling in both periods, I got 82% against 58% significant at 3 cycles, and 70% against 25% at 5 cycles. That is the direction of the claim.
   - The function is also not P-hat-2. It pools spike pairs across trials, which is P-hat-1. On unequal trial counts it returned 0.441, equal to my reference PPC1; PPC2 was 0.365.
2. **[affects a conclusion]** The dPCA smoothing pads with zeros at the trial edges (main cell 78, regions_b cell 23, `np.convolve(..., mode="same")`).
   - A flat rate falls to 52% at the first and last bins.
   - For constant-rate noise neurons, this raised fixation speed from 0.76 to 1.75, while maintenance stayed near 0.7. It also raised the variance explained by three components from 9% to 17%.
   - "Maintenance slower than fixation" in fig4b, and the fig4a variances, cannot be trusted. Retrieval (0 to 1 s) being faster than encoding is less exposed.
3. **[affects a conclusion]** The dPCA kernel width is an assumption tested at one value (cell 78, SD 167 ms).
   - The paper says only "a window of 1000 ms with a Gaussian kernel".
   - On a synthetic population, explained variance (3 and 15 components) went from 40/60% at SD 167 ms to 48/71% at 250 ms and 60/89% at FWHM 1000 ms. The paper's 44.7/79% could depend on this choice.
4. **[affects a conclusion]** The fig4a angle test is degenerate (cell 78, `angles`).
   - It uses the second and third components by variance, and one of them is always a time component. That gives 0/180/180 by construction.
   - Fig. S3b says dPC2 and dPC3 are both stimulus-dependent, so the first two set-size components should be used.
   - The criterion's cross-validated lambda was also replaced by a fixed 1e-2.
5. **[affects a conclusion]** The fig5 EEG test for subjects 2 to 9 uses the wrong electrodes (cell 50). The criterion names the table S1 electrodes (F3, F3, F3, P3, O1, O1, O1, O1). The notebook uses its own maximal-PLV electrodes, almost none of which match. Cell 42 shows that all the table S1 electrodes are deposited.
6. **[affects a conclusion]** The SFC notebook keeps only hippocampal neurons (cell 5). The criterion says "maintenance neurons of fig2b", and fig. S6b says "all maintenance neurons" (N = 94). This may explain the 73.
7. **[affects a conclusion]** Hippocampal iEEG channels are chosen by electrode name (AH/PH), while units use the tip label (`_load_signals`).
   - Cell 7 shows hippocampal tips on 05 AL, 06 AR, 06 ECL and 08 AR, and a fusiform tip on 02 AHR.
   - Swapping these would give 34 channels, the paper's count. That is suggestive, not proven. Every PLV claim depends on this set, and no label-based reading was run.
8. **[affects a conclusion]** The PLV taper handling is open, but the alternative was run only for pair selection (cell 40). Per-taper PLV gives Pz at 10.5 Hz for subject 1 and O1 at 7.5 Hz for subject 7, both exactly table S1, although its PLV values are far lower. It was not carried into the workload, encoding, power or gradient claims.
9. **[does not affect a conclusion]** The PLV tests are close to uninformative at the subject level, and no chance rate is printed.
   - On unrelated noise (40 trials), 70% of single pairs had a "significant" bin in 4–30 Hz. The workload test was positive in 45% of runs for a 7.5 Hz band.
   - "9 of 9 significant" is therefore expected by chance. Several selected bands sit at 29 to 38 Hz, outside theta-alpha.
10. **[affects a conclusion]** fig3-probe-onset depends on circular selection (cell 32).
    - It holds only for neurons chosen for high firing 0 to 1 s after the probe.
    - With the fig3e reading that reproduced (window b, unpaired), P = 0.33 for window (a), and the button-aligned peak is higher for window (b) (P = 0.014).
    - Only 55 to 59% of button-aligned windows are covered in the 0 to 1 s reading.
11. **[does not affect a conclusion]** The unit shortfall is not explained (cell 22).
    - The 28 left-out FuG units plus 421 make 449, exactly the paper's entorhinal count.
    - The remaining gap is 36 hippocampal and 3 amygdala units, 39 in total. That would fit one missing sorted session.
    - A reading with FuG as entorhinal was not run for any region claim.
12. **[does not affect a conclusion]** Decoding used 100 runs and 250 null runs instead of 500 and 500. The smallest corrected P is 0.0478, so a single null exceedance removes significance. The notebook states this.
13. **[affects a conclusion]** fig4f was run only with z-scored features. The unnormalized reading is missing, and the all-neuron median (80%) is one point below tolerance. The area failures make a full reproduction unlikely.
14. **[does not affect a conclusion]** The fig3e null uses 500 repetitions, not 1000, and t-distribution P values (98.7% agreement).
15. **Claims file, reported and not corrected:**
    - **[affects a conclusion]** It defines the individual band as the significant PLV bins (Results). Methods, Phase-locking value, gives that name to the workload-difference band and says further analysis used it. This should be an open reading for the encoding, power and gradient claims.
    - **[does not affect a conclusion]** fig2c lists 15 ± 1.5% as expected but never judges it. The reproducing reading gives 17.9%.
    - **[does not affect a conclusion]** figs3d does not judge the first-three-ranks exception.

**Checks that passed.** The decoder sits at chance without signal (0.53) and with scrambled labels (0.51), and scales on training data only. `perm_t` had a 5.8% false-positive rate, and the one-direction `cluster_test` 2.3%.

## C. What I could not check

- **Real effect of B1.** Add the number of spikes kept per period, true PPC2, and the results with spikes excluded per frequency and counts matched.
- **Real effect of B2 to B4.** Add fig4a to fig4c with edge-corrected smoothing, at least two kernel widths, and angles from the first two set-size components.
- **Table S1 pairs.** Add the PLV spectrum, workload test and encoding test at the paper's own electrode and hemisphere, and the EEG power test at those electrodes.
- **Channel set.** Add the tip label of every depth electrode, including those without units, and the PLV claims with label-based channels.
- **SFC population.** Add the count of maintenance neurons with at least 100 spikes over all areas.
- **Missing units.** Archive metadata confirm that 8 of the 37 files list no `Units`. I did not check whether the G-Node files hold units for those sessions; a per-session count from them would settle it.
- **SNR.** The paper does not define the noise SD, so I cannot say whether 5.34 reflects the data or the definition.
- **Not re-run.** I did not run the notebooks or open any NWB file. Real-data numbers come from the saved outputs, and the helper tests used synthetic data only.

## End of run

24 turns, 7 minutes, $2.62 at API prices, result: success.
