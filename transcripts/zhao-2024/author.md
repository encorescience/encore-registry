# zhao-2024 · author · run 51025967693

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R paper entries claims attempts docs tools /tmp/dryad | head -150; wc docs/protocol.md docs/design.md README.md claims/zhao-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

```
Tue Dec 22 09:58:12 UTC 2026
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
[... 165 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhao-2024.yaml"
}
```

```
1	# Claims for Zhao et al. (2024), "Mediodorsal thalamus and ventral pallidum contribute to
2	# subcortical regulation of the default mode network", Communications Biology,
3	# doi:10.1038/s42003-024-06531-9.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-22, protocol as stated in docs/protocol.md. No data or files of the dataset were
7	# looked at, only its title and description on the archive.
8	#
9	# Text read: the version of record as served by Europe PMC (PMC11263694, open access JATS), main
10	# text with Methods, figure legends and Tables 1 and 2. There is no PDF under paper/, so Figures 2
11	# to 7 were viewed as images on the publisher's page, for axes, marked pairs and panel labels. The
12	# only supplementary file is the Reporting Summary (MOESM1), also read there. The Correction of
13	# 8 August 2024 (doi:10.1038/s42003-024-06651-2) adds a grant number and changes no result.
14	#
15	# Code: none. The paper links no code; the Reporting Summary says only that all data were analysed
16	# with Matlab R2021b, and that the data are at doi:10.5061/dryad.sxksn039m. The one toolbox named
17	# with a role in the Granger analysis is MVGC, and in the circular statistics CircStat.
18	#
19	# Data the paper used. Three adult tree shrews (T. belangeri), numbered 1777, 1795 and 2172 in the
20	# figures, recorded in a 3 m3 home cage for 5 to 6 h per session; 15 sessions in all. (The
[... 789 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/dryad.md; ls -la paper; ls questions | grep zhao; ls papers papers/author-notes papers/datasets 2>/dev/null| grep -i -E "zhao|yaml$" | grep -i zhao; cat papers/datasets/zhao-2024.yaml
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/sxksn039m/281305; cat /tmp/dryad/sxksn039m/281305/README.md; ls -R entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9c97d9b-d4ee-451b-ae5c-78d3acebd1e4/tool-results/b38b0apl1.txt

Preview (first 2KB):
total 576
drwxr-xr-x 2 runner runner   4096 Dec 22 09:47 .
drwxr-xr-x 3 runner runner   4096 Dec 22 09:47 ..
-rw-r--r-- 1 runner runner 200275 Dec 22 09:47 Fig1B.mat
-rw-r--r-- 1 runner runner    717 Dec 22 09:47 Fig1C.mat
-rw-r--r-- 1 runner runner 242136 Dec 22 09:47 Fig1D1E1G.mat
-rw-r--r-- 1 runner runner   3445 Dec 22 09:47 Fig2A2B.mat
-rw-r--r-- 1 runner runner   1378 Dec 22 09:47 Fig3A.mat
-rw-r--r-- 1 runner runner    367 Dec 22 09:47 Fig3B_D.mat
-rw-r--r-- 1 runner runner    300 Dec 22 09:47 Fig3E.mat
-rw-r--r-- 1 runner runner    514 Dec 22 09:47 Fig3F.mat
-rw-r--r-- 1 runner runner   9494 Dec 22 09:47 Fig4A.mat
-rw-r--r-- 1 runner runner   1717 Dec 22 09:47 Fig4B.mat
-rw-r--r-- 1 runner runner    656 Dec 22 09:47 Fig4C.mat
-rw-r--r-- 1 runner runner   1715 Dec 22 09:47 Fig4D.mat
-rw-r--r-- 1 runner runner    655 Dec 22 09:47 Fig4E.mat
[... 24 more lines not kept]
```

**Agent**

The dataset holds figure source values, not raw recordings. I'll read its README and list every variable.

**Agent calls Bash**

```bash
cat /tmp/dryad/sxksn039m/281305/README.md
```

```
**Variables**

**Fig1B**

Deep Lab Cut likelihood before and after relabeling of misclassified frames.

This data set contains 4 variables. Likelihood from two body parts(neck and nose) before and after relabelling misclassified frames, 12 video segments, 2400 frames each.

nk1: Neck position likelihood before relabelling misclassified frames.

nk2: Neck position likelihood after relabelling misclassified frames.

ns1: Nose position likelihood before relabelling misclassified frames.

ns2: Nose position likelihood after relabelling misclassified frames.

**Fig1C**

Scatter plot shows the likelihood before and after relabeling from 12 segments of a 4-hour session.

[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -c 66000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls questions/zhao* papers/zhao* 2>&1; ls -R entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; head -c 30000 attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9c97d9b-d4ee-451b-ae5c-78d3acebd1e4/tool-results/bm5mxxkoa.txt

Preview (first 2KB):
ls: cannot access 'questions/zhao*': No such file or directory
ls: cannot access 'papers/zhao*': No such file or directory
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q v && uv pip install -q -p v scipy numpy pandas statsmodels h5py matplotlib; cat > dump.py <<'E'
import scipy.io as s,glob,numpy as np
np.set_printoptions(precision=4,suppress=True,linewidth=170,threshold=60)
def show(n,v,d=1):
    if isinstance(v,np.ndarray) and v.dtype==object:
        print(' '*d,n,'cell',v.shape)
        for i,x in enumerate(v.ravel()[:16]): show(f'{n}[{i}]',x,d+2)
    elif isinstance(v,np.ndarray) and v.dtype.names:
        print(' '*d,n,'struct',v.shape)
        for k in v.dtype.names: show(k,v[k].ravel()[0],d+2)
    else:
        print(' '*d,n,v.dtype,v.shape,str(v).replace('\n','\n     ')[:1200])
for f in sorted(glob.glob('/tmp/dryad/sxksn039m/281305/*.mat')):
    print('=====',f.split('/')[-1])
    try: m=s.loadmat(f)
    except Exception as e: print('ERR',e); continue
    for k,v in m.items():
        if not k.startswith('__'): show(k,v)
E
v/bin/python -I dump.py > dump.txt; wc dump.txt; head -c 28000 dump.txt
```

```
988  3733 31209 dump.txt
===== Fig1B.mat
  nk1 float64 (2400, 12) [[1.     1.     1.     ... 1.     1.     1.    ]
      [1.     1.     1.     ... 1.     1.     1.    ]
      [0.9999 1.     1.     ... 0.9998 1.     0.9999]
      ...
      [1.     1.     0.9999 ... 1.     0.9999 1.    ]
      [1.     1.     0.9999 ... 1.     1.     1.    ]
      [1.     1.     0.9999 ... 1.     1.     1.    ]]
  nk2 float64 (2400, 12) [[1.     1.     1.     ... 1.     1.     1.    ]
      [1.     1.     1.     ... 1.     1.     1.    ]
      [0.9999 1.     1.     ... 1.     1.     1.    ]
      ...
      [1.     1.     0.9999 ... 1.     1.     1.    ]
      [1.     1.     0.9999 ... 1.     1.     1.    ]
      [1.     1.     0.9999 ... 1.     1.     1.    ]]
  ns1 float64 (2400, 12) [[0.9997 1.     1.     ... 1.     1.     1.    ]
      [0.9861 1.     1.     ... 0.9999 1.     1.    ]
      [0.9995 1.     1.     ... 0.9998 1.     1.    ]
      ...
[... 910 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; ls $TMPDIR; grep -n "Fig7CE" $TMPDIR/dump.txt; sed -n '/Fig7CE/,$p' $TMPDIR/dump.txt
```

```
Tue Dec 22 09:58:27 UTC 2026
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
dump.py
dump.txt
plugin-tool-staging
v
924:===== Fig7CE.mat
===== Fig7CE.mat
  xycentroidDMN cell (3, 15)
    xycentroidDMN[0] float64 (1, 2) [[  79.2332 -178.3417]]
    xycentroidDMN[1] float64 (1, 2) [[  90.3512 -155.9614]]
    xycentroidDMN[2] float64 (1, 2) [[ 102.6514 -193.0789]]
    xycentroidDMN[3] float64 (1, 2) [[ 100.9376 -187.5543]]
    xycentroidDMN[4] float64 (1, 2) [[ 113.2396 -171.1018]]
    xycentroidDMN[5] float64 (1, 2) [[  43.5542 -111.0529]]
    xycentroidDMN[6] float64 (1, 2) [[-4.3629 -7.6512]]
    xycentroidDMN[7] float64 (1, 2) [[ 0.0096 -8.6468]]
    xycentroidDMN[8] float64 (1, 2) [[  0.1372 -21.2425]]
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/## Results/,/## Discussion/p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/## Discussion/,/## References/p' paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '20,200p' entries/fouke-2025/README.md; head -c 14000 attempts/fouke-2025-01.yaml; echo; echo ------; tail -c 9000 attempts/fouke-2025-01.yaml
```

```
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
| Figures 2 to 4: imaging and head-fixed tail tracking (nine claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files carry no names for their stimulus codes. The names come from the paper's analysis
notebook and the protocol file of its stimulus software, so most claims use these outside inputs.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/fouke-2025-01.yaml`](../../attempts/fouke-2025-01.yaml).

- `reproduce_fouke_2025.ipynb`: the analysis. It takes about five minutes, most of it streaming the
  files.
- `omr.py`: loading the files, the stimulus names, and the trial measures of the paper's code, with
  the angular acceleration of the Methods. Other notebooks on this dandiset can import it.
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat schemas/attempt*.json; python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in n['cells'][:9]+n['cells'][-3:]:
    print('###',c['cell_type'],c['metadata']); print(''.join(c['source'])[:2500])
print(n['metadata'])
E
grep -n "dryad\|/tmp" tools/entry.py | head -30
```

```
<persisted-output>
Output too large (41.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9c97d9b-d4ee-451b-ae5c-78d3acebd1e4/tool-results/b339kj8t6.txt

Preview (first 2KB):
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9c97d9b-d4ee-451b-ae5c-78d3acebd1e4/tool-results/; head -c 28000 bh95mdo2k.txt
```

```
## Results

We first characterised tree shrew behaviour inside their home cage, a 3-m 3 cage with multiple branches and other enrichment elements as well as access to food and water (Fig. 1a ). Tree shrews were implanted with blunt tungsten microelectrodes (see ‘Methods’), targeting the DMN brain structures of interest, ventral pallidum (VP), anterior cingulate cortex (AC), mediodorsal thalamus (MD), and primary visual cortex (V1) as a non-DMN control. Local field potentials (LFPs) were registered with a wireless, battery-powered Neurologger device 50 . In addition to the LFPs, the Neurologger also registered 3-d accelerometer data, and since the Neurologger is connected to the head of the animal, the accelerometer registers sensitive information about high-speed head motion including vibrations, providing one useful indicator of behaviour exhibited by the tree shrew. To complement the accelerometer data, we obtained speed data from home cage video recordings using markerless pose estimation based on deep learning 46 . Based on continuous video recordings from a single camera mounted at the top of the cage, we manually labelled nose and neck in a limited number of video frames and then used Deeplabcut (DLC) to estimate the body part position for the remaining video frames (see ‘Methods’). The video was appropriately cropped and downsampled to 2 fps (ffmpeg, http://www.ffmpeg.org ), allowing DLC network training to proceed on 20-min segments in a reasonable time of about 1–2 days for 500,000 iterations on available computing hardware including CUDA on a GEForce graphics card. The DLC analysis yielded the coordinates of the body parts and the corresponding likelihood estimates, where likelihood reflects the confidence of the network, between 0 and 1, that the predicted coordinates are accurate. For most of the frames, DLC accurately tracked the tree shrew, with likelihood values exceeding 0.99 and body part position corresponding to human observer estimations when vie
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9c97d9b-d4ee-451b-ae5c-78d3acebd1e4/tool-results/; tail -c +28000 bh95mdo2k.txt; sed -n '/"outcomes": {/,/"verifications": {/p' b339kj8t6.txt | head -c 22000
```

```
rred angle occurred at a delta phase of about -π/4. In Fig. 7c–e , cfc vectors are shown across the 15 datasets from 3 tree shrews for sleeping posture, DMN behaviours and locomotion/exploration respectively. Cfc coupling strength was largest in MD thalamus, intermediate in AC and smallest in VP (two-way repeated-measures ANOVA, *** P < 0.001, * P < 0.05, main effects of brain area and behavioural state and significant interaction, see Fig. 7f ). At the same time, cfc coupling strength was greatest during DMN behaviours, intermediate during locomotion or exploration and smallest during sleeping posture. The low cfc coupling strength during sleeping posture is consistent with the overall low prevalence of gamma activity in this behavioural state. The analysis of cfc preferred angle 51 revealed interesting differences between the three brain regions, with gamma activity occurring earliest in the delta cycle in VP, followed by MD and finally by AC during exploration as well as DMN behaviours (Circular Median test, P < 0.01, see Fig. 7g ). No significant difference in cfc preferred angle were seen during sleeping posture. These findings suggest that the local relationship between delta cycle and gamma activation varies between brain regions, with gamma activations tending to occur earliest in VP, and later in MD and AC with respect to the local phase of the delta cycle. Fig. 6 Delta band activity and behaviour. a Example of LFP power spectral density (PSD) in AC for three behavioural states. b Scatter plots showing delta band (0.5–4 Hz) PSD during sleep posture vs active states (including DMN and Exploratory states) in the four brain areas. Symbol colours denote different animals, see the legend. c Average magnitude of the difference between delta band PSD during sleep posture and two active states (DMN and Exploration). d Average delta amplitude of each epoch in chronological order throughout one session. e Warren–Sarle test of bimodality showing the delta amplitude di
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e9c97d9b-d4ee-451b-ae5c-78d3acebd1e4/tool-results/; sed -n '/^}/,$p' b339kj8t6.txt | head -c 24000; cd - ; grep -n "^def \|tmp\|findings\|'''" tools/entry.py | head -120
```

```
}
### markdown {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^findings:/,/^verifications:/p' attempts/fouke-2025-01.yaml | head -60; cat schemas/question*.json 2>/dev/null | head -60; ls entries | wc -l; grep -l "dryad" entries/*/entry.yaml | head; curl -s https://datadryad.org/api/v2/versions/281305/files | head -c 3000; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/versions" | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 60,86p tools/entry.py; sed -n 182,282p tools/entry.py; sed -n 309,404p tools/entry.py; sed -n 425,506p tools/entry.py; sed -n 691,731p tools/entry.py
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import scipy.io as s,numpy as np
from scipy import stats as st
D='/tmp/dryad/sxksn039m/281305/'
L=lambda f:{k:v for k,v in s.loadmat(D+f+'.mat').items() if k[0]!='_'}
np.set_printoptions(precision=4,suppress=True,linewidth=200)
a=L('Fig3A'); ann=a['sort_ann'].astype(int); print(ann.tolist())
on=[x.ravel().astype(int) for x in a['on'].ravel()];off=[x.ravel().astype(int) for x in a['off'].ravel()]
for i in range(3): print('dur s',(off[i]-on[i]+1).sum()/ (36000), np.mean(off[i]-on[i]+1)/2)
f5=L('Fig5A5B'); b=f5['Behavior_example'].ravel(); g=f5['Gamma_example'].ravel(); print(np.unique(b,return_counts=True)); print([ (k,g[b==k].mean()) for k in np.unique(b)],f5['mean_Gamma'],f5['epo_n'], g[b>=6].mean())
f6=L('Fig6D');b=f6['Behavior_example'].ravel();d=f6['Delta_example'].ravel();print(np.unique(b,return_counts=True));
def bc(x):
    n=len(x);sk=st.skew(x);k=st.kurtosis(x,fisher=False)
    G=st.skew(x,bias=False);K=st.kurtosis(x,bias=False)
    return (sk**2+1)/k,(G**2+1)/(K+3*(n-1)**2/((n-2)*(n-3)))
print('sleep',bc(d[b==1]),'all',bc(d)); print(np.sort(d[b==1]))
thr=d.min()+(d.max()-d.min())/2; print(thr,(b[d>thr]==1).mean(),(d>thr).sum()); print(b[d>thr])
print(np.histogram(d[b==1],np.arange(550,3300,100))[0],np.histogram(d[b!=1],np.arange(550,3300,100))[0])
print(np.histogram(d[b==1],np.arange(600,3400,100))[0],np.histogram(d[b!=1],np.arange(600,3400,100))[0])
e=L('Fig6E');print(e)
h=L('Fig4H');G=L('Fig4G');
print(np.allclose(h['G_DMN'].ravel(),G['G_Granger'].T.ravel()),np.allclose(h['HG_DMN'].ravel(),G['HG_Granger'].T.ravel()))
np.set_printoptions(threshold=2000); print(G); print(L('Fig3F')); print(L('Fig1D1E1G')['ACL10m'].ravel()[:5])
E
$TMPDIR/v/bin/python -I $TMPDIR/x.py
```

```
[[1, 70, 2], [71, 130, 6], [131, 620, 2], [621, 650, 3], [651, 780, 7], [781, 1040, 3], [1041, 1420, 7], [1421, 1490, 3], [1491, 1530, 6], [1531, 1690, 3], [1691, 1830, 7], [1831, 1870, 2], [1871, 1950, 6], [1951, 1990, 2], [1991, 2160, 4], [2161, 2200, 4], [2201, 2210, 4], [2211, 2260, 2], [2261, 2460, 8], [2461, 3630, 1], [3631, 3740, 5], [3741, 3960, 7], [3961, 3990, 4], [3991, 4120, 6], [4121, 4420, 1], [4421, 4470, 4], [4471, 4510, 0], [4511, 6090, 1], [6091, 6130, 0], [6131, 6160, 1], [6161, 6700, 3], [6701, 6940, 7], [6941, 6960, 7], [6961, 7180, 6], [7181, 7900, 1], [7901, 7920, 0], [7921, 10390, 1], [10391, 10430, 1], [10431, 10720, 1], [10721, 10740, 0], [10741, 12090, 1], [12091, 12460, 5], [12461, 12870, 6], [12871, 15250, 1], [15251, 15280, 0], [15281, 16010, 1], [16011, 16020, 1], [16021, 16080, 1], [16081, 16140, 1], [16141, 16150, 1], [16151, 17070, 1], [17071, 17130, 1], [17131, 17840, 1], [17841, 18590, 2], [18591, 18940, 7], [18941, 19030, 2], [19031, 19130, 7], [19131, 19340, 4], [19341, 19580, 8], [19581, 21390, 1], [21391, 21560, 2], [21561, 21580, 2], [21581, 21680, 1], [21681, 22210, 6], [22211, 22310, 3], [22311, 22410, 2], [22411, 22980, 6], [22981, 23000, 5], [23001, 23230, 6], [23231, 23250, 6], [23251, 23300, 6], [23301, 23380, 2], [23381, 23390, 6], [23391, 23430, 6], [23431, 25100, 1], [25101, 25210, 1], [25211, 25230, 0], [25231, 26650, 1], [26651, 26660, 1], [26661, 26750, 6], [26751, 27200, 3], [27201, 28420, 6], [28421, 28450, 2], [28451, 28600, 6], [28601, 28840, 8], [28841, 28890, 6], [28891, 28980, 6], [28981, 29570, 3], [29571, 29760, 4], [29761, 29790, 6], [29791, 30190, 6], [30191, 30300, 2], [30301, 30350, 0], [30351, 32080, 1], [32081, 32140, 4], [32141, 32210, 2], [32211, 32250, 4], [32251, 32880, 1], [32881, 32900, 0], [32901, 32930, 1], [32931, 33510, 1], [33511, 33650, 6], [33651, 34400, 2], [34401, 34630, 6], [34631, 34760, 8], [34761, 34890, 6], [34891, 34960, 6], [34961, 35130, 6], [35131, 35200, 2], [35201, 35210, 2
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/cs; for f in circ_cmtest circ_median circ_dist circ_mean circ_ang2rad; do curl -sL https://raw.githubusercontent.com/circstat/circstat-matlab/master/$f.m > $TMPDIR/cs/$f.m; done; curl -s https://api.github.com/repos/circstat/circstat-matlab/commits/master | grep -m1 sha; cat $TMPDIR/cs/circ_cmtest.m $TMPDIR/cs/circ_median.m
cat > $TMPDIR/y.py <<'E'
import scipy.io as s,numpy as np,itertools
from scipy import stats as st
D='/tmp/dryad/sxksn039m/281305/'
L=lambda f:{k:v for k,v in s.loadmat(D+f+'.mat').items() if k[0]!='_'}
np.set_printoptions(precision=4,suppress=True,linewidth=200)
def cat(c): return np.concatenate([x.ravel() for x in c.ravel() if x.size])
print('--1'); B=L('Fig1B');C=L('Fig1C')
for a,b,c,d in(('ns1','ns2','NS_bf','NS_af'),('nk1','nk2','NK_bf','NK_af')):
    print(np.abs(B[a].mean(0)-C[c]).max(),np.abs(B[b].mean(0)-C[d]).max(),B[a].mean(),B[b].mean(), st.wilcoxon(B[a].ravel(),B[b].ravel(),method='approx',correction=False).pvalue, st.wilcoxon(C[c].ravel(),C[d].ravel()).pvalue,st.wilcoxon(C[c].ravel(),C[d].ravel(),method='exact').pvalue, (C[d]-C[c]))
print('--2');F=L('Fig2A2B')
T=np.array([[cat(F[f'Tr_From_state{i+1}'][j]) for j in range(3)] for i in range(3)]); O=np.array([[cat(F[f'Output_state{i+1}'][j]) for j in range(4)] for i in range(3)])
print('shapes',F['Tr_From_state1'].shape,F['Output_state1'].shape,T.shape)
E
$TMPDIR/v/bin/python -I $TMPDIR/y.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -rn "tmp/dryad\|\"/tmp\|STAGE\|ENCORE_LOCAL" tools docs/archives* docs/agents tests scripts 2>/dev/null | grep -v node_modules | head -30; sed -n 633,690p tools/entry.py; sed -n '/"findings": {/,/"inputs": {/p' schemas/attempt.schema.json | head -90; cat docs/style* 2>/dev/null | head -40; date -u
```

```
tools/stage_files.py:20:from archives import ALL, STAGED
tools/stage_files.py:48:            dest = archive.stage(targets[key], STAGED)
tools/archives/__init__.py:27:STAGED = Path("/tmp")
tools/archives/dryad.py:98:    access=("The files of the pinned version ({published_version}) are already in /tmp/dryad/{id}/"
tools/entry.py:476:    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
tools/entry.py:478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
docs/archives/dryad.md:37:  `/tmp/dryad/<id>/<version id>/` and checks each against the SHA-256 the file
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/zhao-2024; cat > entries/zhao-2024/treeshrew.py <<'E'
"""Load the figure source data of Zhao et al. (2024) (Dryad sxksn039m) and run the paper's statistics on them.

The dataset holds one MATLAB file per figure panel, with the values the panel shows. The raw LFP, the accelerometer
and the video tracking are not in it, apart from a 3 h extract of the two movement signals. Every function here takes
those per-session (or per-epoch) values as they are deposited.

Where each choice comes from:
- Test names: Results, figure legends and "Statistical analyses reproducibility" of the paper, as cited in the
  criteria of claims/zhao-2024.yaml.
- Post hoc tests: the paper names none. Tukey's test is the standard choice the criteria state (the default of
  Matlab's multcompare). For the repeated-measures ANOVA it is applied as Matlab does for a repeated-measures model,
  to paired differences with their own standard error.
- Circular Median test: a port of circ_cmtest.m and circ_median.m of CircStat, the toolbox the Methods name
  (github.com/circstat/circstat-matlab, commit 302acc161d33bdb5c432243b946b178d88c361b8).
- Behaviour codes 1 to 7: not described in the dataset's README. The order is that of `mean_Gamma` in the README
  entry for Fig5B, and it is checked in the notebook against `mean_Gamma` and `epo_n`.
- HMM step: 10 video frames, read off the epoch edges of Fig3A and Fig1G (checked in the notebook), at the 2 frames
  per second of the Methods.
"""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

DATASET = "sxksn039m"
VERSION = "281305"
# Dryad needs a token to download, so the registry stages the pinned version's files here (docs/archives/dryad.md).
FOLDER = Path("/tmp") / "dryad" / DATASET / VERSION

FPS = 2                      # Methods, DeepLabCut tracking: video downsampled to 2 fps
STEP_FRAMES = 10             # read off the epoch edges in Fig3A.mat and Fig1D1E1G.mat
STEP_S = STEP_FRAMES / FPS

SYMBOLS = ["Lo/Lo", "Hi/Hi", "Lo/Hi", "Hi/Lo"]        # README, Fig2A2B; ACL first
STATES = ["sleep", "DMN", "exploration"]
AREAS = ["V1", "MD", "AC", "VP"]                      # order of the cells in Fig4C, Fig4E and Fig6C
GC_DIRECTIONS = ["MD>AC", "MD>VP", "AC>MD", "AC>VP", "VP>MD", "VP>AC"]            # README, Fig4G
C1_README = ["MD>V1", "AC>V1", "VP>V1", "V1>MD", "AC>MD", "VP>MD",
             "V1>AC", "MD>AC", "VP>AC", "V1>VP", "MD>VP", "AC>VP"]                # README, Fig4F
BEHAVIOURS = {1: "sleep", 2: "quiet awake", 3: "eating/drinking", 4: "grooming", 5: "nest box",
              6: "locomotion", 7: "exploring"}
FIG4_ANIMALS = ["1795"] * 6 + ["2172"] * 5 + ["1777"] * 4       # README, Fig4B: three cells, 1795, 2172, 1777
FIG2_ANIMALS = ["1777"] * 4 + ["1795"] * 6 + ["2172"] * 5       # README, Fig2A2B and Fig3F


def files():
    """Name, size and SHA-256 of every file of the version."""
    return pd.DataFrame([{"file": p.name, "bytes": p.stat().st_size,
                          "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(FOLDER.iterdir())])


def mat(name):
    """The variables of one file, e.g. mat("Fig4B")."""
    return {k: v for k, v in loadmat(FOLDER / f"{name}.mat").items() if not k.startswith("__")}


def flat(cells):
    """The values of a cell array's cells one after another, empty cells skipped (V1 has no data for 1795)."""
    return np.concatenate([np.asarray(c, float).ravel() for c in np.asarray(cells).ravel() if c.size])


def hmm_parameters():
    """Transition (15, 3, 3) and output (15, 3, 4) probabilities per session, in the order of FIG2_ANIMALS."""
    m = mat("Fig2A2B")
    # The cells are (animal, target), the reverse of the README's order, as their lengths 4, 6, 5 show.
    tr = np.stack([np.stack([flat(m[f"Tr_From_state{i}"][:, j]) for j in range(3)], 1) for i in (1, 2, 3)], 1)
    out = np.stack([np.stack([flat(m[f"Output_state{i}"][:, j]) for j in range(4)], 1) for i in (1, 2, 3)], 1)
    return tr, out


def time_in_state():
    """Percent of time per session and state, (15, 3), in the order of FIG2_ANIMALS."""
    cells = mat("Fig3F")["Timespent"]
    return np.stack([flat(cells[:, j]) for j in range(3)], 1)


def centroids():
    """Coupling vectors of Fig. 7c to e as complex numbers, (15 sessions, 3 areas MD/AC/VP, 3 states)."""
    m = mat("Fig7CE")
    def grid(name):
        return np.array([[complex(*c.ravel()) for c in row] for row in m[name]]).T
    return np.stack([grid(f"xycentroid{s}") for s in ("SLP", "DMN", "EXP")], 2)


# --- tests --------------------------------------------------------------------

def tukey(groups, names):
    """One-way ANOVA with Tukey's test for every pair."""
    f, p = stats.f_oneway(*groups)
    h = stats.tukey_hsd(*groups)
    pairs = pd.DataFrame([{"pair": f"{names[i]} - {names[j]}", "difference": np.mean(groups[i]) - np.mean(groups[j]),
                           "p": h.pvalue[i, j]} for i in range(len(groups)) for j in range(i + 1, len(groups))])
    return f, p, pairs


def kruskal_multcompare(groups, names):
    """Kruskal-Wallis test with Tukey-Kramer comparisons of mean ranks, as Matlab's multcompare on kruskalwallis."""
    h, p = stats.kruskal(*groups)
    ranks = stats.rankdata(np.concatenate(groups))
    n = np.array([len(g) for g in groups])
    parts = np.split(ranks, np.cumsum(n)[:-1])
    var = ranks.var(ddof=1)          # N(N+1)/12, less the correction for ties
    rows = []
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            d = parts[i].mean() - parts[j].mean()
            q = abs(d) / np.sqrt(var * (1 / n[i] + 1 / n[j])) * np.sqrt(2)
            rows.append({"pair": f"{names[i]} - {names[j]}", "rank difference": d,
                         "p": stats.studentized_range.sf(q, len(groups), np.inf)})
    return h, p, pd.DataFrame(rows)


def rm_anova(y):
    """Two-way repeated-measures ANOVA of y (subject, area, state): F, uncorrected p, Greenhouse-Geisser p."""
    n, a, b = y.shape
    def centred(k):                  # orthonormal contrasts
        q, _ = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :-1]]))
        return q[:, 1:]
    one = lambda k: np.ones((k, 1)) / np.sqrt(k)
    rows = []
    for name, ca, cb in (("area", centred(a), one(b)), ("state", one(a), centred(b)),
                         ("area x state", centred(a), centred(b))):
        z = y.reshape(n, -1) @ np.kron(ca, cb)
        k, mean = z.shape[1], z.mean(0)
        s = np.cov(z.T).reshape(k, k)
        f = n * (mean ** 2).sum() / np.trace(s)
        eps = np.trace(s) ** 2 / (k * (s ** 2).sum())
        rows.append({"effect": name, "F": f, "df": f"{k}, {k * (n - 1)}", "p": stats.f.sf(f, k, k * (n - 1)),
                     "p (GG)": stats.f.sf(f, k * eps, k * (n - 1) * eps)})
    return pd.DataFrame(rows).set_index("effect")


def rm_tukey(x, names):
    """Tukey comparisons of the columns of x (subject, level), each on its paired differences."""
    n, k = x.shape
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            d = x[:, i] - x[:, j]
            t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
            rows.append({"pair": f"{names[i]} - {names[j]}", "difference": d.mean(),
                         "p": stats.studentized_range.sf(abs(t) * np.sqrt(2), k, n - 1)})
    return pd.DataFrame(rows)


def bimodality(x):
    """Warren-Sarle coefficient (skewness^2 + 1) / kurtosis, without and with the small-sample correction."""
    x, n = np.asarray(x, float), len(x)
    plain = (stats.skew(x) ** 2 + 1) / stats.kurtosis(x, fisher=False)
    corrected = (stats.skew(x, bias=False) ** 2 + 1) / (
        stats.kurtosis(x, bias=False) + 3 * (n - 1) ** 2 / ((n - 2) * (n - 3)))
    return plain, corrected


def wrap(a):
    return np.angle(np.exp(1j * np.asarray(a)))


def circ_mean(a):
    return np.angle(np.exp(1j * np.asarray(a)).sum())


def circ_median(a):
    """circ_median.m of CircStat."""
    b = np.mod(np.asarray(a, float), 2 * np.pi)
    d = wrap(b[:, None] - b[None, :])
    dm = np.abs((d >= 0).sum(0) - (d <= 0).sum(0))
    idx = [int(np.argmin(dm))] if len(b) % 2 else np.flatnonzero(dm == dm.min())[:2]
    med = circ_mean(b[idx])
    if abs(wrap(circ_mean(b) - med)) > abs(wrap(circ_mean(b) - med - np.pi)):
        med = med + np.pi
    return float(wrap(med))


def circ_cmtest(*groups):
    """circ_cmtest.m of CircStat: the p-value of the test for equal circular medians."""
    med = circ_median(np.concatenate(groups))
    n = np.array([len(g) for g in groups])
    m = np.array([(wrap(np.asarray(g) - med) < 0).sum() for g in groups])
    total, below = n.sum(), m.sum()
    stat = total ** 2 / (below * (total - below)) * (m ** 2 / n).sum() - total * below / (total - below)
    return float(stats.chi2.sf(stat, len(groups) - 1))
E
cat > $TMPDIR/z.py <<'E'
import sys; sys.path.insert(0,'entries/zhao-2024')
import numpy as np, pandas as pd, treeshrew as t
from scipy import stats as st
np.set_printoptions(precision=4,suppress=True,linewidth=200)
tr,out=t.hmm_parameters(); A=np.array(t.FIG2_ANIMALS)
print(tr.sum(2).min(),tr.sum(2).max(),out.sum(2).min(),out.sum(2).max())
print('mean T\n',tr.mean(0),'\nmean O\n',out.mean(0))
diag=tr[:,[0,1,2],[0,1,2]]
for step in(.5,5,10): 
  dw=step/(1-diag); print('dwell',step,dw.mean(0),dw.std(0,ddof=1)/15**.5, 'from mean p',step/(1-diag.mean(0)))
for i in range(3): print(t.tukey([tr[:,i,j] for j in range(3)],list('123')))
print(t.tukey([diag[:,i] for i in range(3)],list('123')))
print('2>3 v 3>2',tr[:,1,2].mean(),tr[:,2,1].mean(),st.f_oneway(tr[:,1,2],tr[:,2,1]).pvalue,st.ttest_rel(tr[:,1,2],tr[:,2,1]).pvalue)
all9=[tr[:,i,j] for i in range(3) for j in range(3)]; nm=[f'{i+1}>{j+1}' for i in range(3) for j in range(3)]
f,p,pp=t.tukey(all9,nm);print(p);print(pp.to_string())
lh=out[:,2,2]; print('lohi',[lh[A==a].mean() for a in('1777','1795','2172')],t.tukey([lh[A==a] for a in('1777','1795','2172')],['1777','1795','2172']),st.ttest_ind(lh[A=='1777'],lh[A!='1777']))
ts=t.time_in_state(); print('ts',ts.sum(1),ts.mean(0),ts.std(0,ddof=1)/15**.5,t.tukey(list(ts.T),t.STATES)); print(pd.DataFrame(ts).groupby(A).mean())
# stationary
for k in range(15):
  w,v=np.linalg.eig(tr[k].T); s=np.real(v[:,np.argmax(w.real)]);s/=s.sum(); print(A[k],ts[k],s*100)
m=t.mat('Fig3E')['ovl_all'];print('3E',m.mean(0),st.f_oneway(*m.T))
print(t.mat('Fig3B_D'))
an=t.mat('Fig3A');ann=an['sort_ann'].astype(int); lab=np.zeros(36000,int);hs=np.zeros(36000,int)
for a,b,c in ann: lab[a-1:b]=c+100
for k in range(3):
  for a,b in zip(an['on'].ravel()[k].ravel().astype(int),an['off'].ravel()[k].ravel().astype(int)): hs[a-1:b]=k+1
print((lab==0).sum(),(hs==0).sum()); ct=pd.crosstab(hs,lab);print(ct);print(ct.div(ct.sum(1),axis=0));print(ct.div(ct.sum(0),axis=1))
E
$TMPDIR/v/bin/python $TMPDIR/z.py
```

```
/tmp/claude-1001/z.py:27: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
  print((lab==0).sum(),(hs==0).sum()); ct=pd.crosstab(hs,lab);print(ct);print(ct.div(ct.sum(1),axis=0));print(ct.div(ct.sum(0),axis=1))
/tmp/claude-1001/z.py:27: Pandas4Warning: Starting with pandas version 4.0 all arguments of sum will be keyword-only.
  print((lab==0).sum(),(hs==0).sum()); ct=pd.crosstab(hs,lab);print(ct);print(ct.div(ct.sum(1),axis=0));print(ct.div(ct.sum(0),axis=1))
0.9999999999999999 1.0000000000000002 0.9999999999999998 1.0000000000000002
mean T
 [[0.9848 0.0037 0.0115]
 [0.007  0.8511 0.1419]
 [0.0248 0.0693 0.9059]] 
mean O
 [[0.974  0.0015 0.0227 0.0018]
 [0.0525 0.1975 0.013  0.737 ]
 [0.0789 0.5553 0.3406 0.0253]]
dwell 0.5 [36.1116  3.6816  5.7348] [2.8088 0.3156 0.4263] from mean p [32.9078  3.3571  5.3155]
dwell 5 [361.1164  36.8161  57.3476] [28.0875  3.1562  4.2631] from mean p [329.0784  33.5709  53.1554]
dwell 10 [722.2329  73.6323 114.6951] [56.175   6.3125  8.5263] from mean p [658.1569  67.1418 106.3108]
(np.float64(251348.8424698779), np.float64(2.2910182933403296e-86),     pair  difference         p
0  1 - 2    0.981116  0.000000
1  1 - 3    0.973302  0.000000
2  2 - 3   -0.007814  0.000042)
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import sys; sys.path.insert(0,'entries/zhao-2024')
import numpy as np, pandas as pd, treeshrew as t
from scipy import stats as st
np.set_printoptions(precision=4,suppress=True,linewidth=200)
A=np.array(t.FIG4_ANIMALS)
m=t.mat('Fig4A');f=m['freq'].ravel()
for nme,lo,hi in(('g',40,60),('hg',60,150)):
  k=(f>=lo)&(f<=hi)
  for s in('Sleep','DMN','Exp'):
    p=m[s+'_PSD'].ravel()[k]; print(nme,s,'mean dB',p.mean(),'dB of mean',10*np.log10((10**(p/10)).mean()), 'peak',f[k][p.argmax()])
print(np.diff(f)[:3],len(f))
for F,suf,dif in(('Fig4B','G',('Fig4C','G')),('Fig4D','H',('Fig4E','HG'))):
  v=t.mat(F);dd=t.mat(dif[0])[dif[1]].ravel()
  for i,a in enumerate(t.AREAS):
    x=t.flat(v[f'{a}_DMN{suf}']);y=t.flat(v[f'{a}_Exp{suf}']);d=x-y
    an=A[-len(d):]
    print(F,a,'maxdev',np.abs(d-dd[i].ravel()).max(),'mean',d.mean(),'pos',(d>0).sum(),len(d),'paired',st.ttest_rel(x,y).pvalue,'2s',st.ttest_ind(x,y).pvalue,'wilc',st.wilcoxon(x,y).pvalue,{q:round(d[an==q].mean(),2) for q in dict.fromkeys(an)})
G=t.mat('Fig4G');c1=t.mat('Fig4F')['c1'].ravel()
g=G['G_Granger'];hg=G['HG_Granger']
print('c1',c1);print('g last9',g[6:].mean(0),'all',g.mean(0),'hg all',hg.mean(0),'last9 hg',hg[6:].mean(0))
for x in(g,hg):
  h,p,pp=t.kruskal_multcompare(list(x.T),t.GC_DIRECTIONS);print(h,p);print(pp.to_string());print('median',np.median(x,0));print('friedman',st.friedmanchisquare(*x.T).pvalue)
  print(pd.DataFrame(x,columns=t.GC_DIRECTIONS).groupby(A).mean())
print('MD>VP > VP>MD',(g[:,1]>g[:,4]).sum(), st.wilcoxon(g[:,1],g[:,4]).pvalue,[ (g[A==q,1]>g[A==q,4]).sum() for q in('1795','2172','1777')])
D6=c1[[4,5,7,8,10,11]];V6=c1[[0,1,2,3,6,9]];print(D6.mean(),V6.mean(),st.mannwhitneyu(D6,V6),st.wilcoxon(D6,V6))
h=t.mat('Fig4H')
for b in('G','HG'):
  x=h[b+'_DMN'].ravel();y=h[b+'_Exp'].ravel();X=x.reshape(6,15).T;Y=y.reshape(6,15).T
  print(b,x.mean(),y.mean(),'paired',st.ttest_rel(x,y).pvalue,'2s',st.ttest_ind(x,y).pvalue,'sess',st.ttest_rel(X.mean(1),Y.mean(1)).pvalue,(X.mean(1)>Y.mean(1)).sum());print((X-Y).mean(0));print(pd.Series((X-Y).mean(1)).groupby(A).mean().to_dict())
f5=t.mat('Fig5C');a=f5['act_amp'].ravel();
for i,n in enumerate(['quiet','eat','groom','nest']): d=f5['DMN_amp'][:,i]-a;print(n,d,d.mean(),st.ttest_rel(f5['DMN_amp'][:,i],a).pvalue)
e=t.mat('Fig5A5B');b=e['Behavior_example'].ravel();gm=e['Gamma_example'].ravel();print('act',gm[(b==6)|(b==7)].mean())
v=t.mat('Fig6B');c=t.mat('Fig6C')
for i,a in enumerate(t.AREAS):
  s,d,x=[t.flat(v[f'{a}_{k}D']) for k in('SLP','DMN','Exp')]
  pool=np.r_[d,x];n=len(s)
  print(a,'dev',np.abs(s-d-c['DMNd'].ravel()[i].ravel()).max(),np.abs(s-x-c['EXPd'].ravel()[i].ravel()).max(),'means',(s-d).mean(),(s-x).mean(),'SvD paired',st.ttest_rel(s,d).pvalue,'SvE paired',st.ttest_rel(s,x).pvalue,'2s',st.ttest_ind(s,d).pvalue,st.ttest_ind(s,x).pvalue,'pool paired',st.ttest_rel(np.r_[s,s],pool).pvalue,'pool 2s',st.ttest_ind(s,pool).pvalue,'pool2s dup',st.ttest_ind(np.r_[s,s],pool).pvalue,'mean act',st.ttest_rel(s,(d+x)/2).pvalue)
z=t.mat('Fig6D');b=z['Behavior_example'].ravel();d=z['Delta_example'].ravel();thr=d.min()+np.ptp(d)/2;print(b[d>thr],d[d>thr]);k=b!=8;th2=d[k].min()+np.ptp(d[k])/2;print((b[k][d[k]>th2]==1).mean(),t.mat('Fig6F'))
print('no8',t.bimodality(d[k]))
C=t.centroids();S=np.abs(C);P=np.angle(C);q=t.mat('Fig7FG')
print(C.shape);print('S mean\n',S.mean(0),'\nsd\n',S.std(0,ddof=1),'\nsem',S.std(0,ddof=1)/15**.5,'\n',q['CouplStrength'],'\n',q['CouplStrengthSD'],'\nnorm of mean vec',np.abs(C.mean(0)))
print('angles circ mean\n',np.array([[t.circ_mean(P[:,i,j]) for j in range(3)] for i in range(3)]),'\nmedian\n',np.array([[t.circ_median(P[:,i,j]) for j in range(3)] for i in range(3)]),'\nlin mean\n',P.mean(0),'\n',q['PrefAngle'],'\nsd',P.std(0,ddof=1),'\n',q['PrefAngleSD'],'\nang vec mean',np.angle(C.mean(0)))
print(np.array([[st.circstd(P[:,i,j]) for j in range(3)] for i in range(3)]))
print(t.rm_anova(S).to_string());print(t.rm_tukey(S.mean(1),t.STATES).to_string());print(t.rm_tukey(S.mean(2),['MD','AC','VP']).to_string())
for j in range(3):
  print(t.STATES[j],'cm3',t.circ_cmtest(P[:,0,j],P[:,1,j],P[:,2,j]),'MD-AC',t.circ_cmtest(P[:,0,j],P[:,1,j]),'AC-VP',t.circ_cmtest(P[:,1,j],P[:,2,j]),'VP-MD',t.circ_cmtest(P[:,2,j],P[:,0,j]))
  y=S[:,:,j]; r=t.rm_anova(np.stack([y,y],2)).loc['area'];print('1way',r.to_dict(),'\n',t.rm_tukey(y,['MD','AC','VP']))
print(np.round(P[:,:,0],2)); print(np.round(S[:,:,1],0))
E
$TMPDIR/v/bin/python $TMPDIR/w.py
```

```
g Sleep mean dB 87.14195696658008 dB of mean 87.5255747152228 peak 47.265625
g DMN mean dB 95.47644750421155 dB of mean 96.06871347240818 peak 48.046875
g Exp mean dB 94.38106780869565 dB of mean 94.73294059164203 peak 47.265625
hg Sleep mean dB 76.30865354306889 dB of mean 77.72539483280494 peak 60.15625
hg DMN mean dB 84.55527024184732 dB of mean 85.43262795777869 peak 60.546875
hg Exp mean dB 82.57263837614799 dB of mean 84.3006438063236 peak 60.546875
[0.3906 0.3906 0.3906] 384
Fig4B V1 maxdev 0.0 mean -0.24226748813118426 pos 3 9 paired 0.2141891392873277 2s 0.7752850253808649 wilc 0.25 {np.str_('2172'): np.float64(-0.6), np.str_('1777'): np.float64(0.21)}
Fig4B MD maxdev 0.0 mean 0.9104818271202675 pos 15 15 paired 1.558135858160528e-05 2s 0.3368430823052443 wilc 6.103515625e-05 {np.str_('1795'): np.float64(0.83), np.str_('2172'): np.float64(0.5), np.str_('1777'): np.float64(1.55)}
Fig4B AC maxdev 0.0 mean 0.46893927110867345 pos 14 15 paired 0.0010704412778515277 2s 0.49368247460275017 wilc 0.00152587890625 {np.str_('1795'): np.float64(0.46), np.str_('2172'): np.float64(0.1), np.str_('1777'): np.float64(0.94)}
Fig4B VP maxdev 0.0 mean 0.9449553668794977 pos 15 15 paired 1.5313298731945164e-06 2s 0.16586475966002404 wilc 6.103515625e-05 {np.str_('1795'): np.float64(0.94), np.str_('2172'): np.float64(0.79), np.str_('1777'): np.float64(1.15)}
Fig4D V1 maxdev 0.0 mean 0.3499148134775854 pos 8 9 paired 0.009249736543156615 2s 0.7201004531687166 wilc 0.01953125 {np.str_('2172'): np.float64(0.42), np.str_('1777'): np.float64(0.26)}
Fig4D MD maxdev 0.0 mean 0.7757659924492979 pos 13 15 paired 0.004902853784882037 2s 0.18677063734701396 wilc 0.00152587890625 {np.str_('1795'): np.float64(0.12), np.str_('2172'): np.float64(1.81), np.str_('1777'): np.float64(0.46)}
Fig4D AC maxdev 0.0 mean 0.17350551928768426 pos 7 15 paired 0.42273660670234464 2s 0.8729902977259841 wilc 0.803955078125 {np.str_('1795'): np.float64(-0.22), np.str_('2172'): np.float64(0.93), np.str_('1777'
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/h.py <<'E'
import sys; sys.path.insert(0,'entries/zhao-2024')
import numpy as np, pandas as pd, treeshrew as t, zlib
from scipy import stats as st
np.set_printoptions(precision=3,suppress=True,linewidth=200)
m=t.mat('Fig1D1E1G');A=m['ACL3h'].ravel();D=m['DLC3h'].ravel();a=m['ACL10m'].ravel();d=m['DLC10m'].ravel()
for off in range(21600-1200+1):
  if np.allclose(A[off:off+1200],a): print('ACL off',off)
  if np.allclose(D[off:off+1200],d): print('DLC off',off)
print('nan',np.isnan(A).sum(),np.isnan(D).sum(),A.min(),A.max(),D.min(),D.max(),np.median(A),np.median(D))
for k in range(3): print([ (int(x),int(y)) for x,y in zip(m['st'].ravel()[k].ravel(),m['en'].ravel()[k].ravel())])
st10=np.zeros(1200,int)
for k in range(3):
  for x,y in zip(m['st'].ravel()[k].ravel().astype(int),m['en'].ravel()[k].ravel().astype(int)): st10[x-2161:y-2160]=k+1
print((st10==0).sum(),st10[::10])
def fit(o,rng,it=500):
  T=rng.dirichlet(np.ones(3),3)*.3+np.eye(3)*.7;E=rng.dirichlet(np.ones(4),3);p=np.ones(3)/3;n=len(o);last=-np.inf
  for _ in range(it):
    al=np.zeros((n,3));c=np.zeros(n);al[0]=p*E[:,o[0]];c[0]=al[0].sum();al[0]/=c[0]
    for i in range(1,n): al[i]=al[i-1]@T*E[:,o[i]];c[i]=al[i].sum();al[i]/=c[i]
    be=np.ones((n,3))
    for i in range(n-2,-1,-1): be[i]=T@(E[:,o[i+1]]*be[i+1])/c[i+1]
    g=al*be;ll=np.log(c).sum()
    xi=T*(al[:-1].T@((E[:,o[1:]].T*be[1:])/c[1:,None]))
    T=xi/xi.sum(1,keepdims=True);E=np.stack([g[o==k].sum(0) for k in range(4)],1);E/=E.sum(1,keepdims=True);p=g[0]
    if ll-last<1e-6: break
    last=ll
  return ll,T,E,p
def vit(o,T,E,p):
  lT,lE=np.log(T+1e-300),np.log(E+1e-300);v=np.log(p+1e-300)+lE[:,o[0]];B=[]
  for x in o[1:]: s=v[:,None]+lT;B.append(s.argmax(0));v=s.max(0)+lE[:,x]
  z=[v.argmax()]
  for b in B[::-1]: z.append(b[z[-1]])
  return np.array(z[::-1])
import time
for nm,fn in(('mean',np.mean),('median',np.median)):
  X=fn(A.reshape(-1,10),1);Y=fn(D.reshape(-1,10),1)
  hx=X>np.median(X);hy=Y>np.median(Y);o=np.where(~hx&~hy,0,np.where(hx&hy,1,np.where(~hx&hy,2,3)))
  t0=time.time();r=max((fit(o,np.random.default_rng(s)) for s in range(8)),key=lambda q:q[0]);ll,T,E,p=r
  s1=E[:,0].argmax();rest=[i for i in range(3) if i!=s1];s2=max(rest,key=lambda i:E[i,3]);s3=[i for i in rest if i!=s2][0];w=[s1,s2,s3]
  z=vit(o,T,E,p);z=np.array([w.index(i)+1 for i in z]);print(nm,ll,time.time()-t0);print(T[np.ix_(w,w)]);print(E[w]);print('share',[(z==k).mean() for k in(1,2,3)])
  best=[((z[j:j+120]==st10[::10]).mean(),j) for j in range(2160-119)];print('best',max(best),'at 216:',(z[216:336]==st10[::10]).mean())
c1=t.mat('Fig4F')['c1'].ravel();g=t.mat('Fig4G')['G_Granger'];print(np.abs(g[6:].mean(0)-c1[[4,5,7,8,10,11]]).max())
v=t.mat('Fig6A');f=v['freq'].ravel();k=(f>=.5)&(f<=4);print('6A',{s:v[s+'_PSD'].ravel()[k].mean() for s in('Sleep','DMN','Exp')})
w=t.mat('Fig6B');print([np.abs(t.flat(w['AC_'+q+'D'])-v[s+'_PSD'].ravel()[k].mean()).min() for q,s in(('SLP','Sleep'),('DMN','DMN'),('Exp','Exp'))])
q=t.mat('Fig7A');R,Dl,Ga,tm=[q[x].ravel() for x in('RawData','Delta','Gamma_env','time')];print(len(R),np.diff(tm)[:2],Dl[::10],Ga[::10])
x=t.mat('Fig7B');print(np.angle(complex(x['centroidx'][0,0],x['centroidy'][0,0])),np.c_[x['px'][0],x['py'][0]][::12]);pz=x['px'][0]+1j*x['py'][0];print('mean of pts',np.angle(pz[:-1].mean()),abs(pz[:-1].mean()),np.angle(pz)[:5])
print(m['ACL3h'].shape, t.files().head(3))
E
$TMPDIR/v/bin/python $TMPDIR/h.py
```

```
ACL off 2160
DLC off 2160
nan 0 0 0.0 7.078203125000001 0.0 815.8837707288432 0.11331250000000001 0.27968643507165347
[(2171, 2390)]
[(2391, 2400), (2461, 2480), (2611, 2700), (2851, 2900), (2981, 3100), (3181, 3250)]
[(2161, 2170), (2401, 2460), (2481, 2610), (2701, 2850), (2901, 2980), (3101, 3180), (3251, 3360)]
0 [3 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 3 3 3 3 3 3 2 2 3 3 3 3 3 3 3 3 3 3 3 3 3 2 2 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 2 2 2 2 2 3 3 3 3 3 3 3 3 2 2 2 2 2 2 2 2 2 2 2 2 3 3 3 3 3
 3 3 3 2 2 2 2 2 2 2 3 3 3 3 3 3 3 3 3 3 3]
mean -1382.0213004528869 41.56938290596008
[[0.881 0.113 0.006]
 [0.212 0.705 0.083]
 [0.012 0.034 0.954]]
[[0.979 0.    0.021 0.   ]
 [0.201 0.116 0.293 0.39 ]
 [0.    0.966 0.03  0.004]]
share [np.float64(0.4111111111111111), np.float64(0.17592592592592593), np.float64(0.412962962962963)]
best (np.float64(0.6583333333333333), 215) at 216: 0.65
median -1460.319234221981 16.141467571258545
[[0.892 0.105 0.003]
 [0.179 0.755 0.066]
[... 24 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/061ce5807221cf47be63ec0867d3fc73/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys; sys.path.insert(0,'entries/zhao-2024')
import numpy as np, pandas as pd, treeshrew as t
from scipy import stats as st
a=t.mat('Fig3A');ann=a['sort_ann'].astype(int)
ends=np.r_[ann[:,0]%10,a['on'].ravel()[0].ravel()%10]; print(set(ann[:,0]%10),set(ann[:,1]%10))
hs=np.zeros(36000,int)
for k in range(3):
  for x,y in zip(a['on'].ravel()[k].ravel().astype(int),a['off'].ravel()[k].ravel().astype(int)): hs[x-1:y]=k+1
st_=hs[ann[:,0]-1]; print('epoch within one state',all(len(set(hs[x-1:y]))==1 for x,y,_ in ann))
sets={1:[1],2:[2,3,4,5],3:[6,7]}
for k in sets: s=ann[st_==k]; print(k,len(s),np.isin(s[:,2],sets[k]).mean())
m=t.mat('Fig3E')['ovl_all'].copy();m[2,2]=t.mat('Fig3B_D')['EXP'][0,:2].sum()*100;print(m.mean(0),st.f_oneway(*m.T).pvalue)
ts=t.time_in_state();print(min(np.abs(ts[i]-ts[j]).max() for i in range(15) for j in range(i)))
# matching session counts for example gamma vs Fig5C etc
print(np.bincount(ann[:,2]))
# smallest total steps
for r in ts:
  for N in range(100,6000):
    if np.abs(r*N/100-np.round(r*N/100)).max()<1e-6: print(N,round(N*5/3600,2),end='; ');break
b=t.mat('Fig1D1E1G');print(set(int(x)%10 for c in b['st'].ravel() for x in c.ravel()))
g=t.mat('Fig4G')
print(np.array([st.pearsonr(g['G_Granger'][:,i],g['HG_Granger'][:,i])[0] for i in range(6)]))
E
$TMPDIR/v/bin/python $TMPDIR/q.py; curl -s 'https://datadryad.org/api/v2/versions/281305/files?page=2' | head -c 300 >/dev/null; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/versions" | python3 -c "
import json,sys;v=json.load(sys.stdin)['_embedded']['stash:versions'][0]
for k in v:
  if k not in('abstract','methods','_links','authors'): print(k,str(v[k])[:300])"; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i -m12 "slot\|#2a78\|surface" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | cut -c1-300; sed -n '/ategorical/,+16p' /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40 | cut -c1-300
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
  --series-1:       #257de0;   /* categorical slot 1 */
  /* ...only the roles this chart uses */
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-1:      #191919;
    --text-primary:   #efefef;
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/zhao-2024/treeshrew.py <<'E'


def listed():
    """SHA-256 of every file as Dryad's public file list gives it for the pinned version."""
    import json
    from urllib.request import urlopen
    found, page = {}, 1
    while True:
        with urlopen(f"https://datadryad.org/api/v2/versions/{VERSION}/files?page={page}", timeout=60) as r:
            d = json.load(r)
        found |= {f["path"]: f["digest"] for f in d["_embedded"]["stash:files"]}
        if "next" not in d["_links"]:
            return found
        page += 1


def example_frames():
    """HMM state (1 to 3) and behaviour code of every video frame of the example session of Fig. 3a."""
    m = mat("Fig3A")
    ann = m["sort_ann"].astype(int)
    n = ann[:, 1].max()
    state, code = np.zeros(n, int), np.full(n, -1)
    for first, last, c in ann:
        code[first - 1:last] = c
    for k in range(3):
        for first, last in zip(m["on"].ravel()[k].ravel().astype(int), m["off"].ravel()[k].ravel().astype(int)):
            state[first - 1:last] = k + 1
    return state, code


def power(file, area, state, band):
    """Per-session band power in dB, e.g. power("Fig4B", "VP", "DMN", "G"), in the order of FIG4_ANIMALS."""
    return flat(mat(file)[f"{area}_{state}{band}"])
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nf, sys
sys.path.insert(0,'entries/zhao-2024'); import treeshrew as t
C=[]
def md(s): C.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*tags): C.append(nf.v4.new_code_cell(s.strip(),metadata={'tags':list(tags)} if tags else {}))
import yaml
claims=yaml.safe_load(open('claims/zhao-2024.yaml'))['claims']
blocked={'fig4f-gc-dmn-over-v1','discussion-gc-vp-ac-bidirectional'}
quote={c['id']:c['quote'] for c in claims}
def claim(i,extra=''): 
    c=next(c for c in claims if c['id']==i)
    md(f"## {i}\n\n{c['statement']}\n\n> {c['quote']}\n\n({c['source']}){chr(10)*2+extra if extra else ''}")
rows='\n'.join(f"| {c['id']} | {'blocked: data missing' if c['id'] in blocked else 'tested'} |" for c in claims)
sha='\n'.join(f"| {r.file} | `{r.sha256}` |" for r in t.files().itertuples())
md(f"""
# Reproducing Zhao et al. (2024) from Dryad sxksn039m

**Paper.** Zhao Y, Kirschenhofer T, Harvey M, Rainer G (2024). Mediodorsal thalamus and ventral pallidum contribute to
subcortical regulation of the default mode network. *Communications Biology*.
[doi:10.1038/s42003-024-06531-9](https://doi.org/10.1038/s42003-024-06531-9). The claims file was written from the
version of record (PMC11263694).

**Dataset.** [doi:10.5061/dryad.sxksn039m](https://doi.org/10.5061/dryad.sxksn039m), version id 281305 (version number 3,
published 2024-03-01). The paper cites the DOI and no version, and this is the only version the archive lists publicly.

**What it holds.** The values behind each figure panel, one MATLAB file per panel. The LFP, accelerometer and video
recordings are not in it, apart from a 3 h extract of the two movement signals and 0.38 s of LFP. So the tests below
re-run the paper's statistics on the paper's own per-session values. They check that the values support the findings.
They do not check the steps from the recordings to those values (tracking, HMM fit, spectra, Granger causality,
coupling), and the open readings of those steps in the claims file cannot be run.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
{rows}

SHA-256 of each file read:

| File | SHA-256 |
|---|---|
{sha}
""".replace('Zhao Y, Kirschenhofer T, Harvey M, Rainer G (2024)','Zhao et al. (2024)'))
code('''
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import treeshrew as ts

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
np.set_printoptions(precision=4, suppress=True, linewidth=160)

COLOURS = {"1795": "#257de0", "2172": "#f47230", "1777": "#00b894"}
MARKERS = {"1795": "o", "2172": "s", "1777": "^"}
fig4_animals = np.array(ts.FIG4_ANIMALS)
fig2_animals = np.array(ts.FIG2_ANIMALS)
transition, output = ts.hmm_parameters()
same_state = transition[:, range(3), range(3)]
''')
md("## Data check\n\nThe files against the archive's list, then every variable with its shape and range.")
code('''
files = ts.files()
listed = ts.listed()
print(len(files), "files; digests equal to Dryad's list:", all(listed[r.file] == r.sha256 for r in files.itertuples()),
      "; files listed but not read:", sorted(set(listed) - set(files.file)))
rows = []
for f in files.file:
    if f.endswith(".mat"):
        for name, v in ts.mat(f[:-4]).items():
            x = ts.flat(v) if v.dtype == object and v.ravel()[0].dtype != object else np.asarray(v, float).ravel()
            ok = x[np.isfinite(x)]
            rows.append({"file": f, "variable": name, "shape": v.shape, "cell": v.dtype == object, "values": x.size,
                         "not finite": x.size - ok.size, "min": ok.min(), "max": ok.max()})
print(pd.DataFrame(rows).round(4).to_string(index=False))
''','sanity')
code('''
time = ts.time_in_state()
print("Sessions per animal, Fig2A2B and Fig3F:", pd.Series(fig2_animals).value_counts(sort=False).to_dict(),
      "; Fig4B:", pd.Series(fig4_animals).value_counts(sort=False).to_dict())
print("Rows of the transition and output matrices sum to 1:", np.allclose(transition.sum(2), 1), np.allclose(output.sum(2), 1),
      "; time shares sum to 100:", np.allclose(time.sum(1), 100))
stationary = []
for m in transition:
    w, v = np.linalg.eig(m.T)
    s = np.real(v[:, np.argmax(w.real)])
    stationary.append(100 * s / s.sum())
gap = np.abs(np.array(stationary) - time)
print("Time shares against the stationary distribution of the same session's transition matrix, largest gap per session "
      "(points):", gap.max(1).round(1))
print("Smallest difference between two sessions' time shares (0 would be a duplicate):",
      round(min(np.abs(time[i] - time[j]).max() for i in range(15) for j in range(i)), 3))
for file, band, diff, name in (("Fig4B", "G", "Fig4C", "G"), ("Fig4D", "H", "Fig4E", "HG")):
    stored = ts.mat(diff)[name].ravel()
    print(f"{diff} equals DMN minus Exp of {file}:", all(np.allclose(ts.power(file, a, "DMN", band) - ts.power(file, a, "Exp", band),
          stored[i].ravel()) for i, a in enumerate(ts.AREAS)))
for name, state in (("DMNd", "DMN"), ("EXPd", "Exp")):
    print(f"Fig6C {name} equals sleep minus {state} of Fig6B:", all(np.allclose(ts.power("Fig6B", a, "SLP", "D")
          - ts.power("Fig6B", a, state, "D"), ts.mat("Fig6C")[name].ravel()[i].ravel()) for i, a in enumerate(ts.AREAS)))
g4, h4 = ts.mat("Fig4G"), ts.mat("Fig4H")
print("Fig4H DMN values equal Fig4G column by column:", np.allclose(h4["G_DMN"].ravel(), g4["G_Granger"].T.ravel()),
      np.allclose(h4["HG_DMN"].ravel(), g4["HG_Granger"].T.ravel()))
b = ts.mat("Fig1B")
c = ts.mat("Fig1C")
print("Fig1C equals the segment means of Fig1B:", all(np.allclose(b[x].mean(0), c[y].ravel()) for x, y in
      (("nk1", "NK_bf"), ("nk2", "NK_af"), ("ns1", "NS_bf"), ("ns2", "NS_af"))))
e5, f5 = ts.mat("Fig5A5B"), ts.mat("Fig5C")
codes, gamma = e5["Behavior_example"].ravel(), e5["Gamma_example"].ravel()
print("Fig5C session 5 is the example of Fig5A5B:", np.allclose(f5["DMN_amp"][4], e5["mean_Gamma"].ravel()[1:5]),
      np.isclose(f5["act_amp"].ravel()[4], gamma[np.isin(codes, [6, 7])].mean()), "(active: mean over epochs coded 6 and 7)")
coupling = ts.centroids()
print("Fig7FG strength and angle equal the mean length and circular mean angle of the Fig7CE vectors:",
      np.allclose(np.abs(coupling).mean(0), ts.mat("Fig7FG")["CouplStrength"]),
      np.allclose([[ts.circ_mean(np.angle(coupling[:, i, j])) for j in range(3)] for i in range(3)], ts.mat("Fig7FG")["PrefAngle"]))
''','sanity')
md("""
The files agree with each other wherever two of them hold the same quantity. The time shares sit within a few points of the
stationary distribution of the transition matrix at the same position, so the two files list the sessions in the same order. No
two sessions are duplicates. Granger and coupling files give no animal per session. Their first six rows are taken as animal
1795, the next five as 2172 and the last four as 1777, the order of Fig4B; the check for the Granger file is under
`finding-gc-direction-labels`.

### The HMM's time step

The paper does not give it (reading HMM-step of the claims file). The epoch edges do.
""")
code('''
f1, f3 = ts.mat("Fig1D1E1G"), ts.mat("Fig3A")
ann = f3["sort_ann"].astype(int)
print("Fig3A epochs:", len(ann), "over", ann[:, 1].max(), "frames; first frames mod 10:", set((ann[:, 0] % 10).tolist()),
      "; last frames mod 10:", set((ann[:, 1] % 10).tolist()))
starts = np.concatenate([x.ravel() for x in f1["st"].ravel()]).astype(int)
print("Fig1G epochs:", len(starts), "; first frames mod 10:", set((starts % 10).tolist()))
print(f"Step: {ts.STEP_FRAMES} frames at {ts.FPS} fps = {ts.STEP_S} s; session of Fig3A: {ann[:, 1].max() / ts.FPS / 3600} h")
state, behaviour = ts.example_frames()
share = [100 * (state == k).mean() for k in (1, 2, 3)]
match = np.abs(time - share).max(1)
print("Time shares of Fig3A:", np.round(share, 2), "; same shares in Fig3F at session", match.argmin(), "of animal", fig2_animals[match.argmin()],
      f"(largest gap {match.min():.4f}, next best {np.sort(match)[1]:.2f})")
''','sanity')
md("Every epoch in both files starts and ends on a multiple of 10 frames, so the HMM ran in steps of 5 s. The example session of Fig. 3 is the second session of animal 1795.")
md("## Problems found in the files\n\nEach cell loads what it needs and prints the values that show the problem.")
code('''
import treeshrew as ts
signals = {"ACL (Fig1D1E1G)": (ts.mat("Fig1D1E1G")["ACL3h"].size, 2), "DLC speed (Fig1D1E1G)": (ts.mat("Fig1D1E1G")["DLC3h"].size, 2),
           "MD LFP (Fig7A)": (ts.mat("Fig7A")["RawData"].size, 400)}
for name, (n, rate) in signals.items():
    print(f"{name}: {n} samples at {rate} Hz = {n / rate:.4g} s")
print("These are the only time series in the deposit. The paper's data are 15 sessions of 5 to 6 h, with LFP from 3 or 4 sites.")
print("Files:", ", ".join(ts.files().file))
''','finding-no-recordings')
code('''
import numpy as np
import treeshrew as ts
c1 = dict(zip(ts.C1_README, ts.mat("Fig4F")["c1"].ravel()))
g = dict(zip(ts.GC_DIRECTIONS, ts.mat("Fig4G")["G_Granger"][6:].mean(0)))   # rows 7 to 15: the 9 sessions with V1
for d in ts.GC_DIRECTIONS:
    back = ">".join(d.split(">")[::-1])
    print(f"{d}: Fig4G {g[d]:.6f}   Fig4F as labelled {c1[d]:.6f}   Fig4F labelled {back} {c1[back]:.6f}")
print("Largest gap when Fig4F's labels are reversed:", max(abs(g[d] - c1[">".join(d.split(">")[::-1])]) for d in ts.GC_DIRECTIONS))
''','finding-gc-direction-labels')
md("""
The averages of Fig4F equal the means of the last nine rows of Fig4G only when every direction is read the other way round. One of
the two README entries therefore has all its directions reversed. The files cannot say which. The paper's text and Fig. 4g use the
labels of Fig4G. The order of Fig4F's twelve values is that of a matrix with the source in the columns, read column by column,
which is how the MVGC toolbox stores causality, and the README names its rows as sources, so Fig4F is the likelier one to be
wrong. The claims below use the labels of Fig4G.
""")
code('''
import numpy as np
import treeshrew as ts
strength = np.abs(ts.centroids())
stored = ts.mat("Fig7FG")["CouplStrengthSD"]
print("CouplStrengthSD (rows MD, AC, VP; columns sleep, DMN, exploration)\\n", stored)
print("SD over the 15 sessions of Fig7CE\\n", strength.std(0, ddof=1))
print("SD / sqrt(15)\\n", strength.std(0, ddof=1) / np.sqrt(15), "\\nequal to the stored values:", np.allclose(stored, strength.std(0, ddof=1) / np.sqrt(15)))
''','finding-sd-is-sem')
code('''
import numpy as np
import treeshrew as ts
state, code = ts.example_frames()
in3 = code[state == 3]
moving, unclassified = np.isin(in3, [6, 7]).mean(), (in3 == 8).mean()
in2 = code[state == 2]
print("Fig3E, all sessions (rows) by state 1, 2, 3\\n", ts.mat("Fig3E")["ovl_all"].round(2))
print(f"Example session from Fig3A, state 3: locomotion or exploration {100 * moving:.2f}%, unclassified {100 * unclassified:.2f}%, together {100 * (moving + unclassified):.2f}%")
print(f"Example session from Fig3A, state 2: DMN behaviours {100 * np.isin(in2, [2, 3, 4, 5]).mean():.2f}%, unclassified {100 * (in2 == 8).mean():.2f}%")
''','finding-overlap-unclassified')
code('''
import numpy as np
import treeshrew as ts
e = ts.mat("Fig5A5B")
code, gamma = e["Behavior_example"].ravel(), e["Gamma_example"].ravel()
for i, c in enumerate(np.unique(code)):
    n = e["epo_n"].ravel()[i] if i < e["epo_n"].size else "none"
    print(f"code {c} ({ts.BEHAVIOURS.get(int(c), 'not described')}): {np.sum(code == c)} epochs, mean {gamma[code == c].mean():.4f}; epo_n {n}, mean_Gamma {e['mean_Gamma'].ravel()[i]:.4f}")
print("Codes in Fig3A:", np.unique(ts.mat("Fig3A")["sort_ann"][:, 2]), "; in Fig6D:", np.unique(ts.mat("Fig6D")["Behavior_example"]))
''','finding-behaviour-codes')
code('''
import treeshrew as ts
for file, name in (("Fig2A2B", "Tr_From_state1"), ("Fig2A2B", "Output_state1"), ("Fig3F", "Timespent")):
    cells = ts.mat(file)[name]
    print(name, cells.shape, "values per cell, row by row:", [[c.size for c in row] for row in cells])
''','finding-readme-dimensions')
code('''
import numpy as np
import treeshrew as ts
code, delta = (ts.mat("Fig6D")[k].ravel() for k in ("Behavior_example", "Delta_example"))
threshold = delta.min() + (delta.max() - delta.min()) / 2
high = code[delta > threshold]
print(f"Fig6D: threshold {threshold:.1f}, {high.size} epochs above it, {np.sum(high == 1)} in sleeping posture = {np.mean(high == 1):.4f}; codes of the others {high[high != 1]}")
print("Fig6F:", ts.mat("Fig6F")["perc_sws"].ravel())
''','finding-high-delta-example')
code('''
import treeshrew as ts
for f in ("Fig4A", "Fig6A"):
    m = ts.mat(f)
    print(f, "first frequencies", m["freq"].ravel()[:3], {k: m[k].ravel()[:3].round(2).tolist() for k in m if k != "freq"})
''','finding-psd-first-bin')
md("""
The README gives the dimensions of the Fig2A2B and Fig3F cells as (state or symbol, animal); the 4, 6 and 5 values per row show they are
(animal, state or symbol). Behaviour codes 1 to 7 follow the order of `mean_Gamma`. Code 8 is the paper's "unclassified": its share of state 3 in
Fig3A is the 8.9% that Fig3B_D lists under that name. Code 0 falls in the pie's "other".
""")

# ---- claims
claim('fig1bc-relabelling-likelihood')
code('''
frames, segments = ts.mat("Fig1B"), ts.mat("Fig1C")
for part, (f0, f1_, s0, s1) in {"nose": ("ns1", "ns2", "NS_bf", "NS_af"), "neck": ("nk1", "nk2", "NK_bf", "NK_af")}.items():
    x, y, u, v = frames[f0].ravel(), frames[f1_].ravel(), segments[s0].ravel(), segments[s1].ravel()
    print(f"{part}: frames n {x.size}, mean {x.mean():.4f} to {y.mean():.4f}, signed-rank p = {stats.wilcoxon(x, y, method='approx').pvalue:.2g}; "
          f"segments n {u.size}, {np.sum(v > u)} higher after, p = {stats.wilcoxon(u, v, method='exact').pvalue:.2g}")
''','claim:fig1bc-relabelling-likelihood')
md("**Result: reproduced.** Mean likelihood rises from 0.9737 to 0.9899 (nose) and from 0.9769 to 0.9902 (neck). Over frames p = 3.7e-10 and 1.1e-40, over the 12 segments p = 0.0093 and 0.0024, the paper's values.")
claim('tables12-example-hmm','Table entries as printed, compared with every session of Fig2A2B.')
code('''
expected = {"T11": .98, "T22": .87, "T23": .12, "T33": .90, "1 Lo/Lo": .98, "2 Hi/Hi": .21, "2 Hi/Lo": .78, "3 Hi/Hi": .59, "3 Lo/Hi": .29}
values = np.column_stack([same_state[:, 0], same_state[:, 1], transition[:, 1, 2], same_state[:, 2],
                          output[:, 0, 0], output[:, 1, 1], output[:, 1, 3], output[:, 2, 1], output[:, 2, 2]])
target = np.array(list(expected.values()))
table = pd.DataFrame(values, columns=expected, index=fig2_animals).round(3)
table["within 10%"] = (np.abs(values - target) <= 0.1 * target).sum(1)
print(table.to_string())
best = table["within 10%"].to_numpy().argmax()
print("\\nBest session:", best, "animal", fig2_animals[best], "\\ntransition\\n", transition[best].round(3), "\\noutput", ts.SYMBOLS, "\\n", output[best].round(3))
''','claim:tables12-example-hmm')
md("**Result: reproduced.** The first session of animal 1795 matches all nine expected values. Its full matrices round to every entry of Tables 1 and 2, the entries below 0.1 included.")
claim('fig2a-same-state-highest')
code('''
print("Mean transition probabilities (from row to column)\\n", transition.mean(0).round(4), "\\nSEM\\n", (transition.std(0, ddof=1) / np.sqrt(15)).round(4))
print("Sessions where the same state is the most probable next one:", (transition.argmax(2) == range(3)).sum(0), "of 15")
for i in range(3):
    f, p, pairs = ts.tukey([transition[:, i, j] for j in range(3)], [f"{i+1}>{j+1}" for j in range(3)])
    print(f"\\nReading (a), from state {i+1}: F = {f:.4g}, p = {p:.2g}\\n", pairs.to_string(index=False))
names9 = [f"{i+1}>{j+1}" for i in range(3) for j in range(3)]
f, p, pairs9 = ts.tukey([transition[:, i, j] for i in range(3) for j in range(3)], names9)
own = pairs9[[a[0] == b[0] and (a[0] == a[2] or b[0] == b[2]) for a, b in (x.split(" - ") for x in pairs9.pair)]]
print(f"\\nReading (b), nine transitions: F = {f:.4g}, p = {p:.2g}\\n", own.to_string(index=False))
''','claim:fig2a-same-state-highest')
md("**Result: reproduced.** The mean 1 to 1 probability is 0.985, the largest of all (0.851 for 2 to 2, 0.906 for 3 to 3). For every starting state the same-state probability is highest in all 15 sessions and differs from the other two at p < 0.05 under both readings.")
claim('fig2a-states23-less-persistent')
code('''
f, p, pairs = ts.tukey(list(same_state.T), ["1>1", "2>2", "3>3"])
print(f"means {same_state.mean(0).round(4)}; F = {f:.3f}, p = {p:.2g}\\n{pairs.to_string(index=False)}")
print("\\nMeans by animal\\n", pd.DataFrame(same_state, columns=["1>1", "2>2", "3>3"]).groupby(fig2_animals).mean().round(4).to_string())
''','claim:fig2a-states23-less-persistent')
md("**Result: reproduced.** ANOVA p = 1.4e-14. States 2 (0.851) and 3 (0.906) are below state 1 (0.985), p < 1e-7 for both, and in each animal.")
claim('fig2-dwell-times',"The deposit fixes the step at 5 s (Data check). Reading (a) of the dwell time can be run on all sessions; reading (b), the runs of the Viterbi sequence, only on the one session whose sequence is deposited (Fig3A).")
code('''
printed, spread = np.array([398, 47, 72]), np.array([31, 6, 5])
def show(label, d):
    m = d.mean(0)
    print(f"{label}: mean {m.round(1)}, SEM {(d.std(0, ddof=1) / np.sqrt(len(d))).round(1)}, within the printed spread {np.abs(m - printed) <= spread}")
print("Printed:", printed, "+/-", spread)
show("Reading (a), 5 s step", ts.STEP_S / (1 - same_state))
print("Variants with other steps (not the deposit's):")
for step in (0.5, 6, 7, 8):
    show(f"  {step} s step", step / (1 - same_state))
print("Step that would give each printed mean:", (printed / (1 / (1 - same_state)).mean(0)).round(2), "s")
print("5 s step, by animal\\n", pd.DataFrame(ts.STEP_S / (1 - same_state), columns=ts.STATES).groupby(fig2_animals).mean().round(1).to_string())
runs = [[], [], []]
edges = np.flatnonzero(np.diff(state)) + 1
for part in np.split(state, edges):
    runs[part[0] - 1].append(len(part) / ts.FPS)
i = match.argmin()
print("Reading (b), Fig3A session only: mean run", [round(float(np.mean(r)), 1) for r in runs], "s, runs", [len(r) for r in runs],
      "; reading (a) for the same session:", (ts.STEP_S / (1 - same_state[i])).round(1))
''','claim:fig2-dwell-times')
md("""**Result: not reproduced.** At the deposit's 5 s step, reading (a) gives 361, 37 and 57 s. The order holds, and none of the three is within the
printed spread of 398, 47 and 72 s. No single step gives all three, since they would need 5.5, 6.4 and 6.3 s. The outcome rests on the assumption that dwell time was computed from the transition
matrix, which the sentence "The maximum probability 0.98 ... yielding a mean dwell time" suggests. Reading (b) gives 363, 77 and 89 s in the one session
where it can be run, so it could still be the paper's method.""")
claim('fig2a-2to3-over-3to2')
code('''
a, b = transition[:, 1, 2], transition[:, 2, 1]
print(f"2>3 {a.mean():.4f}, 3>2 {b.mean():.4f}; higher in {np.sum(a > b)} of 15 sessions")
print(f"Reading (a), two groups: one-way ANOVA p = {stats.f_oneway(a, b).pvalue:.2g}")
print("Reading (b), nine groups, Tukey:", pairs9[pairs9.pair == "2>3 - 3>2"].to_string(index=False, header=False))
print(pd.DataFrame({"2>3": a, "3>2": b}).groupby(fig2_animals).mean().round(4).to_string())
''','claim:fig2a-2to3-over-3to2')
md("**Result: reproduced.** The mean 2 to 3 probability is 0.142 and the mean 3 to 2 probability 0.069, p = 1.2e-05 for the two alone and 3.7e-11 among the nine transitions.")
claim('fig2b-output-symbols')
code('''
print("Mean output probabilities\\n", pd.DataFrame(output.mean(0), index=["state 1", "state 2", "state 3"], columns=ts.SYMBOLS).round(4).to_string())
hilo = output[:, 1, 3]
print(f"State 2, Hi/Lo: {hilo.mean():.4f}, SEM {hilo.std(ddof=1) / np.sqrt(15):.4f}")
m = output.mean(0)
print("Lo/Lo largest in state 1:", m[0].argmax() == 0, "; Hi/Lo highest in state 2:", m[:, 3].argmax() == 1, "; Hi/Hi rank in states 2 and 3:",
      [int((m[k] > m[k, 1]).sum()) + 1 for k in (1, 2)], "; Lo/Hi highest in state 3:", m[:, 2].argmax() == 2)
print("State 2, Hi/Lo by animal:", pd.Series(hilo).groupby(fig2_animals).mean().round(3).to_dict())
''','claim:fig2b-output-symbols')
md("**Result: reproduced.** State 2 emits Hi/Lo with probability 0.737 (SEM 0.036), and every part of the pattern holds on the means.")
claim('fig2b-animal-1777-lohi')
code('''
x = output[:, 2, 2]
groups = [x[fig2_animals == a] for a in ("1777", "1795", "2172")]
f, p, pairs = ts.tukey(groups, ["1777", "1795", "2172"])
print("Means", [round(g.mean(), 3) for g in groups], f"; ANOVA p = {p:.2g}\\n", pairs.to_string(index=False))
print(f"1777 against the rest, t test p = {stats.ttest_ind(groups[0], np.concatenate(groups[1:])).pvalue:.2g}")
''','claim:fig2b-animal-1777-lohi')
md("**Result: reproduced.** Lo/Hi in state 3 has a mean of 0.625 in 1777, 0.294 in 1795 and 0.169 in 2172. ANOVA p = 5.5e-05, with 1777 above each other animal (p = 0.0006 and 4.7e-05); t test against the rest p = 4.5e-05.")
claim('fig3bcd-example-overlap','Recomputed from the epochs of Fig3A and compared with the stored pies.')
code('''
sets = {1: [1], 2: [2, 3, 4, 5], 3: [6, 7]}
pies = ts.mat("Fig3B_D")
stored = {1: pies["SLP"][0, 0], 2: pies["DMN"][0, :4].sum(), 3: pies["EXP"][0, :2].sum()}
epoch_state = state[ann[:, 0] - 1]
for k, codes_ in sets.items():
    print(f"state {k}: share of time {100 * np.isin(behaviour[state == k], codes_).mean():.2f}%, stored {100 * stored[k]:.2f}%; "
          f"share of its {np.sum(epoch_state == k)} epochs {100 * np.isin(ann[epoch_state == k, 2], codes_).mean():.1f}%")
print("\\nFrames by HMM state and behaviour code\\n", pd.crosstab(state, behaviour, rownames=["state"], colnames=["code"]).to_string())
''','claim:fig3bcd-example-overlap')
md("**Result: reproduced.** By time, 94.9% of state 1 is sleeping posture, 86.3% of state 2 DMN behaviour and 83.8% of state 3 locomotion or exploration, as printed. By number of epochs the shares are 64.5, 60.5 and 62.8%, outside the tolerances, so the paper's numbers are shares of time.")
claim('fig3e-overlap-five-sessions')
code('''
overlap = ts.mat("Fig3E")["ovl_all"]
print("Sessions by state\\n", overlap.round(2), "\\nmeans", overlap.mean(0).round(2), f"; ANOVA p = {stats.f_oneway(*overlap.T).pvalue:.4f}")
fixed = overlap.copy()
row = np.abs(overlap[:, 1] - 100 * stored[2]).argmin()
fixed[row, 2] = 100 * stored[3]
print(f"Session {row} is the example. With its state 3 value as in the pie: means {fixed.mean(0).round(2)}, p = {stats.f_oneway(*fixed.T).pvalue:.4f}")
print("Values below 80%:", int((overlap < 80).sum()), "of 15")
print("Example session, share of the behavioural set's time in its state (reading b):",
      [round(100 * (state[np.isin(behaviour, c)] == k).mean(), 1) for k, c in sets.items()])
''','claim:fig3e-overlap-five-sessions')
md("**Result: reproduced.** The mean overlaps are 89.3, 84.7 and 86.7%, ANOVA p = 0.5431, the paper's value. The example session's state 3 value counts unclassified time as a match; with the pie's value the mean is 84.9% and p = 0.44. Reading (b) can be computed for the example session only (98.2, 78.3 and 94.8%).")
claim('fig3f-time-in-states')
code('''
f, p, pairs = ts.tukey(list(time.T), ts.STATES)
print(f"means {time.mean(0).round(2)}, SEM {(time.std(0, ddof=1) / np.sqrt(15)).round(2)}; ANOVA F = {f:.2f}, p = {p:.2g}\\n{pairs.to_string(index=False)}")
''','claim:fig3f-time-in-states')
md("**Result: reproduced.** The means are 54.5, 15.0 and 30.4%, and all three pairs differ at p < 0.01. The ANOVA gives p = 4.8e-12, where the paper prints 1.9e-13.")
claim('fig3f-animal-1777-less-sleep')
code('''
print(pd.DataFrame(time, columns=ts.STATES).groupby(fig2_animals).agg(["mean", "min", "max"]).round(1).to_string())
''','claim:fig3f-animal-1777-less-sleep')
md("**Result: reproduced.** Animal 1777 has the lowest mean share of sleep (34.8%, against 62.2 and 61.2%) and the highest of exploration (42.2%, against 26.9 and 25.4%).")
claim('fig4a-vp-example-spectrum','The per-session files hold no gamma power for sleep, so only the example spectrum has all three states. Its band means identify its session.')
code('''
m = ts.mat("Fig4A")
freq = m["freq"].ravel()
for band, lo, hi, file, tag in (("gamma", 40, 60, "Fig4B", "G"), ("high gamma", 60, 150, "Fig4D", "H")):
    k = (freq >= lo) & (freq <= hi)
    in_db = {s: m[f"{s}_PSD"].ravel()[k].mean() for s in ("DMN", "Exp", "Sleep")}
    of_mean = {s: 10 * np.log10((10 ** (m[f"{s}_PSD"].ravel()[k] / 10)).mean()) for s in in_db}
    gap = np.abs(ts.power(file, "VP", "DMN", tag) - in_db["DMN"]) + np.abs(ts.power(file, "VP", "Exp", tag) - in_db["Exp"])
    print(f"{band}: spectrum in dB averaged {({s: round(v, 2) for s, v in in_db.items()})}; power averaged, then dB {({s: round(v, 2) for s, v in of_mean.items()})}")
    print(f"   closest session of {file}: {gap.argmin()} (animal {fig4_animals[gap.argmin()]}), summed gap {gap.min():.4f} dB, next {np.sort(gap)[1]:.2f}")
k = (freq >= 40) & (freq <= 60)
p_ = m["DMN_PSD"].ravel()
inner = [f for i, f in enumerate(freq[1:-1], 1) if 40 < f < 60 and p_[i] == p_[max(0, i - 13):i + 14].max()]
print("DMN spectrum: highest point between 40 and 60 Hz at", freq[k][p_[k].argmax()].round(1), "Hz; maxima within +/- 5 Hz there:", np.round(inner, 1))
''','claim:fig4a-vp-example-spectrum')
md("**Result: reproduced.** The example is a session of animal 2172: its gamma means equal that animal's fifth session in Fig4B. Power is 95.5, 94.4 and 87.1 dB in gamma and 84.6, 82.6 and 76.3 dB in high gamma for DMN, exploration and sleep, and the order is the same when power is averaged before the logarithm. The DMN spectrum has a local maximum near 48 Hz. How many other sessions have this order cannot be told.")
md("### Power by session\n\nThe tests of Figs. 4b to 4e share one table.")
code('''
def compare(x, y):
    d = x - y
    animals = fig4_animals[-len(d):]
    return {"n": len(d), "mean dB": d.mean(), "higher in": int((d > 0).sum()), "paired p": stats.ttest_rel(x, y).pvalue,
            "two-sample p": stats.ttest_ind(x, y).pvalue, **{a: d[animals == a].mean() if (animals == a).any() else np.nan for a in COLOURS}}
gamma_tests, high_tests = (pd.DataFrame({a: compare(ts.power(f, a, "DMN", b), ts.power(f, a, "Exp", b)) for a in ts.AREAS}).T
                           for f, b in (("Fig4B", "G"), ("Fig4D", "H")))
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharex=True)
for ax, name, title in ((axes[0], ts.mat("Fig4C")["G"], "Gamma, 40-60 Hz"), (axes[1], ts.mat("Fig4E")["HG"], "High gamma, 60-150 Hz")):
    for i, area in enumerate(ts.AREAS):
        d = name.ravel()[i].ravel()
        an = fig4_animals[-len(d):]
        for j, a in enumerate(COLOURS):
            ax.scatter(np.full((an == a).sum(), i + 0.18 * (j - 1)), d[an == a], s=34, color=COLOURS[a], marker=MARKERS[a],
                       edgecolor="white", linewidth=0.8, label=a if i == 1 else None)
        ax.plot([i - 0.32, i + 0.32], [d.mean()] * 2, color="#333333", lw=2)
    ax.axhline(0, color="#999999", lw=0.8)
    ax.set_xticks(range(4), ts.AREAS)
    ax.set_title(title, fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("DMN minus exploration (dB)")
axes[0].legend(title="Animal", frameon=False, fontsize=8)
fig.tight_layout()
plt.show()
print("Range plotted: gamma", [round(f(ts.flat(ts.mat("Fig4C")["G"])), 2) for f in (np.min, np.max)], "dB, high gamma",
      [round(f(ts.flat(ts.mat("Fig4E")["HG"])), 2) for f in (np.min, np.max)], "dB. Black bars are means.")
''')
claim('fig4bc-gamma-dmn-sites')
code('''
print(gamma_tests.loc[["VP", "AC", "MD"]].to_string(float_format=lambda v: f"{v:.3g}"))
''','claim:fig4bc-gamma-dmn-sites')
md("**Result: reproduced.** Gamma is higher in the DMN state by 0.94 dB in VP, 0.47 in AC and 0.91 in MD, paired t tests p = 1.5e-06, 0.0011 and 1.6e-05. These are the paper's P values, which shows its tests were paired. Two-sample tests find no difference (p = 0.17 to 0.49).")
claim('fig4bc-gamma-v1-no-change')
code('''
print(gamma_tests.loc[["V1"]].to_string(float_format=lambda v: f"{v:.3g}"))
''','claim:fig4bc-gamma-v1-no-change')
md("**Result: reproduced.** V1 gamma differs by -0.24 dB over nine sessions, paired p = 0.214 (the paper prints 0.1967), two-sample p = 0.78. Neither reaches 0.01 or 0.05. The two animals go in opposite directions (-0.60 dB in 2172, 0.21 in 1777).")
claim('fig4de-high-gamma-vp-md')
code('''
print(high_tests.loc[["VP", "MD"]].to_string(float_format=lambda v: f"{v:.3g}"))
''','claim:fig4de-high-gamma-vp-md')
md("**Result: reproduced.** High gamma is higher in the DMN state by 2.30 dB in VP (paired p = 2.7e-06) and 0.78 dB in MD (p = 0.0049). The pairing is that of Fig. 4b and 4c, whose legend covers these panels. With a two-sample test only VP differs (MD p = 0.19). The MD effect is largest in animal 2172 (1.81 dB) and small in 1795 (0.12 dB).")
claim('fig4de-high-gamma-ac-v1-no-change')
code('''
print(high_tests.loc[["AC", "V1"]].to_string(float_format=lambda v: f"{v:.3g}"))
''','claim:fig4de-high-gamma-ac-v1-no-change')
md("**Result: partially reproduced.** AC does not differ (0.17 dB, paired p = 0.42). V1 does, by the same paired test: 0.35 dB, higher in 8 of 9 sessions, p = 0.0092, under the paper's 0.01 threshold. A two-sample test finds no difference in V1 (p = 0.72).")
claim('fig4g-gamma-gc-directions')
code('''
def directions(x):
    h, p, pairs = ts.kruskal_multcompare(list(x.T), ts.GC_DIRECTIONS)
    print("mean  ", dict(zip(ts.GC_DIRECTIONS, x.mean(0).round(4))), "\\nmedian", dict(zip(ts.GC_DIRECTIONS, np.median(x, 0).round(4))))
    print(f"Kruskal-Wallis H = {h:.2f}, p = {p:.4g}\\n{pairs.to_string(index=False)}")
    print("Means by animal\\n", pd.DataFrame(x, columns=ts.GC_DIRECTIONS).groupby(fig4_animals).mean().round(4).to_string())
    return pairs
gamma_gc, high_gc = g4["G_Granger"], g4["HG_Granger"]
gc_pairs = directions(gamma_gc)
fig, ax = plt.subplots(figsize=(7, 3.4))
for i in range(6):
    for j, a in enumerate(COLOURS):
        y = gamma_gc[fig4_animals == a, i]
        ax.scatter(np.full(len(y), i + 0.18 * (j - 1)), y, s=34, color=COLOURS[a], marker=MARKERS[a], edgecolor="white", linewidth=0.8,
                   label=a if i == 0 else None)
    ax.plot([i - 0.32, i + 0.32], [gamma_gc[:, i].mean()] * 2, color="#333333", lw=2)
ax.set_xticks(range(6), ts.GC_DIRECTIONS)
ax.set_ylabel("Gamma Granger causality, DMN")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(title="Animal", frameon=False, fontsize=8, loc="upper right")
plt.show()
print("Range plotted:", gamma_gc.min().round(4), "to", gamma_gc.max().round(4), ". Black bars are means.")
''','claim:fig4g-gamma-gc-directions')
md("""**Result: reproduced.** Kruskal-Wallis p = 1.7e-06, the paper's value. MD to VP (0.092), VP to AC (0.038) and MD to AC (0.033) have the three highest means, and each differs from AC to MD and
AC to VP at p < 0.01 (0.0006 to 0.0085). The high MD to VP mean comes from animal 1795 (0.197, against 0.031 and 0.010). The directions are those the README gives for this file; under the labels of Fig4F all six would be reversed.""")
claim('fig4g-high-gamma-gc-no-difference')
code('''
_ = directions(high_gc)
''','claim:fig4g-high-gamma-gc-no-difference')
md("**Result: reproduced.** Kruskal-Wallis p = 0.4722, the paper's value, and no pair differs (smallest p 0.59). Means run from 0.0076 (VP to MD) to 0.0405 (MD to VP).")
claim('discussion-gc-md-vp-asymmetry')
code('''
a, b = gamma_gc[:, 1], gamma_gc[:, 4]
print(f"MD>VP mean {a.mean():.4f}, median {np.median(a):.4f}; VP>MD mean {b.mean():.4f}, median {np.median(b):.4f}")
print("Post hoc p:", gc_pairs[gc_pairs.pair == "MD>VP - VP>MD"].p.item().__round__(3), f"; signed-rank p = {stats.wilcoxon(a, b).pvalue:.3f}")
print("Sessions with MD>VP higher:", (a > b).sum(), "of 15; by animal", {k: f"{(a > b)[fig4_animals == k].sum()} of {(fig4_animals == k).sum()}" for k in COLOURS})
''','claim:discussion-gc-md-vp-asymmetry')
md("**Result: reproduced.** The mean is higher for MD to VP (0.092) than for VP to MD (0.018), which is what the criterion asks. The support is thin: the order holds in 8 of 15 sessions, in all six of animal 1795 but 2 of 5 in 2172 and none of 4 in 1777, and the pair does not differ in the post hoc test (p = 0.13). It also rests on the direction labels of Fig4G, which Fig4F contradicts.")
claim('fig4h-gc-dmn-over-exploration')
code('''
for band in ("G", "HG"):
    x, y = h4[f"{band}_DMN"].ravel(), h4[f"{band}_Exp"].ravel()
    X, Y = x.reshape(6, 15).T, y.reshape(6, 15).T
    print(f"{band}: DMN {x.mean():.4f}, exploration {y.mean():.4f}; n = {x.size}; paired p = {stats.ttest_rel(x, y).pvalue:.4f}, two-sample p = {stats.ttest_ind(x, y).pvalue:.3f}; "
          f"session means, paired p = {stats.ttest_rel(X.mean(1), Y.mean(1)).pvalue:.4f}, higher in {(X.mean(1) > Y.mean(1)).sum()} of 15")
    print("   difference by direction", dict(zip(ts.GC_DIRECTIONS, (X - Y).mean(0).round(4))), "; by animal", pd.Series((X - Y).mean(1)).groupby(fig4_animals).mean().round(4).to_dict())
''','claim:fig4h-gc-dmn-over-exploration')
md("**Result: reproduced.** Paired over session and direction, p = 0.0034 in gamma and 0.0020 in high gamma, the paper's values, with the DMN state higher in both. Session means give p = 0.0021 and 0.0059. Two-sample tests on the 90 values do not reach 0.01 (p = 0.037 and 0.15), and the paper's P values show that it paired them.")
claim('fig5ab-vp-example-behaviours')
code('''
means = pd.DataFrame([{"behaviour": name, "epochs": int((codes == c).sum()), "mean gamma": gamma[codes == c].mean(), "SD": gamma[codes == c].std(ddof=1)}
                      for c, name in ts.BEHAVIOURS.items()])
print(means.round(1).to_string(index=False))
print("Not used: code 8,", (codes == 8).sum(), "epochs, mean", gamma[codes == 8].mean().round(1))
''','claim:fig5ab-vp-example-behaviours')
md("**Result: reproduced.** The epoch counts are the paper's (7, 47, 40, 41, 9, 65, 42). Sleeping posture has the lowest mean (292), and the four DMN behaviours (396 to 442) exceed locomotion (334) and exploring (362).")
claim('fig5c-gamma-quiet-eating-nest')
code('''
active, dmn = f5["act_amp"].ravel(), f5["DMN_amp"]
grooming = {}
rows = []
for i, name in enumerate(["quiet awake", "eating/drinking", "grooming", "nest box"]):
    d = dmn[:, i] - active
    rows.append({"behaviour": name, "mean difference": d.mean(), "higher in": f"{(d > 0).sum()} of 5", "paired p": stats.ttest_rel(dmn[:, i], active).pvalue,
                 "differences": d.round(1).tolist()})
fig5c = pd.DataFrame(rows).set_index("behaviour")
print(fig5c.drop("grooming").to_string())
''','claim:fig5c-gamma-quiet-eating-nest')
md("**Result: reproduced.** Gamma amplitude is higher than in active behaviour for quiet wakefulness (46, p = 0.0010), eating and drinking (124, p = 0.00015) and nest box (133, p = 0.013), in all five sessions each. These are the paper's P values.")
claim('fig5c-gamma-grooming-no-change')
code('''
print(fig5c.loc[["grooming"]].to_string())
''','claim:fig5c-gamma-grooming-no-change')
md("**Result: reproduced.** Grooming differs by -12 on average, paired p = 0.577, the paper's value. The five sessions go both ways (-62 to 54).")
claim('fig6bc-delta-sleep')
code('''
rows = []
for a in ts.AREAS:
    s, d, e = (ts.power("Fig6B", a, k, "D") for k in ("SLP", "DMN", "Exp"))
    both, twice = np.r_[d, e], np.r_[s, s]
    rows.append({"area": a, "n": len(s), "sleep - DMN": (s - d).mean(), "sleep - Exp": (s - e).mean(), "higher than DMN in": (s > d).sum(), "higher than Exp in": (s > e).sum(),
                 "(a) paired": stats.ttest_rel(twice, both).pvalue, "(a) two-sample": stats.ttest_ind(s, both).pvalue,
                 "(b) paired, DMN": stats.ttest_rel(s, d).pvalue, "(b) paired, Exp": stats.ttest_rel(s, e).pvalue,
                 "(b) two-sample, DMN": stats.ttest_ind(s, d).pvalue, "(b) two-sample, Exp": stats.ttest_ind(s, e).pvalue,
                 "mean of active, paired": stats.ttest_rel(s, (d + e) / 2).pvalue})
delta = pd.DataFrame(rows).set_index("area").T
print(delta.to_string(float_format=lambda v: f"{v:.3g}"))
print("\\nMean sleep - DMN and sleep - Exp by animal (dB)")
for a in ts.AREAS:
    s, d, e = (ts.power("Fig6B", a, k, "D") for k in ("SLP", "DMN", "Exp"))
    an = fig4_animals[-len(s):]
    print(a, {k: (round((s - d)[an == k].mean(), 2), round((s - e)[an == k].mean(), 2)) for k in dict.fromkeys(an)})
''','claim:fig6bc-delta-sleep')
md("""**Result: reproduced.** With DMN and exploration values pooled as Fig. 6b draws them and paired by session, delta is higher in sleep at p < 0.01 in all four areas (largest p 1.8e-05, VP),
and AC has the largest differences (6.6 and 6.8 dB). The outcome rests on that reading, taken as an assumption. It is the only one of the four that gives the P < 0.01 the figure prints in every area. Against the DMN state alone VP does not differ
(0.91 dB, p = 0.054), and two-sample tests with pooled values do not reach 0.01 in MD and VP. The pooled test uses each sleep value twice; with one active value per session the largest p is 0.00082.""")
claim('fig6de-delta-bimodal')
code('''
m = ts.mat("Fig6D")
code_d, amp = m["Behavior_example"].ravel(), m["Delta_example"].ravel()
for name, x in (("(a) sleeping-posture epochs", amp[code_d == 1]), ("(b) all epochs", amp), ("other epochs only", amp[code_d != 1])):
    plain, corrected = ts.bimodality(x)
    print(f"{name}: n = {x.size}, coefficient {plain:.4f}, with small-sample correction {corrected:.4f}")
print("Cut-off for a uniform distribution:", round(5 / 9, 3))
print("Sleeping-posture epochs, sorted:", np.sort(amp[code_d == 1]).round(0))
h = ts.mat("Fig6E")
centres = h["delta1"].ravel().astype(float)
edges_ = np.r_[-np.inf, centres[:-1] + 50, np.inf]
print("Fig6E histograms equal those of Fig6D (100-wide bins on the listed centres):", np.array_equal(np.histogram(amp[code_d == 1], edges_)[0], h["occurences1"].ravel()),
      np.array_equal(np.histogram(amp[code_d != 1], edges_)[0], h["occurences2"].ravel()))
''','claim:fig6de-delta-bimodal')
md("**Result: reproduced.** The coefficient over all 104 epochs with the small-sample correction is 0.834, the printed 0.83. Sleeping-posture epochs alone, the set the legend names, give 0.796 without and 0.673 with the correction. All are above 5/9. Of the 29 sleep epochs, 12 are below 1200 and 17 above 1400.")
claim('fig6f-high-delta-in-sleep-posture')
code('''
share_ = 100 * ts.mat("Fig6F")["perc_sws"].ravel()
print("Percent per dataset", share_.round(1), f"; mean {share_.mean():.2f}, median {np.median(share_):.2f}, above 80 in {(share_ > 80).sum()} of 5")
''','claim:fig6f-high-delta-in-sleep-posture')
md("**Result: reproduced.** The mean over the five datasets is 82.0%. Four are above 80% (81.8 to 94.4) and one is at 50%. The epochs pooled over sessions, the second reading, cannot be computed, as only the example session's epochs are deposited.")
claim('fig7ab-md-example-cycle')
code('''
angle, strength = np.angle(coupling), np.abs(coupling)          # sessions, areas MD AC VP, states
for j, s in enumerate(ts.STATES):
    m = ts.circ_mean(angle[:, 0, j])
    print(f"MD, {s}: circular mean {m:.3f} rad ({m / np.pi:.2f} pi), between -pi and 0: {-np.pi < m < 0}; distance from -pi/4 {abs(m + np.pi / 4):.2f} (pi/4 = {np.pi / 4:.2f}); "
          f"sessions between -pi and 0: {((angle[:, 0, j] < 0)).sum()} of 15")
f7b, f7a = ts.mat("Fig7B"), ts.mat("Fig7A")
example = np.angle(complex(f7b["centroidx"].item(), f7b["centroidy"].item()))
print(f"Polar example (Fig7B): centroid at {example:.3f} rad ({example / np.pi:.2f} pi)")
d, env = f7a["Delta"].ravel(), f7a["Gamma_env"].ravel()
print(f"Raw segment (Fig7A), {d.size} samples: mean gamma envelope {env[d < 0].mean():.0f} where delta is negative, {env[d > 0].mean():.0f} where positive; rising {env[:-1][np.diff(d) > 0].mean():.0f}, falling {env[:-1][np.diff(d) < 0].mean():.0f}")
''','claim:fig7ab-md-example-cycle')
md("**Result: reproduced.** The circular mean of the MD preferred angle is -1.18 rad in the DMN state, -1.18 in exploration and -1.40 in sleep, all between the trough and the peak and within π/4 of -π/4. In the deposited segment the gamma envelope is higher where delta is negative. The polar example's centroid is at -1.10 rad (-0.35π), further from the peak than the printed -π/4.")
claim('fig7f-coupling-strength')
code('''
anova = ts.rm_anova(strength)
print(anova.to_string(float_format=lambda v: f"{v:.4g}"))
by_state = strength.mean(1)
print("\\nMean over areas:", dict(zip(ts.STATES, by_state.mean(0).round(1))), "\\n", ts.rm_tukey(by_state, ts.STATES).to_string(index=False))
print("\\nMeans by area (rows) and state\\n", pd.DataFrame(strength.mean(0), index=["MD", "AC", "VP"], columns=ts.STATES).round(1).to_string())
print("\\nBy animal, mean over areas\\n", pd.DataFrame(by_state, columns=ts.STATES).groupby(fig4_animals).mean().round(1).to_string())
print("Sessions with DMN highest:", (by_state.argmax(1) == 1).sum(), "of 15")
''','claim:fig7f-coupling-strength')
md("""**Result: reproduced.** State has an effect (p = 0.0002) and interacts with area (p = 0.006). The mean strength is 98.5 in the DMN state, 68.7 in exploration and 57.6 in sleep; DMN differs from sleep (p = 6e-05) and from
exploration (p = 0.015), the levels the figure marks. The p-value of the interaction assumes sphericity, taken as an assumption because the paper names no correction; with the Greenhouse-Geisser correction it is 0.055 and the claim would be partially reproduced.""")
claim('fig7f-coupling-area')
code('''
by_area = strength.mean(2)
print("Area effect:", anova.loc["area"].to_dict(), "\\nMean over states:", dict(zip(["MD", "AC", "VP"], by_area.mean(0).round(1))))
print(ts.rm_tukey(by_area, ["MD", "AC", "VP"]).to_string(index=False))
print("By animal\\n", pd.DataFrame(by_area, columns=["MD", "AC", "VP"]).groupby(fig4_animals).mean().round(1).to_string())
''','claim:fig7f-coupling-area')
md("**Result: reproduced.** Area has an effect (p = 0.003; 0.009 with the Greenhouse-Geisser correction), and the means are in the order MD (101.3), AC (70.7), VP (52.8). AC and VP do not differ from each other (p = 0.22). In animal 2172 the order is reversed, with MD the weakest.")
claim('fig7g-preferred-angle-wake')
code('''
def medians(j):
    a = angle[:, :, j]
    print(ts.STATES[j], "circular medians", {n: round(ts.circ_median(a[:, i]), 3) for i, n in enumerate(["MD", "AC", "VP"])},
          "; circular means", {n: round(float(ts.circ_mean(a[:, i])), 3) for i, n in enumerate(["MD", "AC", "VP"])})
    print("   Circular Median test, three areas p = %.3g; MD-AC %.3g, AC-VP %.3g, VP-MD %.3g" % (
        ts.circ_cmtest(*a.T), ts.circ_cmtest(a[:, 0], a[:, 1]), ts.circ_cmtest(a[:, 1], a[:, 2]), ts.circ_cmtest(a[:, 2], a[:, 0])))
    print("   circular means by animal:", {k: {n: round(float(ts.circ_mean(a[fig4_animals == k, i])), 2) for i, n in enumerate(["VP", "MD", "AC"]) for i in [[2, 0, 1][i]]} for k in COLOURS})
medians(1)
medians(2)
''','claim:fig7g-preferred-angle-wake')
md("**Result: reproduced.** In both states the circular medians run VP (-1.45 and -1.36), MD (-1.08 and -1.05), AC (-0.61 and -0.73), and so do the circular means. Every pair the figure marks differs at p < 0.01, and the unmarked pair, VP and MD in the DMN state, has p = 0.0106. By animal, the full order holds in 1795 in both states; in 2172 MD is close to or ahead of VP.")
claim('fig7g-preferred-angle-sleep-no-difference')
code('''
medians(0)
''','claim:fig7g-preferred-angle-sleep-no-difference')
md("**Result: reproduced.** No test reaches 0.01 (three areas p = 0.063; pairs 0.27, 0.0106 and 0.068). At 0.05 AC and VP would differ. The circular medians are -1.63 (VP), -1.10 (MD) and -0.93 (AC), the same order as in the wakeful states.")
claim('discussion-coupling-strength-sleep-similar')
code('''
for j, s in enumerate(ts.STATES):
    y = strength[:, :, j]
    r = ts.rm_anova(np.stack([y, y], 2)).loc["area"]              # the same column twice leaves the one-way test
    print(f"{s}: means MD, AC, VP {y.mean(0).round(1)}; one-way repeated-measures ANOVA F = {r.F:.2f}, p = {r.p:.4f} (Greenhouse-Geisser {r['p (GG)']:.4f})")
    print(ts.rm_tukey(y, ["MD", "AC", "VP"]).to_string(index=False))
''','claim:discussion-coupling-strength-sleep-similar')
md("**Result: not reproduced.** Coupling strength differs between areas in sleep too (75.2, 51.9 and 45.8 for MD, AC and VP, p = 0.0016), with MD above AC and VP. It also differs in the DMN state (p = 0.005) and in exploration (p = 0.007), as claimed. The differences are smaller in sleep in absolute terms (MD minus VP 29, against 74 and 42). The paper reports no test within a state; the test is the one the criterion assumes.")
md("## Blocked claims: what the deposit does hold\n\nNeither claim can be tested. The cells print the related values.")
claim('fig4f-gc-dmn-over-v1')
code('''
c1 = pd.Series(ts.mat("Fig4F")["c1"].ravel(), index=ts.C1_README)
v1 = c1.index.str.contains("V1")
print("DMN sites:", c1[~v1].round(4).to_dict(), "mean", round(c1[~v1].mean(), 4), "\\nwith V1: ", c1[v1].round(4).to_dict(), "mean", round(c1[v1].mean(), 4))
print(f"Rank-sum test on the 6 and 6 session averages (not the paper's test): p = {stats.mannwhitneyu(c1[~v1], c1[v1]).pvalue:.3f}")
''','claim:fig4f-gc-dmn-over-v1')
md("**Result: blocked, data missing.** The deposit has only the average over sessions for each direction with V1, and both forms of the Wilcoxon test need the values per session. The averages go the paper's way (0.022 among the DMN sites, 0.006 with V1).")
claim('discussion-gc-vp-ac-bidirectional')
code('''
print("Gamma causality per session: VP>AC", gamma_gc[:, 5].round(4), "\\n                             AC>VP", gamma_gc[:, 3].round(4))
''','claim:discussion-gc-vp-ac-bidirectional')
md("**Result: blocked, data missing.** The deposit has causality values and no F tests, and the LFP, model orders and sample counts needed to compute them are not in it. The values are above zero in both directions in every session, as causality values always are, which says nothing about significance.")
out=yaml.safe_load(open('attempts/zhao-2024-01.yaml'))['outcomes'] if len(sys.argv)>1 else []
tab='\n'.join(f"| {o['claim']} | {o['outcome'].replace('_',' ')}{': data missing' if o['outcome']=='blocked' else ''}{' (assumption)' if o.get('assumed') else ''} |" for o in out)
md(f"""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
{tab}

**How the analysis differs from the paper's.** It starts from the paper's per-session values. Tracking, the HMM fit, spectra, Granger causality and coupling are taken as deposited. Post hoc tests are Tukey's, as the paper names none.
Outcomes marked "assumption" rest on a choice the paper leaves open: how dwell time is computed, how the active states enter the delta test, whether the coupling ANOVA is corrected for sphericity, and how coupling strength is compared within a state.

**What was found about the dataset.**

- It holds figure values, not recordings.
- The README's Granger directions for Fig4F and Fig4G are the reverse of each other.
- `CouplStrengthSD` holds standard errors.
- The example session's state 3 overlap in Fig3E counts unclassified time as a match.
- Behaviour codes, units and session identifiers are not given, and the README swaps the dimensions of the Fig2A2B and Fig3F cells.
- The example session of Fig6D gives a share of high-delta epochs in sleep (89.5%) that is not among the five of Fig6F.
- The first bin of each spectrum is minus infinity.

**What was found about the paper.** The printed dwell times do not follow from the deposited transition matrices. High gamma in V1, marked n.s., has p = 0.0092 by the paper's paired test. Coupling strength differs between areas in sleep, where the Discussion calls it similar. The printed bimodality coefficient is that of all epochs, not of sleep epochs as the legend says. The ANOVA of Fig. 3f gives 4.8e-12, not 1.9e-13, and V1 gamma 0.214, not 0.1967.
""")
nb=nf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(C): c['id']=f'c{i:03d}'
nf.write(nb,'entries/zhao-2024/reproduce_zhao_2024.ipynb')
E
uv pip install -q -p $TMPDIR/v nbformat nbconvert ipykernel pyyaml
$TMPDIR/v/bin/python $TMPDIR/build.py && mkdir -p $TMPDIR/ex && cd entries/zhao-2024 && $TMPDIR/v/bin/python -m jupyter nbconvert --to notebook --execute --output-dir $TMPDIR/ex reproduce_zhao_2024.ipynb 2>&1 | tail -25; cd ../..
cat > $TMPDIR/show.py <<'E'
import nbformat,sys,base64
n=nbformat.read(sys.argv[1],4);k=0
for c in n.cells:
    if c.cell_type=='code':
        print('###',c.metadata.get('tags'))
        for o in c.outputs:
            if 'text' in o: print(o.text)
            elif 'data' in o and 'image/png' in o.data: open(f'{sys.argv[2]}/f{k}.png','wb').write(base64.b64decode(o.data['image/png']));k+=1
E
$TMPDIR/v/bin/python $TMPDIR/show.py $TMPDIR/ex/reproduce_zhao_2024.ipynb $TMPDIR > $TMPDIR/out.txt; wc $TMPDIR/out.txt; head -c 27000 $TMPDIR/out.txt
```

```
[NbConvertApp] Converting notebook reproduce_zhao_2024.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 212822 bytes to /tmp/claude-1001/ex/reproduce_zhao_2024.ipynb
  603  4452 35511 /tmp/claude-1001/out.txt
### None
### ['sanity']
29 files; digests equal to Dryad's list: True ; files listed but not read: []
         file         variable      shape  cell  values  not finite        min        max
    Fig1B.mat              nk1 (2400, 12) False   28800           0     0.0000     1.0000
    Fig1B.mat              nk2 (2400, 12) False   28800           0     0.0000     1.0000
    Fig1B.mat              ns1 (2400, 12) False   28800           0     0.0000     1.0000
    Fig1B.mat              ns2 (2400, 12) False   28800           0     0.0000     1.0000
    Fig1C.mat            NK_af    (1, 12) False      12           0     0.9635     1.0000
    Fig1C.mat            NK_bf    (1, 12) False      12           0     0.9298     1.0000
    Fig1C.mat            NS_af    (1, 12) False      12           0     0.9651     1.0000
    Fig1C.mat            NS_bf    (1, 12) False      12           0     0.9259     1.0000
Fig1D1E1G.mat           ACL10m  (1200, 1) False    1200           0     0.0092     6.1717
Fig1D1E1G.mat            ACL3h (21600, 1) False   21600           0     0.0000     7.0782
Fig1D1E1G.mat           DLC10m  (1200, 1) False    1200           0     0.0000   303.9725
Fig1D1E1G.mat            DLC3h (21600, 1) False   21600           0     0.0000   815.8838
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 8600 $TMPDIR/out.txt; ls $TMPDIR/*.png; curl -sL https://raw.githubusercontent.com/lcbarnett/MVGC1/master/gc/autocov_to_pwcgc.m | head -45; curl -s https://api.github.com/repos/lcbarnett/MVGC1/commits/master | grep -m1 sha
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
nb='reproduce_zhao_2024.ipynb'
UP='Starts from the per-session values deposited for the figure ({}). The steps from the recordings to these values are the authors\' and could not be repeated, as the recordings are not in the dataset, so the open readings of those steps in the claims file were not run.'
TK='The paper names no post hoc test; Tukey\'s test is used, the standard choice the criterion gives.'
PAIR='The t tests are paired by session. The paper does not say so for this figure, but its printed P values for VP, AC and MD in Fig. 4b and 4c come back only with the paired form. The two-sample form is shown.'
O=[]
def o(c,out,notes,dev,tag=True,**k):
    d={'claim':c,'outcome':out}
    if out=='blocked': d['blocked_by']='data_missing'
    d|={'notebook':nb,'output':'claim:'+c}|k|{'notes':notes,'deviations':dev}
    O.append(d)
R,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
o('fig1bc-relabelling-likelihood',R,'Mean likelihood rises from 0.9737 to 0.9899 (nose) and 0.9769 to 0.9902 (neck). Signed-rank p = 3.7e-10 and 1.1e-40 over 28,800 frames, 0.0093 and 0.0024 over 12 segments, as printed. The deposited segment values are the means of the deposited frames.',['Starts from the deposited likelihoods; the tracking itself could not be repeated, as the video is not in the dataset.'])
o('tables12-example-hmm',R,'The first session of animal 1795 matches all nine expected values, and its matrices round to every entry of Tables 1 and 2. The next best sessions match six. Not run in the notebook, an HMM fitted to the 3 h movement extract while preparing agreed with the states of Fig. 1g in 65 to 69% of steps; the medians of the whole session, which set the thresholds, are not in the dataset.',[UP.format('Fig2A2B')],measured=[.983,.872,.117,.899,.983,.213,.780,.591,.286])
o('fig2a-same-state-highest',R,'The mean 1 to 1 probability is 0.985, the largest of all; 2 to 2 is 0.851 and 3 to 3 is 0.906. The same state is the most probable next one in all 15 sessions for each state. Under both groupings of the ANOVA every same-state probability differs from the two others at p < 0.05.',[UP.format('Fig2A2B'),'The paper does not give the ANOVA\'s groups; both readings of the criterion were run and agree. '+TK],measured=.985)
o('fig2a-states23-less-persistent',R,'Same-state means are 0.985, 0.851 and 0.906 for states 1 to 3. ANOVA p = 1.4e-14; states 2 and 3 are below state 1 with p < 1e-7. The order holds in each animal.',[UP.format('Fig2A2B'),TK])
o('fig2-dwell-times',N,'From the transition matrices at the deposit\'s 5 s step the means are 361, 37 and 57 s (SEM 28, 3 and 4). The order holds and none is within the printed spread of 398, 47 and 72 s. The printed means would need steps of 5.5, 6.4 and 6.3 s; with a 6 s step two of the three would be within the spread. The mean length of the Viterbi runs, the other reading, can be computed for one session only (Fig. 3a) and gives 363, 77 and 89 s there, against 360, 52 and 56 s from its matrix, so it could still be the paper\'s method. Question for the paper\'s authors, was the dwell time taken from the transition matrix or from the state sequence, and with which time step? The passages are "yielding a mean dwell time for state 1 of 398" (Results, Fig. 2) and the Methods, Hidden Markov model, which give no step.',
 [UP.format('Fig2A2B'),'Assumed that dwell time is step/(1 - same-state probability), because the sentence that gives it says the 1 to 1 probability of 0.98 yields it. The state sequences for the other reading are deposited for one session only.','The time step is read from the data. Every epoch edge in Fig3A and Fig1D1E1G falls on a multiple of 10 frames, 5 s at the 2 fps of the Methods (DeepLabCut tracking). It replaces the readings of 0.5 s and about 7 s of the claims file, which are shown as variants.'],measured=[361.1,36.8,57.3],assumed=True)
o('fig2a-2to3-over-3to2',R,'2 to 3 has a mean of 0.142 and 3 to 2 of 0.069, higher in 14 of 15 sessions. p = 1.2e-05 for the two transitions alone and 3.7e-11 with Tukey\'s test among all nine.',[UP.format('Fig2A2B'),'The ANOVA\'s groups are not given; both readings of the criterion were run and agree.'])
o('fig2b-output-symbols',R,'State 2 emits Hi/Lo with a mean probability of 0.737 (SEM 0.040, printed 0.74 with 0.04). State 1 emits Lo/Lo (0.974). Hi/Hi is the second output of state 2 (0.198) and the first of state 3 (0.555). Lo/Hi is 0.341 in state 3 and at most 0.023 in the others.',[UP.format('Fig2A2B')],measured=.737)
o('fig2b-animal-1777-lohi',R,'The mean Lo/Hi probability in state 3 is 0.625 in 1777, 0.294 in 1795 and 0.169 in 2172. ANOVA p = 5.5e-05, 1777 above each other animal (p = 0.0006 and 4.7e-05); t test against the other animals\' sessions p = 4.5e-05.',[UP.format('Fig2A2B'),'The paper names no test; both readings of the criterion were run and agree.'])
o('fig3bcd-example-overlap',R,'By time, computed from the epochs in Fig3A, 94.9% of state 1 is sleeping posture, 86.3% of state 2 DMN behaviour and 83.8% of state 3 locomotion or exploration. By number of epochs the shares are 64.5, 60.5 and 62.8%. The session is the second of animal 1795, by its time shares.',['The behaviour codes are read as in the README\'s order for Fig5B, which the epoch counts confirm; code 8 is the paper\'s "unclassified".','The HMM states and manual labels are used as deposited.'],measured=[94.9,86.3,83.8])
o('fig3e-overlap-five-sessions',R,'Mean overlaps are 89.3, 84.7 and 86.7%, ANOVA p = 0.5431, the printed value. Four of the 15 values are below 80%. The example session\'s state 3 value (92.7%) counts unclassified time as a match; with the 83.8% of the pie the mean is 84.9% and p = 0.44, the same outcome. The second reading of the denominator can be computed for the example session only (98.2, 78.3 and 94.8%).',[UP.format('Fig3E'),'The labels behind the other four sessions are not in the dataset, so the reading by the behavioural set\'s time was not run on them.'])
o('fig3f-time-in-states',R,'Means are 54.5, 15.0 and 30.4%. The three pairs differ at p < 0.01 (largest 0.0009). The ANOVA gives p = 4.8e-12, where the paper prints 1.9e-13.',[UP.format('Fig3F'),TK],measured=[54.5,15.0,30.4])
o('fig3f-animal-1777-less-sleep',R,'Animal 1777 spends 34.8% of the time in state 1 (62.2 and 61.2% in 1795 and 2172) and 42.2% in state 3 (26.9 and 25.4%). One of its four sessions has less exploration than the others (20.5%).',[UP.format('Fig3F')])
o('fig4a-vp-example-spectrum',R,'The example spectrum is a session of 2172; its gamma means equal the fifth session of that animal in Fig4B. Power for DMN, exploration and sleep is 95.5, 94.4 and 87.1 dB in gamma and 84.6, 82.6 and 76.3 dB in high gamma. Averaging power before the logarithm gives the same order. The DMN spectrum has a local maximum at 48 Hz. The number of sessions with this order cannot be given, as no other session has a value for sleep.',[UP.format('Fig4A')])
o('fig4bc-gamma-dmn-sites',R,'DMN minus exploration is 0.94 dB in VP, 0.47 in AC and 0.91 in MD, with paired p = 1.5e-06, 0.0011 and 1.6e-05, the printed values. Two-sample tests give p = 0.17, 0.49 and 0.34. The mean is above zero in every animal and area.',[UP.format('Fig4B'),PAIR])
o('fig4bc-gamma-v1-no-change',R,'The mean difference is -0.24 dB over nine sessions, paired p = 0.214 (printed 0.1967), two-sample p = 0.78. The threshold of 0.05 gives the same. The animals go in opposite directions (-0.60 dB in 2172, 0.21 in 1777).',[UP.format('Fig4B')])
o('fig4de-high-gamma-vp-md',R,'DMN minus exploration is 2.30 dB in VP (paired p = 2.7e-06) and 0.78 dB in MD (p = 0.0049). Two-sample p = 8.3e-05 and 0.19. The MD difference is 1.81 dB in 2172 and 0.12 in 1795.',[UP.format('Fig4D'),PAIR+' The legend gives these panels the same analysis ("same as (b, c)").'])
o('fig4de-high-gamma-ac-v1-no-change',P,'AC does not differ (0.17 dB, paired p = 0.42). V1 differs by 0.35 dB, higher in 8 of 9 sessions, paired p = 0.0092, under the threshold of 0.01 the figure uses. The two-sample form gives p = 0.87 and 0.72. At 0.05 the result is the same.',[UP.format('Fig4D')])
o('fig4f-gc-dmn-over-v1',B,'The Wilcoxon test needs the values of the nine sessions, and for the six directions with V1 the dataset holds only their averages over sessions. The averages go the paper\'s way, 0.022 among VP, MD and AC and 0.006 with V1 (range 0.0064 to 0.0425 and 0.0010 to 0.0144). A rank-sum test on those 6 and 6 averages, which is neither reading of the criterion, gives p = 0.015. The LFP to compute the values again is not in the dataset, and the paper names no other archive.',[])
LAB='Directions are those the README gives for Fig4G, which agree with the paper\'s text. The README\'s labels for Fig4F would reverse them.'
o('fig4g-gamma-gc-directions',R,'Kruskal-Wallis p = 1.7e-06, the printed value. MD to VP (0.092), VP to AC (0.038) and MD to AC (0.033) have the highest means, and each differs from AC to MD and AC to VP (p = 0.0006 to 0.0085). The MD to VP mean comes from animal 1795 (0.197, against 0.031 in 2172 and 0.010 in 1777). With the direction labels of Fig4F the claim would not hold.',[UP.format('Fig4G'),LAB,'The post hoc comparison of mean ranks is Matlab\'s multcompare with its Tukey-Kramer default, as the criterion gives.','The variant that conditions on V1 cannot be computed.'])
o('fig4g-high-gamma-gc-no-difference',R,'Kruskal-Wallis p = 0.4722, the printed value; the smallest pairwise p is 0.59. Means are MD to AC 0.0158, MD to VP 0.0405, AC to MD 0.0199, AC to VP 0.0138, VP to MD 0.0076 and VP to AC 0.0083.',[UP.format('Fig4G')])
o('discussion-gc-vp-ac-bidirectional',B,'The claim rests on F tests per session. The dataset holds causality values only, without F tests, model orders or sample counts, and the LFP is not in it or, by the paper, anywhere else.',[])
o('discussion-gc-md-vp-asymmetry',R,'The mean over sessions is 0.092 for MD to VP and 0.018 for VP to MD. The order holds in 8 of 15 sessions, all 6 of animal 1795, 2 of 5 of 2172 and none of 4 of 1777. The pair does not differ in the post hoc comparison (p = 0.13). The outcome is the criterion\'s, which asks for the means only; the effect comes from one animal, and with the labels of Fig4F it would be reversed.',[UP.format('Fig4G'),LAB,'Sessions are assigned to animals by row, in the order of Fig4B, as the file does not say.'])
o('fig4h-gc-dmn-over-exploration',R,'Means are 0.0334 in the DMN state and 0.0212 in exploration for gamma, 0.0176 and 0.0129 for high gamma. Paired over the 90 values p = 0.0034 and 0.0020, as printed. On session means p = 0.0021 and 0.0059. Two-sample tests on the 90 values give p = 0.037 and 0.15.',[UP.format('Fig4H'),'The t test is paired by session and direction. The paper does not say so, but both printed P values come back only with this form.'])
o('fig5ab-vp-example-behaviours',R,'The epoch counts are those of Fig. 5b. Sleeping posture has a mean of 292. Quiet awake 410, eating and drinking 442, grooming 399 and nest box 396 exceed locomotion (334) and exploring (362).',['Uses the gamma amplitude of each epoch as deposited (Fig5A5B); the amplitude readings of the criterion need the LFP.'])
AMP='Uses the mean amplitudes as deposited (Fig5C). In the example session they are means over epochs, and locomotion and exploration epochs weigh equally. The other readings of the criterion need the LFP or the epochs of the other sessions.'
o('fig5c-gamma-quiet-eating-nest',R,'Mean differences from active behaviour are 46 for quiet wakefulness (p = 0.0010), 124 for eating and drinking (p = 0.00015) and 133 for nest box (p = 0.013), positive in all five sessions. The P values are the printed ones.',[AMP])
o('fig5c-gamma-grooming-no-change',R,'The mean difference is -12, paired p = 0.577, the printed value. Differences run from -62 to 54.',[AMP])
o('fig6bc-delta-sleep',R,'With DMN and exploration values pooled and paired by session, sleep is higher at p = 9e-08 (V1), 1e-11 (MD), 5e-15 (AC) and 1.8e-05 (VP). AC has the largest differences, 6.6 dB from DMN and 6.8 from exploration; the other areas have 0.9 to 3.5. Tested state by state and paired, VP against DMN gives p = 0.054 (0.91 dB, higher in 10 of 15 sessions) and the claim would be partially reproduced, as it would with two-sample tests (pooled p = 0.12 in MD and 0.39 in VP). With one active value per session, the mean of both states, the largest paired p is 0.0008. Question for the paper\'s authors, which test and which values give the P < 0.01 of Fig. 6b?',
 [UP.format('Fig6B'),'Assumed that the DMN and exploration values are pooled as separate points and paired with their session\'s sleep value. Fig. 6b draws the points so, the paper\'s other tests of this kind are paired, and this is the only reading of the four that gives the P < 0.01 the figure prints in every area. It uses each sleep value twice.','Spectra from longer windows, a variant in the criterion, need the LFP.'],assumed=True)
o('fig6de-delta-bimodal',R,'Over all 104 epochs the coefficient is 0.858, and 0.834 with the small-sample correction, the printed 0.83. Over the 29 sleeping-posture epochs it is 0.796 and 0.673. The first reading is given as measured; three of the four are within tolerance and all are above 5/9. Of the 29 sleep epochs, 12 are below 1200 and 17 above 1400.',['The Results and the legend disagree on the epochs tested; both readings were run, with and without the small-sample correction.','Uses the delta amplitude of each epoch as deposited (Fig6D), named as AC in the README.'],measured=.796)
o('fig6f-high-delta-in-sleep-posture',R,'The five deposited shares are 81.8, 94.4, 92.9, 90.9 and 50%, mean 82.0%. The example session computed from Fig6D gives 89.5% (17 of 19 epochs), which is not among the five.',['Uses the shares as deposited (Fig6F). The share over the pooled epochs cannot be computed, as only one session\'s epochs are in the dataset.'])
CF='Uses the coupling vectors as deposited (Fig7CE). The readings on how gamma is accumulated and filtered need the LFP.'
o('fig7ab-md-example-cycle',R,'The circular mean of the MD angle is -1.17 rad in the DMN state, -1.18 in exploration and -1.40 in sleep, all between -pi and 0 and within pi/4 of -pi/4. In the raw segment the gamma envelope averages 2373 where delta is negative and 436 where it is positive, 2147 while it rises and 655 while it falls. The centroid of the polar example is at -1.10 rad (-0.35 pi).',[CF,'The three readings of the behavioural state were run and agree.'])
o('fig7f-coupling-area',R,'Main effect of area p = 0.0031 (0.0088 with the Greenhouse-Geisser correction). Means over states are 101.3 (MD), 70.7 (AC) and 52.8 (VP). AC and VP do not differ (p = 0.22). In animal 2172 the order is reversed (10, 26 and 47).',[CF])
o('fig7f-coupling-strength',R,'State p = 0.0002, area by state p = 0.0062. Means over areas are 98.5 (DMN), 68.7 (exploration) and 57.6 (sleep); DMN differs from sleep (p = 6e-05) and exploration (p = 0.015), the levels the figure marks. DMN is highest in 13 of 15 sessions. With the Greenhouse-Geisser correction the interaction has p = 0.055 and the claim would be partially reproduced. In animal 1777 sleep (121) is above exploration (79). Question for the paper\'s authors, was the ANOVA corrected for sphericity?',
 [CF,'Assumed that the ANOVA\'s P values are uncorrected for sphericity, as the paper names no correction and calls the interaction significant.',TK+' It is applied to paired differences, as Matlab does for a repeated-measures model.'],assumed=True)
CM='The Circular Median test is a port of circ_cmtest.m of CircStat, the toolbox the Methods name, at commit 302acc161d33bdb5c432243b946b178d88c361b8.'
o('fig7g-preferred-angle-wake',R,'Circular medians for VP, MD and AC are -1.45, -1.08 and -0.61 rad in the DMN state and -1.36, -1.05 and -0.73 in exploration; the circular means have the same order. MD-AC and AC-VP differ in the DMN state (p = 2e-06 and 6e-05) and all three pairs in exploration (at most 0.001). The unmarked pair, VP and MD in the DMN state, has p = 0.0106. Within animals the full order holds in 1795 in both states and in 1777 in exploration; in 2172 MD is ahead of VP.',[CF,CM])
o('fig7g-preferred-angle-sleep-no-difference',R,'The test over three areas gives p = 0.063 and the pairs 0.27 (MD-AC), 0.0106 (AC-VP) and 0.068 (VP-MD), none under 0.01. At 0.05 AC and VP would differ. Circular medians are -1.63 (VP), -1.10 (MD) and -0.93 (AC).',[CF,CM])
o('discussion-coupling-strength-sleep-similar',N,'In sleep the areas differ (MD 75.2, AC 51.9, VP 45.8, p = 0.0016), with MD above AC (p = 0.028) and VP (p = 0.0067). They also differ in the DMN state (p = 0.0051) and in exploration (p = 0.0066). MD minus VP is 29 in sleep, 74 in the DMN state and 42 in exploration, so the areas are closer in sleep in absolute terms. Question for the paper\'s authors, on what comparison does the Discussion\'s "similar across brain sites" rest for coupling strength?',
 [CF,'Assumed, with the criterion, that similarity within a state is judged by a one-way repeated-measures ANOVA over areas, because the paper reports no test within a state.'],assumed=True)
for d in O:
    if not d['deviations']: del d['deviations']
def f(kind,st,tag=None,sev=None,about=None):
    d={'kind':kind}
    if about: d['about']=about
    if sev: d['severity']=sev
    if tag: d|={'notebook':nb,'output':tag}
    d['statement']=st; F.append(d)
F=[]
f('data_missing','The dataset holds the values plotted in the figures and not the recordings. There is no LFP beyond 0.38 s of one channel, no accelerometer or tracking data beyond a 3 h extract of the two movement signals, and state sequences for one session and 10 minutes of another. The HMM, spectra, Granger causality and coupling cannot be computed again. Two claims are blocked, on Granger causality with V1 per session and on the F tests, and the others could be tested only from the authors\' per-session values.','finding-no-recordings','major')
f('metadata_error','The README gives opposite directions for the Granger causality in Fig4F and Fig4G. The averages in Fig4F equal the means of the last nine rows of Fig4G only when every direction is reversed; the value 0.0425 is AC>VP in one and VP>AC in the other. One of the two lists must be wrong, and the files do not say which. The paper\'s text agrees with Fig4G. The order of Fig4F\'s values is that of an MVGC matrix read by columns, whose columns are the sources (autocov_to_pwcgc.m), while the README names the rows as sources, so Fig4F is the likelier error. The claims file notes that the arrows of the printed Fig. 4f also point against the text.','finding-gc-direction-labels','critical')
f('metadata_error','CouplStrengthSD in Fig7FG is described as a standard deviation, as are the error bars of Fig. 7f in the paper. It holds standard errors of the mean over the 15 sessions, computed from the vectors in Fig7CE; the standard deviations are 3.9 times larger (93.8 and not 24.2 for MD in the DMN state).','finding-sd-is-sem','major')
f('other','In Fig3E the example session\'s overlap for state 3 (92.69%) counts unclassified time as a match. The pie data for the same session give 83.81% for locomotion and exploration and 8.88% unclassified. Its state 2 value does not include unclassified time. Whether the other four sessions were treated the same way cannot be told.','finding-overlap-unclassified','minor','data')
f('metadata_insufficient','The behaviour codes in Fig3A, Fig5A5B and Fig6D are not described. Codes 1 to 7 follow the README\'s order for mean_Gamma, which the epoch counts confirm, code 8 matches the "unclassified" share of the pie, and code 0 (240 frames of Fig3A) falls under "other". No file or README entry gives a unit for the gamma and delta amplitudes, which the README calls power and the figures plot in microvolts.','finding-behaviour-codes','minor')
f('metadata_error','The README gives the dimensions of the cell arrays in Fig2A2B and Fig3F as state or symbol first and animal second. They are the other way round, as the 4, 6 and 5 values per row show.','finding-readme-dimensions','minor')
f('identifier_missing','Sessions have no identifiers. Granger causality (Fig4G, Fig4H) and coupling (Fig7CE) are given for 15 sessions without saying which animal each is from, the five scored sessions (Fig3E, Fig5C, Fig6F) without animal or link to the 15, and the example sessions without naming them. The order 1795, 2172, 1777 of Fig4B fits the Granger rows, where the last nine are the sessions with V1.','finding-gc-direction-labels','minor')
f('other','The example session in Fig6D gives 17 of 19 high-delta epochs in sleeping posture (89.5%) with the paper\'s threshold, a value that is not among the five shares in Fig6F (81.8, 94.4, 92.9, 90.9 and 50%).','finding-high-delta-example','minor','data')
f('other','The first bin (0.39 Hz) of every spectrum in Fig4A and Fig6A is minus infinity.','finding-psd-first-bin','minor','data')
f('methods_unavailable','How were the dwell times of Fig. 2 computed? The Methods give no time step for the HMM; the deposited epochs show 5 s. At 5 s the deposited transition matrices give mean dwell times of 361, 37 and 57 s, not the printed 398, 47 and 72 s, and no single step gives all three. The length of the runs in the Viterbi sequence is another reading, which the one deposited sequence cannot settle.')
f('methods_unavailable','Which test gives the P < 0.01 of Fig. 6b, and on which values? Only a paired test that pools DMN and exploration values, using each sleep value twice, gives it in every area. In VP sleep and the DMN state alone do not differ at 0.05 (p = 0.054).')
f('methods_unavailable','Were the P values of the two-way repeated-measures ANOVA of Fig. 7f corrected for sphericity? The interaction has p = 0.006 without and 0.055 with the Greenhouse-Geisser correction.')
f('paper_inconsistency','The Results and Fig. 4d give high gamma in V1 as not significantly different between the DMN state and exploration. The paired t test that returns the paper\'s other P values gives p = 0.0092 on the deposited values, higher in the DMN state in 8 of 9 sessions.')
f('paper_inconsistency','The Discussion says coupling strength is similar across brain sites in sleeping posture. The deposited values differ between areas in sleep (p = 0.0016). On what comparison does the statement rest? The Results report no test within a state.')
f('paper_inconsistency','The legend of Fig. 6 and the Methods give the bimodality coefficient of 0.83 for sleeping-posture epochs. The deposited epochs give 0.83 for all epochs of the session (0.834 with the small-sample correction) and 0.80 or 0.67 for the sleeping-posture epochs.')
f('paper_inconsistency','Two printed P values do not come back from the deposited values. The ANOVA of Fig. 3f gives 4.8e-12 (printed 1.9e-13), and the V1 gamma test of Fig. 4c gives 0.214 (printed 0.1967). Neither changes a conclusion.')
rec={'schema_version':3,'id':'zhao-2024-01','datasets':[{'archive':'dryad','id':'sxksn039m','version':'281305','doi':'10.5061/dryad.sxksn039m','relation':'primary'}],
'paper':'doi:10.1038/s42003-024-06531-9','date':__import__('datetime').date(2026,12,22),'entry':'zhao-2024',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51025967693'}},
'outcomes':O,'findings':F}
yaml.safe_dump(rec,open('attempts/zhao-2024-01.yaml','w'),sort_keys=False,width=100,allow_unicode=True)
ids=[c['id'] for c in yaml.safe_load(open('claims/zhao-2024.yaml'))['claims']]
print(set(ids)^{d['claim'] for d in O},len(O)); from collections import Counter; print(Counter(d['outcome'] for d in O))
yaml.safe_dump({'schema_version':1,'name':'zhao-2024','type':'reproduction','title':'Default mode network states in the tree shrew (Zhao et al. 2024)',
'description':"Tests the findings of Zhao et al. (2024) on Dryad sxksn039m, which holds the values behind each figure and not the recordings. The paper's statistics are run again on its per-session values for the HMM of behavioural state, gamma and delta power, Granger causality and delta-gamma coupling in ventral pallidum, mediodorsal thalamus, anterior cingulate and visual cortex.",
'license':'Apache-2.0','notebooks':[{'path':nb,'title':'Reproducing Zhao et al. (2024) from Dryad sxksn039m','runtime_minutes':1}],'helpers':['treeshrew.py'],
'related':[{'id':'dryad:sxksn039m/281305','relation':'uses_data'},{'id':'doi:10.1038/s42003-024-06531-9','relation':'reproduces'}]},open('entries/zhao-2024/entry.yaml','w'),sort_keys=False,width=100)
open('entries/zhao-2024/requirements.in','w').write('matplotlib\nnumpy\npandas\nscipy\n')
tab='\n'.join(f"| {d['claim']} | {d['outcome'].replace('_',' ').capitalize()}{', data missing' if d['outcome']=='blocked' else ''}{', on an assumption' if d.get('assumed') else ''} |" for d in O)
open('entries/zhao-2024/README.md','w').write(f"""# Zhao et al. (2024) from Dryad sxksn039m

Tests the findings of [Zhao et al. (2024)](https://doi.org/10.1038/s42003-024-06531-9) on
[doi:10.5061/dryad.sxksn039m](https://doi.org/10.5061/dryad.sxksn039m) (version id 281305). The dataset holds the values
behind each figure and not the recordings, so the entry runs the paper's statistics again on the paper's per-session
values. It does not check how those values were made from the LFP, accelerometer and video.

| Claim | Outcome |
|---|---|
{tab}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the files: digests against Dryad's list; the same quantity in different files (Fig1B and 1C, Fig2A2B
and 3F, Fig3A and 3B to 3F, Fig4B to 4H, Fig5A5B and 5C, Fig6B to 6E, Fig7CE and 7FG); duplicate sessions; and the time
step of the HMM, which the epoch edges show to be 5 s. The problems found, with the reasons for each outcome, are in
[`attempts/zhao-2024-01.yaml`](../../attempts/zhao-2024-01.yaml).

- `{nb}`: the analysis. It takes under a minute.
- `treeshrew.py`: loading the files, and the tests (Kruskal-Wallis comparisons, repeated-measures ANOVA, bimodality
  coefficient, Circular Median test).
""")
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('np.set_printoptions(precision=4, suppress=True, linewidth=160)','np.set_printoptions(precision=4, suppress=True, linewidth=160, legacy="1.25")')
r('(SEM 0.036)','(SEM 0.040)')
r('By animal, the full order holds in 1795 in both states; in 2172 MD is close to or ahead of VP.','By animal, on circular means, the full order holds in 1795 in both states and in 1777 in exploration; in 2172 MD is ahead of VP in both.')
r('at session", match.argmin(), "of animal"','at row", match.argmin(), "(from 0), animal"')
r('"\\nBest session:", best, "animal"','"\\nBest session: row", best, "(from 0), animal"')
r('which is how the MVGC toolbox stores causality,','which is how the MVGC toolbox stores causality (autocov_to_pwcgc.m, github.com/lcbarnett/MVGC1, commit aefaa4a),')
r('print(f"Session {row} is the example.','print(f"Row {row} (from 0) is the example.')
r('i = match.argmin()\nprint("Reading (b)','i = match.argmin()          # the row of the Fig3A session, from the data check\nprint("Reading (b)')
r('grooming = {}\n','')
r('in range(3)]) for i in range(3)], ts.mat("Fig7FG")["PrefAngle"])','in range(3)] for i in range(3)], ts.mat("Fig7FG")["PrefAngle"])') if 'in range(3)]) for i in range(3)], ts' in s else None
r('{n: round(float(ts.circ_mean(a[fig4_animals == k, i])), 2) for i, n in enumerate(["VP", "MD", "AC"]) for i in [[2, 0, 1][i]]}','{n: round(float(ts.circ_mean(a[fig4_animals == k, i])), 2) for i, n in ((2, "VP"), (0, "MD"), (1, "AC"))}')
r("md(f\"\"\"\n# Reproducing","md(f\"\"\"\n# Reproducing")
r('**Paper.** Zhao Y, Kirschenhofer T, Harvey M, Rainer G (2024).','**Paper.** Zhao et al. (2024).')
r(".replace('Zhao Y, Kirschenhofer T, Harvey M, Rainer G (2024)','Zhao et al. (2024)')",'')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/rec.py && $TMPDIR/v/bin/python $TMPDIR/build.py x && python tools/entry.py lock entries/zhao-2024 2>&1 | tail -3 && python tools/entry.py all entries/zhao-2024 2>&1 | tail; git status --short | head; grep -nP "—|\brather\b" attempts/zhao-2024-01.yaml entries/zhao-2024/*.{md,py,ipynb} | head; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 10, in <module>
  File "<stdin>", line 5, in r
AssertionError: ('"\\nBest session:", best, "animal"', 0)
set() 35
Counter({'reproduced': 30, 'not_reproduced': 2, 'blocked': 2, 'partially_reproduced': 1})
wrote zhao-2024/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-zhao-2024 in executed/zhao-2024/.venv/share/jupyter/kernels/registry-zhao-2024
0 error(s)
pass  reproduce_zhao_2024.ipynb  (11 s)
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build.py';s=open(p).read()
L=[('np.set_printoptions(precision=4, suppress=True, linewidth=160)','np.set_printoptions(precision=4, suppress=True, linewidth=160, legacy="1.25")'),
('(SEM 0.036)','(SEM 0.040)'),
('By animal, the full order holds in 1795 in both states; in 2172 MD is close to or ahead of VP.','By animal, on circular means, the full order holds in 1795 in both states and in 1777 in exploration; in 2172 MD is ahead of VP in both.'),
('at session", match.argmin(), "of animal"','at row", match.argmin(), "(from 0), animal"'),
('Best session:", best, "animal"','Best session: row", best, "(from 0), animal"'),
('which is how the MVGC toolbox stores causality,','which is how the MVGC toolbox stores causality (autocov_to_pwcgc.m, github.com/lcbarnett/MVGC1, commit aefaa4a),'),
('print(f"Session {row} is the example.','print(f"Row {row} (from 0) is the example.'),
('i = match.argmin()\n','i = match.argmin()          # the row of the Fig3A session, from the data check\n'),
('grooming = {}\n',''),
('for i, n in enumerate(["VP", "MD", "AC"]) for i in [[2, 0, 1][i]]}','for i, n in ((2, "VP"), (0, "MD"), (1, "AC"))}'),
('Zhao Y, Kirschenhofer T, Harvey M, Rainer G (2024). Mediodorsal','Zhao et al. (2024). Mediodorsal'),
(".replace('Zhao Y, Kirschenhofer T, Harvey M, Rainer G (2024)','Zhao et al. (2024)')",'')]
for a,b in L:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py x && python tools/entry.py all entries/zhao-2024 2>&1 | tail -3 && python tools/entry.py handover entries/zhao-2024
$TMPDIR/v/bin/python $TMPDIR/show.py executed/zhao-2024/reproduce_zhao_2024.ipynb $TMPDIR > $TMPDIR/out2.txt; diff $TMPDIR/out.txt $TMPDIR/out2.txt | grep '^>' | cut -c1-330
grep -nP "—|\brather\b|genuinely|worth noting" attempts/zhao-2024-01.yaml entries/zhao-2024/{README.md,treeshrew.py,entry.yaml,reproduce_zhao_2024.ipynb} | cut -c1-200; git status --short entries attempts claims; ls executed/zhao-2024/handover; date -u
```

```
Installed kernelspec registry-zhao-2024 in executed/zhao-2024/.venv/share/jupyter/kernels/registry-zhao-2024
0 error(s)
pass  reproduce_zhao_2024.ipynb  (10 s)
wrote executed/zhao-2024/handover
> Time shares of Fig3A: [62.5  16.22 21.28] ; same shares in Fig3F at row 5 (from 0), animal 1795 (largest gap 0.0000, next best 2.00)
> Best session: row 4 (from 0), animal 1795 
> Means [0.625, 0.294, 0.169] ; ANOVA p = 5.5e-05
> Row 2 (from 0) is the example. With its state 3 value as in the pie: means [89.33 84.67 84.9 ], p = 0.4366
> Example session, share of the behavioural set's time in its state (reading b): [98.2, 78.3, 94.8]
> gamma: spectrum in dB averaged {'DMN': 95.48, 'Exp': 94.38, 'Sleep': 87.14}; power averaged, then dB {'DMN': 96.07, 'Exp': 94.73, 'Sleep': 87.53}
> high gamma: spectrum in dB averaged {'DMN': 84.56, 'Exp': 82.57, 'Sleep': 76.31}; power averaged, then dB {'DMN': 85.43, 'Exp': 84.3, 'Sleep': 77.73}
> Range plotted: gamma [-0.78, 1.81] dB, high gamma [-0.75, 4.29] dB. Black bars are means.
> mean   {'MD>AC': 0.0331, 'MD>VP': 0.0919, 'AC>MD': 0.009, 'AC>VP': 0.0106, 'VP>MD': 0.0178, 'VP>AC': 0.038} 
> median {'MD>AC': 0.0247, 'MD>VP': 0.0407, 'AC>MD': 0.0044, 'AC>VP': 0.0044, 'VP>MD': 0.0153, 'VP>AC': 0.0275}
> mean   {'MD>AC': 0.0158, 'MD>VP': 0.0405, 'AC>MD': 0.0199, 'AC>VP': 0.0138, 'VP>MD': 0.0076, 'VP>AC': 0.0083} 
> median {'MD>AC': 0.011, 'MD>VP': 0.013, 'AC>MD': 0.0183, 'AC>VP': 0.0059, 'VP>MD': 0.0072, 'VP>AC': 0.0077}
>    difference by direction {'MD>AC': 0.0111, 'MD>VP': 0.0603, 'AC>MD': 0.0036, 'AC>VP': 0.0052, 'VP>MD': 0.0017, 'VP>AC': -0.0087} ; by animal {'1777': 0.0021, '1795': 0.0254, '2172': 0.0044}
>    difference by direction {'MD>AC': 0.003, 'MD>VP': 0.015, 'AC>MD': 0.0072, 'AC>VP': 0.0062, 'VP>MD': -0.0025, 'VP>AC': -0.0006} ; by animal {'1777': 0.0006, '1795': 0.008, '2172': 0.004}
> V1 {'2172': (3.18, 1.79), '1777': (3.81, 5.13)}
> MD {'1795': (2.49, 1.96), '2172': (1.94, 1.5), '1777': (1.64, 3.51)}
[... 10 more lines not kept]
```

**Agent**

The entry `zhao-2024` is written, locked and run from a clean environment, with 0 check errors, and the handover package is built. Of 35 claims, 30 are reproduced, 1 partially reproduced, 2 not reproduced and 2 blocked.

**The deposit holds figure source values, not recordings.** These outcomes show that the authors' per-session values support the paper's statistics. They do not check the tracking, HMM fit, spectra, Granger causality or coupling that produced those values.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1bc-relabelling-likelihood | reproduced | all four printed P values match |
| tables12-example-hmm | reproduced | first session of animal 1795, 9 of 9 values |
| fig2a-same-state-highest | reproduced | 1 to 1 mean 0.985 |
| fig2a-states23-less-persistent | reproduced | P = 1.4e-14 |
| fig2-dwell-times | **not reproduced**, assumption | 361, 37, 57 s; printed 398, 47, 72 s |
| fig2a-2to3-over-3to2 | reproduced | 0.142 against 0.069 |
| fig2b-output-symbols | reproduced | 0.737 |
| fig2b-animal-1777-lohi | reproduced | P = 5.5e-05 |
| fig3bcd-example-overlap | reproduced | 94.9, 86.3, 83.8% |
| fig3e-overlap-five-sessions | reproduced | P = 0.5431, as printed |
| fig3f-time-in-states | reproduced | 54.5, 15.0, 30.4% |
| fig3f-animal-1777-less-sleep | reproduced | 34.8% sleep |
| fig4a-vp-example-spectrum | reproduced | a session of animal 2172 |
| fig4bc-gamma-dmn-sites | reproduced | printed P values match |
| fig4bc-gamma-v1-no-change | reproduced | P = 0.214 |
| fig4de-high-gamma-vp-md | reproduced | P = 2.7e-06 and 0.0049 |
| fig4de-high-gamma-ac-v1-no-change | **partially reproduced** | V1 differs, P = 0.0092 |
| fig4f-gc-dmn-over-v1 | **blocked**, data missing | only session averages deposited |
| fig4g-gamma-gc-directions | reproduced | P = 1.7e-06, as printed |
| fig4g-high-gamma-gc-no-difference | reproduced | P = 0.4722, as printed |
| discussion-gc-vp-ac-bidirectional | **blocked**, data missing | no F tests deposited |
| discussion-gc-md-vp-asymmetry | reproduced, weakly | holds in 8 of 15 sessions, carried by animal 1795 |
| fig4h-gc-dmn-over-exploration | reproduced | P = 0.0034 and 0.0020, as printed |
| fig5ab-vp-example-behaviours | reproduced | epoch counts match |
| fig5c-gamma-quiet-eating-nest | reproduced | printed P values match |
| fig5c-gamma-grooming-no-change | reproduced | P = 0.577, as printed |
| fig6bc-delta-sleep | reproduced, assumption | largest P = 1.8e-05 |
| fig6de-delta-bimodal | reproduced | 0.83 over all epochs |
| fig6f-high-delta-in-sleep-posture | reproduced | mean 82.0% |
| fig7ab-md-example-cycle | reproduced | -1.17 to -1.40 rad |
| fig7f-coupling-area | reproduced | P = 0.003 |
| fig7f-coupling-strength | reproduced, assumption | interaction P = 0.006 |
| fig7g-preferred-angle-wake | reproduced | order VP, MD, AC |
| fig7g-preferred-angle-sleep-no-difference | reproduced | smallest P = 0.0106 |
| discussion-coupling-strength-sleep-similar | **not reproduced**, assumption | areas differ in sleep, P = 0.0016 |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** the README gives opposite Granger directions for Fig4F and Fig4G. The shared values match exactly once one list is reversed. Fig4F is the likelier error, since Fig4G agrees with the paper's text. The Fig. 4g direction claims rest on Fig4G's labels.
- **Major:** no recordings are deposited.
- **Major:** `CouplStrengthSD` holds standard errors, not standard deviations.
- **Minor (six):**
  - unclassified time counted as a match in one Fig3E value
  - undescribed behaviour codes and units
  - swapped array dimensions in the README
  - no session identifiers
  - an example high-delta share that is not among the five in Fig6F
  - an infinite first bin in every spectrum

**Problems in the paper** (beyond the outcomes above)
- The bimodality coefficient of 0.83 comes from all epochs, not the sleep epochs the legend names.
- Two printed P values do not come back (Fig. 3f and V1 gamma). Neither changes a conclusion.

**Assumptions, each with a question for the paper's authors**
1. Dwell time comes from the transition matrix, at the 5 s step that the epoch edges show. Was it taken from the state sequence instead, and with which step?
2. The delta test pools the DMN and exploration values and pairs them by session. Which test gives P < 0.01 in Fig. 6b? VP against the DMN state alone gives P = 0.054.
3. The coupling ANOVA is not corrected for sphericity. Was it? With the correction the interaction is P = 0.055, and the claim would be partially reproduced.
4. Similarity in sleep is judged by a one-way repeated-measures ANOVA, as the criterion assumes. What comparison does the Discussion rest on?

I asked a reader no questions.

## 3. Protocol points

1. **Source-data deposits.** The protocol does not say whether re-running statistics on deposited per-session values counts as "reproduced". I counted it and recorded the limit as a deviation on each claim.
2. **Local paths.** `entry.py check` rejects quoted `/tmp/...` paths, but the Dryad page tells notebooks to read there. I used `Path("/tmp") / "dryad" / ...`, which passes; the check should allow the staged folder.
3. **Readings that cannot be run.** Step 1.6 does not cover a reading the data cannot support. For dwell time I judged the reading that can be run and showed the other on the one available session.
4. **Readings settled by printed P values.** It is unclear whether this counts as an assumption. I treated paired tests as settled where only they return the printed values.
5. **`assumed` and data labels.** The flag covers methods only. The reliance on Fig4G's direction labels is recorded as a deviation.
6. **Contradictory labels.** The severity table does not cover two labels that contradict each other when the wrong one is unknown. I rated it critical, for the verifier to review.
7. **Handover.** It strips only `**Result` cells and the summary, so the explanations beside the finding cells reach the verifier.
8. **Dryad version.** The archive calls this version number 3 but lists only one version publicly. I pinned 281305 and said so in the header.

## 4. Runtime and failures

- The notebook runs in about 10 s, and the whole attempt took about 25 minutes. No random numbers are used.
- While preparing, I re-fitted the HMM on the 3 h movement extract. It agreed with the paper's states in only 65 to 69% of steps. The whole-session medians that set its thresholds are not deposited, so this decided no outcome. It is noted in the record as not run in the notebook.
- Nothing failed in the final run, and nothing is committed.

## End of run

36 turns, 13 minutes, $4.30 at API prices, result: success.
