# wijngaarden-2020 · verifier-1 · run 51862818340

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la;
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.github
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 23:14 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 25 23:23 ./.yarnrc
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat rsc_border.py; python3 - <<'E'
import json
nb=json.load(open('reproduce_wijngaarden_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('>>>',''.join(o['text'])[:7000])
        elif 'data' in o:
            print('>>>',''.join(o['data'].get('text/plain',''))[:5000],[k for k in o['data']])
        else: print('>>>',str(o)[:2000])
E
```

```
<persisted-output>
Output too large (57.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/736ec585-f678-41ab-9339-8fc945e32828/tool-results/bgu7z148e.txt

Preview (first 2KB):
"""Loading and measures for Dryad 8cz8w9gnj, version 89894 (van Wijngaarden, Babl & Ito 2020, eLife 9:e59816).

The deposit is one MATLAB file with one struct per rat. Each row is a neuron, each column a recording of that day.
Where each parameter comes from:

- CUT = 0.191, MIN_RATE = 0.5 Hz: criterion of fig1e-border-cell-fraction (Results, "RSC cells fire near the maze
  perimeter", last paragraph; Methods, "RSC border cells").
- MVL percentile above 0.95 in all regular sessions: Methods, "Border rate maps", last paragraph.
- Regular sessions: the files do not label them. ASSUMPTION: they are the two recordings whose rate maps give the
  deposited `spatialCorr`, which the archive describes as the correlation "between the spatial rate maps of the first
  and last regular recording session on a given day". `regular_pair` finds them from the data. On the seven days
  without a `spatialCorr` the day has two recordings, and both are taken.
- Border score: Methods, "MEC border cells" (field of at least 200 cm2 and at most 70% of the arena above 30% of the
  peak; b = (cM - dM) / (cM + dM)). Distances are divided by half the side of the arena, as in Solstad et al. (2008),
  the source the Methods cite.
- Boundary map axes: undocumented. ASSUMPTION: 17 angle nodes from -180 to 180 degrees (row 16 repeats row 0) and
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
wc wijngaarden-2020.yaml; head -c 45000 wijngaarden-2020.yaml
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/736ec585-f678-41ab-9339-8fc945e32828/tool-results/bz9xif9ce.txt

Preview (first 2KB):
  2297  18174 116896 wijngaarden-2020.yaml
# Claims for van Wijngaarden, Babl & Ito (2020), "Entorhinal-retrosplenial circuits for
# allocentric-egocentric transformation of boundary coding", eLife 9:e59816.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (JATS XML, PMC7609058), with
# the Methods and the legends of all figure supplements. The images of the figures were not
# available (no PDF was supplied), so numbers printed only inside a figure (the Venn counts of
# Figure 1, figure supplement 2C and the proportions of Figure 6B, for example) were not read.
#
# Dataset: the paper names one deposit for its raw data, Dryad doi:10.5061/dryad.8cz8w9gnj. Its
# title and its description on the archive (abstract, methods and usage notes, which name the
# deposited variables) were read; no data file was opened or listed. The criteria below follow
# the paper and were not fitted to that description.
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/736ec585-f678-41ab-9339-8fc945e32828/tool-results/bgu7z148e.txt",
 "allow_large": true
}
```

```
1	"""Loading and measures for Dryad 8cz8w9gnj, version 89894 (van Wijngaarden, Babl & Ito 2020, eLife 9:e59816).
2	
3	The deposit is one MATLAB file with one struct per rat. Each row is a neuron, each column a recording of that day.
4	Where each parameter comes from:
5	
6	- CUT = 0.191, MIN_RATE = 0.5 Hz: criterion of fig1e-border-cell-fraction (Results, "RSC cells fire near the maze
7	  perimeter", last paragraph; Methods, "RSC border cells").
8	- MVL percentile above 0.95 in all regular sessions: Methods, "Border rate maps", last paragraph.
9	- Regular sessions: the files do not label them. ASSUMPTION: they are the two recordings whose rate maps give the
10	  deposited `spatialCorr`, which the archive describes as the correlation "between the spatial rate maps of the first
11	  and last regular recording session on a given day". `regular_pair` finds them from the data. On the seven days
12	  without a `spatialCorr` the day has two recordings, and both are taken.
13	- Border score: Methods, "MEC border cells" (field of at least 200 cm2 and at most 70% of the arena above 30% of the
14	  peak; b = (cM - dM) / (cM + dM)). Distances are divided by half the side of the arena, as in Solstad et al. (2008),
15	  the source the Methods cite.
16	- Boundary map axes: undocumented. ASSUMPTION: 17 angle nodes from -180 to 180 degrees (row 16 repeats row 0) and
17	  26 distance nodes from 0 to 50 cm in steps of 2 cm (column 0 is constant over angle, the last two are empty).
18	- EMD ground distance: Euclidean distance between bins divided by 18.5 bins, found by matching the deposited scores.
19	- 8-connected fields: a standard choice (MATLAB's default); 4-connected is shown as a variant.
20	"""
[... 874 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p wijngaarden-2020.yaml | head -c 29000
```

```
# Claims for van Wijngaarden, Babl & Ito (2020), "Entorhinal-retrosplenial circuits for
# allocentric-egocentric transformation of boundary coding", eLife 9:e59816.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (JATS XML, PMC7609058), with
# the Methods and the legends of all figure supplements. The images of the figures were not
# available (no PDF was supplied), so numbers printed only inside a figure (the Venn counts of
# Figure 1, figure supplement 2C and the proportions of Figure 6B, for example) were not read.
#
# Dataset: the paper names one deposit for its raw data, Dryad doi:10.5061/dryad.8cz8w9gnj. Its
# title and its description on the archive (abstract, methods and usage notes, which name the
# deposited variables) were read; no data file was opened or listed. The criteria below follow
# the paper and were not fitted to that description.
#
# Code: the paper links no analysis code of its own. It links two tools. KiloSort is the spike
# sorter. EMDeBruijn (github.com/dkoslicki/EMDeBruijn, commit c745c94) is the wrapper of the
# FastEMD code used for the Earth Mover's Distance; RunEMDeBruijn.m and the FastEMD README, help
# text and first demo were read. They take the ground distance matrix as an input, so they do not
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "^ *- id:|^  id:|^[a-z_]+:" wijngaarden-2020.yaml
```

```
54:schema_version: 2
55:paper: doi:10.7554/elife.59816
56:claims:
59:- id: fig1e-null-cutoff
98:- id: fig1e-border-cell-fraction
129:- id: figs1-2d-emd-independent-of-rate
151:- id: figs1-2e-emd-against-distance
172:- id: figs1-2c-border-score-misses-cells
196:- id: fig1g-rate-not-different
220:- id: fig1h-spatial-correlation-higher
250:- id: figs1-3ab-waveforms-and-layers
269:- id: figs1-3c-independent-features
291:- id: figs1-3de-cluster-quality
312:- id: figs1-3g-low-speed-rate
335:- id: figs1-3fh-speed-uniform
357:- id: figs1-4g-novel-arena
385:- id: figs1-4ac-arena-shapes
408:- id: fig2c-new-field-at-wall
443:- id: fig2d-correlation-drops-with-wall
487:- id: fig2e-boundary-emd-rises-with-wall
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 408,930p wijngaarden-2020.yaml
```

```
- id: fig2c-new-field-at-wall
  statement: >-
    Border cells fire more around a wall added inside the arena than at the same place without it
    (1.58 against 1.19 Hz).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 1;
    Figure 2C
  quote: >-
    their firing rate inside a region-of-interest (ROI; 15 × 5 spatial bins) around the wall
    increased significantly in the added wall sessions (Regular: FR = 1.19 ± 0.13 Hz; Added wall:
    FR = 1.58 ± 0.21 Hz; Wilcoxon signed-rank test: z = −2.67, p=0.0076; n = 42 border cells
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = -2.67
    p: 0.0076
    n: 42 border cells
  expected:
  - quantity: median rate in the region of interest, regular sessions
    value: 1.19
    tolerance: 0.13
[... 503 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 931,1500p wijngaarden-2020.yaml
```

```
- id: figs3-1b-whisker-trimming-proportion
  statement: >-
    Trimming the whiskers does not change the proportion of RSC border cells (29 of 276 before, 23
    of 285 after, p = 0.32).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 3; Figure 3, figure supplement 1B
  quote: >-
    We did not observe a significant change in the proportion of border cells in RSC after the
    trimming of whiskers (intact whiskers: 29/276 cells classified as border cells, boundary EMD
    score = 0.183 ± 0.002; trimmed whiskers: 23/285 cells classified as border cells, boundary EMD
    score = 0.186 ± 0.005; change in proportion of border cells: z = 1.00, p=0.32, binomial test
  statistics:
  - test: binomial test
    statistic: z = 1.00
    p: 0.32
    n: 276 cells before and 285 after trimming
  criterion: >-
    A claim of absence, judged on the paper's test. Border cells are classified in the session
    before and in the session after trimming (EMD below the 1st percentile of the null and at least
[... 550 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1957,2060p wijngaarden-2020.yaml; sed -n 2270,2297p wijngaarden-2020.yaml; grep -c "^- id" wijngaarden-2020.yaml
```

```
- id: figs6-1c-walls-uniform-in-rsc
  statement: >-
    RSC border cells fire about equally at all four walls while MEC border cells favour some of
    them (coefficient of variation of rate over walls 0.103 against 0.458).
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 1; Figure 6A; Figure 6, figure supplement 1C
  quote: >-
    indicating allocentric representations of boundaries (two examples shown in Figure 6A ;
    variance between average FR near each wall: RSC, CV = 0.103 ± 0.004, MEC, CV = 0.458 ± 0.02;
    Wilcoxon ranksum test: z = −13.25
  statistics:
  - test: Wilcoxon rank-sum test
    statistic: z = -13.25
    p: 4.6e-40
  expected:
  - quantity: coefficient of variation over walls, RSC border cells
    value: 0.103
    tolerance: 0.004
  - quantity: coefficient of variation over walls, MEC border cells
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "border score|1st percentile|regular session|north|clockwise|contralateral|20 degree|20°|padded|percentile|rotat|average firing rate|preferred (firing )?d|entire recording|5 cm|5415|first and last|A-B|Moore|Dryad|Data avail" paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy,pandas;print('ok')"; ls docs 2>&1; for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8cz8w9gnj" "https://datadryad.org/api/v2/versions/89894/files" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8cz8w9gnj/versions"; do curl -sL -m 60 "$u" | head -c 9000; echo; echo ---; done
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,pandas;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
ls: cannot access 'docs': No such file or directory
{"_links":{"self":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.8cz8w9gnj"},"stash:versions":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.8cz8w9gnj/versions"},"stash:version":{"href":"/api/v2/versions/89894"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.8cz8w9gnj/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.8cz8w9gnj","id":55032,"storageSize":125211713,"relatedPublicationISSN":"2050-084X","title":"Entorhinal-retrosplenial circuits for allocentric-egocentric transformation of boundary coding","authors":[{"firstName":"Joeri","lastName":"van Wijngaarden","email":"[removed: an e-mail address]","affiliation":"Max Planck Institute for Brain Research","affiliationROR":"https://ror.org/02h1nk258","affiliations":[{"organization":"Max Planck Institute for Brain Research","identifier":"https://ror.org/02h1nk258"}],"orcid":"0000-0001-5208-665X"},{"firstName":"Susanne","lastName":"Babl","email":"[removed: an e-mail address]","affiliation":"Goethe University Frankfurt","affiliationROR":"https://ror.org/04cvxnb49","affiliations":[{"organization":"Goethe University Frankfurt","identifier":"https://ror.org/04cvxnb49"}],"orcid":"0000-0003-4818-2782"},{"firstName":"Hiroshi","lastName":"Ito","email":"[removed: an e-mail address]","affiliation":"Max Planck Institute for Brain Research","affiliationROR":"https://ror.org/02h1nk258","affiliations":[{"organization":"Max Planck Institute for Brain Research","identifier":"https://ror.org/02h1nk258"}],"orcid":"0000-0001-7726-0781"}],"abstract":"\u003cp\u003eSpatial navigation requires landmark coding from two perspectives, relying on view
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "drop edge|drop-edge|A-B-A|rotat|novel|darkness|Border rate maps|RSC border cells|MEC border cells|Animals? |rats? #|rat [0-9]|#[0-9]|Behavioral methods|regular session" paper/*.txt | cut -c1-6000 | head -c 60000 > $TMPDIR/p.txt; wc -c $TMPDIR/p.txt; grep -nE "Moore|A–B–|ABBA|cm bins|MATLAB|Rayleigh" paper/*.txt | cut -c1-200; awk 'length>0{print NR": "substr($0,1,90)}' paper/*.txt | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.7554-elife.59816.txt; for l in 47 55 63 65 67 69 79 91 99 101 103 109 115 123 131 133 137 139 175 ; do sed -n ${l}p $P; echo; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.7554-elife.59816.txt; sed -n '229p;235p;243,265p;279,293p' $P; grep -n -i "data avail\|availability" $P; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas 2>&1 | tail -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.7554-elife.59816.txt; sed -n '55p;63p;67,69p;79p;91p;99p;101p;103p;331,335p' $P
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.7554-elife.59816.txt; sed -n '109p;115p;123p;133p;137p;139p;33,39p' $P
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, rsc_border as rb
from scipy import stats
rng=np.random.default_rng(0)
m=np.ones((25,25))*.01
a=m.copy(); a[0]=1; a[1]=1; print('one-wall 2 rows (32 bins 800cm2)',rb.border_score(a))
b=m.copy(); b[rb.RING==0]=1; print('full ring',rb.border_score(b))
c=m.copy(); c[10:15,10:15]=1; print('centre',rb.border_score(c))
d=m.copy(); d[0]=1; print('1 row',rb.border_score(d))
# two fields
e=m.copy(); e[:2,:]=1; e[10:16,10:16]=1; print('wall+centre',rb.border_score(e))
# rayleigh false positives, kuiper FPR/power
fp=np.mean([rb.rayleigh(rng.uniform(-180,180,42))[2]<.05 for _ in range(4000)]); print('rayleigh FPR',fp)
u=lambda n:rng.integers(0,16,n)*22.5
print('kuiper FPR continuous',np.mean([rb.kuiper2(rng.uniform(0,360,42),rng.uniform(0,360,164))[2]<.05 for _ in range(4000)]),'binned',np.mean([rb.kuiper2(u(42),u(164))[2]<.05 for _ in range(4000)]))
x=np.r_[np.zeros(10),rng.integers(-3,4,17)*22.5]; print(rb.signed_rank(x))
from scipy.stats import norm
# paper checks
print('r .037,.42 n:', [ (n,2*stats.t.sf(.037*np.sqrt((n-2)/(1-.037**2)),n-2)) for n in (480,485)])
n1=664
from math import comb
print('paper kuiper V', 3.1e3/(41*149),'chance tuned both',.05**2)
# border fraction binomial: 206/927 vs 190/666, 543/6827 vs 485/5415
print(stats.chi2_contingency([[206,721],[190,476]])[1], stats.chi2_contingency([[543,6284],[485,4930]])[1])
# fisher r .265 (543) vs .17 (485)
z=(np.arctanh(.265)-np.arctanh(.17))/np.sqrt(1/540+1/482); print('fisher z',z,2*norm.sf(z))
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
one-wall 2 rows (32 bins 800cm2) 0.8573551263001487
full ring 0.923076923076923
centre -1.0
1 row 0.923076923076923
wall+centre 0.4333333333333333
rayleigh FPR 0.05025
kuiper FPR continuous 0.03575 binned 0.01125
(-0.9905113894648159, 0.32192422499400053)
r .037,.42 n: [(480, np.float64(0.41863433544679624)), (485, np.float64(0.41620871861457875))]
paper kuiper V 0.5074480275004092 chance tuned both 0.0025000000000000005
0.004896438206071467 0.05066833012279978
fisher z 1.592856984993222 0.11119227793896856
```

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import sys,json,re; sys.path.insert(0,'.')
import numpy as np, rsc_border as rb
from collections import Counter
nb=json.load(open('reproduce_wijngaarden_2020.ipynb'))
t=dict(re.findall(r'^\| (\S+) \| (tested|blocked.*?) \|',''.join(nb['cells'][0]['source']),re.M))
ids=re.findall(r'^- id: (\S+)',open('wijngaarden-2020.yaml').read(),re.M)
print(len(ids),set(ids)^set(t),Counter(t.values()))
from scipy.ndimage import label
def perfield(m):
    lab,n=label(m>.3*m.max(),np.ones((3,3))); r=[]
    for k in range(1,n+1):
        f=lab==k
        if 200<=f.sum()*16 and f.sum()<=437.5:
            d=(rb.RING[f]+.5).mean()/12.5; r+=[(f[w].mean()-d)/(f[w].mean()+d) for w in (np.s_[0],np.s_[-1],np.s_[:,0],np.s_[:,-1])]
    return max(r) if r else np.nan
e=np.full((25,25),.01); e[:2]=1; e[10:16,10:16]=1
print('union dM',rb.border_score(e),'per-field dM',perfield(e))
print('wrap(180)',rb.wrap(180),'min(1,nan)',min(1.0,float('nan')))
print('cells needed for 8.1%',.081*6827,'; days w/o spatialCorr: border',543-479,'of',6827-6370,'incl. silent; on 7 days',84+56+75+87+44+37+51)
E
$TMPDIR/v/bin/python $TMPDIR/u.py
```

```
71 set() Counter({'blocked, data missing': 43, 'blocked, metadata insufficient': 17, 'tested': 11})
union dM 0.4333333333333333 per-field dM 0.8573551263001487
wrap(180) -180 min(1,nan) 1.0
cells needed for 8.1% 552.987 ; days w/o spatialCorr: border 64 of 457 incl. silent; on 7 days 434
```

**Agent**

## Verification, round 1: doi:10.7554/elife.59816 (Dryad 8cz8w9gnj, version 89894)

The claims file has 71 claims. The notebook tests 11 and blocks 60 (43 data missing, 17 metadata insufficient), and its ids match the claims file. I did not open the data or re-run the notebook. I ran helper functions on synthetic inputs and queried the Dryad API.

### A. Outcomes

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-border-cell-fraction | not_reproduced (provisional, B1) | Cell 13: 543 of 6827 = 7.95%, below the 8.1% bound. The total (limit 5956.5) and the count (limit 533.5) are also too high. Every reading run is below 8.1%, but B1 describes one not run that could move this to partial. |
| figs1-2d-emd-independent-of-rate | reproduced | Cell 15: border cells r = 0.028, p = 0.51. The first, last and per-recording-rate variants all have p > 0.3. |
| figs1-2e-emd-against-distance | partially_reproduced | Cell 17: Pearson 0.265 to 0.297 and Spearman 0.220 to 0.262. All are positive with p < 1e-6 and outside 0.153 to 0.187. |
| figs1-2c-border-score-misses-cells | reproduced (provisional, B2) | Cell 19: 44.9% pass in either session and 25.2% in both, against a bound of 50%. The "either" result is close to the bound, and the score departs from the criterion. |
| fig1g-rate-not-different | reproduced (depends on reading) | Cell 21: p = 0.374, or 0.738 against other cells at 0.5 Hz or more. With border cells defined by the rate in each recording, p = 0.032 (B5). |
| fig1h-spatial-correlation-higher | partially_reproduced | Cell 23: border median 0.519 is within tolerance and p = 3.5e-150. The other cells' median of 0.192 is below 0.197, and 0.196 in the most favourable variant. |
| figs4-1a-egocentric-fraction | reproduced | Cell 25: 206 of 543 = 37.9%, within 35.3 to 43.1%. The 31.0% variant requires tuning in manipulated sessions too, which the paper does not ask. |
| figs4-1a-tuned-cells-with-distance | not_reproduced | Cell 27: 22.2% and 22.6%, below 25.65%. The counts of 927 and 912 exceed 732.6. |
| fig4j-distance-tuning | reproduced | Cell 29: the peak is at 2 or 4 cm, 51 to 79% prefer 10 cm or less, and 6 to 22% prefer 10 to 20 cm, for every map and both steps. |
| fig4i-hemispheric-bias | partially_reproduced | Cell 31: the mean and first maps meet the criterion (left -127 and -134, right 40 and 40; the -134 is on the limit as printed). In the last map the left Rayleigh p is 0.059 and only 50% are contralateral. The side also rests on an assumed axis (B3). |
| fig4g-border-cells-keep-direction | reproduced (conditional on session identification) | Cell 33: A to B1 p = 0.077 against alpha 0.013, and rotated back -90 degrees, p = 0.0008. The A to B1 median is -22.5 degrees, not 0, with n = 27 against 31 (B4). |

**Blocked claims**

The API lists one version and one file, `data_share.mat`, whose SHA-256 matches the notebook's. The usage notes name only per-neuron summary variables. They mention no session labels, spike times, trajectories, MEC cells, S1 cells or inactivation data.

| Claims | My outcome | Reason |
|---|---|---|
| 43 marked data missing | blocked, data_missing | Agreed. Parts of figs4-1d, figs6-1c, figs6-1d, fig6b and fig4h can be computed (B7). |
| 17 marked metadata insufficient | blocked, metadata_insufficient | Agreed that no label exists, but the notebook did not try to narrow down the sessions as it did for rotation (B6). |

### B. Problems

1. **[affects a conclusion] `regular_pair`, `cells`, cell 13: days without a `spatialCorr`.**
   - Seven two-recording days (434 neurons) have no `spatialCorr`, and the code treats both recordings as regular.
   - The archive defines `spatialCorr` as the correlation of the first and last regular session. A missing value therefore suggests that only one session was regular, for example before and after whisker trimming, or familiar and novel.
   - The assumption is stated, but this contrary evidence is not discussed, and "only the first recording is regular" was not run.
   - These days hold 64 of the 543 border cells. Only 10 more (553) would bring the percentage to 8.1% and change fig1e to partially reproduced.
   - Leaving out neurons without a value gives 479 of 6370 = 7.52%, which does not answer the question.

2. **[affects a conclusion] `border_score`, cell 19: distance pooled over fields.**
   - The criterion takes dM as the mean distance "of the field's bins". The code averages over all accepted fields together, and the docstring does not say so.
   - On a synthetic map with a wall field and a central field, the pooled version scores 0.43 (fails) and the per-field version 0.86 (passes).
   - The per-field version can raise the "either" figure of 44.9%, possibly past 50%. Pooling may be closer to Solstad et al., but then it should be a stated reading beside the other.

3. **[affects a conclusion] Cells 30, 31 and 9: which row is straight ahead.**
   - Row 8 as zero was chosen partly because it gives the printed means. Of the eight conventions shown, only that one puts both means in tolerance.
   - The notebook says the means are the weaker test but does not say that the contralateral share, which the criterion requires, depends on the same choice.
   - Cell 9 raises a doubt. The bins near the wall that are most often empty are rows 5 to 8. A rat's head is unlikely to be within 8 cm of a wall directly behind it, so these rows may be "behind", not "ahead". This is my inference from the counts.
   - The hemispheric difference and the mean and first map Rayleigh and Kuiper results do not depend on the axis.

4. **[affects a conclusion] Cells 8 and 33: identifying the rotation sessions.**
   - Using recordings 1 and 2 of rat 167 is reasonable, and it was not chosen from the tested measure.
   - Other rats were tested only pooled over days, so rotation on a few days of rats 97, 246 or 247 would be hidden.
   - The paper counts 384 cells in the rotation data and rat 167 has 315, so some of the paper's cells are probably elsewhere.
   - The test is weak: even from A to A', only 37% of cells stay within one row.

5. **[affects a conclusion] Cell 21: fig1g changes with an open reading.**
   - The rate reading left open in fig1e gives p = 0.032 under (b).
   - The Figure 1G legend supports the day average for the compared rate, not for the selection. The dependence must be stated with the outcome.
   - Pooling also hides opposite effects: rat 293 z = -4.87 and rat 294 z = 3.49.

6. **[does not affect a conclusion] Cell 7: session types not pursued.**
   - Methods say only the drop-edge experiment used A-B-A'. That makes the 21 three-recording days (rats 224, 293, 294) candidates for the drop-edge claims.
   - By my subtraction they hold about 112 border cells, against 25 in the paper, so they cannot all be drop-edge days.
   - The seven days in item 1 are candidates for trimming or a novel room. The block stands, but this belongs in the notebook.

7. **[does not affect a conclusion] Cell 36: figs4-1d is partly testable.**
   - Reading (a), a cut-off of 0.191 for every template, needs only the deposited maps. The notebook runs it on 80 neurons, and 6, 62, 76, 77 and 73 pass for rings 0 to 4.
   - That contradicts the claim under reading (a), probably because a fixed cut-off does not suit inner rings. Reading (b) needs spike trains.
   - The overlap with the original border cells, which the criterion asks for, is not reported.

8. **[does not affect a conclusion] Cell 21: medians or means.** The notebook's medians are about 1.6 Hz and its means 2.68 and 2.91 Hz. The paper's 2.97 and 3.25 Hz, which it calls medians, look like means. This should be noted.

9. **[does not affect a conclusion] Cell 29: far peak.** 57 of 543 cells peak in the last distance column, about 46 cm. The notebook calls this area the least visited, but shows no occupancy. These cells also raise the correlation in cell 17, which is 0.112 for cells preferring 20 cm or less.

10. **[does not affect a conclusion] Small code points.**
    - In `cells`, Python's `min` ignores a NaN in second place, so a missing egocentric percentile in the last recording could count as tuned. There are at most 6 such values.
    - `wrap` sends +180 to -180, so half-turns all count as negative in the signed-rank test.
    - `kuiper2` is conservative on 16-bin angles (false positive rate about 0.01 at 0.05).

11. **[does not affect a conclusion] Claims file.** I found no misreading of the paper in the tested claims. Two criteria rest on interpretation, and the file says so for the first: "fewer than half" for "a small fraction", and the sign convention in fig4i, which is derived from the paper's own contralateral conclusion.

**Chance levels.** The paper's are the 1st percentile for EMD and the 95th for tuning. The notebook states 0.25% for tuning in two independent recordings, which is correct. It gives no chance level for the EMD selection.

**What held up.** The regular pair is well identified where `spatialCorr` exists: at least 99.9% of neurons match on every day, against at most 4.5% for the next pair. All tested numbers derive from the loaded file, and there is no train/test step that could leak.

### C. What I could not check

| Not checked | Output that would settle it |
|---|---|
| Whether fig1e becomes partial | Border count and percentage with only recording 0 as regular on the seven days, and the cells passing in each recording there |
| Whether the border-score claim holds | Pass rates with dM computed per field, "either" and "both" |
| Which row is ahead | Share of empty bins by angle row and distance, for all rows, set against each convention's contralateral share |
| Whether fig4i depends on a few cells | Contralateral share under all eight conventions and for each rat |
| Whether rotation occurs in other rats | The four-turn map correlation for each day and recording, in every rat with four or more recordings |
| Whether wall, object or drop-edge days can be found | Per-day maps of bins where no neuron fired, for each recording, and border cell counts on three-recording days |
| Arena size, which the 16 cm² bins and the 2 cm step assume | Visited extent of the spatial maps by day (the paper used 50, 100 and 120 cm arenas) |
| Why the file has 6827 neurons and the paper 5415 | Probably not resolvable from the deposit; counts by rat and day under each candidate exclusion would help |

## End of run

19 turns, 3 minutes, $1.39 at API prices, result: success.
