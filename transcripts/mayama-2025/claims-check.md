# mayama-2025 · claims-check · run 49002504146

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i mayama; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/mayama-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; awk '/^## Reader/,/^## Author/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/mayama-2025.yaml"
}
```

```
1	# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, "Bridging integrated information theory
2	# and the free-energy principle in living neuronal networks", arXiv preprint,
3	# doi:10.48550/arxiv.2510.04084, on dandiset 001611.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-12,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).
8	# The file header says "arXiv v1", but the page stamp of the text reads "arXiv:2510.04084v2
9	# [q-bio.NC] 29 Jul 2026", so the text is version 2. It holds the main text, the Methods (sections
10	# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,
11	# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian
12	# model). No figure page was opened; no number below is read from a figure.
13	#
14	# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_
15	# theory_and_the_free_energy_principle_in_living_neuronal_networks, commit 17fdaeeb (2026-06-10;
16	# archived as Zenodo doi:10.5281/zenodo.20625936, v1.3). Python scripts Fig2b.py (PSTH plot),
17	# Fig2c-d.py (response KLD, preferring electrodes, s(1)-on/off responses), Fig3.py (reverse
18	# engineering of VFE, Bayesian surprise and accuracy; response IQR; Fig. 3 statistics), Fig4.py
19	# (pairwise PhiR, normalisation of the min-cut values, main-complex size, coreness, IQR inside and
20	# outside the main complex), Fig5.py (correlations, contrasts, regressions of Table S1 and Figs.
[... 812 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/mayama-2025.yaml paper/10.48550-arxiv.2510.04084.txt; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 700,
 "limit": 800
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes (0 problems). I've read the main text and Methods; now reading the supplement to check Table S1 and Figs. S1 to S4.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 1499,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "=== page\|amplified by the same\|Hill-shaped trajectory\|Shared amplification\|effective critical factor" paper/*.txt | sed -n '35,80p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 1980,
 "limit": 217
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/yunipoke/Bridging_integrated_information_theory_and_the_free_energy_principle_in_living_neuronal_networks repo 2>&1 | tail -2; cd repo 2>/dev/null && git log --oneline | head -3 && ls
```

```
17fdaee Update README.md
250c84a Update README.md
3b28cbc Add files via upload
Fig2b.py
Fig2c-d.py
Fig3.py
Fig4.py
Fig5.py
LICENSE
README.md
SourceData.xlsx
utils.py
Shell cwd was reset to
```

**Agent**

The code is reachable at the cited commit 17fdaee, so I can check the criteria's method details against it.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; wc -l *.py; cat Fig2b.py Fig2c-d.py
```

```
51 Fig2b.py
  115 Fig2c-d.py
  171 Fig3.py
  239 Fig4.py
  408 Fig5.py
  336 utils.py
 1320 total
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
from utils import formatted_ax

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
print(EXP_GLOB)
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; cat Fig3.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st
from utils import formatted_ax, forest_plot, sig, logit, plot_session_transitions, iqr

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256
n_obs = 32
lambda_value = 3000
eps = 1e-6

[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; cat Fig4.py; cat utils.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st
from utils import formatted_ax, forest_plot, plot_session_transitions, iqr, mutual_information
from multiprocessing import Pool

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256
Phi_R_color = 'mediumpurple'

exp_dirs = sorted(glob.glob(EXP_GLOB))
[... 556 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; cat Fig5.py
```

```
import numpy as np
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as st
from utils import formatted_ax, forest_plot, forest_plot_beta, Z_score_2d, corr_color, med_quan, _jitter, _count_pos, _count_sig, _finite
from multiprocessing import Pool
import statsmodels.api as sm

ROOT = os.getcwd()
EXP_GLOB = os.path.join(ROOT, 'derivatives/experiment_*')
output_path = os.path.join(ROOT, 'fig')

n_sources = 2
n_sessions = 100
n_trials = 256

exp_dirs = sorted(glob.glob(EXP_GLOB))
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn "with_inputs\|kind: link\|\`link\`\|link claim" docs/*.md | head -30
```

```
docs/pilot-notes.md:95:  with outside data (`data: dandiset` or `with_inputs`), and the dashboard
docs/pilot-notes.md:107:RDMs that are not public, are now marked `with_inputs`, and its attempt
docs/pilot-notes.md:124:  dandiset holds. A link claim confirms the names, and the missing names
docs/pilot-notes.md:166:dandiset's claims and from `with_inputs` claims. It is never blocked with
docs/pilot-notes.md:257:link claims of step 6). They now say `kind: link` and are counted apart:
docs/pipeline.md:67:target of its own. As a last guard, a claims file whose claims, link claims
docs/protocol.md:149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
docs/protocol.md:246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
docs/protocol.md:247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
docs/protocol.md:251:     They bring in no measurements. A link claim must confirm the names, and
docs/protocol.md:254:     or subjects, a claim of its own (`kind: link`) tests the link. Link
docs/protocol.md:257:     author writes. A link claim says how
docs/protocol.md:264:     link claim in `depends_on`, so it is blocked when the link fails. When
docs/protocol.md:288:   - The notes of a `with_inputs` claim say which side a difference comes
```

**Agent calls Bash**

```bash
cd  sed -n 230,295p docs/protocol.md
```

```
unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 85,130p docs/pilot-notes.md; sed -n 250,265p docs/pilot-notes.md; grep -ln "kind: link" claims/*.yaml | head
```

```
- [000625, Geiller et al. 2020 (2026-10-14): first attempt under pilot-4](pilot-notes/geiller-2020-01.md)

## Protocol pilot-5 (2026-10-14)

Before 000035, whose paper rests on transcriptomic data that is not on
DANDI. The registry judges the dandiset, and an outcome that combines the
dandiset with outside data cannot say which of them failed. So:

- Each claim says whether its test uses the dandiset alone or the dandiset
  with outside data (`data: dandiset` or `with_inputs`), and the dashboard
  and README count the two apart. Only the first counts towards what is
  said about the dandiset.
- When outside data must be matched to the dandiset's cells, sessions or
  subjects, a claim of its own tests the link, and every claim that needs
  the match depends on it. A dandiset that cannot be linked to the data it
  was published with is itself a finding.
- Outside data supplies only what the dandiset lacks, such as a label per
  cell, and the notes of a joint claim say which side a difference comes
  from.

[... 52 more lines not kept]
```

**Agent**

Link claims are common across the registry and counted apart, so that one stays. Next I'm looking at Fig. 4 in the PDF to test the peak-window rule in the fig4c and fig4d criteria.

**Agent calls Bash**

```bash
cd  which pdftoppm; pdftoppm -f 8 -l 8 -r 110 -png paper/10.48550-arxiv.2510.04084.pdf $TMPDIR/p8 && ls $TMPDIR/p8*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.pdf",
 "pages": "8"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import fitz,os
d=fitz.open('paper/10.48550-arxiv.2510.04084.pdf')
p=d[7]; p.get_pixmap(dpi=130).save(os.environ['TMPDIR']+'/p8.png')
p=d[5]; p.get_pixmap(dpi=110).save(os.environ['TMPDIR']+'/p6.png')
p=d[4]; p.get_pixmap(dpi=110).save(os.environ['TMPDIR']+'/p5.png')
"; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

No PDF renderer is installed. The repo's SourceData.xlsx holds the plotted curves, so I'll read those instead.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; python -c "
import pandas as pd, numpy as np
x=pd.read_excel('SourceData.xlsx',sheet_name=None)
print(list(x))
for k in x:
  if k.startswith('Fig4') and k not in ('Fig4f','Fig4h','Fig4j','Fig4i','Fig4g'):
    df=x[k]; print(k, df.columns.tolist())
    for c in df.columns[1:]:
      if 'se' in c: continue
      v=df[c].values; print('  ',c,'argmax session',int(np.argmax(v))+1,'max',round(v.max(),5),'last',round(v[-1],5))
df=x['Fig2b']
for c in df.columns[1:]:
  if 'mean' in c: v=df[c].values; print(c, int(np.argmax(v[10:980]))+10)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pandas as pd, numpy as np
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; python -c "import openpyxl" 2>&1; python - <<'EOF'
import zipfile,re
z=zipfile.ZipFile('SourceData.xlsx')
wb=z.read('xl/workbook.xml').decode()
print(re.findall(r'<sheet name="([^"]+)" sheetId="(\d+)"[^>]*r:id="(rId\d+)"',wb))
EOF
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import openpyxl
ModuleNotFoundError: No module named 'openpyxl'
[('Fig2b', '1', 'rId1'), ('Fig2c', '2', 'rId2'), ('Fig2d', '3', 'rId3'), ('Fig3b', '4', 'rId4'), ('Fig3c', '5', 'rId5'), ('Fig3d', '6', 'rId6'), ('Fig3e', '7', 'rId7'), ('Fig3f', '8', 'rId8'), ('Fig3g', '9', 'rId9'), ('Fig4b', '10', 'rId10'), ('Fig4c', '11', 'rId11'), ('Fig4d', '12', 'rId12'), ('Fig4e', '13', 'rId13'), ('Fig4f', '14', 'rId14'), ('Fig4g', '15', 'rId15'), ('Fig4h', '16', 'rId16'), ('Fig4i', '17', 'rId17'), ('Fig5a', '18', 'rId18'), ('Fig5b', '19', 'rId19'), ('Fig5c', '20', 'rId20'), ('Fig5d', '21', 'rId21'), ('Fig5e', '22', 'rId22'), ('Fig5f', '23', 'rId23'), ('Fig5g', '24', 'rId24'), ('Fig5h', '25', 'rId25'), ('FigS1a', '26', 'rId26'), ('FigS1b', '27', 'rId27'), ('FigS2a', '28', 'rId28'), ('FigS2b', '29', 'rId29'), ('FigS2c', '30', 'rId30'), ('FigS2d', '31', 'rId31'), ('FigS3a', '32', 'rId32'), ('FigS3b', '33', 'rId33'), ('FigS3c', '34', 'rId34'), ('FigS3d', '35', 'rId35'), ('FigS4', '36', 'rId36')]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; python - <<'EOF'
import zipfile,re
z=zipfile.ZipFile('SourceData.xlsx')
names=z.namelist()
ss=[]
if 'xl/sharedStrings.xml' in names:
    s=z.read('xl/sharedStrings.xml').decode()
    ss=[re.sub('<[^>]+>','',m) for m in re.findall(r'<si>(.*?)</si>',s,re.S)]
rels=z.read('xl/_rels/workbook.xml.rels').decode()
rmap=dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"',rels)) or {b:a for a,b in re.findall(r'Target="([^"]+)"[^>]*Id="(rId\d+)"',rels)}
def sheet(rid):
    x=z.read('xl/'+rmap[rid].lstrip('/').replace('xl/','')).decode()
    rows=[]
    for r in re.findall(r'<row[^>]*>(.*?)</row>',x,re.S):
        row=[]
        for t,v in re.findall(r'<c [^>]*?(?:t="(\w+)")?[^>]*>(?:<v>([^<]*)</v>|<is>.*?</is>)?</c>',r,re.S):
            if t=='s': row.append(ss[int(v)])
            else:
                try: row.append(float(v))
                except: row.append(v)
        rows.append(row)
    return rows
import numpy as np
for name,rid in [('Fig2b','rId1'),('Fig4b','rId10'),('Fig4c','rId11'),('Fig4d','rId12'),('Fig4e','rId13')]:
    rows=sheet(rid); hdr=rows[0]; data=np.array([[float(c) if c!='' else np.nan for c in r] for r in rows[1:]])
    print(name,hdr)
    for j,h in enumerate(hdr[1:],1):
        if 'se' in h: continue
        v=data[:,j]
        if name=='Fig2b': print('  ',h,'peak ms',int(np.nanargmax(v[10:980]))+10)
        else: print('  ',h,'peak sess',int(np.nanargmax(v))+1,'max %.4g last %.4g s10 %.4g'%(np.nanmax(v),v[-1],v[9]))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 22, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; python - <<'EOF'
import zipfile,re
z=zipfile.ZipFile('SourceData.xlsx')
ss=[]
if 'xl/sharedStrings.xml' in z.namelist():
    s=z.read('xl/sharedStrings.xml').decode()
    ss=[re.sub('<[^>]+>','',m) for m in re.findall(r'<si>(.*?)</si>',s,re.S)]
def sheet(i):
    x=z.read(f'xl/worksheets/sheet{i}.xml').decode()
    rows=[]
    for r in re.findall(r'<row[^>]*>(.*?)</row>',x,re.S):
        row=[]
        for attrs,body in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)',r,re.S):
            v=re.search(r'<v>([^<]*)</v>',body or '')
            t=re.search(r't="(\w+)"',attrs)
            if t and t.group(1)=='s': row.append(ss[int(v.group(1))])
            elif t and t.group(1)=='inlineStr': row.append(re.sub('<[^>]+>','',body))
            else: row.append(float(v.group(1)) if v else float('nan'))
        rows.append(row)
    return rows
for name,i in [('Fig2b',1),('Fig4b',10),('Fig4c',11),('Fig4d',12),('Fig4e',13)]:
    rows=sheet(i); hdr=rows[0]; data=rows[1:]
    print(name,hdr)
    for j,h in enumerate(hdr[1:],1):
        if '_se' in h: continue
        v=[r[j] for r in data]
        if name=='Fig2b':
            seg=v[10:980]; print('  ',h,'peak ms',seg.index(max(seg))+10)
        else:
            m=max(v); print('  ',h,'peak sess',v.index(m)+1,'max %.4g last %.4g'%(m,v[-1]))
EOF
```

```
Fig2b ['post_stim', 'spike_mean00', 'spike_se00', 'spike_mean10', 'spike_se10', 'spike_mean01', 'spike_se01', 'spike_mean11', 'spike_se11']
   spike_mean00 peak ms 972
   spike_mean10 peak ms 10
   spike_mean01 peak ms 10
   spike_mean11 peak ms 10
Fig4b ['session #', 'Phi_R_mc_mean', 'Phi_R_mc_se']
   Phi_R_mc_mean peak sess 38 max 3.97e-05 last 1.246e-05
Fig4c ['session #', 'tau=1ms', 'tau=2ms', 'tau=4ms', 'tau=8ms', 'tau=16ms', 'tau=32ms', 'tau=64ms']
   tau=1ms peak sess 24 max 5.092e-06 last 1.899e-06
   tau=2ms peak sess 25 max 1.393e-05 last 7.269e-06
   tau=4ms peak sess 25 max 2.496e-05 last 1.42e-05
   tau=8ms peak sess 25 max 2.811e-05 last 1.673e-05
   tau=16ms peak sess 25 max 3.133e-05 last 1.598e-05
   tau=32ms peak sess 30 max 3.411e-05 last 1.464e-05
   tau=64ms peak sess 38 max 3.847e-05 last 1.16e-05
Fig4d ['session #', 'main_complex_size_mean', 'main_complex_size_se']
   main_complex_size_mean peak sess 55 max 0.1239 last 0.05485
Fig4e ['experiment #', 'session #', 'Phi_R_mc', 'main_complex_size']
   session # peak sess 100 max 100 last 100
   Phi_R_mc peak sess 2524 max 0.0008986 last 6.181e-05
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; python - <<'EOF'
import zipfile,re
z=zipfile.ZipFile('SourceData.xlsx')
x=z.read('xl/worksheets/sheet1.xml').decode()
rows=[]
for r in re.findall(r'<row[^>]*>(.*?)</row>',x,re.S)[1:]:
    rows.append([float(v) for v in re.findall(r'<v>([^<]*)</v>',r)])
for col,name in [(3,'10'),(5,'01'),(7,'11'),(1,'00')]:
    v=[r[col] for r in rows]
    print(name,' '.join('%d:%.4f'%(t,v[t]) for t in [10,15,20,30,40,50,60,80,100,120,140,160,180,200,250,300,400,600,900]))
    seg=v[30:980]; print('   max after 30 ms at',seg.index(max(seg))+30, ' max after 50 ms at', v[50:980].index(max(v[50:980]))+50)
EOF
```

```
10 10:0.0117 15:0.0080 20:0.0066 30:0.0046 40:0.0039 50:0.0039 60:0.0042 80:0.0046 100:0.0046 120:0.0045 140:0.0043 160:0.0040 180:0.0036 200:0.0033 250:0.0023 300:0.0017 400:0.0010 600:0.0005 900:0.0003
   max after 30 ms at 96  max after 50 ms at 96
01 10:0.0126 15:0.0089 20:0.0073 30:0.0050 40:0.0042 50:0.0041 60:0.0041 80:0.0044 100:0.0045 120:0.0045 140:0.0044 160:0.0041 180:0.0037 200:0.0033 250:0.0024 300:0.0017 400:0.0010 600:0.0005 900:0.0003
   max after 30 ms at 30  max after 50 ms at 112
11 10:0.0301 15:0.0223 20:0.0198 30:0.0180 40:0.0189 50:0.0194 60:0.0193 80:0.0186 100:0.0183 120:0.0179 140:0.0169 160:0.0155 180:0.0137 200:0.0119 250:0.0081 300:0.0057 400:0.0027 600:0.0009 900:0.0002
   max after 30 ms at 53  max after 50 ms at 53
00 10:0.0003 15:0.0003 20:0.0003 30:0.0003 40:0.0003 50:0.0003 60:0.0003 80:0.0003 100:0.0003 120:0.0003 140:0.0003 160:0.0003 180:0.0003 200:0.0003 250:0.0003 300:0.0003 400:0.0003 600:0.0003 900:0.0004
   max after 30 ms at 972  max after 50 ms at 972
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -rn -B2 -A3 "derivation" claims/*.yaml | grep -v mayama | grep -n "data:\|kind:\|where:" | head -15; grep -n "kind" docs/protocol.md | head -20
```

```
254:     or subjects, a claim of its own (`kind: link`) tests the link. Link
565:  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
```

**Agent**

No precedent for theory claims, so I'm leaving those two as written. Next I'm checking the Table S1 claim's "ΔR² positive in most experiments" condition against the paper's Fig. S1a Source Data.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; python - <<'EOF'
import zipfile,re
z=zipfile.ZipFile('SourceData.xlsx')
x=z.read('xl/worksheets/sheet26.xml').decode()
rows=[[float(v) for v in re.findall(r'<v>([^<]*)</v>',r)] for r in re.findall(r'<row[^>]*>(.*?)</row>',x,re.S)[1:]]
print(len(rows), sum(r[1]>0 for r in rows), sum(r[2]>0 for r in rows))
EOF
```

```
27 24 22
Shell cwd was reset to
```

**Agent**

Fig. S1a Source Data has ΔR² > 0 in 24 of 27 experiments without t and 22 of 27 with t, so that condition holds. Making the edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mayama-2025.yaml",
 "old_string": "    code). Readings (a) all recorded electrodes, (b) the preferring electrodes (M2). Reproduced when,\n    under one reading, the peak of the curve for each stimulated state lies between 100 and 200 ms.",
 "new_string": "    code). Readings (a) all recorded electrodes, (b) the preferring electrodes (M2). The statement\n    is loose. In the paper's own Source Data (sheet Fig2b, code repository at commit 17fdaeeb) the\n    largest value of each stimulated state's curve is at 10 ms, the first plotted bin, and the\n    100 to 200 ms peak is a later hump. So the peak is read as the late maximum, the largest value\n    after the curve's minimum over 10 to 100 ms; in the Source Data it is at 96, 112 and 53 ms for\n    (1,0), (0,1) and (1,1). Reproduced when, under one reading, each stimulated state's curve has a\n    late maximum above that minimum, and the late maxima of (1,0) and (0,1) lie within 90 to 220\n    ms (100 to 200 ms widened by 10% of each bound). The late maxima of all three states are\n    reported next to the Source Data values."
}
```

```
The file claims/mayama-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mayama-2025.yaml",
 "old_string": "    model (or, for the single-predictor models, of Phi ~ BS and Phi ~ BS + t), its tau^2 is above\n    the matching Bayesian-surprise tau^2, the first three are not significant (p >= 0.05) and all\n    four lie inside their intervals; partially reproduced when the order of coefficients holds\n    but a significance or interval condition fails.",
 "new_string": "    model (or, for the single-predictor models, of Phi ~ BS and Phi ~ BS + t), its I^2 is above\n    the matching Bayesian-surprise I^2, the first three are not significant (p >= 0.05) and all\n    four lie inside their intervals; partially reproduced when the order of coefficients holds\n    but a heterogeneity, significance or interval condition fails. \"More heterogeneous\" is read\n    by I^2, which is higher for accuracy in all four of the paper's pairs (99.3, 97.3, 97.5, 95.4\n    against 85.3, 95.9, 94.1, 94.4); by tau^2 the paper's own values fail in Phi ~ BS + Acc + t\n    (0.059 against 0.078), so tau^2 is reported, not required."
}
```

```
The file claims/mayama-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/mayama-2025.yaml",
 "old_string": "    most experiments (Supplementary Figure S1a). Reproduced when the pattern holds and at least\n    80% of the 30 values are within tolerance; partially",
 "new_string": "    most experiments (Supplementary Figure S1a). Reproduced when the pattern holds and at least\n    80% of the 30 values are within tolerance (a share set here; the paper gives none); partially"
}
```

```
The file claims/mayama-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  tail -3 claims/mayama-2025.yaml; grep -n "^checks" claims/mayama-2025.yaml; grep -h -A8 "^checks:" claims/*.yaml | head -20
```

```
criterion: A derivation, not tested on data. It may be checked on the one-dimensional example
    of the Supplementary Note (m = tanh(Jm), lambda = J(1 - m^2)), where lambda rises with J up to
    J = 1 and falls on the ordered branch.
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
--
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/mayama-2025.yaml <<'EOF'
checks:
- date: 2026-12-12
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2b-psth-peak. The criterion asked for the curve's peak to lie between 100 and 200 ms. The paper's own Source Data (sheet Fig2b, code repository at commit 17fdaeeb) has the maximum of every stimulated state at 10 ms and a later hump at 96, 112 and 53 ms for (1,0), (0,1) and (1,1), so the criterion failed on the paper's own curve. The peak is now read as the late maximum after the curve's minimum over 10 to 100 ms; the range is widened to 90 to 220 ms as the protocol sets for a reported range; it is required of (1,0) and (0,1), and the (1,1) value is reported.
  - figs3-accuracy-coefficients-weaker. The criterion required the accuracy tau^2 to exceed the Bayesian-surprise tau^2 in every model, which the paper's own values fail in Phi ~ BS + Acc + t (0.059 against 0.078, Supplementary Figures S2d and S3d). "More heterogeneous" is now judged by I^2, which is higher for accuracy in all four of the paper's pairs; tau^2 is reported.
  - tables1-regressions. The 80% share of values within tolerance is now marked as set here, since Table S1 gives no such rule.
  - Checked and left as written. The quotes, sources, p-values, intervals and tolerances (each CI-based tolerance is the distance to the farther bound) match the text; M1 to M9 match Fig2b.py, Fig2c-d.py, Fig3.py, Fig4.py, Fig5.py and utils.py at commit 17fdaeeb; the interior-peak rule of fig4c-hill-at-each-tau and fig4d-main-complex-size-hill agrees with the paper's Source Data (peaks at sessions 24 to 38 for the seven scales and 55 for main-complex size); the ΔR^2 condition of tables1-regressions agrees with Source Data sheet FigS1a (positive in 24 and 22 of 27 experiments).
  - Open. The paper's sentence on Fig. 2b fits its own (1,1) curve only loosely (late maximum at 53 ms), so fig2b-psth-peak rests on the reading above. The interior-peak windows (sessions 11 to 90) and the shares of scales in fig4c-hill-at-each-tau, and the thresholds of sourcedata-link, are set here since the paper gives no test. Open details P (preferring-electrode rule) and C (negative PhiR in the min cut) remain open with the readings the header names.
  - Open. The two theory claims are derivations with no data; data elsewhere with a where of no data is kept as no claim kind fits them better.
EOF
python tools/claims_check.py claims/mayama-2025.yaml paper/10.48550-arxiv.2510.04084.txt; python -c "import yaml;d=yaml.safe_load(open('claims/mayama-2025.yaml'));print(len(d['checks'][-1]['changes']))"; grep -c "—\|rather" claims/mayama-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker still reports **`claims/mayama-2025.yaml: 25 claims, 24 quotes, 57 statistical values, 0 problems`** after my edits. I compared every claim with the paper and with the paper's code at the cited commit (17fdaee), which I cloned to a temporary folder. I read the paper's published Source Data (`SourceData.xlsx` in that repository) but none of the dataset's data. The file is not committed.

**Changes, by claim**
- **fig2b-psth-peak**: The criterion asked for the peak to fall between 100 and 200 ms, and it failed on the paper's own Source Data. There, every stimulated condition's curve is highest at 10 ms, the first plotted bin, and the 100 to 200 ms "peak" is a later hump at 96, 112 and 53 ms for the three conditions. The peak now means that later maximum, the largest value after the curve's low point within 10 to 100 ms. It must fall within 90 to 220 ms for (1,0) and (0,1), which is the protocol's widening of a reported range; the (1,1) value is only reported.
- **figs3-accuracy-coefficients-weaker**: The criterion required the accuracy coefficient's between-experiment variance (tau^2) to exceed the Bayesian-surprise one in all four models. The paper's own values fail this in the model with both predictors and session index (0.059 against 0.078). "More heterogeneous" is now judged by I^2, which is higher for accuracy in all four of the paper's pairs; tau^2 is still reported.
- **tables1-regressions**: The rule that 80% of the 30 values must be within tolerance is now marked as set here, since the paper gives no such rule.
- **Left as written**: I found nothing wrong in the other claims:
  - **Quotes, p-values and tolerances**: they match the text, and each interval-based tolerance is the distance to the interval's farther bound.
  - **Shared methods M1 to M9**: they match the scripts.
  - **Fig. 4c and 4d peak rule**: it agrees with the Source Data, where the curves peak at sessions 24 to 38 and 55.
  - **Fig. S1a condition**: it agrees with the Source Data, where the R² difference is positive in 24 and 22 of 27 experiments.
  - **Coverage**: every main finding has a claim, and none comes from outside the paper.

**Still open**
- The paper's Fig. 2b sentence fits its own (1,1) curve only loosely, so that claim rests on the "later maximum" reading.
- Several rules are set in the file because the paper has no test for them: the session 11 to 90 window and the share of time scales in the fig4c and fig4d claims, and the matching thresholds of the claim that links the dataset to the paper's Source Data.
- Two method details stay open with both readings named: which rule picks the preferring electrodes, and how negative edge weights are treated in the minimum cut.
- The two theory claims are derivations with no data. I kept them marked `data: elsewhere` because no data kind fits them better.

**Ready: yes.** The last `checks` entry says `ready: true`.

## End of run

33 turns, 3 minutes, $2.12 at API prices, result: success.
