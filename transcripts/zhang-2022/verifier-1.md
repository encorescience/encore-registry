# zhang-2022 · verifier-1 · run 51908152404

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; ls -la
```

```
-rw-r--r-- 1 runner runner  88430 Dec 26 06:27 ./paper/10.1523-jneurosci.0619-22.2022.txt
-rw-r--r-- 1 runner runner 159664 Dec 26 06:21 ./reproduce_zhang_2022.ipynb
-rw-r--r-- 1 runner runner  11014 Dec 26 06:21 ./rsc.py
-rw-r--r-- 1 runner runner  75278 Dec 26 06:21 ./zhang-2022.yaml
total 268
drwxr-xr-x 6 runner runner    4096 Dec 26 06:27 .
drwxr-xr-x 8 runner runner    4096 Dec 26 06:27 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:16 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:16 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 26 06:27 .claude
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.development
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.local
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.production
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.test
-rw-r--r-- 1 runner runner       0 Dec 26 06:27 .env.test.local
drwx------ 2 runner runner    4096 Dec 26 06:27 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 06:16 .gitconfig
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat rsc.py; python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_zhang_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT',o['output_type'])
        if 'text' in o: print(''.join(o['text']))
        if 'data' in o:
            print(list(o['data']))
            if 'image/png' not in o['data'] and 'text/plain' in o['data']: print(''.join(o['data']['text/plain']))
        if 'ename' in o: print(o['ename'],o['evalue'])
E
wc $TMPDIR/nb.txt zhang-2022.yaml; echo $TMPDIR
```

```
"""Loading and measures for Zhang et al. (2022), figshare 21647423 version 1.

The archive is one zip with three MATLAB files (tables of class `table`), read here by range requests
into memory. Nothing is written to disk.

Where each parameter comes from is said at each function: the claims file (M1 to M10, which cite the
Methods), the code in the deposit (`Code/contest_v2_packed`, `Code/egoTEST_v2_packed`), an assumption,
or a standard choice.
"""
import io
import itertools
import os
import zipfile

import fsspec
import matio
import numpy as np
import pandas as pd
from scipy import stats

[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 38000 zhang-2022.yaml
```

**Agent calls Bash**

```bash
tail -c +38001 zhang-2022.yaml
```

```
<persisted-output>
Output too large (37.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f23f0d71-ccae-42f2-b5c9-ca9147e4bfc2/tool-results/b36w6ffn3.txt

Preview (first 2KB):
# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
# figures were not seen and every claim rests on the text, the tables and the legends.
#
# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
# reader does not open. The author should read it first. It may settle the details named as open.
#
# Data the paper used.
# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f23f0d71-ccae-42f2-b5c9-ca9147e4bfc2/tool-results/bawjz2k13.txt

Preview (first 2KB):
he KS test (M8) both have p < 0.05 and the angle is within tolerance under one reading;
    partially reproduced when only the V-test and the angle hold; not reproduced otherwise.
- id: fig4c-wc-bd-share
  statement: Twenty-two of the 48 BD cells (46%) are within-compartment bidirectional (WC-BD).
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 3;
    Figure 4C
  quote: the WC-BD cells (n = 22/48, 46%; Fig. 4C) expressed a bidirectional pattern even within single
    subcompartments
  depends_on:
  - fig4-bd-cells-2box
  expected:
    quantity: WC-BD cells as a share of BD cells
    value: 46
    tolerance: 4.6
    unit: "%"
  criterion: WC-BD cells by M6 in the first box baseline, over all BD cells.
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhang-2022.yaml",
 "limit": 400
}
```

```
1	# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
2	# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
7	# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
8	# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
9	# figures were not seen and every claim rests on the text, the tables and the legends.
10	#
11	# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
12	# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
13	# reader does not open. The author should read it first. It may settle the details named as open.
14	#
15	# Data the paper used.
16	# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
17	#   system. 14 rats in the 2-box (575 cells), 8 in the 4-box (743 cells), 4 of them in both (973, 974,
18	#   975 and 976 in Table 2). Table 2 gives, per rat, all cells, HD cells, MD cells and recording site.
19	#   4-box rats 973, 974, 975, 976, 978, 006, 015, 027. 2-box rats 863, 872, 887, 889, 890, 891, 892,
20	#   910, 911, 912, 973, 974, 975, 976.
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhang-2022.yaml",
 "offset": 401,
 "limit": 500
}
```

```
401	  - about: angle of the cross-correlogram peak against 90 degrees
402	    test: circular V-test
403	    statistic: V = 13.69
404	    p: 0.001
405	    p_relation: "<"
406	  - about: cross-correlogram against shuffle
407	    test: Kolmogorov-Smirnov test
408	    statistic: D = 0.47
409	    p: 0.001
410	    p_relation: "<"
411	  depends_on:
412	  - fig2b-wc-td-share
413	  criterion: As for fig2a-bc-td-rotates-90, on the WC-TD cells (M7, M8, M9). The Figure 2 legend adds that
414	    the mean cross-correlogram has four peaks with the one at 90 degrees the largest; this is reported.
415	    Reproduced when the V-test against 90 degrees and the KS test both have p < 0.05, partially
416	    reproduced when only the V-test does, not reproduced otherwise.
417	- id: td-unclassified-share
418	  statement: The remaining 29 of 67 TD cells (43%) are not directional in single compartments and stay
419	    unclassified.
420	  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment, paragraph 7
[... 480 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhang-2022.yaml",
 "offset": 901,
 "limit": 500
}
```

```
901	  - about: TD cells
902	    test: Rayleigh test
903	    statistic: z = 0.76
904	    p: 0.47
905	  - about: BD cells
906	    test: Rayleigh test
907	    statistic: z = 0.63
908	    p: 0.53
909	  - about: HD cells
910	    test: Rayleigh test
911	    statistic: z = 0.04
912	    p: 0.96
913	  depends_on:
914	  - fig1-td-cells-4box
915	  - fig1-hd-cells-4box
916	  - fig4-bd-cells-2box
917	  - fig4-hd-cells-2box
918	  criterion: A claim of absence, judged on the paper's Rayleigh test (circ_rtest) at 0.05 on one preferred
919	    direction per cell, the angle of the largest peak for MD cells (Methods, HD polar plot). The trial is
920	    not named; the first box baseline, on which the paper bases its other single-trial analyses, is
[... 478 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 600
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Zhang et al. (2022) from Figshare 21647423
4	
5	Paper. Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex. *Journal of Neuroscience* (2022).
6	[doi:10.1523/jneurosci.0619-22.2022](https://doi.org/10.1523/jneurosci.0619-22.2022). The claims were written from the
7	version of record in PubMed Central (PMC9761682). The figures were not seen.
8	
9	Dataset. [Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1. The paper cites the item
10	without a version, and version 1 is the only one.
11	
12	What it holds. One zip with three MATLAB tables (67 TD, 48 BD and 102 HD cells, one row per cell and trial) and the authors' code.
13	The tables have spike times, tuning curves, dwell maps and derived measures. There are no positions, no head direction samples, no LFP,
14	no subregions and no cells outside the three classes.
15	
16	Outside inputs. None. The deposited code is used where the paper leaves a definition open.
17	
18	Claims that depend on a blocked claim. The four claims about shares of all recorded cells are blocked, as the unselected cells are
19	missing. The cells those claims select are deposited, so the claims that use only the selected cells are tested.
20	
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 601,
 "limit": 600
}
```

```
601	    return ang, v, p, ks_seeds(claim_id, G[group], cross_measure)
602	
603	res = rotation_claim("BC-TD", 90, "fig2a-bc-td-rotates-90")
604	--- OUT stream
605	BC-TD, n = 9: peak angles, clockwise: [84, 90, 90, 90, 90, 90, 90, 96, 96]
606	  V-test against 90: V = 8.98, p = 1.1e-05; circular mean 90.7; mean correlogram peaks at 90, all peaks [(90, 0.71, 0.98), (270, -0.11, 0.15)]
607	  cells within 45 degrees, by rat: {'006': '6/6', '027': '1/1', '975': '1/1', '978': '1/1'}
608	
609	--- OUT stream
610	  KS, 0.5 s segments, cross-correlogram: (a) pooled D 0.36 to 0.36, p <= 5.5e-61; (b) mean curves D 0.67 to 0.67, p <= 6.1e-13
611	  KS, Poisson, cross-correlogram: (a) pooled D 0.37 to 0.37, p <= 1.2e-65; (b) mean curves D 0.68 to 0.68, p <= 1.2e-13
612	
613	
614	##### [20] markdown
615	## BC-TD cells are not bidirectional in single compartments
616	
617	> BC-TD cells show no bidirectional pattern in single compartments, with BD scores not different from zero.
618	>
619	> Claim `bc-td-not-bidirectional`
620	
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1201,
 "limit": 600
}
```

```
1201	##### [58] code
1202	for name, t, g, paper in (("arena", t_arena, "BD", "3 of 32"), ("cylinder", t_cyl, "BD", "1 of 8"), ("cylinder", t_cyl, "TD", "3 of 65")):
1203	    q = t[t.grp == g]
1204	    print(f"{g}, {name}: score above the 95% shuffle in both trials {int((q.m1 & q.m2).sum())} of {len(q)} (paper {paper}); in either {int((q.m1 | q.m2).sum())}; unidirectional in both {int(q.uni.sum())}; by rat {by_rat(q.uci, q.m1 & q.m2)}")
1205	--- OUT stream
1206	BD, arena: score above the 95% shuffle in both trials 3 of 32 (paper 3 of 32); in either 14; unidirectional in both 13; by rat {'872': '0/1', '887': '1/4', '889': '0/3', '890': '0/3', '891': '0/4', '892': '1/6', '910': '1/3', '911': '0/3', '912': '0/5'}
1207	BD, cylinder: score above the 95% shuffle in both trials 1 of 9 (paper 1 of 8); in either 5; unidirectional in both 3; by rat {'911': '0/1', '973': '0/1', '974': '1/3', '975': '0/3', '976': '0/1'}
1208	TD, cylinder: score above the 95% shuffle in both trials 3 of 65 (paper 3 of 65); in either 16; unidirectional in both 28; by rat {'006': '0/38', '015': '1/1', '027': '1/9', '974': '0/6', '975': '0/1', '976': '1/8', '978': '0/2'}
1209	
1210	
1211	##### [59] markdown
1212	## Figure 5D: rotation of the cue card
1213	
1214	> In the cylinder the tuning of some former MD cells follows rotation of the cue card, though not consistently.
1215	>
1216	> Claim `fig5d-cue-rotation`
1217	
1218	##### [60] code
1219	rows, tested = [], set()
1220	for u in [u for u in cells["TD"] + cells["BD"] if not one.arena[u]]:
[... 555 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; F=10.1523-jneurosci.0619-22.2022.txt; wc -l $F; grep -n -i -E "shuffl|criteri|width|half|burst|interspike|autocorrel|clockwise|darkness|camera|egocentric|figshare" $F | cut -c1-1800 | head -c 60000
```

```
<persisted-output>
Output too large (49.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f23f0d71-ccae-42f2-b5c9-ca9147e4bfc2/tool-results/bmi5v3oir.txt

Preview (first 2KB):
888 10.1523-jneurosci.0619-22.2022.txt
9:We investigated how environment symmetry shapes the neural processing of direction by recording directionally tuned retrosplenial neurons in male Lister hooded rats exploring multicompartment environments that had different levels of global rotational symmetry. Our hypothesis built on prior observations of twofold symmetry in the directional tuning curves of rats in a globally twofold-symmetric environment. To test whether environment symmetry was the relevant factor shaping the directional responses, here we deployed the same apparatus (two connected rectangular boxes) plus one with fourfold symmetry (a 2 × 2 array of connected square boxes) and one with onefold symmetry (a circular open-field arena). Consistent with our hypothesis we found many neurons with tuning curve symmetries that mirrored these environment symmetries, having twofold, fourfold, or onefold symmetric tuning, respectively. Some cells expressed this pattern only globally (across the whole environment), maintaining singular tuning curves in each subcompartment. However, others also expressed it locally within each subcompartment. Because multidirectionality has not been reported in naive rats in single environmental compartments, this suggests an experience-dependent effect of global environment symmetry on local firing symmetry. An intermingled population of directional neurons were classic head direction cells with globally referenced directional tuning. These cells were electrophysiologically distinct, with narrower tuning curves and a burstier firing pattern. Thus, retrosplenial directional neurons can simultaneously encode overall head direction and local head direction (relative to compartment layout). Furthermore, they can learn about global
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 https://api.figshare.com/v2/articles/21647423/versions/1 | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print({k:d.get(k) for k in ('title','version','size','description','doi','published_date','resource_doi','references','related_materials')}); print(json.dumps(d.get('files'),indent=1))"; curl -sS -m 60 https://api.figshare.com/v2/articles/21647423/versions; ls -d docs 2>&1
```

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy,pandas,fsspec,matio,sklearn;print('ok')"; python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"
```

Result: the fetched text is not kept.

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,pandas,fsspec,matio,sklearn;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy;print(numpy.__version__,scipy.__version__)
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
F=10.1523-jneurosci.0619-22.2022.txt; grep -n -E "^(Materials|Results|Discussion|Electrophys|Statist)" $F; sed -n '30,140p' $F | head -c 30000
```

```
675:Electrophysiological properties of MD cells are distinguishable from HD cells. A , B , Waveforms of multidirectional cells are taller and broader than those of classic HD cells. A , Example waveforms (mean ± SEM). B , Scatter plots show all directional data (colored dots) fitted with a two-component GMM. Two cluster memberships were plotted as two ellipsoids (with a 99% probability threshold for each confidence region), dark gray for cluster 1 ( n = 83) and light gray for cluster 2 ( n = 134), overlaid with recorded cell data. Most HD cells (75.5%) were in cluster 1, and most multidirectional cells (94.8%) were in cluster 2.
677:Electrophysiological properties of MD cells are distinguishable from HD cells. A , B , Waveforms of multidirectional cells are taller and broader than those of classic HD cells. A , Example waveforms (mean ± SEM). B , Scatter plots show all directional data (colored dots) fitted with a two-component GMM. Two cluster memberships were plotted as two ellipsoids (with a 99% probability threshold for each confidence region), dark gray for cluster 1 ( n = 83) and light gray for cluster 2 ( n = 134), overlaid with recorded cell data. Most HD cells (75.5%) were in cluster 1, and most multidirectional cells (94.8%) were in cluster 2.
681:Electrophysiological firing properties of directional cells
683:Electrophysiological firing properties of directional cells

For the 2-box, we used the same apparatus as in the previous study ( Jacob et al., 2017 ): two abutting 120 × 60 cm rectangular boxes sharing a long wall that had a central doorway connecting the compartments. Each box was adorned with a single white cue card on one of the short walls, one at the North and one at the South end. This arrangement created a visual 180° rotational symmetry of the global space. The global symmetry was broken, as before with lemon scent in one compartment and vanilla in the other. This also provided a hierarchical clustering of the subspaces in case there might b
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas fsspec scikit-learn 2>&1 | tail -3
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
```

**Agent**

The archive metadata matches the notebook: one version, one zip, and the same md5. Next I'm checking the Results text and Table 2, and testing the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
F=paper/10.1523-jneurosci.0619-22.2022.txt; sed -n '140,262p' $F | cut -c1-2600 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.1523-jneurosci.0619-22.2022.txt; sed -n '262,680p' $F | grep -v '^$' | cut -c1-2600 | uniq | paste -sd'|' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t && cat > $TMPDIR/t/t.py <<'E'
import sys,types,re
sys.modules['matio']=types.ModuleType('matio')
sys.path.insert(0,'
import numpy as np, rsc
from scipy import stats
rng=np.random.default_rng(0)
# counts inversion
ok=0;multi=0
for t in range(30):
    n=rng.integers(20,200,60); c=rng.poisson(n*0.02*rng.uniform(1,8))
    dw=rsc.smooth(n*0.02,rsc.BOX); r=rsc.smooth(rsc.rate(c,n))
    f=rsc.counts(dw,r,c.sum()); multi+=len(f)!=1
    ok+=any((a==n).all() and (b==c).all() for a,b in f)
print('counts recovered',ok,'of 30; non-unique',multi)
ang=rsc.CENTRES
def bump(m,k=4): return np.exp(k*np.cos(np.deg2rad(ang-m)))
print('shift', rsc.crosscorr(bump(61),bump(151)).argmax()*6)
four=sum(bump(m,20) for m in (1,91,181,271)); two=bump(1,8)+bump(181,8)
for nm,x in (('one',bump(1)),('two',two),('four',four)):
    a=rsc.autocorr(x); print(nm,'BD',round(rsc.bd_score(a),2),'TD',{k:round(rsc.td_score(a,k),2) for k in rsc.TROUGHS})
for V,n in ((7.98,9),(13.69,29),(4.76,9),(6.54,22)): print('V p',V,n,stats.norm.sf(V*np.sqrt(2/n)))
c=np.round(two*5).astype(int); n=np.full(60,500)
print('r2 code',rsc.vector_length(c,n,2),'spikes',rsc.spike_vector_length(c,2),'r4',rsc.vector_length(np.round(four).astype(int)//1000,n,4),rsc.spike_vector_length(np.round(four).astype(int)//1000,4))
g=np.exp(-0.5*((ang-181)/30)**2); print('FWHM true',2.3548*30,rsc.half_height_width(g))
print('rayleigh',rsc.rayleigh(rng.uniform(0,360,100)))
a,b,d=rng.normal(0,1,30),rng.normal(.5,2,40),rng.normal(0,1,50)
print('GH',rsc.games_howell(a,b),'welch',rsc.welch_anova(a,b), stats.ttest_ind(a,b,equal_var=False).pvalue)
t=np.cumsum(rng.exponential(.1,3000)); print('isi',rsc.isi_half_width(t,50.),rsc.isi_half_width(t,500.),'burst',rsc.burst_index(t,6,False),1-np.exp(-.06),rsc.burst_index(t,6))
n=rng.integers(300,900,60); s=rsc.surrogate(n,np.arange(0,960,.2),40,rng); print('surr mean corr with dwell',np.corrcoef(s.mean(0),n)[0,1],s.sum(1)[:3])
# dilution: smoothing kernel of dwell
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/t/t.py
```

```
counts recovered 30 of 30; non-unique 0
shift 90
one BD -0.18 TD {'both': np.float64(-0.31), 'near': np.float64(-0.34), 'far': np.float64(-0.28), 'code': np.float64(-0.31)}
two BD 1.66 TD {'both': np.float64(0.04), 'near': np.float64(0.04), 'far': np.float64(0.04), 'code': np.float64(0.04)}
four BD -0.0 TD {'both': np.float64(1.81), 'near': np.float64(1.81), 'far': np.float64(1.81), 'code': np.float64(1.81)}
V p 7.98 9 8.434473651933759e-05
V p 13.69 29 0.00016208982741416808
V p 4.76 9 0.012419884052861953
V p 6.54 22 0.024311414054889673
r2 code 0.7746109306986807 spikes 0.7771945147334803 r4 0.6747005879226151 0.6770820125137798
FWHM true 70.644 69.93637896000425
rayleigh (np.float64(0.017441112659223205), np.float64(0.9827946419158184), np.float64(0.013206480477107898))
GH 0.013643541861423913 welch (np.float64(8.463718612670473), np.float64(63.46291168145621), np.float64(0.004989375755428704)) 0.004989375755428706
isi (np.float64(47.0), np.float64(47.0)) (np.float64(82.0), np.float64(82.0)) burst 0.06068689563187729 0.05823546641575128 0.118
surr mean corr with dwell 0.6017651638788017 [4800 4800 4800]
```

**Agent calls Bash**

```bash
grep -c '^- id:' zhang-2022.yaml; grep -c '| tested |' $TMPDIR/nb.txt; grep -c '| blocked, data missing |' $TMPDIR/nb.txt; diff <(grep '^- id:' zhang-2022.yaml | cut -c7- | sort) <(grep -E '\| (tested|blocked, data missing) \|' $TMPDIR/nb.txt | cut -d' ' -f2 | sort) && echo same; rm -r $TMPDIR/v $TMPDIR/t
```

```
41
33
8
same
```

**Agent**

# Verifier report, round 1: Zhang et al. 2022, Figshare 21647423 v1

The claims file has 41 claims. The notebook tests 33 and blocks 8. My outcomes are 24 reproduced, 9 partially reproduced, 0 not reproduced and 8 blocked. "Cell n" is the zero-based notebook cell index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-td-cells-4box | blocked (data_missing) | Only 142 of the 743 4-box cells are deposited, all preselected (cell 85). The firing rate part is testable: 5.02 or 4.65 Hz, both within tolerance (cell 3). |
| fig1-hd-cells-4box | blocked (data_missing) | Same reason. The 75 HD cells are present and all meet the criteria (cell 7). |
| table2-td-after-2box-experience | blocked (data_missing) | The TD half is testable and agrees: 15 cells from three of the four rats (cell 85). The BD count needs the undeposited cells. |
| fig2a-bc-td-share | reproduced | 9/67 = 13.4% under reading (b); reading (a) gives 9.0%, outside tolerance (cell 15). Depends on problem 2. |
| fig2a-bc-td-single-compartments | partially_reproduced | No TD score differs from zero (lowest p = 0.075), the only positive peak is at 0°, and all KS tests have p < 0.05. Three of four medians miss: 0.400, 0.380 and 0.297 against 0.27, 0.25 and 0.22 (cell 17). |
| fig2a-bc-td-rotates-90 | reproduced | V = 8.98, p = 1.1e-5, and KS p < 0.05 under both readings (cell 19). |
| bc-td-not-bidirectional | reproduced | p = 0.79 to 0.92 in all four compartments (cell 21). |
| fig2b-wc-td-share | reproduced | 28/67 = 41.8% under reading (b) with deposited measures. Reading (a) gives 28.4%, and every boxcar variant fails (cell 23). See problem 3. |
| fig2b-wc-td-single-compartments | reproduced | All four means are within 10%, and all t-tests and KS tests pass (cell 25). |
| fig2b-wc-td-rotates-90 | reproduced | V = 16.16, p = 7.8e-6, KS passes, and the largest of four mean peaks is at 90° (cell 27). |
| td-unclassified-share | reproduced | 30/67 = 44.8% under readings (b, b); the other combinations fail (cell 29). |
| no-hierarchy-of-compartments | reproduced, low confidence | In the first box baseline, no directional cell shows it by preferred direction and no cell shows it by cross-correlogram (cell 31). The door-closed reading is invalid as run (problem 1). |
| fig2c-fourfold-in-all-cells | blocked (data_missing) | The claim is about all recorded cells. The 142 selected cells show the pattern, but nearly half were selected for it (cell 85). |
| fig3-td-kept-in-dark | reproduced | 71.4%, 60.0% and 40.0%, all within tolerance, the last by 0.4 points (cell 33). |
| fig3b-dark-weaker-tuning | partially_reproduced | The quadrupled vector length meets all conditions. The TD score differs between dark 1 and dark 2: t(24) = 2.54, p = 0.018, against the printed t = −0.36 (cell 35). |
| fig3c-crosscorrelation-stable | reproduced | Reading (a), which decides, gives p = 0.378 (camera) and 0.665 (box). Pooled reading (b) gives p = 0.025 (cell 37). |
| fig4-bd-cells-2box | blocked (data_missing) | Only 75 of 575 cells are deposited. The firing rate is testable: 5.37 or 5.25 Hz, within tolerance. |
| fig4-hd-cells-2box | blocked (data_missing) | Same reason. The 27 HD cells are present and all meet the criteria. |
| fig4b-bc-bd-share | reproduced | 9/48 = 18.8% under every measure set (cell 39). |
| fig4b-bc-bd-single-compartments | reproduced | p = 0.097 and 0.366, single peaks, KS passes, medians 0.231 and 0.218 (cell 41). The lemon mean is −0.105 against the printed +0.15, which the criterion does not test. |
| fig4b-bc-bd-rotates-180 | reproduced | V = 8.80, p = 1.7e-5, KS passes, circular mean 174.0° (cell 43). |
| fig4c-wc-bd-share | partially_reproduced | Deposited measures give 19/48 = 39.6%, outside 41.4 to 50.6. Boxcar scores with the code's vector length give 21/48 = 43.8%, inside. The full Methods wording gives 27.1% (cell 45). |
| fig4c-wc-bd-single-compartments | partially_reproduced | Both means exceed the shuffle and KS passes. Vanilla (0.710) is within tolerance; lemon (0.896 against 0.80) is not (cell 47). |
| fig4c-wc-bd-rotates-180 | reproduced | Reading (a): mean 180.4°, V = 8.52, p = 0.0028, KS passes. Reading (b) fails its V-test, p = 0.16 (cell 49). |
| bd-unclassified-share | partially_reproduced | 41.7% with deposited measures (outside), 37.5% with boxcar scores (inside), following fig4c-wc-bd-share (cell 51). |
| fig5b-bd-in-open-arena | reproduced | 13/32 = 40.6%; medians of passing cells 0.114 and 0.141; central peak; KS passes (cell 54). |
| fig5c-md-in-cylinder | partially_reproduced | The population result holds. The share is 31/74 = 41.9% (limit 41.8), and no reading puts both medians in tolerance (cell 56). |
| fig5-no-multidirectional-in-1box | reproduced | Counts in both trials are 3, 1 and 3, as printed; the BD cylinder group has 9 cells, not 8 (cell 58). |
| fig5d-cue-rotation | reproduced | Under (a), 21 of 24 cells follow the card in every trial, 2 in some and 1 in none (cell 60). "Inconsistent" rests on three cells. |
| fig6a-preferred-directions-uniform | reproduced | With M1 curves, all p ≥ 0.139 in both frames. The stored unsmoothed direction gives TD p = 0.013 relative to the box, but it is not the M1 measure (cell 62). |
| fig6b-dwell-times-uniform | reproduced | All eight curves have p ≥ 0.36 under (a) in camera coordinates (cell 64). See problem 6. |
| fig7-few-egocentric-cells | reproduced | Four cells pass under reading (c) with two of three distance references (cell 68). |
| fig7-single-trial-eb-md-over-hd | reproduced | Under (a), TD and BD each exceed HD (p < 0.001) and TD against BD has p ≥ 0.79, for all three references (cell 70). |
| fig8b-md-in-dysgranular | blocked (data_missing) | No subregion or depth per cell. A small part is testable from Table 2 (problem 8). |
| fig9-waveforms-md-larger-broader | reproduced | All six means match, F = 7.84 and 159.73, and all four tests against HD pass (cell 73). |
| fig9b-gmm-clusters | reproduced | Every seed gives 76 or 77 of 102 HD and 109 of 115 MD; all tests pass (cell 75). |
| fig10a-isi-latency | partially_reproduced | HD is lowest and the tests hold in every recomputation, but no recomputation matches all three means. Only the deposited `isi_fwhmx` does (cell 77). |
| fig10a-burst-index | partially_reproduced | At the stated 6 ms, reading (b) passes the tests, but the means are 0.037, 0.034 and 0.072. The printed values need 12 ms (cell 79). |
| fig10b-theta-no-difference | reproduced | Welch p = 0.055 on the deposited per-cell strengths, as printed (cell 81). It cannot be recomputed from LFP. |
| fig10c-tuning-width | partially_reproduced | With the code's width in the first baseline, the tests hold and HD (109.38) and BD (140.2) match. TD (128.32) misses the lower limit of 128.55. Both half-height readings fail TD against HD (cell 83). |
| cluster-quality-no-difference | blocked (data_missing) | The full population is not deposited. MD against HD is testable but undecided: isolation distance p = 0.593 by t-test, 0.027 by Mann-Whitney (cell 86). |

**Archive check.** The Figshare API shows one version and one 197 MB zip, with the same id and md5 as `rsc.py`. The item description mentions no unselected cells, positions, LFP or histology. I did not open the zip. Its contents are known to me only from cell 89.

**Chance levels.** The paper's population thresholds (0.18, 0.15, 0.26) come from all recorded cells, so they cannot be rederived here. The mean deposited BD threshold over the WC-BD cells is 0.251, close to 0.26 (cell 47).

## B. Problems

1. **[affects a conclusion]** Cell 31, door-closed reading of no-hierarchy.
   - Every lemon-to-vanilla comparison set crosses trials d and e, and the headings are not corrected for the box's rotation between them. Cell 94 shows one cell with rotations of 270° and 0° in those trials.
   - The result is not credible: 37 or 38 of 71 HD cells appear hierarchical, against 0 of 75 in the baseline. The 3 TD cells found this way are equally uninterpretable.
   - The reading should be rerun relative to the box, as cell 37 does for the dark trials.

2. **[affects a conclusion]** Cell 13, `subgroups`, BC-TD (b).
   - The claims file asks for TD scores within the shuffle in "the three or more compartments that pass the Rayleigh criterion".
   - The code accepts any three compartments that pass both tests. A cell with four passing compartments and one high TD score is therefore admitted.
   - The strict count lies between 6 and 9 and is not shown. The share stays within tolerance only at 8 or 9.

3. **[affects a conclusion]** Cells 8 and 13, choice of measures.
   - The claims file specifies a boxcar (M1) and the vector length of spike headings (M3). The notebook uses the code's Gaussian and dwell-corrected length as its main set.
   - This is stated and well supported: all 217 cells pass selection with the deposited measures, against 34/67, 28/48 and 88/102 with the Methods wording (cell 7).
   - No single measure set puts both the WC-TD and WC-BD shares in tolerance. Deposited measures pass the first only, and boxcar scores with the code's length pass the second only.

4. **[affects a conclusion]** Cells 17, 54 and 56, medians.
   - Cell 8 promises the Methods wording as a variant, but the vector length medians are never computed from spike headings.
   - This could change fig2a-bc-td-single-compartments, whose only failure is the medians, and it bears on fig5b and fig5c.

5. **[affects a conclusion]** Cells 12 and 13, shuffle thresholds.
   - Whole-box 95% thresholds are applied to single compartments, which hold fewer spikes and so should have higher chance levels. The limitation is disclosed.
   - No sensitivity run uses per-compartment thresholds, although `null_curves` could supply approximate ones. The BC-TD and BC-BD counts could change.

6. **[affects a conclusion]** Cell 64, dwell times.
   - Relative to the box, the 2-box lemon compartment is not uniform: resultant length 0.143, p = 0.003 in seconds.
   - The claims file names the reference frame as open for fig6a but not for fig6b. The paper does not state it for either.
   - I kept "reproduced" because the criterion as written is met in camera coordinates.

7. **[affects a conclusion]** Cells 77 and 91, interspike intervals.
   - The stored densities use different grids by group: 101 points for 48 of 102 HD and 58 of 67 TD cells, but 1001 points for all 48 BD cells.
   - The match of `isi_fwhmx` to Table 3 only shows that the table was made from that column. It is not independent support.

8. **[does not affect a conclusion]** Cell 87, fig8b.
   - The notebook says cells cannot be assigned to subregions, but Table 2 lists some rats with a single site.
   - In those rats, 21 of 22 MD cells are dysgranular and all 5 HD cells are granular. This agrees in direction, but it covers 27 of 217 cells and is confounded with rat.

9. **[does not affect a conclusion]** `rsc.surrogate`, cell 11.
   - The segment length was tuned to match the vector length threshold only. The BD and TD thresholds come out about twice the deposited ones (1.93 and 2.16).
   - The KS results pass with both substitutes by wide margins. They are weak evidence, because a nearly flat mean null differs from almost any tuned curve.

10. **[does not affect a conclusion]** Cell 5. The recomputed vector length differs from the stored one by up to 0.039, with no explanation. It feeds only the variants. My synthetic test of `counts` recovered the input in 30 of 30 cases.

11. **[does not affect a conclusion]** Cells 17 and 41. The rule for a "counted" peak (positive, prominence at least 0.1) is the author's own, labelled a standard choice. Three BC-TD autocorrelograms have a secondary bump at 180° with prominence of 0.1 or more, excluded because the correlation is negative.

12. **[does not affect a conclusion]** Subgroup identity. The nine BC-TD cells are probably not exactly the paper's nine: their medians, TD scores and tuning widths differ, while the HD width matches exactly. The BC-BD widths also differ slightly.

13. **[does not affect a conclusion]** Cells 52 and 56. The cylinder group has 74 cells, not 73. Rat 911 contributes one cell assigned by map size alone. Dropping it gives 30/73 = 41.1%, within tolerance, but the medians still fail.

14. **[does not affect a conclusion]** Cell 66. Trials without egocentric results count as failures (14 and 6 cells in the two 1-box trials). The reference for the 50% distance shift is an assumption, and it was run three ways.

15. **[does not affect a conclusion]** Cell 9. The compartment order is attributed to `contest_v2.m` but never printed. The heading sign is weakly supported by the box (65% and 40%) and well supported by the cylinder (90% against 0%).

**Helper functions.** On synthetic inputs, `crosscorr`, `bd_score`, `td_score`, `vector_length`, `half_height_width`, `burst_index` and `welch_anova` behaved as expected. The V-test formula gives the paper's printed p values from its printed V. I found no training and test leakage and no invented data.

**Claims file.** I found no misreading of the paper. The one gap is the missing reference frame in fig6b.

## C. What I could not check

| Not checked | Output that would settle it |
|---|---|
| Door-closed reading of no-hierarchy | Trial d and e rotations per cell, and the counts recomputed relative to the box |
| Strict BC-TD reading (b) | The count with TD scores within the shuffle in every passing compartment |
| Medians under the Methods wording | Spike-heading vector length medians for BC-TD, arena and cylinder cells |
| Effect of whole-box thresholds | Subgroup counts with per-compartment surrogate thresholds |
| Compartment order, names, and the code's trough bins, kernel and 12 ms burst window | The relevant lines of `contest_v2.m`, `mapHD.m` and `tuningscore.m` |
| That no column holds a subregion, tetrode depth or subgroup label | The full list of table columns and the README text; cell 89 prints only name matches |
| The 0.039 vector length difference | The distribution of differences, with spike counts for the worst curves |
| The printed dark 1 against dark 2 TD score test (t = −0.36) | Per-cell TD scores for the three trials |
| Theta strength and egocentric results from raw data | Not possible with this deposit, which has no LFP or positions |

## End of run

20 turns, 4 minutes, $1.81 at API prices, result: success.
