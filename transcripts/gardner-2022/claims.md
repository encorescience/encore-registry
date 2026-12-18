# gardner-2022 · claims · run 49985047095

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls; ls paper claims tools; grep -n "^#" docs/protocol.md
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 555 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l paper/*.txt; head -30 paper/*.txt; cat papers/datasets/gardner-2022.yaml; ls schemas; ls targets | head; grep -rl "R5FR-EDG" --include=*.yaml . 2>/dev/null | grep -v node_modules | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat papers/match/ebrains-r5fr-edg.yaml; grep -n -i -B2 -A10 "r5fr-edg" targets/ebrains_choices.yaml | head -40; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  s=json.dumps(t)
  if 'R5FR' in s.upper(): print(json.dumps(t,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:r5fr-edg names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: r5fr-edg
date: '2026-12-17'
papers:
- doi: 10.1038/s41586-021-04268-7
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset is the data of Vollan et al. 2025 (doi 10.1038/s41586-024-08527-1), which names EBRAINS 10.25493/R5FR-EDG; this paper names its own figshare deposit. The dataset holds Neuropixels MEC grid-module recordings in the same tasks (open field, wagon-wheel track, sleep) from the same lab, so some of rats Q, R and S may be among its sessions, but no source maps those rats to the dataset's rat IDs.
  data_in:
  - https://figshare.com/articles/dataset/Toroidal_topology_of_population_activity_in_grid_cells/16764508
  evidence:
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat schemas/claims.schema.json | head -150; ls -t claims/*.yaml | head -3
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 133 more lines not kept]
```

**Agent**

The dataset (EBRAINS R5FR-EDG) is Vollan et al. 2025's deposit; this paper's own data are on figshare. I'll note that in the file. Now reading the schema remainder and the paper.

**Agent calls Bash**

```bash
cd  sed -n 150,400p schemas/claims.schema.json; head -40 claims/zhuang-2025.yaml
```

```
"minLength": 1
          },
          "datasets": {
            "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
            "type": "array",
            "items": {
              "type": "string"
            },
            "minItems": 1
          }
        },
        "allOf": [
          {
            "not": {
              "required": [
                "quote",
                "inferred"
              ]
            }
          },
[... 224 more lines not kept]
```

**Agent**

Now the paper text in full.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-021-04268-7.txt",
 "offset": 30,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-021-04268-7.txt",
 "offset": 30,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=140{print NR": "length($0)": "substr($0,1,110)}' paper/*.txt | grep -v ": 0: "
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-021-04268-7.txt",
 "offset": 143,
 "limit": 14
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-021-04268-7.txt",
 "offset": 159,
 "limit": 40
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-021-04268-7.txt",
 "offset": 199,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-021-04268-7.txt",
 "offset": 319,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=429{print NR": "length($0)": "substr($0,1,160)}' paper/*.txt | grep -v ": 0: "
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and supplement are present. Next, the linked code.

**Agent calls Bash**

```bash
cd  sed -n 487p paper/*.txt; sed -n 491p paper/*.txt; curl -s -m 30 https://api.figshare.com/v2/articles/16764508 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d.get('title'),d.get('version'),d.get('modified_date'))
for f in d['files']: print(f['name'],f['size'],f['download_url'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 600 -o gt.zip https://ndownloader.figshare.com/files/35078602 && ls -la gt.zip && unzip -l gt.zip | grep -v -E "\.(npz|mat|npy|pkl|h5)$" | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; rm -f gt.zip; for v in 1 2 3 4 5; do curl -s -m 30 https://api.figshare.com/v2/articles/16764508/versions/$v | python3 -c "
import json,sys;d=json.load(sys.stdin);print('$v',d.get('modified_date'))
for f in d.get('files',[]): print('  ',f['name'],f['size'],f['download_url'])"; done; curl -s -m 30 https://api.github.com/repos/erikher/GridCellTorus | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('full_name'),d.get('description'),d.get('pushed_at'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for id in 31063417 31023268 31023142; do curl -sL -m 600 -o v.zip https://ndownloader.figshare.com/files/$id; echo "== $id"; unzip -l v.zip | grep -v -E "\.(npz|mat|npy|pkl|h5)$"; done; rm -f v.zip
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/erikher/GridCellTorus.git && cd GridCellTorus && git log --oneline | head -5 && git ls-files && cat README* | head -60
```

```
ce920c1 Update README.md
af6d766 Add files via upload
bcd33d0 Add files via upload
4459055 Add files via upload
a5b402c Add files via upload
Analysis - Number of PCs.ipynb
Analysis - Number of neurons needed to detect torus.ipynb
Analysis - Number of peaks in ratemaps.ipynb
BU/GridCellTorus_all.py
BU/Source_code-Copy1.py
BU/utils.py
Draw figures.ipynb
Fit GLM model.ipynb
Information score.ipynb
LICENSE
Persistent homology analysis.ipynb
Preservation of toroidal rate maps.ipynb
README.md
Simulate CANN and idealized Tori.ipynb
Subcluster grid cells.ipynb
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/GridCellTorus; git rev-parse HEAD; git log -1 --format=%cd; for f in "Persistent homology analysis.ipynb" "Preservation of toroidal rate maps.ipynb" "Information score.ipynb" "Fit GLM model.ipynb"; do echo "######## $f"; python3 -c "
import json,sys
nb=json.load(open(sys.argv[1]))
for c in nb['cells']:
  if c['cell_type'] in('code','markdown'):
    s=''.join(c['source']).strip()
    if s: print('---',c['cell_type']);print(s[:2500])
" "$f"; done | head -700
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d24fc4-57f2-4741-bfd3-3d98ed07a6b5/tool-results/b9ohjln7v.txt

Preview (first 2KB):
ce920c1d849edc6b6eb40dc091f38f27b1226009
Fri Mar 17 11:13:24 2023 +0100
######## Persistent homology analysis.ipynb
--- code
import matplotlib.pyplot as plt
import h5py
import numpy as np 
from ripser import Rips, ripser
from sklearn import preprocessing
from scipy.spatial.distance import cdist, pdist, squareform
from scipy.ndimage import gaussian_filter1d, gaussian_filter
from scipy.stats import binned_statistic_2d, pearsonr
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
from scipy.sparse.linalg import lsmr
from scipy import stats
[... 42 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d24fc4-57f2-4741-bfd3-3d98ed07a6b5/tool-results/b9ohjln7v.txt",
 "offset": 60
}
```

```
60	#                                                ('Q', '2', 'OF', ''),
61	#                                                ('Q', '1', 'WW', ''),
62	#                                                ('Q', '2', 'WW', ''),
63	#                                                ('Q', '1', 'REM', ''),
64	#                                                ('Q', '2', 'REM', ''),
65	#                                                ('Q', '1', 'SWS', ''),
66	#                                                ('Q', '2', 'SWS', ''),
67	#                                                ('S', '1', 'OF', ''),
68	#                                                ('S', '1', 'WW', ''),
69	#                                                ('S', '1', 'REM', ''),
70	#                                                ('S', '1', 'SWS', '')
71	                                                ):
72	    if sess_name in ('OF', 'WW'):
73	        sspikes,__,__,__,__ = get_spikes(rat_name, mod_name, d
74	######## Preservation of toroidal rate maps.ipynb
75	--- code
76	for rat_name, mod_name, sess_name, day_name in (('R', '1', 'OF', 'day1'),
77	                                                ('R', '2', 'OF', 'day1'),
78	                                                ('R', '3', 'OF', 'day1'),
79	                                                ('R', '1', 'WW', 'day1'),
[... 624 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/GridCellTorus; python3 - <<'EOF'
import json,re
for f in ["Persistent homology analysis.ipynb","Fit GLM model.ipynb","Subcluster grid cells.ipynb","Draw figures.ipynb"]:
    nb=json.load(open(f))
    src="\n".join("".join(c['source']) for c in nb['cells'] if c['cell_type']=='code')
    print("#####",f,len(src))
    for kw in ["roll","shuffle","wilcoxon","kruskal","dunn","alternative","maxdim","np.percentile","max("]:
        for m in re.finditer(kw,src):
            s=src.rfind("\n",0,m.start()-200); e=src.find("\n",m.end()+200)
            print("  [",kw,"]",src[max(s,0):e].replace("\n","\n    ")[:500]); break
EOF
grep -n "def get_corr_dist" -A45 utils.py | head -70
```

```
##### Persistent homology analysis.ipynb 10116
  [ roll ] 
            np.random.seed(s)
            shift = np.zeros(num_neurons, dtype = int)
            for n in range(num_neurons):
                shifti = int(np.random.rand()*len(sspikes[:,0]))
                sspikes[:,n] = np.roll(sspikes[:,n].copy(), shifti)
                shift[n] = shifti
                
        times_cube = np.arange(0,len(sspikes[:,0]),num_times)
        movetimes = np.sort(np.argsort(np.sum(sspikes[times_cube,:],1))[-active_times:])
  [ maxdim ] 
    from scipy import optimize
    import sys
    import numba
    from utils import *
    bRoll = False
    dim = 6
    ph_classes = [0,1] # Decode the ith most persistent cohomology class
    num_circ = len(ph_classes)
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/GridCellTorus; python3 - <<'EOF'
import json
nb=json.load(open("Persistent homology analysis.ipynb"))
for c in nb['cells']:
    if c['cell_type']=='code':
        s="".join(c['source'])
        if 'movetimes' in s or 'ripser(' in s: print(s[2500:9000]); print('=====')
EOF
grep -n "def get_spikes" -A60 utils.py | grep -n -i -E "speed|2.5|smooth|sigma|res|def |filt" | head -30; grep -n "def sample_denoising" -A5 utils.py | head
```

```
ay_name, sess_name, bType = 'pure',
                                         bSmooth = True, bSpeed = True, folder = folder )
    else:
        sspikes = get_spikes(rat_name, mod_name, day_name, sess_name, bType = 'pure', bSmooth = True, bSpeed = False, folder = folder)
        
    num_neurons = len(sspikes[0,:])

    if bRoll:
        np.random.seed(s)
        shift = np.zeros(num_neurons, dtype = int)
        for n in range(num_neurons):
            shifti = int(np.random.rand()*len(sspikes[:,0]))
            sspikes[:,n] = np.roll(sspikes[:,n].copy(), shifti)
            shift[n] = shifti
            
    times_cube = np.arange(0,len(sspikes[:,0]),num_times)
    movetimes = np.sort(np.argsort(np.sum(sspikes[times_cube,:],1))[-active_times:])
    movetimes = times_cube[movetimes]

    dim_red_spikes_move_scaled,__,__ = pca(preprocessing.scale(sspikes[movetimes,:]), dim = dim)
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/GridCellTorus; sed -n 767,860p utils.py; grep -n "def information_score" -A12 utils.py
```

```
def get_spikes(rat_name, mod_name, day_name = '', sess_name = '', bType = None, bSmooth = True, 
               bBinned = True, bSpeed = True, bStart = False, smoothing_width = -1, folder = ''):
    if np.str.upper(rat_name) == 'R':
        f = np.load(folder + 'rat_r_' + day_name + '_grid_modules_1_2_3.npz', allow_pickle = True)
    elif np.str.upper(rat_name) == 'Q':
        f = np.load(folder + 'rat_q_grid_modules_1_2.npz', allow_pickle = True)
    elif np.str.upper(rat_name) == 'S':
        f = np.load(folder + 'rat_s_grid_modules_1.npz', allow_pickle = True)
    else:
        print('Correct rat name was not given')
        return
    spikes_all = f['spikes_mod' + str(mod_name)][()]
    t = f['t']
    if bSpeed:
        x = f['x']
        y = f['y']
    f.close()
    cell_inds = np.arange(len(spikes_all))
    if bType:    
        f = np.load('is_conjunctive_all.npz', allow_pickle = True)
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/GridCellTorus; python3 - <<'EOF'
import json
for f,kws in [("Analysis - Number of peaks in ratemaps.ipynb",["sig","smooth","width"]),("Information score.ipynb",["shuffle","roll","perm","percentile"]),("Fit GLM model.ipynb",["wilcoxon","shuffle","null","> 0","LAM","Lam"]),("Subcluster grid cells.ipynb",["kruskal","dunn","posthoc","80","tomato","Tomato","k ="]),("Analysis - Number of neurons needed to detect torus.ipynb",["0.25","70","50","1.25","0.75"])]:
    nb=json.load(open(f)); print("#####",f)
    for c in nb['cells']:
        if c['cell_type']!='code': continue
        for line in "".join(c['source']).split("\n"):
            if any(k in line for k in kws): print("   ",line.strip()[:160])
EOF
```

```
##### Analysis - Number of peaks in ratemaps.ipynb
    sigs = [0, 1, 2, 3, 4, 5, 6,7,8,9,10]
    num_peaks = np.zeros((num_neurons, len(sigs)))
    for s, sig in enumerate(sigs):
    data = gaussian_filter(mtot, sigma = sig, mode = 'constant')
    sigs = [0, 1, 2, 3, 4, 5, 6,7,8,9,10]
    ax1.plot(sigs, np.sum(num_peaks[:,:]==1,0)/num_neurons)
    numneurs = np.zeros((len(sigs), 3))
    for i in sigs:
##### Information score.ipynb
##### Fit GLM model.ipynb
    for LAM in (np.sqrt(1),np.sqrt(10),np.sqrt(100),np.sqrt(1000)):
    num_bins, True, LAM, GoGaussian, nF2)
    np.savez_compressed('Toroidal_topology_grid_cell_data/Results/' + file_name + '_1_G_sd' + str(int(LAM)),
    np.savez_compressed('Toroidal_topology_grid_cell_data/Results/' + file_name + '_1_P_sd' + str(int(LAM)),
    from scipy.stats import wilcoxon
    for LAM in (np.sqrt(1),np.sqrt(10),np.sqrt(100),np.sqrt(1000)):
    p  = wilcoxon(torscores-spacescores, alternative='greater')
    from scipy.stats import wilcoxon
    for LAM in (np.sqrt(1),np.sqrt(10),np.sqrt(100),np.sqrt(1000)):
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 41 more lines not kept]
```

**Agent**

Now writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/gardner-2022.yaml",
 "content": "# Claims for Gardner, Hermansen, Pachitariu, Burak, Baas, Dunn, Moser & Moser (2022), \"Toroidal\n# topology of population activity in grid cells\", Nature 602:123-128, doi:10.1038/s41586-021-04268-7.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-17,\n# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or\n# files; only its title and description on the archive were read.\n#\n# Text read: the version of record (open access), full text as served by Europe PMC (PMC8810387,\n# JATS XML flattened), with its main text, figure and Extended Data legends and Methods, and its\n# one supplement, 41586_2021_4268_MOESM1_ESM.pdf (Supplementary Data, the per-cell tuning plots of\n# every module, and Supplementary Methods, the theory of the six principal components and of\n# persistent cohomology). No PDF of the main paper was available, so tables shown only as images\n# (Extended Data Fig. 2g, cell counts per module; Extended Data Fig. 5e, rhombus side lengths and\n# angles; Extended Data Fig. 9C, sleep times) could not be read; no claim takes numbers from them.\n#\n# Code read. The paper's Code availability statement points to figshare article 16764508; every\n# version of that article (1 to 6) holds only data files (spike-time npz files and session lists),\n# no code. The authors' code is in GitHub erikher/GridCellTorus, commit ce920c1 (2023-03-17),\n# whose README cites this paper and the same figshare deposit; the paper itself does not link it.\n# It holds Jupyter notebooks for the persistence analysis and cohomological decoding (Persistent\n# homology analysis.ipynb), toroidal alignment and preservation of toroidal rate maps, the\n# information score and GLM fits, the cell-class clustering (Subcluster grid cells.ipynb, Gudhi\n# ToMATo), the number of PCs, the number of cells needed to detect a torus, the number of peaks\n# in toroidal rate maps, simulated CAN models and idealized tori, and utils.py. It is cited here\n# as \"the authors' code\". What it settles: the per-module tests of toroidal against spatial\n# information content and deviance are one-sided Wilcoxon signed-rank tests on the per-cell\n# differences (scipy wilcoxon, alternative 'greater'); the shuffle of toroidal tuning preservation\n# permutes cell identities in one session 1,000 times (seed 47), with distances as the L2 norm of\n# the wrapped angular differences of the two centres of mass; conjunctive cells are read from a\n# precomputed file, is_conjunctive_all.npz. Where it disagrees with the Methods: the persistence\n# notebook samples the denoised point cloud with k = 1,000 neighbours where the Methods give\n# k = 1,500, and computes bars only up to dimension 1 (maxdim = 1); the Methods come first and the\n# code's choices are variants.\n#\n# Data the paper used. Three male Long Evans rats (Q, R and S) implanted with Neuropixels probes in\n# MEC-parasubiculum (Q and R bilateral phase 3A single-shank probes, S a unilateral 2.0 four-shank\n# probe), four recording sessions in all (rat Q, rat R day 1, rat R day 2, rat S), 7,671 single\n# units, 546 to 2,571 per recording; head position and direction from OptiTrack. Conditions: open\n# field foraging (OF, 1.5 x 1.5 m), wagon-wheel track foraging (WW; rat R day 1, rat Q, rat S, with\n# two WW sessions concatenated for S), and sleep in a rest box classified as REM and slow-wave sleep\n# (SWS; rat R day 2, rat Q, rat S; rat R day 1 had no rest session). Six grid modules: R1, R2, R3\n# (rat R, recorded on both days), Q1, Q2 and S1, from UMAP and DBSCAN clustering of OF rate-map\n# autocorrelograms; within them pure grid cells (head-direction mean vector length at most 0.3)\n# and conjunctive grid x direction cells. Pure grid cells per module: OF and WW day 1, R1 93, R2 149,\n# R3 145, Q1 94, Q2 65, S1 73; day 2 and sleep, R1 111, R2 152, R3 165, Q1 94, Q2 65, S1 72. In\n# total 27 module and condition combinations were analysed.\n#\n# The dataset. The paper deposited its data at figshare (article 16764508). The dataset this file\n# is read for, EBRAINS 10.25493/R5FR-EDG (\"Left-right-alternating theta sweeps in the\n# entorhinal-hippocampal spatial map\"), was published with Vollan et al. 2025 by the same lab: 19\n# rats with Neuropixels probes in MEC and hippocampus, open field, wagon-wheel maze, other mazes and\n# sleep, spike-sorted units and grid modules. Whether rats Q, R and S and their sessions are among\n# its recordings is for the author to find; no source read here maps them. The claims are written\n# with data \"dataset\", the paper's own recordings.\nschema_version: 2\npaper: doi:10.1038/s41586-021-04268-7\nclaims:\n- id: recordings-yield\n  statement: Four recordings in three rats gave 7,671 single units in MEC-parasubiculum (546 to 2,571\n    per recording), among which six grid modules were found, with 140 to 544 grid cells per session\n    (7.8% to 25.6% of the cells) and 66 to 189 grid cells per module, pure and conjunctive together.\n  source: Results, Visualization of toroidal manifold, paragraph 1; Extended Data Fig. 2a-d, g\n  quote: We recorded extracellular spikes of a total of 7,671 single units in layers II and III of the\n    MEC–parasubiculum region ... from 546 to 2,571 cells per recording ... we identified six grid\n    modules across all rats (4 recording sessions, from 140 to 544 grid cells per session; 7.8% to\n    25.6% of total number of cells ... from 66 to 189 grid cells per module\n  expected:\n  - quantity: single units, all recordings\n    value: 7671\n    tolerance: 767\n  - quantity: grid modules\n    value: 6\n    tolerance: 0\n  - quantity: grid cells per session, range\n    value: 140\n    unit: lower bound of a range 140 to 544\n  - quantity: grid cells per session, range\n    value: 544\n    unit: upper bound of a range 140 to 544\n  - quantity: grid cells per module, range\n    value: 66\n    unit: lower bound of a range 66 to 189\n  - quantity: grid cells per module, range\n    value: 189\n    unit: upper bound of a range 66 to 189\n  criterion: Units are those kept by the Methods (Spike sorting and single-unit selection), at most\n    1% of interspike intervals below 2 ms and mean rate from 0.05 to 10 Hz over the recording; grid\n    modules are found as in the Methods (Grid module classification), 10 cm bin OF rate maps, their\n    autocorrelograms with the centre (under 30 cm) and the outside (over 100 cm) removed,\n    z-standardized, UMAP (manhattan, n_neighbors 5, min_dist 0.05, spectral init) and DBSCAN\n    (minimum 30 points, eps 0.6 to 1.0), all clusters but the largest being modules, with R1a and\n    R1b merged. If the dataset gives module labels, those are used and the clustering is a variant.\n    The counts hold inside their ranges widened by 10% of each bound (protocol); the module count\n    must be six exactly, a count with no spread. The eps for each recording is open within 0.6 to\n    1.0; every value in that range is run, and the count holds under any of them.\n- id: ed2f-grid-scores-of-above-ww\n  statement: Grid periodicity is weaker on the wagon-wheel track than in the open field; even after\n    masking the OF rate map to the bins visited in WW, grid scores are higher in OF (0.677 against\n    0.360, 618 cells) in all six modules.\n  source: Extended Data Fig. 2e, f legend; Results, Tori persist despite grid distortions, paragraph 1\n  quote: In all modules, grid scores in the “masked” OF condition were higher than in WW (grid score\n    mean ± S.E.M. across all cells... OF... 0.677 ± 0.017, WW... 0.360 ± 0.017, N = 618 cells, P\n    values for the 6 modules ranged from 1.26 × 10 −14 to 0.03, Z -values ranged from 2.12 to 7.71,\n    Wilcoxon signed-rank test)\n  statistics:\n  - about: masked OF against WW grid scores, per module, smallest P\n    test: Wilcoxon signed-rank test\n    statistic: Z = 7.71\n    p: 1.26e-14\n    n: 618 cells across 6 modules\n  - about: masked OF against WW grid scores, per module, largest P\n    test: Wilcoxon signed-rank test\n    statistic: Z = 2.12\n    p: 0.03\n    n: 618 cells across 6 modules\n  expected:\n  - quantity: mean grid score, masked OF\n    value: 0.677\n    tolerance: 0.017\n  - quantity: mean grid score, WW\n    value: 0.36\n    tolerance: 0.017\n  - quantity: grid cells compared\n    value: 618\n    tolerance: 62\n  criterion: Rate maps on the same 3 x 3 cm bins for both environments, the OF map masked to the bins\n    visited in WW, speed above 2.5 cm/s, smoothing as in the Methods (Spatial position and direction\n    tuning; Comparison of spatial periodicity); grid scores \"as described previously\" (ref. 28,\n    Sargolini et al. 2006). Per module a one-sided Wilcoxon signed-rank test (Methods, Data analysis\n    and statistics, \"All statistical tests were one-sided\") of masked OF against WW. Reproduced when\n    all six modules have P < 0.05 with masked OF higher and the means are within the s.e.m.\n    tolerances; partially reproduced when all six modules are significant but a mean falls outside.\n    Which grid cells form the 618 is open (pure and conjunctive cells of the six modules in the\n    sessions with WW are 2,727 pooled cell-condition maps in Extended Data Fig. 4f, not 618); the\n    readings are (a) all grid cells, pure and conjunctive, of the day 1 recordings with WW; (b) pure\n    grid cells only. The grid score variant (the annulus of the six inner peaks, or a fixed\n    annulus) is open in the text and follows ref. 28.\n- id: fig1b-umap-torus\n  statement: A UMAP embedding into three dimensions of the first six principal components of the OF\n    population activity of module R2 (149 pure grid cells, rat R day 1) shows a torus-like point\n    cloud, over which the population state moves continuously as the rat moves.\n  source: Figure 1b; Results, Visualization of toroidal manifold, paragraph 2\n  quote: Next, we applied uniform manifold approximation and projection (UMAP) to reduce the six\n    principal components into a 3D visualization. This visualization revealed a torus-like structure\n  criterion: Methods (Visualization of toroidal manifold) fix the procedure, 10 ms bins, Gaussian\n    smoothing with sigma 50 ms, bins below 2.5 cm/s removed, each cell z-scored, every 25th bin kept,\n    PCA to six components, UMAP with 3 dimensions, cosine metric, n_neighbours 5000, min_dist 0.8,\n    spectral init. The paper judges the shape by eye. Reproduced when the 3D cloud shows a ring with\n    a hole through it, judged by eye and shown; the quantitative test of the same shape is claim\n    fig1e-barcodes-of. The random seed of UMAP is not given and cannot change the topology; a\n    standard seed is used.\n- id: ed4a-six-principal-components\n  statement: In the open field, the first six principal components of each module's population\n    activity explain a particularly large part of the variance, with a sharp drop at the seventh,\n    in all modules.\n  source: Extended Data Fig. 4a legend\n  quote: Note that during OF, a particularly large amount of variance is explained by the first 6 PCs,\n    followed by a sharp drop in the 7 th PC, in all modules\n  criterion: PCA as in the Methods (Preprocessing of population activity), the 15,000 most active\n    population vectors (50 ms samples of rates smoothed with sigma 50 ms, speed above 2.5 cm/s),\n    z-scored. \"Sharp drop\" is not quantified; the readings are (a) the largest decrease in explained\n    variance between consecutive components from PC2 to PC15 is the one from PC6 to PC7; (b) the\n    largest ratio of explained variance of consecutive components in that range is PC6 to PC7.\n    Reproduced when, under one reading, it holds in all six modules in OF; partially reproduced in\n    four or five.\n- id: fig1e-barcodes-of\n  statement: In the open field, the persistent cohomology barcode of each of the six modules shows\n    one long 0D bar, two long 1D bars and one long 2D bar, the cohomology of a torus, each longer\n    than any bar of the same dimension in 1,000 shuffles in which spike trains are randomly rotated.\n  source: Results, Quantification of toroidal topology, paragraph 2; Figure 1e; Extended Data Fig. 6Aa\n  quote: For all six modules, we detected four long-lived bars representing a single 0D hole, two 1D\n    holes and a 2D hole. Their lifetimes were significantly longer than the lifetime of any bar\n    obtained in 1,000 shuffles of the data in which spike times were randomly rotated\n  statistics:\n  - test: shuffle of spike trains, random rotation, 1,000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: six modules (R1, R2, R3, Q1, Q2, S1), pure grid cells, OF\n  criterion: The procedure is in the Methods (Preprocessing of population activity; Persistent\n    cohomology). Rates from spikes convolved with a Gaussian of sigma 50 ms, sampled every 50 ms,\n    speed above 2.5 cm/s; the 15,000 vectors with the highest mean rate; z-scored, six principal\n    components; denoised to 1,200 points with cosine-distance neighbourhood strengths at k = 1,500;\n    fuzzy neighbourhood strengths at k = 800, distance as their negative logarithm; Ripser with\n    coefficients in Z47, dimensions 0 to 2. Shuffles roll each cell's rate array by an independent\n    random length, rerun the same pipeline, and the maximum lifetime over all 1,000 shuffles in each\n    dimension is the threshold. Rat R has two OF sessions; the modules are read on day 1 for Fig. 1e\n    (as the legend gives) and day 2 is shown as well. The paper's reading that additional short bars\n    are expected allows two readings of the count: (a) exactly one H1 pair and one H2 bar exceed the\n    shuffle threshold, with the third H1 and the second H2 bar below it; (b) at least the two longest\n    H1 bars and the longest H2 bar exceed it. Reproduced when, under one reading, all six modules\n    show the toroidal count (the 0D bar being the infinite one); partially reproduced in four or\n    five. The code's k = 1,000 for the denoising step is run as a variant. Fewer shuffles than\n    1,000 may be used only if recorded as a deviation, since the maximum over shuffles depends on\n    their number.\n- id: fig1f-barcodes-ww\n  statement: On the wagon-wheel track, where the grid pattern is distorted, the barcodes continue to\n    show one 0D, two 1D and one 2D bar with lifetimes well above those of shuffled data.\n  source: Results, Tori persist despite grid distortions, paragraph 1; Figure 1f; Extended Data Fig. 6Ab\n  quote: The persistent cohomology analysis continued to identify one 0D hole, two 1D holes and one 2D\n    hole with lifetimes that substantially exceeded those of shuffled data\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: As fig1e-barcodes-of, on the WW sessions (rat R day 1, rat Q, rat S with its two WW\n    sessions concatenated, as the Methods say). The text does not give the number of modules; Fig.\n    1f shows R1 to R3 and Extended Data Fig. 6Ab the others, and no module is named as failing, so\n    the claim is read as all six. Reproduced when all six modules show the toroidal count under one\n    of the readings of fig1e-barcodes-of; partially reproduced for four or five.\n- id: fig2a-hexagonal-torus\n  statement: The two circular coordinates decoded from the 1D bars map onto the open field as\n    striped patterns whose directions intersect at 60 degrees, a hexagonal (twisted) torus; for\n    module R2 the rhombus has sides of 0.67 m and 0.72 m and an angle of 60 degrees.\n  source: Results, Tori persist despite grid distortions, paragraph 1; Figure 2a; Extended Data Fig.\n    5a, b\n  quote: The two angular coordinates defined directions intersecting at 60°, identifiable as a twisted\n    torus\n  expected:\n  - quantity: angle between the decoded axes, R2 OF\n    value: 60\n    tolerance: 6\n    unit: degrees\n  - quantity: rhombus side length, R2 OF, first\n    value: 0.67\n    tolerance: 0.067\n    unit: m\n  - quantity: rhombus side length, R2 OF, second\n    value: 0.72\n    tolerance: 0.072\n    unit: m\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: Cohomological decoding and toroidal alignment as in the Methods (Cohomological\n    decoding; Toroidal alignment), cosine waves cos(omega t + k) fitted to the mean decoded\n    coordinate in 100 x 100 bins of the box, grid search then SLSQP, period 1.5 m / omega; an angle\n    above 90 degrees is mapped to its 60 degree partner as the Methods say. The two side lengths are\n    matched to the paper's in either order. The values hold within 10% (protocol). For the other\n    five modules the angle is reported; the claim is about all modules (\"directions intersecting at\n    60°\"), so it is partially reproduced when R2 holds but another module's angle lies outside 50 to\n    70 degrees, the range the Methods use to call a torus detected (Minimum number of cells for\n    torus detection). Which R2 session (day 1 or day 2) the 0.67 and 0.72 m come from is not stated;\n    Fig. 2 is of day 1 and both are run.\n- id: ed5c-rhombus-consistent\n  statement: The rhombus given by the toroidal parametrization of each condition (OF, WW, REM, SWS),\n    applied to the OF activity, keeps a consistent angle and side lengths across environments and\n    brain states, with a constant scale relationship between modules.\n  source: Extended Data Fig. 5c, e, f legend\n  quote: The consistent angle and side lengths suggest the geometry of the rhombus is retained across\n    brain states and environments, with a constant scale relationship between modules\n  depends_on:\n  - fig2a-hexagonal-torus\n  criterion: Per module and condition among the 27 combinations with a toroidal barcode, the\n    parametrization of that condition decodes the OF activity and the rhombus is fitted as in\n    fig2a-hexagonal-torus. The paper gives no number for \"consistent\"; the Methods' detection\n    heuristic (angle between 50 and 70 degrees, side lengths within 25% of each other) is used, and\n    across conditions each side length within 25% of the module's OF value is the reading of\n    \"retained\", by the same 25% bound. Reproduced when every combination passes; partially\n    reproduced when all but one or two do. The scale relationship between modules is reported (mean\n    side length per module and condition) and not judged.\n- id: ed4f-single-toroidal-field\n  statement: The vast majority of grid cells are tuned to a single location on the torus, in each\n    module and across environments.\n  source: Results, Tori persist despite grid distortions, paragraph 1; Extended Data Fig. 4f\n  quote: Consistent with CAN models, the vast majority of grid cells were tuned to a single location on\n    the torus in each module and across environments\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: Peaks counted as in the Methods (Toroidal peak detection), 1,000 points sampled from each\n    cell's 50 x 50 toroidal rate map stacked 3 x 3 into 150 x 150 bins, Gaussian smoothing of 0 to 10\n    bins (scipy gaussian_filter, mode constant), neighbours within 5 bins, peaks whose centroid falls\n    in the centre tile; 2,727 cell maps pooled across modules and conditions (Extended Data Fig. 4f).\n    The smoothing width marked in Extended Data Fig. 4f is not given in the text or code; the readings\n    are each width from 1 to 10 bins, and the paper's \"vast majority\" is read as at least 80% of maps\n    single-peaked, \"majority\" (the legend's word) as above 50%. Reproduced when at least 80% are\n    single-peaked at some width at which no cell has zero peaks; partially reproduced when the\n    largest share is between 50% and 80%. The share at every width is shown.\n- id: fig2c-information-torus-over-space\n  statement: The information carried per spike is higher for position on the torus than for position\n    in the environment in five of six modules in OF and four of six in WW (R2, R3, Q1, Q2 in both, R1\n    in OF only).\n  source: Results, Tori persist despite grid distortions, paragraph 3; Figure 2c\n  quote: For five out of six grid modules in OF and four out of six in WW, the information content\n    conveyed about position, in bits per spike, was higher for position on the torus than for position\n    in physical space\n  statistics:\n  - about: R2, R3, Q1, Q2, OF and WW\n    test: Wilcoxon signed-rank test\n    statistic: W > 1,932\n    p: 0.001\n    p_relation: \"<\"\n  - about: R1, OF\n    test: Wilcoxon signed-rank test\n    statistic: W = 4,010\n    p: 0.001\n    p_relation: \"<\"\n  - about: R1, WW\n    test: Wilcoxon signed-rank test\n    statistic: W = 2,129\n    p: 0.586\n  - about: S1, OF and WW\n    test: Wilcoxon signed-rank test\n    statistic: W = 620 in OF, W = 129 in WW\n    p: 1.0\n  expected:\n  - quantity: modules with higher toroidal information, OF\n    value: 5\n    tolerance: 0\n  - quantity: modules with higher toroidal information, WW\n    value: 4\n    tolerance: 0\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: Information content as in the Methods (Information content; Toroidal versus spatial\n    description), Skaggs information over 15 x 15 bins of each covariate; toroidal coordinates\n    decoded with the parametrization of the other environment and without the cell itself, with\n    Gaussian noise of sd 1.5 cm over the grid spacing added to them. Per module, the authors' code\n    runs a one-sided Wilcoxon signed-rank test of the per-cell differences (torus minus space). A\n    module counts when P < 0.05. Reproduced when the counts are 5 of 6 in OF and 4 of 6 in WW, with\n    S1 failing in both and R1 failing in WW; partially reproduced when the counts match but the\n    modules differ, or a count is off by one.\n- id: fig2d-deviance-torus-over-space\n  statement: Cross-validated Poisson GLMs explain grid-cell activity better with toroidal position\n    than with position in the environment in five of six modules in both OF and WW (S1 in OF only).\n  source: Results, Tori persist despite grid distortions, paragraph 3; Figure 2d\n  quote: For both environments (OF and WW), the toroidal covariate was closer to a perfectly fitted\n    model of the data than was the physical position covariate in five out of six grid-cell modules\n  statistics:\n  - about: R1, R2, R3, Q1, Q2, OF and WW\n    test: Wilcoxon signed-rank test\n    statistic: W > 2,045\n    p: 0.001\n    p_relation: \"<\"\n  - about: S1, OF\n    test: Wilcoxon signed-rank test\n    statistic: W = 1,941\n    p: 0.001\n    p_relation: \"<\"\n  - about: S1, WW\n    test: Wilcoxon signed-rank test\n    statistic: W = 727\n    p: 1.0\n  expected:\n  - quantity: modules better explained by toroidal position, OF\n    value: 5\n    tolerance: 0\n  - quantity: modules better explained by toroidal position, WW\n    value: 5\n    tolerance: 0\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: Deviance explained as in the Methods (Deviance explained), Poisson GLM on 15 x 15 binned\n    covariates with a smoothness penalty, gamma chosen per module from 1, sqrt(10), 10, sqrt(1000)\n    by summed likelihood, three-fold cross-validation, fitted by gradient descent and L-BFGS-B\n    (gtol 1e-5); toroidal coordinates decoded as in fig2c-information-torus-over-space. Per module a\n    one-sided Wilcoxon signed-rank test on per-cell differences, as in the authors' code; a module\n    counts at P < 0.05. The text says five of six in both environments while its own statistics\n    list S1 as P < 0.001 in OF and P = 1.000 in WW, which makes six of six in OF; the readings are\n    (a) 5 of 6 in each environment as the sentence says, (b) 6 of 6 in OF and 5 of 6 in WW as the\n    listed statistics give. Reproduced when the counts match one reading, with S1 failing in WW.\n    How the three folds are formed (contiguous thirds or interleaved samples) is not given; both are\n    run.\n- id: fig2f-preserved-field-distance-of-ww\n  statement: Each grid cell's toroidal field centre is close in OF and WW (mean of module means 31.5\n    degrees with separate parametrizations), far below shuffled data (135.8 degrees), in all modules.\n  source: Results, Tori persist despite grid distortions, paragraph 4; Figure 2e, f; Extended Data Fig.\n    6Ba\n  quote: This distance was substantially shorter (mean ± s.e.m. of mean distances for all modules...\n    31.5 ± 6.3 degrees) than that of control data in which the order of the rate maps in one\n    environment was shuffled (135.8 ± 1.7 degrees\n  statistics:\n  - test: shuffle of cell identities, 1,000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: six modules, pure grid cells, OF against WW\n  expected:\n  - quantity: field-centre distance OF against WW, separate alignment, mean over modules\n    value: 31.5\n    tolerance: 6.3\n    unit: degrees\n  - quantity: field-centre distance, shuffled, mean over modules\n    value: 135.8\n    tolerance: 1.7\n    unit: degrees\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: Field centres as the centre of mass of the toroidal rate map, distances as the L2 norm of\n    the wrapped differences of the two angles (Methods, Preservation of toroidal tuning; get_corr_dist\n    in the authors' utils.py), after aligning the axes as in the Methods (Toroidal alignment);\n    shuffles permute the cell order in one environment 1,000 times; P from the rank of the observed\n    mean among the shuffled means. Reproduced when every module has P < 0.001 (no shuffle mean at or\n    below the observed one) and both means are within the paper's s.e.m.; partially reproduced when\n    all modules are significant but a mean lies outside.\n- id: fig2g-preserved-rate-map-correlation-of-ww\n  statement: Toroidal rate maps of the same cell are highly correlated between OF and WW (mean r 0.79)\n    against shuffled pairs (r 0.01), in all modules.\n  source: Results, Tori persist despite grid distortions, paragraph 4; Figure 2g; Extended Data Fig.\n    6Ba\n  quote: the correlations between OF and WW were higher in observed data (mean ± s.e.m. of mean r values\n    for all modules... 0.79 ± 0.07) than in shuffled data ( r = 0.01 ± 0.01; P < 0.001 for all modules)\n  statistics:\n  - test: shuffle of cell identities, 1,000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: six modules, pure grid cells\n  expected:\n  - quantity: Pearson r of toroidal rate maps OF against WW, mean over modules\n    value: 0.79\n    tolerance: 0.07\n  - quantity: Pearson r, shuffled, mean over modules\n    value: 0.01\n    tolerance: 0.01\n  depends_on:\n  - fig2f-preserved-field-distance-of-ww\n  criterion: Pearson r of the flattened smoothed toroidal rate maps (Methods, Preservation of toroidal\n    tuning; the authors' code smooths with sigma 2.75 bins on 50 x 50 maps), shuffled as in\n    fig2f-preserved-field-distance-of-ww. Reproduced when all modules have P < 0.001 and both means\n    lie within the s.e.m.; partially reproduced when all are significant but a mean lies outside.\n- id: fig2fg-common-parametrization\n  statement: With one toroidal parametrization applied to both environments, field centres are even\n    closer (16.0 degrees) and rate maps more correlated (r 0.95), with P < 0.001 in all modules and\n    for both mappings.\n  source: Results, Tori persist despite grid distortions, paragraph 4; Figure 2f, g\n  quote: Very similar results were obtained when applying the toroidal parametrization from the same\n    environment (either OF or WW) to activity from both environments (Fig. 2f, g , 16.0 ± 3.4 degrees;\n    r = 0.95 ± 0.02; P < 0.001 for all modules and both mappings)\n  statistics:\n  - test: shuffle of cell identities, 1,000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: six modules, two mappings (OF and WW parametrization)\n  expected:\n  - quantity: field-centre distance, common alignment\n    value: 16.0\n    tolerance: 3.4\n    unit: degrees\n  - quantity: Pearson r, common alignment\n    value: 0.95\n    tolerance: 0.02\n  depends_on:\n  - fig2f-preserved-field-distance-of-ww\n  criterion: As fig2f and fig2g, with the 'Common' interpolation of the Methods (Cohomological\n    decoding). The text does not say whether 16.0 and 0.95 average the two mappings or come from one;\n    the readings are (a) the mean over modules and both mappings; (b) the OF mapping; (c) the WW\n    mapping. Reproduced when every module and mapping has P < 0.001 and, under one reading, both\n    means lie within the s.e.m.\n- id: fig3a-sleep-barcodes\n  statement: During sleep the barcodes indicate toroidal topology in five of six modules in REM and\n    four of six in SWS (R2, R3, Q1 and Q2 in both, R1 in REM only); S1 shows no long-lived bars in\n    dimensions 1 or 2 in sleep.\n  source: Results, Toroidal topology persists during sleep, paragraph 2; Figure 3a; Extended Data Fig.\n    6Ac, d\n  quote: Persistent cohomology analysis of the sleep population activity suggested toroidal topology\n    in five of the six grid modules during REM and four out of six modules during SWS (modules R2, R3,\n    Q1 and Q2 for both sleep stages and module R1 only in REM\n  expected:\n  - quantity: modules with toroidal barcode, REM\n    value: 5\n    tolerance: 0\n  - quantity: modules with toroidal barcode, SWS\n    value: 4\n    tolerance: 0\n  depends_on:\n  - fig1e-barcodes-of\n  criterion: Sleep classified as in the Methods (Classification of sleep states), immobility over 120 s\n    with speed under 1 cm/s and head angular speed under 6 degrees/s, theta/delta amplitude ratio of\n    the binarized multi-unit activity above 5.0 for 20 s (REM) or below 2.0 for 20 s (SWS); epochs of\n    a type concatenated; rats R day 2, Q and S. Barcodes as in fig1e-barcodes-of with smoothing sigma\n    50 ms for REM and 25 ms for SWS and no speed filter. Reproduced when the modules with a toroidal\n    count under one reading of fig1e-barcodes-of are exactly R1, R2, R3, Q1, Q2 in REM and R2, R3,\n    Q1, Q2 in SWS, and S1 has no H1 or H2 bar above the shuffle threshold in either; partially\n    reproduced when the counts match but the modules differ, or one module differs.\n- id: fig3b-sleep-toroidal-tuning\n  statement: On the REM and SWS tori, almost all grid cells have sharp fields; 99.3% (REM) and 99.1%\n    (SWS) of cells per module carry more information than shuffled data, and toroidal tuning explains\n    the activity better than a constant-rate model in 95.3% and 98.6% of cells.\n  source: Results, Toroidal topology persists during sleep, paragraph 2; Figure 3b; Extended Data Figs.\n    6C and 10\n  quote: 99.3 ± 1.6% and 99.1 ± 1.8%, respectively, of the grid cells in each module had higher\n    information content than shuffled data, and in 95.3 ± 7.2% and 98.6 ± 2.4% of cells the toroidal\n    tuning explained the activity better than a null model that assumes a constant firing rate\n  expected:\n  - quantity: cells with information above shuffled, REM, mean over modules\n    value: 99.3\n    tolerance: 1.6\n    unit: percent\n  - quantity: cells with information above shuffled, SWS, mean over modules\n    value: 99.1\n    tolerance: 1.8\n    unit: percent\n  - quantity: cells with explained deviance above 0, REM, mean over modules\n    value: 95.3\n    tolerance: 7.2\n    unit: percent\n  - quantity: cells with explained deviance above 0, SWS, mean over modules\n    value: 98.6\n    tolerance: 2.4\n    unit: percent\n  depends_on:\n  - fig3a-sleep-barcodes\n  criterion: Information and deviance as in fig2c and fig2d, with each sleep state's own toroidal\n    decoding, without the cell itself, in the modules with a toroidal barcode (five in REM, four in\n    SWS; the Extended Data Fig. 6C legend says \"all grid modules\", a second reading). \"Better than a\n    null model\" is explained deviance above 0, as the Extended Data Fig. 6C legend says. The shuffle\n    for information is not described in the Methods, nor found in the authors' code; the readings\n    are (a) a cell's spike train rotated in time by a random amount relative to the decoded\n    coordinates, as in the persistence shuffles; (b) the cell's binned rates permuted across bins.\n    And \"higher than shuffled\" may be (i) above the 95th percentile of the cell's 1,000 shuffles or\n    (ii) above their mean (the dashed line of Extended Data Fig. 6C). Reproduced when, under one\n    reading, all four values are within the s.e.m. given.\n- id: fig3de-sleep-preservation\n  statement: Toroidal field locations are kept between wake and sleep; field-centre distances (OF\n    against REM 31.5 degrees, OF against SWS 29.8 degrees) and rate-map correlations (r 0.80 and 0.83)\n    differ from shuffled data (135.8 degrees, r 0.01) with P < 0.001 in all five and four modules.\n  source: Results, Toroidal topology persists during sleep, paragraph 2; Figure 3c-e; Extended Data\n    Fig. 6Bb, c\n  quote: For between-condition pairs of rate maps, the mean distance (±s.e.m.) between the peak firing\n    locations (OF versus REM 31.5 ± 15.4 degrees, OF versus SWS 29.8 ± 14.3 degrees) was well below\n    the distribution of shuffled distances\n  statistics:\n  - about: distances and correlations, OF against REM (5 modules) and SWS (4 modules)\n    test: shuffle of cell identities, 1,000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: field-centre distance OF against REM\n    value: 31.5\n    tolerance: 15.4\n    unit: degrees\n  - quantity: field-centre distance OF against SWS\n    value: 29.8\n    tolerance: 14.3\n    unit: degrees\n  - quantity: field-centre distance, shuffled, REM and SWS\n    value: 135.8\n    tolerance: 2.3\n    unit: degrees\n  - quantity: Pearson r, REM against OF\n    value: 0.8\n    tolerance: 0.15\n  - quantity: Pearson r, SWS against OF\n    value: 0.83\n    tolerance: 0.12\n  - quantity: Pearson r, shuffled\n    value: 0.01\n    tolerance: 0.01\n  depends_on:\n  - fig3a-sleep-barcodes\n  - fig2f-preserved-field-distance-of-ww\n  criterion: As fig2f and fig2g, comparing OF day 2 (rat R) or the OF session of rats Q and S with REM\n    and SWS, separate parametrizations, in the five REM and four SWS modules with a toroidal barcode.\n    The authors' code takes R1 in SWS from its bursty cells (the file suffix \"_bursty\"), while the\n    text's \"all 5 and 4 modules\" for SWS leaves R1 out; the SWS reading without R1 is the main one\n    and the code's run with R1 bursty cells is a variant. Reproduced when every module has P < 0.001\n    on both measures and the means lie within the s.e.m.\n- id: fig4bd-three-cell-classes\n  statement: Clustering the spike-train temporal autocorrelograms of grid cells gives three classes,\n    bursty (523 cells), theta-modulated (229) and non-bursty (95), each found across several modules.\n  source: Results, Classes of grid cells, paragraph 1; Figure 4b, d, e\n  quote: by applying clustering to the matrix of autocorrelograms we obtained three cell classes\n    (Fig. 4b ). Each class was distributed across multiple modules\n  expected:\n  - quantity: cell classes\n    value: 3\n    tolerance: 0\n  - quantity: bursty cells\n    value: 523\n    tolerance: 52\n  - quantity: theta-modulated cells\n    value: 229\n    tolerance: 23\n  - quantity: non-bursty cells\n    value: 95\n    tolerance: 10\n  criterion: Methods (Classification of grid cells) give the procedure, autocorrelograms of lags up to\n    200 ms in 1 ms bins, divided by the zero-lag bin which is then set to zero, Gaussian smoothing of\n    4 ms, pooled over all modules in OF (day 2 for R1 to R3), cosine distances, 80 nearest\n    neighbours, density as the exponential of minus the summed neighbour distances, Gudhi ToMATo.\n    Cells are pure and conjunctive grid cells (847 in the legend of Fig. 4e, g). Whether the 200 ms\n    window is +-200 ms or +-100 ms, and whether the 4 ms smoothing is the sigma or the full window, is\n    open; the readings (sigma 4 ms, sigma 2 ms) and (+-200 ms, +-100 ms) are run. ToMATo's merging\n    threshold is not given; the number of clusters is set to the persistence gap, and three is the\n    expected outcome. Reproduced when ToMATo finds three long-lived clusters, each class has cells in\n    at least two modules, and the class sizes are within 10%; partially reproduced when three classes\n    are found with sizes outside.\n- id: fig4fg-class-spike-width\n  statement: Each class has a characteristic spike width and burst-firing pattern (latency of the first\n    autocorrelogram peak).\n  source: Results, Classes of grid cells, paragraph 1; Figure 4f, g\n  quote: We also examined the spike waveforms of the cells, and found that each class showed a\n    characteristic spike width\n  depends_on:\n  - fig4bd-three-cell-classes\n  criterion: Spike width as in the Methods (Single-unit spike waveforms), the template of the three\n    largest channels averaged, cubic-spline interpolated from 61 to 1,000 points, trough to following\n    peak. The paper reports no test. The criterion, an assumption, is a Kruskal-Wallis test across\n    the three classes at P < 0.05 (the test the paper uses for class comparisons in Extended Data\n    Fig. 8e) followed by Dunn tests with Bonferroni correction; reproduced when every pair of classes\n    differs; partially reproduced when the overall test holds but a pair does not. Templates may\n    not be in the dataset; the claim is then blocked for missing data.\n- id: class-t-conjunctive\n  statement: Class T holds 80% of all conjunctive grid cells and only 11% of all pure grid cells.\n  source: Results, Classes of grid cells, paragraph 2; Figure 4d\n  quote: class T contained 80% of all conjunctive grid cells and only 11% of all pure grid cells\n  expected:\n  - quantity: share of conjunctive grid cells in class T\n    value: 80\n    tolerance: 8\n    unit: percent\n  - quantity: share of pure grid cells in class T\n    value: 11\n    tolerance: 1.1\n    unit: percent\n  depends_on:\n  - fig4bd-three-cell-classes\n  criterion: Conjunctive cells are those with a head-direction mean vector length above 0.3 (Methods,\n    Grid module classification; tuning curves in 6 degree bins, smoothed with sigma 2 bins), of the\n    847 classified cells (188 conjunctive, 659 pure, Fig. 4g legend).\n- id: ed8b-sws-correlation-within-classes\n  statement: During SWS, grid cells' firing rates are correlated within classes but not between them\n    (modules R1 and S1).\n  source: Results, Classes of grid cells, paragraph 2; Extended Data Fig. 8b, c\n  quote: The firing rates of the cells during SWS exhibited marked correlation structure within—but not\n    between—classes\n  depends_on:\n  - fig4bd-three-cell-classes\n  criterion: Pairwise Pearson r of SWS firing rates in R1 (n = 111) and S1 (n = 73). The binning of the\n    rates is not given; the readings are the SWS preprocessing of the Methods (spikes smoothed with\n    sigma 25 ms, sampled every 50 ms) and 10 ms bins smoothed with sigma 50 ms (the visualization\n    step). The paper reports no test. The criterion, an assumption, is that in each module the\n    median r of within-class pairs exceeds the median r of between-class pairs, by a one-sided\n    Mann-Whitney test at P < 0.05 on the pair values. Reproduced when this holds in both modules.\n- id: fig4c-bursty-torus-in-sws\n  statement: In module R1 the pure grid cells as a whole show no toroidal barcode in SWS, but the\n    bursty class alone (69 cells) does.\n  source: Results, Classes of grid cells, paragraph 2; Figure 4a, c\n  quote: When we subdivided module R1 into the three classes (Fig. 4b ), we found that during SWS\n    toroidal topology was detectable only in B cells\n  depends_on:\n  - fig3a-sleep-barcodes\n  - fig4bd-three-cell-classes\n  criterion: Barcodes as in fig3a-sleep-barcodes on R1 day 2 SWS, for all 111 pure cells and for each\n    class separately. Reproduced when the bursty cells give a toroidal count under one reading of\n    fig1e-barcodes-of and neither T nor N cells, nor all pure cells together, do. The 69 bursty cells\n    are pure R1 cells; the text does not say whether conjunctive bursty cells are included, the\n    readings being pure only (Methods leave conjunctive cells out of topological analysis) and pure\n    with conjunctive, with 69 as a check of the count.\n- id: ed8d-class-preservation-of-sws\n  statement: Toroidal tuning locations are preserved between OF and SWS in each cell class (bursty 26.4\n    degrees and r 0.85; theta-modulated 43.6 degrees and r 0.74; non-bursty 29.9 degrees and r 0.80),\n    against shuffles near 136 degrees and r near 0, P < 0.001 for all classes and both measures.\n  source: Results, Classes of grid cells, paragraph 2; Extended Data Fig. 8d\n  quote: B... distance of 26.4 ± 6.1 degrees and correlation of r = 0.85 ± 0.02, T... 43.6 ± 3.9 degrees\n    and r = 0.74 ± 0.02, N... 29.9 ± 3.5 degrees and r = 0.80 ± 0.02\n  statistics:\n  - test: shuffle of cell identities, 1,000 shuffles\n    p: 0.001\n    p_relation: \"<\"\n    n: three classes, distance and correlation\n  expected:\n  - quantity: field distance OF against SWS, bursty\n    value: 26.4\n    tolerance: 6.1\n    unit: degrees\n  - quantity: Pearson r OF against SWS, bursty\n    value: 0.85\n    tolerance: 0.02\n  - quantity: field distance OF against SWS, theta-modulated\n    value: 43.6\n    tolerance: 3.9\n    unit: degrees\n  - quantity: Pearson r OF against SWS, theta-modulated\n    value: 0.74\n    tolerance: 0.02\n  - quantity: field distance OF against SWS, non-bursty\n    value: 29.9\n    tolerance: 3.5\n    unit: degrees\n  - quantity: Pearson r OF against SWS, non-bursty\n    value: 0.8\n    tolerance: 0.02\n  depends_on:\n  - fig4c-bursty-torus-in-sws\n  - fig2f-preserved-field-distance-of-ww\n  criterion: As fig2f and fig2g. The text places these values in R1 (\"in each cell class in R1\") while\n    the Extended Data Fig. 8d legend gives cell counts from all modules (495 B, 169 T, 43 N for SWS);\n    the readings are (a) R1 cells only, decoded on the R1 bursty-cell torus (Fig. 4h); (b) all modules\n    pooled, each decoded on its own module's SWS torus, the mean and s.e.m. taken over modules (as\n    the \"±\" values elsewhere are) or over cells. Which parametrization decodes T and N cells is\n    open: the bursty-cell torus (as Fig. 4h says for R1) or the module's torus. Reproduced when, under\n    one reading, all three classes are significant on both measures and the six values lie within\n    the s.e.m.; partially reproduced when all are significant and the ordering (T farthest and least\n    correlated) holds.\n- id: ed8e-bursty-most-toroidal\n  statement: In every module and in OF, REM and SWS, toroidal information and explained deviance are\n    highest for bursty cells and lower for non-bursty and theta-modulated cells.\n  source: Results, Classes of grid cells, paragraph 2; Extended Data Fig. 8e\n  quote: in R1 as well as all other modules, toroidal spatial information and explained deviance were\n    highest for B cells and lower for N and T cells in OF, REM and SWS\n  statistics:\n  - about: information content across classes\n    test: Kruskal–Wallis test\n    statistic: H > 255\n    p: 1.0e-56\n    p_relation: \"<\"\n  - about: information content, B against N and T\n    test: Dunn test\n    statistic: Z > 6.4\n    p: 1.0e-09\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: explained deviance across classes\n    test: Kruskal–Wallis test\n    statistic: H > 96\n    p: 1.0e-20\n    p_relation: \"<\"\n  - about: explained deviance, B against N and T\n    test: Dunn test\n    statistic: Z > 7.4\n    p: 1.0e-12\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig4bd-three-cell-classes\n  - fig3b-sleep-toroidal-tuning\n  criterion: Information and deviance per cell as in fig2c, fig2d and fig3b, cells pooled from all\n    modules per condition (n 523 B, 229 T, 95 N in OF; 495, 169, 43 in REM and SWS). Per condition a\n    Kruskal-Wallis test across classes, then Dunn tests with Bonferroni correction of B against N\n    and of B against T. Reproduced when, in all three conditions and for both measures, the\n    Kruskal-Wallis P is below 0.05 and B exceeds N and T by Dunn tests at P < 0.05 corrected;\n    partially reproduced when this holds in some conditions or for one measure. The P bounds and\n    statistics are reported, not required.\n- id: ed8fg-t-cells-head-direction-ring\n  statement: Persistent cohomology of the theta-modulated cells of modules R1 (92 cells) and S1 (60\n    cells) in SWS reveals a single prominent 1D bar, whose decoded circular coordinate follows the\n    recorded head direction.\n  source: Results, Classes of grid cells, paragraph 2; Extended Data Fig. 8f, g\n  quote: running cohomology analysis on T cells from modules S1 and R1 (which contained the most T cells)\n    revealed a circular feature that corresponded to the animal’s head direction\n  depends_on:\n  - fig4bd-three-cell-classes\n  criterion: Barcodes as in fig3a-sleep-barcodes on T cells (pure and conjunctive, as the counts 92\n    and 60 exceed the pure T cells) of R1 day 2 and S1 in SWS, decoded from the longest H1 bar. The\n    paper reports no measure of the match; the criterion, an assumption, is that exactly one H1 bar\n    exceeds the shuffle threshold and the circular correlation between the decoded angle and the\n    tracked head direction, after allowing a reversal of the decoded circle, is positive with P <\n    0.05 (Fisher-Lee). Reproduced when both hold in both modules; partially reproduced in one.\n- id: ed4e-cells-needed\n  statement: About 60 cells are needed for the probability of detecting toroidal structure in random\n    subsamples of module R2 to exceed 50%.\n  source: Extended Data Fig. 4e legend; Methods, Minimum number of cells for torus detection\n  quote: Note that approximately 60 cells were needed for the probability of detecting toroidal\n    structure exceed 50%\n  expected:\n    quantity: smallest subsample size with detection above 50%, R2 OF\n    value: 60\n    tolerance: 10\n    unit: cells\n  depends_on:\n  - fig2a-hexagonal-torus\n  criterion: Subsamples of 10, 20, ..., 140 of the 149 R2 cells in OF, 1,000 per size, the full\n    pipeline; detection when the cosine fits have mean squared error below 0.25, the rhombus angle is\n    between 50 and 70 degrees and the side lengths are within 25% of each other (Methods). The\n    tolerance is one step of the sampled sizes (10 cells), since the sizes are in steps of 10; 10% of\n    60 would fall between steps. Fewer than 1,000 subsamples per size may be used if recorded as a\n    deviation, with the binomial interval of each detection rate shown.\n- id: ed7-simulated-tori\n  statement: Simulated grid-cell CAN models (Couey et al. 2013, Guanella et al. 2007) and point clouds\n    sampled from idealized square and hexagonal tori give the barcode of a torus, with similar short\n    additional bars, and decode to stripes at 60 degrees for the hexagonal cases.\n  source: Results, Quantification of toroidal topology, paragraph 2; Extended Data Fig. 7\n  quote: We noted the appearance of additional short bars in the barcodes for all modules, but these\n    are expected for toroidal point clouds 27 , as we confirmed with simulated data from several CAN\n    models 10 , 11 and point clouds sampled from idealized tori, which in each case exhibited similar\n    features\n  data: with_inputs\n  criterion: Simulations as in the Methods (Simulated CAN models; Idealized torus models), the Couey\n    model driven by the first 1,000 s of rat R's OF trajectory, the Guanella twisted torus from the\n    implementation by Santos Pata (ref. 65, grid_gain 0.04, 5,000 steps) and the authors' code\n    (Simulate CANN and idealized Tori.ipynb), 50 x 50 noisy angle meshes for the tori. Reproduced\n    when each of the four gives one 0D, two 1D and one 2D bar clearly longer than the others (the\n    longest bar of each count exceeding twice the next, an assumption, as the paper gives no\n    threshold for noiseless data) and the decoded stripes of the CAN models and the hexagonal torus\n    meet at 60 degrees within 10 degrees. Only the trajectory comes from the recordings.\n"
}
```

```
File created successfully at: claims/gardner-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/gardner-2022.yaml'
s=open(p).read()
old="""  - quantity: grid cells per session, range
    value: 140
    unit: lower bound of a range 140 to 544
  - quantity: grid cells per session, range
    value: 544
    unit: upper bound of a range 140 to 544
  - quantity: grid cells per module, range
    value: 66
    unit: lower bound of a range 66 to 189
  - quantity: grid cells per module, range
    value: 189
    unit: upper bound of a range 66 to 189
"""
new="""  - quantity: fewest grid cells in a session
    value: 140
    tolerance: 14
  - quantity: most grid cells in a session
    value: 544
    tolerance: 54
  - quantity: fewest grid cells in a module
    value: 66
    tolerance: 7
  - quantity: most grid cells in a module
    value: 189
    tolerance: 19
"""
assert old in s; s=s.replace(old,new)
old2="""    Which grid cells form the 618 is open (pure and conjunctive cells of the six modules in the
    sessions with WW are 2,727 pooled cell-condition maps in Extended Data Fig. 4f, not 618); the
    readings are (a) all grid cells, pure and conjunctive, of the day 1 recordings with WW; (b) pure
    grid cells only. The grid score"""
new2="""    Which grid cells form the 618 is not stated; the readings are (a) the pure grid cells of the
    recordings with WW (93, 149, 145, 94, 65 and 73 in the Fig. 2 legend, 619 together); (b) pure and
    conjunctive grid cells of those recordings. The grid score"""
assert old2 in s; s=s.replace(old2,new2)
old3="""  quote: The firing rates of the cells during SWS exhibited marked correlation structure within—but not
    between—classes"""
new3="""  quote: The firing rates of the cells during SWS exhibited marked correlation structure within ...
    classes"""
assert old3 in s; s=s.replace(old3,new3)
s=s.replace("""    The counts hold inside their ranges widened by 10% of each bound (protocol); the module count
    must be six exactly, a count with no spread.""","""    The bounds of the reported ranges hold within 10% of each bound (protocol); the module count
    must be six exactly, a count with no spread.""")
open(p,'w').write(s)
EOF
grep -n -i -E "rather|—" claims/gardner-2022.yaml; python tools/claims_check.py claims/gardner-2022.yaml paper/10.1038-s41586-021-04268-7.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import re
for i,l in enumerate(open('claims/gardner-2022.yaml'),1):
    if l.startswith('#'): continue
    m=re.match(r'^(\s*(- )?[a-z_]+: )(.*)$',l)
    body = m.group(3) if m else l
    if ': ' in body: print(i,l.rstrip())
EOF
```

```
186     are expected allows two readings of the count: (a) exactly one H1 pair and one H2 bar exceed the
```

**Agent calls Bash**

```bash
cd  sed -i '186s/readings of the count: (a)/readings of the count, (a)/' claims/gardner-2022.yaml; python tools/claims_check.py claims/gardner-2022.yaml paper/10.1038-s41586-021-04268-7.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import re
keys={'schema_version','paper','claims','id','statement','source','quote','statistics','about','test','statistic','p','p_relation','n','expected','quantity','value','tolerance','unit','criterion','depends_on','data','corrected'}
for i,l in enumerate(open('claims/gardner-2022.yaml'),1):
    if l.startswith('#'): continue
    m=re.match(r'^\s*(- )?([a-z_]+): ?(.*)$',l)
    if m and m.group(2) in keys: body=m.group(3)
    else: body=l
    if re.search(r':( |$)',body.rstrip('\n')): print(i,l.rstrip())
EOF
```

```
685     open: the bursty-cell torus (as Fig. 4h says for R1) or the module's torus. Reproduced when, under
```

**Agent calls Bash**

```bash
cd  sed -i '685s/    open: the bursty-cell torus/    open, the bursty-cell torus/' claims/gardner-2022.yaml; python tools/claims_check.py claims/gardner-2022.yaml paper/10.1038-s41586-021-04268-7.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "rather|—" claims/gardner-2022.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/gardner-2022.yaml'))['claims']
print(len(d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d))"; git status --short
```

```
27 10 27 15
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
?? claims/gardner-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/gardner-2022.yaml`. The quote checker reports 27 claims, 27 quotes, 19 statistical values and 0 problems.

**Text read:** the version of record, open access, as Europe PMC serves it (PMC8810387, JATS XML flattened). That covers the main text, the figure and Extended Data legends, and the Methods. I also read the one supplement, `41586_2021_4268_MOESM1_ESM.pdf`: per-cell tuning plots and the Supplementary Methods on the six principal components and on persistent cohomology.

**Code:** the paper's Code availability statement points to figshare 16764508, but all six versions of that deposit hold only data files. The analysis code is in the authors' GitHub repository, erikher/GridCellTorus at commit ce920c1. Its README cites the paper, but the paper does not link it. I recorded that it differs from the Methods in two places: it uses k = 1,000 for the denoising step where the Methods say 1,500, and it only computes bars up to dimension 1. Both are named as variants.

**Dataset mismatch:** EBRAINS R5FR-EDG is the deposit for Vollan et al. 2025, from the same lab. Nothing I read maps this paper's rats Q, R and S to it, so the author has to establish whether those recordings are in it. The opening comment says this.

**Claims:** 27, all quoted, and every one has a criterion. 15 have expected values; tolerances follow the paper's s.e.m. where it gives one, and 10% otherwise. 10 record statistics: the shuffle tests (P < 0.001), the per-module Wilcoxon signed-rank tests, and the Kruskal–Wallis and Dunn tests. One claim, the simulated CAN models and ideal tori, is `data: with_inputs`.

**Details the paper leaves open, with the readings named:**
- **Torus bar count:** either exactly the toroidal bars (one 0D, two 1D, one 2D) exceed the shuffle maximum, or at least those do.
- **Number of WW modules with a torus:** read as all six.
- **"Sharp drop" after the sixth principal component:** the largest absolute decrease between consecutive components, or the largest ratio.
- **GLM fold construction:** contiguous thirds or interleaved samples.
- **GLM module count:** the sentence says 5 of 6 in each environment; the listed statistics give 6 of 6 in OF and 5 of 6 in WW.
- **Common parametrization values (16.0°, r = 0.95):** the mean over both mappings, the OF mapping alone, or the WW mapping alone.
- **Shuffle for sleep information content:** not in the Methods or the code. Readings are a random time rotation or a permutation across bins, judged against either the 95th percentile or the mean of the shuffles. Also whether the modules counted are only those with a torus or all of them.
- **R1 in SWS:** the text leaves it out; the code uses its bursty cells. The code's version is a variant.
- **Which 618 cells (grid-score comparison):** pure grid cells of the WW recordings (619 by the Fig. 2 counts), or pure and conjunctive.
- **Extended Data Fig. 8d values:** R1 cells only (as the text says) or all modules pooled (as the legend's counts suggest), and whether T and N cells are decoded on the bursty-cell torus or the module's own torus.
- **Autocorrelogram window and smoothing** for the cell classes, and ToMATo's merge threshold.
- **Peak-count smoothing width:** every width from 1 to 10 bins; "vast majority" read as at least 80%.
- **Rate binning for SWS pairwise correlations.**
- **DBSCAN eps:** each value from 0.6 to 1.0.
- **Which R2 day the 0.67 m and 0.72 m rhombus sides come from.**

**Thresholds I chose, marked as assumptions** (the paper reports no measure for these): spike width differing by class, the SWS correlation structure within classes, the T-cell ring matching head direction, "consistent" rhombus geometry across conditions, and bar clarity in the noiseless simulations.

**Missing from the paper:** no text or Methods are missing. Three tables appear only as images and no PDF of the main paper was available, so I could not read them and no claim uses their numbers: Extended Data Fig. 2g (cell counts per module), 5e (rhombus sides and angles) and 9C (sleep times). The code the paper says is on figshare is not there.

## End of run

35 turns, 6 minutes, $2.69 at API prices, result: success.
