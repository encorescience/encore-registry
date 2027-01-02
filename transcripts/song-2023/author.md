# song-2023 · author · run 53175904028

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper entries attempts claims tools docs docs/archives
```

```
<persisted-output>
Output too large (96.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fb008ca-8541-4543-8a1e-a9883c6f2e7c/tool-results/bwarzl3wk.txt

Preview (first 2KB):
Fri Jan  1 18:08:40 UTC 2027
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/song-2023.yaml; cat docs/archives/openneuro.md; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/song-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Song et al. (2023), Frontiers in Human Neuroscience,
2	# doi:10.3389/fnhum.2023.1221944, whose data are in OpenNeuro ds004562.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md. The dataset's files were not looked at.
6	#
7	# TEXT READ: the version of record as served by PubMed Central (PMC10562562, JATS flattened to text),
8	# main text with Methods and figure legends. The article cites no supplement. The figures themselves
9	# were not available (no PDF), so nothing here is read off an image. The extracted text has lost the
10	# displayed equations (the erasing-speed formula and the three transformation matrices); the speed is
11	# defined in words in Methods, Task performance, and computed in the code.
12	#
13	# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
14	# 81be0e3ae13344b284fac5c7fc0de5e78a1069d5 (MATLAB, SPM12, CONN, The Decoding Toolbox). It holds the
15	# stimulus script, the behavioural analysis and its tests, the preprocessing, both first-level models,
16	# every decoding design and the group-level SPM models. It does NOT hold the TFCE step, the FDR step,
17	# any ROI extraction or ROI test, or any atlas or region labelling. It also holds the participants'
18	# behavioural result files (.mat); these were not opened.
19	#
20	# DATA THE PAPER USED: 23 right-handed adults scanned, one excluded for an incomplete scan, 22
[... 774 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; wc paper/*; ls entries entries/fouke-2025 attempts claims tools docs docs/archives questions
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cut -c1-1500 docs/archives/openneuro.md | tail -n +45; ls -la paper; ls entries entries/fouke-2025 attempts claims tools docs docs/archives questions; nproc; free -g; df -h . | tail -1
```

```
<persisted-output>
Output too large (53.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fb008ca-8541-4543-8a1e-a9883c6f2e7c/tool-results/bh5btzbzx.txt

Preview (first 2KB):
Fri Jan  1 18:08:48 UTC 2027
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
  `nibabel` NIfTI headers). The git object addresses answer no range
  requests. Do not download whole files or datasets to disk; imaging files
  (NIfTI) and recordings run to hundreds of megabytes each. `s3fs` with
  `anon=True` and `version_aware=True` reads the same object versions, and
  `datalad` or git-annex clones the GitHub mirror at the snapshot's tag, but
  neither is needed.
- **Checksums.** A file's `id` is its checksum: for an annexed file, a
  git-annex key, `MD5E-s<size>--<md5>.<ext>` or `SHA256E-s<size>--<sha256>.<ext>`;
  for a file in git, the git blob's SHA-1 (`sha1(b"blob <size>\0" + content)`,
  `git hash-object`). Give in the notebook header the snapshot's tag and the
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | cut -c1-900 | head -150; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; head -c 9000 attempts/fouke-2025-01.yaml; cat papers/datasets/song-2023.yaml; ls papers/author-notes questions
```

```
Exit code 2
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

[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,collections,sys,os
q='query{snapshot(datasetId:"ds004562",tag:"1.0.4"){files(recursive:true){filename size annexed id urls}}}'
r=requests.post('https://openneuro.org/crn/graphql',json={'query':q});f=r.json()['data']['snapshot']['files']
json.dump(f,open(os.environ['TMPDIR']+'/files.json','w'))
print(len(f),sum(x['size'] or 0 for x in f)/1e9)
for x in f:
  if 'sub-' not in x['filename'] or 'sub-01' in x['filename'] : print(x['filename'],x['size'],x['urls'][:1])
c=collections.Counter(x['filename'].split('_',1)[-1] for x in f if 'sub-' in x['filename']);print(c)
E
python3 $TMPDIR/ls.py; python3 -V; which uv
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,collections,sys,os
ModuleNotFoundError: No module named 'requests'
Python 3.13.18
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent calls Bash**

```bash
date -u; ls -la paper entries entries/fouke-2025; ls claims/song* attempts/song* questions/song* papers/author-notes/song* papers/datasets/song* 2>&1; cat papers/datasets/song-2023.yaml; nproc; free -g; df -h . $TMPDIR; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fb008ca-8541-4543-8a1e-a9883c6f2e7c/tool-results/bpgx26xbo.txt

Preview (first 2KB):
Fri Jan  1 18:08:55 UTC 2027
entries:
total 3212
drwxr-xr-x 795 runner runner 32768 Jan  1 17:50 .
drwxr-xr-x  20 runner runner  4096 Jan  1 18:08 ..
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 abramson-2023
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 adams-2017
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 aerts-2018
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 agarwal-2018
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 aimon-2019
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 aksenov-2026
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 alagapan-2016
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 alasfour-2024
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 alatorre-cruz-2022
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 ali-2023
drwxr-xr-x   2 runner runner  4096 Jan  1 17:50 allen-2026
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 14000 attempts/fouke-2025-01.yaml; grep -n "import\|TAG\|kernel\|executor\|timeout" tools/entry.py | head -60
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev && cd $TMPDIR/dev && uv venv -q --python 3.13 v && . v/bin/activate && time uv pip install -q numpy scipy pandas nibabel nilearn scikit-learn matplotlib jupyterlab nbclient nbformat ipykernel requests fsspec aiohttp antspyx numba dipy threadpoolctl pyyaml 2>&1 | tail -5; uv pip list 2>/dev/null | egrep -i "numpy|nilearn|ants|dipy|scikit|numba|nibabel"; cd - ; python $TMPDIR/ls.py
```

```
Exit code 1
           File "<string>", line 52, in _guard_py_ver
         RuntimeError: Cannot install on Python version 3.13.18; only versions >=3.6,<3.10 are supported.

hint: `llvmlite` (v0.36.0) was included because `numba` (v0.53.1) depends on `llvmlite`
hint: Build failures usually indicate a problem with the package or the build environment

real	0m1.432s
user	0m1.819s
sys	0m1.544s

Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,collections,sys,os
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && . v/bin/activate; time uv pip install -q numpy scipy pandas nibabel nilearn scikit-learn matplotlib nbclient nbformat ipykernel requests fsspec aiohttp antspyx threadpoolctl pyyaml 2>&1 | tail -5; uv pip install -q "numba>=0.61" 2>&1 | tail -3;  uv pip list 2>/dev/null | egrep -i "numpy|nilearn|ants|dipy|scikit|numba|nibabel"; cd - ; python $TMPDIR/ls.py | cut -c1-400
```

**Agent calls Bash**

```bash
ls -la paper; ls papers/author-notes | grep song; cat papers/datasets/song-2023.yaml; nproc; free -g|head -2; lscpu | grep "Model name"; df -h . $TMPDIR; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; ls entries/fouke-2025; sed -n 66,330p tools/entry.py | cut -c1-160
```

```
*** CMake configuration failed

hint: Build failures usually indicate a problem with the package or the build environment

real	0m56.298s
user	0m39.480s
sys	0m18.063s
numba    0.68.1
numpy    2.5.5

Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,collections,sys,os
ModuleNotFoundError: No module named 'requests'
```

```
total 112
drwxr-xr-x  2 runner runner   4096 Jan  1 18:08 .
drwxr-xr-x 20 runner runner   4096 Jan  1 18:10 ..
-rw-r--r--  1 runner runner 104135 Jan  1 18:08 10.3389-fnhum.2023.1221944.txt
ls: cannot access 'papers/author-notes': No such file or directory
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnhum.2023.1221944
title: 'Neural representations for multi-context visuomotor adaptation and the impact of common representation
  on multi-task performance: a multivariate decoding approach'
datasets:
- archive: openneuro
  id: ds004562
  relation: primary
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
Model name:                              AMD EPYC 9V45 96-Core Processor
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       145G   62G   83G  43% 
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && . v/bin/activate; uv pip install -q --only-binary :all: numpy scipy pandas nibabel nilearn scikit-learn matplotlib nbclient nbconvert nbformat ipykernel requests fsspec aiohttp threadpoolctl pyyaml jsonschema "numba>=0.61" 2>&1 | tail -5; uv pip list 2>/dev/null | egrep -i "numpy|nilearn|scikit|numba|nibabel"; for p in antspyx dipy itk-elastix SimpleITK spm-python cupy; do echo "== $p"; timeout 50 uv pip install --dry-run --only-binary :all: $p 2>&1 | tail -4; done; python $TMPDIR/ls.py | cut -c1-500
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/*.txt | cut -c1-6000 | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --depth 1 https://github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation code 2>&1 | tail -2; cd code && git log -1 --format=%H; ls -R | head -80
```

```
nibabel                   5.5.0
nilearn                   0.14.1
numba                     0.68.1
numpy                     2.5.5
scikit-learn              1.10.0
== antspyx
 + scipy==1.15.3
 + statsmodels==0.15.0
 + webcolors==26.12.1
 + wrapt==2.5.2
== dipy
 + tqdm==4.70.2
 + trx-python==0.6
 + typer==0.35.0
 + typing-inspection==0.4.5
== itk-elastix
 + itk-io==5.4.8
 + itk-numerics==5.4.8
 + itk-registration==5.4.8
 + itk-segmentation==5.4.8
[... 78 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
81be0e3ae13344b284fac5c7fc0de5e78a1069d5
.:
Code_ExperimentMVPA
Code_fMRI_analysis
InitializeForAnalysis.m
LICENSE
README.md

./Code_ExperimentMVPA:
Image
MVPA_MotorRep_ver1.m
MousePractice.jpg
MousePractice12345.m
OptTest_length3_1.mat
OptTest_length4_1.mat
OptTest_length5_3.mat
Optimization_SeqOrder.m
Results
randpoint.mat

[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index('Following the instructions, participants comfortably'); j=t.index('## Discussion')
print(t[i:j][:29500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; wc -l InitializeForAnalysis.m Code_fMRI_analysis/*; cat InitializeForAnalysis.m; cat Code_fMRI_analysis/Step1_Behavior_analysis.m; cd - >/dev/null
```

```
26 InitializeForAnalysis.m
   206 Code_fMRI_analysis/Step1_Behavior_analysis.m
    43 Code_fMRI_analysis/Step2_fmri01_CopyFiles.m
   151 Code_fMRI_analysis/Step2_fmri02_Preprocess.m
    76 Code_fMRI_analysis/Step2_fmri03_UploadFiles_CONN_and_PreprocessART.m
   248 Code_fMRI_analysis/Step2_fmri04_1stLevelAnalysis.m
    68 Code_fMRI_analysis/Step2_fmri05_2ndLevelAnalysis.m
    77 Code_fMRI_analysis/Step2_fmri06_2ndLevelAnalysis_Regression.m
   189 Code_fMRI_analysis/Step3_mvpa01_1stLevelAnalysis.m
   188 Code_fMRI_analysis/Step3_mvpa02_VisualLevel01_AllTask_MVPA.m
    57 Code_fMRI_analysis/Step3_mvpa02_VisualLevel02_AllTask_normalize.m
    69 Code_fMRI_analysis/Step3_mvpa02_VisualLevel03_AllTask_2ndLevel.m
   190 Code_fMRI_analysis/Step3_mvpa03_MoveDirection01_Alltasks_MVPA.m
    56 Code_fMRI_analysis/Step3_mvpa03_MoveDirection02_Alltasks_normalize.m
    69 Code_fMRI_analysis/Step3_mvpa03_MoveDirection03_Alltasks_2ndLevel.m
   192 Code_fMRI_analysis/Step3_mvpa04_TaskContext_CV01_90s_MVPA.m
    56 Code_fMRI_analysis/Step3_mvpa04_TaskContext_CV02_90s_normalize.m
    70 Code_fMRI_analysis/Step3_mvpa04_TaskContext_CV03_90s_2ndLevel.m
   224 Code_fMRI_analysis/Step3_mvpa05_TaskContext_CV01_rotVSmirror_MVPA.m
    56 Code_fMRI_analysis/Step3_mvpa05_TaskContext_CV02_rotVSmirror_normalize.m
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step2_fmri02* Step2_fmri04* Step3_mvpa01*; cd - >/dev/null
```

```
%% initialize
clear; clc;

currentPath = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
subjFolders = dir('sub*');
subjFolderNames = {subjFolders.name};
clear subjFolders

%% preprocess
disp('defaults');
[... 568 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import json,os,pandas as pd,requests
f=json.load(open(os.environ['TMPDIR']+'/files.json'));u={x['filename']:x['urls'][0] for x in f}
for n in ['CHANGES','README','dataset_description.json','participants.json','participants.tsv','task-adaptation_events.json','sub-01/ses-02fmri/func/sub-01_ses-02fmri_task-adaptation_bold.json','sub-01/ses-02fmri/anat/sub-01_ses-02fmri_T1w.json']:
  print('==',n);print(requests.get(u[n]).text[:2600])
for s in ['ses-02fmri/func/sub-01_ses-02fmri','ses-01pre/beh/sub-01_ses-01pre']:
  d=pd.read_csv(u[f'sub-01/{s}_task-adaptation_events.tsv'],sep='\t');print(d.head(25).to_string());print(len(d),d.trial_type.value_counts())
E
. $TMPDIR/dev/v/bin/activate; python $TMPDIR/meta.py
```

```
== CHANGES
1.0.4 2023-09-13
  - Modify author name
1.0.3 2023-09-13
  - Modify github link
1.0.2 2023-09-13
  - Add more information
1.0.1 2023-09-13
  - Minor modifications
1.0.0 2023-05-13
  - .

== README
This is the dataset for publication: Song Y, Shin W, Kim P and Jeong J (2023) Neural representations for multi-context visuomotor adaptation and the impact of common representation on multi-task performance: a multivariate decoding approach. Front. Hum. Neurosci. 17:1221944. doi: 10.3389/fnhum.2023.1221944

Sub-16 was unable to complete the MRI session due to arm numbness, so sub-16 was excluded from the analysis.

Additional relevant codes and behavioral data can be found on OSF here: https://github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation.git
== dataset_description.json
{
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; sed -n 20,188p Step3_mvpa02_VisualLevel01*; sed -n 40,130p Step3_mvpa04_TaskContext_CV01*; sed -n 55,142p Step3_mvpa06_PreparePeriod01*; cd - >/dev/null
```

```
load('beh_results.mat');

cd(pathDeriv);
cd('spm-mvpa');
cd('glm-1stlevel');
path1LV = pwd;
results1st_subj = dir('sub-*');

cd ..
mkdir('MVPA_VisualDirection_Alltask'); cd('MVPA_VisualDirection_Alltask');
pathMVPA = pwd;

%% 

flags.mask = 0;
flags.mean = 0;
flags.interp = 1;
flags.which = 1;
flags.wrap = [0 0 0];
flags.prefix = 'r';
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; cat Step2_fmri03*;  sed -n 20,69p Step3_mvpa02_VisualLevel03*; sed -n 15,57p Step3_mvpa02_VisualLevel02*; sed -n 15,87p Step3_mvpa07_Commonality06*; sed -n 30,139p Step3_mvpa08_FourDirection1*; sed -n 55,120p Step3_mvpa03_Move*01*; cd - >/dev/null
```

```
%% initialize
clear; clc;

pathCurrent = pwd;
cd ../temp
load('tempFileForAnalysis.mat');

cd(pathBIDS);
cd derivatives
pathDeriv = pwd;

cd(pathDeriv);
cd('spm-preproc'); % For saving preprocessed file from SPM
pathPrepFile = pwd;
prepSubjFolders = dir('sub*');

cd(pathDeriv);
mkdir('conn-art'); cd('conn-art');
pathConn = pwd;

[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta2.py <<'E'
import json,os,pandas as pd,numpy as np,requests,io,scipy.io as sio,nibabel as nib,gzip,fsspec,zlib
from concurrent.futures import ThreadPoolExecutor as T
f=json.load(open(os.environ['TMPDIR']+'/files.json'));u={x['filename']:x['urls'][0] for x in f}
m=sio.loadmat(io.BytesIO(requests.get(u['derivatives/rawdata/ses-02fmri/MVPA_MotorRep_20230220_1020.mat']).content))
for k,v in m.items():
  if k[0]!='_': print(k,getattr(v,'shape',None),getattr(v,'dtype',None),str(v)[:80].replace('\n',' ') if getattr(v,'size',99)<6 else '')
p=m['thePointsAll'];print(p[0,0].shape,p[0,0][:3],p[0,0][-3:])
def hdr(s,k):
  n=f'sub-{s:02d}/ses-02fmri/'+('func/sub-%02d_ses-02fmri_task-adaptation_bold.nii.gz'%s if k=='b' else 'anat/sub-%02d_ses-02fmri_T1w.nii.gz'%s)
  b=requests.get(u[n],headers={'Range':'bytes=0-60000'}).content
  h=nib.Nifti1Header.from_fileobj(io.BytesIO(zlib.decompressobj(31).decompress(b)[:348]),check=False)
  return s,k,h.get_data_shape(),np.round(h.get_zooms(),3),h.get_data_dtype(),h.get_slope_inter(),np.round(h.get_best_affine()[:3,3],0)
def js(s):
  j=requests.get(u[f'sub-{s:02d}/ses-02fmri/func/sub-{s:02d}_ses-02fmri_task-adaptation_bold.json']).json()
  return s,j['RepetitionTime'],len(j['SliceTiming']),hash(tuple(j['SliceTiming'])),j['AcquisitionTime'],j.get('PhaseEncodingDirection')
def ev(s):
  r=[s]
  for d in ['ses-02fmri/func/sub-%02d_ses-02fmri','ses-01pre/beh/sub-%02d_ses-01pre']:
    d=pd.read_csv(u[f'sub-{s:02d}/'+d%s+'_task-adaptation_events.tsv'],sep='\t');e=d[d.trial_type=='erasing']
    r+=[len(d),len(e),d.onset.iloc[-1]+d.duration.iloc[-1],e.duration.min(),e.duration.max(),e.number_ErasedDot.min(),e.number_ErasedDot.max(),d[d.trial_type=='start_session'].session_type.value_counts().to_dict(),int(d.onset.isna().sum())]
  return r
with T(12) as ex:
  for r in ex.map(lambda s:hdr(s,'b'),range(1,24)):print(*r)
  for r in ex.map(lambda s:hdr(s,'a'),range(1,24)):print(*r)
  for r in ex.map(js,range(1,24)):print(*r)
  for r in ex.map(ev,range(1,24)):print(*r)
E
. $TMPDIR/dev/v/bin/activate; python $TMPDIR/meta2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; . v/bin/activate; (time uv pip install -q --only-binary :all: antspyx 2>&1 | tail -3); uv pip list 2>/dev/null | egrep -i "^(numpy|scipy|ants|numba|nilearn|scikit-learn) "; 
curl -s "https://api.github.com/repos/alfnie/conn/contents/rois" | grep '"name"\|"sha"' | head -30; curl -s "https://api.github.com/repos/alfnie/conn/commits?per_page=1" | head -5
curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_T1w.nii.gz" | egrep -i "HTTP|version|length"
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/&list-type=2" | grep -o "<Key>[^<]*" | head -60
nproc; free -g | head -2; date -u; cd -
```

```
checkstateTrial (1, 15) object 
durationTrial (1, 15) object 
pointsDirection (1, 4) object [[array([[416, 300],          [432, 300],          [448, 300],          [464, 30
rotLineDegrees (1, 4) uint16 [[  0  90 180 270]]
sessionIdx (1, 3) uint8 [[1 2 3]]
sessionIdxList (1, 15) uint8 
sessionTypes (1, 3) object [[array(['Rot90'], dtype='<U5') array(['Rot270'], dtype='<U6')   array(['Mirror'
startTimeScanning (1, 6) float64 
taskOrder (1, 15) object 
theChecksAll (15, 17) object 
thePointsAll (15, 17) object 
theTimesAll (15, 17) object 
timeEndRun (1, 15) object 
timeReadyPresent (1, 15) object 
timeStartRun (1, 15) object 
timeTrialStart (1, 15) object 
(16, 2) [[400 300]
 [405 300]
 [407 300]] [[482 307]
 [495 307]
[... 93 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_fMRI_analysis; f() { grep -v "^ *%" "$1" | sed -n '/labelnames_all/,/Run decoding/p' | grep -v "^ *$"; }; echo ROTCTX; f Step3_mvpa04_TaskContext_CV01*|tail -n +8; echo RVM; f Step3_mvpa05_TaskContext_CV01*; echo PREPRVM; f Step3_mvpa06_PreparePeriod04* ; echo COMM; f Step3_mvpa07_Commonality01*|tail -45; f Step3_mvpa07_Commonality04*|tail -60; echo MOVE; f Step3_mvpa03_Move*01*|tail -50; grep -n "performance\|mcov\|iCC" Step3_mvpa07_Commonality03* Step2_fmri06* Step3_mvpa05*03* Step3_mvpa08*3*; cd - > /dev/null; date -u
```

```
ROTCTX
    cfg.plot_selected_voxels = 500; % 0: no plotting, 1: every step, 2: every second step, 100: every hundredth step...
    regressor_names = design_from_spm(beta_loc);
    cfg = decoding_describe_data(cfg,labelnames,labelvalues,regressor_names,beta_loc);
    cfg.files.chunk = repmat((1:5)', [length(labelnames),1]);
    cfg.design = make_design_cv(cfg); 
    temp_mat_train = zeros(40,8);
    temp_mat_test = zeros(40,8);
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_upward'),1) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_upward'),1) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_rightward'),1) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_leftward'),1) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_leftward'),2) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_leftward'),2) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_upward'),2) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_downward'),2) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_rightward'),3) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_rightward'),3) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_downward'),3) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_upward'),3) = 1;
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/Code_ExperimentMVPA; grep -n "GetMouse\|SetMouse\|Mirror\|Rot90\|Rot270\|thePoints\|ScannerTrigger\|KbWait\|startTimeScanning\|timeStartRun\|timeTrialStart\|midX\|resolution\|Resolution" MVPA_MotorRep_ver1.m | head -90; ls Results/2nd_day | head -30; ls Results/Excluded_data; cd - >/dev/null
curl -s https://api.github.com/repos/spm/spm12/commits?per_page=1 | grep -m1 sha; curl -s https://api.github.com/repos/spm/spm12/contents/tpm | grep '"name"\|"size"'
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.index('## Decoding results for visual'); j=t.index('## Discussion')
seen=set()
for p in t[i:j].split('\n'):
  if p not in seen: print(p); seen.add(p)
E
```

Result: the fetched text is not kept.

**Agent**

The design logic is clear now. Next I'm looking for pinned sources for the template, atlases and masks, checking CONN's exact outlier rule, and timing the BOLD stream.

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; C=3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9
(curl -s https://raw.githubusercontent.com/alfnie/conn/$C/rois/atlas.txt | head -140 | tr '\n' ';'; echo; curl -s https://raw.githubusercontent.com/alfnie/conn/$C/rois/atlas.info | head -40)
curl -s "https://api.github.com/repos/alfnie/conn/git/trees/$C?recursive=1" > conntree.json; python - <<'E'
import json,re
t=json.load(open('conntree.json'));print(t.get('truncated'),len(t['tree']))
for x in t['tree']:
  if re.search(r'aal|brodmann|juelich|BA\.|conn_art|art\.m|TD',x['path'],re.I): print(x['path'],x.get('size'))
E
for p in "fsl/data_atlases" ; do curl -s "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?per_page=100" | head -c 1500; echo; curl -s "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?path=Juelich&per_page=100" | head -c 1500; done
curl -sI https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/repodata.json | head -3
curl -s "https://api.github.com/search/code?q=aal" | head -c 200
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > st.py <<'E'
import json,os,requests,zlib,time,numpy as np
f=json.load(open(os.environ['TMPDIR']+'/files.json'));u={x['filename']:x['urls'][0] for x in f}
t=time.time();n=0;d=zlib.decompressobj(31);tz=0
with requests.get(u['sub-01/ses-02fmri/func/sub-01_ses-02fmri_task-adaptation_bold.nii.gz'],stream=True) as r:
  for c in r.iter_content(1<<20):
    a=time.time();n+=len(d.decompress(c));tz+=time.time()-a
print(n/1e6,'MB',time.time()-t,'s total; unzip',tz)
E
python st.py; curl -s https://raw.githubusercontent.com/alfnie/conn/3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9/conn_art.m 2>/dev/null | grep -n "std\|iqr\|median\|prctile\|global_thresh\|motion_thresh" | head -60
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; C=3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9; curl -s https://raw.githubusercontent.com/alfnie/conn/$C/art.m > art.m; grep -n "zscoreg\|iqr\|std(\|median\|composite\|mv_thresh\|respos\|sqrt" art.m | head -90; curl -s "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/commits?per_page=1" | head -c 300; echo; curl -s "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/master/Juelich.xml" | grep -i "premotor\|index=\"[0-3]\"" ; curl -s https://raw.githubusercontent.com/alfnie/conn/$C/utils/otherrois/aal.txt | tr '\n' ';' | head -c 1700; curl -sI https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/tpm/mask_ICV.nii | head -1; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-0&list-type=2" | grep -o "<Key>[^<]*" | grep "T1w\|brain"
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "function.*art_\|function" art.m | head -40; grep -n -i "global_type\|globalsc\|diff_global\|use_diff_global" art.m | head -40
```

Result: the fetched text is not kept.

```
1:function varargout = art(varargin)
5:% Lauches the art GUI. This will prompt the user to enter the functional
9:% The top graph is the global brain activation mean as a function of
60:%   functional volumes, and named art_regression_outliers_*.mat and 
84:%   batch.P                   : batch.P{nses} [char] functional filename(s) for session nses
95:%   batch.output_dir          : directory for output files (default same folder as first-session functional files)
154:% Main functionality of art (this process runs once for each dataset)
159:% This function is called before opening the gui.
160:% It executes the main functionality of art, extracting the global signal
162:% printing movement statistics, and calling the Update* functions to
165:function art_OpeningFcn(hObject, eventdata, handles, varargin)
265:                P{i} = spm_get(Inf,'.img',['Select functional volumes for session'  num2str(i) ':']);
267:                P{i} = spm_select(Inf,'image',['Select functional volumes for session'  num2str(i) ':']);
268:                %P{i} = spm_select(Inf,'.*\.nii|.*\.img',['Select functional volumes for session'  num2str(i) ':']);
298:    gui_display = true; % placeholder future use skipping Java functionality (alfnie)
303:        mask_file = spm_select(1, '.*\.nii|.*\.img', 'Select mask image in functional space');
317:end % <alfnie>: keep filenames of functional data (first scan per session only)
600:%% ---------------   GUI callback functions --------------------------
606:% This function identifies outliers based on the BOLD globalsignal and
609:function UpdateGlobal(hObject, eventdata, handles, incr) %#ok<INUSL>
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 432,545p art.m; sed -n 606,662p art.m; sed -n 972,1015p art.m; grep -n "art_thresholds\|art_useconservative\|global_threshold\|motion_threshold" <(curl -s https://raw.githubusercontent.com/alfnie/conn/3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9/conn_setup_preproc.m) | head -20
```

Result: the fetched text is not kept.

**Agent**

All the choices are now traceable: ART flags both scans around a jump, using robust z-scores. I'm writing the helper module now, starting with preprocessing, GLMs and the searchlight.

**Agent calls Bash**

```bash
mkdir -p entries/song-2023; cat > entries/song-2023/song.py <<'E'
"""Loading, preprocessing, first-level models, searchlight decoding and group tests for
OPENNEURO:ds004562, snapshot 1.0.4 (Song et al. 2023, doi:10.3389/fnhum.2023.1221944).

Where a parameter comes from. Letters S, O, P, G, D, T, R are the shared methods in the header of
claims/song-2023.yaml, which cite the paper's Methods and its code (github.com/YJ-0000/
Multi-context_Representation_during_VisuomotorAdaptation, commit 81be0e3a). "Code" below is that code.

The paper used SPM12, CONN and The Decoding Toolbox in MATLAB. This module is a Python implementation
of the same steps. What differs from SPM12 is marked DIFFERS and listed in the attempt's deviations.
Everything is read into memory from the pinned snapshot; nothing is written to disk except the
temporary transform files ANTs makes.
"""
import io
import os
import zlib

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")

import numpy as np
import pandas as pd
import requests
import nibabel as nib
import numba as nb
from scipy import ndimage, special, stats
from scipy.io import loadmat
from scipy.linalg import toeplitz

DATASET, VERSION = "ds004562", "1.0.4"
SUBJECTS = list(range(1, 24))
EXCLUDED = 16                       # incomplete scan (README of the dataset; paper, Subjects)
ANALYSED = [s for s in SUBJECTS if s != EXCLUDED]
CONTEXTS = ["rotation+90", "rotation-90", "mirror"]
DIRECTIONS = ["leftward", "rightward", "upward", "downward"]
TR, N_SLICES = 2.3, 41

# Inputs that are not in the dataset, each at a fixed version.
CONN = "https://raw.githubusercontent.com/alfnie/conn/3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9/"
SPM = "https://raw.githubusercontent.com/spm/spm12/03ac9473cad402407b6472228377c0167fdc54b8/"
FSL = "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/b3ad6133f723052d8295c48c68bbc8ab05961874/"
TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE_VERSIONS = {}              # filled by template(): the S3 version ids that were read

_session = requests.Session()


def get(url, **kw):
    for attempt in range(5):
        try:
            r = _session.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 4:
                raise


def file_table():
    """Every file of the pinned snapshot: name, size, id (checksum) and its versioned url."""
    q = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q % (DATASET, VERSION)}, timeout=120)
    r.raise_for_status()
    t = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
    t["url"] = t.urls.str[0]
    return t.set_index("filename")


def func_name(s, kind):
    return f"sub-{s:02d}/ses-02fmri/func/sub-{s:02d}_ses-02fmri_task-adaptation_{kind}"


def read_events(files, s, day):
    name = func_name(s, "events.tsv") if day == 2 else \
        f"sub-{s:02d}/ses-01pre/beh/sub-{s:02d}_ses-01pre_task-adaptation_events.tsv"
    return pd.read_csv(io.StringIO(get(files.url[name]).text), sep="\t")


def raw_names(files, day):
    """Raw behaviour files of a day, in name order: the code pairs the nth with the nth subject."""
    d = "derivatives/rawdata/" + ("ses-01pre/" if day == 1 else "ses-02fmri/")
    return sorted(n for n in files.index if n.startswith(d) and n.endswith(".mat"))


def read_raw(files, name):
    m = loadmat(io.BytesIO(get(files.url[name]).content))
    return {"points": m["thePointsAll"], "start": m["startTimeScanning"].ravel(), "times": m["theTimesAll"],
            "checks": m["theChecksAll"], "order": m["taskOrder"], "types": m["sessionIdxList"].ravel()}


CENTRE = {1: (500, 375), 2: (400, 300)}    # O: Step1_Behavior_analysis.m, midX and midY
LIMIT = 1.5 * 7 * 16                       # O: one and a half line lengths, 168 pixels


def outlier_trial(points, day, rule="main"):
    d = np.asarray(points, float) - CENTRE[day]
    dist = np.sqrt((d ** 2).sum(1)) if rule == "main" else np.sqrt((d ** 2).mean(1))
    return bool((dist > LIMIT).any())


def read_bold(url):
    """(x, y, z, t) int16 array and affine, decompressed as it streams."""
    d, buf, pos = zlib.decompressobj(31), None, 0
    for attempt in range(4):
        try:
            d, head, buf, pos = zlib.decompressobj(31), b"", None, 0
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                for c in r.iter_content(1 << 20):
                    c = d.decompress(c)
                    if buf is None:
                        head += c
                        if len(head) < 352:
                            continue
                        h = nib.Nifti1Header.from_fileobj(io.BytesIO(head[:348]), check=False)
                        off, shape = int(h["vox_offset"]), h.get_data_shape()
                        buf = np.empty(int(np.prod(shape)) * 2, np.uint8)
                        c = head[off:]
                    buf[pos:pos + len(c)] = np.frombuffer(c, np.uint8)
                    pos += len(c)
            assert pos == len(buf)
            return buf.view("<i2").reshape(shape, order="F"), h.get_best_affine()
        except (requests.RequestException, AssertionError):
            if attempt == 3:
                raise


def read_nifti(url, **kw):
    b = get(url, **kw).content
    if b[:2] == b"\x1f\x8b":
        b = zlib.decompress(b, 31)
    im = nib.Nifti1Image.from_bytes(b)
    return np.asarray(im.dataobj), im.affine


# --- P: realignment, slice timing, outlier scans ------------------------------------------------------

def rigid(p):
    """spm_matrix for a rigid transform: translations in mm, rotations in radians."""
    cx, cy, cz = np.cos(p[3:6]); sx, sy, sz = np.sin(p[3:6])
    T = np.eye(4); T[:3, 3] = p[:3]
    X = np.array([[1, 0, 0, 0], [0, cx, sx, 0], [0, -sx, cx, 0], [0, 0, 0, 1.]])
    Y = np.array([[cy, 0, sy, 0], [0, 1, 0, 0], [-sy, 0, cy, 0], [0, 0, 0, 1.]])
    Z = np.array([[cz, sz, 0, 0], [-sz, cz, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]])
    return T @ X @ Y @ Z


def rigid_params(M):
    """Inverse of rigid(), as spm_imatrix."""
    ry = np.arcsin(np.clip(M[0, 2], -1, 1)); c = np.cos(ry)
    return np.array([*M[:3, 3], np.arctan2(M[1, 2] / c, M[2, 2] / c), ry, np.arctan2(M[0, 1] / c, M[0, 0] / c)])


@nb.njit(cache=True, fastmath=True)
def _trilinear(v, M, pts, out):
    nx, ny, nz = v.shape
    for i in range(pts.shape[0]):
        a, b, c = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * a + M[0, 1] * b + M[0, 2] * c + M[0, 3]
        y = M[1, 0] * a + M[1, 1] * b + M[1, 2] * c + M[1, 3]
        z = M[2, 0] * a + M[2, 1] * b + M[2, 2] * c + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            out[i] = np.nan
            continue
        i0, j0, k0 = int(x), int(y), int(z)
        fx, fy, fz = x - i0, y - j0, z - k0
        s = 0.0
        for di in range(2):
            wx = fx if di else 1 - fx
            for dj in range(2):
                wy = fy if dj else 1 - fy
                s += wx * wy * (v[i0 + di, j0 + dj, k0] * (1 - fz) + v[i0 + di, j0 + dj, k0 + 1] * fz)
        out[i] = s


@nb.njit(cache=True)
def _clip(i, n):
    if i < 0:
        i = -i
    if i >= n:
        i = 2 * n - 2 - i
    return i


@nb.njit(cache=True, fastmath=True)
def _cubic(c, M, pts, out):
    """Cubic B-spline interpolation of prefiltered coefficients c at M*pts (mirror boundary)."""
    nx, ny, nz = c.shape
    w = np.empty((3, 4)); ix = np.empty((3, 4), np.int64)
    dims = (nx, ny, nz)
    for i in range(pts.shape[0]):
        for d in range(3):
            x = M[d, 0] * pts[i, 0] + M[d, 1] * pts[i, 1] + M[d, 2] * pts[i, 2] + M[d, 3]
            x = min(max(x, 0.0), dims[d] - 1.0)
            k = int(x); f = x - k; g = 1 - f
            w[d, 0] = g * g * g / 6
            w[d, 1] = 2 / 3 - 0.5 * f * f * (2 - f)
            w[d, 2] = 2 / 3 - 0.5 * g * g * (2 - g)
            w[d, 3] = f * f * f / 6
            for q in range(4):
                ix[d, q] = _clip(k - 1 + q, dims[d])
        s = 0.0
        for a in range(4):
            for b in range(4):
                wab = w[0, a] * w[1, b]
                t = 0.0
                for e in range(4):
                    t += w[2, e] * c[ix[0, a], ix[1, b], ix[2, e]]
                s += wab * t
        out[i] = s


def _smooth(v, fwhm, vox):
    return ndimage.gaussian_filter(v, np.asarray(fwhm) / 2.3548 / np.asarray(vox), mode="nearest", truncate=3)


def realign(bold, A):
    """Rigid motion of every volume against the first (code: quality 0.9, separation 4 mm, FWHM 5 mm,
    register to first). Least squares with an intensity scale, by inverse-compositional Gauss-Newton.
    Returns the transforms from first-volume world space to each volume's, and SPM-style parameters."""
    vox = np.linalg.norm(A[:3, :3], axis=0); Ai = np.linalg.inv(A)
    ref = _smooth(bold[..., 0].astype(np.float32), 5, vox)
    grid = np.stack(np.meshgrid(*[np.arange(2, n - 2, 4 / h) for n, h in zip(ref.shape, vox)], indexing="ij"), -1).reshape(-1, 3)
    I4 = np.eye(4)
    r0 = np.empty(len(grid)); _trilinear(ref, I4, grid, r0)
    keep = r0 > ref.mean()
    grid, r0 = grid[keep], r0[keep]
    w = grid @ A[:3, :3].T + A[:3, 3]
    g = [np.empty(len(grid)) for _ in range(3)]
    for d, G in enumerate(np.gradient(ref)):
        _trilinear(G.astype(np.float32), I4, grid, g[d])
    g = np.stack(g, 1) @ Ai[:3, :3]
    J = np.empty((len(grid), 7)); e = 1e-5
    for k in range(6):
        p = np.zeros(6); p[k] = e
        J[:, k] = (g * (((w @ rigid(p)[:3, :3].T + rigid(p)[:3, 3]) - w) / e)).sum(1)
    J[:, 6] = r0
    P = np.linalg.pinv(J)
    nt = bold.shape[3]; out = np.empty((nt, 4, 4)); T = np.eye(4); y = np.empty(len(grid))
    for t in range(nt):
        v = _smooth(bold[..., t].astype(np.float32), 5, vox)
        for _ in range(12):
            _trilinear(v, Ai @ T @ A, grid, y)
            r = np.where(np.isfinite(y), y - r0, 0)
            d = P @ r
            T = T @ np.linalg.inv(rigid(d[:6]))
            if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:6]).max() < 2e-5:
                break
        out[t] = T
    return out, np.array([rigid_params(np.linalg.inv(T)) for T in out])


def reslice(bold, A, T, region):
    """Every volume resampled onto the first one's grid, in the voxels of region. DIFFERS: cubic B-spline
    where the code uses 7th degree, and no unwarping of the movement-by-susceptibility field."""
    pts = np.argwhere(region).astype(np.float64); Ai = np.linalg.inv(A)
    Y = np.empty((len(pts), bold.shape[3]), np.float32); o = np.empty(len(pts))
    for t in range(bold.shape[3]):
        c = ndimage.spline_filter(bold[..., t].astype(np.float32), order=3, output=np.float32, mode="mirror")
        _cubic(c, Ai @ T[t] @ A, pts, o)
        Y[:, t] = o
    return Y


def slice_timing(Y, z, times, ref=TR / 2):
    """spm_slice_timing: each slice shifted to the middle of the TR by a phase shift of its Fourier transform,
    with the series padded by a line from its last to its first value."""
    n = Y.shape[1]; m = int(2 ** np.ceil(np.log2(n + 100)))
    ramp = np.linspace(0, 1, m - n, endpoint=False, dtype=np.float32)
    f = np.fft.rfftfreq(m)
    for k in np.unique(z):
        i = np.flatnonzero(z == k)
        pad = Y[i, -1:] + (Y[i, :1] - Y[i, -1:]) * ramp
        F = np.fft.rfft(np.concatenate([Y[i], pad], 1), axis=1)
        F *= np.exp(2j * np.pi * f * (ref - times[k]) / TR)
        Y[i] = np.fft.irfft(F, m, axis=1)[:, :n]
    return Y


def outlier_scans(g, params):
    """ART as CONN runs it (alfnie/conn, art.m): robust z of the scan-to-scan change of the global signal above 5,
    or largest scan-to-scan movement of six control points above 0.9 mm; both scans of the pair are flagged."""
    d = np.diff(g); d0 = np.r_[0, d]
    z = np.r_[0, (d - np.median(d0)) / (0.7413 * np.diff(np.percentile(d0, [25, 75]))[0])]
    c = np.array([[70, 0, 0], [0, 70, 0], [0, 0, 75], [-70, 0, 0], [0, -110, 0], [0, 0, -45]], float)
    q = np.array([(rigid(p)[:3, :3] @ c.T + rigid(p)[:3, 3:]).T for p in params])
    fd = np.r_[0, np.linalg.norm(np.diff(q, axis=0), axis=2).max(1)]
    hit = lambda x, lim: (np.abs(x) > lim) | (np.abs(np.r_[x[1:], 0]) > lim)
    return hit(z, 5) | hit(fd, 0.9), fd, z


# --- G: first-level models ----------------------------------------------------------------------------

def hrf(dt):
    """Canonical HRF of SPM (spm_hrf, default parameters)."""
    u = np.arange(int(32 / dt) + 1)
    h = stats.gamma.pdf(u, 6, scale=1 / dt) - stats.gamma.pdf(u, 16, scale=1 / dt) / 6
    return h / h.sum()


def regressor(onsets, durations, n, weights=None):
    """Box-cars convolved with the HRF on 16 bins per TR, sampled at bin 8 (code: fmri_t 16, fmri_t0 8)."""
    dt = TR / 16; u = np.zeros(n * 16 + 400)
    w = np.ones(len(onsets)) if weights is None else weights
    for o, d, a in zip(onsets, durations, w):
        i = int(round(o / dt)); u[i:i + max(1, int(round(d / dt)))] += a
    return np.convolve(u, hrf(dt))[:n * 16][7::16]


def cosines(n, cut=128):
    """Discrete cosine set of the 128 s high-pass filter (spm_filter)."""
    k = int(np.fix(2 * n * TR / cut + 1)); t = (2 * np.arange(n) + 1) * np.pi / (2 * n)
    return np.stack([np.sqrt(2 / n) * np.cos(j * t) for j in range(1, k)], 1)


def confounds(params, bad):
    """Six motion parameters with their gradients, and one regressor per outlier scan."""
    n = len(params)
    return np.column_stack([params, np.gradient(params, axis=0), np.eye(n)[:, bad]])


def model_g1(ev, outlier, n, switch=False):
    """G1. Columns: erasing +90, -90, mirror; preparation; score; block end; outlier trials (one each).
    switch adds the code's context-switch modulator of the preparation regressor."""
    e = ev[ev.trial_type == "erasing"].reset_index(drop=True); out = outlier.ravel()
    X = [regressor(*e.loc[(e.session_type == c) & ~out, ["onset", "duration"]].T.values, n) for c in CONTEXTS]
    for k in ("start_session", "score", "end_session"):
        X.append(regressor(*ev.loc[ev.trial_type == k, ["onset", "duration"]].T.values, n))
    X += [regressor([e.onset[i]], [e.duration[i]], n) for i in np.flatnonzero(out)]
    if switch:
        s = ev[ev.trial_type == "start_session"]; t = s.session_type.values
        m = np.r_[0, np.where(t[1:] == t[:-1], -1, 1)].astype(float)
        X.append(regressor(s.onset.values, s.duration.values, n, m - m.mean()))
    return np.stack(X, 1)


def model_g2(ev, outlier, n):
    """G2. Returns the design and, for each context (row), direction and occurrence, the column of its beta
    (-1 when the block has no valid trial in that direction), and the preparation columns."""
    X, era, prep, seen = [], -np.ones((3, 4, 5), int), -np.ones((3, 5), int), [0, 0, 0]
    for b in range(1, 16):
        d = ev[ev.session_number == b].reset_index(drop=True)
        c = CONTEXTS.index(d.session_type[0]); k = seen[c]; seen[c] += 1
        prep[c, k] = len(X); X.append(regressor([d.onset[0]], [d.duration[0]], n))
        X.append(regressor([d.onset[1]], [d.duration[1]], n))          # first trial, not used
        e = d.iloc[2:18]; out = outlier[b - 1, 1:]
        for j, name in enumerate(DIRECTIONS):
            i = (e.stimulus_direction.values == name) & ~out
            if i.any():
                era[c, j, k] = len(X)
                X.append(regressor(e.onset.values[i], e.duration.values[i], n))
        for i in np.flatnonzero(out):
            X.append(regressor([e.onset.values[i]], [e.duration.values[i]], n))
        for r in (18, 19):
            X.append(regressor([d.onset[r]], [d.duration[r]], n))
    return np.stack(X, 1), era, prep


def _reml_ar1(C, X):
    """spm_reml with SPM's AR(1) components (an AR(0.2) correlation and its derivative), on the pooled
    covariance C of the voxels. Returns the correlation matrix."""
    n = len(C); k = np.arange(n); Q = [toeplitz(0.2 ** k), toeplitz(k * 0.2 ** np.maximum(k - 1, 0))]
    h = np.array([1.0, 0.0])
    for _ in range(8):
        iV = np.linalg.inv(h[0] * Q[0] + h[1] * Q[1])
        iVX = iV @ X
        P = iV - iVX @ np.linalg.pinv(X.T @ iVX) @ iVX.T
        PQ = [P @ q for q in Q]; PC = P @ C
        g = np.array([-0.5 * np.trace(a) + 0.5 * (a * PC.T).sum() for a in PQ])
        H = np.array([[0.5 * (a * b.T).sum() for b in PQ] for a in PQ])
        d = np.linalg.solve(H, g); h = h + d
        if abs(d).max() < 1e-3:
            break
    V = h[0] * Q[0] + h[1] * Q[1]
    return V * n / np.trace(V)


def fit_glm(Y, X, conf, mask, n_interest):
    """Generalised least squares as SPM does it: one AR(1) structure for the brain, estimated by ReML from the
    voxels of mask responding to the task (F test, p < 0.001; at most 6000 of them, evenly spaced), then
    whitening, then the high-pass filter. Returns the betas of X (voxels, columns) and the lag-1 autocorrelation."""
    n = Y.shape[1]; D = cosines(n)
    F = np.column_stack([X, conf, np.ones(n)])
    F = F / np.maximum(np.abs(F).max(0), 1e-12)
    full = np.column_stack([F, D]); red = np.column_stack([F[:, n_interest:], D])
    idx = np.flatnonzero(mask); y = Y[idx[::max(1, len(idx) // 12000)]]
    def rss(M):
        q = np.linalg.svd(M, full_matrices=False); q = q[0][:, q[1] > 1e-8 * q[1][0]].astype(np.float32)
        return ((y ** 2).sum(1) - ((y @ q) ** 2).sum(1)).astype(float), q.shape[1]
    yc = y.mean(1, keepdims=True); y = y - yc
    (r1, k1), (r0, k0) = rss(full), rss(red)
    f = ((r0 - r1) / (k1 - k0)) / (r1 / (n - k1))
    sel = f > stats.f.isf(0.001, k1 - k0, n - k1)
    ys = (y[sel] / np.sqrt(r1[sel] / (n - k1))[:, None].astype(np.float32))[:6000]
    C = (ys.T @ ys).astype(float) / len(ys)
    V = _reml_ar1(C, full)
    ev, E = np.linalg.eigh(V); W = (E / np.sqrt(ev)) @ E.T
    K = lambda M: M - D @ (D.T @ M)
    B = np.linalg.pinv(K(W @ F)) @ K(W)
    scale = np.abs(np.column_stack([X])).max(0)
    return (Y @ B[:X.shape[1]].T.astype(np.float32)) / np.maximum(scale, 1e-12).astype(np.float32), V[0, 1], int(sel.sum())


# --- D: decoding --------------------------------------------------------------------------------------

def designs(era, prep):
    """Training and test sets of every decoding analysis, as lists of (training, labels, test, labels) over beta
    columns. Directions: 0 left, 1 right, 2 up, 3 down; contexts: 0 +90, 1 -90, 2 mirror.
    Figures 2 and 3 of the paper; Step3_mvpa02 to 08 of the code."""
    L, R, U, D = range(4); P90, N90, MIR = range(3)
    # visual direction that a hand movement (left, right, up, down) gives in each context
    hand = {P90: [D, U, L, R], N90: [U, D, R, L], MIR: [R, L, U, D]}
    hand_of = {c: {v: h for h, v in enumerate(hand[c])} for c in hand}
    def part(a, b, folds=None):
        """a and b are (context, direction) for the two classes; folds picks block occurrences."""
        x = [(era[c][d][k], lab) for (c, d), lab in ((a, 1), (b, -1)) for k in (range(5) if folds is None else folds)]
        x = [(i, l) for i, l in x if i >= 0]
        return [i for i, _ in x], [l for _, l in x]
    out = {"visual": [], "movement": []}
    for c1 in range(3):
        for c2 in range(3):
            if c1 == c2:
                continue
            for pair in ((U, D), (L, R)):
                tr, te = [(c1, d) for d in pair], [(c2, d) for d in pair]
                if all(hand_of[c1][d] != hand_of[c2][d] for d in pair):
                    out["visual"].append((*part(*tr), *part(*te)))
                tr, te = [(c1, hand[c1][h]) for h in pair], [(c2, hand[c2][h]) for h in pair]
                if all(hand[c1][h] != hand[c2][h] for h in pair):
                    out["movement"].append((*part(*tr), *part(*te)))
    def context_pairs(c1, c2):
        """Training: the same visual (or the same movement) direction in both contexts. Test: the other kind of
        match, in directions that differ from training in both vision and movement (Figure 3)."""
        vis = [((c1, d), (c2, d)) for d in range(4)]
        mov = [((c1, hand[c1][h]), (c2, hand[c2][h])) for h in range(4)]
        return vis, mov
    rot = []
    for v in (U, L, R, D):        # Step3_mvpa04, pairs 1 to 4; 5 to 8 swap training and test
        t = {U: (R, L), L: (U, D), R: (D, U), D: (L, R)}[v]
        rot.append((((N90, v), (P90, v)), ((N90, t[0]), (P90, t[1]))))
    rvm = [(((N90, U), (MIR, U)), ((N90, R), (MIR, D))), (((P90, U), (MIR, U)), ((P90, L), (MIR, D))),
           (((N90, L), (MIR, L)), ((N90, D), (MIR, R))), (((P90, L), (MIR, L)), ((P90, U), (MIR, R))),
           (((N90, L), (MIR, U)), ((N90, D), (MIR, D))), (((P90, R), (MIR, U)), ((P90, D), (MIR, D))),
           (((N90, U), (MIR, L)), ((N90, R), (MIR, R))), (((P90, D), (MIR, L)), ((P90, R), (MIR, R)))]
    for name, pairs in (("rotations", rot), ("rot_mirror", rvm)):
        pairs = pairs + [(b, a) for a, b in pairs]
        out[name + "_all"] = [(*part(*a), *part(*b)) for a, b in pairs]
        out[name + "_cv"] = [(*part(*a, folds=[k for k in range(5) if k != j]), *part(*b, folds=[j]))
                             for a, b in pairs for j in range(5)]
    def prep_folds(c1, c2):
        return [([prep[c][k] for c in (c1, c2) for k in range(5) if k != j], [1] * 4 + [-1] * 4,
                 [prep[c1][j], prep[c2][j]], [1, -1]) for j in range(5)]
    out["prep_rotations"] = prep_folds(P90, N90)
    out["prep_rot_mirror"] = prep_folds(P90, MIR) + prep_folds(N90, MIR)
    return out


@nb.njit(cache=True, fastmath=True)
def _svm(K, y, n, C, a, G):
    """libsvm's SMO for C-SVC (second-order working set, tolerance 0.001) on a small kernel. Returns rho."""
    for i in range(n):
        a[i] = 0.0; G[i] = -1.0
    for _ in range(10000):
        gmax = -1e30; gmax2 = -1e30; i = -1
        for t in range(n):
            if (y[t] > 0 and a[t] < C) or (y[t] < 0 and a[t] > 0):
                v = -y[t] * G[t]
                if v >= gmax:
                    gmax = v; i = t
        j = -1; best = 1e30
        for t in range(n):
            if (y[t] > 0 and a[t] > 0) or (y[t] < 0 and a[t] < C):
                v = y[t] * G[t]
                if v >= gmax2:
                    gmax2 = v
                b = gmax + v
                if b > 0 and i >= 0:
                    q = K[i, i] + K[t, t] - 2 * K[i, t]
                    if q <= 0:
                        q = 1e-12
                    o = -b * b / q
                    if o <= best:
                        best = o; j = t
        if gmax + gmax2 < 1e-3 or j < 0:
            break
        q = K[i, i] + K[j, j] - 2 * K[i, j]
        if q <= 0:
            q = 1e-12
        ai, aj = a[i], a[j]
        s = (-y[i] * G[i] + y[j] * G[j]) / q            # step along y_i a_i up, y_j a_j down
        hi = C - ai if y[i] > 0 else ai
        hj = aj if y[j] > 0 else C - aj
        s = min(s, hi, hj)
        a[i] = ai + y[i] * s; a[j] = aj - y[j] * s
        if s == hi:
            a[i] = C if y[i] > 0 else 0.0
        if s == hj:
            a[j] = 0.0 if y[j] > 0 else C
        di = (a[i] - ai) * y[i]; dj = (a[j] - aj) * y[j]
        for t in range(n):
            G[t] += y[t] * (K[t, i] * di + K[t, j] * dj)
    ub = 1e30; lb = -1e30; sf = 0.0; nf = 0
    for t in range(n):
        v = y[t] * G[t]
        if a[t] >= C:
            if y[t] < 0:
                ub = min(ub, v)
            else:
                lb = max(lb, v)
        elif a[t] <= 0:
            if y[t] > 0:
                ub = min(ub, v)
            else:
                lb = max(lb, v)
        else:
            nf += 1; sf += v
    return sf / nf if nf else (ub + lb) / 2


@nb.njit(cache=True, fastmath=True)
def _kernel(B, nbr, nv, Z, K):
    """Linear kernel of the searchlight's betas, each voxel scaled to 0..1 over all betas of the analysis."""
    n = B.shape[0]
    for v in range(nv):
        c = nbr[v]; lo = B[0, c]; hi = lo
        for i in range(1, n):
            lo = min(lo, B[i, c]); hi = max(hi, B[i, c])
        s = np.float32(1.0) / (hi - lo) if hi > lo else np.float32(0.0)
        for i in range(n):
            Z[i, v] = (B[i, c] - lo) * s
    for i in range(n):
        for j in range(i + 1):
            t = np.float32(0.0)
            for v in range(nv):
                t += Z[i, v] * Z[j, v]
            K[i, j] = t; K[j, i] = t


@nb.njit(cache=True)
def _neighbours(index, x, y, z, off, nbr):
    nx, ny, nz = index.shape; m = 0
    for o in range(off.shape[0]):
        a, b, c = x + off[o, 0], y + off[o, 1], z + off[o, 2]
        if 0 <= a < nx and 0 <= b < ny and 0 <= c < nz and index[a, b, c] >= 0:
            nbr[m] = index[a, b, c]; m += 1
    return m


@nb.njit(cache=True)
def _searchlight(B, index, xyz, off, tr, ytr, ntr, te, yte, nte, group, out):
    """Accuracy of each group of splits at every centre. tr, te hold row numbers of B."""
    n = B.shape[0]; nbr = np.empty(off.shape[0], np.int64)
    Z = np.empty((n, off.shape[0]), np.float32); K = np.empty((n, n))
    k = np.empty((20, 20)); a = np.empty(20); G = np.empty(20)
    hit = np.empty(out.shape[1]); tot = np.empty(out.shape[1])
    for c in range(xyz.shape[0]):
        nv = _neighbours(index, xyz[c, 0], xyz[c, 1], xyz[c, 2], off, nbr)
        _kernel(B, nbr, nv, Z, K)
        hit[:] = 0; tot[:] = 0
        for s in range(tr.shape[0]):
            m = ntr[s]
            for i in range(m):
                for j in range(m):
                    k[i, j] = K[tr[s, i], tr[s, j]]
            rho = _svm(k, ytr[s], m, 1.0, a, G)
            for i in range(nte[s]):
                f = -rho
                for j in range(m):
                    f += a[j] * ytr[s, j] * K[te[s, i], tr[s, j]]
                hit[group[s]] += (f > 0) == (yte[s, i] > 0); tot[group[s]] += 1
        for g in range(out.shape[1]):
            out[c, g] = hit[g] / tot[g] - 0.5


@nb.njit(cache=True)
def _searchlight4(B, lab, fold, index, xyz, off, out):
    """Four-class accuracy minus 25%: one-against-one SVMs with voting, leaving one block out at a time."""
    n = B.shape[0]; nbr = np.empty(off.shape[0], np.int64)
    Z = np.empty((n, off.shape[0]), np.float32); K = np.empty((n, n))
    k = np.empty((20, 20)); a = np.empty(20); G = np.empty(20); y = np.empty(20)
    idx = np.empty(20, np.int64); votes = np.empty((n, 4))
    for c in range(xyz.shape[0]):
        nv = _neighbours(index, xyz[c, 0], xyz[c, 1], xyz[c, 2], off, nbr)
        _kernel(B, nbr, nv, Z, K)
        votes[:] = 0
        for f in range(5):
            for p in range(4):
                for q in range(p + 1, 4):
                    m = 0
                    for i in range(n):
                        if fold[i] != f and (lab[i] == p or lab[i] == q):
                            idx[m] = i; y[m] = 1.0 if lab[i] == p else -1.0; m += 1
                    for i in range(m):
                        for j in range(m):
                            k[i, j] = K[idx[i], idx[j]]
                    rho = _svm(k, y, m, 1.0, a, G)
                    for i in range(n):
                        if fold[i] == f:
                            d = -rho
                            for j in range(m):
                                d += a[j] * y[j] * K[i, idx[j]]
                            votes[i, p if d > 0 else q] += 1
        h = 0
        for i in range(n):
            b = 0
            for p in range(1, 4):
                if votes[i, p] > votes[i, b]:
                    b = p
            h += b == lab[i]
        out[c] = h / n - 0.25


SPHERE = np.array([(i, j, k) for i in range(-3, 4) for j in range(-3, 4) for k in range(-3, 4)
                   if i * i + j * j + k * k <= 9])       # D: radius of 3 voxels, 123 voxels


def _pack(splits, rows):
    w = max(max(len(s[0]), len(s[2])) for s in splits)
    tr, te = (np.zeros((len(splits), w), np.int64) for _ in range(2)); ya, yb = np.zeros((len(splits), w)), np.zeros((len(splits), w))
    for i, (a, la, b, lb) in enumerate(splits):
        tr[i, :len(a)] = [rows[j] for j in a]; ya[i, :len(a)] = la
        te[i, :len(b)] = [rows[j] for j in b]; yb[i, :len(b)] = lb
    return tr, ya, np.array([len(s[0]) for s in splits]), te, yb, np.array([len(s[2]) for s in splits])


def decode(betas, mask, era, prep, four=True):
    """All searchlight maps of a subject, in native space, accuracy minus chance, zero outside the mask.
    betas: (columns, x, y, z)."""
    xyz = np.argwhere(mask); index = -np.ones(mask.shape, np.int64); index[mask] = np.arange(len(xyz))
    B = betas[:, mask].astype(np.float32); des = designs(era, prep); maps = {}
    sets = [(["visual", "movement", "rot_mirror_cv", "rot_mirror_all"], era.ravel()),       # scaled over all 60 betas
            (["rotations_cv", "rotations_all"], era[:2].ravel()),                           # over the 40 rotation betas
            (["prep_rot_mirror"], prep.ravel()), (["prep_rotations"], prep[:2].ravel())]
    for names, cols in sets:
        cols = cols[cols >= 0]; rows = {c: i for i, c in enumerate(cols)}
        splits = [s for n in names for s in des[n]]
        group = np.array([g for g, n in enumerate(names) for _ in des[n]])
        out = np.empty((len(xyz), len(names)))
        _searchlight(B[cols], index, xyz, SPHERE, *_pack(splits, rows), group, out)
        for g, n in enumerate(names):
            maps[n] = np.zeros(mask.shape, np.float32); maps[n][mask] = out[:, g]
    for c, name in enumerate(CONTEXTS) if four else []:
        d, k = np.nonzero(era[c] >= 0); out = np.empty(len(xyz))
        _searchlight4(B[era[c][d, k]], d, k, index, xyz, SPHERE, out)
        maps["four_" + name] = np.zeros(mask.shape, np.float32); maps["four_" + name][mask] = out
    return maps
E
echo ok; date -u
```

```
ok
Fri Jan  1 18:15:03 UTC 2027
```

**Agent**

Now I'm checking the pieces in parallel: my SVM against scikit-learn's libsvm, the decoding designs against the paper's pair lists, and timed preprocessing on sub-01.

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > t1.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time
from sklearn.svm import SVC
r=np.random.default_rng(0);bad=0;N=3000;dm=0
for q in range(N):
  n=r.choice([8,10]);X=r.random((n+4,123));y=np.r_[np.ones(n//2),-np.ones(n//2)];X[:n//2]+=r.choice([0,.1,.3])
  K=X@X.T;a=np.empty(n);G=np.empty(n);rho=song._svm(K[:n,:n].copy(),y,n,1.,a,G);f=K[n:,:n]@(a*y)-rho
  m=SVC(C=1,kernel='precomputed').fit(K[:n,:n],y);g=m.decision_function(K[n:,:n]);bad+=((f>0)!=(g>0)).sum();dm=max(dm,abs(f-g).max())
print('sign mismatches',bad,'of',4*N,'max diff',dm)
K=np.array(K[:n,:n]);t=time.time()
@song.nb.njit
def loop(K,y,n,a,G,m):
  s=0.
  for i in range(m): s+=song._svm(K,y,n,1.,a,G)
  return s
loop(K,y,n,a,G,1);t=time.time();loop(K,y,n,a,G,200000);print('us per svm',(time.time()-t)*5)
era=np.arange(60).reshape(3,4,5);prep=np.arange(15).reshape(3,5)
d=song.designs(era,prep);print({k:len(v) for k,v in d.items()})
# compare with the code's matrices: order of contexts +90,-90,mirror; L,R,U,D
def cs(tr,te):return (frozenset(range(*tr)),frozenset(range(*te)))
vis=[((0,10),(40,50)),((20,30),(40,50)),((40,50),(0,10)),((40,50),(20,30)),((10,20),(50,60)),((30,40),(50,60)),((50,60),(10,20)),((50,60),(30,40)),((0,10),(20,30)),((20,30),(0,10)),((10,20),(30,40)),((30,40),(10,20))]
mine={(frozenset(a),frozenset(b)) for a,_,b,_ in d['visual']};print('visual equal',mine=={cs(*x) for x in vis})
mov=[((0,10),(50,60)),((20,30),(50,60)),((50,60),(0,10)),((50,60),(20,30)),((10,20),(40,50)),((30,40),(40,50)),((40,50),(10,20)),((40,50),(30,40)),((0,10),(20,30)),((20,30),(0,10)),((10,20),(30,40)),((30,40),(10,20))]
mine={(frozenset(a),frozenset(b)) for a,_,b,_ in d['movement']};print('movement equal',mine=={cs(*x) for x in mov})
lab=[2,1,3,4,1,2,4,3,4,3,1,2]  # code's movement labels
ok=True
for a,la,b,lb in d['movement']:
  m={};
  for i,l in list(zip(a,la))+list(zip(b,lb)): m.setdefault(l,set()).add(lab[i//5])
  ok&=all(len(v)==1 for v in m.values()) and m[1]!=m[-1]
print('movement labels consistent',ok)
E
python t1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > t2.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time,resource,json
T=time.time()
def tick(m):
  global T;print(f'{m}: {time.time()-T:.1f}s  rss {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f}GB',flush=True);T=time.time()
s=1;fl=song.file_table();tick('files')
bold,A=song.read_bold(fl.url[song.func_name(s,'bold.nii.gz')]);tick('bold');print(bold.shape,A)
M,p=song.realign(bold,A);tick('realign')
print('range mm',np.ptp(p[:,:3],0),'deg',np.degrees(np.ptp(p[:,3:],0)))
mean=bold.mean(3);reg=mean>mean.mean()*.5
from scipy import ndimage as ni
reg=ni.binary_dilation(ni.binary_fill_holes(mean>mean.mean()/8*4),iterations=2);print('region',reg.sum(),(mean>mean.mean()/8).sum())
Y=song.reslice(bold,A,M,reg);tick('reslice')
js=song.get(fl.url[song.func_name(s,'bold.json')]).json()
sd0=Y.std(1).mean()
z=np.argwhere(reg)[:,2];Y=song.slice_timing(Y,z,js['SliceTiming']);tick('stc');print(sd0,Y.std(1).mean())
np.savez(f'{__import__("os").environ["TMPDIR"]}/dev1.npz',Y=Y,reg=reg,A=A,p=p,mean=mean)
E
python t2.py
```

```
sign mismatches 1 of 12000 max diff 0.0009355501523677923
us per svm 0.4567277431488037
{'visual': 12, 'movement': 12, 'rotations_all': 8, 'rotations_cv': 40, 'rot_mirror_all': 16, 'rot_mirror_cv': 80, 'prep_rotations': 5, 'prep_rot_mirror': 10}
visual equal True
movement equal True
movement labels consistent False
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > t3.py <<'E'
import os
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time,ants
T=time.time()
def tick(m):
  global T;print(f'{m}: {time.time()-T:.1f}s',flush=True);T=time.time()
def to(a,A):
  B=np.diag([-1,-1,1,1.])@A;sp=np.linalg.norm(B[:3,:3],axis=0)
  return ants.from_numpy(np.asarray(a,np.float32),origin=list(B[:3,3]),spacing=list(sp),direction=B[:3,:3]/sp)
fl=song.file_table();s=1
t1,At=song.read_nifti(fl.url[f'sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz']);tick('t1')
tp,Ap=song.read_nifti(song.TEMPLATEFLOW+'T1w.nii.gz');tb,_=song.read_nifti(song.TEMPLATEFLOW+'desc-brain_mask.nii.gz');tick('tpl')
print(t1.shape,t1.min(),t1.max(),tp.shape,tp.max())
T1=to(t1,At);T1=ants.iMath_truncate_intensity(T1,.005,.995) if hasattr(ants,'iMath_truncate_intensity') else T1
t2=ants.resample_image(T1,(2,2,2),False,0);n4=ants.n4_bias_field_correction(t2,shrink_factor=2);tick('n4')
TP=to(tp,Ap);TB=to(tb,Ap)
r=ants.registration(TP,n4,'SyN',reg_iterations=(40,20,0),aff_metric='mattes',syn_metric='mattes',random_seed=1);tick('head syn')
bm=ants.apply_transforms(n4,TB,r['invtransforms'],whichtoinvert=[True,False],interpolator='nearestNeighbor');tick('mask')
r2=ants.registration(ants.mask_image(TP,TB),ants.mask_image(n4,bm),'SyN',reg_iterations=(60,40,20),syn_metric='CC',syn_sampling=2,random_seed=1);tick('brain syn')
w=r2['warpedmovout'].numpy();np.savez('dev_t1.npz',w=w,tp=tp*tb,n4=n4.numpy(),bm=bm.numpy(),w0=r['warpedmovout'].numpy());
m=tb>0;print('corr head-then-brain',np.corrcoef(w[m],tp[m])[0,1],'first pass',np.corrcoef(r['warpedmovout'].numpy()[m],tp[m])[0,1])
E
python t3.py
```

```
files: 0.2s  rss 0.21GB
bold: 4.9s  rss 0.66GB
(64, 64, 41, 1360) [[-2.99998879e+00  2.14117193e-07  9.82736517e-03  9.55204086e+01]
 [-9.17734229e-04  2.98109460e+00 -4.03517753e-01 -9.73737030e+01]
 [ 8.13788641e-03  3.36266041e-01  3.57730007e+00 -3.78825836e+01]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]]
realign: 2.4s  rss 0.72GB
range mm [1.67700752 1.84981819 2.62737151] deg [3.32706443 1.24174331 1.60193755]
region 78831 98453
reslice: 6.5s  rss 1.14GB
stc: 1.2s  rss 1.56GB
20.292095 20.289677
Shell cwd was reset to
```

```
t1: 1.3s
tpl: 0.7s
(176, 256, 256) 0.0 1535.9999996423721 (91, 109, 91) 9968
n4: 78.7s
head syn: 8.0s
mask: 0.1s
brain syn: 168.4s
corr head-then-brain 0.8454588711632979 first pass 0.7108885524536264
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; H=entries/song-2023/song.py
python - <<'E'
p='entries/song-2023/song.py'
s=open(p).read()
s=s.replace("hand = {P90: [D, U, L, R], N90: [U, D, R, L], MIR: [R, L, U, D]}","hand = {P90: [U, D, R, L], N90: [D, U, L, R], MIR: [R, L, U, D]}")
open(p,'w').write(s)
E
cat > t3b.py <<'E'
import os,sys
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1'
sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time,ants
mode=sys.argv[1];s=int(sys.argv[2])
def to(a,A):
  B=np.diag([-1,-1,1,1.])@A;sp=np.linalg.norm(B[:3,:3],axis=0)
  return ants.from_numpy(np.asarray(a,np.float32),origin=list(B[:3,3]),spacing=list(sp),direction=B[:3,:3]/sp)
fl=song.file_table()
t1,At=song.read_nifti(fl.url[f'sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz'])
tp,Ap=song.read_nifti(song.TEMPLATEFLOW+'T1w.nii.gz');tb,_=song.read_nifti(song.TEMPLATEFLOW+'desc-brain_mask.nii.gz')
t0=time.time()
t1=np.clip(t1,0,np.percentile(t1,99.7));T1=to(t1,At);t2=ants.resample_image(T1,(2,2,2),False,0);TP=to(tp,Ap);TB=to(tb,Ap)
if 'n' in mode:
  t2=ants.n4_bias_field_correction(t2,shrink_factor=4,convergence={'iters':[20,20,10],'tol':1e-4})
a=time.time()
r=ants.registration(TP,t2,'SyN',reg_iterations=(40,20,0),syn_metric='mattes',random_seed=1)
bm=ants.apply_transforms(t2,TB,r['invtransforms'],whichtoinvert=[True,False],interpolator='nearestNeighbor');b=time.time()
kw=dict(syn_metric='mattes') if 'm' in mode else dict(syn_metric='CC',syn_sampling=2)
it=(60,40,10) if 'm' in mode else (60,30,0)
r2=ants.registration(ants.mask_image(TP,TB),ants.mask_image(t2,bm),'SyN',reg_iterations=it,random_seed=1,**kw);c=time.time()
m=tb>0;f=lambda q:np.corrcoef(q['warpedmovout'].numpy()[m],tp[m])[0,1]
print(mode,s,'prep %.0f head %.0f brain %.0f'%(a-t0,b-a,c-b),'corr',round(f(r),3),round(f(r2),3),flush=True)
np.savez(f'dev_t1_{mode}_{s}.npz',w=r2['warpedmovout'].numpy(),tp=tp*tb,bm=bm.numpy(),n4=t2.numpy())
E
python t1.py & python t3b.py m 1 & python t3b.py nm 1 & python t3b.py c 1 & wait
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > v1.py <<'E'
import numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,sys
fs=sys.argv[2:];F,ax=plt.subplots(len(fs)+1,5,figsize=(13,2.7*(len(fs)+1)))
d0=np.load(fs[0]);rows=[('template',d0['tp'])]+[(f,np.load(f)['w']) for f in fs]
for i,(n,v) in enumerate(rows):
  for j,(a,k) in enumerate([(2,20),(2,38),(2,55),(0,45),(1,45)]):
    sl=np.take(v,k,a).T;ax[i,j].imshow(sl,cmap='gray',origin='lower',vmax=np.percentile(v[v>0],99));ax[i,j].contour(np.take(d0['tp'],k,a).T>4500,[.5],colors='r',linewidths=.4);ax[i,j].axis('off')
  ax[i,0].set_title(n,fontsize=8)
plt.tight_layout();plt.savefig(sys.argv[1],dpi=70)
E
python v1.py v1.png dev_t1_m_1.npz dev_t1_nm_1.npz dev_t1_c_1.npz
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v1.png"
}
```

```
sign mismatches 1 of 12000 max diff 0.0009355501523677923
us per svm 0.9440708160400391
{'visual': 12, 'movement': 12, 'rotations_all': 8, 'rotations_cv': 40, 'rot_mirror_all': 16, 'rot_mirror_cv': 80, 'prep_rotations': 5, 'prep_rot_mirror': 10}
visual equal True
movement equal True
movement labels consistent True
c 1 prep 1 head 11 brain 26 corr 0.68 0.782
m 1 prep 1 head 11 brain 28 corr 0.679 0.772
nm 1 prep 3 head 9 brain 29 corr 0.682 0.786
Shell cwd was reset to
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat >> entries/song-2023/song.py <<'E'


# --- P: normalisation ---------------------------------------------------------------------------------

GRID_SHAPE = (79, 95, 78)                                 # P: bounding box -78 -112 -70 to 78 76 85, 2 mm
GRID = np.array([[2, 0, 0, -78], [0, 2, 0, -112], [0, 0, 2, -70], [0, 0, 0, 1.]])


def grid_points():
    return np.stack(np.meshgrid(*map(np.arange, GRID_SHAPE), indexing="ij"), -1) @ GRID[:3, :3].T + GRID[:3, 3]


def on_grid(vol, A, order=0):
    """A volume in MNI space resampled to the analysis grid."""
    p = (grid_points() - A[:3, 3]) @ np.linalg.inv(A[:3, :3]).T
    return ndimage.map_coordinates(vol, np.moveaxis(p, -1, 0), order=order, mode="constant")


def _ants(a, A):
    import ants
    B = np.diag([-1, -1, 1, 1.]) @ A; h = np.linalg.norm(B[:3, :3], axis=0)
    return ants.from_numpy(np.asarray(a, np.float32), origin=list(B[:3, 3]), spacing=list(h), direction=B[:3, :3] / h)


def normalise(t1, At, mean, Ab, tpl, Atp, tpl_mask):
    """Where each point of the MNI grid lies in the functional image, in voxels: (3, x, y, z).
    DIFFERS: ANTs in place of SPM12's unified segmentation. Bias correction, affine and SyN registration of the
    head to the MNI152NLin6Asym T1 template (the space of the FSL atlases), the template's brain mask carried back,
    the same registration of the brain alone, and a rigid registration of the mean functional image to the T1
    image by mutual information, all at 2 mm."""
    import ants
    head = ants.resample_image(_ants(np.clip(t1, 0, np.percentile(t1, 99.7)), At), (2, 2, 2), False, 0)
    head = ants.n4_bias_field_correction(head, shrink_factor=4, convergence={"iters": [20, 20, 10], "tol": 1e-4})
    T, TM = _ants(tpl, Atp), _ants(tpl_mask, Atp)
    r = ants.registration(T, head, "SyN", reg_iterations=(40, 20, 0), syn_metric="mattes", random_seed=1)
    bm = ants.apply_transforms(head, TM, r["invtransforms"], whichtoinvert=[True, False], interpolator="nearestNeighbor")
    brain = ants.mask_image(head, bm)
    r2 = ants.registration(ants.mask_image(T, TM), brain, "SyN", reg_iterations=(60, 40, 10), syn_metric="mattes", random_seed=1)
    e = ants.registration(brain, _ants(mean, Ab), "Rigid", aff_metric="mattes", random_seed=1)
    # coordinate images: LPS position in T1 space, pulled back to the grid by the template-to-T1 warp
    B = np.array([[4, 0, 0, -160], [0, 4, 0, -200], [0, 0, 4, -200], [0, 0, 0, 1.]])
    xyz = np.stack(np.meshgrid(*[np.arange(n) for n in (81, 101, 101)], indexing="ij"), -1) @ B[:3, :3].T + B[:3, 3]
    grid = _ants(np.zeros(GRID_SHAPE), GRID)
    p = np.stack([ants.apply_transforms(grid, _ants(xyz[..., d] * (-1 if d < 2 else 1), B), r2["fwdtransforms"]).numpy()
                  for d in range(3)], -1)
    tx = ants.read_transform(e["fwdtransforms"][0]); q = np.asarray(tx.parameters); c = np.asarray(tx.fixed_parameters)
    p = (p - c) @ q[:9].reshape(3, 3).T + c + q[9:12]                       # T1 to functional, LPS
    p = p * [-1, -1, 1]
    for f in {*r["fwdtransforms"], *r["invtransforms"], *r2["fwdtransforms"], *r2["invtransforms"], *e["fwdtransforms"]}:
        if os.path.exists(f):
            os.remove(f)
    m = tpl_mask > 0
    quality = np.corrcoef(r2["warpedmovout"].numpy()[m], tpl[m])[0, 1]
    vox = (p - Ab[:3, 3]) @ np.linalg.inv(Ab[:3, :3]).T
    return np.moveaxis(vox, -1, 0).astype(np.float32), quality


def warp(vol, coords, order=4):
    """P and D: 4th degree B-spline, as the code's normalise step; zero outside the image."""
    return ndimage.map_coordinates(np.asarray(vol, np.float32), coords, order=order, mode="constant").astype(np.float32)


def smooth8(v):
    return ndimage.gaussian_filter(v, 8 / 2.3548 / 2, mode="constant", truncate=3.5)


# --- one subject --------------------------------------------------------------------------------------

def process(s, outliers, url_bold, url_json, url_t1, url_events, template, four=True, clock=True):
    """Everything from the raw images of one subject to the maps in MNI space. outliers maps the name of an
    outlier-trial rule to a (15, 17) array; the first is the main one, and only it gets the four-direction maps
    and the context-switch variant of G1."""
    times = np.array(get(url_json).json()["SliceTiming"])
    ev = pd.read_csv(io.StringIO(get(url_events).text), sep="\t")
    bold, A = read_bold(url_bold); n = bold.shape[3]
    vox = np.linalg.norm(A[:3, :3], axis=0)
    T, params = realign(bold, A)
    mean = bold.mean(3); g0 = mean.mean()
    region = ndimage.binary_dilation(ndimage.binary_fill_holes(mean > g0 / 2), iterations=2)
    Y = reslice(bold, A, T, region); z = np.argwhere(region)[:, 2]
    del bold
    Y = slice_timing(Y, z, times)
    g = Y[mean[region] > g0 / 2].mean(0)
    bad, fd, zg = outlier_scans(g, params)
    conf = confounds(params, bad)
    Y *= np.float32(100 / g.mean()); gn = g * 100 / g.mean()
    vol = np.zeros(region.shape, np.float32); S = np.empty_like(Y); keep = np.ones(len(Y), bool)
    for t in range(n):                                  # P: 2 mm smoothing for decoding
        vol[region] = Y[:, t]; S[:, t] = _smooth(vol, 2, vox)[region]
        keep &= S[:, t] > 0.8 * gn[t]                   # code: mthresh 0.8, SPM's implicit first-level mask
    mask = np.zeros(region.shape, bool); mask[region] = keep
    mean3 = np.zeros(region.shape, np.float32); mean3[region] = Y.mean(1)
    t1, At = read_nifti(url_t1)
    coords, quality = normalise(t1, At, mean3, A, *template)
    wmean = warp(mean3, coords)
    res = {"subject": s, "params": params, "fd": fd, "bad": bad, "zg": zg, "quality": quality, "n": n,
           "mask_voxels": int(mask.sum()), "mean": wmean, "mask1": smooth8(wmean) > 80, "slice_times": times,
           "wmask": warp(mask, coords, 0) > 0.5, "maps": {}, "con": {}, "rho": {}, "empty": {}}
    if clock:                                           # lag check: task fit with the events shifted in time
        idx = np.flatnonzero(keep)[::20]; y = S[idx] - S[idx].mean(1, keepdims=True)
        D = np.column_stack([cosines(n), conf, np.ones(n)]); Q = np.linalg.qr(D)[0].astype(np.float32); y = y - (y @ Q) @ Q.T
        res["lags"] = np.arange(-12, 12.1, 1.0); res["lag_r2"] = []
        for lag in res["lags"]:
            e2 = ev.assign(onset=ev.onset + lag); X = model_g1(e2, outliers[next(iter(outliers))], n)[:, :6]
            q = np.linalg.qr(X - Q @ (Q.T @ X))[0].astype(np.float32)
            res["lag_r2"].append(float((((y @ q) ** 2).sum(1) / (y ** 2).sum(1)).mean()))
    for k, (rule, out) in enumerate(outliers.items()):
        for name, sw in ([("main", False), ("switch", True)] if k == 0 else [("main", False)]):
            X = model_g1(ev, out, n, sw)
            b, rho, nsel = fit_glm(Y, X, conf, keep, 6)
            for j, c in enumerate(CONTEXTS + ["preparation"]):
                vol[:] = 0; vol[region] = b[:, j]
                res["con"][rule, name, c] = warp(vol, coords)
            res["rho"][rule, name] = rho
        X, era, prep = model_g2(ev, out, n)
        b, rho, nsel = fit_glm(S, X, conf, keep, X.shape[1])
        res["rho"][rule, "g2"] = rho; res["empty"][rule] = int((era < 0).sum())
        betas = np.zeros((X.shape[1], *region.shape), np.float32); betas[:, region] = b.T
        for name, m in decode(betas, mask, era, prep, four and k == 0).items():
            res["maps"][rule, name] = warp(m, coords)
    return res
E
cd $TMPDIR; . dev/v/bin/activate; cat > t4.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time,pickle,resource,cProfile,pstats
s=int(sys.argv[1]);fl=song.file_table();tp,Ap=song.read_nifti(song.TEMPLATEFLOW+'T1w.nii.gz');tb,_=song.read_nifti(song.TEMPLATEFLOW+'desc-brain_mask.nii.gz')
raw=song.read_raw(fl,song.raw_names(fl,2)[s-1])
out={r:np.array([[song.outlier_trial(raw['points'][b,t],2,r) and (r=='main' or t<15) for t in range(17)] for b in range(15)]) for r in('main','code')}
print({k:v.sum() for k,v in out.items()},flush=True)
t=time.time();pr=cProfile.Profile();pr.enable()
r=song.process(s,out,fl.url[song.func_name(s,'bold.nii.gz')],fl.url[song.func_name(s,'bold.json')],fl.url[f'sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz'],fl.url[song.func_name(s,'events.tsv')],(tp,Ap,tb))
pr.disable();print('total',time.time()-t,'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(r,open(f'r{s}.pkl','wb'))
pstats.Stats(pr).sort_stats('cumtime').print_stats(r'song\.py|ants|linalg',22)
print(r['mask_voxels'],r['bad'].sum(),r['quality'],r['rho'],r['empty'],r['fd'].max());print(dict(zip(r['lags'],np.round(r['lag_r2'],4))))
for k,m in r['maps'].items(): print(k,round(float(m[r['wmask']].mean()),4),round(float(np.percentile(m[r['wmask']],99)),3))
E
python t4.py 1
```

```
{'main': np.int64(36), 'code': np.int64(10)}
total 96.77868556976318 rss 1.923256
         16580246 function calls (15947228 primitive calls) in 96.764 seconds

   Ordered by: cumulative time
   List reduced from 9030 to 284 due to restriction <'song\\.py|ants|linalg'>
   List reduced from 284 to 22 due to restriction <22>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.876    0.876   96.772   96.772 entries/song-2023/song.py:716(process)
        1    0.033    0.033   36.085   36.085 entries/song-2023/song.py:672(normalise)
        2   27.507   13.754   31.390   15.695 entries/song-2023/song.py:627(decode)
        3   31.299   10.433   31.329   10.443 /tmp/claude-1001/dev/v/lib/python3.13/site-packages/ants/registration/registration.py:20(registration)
        1    3.140    3.140    6.784    6.784 entries/song-2023/song.py:254(reslice)
        5    1.166    0.233    5.439    1.088 entries/song-2023/song.py:379(fit_glm)
        1    0.037    0.037    4.976    4.976 entries/song-2023/song.py:102(read_bold)
       33    0.001    0.000    4.422    0.134 entries/song-2023/song.py:705(warp)
        1    0.845    0.845    2.756    2.756 entries/song-2023/song.py:218(realign)
        5    1.678    0.336    2.702    0.540 entries/song-2023/song.py:360(_reml_ar1)
        1    2.505    2.505    2.510    2.510 /tmp/claude-1001/dev/v/lib/python3.13/site-packages/ants/ops/bias_correction.py:163(n4_bias_field_correction)
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > v2.py <<'E'
import numpy as np,pickle,sys,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,'entries/song-2023');import song
tp,Ap=song.read_nifti(song.TEMPLATEFLOW+'T1w.nii.gz');tb,_=song.read_nifti(song.TEMPLATEFLOW+'desc-brain_mask.nii.gz');g=song.on_grid((tp*tb).astype(np.float32),Ap,1);gb=song.on_grid(tb.astype(np.float32),Ap)
ss=[int(x) for x in sys.argv[2:]];F,ax=plt.subplots(len(ss),5,figsize=(11,2.1*len(ss)),squeeze=False)
for i,s in enumerate(ss):
  m=pickle.load(open(f'r{s}.pkl','rb'))
  for j,(a,k) in enumerate([(2,18),(2,36),(2,58),(0,41),(1,45)]):
    ax[i,j].imshow(np.take(m['mean'],k,a).T,cmap='gray',origin='lower',vmin=0,vmax=170);ax[i,j].contour(np.take(gb,k,a).T,[.5],colors='r',linewidths=.6);ax[i,j].contour(np.take(g,k,a).T>5500,[.5],colors='y',linewidths=.3);ax[i,j].contour(np.take(m['wmask'],k,a).T,[.5],colors='c',linewidths=.5);ax[i,j].axis('off')
  ax[i,0].set_title(f'sub-{s:02d}',fontsize=7)
plt.tight_layout(pad=.2);plt.savefig(sys.argv[1],dpi=75)
E
python v2.py v2.png 1
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v2.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent**

Alignment is good: the red template outline follows the brain edge. I'm adding the group statistics (TFCE, permutations, random-field cluster inference, regions) while the 22-subject run goes.

**Agent calls Bash**

```bash
cat >> entries/song-2023/song.py <<'E'


# --- T: group tests -----------------------------------------------------------------------------------

@nb.njit(cache=True)
def _order(v):
    """Indices of v (positive float32) in descending order, by radix sort."""
    n = len(v); k = np.empty(n, np.uint32); b = v.view(np.uint32)
    for i in range(n):
        k[i] = ~b[i]
    a = np.arange(n).astype(np.int32); c = np.empty(n, np.int32)
    for sh in (0, 11, 22):
        cnt = np.zeros(2049, np.int64)
        for i in range(n):
            cnt[((k[a[i]] >> np.uint32(sh)) & np.uint32(2047)) + 1] += 1
        for i in range(2048):
            cnt[i + 1] += cnt[i]
        for i in range(n):
            q = (k[a[i]] >> np.uint32(sh)) & np.uint32(2047)
            c[cnt[q]] = a[i]; cnt[q] += 1
        a, c = c, a
    return a


@nb.njit(cache=True)
def tfce(t, nbr):
    """Threshold-free cluster enhancement of the positive part of t (Smith and Nichols 2009; E = 0.5, H = 2),
    integrated exactly over height. nbr: (voxels, 6) face neighbours within the mask, -1 for none."""
    n = len(t); out = np.zeros(n); pos = np.flatnonzero(t > 0)
    o = _order(t[pos].astype(np.float32))
    parent = -np.ones(n, np.int32); size = np.ones(n, np.int32); acc = np.zeros(n); h3 = np.zeros(n)
    root = np.empty(6, np.int32)
    for q in range(len(o)):
        v = pos[o[q]]; h = float(t[v]) ** 3
        parent[v] = v; h3[v] = h; r = np.int32(v)
        for d in range(6):
            u = nbr[v, d]
            if u < 0 or parent[u] < 0:
                continue
            while parent[u] != u:
                u = parent[u]
            if u == r:
                continue
            acc[u] += np.sqrt(size[u]) * (h3[u] - h); h3[u] = h
            if size[u] < size[r]:
                u, r = r, u
            acc[r] -= acc[u]; 
            acc[u] = -acc[r] if False else acc[u] - acc[r] - acc[u]
            acc[r] += 0.0
            parent[r] = u; size[u] += size[r]; r = u
    return out


E
python3 - <<'E'
p='entries/song-2023/song.py'
s=open(p).read()
i=s.index("            acc[u] += np.sqrt(size[u]) * (h3[u] - h); h3[u] = h\n")
s=s[:i]+'''            acc[u] += np.sqrt(size[u]) * (h3[u] - h); h3[u] = h      # bring the older cluster down to h
            if size[u] < size[r]:
                u, r = r, u
            parent[r] = u; acc[r] -= acc[u]; size[u] += size[r]; r = u
    for q in range(len(o)):
        v = pos[o[q]]
        if parent[v] == v:
            acc[v] += np.sqrt(size[v]) * h3[v]
    for q in range(len(o)):
        v = pos[o[q]]; u = v; s = acc[v]
        while parent[u] != u:
            u = parent[u]; s += acc[u]
        out[v] = s / 3
    return out


def face_neighbours(mask):
    """Face neighbours of every voxel of mask, the default neighbourhood of FSL's randomise for volumes."""
    ix = -np.ones(np.array(mask.shape) + 2, np.int32); q = np.argwhere(mask) + 1; ix[tuple(q.T)] = np.arange(len(q))
    return np.stack([ix[tuple((q + d).T)] for d in np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])], 1)


class Model:
    """A one-sided t-test of one regressor x beside the covariates Z (possibly none), at every voxel.
    how: "flip" for a test of the constant (sign flips), "freedman-lane" or "draper-stoneman" for a regressor."""

    def __init__(self, Y, x, Z=None, how="flip", sign=1):
        n = len(x); x = np.asarray(x, float); Z = np.zeros((n, 0)) if Z is None else np.asarray(Z, float).reshape(n, -1)
        self.Q = np.linalg.qr(Z)[0] if Z.shape[1] else Z
        self.x, self.n, self.how, self.sign = x, n, how, sign
        self.df = n - 1 - Z.shape[1]
        R = np.eye(n) - self.Q @ self.Q.T
        self.R = R; self.Y = (R @ Y).astype(np.float32)               # residuals of the model without x
        self.ss = (self.Y ** 2).sum(0)

    def t(self, rng=None):
        Y, n = self.Y, self.n; x = self.x; Q = self.Q; lost = 0.0
        if rng is not None and self.how == "draper-stoneman":
            x = x[rng.permutation(n)]
        x = self.R @ x; x = x / np.linalg.norm(x)
        if rng is not None and self.how != "draper-stoneman":          # x'PY = (P'x)'Y
            if self.how == "flip":
                f = rng.integers(0, 2, n) * 2 - 1; x = f * x; Q = f[:, None] * Q
            else:
                p = np.argsort(rng.permutation(n)); x = x[p]; Q = Q[p]
            if Q.shape[1]:
                lost = ((Q.T.astype(np.float32) @ Y) ** 2).sum(0)
        b = x.astype(np.float32) @ Y
        return self.sign * b * np.sqrt(self.df / np.maximum(self.ss - lost - b * b, 1e-20)).astype(np.float32)


def _permute(args):
    model, nbr, seed, n_perm, obs, skip = args
    rng = np.random.default_rng(seed); top = np.empty(n_perm); count = np.zeros(len(obs), np.int32)
    for i in range(n_perm):
        e = tfce(model.t(rng), nbr); top[i] = e.max(); count += e >= obs
    return top, count


def tfce_test(model, nbr, seed, n_perm=5000):
    """T: familywise p from the maximum TFCE over permutations, and the voxelwise uncorrected permutation p."""
    obs = tfce(model.t(), nbr)
    top, count = _permute((model, nbr, seed, n_perm, obs, 0))
    return {"fwe": (1 + (top[:, None] >= obs[None, np.argsort(obs)[::-1][:1]]).sum(0))[0] / (n_perm + 1),
            "limit": np.sort(top)[::-1][int(np.floor(0.05 * (n_perm + 1))) - 1],
            "top": top, "obs": obs, "unc": (1 + count) / (n_perm + 1)}


def fdr_bh(p):
    """Benjamini-Hochberg q values."""
    o = np.argsort(p); q = p[o] * len(p) / np.arange(1, len(p) + 1)
    r = np.empty(len(p)); r[o] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return r


def cluster_rft(Y, x, Z, mask, p_voxel=0.001):
    """SPM12's cluster-level inference for a one-sided t-test: clusters (18-neighbour) at p_voxel uncorrected, and
    their familywise p by random-field theory (spm_est_smoothness, spm_resels_vol, spm_P_RF). Returns the t map,
    the map of voxels in clusters with pFWE < 0.05, and a table of clusters."""
    X = np.column_stack([x] + ([] if Z is None else [Z])); n = len(X); df = n - X.shape[1]
    P = np.linalg.pinv(X); b = P @ Y; e = Y - X @ b; rss = (e ** 2).sum(0)
    t = b[0] / np.sqrt(np.maximum(rss, 1e-20) / df * (P @ P.T)[0, 0])
    u = np.zeros((n, *mask.shape), np.float32); u[:, mask] = e / np.sqrt(np.maximum(rss, 1e-20))
    G, ok = [], mask.copy()
    for d in range(3):
        m2 = np.roll(mask, -1, d); ok &= m2; G.append(np.roll(u, -1, d + 1) - u)
    L = np.array([[(G[i][:, ok] * G[j][:, ok]).sum(0) for j in range(3)] for i in range(3)])
    rpv = np.sqrt(np.clip(np.linalg.det(np.moveaxis(L, -1, 0)), 0, None) / (4 * np.log(2)) ** 3).mean()
    fw = np.sqrt(4 * np.log(2) / np.array([L[i, i].mean() for i in range(3)])); fw *= (1 / (rpv * fw.prod())) ** (1 / 3)
    m = mask; c = lambda *ax: int(np.logical_and.reduce([np.roll(m, [-a for a in s], (0, 1, 2)) for s in ax]).sum())
    O = (0, 0, 0); ex, ey, ez = (1, 0, 0), (0, 1, 0), (0, 0, 1); xy, xz, yz, al = (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)
    p0 = int(m.sum()); Ex, Ey, Ez = c(O, ex), c(O, ey), c(O, ez)
    Fxy, Fxz, Fyz = c(O, ex, ey, xy), c(O, ex, ez, xz), c(O, ey, ez, yz); C = c(O, ex, ey, ez, xy, xz, yz, al)
    rx, ry, rz = 1 / fw
    R = np.array([p0 - (Ex + Ey + Ez) + (Fxy + Fxz + Fyz) - C,
                  (Ex - Fxy - Fxz + C) * rx + (Ey - Fxy - Fyz + C) * ry + (Ez - Fxz - Fyz + C) * rz,
                  (Fxy - C) * rx * ry + (Fxz - C) * rx * rz + (Fyz - C) * ry * rz, C * rx * ry * rz])
    h = stats.t.isf(p_voxel, df); a = 4 * np.log(2); k = (1 + h * h / df) ** ((1 - df) / 2)
    ec = np.array([p_voxel, a ** .5 / (2 * np.pi) * k,
                   a / (2 * np.pi) ** 1.5 * np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2)) / np.sqrt(df / 2) * h * k,
                   a ** 1.5 / (2 * np.pi) ** 2 * k * ((df - 1) * h * h / df - 1)])
    em = R * ec; beta = (special.gamma(2.5) / (ec[0] * R[3] / em[3])) ** (2 / 3)
    T = np.zeros(mask.shape, np.float32); T[mask] = t
    lab, nc = ndimage.label(T > h, ndimage.generate_binary_structure(3, 2)); size = np.bincount(lab.ravel())[1:]
    p = 1 - np.exp(-em.sum() * np.exp(-beta * (size * rpv) ** (2 / 3)))
    sig = np.isin(lab, np.flatnonzero(p < 0.05) + 1)
    return T, sig, pd.DataFrame({"voxels": size, "p_fwe": p}).sort_values("voxels", ascending=False), fw * 2


# --- R: regions ---------------------------------------------------------------------------------------

def template():
    """The MNI152NLin6Asym T1 template and brain mask at 2 mm (TemplateFlow), with the versions read."""
    out = []
    for k in ("T1w.nii.gz", "desc-brain_mask.nii.gz"):
        r = get(TEMPLATEFLOW + k); TEMPLATE_VERSIONS[k] = r.headers.get("x-amz-version-id")
        im = nib.Nifti1Image.from_bytes(zlib.decompress(r.content, 31)); out.append((np.asarray(im.dataobj), im.affine))
    return out[0][0], out[0][1], out[1][0]


def icv_mask():
    """T: SPM12's intracranial mask, the explicit mask of the code's group models."""
    return on_grid(*read_nifti(SPM + "tpm/mask_ICV.nii")) > 0


def _analyze(stem):
    """An Analyze image pair (.hdr, .img)."""
    fm = nib.Spm99AnalyzeImage.make_file_map({"header": io.BytesIO(get(stem + ".hdr").content), "image": io.BytesIO(get(stem + ".img").content)})
    im = nib.Spm99AnalyzeImage.from_file_map(fm); return np.asarray(im.dataobj), im.affine


def regions():
    """R: {atlas: {region: mask on the grid}}. "HO" is reading (a), CONN's atlas (Harvard-Oxford maximum
    probability maps with the AAL cerebellum); "AAL" is reading (b), with "HO" serving for the regions AAL lacks."""
    names = get(CONN + "rois/atlas.txt").text.strip().splitlines(); v = on_grid(*read_nifti(CONN + "rois/atlas.nii"))
    a_names = get(CONN + "utils/otherrois/aal.txt").text.strip().splitlines(); w = on_grid(*read_nifti(CONN + "utils/otherrois/aal.nii"))
    def pick(vol, labels, *keys):
        i = [k + 1 for k, l in enumerate(labels) if any(q.lower() in l.lower() for q in keys)]
        assert i, keys
        return np.isin(vol, i)
    h = lambda *k: pick(v, names, *k); a = lambda *k: pick(w, a_names, *k)
    HO = {"OP": h("Occipital Pole"), "LOC": h("Lateral Occipital Cortex"), "S1": h("Postcentral"), "M1": h("Precentral"),
          "SMA": h("Juxtapositional"), "SPL": h("Superior Parietal"), "SMG": h("Supramarginal"),
          "PPA": h("Superior Parietal", "Supramarginal", "Angular Gyrus", "Precuneous"), "precuneus": h("Precuneous"),
          "ACC": h("Cingulate Gyrus, anterior"), "SFG": h("Superior Frontal Gyrus"), "DLPFC": h("Middle Frontal Gyrus"),
          "IFG": h("Inferior Frontal Gyrus"), "MTG": h("Middle Temporal Gyrus"),
          "temporal": h("Superior Temporal Gyrus", "Middle Temporal Gyrus", "Inferior Temporal Gyrus"), "TP": h("Temporal Pole"),
          "BG": h("Caudate", "Putamen", "Pallidum"), "thalamus": h("Thalamus"), "hippocampus": h("Hippocampus"),
          "cerebellum": h("Cerebelum", "Vermis"), "FP": h("Frontal Pole")}
    HO["PM"] = HO["M1"]
    A = {**HO, "S1": a("Postcentral"), "M1": a("Precentral"), "PM": a("Precentral"), "SMA": a("Supp Motor"), "SPL": a("Parietal Sup"),
         "SMG": a("SupraMarginal"), "PPA": a("Parietal Sup", "Parietal Inf", "SupraMarginal", "Angular", "Precuneus"),
         "precuneus": a("Precuneus"), "ACC": a("Cingulum Ant"), "SFG": a("Frontal Sup L", "Frontal Sup R"),
         "DLPFC": a("Frontal Mid L", "Frontal Mid R"), "IFG": a("Frontal Inf Oper", "Frontal Inf Tri"),
         "MTG": a("Temporal Mid"), "temporal": a("Temporal Sup", "Temporal Mid", "Temporal Inf"), "TP": a("Temporal Pol"),
         "BG": a("Caudate", "Putamen", "Pallidum"), "thalamus": a("Thalamus"), "hippocampus": a("Hippocampus L", "Hippocampus R") & ~a("ParaHippocampal"),
         "cerebellum": a("Cerebelum", "Vermis")}
    ju = on_grid(*read_nifti(FSL + "Juelich/Juelich-maxprob-thr25-2mm.nii.gz")); x = grid_points()[..., 0]
    extra = {"PM_BA6": np.isin(ju, [91, 92]) & ~HO["SMA"] & (np.abs(x) > 10),         # labels 90 and 91, stored plus one
             "occipital": h("Occipital Pole", "Lateral Occipital", "Intracalcarine", "Cuneal", "Lingual", "Occipital Fusiform", "Supracalcarine"),
             "frontal": h("Frontal Pole", "Superior Frontal", "Middle Frontal", "Inferior Frontal", "Precentral", "Frontal Medial",
                          "Juxtapositional", "Subcallosal", "Paracingulate", "Frontal Orbital", "Frontal Operculum"),
             "labelled": v > 0}
    return {"HO": HO, "AAL": A}, extra, v, names
'''
open(p,'w').write(s)
E
cd $TMPDIR; . dev/v/bin/activate; cat > t5.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time
from scipy import ndimage as ni
r=np.random.default_rng(0)
m=np.ones((9,10,8),bool);m[0,0]=0;t=ni.gaussian_filter(r.normal(size=m.shape),1)[m].astype(np.float32);t/=t.std();nbr=song.face_neighbours(m)
e=song.tfce(t,nbr);H=4000;dh=t.max()/H;b=np.zeros(m.sum());V=np.zeros(m.shape)
V[m]=t
for k in range(H):
  h=(k+.5)*dh;l,_=ni.label(V>h);s=np.bincount(l.ravel());s[0]=0;b+=(np.sqrt(s[l])*h*h*dh)[m]
print('tfce exact vs brute max rel err',np.abs(e-b).max()/b.max())
ic=song.icv_mask();print('icv',ic.sum());nb_=song.face_neighbours(ic);Y=np.stack([ni.gaussian_filter(r.normal(size=ic.shape),1.7)[ic] for _ in range(22)]).astype(np.float32)
M=song.Model(Y,np.ones(22));tt=M.t();from scipy import stats
print('one-sample err',np.abs(tt-stats.ttest_1samp(Y.astype(float),0).statistic).max())
x=r.normal(size=22);z=r.normal(size=22);import numpy.linalg as L
def ols(Y,X,j):
  b=L.pinv(X)@Y;s=((Y-X@b)**2).sum(0)/(22-X.shape[1]);return b[j]/np.sqrt(s*L.inv(X.T@X)[j,j])
X=np.column_stack([x,np.ones(22),z]);Yd=Y.astype(float)
for how in('freedman-lane','draper-stoneman'):
  M=song.Model(Y,x,X[:,1:],how);p=np.random.default_rng(5).permutation(22);g=np.random.default_rng(5)
  Z=X[:,1:];R=np.eye(22)-Z@L.pinv(Z);ref=ols((R@Yd)[p],X,0) if how[0]=='f' else ols(Yd,np.column_stack([x[p],Z]),0)
  print(how,np.abs(M.t()-ols(Yd,X,0)).max(),np.abs(M.t(g)-ref).max())
a=time.time();[song.tfce(M.t(g),nb_) for _ in range(40)];print('ms per perm',(time.time()-a)*25)
S=[]
T,sig,tab,fw=song.cluster_rft(Yd,np.ones(22),None,ic);print('FWHM mm',fw,'expected',1.7*2.3548*2);print(tab.head(3))
RR,ex,v,names=song.regions();print({k:int(q.sum()) for k,q in RR['HO'].items()});print({k:int(q.sum()) for k,q in RR['AAL'].items()});print({k:int(q.sum()) for k,q in ex.items()})
E
python t5.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > all.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time,pickle
from concurrent.futures import ProcessPoolExecutor as P
import multiprocessing as mp
def run(s):
  t=time.time();fl=song.file_table();tp=song.template()
  raw=song.read_raw(fl,song.raw_names(fl,2)[s-1])
  out={r:np.array([[song.outlier_trial(raw['points'][b,t],2,r) and (r=='main' or t<15) for t in range(17)] for b in range(15)]) for r in('main','code')}
  r=song.process(s,out,fl.url[song.func_name(s,'bold.nii.gz')],fl.url[song.func_name(s,'bold.json')],fl.url[f'sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz'],fl.url[song.func_name(s,'events.tsv')],tp)
  r['outliers']=out;pickle.dump(r,open(f'r{s}.pkl','wb'))
  return f"{s} {time.time()-t:.0f}s out {out['main'].sum()}/{out['code'].sum()} empty {r['empty']} bad {r['bad'].sum()} fd {r['fd'].max():.2f} q {r['quality']:.3f} mask {r['mask_voxels']} lag {r['lags'][np.argmax(r['lag_r2'])]}"
if __name__=='__main__':
  t=time.time()
  with P(4,mp_context=mp.get_context('spawn')) as ex:
    for x in ex.map(run,song.ANALYSED): print(x,flush=True)
  print('all',time.time()-t)
E
python all.py; date -u
```

```
tfce exact vs brute max rel err 0.0002518295590089236
icv 235765
one-sample err 2.224667415617887e-06
freedman-lane 2.04450995333616e-06 1.6454301841051233e-06
draper-stoneman 2.04450995333616e-06 1.5238331760869528e-06
ms per perm 10.262590646743774
FWHM mm [8.20010864 8.23786228 8.24903121] expected 8.00632
    voxels     p_fwe
19      50  0.231774
29      40  0.413874
37      32  0.625335
{'OP': 5139, 'LOC': 13867, 'S1': 6890, 'M1': 8634, 'SMA': 1357, 'SPL': 2936, 'SMG': 4054, 'PPA': 15022, 'precuneus': 5613, 'ACC': 2593, 'SFG': 5511, 'DLPFC': 5667, 'IFG': 2657, 'MTG': 5625, 'temporal': 11099, 'TP': 4749, 'BG': 3299, 'thalamus': 2635, 'hippocampus': 1459, 'cerebellum': 22705, 'FP': 15007, 'PM': 8634}
{'OP': 5139, 'LOC': 13867, 'S1': 7698, 'M1': 6878, 'SMA': 4525, 'SPL': 4196, 'SMG': 3172, 'PPA': 20852, 'precuneus': 6831, 'ACC': 2712, 'SFG': 7600, 'DLPFC': 9761, 'IFG': 7007, 'MTG': 9356, 'temporal': 21592, 'TP': 4500, 'BG': 4479, 'thalamus': 2081, 'hippocampus': 1883, 'cerebellum': 24235, 'FP': 15007, 'PM': 6878}
{'PM_BA6': 6089, 'occipital': 28310, 'frontal': 47407, 'labelled': 165678}
Shell cwd was reset to
```

```
1 126s out 36/10 empty {'main': 0, 'code': 0} bad 24 fd 3.27 q 0.787 mask 32979 lag 0.0
2 141s out 26/4 empty {'main': 0, 'code': 0} bad 2 fd 0.79 q 0.792 mask 40024 lag 0.0
3 141s out 59/29 empty {'main': 1, 'code': 0} bad 8 fd 0.96 q 0.747 mask 43541 lag -1.0
4 138s out 24/9 empty {'main': 0, 'code': 0} bad 16 fd 1.38 q 0.714 mask 38604 lag -1.0
5 122s out 8/3 empty {'main': 0, 'code': 0} bad 0 fd 0.69 q 0.802 mask 38191 lag 0.0
6 129s out 52/10 empty {'main': 1, 'code': 0} bad 72 fd 3.85 q 0.795 mask 35635 lag 0.0
7 129s out 44/19 empty {'main': 0, 'code': 0} bad 11 fd 1.07 q 0.762 mask 36700 lag 0.0
8 126s out 2/1 empty {'main': 0, 'code': 0} bad 41 fd 1.47 q 0.784 mask 33775 lag 0.0
9 133s out 15/2 empty {'main': 0, 'code': 0} bad 6 fd 1.32 q 0.776 mask 40563 lag 1.0
10 135s out 16/2 empty {'main': 0, 'code': 0} bad 52 fd 4.97 q 0.737 mask 36274 lag 0.0
11 136s out 34/11 empty {'main': 0, 'code': 0} bad 74 fd 2.14 q 0.787 mask 41759 lag 1.0
12 132s out 54/34 empty {'main': 1, 'code': 0} bad 145 fd 17.36 q 0.786 mask 34825 lag 2.0
13 130s out 1/0 empty {'main': 0, 'code': 0} bad 2 fd 0.98 q 0.776 mask 41030 lag 0.0
14 129s out 114/38 empty {'main': 3, 'code': 0} bad 205 fd 12.86 q 0.791 mask 32545 lag -9.0
15 127s out 110/61 empty {'main': 9, 'code': 0} bad 83 fd 3.86 q 0.788 mask 32046 lag -3.0
17 134s out 28/12 empty {'main': 0, 'code': 0} bad 63 fd 2.81 q 0.767 mask 39167 lag 0.0
18 119s out 10/3 empty {'main': 0, 'code': 0} bad 228 fd 6.62 q 0.727 mask 31126 lag 0.0
19 129s out 4/0 empty {'main': 0, 'code': 0} bad 43 fd 3.09 q 0.817 mask 38751 lag 1.0
20 131s out 20/7 empty {'main': 0, 'code': 0} bad 16 fd 4.10 q 0.785 mask 36540 lag 1.0
21 122s out 4/3 empty {'main': 0, 'code': 0} bad 43 fd 3.43 q 0.772 mask 29371 lag -1.0
[... 5 more lines not kept]
```

**Agent**

All 22 subjects ran in 12.7 minutes. TFCE matches a brute-force version, and the permutation t-values match ordinary least squares. Now a first look at the group results with 1,000 permutations.

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > grp.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,pickle,time
from concurrent.futures import ProcessPoolExecutor as P
import multiprocessing as mp
def perf(fl,outs,rule='main',day=2):
  p=np.zeros((22,3))
  for i,s in enumerate(song.ANALYSED):
    ev=song.read_events(fl,s,day);e=ev[ev.trial_type=='erasing'];sp=(e.number_ErasedDot/e.duration).values;k=~outs[s][rule].ravel()
    for c,n in enumerate(song.CONTEXTS): p[i,c]=sp[(e.session_type.values==n)&k].mean()
  return p
def job(a):
  n,m,nbr=a;return n,song.tfce_test(m,nbr,song.zlib.crc32(n.encode()),NP),m.t()
NP=1000
if __name__=='__main__':
  rule=sys.argv[1]
  fl=song.file_table();D={s:pickle.load(open(f'r{s}.pkl','rb')) for s in song.ANALYSED};ic=song.icv_mask()
  pf=perf(fl,{s:D[s]['outliers'] for s in D},rule);rot=pf[:,:2].mean(1);mir=pf[:,2];ad=np.abs(rot-mir);print(pf.mean(0),np.corrcoef(rot,mir)[0,1])
  keys=sorted({k[1] for k in D[1]['maps'] if k[0]==rule})
  G={k:np.stack([song.smooth8(D[s]['maps'][rule,k])[ic] for s in D]) for k in keys}
  good=np.all([np.ptp(g,0)>1e-6 for g in G.values()],0);print('voxels',good.sum());ic[ic]=good;G={k:g[:,good] for k,g in G.items()}
  np.savez(f'grp_{rule}.npz',ic=ic,pf=pf);nbr=song.face_neighbours(ic);o=np.ones(22)
  J={'visual':song.Model(G['visual'],o),'movement':song.Model(G['movement'],o),'rot_cv':song.Model(G['rotations_cv'],o),
   'rvm_const':song.Model(G['rot_mirror_cv'],o,ad),'rvm_plain':song.Model(G['rot_mirror_cv'],o),'prep_rm':song.Model(G['prep_rot_mirror'],o),'prep_rot':song.Model(G['prep_rotations'],o)}
  for sg,l in((-1,'neg'),(1,'pos')):
    J['A_'+l]=song.Model(G['rotations_all'],rot,o,'freedman-lane',sg)
    for h in('freedman-lane','draper-stoneman'): J[f'B_{l}_{h[0]}']=song.Model(G['rot_mirror_all'],mir,np.column_stack([o,ad]),h,sg)
  R,ex,v,names=song.regions();res={}
  with P(4,mp_context=mp.get_context('spawn')) as exe:
    for n,r,t in exe.map(job,[(n,m,nbr) for n,m in J.items()]):
      sig=np.zeros(ic.shape,bool);sig[ic]=r['obs']>=r['limit'];q=song.fdr_bh(r['unc']);fd=np.zeros(ic.shape,bool);fd[ic]=q<.05
      res[n]=dict(t=t,obs=r['obs'],lim=r['limit'],fwe=r['fwe'],q=q)
      print(f"\n{n}: max t {t.max():.2f} pFWE {r['fwe']:.4f} sig {sig.sum()} fdr {fd.sum()} occ share {(sig&ex['occipital']).sum()/max(1,sig.sum()):.2f}")
      print('  ',{k:int((sig&m).sum()) for k,m in R['HO'].items()},'fdr cereb',int((fd&R['HO']['cerebellum']).sum()),'OP',int((fd&R['HO']['OP']).sum()),flush=True)
  pickle.dump(res,open(f'grpres_{rule}.pkl','wb'))
E
python grp.py main
```

```
[1.83119499 1.97983891 2.56510566] 0.5288440037464344
voxels 235765

visual: max t 12.39 pFWE 0.0010 sig 17614 fdr 19901 occ share 0.69
   {'OP': 4353, 'LOC': 2294, 'S1': 0, 'M1': 0, 'SMA': 0, 'SPL': 0, 'SMG': 0, 'PPA': 354, 'precuneus': 354, 'ACC': 0, 'SFG': 0, 'DLPFC': 0, 'IFG': 0, 'MTG': 0, 'temporal': 0, 'TP': 0, 'BG': 0, 'thalamus': 0, 'hippocampus': 0, 'cerebellum': 1820, 'FP': 0, 'PM': 0} fdr cereb 2307 OP 4369

movement: max t 7.97 pFWE 0.0010 sig 40154 fdr 113285 occ share 0.04
   {'OP': 0, 'LOC': 1107, 'S1': 713, 'M1': 2410, 'SMA': 126, 'SPL': 211, 'SMG': 21, 'PPA': 960, 'precuneus': 546, 'ACC': 299, 'SFG': 1380, 'DLPFC': 1353, 'IFG': 270, 'MTG': 322, 'temporal': 1212, 'TP': 346, 'BG': 1003, 'thalamus': 1242, 'hippocampus': 712, 'cerebellum': 2027, 'FP': 1072, 'PM': 2410} fdr cereb 8558 OP 1

rot_cv: max t 7.00 pFWE 0.0010 sig 57462 fdr 137540 occ share 0.12
   {'OP': 760, 'LOC': 4646, 'S1': 3114, 'M1': 2363, 'SMA': 1276, 'SPL': 2359, 'SMG': 1729, 'PPA': 5875, 'precuneus': 1595, 'ACC': 1625, 'SFG': 664, 'DLPFC': 578, 'IFG': 475, 'MTG': 1183, 'temporal': 1875, 'TP': 1224, 'BG': 1051, 'thalamus': 301, 'hippocampus': 161, 'cerebellum': 4055, 'FP': 779, 'PM': 2363} fdr cereb 12478 OP 2235

rvm_const: max t 4.89 pFWE 0.0709 sig 0 fdr 0 occ share 0.00
   {'OP': 0, 'LOC': 0, 'S1': 0, 'M1': 0, 'SMA': 0, 'SPL': 0, 'SMG': 0, 'PPA': 0, 'precuneus': 0, 'ACC': 0, 'SFG': 0, 'DLPFC': 0, 'IFG': 0, 'MTG': 0, 'temporal': 0, 'TP': 0, 'BG': 0, 'thalamus': 0, 'hippocampus': 0, 'cerebellum': 0, 'FP': 0, 'PM': 0} fdr cereb 0 OP 0

rvm_plain: max t 7.59 pFWE 0.0010 sig 193349 fdr 225838 occ share 0.14
   {'OP': 4378, 'LOC': 12581, 'S1': 6727, 'M1': 8136, 'SMA': 1357, 'SPL': 2933, 'SMG': 3783, 'PPA': 14417, 'precuneus': 5595, 'ACC': 2585, 'SFG': 4965, 'DLPFC': 5169, 'IFG': 2463, 'MTG': 3911, 'temporal': 6440, 'TP': 2883, 'BG': 3109, 'thalamus': 1945, 'hippocampus': 534, 'cerebellum': 16344, 'FP': 13642, 'PM': 8136} fdr cereb 21179 OP 4378

prep_rm: max t 9.79 pFWE 0.0010 sig 3545 
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > beh.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,pandas as pd
from scipy import stats
from concurrent.futures import ThreadPoolExecutor as T
fl=song.file_table()
with T(8) as ex:
  ev={(s,d):e for (s,d),e in zip([(s,d) for s in song.SUBJECTS for d in(1,2)],ex.map(lambda a:song.read_events(fl,*a),[(s,d) for s in song.SUBJECTS for d in(1,2)]))}
  raw={(s,d):e for (s,d),e in zip([(s,d) for s in song.SUBJECTS for d in(1,2)],ex.map(lambda a:song.read_raw(fl,song.raw_names(fl,a[1])[a[0]-1]),[(s,d) for s in song.SUBJECTS for d in(1,2)]))}
P=np.full((23,3,2),np.nan)
for (s,d),e in ev.items():
  e=e[e.trial_type=='erasing'];sp=e.number_ErasedDot/e.duration
  for c,n in enumerate(song.CONTEXTS): P[s-1,c,d-1]=sp[e.session_type==n].mean()
Q=np.delete(P,15,0);print('mean +90,-90,mir by day',Q.mean(0).round(3),'sd',Q.std(0,ddof=1).round(2))
for d in(0,1):
  for a,b in((0,1),(0,2),(1,2)): print('day',d+1,song.CONTEXTS[a],song.CONTEXTS[b],stats.wilcoxon(Q[:,a,d],Q[:,b,d],method='approx',correction=False).pvalue.round(4),stats.wilcoxon(Q[:,a,d],Q[:,b,d],method='exact').pvalue.round(4),np.median(Q[:,a,d]-Q[:,b,d]).round(3))
# raw match: last check counts vs number_ErasedDot, all subject pairs
def erased(r): return np.array([[np.asarray(r['checks'][b,t]).sum() if 0 else np.asarray(r['checks'][b,t]).shape for t in range(1)] for b in range(1)])
r=raw[1,2];print(r['checks'][0,0].shape,r['checks'][0,1][-1],ev[1,2].number_ErasedDot[2],r['times'][0,0][:3],r['times'][0,0][-1],ev[1,2].duration[1],r['order'][0,0][:3],r['types'])
for d in(1,2):
  print('day',d,'start points',{tuple(raw[s,d]['points'][0,0][0]) for s in song.SUBJECTS},'max',max(np.max([p.max(0) for p in raw[s,d]['points'].ravel() if p.size],0).tolist() for s in song.SUBJECTS))
  C=np.zeros((23,23));
  E=np.array([ev[s,d].duration[ev[s,d].trial_type=='erasing'].values for s in song.SUBJECTS])
  L=np.array([[float(np.ravel(t)[-1]) if np.size(t) else np.nan for t in raw[s,d]['times'].ravel()] for s in song.SUBJECTS])
  M=np.array([[np.nanmedian(np.abs(L[i]-E[j])) for j in range(23)] for i in range(23)]);print('diag max',np.diag(M).max().round(4),'offdiag min',M[~np.eye(23,bool)].min().round(3),[str(raw[s,d]['start'][:5]) for s in(1,)])
for s,d in ev:
  e=ev[s,d];x=e[e.trial_type=='erasing']
  n=(x.duration>3.6).sum();z=(x.number_ErasedDot==7).mean();inc=((x.duration<3.49)&(x.number_ErasedDot<7)).sum()
  if n or inc: print('sub',s,'day',d,'dur>3.6:',n,x.duration[x.duration>3.6].round(2).tolist()[:5],'ended early not finished',inc)
e=ev[16,2];print(e.tail(22).to_string());print([raw[16,2]['points'][14,t].shape for t in range(17)])
E
python beh.py
```

```
Exit code 1
mean +90,-90,mir by day [[1.702 1.719]
 [1.477 1.724]
 [2.294 2.439]] sd [[0.65 0.58]
 [0.63 0.77]
 [0.77 0.82]]
day 1 rotation+90 rotation-90 0.1886 0.1982 0.232
day 1 rotation+90 mirror 0.001 0.0004 -0.623
day 1 rotation-90 mirror 0.0002 0.0 -0.69
day 2 rotation+90 rotation-90 0.987 1.0 -0.09
day 2 rotation+90 mirror 0.0012 0.0006 -0.738
day 2 rotation-90 mirror 0.0017 0.0009 -0.852
(16, 1) [4] 3.0 [[5.88226152e-04]
 [9.47073135e-01]
 [9.62471699e-01]] [1.41058508] 1.41066835803678 [[1]
 [4]
 [4]] [3 3 2 3 2 1 1 2 2 1 1 3 1 3 2]
day 1 start points {(np.uint16(500), np.uint16(375))} max [1001, 876]
Traceback (most recent call last):
  File "/tmp/claude-1001/beh.py", line 24, in <module>
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; cat > v3.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fl=song.file_table();F,ax=plt.subplots(2,6,figsize=(12,4.4))
for i,s in enumerate((1,8,16)):
  t,A=song.read_nifti(fl.url[f'sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz']);ax[0,i].imshow(t[88].T,cmap='gray',origin='lower',vmax=np.percentile(t,99));ax[0,i+3].imshow(t[:,:,110].T,cmap='gray',origin='lower',vmax=np.percentile(t,99))
b,A=song.read_bold(fl.url[song.func_name(16,'bold.nii.gz')]);g=b.reshape(-1,b.shape[3],order='F')[::7].mean(0);ax[1,0].plot(g);ax[1,1].plot(g[-60:]);ax[1,2].imshow(b[32,:,:,-1].T,origin='lower')
M,p=song.realign(b,A);ax[1,3].plot(p[:,:3]);ax[1,4].plot(np.degrees(p[:,3:]))
plt.savefig('v3.png',dpi=60)
E
python v3.py; python v2.py v2.png 3 7 12 14 15 18 21; sed -n 128,140p code/Code_ExperimentMVPA/MVPA_MotorRep_ver1.m; sed -n 336,372p code/Code_ExperimentMVPA/MVPA_MotorRep_ver1.m
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v3.png"
}
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/v2.py", line 1, in <module>
    import numpy as np,pickle,sys,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/v/lib/python3.13/site-packages/matplotlib/__init__.py", line 149, in <module>
    from pathlib import Path
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/__init__.py", line 9, in <module>
    from ._local import *
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/_local.py", line 17, in <module>
    import grp
  File "/tmp/claude-1001/grp.py", line 2, in <module>
    import song,numpy as np,pickle,time
  File "entries/song-2023/song.py", line 23, in <module>
    import pandas as pd
  File "/tmp/claude-1001/dev/v/lib/python3.13/site-packages/pandas/__init__.py", line 44, in <module>
    import pandas.core.config_init  # pyright: ignore[reportUnusedImport] # noqa: F401
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/v/lib/python3.13/site-packages/pandas/core/config_init.py", line 31, in <module>
    from pandas.errors import Pandas4Warning
  File "/tmp/claude-1001/dev/v/lib/python3.13/site-packages/pandas/errors/__init__.py", line 12, in <module>
[... 80 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; mv grp.py group_dev.py; rm -rf __pycache__/grp*; sed -i 's/np.eye(23,bool)/np.eye(23,dtype=bool)/; s/str(raw\[s,d\]\[.start.\]\[:5\]) for s in(1,)/0/' beh.py; (python beh.py | tail -n +12) & (python v2.py v2.png 3 7 12 14 15 18 21) & wait
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v2.png"
}
```

```
(16, 1) [4] 3.0 [[5.88226152e-04]
 [9.47073135e-01]
 [9.62471699e-01]] [1.41058508] 1.41066835803678 [[1]
 [4]
 [4]] [3 3 2 3 2 1 1 2 2 1 1 3 1 3 2]
day 1 start points {(np.uint16(500), np.uint16(375))} max [1001, 876]
diag max 0.0017 offdiag min 0.015 [0]
day 2 start points {(np.uint16(400), np.uint16(300))} max [800.0, 700.0]
diag max 0.0148 offdiag min 0.048 [0]
sub 2 day 2 dur>3.6: 2 [3.62, 4.22] ended early not finished 0
sub 4 day 2 dur>3.6: 1 [3.99] ended early not finished 0
sub 5 day 2 dur>3.6: 1 [4.1] ended early not finished 0
sub 8 day 2 dur>3.6: 1 [3.72] ended early not finished 0
sub 10 day 2 dur>3.6: 1 [4.19] ended early not finished 0
        onset  duration  session_number session_type     trial_type stimulus_direction  number_ErasedDot
278  2899.298  4.000000              14  rotation+90          score                NaN               NaN
279  2903.298  8.000000              14  rotation+90    end_session                NaN               NaN
280  2921.337  8.000000              15       mirror  start_session                NaN               NaN
281  2935.346  3.500006              15       mirror        erasing             upward               0.0
282  2944.855  3.500067              15       mirror        erasing           leftward               0.0
[... 19 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/song-2023/song.py'
s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
# general neighbourhood in tfce
R("root = np.empty(6, np.int32)\n","") if "    root = np.empty(6, np.int32)\n" not in s else R("    root = np.empty(6, np.int32)\n","")
R("for d in range(6):\n            u = nbr[v, d]","for d in range(nbr.shape[1]):\n            u = nbr[v, d]")
R("nbr: (voxels, 6) face neighbours within the mask, -1 for none.","nbr: (voxels, k) neighbours within the mask, -1 for none.")
R('''def face_neighbours(mask):
    """Face neighbours of every voxel of mask, the default neighbourhood of FSL's randomise for volumes."""''','''def neighbours(mask, faces=True):
    """Neighbours of every voxel of mask: the 6 that share a face, the default of FSL's randomise for volumes, or
    all 26."""''')
R("for d in np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])], 1)","for d in steps], 1)")
R("    return np.stack([ix[tuple((q + d).T)]","    steps = [d for d in np.ndindex(3, 3, 3) if (np.abs(np.array(d) - 1).sum() == 1 if faces else d != (1, 1, 1))]\n    steps = np.array(steps) - 1\n    return np.stack([ix[tuple((q + d).T)]")
# tfce_test
i=s.index("def _permute(args):"); j=s.index("def fdr_bh(p):")
s=s[:i]+'''def tfce_test(model, nbr, seed, n_perm=5000):
    """T: familywise p of every voxel from the maximum TFCE over permutations, and its uncorrected permutation p."""
    obs = tfce(model.t(), nbr); rng = np.random.default_rng(seed)
    top = np.empty(n_perm); count = np.zeros(len(obs), np.int32)
    for i in range(n_perm):
        e = tfce(model.t(rng), nbr); top[i] = e.max(); count += e >= obs * (1 - 1e-6)
    above = n_perm - np.searchsorted(np.sort(top), obs * (1 - 1e-6), side="left")
    return {"t": model.t(), "fwe": ((1 + above) / (n_perm + 1)).astype(np.float32), "q": fdr_bh((1 + count) / (n_perm + 1)).astype(np.float32)}


def _test(job):
    key, model, nbr, seed, n_perm = job
    return key, tfce_test(model, nbr, seed, n_perm)


def test_all(jobs, workers=4):
    """jobs: (key, Model, neighbours, seed, permutations). Runs them in parallel."""
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return dict(ex.map(_test, jobs))


'''+s[j:]
R("import io\nimport os\nimport zlib\n","import io\nimport multiprocessing as mp\nimport os\nimport time\nimport zlib\nfrom concurrent.futures import ProcessPoolExecutor\n")
# process
R("template, four=True, clock=True):","template, icv, four=True):")
R('''"mask_voxels": int(mask.sum()), "mean": wmean, "mask1": smooth8(wmean) > 80,''','''"mask_voxels": int(mask.sum()), "mean": wmean, "mask1": (smooth8(wmean) > 80)[icv],''')
R('"maps": {}, "con": {},','"maps": {}, "raw": {}, "con": {},')
i=s.index("    if clock: "); j=s.index("    for k, (rule, out) in enumerate(outliers.items()):")
s=s[:i]+'''    # lag check: fit of the task regressors with the events shifted in time, in the 5% of voxels it fits best at any lag
    idx = np.flatnonzero(keep)[::5]; y = S[idx] - S[idx].mean(1, keepdims=True)
    Q = np.linalg.qr(np.column_stack([cosines(n), conf, np.ones(n)]))[0].astype(np.float32); y = y - (y @ Q) @ Q.T
    res["lags"] = np.arange(-15, 15.1, 1.0); r2 = []
    for lag in res["lags"]:
        X = model_g1(ev.assign(onset=ev.onset + lag), np.zeros((15, 17), bool), n)[:, :6]
        q = np.linalg.qr(X - Q @ (Q.T @ X))[0].astype(np.float32)
        r2.append(((y @ q) ** 2).sum(1) / (y ** 2).sum(1))
    r2 = np.array(r2); best = r2.max(0); res["lag_r2"] = r2[:, best >= np.percentile(best, 95)].mean(1)
'''+s[j:]
R('res["con"][rule, name, c] = warp(vol, coords)','res["con"][rule, name, c] = smooth8(warp(vol, coords))[icv]')
R('''            res["maps"][rule, name] = warp(m, coords)
    return res
''','''            w = warp(m, coords); res["maps"][rule, name] = smooth8(w)[icv]
            if name == "rot_mirror_cv" or name.startswith("four"):
                res["raw"][rule, name] = w[icv]
    return res


def _process(job):
    t = time.time(); s, kw = job
    r = process(s, **kw); r["seconds"] = time.time() - t
    return r


def process_all(files, outliers, tpl, icv, subjects=ANALYSED, workers=4):
    """process() for every subject, in parallel. outliers: {subject: {rule: array}}."""
    jobs = [(s, dict(outliers=outliers[s], url_bold=files.url[func_name(s, "bold.nii.gz")], url_json=files.url[func_name(s, "bold.json")],
                     url_t1=files.url[f"sub-{s:02d}/ses-02fmri/anat/sub-{s:02d}_ses-02fmri_T1w.nii.gz"],
                     url_events=files.url[func_name(s, "events.tsv")], template=tpl, icv=icv)) for s in subjects]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return {r["subject"]: r for r in ex.map(_process, jobs)}
''')
open(p,'w').write(s)
E
cd $TMPDIR; . dev/v/bin/activate; sed -i 's/face_neighbours/neighbours/g' t5.py; cat > all2.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time,pickle
if __name__=='__main__':
  t=time.time();fl=song.file_table();tpl=song.template();ic=song.icv_mask();outs={}
  for s in song.ANALYSED:
    raw=song.read_raw(fl,song.raw_names(fl,2)[s-1])
    outs[s]={r:np.array([[song.outlier_trial(raw['points'][b,t],2,r) and (r=='main' or t<15) for t in range(17)] for b in range(15)]) for r in('main','code')}
  subs=[int(x) for x in sys.argv[1:]] or song.ANALYSED
  D=song.process_all(fl,outs,tpl,ic,subs)
  for s,r in D.items(): print(s,round(r['seconds']),'lag',r['lags'][np.argmax(r['lag_r2'])],np.round(r['lag_r2'][::3],3))
  print(time.time()-t)
  if len(subs)==22: pickle.dump((D,outs),open('D.pkl','wb'))
E
python t5.py | head -6; python all2.py 12 14 15 16x 2>/dev/null || python all2.py 12 14 15 22
```

```
tfce exact vs brute max rel err 0.0002518295590089236
icv 235765
one-sample err 2.224667415617887e-06
freedman-lane 2.04450995333616e-06 1.6454301841051233e-06
draper-stoneman 2.04450995333616e-06 1.5238331760869528e-06
ms per perm 11.56231164932251
12 135 lag 2.0 [0.041 0.069 0.069 0.064 0.068 0.101 0.121 0.086 0.075 0.083 0.049]
14 134 lag 1.0 [0.024 0.03  0.031 0.026 0.033 0.053 0.038 0.028 0.032 0.03  0.032]
15 131 lag 0.0 [0.049 0.05  0.068 0.057 0.085 0.115 0.076 0.072 0.053 0.041 0.051]
22 131 lag -1.0 [0.046 0.066 0.061 0.063 0.103 0.112 0.082 0.06  0.074 0.063 0.043]
139.56484723091125
Shell cwd was reset to
```

**Agent**

The sharper clock check now peaks within 2 s of zero even for the three worst movers. Now I'll run the final preprocessing for everyone and write the notebook in the same step.

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/v/bin/activate; python all2.py | tail -3; date -u; ls -la D.pkl
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/build; cat > $TMPDIR/build/nb.py <<'PYEOF'
"""Builds the notebook. Each cell: (kind, tags, source)."""
import nbformat as nbf, sys, yaml, re
C = []
def md(s): C.append(("md", [], s.strip("\n")))
def code(s, *tags): C.append(("code", list(tags), s.strip("\n")))
claims = {c["id"]: c for c in yaml.safe_load(open("claims/song-2023.yaml"))["claims"]}
def claim(i, extra=""):
    c = claims[i]; md(f"### `{i}`\n\n> {c['statement'].strip()}\n\n{c['source'].strip()}.{(' ' + extra) if extra else ''}")
try:
    from results import RES, HEADER, SUMMARY
except ImportError:
    RES, HEADER, SUMMARY = {}, "header", "summary"
def result(i): md(RES.get(i, f"**Result: TODO {i}**"))

md(HEADER)
code('''
import time, zlib, warnings
T0 = time.time()
import song                                  # sets one thread per process before numpy is imported
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
from scipy import stats, ndimage
warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 100)
plt.rcParams.update({"figure.dpi": 72, "font.size": 9})

files = song.file_table()                    # OPENNEURO:ds004562, snapshot 1.0.4
print(len(files), "files,", round(files["size"].sum() / 1e9, 2), "GB; distinct checksums of the 46 images:",
      files[files.index.str.endswith(".nii.gz")].id.nunique())
keys = [(s, d) for s in song.SUBJECTS for d in (1, 2)]
names = {d: song.raw_names(files, d) for d in (1, 2)}
with ThreadPoolExecutor(8) as ex:
    events = dict(zip(keys, ex.map(lambda k: song.read_events(files, *k), keys)))
    raw = dict(zip(keys, ex.map(lambda k: song.read_raw(files, names[k[1]][k[0] - 1]), keys)))
erasing = {k: e[e.trial_type == "erasing"].reset_index(drop=True) for k, e in events.items()}
# O: outlier trials. "main" is the Methods' rule over all 17 trials, "code" the code's rule over trials 1 to 15
outliers = {k: {rule: np.array([[song.outlier_trial(raw[k]["points"][b, t], k[1], rule) and (rule == "main" or t < 15)
                                 for t in range(17)] for b in range(15)]) for rule in ("main", "code")} for k in keys}
print("identifiers (checksums) of the files read are in `files.id`; for example", files.id[song.func_name(1, "bold.nii.gz")])
''')
md('''
## Images to maps

One pass over the 22 analysed subjects, four at a time: realignment, slice timing, outlier scans, both first-level
models, searchlight decoding and normalisation (`song.process`; P, O, G and D of the claims file). sub-16 is left out, as
in the paper. Each subject's maps are kept in MNI space at 2 mm, within SPM's intracranial mask.
''')
code('''
template = song.template(); icv = song.icv_mask()
t = time.time()
data = song.process_all(files, {s: outliers[s, 2] for s in song.ANALYSED}, template, icv)
print(f"{len(data)} subjects in {(time.time() - t) / 60:.1f} min; TemplateFlow versions read: {song.TEMPLATE_VERSIONS}")
''', "process")
md('''
## Data check

Counts, ranges and units of what was loaded, and each check of the description against the values.
''')
code('''
S22 = song.ANALYSED
rows = []
for (s, d), e in erasing.items():
    b = events[s, d]; seq = b.trial_type.tolist()
    rows.append(dict(subject=s, day=d, rows=len(b), blocks=b.session_number.nunique(), trials=len(e),
                     per_context=tuple(b[b.trial_type == "start_session"].session_type.value_counts().reindex(song.CONTEXTS)),
                     per_direction=tuple(e.stimulus_direction.value_counts().reindex(song.DIRECTIONS)),
                     dur_min=e.duration.min(), dur_max=e.duration.max(), dots=(e.number_ErasedDot.min(), e.number_ErasedDot.max()),
                     end_s=b.onset.iloc[-1] + b.duration.iloc[-1], outliers=outliers[s, d]["main"].sum(), outliers_code=outliers[s, d]["code"].sum()))
beh = pd.DataFrame(rows)
print("Behaviour, 23 subjects and 2 days. Distinct values over the 46 event tables:")
for c in ("rows", "blocks", "trials", "per_context", "dots"):
    print(f"  {c}: {sorted(beh[c].unique())}")
print(f"  trial duration {beh.dur_min.min():.2f} to {beh.dur_max.max():.2f} s (the limit is 3.5 s); above 3.6 s in",
      sum((e.duration > 3.6).sum() for e in erasing.values()), "trials")
order = (1, 2, 2, 3, 4, 4, 1, 1, 3, 3, 1, 4, 2, 4, 3, 2, 1)          # Methods, Task description: the sequence template
def follows(d):
    m = {}; return all(m.setdefault(k, v) == v for k, v in zip(order, d)) and len(set(m.values())) == 4
ok = sum(follows(e.stimulus_direction[e.session_number == b].tolist()) for e in erasing.values() for b in range(1, 16))
print(f"  blocks whose 17 directions follow the paper's carry-over sequence: {ok} of {46 * 15}")
d2 = beh[(beh.day == 2) & (beh.subject != 16)]
print(f"  outlier trials on day 2, 22 subjects: {d2.outliers.sum()} by the Methods' rule ({d2.outliers.sum() / 5610:.1%} of 5610), "
      f"{d2.outliers_code.sum()} by the code's rule")

im = pd.DataFrame([dict(subject=s, volumes=r["n"], mask_voxels=r["mask_voxels"], outlier_scans=int(r["bad"].sum()), max_fd_mm=r["fd"].max(),
                        median_fd_mm=np.median(r["fd"]), registration_r=r["quality"], outlier_trials=int(outliers[s, 2]["main"].sum()),
                        empty_cells=r["empty"]["main"], ar1=r["rho"]["main", "main"], best_lag_s=r["lags"][np.argmax(r["lag_r2"])],
                        seconds=r["seconds"]) for s, r in data.items()]).set_index("subject")
print("\\nImaging, 22 subjects. mask_voxels: first-level mask (3 x 3 x 3.6 mm); registration_r: correlation of the normalised T1 with the template;")
print("empty_cells: block and direction with no valid trial (of 60), left out of decoding; best_lag_s: shift of the events that fits the images best")
print(im.round(3).to_string())
M = np.stack([data[s]["mean"][icv] for s in S22]); r = np.corrcoef(M); np.fill_diagonal(r, 0)
print(f"\\nRecordings stored twice: largest correlation between two subjects' mean images {r.max():.3f} (a duplicate would give 1)")
lag = np.array([data[s]["lag_r2"] for s in S22]); lags = data[1]["lags"]
print("Clock: mean fit by lag", dict(zip(lags[::3].astype(int).tolist(), lag.mean(0)[::3].round(3).tolist())))

fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
ax[0].plot(lags, (lag / lag.max(1, keepdims=True)).T, color="0.75", lw=.8); ax[0].plot(lags, (lag / lag.max(1, keepdims=True)).mean(0), color="#0072B2", lw=2, label="mean of 22")
ax[0].axvline(0, color="#D55E00", ls="--", label="events as stored"); ax[0].legend(); ax[0].set(xlabel="shift of the events (s)", ylabel="fit, share of subject's best", title="Events and images share a clock")
t2 = song.on_grid(template[0] * (template[2] > 0), template[1], 1); grand = np.mean([data[s]["mean"] for s in S22], 0)
for a, (ax_, k) in zip(ax[1:], [(2, 36), (0, 41)]):
    a.imshow(np.take(grand, k, ax_).T, origin="lower", cmap="gray", vmin=0, vmax=170)
    a.contour(np.take(song.on_grid(template[2].astype(float), template[1]), k, ax_).T, [.5], colors="#D55E00", linewidths=1); a.axis("off")
ax[1].set_title("Mean functional image of 22 subjects,\\ntemplate brain edge in orange"); plt.tight_layout(); plt.show()
''', "sanity")
md('''
The event tables, block counts, trial sequences and contexts are as the paper describes. The task fits the images best
with the events where they are stored, to within a few seconds in every subject (`best_lag_s`), so the two share a clock. No two subjects share a
recording. Some subjects moved a lot (`max_fd_mm`, `outlier_scans`); the paper does not exclude them and neither does this attempt.

Problems found in the files follow, one cell each.
''')
code('''
# The raw behaviour files carry a date and time but no subject: nothing in the dataset says whose each is.
# They can be matched by their trial durations; the nth file in name order is then the nth subject.
fig, ax = plt.subplots(1, 2, figsize=(9, 4))
for d in (1, 2):
    a = np.array([[float(np.ravel(t)[-1]) for t in raw[s, d]["times"].ravel()] for s in song.SUBJECTS])
    b = np.array([erasing[s, d].duration.values for s in song.SUBJECTS])
    m = np.abs(a[:, None] - b[None]).mean(2); best = m.argmin(1)
    print(f"day {d}: {names[d][0].split('/')[-1]} ...; files whose best match is the subject in the same place: {(best == np.arange(23)).sum()} of 23;",
          f"mean difference in trial duration {np.diag(m).max():.3f} s at most when matched, {m[~np.eye(23, dtype=bool)].min():.3f} s at least otherwise")
    i = ax[d - 1].imshow(m, cmap="viridis"); ax[d - 1].set(title=f"Day {d}: difference in trial durations (s)", xlabel="subject's events table", ylabel="raw file, in name order"); plt.colorbar(i, ax=ax[d - 1])
plt.tight_layout(); plt.show()
''', "finding-raw-files-without-subject")
code('''
# sub-16 (incomplete scan, README): the events table lists a full 15th block, but the participant did not move the mouse in it.
e = erasing[16, 2]; r = raw[16, 2]["points"]
print("sub-16, day 2, by block: dots erased", e.groupby("session_number").number_ErasedDot.sum().astype(int).tolist())
print("cursor samples recorded in each block", [sum(len(p) for p in r[b]) for b in range(15)], "(17 is one per trial, the start position)")
others = [erasing[s, 2].groupby("session_number").number_ErasedDot.sum().min() for s in S22]
print("fewest dots erased in a block by any other subject:", int(min(others)))
''', "finding-sub16-last-block")
code('''
# The cursor positions of day 1 are on another screen than the paper gives (800 x 600 pixels on both days).
for d in (1, 2):
    st = {tuple(int(v) for v in raw[s, d]["points"][b, t][0]) for s in song.SUBJECTS for b in range(15) for t in range(17)}
    hi = np.max([np.max([p.max(0) for p in raw[s, d]["points"].ravel()], 0) for s in song.SUBJECTS], 0)
    print(f"day {d}: every trial starts at {st}; largest x and y reached {hi}")
print("A start at the centre implies a 1000 x 750 screen on day 1 and 800 x 600 on day 2. No file describes these coordinates.")
''', "finding-day1-screen")
code('''
# Slices are 3 mm thick and 3.6 mm apart, where the paper gives 3 x 3 x 3 mm.
import json
j = song.get(files.url[song.func_name(1, "bold.json")]).json()
print("SliceThickness", j["SliceThickness"], "SpacingBetweenSlices", j["SpacingBetweenSlices"], "slices", len(j["SliceTiming"]), "-> covers", round(41 * 3.6, 1), "mm; the paper's field of view is 166 x 163 x 126 mm")
''', "finding-slice-spacing")

md("## Shared tools for the claims\n\nSpeeds (S), regions (R), group models and tests (T).")
code('''
CTX = song.CONTEXTS                                       # rotation+90, rotation-90, mirror
def speeds(rule=None):
    """S: mean erasing speed by subject (22), context and day; rule leaves the outlier trials out."""
    out = np.full((22, 3, 2), np.nan)
    for i, s in enumerate(S22):
        for d in (1, 2):
            e = erasing[s, d]; v = (e.number_ErasedDot / e.duration).values
            keep = np.ones(255, bool) if rule is None else ~outliers[s, d][rule].ravel()
            for c, n in enumerate(CTX):
                out[i, c, d - 1] = v[(e.session_type.values == n) & keep].mean()
    return out
speed = speeds()                                          # all trials, for the behavioural claims
perf = {rule: speeds(rule)[..., 1] for rule in ("main", "code")}           # day 2, for the group models

REG, extra, atlas, atlas_names = song.regions()
LONG = dict(OP="occipital pole", LOC="lateral occipital", PPA="posterior parietal", BG="basal ganglia", FP="frontal pole", TP="temporal pole", temporal="temporal area")
def seed_of(claim): return zlib.crc32(f"song-2023/{claim}".encode())

def peaks(t, sig):
    """Local maxima of the significant map (26 neighbours)."""
    v = np.where(sig, t, -np.inf); return sig & (v == ndimage.maximum_filter(v, 3))

def outcome(found):
    n = sum(found); return "reproduced" if n == len(found) else "partially_reproduced" if 2 * n >= len(found) else "not_reproduced"

def judge(sig, t, wanted, show=True):
    """R: the regions found, under each reading of atlas, presence and premotor area; the counting rule of the claims file."""
    pk = peaks(t, sig); out = {}; table = {}
    for a, at in (("a", "HO"), ("b", "AAL")):
        for pm in ((1, 2) if "PM" in wanted else (1,)):
            m = [extra["PM_BA6"] if (w == "PM" and pm == 2) else REG[at][w] for w in wanted]
            for p, v in (("i", sig), ("ii", pk)):
                n = [int((v & k).sum()) for k in m]; name = f"{a},{p}" + (f",PM{pm}" if "PM" in wanted else "")
                out[name] = outcome([x > 0 for x in n]); table[name] = n
    if show:
        m = [REG["HO"][w] for w in wanted]; d = pd.DataFrame(table, index=wanted).T
        d.loc["largest t"] = [t[k].max() for k in m]; d.loc["region size"] = [k.sum() for k in m]
        print("voxels (i) or local maxima (ii) found, by reading (atlas a Harvard-Oxford, b AAL):"); print(d.astype(float).round(1).to_string(float_format=lambda x: f"{x:g}"))
        print("outcomes:", out)
    return out

def show_map(t, sig, title, wanted=None, values=None, ylabel=None, sig2=None, label2=None):
    """Significant t on the template, and below it the subjects' values behind it, by region."""
    fig = plt.figure(figsize=(13, 5.4 if values is not None else 2.9)); cut = (-50, -26, -2, 14, 30, 46, 62); nrow = 2 if values is not None else 1
    top = max(t[sig].max() if sig.any() else 0, 4)
    for k, z in enumerate(cut):
        a = fig.add_subplot(nrow, len(cut) + 1, k + 1); q = (z + 70) // 2
        a.imshow(t2[:, :, q].T, origin="lower", cmap="gray", vmax=9000)
        if sig2 is not None: a.contourf(sig2[:, :, q].T, [.5, 1.5], colors=["#56B4E9"], alpha=.6)
        i = a.imshow(np.where(sig, t, np.nan)[:, :, q].T, origin="lower", cmap="autumn", vmin=2, vmax=top); a.set_title(f"z = {z} mm", fontsize=8); a.axis("off")
    a = fig.add_subplot(nrow, len(cut) + 1, len(cut) + 1); a.axis("off"); plt.colorbar(i, ax=a, label="t, significant voxels", fraction=.5)
    fig.suptitle(title + (f" (blue: {label2})" if label2 else ""))
    if values is not None:
        a = fig.add_subplot(2, 1, 2); rng = np.linspace(-.25, .25, 22)
        for k, w in enumerate(wanted):
            v = values[:, REG["HO"][w][icv]].mean(1); a.scatter(k + rng, v, s=10, color="#0072B2"); a.hlines(v.mean(), k - .3, k + .3, color="#D55E00", lw=2)
        a.axhline(0, color="k", lw=.8, ls="--"); a.set_xticks(range(len(wanted)), [LONG.get(w, w) for w in wanted]); a.set_ylabel(ylabel)
        a.set_title("Mean over each whole region, one dot per subject in order, mean in orange", fontsize=9)
    plt.tight_layout(); plt.show()

def vol(v, fill=0):
    o = np.full(icv.shape, fill, np.float32); o[icv] = v; return o
''')

md("## Behaviour")
claim("fig4a-speed-by-context")
code('''
m = speed.mean(0); readings = {"a, day 2": m[:, 1], "b, day 1": m[:, 0], "c, both days": m.mean(1)}
for k, v in readings.items():
    r, x = v[:2].mean(), v[2]
    print(f"reading {k}: rotation {r:.3f} (+90 {v[0]:.3f}, -90 {v[1]:.3f}), mirror {x:.3f} dots/s; within 1.7 +- 0.17: {abs(r - 1.7) <= .17}, within 2.4 +- 0.24: {abs(x - 2.4) <= .24}")
fig, ax = plt.subplots(figsize=(8, 3.6)); col = ["#0072B2", "#56B4E9", "#D55E00"]
for d in (0, 1):
    for c in range(3):
        v = speed[:, c, d]; x0 = d * 4 + c
        ax.scatter(x0 + np.linspace(-.25, .25, 22), v, s=10, color=col[c]); ax.errorbar(x0, v.mean(), 1.96 * v.std(ddof=1) / 22 ** .5, color="k", marker="_", ms=22, capsize=4)
for y, h, l in ((1.7, .17, "paper, rotation"), (2.4, .24, "paper, mirror")): ax.axhspan(y - h, y + h, color="0.85", zorder=0); ax.text(6.6, y, l, va="center", fontsize=8)
ax.set_xticks([0, 1, 2, 4, 5, 6], [f"{c}\\nday {d}" for d in (1, 2) for c in CTX]); ax.set(ylabel="erasing speed (dots/s)", title="Speed of 22 subjects, mean and 95% CI; paper's values with tolerance in grey", ylim=(0, None)); ax.set_xlim(-.6, 8); plt.tight_layout(); plt.show()
print("range plotted", speed.min().round(2), "to", speed.max().round(2), "dots/s")
''', "claim:fig4a-speed-by-context")
result("fig4a-speed-by-context")
claim("fig4a-day2-improvement")
code('''
diff = speed[..., 1] - speed[..., 0]
for c, n in enumerate(CTX): print(f"{n}: day 1 {speed[:, c, 0].mean():.3f}, day 2 {speed[:, c, 1].mean():.3f}, difference {diff[:, c].mean():+.3f} dots/s, {(diff[:, c] > 0).sum()} of 22 faster, Wilcoxon p = {stats.wilcoxon(diff[:, c], method='approx', correction=False).pvalue:.3f}")
q = diff.mean(1); print(f"mean of contexts: difference {q.mean():+.3f} dots/s ({q.mean() / speed[..., 0].mean():.1%}), {(q > 0).sum()} of 22 faster, Wilcoxon p = {stats.wilcoxon(q, method='approx', correction=False).pvalue:.3f}")
fig, ax = plt.subplots(1, 3, figsize=(10, 3), sharey=True)
for c, n in enumerate(CTX):
    ax[c].plot([1, 2], speed[:, c].T, color="0.7", lw=.8); ax[c].plot([1, 2], speed[:, c].mean(0), color="#D55E00", lw=3); ax[c].set(title=n, xticks=[1, 2], xlabel="day")
ax[0].set_ylabel("erasing speed (dots/s)"); fig.suptitle("Each subject (grey) and the mean (orange)"); plt.tight_layout(); plt.show()
''', "claim:fig4a-day2-improvement")
result("fig4a-day2-improvement")
claim("fig4a-rotations-comparable")
code('''
def signrank(a, b):
    """MATLAB's signrank for n > 15: normal approximation without continuity correction; and the exact p."""
    return stats.wilcoxon(a, b, method="approx", correction=False).pvalue, stats.wilcoxon(a, b, method="exact").pvalue
paper = {1: .1886, 2: .9870}
for d in (1, 2):
    a, b = speed[:, 1, d - 1], speed[:, 0, d - 1]; p, pe = signrank(a, b)
    print(f"day {d}: -90 against +90, p = {p:.4f} (paper {paper[d]:.4f}; exact p {pe:.4f}), median difference {np.median(a - b):+.3f} dots/s, mean difference {np.mean(a - b):+.3f}")
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharex=True, sharey=True); w = np.arange(-2.25, 2.3, .25)
for d in (0, 1):
    v = speed[:, 1, d] - speed[:, 0, d]; ax[d].hist(v, w, color="#0072B2"); ax[d].axvline(0, color="k", ls="--"); ax[d].axvline(np.median(v), color="#D55E00", lw=2); ax[d].set(title=f"Day {d + 1} (median in orange)", xlabel="speed at -90 minus +90 (dots/s)"); print(f"day {d + 1} differences from {v.min():.2f} to {v.max():.2f}")
ax[0].set_ylabel("subjects"); plt.tight_layout(); plt.show()
''', "claim:fig4a-rotations-comparable")
result("fig4a-rotations-comparable")
claim("fig4a-mirror-faster")
code('''
paper = {(1, 1): .0002, (1, 2): .0017, (0, 1): .0010, (0, 2): .0012}; n_ok = 0
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4), sharex=True, sharey=True)
for (c, d), pp in paper.items():
    a, b = speed[:, 2, d - 1], speed[:, c, d - 1]; p, pe = signrank(a, b); n_ok += p < .05 and np.median(a - b) > 0
    print(f"day {d}, mirror against {CTX[c]}: p = {p:.4f} (paper {pp:.4f}; exact {pe:.4f}), median difference {np.median(a - b):+.3f} dots/s, mirror faster in {(a > b).sum()} of 22")
    ax[d - 1].scatter(b, a, s=16, label=CTX[c], color=["#0072B2", "#E69F00"][c])
print("comparisons significant with mirror faster:", n_ok, "of 4")
for d in (0, 1): ax[d].plot([0, 4.5], [0, 4.5], "k--", lw=.8); ax[d].set(title=f"Day {d + 1}", xlabel="speed in a rotation context (dots/s)", ylabel="speed in mirror (dots/s)"); ax[d].legend()
plt.tight_layout(); plt.show()
''', "claim:fig4a-mirror-faster")
result("fig4a-mirror-faster")
claim("fig4a-performance-above-zero")
code('''
for d in (0, 1):
    for c, n in enumerate(CTX):
        v = speed[:, c, d]; h = 1.96 * v.std(ddof=1) / 22 ** .5
        print(f"day {d + 1}, {n}: {v.mean():.3f} dots/s, 95% CI {v.mean() - h:.3f} to {v.mean() + h:.3f}; slowest subject {v.min():.3f}")
# No plot of its own: the intervals are drawn in the figure of fig4a-speed-by-context.
''', "claim:fig4a-performance-above-zero")
result("fig4a-performance-above-zero")
claim("fig4b-trajectories-follow-direction", "Measure set by the claims file: the direction from start to last cursor position, assigned to the nearest of the four.")
code('''
way = {"rightward": 0, "upward": 90, "leftward": 180, "downward": 270}; colour = {"leftward": "#0072B2", "rightward": "#D55E00", "upward": "#009E73", "downward": "k"}
share = {}; still = 0
fig, ax = plt.subplots(2, 3, figsize=(10, 6.6), sharex=True, sharey=True)
for d in (1, 2):
    hit = {(c, k): [] for c in CTX for k in way}
    for s in S22:
        e = erasing[s, d]; out = outliers[s, d]["main"].ravel()
        for i in np.flatnonzero(~out):
            p = (raw[s, d]["points"][i // 17, i % 17].astype(float) - song.CENTRE[d]) * [1, -1]; c, k = e.session_type[i], e.stimulus_direction[i]
            if not p[-1].any(): still += 1; hit[c, k].append((s, False)); continue
            a = np.degrees(np.arctan2(p[-1, 1], p[-1, 0])) % 360; hit[c, k].append((s, round(a / 90) % 4 * 90 == way[k]))
            if i % 3 == 0: ax[d - 1, CTX.index(c)].plot(*p.T, color=colour[k], lw=.25, alpha=.5)
    for key, v in hit.items(): share[(d, *key)] = np.mean([x for _, x in v])
    if d == 2: by = pd.DataFrame([(s, c, x) for (c, k), v in hit.items() for s, x in v], columns=["s", "c", "x"]).groupby(["s", "c"]).x.mean().unstack()
tab = pd.Series(share).unstack(1).T; print("share of valid trials that end nearest the required direction (chance 0.25), by day and direction"); print(tab.round(3).to_string())
print(f"trials left out as outliers: day 1 {sum(outliers[s, 1]['main'].sum() for s in S22)}, day 2 {sum(outliers[s, 2]['main'].sum() for s in S22)} of 5610 each; trials that end at the start position, counted as misses: {still}")
print("day 2 by subject, share over directions: smallest", by.min().round(3).to_dict(), "; median", by.median().round(3).to_dict())
for d in (0, 1):
    for c in range(3): ax[d, c].set(title=f"Day {d + 1}, {CTX[c]}", xlim=(-180, 180), ylim=(-180, 180), aspect="equal")
ax[1, 1].set_xlabel("pixels from the centre (every third valid trial of 22 subjects)"); fig.legend(handles=[plt.Line2D([], [], color=v, label=k) for k, v in colour.items()], loc="lower center", ncol=4, title="required direction"); plt.tight_layout(rect=(0, .07, 1, 1)); plt.show()
''', "claim:fig4b-trajectories-follow-direction")
result("fig4b-trajectories-follow-direction")

md('''
## Activation (mass-univariate)

G1 for each subject, then one-sample t-tests over the 22 contrast images with SPM12's cluster-level inference (voxel p < 0.001,
cluster pFWE < 0.05, random-field theory; `song.cluster_rft`). The group mask is the intracranial mask and every subject's own.
''')
code('''
mask1 = vol(np.all([data[s]["mask1"] for s in S22], 0), 0) > 0
con = {(r, m, c): np.stack([data[s]["con"][r, m, c] for s in S22]) for (r, m, c) in data[1]["con"]}
def uni(Y, x=None, Z=None, mask=None):
    mask = mask1 if mask is None else mask
    return song.cluster_rft(Y[:, mask[icv]].astype(float), np.ones(len(Y)) if x is None else x, Z, mask)
U = {k: uni(v) for k, v in con.items()}
print("group mask", int(mask1.sum()), "voxels")
for k, (t, sig, tab, fw) in U.items():
    print(f"{' '.join(k):32s} {int(sig.sum()):6d} significant voxels in {int((tab.p_fwe < .05).sum())} clusters, largest t {t.max():.2f}, smoothness {np.round(fw, 1)} mm")
''')
claim("fig5a-erasing-activation")
code('''
WANT5A = ["LOC", "S1", "M1", "PM", "SMA", "PPA", "BG", "cerebellum", "DLPFC"]; J5a = {}
for c in CTX:
    t, sig, tab, _ = U["main", "main", c]; print("\\n" + c); J5a[c] = judge(sig, t, WANT5A)
rank = ["not_reproduced", "partially_reproduced", "reproduced"]
print("\\nweakest of the three contexts, by reading:", {r: min((J5a[c][r] for c in CTX), key=rank.index) for r in J5a[CTX[0]]})
print("with the code's outlier rule:", {c: judge(*U["code", "main", c][1::-1], WANT5A, False)["a,i,PM1"] for c in CTX})
t, sig, _, _ = U["main", "main", "rotation+90"]
show_map(t, sig, "Erasing in the +90 context, cluster pFWE < 0.05", WANT5A, con["main", "main", "rotation+90"], "contrast (% of global)")
''', "claim:fig5a-erasing-activation")
result("fig5a-erasing-activation")
claim("fig5a-contexts-alike")
code('''
S3 = {c: U["main", "main", c][1] for c in CTX}
t = pd.DataFrame({c: [int((S3[c] & REG["HO"][w]).sum()) for w in WANT5A] for c in CTX}, index=WANT5A); t["same"] = (t[CTX] > 0).nunique(axis=1) == 1
print(t.to_string()); print("regions in which the contexts differ:", int((~t.same).sum()))
for at, pm in (("HO", 2), ("AAL", 1), ("AAL", 2)):
    f = [[bool((S3[c] & (extra["PM_BA6"] if w == "PM" and pm == 2 else REG[at][w])).any()) for c in CTX] for w in WANT5A]; print(f"atlas {at}, PM reading {pm}: differ in", sum(len(set(x)) > 1 for x in f))
pk = {c: peaks(U["main", "main", c][0], S3[c]) for c in CTX}; print("presence reading (ii): differ in", [w for w in WANT5A if len({bool((pk[c] & REG["HO"][w]).any()) for c in CTX}) > 1])
for i, j in ((0, 1), (0, 2), (1, 2)): a, b = S3[CTX[i]], S3[CTX[j]]; print(f"Dice {CTX[i]} and {CTX[j]}: {2 * (a & b).sum() / (a.sum() + b.sum()):.3f}")
fig, ax = plt.subplots(1, 7, figsize=(13, 2.4)); n = sum(S3[c].astype(int) for c in CTX)
for a, z in zip(ax, (-50, -26, -2, 14, 30, 46, 62)): a.imshow(t2[:, :, (z + 70) // 2].T, origin="lower", cmap="gray", vmax=9000); i = a.imshow(np.where(n > 0, n, np.nan)[:, :, (z + 70) // 2].T, origin="lower", cmap="viridis", vmin=1, vmax=3); a.axis("off"); a.set_title(f"z = {z}")
plt.colorbar(i, ax=ax, ticks=[1, 2, 3], label="contexts"); fig.suptitle("Number of contexts in which a voxel is active during erasing"); plt.show()
''', "claim:fig5a-contexts-alike")
result("fig5a-contexts-alike")
claim("fig5b-preparation-activation")
code('''
WANT5B = ["LOC", "S1", "M1", "PM", "SMA", "PPA", "ACC", "OP"]; out5b = {}
for v in ("main", "switch"):
    t, sig, _, _ = U["main", v, "preparation"]; print("\\nG1", "without" if v == "main" else "with", "the context-switch modulator"); j = judge(sig, t, WANT5B)
    e = U["main", v, "rotation+90"][1]; a = (sig & e).sum() / max(1, sig.sum())
    f = [w for w in WANT5B if (sig & REG["HO"][w]).any()]; b = np.mean([bool((e & REG["HO"][w]).any()) for w in WANT5B])
    print(f"coincidence with erasing at +90: (a) {a:.3f} of the preparation voxels, (b) {b:.3f} of the listed regions; found in preparation: {f}")
    for k, h in (("a", a > .5), ("b", b > .5)):
        for r, o in j.items(): out5b[v, k, r] = "reproduced" if o == "reproduced" and h else "partially_reproduced" if (o != "not_reproduced" and h) or o == "reproduced" else "not_reproduced"
print("\\noutcomes over all readings:", pd.Series(out5b).groupby(level=0).value_counts().to_dict())
print({k: v for k, v in out5b.items() if v != out5b["main", "a", "a,i,PM1"]})
t, sig, _, _ = U["main", "main", "preparation"]
show_map(t, sig, "Preparation, cluster pFWE < 0.05", WANT5B, con["main", "main", "preparation"], "contrast (% of global)")
''', "claim:fig5b-preparation-activation")
result("fig5b-preparation-activation")
claim("fig5b-preparation-versus-erasing")
code('''
tp, sp = U["main", "main", "preparation"][:2]; R4 = ["DLPFC", "BG", "cerebellum", "OP"]; res = {}
for c in ("rotation+90", "rotation-90", "mirror"):
    te, se = U["main", "main", c][:2]
    for at in ("HO", "AAL"):
        m = [REG[at][w] for w in R4]; n = np.array([[(se & k).sum(), (sp & k).sum()] for k in m]); x = np.array([[te[k].max(), tp[k].max()] for k in m])
        for rd, v in (("a voxels", n), ("b largest t", x)):
            low = [v[i, 1] < v[i, 0] for i in range(3)]; op = v[3, 1] > v[3, 0]
            res[c, at, rd] = "reproduced" if all(low) and op else "partially_reproduced" if (op and any(low)) or all(low) else "not_reproduced"
        if at == "HO": print(f"\\nerasing at {c}"); print(pd.DataFrame({"voxels, erasing": n[:, 0], "voxels, preparation": n[:, 1], "largest t, erasing": x[:, 0].round(2), "largest t, preparation": x[:, 1].round(2), "size": [k.sum() for k in m]}, index=R4).to_string())
print(); print(pd.Series(res).unstack(0).to_string())
print("found at all in preparation (reading i):", {w: bool((sp & REG["HO"][w]).any()) for w in R4[:3]})
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2)); te, se = U["main", "main", "rotation+90"][:2]; x = np.arange(4)
for k, (q1, q2, l) in enumerate((([(se & REG["HO"][w]).mean() / REG["HO"][w].mean() for w in R4], [(sp & REG["HO"][w]).mean() / REG["HO"][w].mean() for w in R4], "share of region significant"), ([te[REG["HO"][w]].max() for w in R4], [tp[REG["HO"][w]].max() for w in R4], "largest t"))):
    ax[k].bar(x - .2, q1, .4, label="erasing, +90", color="#0072B2"); ax[k].bar(x + .2, q2, .4, label="preparation", color="#D55E00"); ax[k].set_xticks(x, R4); ax[k].set_ylabel(l)
ax[0].legend(); fig.suptitle("Preparation against erasing"); plt.tight_layout(); plt.show()
''', "claim:fig5b-preparation-versus-erasing")
result("fig5b-preparation-versus-erasing")

md('''
## Decoding: group tests

Every permutation test of the claims below, run once here: 5000 permutations each, under the claim's own seed and four more
(seed plus 1000, 2000, 3000 and 4000). `rot` is mean rotation speed, `mir` mirror speed and `gap` their absolute difference, all from
day 2 with outlier trials left out (S). The code's outlier rule is run as a variant with 1000 permutations.
''')
code('''
def group(rule):
    G = {k[1]: np.stack([data[s]["maps"][k] for s in S22]) for k in data[1]["maps"] if k[0] == rule}
    p = perf[rule]; return G, p[:, :2].mean(1), p[:, 2], np.abs(p[:, :2].mean(1) - p[:, 2])
def models(rule):
    """{test: (claim whose seed it takes, added to the seed, model)}"""
    G, rot, mir, gap = group(rule); o = np.ones(22); Zb = np.column_stack([o, gap]); M = song.Model
    return {"visual": ("fig6-visual-direction-occipital", 0, M(G["visual"], o)),
            "movement": ("fig7-movement-direction-regions", 0, M(G["movement"], o)),
            "rotations": ("fig8-rotation-contexts-decoded", 0, M(G["rotations_cv"], o)),
            "rot_mirror": ("rotation-vs-mirror-no-whole-brain-result", 0, M(G["rot_mirror_cv"], o, gap)),
            "prep_rot_mirror": ("fig9-preparation-rotation-vs-mirror-op", 0, M(G["prep_rot_mirror"], o)),
            "prep_rotations": ("preparation-rotations-not-decoded", 0, M(G["prep_rotations"], o)),
            "A-": ("fig10a-rotation-performance-negative-correlation", 0, M(G["rotations_all"], rot, o, "freedman-lane", -1)),
            "B- FL": ("fig10b-mirror-performance-negative-correlation", 0, M(G["rot_mirror_all"], mir, Zb, "freedman-lane", -1)),
            "B- DS": ("fig10b-mirror-performance-negative-correlation", 1, M(G["rot_mirror_all"], mir, Zb, "draper-stoneman", -1)),
            "A+": ("fig10-no-positive-correlations", 0, M(G["rotations_all"], rot, o, "freedman-lane", 1)),
            "B+ FL": ("fig10-no-positive-correlations", 1, M(G["rot_mirror_all"], mir, Zb, "freedman-lane", 1)),
            "B+ DS": ("fig10-no-positive-correlations", 2, M(G["rot_mirror_all"], mir, Zb, "draper-stoneman", 1))}
G, rot, mir, gap = group("main")
flat = [k for k, v in G.items() if (np.ptp(v, 0) == 0).any()]; print("maps with voxels that do not vary over subjects:", flat or "none", "| voxels tested:", int(icv.sum()))
print(f"day 2 speed without outlier trials: rotation {rot.mean():.3f} ({rot.min():.2f} to {rot.max():.2f}), mirror {mir.mean():.3f} ({mir.min():.2f} to {mir.max():.2f}), absolute difference {gap.mean():.3f}; r(rotation, mirror) = {np.corrcoef(rot, mir)[0, 1]:.2f}")
nbr = song.neighbours(icv); SEEDS = (0, 1000, 2000, 3000, 4000); N_PERM = 5000
jobs = [((k, x), m, nbr, seed_of(c) + add + x, N_PERM) for x in SEEDS for k, (c, add, m) in models("main").items()]
jobs += [((k, "code"), m, nbr, seed_of(c) + add, 1000) for k, (c, add, m) in models("code").items()]
m = models("main"); o = np.ones(22)
jobs += [(("rot_mirror", "no covariate"), song.Model(G["rot_mirror_cv"], o), nbr, seed_of("rotation-vs-mirror-no-whole-brain-result") + 1, 1000),
         (("rot_mirror", "26 neighbours"), m["rot_mirror"][2], song.neighbours(icv, False), seed_of("rotation-vs-mirror-no-whole-brain-result") + 2, 1000)]
t = time.time(); T = song.test_all(jobs); print(f"{len(jobs)} tests in {(time.time() - t) / 60:.1f} min")
def sigmap(k, x=0, how="fwe", level=.05): return vol(T[k, x][how] < level) > 0
def tmap(k, x=0): return vol(T[k, x]["t"])
summary = pd.DataFrame({k: {"largest t": T[k, 0]["t"].max(), "smallest pFWE": T[k, 0]["fwe"].min(), "pFWE over seeds": "{:.4f} to {:.4f}".format(*np.sort([T[k, x]["fwe"].min() for x in SEEDS])[[0, -1]]),
    "voxels pFWE<.05": (T[k, 0]["fwe"] < .05).sum(), "over seeds": "{} to {}".format(*np.sort([(T[k, x]["fwe"] < .05).sum() for x in SEEDS])[[0, -1]]),
    "pFWE<.01": (T[k, 0]["fwe"] < .01).sum(), "FDR<.05": (T[k, 0]["q"] < .05).sum(), "code's outlier rule, pFWE<.05": (T[k, "code"]["fwe"] < .05).sum()} for k in m}).T
print(summary.to_string())
''', "group-tests")

def listclaim(i, test, want, title, maps, extra_code=""):
    claim(i)
    code(f'''
WANT = {want!r}
sig, t = sigmap("{test}"), tmap("{test}"); print(f"{{int(sig.sum())}} voxels at pFWE < 0.05, largest t {{t.max():.2f}}"); J = judge(sig, t, WANT)
print("by seed (reading a,i):", [judge(sigmap("{test}", x), t, WANT, False)[next(iter(J))] for x in SEEDS], "| code's outlier rule:", judge(sigmap("{test}", "code"), tmap("{test}", "code"), WANT, False)[next(iter(J))])
print("regions found at pFWE < 0.01:", [w for w in WANT if (sigmap("{test}", level=.01) & REG["HO"][w]).any()])
{extra_code.strip()}
show_map(t, sig, {title!r}, WANT, {maps})
'''.replace("\n\n", "\n"), f"claim:{i}")
    result(i)

claim("fig6-visual-direction-occipital")
code('''
def occipital(sig):
    n = int(sig.sum()); f = {w: int((sig & REG["HO"][w]).sum()) for w in ("OP", "LOC")}; lab = sig & extra["labelled"]
    s = (sig & extra["occipital"]).sum() / max(n, 1); s2 = (lab & extra["occipital"]).sum() / max(lab.sum(), 1)
    return n, f, round(float(s), 3), round(float(s2), 3), "not_reproduced" if not sum(f.values()) else "reproduced" if s > .5 else "partially_reproduced"
sig, t = sigmap("visual"), tmap("visual")
print("voxels at pFWE < 0.05, in OP and LOC, share in the occipital lobe (of all, of those with an atlas label), outcome"); print(occipital(sig))
print("local maxima in OP and LOC:", {w: int((peaks(t, sig) & REG["HO"][w]).sum()) for w in ("OP", "LOC")}, "| highest t", round(float(t.max()), 2), "at", (np.argwhere(t == t.max())[0] * 2 + [-78, -112, -70]).tolist(), "mm")
print("by seed:", [occipital(sigmap("visual", x))[-1] for x in SEEDS], "| code's outlier rule:", occipital(sigmap("visual", "code"))); print("at pFWE < 0.01:", occipital(sigmap("visual", level=.01)))
lab = {n: int((sig & (atlas == i + 1)).sum()) for i, n in enumerate(atlas_names)}; print("labels with most voxels:", dict(sorted(lab.items(), key=lambda x: -x[1])[:10]))
v = G["visual"][:, sig[icv]].mean(1); print("mean accuracy minus 50% in the significant voxels, by subject:", v.round(3).tolist())
show_map(t, sig, "Visual direction, TFCE pFWE < 0.05", ["OP", "LOC", "cerebellum", "precuneus", "M1", "DLPFC"], G["visual"], "accuracy minus 50%")
''', "claim:fig6-visual-direction-occipital")
result("fig6-visual-direction-occipital")
acc = '"accuracy minus 50%"'
listclaim("fig7-movement-direction-regions", "movement", ["M1", "BG", "PM", "cerebellum", "SMG", "DLPFC", "ACC", "temporal", "thalamus"], "Movement direction, TFCE pFWE < 0.05", f'G["movement"], {acc}',
  'x = grid_z = song.grid_points()[..., 2]; pm = sig & REG["HO"]["PM"]; print(f"premotor voxels: {int(pm.sum())}, of which below z = 40 mm (ventral): {int((pm & (x < 40)).sum())}; area 6 of the Juelich atlas: {int((sig & extra[\'PM_BA6\']).sum())}")')
listclaim("fig8-rotation-contexts-decoded", "rotations", ["precuneus", "SPL", "SMG", "BG", "M1", "SMA", "ACC", "MTG", "TP", "hippocampus", "cerebellum"], "-90 against +90 during erasing, TFCE pFWE < 0.05", f'G["rotations_cv"], {acc}')
claim("rotation-vs-mirror-no-whole-brain-result")
code('''
print("smallest pFWE by seed:", {x: round(float(T["rot_mirror", x]["fwe"].min()), 4) for x in SEEDS}); i = int(T["rot_mirror", 0]["fwe"].argmin()); t = tmap("rot_mirror")
pos = lambda i: (np.argwhere(icv)[i] * 2 + [-78, -112, -70]).tolist()
print(f"voxels at pFWE < 0.05: {int(sigmap('rot_mirror').sum())}; largest t {t.max():.2f} at {pos(int(T['rot_mirror', 0]['t'].argmax()))} mm (pFWE there {T['rot_mirror', 0]['fwe'][T['rot_mirror', 0]['t'].argmax()]:.4f}); highest TFCE at {pos(i)} mm")
print(f"code's outlier rule: smallest pFWE {T['rot_mirror', 'code']['fwe'].min():.4f}, {int(sigmap('rot_mirror', 'code').sum())} voxels | TFCE with 26 neighbours: {T['rot_mirror', '26 neighbours']['fwe'].min():.4f}")
n = T["rot_mirror", "no covariate"]; print(f"without the covariate: largest t {n['t'].max():.2f}, {(n['fwe'] < .05).sum()} voxels at pFWE < 0.05 ({(n['fwe'] < .05).mean():.1%} of those tested)")
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4)); p = np.array([T["rot_mirror", x]["fwe"].min() for x in SEEDS]); ax[0].scatter(range(5), p, color="#0072B2"); ax[0].axhline(.05, color="#D55E00", ls="--"); ax[0].set(xticks=range(5), xticklabels=["claim's seed"] + [f"+{x}" for x in SEEDS[1:]], ylabel="smallest pFWE in the brain", title="Threshold (orange) and the result by seed", ylim=(0, max(.1, p.max() * 1.2)))
v = G["rot_mirror_cv"].mean(1); ax[1].scatter(gap, v, color="#0072B2"); b = np.polyfit(gap, v, 1); xx = np.array([0, gap.max()]); ax[1].plot(xx, np.polyval(b, xx), color="0.4"); ax[1].scatter([0], [b[1]], color="#D55E00", zorder=3, label="tested constant"); ax[1].axhline(0, color="k", ls="--", lw=.8); ax[1].legend(); ax[1].set(xlabel="|rotation - mirror speed| (dots/s)", ylabel="accuracy minus 50%, brain mean", title="Accuracy rises with the speed difference"); print(f"brain mean accuracy against the speed difference: r = {np.corrcoef(gap, v)[0, 1]:.2f}"); plt.tight_layout(); plt.show()
''', "claim:rotation-vs-mirror-no-whole-brain-result")
result("rotation-vs-mirror-no-whole-brain-result")
claim("fig9-preparation-rotation-vs-mirror-op")
code('''
sig, t = sigmap("prep_rot_mirror"), tmap("prep_rot_mirror"); op = lambda s: {w: int((s & REG["HO"][w]).sum()) for w in ("OP", "LOC", "cerebellum")}
print(f"{int(sig.sum())} voxels at pFWE < 0.05, by region {op(sig)}, local maxima in OP {int((peaks(t, sig) & REG['HO']['OP']).sum())}; largest t {t.max():.2f} at {(np.argwhere(t == t.max())[0] * 2 + [-78, -112, -70]).tolist()} mm")
print("OP voxels by seed:", [op(sigmap("prep_rot_mirror", x))["OP"] for x in SEEDS], "| code's outlier rule:", op(sigmap("prep_rot_mirror", "code")), "| pFWE < 0.01:", op(sigmap("prep_rot_mirror", level=.01)))
show_map(t, sig, "Rotation against mirror in preparation, TFCE pFWE < 0.05", ["OP", "LOC", "cerebellum", "M1", "DLPFC"], G["prep_rot_mirror"], "accuracy minus 50%", sig2=sigmap("prep_rot_mirror", how="q"), label2="FDR < 0.05")
''', "claim:fig9-preparation-rotation-vs-mirror-op")
result("fig9-preparation-rotation-vs-mirror-op")
claim("fig9-preparation-cerebellum-fdr", "The permutations are those of the previous claim, whose group map this is.")
code('''
cb = {"HO": REG["HO"]["cerebellum"], "AAL": REG["AAL"]["cerebellum"]}
for x in (*SEEDS, "code"):
    q, f = sigmap("prep_rot_mirror", x, "q"), sigmap("prep_rot_mirror", x); print(f"seed {x}: FDR < 0.05 in {int(q.sum())} voxels, cerebellum {int((q & cb['HO']).sum())} (AAL {int((q & cb['AAL']).sum())}); cerebellum at pFWE < 0.05 {int((f & cb['HO']).sum())}")
q = sigmap("prep_rot_mirror", how="q"); t = tmap("prep_rot_mirror"); lab, n = ndimage.label(q, np.ones((3, 3, 3))); z = np.bincount(lab[q & cb["HO"]], minlength=n + 1); k = np.flatnonzero(z)
print("clusters with cerebellar voxels:", [dict(cerebellar=int(z[i]), total=int((lab == i).sum()), peak_t=round(float(t[lab == i].max()), 2)) for i in k])
print("largest t in the cerebellum", round(float(t[cb["HO"]].max()), 2), "smallest q there", round(float(vol(T["prep_rot_mirror", 0]["q"], 1)[cb["HO"]].min()), 4), "| cerebellar voxels at FDR < 0.01, 0.05, 0.10:", [int((sigmap("prep_rot_mirror", how="q", level=l) & cb["HO"]).sum()) for l in (.01, .05, .1)])
fig, ax = plt.subplots(1, 6, figsize=(13, 2.6)); f = sigmap("prep_rot_mirror")
for a, zz in zip(ax, (-50, -42, -34, -26, -18, -10)): a.imshow(t2[:, :45, (zz + 70) // 2].T, origin="lower", cmap="gray", vmax=9000); a.contour(cb["HO"][:, :45, (zz + 70) // 2].T, [.5], colors="w", linewidths=.8); a.imshow(np.where(q & ~f, 1, np.nan)[:, :45, (zz + 70) // 2].T, origin="lower", cmap="cool", vmin=0, vmax=2); a.imshow(np.where(f, 1, np.nan)[:, :45, (zz + 70) // 2].T, origin="lower", cmap="autumn", vmin=0, vmax=2); a.axis("off"); a.set_title(f"z = {zz} mm")
fig.suptitle("Preparation: FDR < 0.05 (blue), pFWE < 0.05 (orange), cerebellum outlined"); plt.show()
''', "claim:fig9-preparation-cerebellum-fdr")
result("fig9-preparation-cerebellum-fdr")
claim("preparation-rotations-not-decoded")
code('''
r = T["prep_rotations", 0]; i = r["t"].argmax(); print(f"voxels at pFWE < 0.05: {(r['fwe'] < .05).sum()}; largest t {r['t'].max():.2f} (pFWE there {r['fwe'][i]:.3f}), smallest pFWE {r['fwe'].min():.3f}; by seed {[round(float(T['prep_rotations', x]['fwe'].min()), 3) for x in SEEDS]}; code's outlier rule {T['prep_rotations', 'code']['fwe'].min():.3f}; FDR < 0.05 in {(r['q'] < .05).sum()} voxels")
m = G["prep_rotations"].mean(1); print(f"brain mean accuracy minus 50%: {m.mean():+.4f} (subjects {m.min():+.3f} to {m.max():+.3f}); in OP {G['prep_rotations'][:, REG['HO']['OP'][icv]].mean():+.4f}, against {G['prep_rot_mirror'][:, REG['HO']['OP'][icv]].mean():+.4f} for rotation against mirror")
fig, ax = plt.subplots(figsize=(7, 3)); b = np.linspace(-6, 10, 90)
ax.hist(r["t"], b, density=True, histtype="step", color="#0072B2", lw=2, label="-90 against +90"); ax.hist(T["prep_rot_mirror", 0]["t"], b, density=True, histtype="step", color="#D55E00", lw=2, label="rotation against mirror, for reference"); ax.plot(b, stats.t.pdf(b, 21), "k--", label="t with 21 df"); ax.set(xlabel="t over the brain", ylabel="density", title="Preparation: the two rotations are not told apart"); ax.legend(); plt.show()
''', "claim:preparation-rotations-not-decoded")
result("preparation-rotations-not-decoded")

md("### Regions of interest from the preparation data")
code('''
RAW = np.stack([data[s]["raw"]["main", "rot_mirror_cv"] for s in S22])
def constant(y, cov):
    X = np.column_stack([np.ones(22), cov]); b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b
    t = b[0] / np.sqrt(e @ e / 20 * np.linalg.inv(X.T @ X)[0, 0]); return float(t), float(stats.t.sf(t, 20))
def roi_table(region, defs, x=0):
    out = {}
    for name, how in defs:
        m = (sigmap("prep_rot_mirror", x, how) & REG["HO"][region])[icv]
        for v, Y in (("a smoothed", G["rot_mirror_cv"]), ("b unsmoothed", RAW)):
            out[name, v] = (int(m.sum()), *(constant(Y[:, m].mean(1), gap) if m.any() else (np.nan, np.nan)))
    return pd.DataFrame(out, index=["voxels", "t", "p"]).T
def roi_outcome(d, paper, tol):
    s = (d.t > 0) & (d.p < .05); return "blocked" if not d.voxels.sum() else "reproduced" if (s & ((d.t - paper).abs() <= tol)).any() else "partially_reproduced" if s.any() else "not_reproduced"
def roi_plot(region, how, title):
    m = (sigmap("prep_rot_mirror", 0, how) & REG["HO"][region])[icv]; y = G["rot_mirror_cv"][:, m].mean(1); b = np.polyfit(gap, y, 1); fig, ax = plt.subplots(figsize=(6, 3.2)); ax.scatter(gap, y, color="#0072B2"); xx = np.array([0, gap.max()]); ax.plot(xx, np.polyval(b, xx), color="0.4"); ax.scatter([0], [b[1]], color="#D55E00", zorder=3, label=f"constant, {b[1]:.3f}"); ax.axhline(0, color="k", ls="--", lw=.8); ax.legend(); ax.set(xlabel="|rotation - mirror speed| (dots/s)", ylabel="accuracy minus 50%", title=title); plt.tight_layout(); plt.show()
''')
claim("roi-op-rotation-vs-mirror-erasing")
code('''
defs = (("a pFWE < 0.05", "fwe"), ("b FDR < 0.05", "q")); d = roi_table("OP", defs); d["within 2.739 +- 0.27"] = (d.t - 2.739).abs() <= .27; print(d.round(4).to_string()); print("outcome:", roi_outcome(d, 2.739, .27))
print("by seed:", {x: (roi_outcome(roi_table("OP", defs, x), 2.739, .27), roi_table("OP", defs, x).t.round(2).tolist()) for x in SEEDS})
m = (sigmap("prep_rot_mirror") & REG["HO"]["OP"])[icv]; y = G["rot_mirror_cv"][:, m].mean(1); print(f"without the covariate t = {stats.ttest_1samp(y, 0).statistic:.2f}; accuracy minus 50% {y.mean():.3f} ({y.min():.3f} to {y.max():.3f})")
roi_plot("OP", "fwe", "Occipital pole during erasing, one dot per subject")
''', "claim:roi-op-rotation-vs-mirror-erasing")
result("roi-op-rotation-vs-mirror-erasing")
claim("roi-cerebellum-rotation-vs-mirror-erasing")
code('''
defs = (("FDR < 0.05", "q"),); d = roi_table("cerebellum", defs); d["within 3.978 +- 0.40"] = (d.t - 3.9781).abs() <= .40; print(d.round(4).to_string()); print("outcome:", roi_outcome(d, 3.9781, .40))
print("by seed:", {x: (roi_outcome(roi_table("cerebellum", defs, x), 3.9781, .40), roi_table("cerebellum", defs, x).t.round(2).tolist()) for x in SEEDS})
y = G["rot_mirror_cv"][:, REG["HO"]["cerebellum"][icv]].mean(1); print("for reference, the whole cerebellum: t, p =", np.round(constant(y, gap), 4))
if d.voxels.iloc[0]: roi_plot("cerebellum", "q", "Cerebellar region during erasing, one dot per subject")
''', "claim:roi-cerebellum-rotation-vs-mirror-erasing")
result("roi-cerebellum-rotation-vs-mirror-erasing")

md("## Decoding accuracy against performance")
scat = '''
fig, ax = plt.subplots(1, 4, figsize=(13, 2.9))
for a, w in zip(ax, SHOW): y = MAPS[:, REG["HO"][w][icv]].mean(1); a.scatter(XX, y, s=14, color="#0072B2"); a.plot(np.sort(XX), np.polyval(np.polyfit(XX, y, 1), np.sort(XX)), color="#D55E00"); a.set(title=f"{LONG.get(w, w)}, r = {np.corrcoef(XX, y)[0, 1]:.2f}", xlabel=XL)
ax[0].set_ylabel("accuracy minus 50%"); fig.suptitle("Region means, one dot per subject"); plt.tight_layout(); plt.show()
'''
claim("fig10a-rotation-performance-negative-correlation")
code('''
WANT10A = ["PM", "M1", "SMA", "SFG", "ACC", "DLPFC", "MTG", "TP", "cerebellum"]; sig, t = sigmap("A-"), tmap("A-")
print(f"{int(sig.sum())} voxels at pFWE < 0.05, largest t (negative slope) {t.max():.2f}, smallest pFWE {T['A-', 0]['fwe'].min():.4f}"); J = judge(sig, t, WANT10A)
print("by seed (a,i,PM1):", [judge(sigmap("A-", x), t, WANT10A, False)["a,i,PM1"] for x in SEEDS], "| code's outlier rule:", judge(sigmap("A-", "code"), tmap("A-", "code"), WANT10A, False)["a,i,PM1"], "| found at pFWE < 0.01:", [w for w in WANT10A if (sigmap("A-", level=.01) & REG["HO"][w]).any()])
pm = sig & REG["HO"]["PM"]; print(f"premotor voxels {int(pm.sum())}, ventral (z below 40 mm) {int((pm & (song.grid_points()[..., 2] < 40)).sum())}")
show_map(t, sig, "Negative correlation of rotation speed and -90 against +90 accuracy, TFCE pFWE < 0.05")
SHOW, MAPS, XX, XL = ("M1", "SMA", "ACC", "cerebellum"), G["rotations_all"], rot, "rotation speed (dots/s)"
''' + scat, "claim:fig10a-rotation-performance-negative-correlation")
result("fig10a-rotation-performance-negative-correlation")
claim("fig10b-mirror-performance-negative-correlation")
code('''
WANT10B = ["OP", "LOC", "S1", "M1", "PM", "SMA", "PPA", "BG", "thalamus", "hippocampus", "temporal", "FP", "DLPFC"]
for k, n in (("B- FL", "(a) Freedman-Lane"), ("B- DS", "(b) Draper-Stoneman")):
    sig, t = sigmap(k), tmap(k); print(f"\\n{n}: {int(sig.sum())} voxels at pFWE < 0.05, largest t {t.max():.2f}"); J = judge(sig, t, WANT10B)
    print("by seed (a,i,PM1):", [judge(sigmap(k, x), t, WANT10B, False)["a,i,PM1"] for x in SEEDS], "| code's outlier rule:", judge(sigmap(k, "code"), tmap(k, "code"), WANT10B, False)["a,i,PM1"])
sig = sigmap("B- FL"); print(f"\\nshare of the brain significant: {sig[icv].mean():.1%}; also the cerebellum, which the Discussion names: {int((sig & REG['HO']['cerebellum']).sum())} voxels")
show_map(tmap("B- FL"), sig, "Negative correlation of mirror speed and rotation against mirror accuracy, TFCE pFWE < 0.05")
res_ = lambda v: v - np.column_stack([np.ones(22), gap]) @ np.linalg.lstsq(np.column_stack([np.ones(22), gap]), v, rcond=None)[0]
SHOW, MAPS, XX, XL = ("OP", "M1", "BG", "DLPFC"), res_(G["rot_mirror_all"]), res_(mir), "mirror speed, covariate removed"
''' + scat, "claim:fig10b-mirror-performance-negative-correlation")
result("fig10b-mirror-performance-negative-correlation")
claim("fig10-no-positive-correlations")
code('''
for k in ("A+", "B+ FL", "B+ DS"):
    r = T[k, 0]; i = r["t"].argmax(); print(f"{k}: voxels at pFWE < 0.05 {(r['fwe'] < .05).sum()}; largest positive t {r['t'].max():.2f} (pFWE there {r['fwe'][i]:.3f}); smallest pFWE {r['fwe'].min():.3f}, by seed {[round(float(T[k, x]['fwe'].min()), 3) for x in SEEDS]}; code's outlier rule {T[k, 'code']['fwe'].min():.3f}")
fig, ax = plt.subplots(1, 2, figsize=(10, 3))
for a, k, n, df in ((ax[0], "A+", "-90 against +90, rotation speed", 20), (ax[1], "B+ FL", "rotation against mirror, mirror speed", 19)): b = np.linspace(-10, 5, 90); a.hist(T[k, 0]["t"], b, density=True, color="#56B4E9"); a.plot(b, stats.t.pdf(b, df), "k--", label="no correlation"); a.axvline(0, color="#D55E00"); a.set(xlabel="t of the slope over the brain", title=n); a.legend(); print(f"{n}: t from {T[k, 0]['t'].min():.2f} to {T[k, 0]['t'].max():.2f}, {(T[k, 0]['t'] < 0).mean():.1%} of voxels negative")
plt.tight_layout(); plt.show()
''', "claim:fig10-no-positive-correlations")
result("fig10-no-positive-correlations")
claim("rotation-structure-regions")
code('''
R4 = ["SFG", "IFG", "TP", "MTG"]
def structure(x=0, second="B- FL", at="HO", show=False):
    a, b = sigmap("A-", x), sigmap(second, x, "q"); va = [int((a & ~b & REG[at][w]).sum()) for w in R4]; na = [int((a & REG[at][w]).sum()) for w in R4]; nb = [int((b & REG[at][w]).sum()) for w in R4]
    if show: print(pd.DataFrame({"first map, pFWE": na, "second map, FDR": nb, "first and not second": va, "size": [int(REG[at][w].sum()) for w in R4]}, index=R4).to_string())
    return outcome([v > 0 for v in va]), outcome([p > 0 and q == 0 for p, q in zip(na, nb)])
print("outcomes: (a) voxel by voxel, (b) whole regions")
for s_ in ("B- FL", "B- DS"):
    for at in ("HO", "AAL"): print("\\n" + s_, at, "atlas"); print(structure(0, s_, at, True))
print("\\nby seed:", [structure(x) for x in SEEDS], "| code's outlier rule:", structure("code"))
a, b = sigmap("A-"), sigmap("B- FL", how="q"); print(f"voxels of the first map absent from the second: {int((a & ~b).sum())} of {int(a.sum())} ({(a & ~b).sum() / a.sum():.1%})")
fig, ax = plt.subplots(1, 7, figsize=(13, 2.5)); R_ = np.any([REG["HO"][w] for w in R4], 0)
for x, z in zip(ax, (-34, -22, -10, 2, 14, 30, 50)): q = (z + 70) // 2; x.imshow(t2[:, :, q].T, origin="lower", cmap="gray", vmax=9000); x.imshow(np.where(a & b, 1, np.nan)[:, :, q].T, origin="lower", cmap="cool", vmin=0, vmax=3, alpha=.6); x.imshow(np.where(a & ~b, 1, np.nan)[:, :, q].T, origin="lower", cmap="autumn", vmin=0, vmax=1.5); x.contour(R_[:, :, q].T, [.5], colors="w", linewidths=.7); x.axis("off"); x.set_title(f"z = {z}")
fig.suptitle("First map only (yellow), in both maps (blue); SFG, IFG, TP and MTG outlined"); plt.show()
''', "claim:rotation-structure-regions")
result("rotation-structure-regions")
claim("ppa-distinguishes-angle-without-correlation")
code('''
def ppa(x=0, at="HO"):
    d, c = sigmap("rotations", x), sigmap("A-", x); n = {w: (int((d & REG[at][w]).sum()), int((c & REG[at][w]).sum())) for w in ("SPL", "precuneus")}; k = sum(a > 0 and b == 0 for a, b in n.values()); return n, ("not_reproduced", "partially_reproduced", "reproduced")[k]
print("significant voxels in (decoding map, negative correlation map)")
for at in ("HO", "AAL"): print(at, ppa(0, at), "sizes", {w: int(REG[at][w].sum()) for w in ("SPL", "precuneus")})
print("by seed:", [ppa(x) for x in SEEDS], "\\ncode's outlier rule:", ppa("code"))
pk = [peaks(tmap(k), sigmap(k)) for k in ("rotations", "A-")]; print("local maxima, reading (ii):", {w: tuple(int((p & REG["HO"][w]).sum()) for p in pk) for w in ("SPL", "precuneus")})
fig, ax = plt.subplots(1, 6, figsize=(13, 2.8)); d, c = sigmap("rotations"), sigmap("A-"); R_ = REG["HO"]["SPL"] | REG["HO"]["precuneus"]
for a, z in zip(ax, (20, 30, 40, 50, 60, 68)): q = (z + 70) // 2; a.imshow(t2[:, :, q].T, origin="lower", cmap="gray", vmax=9000); a.imshow(np.where(d & ~c, 1, np.where(c & ~d, 2, np.where(c & d, 3, np.nan)))[:, :, q].T, origin="lower", cmap="viridis", vmin=1, vmax=3, alpha=.8); a.contour(R_[:, :, q].T, [.5], colors="w", linewidths=1); a.axis("off"); a.set_title(f"z = {z} mm")
fig.suptitle("Decoded only (purple), correlated only (green), both (yellow); SPL and precuneus outlined"); plt.show()
''', "claim:ppa-distinguishes-angle-without-correlation")
result("ppa-distinguishes-angle-without-correlation")
claim("rotation-decoding-regions-mostly-correlated")
code('''
W8 = ["precuneus", "SPL", "SMG", "BG", "M1", "SMA", "ACC", "MTG", "TP", "hippocampus", "cerebellum"]
def most(x=0, at="HO"):
    d, c = sigmap("rotations", x), sigmap("A-", x); f = [w for w in W8 if (d & REG[at][w]).any()]; g = [w for w in f if (c & REG[at][w]).any()]; return len(g), len(f), (d & c).sum() / max(1, d.sum())
for at in ("HO", "AAL"): a, n, v = most(0, at); print(f"atlas {at}: (a) regions {a} of {n} = {a / n:.2f}; (b) voxels {v:.3f}")
print("by seed:", [(f"{a}/{n}", round(float(v), 3)) for a, n, v in map(most, SEEDS)], "| code's outlier rule:", most("code"))
d, c = sigmap("rotations"), sigmap("A-"); e = c[icv].mean(); print(f"share of the whole brain in the correlation map, for reference: {e:.3f}")
fig, ax = plt.subplots(figsize=(10, 3)); x = np.arange(11); ax.bar(x - .2, [(d & REG["HO"][w]).sum() / REG["HO"][w].sum() for w in W8], .4, color="#0072B2", label="-90 against +90 decoded"); ax.bar(x + .2, [(c & REG["HO"][w]).sum() / REG["HO"][w].sum() for w in W8], .4, color="#D55E00", label="negative correlation"); ax.set_xticks(x, W8); ax.set_ylabel("share of region significant"); ax.legend(); ax.set_title("The two maps, by region"); plt.tight_layout(); plt.show()
''', "claim:rotation-decoding-regions-mostly-correlated")
result("rotation-decoding-regions-mostly-correlated")

md("### Alternative explanations")
code('''
def clusters(x=0):
    """Clusters of Figure 10A (18 neighbours, as SPM), largest first, with the frontal voxels of each."""
    lab, n = ndimage.label(sigmap("A-", x), ndimage.generate_binary_structure(3, 2)); z = np.bincount(lab.ravel(), minlength=n + 1)[1:]; o = np.argsort(-z)
    return [((lab == i + 1)[icv], int(z[i]), int(((lab == i + 1) & extra["frontal"]).sum())) for i in o]
def slope(y, x, sign):
    r = stats.linregress(x, y); t = r.slope / r.stderr; return t, stats.t.sf(sign * t, len(x) - 2), r.pvalue
def roi_slopes(maps, x, sign, cl): return [(z, f, *slope(maps[:, m].mean(1), x, sign)) for m, z, f in cl]
CL = clusters(); print(len(CL), "clusters of the Figure 10A map, voxels (frontal):", [(z, f) for _, z, f in CL])
FOUR = {c: np.stack([data[s]["maps"]["main", "four_" + c] for s in S22]) for c in CTX}; FOUR_RAW = {c: np.stack([data[s]["raw"]["main", "four_" + c] for s in S22]) for c in CTX}
print("four-direction accuracy minus 25%, brain mean:", {c: round(float(v.mean()), 4) for c, v in FOUR.items()})
''')
claim("four-direction-decoding-not-correlated-rotation")
code('''
P2 = perf["main"]; worst = {}
for c, i, bound in (("rotation-90", 1, .2), ("rotation+90", 0, .1)):
    for v, Y in (("a smoothed", FOUR[c]), ("b unsmoothed", FOUR_RAW[c])):
        r = pd.DataFrame(roi_slopes(Y, P2[:, i], 1, CL), columns=["voxels", "frontal", "t", "p one-sided", "p two-sided"]); worst[c, v] = r["p one-sided"].min(); print(f"\\n{c}, ROI value {v}; paper p > {bound} for all: smallest one-sided p {worst[c, v]:.3f}, two-sided {r['p two-sided'].min():.3f}"); print(r.head(8).round(3).to_string())
print("\\nany ROI with one-sided p < 0.05:", any(p < .05 for p in worst.values()))
print("by seed (smallest one-sided p over both contexts and values, number of clusters):", [(round(min(x[3] for c, i in (("rotation-90", 1), ("rotation+90", 0)) for Y in (FOUR[c], FOUR_RAW[c]) for x in roi_slopes(Y, P2[:, i], 1, clusters(s))), 3), len(clusters(s))) for s in SEEDS])
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for a, (c, i) in zip(ax, (("rotation-90", 1), ("rotation+90", 0))): y = FOUR[c][:, CL[0][0]].mean(1); a.scatter(P2[:, i], y, color="#0072B2"); a.plot(np.sort(P2[:, i]), np.polyval(np.polyfit(P2[:, i], y, 1), np.sort(P2[:, i])), color="#D55E00"); a.axhline(0, color="k", ls="--", lw=.8); a.set(title=f"{c}, largest cluster", xlabel="speed in that context (dots/s)")
ax[0].set_ylabel("four-direction accuracy minus 25%"); plt.tight_layout(); plt.show()
''', "claim:four-direction-decoding-not-correlated-rotation")
result("four-direction-decoding-not-correlated-rotation")
claim("bold-not-correlated-rotation")
code('''
low = {}
for c, bound in (("rotation-90", .2), ("rotation+90", .5)):
    r = pd.DataFrame(roi_slopes(con["main", "main", c], rot, -1, CL), columns=["voxels", "frontal", "t", "p one-sided", "p two-sided"]); f = r[r.frontal > 0]; low[c] = (r["p one-sided"].min(), f["p one-sided"].min())
    print(f"\\n{c}; paper p > {bound} for all: smallest one-sided p (a) every cluster {low[c][0]:.3f}, (b) clusters with frontal voxels {low[c][1]:.3f}; two-sided {r['p two-sided'].min():.3f}"); print(r.head(8).round(3).to_string())
print("\\nby seed, smallest one-sided p over both contexts, (a) and (b):", [tuple(round(min(x[3] for c in CTX[:2] for x in roi_slopes(con["main", "main", c], rot, -1, clusters(s)) if x[1] > 0 or k == "a"), 3) for k in "ab") for s in SEEDS])
fm = (CL[0][0]) & extra["frontal"][icv]; print("frontal voxels of the largest cluster only: one-sided p", {c: round(float(slope(con["main", "main", c][:, fm].mean(1), rot, -1)[1]), 3) for c in CTX[:2]})
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for a, c in zip(ax, ("rotation-90", "rotation+90")): y = con["main", "main", c][:, CL[0][0]].mean(1); a.scatter(rot, y, color="#0072B2"); a.plot(np.sort(rot), np.polyval(np.polyfit(rot, y, 1), np.sort(rot)), color="#D55E00"); a.set(title=f"{c}, largest cluster", xlabel="rotation speed (dots/s)")
ax[0].set_ylabel("erasing contrast (% of global)"); plt.tight_layout(); plt.show()
''', "claim:bold-not-correlated-rotation")
result("bold-not-correlated-rotation")
claim("mirror-alternative-explanations-absent")
code('''
def inside(x=0, k="B- FL", Y=None, who=None, sign=1, extra_mask=None):
    m = sigmap(k, x) & (mask1 if extra_mask is None else extra_mask); t, sig, tab, _ = song.cluster_rft(sign * Y[:, m[icv]].astype(float), who, np.ones(22), m); return int(m.sum()), float(t[m].max()), int(sig.sum()), (float(tab.p_fwe.min()) if len(tab) else 1.0), len(tab)
tests = {"four-direction accuracy, positive": (FOUR["mirror"], mir, 1, icv), "BOLD, negative": (con["main", "main", "mirror"], mir, -1, mask1),
         "other direction: four-direction accuracy, negative": (FOUR["mirror"], mir, -1, icv), "other direction: BOLD, positive": (con["main", "main", "mirror"], mir, 1, mask1),
         "variant, BOLD on rotation speed (code), negative": (con["main", "main", "mirror"], rot, -1, mask1)}
for k in ("B- FL", "B- DS"):
    print("\\nmask: Figure 10B,", k); print(pd.DataFrame({n: inside(0, k, *v) for n, v in tests.items()}, index=["mask voxels", "largest t", "significant voxels", "smallest cluster pFWE", "clusters at p < 0.001"]).T.round(4).to_string())
print("\\nby seed, significant voxels in the two tests of the claim:", [[inside(x, "B- FL", *tests[n])[2] for n in list(tests)[:2]] for x in SEEDS])
fig, ax = plt.subplots(1, 2, figsize=(9, 3)); m = sigmap("B- FL")[icv]
for a, (Y, l) in zip(ax, ((FOUR["mirror"], "four-direction accuracy minus 25%"), (con["main", "main", "mirror"], "erasing contrast (% of global)"))): y = Y[:, m].mean(1); a.scatter(mir, y, color="#0072B2"); a.plot(np.sort(mir), np.polyval(np.polyfit(mir, y, 1), np.sort(mir)), color="#D55E00"); a.set(xlabel="mirror speed (dots/s)", ylabel=l, title=f"Mean over the Figure 10B mask, r = {np.corrcoef(mir, y)[0, 1]:.2f}")
plt.tight_layout(); plt.show()
''', "claim:mirror-alternative-explanations-absent")
result("mirror-alternative-explanations-absent")

md("## Overlap of the maps")
claim("context-regions-overlap-visual-movement")
code('''
NAMED = [w for w in REG["HO"] if w not in ("PM", "PPA", "temporal")]
def overlap(x=0, b="B- FL", fdr=False, at="HO"):
    maps = {"8": sigmap("rotations", x), "9": sigmap("prep_rot_mirror", x) | (sigmap("prep_rot_mirror", x, "q") if fdr else False), "10A": sigmap("A-", x), "10B": sigmap(b, x)}
    ref = sigmap("visual", x) | sigmap("movement", x); maps["any"] = np.any(list(maps.values()), 0); fr = {w for w in NAMED if (ref & REG[at][w]).any()}; out = {}
    for k, m in maps.items(): f = [w for w in NAMED if (m & REG[at][w]).any()]; out[k] = ((m & ref).sum() / max(1, m.sum()), np.mean([w in fr for w in f]) if f else np.nan, len(f))
    return pd.DataFrame(out, index=["(a) voxels", "(b) regions", "regions found"])
for b in ("B- FL", "B- DS"): print(b); print(overlap(0, b).round(3).to_string())
print("with the FDR voxels of Figure 9:"); print(overlap(0, fdr=True).round(3).to_string()); print("AAL atlas:"); print(overlap(0, at="AAL").round(3).to_string())
print("by seed, share over all context maps (voxels, regions):", [tuple(overlap(x)["any"][:2].round(3)) for x in SEEDS]); ref = sigmap("visual") | sigmap("movement"); print(f"share of the brain in Figure 6 or 7, what an unrelated map would give: {ref[icv].mean():.3f}; not in Figure 6 or 7:", [w for w in NAMED if not (ref & REG["HO"][w]).any()])
o = overlap(); fig, ax = plt.subplots(figsize=(8, 3)); x = np.arange(5); ax.bar(x - .2, o.loc["(a) voxels"], .4, color="#0072B2", label="(a) voxels"); ax.bar(x + .2, o.loc["(b) regions"], .4, color="#E69F00", label="(b) regions"); ax.axhline(.5, color="k", ls="--", label="one half"); ax.axhline(ref[icv].mean(), color="#D55E00", ls=":", label="share of the brain in Figure 6 or 7"); ax.set_xticks(x, ["Figure 8", "Figure 9", "Figure 10A", "Figure 10B", "any"]); ax.set(ylabel="share also in Figure 6 or 7", title="Overlap of the context maps with the visual and movement maps"); ax.legend(fontsize=7, ncol=2); plt.tight_layout(); plt.show()
''', "claim:context-regions-overlap-visual-movement")
result("context-regions-overlap-visual-movement")
claim("movement-regions-match-activated-regions")
code('''
W6 = ["M1", "PM", "SMA", "PPA", "BG", "cerebellum"]; mv, er = sigmap("movement"), U["main", "main", "rotation+90"][1]; res = {}
for at in ("HO", "AAL"):
    for pm in (1, 2):
        k = [extra["PM_BA6"] if w == "PM" and pm == 2 else REG[at][w] for w in W6]
        for p, (a, b) in (("i", (mv, er)), ("ii", (peaks(tmap("movement"), mv), peaks(U["main", "main", "rotation+90"][0], er)))): res[at, pm, p] = outcome([bool((a & m).any() and (b & m).any()) for m in k])
print(pd.DataFrame({"movement decoded": [int((mv & REG["HO"][w]).sum()) for w in W6], "active in erasing": [int((er & REG["HO"][w]).sum()) for w in W6], "both, same voxels": [int((mv & er & REG["HO"][w]).sum()) for w in W6], "size": [int(REG["HO"][w].sum()) for w in W6]}, index=W6).to_string())
print("outcomes by atlas, PM reading and presence reading:", res); print("by seed:", [outcome([bool((sigmap("movement", x) & REG["HO"][w]).any() and (er & REG["HO"][w]).any()) for w in W6]) for x in SEEDS])
nv = ~extra["occipital"]; print(f"outside the occipital lobe, {(mv & er & nv).sum() / (mv & nv).sum():.1%} of the movement voxels are active in erasing; {(er & nv & mask1).sum() / (nv & mask1).sum():.1%} of all voxels are")
fig, ax = plt.subplots(1, 7, figsize=(13, 2.5))
for a, z in zip(ax, (-50, -26, -2, 14, 30, 46, 62)): q = (z + 70) // 2; a.imshow(t2[:, :, q].T, origin="lower", cmap="gray", vmax=9000); a.imshow(np.where(er & ~mv, 1, np.where(mv & ~er, 2, np.where(mv & er, 3, np.nan)))[:, :, q].T, origin="lower", cmap="viridis", vmin=1, vmax=3, alpha=.8); a.axis("off"); a.set_title(f"z = {z} mm")
fig.suptitle("Active in erasing (purple), movement direction decoded (green), both (yellow)"); plt.show(); print(f"notebook so far {(time.time() - T0) / 60:.1f} min")
''', "claim:movement-regions-match-activated-regions")
result("movement-regions-match-activated-regions")
md(SUMMARY)

nb = nbf.v4.new_notebook(); nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}
for i, (k, tags, s) in enumerate(C):
    c = nbf.v4.new_markdown_cell(s) if k == "md" else nbf.v4.new_code_cell(s); c["id"] = f"c{i:03d}"
    if tags: c.metadata["tags"] = tags
    nb.cells.append(c)
dev = "--dev" in sys.argv
if dev:
    for c in nb.cells:
        if "process" in c.metadata.get("tags", []):
            c.source = 'import pickle, os\ntemplate = song.template(); icv = song.icv_mask()\ndata = pickle.load(open(os.environ["TMPDIR"] + "/D.pkl", "rb"))[0]'
        if "--quick" in sys.argv: c.source = c.source.replace("N_PERM = 5000", "N_PERM = 300").replace(", 1000)", ", 300)")
nbf.write(nb, sys.argv[1]); print(len(nb.cells), "cells")
PYEOF
. $TMPDIR/dev/v/bin/activate; python $TMPDIR/build/nb.py $TMPDIR/build/dev.ipynb --dev --quick && cd $TMPDIR/build && python -m ipykernel install --prefix $TMPDIR/dev/v --name dev >/dev/null 2>&1; export PYTHONPATH=entries/song-2023; time jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.kernel_name=dev --output devx.ipynb dev.ipynb 2>&1 | tail -3
cat > show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4);only=sys.argv[2:] 
for c in nb.cells:
  if c.cell_type!='code' or (only and not any(o in t for t in c.metadata.get('tags',[]) for o in only)): continue
  print('\n#####',c.metadata.get('tags') or c.source[:60].replace('\n',' '))
  for o in c.outputs:
    if o.output_type=='stream': print(o.text[:5000])
    elif o.output_type=='error': print('ERR',o.ename,o.evalue[:600],'\n'.join(o.traceback)[-900:])
E
python show.py devx.ipynb | grep -B3 -A12 "ERR" | head -80; date -u
```

```
22 90 lag -1.0 [0.046 0.066 0.061 0.063 0.103 0.112 0.082 0.06  0.074 0.063 0.043]
23 98 lag 0.0 [0.032 0.027 0.049 0.044 0.064 0.134 0.065 0.047 0.045 0.035 0.037]
757.2259800434113
Fri Jan  1 18:57:08 UTC 2027
-rw-r--r-- 1 runner runner 818528279 Jan  1 18:57 D.pkl
Shell cwd was reset to
```

```
115 cells
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2638452 bytes to devx.ipynb

real	3m9.084s
user	10m36.164s
sys	0m6.487s
Fri Jan  1 19:00:18 UTC 2027
Shell cwd was reset to
```

**Agent**

Every notebook cell ran without errors on a quick 300-permutation pass. Now I'll read the printed results closely.

**Agent calls Bash**

```bash
cd $TMPDIR/build; . ../dev/v/bin/activate; python show.py devx.ipynb > out.txt; wc -c out.txt; head -c 28000 out.txt
```

```
73076 out.txt

##### import time, zlib, warnings T0 = time.time() import song    
192 files, 6.48 GB; distinct checksums of the 46 images: 46

identifiers (checksums) of the files read are in `files.id`; for example SHA256E-s264118364--1640729a9201ff64fdb103d95f9ea1107a9a096332beea34d1b2ab5d7f944204.nii.gz


##### ['process']

##### ['sanity']
Behaviour, 23 subjects and 2 days. Distinct values over the 46 event tables:
  rows: [np.int64(300)]
  blocks: [np.int64(15)]
  trials: [np.int64(255)]
  per_context: [(5, 5, 5)]
  dots: [(np.float64(0.0), np.float64(7.0))]
  trial duration 0.30 to 4.22 s (the limit is 3.5 s); above 3.6 s in 6 trials
  blocks whose 17 directions follow the paper's carry-over sequence: 690 of 690
  outlier trials on day 2, 22 subjects: 701 by the Methods' rule (12.5% of 5610), 264 by the code's rule
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; tail -c +28000 out.txt | head -c 29500
```

```
nnot hold the value being set, so the result has dtype float64. Cast the object to float64 before this operation to retain the current behavior.
  d.loc["largest t"] = [t[k].max() for k in m]; d.loc["region size"] = [k.sum() for k in m]
/tmp/claude-1001/ipykernel_12/4203162691.py:37: Pandas4Warning: Setting an item of incompatible dtype is deprecated and will raise an error in a future version of pandas. The existing dtype int64 cannot hold the val

##### ['claim:fig5b-preparation-versus-erasing']

erasing at rotation+90
            voxels, erasing  voxels, preparation  largest t, erasing  largest t, preparation   size
DLPFC                   562                  290           21.690001                    5.99   5667
BG                     2056                  400           11.540000                    5.98   3299
cerebellum             7373                 2452           12.790000                   11.42  22705
OP                      305                 2123            6.450000                   11.81   5139

erasing at rotation-90
            voxels, erasing  voxels, preparation  largest t, erasing  largest t, preparation   size
DLPFC                   618                  290           22.290001                    5.99   5667
BG                     1943                  400           11.330000                    5.98   3299
cerebellum             7965                 2452           11.570000                   11.42  22705
OP                      224                 2123            7.100000                   11.81   5139

[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; grep -v "Pandas4Warning\|d.loc\[\"largest" out.txt | awk '/fig10-no-positive/{p=1} p' | cut -c1-900
cat > $TMPDIR/t6.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np,time
from multiprocessing import get_context
def f(_):
  ic=song.icv_mask();nb=song.neighbours(ic);r=np.random.default_rng(0);Y=np.stack([song.ndimage.gaussian_filter(r.normal(size=ic.shape),1.7)[ic] for _ in range(22)]).astype(np.float32)
  M=song.Model(Y,np.ones(22));M.t(r);song.tfce(M.t(r),nb);a=time.time();T=[M.t(r) for _ in range(40)];b=time.time();[song.tfce(t,nb) for t in T];c=time.time();return round((b-a)*25,1),round((c-b)*25,1)
if __name__=='__main__':
  print('alone t,tfce ms',f(0))
  with get_context('spawn').Pool(4) as p: print('four at once',p.map(f,range(4)))
E
. $TMPDIR/dev/v/bin/activate; python $TMPDIR/t6.py
cat > $TMPDIR/t7.py <<'E'
import sys;sys.path.insert(0,'entries/song-2023')
import song,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
fl=song.file_table()
def g(k):
  r=song.read_raw(fl,song.raw_names(fl,k[1])[k[0]-1]);return [sum(song.outlier_trial(r['points'][b,t],k[1],q) for b in range(15) for t in range(n)) for q,n in(('main',17),('code',15))]
with T(8) as ex:
  for d in(1,2): x=np.array(list(ex.map(g,[(s,d) for s in song.ANALYSED])));print('day',d,x.sum(0),x[:,0].tolist())
E
python $TMPDIR/t7.py
```

```
##### ['claim:fig10-no-positive-correlations']
A+: voxels at pFWE < 0.05 0; largest positive t 1.74 (pFWE there 0.990); smallest pFWE 0.990, by seed [0.99, 0.983, 0.987, 0.987, 0.983]; code's outlier rule 0.997
B+ FL: voxels at pFWE < 0.05 0; largest positive t 1.54 (pFWE there 0.997); smallest pFWE 0.997, by seed [0.997, 1.0, 0.997, 0.993, 1.0]; code's outlier rule 0.977
B+ DS: voxels at pFWE < 0.05 0; largest positive t 1.54 (pFWE there 0.993); smallest pFWE 0.993, by seed [0.993, 1.0, 0.99, 1.0, 0.997]; code's outlier rule 0.973
-90 against +90, rotation speed: t from -6.16 to 1.74, 99.3% of voxels negative
rotation against mirror, mirror speed: t from -9.61 to 1.54, 99.9% of voxels negative


##### ['claim:rotation-structure-regions']
outcomes: (a) voxel by voxel, (b) whole regions

B- FL HO atlas
     first map, pFWE  second map, FDR  first and not second  size
SFG             1046             5010                    82  5511
IFG             1574             2630                    27  2657
TP              2328             3980                   106  4749
MTG             1983             4773                    38  5625
('reproduced', 'not_reproduced')

B- FL AAL atlas
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/song-2023/song.py'
s=open(p).read()
i=s.index("@nb.njit(cache=True)\ndef tfce(t, nbr):"); j=s.index("def neighbours(mask, faces=True):")
s=s[:i]+'''@nb.njit(cache=True)
def tfce(t, nbr):
    """Threshold-free cluster enhancement of the positive part of t (Smith and Nichols 2009; E = 0.5, H = 2),
    integrated exactly over height. nbr: (voxels, k) neighbours within the mask, -1 for none.
    Voxels join from the highest down; each cluster is a tree, and node = (sum added to the cluster since the
    voxel's branch joined, cube of the height down to which it is counted)."""
    n = len(t); out = np.zeros(n, np.float32); pos = np.flatnonzero(t > 0).astype(np.int32)
    o = _order(t[pos].astype(np.float32)); m = len(o)
    rank = -np.ones(n, np.int32); parent = np.arange(m).astype(np.int32); size = np.ones(m, np.int32); node = np.zeros((m, 2))
    for q in range(m):
        v = pos[o[q]]; h = float(t[v]) ** 3
        rank[v] = q; node[q, 1] = h; r = np.int32(q)
        for d in range(nbr.shape[1]):
            w = nbr[v, d]
            if w < 0:
                continue
            u = rank[w]
            if u < 0:
                continue
            while True:
                p = parent[u]
                if p == u:
                    break
                g = parent[p]
                if g == p:
                    u = p
                    break
                node[u, 0] += node[p, 0]; parent[u] = g; u = g     # path halving
            if u == r:
                continue
            node[u, 0] += np.sqrt(size[u]) * (node[u, 1] - h); node[u, 1] = h      # bring the older cluster down to h
            if size[u] < size[r]:
                u, r = r, u
            parent[r] = u; node[r, 0] -= node[u, 0]; size[u] += size[r]; r = u
    for q in range(m):
        if parent[q] == q:
            node[q, 0] += np.sqrt(size[q]) * node[q, 1]
    for q in range(m):
        u = q; a = node[q, 0]
        while parent[u] != u:
            u = parent[u]; a += node[u, 0]
        out[pos[o[q]]] = a / 3
    return out


'''+s[j:]
s=s.replace('"times": m["theTimesAll"],\n            "checks": m["theChecksAll"], "order": m["taskOrder"], "types": m["sessionIdxList"].ravel()}','"times": m["theTimesAll"],\n            "duration": np.array([np.ravel(d) for d in m["durationTrial"].ravel()], float)}')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/build/nb.py'
s=open(p).read()
def R(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
R('d = pd.DataFrame(table, index=wanted).T\n','d = pd.DataFrame(table, index=wanted).T.astype(float)\n')
R('print(d.astype(float).round(1)','print(d.round(1)')
R('a = np.array([[float(np.ravel(t)[-1]) for t in raw[s, d]["times"].ravel()] for s in song.SUBJECTS])','a = np.array([raw[s, d]["duration"].ravel() for s in song.SUBJECTS])')
R('m = np.abs(a[:, None] - b[None]).mean(2)','m = np.median(np.abs(a[:, None] - b[None]), 2)')
R('f"mean difference in trial duration {np.diag(m).max():.3f} s at most when matched, {m[~np.eye(23, dtype=bool)].min():.3f} s at least otherwise")','f"median difference in trial duration {np.diag(m).max():.4f} s at most when matched, {m[~np.eye(23, dtype=bool)].min():.4f} s at least otherwise; identical to 1 ms in", int((np.abs(a - b) < 1e-3).sum()), "of", a.size, "trials")')
R('for x in SEEDS for k, (c, add, m) in models("main").items()]','for x in SEEDS for k, (c, add, m) in models("main").items() if x == 0 or not k.endswith("DS")]')
R('"{:.4f} to {:.4f}".format(*np.sort([T[k, x]["fwe"].min() for x in SEEDS])[[0, -1]])','"{:.4f} to {:.4f}".format(*np.sort([T[k, x]["fwe"].min() for x in seeds(k)])[[0, -1]])')
R('"{} to {}".format(*np.sort([(T[k, x]["fwe"] < .05).sum() for x in SEEDS])[[0, -1]])','"{} to {}".format(*np.sort([(T[k, x]["fwe"] < .05).sum() for x in seeds(k)])[[0, -1]])')
R('def sigmap(k, x=0','def seeds(k): return [x for x in SEEDS if (k, x) in T]                       # the second covariate reading (DS) is run under the claim\'s seed only\ndef sigmap(k, x=0')
R('print("by seed (a,i,PM1):", [judge(sigmap(k, x), t, WANT10B, False)["a,i,PM1"] for x in SEEDS]','print("by seed (a,i,PM1):", [judge(sigmap(k, x), t, WANT10B, False)["a,i,PM1"] for x in seeds(k)]')
R('by seed {[round(float(T[k, x][\'fwe\'].min()), 3) for x in SEEDS]}; code','by seed {[round(float(T[k, x][\'fwe\'].min()), 3) for x in seeds(k)]}; code')
open(p,'w').write(s)
E
cd $TMPDIR; . dev/v/bin/activate; python t5.py | head -6; python t6.py
```

```
tfce exact vs brute max rel err 0.00025185981723434167
icv 235765
one-sample err 2.224667415617887e-06
freedman-lane 2.04450995333616e-06 1.6454301841051233e-06
draper-stoneman 2.04450995333616e-06 1.5238331760869528e-06
ms per perm 10.521668195724487
alone t,tfce ms (0.9, 8.5)
four at once [(1.5, 19.2), (1.4, 18.8), (1.5, 18.0), (1.5, 17.7)]
Shell cwd was reset to
```

**Agent**

TFCE is now about a third faster and still matches brute force. Before the long run, I'm looking at every plot.

**Agent calls Bash**

```bash
cd $TMPDIR/build; . ../dev/v/bin/activate; python nb.py dev.ipynb --dev > /dev/null; cat > sheets.py <<'E'
import nbformat,base64,io,sys
from PIL import Image,ImageDraw
nb=nbformat.read(sys.argv[1],4);ims=[]
for c in nb.cells:
  for o in c.get('outputs',[]):
    if 'image/png' in o.get('data',{}): ims.append((c.metadata.get('tags',[''])[0],Image.open(io.BytesIO(base64.b64decode(o.data['image/png']))).convert('RGB')))
print(len(ims));k=0
W=1000
sheet=[];h=0
def flush():
  global sheet,h,k
  if not sheet: return
  S=Image.new('RGB',(W,h),'white');y=0
  for n,i in sheet: ImageDraw.Draw(S).text((4,y),n,fill='red');S.paste(i,(0,y+14));y+=i.height+18
  S.save(f'{sys.argv[2]}{k}.png');print(k,[n for n,_ in sheet]);k+=1;sheet=[];h=0
for n,i in ims:
  if i.width>W: i=i.resize((W,int(i.height*W/i.width)))
  if h+i.height>1500: flush()
  sheet.append((n,i));h+=i.height+18
flush()
E
python sheets.py devx.ipynb sh
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/build/nb.py", line 6, in <module>
    claims = {c["id"]: c for c in yaml.safe_load(open("claims/song-2023.yaml"))["claims"]}
                                                 ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'claims/song-2023.yaml'
32
0 ['sanity', 'finding-raw-files-without-subject', 'claim:fig4a-speed-by-context', 'claim:fig4a-day2-improvement', 'claim:fig4a-rotations-comparable']
1 ['claim:fig4a-mirror-faster', 'claim:fig4b-trajectories-follow-direction', 'claim:fig5a-erasing-activation', 'claim:fig5a-contexts-alike']
2 ['claim:fig5b-preparation-activation', 'claim:fig5b-preparation-versus-erasing', 'claim:fig6-visual-direction-occipital', 'claim:fig7-movement-direction-regions']
3 ['claim:fig8-rotation-contexts-decoded', 'claim:rotation-vs-mirror-no-whole-brain-result', 'claim:fig9-preparation-rotation-vs-mirror-op', 'claim:fig9-preparation-cerebellum-fdr', 'claim:preparation-rotations-not-decoded']
4 ['claim:roi-op-rotation-vs-mirror-erasing', 'claim:fig10a-rotation-performance-negative-correlation', 'claim:fig10a-rotation-performance-negative-correlation', 'claim:fig10b-mirror-performance-negative-correlation', 'claim:fig10b-mirror-performance-negative-correlation', 'claim:fig10-no-positive-correlations']
5 ['claim:rotation-structure-regions', 'claim:ppa-distinguishes-angle-without-correlation', 'claim:rotation-decoding-regions-mostly-correlated', 'claim:four-direction-decoding-not-correlated-rotation', 'claim:bold-not-correlated-rotation', 'claim:mirror-alternative-explanations-absent', 'claim:context-regions-overlap-visual-movement']
6 ['claim:movement-regions-match-activated-regions']
Shell cwd was reset to
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/song-2023`). Follow `docs/protocol.md` (version `pilot-21`) exactly: do **steps 1 to 5 of the Author section**, then `python tools/entry.py handover entries/song-2023` (step 6). Target: paper doi:10.3389/fnhum.2023.1221944 (Song et al. 2023) on OPENNEURO:ds004562 snapshot 1.0.4 (DOI 10.18112/openneuro.ds004562.v1.0.4). Deliverables:
- `entries/song-2023/` (`entry.yaml`, `requirements.in`, lock, `README.md`, notebook `.ipynb` without outputs, helper `song.py`)
- `attempts/song-2023-01.yaml`
- optionally `questions/song-2023.yaml` (only if the claims file misreads the paper; so far no such question)
- Lock/check/run with `python tools/entry.py lock|all entries/song-2023`; look at every plot in the executed copy (`executed/song-2023/`) by saving images to temp files and opening them; then handover.
- Final message: concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader; (3) numbered list of every point where the protocol was unclear/wrong/missing, with what I did; (4) runtime and anything that failed.

## 2. Key Technical Concepts
BIDS/OpenNeuro streaming; SPM12-like preprocessing in Python (rigid realign, slice timing, ART outliers); ANTs (antspyx) normalisation to MNI152NLin6Asym; GLM with pooled AR(1) ReML; searchlight libsvm-equivalent SVM in numba; TFCE permutation tests (Freedman-Lane / Draper-Stoneman / sign flips); SPM cluster-level RFT; Harvard-Oxford/AAL (CONN atlas), Juelich BA6; BH-FDR.

## 3. Files and Code Sections
**Created by me (nothing pre-existing was modified):**

- `entries/song-2023/song.py` (helper, essentially finished). Main functions: `file_table, read_events, raw_names, read_raw` (now returns points, start, times, duration array (15x17 flattened, `durationTrial`)), `outlier_trial(points, day, rule)`, `read_bold, realign, reslice, slice_timing, outlier_scans, hrf/regressor/cosines/confounds, model_g1, model_g2, fit_glm, designs, decode, _svm, _searchlight(4), normalise, warp, smooth8, process, process_all(files, outliers, tpl, icv, subjects, workers), tfce, neighbours(mask, faces=True), Model(Y,x,Z,how,sign), tfce_test, test_all(jobs), fdr_bh, cluster_rft, template(), icv_mask(), regions()`. Sets thread env vars to 1 and OPENBLAS_L2_SIZE=2048. Pinned inputs: CONN `alfnie/conn@3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9` (rois/atlas.nii/txt, utils/otherrois/aal.nii/txt, art.m rule), SPM `spm/spm12@03ac9473cad402407b6472228377c0167fdc54b8` (tpm/mask_ICV.nii), FSL `fsl/data_atlases@b3ad6133f723052d8295c48c68bbc8ab05961874` (Juelich), TemplateFlow tpl-MNI152NLin6Asym res-02 T1w + desc-brain_mask (S3 version ids recorded in `TEMPLATE_VERSIONS`, printed by the notebook), paper code `YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation@81be0e3ae13344b284fac5c7fc0de5e78a1069d5` (read for method only; cloned to `$TMPDIR/code`). Docstrings mark what DIFFERS from SPM. Note: templateflow URLs read are unversioned keys, with version ids recorded.

- `$TMPDIR/build/nb.py` (TMPDIR=/tmp/claude-1001): notebook builder. Run from the repo root: `python $TMPDIR/build/nb.py <out.ipynb> [--dev] [--quick]`. It optionally imports `RES` (dict claim id -> markdown "**Result: ...**" text), `HEADER`, `SUMMARY` from a module `results` (create `$TMPDIR/build/results.py`; then build to `entries/song-2023/reproduce_song_2023.ipynb` without --dev). `--dev` replaces the process cell by loading `$TMPDIR/D.pkl` (all 22 subjects' maps, made with the final process code); `--quick` uses 300 permutations. 115 cells; tags `process`, `sanity`, `finding-raw-files-without-subject`, `finding-sub16-last-block`, `finding-day1-screen`, `finding-slice-spacing`, `group-tests`, `claim:<id>` for all 27 claims.
- `$TMPDIR/build/show.py <nb> [tags...]` prints outputs; `$TMPDIR/build/devx.ipynb` and `out.txt` are the quick dev run (pre-latest edits).
- Dev venv `$TMPDIR/dev/v` (python 3.13; numpy 2.3.5, scipy 1.15.3, nibabel 5.5.0, nilearn 0.14.1, numba 0.68.1, scikit-learn 1.10.0, antspyx; kernel `dev`). requirements.in should need: antspyx, matplotlib, nibabel, numba (>=0.61, otherwise the resolver picks an old numba/llvmlite that does not build), numpy, pandas, requests, scipy. antspyx needed `--only-binary` to avoid a source build; check that the lock resolves to wheels.
- Formats to copy: `entries/fouke-2025/{entry.yaml,README.md}`, `attempts/fouke-2025-01.yaml` (schema_version 3 keys: id, datasets, paper, date, entry, provenance{kind, accountable.name, agent{harness, model, protocol}, runner{platform,url}}, inputs[{what,source}], outcomes[{claim,outcome,notebook,output,notes,measured,deviations,blocked_by,assumed,seed_sensitive}], findings[{kind,about,severity,statement...,notebook,output}]). Check `schemas/attempt.schema.json` and `schemas/entry.schema.json` for exact keys. entry.yaml: schema_version, name, type: reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers, related [`openneuro:ds004562/1.0.4` uses_data, `doi:10.3389/fnhum.2023.1221944` reproduces]. `tools/entry.py check` needs the dataset id and version named in notebook/helper, a `sanity` tag, no outputs, no embedded images/long literals/local paths (no "/tmp", "/home" strings).

## 4. Errors and fixes
- First venv install: numba resolved to an old version needing a source build, antspyx to a CMake build → `--only-binary :all:` and `numba>=0.61`.
- Hand-to-cursor tables for +90 and -90 were swapped in `designs` → fixed: `hand = {P90: [U, D, R, L], N90: [D, U, L, R], MIR: [R, L, U, D]}`; then the label check matched the code.
- N4 at shrink 2 (79 s) and CC SyN (168 s) too slow → N4 shrink 4 with few iterations + mattes SyN (~35 s).
- My dev script `grp.py` shadowed stdlib `grp` → renamed `group_dev.py`; `bool` / `s` slips in `beh.py` fixed.
- Clock check averaged over the whole brain was ambiguous (sub-14 peaked at -9 s) → uses the 5% best-fit voxels; now peaks within ±2 s in all 22.
- Pandas dtype warning flooding outputs → `.astype(float)` in `judge` (edited, not yet re-run).
- TFCE under 4 parallel workers 27 ms/perm → rewritten with rank ordering and path halving: ~18 ms (8.5 ms alone).

No user corrections were given beyond system reminders (see 6).

## 5. Problem Solving: checks run and results
- SVM vs sklearn SVC: 1 sign mismatch of 12000, max decision difference 0.0009. PASS.
- Design pair sets: counts visual 12, movement 12, rotations 8/40 cv, rot_mirror 16/80 cv, prep 5/10; visual and movement sets equal the code's matrices; movement labels consistent after the fix. PASS. (The rotation and mirror context pairs were transcribed from the code listing, not compared mechanically.)
- New TFCE vs brute force: max relative error 0.00025; one-sample t error 2e-6; Freedman-Lane/Draper-Stoneman permuted t vs OLS error ~2e-6; RFT smoothness estimate 8.2 mm vs 8.0 expected. PASS (re-run after the TFCE rewrite).
- Registration viewed for subs 1,3,7,12,14,15,18,21: good; T1s are defaced.
- Full 22-subject processing: 12.6 min with 4 workers (~130 s each), ~1.9 GB per worker. No failures.
- Quick notebook run (300 perms, D.pkl): no cell errors, 3.1 min. **The notebook has not been re-run since the latest edits** (new tfce, durations-based matching cell, DS only under the claim's seed, `seeds(k)`, dtype fix). Plots have **not** been viewed yet.

**Quick-run results (300 perms; the imaging permutation numbers must be replaced by the 5000-perm run):**
- Behaviour (final, no permutations): fig4a-speed: day 2 rotation 1.721, mirror 2.439 (all readings match; measured reading (a)) → reproduced. day2-improvement: +0.017/+0.246/+0.146, mean +0.136 (7.5%), Wilcoxon p .783/.123/.211, mean p .095 → reproduced. rotations-comparable: p 0.1886 and 0.9870, identical to the paper → reproduced. mirror-faster: p .0002,.0017,.0010,.0012 identical → reproduced 4/4. above-zero: lowest CI bound 1.213 → reproduced. fig4b: day 2 shares 0.80–0.97 in every context/direction → reproduced.
- fig5a-erasing: all 9 regions in all contexts under (a)(i) → reproduced; (a)(ii) partial (DLPFC has no local maximum at +90) → assumed. fig5a-alike: 0 regions differ (ii: DLPFC differs → partial, assumed); Dice .92/.91/.90. fig5b-preparation: all 8 found, coincidence .677 / 1.0 → reproduced (AAL+(ii) partial → assumed). fig5b-versus-erasing: reproduced under all readings; DLPFC, BG, cerebellum are still found in preparation (the Discussion's stronger wording does not hold).
- fig6: 17569 voxels, occipital share .69 → reproduced. fig7: reproduced under (a)(i) at all seeds (SMG only 1 voxel; AAL or (ii) partial → assumed; check seed sensitivity). fig8: reproduced (ii partial → assumed). rotation-vs-mirror: smallest pFWE .060–.080, 0 voxels → reproduced (near threshold; 26-neighbour .086; code outlier rule .063; without the covariate 75% of brain). fig9 OP: 2582 OP voxels, peak t 10.0 → reproduced. fig9 cerebellum FDR: 0 voxels because p resolution is limited at 300/1000 perms; needs 5000 perms. prep-rotations: pFWE .78 → reproduced. roi-op: t 2.89/2.93, p .0045 → reproduced. roi-cerebellum: empty ROI so far → blocked (reason `other`/dependency) unless FDR voxels appear at 5000 perms. fig10a: all 9 regions, all readings → reproduced. fig10b: all 13 under (a)(i), FL and DS (ii partial in HO → assumed). fig10-no-positive: pFWE ≥.97 → reproduced. rotation-structure: (a) voxelwise reproduced (but only 1.6% of first-map voxels absent from the second), (b) whole region not_reproduced → readings disagree; adopt the best-supported reading as an assumption (the paper's sentence speaks of "areas" that lack significance even at FDR, which supports (b); decide and justify) . ppa-without-correlation: SPL 1027 and precuneus 194 voxels in the correlation map → not_reproduced. mostly-correlated: 11/11 regions (voxels .31–.47) → (a) reproduced, (b) not; (a) is best supported → assumed. four-direction: smallest one-sided p .251 → reproduced. bold-rotation: smallest p .267 → reproduced. mirror-alternatives: no significant clusters → reproduced. context-overlap: (a) voxels .19, (b) regions 1.0 → disagree; choose and mark assumed. movement-match: reproduced (ii partial in HO → assumed).
- Performance with outlier trials removed: rotation 1.906, mirror 2.565, gap .832, r=.53. Group mask 179490 (G1), ICV 235765.

**Findings so far.** About data (all `minor`): raw .mat files carry no subject id and no description (identifier_missing; they match the subjects in name order 23/23 on both days); sub-16 block 15 rows list 17 trials with 0 dots and no mouse movement (only start samples; README says incomplete scan; 1356 vs 1360 volumes); day-1 cursor coordinates start at (500,375), implying a 1000x750 screen where the paper says 800x600 both days; slice spacing 3.6 mm (3 mm thick) where the paper says 3x3x3 mm. About the paper: `code_mismatch` outlier rule (sqrt of MEAN of squares, trials 1–15: 264 vs 701 trials of 5610 on day 2), `code_mismatch` Step2_fmri06 uses rotation performance for mirror; `methods_unavailable` questions: TFCE program/parameters and covariate permutation, atlas and rule for calling a region found, FDR computation, ROI extraction, what "areas" means for rotation-structure and overlap. 6 trials last >3.6 s (max 4.22). All 46 images have distinct checksums; largest between-subject mean-image correlation .76 (no duplicates). Snapshot 1.0.4 is the one cited by the dataset and the newest (CHANGES lists 1.0.0–1.0.4).

**Deviations to record:** ANTs instead of SPM unified segmentation; no unwarp; cubic instead of 7th-degree spline reslicing; own GLM/ReML (≤6000 responsive voxels), SPM-equivalent mask; native contrast normalised then smoothed; searchlight radius 3 voxels (9x9x10.8 mm); empty block/direction cells (subs 3,6,12: 1 each; 14: 3; 15: 9) left out; TFCE exact integration, 6 neighbours, E .5 H 2; slice-timing per own JSON; SPM standalone (`spm-python`) exists on PyPI but would not fit the 60 min limit (estimate, not tried).

## 6. All user messages
1. The task prompt (above, plus): do not read `docs/pilot-notes.md` or other attempts; the claims file decides what is tested, do not change a claim's statement, expected values or criterion; take missing method details from the paper citing the passage (step 1.6); read snapshot files anonymously via GraphQL `urls[0]` into memory; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."; use a pinned version and record why in the notebook header; "Do not verify your own work"; draw the plots the protocol asks for and look at each one in the executed copy before finishing (save its image to a temporary file and open it); "Do not commit or push: the workflow commits your changes."; Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (`pilot-21`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53175904028"; Date 2027-01-01. "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Record ambiguities; never choose a claim's method silently; ask a reader only if the claims file misreads the paper. "Run every command in the foreground and wait for it to finish"; time long commands on a subset first. Time: run started 17:50 UTC, stopped at 22:50 UTC; "At 22:05 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks. Check `date -u` between steps.

System-level constraints that still apply: run Bash in the sandbox by default (`dangerouslyDisableSandbox` only after evidence of a sandbox-caused failure); use `$TMPDIR` for temp files, not `/tmp`; treat user/project details as private in requests to outside services; use they/them for people whose pronouns are unstated; never stage/commit/delete sandbox placeholder files; untrusted downloads stay out of script directories.
System reminders (not from the user) asked to make slow commands finish sooner by running independent parts in parallel without skipping checks or overloading the machine, to look before deleting things I did not create, and to give the user brief progress updates.

## 7. Pending Tasks
1. Run the notebook with the full 5000 permutations and read the numbers; view all plots.
2. Write `RES`, `HEADER` (paper, dataset + version and why, text the claims file was written from, claims table tested/blocked), `SUMMARY` (claims/outcomes table, differences from the paper, dataset findings, and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.") in `$TMPDIR/build/results.py`; every sentence must be backed by printed numbers.
3. Write `entry.yaml`, `requirements.in`, `README.md` (also with the failure sentence, and which data checks were made), the notebook; `lock`, `all` (expected ~13 min processing + ~25–30 min permutations; must be under 60 min).
4. Write `attempts/song-2023-01.yaml` (outcomes with measured/notes/deviations/assumed/seed_sensitive, seed ranges over five seeds, inputs, findings with severity + notebook/output tags), then run the checks and `handover`.
5. Final report.

## 8. Current Work
Just finished rewriting `tfce` in `song.py` (path halving, rank arrays) and editing `nb.py` (dtype fix, duration-based raw matching cell, DS reading only under the claim's seed, `seeds(k)` helper). Re-verified TFCE (error 0.00025 vs brute force) and timing (~18 ms/perm with four workers). Estimated cost: about 52 main jobs x 5000 + 14 x 1000 variants ≈ 274k perms x ~19.5 ms / 4 ≈ 22 min. Last clock reading was 19:00 UTC, before these edits.

## 9. Optional Next Step
Check `date -u`, rebuild the notebook from `nb.py` in `--dev` mode without `--quick` and execute it with the `dev` kernel (PYTHONPATH = entries/song-2023) to get the 5000-permutation numbers (~25 min); in the same step draft entry.yaml/requirements.in and run the lock. Then view the plots, write results/records, and do the official `tools/entry.py all`. This continues the stated work: "I'll tighten TFCE's inner loop and re-verify it against brute force. I'll also drop redundant seed runs for the second covariate reading", ahead of "the full run".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fb008ca-8541-4543-8a1e-a9883c6f2e7c.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/v/bin/activate; python $TMPDIR/build/nb.py $TMPDIR/build/dev.ipynb --dev | tail -3; ls -la $TMPDIR/build
```

```
Fri Jan  1 19:02:49 UTC 2027
115 cells
total 4540
drwxr-xr-x  2 runner runner    4096 Jan  1 19:01 .
drwx-----T 11 runner runner    4096 Jan  1 19:01 ..
-rw-r--r--  1 runner runner   93633 Jan  1 19:02 dev.ipynb
-rw-r--r--  1 runner runner 2638452 Jan  1 19:00 devx.ipynb
-rw-r--r--  1 runner runner   64944 Jan  1 19:01 nb.py
-rw-r--r--  1 runner runner   73076 Jan  1 19:00 out.txt
-rw-r--r--  1 runner runner  220318 Jan  1 19:01 sh0.png
-rw-r--r--  1 runner runner  374153 Jan  1 19:01 sh1.png
-rw-r--r--  1 runner runner  275420 Jan  1 19:01 sh2.png
-rw-r--r--  1 runner runner  259146 Jan  1 19:01 sh3.png
-rw-r--r--  1 runner runner  284826 Jan  1 19:01 sh4.png
-rw-r--r--  1 runner runner  260351 Jan  1 19:01 sh5.png
-rw-r--r--  1 runner runner   67460 Jan  1 19:01 sh6.png
-rw-r--r--  1 runner runner     775 Jan  1 19:01 sheets.py
-rw-r--r--  1 runner runner     455 Jan  1 19:00 show.py
```

**Agent calls Bash**

```bash
echo $TMPDIR/build/sh*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh0.png"
}
```

```
/tmp/claude-1001/build/sh0.png /tmp/claude-1001/build/sh1.png /tmp/claude-1001/build/sh2.png /tmp/claude-1001/build/sh3.png /tmp/claude-1001/build/sh4.png /tmp/claude-1001/build/sh5.png /tmp/claude-1001/build/sh6.png
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/sh6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/build; grep -n "Region means\|def scatter\|def region_dots\|removed\|'rot'\|\"rot\"\|D\[" nb.py | head -60; grep -n "def decode" -A75 $OLDPWD/entries/song-2023/song.py
```

```
540:ax[0].set_ylabel("accuracy minus 50%"); fig.suptitle("Region means, one dot per subject"); plt.tight_layout(); plt.show()
561:SHOW, MAPS, XX, XL = ("OP", "M1", "BG", "DLPFC"), res_(G["rot_mirror_all"]), res_(mir), "mirror speed, covariate removed"
630:def decode(betas, mask, era, prep, four=True):
631-    """All searchlight maps of a subject, in native space, accuracy minus chance, zero outside the mask.
632-    betas: (columns, x, y, z)."""
633-    xyz = np.argwhere(mask); index = -np.ones(mask.shape, np.int64); index[mask] = np.arange(len(xyz))
634-    B = betas[:, mask].astype(np.float32); des = designs(era, prep); maps = {}
635-    sets = [(["visual", "movement", "rot_mirror_cv", "rot_mirror_all"], era.ravel()),       # scaled over all 60 betas
636-            (["rotations_cv", "rotations_all"], era[:2].ravel()),                           # over the 40 rotation betas
637-            (["prep_rot_mirror"], prep.ravel()), (["prep_rotations"], prep[:2].ravel())]
638-    for names, cols in sets:
639-        cols = cols[cols >= 0]; rows = {c: i for i, c in enumerate(cols)}
640-        splits = [s for n in names for s in des[n]]
641-        group = np.array([g for g, n in enumerate(names) for _ in des[n]])
642-        out = np.empty((len(xyz), len(names)))
643-        _searchlight(B[cols], index, xyz, SPHERE, *_pack(splits, rows), group, out)
644-        for g, n in enumerate(names):
645-            maps[n] = np.zeros(mask.shape, np.float32); maps[n][mask] = out[:, g]
646-    for c, name in enumerate(CONTEXTS) if four else []:
647-        d, k = np.nonzero(era[c] >= 0); out = np.empty(len(xyz))
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; grep -n "fig10a-rotation\|fig8-rotation-contexts" nb.py; grep -n "Region means" -B45 -A12 nb.py | head -150
```

```
400:            "rotations": ("fig8-rotation-contexts-decoded", 0, M(G["rotations_cv"], o)),
404:            "A-": ("fig10a-rotation-performance-negative-correlation", 0, M(G["rotations_all"], rot, o, "freedman-lane", -1)),
459:listclaim("fig8-rotation-contexts-decoded", "rotations", ["precuneus", "SPL", "SMG", "BG", "M1", "SMA", "ACC", "MTG", "TP", "hippocampus", "cerebellum"], "-90 against +90 during erasing, TFCE pFWE < 0.05", f'G["rotations_cv"], {acc}')
542:claim("fig10a-rotation-performance-negative-correlation")
550:''' + scat, "claim:fig10a-rotation-performance-negative-correlation")
551:result("fig10a-rotation-performance-negative-correlation")
495-m = G["prep_rotations"].mean(1); print(f"brain mean accuracy minus 50%: {m.mean():+.4f} (subjects {m.min():+.3f} to {m.max():+.3f}); in OP {G['prep_rotations'][:, REG['HO']['OP'][icv]].mean():+.4f}, against {G['prep_rot_mirror'][:, REG['HO']['OP'][icv]].mean():+.4f} for rotation against mirror")
496-fig, ax = plt.subplots(figsize=(7, 3)); b = np.linspace(-6, 10, 90)
497-ax.hist(r["t"], b, density=True, histtype="step", color="#0072B2", lw=2, label="-90 against +90"); ax.hist(T["prep_rot_mirror", 0]["t"], b, density=True, histtype="step", color="#D55E00", lw=2, label="rotation against mirror, for reference"); ax.plot(b, stats.t.pdf(b, 21), "k--", label="t with 21 df"); ax.set(xlabel="t over the brain", ylabel="density", title="Preparation: the two rotations are not told apart"); ax.legend(); plt.show()
498-''', "claim:preparation-rotations-not-decoded")
499-result("preparation-rotations-not-decoded")
500-
501-md("### Regions of interest from the preparation data")
502-code('''
503-RAW = np.stack([data[s]["raw"]["main", "rot_mirror_cv"] for s in S22])
504-def constant(y, cov):
505-    X = np.column_stack([np.ones(22), cov]); b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b
506-    t = b[0] / np.sqrt(e @ e / 20 * np.linalg.inv(X.T @ X)[0, 0]); return float(t), float(stats.t.sf(t, 20))
507-def roi_table(regio
[... 46 more lines not kept]
```

**Agent**

The two plots use different maps: Figure 8 reads `rotations_cv` and Figure 10A reads `rotations_all`. I need to know what `_all` measures, and whether the paper really correlates that one.

**Agent calls Bash**

```bash
cd  grep -n "^def designs" -A55 entries/song-2023/song.py; grep -n "_all\b\|cross-valid\|rotations_all" $TMPDIR/build/nb.py | cut -c1-500 | head -30; ls $TMPDIR/code $TMPDIR
```

```
410:def designs(era, prep):
411-    """Training and test sets of every decoding analysis, as lists of (training, labels, test, labels) over beta
412-    columns. Directions: 0 left, 1 right, 2 up, 3 down; contexts: 0 +90, 1 -90, 2 mirror.
413-    Figures 2 and 3 of the paper; Step3_mvpa02 to 08 of the code."""
414-    L, R, U, D = range(4); P90, N90, MIR = range(3)
415-    # visual direction that a hand movement (left, right, up, down) gives in each context
416-    hand = {P90: [U, D, R, L], N90: [D, U, L, R], MIR: [R, L, U, D]}
417-    hand_of = {c: {v: h for h, v in enumerate(hand[c])} for c in hand}
418-    def part(a, b, folds=None):
419-        """a and b are (context, direction) for the two classes; folds picks block occurrences."""
420-        x = [(era[c][d][k], lab) for (c, d), lab in ((a, 1), (b, -1)) for k in (range(5) if folds is None else folds)]
421-        x = [(i, l) for i, l in x if i >= 0]
422-        return [i for i, _ in x], [l for _, l in x]
423-    out = {"visual": [], "movement": []}
424-    for c1 in range(3):
425-        for c2 in range(3):
426-            if c1 == c2:
427-                continue
428-            for pair in ((U, D), (L, R)):
429-                tr, te = [(c1, d) for d in pair], [(c2, d) for d in pair]
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "fig10a\|fig10b" -A40 claims/song-2023.yaml | head -130; grep -rn -i "cross\|cv\b\|nchunks\|chunk\|correl" $TMPDIR/code --include=*.m | cut -c1-220 | head -60
```

```
513:- id: fig10a-rotation-performance-negative-correlation
514-  statement: >-
515-    Across participants, mean rotation performance correlated negatively with the accuracy of decoding
516-    -90 against +90 in regions including premotor area, M1, SMA, superior frontal gyrus, ACC, DLPFC,
517-    middle temporal gyrus, temporal pole and cerebellum.
518-  source: >-
519-    Results, Task-context representation commonality correlates to task performance, paragraph 2;
520-    Figure 10A
521-  quote: >-
522-    we identified a negative correlation between mean rotation context performance and decoding accuracy
523-    of the two rotation contexts in various brain regions, such as PM, M1, SMA, SFG (superior frontal
524-    gyrus), ACC, DLPFC, MTG, TP, and cerebellum
525-  statistics:
526-  - test: one-sided group regression, TFCE, 5000 permutations
527-    p: 0.05
528-    p_relation: "<"
529-    corrected: family-wise error over the whole brain
530-    n: 22 participants
531-  criterion: >-
532-    P, O, G2 and D for the 8 pairs of Figure 3A WITHOUT the leave-two-block-out split, so each pair
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate; sed -n 375,400p $TMPDIR/build/nb.py | cut -c1-400; sed -n 552,575p $TMPDIR/build/nb.py | cut -c1-900; grep -n "def perf\|rot, mir\|rot =\|mir =\|gap =" $TMPDIR/build/nb.py | cut -c1-300
python - <<'E'
import pickle,os,numpy as np
d=pickle.load(open(os.environ['TMPDIR']+'/D.pkl','rb')); print(type(d),len(d)); k=list(d)[0]; print(k,d[k].keys()); print([ (q,getattr(v,'shape',None)) for q,v in d[k].items()]); print(list(d[k]['raw'])[:30])
for n in ('rotations','rot_mirror'):
  a=np.array([[np.nanmean(d[s]['raw']['main',n+x]) for x in('_cv','_all')] for s in d]); print(n,a.mean(0),a.min(0),a.max(0),np.corrcoef(a.T)[0,1])
E
grep -n "make_design\|design\.\(train\|test\|label\)" $TMPDIR/code/Code_fMRI_analysis/Step3_mvpa07_Commonality01*.m | head -40
```

```
print(); print(pd.Series(res).unstack(0).to_string())
print("found at all in preparation (reading i):", {w: bool((sp & REG["HO"][w]).any()) for w in R4[:3]})
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2)); te, se = U["main", "main", "rotation+90"][:2]; x = np.arange(4)
for k, (q1, q2, l) in enumerate((([(se & REG["HO"][w]).mean() / REG["HO"][w].mean() for w in R4], [(sp & REG["HO"][w]).mean() / REG["HO"][w].mean() for w in R4], "share of region significant"), ([te[REG["HO"][w]].max() for w in R4], [tp[REG["HO"][w]].max() for w in R4], "largest t"))):
    ax[k].bar(x - .2, q1, .4, label="erasing, +90", color="#0072B2"); ax[k].bar(x + .2, q2, .4, label="preparation", color="#D55E00"); ax[k].set_xticks(x, R4); ax[k].set_ylabel(l)
ax[0].legend(); fig.suptitle("Preparation against erasing"); plt.tight_layout(); plt.show()
''', "claim:fig5b-preparation-versus-erasing")
result("fig5b-preparation-versus-erasing")

md('''
## Decoding: group tests

Every permutation test of the claims below, run once here: 5000 permutations each, under the claim's own seed and four more
(seed plus 1000, 2000, 3000 and 4000). `rot` is mean rotation speed, `mir` mirror speed and `gap` their absolute difference, all from
day 2 with outlier trials left out (S). The code's outlier rule is run as a variant with 1000 permutations.
''')
code('''
def group(rule):
    G = {k[1]: np.stack([data[s]["maps"][k] for s in S22]) for k in data[1]["maps"] if k[0] == rule}
    p = perf[rule]; return G, p[:, :2].mean(1), p[:, 2], np.abs(p[:, :2].mean(1) - p[:, 2])
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate; sed -n 134,175p $TMPDIR/code/Code_fMRI_analysis/Step3_mvpa07_Commonality01*.m; grep -n "D.pkl" -B2 -A6 $TMPDIR/build/nb.py | cut -c1-300
cat > $TMPDIR/build/inf.py <<'E'
import pickle,os,numpy as np
d=pickle.load(open(os.environ['TMPDIR']+'/D.pkl','rb')); print([type(x) for x in d]); 
for x in d:
  if isinstance(x,dict): print(list(x)[:30])
d=next(x for x in d if isinstance(x,dict) and 1 in x and 'maps' in x[1]); S=sorted(d)
print(list(d[1]['maps']))
for n in ('rotations','rot_mirror'):
  a=np.array([[d[s]['maps']['main',n+x].mean() for x in('_cv','_all')] for s in S]); print(n,'mean',a.mean(0),'min',a.min(0),'max',a.max(0),'r cv/all',np.corrcoef(a.T)[0,1])
E
python $TMPDIR/build/inf.py
```

```
temp_mat_test = zeros(40,8);
    %
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_upward'),1) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_upward'),1) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_rightward'),1) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_leftward'),1) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_leftward'),2) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_leftward'),2) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_upward'),2) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_downward'),2) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_rightward'),3) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_rightward'),3) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_downward'),3) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_upward'),3) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation-90_downward'),4) = 1;
    temp_mat_train(contains(cfg.files.labelname,'rotation+90_downward'),4) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_leftward'),4) = 1;
    temp_mat_test(contains(cfg.files.labelname,'rotation+90_rightward'),4) = 1;
    %
    temp_mat_test(contains(cfg.files.labelname,'rotation-90_upward'),5) = 1;
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate; sed -n 398,425p $TMPDIR/build/nb.py | cut -c1-900
cat >> $TMPDIR/build/inf.py <<'E'
E
grep -n "ev\[\|perf\b" $TMPDIR/build/nb.py | head -8 | cut -c1-250; grep -n "def judge" -A22 $TMPDIR/build/nb.py | cut -c1-350; python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'));d=s.get('$defs',s.get('definitions',{}));print(json.dumps(s['properties'].get('findings'))[:3500]);print(json.dumps(s['properties'].get('outcomes'))[:5000]);print(list(d))
E
```

```
return {"visual": ("fig6-visual-direction-occipital", 0, M(G["visual"], o)),
            "movement": ("fig7-movement-direction-regions", 0, M(G["movement"], o)),
            "rotations": ("fig8-rotation-contexts-decoded", 0, M(G["rotations_cv"], o)),
            "rot_mirror": ("rotation-vs-mirror-no-whole-brain-result", 0, M(G["rot_mirror_cv"], o, gap)),
            "prep_rot_mirror": ("fig9-preparation-rotation-vs-mirror-op", 0, M(G["prep_rot_mirror"], o)),
            "prep_rotations": ("preparation-rotations-not-decoded", 0, M(G["prep_rotations"], o)),
            "A-": ("fig10a-rotation-performance-negative-correlation", 0, M(G["rotations_all"], rot, o, "freedman-lane", -1)),
            "B- FL": ("fig10b-mirror-performance-negative-correlation", 0, M(G["rot_mirror_all"], mir, Zb, "freedman-lane", -1)),
            "B- DS": ("fig10b-mirror-performance-negative-correlation", 1, M(G["rot_mirror_all"], mir, Zb, "draper-stoneman", -1)),
            "A+": ("fig10-no-positive-correlations", 0, M(G["rotations_all"], rot, o, "freedman-lane", 1)),
            "B+ FL": ("fig10-no-positive-correlations", 1, M(G["rot_mirror_all"], mir, Zb, "freedman-lane", 1)),
            "B+ DS": ("fig10-no-positive-correlations", 2, M(G["rot_mirror_all"], mir, Zb, "draper-stoneman", 1))}
G, rot, mir, gap = group("main")
flat = [k for k, v in G.items() if (np.ptp(v, 0) == 0).any()]; print("maps with voxels that do not vary over subjects:", flat or "none", "| voxels tested:", int(icv.sum()))
print(f"day 2 speed without outlier trials: rotation {rot.mean():.3f} ({rot.min():.2f} to {rot.max():.2f}), mirror {mir.mean():.3f} ({mir.min():.2f} to {mir.max():.2f}), absolute difference {gap.mean():.3f}; r(rotation, mirror) = {np.corrcoef(rot, mir)[0, 1]:.2f}")
nbr = song.neighbours(icv); SEEDS = (0, 1000, 2000, 3000, 4000); N_PERM = 5000
jobs = [((k, x), m, nbr, seed_of(c) + add + x, N_PERM) for x in SEEDS for k, (c, add, m) in models("main").items() if x == 0 or not k.endswith("DS")]
jobs += [((k
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate; cp $TMPDIR/build/nb.py $TMPDIR/build/nb_bak.py
cat > $TMPDIR/build/patch.py <<'E'
import os
p=os.environ['TMPDIR']+'/build/nb.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''t = time.time(); T = song.test_all(jobs)''','''jobs += [(("A-", "held out"), song.Model(G["rotations_cv"], rot, o, "freedman-lane", -1), nbr, seed_of("fig10a-rotation-performance-negative-correlation") + 1, 1000),
         (("B- FL", "held out"), song.Model(G["rot_mirror_cv"], mir, np.column_stack([o, gap]), "freedman-lane", -1), nbr, seed_of("fig10b-mirror-performance-negative-correlation") + 2, 1000)]
t = time.time(); T = song.test_all(jobs)''')
r('ax[0].set_ylabel("accuracy minus 50%"); fig.suptitle("Region means, one dot per subject")','ax[0].set_ylabel(YL); fig.suptitle("Region means, one dot per subject (training and test data from the same blocks)")')
r('G["rotations_all"], rot, "rotation speed (dots/s)"','G["rotations_all"], rot, "rotation speed (dots/s)"; YL = "accuracy minus 50%"')
r('res_(mir), "mirror speed, covariate removed"','res_(mir), "mirror speed, covariate removed"; YL = "accuracy, covariate removed"')
r('''result("fig10-no-positive-correlations")
''','''result("fig10-no-positive-correlations")
md(NOTE_HELD_OUT)
code(\'\'\'
fig, ax = plt.subplots(1, 2, figsize=(10, 3.2))
for a, k, n, x, xl in ((ax[0], "A-", "rotations", rot, "rotation speed (dots/s)"), (ax[1], "B- FL", "rot_mirror", mir, "mirror speed (dots/s)")):
    same, held = G[n + "_all"].mean(1), G[n + "_cv"].mean(1); h = T[k, "held out"]
    print(f"{n}: brain mean accuracy minus 50%, same blocks {same.mean():.3f} ({same.min():.3f} to {same.max():.3f}), held-out blocks {held.mean():.3f} ({held.min():.3f} to {held.max():.3f}); r between the two over subjects {np.corrcoef(same, held)[0, 1]:.2f}")
    print(f"   r of the brain mean with speed: same blocks {np.corrcoef(x, same)[0, 1]:.2f}, held-out blocks {np.corrcoef(x, held)[0, 1]:.2f}; voxels with a significant negative slope: same blocks {(T[k, 0]['fwe'] < .05).sum()}, held-out blocks {(h['fwe'] < .05).sum()} (smallest pFWE {h['fwe'].min():.3f}, share of voxels with a negative slope {(h['t'] > 0).mean():.1%})")
    a.scatter(x, same, color="#0072B2", label="same blocks (Figure 10)"); a.scatter(x, held, color="#D55E00", label="held-out blocks (Figure 8)"); a.axhline(0, color="k", ls="--", lw=.8); a.set(xlabel=xl, title={"rotations": "-90 against +90", "rot_mirror": "rotation against mirror"}[n], ylim=(-.1, .55)); a.legend(loc="upper right", ncol=2, fontsize=7)
ax[0].set_ylabel("accuracy minus 50%, brain mean"); plt.tight_layout(); plt.show()
\'\'\', "finding-same-blocks")
''')
s=s.replace('claims = {c["id"]','''NOTE_HELD_OUT = """### Figure 10 uses maps without held-out blocks

This is not a claim. The two correlations of Figure 10 use accuracies for which training and test data come from the same blocks
(Methods, decoding analysis 4; Step3_mvpa07_Commonality01 and 04), while the maps of Figure 8 hold one block of each context out. A context
is a set of blocks, so a signal that belongs to a block and not to its context also raises the first kind of accuracy. The cell compares
the two and runs the regressions of Figure 10 on the held-out maps (1000 permutations)."""
claims = {c["id"]''',1)
open(p,'w').write(s)
E
python $TMPDIR/build/patch.py && grep -n "one half\|Accuracy rises\|The two maps, by region" $TMPDIR/build/nb.py | cut -c1-900; grep -n "^try\|^import\|results" $TMPDIR/build/nb.py | head; cat requirements* entries/fouke-2025/requirements.in | head -20; cat entries/fouke-2025/entry.yaml; date -u
```

```
476:v = G["rot_mirror_cv"].mean(1); ax[1].scatter(gap, v, color="#0072B2"); b = np.polyfit(gap, v, 1); xx = np.array([0, gap.max()]); ax[1].plot(xx, np.polyval(b, xx), color="0.4"); ax[1].scatter([0], [b[1]], color="#D55E00", zorder=3, label="tested constant"); ax[1].axhline(0, color="k", ls="--", lw=.8); ax[1].legend(); ax[1].set(xlabel="|rotation - mirror speed| (dots/s)", ylabel="accuracy minus 50%, brain mean", title="Accuracy rises with the speed difference"); print(f"brain mean accuracy against the speed difference: r = {np.corrcoef(gap, v)[0, 1]:.2f}"); plt.tight_layout(); plt.show()
629:fig, ax = plt.subplots(figsize=(10, 3)); x = np.arange(11); ax.bar(x - .2, [(d & REG["HO"][w]).sum() / REG["HO"][w].sum() for w in W8], .4, color="#0072B2", label="-90 against +90 decoded"); ax.bar(x + .2, [(c & REG["HO"][w]).sum() / REG["HO"][w].sum() for w in W8], .4, color="#D55E00", label="negative correlation"); ax.set_xticks(x, W8); ax.set_ylabel("share of region significant"); ax.legend(); ax.set_title("The two maps, by region"); plt.tight_layout(); plt.show()
700:o = overlap(); fig, ax = plt.subplots(figsize=(8, 3)); x = np.arange(5); ax.bar(x - .2, o.loc["(a) voxels"], .4, color="#0072B2", label="(a) voxels"); ax.bar(x + .2, o.loc["(b) regions"], .4, color="#E69F00", label="(b) regions"); ax.axhline(.5, color="k", ls="--", label="one half"); ax.axhline(ref[icv].mean(), color="#D55E00", ls=":", label="share of the brain in Figure 6 or 7"); ax.set_xticks(x, ["Figure 8", "Figure 9", "Figure 10A", "Figure 10B", "any"]); ax.set(ylabel="share also in Figure 6 or 7", title="Overlap of the context maps with the visual and movement maps"); ax.legend(fontsize=7, ncol=2); plt.tight_layout(); plt.show()
2:import nbformat as nbf, sys, yaml, re
15:try:
16:    from results import RES, HEADER, SUMMARY
23:import time, zlib, warnings
25:import song                                  # sets one thread per process before numpy is imported
26:import numpy as np, pandas as pd
27:import matp
[... 32 more lines not kept]
```

**Agent**

Now the small plot fixes, then the full 5000-permutation run. I'll resolve the lock alongside it, since the two are independent.

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate
python - <<'E'
import os
p=os.environ['TMPDIR']+'/build/nb.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('ax[1].legend(); ax[1].set(xlabel="|rotation - mirror','ax[1].legend(loc="lower right"); ax[1].set(xlabel="|rotation - mirror')
r('ax.set_xticks(x, W8); ax.set_ylabel("share of region significant")','ax.set_xticks(x, W8, rotation=30, ha="right"); ax.set_ylabel("share of region significant")')
r('ax.legend(fontsize=7, ncol=2); plt.tight_layout(); plt.show()','ax.set_ylim(0, 1.3); ax.legend(fontsize=7, ncol=4, loc="upper center"); plt.tight_layout(); plt.show()')
open(p,'w').write(s)
E
cat > entries/song-2023/requirements.in <<'E'
antspyx
matplotlib
nibabel
numba>=0.61
numpy
pandas
requests
scipy
E
cat > entries/song-2023/entry.yaml <<'E'
schema_version: 1
name: song-2023
type: reproduction
title: Context-dependent decoding in visuomotor adaptation, fMRI (Song et al. 2023)
description: Tests the behavioural, activation and decoding findings of Song et al. (2023) on OpenNeuro
  dataset ds004562, fMRI of 22 people who erased dots with a cursor rotated by +90 or -90 degrees or
  mirrored. Starting from the raw images it preprocesses each subject, fits the single-subject models,
  runs the searchlight decoding of direction and task context, and tests the group maps and their
  correlation with performance by permutation.
license: Apache-2.0
notebooks:
- path: reproduce_song_2023.ipynb
  title: Reproducing Song et al. (2023) from OpenNeuro ds004562
  runtime_minutes: 45
helpers:
- song.py
related:
- id: openneuro:ds004562/1.0.4
  relation: uses_data
- id: doi:10.3389/fnhum.2023.1221944
  relation: reproduces
E
python $TMPDIR/build/nb.py entries/song-2023/reproduce_song_2023.ipynb; python $TMPDIR/build/nb.py $TMPDIR/build/full.ipynb --dev; deactivate
date -u
( python tools/entry.py lock entries/song-2023 > $TMPDIR/build/lock.txt 2>&1; echo lock $? >> $TMPDIR/build/lock.txt ) &
. $TMPDIR/dev/v/bin/activate
PYTHONPATH=$PWD/entries/song-2023 jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=dev --ExecutePreprocessor.timeout=-1 --output fullx.ipynb $TMPDIR/build/full.ipynb 2>&1 | tail -5
wait; tail -5 $TMPDIR/build/lock.txt; date -u; git status --short
```

```
117 cells
117 cells
Fri Jan  1 19:03:58 UTC 2027
[NbConvertApp] Converting notebook /tmp/claude-1001/build/full.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2663422 bytes to /tmp/claude-1001/build/fullx.ipynb
wrote song-2023/requirements.lock.txt (Python 3.13, with hashes)
lock 0
Fri Jan  1 19:31:36 UTC 2027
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
?? entries/song-2023/
[... 1 more lines not kept]
```

**Agent**

The full run took 27.6 minutes with no failed cells. Now I'll read the numbers.

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate; cat $TMPDIR/build/show.py; python $TMPDIR/build/show.py $TMPDIR/build/fullx.ipynb > $TMPDIR/build/full.txt; wc $TMPDIR/build/full.txt; head -c 29000 $TMPDIR/build/full.txt; head -30 entries/song-2023/requirements.lock.txt | cut -c1-100; grep -n "^antspyx\|^numba\|^numpy\|^llvm" entries/song-2023/requirements.lock.txt
```

**Agent calls Bash**

```bash
tail -c +29000 $TMPDIR/build/full.txt | head -c 29500
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8fb008ca-8541-4543-8a1e-a9883c6f2e7c/tool-results/b7jcjggb2.txt

Preview (first 2KB):
import nbformat,sys
nb=nbformat.read(sys.argv[1],4);only=sys.argv[2:] 
for c in nb.cells:
  if c.cell_type!='code' or (only and not any(o in t for t in c.metadata.get('tags',[]) for o in only)): continue
  print('\n#####',c.metadata.get('tags') or c.source[:60].replace('\n',' '))
  for o in c.outputs:
    if o.output_type=='stream': print(o.text[:5000])
    elif o.output_type=='error': print('ERR',o.ename,o.evalue[:600],'\n'.join(o.traceback)[-900:])
  632  5673 46139 /tmp/claude-1001/build/full.txt

##### import time, zlib, warnings T0 = time.time() import song    
192 files, 6.48 GB; distinct checksums of the 46 images: 46

identifiers (checksums) of the files read are in `files.id`; for example SHA256E-s264118364--1640729a9201ff64fdb103d95f9ea1107a9a096332beea34d1b2ab5d7f944204.nii.gz


[... 20 more lines not kept]
```

```
t       p  within 2.739 +- 0.27
a pFWE < 0.05 a smoothed    2577.0  2.8887  0.0045                  True
              b unsmoothed  2577.0  2.9276  0.0042                  True
b FDR < 0.05  a smoothed    2496.0  2.8641  0.0048                  True
              b unsmoothed  2496.0  2.9059  0.0044                  True
outcome: reproduced
by seed: {0: ('reproduced', [2.89, 2.93, 2.86, 2.91]), 1000: ('reproduced', [2.89, 2.93, 2.85, 2.88]), 2000: ('reproduced', [2.89, 2.93, 2.89, 2.94]), 3000: ('reproduced', [2.89, 2.93, 2.89, 2.94]), 4000: ('reproduced', [2.89, 2.93, 2.86, 2.89])}
without the covariate t = 4.98; accuracy minus 50% 0.054 (-0.016 to 0.161)


##### ['claim:roi-cerebellum-rotation-vs-mirror-erasing']
                         voxels       t       p  within 3.978 +- 0.40
FDR < 0.05 a smoothed       7.0  2.0796  0.0253                 False
           b unsmoothed     7.0  1.2531  0.1123                 False
outcome: partially_reproduced
by seed: {0: ('partially_reproduced', [2.08, 1.25]), 1000: ('partially_reproduced', [2.0, 1.32]), 2000: ('partially_reproduced', [1.86, 1.9]), 3000: ('partially_reproduced', [2.14, 1.83]), 4000: ('partially_reproduced', [2.11, 1.84])}
for reference, the whole cerebellum: t, p = [1.0956 0.1431]


##### ['claim:fig10a-rotation-performance-negative-correlation']
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58500 $TMPDIR/build/full.txt | head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 19500 $TMPDIR/build/full.txt | tail -c +1700
```

```
41              8      0.959         0.089           0.754              59            1  0.224        -1.0  137.936
4           1360        38604             16      1.382         0.106           0.698              24            0  0.268         0.0  132.024
5           1360        38191              0      0.693         0.128           0.810               8            0  0.200         0.0  125.271
6           1360        35635             72      3.846         0.180           0.789              52            1  0.216         0.0  127.329
7           1360        36700             11      1.071         0.102           0.759              44            0  0.215         0.0  130.940
8           1360        33775             41      1.469         0.202           0.785               2            0  0.193         0.0  126.008
9           1360        40563              6      1.323         0.106           0.771              15            0  0.252         0.0  139.367
10          1360        36274             52      4.970         0.194           0.745              16            0  0.190         0.0  134.809
11          1360        41759             74      2.137         0.155           0.733              34            0  0.193         1.0  134.927
12          1360        34825            145     17.365         0.243           0.782              54            1  0.284         2.0  134.003
13          1360        41030              2      0.976         0.123           0.774               1            0  0.165         0.0  132.754
14          1360        32545            205     12.861         0.246           0.789             114            3  0.282         1.0  130.710
15          1360        32046             83      3.857         0.170           0.785             110            9  0.266         0.0  125.109
17          1360        39167             63      2.808         0.098           0.770              28            0  0.301         0.0  138.146
18          1360        3
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29100 $TMPDIR/build/full.txt | tail -c +19500; cd $TMPDIR/build;. ../dev/v/bin/activate;python sheets.py fullx.ipynb fs
```

```
11.570000                   11.42  22705
OP                      224                 2123            7.100000                   11.81   5139

erasing at mirror
            voxels, erasing  voxels, preparation  largest t, erasing  largest t, preparation   size
DLPFC                   770                  290           29.080000                    5.99   5667
BG                     2248                  400           17.160000                    5.98   3299
cerebellum             8484                 2452           16.700001                   11.42  22705
OP                      433                 2123            8.370000                   11.81   5139

                     mirror rotation+90 rotation-90
AAL a voxels     reproduced  reproduced  reproduced
    b largest t  reproduced  reproduced  reproduced
HO  a voxels     reproduced  reproduced  reproduced
    b largest t  reproduced  reproduced  reproduced
found at all in preparation (reading i): {'DLPFC': True, 'BG': True, 'cerebellum': True}


##### ['group-tests']
maps with voxels that do not vary over subjects: none | voxels tested: 235765
[... 105 more lines not kept]
```

**Agent**

Every claim now has a 5000-permutation result. Before fixing outcomes where the readings disagree, I'm re-reading the exact rules on readings, assumptions and the record.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md; awk '/^## Author/{f=1} /^## (Reader|Verif|Recon)/{if(f&&!/Author/)exit} f' docs/protocol.md | head -c 29000
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,135p claims/song-2023.yaml
```

```
# Claims for Song et al. (2023), Frontiers in Human Neuroscience,
# doi:10.3389/fnhum.2023.1221944, whose data are in OpenNeuro ds004562.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at.
#
# TEXT READ: the version of record as served by PubMed Central (PMC10562562, JATS flattened to text),
# main text with Methods and figure legends. The article cites no supplement. The figures themselves
# were not available (no PDF), so nothing here is read off an image. The extracted text has lost the
# displayed equations (the erasing-speed formula and the three transformation matrices); the speed is
# defined in words in Methods, Task performance, and computed in the code.
#
# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
# 81be0e3ae13344b284fac5c7fc0de5e78a1069d5 (MATLAB, SPM12, CONN, The Decoding Toolbox). It holds the
# stimulus script, the behavioural analysis and its tests, the preprocessing, both first-level models,
# every decoding design and the group-level SPM models. It does NOT hold the TFCE step, the FDR step,
# any ROI extraction or ROI test, or any atlas or region labelling. It also holds the participants'
# behavioural result files (.mat); these were not opened.
#
# DATA THE PAPER USED: 23 right-handed adults scanned, one excluded for an incomplete scan, 22
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('claims/song-2023.yaml').read().split('\n- id: ')
for b in t[1:]:
    i=b.split('\n')[0]; c=b.split('criterion:')[1]; print('##',i); print(re.sub(r'\s+',' ',c)[:1700])
E
cat entries/fouke-2025/README.md; sed -n 1,90p attempts/fouke-2025-01.yaml
```

```
## fig4a-speed-by-context
 >- Speed as in S, averaged over the 22 participants (Figure 4A legend, subject-averaged). The sentence does not say which day the numbers belong to. Readings (a) day 2, (b) day 1, (c) the mean of both days. Reproduced when both values are within tolerance under one reading, partially reproduced when no reading puts both within tolerance but at least one puts one of them there.
## fig4a-day2-improvement
 >- Speed as in S, subject-averaged per context and day (Figure 4A). The paper reports no test of the difference, so its direction is judged. Open is whether the improvement is meant (a) for each of the three contexts or (b) for the mean over the contexts. Reproduced when the day 2 mean exceeds the day 1 mean. The size of the difference and a paired Wilcoxon signed-rank test, the test the paper uses for its other comparisons of speed, are shown and not judged.
## fig4a-rotations-comparable
 >- Two-sided paired Wilcoxon signed-rank test on the participants' mean speeds (S), per day, as in Step1_Behavior_analysis.m (signrank). Reproduced when neither day gives p < 0.05 and the day 2 p is larger than the day 1 p; partially reproduced when neither is significant but the order is reversed; not reproduced when either is significant. The paper states no alpha for these tests; 0.05 is its level everywhere else. The median differences are reported.
## fig4a-mirror-faster
 >- The same test and values as fig4a-rotations-comparable, for the four comparisons. Reproduced when all four give p < 0.05 with the mirror context faster, partially reproduced when two or three do (cut-off set here). The p-values are shown beside the paper's.
## fig4a-performance-above-zero
 >- Subject-averaged speed (S) per context and day with its 95% confidence interval (Figure 4A legend), computed in the code as 1.96 times the SD over participants divided by the square root of 22. Reproduced when the lower bound is above zero for all three contexts on both days.
## fig4b-trajec
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper; f=$(ls paper/* | head -1); grep -rhoi ".\{350\}\(overlapp\?\|overlap\).\{300\}" paper | head -12; echo; echo =====; grep -rhoi ".\{300\}even with the weak control.\{500\}" paper | head -2; grep -n "context-regions-overlap" -A22 claims/song-2023.yaml | head -30; grep -n "local maxima, reading" $TMPDIR/build/nb.py | cut -c1-600; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/fs3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/fs4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/fs5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/fs6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n "sig2\|cerebellum outlined" $TMPDIR/build/nb.py | cut -c1-900; grep -n 'claim("fig9-prep' -A9 $TMPDIR/build/nb.py | cut -c1-1200; grep -n "HEADER\|SUMMARY\|def result\|def claim\|RES" $TMPDIR/build/nb.py | head -30; sed -n 1,60p $TMPDIR/build/nb.py | cut -c1-500; tail -20 $TMPDIR/build/nb.py
```

```
198:def show_map(t, sig, title, wanted=None, values=None, ylabel=None, sig2=None, label2=None):
205:        if sig2 is not None: a.contourf(sig2[:, :, q].T, [.5, 1.5], colors=["#56B4E9"], alpha=.6)
484:show_map(t, sig, "Rotation against mirror in preparation, TFCE pFWE < 0.05", ["OP", "LOC", "cerebellum", "M1", "DLPFC"], G["prep_rot_mirror"], "accuracy minus 50%", sig2=sigmap("prep_rot_mirror", how="q"), label2="FDR < 0.05")
497:fig.suptitle("Preparation: FDR < 0.05 (blue), pFWE < 0.05 (orange), cerebellum outlined"); plt.show()
479:claim("fig9-preparation-rotation-vs-mirror-op")
480-code('''
481-sig, t = sigmap("prep_rot_mirror"), tmap("prep_rot_mirror"); op = lambda s: {w: int((s & REG["HO"][w]).sum()) for w in ("OP", "LOC", "cerebellum")}
482-print(f"{int(sig.sum())} voxels at pFWE < 0.05, by region {op(sig)}, local maxima in OP {int((peaks(t, sig) & REG['HO']['OP']).sum())}; largest t {t.max():.2f} at {(np.argwhere(t == t.max())[0] * 2 + [-78, -112, -70]).tolist()} mm")
483-print("OP voxels by seed:", [op(sigmap("prep_rot_mirror", x))["OP"] for x in SEEDS], "| code's outlier rule:", op(sigmap("prep_rot_mirror", "code")), "| pFWE < 0.01:", op(sigmap("prep_rot_mirror", level=.01)))
484-show_map(t, sig, "Rotation against mirror in preparation, TFCE pFWE < 0.05", ["OP", "LOC", "cerebellum", "M1", "DLPFC"], G["prep_rot_mirror"], "accuracy minus 50%", sig2=sigmap("prep_rot_mirror", how="q"), label2="FDR < 0.05")
485-''', "claim:fig9-preparation-rotation-vs-mirror-op")
486-result("fig9-preparation-rotation-vs-mirror-op")
487:claim("fig9-preparation-cerebellum-fdr", "The permutations are those of the previous claim, whose group map this is.")
488-code('''
489-cb = {"HO": REG["HO"]["cerebellum"], "AAL": REG["AAL"]["cerebellum"]}
490-for x in (*SEEDS, "code"):
491-    q, f = sigmap("prep_rot_mirror", x, "q"), sigmap("prep_rot_mirror", x); print(f"seed {x}: FDR < 0.05 in {int(q.sum())} voxels, cerebellum {int((q & cb['HO']).sum())} (AAL {int((q & cb['AAL']).sum())}); cereb
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('claims/song-2023.yaml').read().split('\n- id: ')
for b in t[1:]:
    i=b.split('\n')[0]; c=b.split('source:')[0].split('statement:')[1]; print('##',i,re.sub(r'\s+',' ',c))
E
awk '/^### 6. Hand over/{f=1} /^## Repeat/{f=0} f' docs/protocol.md; sed -n '/fixed_in`, the first/,/### 6/p' docs/protocol.md | head -60; cat .gitignore | head -20; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(s['required'],json.dumps(s['properties']['provenance'])[:1800])"; cat papers/datasets/song-2023.yaml
```

```
## fig4a-speed-by-context  >- The average erasing speed was 1.7 dots per second in the rotation contexts and 2.4 dots per second in the mirror-reversal context. 
## fig4a-day2-improvement  >- Task performance (erasing speed) was slightly higher on the second day than on the first. 
## fig4a-rotations-comparable  >- Performance in the -90 and +90 rotation contexts did not differ significantly on either day, and was more alike on day 2 than on day 1. 
## fig4a-mirror-faster  >- Performance was significantly higher in the mirror-reversal context than in either rotation context on both days. 
## fig4a-performance-above-zero  >- Erasing speed exceeded zero in all three contexts, which the paper takes to show that participants moved the cursor effectively in the designated direction. 
## fig4b-trajectories-follow-direction  >- In all contexts the cursor trajectories generally followed the direction required for erasing. 
## fig5a-erasing-activation  >- During erasing, BOLD activation increased significantly in all three contexts in the lateral occipital cortex, primary sensory and motor areas, premotor area, SMA, posterior parietal area, basal ganglia, cerebellum and DLPFC. 
## fig5a-contexts-alike  >- The regions activated during erasing did not differ notably between the three contexts. 
## fig5b-preparation-activation  >- During the preparation period activation largely coincided with that during erasing, covering LOC, S1, M1, premotor area, SMA, posterior parietal area, anterior cingulate cortex and occipital pole. 
## fig5b-preparation-versus-erasing  >- Compared with erasing, significant activation during preparation was substantially reduced or absent in the DLPFC, basal ganglia and cerebellum, and was greater in the occipital pole. 
## fig6-visual-direction-occipital  >- Visual direction, independent of movement direction and context, was decoded from the occipital area (occipital pole and lateral occipital cortex). 
## fig7-movement-direction-regions  >- Movement
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/dev/v/bin/activate
cat > $TMPDIR/build/patch2.py <<'E'
import os
p=os.environ['TMPDIR']+'/build/nb.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('"accuracy minus 50%", sig2=sigmap("prep_rot_mirror", how="q"), label2="FDR < 0.05")','"accuracy minus 50%")')
r('ax = plt.subplots(1, 6, figsize=(13, 2.6)); f = sigmap("prep_rot_mirror")\nfor a, zz in zip(ax, (-50, -42, -34, -26, -18, -10)):','''ax = plt.subplots(1, 6, figsize=(13, 2.6)); f = sigmap("prep_rot_mirror")
held = (q & cb["HO"]).sum((0, 1)); print("cerebellar voxels at FDR < 0.05 by slice:", {int(2 * i - 70): int(held[i]) for i in np.flatnonzero(held)})
for a, zz in zip(ax, (-50, -34, -26, -22, -18, -14)):''')
r('for p in pk) for w in ("SPL", "precuneus")})','for p in pk) for w in ("SPL", "precuneus")}, "AAL:", {w: tuple(int((p & REG["AAL"][w]).sum()) for p in pk) for w in ("SPL", "precuneus")})')
# a test of the results module's numbers is done by eye against the executed copy
open(p,'w').write(s)
E
python $TMPDIR/build/patch2.py
grep -n "raw\[\|T\[\"prep_rot_mirror\", 0\]" $TMPDIR/build/nb.py | head -5 | cut -c1-160
cat > $TMPDIR/build/aal.py <<'E'
E
grep -n "DIFFERS" -A4 entries/song-2023/song.py | cut -c1-200
grep -o "sagittal\|3 × 3 × 3[^.]*\.\|slice[^.]*\." paper/*.txt | head; grep -oi "[^.]*\(atlas\|TFCE\|threshold-free\)[^.]*\." paper/*.txt | head; grep -n "^def process\b" -A60 entries/song-2023/song.py | head -90
```

Result: not kept, because it reads the paper's text.

**Agent**

Now I'm writing the conclusions. Outcomes, notes and deviations live in one source that generates both the notebook text and the attempt record, so the two can't drift apart.

**Agent calls Bash**

```bash
cat > $TMPDIR/build/results.py <<'E'
PRE = "The images are preprocessed in Python after the steps of SPM12 (Methods, MR imaging and pre-processing). ANTs registration replaces unified segmentation, cubic interpolation replaces 7th-degree splines, and no unwarping follows the realignment."
GLM = "The first-level models are fitted with this entry's own least squares and AR(1) estimation in place of SPM12."
SVM = "The searchlight runs on this entry's own implementation of the LIBSVM algorithm in place of The Decoding Toolbox. 15 combinations of block and direction without a valid trial, in 5 subjects, are left out of training and test."
TF = "TFCE uses E 0.5, H 2 and 6 neighbours with exact integration. The paper names no program or parameters; E and H are the values of the reference it cites (Smith and Nichols 2009), a standard choice."
REG = "Assumed that a region is found when it holds at least one significant voxel, with regions from the atlas of CONN (readings a and i). The paper names no atlas and no rule. Its figures label coloured areas, it uses CONN, and its region names match that atlas."
COV = "The paper does not say how permutation treats the covariate. Freedman-Lane is the main reading and Draper-Stoneman the other, which is run under the claim's seed only."
IM = [PRE, GLM]; DEC = [PRE, GLM, SVM, TF]
QREG = " Open for the authors is which atlas was used and when a region was called significant."
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
# claim: (short title, outcome, notes, deviations, assumed, measured)
O = {
"fig4a-speed-by-context": ("Erasing speed 1.7 dots/s in rotation and 2.4 in mirror contexts", R,
 "On day 2 the mean speed is 1.721 dots/s in the rotation contexts and 2.439 in the mirror context (paper 1.7 and 2.4). Day 1 (1.589 and 2.294) and the mean of both days (1.655 and 2.367) are within tolerance too, so the outcome does not depend on which day the sentence means.",
 [], False, [1.721, 2.439]),
"fig4a-day2-improvement": ("Slightly faster on day 2 than on day 1", R,
 "The mean speed rises in every context, by 0.017 (+90), 0.246 (-90) and 0.146 (mirror) dots/s, and by 0.136 dots/s (7.5%) over the contexts. Both readings agree. The paper reports no test, and none of the differences is significant (Wilcoxon p = 0.783, 0.123, 0.211, and 0.095 for the mean).",
 [], False, None),
"fig4a-rotations-comparable": ("The two rotation contexts do not differ in speed", R,
 "Day 1 p = 0.1886 and day 2 p = 0.9870, the paper's values to four digits. These use the normal approximation of the signed-rank test; the exact p are 0.1982 and 1.0000. The median differences (-90 minus +90) are -0.232 and +0.090 dots/s.",
 [], False, "pair"),
"fig4a-mirror-faster": ("Mirror is faster than either rotation on both days", R,
 "All four comparisons are significant with the mirror context faster, and the p-values are the paper's to four digits. Against -90 they are 0.0002 (day 1) and 0.0017 (day 2), against +90 they are 0.0010 and 0.0012. The median differences are 0.623 to 0.852 dots/s, and 16 to 20 of the 22 participants are faster in the mirror context.",
 [], False, "quad"),
"fig4a-performance-above-zero": ("Speed above zero in every context", R,
 "The lowest lower bound of the six 95% confidence intervals is 1.213 dots/s (-90, day 1). The slowest participant reaches 0.379 dots/s in that context.",
 [], False, None),
"fig4b-trajectories-follow-direction": ("Cursor trajectories follow the required direction", R,
 "On day 2 between 79.8% and 97.3% of the valid trials of each context and direction end nearest the required direction (chance 25%). On day 1 the range is 77.0% to 98.3%. The lowest share of any one participant in a context on day 2 is 48.8%. 701 of 5610 trials per day are left out as outliers.",
 [], False, None),
"fig5a-erasing-activation": ("Nine regions active during erasing", R,
 "All nine regions hold significant voxels in all three contexts (62453 voxels at +90, 62145 at -90 and 72984 in mirror). The smallest count is 562 voxels, in DLPFC at +90. When a region must hold a local maximum, DLPFC has none at +90 in the CONN atlas, which would make the outcome partially reproduced. With AAL all regions are found under both rules. The mean over the whole DLPFC is near zero, so its activation is confined to a part of it." + QREG,
 IM + [REG], True, None),
"fig5a-contexts-alike": ("Same regions active in the three contexts", R,
 "None of the nine regions is present in one context and absent in another. The Dice overlap of the maps is 0.920, 0.906 and 0.896. When a region must hold a local maximum, the contexts differ in DLPFC, which would make the outcome partially reproduced." + QREG,
 IM + [REG], True, None),
"fig5b-preparation-activation": ("Preparation activates eight regions, largely those of erasing", R,
 "All eight regions hold significant voxels (the fewest, 353, in the anterior cingulate), and 67.7% of the 36674 preparation voxels are also active during erasing at +90. By region the share is 100%. The context-switch modulator of the code changes nothing (67.6%). With AAL and the rule that a region must hold a local maximum the anterior cingulate is not found, which would make the outcome partially reproduced." + QREG,
 IM + [REG], True, None),
"fig5b-preparation-versus-erasing": ("Less DLPFC, basal ganglia and cerebellum, more occipital pole, in preparation", R,
 "Against erasing at +90, significant voxels fall from 562 to 290 in DLPFC, from 2056 to 400 in the basal ganglia and from 7373 to 2452 in the cerebellum, and rise from 305 to 2123 in the occipital pole. The largest t moves the same way in each, as do both measures for all three contexts and both atlases. The stronger sentence of the Discussion, that these regions were not activated in preparation, does not hold here, as all three hold significant voxels.",
 IM + ["The paper does not say what reduced and more are measured by. The number of voxels and the largest t are both run and agree."], False, None),
"fig6-visual-direction-occipital": ("Visual direction decoded from the occipital area", R,
 "17637 voxels are significant, 69.2% of them in the occipital lobe, with 4349 in the occipital pole and 2318 in the lateral occipital cortex. The largest t is 12.58. Over the five seeds 17461 to 17723 voxels are significant and the outcome is the same. The outlier rule of the code gives the same outcome.",
 DEC, False, None),
"fig7-movement-direction-regions": ("Movement direction decoded from nine regions", R,
 "37593 voxels are significant (largest t 7.83), and all nine regions hold some. The supramarginal gyrus holds only 18. Over the five seeds 34239 to 39654 voxels are significant and the outcome is the same. At pFWE < 0.01 only M1, premotor area, basal ganglia, temporal area and thalamus remain. When a region must hold a local maximum the outcome is partially reproduced with either atlas." + QREG,
 DEC + [REG], True, None),
"fig8-rotation-contexts-decoded": ("The two rotation contexts are told apart in eleven regions", R,
 "54147 voxels are significant (largest t 7.18), and all eleven regions hold some, the fewest (109) in the hippocampus. Over the five seeds 54147 to 56296 voxels are significant and the outcome is the same. At pFWE < 0.01 only precuneus, SPL, SMG and M1 remain. When a region must hold a local maximum the outcome is partially reproduced with either atlas." + QREG,
 DEC + [REG], True, None),
"rotation-vs-mirror-no-whole-brain-result": ("No whole-brain result for rotation against mirror in erasing", R,
 "No voxel is significant, but the result is close to the threshold. The smallest pFWE is 0.0752 (largest t 4.87), and 0.0638 to 0.0752 over the five seeds. The outlier rule of the code gives 0.0569 and 26 neighbours give 0.0729. Without the covariate 78.5% of the voxels are significant, so the absence rests on the model with the performance difference.",
 DEC, False, None),
"fig9-preparation-rotation-vs-mirror-op": ("Preparation tells rotation from mirror in the occipital pole", R,
 "3551 voxels are significant, 2577 of them in the occipital pole, where the map peaks (t = 10.01). The occipital pole holds 2577 to 2601 significant voxels over the five seeds.",
 DEC, False, None),
"fig9-preparation-cerebellum-fdr": ("With FDR the cerebellum also tells them apart in preparation", R,
 "7 cerebellar voxels have FDR < 0.05, and 1 to 54 over the five seeds, so the criterion is met every time but by few voxels. They belong to the one cluster of 3421 voxels that peaks in the occipital pole, and are not a cerebellar cluster of their own. One cerebellar voxel also has pFWE < 0.05, which the paper does not report. With AAL 24 voxels are in the cerebellum. The variant with the outlier rule of the code has no FDR voxel at all, as its 1000 permutations do not resolve p-values small enough.",
 DEC + ["FDR is Benjamini-Hochberg over the voxelwise permutation p of the TFCE statistic, the standard choice named in the criterion. The paper does not say how it was computed."], False, None),
"preparation-rotations-not-decoded": ("Preparation does not tell the two rotations apart", R,
 "No voxel is significant. The largest t is 2.94 and the smallest pFWE 0.742 (0.741 to 0.749 over the five seeds). The mean accuracy over the brain is 0.6 points below chance.",
 DEC, False, None),
"roi-op-rotation-vs-mirror-erasing": ("Occipital pole region tells rotation from mirror in erasing", R,
 "In the occipital pole region of the preparation map the constant has t = 2.889 and one-sided p = 0.0045 (paper t = 2.739). The four readings of region and value give t = 2.86 to 2.93, all within tolerance, and over the five seeds t is 2.85 to 2.94.",
 DEC + ["The paper does not say how the region and its value were formed. Both thresholds and both values named in the criterion are run and agree."], False, "roiop"),
"roi-cerebellum-rotation-vs-mirror-erasing": ("Cerebellar region tells rotation from mirror in erasing", P,
 "The cerebellar region has only 7 voxels. With the smoothed map the constant is positive and significant, t = 2.080 and one-sided p = 0.0253, but outside the tolerance around the paper's t of 3.978. With the unsmoothed map it is not significant (t = 1.253, p = 0.112), which alone would be not reproduced. Over the five seeds t is 1.86 to 2.14 (smoothed) and 1.25 to 1.90 (unsmoothed), and the outcome is the same. Open for the authors is how the region was drawn, its size, and which map its value came from.",
 DEC + ["Assumed that the value of the region is the mean of the normalized and smoothed map (reading a), as that is the map of every group analysis in the paper. The paper does not say.", "FDR is Benjamini-Hochberg over the voxelwise permutation p of the TFCE statistic, a standard choice."], True, "roicb"),
"fig10a-rotation-performance-negative-correlation": ("Faster rotation goes with lower -90 against +90 accuracy, nine regions", R,
 "86450 voxels have a significant negative slope (largest t 6.16, smallest pFWE 0.0048), and all nine regions are found under every reading of atlas, rule and premotor area. Over the five seeds 78472 to 86450 voxels are significant. These accuracies come from training and test data of the same blocks, as the paper describes, and average 27.1 points above chance over the brain. With held-out blocks, as in Figure 8, they average 2.6 points and no voxel has a significant slope (smallest pFWE 0.231, 1000 permutations).",
 DEC, False, None),
"fig10b-mirror-performance-negative-correlation": ("Faster mirror goes with lower rotation against mirror accuracy, thirteen regions", R,
 "188037 voxels, 79.8% of those tested, have a significant negative slope (largest t 9.61), and all thirteen regions hold some. Draper-Stoneman gives 190026 voxels and the same outcome. Over the five seeds 186399 to 190839 voxels are significant. When a region must hold a local maximum of the CONN atlas, SMA, basal ganglia and hippocampus have none, which would make the outcome partially reproduced. The accuracies come from training and test data of the same blocks. With held-out blocks 1191 voxels are significant (smallest pFWE 0.020, 1000 permutations)." + QREG,
 DEC + [COV, REG], True, None),
"fig10-no-positive-correlations": ("No positive correlation in either analysis", R,
 "No voxel has a significant positive slope. For -90 against +90 the largest positive t is 1.74 (pFWE 0.988), for rotation against mirror 1.54 (pFWE 0.993, and 0.995 with Draper-Stoneman). Over the five seeds the smallest pFWE is 0.987 to 0.997.",
 DEC + [COV], False, None),
"rotation-structure-regions": ("SFG, IFG, TP and MTG correlate for the rotations only", N,
 "All four regions hold voxels of the first map, but each also holds 2639 to 5124 voxels with FDR < 0.05 in the second, so none lacks significance there. Compared voxel by voxel, each region holds 18 to 68 voxels significant in the first map and not in the second, which would be reproduced, yet only 1.3% of the 86450 voxels of the first map are absent from the second. Both results are the same under five seeds, both atlases and both covariate readings. Open for the authors is whether areas were compared as regions or as voxels, and how many voxels of each met the two conditions.",
 DEC + [COV, "Assumed that areas are compared as whole regions (reading b). The Discussion (paragraph 4 on structural learning with limited shared structure) speaks of areas that lacked significance in the second map and names whole regions. A few voxels beside a large significant part do not make a region lack significance.", "FDR is Benjamini-Hochberg over the voxelwise permutation p of the TFCE statistic, a standard choice."], True, None),
"ppa-distinguishes-angle-without-correlation": ("SPL and precuneus tell the rotations apart but do not correlate", N,
 "Both regions tell the two rotations apart (2322 and 1526 voxels), but both also hold voxels with a significant negative correlation, 869 in SPL and 73 in the precuneus. Over the five seeds these are 790 to 869 and 33 to 73. AAL gives 307 and 167. The precuneus comes close to the paper's pattern, with 1.3% of its voxels correlated.",
 DEC, False, None),
"rotation-decoding-regions-mostly-correlated": ("Most regions that tell the rotations apart also correlate", R,
 "All 11 regions found in the decoding map are also found in the correlation map, with both atlases and under five seeds. By voxel the share is 39.9% (36.7% to 39.9% over the seeds), below one half and close to the 36.7% of the whole brain that the correlation map covers, which would be not reproduced. Open for the authors is how most was judged.",
 DEC + ["Assumed that the share is counted in regions (reading a), which the criterion calls best supported, as the sentence counts areas."], True, None),
"four-direction-decoding-not-correlated-rotation": ("Four-direction accuracy does not rise with rotation speed", R,
 "The map of Figure 10A is one cluster of 86450 voxels here. Its four-direction accuracy has no positive slope on speed, with one-sided p of 0.683 at -90 and 0.572 at +90 (two-sided 0.634 and 0.857). The smallest one-sided p over contexts and both region values is 0.569, and 0.272 to 0.569 over the five seeds, two of which give two clusters. The mean four-direction accuracy over the brain is only 3.0 and 3.4 points above the chance level of 25%.",
 DEC + ["The paper does not say how the value of a region was formed. The smoothed and the unsmoothed map are both run and agree."], False, None),
"bold-not-correlated-rotation": ("BOLD does not fall with rotation speed", R,
 "In the one cluster of Figure 10A the erasing contrast has no significant negative slope on rotation speed, with one-sided p of 0.757 at -90 and 0.264 at +90 (two-sided 0.487 and 0.527). Every cluster and the clusters with frontal voxels are the same one here. The smallest one-sided p over the five seeds is 0.172 to 0.268. The paper's bound of p > 0.5 at +90 holds for the two-sided p.",
 DEC + ["The sentence says at the frontal area and gives the clusters of Figure 10A as the mask. Every cluster and the clusters with frontal voxels are both run and agree."], False, None),
"mirror-alternative-explanations-absent": ("Neither four-direction accuracy nor BOLD explains the mirror correlation", R,
 "Within the 188037 voxels of Figure 10B no cluster is significant. The smallest cluster pFWE is 1.000 for a positive slope of the four-direction accuracy and 0.804 for a negative slope of BOLD. The other directions give 0.719 and 0.344. The regression of the code, on rotation speed, gives 0.996. The outcome is the same under five seeds and both covariate readings.",
 DEC + [COV, "For BOLD the mask is limited to the 164414 voxels that also lie in the group mask of the univariate images."], False, None),
"context-regions-overlap-visual-movement": ("Context regions largely overlap the visual and movement regions", N,
 "25.2% of the voxels of Figures 8 to 10 also lie in Figure 6 or 7 (23.7% to 26.0% over the five seeds), close to the 23.4% of the brain that Figures 6 and 7 cover and that an unrelated map would give. Per figure the share is 20.1% (8), 100% (9), 26.5% (10A) and 25.0% (10B). Counted in regions the share is 100%, which would be reproduced, but all 19 regions hold a voxel of Figure 6 or 7, so that count could not have come out lower. Open for the authors is how the overlap was judged.",
 DEC + ["Assumed that overlap means shared voxels (reading a). The Discussion (paragraph 1 on the interplay of representations) speaks of the regions highlighted in the figures overlapping with the areas depicted in others, which is a statement about the coloured areas, and overlap of maps is measured in voxels in standard practice."], True, None),
"movement-regions-match-activated-regions": ("Movement direction is decoded in the activated regions", R,
 "All six regions are found both in the movement map and in the erasing map at +90, under both atlases and five seeds. When a region must hold a local maximum of the CONN atlas the outcome is partially reproduced. Region by region the match is loose, as outside the occipital lobe 25.7% of the movement voxels are active during erasing against 34.8% of all voxels." + QREG,
 DEC + [REG], True, None),
}
WORD = {R: "Reproduced", P: "Partially reproduced", N: "Not reproduced"}
RES = {k: f"**Result: {WORD[v[1]]}{', resting on an assumption' if v[4] else ''}.** {v[2]}" + (" " + " ".join(d for d in v[3] if d.startswith("Assumed")) if v[4] else "") for k, v in O.items()}
TABLE = "| Claim | Outcome |\n|---|---|\n" + "\n".join(f"| {v[0]} | {WORD[v[1]]}{' (assumption)' if v[4] else ''} |" for v in O.values())
SENT = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
HEADER = f"""
# Reproducing Song et al. (2023) from OpenNeuro ds004562

**Paper.** Song et al. (2023), Neural representations for multi-context visuomotor adaptation and the impact of common representation
on multi-task performance, Frontiers in Human Neuroscience, doi:10.3389/fnhum.2023.1221944.

**Dataset.** OPENNEURO:ds004562, snapshot 1.0.4 (doi:10.18112/openneuro.ds004562.v1.0.4). The paper names no version, so the most
recent published snapshot is used. It holds fMRI of 23 people during visuomotor adaptation, their behaviour on two days and the raw
behavioural files. Everything is streamed.

**Claims.** From `claims/song-2023.yaml`, which was written from the version of record at PubMed Central (PMC10562562), text and legends
without the figure images, and the paper's code at commit 81be0e3. Letters such as S, O or T below refer to the shared methods in
that file.

**Inputs from outside the dataset.** The atlases of CONN, the intracranial mask of SPM12, the Juelich atlas of FSL and the MNI152NLin6Asym template,
pinned in `song.py`.

All {len(O)} claims are tested and none is blocked.

| Claim id | Statement in short | Status |
|---|---|---|
""" + "\n".join(f"| `{k}` | {v[0]} | tested |" for k, v in O.items())
n = {w: sum(v[1] == w for v in O.values()) for w in (R, P, N)}
SUMMARY = f"""
## Summary

{n[R]} claims are reproduced, {n[P]} partially and {n[N]} not. {sum(v[4] for v in O.values())} outcomes rest on an assumption about a method the paper leaves open, and the other
readings are shown in each section. No outcome changes with the seed.

{TABLE}

{SENT}

### Figure 10 and held-out blocks

The two correlations of Figure 10 are reproduced with the paper's method, in which training and test data come from the same blocks. The
accuracies are then about 27 points above chance, against 3 to 4 points with held-out blocks. With held-out blocks the correlation with
rotation speed is not significant anywhere, and the one with mirror speed is significant in 1191 voxels in place of 188037. So most of the
accuracy that correlates with speed may reflect signals of single blocks and not of the context. The held-out maps are also noisier, so the
comparison does not show that the correlation is absent.

### How the analysis differs from the paper's

- {PRE}
- {GLM}
- {SVM}
- {TF}
- The repeat under the outlier rule of the code uses 1000 permutations.
- The atlas, the rule for calling a region found, the FDR computation and the region values are not in the paper or its code. The readings
  named in the claims file are run.

### What was found about the dataset

- The raw behavioural files carry no subject identifier. They match the events tables in name order, 23 of 23 on both days.
- The last block of sub-16 on day 2 lists 17 trials in which the cursor never moved. The paper leaves this participant out.
- Cursor coordinates start at (500, 375) on day 1 and (400, 300) on day 2, which implies two screen sizes where the paper gives one.
- The slices are 3.6 mm apart, where the paper gives 3 mm voxels.
- Six trials last longer than 3.6 s, up to 4.22 s, where the limit is 3.5 s.
"""
E
cd  . $TMPDIR/dev/v/bin/activate; grep -n -A12 "expected:" claims/song-2023.yaml | grep "quantity\|value" ; PYTHONPATH=$TMPDIR/build python $TMPDIR/build/nb.py entries/song-2023/reproduce_song_2023.ipynb; grep -c "TODO" entries/song-2023/reproduce_song_2023.ipynb; grep -n "—\|rather" $TMPDIR/build/*.py entries/song-2023/song.py | head; deactivate; python tools/entry.py check entries/song-2023; date -u
```

```
115-  - quantity: mean erasing speed, rotation contexts
116-    value: 1.7
119-  - quantity: mean erasing speed, mirror-reversal context
120-    value: 2.4
126-    days. Reproduced when both values are within tolerance under one reading, partially reproduced
472-  - quantity: t of the constant regressor, occipital pole ROI
473-    value: 2.7390
478-    Per participant, one accuracy-minus-chance value in the ROI from the erasing decoding of
483-    < 0.05; (2) the ROI value, readings (a) the mean over the ROI of the normalized and 8 mm smoothed
504-  - quantity: t of the constant regressor, cerebellum ROI
505-    value: 3.9781
512-    readings of the ROI value, the outcomes and the condition on an empty ROI are the same.
117 cells
0
0 error(s)
Fri Jan  1 19:34:04 UTC 2027
```

**Agent calls Bash**

```bash
cd  grep -o ".\{120\}\(ds004562\|openneuro\|OpenNeuro\).\{120\}" paper/*.txt | head -5
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build/results.py';s=open(p).read()
a=" The mean over the whole DLPFC is near zero, so its activation is confined to a part of it."
assert s.count(a)==1; open(p,'w').write(s.replace(a,""))
E
cat > entries/song-2023/README.md.head <<'E'
E
rm entries/song-2023/README.md.head
cat > $TMPDIR/build/write.py <<'E'
import sys, os, yaml
sys.path.insert(0, os.environ["TMPDIR"] + "/build")
from results import *
NB = "reproduce_song_2023.ipynb"
open("entries/song-2023/README.md", "w").write(f"""# Song et al. (2023) from OpenNeuro ds004562

Tests the findings of [Song et al. (2023)](https://doi.org/10.3389/fnhum.2023.1221944) on
[OpenNeuro ds004562](https://openneuro.org/datasets/ds004562/versions/1.0.4), snapshot 1.0.4: fMRI of 22 people who
erased dots with a cursor that was rotated by +90 or -90 degrees or mirrored.

{TABLE}

Outcomes marked (assumption) rest on a choice the paper leaves open, mostly which atlas was used and when a region was
called significant. The notebook shows the other readings.

{SENT}

The correlations of Figure 10 use accuracies whose training and test data come from the same blocks. The notebook also
runs them with held-out blocks, where most of the effect is gone (section "Figure 10 uses maps without held-out blocks").

Checks of the data against their description: counts of subjects, blocks, trials and volumes, the direction sequence,
the range of trial durations, the match of the raw files to the events tables, the start positions and range of the cursor,
the slice spacing, images stored twice (none), and the clock shared by events and images. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/song-2023-01.yaml`](../../attempts/song-2023-01.yaml).

- `reproduce_song_2023.ipynb`: the analysis. It takes about 45 minutes on four processors, a third of it
  from the raw images to each subject's maps and the rest for the permutation tests.
- `song.py`: loading, preprocessing, first-level models, searchlight decoding, normalisation, permutation tests with
  TFCE, and the regions. Other notebooks on this dataset can import it.
""")
meas = {"pair": [.1886, .9870], "quad": None, "roiop": 2.889, "roicb": 2.080}
outs = []
for k, (title, oc, notes, dev, assumed, m) in O.items():
    d = {"claim": k, "outcome": oc, "notebook": NB, "output": f"claim:{k}"}
    m = meas[m] if isinstance(m, str) else m
    if m and k not in ("fig4a-rotations-comparable",): d["measured"] = m
    d["notes"] = notes
    if dev: d["deviations"] = dev
    if assumed: d["assumed"] = True
    outs.append(d)
def F(kind, about, text, tag, sev=None):
    d = {"kind": kind, "about": about}
    if sev: d["severity"] = sev
    return {**d, "statement": text, "notebook": NB, "output": tag}
find = [
 F("identifier_missing", "data", "The raw behavioural .mat files carry no subject identifier and no description. They match the events tables when both are taken in name order (23 of 23 files on both days, trial durations identical to 1 ms), so a user can link them but is not told how.", "finding-raw-files-without-subject", "minor"),
 F("other", "data", "The last block of sub-16 on day 2 lists 17 erasing trials with 0 dots, in which the raw file holds only the start position of the cursor. The participant did not do this block, which the paper leaves out with the participant, but the events table does not mark it.", "finding-sub16-last-block", "minor"),
 F("metadata_insufficient", "data", "Cursor coordinates start at (500, 375) in every trial of day 1 and at (400, 300) on day 2. That implies screens of 1000 x 750 and 800 x 600 pixels, where the paper gives 800 x 600 for both days. No file describes the coordinates.", "finding-day1-screen", "minor"),
 F("other", "data", "The image metadata give slices 3 mm thick and 3.6 mm apart, so 41 slices cover 147.6 mm. The paper gives 3 x 3 x 3 mm voxels and a field of view of 126 mm in that direction.", "finding-slice-spacing", "minor"),
 F("other", "data", "Six erasing trials last longer than 3.6 s, up to 4.22 s, where the paper limits a trial to 3.5 s.", "sanity", "minor"),
 F("other", "paper", "The correlations of Figure 10 use accuracies for which the classifier is trained and tested on data of the same blocks (decoding analysis 4). Over the brain these average 27.1 and 27.0 points above chance, against 2.6 and 4.1 points when blocks are held out as in Figure 8. On the held-out maps the correlation with rotation speed is not significant in any voxel (smallest pFWE 0.231), and the one with mirror speed is significant in 1191 voxels in place of 188037 (1000 permutations). Signals of single blocks may therefore carry much of the correlation that the paper attributes to context representation. Do the authors see the correlation with held-out blocks?", "finding-same-blocks"),
 F("code_mismatch", "paper", "The Methods leave out trials in which the cursor moved further than 168 pixels. The code takes the square root of the mean of the squared x and y displacements, which is a limit of about 238 pixels, and looks at trials 1 to 15 only. On day 2 the two rules leave out 701 and 264 of 5610 trials. No outcome depends on it here. Which rule was used for the paper?", "sanity"),
 F("code_mismatch", "paper", "Step2_fmri06 regresses the BOLD contrast of the mirror context on rotation performance, where the text says mirror performance. Neither gives a significant cluster here.", "claim:mirror-alternative-explanations-absent"),
 F("methods_unavailable", "paper", "Which atlas named the regions, and when was a region called significant (any significant voxel, a local maximum, or another rule)? Seven outcomes here assume the atlas of CONN and any significant voxel, and would be partially reproduced under another reading.", "claim:fig7-movement-direction-regions"),
 F("methods_unavailable", "paper", "Which program computed the TFCE, with which E, H and neighbourhood, and how were the covariates treated in the permutations? The whole-brain result for rotation against mirror lies close to the threshold (smallest pFWE 0.0752), so these choices matter for it.", "claim:rotation-vs-mirror-no-whole-brain-result"),
 F("methods_unavailable", "paper", "How was the FDR of the preparation map computed, how large was the cerebellar region, and did the value of a region come from the smoothed or the unsmoothed accuracy map? The region holds 7 voxels here, and the cerebellar test is significant with the smoothed map only.", "claim:roi-cerebellum-rotation-vs-mirror-erasing"),
 F("methods_unavailable", "paper", "For the areas said to correlate for the two rotations and not for rotation against mirror (SFG, IFG, TP, MTG), were whole regions or voxels compared? The outcome is not reproduced by region and reproduced by voxel.", "claim:rotation-structure-regions"),
 F("methods_unavailable", "paper", "How was the overlap of the context regions with the visual and movement regions judged, and how was it judged that most regions that tell the rotations apart also correlate with performance? Both outcomes differ between a count of voxels and a count of regions.", "claim:context-regions-overlap-visual-movement"),
]
rec = {"schema_version": 3, "id": "song-2023-01",
 "datasets": [{"archive": "openneuro", "id": "ds004562", "version": "1.0.4", "doi": "10.18112/openneuro.ds004562.v1.0.4", "relation": "primary"}],
 "paper": "doi:10.3389/fnhum.2023.1221944", "date": "@DATE@", "entry": "song-2023",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"}, "agent": {"harness": "Claude Code", "model": "claude-opus-5-6", "protocol": "pilot-21"},
  "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/53175904028"}},
 "inputs": [
  {"what": "The paper's code, read for the method only (decoding designs, first-level models, outlier rule, screen centres). Nothing of it is run or loaded.", "source": "https://github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation at commit 81be0e3ae13344b284fac5c7fc0de5e78a1069d5"},
  {"what": "The atlas of CONN (Harvard-Oxford regions with the AAL cerebellum), its copy of AAL, and the outlier scan rule of its ART toolbox.", "source": "https://github.com/alfnie/conn at commit 3b8513a9d1b9cfe85c4f82eeddf16e60c4bc57d9"},
  {"what": "The intracranial mask of SPM12, tpm/mask_ICV.nii.", "source": "https://github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8"},
  {"what": "The Juelich atlas of FSL, for lateral area 6.", "source": "https://github.com/fsl/data_atlases at commit b3ad6133f723052d8295c48c68bbc8ab05961874"},
  {"what": "The MNI152NLin6Asym T1 template and brain mask at 2 mm, for the registration. The object versions are printed by the notebook.", "source": "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym"}],
 "outcomes": outs, "findings": find}
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, True)
D.ignore_aliases = lambda *a: True
t = yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True).replace("'@DATE@'", "2027-01-01")
open("attempts/song-2023-01.yaml", "w").write(t)
def walk(x):
    if isinstance(x, dict): [walk(v) for v in x.values()]
    elif isinstance(x, list): [walk(v) for v in x]
    elif isinstance(x, str) and (": " in x or "—" in x or "rather" in x): print("STYLE", x[:120])
walk(rec); print(len(outs), len(find), {w: sum(o["outcome"] == w for o in outs) for w in (R, P, N)}, sum(o.get("assumed", False) for o in outs), sum(REG in o.get("deviations", []) for o in outs))
E
. $TMPDIR/dev/v/bin/activate; PYTHONPATH=$TMPDIR/build python $TMPDIR/build/nb.py entries/song-2023/reproduce_song_2023.ipynb; python $TMPDIR/build/write.py; deactivate; python tools/entry.py check entries/song-2023; ls tools; git status --short attempts entries; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 20,34p attempts/song-2023-01.yaml | cat -A | cut -c1-130; grep -io ".\{0,100\}openneuro.\{0,120\}" paper/*.txt | head; . $TMPDIR/dev/v/bin/activate; python - <<'E'
import yaml,sys,os; sys.path.insert(0,os.environ['TMPDIR']+'/build')
from results import O
c=[x['id'] for x in yaml.safe_load(open('claims/song-2023.yaml'))['claims']]; print(len(c),len(O),c==list(O), set(c)^set(O))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

All 30 claims are covered. The YAML problem was my dumper override stripping the indentation. I'll fix that, then start the official locked run.

**Agent calls Bash**

```bash
cd  sed -i '/def increase_indent/d' $TMPDIR/build/write.py; . $TMPDIR/dev/v/bin/activate; python $TMPDIR/build/write.py; deactivate; python tools/entry.py check entries/song-2023 && date -u && python tools/entry.py all entries/song-2023 2>&1 | tail -15; date -u; ls -la executed/song-2023
```

```
Exit code 2
  File "/tmp/claude-1001/build/write.py", line 74
    D.ignore_aliases = lambda *a: True
    ^
IndentationError: expected an indented block after class definition on line 73
error: attempts/song-2023-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
Fri Jan  1 19:35:09 UTC 2027
ls: cannot access 'executed/song-2023': No such file or directory
```

**Agent calls Bash**

```bash
cd  set -o pipefail; sed -i 's/^class D(yaml.SafeDumper):/class D(yaml.SafeDumper): pass/' $TMPDIR/build/write.py; $TMPDIR/dev/v/bin/python $TMPDIR/build/write.py && python tools/entry.py check entries/song-2023 && date -u && python tools/entry.py all entries/song-2023 2>&1 | tail -15; echo "exit $?"; date -u; ls -la executed/song-2023
```

```
30 13 {'reproduced': 26, 'partially_reproduced': 1, 'not_reproduced': 3} 11 7
0 error(s)
Fri Jan  1 19:35:23 UTC 2027
Installed kernelspec registry-song-2023 in executed/song-2023/.venv/share/jupyter/kernels/registry-song-2023
0 error(s)
pass  reproduce_song_2023.ipynb  (2394 s)
exit 0
Fri Jan  1 20:15:32 UTC 2027
total 2648
drwxr-xr-x 3 runner runner    4096 Jan  1 20:15 .
drwxr-xr-x 3 runner runner    4096 Jan  1 19:35 ..
-rw-r--r-- 1 runner runner     313 Jan  1 20:15 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 19:35 .venv
-rw-r--r-- 1 runner runner 2687140 Jan  1 20:15 reproduce_song_2023.ipynb
-rw-r--r-- 1 runner runner     167 Jan  1 20:15 result.json
```

**Agent**

The clean locked run passed in 39.9 minutes. Next I'm diffing its numbers against the ones my text quotes, and viewing its plots.

**Agent calls Bash**

```bash
cd $TMPDIR/build; . ../dev/v/bin/activate; E=executed/song-2023/reproduce_song_2023.ipynb; python show.py $E > final.txt; diff full.txt final.txt | head -c 24000; python sheets.py $E fx | head -2; python - <<E2
import nbformat;nb=nbformat.read("$E",4)
print(sum(o.output_type=='error' for c in nb.cells for o in c.get('outputs',[])), [c.source[:60] for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.get('name')=='stderr'])
E2
```

```
8a9,10
> 22 subjects in 13.3 min; TemplateFlow versions read: {'T1w.nii.gz': 'wP4Tq34fGSO9geHNnPvjHqyakULe6puk', 'desc-brain_mask.nii.gz': 'EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL'}
> 
25,46c27,48
< 1           1360        32979             24      3.271         0.150           0.780              36            0  0.205         0.0  124.924
< 2           1360        40024              2      0.794         0.107           0.791              26            0  0.285         0.0  134.412
< 3           1360        43541              8      0.959         0.089           0.754              59            1  0.224        -1.0  137.936
< 4           1360        38604             16      1.382         0.106           0.698              24            0  0.268         0.0  132.024
< 5           1360        38191              0      0.693         0.128           0.810               8            0  0.200         0.0  125.271
< 6           1360        35635             72      3.846         0.180           0.789              52            1  0.216         0.0  127.329
< 7           1360        36700             11      1.071         0.102           0.759              44            0  0.215         0.0  130.940
< 8           1360        33775             41      1.469         0.202           0.785               2            0  0.193         0.0  126.008
< 9           1360        40563              6      1.323         0.106           0.771              15            0  0.252         0.0  139.367
< 10          1360        36274             52      4.970         0.194           0.745              16            0  0.190         0.0  134.809
< 11          1360        41759             74      2.137         0.155           0.733              34            0  0.193         1.0  134.927
< 12          1360        34825            145     17.365         0.243           0.782              54            1  0.284         2.0  134.003
< 13          1360        41030              2      0.976         0.12
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "ITK_GLOBAL\|environ\[" entries/song-2023/song.py; for v in $TMPDIR/dev/v executed/song-2023/.venv; do $v/bin/python -c "
import ants,numpy,scipy,importlib.metadata as m;print(m.version('antspyx'),numpy.__version__,scipy.__version__,m.version('nibabel'))"; done
cat > $TMPDIR/build/det.py <<'E'
import sys, numpy as np, hashlib; sys.path.insert(0,"entries/song-2023"); import song, os
f=song.file_table(); s=1
T1=[k for k in f.index if 'sub-01' in k and 'T1w.nii' in k][0]; B=song.func_name(1,"bold.nii.gz")
u=lambda k:(f.url[k] if 'url' in f else f.loc[k].url)
t1,At=song.read_nifti(u(T1)); bold,A=song.read_bold(u(B)); m=bold[...,:5].mean(3).astype(np.float32)
tpl=song.template()
for i in range(2):
    c,q=song.normalise(t1,At,m,A,*tpl); print(sys.argv[1],i,round(float(q),5),hashlib.md5(c.tobytes()).hexdigest()[:8],c[:,40,50,40],flush=True)
E
( $TMPDIR/dev/v/bin/python $TMPDIR/build/det.py dev & executed/song-2023/.venv/bin/python $TMPDIR/build/det.py lockA & executed/song-2023/.venv/bin/python $TMPDIR/build/det.py lockB & wait ); date -u
```

```
Fri Jan  1 20:15:48 UTC 2027
21:           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
0.6.3 2.3.5 1.15.3 5.5.0
0.6.3 2.3.5 1.15.3 5.5.0
lockA 0 0.78357 3a44f138 [32.247684 31.363268 22.542097]
dev 0 0.78133 811a7bda [32.314056 31.440392 22.599453]
lockB 0 0.78426 d3ef54b3 [32.23564  31.428654 22.590214]
lockA 1 0.79223 f9c7031f [32.303005 31.424667 22.610888]
lockB 1 0.77972 cfb256cd [32.241184 31.368681 22.583418]
dev 1 0.78542 53f1e857 [32.236008 31.392376 22.616476]
Fri Jan  1 20:17:28 UTC 2027
```

**Agent calls Bash**

```bash
cd  V=executed/song-2023/.venv; sed -n 14,32p entries/song-2023/song.py; F=$($V/bin/python -c "import ants,inspect;print(inspect.getsourcefile(ants.registration))"); grep -n -i "seed\|environ\|sampling" $F | head -50
cat > $TMPDIR/build/det2.py <<'E'
import sys, numpy as np, hashlib, time; sys.path.insert(0,"entries/song-2023"); import song, os, ants
f=song.file_table(); T1=[k for k in f.index if 'sub-01' in k and 'T1w.nii' in k][0]
t1,At=song.read_nifti(f.url[T1]); tpl,Atp,tm=song.template()
h=lambda a:hashlib.md5(a.numpy().tobytes()).hexdigest()[:8]
head=[ants.resample_image(song._ants(np.clip(t1,0,np.percentile(t1,99.7)),At),(2,2,2),False,0) for _ in 'ab']; print('resample',[h(x) for x in head],flush=True)
n4=[ants.n4_bias_field_correction(x,shrink_factor=4,convergence={"iters":[20,20,10],"tol":1e-4}) for x in head]; print('n4',[h(x) for x in n4],flush=True)
T=song._ants(tpl,Atp)
for kind,kw in (("Rigid",{}),("Affine",{})):
    o=[]
    for _ in 'ab':
        r=ants.registration(T,n4[0],kind,random_seed=1,aff_metric="mattes",**kw); o.append(h(r["warpedmovout"]))
    print(kind,o,flush=True)
o=[]
for _ in 'ab':
    r=ants.registration(T,n4[0],"SyNOnly",initial_transform="identity",reg_iterations=(10,0,0),syn_metric="mattes",random_seed=1); o.append(h(r["warpedmovout"]))
print('SyNOnly',o,flush=True)
E
time $V/bin/python $TMPDIR/build/det2.py
```

```
import multiprocessing as mp
import os
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")

import numpy as np
import pandas as pd
import requests
import nibabel as nib
import numba as nb
from scipy import ndimage, special, stats
from scipy.io import loadmat
from scipy.linalg import toeplitz
33:    aff_sampling=32,
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd  V=executed/song-2023/.venv; D=$(dirname $($V/bin/python -c "import ants;print(ants.__file__)")); cat $D/config.py | head -60; grep -n "random_seed" $D/registration/registration.py $D/*.py | head
python3 - <<'E'
p='entries/song-2023/song.py';s=open(p).read()
assert s.count(', random_seed=1')==3; s=s.replace(', random_seed=1','')
a="""    image by mutual information, all at 2 mm.\"\"\"
    import ants
"""
assert s.count(a)==1
s=s.replace(a,a+"""    # fixed seed of the rigid and affine metrics, a standard choice; registration()'s own random_seed argument is
    # ignored by antspyx 0.6.3, and without this every run starts from the clock
    ants.config.set_ants_deterministic(on=True, seed_value=1)
""")
open(p,'w').write(s)
E
( for t in A B; do $V/bin/python $TMPDIR/build/det.py lock$t & done; $TMPDIR/dev/v/bin/python $TMPDIR/build/det.py dev & wait )
```

```
_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

    if _deterministic:
        import os
[... 24 more lines not kept]
```

**Agent**

Fixed: the registration is now bit-identical across processes and environments. Before the re-run, I'm checking the two plots I changed, using the run that just finished.

**Agent calls Bash**

```bash
cd $TMPDIR/build; . ../dev/v/bin/activate; python -c "
from PIL import Image
i=Image.open('fx3.png');print(i.size);i.crop((0,660,1000,1240)).save('c3.png')"; grep -n "cerebellar voxels at FDR\|local maxima, reading" final.txt
```

```
(1000, 1459)
371:largest t in the cerebellum 4.1 smallest q there 0.03 | cerebellar voxels at FDR < 0.01, 0.05, 0.10: [0, 4, 106]
372:cerebellar voxels at FDR < 0.05 by slice: {-18: 3, -16: 1}
520:local maxima, reading (ii): {'SPL': (3, 1), 'precuneus': (0, 0)} AAL: {'SPL': (3, 1), 'precuneus': (1, 0)}
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/c3.png"
}
```

Result: no output.

**Agent**

The cerebellar voxels are too small to see, so I'm zooming in on the back edge in adjacent slices. Then I'll re-run everything with the deterministic registration.

**Agent calls Bash**

```bash
cd  set -o pipefail; python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build/nb.py';s=open(p).read()
a='zip(ax, (-50, -34, -26, -22, -18, -14)):'; assert s.count(a)==1
i=s.index(a); j=s.index('\n',i); line=s[i:j]; line2=line.replace('(-50, -34, -26, -22, -18, -14)','(-24, -22, -20, -18, -16, -14)').replace('[:, :45,','[15:65, :32,')
assert line2.count('[15:65, :32,')==4; s=s[:i]+line2+s[j:]
s=s.replace('Preparation: FDR < 0.05 (blue), pFWE < 0.05 (orange), cerebellum outlined"','Back of the brain in preparation: FDR < 0.05 only (blue), pFWE < 0.05 (red), cerebellum outlined", y=1.05')
open(p,'w').write(s)
E
PY=$TMPDIR/dev/v/bin/python; $PY $TMPDIR/build/nb.py entries/song-2023/reproduce_song_2023.ipynb && date -u && python tools/entry.py all entries/song-2023 2>&1 | tail -4; echo "exit $?"; date -u; cd $TMPDIR/build; E=$OLDPWD/executed/song-2023/reproduce_song_2023.ipynb; cp $E run1.ipynb; $PY show.py $E > run1.txt; $PY sheets.py $E r1 | head -1; sed -n '/group-tests/,$p' run1.txt | head -c 28000
```

**Agent calls Bash**

```bash
cd $TMPDIR/build; sed -n "/claim:fig5a-erasing/,/group-tests/p" run1.txt; sed -n '/group-tests/,$p' run1.txt | tail -c +28000
```

```
117 cells
Fri Jan  1 20:20:08 UTC 2027
Installed kernelspec registry-song-2023 in executed/song-2023/.venv/share/jupyter/kernels/registry-song-2023
0 error(s)
pass  reproduce_song_2023.ipynb  (2555 s)
exit 0
Fri Jan  1 21:03:01 UTC 2027
34
##### ['group-tests']
maps with voxels that do not vary over subjects: none | voxels tested: 235765
day 2 speed without outlier trials: rotation 1.906 (0.74 to 3.16), mirror 2.565 (1.16 to 4.19), absolute difference 0.832; r(rotation, mirror) = 0.53

68 tests in 28.8 min
                 largest t smallest pFWE   pFWE over seeds voxels pFWE<.05        over seeds pFWE<.01 FDR<.05 code's outlier rule, pFWE<.05
visual           12.375022        0.0002  0.0002 to 0.0002           17743    17626 to 17820    15986   20263                         19360
movement          7.930825         0.001  0.0004 to 0.0012           38761    35815 to 40247     4444  113522                         81110
rotations         7.065427        0.0012  0.0004 to 0.0022           53970    53970 to 56237     3169  135883                         66261
rot_mirror        4.777418      0.075585  0.0636 to 0.0756               0            0 to 0        0       0                             0
prep_rot_mirror   9.659964        0.0004  0.0002 to 0.0004            3620      3583 to 3647     1916    3459                          3978
prep_rotations    2.927432      0.754249  0.7508 to 0.7590               0            0 to 0        0       0                             0
[... 340 more lines not kept]
```

```
##### ['claim:fig5a-erasing-activation']

rotation+90
voxels (i) or local maxima (ii) found, by reading (atlas a Harvard-Oxford, b AAL):
              LOC   S1   M1   PM  SMA   PPA   BG  cerebellum  DLPFC
a,i,PM1      6942 3766 4949 4949 1255  5202 2045        7405    605
a,ii,PM1       21   11   12   12    3    11    4          21      1
a,i,PM2      6942 3766 4949 3453 1255  5202 2045        7405    605
a,ii,PM2       21   11   12    5    3    11    4          21      1
b,i,PM1      6942 4237 3413 3413 2441  7836 2301        7585   1627
b,ii,PM1       21    8   11   11    6    19    6          21      4
b,i,PM2      6942 4237 3413 3453 2441  7836 2301        7585   1627
b,ii,PM2       21    8   11    5    6    19    6          21      4
largest t    13.2 15.7 19.8 19.8 14.3    16 11.6        12.7   20.2
region size 13867 6890 8634 8634 1357 15022 3299       22705   5667
outcomes: {'a,i,PM1': 'reproduced', 'a,ii,PM1': 'reproduced', 'a,i,PM2': 'reproduced', 'a,ii,PM2': 'reproduced', 'b,i,PM1': 'reproduced', 'b,ii,PM1': 'reproduced', 'b,i,PM2': 'reproduced', 'b,ii,PM2': 'reproduced'}

rotation-90
voxels (i) or local maxima (ii) found, by reading (atlas a Harvard-Oxford, b AAL):
              LOC   S1   M1   PM  SMA   PPA   BG  cerebellum  DLPFC
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/build/upd.py <<'E'
import os
B=os.environ['TMPDIR']+'/build/'
s=open(B+'results.py').read()
def r(*prs):
    global s
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r(("(62453 voxels at +90, 62145 at -90 and 72984 in mirror). The smallest count is 562 voxels, in DLPFC at +90. When a region must hold a local maximum, DLPFC has none at +90","(@A). The smallest count is 605 voxels, in DLPFC at +90. When a region must hold a local maximum, DLPFC has none at -90"),
("0.920, 0.906 and 0.896","0.923, 0.905 and 0.899"),
("(the fewest, 353, in the anterior cingulate), and 67.7% of the 36674 preparation","(the fewest, 352, in the anterior cingulate), and 68.1% of the @B preparation"),
("changes nothing (67.6%)","does not change the outcome (67.9%)"),
("fall from 562 to 290 in DLPFC, from 2056 to 400 in the basal ganglia and from 7373 to 2452 in the cerebellum, and rise from 305 to 2123 in the occipital pole. The largest t moves the same way in each, as do both measures for all three contexts and both atlases.","fall from 605 to 320 in DLPFC, from 2045 to 407 in the basal ganglia and from 7405 to 2437 in the cerebellum, and rise from 307 to 2042 in the occipital pole. The largest t moves the same way in each. Both atlases agree. Against erasing at -90 or in the mirror context the numbers of voxels give the same outcome, and so does the largest t in the mirror context. At -90 the largest t of the cerebellum is higher in preparation (11.91 against 11.36), which would be partially reproduced in that variant."),
("The number of voxels and the largest t are both run and agree.\"","The number of voxels and the largest t are both run and agree for the +90 context, the one the criterion judges.\""),
("17637 voxels are significant, 69.2% of them in the occipital lobe, with 4349 in the occipital pole and 2318 in the lateral occipital cortex. The largest t is 12.58. Over the five seeds 17461 to 17723","17743 voxels are significant, 69.0% of them in the occipital lobe, with 4354 in the occipital pole and 2329 in the lateral occipital cortex. The largest t is 12.38. Over the five seeds 17626 to 17820"),
("37593 voxels are significant (largest t 7.83), and all nine regions hold some. The supramarginal gyrus holds only 18. Over the five seeds 34239 to 39654","38761 voxels are significant (largest t 7.93), and all nine regions hold some. The supramarginal gyrus holds only 16. Over the five seeds 35815 to 40247"),
("54147 voxels are significant (largest t 7.18), and all eleven regions hold some, the fewest (109) in the hippocampus. Over the five seeds 54147 to 56296","53970 voxels are significant (largest t 7.07), and all eleven regions hold some, the fewest (122) in the hippocampus. Over the five seeds 53970 to 56237"),
("The smallest pFWE is 0.0752 (largest t 4.87), and 0.0638 to 0.0752 over the five seeds. The outlier rule of the code gives 0.0569 and 26 neighbours give 0.0729. Without the covariate 78.5%","The smallest pFWE is 0.0756 (largest t 4.78), and 0.0636 to 0.0756 over the five seeds. The outlier rule of the code gives 0.0569 and 26 neighbours give 0.0719. Without the covariate 78.4%"),
("3551 voxels are significant, 2577 of them in the occipital pole, where the map peaks (t = 10.01). The occipital pole holds 2577 to 2601","3620 voxels are significant, 2605 of them in the occipital pole, where the map peaks (t = 9.66). The occipital pole holds 2595 to 2617"),
("and 1 to 54 over the five seeds","and 1 to 49 over the five seeds"),("one cluster of 3421 voxels","one cluster of 3459 voxels"),
("One cerebellar voxel also has pFWE < 0.05, which the paper does not report. With AAL 24 voxels","Three cerebellar voxels also have pFWE < 0.05, which the paper does not report. With AAL 26 voxels"),
("The largest t is 2.94 and the smallest pFWE 0.742 (0.741 to 0.749 over the five seeds)","The largest t is 2.93 and the smallest pFWE 0.754 (0.751 to 0.759 over the five seeds)"),
("t = 2.889 and one-sided p = 0.0045 (paper t = 2.739). The four readings of region and value give t = 2.86 to 2.93, all within tolerance, and over the five seeds t is 2.85 to 2.94","t = 2.877 and one-sided p = 0.0047 (paper t = 2.739). The four readings of region and value give t = 2.85 to 2.92, all within tolerance, and over the five seeds t is 2.84 to 2.92"),
("t = 2.080 and one-sided p = 0.0253","t = 2.161 and one-sided p = 0.0215"),("(t = 1.253, p = 0.112)","(t = 1.652, p = 0.057)"),
("t is 1.86 to 2.14 (smoothed) and 1.25 to 1.90 (unsmoothed)","t is 1.90 to 2.17 (smoothed) and 1.33 to 1.87 (unsmoothed)"),
("86450 voxels have a significant negative slope (largest t 6.16, smallest pFWE 0.0048)","87705 voxels have a significant negative slope (largest t 6.07, smallest pFWE 0.0054)"),
("Over the five seeds 78472 to 86450","Over the five seeds 79154 to 87705"),("(smallest pFWE 0.231, 1000 permutations)","(smallest pFWE 0.230, 1000 permutations)"),
("188037 voxels, 79.8% of those tested, have a significant negative slope (largest t 9.61)","188774 voxels, 80.1% of those tested, have a significant negative slope (largest t 9.70)"),
("gives 190026 voxels and the same outcome. Over the five seeds 186399 to 190839","gives 190323 voxels and the same outcome. Over the five seeds 187728 to 191890"),
("With held-out blocks 1191 voxels","With held-out blocks 1216 voxels"),
("the largest positive t is 1.74 (pFWE 0.988), for rotation against mirror 1.54 (pFWE 0.993, and 0.995 with Draper-Stoneman). Over the five seeds the smallest pFWE is 0.987 to 0.997","the largest positive t is 1.64 (pFWE 0.991), for rotation against mirror 1.67 (pFWE 0.993, and 0.994 with Draper-Stoneman). Over the five seeds the smallest pFWE is 0.991 to 0.995"),
("2639 to 5124 voxels","2636 to 5172 voxels"),("holds 18 to 68 voxels","holds 15 to 55 voxels"),("only 1.3% of the 86450 voxels","only 1.1% of the 87705 voxels"),
("(2322 and 1526 voxels)","(2310 and 1492 voxels)"),("869 in SPL and 73 in the precuneus. Over the five seeds these are 790 to 869 and 33 to 73. AAL gives 307 and 167. The precuneus comes close to the paper's pattern, with 1.3% of its voxels correlated.\",\n DEC, False","904 in SPL and 63 in the precuneus. Over the five seeds these are 832 to 904 and 24 to 63. AAL gives 351 and 158. The precuneus comes close to the paper's pattern, with 1.1% of its 5613 voxels correlated. When a region must hold a local maximum of the CONN atlas, the pattern holds in the precuneus and not in SPL, which would be partially reproduced.\" + QREG,\n DEC + [REG], True"),
("By voxel the share is 39.9% (36.7% to 39.9% over the seeds), below one half and close to the 36.7%","By voxel the share is 41.2% (37.6% to 41.2% over the seeds), below one half and close to the 37.2%"),
("is one cluster of 86450 voxels here","is one cluster of 87705 voxels here"),("0.683 at -90 and 0.572 at +90 (two-sided 0.634 and 0.857). The smallest one-sided p over contexts and both region values is 0.569, and 0.272 to 0.569 over the five seeds, two of which give two clusters","0.687 at -90 and 0.573 at +90 (two-sided 0.626 and 0.853). The smallest one-sided p over contexts and both region values is 0.571, and 0.564 to 0.571 over the five seeds, one of which gives two clusters"),
("0.757 at -90 and 0.264 at +90 (two-sided 0.487 and 0.527)","0.754 at -90 and 0.266 at +90 (two-sided 0.492 and 0.531)"),("five seeds is 0.172 to 0.268","five seeds is 0.145 to 0.269"),
("Within the 188037 voxels","Within the 188774 voxels"),("and 0.804 for a negative slope of BOLD. The other directions give 0.719 and 0.344. The regression of the code, on rotation speed, gives 0.996","and 0.893 for a negative slope of BOLD. The other directions give 0.786 and 0.338. The regression of the code, on rotation speed, gives 0.999"),
("limited to the 164414 voxels","limited to the 165089 voxels"),
("25.2% of the voxels of Figures 8 to 10 also lie in Figure 6 or 7 (23.7% to 26.0% over the five seeds), close to the 23.4%","25.7% of the voxels of Figures 8 to 10 also lie in Figure 6 or 7 (24.4% to 26.4% over the five seeds), close to the 24.0%"),
("20.1% (8), 100% (9), 26.5% (10A) and 25.0% (10B)","20.7% (8), 100% (9), 27.0% (10A) and 25.4% (10B)"),
("25.7% of the movement voxels are active during erasing against 34.8%","25.5% of the movement voxels are active during erasing against 34.7%"),
("significant in 1191 voxels in place of 188037","significant in 1216 voxels in place of 188774"),
("- The repeat under the outlier rule","- ANTs runs with a fixed seed of 1 for all subjects, a standard choice, so that the maps are the same in every run.\n- The repeat under the outlier rule"))
t=open(B+'run1.txt').read(); import re
g=lambda c: re.search(r'main main '+re.escape(c)+r'\s+(\d+)',t)[1]
s=s.replace('@A',f"{g('rotation+90')} voxels at +90, {g('rotation-90')} at -90 and {g('mirror')} in mirror").replace('@B',g('preparation'))
open(B+'results.py','w').write(s)
w=open(B+'write.py').read()
for a,b in (("(smallest pFWE 0.231)","(smallest pFWE 0.230)"),("significant in 1191 voxels in place of 188037","significant in 1216 voxels in place of 188774"),("Seven outcomes here assume","Eight outcomes here assume"),("(smallest pFWE 0.0752)","(smallest pFWE 0.0756)"),('"roiop": 2.889, "roicb": 2.080','"roiop": 2.8769, "roicb": 2.1610')):
    assert w.count(a)==1,a; w=w.replace(a,b)
open(B+'write.py','w').write(w)
E
PY=$TMPDIR/dev/v/bin/python; $PY $TMPDIR/build/upd.py && $PY $TMPDIR/build/write.py
cat > $TMPDIR/build/nums.py <<'E'
import sys,os,re; B=os.environ['TMPDIR']+'/build/'; sys.path.insert(0,B)
from results import O
import nbformat
nb=nbformat.read(sys.argv[1],4); al=[]; by={}
for c in nb.cells:
    x=' '.join(o.get('text','') for o in c.get('outputs',[]))
    al.append(x)
    for t in c.metadata.get('tags',[]): by[t]=by.get(t,'')+x
def vals(x): return [float(v) for v in re.findall(r'\d+\.?\d*(?:e-?\d+)?',x)]
V=vals(' '.join(al))
for k,v in O.items():
    own=vals(by['claim:'+k])
    for n in re.findall(r'(?<![\w.])\d+\.?\d*%?',v[2]):
        p=n.endswith('%'); m=n.rstrip('%.'); d=len(m.split('.')[1]) if '.' in m else 0; f=float(m)
        tol=.5*10**-d*1.01
        hit=lambda L: any(abs(a-f)<=tol or (p and abs(a*100-f)<=.051) for a in L)
        if not hit(own): print(k,n,'(elsewhere in notebook)' if hit(V) else 'NOT FOUND')
E
$PY $TMPDIR/build/nums.py executed/song-2023/reproduce_song_2023.ipynb; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/r13.png"
}
```

```
30 13 {'reproduced': 26, 'partially_reproduced': 1, 'not_reproduced': 3} 12 8
fig5a-erasing-activation 62796 (elsewhere in notebook)
fig5a-erasing-activation 62767 (elsewhere in notebook)
fig5a-erasing-activation 73416 (elsewhere in notebook)
fig5b-preparation-activation 36898 (elsewhere in notebook)
fig6-visual-direction-occipital 17626 (elsewhere in notebook)
fig6-visual-direction-occipital 17820 (elsewhere in notebook)
fig7-movement-direction-regions 35815 (elsewhere in notebook)
fig7-movement-direction-regions 40247 (elsewhere in notebook)
fig8-rotation-contexts-decoded 56237 (elsewhere in notebook)
preparation-rotations-not-decoded 0.6 (elsewhere in notebook)
fig10a-rotation-performance-negative-correlation 79154 (elsewhere in notebook)
fig10a-rotation-performance-negative-correlation 27.1 NOT FOUND
fig10a-rotation-performance-negative-correlation 2.6 (elsewhere in notebook)
fig10a-rotation-performance-negative-correlation 0.230 (elsewhere in notebook)
fig10a-rotation-performance-negative-correlation 1000 (elsewhere in notebook)
fig10b-mirror-performance-negative-correlation 187728 (elsewhere in notebook)
fig10b-mirror-performance-negative-correlation 191890 (elsewhere in notebook)
fig10b-mirror-performance-negative-correlation 1216 (elsewhere in notebook)
fig10b-mirror-performance-negative-correlation 0.020 (elsewhere in notebook)
[... 10 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd  set -o pipefail; PY=$TMPDIR/dev/v/bin/python; sed -i 's/pFWE < 0.05 (red), cerebellum/pFWE < 0.05 (orange), cerebellum/' $TMPDIR/build/nb.py; sed -i 's/runtime_minutes: 45/runtime_minutes: 43/' entries/song-2023/entry.yaml
$PY $TMPDIR/build/nb.py entries/song-2023/reproduce_song_2023.ipynb && grep -c "TODO" entries/song-2023/reproduce_song_2023.ipynb; $PY $TMPDIR/build/write.py && python tools/entry.py check entries/song-2023 && date -u && python tools/entry.py all entries/song-2023 2>&1 | tail -3; echo "exit $?"; date -u
E=executed/song-2023/reproduce_song_2023.ipynb; cd $TMPDIR/build; $PY show.py $OLDPWD/$E > run2.txt; diff run1.txt run2.txt | head -70 | cut -c1-200; $PY sheets.py $OLDPWD/$E z | tail -8; $PY nums.py $OLDPWD/$E | grep "NOT FOUND"; cd $OLDPWD; python tools/entry.py handover entries/song-2023; ls executed/song-2023/handover; date -u
```

```
117 cells
0
30 13 {'reproduced': 26, 'partially_reproduced': 1, 'not_reproduced': 3} 12 8
0 error(s)
Fri Jan  1 21:04:05 UTC 2027
Installed kernelspec registry-song-2023 in executed/song-2023/.venv/share/jupyter/kernels/registry-song-2023
0 error(s)
pass  reproduce_song_2023.ipynb  (2556 s)
exit 0
Fri Jan  1 21:46:58 UTC 2027
9c9
< 22 subjects in 13.3 min; TemplateFlow versions read: {'T1w.nii.gz': 'wP4Tq34fGSO9geHNnPvjHqyakULe6puk', 'desc-brain_mask.nii.gz': 'EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL'}
---
> 22 subjects in 13.6 min; TemplateFlow versions read: {'T1w.nii.gz': 'wP4Tq34fGSO9geHNnPvjHqyakULe6puk', 'desc-brain_mask.nii.gz': 'EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL'}
27,48c27,48
< 1           1360        32979             24      3.271         0.150           0.789              36            0  0.205         0.0  136.521
< 2           1360        40024              2      0.794         0.107           0.792              26            0  0.285         0.0  142.163
< 3           1360        43541              8      0.959         0.089           0.754              59            1  0.224        -1.0  145.734
< 4           1360        38604             16      1.382         0.106           0.716              24            0  0.268         0.0  142.243
< 5           1360        38191              0      0.693         0.128           0.805               8            0  0.200         0.0  130.773
[... 64 more lines not kept]
```

**Agent**

Every result matches the previous run exactly; only the timings differ. Handover is built. The last check is viewing the plots in this final executed copy.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/build/z6.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/song-2023; git status --short entries attempts questions; ls -la entries/song-2023; grep -rn "—\|\brather\b" entries/song-2023/README.md entries/song-2023/song.py attempts/song-2023-01.yaml entries/song-2023/reproduce_song_2023.ipynb | head; sed -n 1,75p attempts/song-2023-01.yaml
```

```
0 error(s)
?? attempts/song-2023-01.yaml
?? entries/song-2023/
total 332
drwxr-xr-x   3 runner runner   4096 Jan  1 21:03 .
drwxr-xr-x 796 runner runner  32768 Jan  1 18:15 ..
-rw-r--r--   1 runner runner   4144 Jan  1 21:03 README.md
drwxr-xr-x   2 runner runner   4096 Jan  1 20:34 __pycache__
-rw-r--r--   1 runner runner    897 Jan  1 21:03 entry.yaml
-rw-r--r--   1 runner runner 121819 Jan  1 21:03 reproduce_song_2023.ipynb
-rw-r--r--   1 runner runner     67 Jan  1 19:03 requirements.in
-rw-r--r--   1 runner runner 100236 Jan  1 19:03 requirements.lock.txt
-rw-r--r--   1 runner runner  51245 Jan  1 20:18 song.py
schema_version: 3
id: song-2023-01
datasets:
- archive: openneuro
  id: ds004562
  version: 1.0.4
  doi: 10.18112/openneuro.ds004562.v1.0.4
[... 68 more lines not kept]
```

**Agent**

The attempt is finished: of the 30 claims, 26 are reproduced, 1 partially and 3 not, with none blocked. The entry passes its checks, the final clean run passed, and the handover is in `executed/song-2023/handover/`. Nothing is committed.

## 1. Outcomes

(A) means the outcome rests on an assumption about something the paper leaves open; there are 12 of these. No outcome changes across the five seeds.

| Claim | Outcome |
|---|---|
| `fig4a-speed-by-context` | reproduced (1.721 and 2.439 dots/s) |
| `fig4a-day2-improvement` | reproduced |
| `fig4a-rotations-comparable` | reproduced (the paper's p-values to four digits) |
| `fig4a-mirror-faster` | reproduced (the paper's p-values to four digits) |
| `fig4a-performance-above-zero` | reproduced |
| `fig4b-trajectories-follow-direction` | reproduced |
| `fig5a-erasing-activation` | reproduced (A) |
| `fig5a-contexts-alike` | reproduced (A) |
| `fig5b-preparation-activation` | reproduced (A) |
| `fig5b-preparation-versus-erasing` | reproduced |
| `fig6-visual-direction-occipital` | reproduced |
| `fig7-movement-direction-regions` | reproduced (A) |
| `fig8-rotation-contexts-decoded` | reproduced (A) |
| `rotation-vs-mirror-no-whole-brain-result` | reproduced, close to threshold (smallest pFWE 0.0756) |
| `fig9-preparation-rotation-vs-mirror-op` | reproduced |
| `fig9-preparation-cerebellum-fdr` | reproduced, by only 7 voxels (1 to 49 over the seeds) |
| `preparation-rotations-not-decoded` | reproduced |
| `roi-op-rotation-vs-mirror-erasing` | reproduced (t 2.88, paper 2.74) |
| `roi-cerebellum-rotation-vs-mirror-erasing` | **partially reproduced** (A) (t 2.16, paper 3.98) |
| `fig10a-rotation-performance-negative-correlation` | reproduced |
| `fig10b-mirror-performance-negative-correlation` | reproduced (A) |
| `fig10-no-positive-correlations` | reproduced |
| `rotation-structure-regions` | **not reproduced** (A) |
| `ppa-distinguishes-angle-without-correlation` | **not reproduced** (A) |
| `rotation-decoding-regions-mostly-correlated` | reproduced (A) |
| `four-direction-decoding-not-correlated-rotation` | reproduced |
| `bold-not-correlated-rotation` | reproduced |
| `mirror-alternative-explanations-absent` | reproduced |
| `context-regions-overlap-visual-movement` | **not reproduced** (A) |
| `movement-regions-match-activated-regions` | reproduced (A) |

## 2. Findings, assumptions and questions

**Most important finding, about the paper.** Figure 10 correlates performance with accuracies whose training and test data come from the same blocks.
- **Accuracy:** it averages about 27 points above chance this way, against 3 to 4 points with held-out blocks.
- **Rotation correlation:** with held-out blocks, no voxel is significant.
- **Mirror correlation:** with held-out blocks it shrinks from 188,774 voxels to 1,216.
- **Limits:** signals specific to single blocks may carry much of the effect. The held-out maps are noisier, so this does not show the correlation is absent.

**Dataset, all minor:**
- The raw behavioural files have no subject identifier; they match the events tables in name order.
- The last block of sub-16 on day 2 lists 17 trials that were not done.
- Day 1 cursor coordinates imply a 1000 x 750 screen, where the paper says 800 x 600.
- Slices are 3.6 mm apart, where the paper says 3 mm voxels.
- Six trials run past the 3.5 s limit, up to 4.22 s.

**Paper's code against its text:**
- The outlier rule differs: the text removes 701 day 2 trials and the code 264. No outcome depends on it.
- One BOLD script uses rotation performance for the mirror context.

**Assumptions:**
- A region counts as found when it holds any significant voxel in the CONN atlas (8 outcomes).
- `rotation-structure-regions` and `rotation-decoding-regions-mostly-correlated` are compared by region, and `context-regions-overlap-visual-movement` by voxel. The other reading reverses each of these outcomes.
- The cerebellar ROI value comes from the smoothed map.

**Questions for the paper's authors:**
- Which atlas was used, and what rule decided that a region was found?
- Which TFCE program and parameters were used, and how were covariates permuted?
- How was the FDR computed, and how were the ROIs extracted?
- Were "areas" and "overlap" judged by region or by voxel?
- Does the Figure 10 correlation survive with held-out blocks?

**Questions for a reader:** none.

## 3. Protocol points that were unclear, wrong or missing

1. **Seeds for shared steps.** Seeds are defined per claim, but image registration serves all claims. I used a fixed seed of 1 and recorded it as a standard choice.
2. **Repeatability.** The protocol does not ask for a check that two runs agree. Mine did not at first, because antspyx ignores its own `random_seed` argument. I fixed it, and two full runs then gave identical results.
3. **Which readings make an outcome "assumed".** It is unclear whether a reading the claims file already ranks lower still counts. I marked the outcome as assumed whenever any named reading differed.
4. **Partial outcomes with several readings.** The cerebellar ROI criterion does not say what happens when only one reading is significant. I chose partial, and marked it assumed.
5. **Text edits force a full re-run.** Correcting a sentence in the notebook costs another 43 minutes, so I ran once for the numbers and once more for the final text.
6. **Seeds for variants.** It is not said whether side variants need 5000 permutations and five seeds. I used 1000 and one seed, and one for the second covariate reading.
7. **File and paper mismatches.** No finding kind fits a mismatch between files and paper that is not clearly an error. I used `other` with `about: data`.
8. **Unversioned inputs.** TemplateFlow is read from unversioned addresses. I recorded the object versions, which the notebook prints.

## 4. Runtime and failures

- **Runtime:** the final notebook run took 42.6 minutes, 13.6 for image processing and 28.5 for permutation tests. The limit is 60.
- **Failures:** no claim was left untested and no final run failed. An earlier full run was discarded because of the registration problem in point 2.
- **Known weak plot:** the heatmap for the raw-file finding shows median differences, which are near zero for many wrong pairs too, so it does not show the match clearly. The printed numbers do: all 5,865 trials per day agree to 1 ms. I left it because fixing it meant another full run past the 22:05 stop.
- **Not SPM12:** preprocessing, model fitting and decoding are Python re-implementations, so voxel counts will not match the paper's exactly.

## End of run

118 turns, 219 minutes, $9.82 at API prices, result: success.
