# montero-crespo-2020 · verifier-1 · run 52179364457

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c $(find . -type f -size +0 -not -name '*.png' | head -50)
```

```
./ca1.py
./paper/10.7554-elife.57013.txt
./paper/10.7554-elife.57013.supp-elife-57013-supp1.pdf
./reproduce_montero_crespo_2020.ipynb
./montero-crespo-2020.yaml
  25522 ./ca1.py
 106671 ./paper/10.7554-elife.57013.txt
 714695 ./paper/10.7554-elife.57013.supp-elife-57013-supp1.pdf
 272075 ./reproduce_montero_crespo_2020.ipynb
  77884 ./montero-crespo-2020.yaml
1196847 total
```

**Agent calls Bash**

```bash
cat montero-crespo-2020.yaml | head -c 40000
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/393178c2-61b6-445b-9cb3-6cf394dfff72/tool-results/bwzpcfpb6.txt

Preview (first 2KB):
# Claims for Montero-Crespo et al. (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
# themselves were not opened.
#
# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
#
# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat montero-crespo-2020.yaml | tail -c +40001
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/393178c2-61b6-445b-9cb3-6cf394dfff72/tool-results/bl0t05qa1.txt

Preview (first 2KB):
p < 0.001 in the stated direction; partially reproduced when two or
    three are.
- id: fig2f-ss-shapes-same-across-layers
  statement: The shapes of SS do not differ between layers.
  source: Results, Shape of the synaptic junctions, paragraph 1; Figure 2f; Supplementary file 1J
  quote: No differences could be observed in the case of SS
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - test: chi-squared
    p: 0.001
    p_relation: ">"
    n: 1,131 SS
  criterion: A claim of absence, judged on the paper's chi-squared test at p < 0.001. Following the
    procedure of the legend of Supplementary file 1C, the table of the five layers by four shapes, then
    pairwise 2x2 tests per shape. Reproduced when none is significant and not reproduced when one is.
- id: horseshoe-more-in-ss
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat ca1.py
```

```
"""Load the synapses of EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5 (human hippocampal CA1, FIB/SEM) and
test them as Montero-Crespo et al. (2020) do. Both datasets are read in version v1, the only published
one (ebrains:6hre-f2y/v1 and ebrains:nrfb-7n5/v1).

Where the parameters come from. "Claims" is claims/montero-crespo-2020.yaml, whose header cites the paper.

- AREA, LINEAR, ZFAC: shrinkage factors 0.933, 0.966 and 0.901 (Methods, FIB/SEM technology; claims, C).
- P_SUBJECT 0.05, P_SYNAPSE 0.001: Methods, Statistical analysis (claims, U).
- PRINTED: rows of Supplementary files 1P to 1T, for comparison and for reading (b) of the volume.
- Shape and target names: the Spanish tags of the files, read as the paper's categories (Methods,
  Classification of synapses): macular, herradura (horseshoe-shaped), perforada (perforated), fragmentada
  (fragmented); head and neck (spine), "shaft espinoso" (spiny shaft), shaft (aspiny shaft). That a plain
  "shaft" is an aspiny one is checked against Supplementary file 1B in the notebook.
- The F, G and K functions: spatstat's defaults for three dimensions, reimplemented here (see `fgk`). The paper
  names spatstat and gives no settings (Methods, Morphological and spatial measurements).
- The counting frame of the stratum radiatum stacks, which the files lack: an assumption, made in the notebook.
  The paper says only that an unbiased counting frame was used (Results, Synaptic density, paragraph 1).
"""
import base64
import io
[... 472 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - > nb.txt <<'E'
import json
nb=json.load(open('reproduce_montero_crespo_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}');print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out');print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]) or o.get('traceback',[])))
E
wc nb.txt; head -c 45000 nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/393178c2-61b6-445b-9cb3-6cf394dfff72/tool-results/bo1hwtwko.txt

Preview (first 2KB):
  2158  17781 136109 nb.txt

##### [0] markdown
# Reproducing Montero-Crespo et al. (2020) from EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5

Paper. Montero-Crespo M, Dominguez-Alvaro M, Rondon-Carrillo P, Alonso-Nanclares L, DeFelipe J, Blazquez-Llorca L (2020).
Three-dimensional synaptic organization of the human hippocampal CA1 field. *eLife* 9:e57013.
[doi:10.7554/eLife.57013](https://doi.org/10.7554/eLife.57013). The claims file was written from the open access
text in PubMed Central (PMC7375818) with Supplementary file 1.

Datasets. [EBRAINS:6HRE-F2Y](https://doi.org/10.25493/6HRE-F2Y), version v1 (superficial pyramidal layer and stratum
radiatum), and [EBRAINS:NRFB-7N5](https://doi.org/10.25493/NRFB-7N5), version v1 (stratum oriens, deep pyramidal layer and
stratum lacunosum-moleculare). The paper cites these two DOIs. Version v1 is the only published version of each, and
so also the newest.

Terms. AS and SS are asymmetric and symmetric synapses, SAS the synaptic apposition surface. Layers are SO (stratum oriens),
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "montero-crespo-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Montero-Crespo et al. (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
2	# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
7	# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
8	# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
9	# themselves were not opened.
10	#
11	# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
12	# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
13	#
14	# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
15	# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
16	# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
17	# AB3), 18 stacks, with numbers of asymmetric and symmetric synapses, sizes and spatial distribution.
18	# NRFB-7N5 is described as the deep pyramidal layer, stratum oriens and stratum lacunosum-moleculare
19	# of 5 autopsies, 3 stacks per case and region, with numbers, densities, sizes, 3D positions and
20	# postsynaptic targets. The paper used 5 cases in every layer, so by these descriptions 12 of its 75
[... 1372 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Montero-Crespo et al. (2020) from EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5
4	
5	Paper. Montero-Crespo M, Dominguez-Alvaro M, Rondon-Carrillo P, Alonso-Nanclares L, DeFelipe J, Blazquez-Llorca L (2020).
6	Three-dimensional synaptic organization of the human hippocampal CA1 field. *eLife* 9:e57013.
7	[doi:10.7554/eLife.57013](https://doi.org/10.7554/eLife.57013). The claims file was written from the open access
8	text in PubMed Central (PMC7375818) with Supplementary file 1.
9	
10	Datasets. [EBRAINS:6HRE-F2Y](https://doi.org/10.25493/6HRE-F2Y), version v1 (superficial pyramidal layer and stratum
11	radiatum), and [EBRAINS:NRFB-7N5](https://doi.org/10.25493/NRFB-7N5), version v1 (stratum oriens, deep pyramidal layer and
12	stratum lacunosum-moleculare). The paper cites these two DOIs. Version v1 is the only published version of each, and
13	so also the newest.
14	
15	Terms. AS and SS are asymmetric and symmetric synapses, SAS the synaptic apposition surface. Layers are SO (stratum oriens),
16	dSP and sSP (deep and superficial stratum pyramidale), SR (stratum radiatum) and SLM (stratum lacunosum-moleculare).
17	Tests are chi-squared, Mann-Whitney (MW), Kolmogorov-Smirnov (KS), and one-way ANOVA with Tukey's tests.
18	
19	Rule for missing data. Planned before any claim was tested, with two details added after the results were seen: the count of
20	directions in `shaft-types-as-ss` is applied to those that can be tested, and the skewness claims take SR from the two stacks that have SAS. The datasets hold 63 of the paper's 75 stacks, and targets and shapes for three of five layers. A
[... 2139 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import yaml,re
c=yaml.safe_load(open('montero-crespo-2020.yaml'))['claims']
t=open('paper/10.7554-elife.57013.txt').read()
n=lambda s:re.sub(r'[\s]+','',s)
T=n(t);print(len(c))
for x in c:
    for f in re.split(r'\.\.\.',x.get('quote','')):
        if n(f) and n(f) not in T: print(x['id'],'|',f.strip())
E
python3 $TMPDIR/q.py
which pdftotext; python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import numpy,scipy,pandas,fsspec,requests;print('ok')"
grep -n -i "spatstat\|envelope\|CSR\|artifact\|shrink" paper/*.txt | cut -c1-1800
for d in 4cbea39a-abf0-4838-920b-63bf217ace57 99faade4-eb61-4007-8ed1-14a5a9392463; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$d?limit=1000" | python3 -c "
import json,sys
o=json.load(sys.stdin)['objects']
print(len(o))
for x in o: print(x['bytes'],x['name'])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy pandas fsspec requests pypdf aiohttp 2>&1 | tail -2
cd - >/dev/null
$TMPDIR/v/bin/python - <<'E'
import pypdf,os
r=pypdf.PdfReader('paper/10.7554-elife.57013.supp-elife-57013-supp1.pdf')
open(os.environ['TMPDIR']+'/s.txt','w').write('\n'.join(f'=== {i+1}\n'+p.extract_text() for i,p in enumerate(r.pages)))
E
wc $TMPDIR/s.txt; grep -n "Supplementary\|=== " $TMPDIR/s.txt | cut -c1-140 | head -120
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,os;sys.path.insert(0,'
import numpy as np,ca1,pandas as pd
rng=np.random.default_rng(0)
size=np.array([8000.,6000,5000]);lo=np.zeros(3)
r=np.linspace(0,np.sqrt((size**2).sum())/2,128)
ax=[size[i]*(np.arange(16)+.5)/16 for i in range(3)]
grid=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3)
F=[];G=[];K=[]
for _ in range(60):
    f,g,k=ca1.fgk(size*rng.random((200,3)),lo,size,r,grid);F.append(f);G.append(g);K.append(k)
lam=200/size.prod()
th=1-np.exp(-lam*4/3*np.pi*r**3)
for i in (5,10,14,18,22): print(round(r[i]),[round(float(x),3) for x in (np.mean(F,0)[i],np.mean(G,0)[i],th[i],np.mean(K,0)[i]/(4/3*np.pi*r[i]**3))])
# thinned hardcore & cluster tests
box=np.c_[lo,size]
print(ca1.csr_test((size*rng.random((200,3)),box,1)))
par=size*rng.random((25,3)); cl=np.clip(par[rng.integers(0,25,200)]+rng.normal(0,300,(200,3)),1,size-1)
print({k:v for k,v in ca1.csr_test((cl,box,2)).items() if k in 'FGK' or k in('short','G_side','K_side')})
# hardcore 350nm
p=[]
while len(p)<200:
    q=size*rng.random(3)
    if all(((q-x)**2).sum()>350**2 for x in p):p.append(q)
print({k:v for k,v in ca1.csr_test((np.array(p),box,3)).items() if k in 'FGK' or k in('short','G_side','K_side')})
print('mw',ca1.mw([1,2,3],[4,5,6]),ca1.mw([1,2,3,4,5],[6,7,8,9,10]))
print(ca1.chi2([[93,503],[43,455]]),ca1.chi2([[9,1767],[36,2207]]))
t=pd.DataFrame({'spine':'spine','number':[1.,2,3,4,5],'type':['AS','SS','AS','SS','AS'],'tags':['head;comparte espina sym 2','head','head; dos cabezas 4','head','head;comparte espina asym 99 fuera cf']})
print(ca1.spines(t))
print(ca1.parse_tags('macular; head'),ca1.parse_tags('macular;shaft espinoso'),ca1.parse_tags('perforada;Head'))
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

Result: not kept, because it reads the paper's text.

```
220 [0.036, 0.036, 0.037, 1.023]
440 [0.259, 0.251, 0.257, 0.976]
616 [0.561, 0.553, 0.558, 0.995]
792 [0.826, 0.821, 0.824, 0.99]
968 [0.959, 0.958, 0.958, 1.001]
{'n': 200, 'short': False, 'F': np.float64(0.0078125), 'F_from': np.float64(132.05125851376712), 'F_to': np.float64(132.05125851376712), 'F_side': 'below', 'G': np.float64(0.0), 'G_from': nan, 'G_to': nan, 'G_side': '', 'K': np.float64(0.0), 'K_from': nan, 'K_to': nan, 'K_side': '', 'null': np.float64(0.5959595959595959)}
{'short': False, 'F': np.float64(0.953125), 'G': np.float64(0.984375), 'G_side': 'above', 'K': np.float64(0.3359375), 'K_side': 'above'}
{'short': False, 'F': np.float64(0.0), 'G': np.float64(0.0234375), 'G_side': 'below', 'K': np.float64(0.03125), 'K_side': 'below'}
mw 0.1 0.007936507936507936
0.0005026759484840545 0.0010161208771604674
{'spines': 4, 'several synapses': 2, 'single AS': 1, 'single SS': 1, 'spines (heads joined)': 3, 'several heads': 1}
('macular', 'head') ('macular', 'spiny') ('perforated', None)
```

**Agent**

The helper functions behave correctly on synthetic data. Next I'm checking the printed tables and whether the paper's own values reproduce the near-miss tests on the layers held.

**Agent calls Bash**

```bash
sed -n 34,75p $TMPDIR/s.txt; sed -n 181,296p $TMPDIR/s.txt; sed -n 494,510p $TMPDIR/s.txt
```

```
=== 2
2 
 
 
Supplementary file 1B. 
Postsynaptic target information in all layers of CA1. More detailed information on axospinous 
synapses can be found in Supplementary file 1I. AS: asymmetric synapses; dSP: deep part of 
stratum pyramidale; SLM: stratum lacunosum-moleculare; SO: stratum oriens; SR: stratum 
radiatum; SS: symmetric synapses; sSP: superficial part of stratum pyramidale. 
  
 SO dSP sSP SR SLM Totals 
Axospinous AS 1,359 (76.48%) 1,788 (81.16%) 2,184 (87.61%) 1,278 (78.36%) 760 (56.80%) 7,369 (78.04%) 
On the head 1,354 1,784 2,178 1,273 759 7,348 
On the neck 5 4 6 5 1 21 
Axospinous SS 9 (0.51%) 37 (1.68%) 17 (0.68%) 6 (0.37%) 31 (2.32%) 100 (1.06%) 
On the head 7 30 11 5 29 82 
On the neck 2 7 6 1 2 18 
Axodendritic AS 259 (14.58%) 202 (9.17%) 131 (5.25%) 188 (11.53%) 300 (22.42%) 1,080 (11.44%) 
On spiny shafts 165 107 82 95 81 530 
On aspiny shafts 94 95 49 93 219 550 
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 607,1015p $TMPDIR/s.txt
```

```
=== 20
19 
 
STRATUM ORIENS 
 AB1 AB2 AB3 AB4 M17 
No. AS 399 961 446 346 496 
No. SS 20 48 40 15 43 
% AS 95.23% 95.24% 91.77% 95.84% 92.02% 
% SS 4.77% 4.76% 8.23% 4.16% 7.98% 
CF volume (µm3) 1,085 1,281 1,126 1,308 1,422 
Density AS/µm3 
(mean±SD) 0.37±0.04 0.75±0.16 0.40±0.11 0.27±0.06 0.35±0.05 
Density SS/µm3 
(mean±SD) 0.02±0.00 0.04±0.01 0.03±0.02 0.01±0.01 0.03±0.01 
Density AS+SS/µm3 
(mean±SD) 
0.39± 
0.04 
0.78± 
0.17 
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1015,1329p $TMPDIR/s.txt; sed -n 1369,1455p $TMPDIR/s.txt
```

**Agent calls Bash**

```bash
sed -n '76,90p;263,300p;639,645p' paper/10.7554-elife.57013.txt | cut -c1-3500; grep -n -i "tag\b\|\"Tags\"\|tags" nb.txt ca1.py | head -40
```

```
=== 26
25 
 
STRATUM RADIATUM 
 AB1 AB2 AB3 AB4 M17 
No. AS 647 897 1048 572 672 
No. SS 25 24 39 42 42 
% AS 96.28% 97.39% 96.41% 93.16% 94.12% 
% SS 3.72% 2.61% 3.59% 6.84% 5.88% 
CF volume (µm3) 1,310 1,075 1,176 1,085 1,362 
Density of  AS/µm3 
(mean±SD) 
0.50±0.03 0.83±0.10 0.87±0.17 0.53±0.11 0.49±0.04 
Density of SS/µm3 
(mean±SD) 
0.02±0.01 0.02±0.02 0.03±0.02 0.04±0.01 0.03±0.01 
Density of AS+SS/µm3 
(mean±SD) 
0.52± 
0.03 
[... 382 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import sys;sys.path.insert(0,'
import ca1,numpy as np
P=ca1.PRINTED
A={'SO':([93342.82,73718.73,94969.69,107520.65,84635.58],[70229.23,61411.26,139459.24,88163.18,68925.38]),
'dSP':([92722.75,81061.6,97161.24,101859.21,94678.63],[67643.28,72582.05,91389.02,69230.11,77574.95]),
'sSP':([70955.73,78494.59,81458.42,120382.77,103428.73],[42279.64,44082.07,73446.84,76579.79,64714.08]),
'SR':([76444.31,72546.21,72385.57,105184.59,100176.82],[52100.88,41303.2,53992.48,64738.8,86398.68]),
'SLM':([88303.06,98697.11,76680.19,112152.43,89394.31],[47017.73,72916.74,61925.95,53253.73,59848.75])}
def m(keep):
    o=[]
    for ty,j in(('AS',0),('SS',1)):
        r=[]
        for i,c in enumerate(ca1.CASES):
            ls=[l for l in A if keep(l,c)]
            w=[P[ty][l,c] for l in ls];r.append(np.average([A[l][j][i] for l in ls],weights=w))
        o.append(r)
    print(np.round(o),ca1.mw(*o))
m(lambda l,c:True); m(lambda l,c:l!='SR' and not(l=='sSP' and c in('AB4','M17')))
m(lambda l,c:not(l in('sSP','SR') and c in('AB4','M17')))
for s in range(110,136,3): print(s,round(100*s/2617,2),'%.2g'%ca1.chi2([[281,3849],[s,2617-s]]))
print(ca1.chi2([[281,3849],[88,2592]]))
E
$TMPDIR/v/bin/python $TMPDIR/u.py
$TMPDIR/v/bin/python - <<'E'
import json,re
nb=open('nb.txt').read().split('\n')
s=[l for l in nb if re.match(r'\| \S+ \| (tested|blocked)',l)]
print(len(s),sum('blocked' in l for l in s))
E
```

```
[[ 81263.  79295.  82456. 109558.  96085.]
 [ 55387.  62896.  81589.  66244.  69386.]] 0.031746031746031744
[[ 82538.  80845.  85949. 106158.  90313.]
 [ 55978.  65111.  87602.  62861.  66594.]] 0.05555555555555555
[[ 81263.  79295.  82456. 106158.  90313.]
 [ 55387.  62896.  81589.  62861.  66594.]] 0.031746031746031744
110 4.2 8.4e-06
113 4.32 2.2e-05
116 4.43 5.5e-05
119 4.55 0.00013
122 4.66 0.0003
125 4.78 0.00064
128 4.89 0.0013
131 5.01 0.0027
134 5.12 0.005
3.631530671787141e-10
59 10
```

**Agent**

## A. Outcomes

My tally over the 59 claims is 12 reproduced, 30 partially_reproduced, 7 not_reproduced and 10 blocked. "Missing layers" means sSP and SR have no target or shape tags, or SR has no usable SAS. "Cap" is the notebook's cell 0 rule: at most partially reproduced when layer-level parts cannot be evaluated.

| Claim | Outcome | Reason |
|---|---|---|
| link-per-case-counts | partially_reproduced | 18 of 21 held case-layer pairs are within 10%, 15 of them exact. The three SR pairs fail on SS (+31 to +71%), and AB2 also fails on AS (cell 25). |
| fig1b-layer-thickness | blocked (data_missing) | No light microscopy files in either archive listing. |
| figs1-2-neuropil-over-90 | blocked (data_missing) | Same. |
| sup1a-neuropil-neurons-by-layer | blocked (data_missing) | Same. |
| synapse-counts | blocked (data_missing) | 12 of 75 stacks are absent, so the totals cannot be formed. |
| density-overall | reproduced | 0.636 under (a). 0.698 under (b) without SR, or 0.702 with SR from (a). Expected 0.67 ± 0.067. |
| fig2a-density-by-layer | partially_reproduced | Order and both stated pairs hold. Under (b), sSP is 1.14 (out of tolerance) and dSP-sSP also differs. (a) passes everything, but SO passes by 0.0003, and (a) omits the paper's artifact correction (B2). |
| figs2-1-random-distribution | not_reproduced | All three functions stay inside the envelope in 1 of 62 stacks. At short range it is also 1 of 62, against 0.725 for random patterns (cell 38). |
| fig2b-intersynaptic-distance | reproduced | Under (a), sSP is 591 and SO 760 nm. They are the extremes and the only pair that differs (p = 0.004). (b) and (c) agree. |
| density-distance-correlation | reproduced | Per subject and layer R² = 0.885, per layer 0.906, negative slope. |
| fig2c-as-ss-ratio | partially_reproduced | p = 4e-39, AS above 85% everywhere and SLM highest in SS. sSP (2.83%) and SR (5.12%) are out of tolerance. |
| fig2c-ss-more-in-slm | reproduced | SLM is higher in all four tests, largest p = 3.9e-9. |
| fig2c-as-lower-in-dsp | partially_reproduced | sSP holds (p = 5e-16). SR gives p = 0.005 and depends on the assumed frame (B1). |
| sup1b-most-synapses-on-spines | partially_reproduced | Spines hold more than half in the three held layers, and SLM is highest on shafts (40.81%). The pooled shaft share is 25.75% against 20.90%. sSP is untestable. |
| sup1b-spiny-over-aspiny-shafts | partially_reproduced | Directions and p < 0.001 hold in SO, dSP and SLM. sSP and SR are missing. |
| fig5-axospinous-as-most-abundant | not_reproduced | Axospinous AS rank first everywhere. In dSP, SS on shafts (224) exceed AS on shafts (202), so the stated ranks fail. Three of four values are out of tolerance. |
| sup1c-axodendritic-more-in-slm | partially_reproduced | All four testable comparisons are significant and both values fit (22.58%, 18.23%). The other four are missing. |
| sup1c-ssp-axospinous-as | blocked (data_missing) | Needs sSP targets, but see B3. |
| sup1d-so-against-dsp | partially_reproduced | Axodendritic AS holds (p = 3.5e-8). Axospinous AS does not (p = 0.0275). |
| sup1c-axospinous-ss-dsp-slm | blocked (data_missing) | Four of six comparisons are missing. The testable two are split: SLM-SO p = 8.5e-6, dSP-SO p = 0.00102. |
| fig4l-as-prefer-spines | partially_reproduced | Spines dominate, heads are at least 99.6%, and SLM fits. The pooled value is 16.36% against 12.78%. |
| fig4m-ss-prefer-shafts | partially_reproduced | Every testable part holds (10.98% on spines, 85.5% on heads). Cap. |
| as-shaft-preference-by-layer | partially_reproduced | SO (165/94) and SLM (82/219) hold. sSP is missing. |
| target-association | partially_reproduced | All tests are significant in three layers. Cap. |
| shaft-types-as-ss | partially_reproduced | Six of six testable directions hold, and dSP has the highest AS share on aspiny shafts. Four of ten are missing. |
| figs5-1c-multisynaptic-spines | partially_reproduced | Several heads 1.38% fits. Several synapses 1.87% is just below 1.899. The criterion defines no partial outcome, so this is my judgement. |
| fig2ef-macular-most | partially_reproduced | Macular exceeds 75% and the second ranks hold. Perforated AS is 9.15%, out of tolerance. |
| fig2e-complex-as-in-slm | partially_reproduced | All four tests against SO and dSP pass. sSP and SR are missing. |
| figs2-2e-slm-complex-on-shafts | partially_reproduced | SLM p = 4.4e-6, and SO and dSP go the other way. Two layers are missing. |
| fig2e-perforated-so-dsp | blocked (data_missing) | Every comparison needs sSP or SR shapes, but see B3. |
| fig2f-ss-shapes-same-across-layers | partially_reproduced | Overall p = 0.23, smallest pairwise p = 0.028. Cap, with seven of ten layer pairs missing. |
| horseshoe-more-in-ss | partially_reproduced | SO and dSP hold; SLM does not (p = 0.0039). Macular is more frequent among AS in dSP (p = 2e-5). This rests on the criterion's second "or" clause. |
| fig6a-as-larger-than-ss | not_reproduced | Both means fit, but MW p = 0.056. The cause is the missing data (B4), so this is not evidence against the paper. |
| fig6a-as-ss-area-by-layer | partially_reproduced | dSP (0.032) and SLM (0.008) hold, SO is not significant. sSP has 3 subjects, so p cannot fall below 0.1. |
| size-same-across-layers | reproduced | The four ANOVAs give p = 0.095 to 0.38. SR is absent and sSP has 3 cases. |
| perimeter-as-ss-no-difference | partially_reproduced | Nothing is significant and both means fit. SR is untestable. Cap. |
| area-perimeter-correlated | reproduced | Linear R² = 0.799, 0.804 and 0.803. |
| size-distribution-skewed | reproduced | All 12 are positive, with median below mean. SR uses two stacks. |
| fig6b-size-distributions-overlap | not_reproduced | 10 of 17 KS tests give p < 0.001, including AS against SS overall (4e-9). |
| figs6-2-lognormal-fit | reproduced | All eight maximum likelihood parameters are within tolerance. |
| fig6c-axodendritic-as-larger-only-slm | partially_reproduced | SLM holds (0.008 for area and perimeter). The overall test is also significant (0.008), and the shaft mean is 130,290. |
| fig6d-axodendritic-ss-larger-only-slm | partially_reproduced | SLM holds (0.032) and both means fit. The overall test is also significant (0.032). |
| fig6e-macular-as-smaller | partially_reproduced | Everything testable holds. sSP and SR are missing. |
| fig6f-macular-ss-not-significant | not_reproduced | Macular against perforated p = 0.0005, against fragmented p = 0.0027. |
| shape-size-same-across-layers | not_reproduced | AS horseshoe perimeter 0.021, SS horseshoe area 0.030, SS fragmented area 0.044. |
| curvature-weakly-correlated | reproduced | All six linear R² are within 0.03. |
| figs6-3a-curvature-no-difference | not_reproduced | SS across layers p = 0.048 (AS 0.051). This is marginal and rests on 3 sSP cases. |
| figs6-1cd-curvature-distribution | partially_reproduced | Skewness holds. 4 of 17 KS tests are significant, so the overlap is not reproduced. |
| figs6-3cd-curvature-targets | partially_reproduced | No test is significant (smallest 0.056). Cap. |
| figs6-3e-fragmented-as-curved | partially_reproduced | Holds overall and in all three testable layers. |
| figs6-3f-fragmented-ss-curved-slm | partially_reproduced | Horseshoe (0.005) and perforated (0.0009) hold. Macular gives p = 0.053. |
| figs6-3e-curvature-shape-by-layer | blocked (data_missing) | Three of four comparisons are missing. The testable one, SLM-dSP, holds (p = 0.0046). |
| sas-area-tracks-junction-size | reproduced | Linear R²: surface 0.944 and 0.968, volume 0.899 and 0.902. |
| sup1o-lm-differences-between-cases | blocked (data_missing) | No light microscopy data. |
| density-differences-between-cases | partially_reproduced | All four SO differences hold under (a) and (b). SR lacks AB4 and M17. |
| sup1t-m17-more-ss-in-slm | reproduced | 15.60%, with p = 0.0005, 3e-6 and 0.0002. |
| sup1y-slm-targets-between-cases | reproduced | All parts hold. AB3 against AB2 gives p = 0.00025. |
| ab4-perforated-as | partially_reproduced | AB4 is highest in all three testable layers, with 10 of 12 tests significant. sSP and SR are missing. |
| sup1r-ab4-larger-as-in-ssp | blocked (data_missing) | AB4 and M17 have no sSP stacks. |

**Archive check.** I listed both datasets through the API.
- 6HRE-F2Y holds sSP and SR for AB1 to AB3 only, 18 stacks. NRFB-7N5 holds 45 stacks.
- No file name suggests light microscopy.
- Three blocked claims are partly testable, as noted above: `synapse-counts` (per-pair counts), `sup1c-axospinous-ss-dsp-slm` (2 of 6 comparisons) and `figs6-3e-curvature-shape-by-layer` (1 of 4).

## B. Problems

1. **[affects a conclusion]** Cells 8 and 40: the SR counting frame is the author's assumption, and its effect on SS counts was never tested.
   - Cell 29 varies the frame over 45 margin sets for density only.
   - For dSP against SR, 134 SS of 2,617 gives p = 0.005. At the same total, about 125 SS or fewer would give p < 0.001.
   - With every held SR synapse, p = 9.9e-5. The outcome of `fig2c-as-lower-in-dsp` therefore turns on the frame.
2. **[affects a conclusion]** Cells 27 and 29: "reading (a)" is not the claims file's (a), which asks for corrected volumes held with the data.
   - The files hold uncorrected volumes. The notebook applies shrinkage only and omits the fixation-artifact factor (0.77 to 1.0, cell 6), without saying so beside the result.
   - This biases densities low. For sSP it offsets the missing low-density cases: the printed mean of the held cases is 1.107, already out of tolerance.
   - A "reproduced" for `fig2a` would rest on this.
3. **[affects a conclusion]** `ca1._from_seg` and cells 11 and 44: the absence of sSP target and shape tags is not shown.
   - `_from_seg` hard-codes `tags = None`, and sSP is read only through it. The printed "0 tags in 6HRE-F2Y spreadsheets" is true by construction for sSP.
   - Neither the sSP spreadsheet columns nor any tag records in the `.seg` files are reported.
   - Two blocked claims and many caps depend on this. For SR the zero is real only if the column is named `Tags`.
4. **[affects a conclusion]** Cell 56: the notebook does not show that the `fig6a-as-larger-than-ss` failure comes from missing data.
   - From the paper's printed per-case values, I get p = 0.032 with all layers and p = 0.056 with only the layers used here.
   - Adding back SR for AB1 to AB3 alone restores 0.032.
5. **[affects a conclusion]** Cell 44: dSP AB2 has 92 SS on shafts, against 44 in Supplementary file 1V.
   - 54 of them are in stack S3. The notebook flags the difference but does not explain it.
   - It drives the results for `fig5` and `sup1d`. Dropping S3 (cell 46) does not restore the `fig5` rank.
6. **[affects a conclusion]** Cell 0: the missing-data rule is the author's own. Two details were added after results were seen, which the notebook discloses. They affect `shaft-types-as-ss` (its criterion asks for at least eight directions, and only six are testable) and the skewness claims.
7. **[does not affect a conclusion]** Cell 8, `in_frame`: the rule over-includes in all nine check stacks, 3,912 against 3,706 flagged (+5.6%). SR counts and density are probably inflated. The docstring says 64 orientations were tried; the notebook shows only the chosen one.
8. **[does not affect a conclusion]** Cell 31: centroid types are mixed. SO, dSP and SLM use SAS centroids, while sSP and SR use synaptic-junction centroids. This is not stated. The SO-sSP gap of about 160 nm makes a reversal unlikely.
9. **[does not affect a conclusion]** Cell 38: the "every stack inside" criterion is nearly unattainable. A truly random pattern leaves the envelope about 50% of the time (32.5% in the 40-pattern reference). The observed 1 of 62 is still far below that. Short-range G and K deficits are consistent with synapses having physical size.
10. **[does not affect a conclusion]** Cell 56: with 3 sSP subjects the exact MW minimum is p = 0.1. The notebook does not say that this comparison could not have succeeded.
11. **[does not affect a conclusion]** Cell 33: printed distances match the uncorrected coordinates (ratio 1.001), so the paper's "corrected" distances appear uncorrected. Both versions stay within tolerance.
12. **[does not affect a conclusion]** Cell 60: the binned KS variant also reaches p = 0.0009, below 0.001, for both area and curvature. It does not rescue the overlap claims.
13. **[does not affect a conclusion]** Cell 46 cites "finding-dsp-ss-targets", which does not exist in the notebook.

**Code checks that passed**
- On synthetic points, F, G and K match theory, and clustered and hard-core patterns are flagged in the right direction.
- `mw`, `chi2`, `parse_tags` and `spines` gave the expected results on small inputs.
- The `PRINTED` counts, volumes, densities and distances match Supplementary files 1P to 1T where I compared them by eye.
- No training or test split exists, so leakage does not apply.

**Claims file.** Every quote matches the paper's text in an automated comparison. I found no misreading in the passages and tables I checked, which was not all of them.

## C. What I could not check

- **sSP and SR tags (B3):** print the column names of every 6HRE-F2Y spreadsheet, and any tag entries inside the `.seg` archives.
- **SR frame (B1):** print SS and AS counts, and the dSP-SR p-value, for each of the 45 margin sets.
- **Frame rule:** print the agreement for all 64 orientations.
- **Spine parsing:** cell 19 shows only the 14 commonest tag parts. A list of all parts containing "compa", "cabeza" or a number, with those left unmatched, would show whether 73 spines with several synapses (paper: 94) is a parsing loss.
- **dSP AB2 S3:** a per-stack table of target by type, set against its tags, would help locate the 48 extra SS on shafts.
- **Synapse-to-SAS join:** it assumes numbers are unique within a stack. A count of duplicate numbers per stack would confirm it. The close match to printed SAS means suggests it is sound.
- **spatstat equivalence:** I did not run R, so agreement with spatstat's actual defaults is untested. An F, G and K comparison for one stack would settle it.
- **Raw data and descriptors:** I did not open any dataset file, including the descriptor PDFs, so I relied on the notebook's outputs for their contents.

## End of run

16 turns, 4 minutes, $2.00 at API prices, result: success.
