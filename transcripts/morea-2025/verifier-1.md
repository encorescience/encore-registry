# morea-2025 · verifier-1 · run 50761461690

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 188
drwxr-xr-x 6 runner runner   4096 Dec 21 08:47 .
drwxr-xr-x 8 runner runner   4096 Dec 21 08:47 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 08:34 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 08:34 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 21 08:47 .claude
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.development
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.local
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.production
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.test
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .env.test.local
drwx------ 2 runner runner   4096 Dec 21 08:47 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 08:34 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 08:34 .github
-rw-r--r-- 1 runner runner      0 Dec 21 08:47 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 08:34 .idea
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "morea-2025.yaml"
}
```

```
1	# Claims for Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
2	# than crowding", Journal of Vision 25(12):16, doi:10.1167/jov.25.12.16, tested on OSF 4rn7p.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC12517361, JATS
7	# flattened to text): main text with General methods, the Methods of each experiment, figure
8	# legends and Table 1. The paper cites no supplement. It links no analysis code; its Data
9	# availability statement points to OSF 4rn7p for the data "together with the model
10	# simulations". The OSF project ("Preview crowding") describes itself as holding the simulation
11	# code (NEST, Python) and results. That code sits inside the dataset and was not read here.
12	#
13	# Data the paper used (General methods, Observers; Procedure; each experiment's Methods).
14	# Human observers, paid EPFL students, one experiment each. Analysed observers, as the
15	# reported degrees of freedom confirm: Experiment 1, 14 (t(13)); Experiment 2, 10 (t(9));
16	# Experiment 3, 10; Experiment 4, 12 (t(11), F(6, 66)). Further observers were excluded for
17	# "exceptionally unstable performance or excessive ceiling/floor effects" (3, 3, 2 and 3);
18	# the paper gives no numeric rule. Sixteen observers were tested at 6 degrees eccentricity
19	# instead of 9 (1, 4, 5 and 6 per experiment) and are pooled with the rest.
20	# Task: left or right offset of the bottom line of a vernier. Measured variable: the vernier
[... 754 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "preview.py"
}
```

```
1	"""Loading and measures for OSF project 4rn7p ("Preview crowding").
2	
3	Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer than
4	crowding", Journal of Vision 25(12):16, doi:10.1167/jov.25.12.16.
5	
6	The project holds, in OSF Storage, four CSV files of vernier offset thresholds (arcsec), one
7	row per observer and condition (`Behavioral Data/EXP1.csv` to `EXP4.csv`), and `OSFfiles.zip`,
8	the LAMINART simulation code (`PreviewSims.py` and its modules) with one simulated trial per
9	condition (`SimFiguresPreview/<condition>/MatchValues.txt` and, under `Trial0/`, the contrast
10	score per 20 ms step for each segmentation layer and animated GIFs of each layer's activity).
11	Each file is read into memory at the version the target list gives, and its SHA-256 checked.
12	
13	Where the parameters come from:
14	
15	- Thresholds are used as deposited; the paper fits them from trials (General methods,
16	  Procedure) and the files hold no trials, so header (T) of the claims file does not arise.
17	- Vernier alone in EXP1 and EXP2 is the 20 ms unflanked vernier: Figure 2 and 5 legends, "an
18	  unflanked vernier displayed for 20 ms" (claims, exp1-crowding-160ms).
19	- d = |t| / sqrt(n): claims file, header (E).
20	- Post hoc contrasts of the two-way designs (claims, header (P)): reading (b), the
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_morea_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== [{i}] {c[\"cell_type\"]}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--> '+''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            print('--> '+''.join(d.get('text/plain','')))
"
```

```
<persisted-output>
Output too large (65KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ce820801-f067-4787-b815-e6a314a5d02e/tool-results/bwq7xf1oc.txt

Preview (first 2KB):
=== [0] markdown
# Reproducing Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p

**Paper.** Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
than crowding", *Journal of Vision* 25(12):16, doi:10.1167/jov.25.12.16. The claims file
(`claims/morea-2025.yaml`) was written from the version of record (Europe PMC, PMC12517361); the
paper cites no supplement and links no analysis code.

**Dataset.** OSF project [4rn7p](https://osf.io/4rn7p/) ("Preview crowding",
doi:10.17605/osf.io/4rn7p), OSF Storage only, no components, no wiki, no README. Project
`date_modified` 2025-07-16T08:14:56.242640, recorded as the dataset's version. Files read, each at
the version the target list gives, with its SHA-256 checked (printed below):

| File | Version | SHA-256 |
|---|---|---|
| `Behavioral Data/EXP1.csv` | 1 | 30d49b77afc5d9b781814479feeac444a505a0056c947ab6cd946c9008f45617 |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/ce820801-f067-4787-b815-e6a314a5d02e/tool-results/bwq7xf1oc.txt"
}
```

```
1	=== [0] markdown
2	# Reproducing Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p
3	
4	**Paper.** Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
5	than crowding", *Journal of Vision* 25(12):16, doi:10.1167/jov.25.12.16. The claims file
6	(`claims/morea-2025.yaml`) was written from the version of record (Europe PMC, PMC12517361); the
7	paper cites no supplement and links no analysis code.
8	
9	**Dataset.** OSF project [4rn7p](https://osf.io/4rn7p/) ("Preview crowding",
10	doi:10.17605/osf.io/4rn7p), OSF Storage only, no components, no wiki, no README. Project
11	`date_modified` 2025-07-16T08:14:56.242640, recorded as the dataset's version. Files read, each at
12	the version the target list gives, with its SHA-256 checked (printed below):
13	
14	| File | Version | SHA-256 |
15	|---|---|---|
16	| `Behavioral Data/EXP1.csv` | 1 | 30d49b77afc5d9b781814479feeac444a505a0056c947ab6cd946c9008f45617 |
17	| `Behavioral Data/EXP2.csv` | 1 | 22990bbcf00699883bc1fbdb6ee484a5f84c7b695537098df30c26c78164d38a |
18	| `Behavioral Data/EXP3.csv` | 2 | c0c3af7d1d4d53d8464c988974a012ddd34650290e49c25eeebbf32dd8a53db6 |
19	| `Behavioral Data/EXP4.csv` | 1 | 8a4842701cac7db1f93075ae96d3b14ff428af047eb327563058ea903a321be4 |
20	| `OSFfiles.zip` | 2 | aaa35f954b1fca32d36657a24b8a1b5292715bf782eaa01b1695f2a46fcc4ec9 |
[... 676 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/ce820801-f067-4787-b815-e6a314a5d02e/tool-results/bwq7xf1oc.txt",
 "offset": 697,
 "limit": 400
}
```

```
697	                "Lines 20 ms": me["LinesV20"], "Lines preview": me["LinesToLinesV"], "Lines postview": me["LinesVToLines"]})
698	print(m2.round(4).to_string())
699	cub_pre = m2["Cubes preview"] - m2["Cubes 20 ms"]; lin_pre = m2["Lines preview"] - m2["Lines 20 ms"]
700	cub_post = m2["Cubes postview"] - m2["Cubes 20 ms"]; lin_post = m2["Lines postview"] - m2["Lines 20 ms"]
701	print(f"preview advantage: Cubes {cub_pre:.3f}, Lines {lin_pre:.3f}; postview: Cubes {cub_post:.3f}, Lines {lin_post:.3f}")
702	print("criterion:", cub_pre > lin_pre and cub_post <= cub_pre and lin_post <= cub_pre)
703	print("evidence window start (ms) in PreviewSims.py: postview", win["CuboidsVToCuboids"], "; postview flankers appear at step 8 =", 8 * 20, "ms")
704	--> Cubes 20 ms       1.7545
705	Cubes preview     2.6536
706	Cubes postview    1.7545
707	Lines 20 ms       1.7421
708	Lines preview     1.6996
709	Lines postview    1.7421
710	preview advantage: Cubes 0.899, Lines -0.042; postview: Cubes 0.000, Lines 0.000
711	criterion: True
712	evidence window start (ms) in PreviewSims.py: postview 40.0 ; postview flankers appear at step 8 = 160 ms
713	
714	=== [43] markdown
715	## Experiment 3
716	=== [44] code
[... 327 more lines not kept]
```

**Agent**

Read the notebook, helper, and claims. Now checking key passages in the paper.

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n -i -E "t \(13\)|t \(9\)|F \(|interaction|Table 1|Pearson|ISI|exclud|1,600|1600|chance|75%|one-tailed|FDR|Bonferroni" *.txt | head -80
```

```
58597 10.1167-jov.25.12.16.txt
7:Dynamics of vision: Grouping takes longer than crowding
9:Vision is often understood as a hierarchical, feedforward process, where visual processing proceeds from low-level features to high-level representations. Within tens of milliseconds, the fundamental features of the percept are established. Traditional models use this framework to explain visual crowding, where nearby elements impair target perception with minimal influence from stimulus duration. Here, we show that, at least for more complex displays, crowding involves highly dynamic processes. We determined vernier offset discrimination thresholds for different flanker configurations. In Experiment 1, for a 160-ms stimulus duration, crowding was lower for flanking Cubes/Rectangles compared to Lines, pointing toward underlying grouping processes. However, strong crowding occurred in all conditions at 20 ms, showing that grouping requires a minimum stimulus duration to occur. In Experiment 2, the crowded vernier (20 ms) was preceded by a 20-ms Cubes display. This brief preview led to uncrowding of the subsequently presented flanked vernier, but only for flankers that ungroup for longer durations (i.e., Cubes). This uncrowding effect occurred for time spans up to 1 s (Experiment 3) but could be interrupted by elements presented between the preview and the flanked vernier (Experiment 4). Our findings are well predicted by the LAMINART model, which employs recurrent segmentation processes unfolding over time to separate objects into distinct representation layers. Taken together, our novel preview effect highlights the importance of spatiotemporal grouping in crowding. In contrast to classic feedforward models, we propose that crowding is a dynamic process where multiple interpretations are modulated and gated by grouping mechanisms evolving over time.
13:In classic models of vision, a stimulus is processed in a feedforward fashion in the visual hierarchy until a conscious percep
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "simulat|selection signal|11\.46|Cub20" 10.1167-jov.25.12.16.txt | cut -c1-1500 | head -40
```

```
39:## Model simulations
45:The simulations in Francis et al. (2017) heavily depended on the formation of connections between disparate elements (which roughly corresponded to grouping), but these connections hardly matter for the current stimuli because the flankers are almost all fully connected. For this reason, we used an updated version of the model ( Kon & Francis, 2022 ) that allows top-down control to prevent the formation of connections. Most of the explanatory power of the model for the current simulations comes from the segmentation process. To simplify the simulations, the model used a fixed location for the segmentation signals that led to good segmentation when it was feasible (e.g., the flankers are large enough to be selected and separated from the vernier lines). Adding a bit of noise to the location of the segmentation signal would hardly make any difference for these stimuli (see Francis et al., 2017 ). A more detailed explanation of the model dynamics, along with examples of stimuli used in the experiments, is provided below.
61:Experiment 1: Temporal dynamics of uncrowding. Results from empirical data ( a ) and simulations from the model ( b ). Mean vernier offset discrimination thresholds as a function of stimulus duration for the three flanker types: Lines, Rectangles, and Cubes. The black dotted line indicates the threshold for an unflanked vernier displayed for 20 ms (extended through the entire graph as reference). Error bars indicate the standard error of the mean. Straight lines on top of graph indicate the results of post hoc paired t -tests between the two stimulus durations (20 and 160 ms), for each flanker type (different colors). When the vernier was flanked by Lines (green line), thresholds remained at a high constant level at both stimulus durations. When the vernier was flanked by Rectangles (red line) or Cubes (blue line), thresholds strongly decreased for a stimulus duration of 160 ms. The model's simulations reflect the pattern 
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 149,278p 10.1167-jov.25.12.16.txt | grep -v '^$' | tr '\n' '|'; echo; sed -n 39,56p 10.1167-jov.25.12.16.txt | cut -c1-2500
```

```
Results of the post hoc pairwise comparisons of Experiment 4. The p -values, FDR-corrected (lower triangle), and test statistics t (11) (upper triangle) are shown for each stimulus combination. Abbreviations in the table: Cub20 = Cubes displayed with the vernier for 20 ms; other conditions had flankers displayed in the intermediate frame.|Results of the post hoc pairwise comparisons of Experiment 4. The p -values, FDR-corrected (lower triangle), and test statistics t (11) (upper triangle) are shown for each stimulus combination. Abbreviations in the table: Cub20 = Cubes displayed with the vernier for 20 ms; other conditions had flankers displayed in the intermediate frame.|Cub20|Cubes|Rectangles|Triangles|Central-Rect|Scrambled|Lines|Cub20|—|6.43|−11.46|−3.46|−3.11|−2.60|−1.60|Cubes|<0.001|—|−0.29|1.85|2.12|2.98|4.70|Rectangles|<0.001|0.82|—|3.13|3.76|3.75|−5.86|Triangles|0.02|0.14|0.02|—|−0.75|−0.89|−2.06|Central-Rect|0.02|0.10|0.01|0.52|—|−0.20|−1.78|Scrambled|0.05|0.03|0.01|0.46|0.84|—|−1.57|Lines|0.18|<0.01|<0.001|0.10|0.14|0.18|—|
## Model simulations

The same stimuli were presented to the LAMINART model of visual perception, which previously explained a variety of uncrowding effects ( Francis et al., 2017 ; Manassi et al., 2015 ). To make this study self-contained, we summarize the key model properties that are necessary for the current discussion. The model emulates aspects of visual cortical processing, using integrate-and-fire model neurons, which establishes the time scale of visual processing in the model (and determines how quickly visual information fades away from the neural circuit). The model circuits combine bottom-up information from a stimulus with top-down control that selects and segments image information in order to best achieve certain tasks. For the vernier discrimination task, the top-down goal of the model is to segment the visual representations of the vernier from the flanking elements. In this way, the model can avoid interference effe
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, pandas as pd, preview as P
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.anova import AnovaRM
rng=np.random.default_rng(0)
ps=rng.uniform(0,0.2,21); print('bh max diff', np.abs(P.bh(ps)-multipletests(ps,method='fdr_bh')[1]).max())
Y=rng.normal(size=(10,8))+np.arange(8)*0.3
r=P.rm_anova(Y)
d=pd.DataFrame([dict(s=i,c=j,y=Y[i,j]) for i in range(10) for j in range(8)])
a=AnovaRM(d,'y','s',within=['c']).fit().anova_table; print('1way',r['F'],a['F Value'].iloc[0])
Y2=rng.normal(size=(14,2,3)); Y2[:,1,2]+=1
r2=P.rm_anova2(Y2)
d=pd.DataFrame([dict(s=i,A=j,B=k,y=Y2[i,j,k]) for i in range(14) for j in range(2) for k in range(3)])
a=AnovaRM(d,'y','s',within=['A','B']).fit().anova_table; print(a['F Value'].values,[r2[e]['F'] for e in ('A','B','AB')])
# GG check vs pingouin if available
try:
  import pingouin as pg
  print(pg.rm_anova(d,dv='y',within=['A','B'],subject='s',correction=True)[['Source','F','eps']])
except Exception as e: print('no pingouin',e)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, pandas as pd, preview as P
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /usr/bin/python3* ~/.local/bin 2>/dev/null; which -a python python3 uv pip 2>/dev/null; python3 -m pip --version 2>&1 | head -1
```

```
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config

/home/runner/.local/bin:
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip
pip 26.3.1 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
```

**Agent calls Bash**

```bash
cd  /opt/hostedtoolcache/Python/3.13.18/x64/bin/python -c "import numpy, scipy, pandas, statsmodels; print('ok')" 2>&1 | tail -1
```

```
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q -p v/bin/python numpy scipy pandas statsmodels fsspec 2>&1 | tail -2; v/bin/python -c "import numpy; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, pandas as pd, preview as P
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.anova import AnovaRM
rng=np.random.default_rng(0)
ps=rng.uniform(0,0.2,21); print('bh max diff', np.abs(P.bh(ps)-multipletests(ps,method='fdr_bh')[1]).max())
Y=rng.normal(size=(10,8))+np.arange(8)*0.3
r=P.rm_anova(Y)
d=pd.DataFrame([dict(s=i,c=j,y=Y[i,j]) for i in range(10) for j in range(8)])
a=AnovaRM(d,'y','s',within=['c']).fit().anova_table; print('1way',r['F'],a['F Value'].iloc[0])
Y2=rng.normal(size=(14,2,3)); Y2[:,1,2]+=1
r2=P.rm_anova2(Y2)
d=pd.DataFrame([dict(s=i,A=j,B=k,y=Y2[i,j,k]) for i in range(14) for j in range(2) for k in range(3)])
a=AnovaRM(d,'y','s',within=['A','B']).fit().anova_table; print(a['F Value'].values,[r2[e]['F'] for e in ('A','B','AB')])
# GG eps one-way: two implementations
print('gg 1way', r['gg_eps'])
Z=Y@P._helmert(8); S=np.cov(Z,rowvar=False); print('gg helmert', np.trace(S)**2/(7*np.trace(S@S)))
# contrast vs paired when only 2 levels per factor? compare oneway contrast to manual
c=P.oneway_model_contrast(Y,3,0); print(c)
"
```

```
bh max diff 1.3877787807814457e-17
1way 4.788423221827991 4.78842322182799
[0.93215491 4.14324996 2.38137723] [np.float64(0.9321549058354127), np.float64(4.143249962083637), np.float64(2.3813772263649224)]
gg 1way 0.5233692053748781
gg helmert 0.5233692053748781
{'t': np.float64(2.901415919945149), 'df': 63, 'p': np.float64(0.9974442254622178), 'd': np.float64(0.9175082746499431), 'diff': np.float64(1.2388268908604478)}
```

**Agent**

Helpers check out on synthetic data (BH, one- and two-way RM ANOVA, GG epsilon match statsmodels). Quick check of the OSF file list next.

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/4rn7p/files/osfstorage/?page[size]=100" | $TMPDIR/v/bin/python -c "
import json,sys; d=json.load(sys.stdin)
for f in d.get('data',[]): a=f['attributes']; print(a['kind'],a['materialized_path'],a.get('size'),a.get('current_version'),a.get('date_modified'))
" ; curl -s "https://api.osf.io/v2/nodes/4rn7p/" | $TMPDIR/v/bin/python -c "import json,sys; a=json.load(sys.stdin)['data']['attributes']; print(a['title'],a['date_modified'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL "https://api.osf.io/v2/nodes/4rn7p/files/osfstorage/" | $TMPDIR/v/bin/python -c "
import json,sys; d=json.load(sys.stdin)
for f in d.get('data',[]): a=f['attributes']; print(a['kind'],a['materialized_path'],a.get('size'),a.get('current_version'))
"; curl -sL "https://api.osf.io/v2/nodes/4rn7p/files/osfstorage/" | head -c 300
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL "https://api.osf.io/v2/nodes/4rn7p/files/osfstorage/" | $TMPDIR/v/bin/python -c "
import json,sys; d=json.load(sys.stdin)
print([f['relationships']['files']['links']['related']['href'] for f in d['data'] if f['attributes']['kind']=='folder'][0])" | xargs curl -sL | $TMPDIR/v/bin/python -c "
import json,sys; d=json.load(sys.stdin)
for f in d['data']: a=f['attributes']; print(a['materialized_path'],a['size'],a['current_version'])"; curl -sL "https://api.osf.io/v2/nodes/4rn7p/children/" | head -c 200
```

Result: the fetched text is not kept.

**Agent**

**Verifier report, round 1: Morea et al. 2025 (OSF 4rn7p)**

The claims file lists 24 claims. The notebook marks none as blocked. I confirmed the archive contents through the OSF API: `OSFfiles.zip` is at v2 (690,895 bytes), `Behavioral Data/EXP1–4.csv` are at v1, v1, v2 and v1, there are no child components, and the project's date_modified is 2025-07-16T08:14:56.242640. This matches the notebook. I checked the helper statistics on synthetic data: `bh`, `rm_anova`, `rm_anova2` and the Greenhouse-Geisser epsilon all agree with statsmodels to machine precision. I also derived the `rm2_contrast` variance and Satterthwaite formula by hand. It reproduces the paper's printed degrees of freedom (51.8, 37.2, 35.9) and t values exactly. The paper gives no chance level for any selection: the measure is a 75% threshold on a two-alternative task.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| exp1-crowding-160ms | reproduced | Cell 11: t = −8.22, −3.96, −4.59 and d = 2.20, 1.06, 1.23. Bonferroni p is 2.5e-6, 0.0024 and 0.00076 for the 3-test family, and below the printed bounds for the 6-test family too. |
| exp1-interaction | reproduced | Cell 13: F(2, 26) = 11.98, partial η² = 0.479, uncorrected p = 2.1e-4. The Greenhouse-Geisser variant gives p = 0.0012, but the uncorrected test is the main reading. |
| exp1-uncrowding-160ms | reproduced | Cell 16, reading (P)(b) with the 15-pair family: Lines vs Cubes t(51.8) = 4.81, p = 2e-4, d = 1.29. Lines vs Rectangles t = 4.02, p = 0.0028, d = 1.08. Cubes vs Rectangles p = 1. |
| exp1-crowding-20ms | partially_reproduced | Cell 18: all adjusted p < 0.001 and Lines d = 2.59 matches. The Rectangles and Cubes d values (2.80 and 2.35) fall outside tolerance of the printed 2.34 and 2.80. The data values are exactly the paper's values with the two labels swapped, so this looks like a labelling error in the paper. |
| exp1-no-difference-20ms | reproduced | Cell 20: all three adjusted p = 1 under (P)(b), and under every variant. |
| exp1-duration-effect | reproduced | Cell 22: Cubes t(37.2) = 5.95 (d = 1.59) and Rectangles t = 5.86 (d = 1.57), adjusted p ~1e-5. Lines t = 0.40, p = 1. |
| exp1-model | reproduced | Cell 24: from 20 to 160 ms, Rectangles go 1.72 → 3.13 and Cubes 1.75 → 3.15; Lines go 1.74 → 2.00. All three conditions hold. |
| exp1-model-segmentation | reproduced | Cell 26: at 160 ms, 0.988 of Cubes flanker activity is in Layer 1 and the vernier share in Layer 1 is 0.000. Lines flanker share in Layer 1 is 0.000. The result is the same at 0, 2 and 4 px dilation. |
| exp2-crowding-20ms | reproduced | Cell 30: d = 3.84 and 3.16 (printed 3.83 and 3.15); p < 0.001 under both Bonferroni families. |
| exp2-interaction | partially_reproduced | Cell 32: interaction F(2, 18) = 15.12 is outside 25.26 ± 2.53. Partial η² = 0.627 and p = 1.4e-4 meet the criterion. The printed F = 25.26 is exactly the design main effect (η² 0.737), so the paper appears to mix two effects. |
| exp2-cubes-preview-uncrowding | reproduced | Cell 34, reading (b): t(35.9) = 7.44, d = 2.35, adjusted p = 1.4e-7. |
| exp2-lines-preview-no-effect | reproduced | Cell 36: adjusted p = 1. The data give t = 0.162 and d = 0.05, against the printed 1.62 and 0.51; the absence holds either way. |
| exp2-postview-no-effect | reproduced | Cell 38: t = −0.37 and −1.09 (as printed), adjusted p = 1. |
| exp2-preview-comparable-to-160ms | reproduced | Cell 40: mean relative reductions are 0.586 and 0.606 (ratio 1.04); Welch p = 0.85. Both measures are the claims file's own choices, as it states. |
| exp2-model | reproduced | Cell 42: preview advantage is +0.90 for Cubes and −0.04 for Lines; both postview advantages are 0. |
| exp3-isi-effect | partially_reproduced | Cell 46: F(7, 63) = 5.69 and η² = 0.387 are outside 4.03 ± 0.40 and 0.31 ± 0.031. p = 4e-5 is within the 0.0015 bound. Readings (a) and (b) give the same result. |
| exp3-preview-up-to-1000ms | reproduced | Cell 48, reading (b), paired tests: t = 2.56, 6.82, 2.33, 2.00, 3.76, 1.36, 0.28 and FDR p = 0.036, 3e-4, 0.039, 0.054, 0.008, 0.12, 0.39 match the printed values. The significance pattern matches and d = 2.16 and 1.19 are within tolerance. Reading (a) fails. |
| exp3-model | reproduced | Cell 50: r = −0.798 with 8 points and −0.829 with 7, both within tolerance. The model advantage is 0.80 at 20 ms and 0.90 at 120 ms, and ≤ 0 at 260, 600 and 1,000 ms. |
| exp4-flanker-effect | reproduced | Cell 54: F(6, 66) = 11.33, η² = 0.507, p = 1e-8. |
| exp4-cubes-rectangles-uncrowd | reproduced | Cell 57: t = 6.43 (d = 1.86) and t = 11.46 (d = 3.31); FDR p < 0.001 under all four readings. |
| exp4-gestalt-uncrowd | reproduced | Cell 59: t = 3.46 (d = 1.00) and t = 3.11 (d = 0.90); FDR p ≤ 0.023 under all readings. |
| exp4-scrambled-lines-no-uncrowd | not_reproduced | Cell 61: under the main reading (a), Scrambled has FDR p = 0.0471 < 0.05, and p < 0.05 under readings (b)–(d) too. The criterion says absence holds only at p ≥ 0.05. The statistic matches the printed t = 2.60, p = 0.05 exactly, so it is the paper's inference that fails, not the data. Lines is not significant (p = 0.18). |
| exp4-table1-pairwise | reproduced | Cell 63: 20 of 21 pairs fall on the same side of 0.05 as Table 1; the one off is Scrambled, for the reason above. Both Triangles pairs match, and all 21 \|t\| values are within 10%. |
| exp4-model | reproduced | Cell 65: r = −0.745 with 7 points and −0.807 with 6, both within ±0.081. Central-Rectangle evidence (1.1641) is below Lines (1.1684). |

### B. Problems

1. **[affects a conclusion] exp2-interaction, cell 32.** The printed F(2, 18) = 25.26 equals the design main effect, while the printed η² = 0.63 equals the interaction. The partial outcome comes from this inconsistency in the paper, not from the data. The claims file takes the paper's text as written, which is defensible, but it does not flag the inconsistency.
2. **[affects a conclusion] exp4-scrambled-lines-no-uncrowd, claims-file criterion.** The clause "an adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value" can be read as counting 0.047 as not significant. That conflicts with "absence holds when adjusted p is 0.05 or more". I applied the strict rule. Under the lenient reading the outcome would be reproduced.
3. **[affects a conclusion] exp3-isi-effect, cell 46 and `mixed_oneway_F`.** The claims file's readings (a) and (b) are identical on complete, balanced data. The helper also hard-codes df2 = (n−1)k rather than estimating it. So the open model question behind F(7, 64) was in effect run under one reading only. The notebook's exploratory between-subjects ANOVA (F(7, 72) = 3.93, η² 0.277) comes closer to the printed values, but it is not a reading in the claims file. Nothing tried yields 64 error degrees of freedom.
4. **[does not affect a conclusion] exp1-crowding-20ms, cell 18.** The data match the paper exactly with the Rectangles and Cubes labels swapped. The notebook shows this; under the criterion the result is partial.
5. **[does not affect a conclusion] exp2-lines-preview-no-effect, cell 36.** t = 0.16 against the printed 1.62 is a tenfold gap. The printed d = 0.51 equals 1.62/√10, so the paper's d was computed from the wrong t. The notebook does not flag this explicitly.
6. **[does not affect a conclusion] exp2-model, cell 42.** The postview evidence equals the 20 ms baseline by construction. The evidence window (40–140 ms) ends before the postview flankers appear at 160 ms, so "no postview advantage" is guaranteed by the window and does not test the model.
7. **[does not affect a conclusion] exp3-preview-up-to-1000ms.** The paper's "t(64)" contrasts are in fact paired t-tests with df 9 (reading (b) matches every value). This is a labelling error in the paper.
8. **[does not affect a conclusion] Readings (a) and (P)(a), `rm2_mixed_contrast`, cell 28.** None of the 4 Experiment 2 mixed-model fits converged. The function also borrows reading (b)'s degrees of freedom, so (a) is not an independent check of the printed df. Reading (b) carries the outcomes.
9. **[does not affect a conclusion] Header (T), log-threshold variant.** It was not run. Arcsec values reproduce the paper's ANOVAs and Table 1 exactly, so the paper used arcsec.
10. **[does not affect a conclusion] exp3-model criterion.** "Does not exceed it by more than the 120 ms advantage" is lax: the paper says there is no advantage at 260–1,000 ms. The observed advantages are ≤ 0, so the outcome holds under a stricter reading too.
11. **[does not affect a conclusion] exp4-model.** Central-Rectangle sits below Lines by only 0.004, from a single deterministic simulated trial (numTrials = 1, segmentation-location SD 0). This is consistent with the paper's "fixed location" but fragile.
12. **[does not affect a conclusion] Experiment 1 data, cell 5.** 14 thresholds lie above the 1,600 arcsec PEST cap, up to 2,000. They are fit extrapolations and are the same values the paper's statistics used.

### C. Not checked

- **GIF intensity scaling in `gif_frames` (exp1-model-segmentation).** I could not confirm whether Layer 0 and Layer 1 GIFs share one scale (the "run's maximum") or are each normalised separately. Printing the GIF-writing lines of `PreviewSims.py` would settle it. The fractions (0.988 vs 0.000) make a reversal unlikely.
- **Origin of F(7, 64) / t(64) in Experiment 3.** No deposited code or output explains it. An analysis script would settle it, but none is in the archive.
- **Evidence windows against "generally 20–100 ms after vernier onset".** I relied on the regex in `code_windows` and on deposited = recomputed (exact match). Printing the raw `templateTime1` lines per condition would let the windows be audited directly.
- **Attempt record.** It was not among my materials, so all counts come from the claims file.

## End of run

18 turns, 3 minutes, $1.48 at API prices, result: success.
