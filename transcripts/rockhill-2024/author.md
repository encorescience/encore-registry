# rockhill-2024 · author · run 52658905201

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts entries/fouke-2025 docs docs/archives; cat docs/protocol.md
```

```
<persisted-output>
Output too large (88.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111/tool-results/bexixw780.txt

Preview (first 2KB):
Wed Dec 30 02:14:32 UTC 2026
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/rockhill-2024.yaml
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111/tool-results/b9ovez8mw.txt

Preview (first 2KB):
# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11614211), in
# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
# reviewers, with small copies of earlier figures; it was read for method details only and no
# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
# they show (the names and accuracies of the best contacts, the per-region colours) is not known
# here, and every claim rests on the text and the legends.
#
# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; ls paper entries/fouke-2025 docs docs/archives; ls entries | wc -l
```

```
819  8295 50016 docs/protocol.md
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

[... 25 more lines not kept]
```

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

**Agent calls Read**

```json
{
 "file_path": "claims/rockhill-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
2	# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record from PubMed Central (PMC11614211), in
7	# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
8	# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
9	# reviewers, with small copies of earlier figures; it was read for method details only and no
10	# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
11	# they show (the names and accuracies of the best contacts, the per-region colours) is not known
12	# here, and every claim rests on the text and the legends.
13	#
14	# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
15	# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
16	# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
17	# (contact labels), 08_PCA_SVM_classifier.py (classification), 09_plot_classifier.py (Figure 3
18	# counts, region maps, feature maps, best contacts). The history before the commit cf10e1d
19	# ("publication version") was read where the final code and the text disagree.
20	#
[... 573 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; cat docs/archives/openneuro.md; cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; cat attempts/fouke-2025-01.yaml; cat papers/datasets/rockhill-2024.yaml; ls questions | head -3; cat questions/rockhill-2024.yaml papers/author-notes/rockhill-2024.yaml
```

```
Exit code 2
Wed Dec 30 02:14:39 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; grep -n -i -E "Methods|Classification|Pre-processing" paper/*.txt | cut -c1-150 | head -60; sed -n 1,200p tools/entry.py; ls tools schemas
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json
q='{snapshot(datasetId:"ds005415",tag:"1.0.0"){files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
f=r["data"]["snapshot"]["files"]
json.dump(f,open("files.json","w"))
print(len(f),sum(x["size"] or 0 for x in f)/1e9)
for x in f: print(x["filename"],x["size"],x["urls"][:1] if "description" in x["filename"] else "")
E
cd $TMPDIR; python3 -c "import requests" || uv --version; uv run --no-project --with requests python ls.py > ls.txt; head -150 ls.txt
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
uv 0.14.0 (x86_64-unknown-linux-gnu)
Installed 5 packages in 3ms
5316 14.44648462
CHANGES 33 
README 349 
dataset_description.json 218 ['https://s3.amazonaws.com/openneuro.org/ds005415/dataset_description.json?versionId=T75WqT1M6FABIwro8UdGp2NDXzAJ2igm']
.bidsignore 20 
.gitattributes 427 
sub-92/sub-92_scans.tsv 89 
sub-92/ieeg/sub-92_space-ACPC_coordsystem.json 338 
sub-92/ieeg/sub-92_space-ACPC_electrodes.tsv 14099 
sub-92/ieeg/sub-92_task-numbers_run-1_channels.tsv 10339 
sub-92/ieeg/sub-92_task-numbers_run-1_events.tsv 22477 
sub-92/ieeg/sub-92_task-numbers_run-1_ieeg.edf 1034146176 
sub-92/ieeg/sub-92_task-numbers_run-1_ieeg.json 469 
sub-92/beh/sub-92_task-numbers_run-1_beh.tsv 14520 
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -n +145 ls.txt | grep -v -E "label/|stats/|scripts/|touch/|trash|/surf/" | head -150; grep -c derivatives ls.txt; grep derivatives ls.txt | awk -F/ '{print $1"/"$2"/"$3"/"$4}' | cut -d' ' -f1 | sort | uniq -c | head -80; df -h .; nproc
```

```
sub-72/sub-72_scans.tsv 89 
sub-72/ieeg/sub-72_space-ACPC_coordsystem.json 338 
sub-72/ieeg/sub-72_space-ACPC_electrodes.tsv 12920 
sub-72/ieeg/sub-72_task-numbers_run-1_channels.tsv 9705 
sub-72/ieeg/sub-72_task-numbers_run-1_events.tsv 15339 
sub-72/ieeg/sub-72_task-numbers_run-1_ieeg.edf 550668640 
sub-72/ieeg/sub-72_task-numbers_run-1_ieeg.json 468 
sub-72/beh/sub-72_task-numbers_run-1_beh.tsv 10003 
sub-72/anat/sub-72_T1w.json 412 
sub-72/anat/sub-72_T1w.nii.gz 2403705 
sub-72/anat/sub-72_ct.nii.gz 19934165 
derivatives/freesurfer/sub-92/mri/T1.mgz 3127464 
derivatives/freesurfer/sub-92/mri/T2.mgz 23760985 
derivatives/freesurfer/sub-92/mri/antsdn.brain.mgz 1219943 
derivatives/freesurfer/sub-92/mri/aparc+aseg.mgz 349058 
derivatives/freesurfer/sub-92/mri/aparc.a2009s+aseg.mgz 375515 
derivatives/freesurfer/sub-92/mri/aseg.auto.mgz 288624 
derivatives/freesurfer/sub-92/mri/aseg.auto_noCCseg.label_intensities.txt 1504 
derivatives/freesurfer/sub-92/mri/aseg.auto_noCCseg.mgz 287590 
derivatives/freesurfer/sub-92/mri/aseg.mgz 303301 
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 19,175p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; head -c 9000 attempts/fouke-2025-01.yaml; cat papers/datasets/rockhill-2024.yaml; ls questions/rockhill* papers/author-notes/ | head; ls docs/agents; cat schemas/attempt.schema.json | head -c 14000
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 684 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code old; R=https://raw.githubusercontent.com/alexrockhill/numbers
C=ccbf7103c0feff096f03bf6c2566906398e47948
curl -s "https://api.github.com/repos/alexrockhill/numbers/git/trees/$C?recursive=1" | grep '"path"' | grep -v tasks/ | head -50
git clone -q https://github.com/alexrockhill/numbers repo && cd repo && git log --oneline | head -40 && git checkout -q $C && find . -name "*.py" | xargs wc -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > meta.py <<'E'
import json,requests,sys
f={x["filename"]:x for x in json.load(open("files.json"))}
def get(n): return requests.get(f[n]["urls"][0]).text
print([n for n in f if n.count("/")<1])
for n in ["README","CHANGES","dataset_description.json",".bidsignore","participants.tsv","participants.json"]:
    if n in f: print("==",n); print(get(n))
for s in ["72","92"]:
    b=f"sub-{s}/ieeg/sub-{s}_"
    for n in [b+"space-ACPC_coordsystem.json",b+"space-ACPC_electrodes.tsv",b+"task-numbers_run-1_channels.tsv",b+"task-numbers_run-1_events.tsv",b+"task-numbers_run-1_ieeg.json",f"sub-{s}/beh/sub-{s}_task-numbers_run-1_beh.tsv",f"sub-{s}/sub-{s}_scans.tsv"]:
        print("==",n); print("\n".join(get(n).splitlines()[:14]))
E
uv run --no-project --with requests python meta.py
```

```
['CHANGES', 'README', 'dataset_description.json', '.bidsignore', '.gitattributes']
== README
Welcome to the numbers dataset. These data were collected using stereoelectroencephalography recordings of epilepsy patients while they were waiting on the epilepsy monitoring unit to have seizures at Oregon Health & Science University. They were shown auditory and visual numbers that were symbolic (Arabic + spoken) or non-symbolic (dots + beeps).
== CHANGES
1.0.0 2024-10-25
  - Publication

== dataset_description.json
{
    "Name": "Numbers",
    "BIDSVersion": "1.9.9",
    "Authors": [
        "Alexander P. Rockhill",
        "Ahmed M. Raslan"
    ],
    "DatasetDOI": "doi:10.18112/openneuro.ds005415.v1.0.0",
    "License": "CC0"
}
== .bidsignore
*ct.nii.gz
[... 171 more lines not kept]
```

**Agent**

I've read the protocol, claims and metadata listing. Next is the paper's analysis code, which defines most of the method.

**Agent calls Bash**

```bash
cd $TMPDIR/repo; cat params.py utils.py
```

```
import os
import numpy as np
import mne_bids

BIDS_ROOT = "numbers_BIDS"
PLOT_DIR = "."
EXTENSIONS = ["tiff", "png"]
SUBJECTS = [
    f.replace("sub-", "")
    for f in os.listdir(BIDS_ROOT)
    if "sub-" in f
    and mne_bids.BIDSPath(
        subject=f.replace("sub-", ""), task="numbers", suffix="ieeg", root=BIDS_ROOT
    ).match()
]
TASK = "numbers"
TEMPLATE = "cvs_avg35_inMNI152"
DIST_THRESH = 3  # mm
EVENTS = dict(
    baseline=("FixationOnset", -0.51, -0.01),
[... 708 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; cat 08_PCA_SVM_classifier.py 02_find_ch_pos.py; sed -n 1,463p 09_plot_classifier.py
```

```
import sys
import os
import os.path as op
import numpy as np

from scipy import stats
from sklearn.model_selection import KFold
from sklearn.svm import SVC
from sklearn.decomposition import PCA

import mne

from params import BIDS_ROOT as bids_root
from params import SUBJECTS as subjects
from params import ALPHA as alpha
from params import N_COMPONENTS_USE as n_components_use
# from params import N_COMPONENTS_USE_PSD as n_components_use_psd

from utils import load_raw, laplacian_reference, load_df, compute_tfr  # , compute_psd

[... 740 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; sed -n 1,330p 00_ieeg_preprocessing.py
```

```
# to run, first run in a terminal (one time only):
# pip install mne mne_bids nibabel dipy pd_parser
# then run in a terminal:
# python /path/to/this/file/ieeg_preprocessing.py

import os
import os.path as op
import json
import numpy as np
import time
from shutil import which, copyfile
from subprocess import run, Popen
import mne
import mne_gui_addons as mne_gui
import mne_bids
import nibabel as nib
from dipy.align import affine_registration, resample
import pd_parser
from pd_parser.parse_pd import _read_tsv, _to_tsv, _load_data
from pandas import read_csv, DataFrame
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; sed -n 330,762p 00_ieeg_preprocessing.py; git show 7bc383f:params.py; git show 7bc383f:utils.py | grep -n -A75 "def compute_tfr\|def load_raw"; git ls-tree cb58c09 --name-only; git show cb58c09:PCA_SVM_classifier_old.py
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111/tool-results/bs5beeg20.txt

Preview (first 2KB):
            register=False,
            overwrite=True,
        )
    else:
        mne.bem.make_watershed_bem(
            f"sub-{sub}", subjects_dir=op.join(BIDS_DIR, "derivatives"), overwrite=True
        )


def find_contacts(sub):
    mne.viz.set_3d_backend("pyvistaqt")
    CT_aligned = nib.load(
        op.join(BIDS_DIR, "derivatives", f"sub-{sub}", "ct", "CT.mgz")
    )
    raw_fname = input("Intracranial recording file path?\t").strip()
    info_fname = op.join(BIDS_DIR, "derivatives", f"sub-{sub}", "ieeg", "ch_pos.fif")
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; sed -n 400,560p 00_ieeg_preprocessing.py | grep -n -A50 "pd_parser\|recover" | head -230; git show 7bc383f:params.py | head -40; git show 7bc383f:utils.py | grep -n -A60 "def compute_tfr"
```

```
128:        annot, samples = pd_parser.parse_pd(
129-            raw=raw,
130-            pd_ch_names=pd_ch_names,
131-            pd_event_name="WatchOnset",
132-            beh="tmp.tsv",
133-            beh_key="watch_onset",
134-            max_len=20,
135:            recover=True,
136-            overwrite=True,
137-        )
138:        pd_parser.add_relative_events(
139-            raw=raw_fname,
140-            beh=beh_fname,
141-            relative_event_keys=["fix_duration", "go_time", "response_time"],
142-            relative_event_names=["ISI Onset", "Go Cue", "Response"],
143-        )
144-        annot, pd_ch_names, df = _load_data(raw)
145-    elif task in ("numbers", "food"):
146-        df = read_csv(beh_fname, sep="\t")
147-        df = df[
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; git ls-tree cb58c09 --name-only | tr '\n' ' '; git show cb58c09:PCA_SVM_classifier_old.py | head -330; ls tasks/*; for f in 7bc383f; do git show $f:08_PCA_SVM_classifier.py | sed -n 1,140p; done
```

```
.gitignore 0_ieeg_preprocessing.py 10_plot_roi_time_course.py 11_plot_roi_classifier.py 1_warp_to_template.py 2_find_ch_pos.py 3_plot_anatomy.py 4_hga_brain_plot.py 5_compute_psds.py 6_a_priori_analysis.py 7_PC_optimization.py 8_PCA_SVM_classifier.py 9_plot_classifier.py LICENSE PCA_SVM_classifier_old.py README-numbers-JS.md README.md anonymize_vid.py beeps beeps_old configuration ieeg_preprocess_old.py index.html index_fmri.html js make_beeps.sh numbers_exp.py numbers_viz.py params.py php plotting.py prelim.py preprocess.py schematic.py sounds sounds_old utils.py worksheet.py x_psd_analysis.py import os
import os.path as op
import numpy as np

from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.decomposition import PCA

import mne

from params import BIDS_ROOT as bids_root
from params import PLOT_DIR as plot_dir
from params import SUBJECTS as subjects
from params import ALPHA as alpha
from params import N_COMPONENTS_USE as n_components_use

from utils import load_raw, reject_epochs, load_df, compute_tfr, plot_confusion_matrix


[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > meta2.py <<'E'
import json,requests,io,pandas as pd
f={x["filename"]:x for x in json.load(open("files.json"))}
def tsv(n): return pd.read_csv(io.StringIO(requests.get(f[n]["urls"][0]).content.decode("utf-8-sig")),sep="\t",keep_default_na=True)
subs="72 73 78 79 80 82 83 84 85 86 90 91 92".split()
tot=0
for s in subs:
    b=f"sub-{s}/ieeg/sub-{s}_"
    el=tsv(b+"space-ACPC_electrodes.tsv");ch=tsv(b+"task-numbers_run-1_channels.tsv");ev=tsv(b+"task-numbers_run-1_events.tsv");be=tsv(f"sub-{s}/beh/sub-{s}_task-numbers_run-1_beh.tsv")
    side=requests.get(f[b+"task-numbers_run-1_ieeg.json"]["urls"][0]).json()
    pos=el.dropna(subset=["x"]); good=ch[ch.status=="good"]
    n=len(set(good[good.type=="SEEG"].name)&set(pos.name)); tot+=n
    print("==",s,"el",len(el),"pos",len(pos),"ch",len(ch),dict(ch.type.value_counts()),dict(ch.status.value_counts()),"use",n,"fs",side["SamplingFrequency"],set(ch.sampling_frequency),set(ch.units.fillna("na")),side["RecordingDuration"], "PLF",side["PowerLineFrequency"], "dupnames",ch.name.duplicated().sum(), "el-notch",len(set(el.name)-set(ch.name)))
    print("   ev",dict(ev.trial_type.value_counts()), ev.onset.min(),ev.onset.max(),"sample/onset",(ev['sample']/ev.onset).median())
    print("   beh",len(be),dict(be.trial_type.value_counts()),"catch",be.response_trial.sum(), list(be.columns))
    if "pd_parser_sample" in be: print("   pd ok",be.pd_parser_sample.notna().sum(), be.pd_parser_sample.dropna().iloc[:3].tolist())
    ok=be[be.pd_parser_sample.notna()] if "pd_parser_sample" in be else be
    print("   nonresp per type",dict(ok[~ok.response_trial.astype(bool)].trial_type.value_counts()))
    print("   beeps numbers",sorted(ok[ok.trial_type=='beeps'].number.unique()))
print(tot)
E
uv run --no-project --with requests,pandas python meta2.py; head -c 600 <(uv run --no-project --with requests python -c "print(1)")
```

```
Downloading pandas (11.4MiB)
Downloading numpy (15.6MiB)
 Downloaded pandas
 Downloaded numpy
Installed 9 packages in 22ms
/tmp/claude-1001/meta2.py:12: Pandas4Warning: 'str' is not supported as a fill value for float64 dtype. In a future version, calling fillna with an incompatible value will raise. Explicitly cast to a common dtype before filling.
  print("==",s,"el",len(el),"pos",len(pos),"ch",len(ch),dict(ch.type.value_counts()),dict(ch.status.value_counts()),"use",n,"fs",side["SamplingFrequency"],set(ch.sampling_frequency),set(ch.units.fillna("na")),side["RecordingDuration"], "PLF",side["PowerLineFrequency"], "dupnames",ch.name.duplicated().sum(), "el-notch",len(set(el.name)-set(ch.name)))
== 72 el 174 pos 174 ch 188 {'SEEG': np.int64(188)} {'good': np.int64(182), 'bad': np.int64(6)} use 174 fs 1000.0 {1000.0} {'na'} 1448.999 PLF n/a dupnames 0 el-notch 0
   ev {'FixationOnset': np.int64(146), 'Cue': np.int64(146), 'ISI Onset': np.int64(146), 'Cue Start': np.int64(57), 'Response': np.int64(14)} 5.0 922.97 sample/onset 1000.0
   beh 146 {'arabic': np.int64(32), 'written': np.int64(29), 'spoken': np.int64(29), 'dots': np.int64(28), 'beeps': np.int64(28)} catch 18 ['trial_i', 'trial_type', 'number', 'response_trial', 'correct', 'response_time', 'fixation_start', 'stimulus_start', 'iti_start']
   nonresp per type {'dots': np.int64(28), 'arabic': np.int64(28), 'spoken': np.int64(26), 'beeps': np.int64(24), 'written': np.int64(22)}
   beeps numbers ['1', '2', '3', '4', '5']
== 73 el 189 pos 189 ch 200 {'SEEG': np.int64(200)} {'good': np.int64(197), 'bad': np.int64(3)} use 189 fs 1000.0 {1000.0} {'V'} 950.999 PLF n/a dupnames 0 el-notch 0
   ev {'FixationOnset': np.int64(198), 'Cue': np.int64(198), 'ISI Onset': np.int64(198), 'Cue Start': np.int64(80), 'Response': np.int64(14)} 5.0 928.134 sample/onset 1000.0
   beh 198 {'dots': np.int64(40), 'spoken': np.int64(40), 'beeps': np.int64(40), 'arabic': np.int64(39), 'written': np.int64(39)} catch 18 ['trial_i', 'trial_typ
[... 66 more lines not kept]
```

**Agent**

The 13 participants give exactly 2,567 usable contacts, which matches the Results total. Next I'm checking the EDF headers and whether the event and behaviour rows line up.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > hdr.py <<'E'
import json,requests,io,pandas as pd,numpy as np
f={x["filename"]:x for x in json.load(open("files.json"))}
def tsv(n): return pd.read_csv(io.StringIO(requests.get(f[n]["urls"][0]).content.decode("utf-8-sig")),sep="\t")
subs="72 73 78 79 80 82 83 84 85 86 90 91 92".split()
B=[0.130612,0.600816,1.071020,1.541224,2.011429]; S=[1.175510,1.097143,1.123265,1.201633,1.280000,1.201633,1.280000,1.044898,1.280000]
for s in subs:
    b=f"sub-{s}/ieeg/sub-{s}_"
    u=f[b+"task-numbers_run-1_ieeg.edf"]["urls"][0]
    h=requests.get(u,headers={"Range":"bytes=0-255"}).content
    n=int(h[252:256]);nrec=int(h[236:244]);dur=float(h[244:252])
    H=requests.get(u,headers={"Range":f"bytes=256-{256+256*n-1}"}).content
    p=0;fl={}
    for k,w in [("label",16),("trans",80),("unit",8),("pmin",8),("pmax",8),("dmin",8),("dmax",8),("pre",80),("ns",8),("res",32)]:
        fl[k]=[H[p+i*w:p+(i+1)*w].decode("latin1").strip() for i in range(n)];p+=n*w
    ns=np.array(fl["ns"],int); pr=np.array(fl["pmax"],float)-np.array(fl["pmin"],float); g=pr/(np.array(fl["dmax"],float)-np.array(fl["dmin"],float))
    ch=tsv(b+"task-numbers_run-1_channels.tsv");el=tsv(b+"space-ACPC_electrodes.tsv")
    print("==",s,h[192:236].strip(),"n",n,"nrec",nrec,"dur",dur,"ns",set(ns),"units",pd.Series(fl["unit"]).value_counts().to_dict(),"gain",g.min(),np.median(g),g.max())
    lab=set(l for l in fl["label"]); print("   ch missing in edf",[c for c in ch.name if c[:16] not in lab][:8], "extra",[l for l in fl["label"] if l not in set(ch.name)][:5])
    use=set(el.dropna(subset=["x"]).name)&set(ch[ch.status=="good"].name)
    print("   tsv units of used",ch[ch.name.isin(use)].units.fillna("na").value_counts().to_dict(),"unused:",ch[~ch.name.isin(use)][["name","status","units"]].values.tolist()[:20])
    ev=tsv(b+"task-numbers_run-1_events.tsv");be=tsv(f"sub-{s}/beh/sub-{s}_task-numbers_run-1_beh.tsv")
    d=be[be.pd_parser_sample.notna()] if "pd_parser_sample" in be else be
    d=d.reset_index(drop=True)
    fx=ev[ev.trial_type=="FixationOnset"].onset.values;cu=ev[ev.trial_type=="Cue"].onset.values;cs=ev[ev.trial_type=="Cue Start"].onset.values
    au=d.trial_type.isin(["beeps","spoken"]).values
    print("   auditory",au.sum(),"cue start",len(cs))
    m=min(au.sum(),len(cs)); num=d[au].number.astype(int).values
    exp=np.array([(B if t=="beeps" else S)[k-1] for t,k in zip(d[au].trial_type,num)])
    dd=cu[au]-cs; print("   cue-cuestart vs table dur maxdiff",np.abs(dd-exp).max(), (np.abs(dd-exp)>.005).sum())
    # fixation->cue for visual; compare with behaviour
    onset=cu.copy();onset[au]=cs
    unit=1000. if "trial_i" in d else 1.
    if unit==1000: be_c=(d.stimulus_start-d.fixation_start)/1000; fb=d.fixation_start/1000
    else: be_c=d.stimulus_start; fb=d.fixation_start
    r=(onset-fx)-be_c.values; print("   onset-fix minus beh: med %.4f absmax %.4f n>50ms %d"%(np.median(r),np.abs(r).max(),(np.abs(r)>.05).sum()))
    r=np.diff(fx)-np.diff(fb.values); print("   dfix minus dfix_beh: med %.4f absmax %.4f n>50ms %d"%(np.median(r),np.abs(r).max(),(np.abs(r)>.05).sum()), np.where(np.abs(r)>.05)[0][:10])
    iti=ev[ev.trial_type=="ISI Onset"].onset.values; print("   fix->onset range",(onset-fx)[~d.response_trial].min(),(onset-fx)[~d.response_trial].max()," iti onset-stim ",np.percentile((iti-onset)[~d.response_trial],[0,50,100])," next fix-iti",np.percentile(fx[1:]-iti[:-1],[0,50,90,100]).round(2), "next fix-cue(end)",np.percentile(fx[1:]-cu[:-1],[0,50]).round(2))
E
uv run --no-project --with requests,pandas python hdr.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -E "mri/wmparc.mgz|mri/T1.mgz" ls.txt; ls repo/tasks/numbers/js 2>/dev/null; ls repo/tasks/ repo/tasks/js; grep -n -i "duration\|jitter\|random" -r repo/tasks/js/*number* repo/tasks/index.html | head -60
```

```
Wed Dec 30 02:16:55 UTC 2026
/tmp/claude-1001/hdr.py:20: Pandas4Warning: 'str' is not supported as a fill value for float64 dtype. In a future version, calling fillna with an incompatible value will raise. Explicitly cast to a common dtype before filling.
  print("   tsv units of used",ch[ch.name.isin(use)].units.fillna("na").value_counts().to_dict(),"unused:",ch[~ch.name.isin(use)][["name","status","units"]].values.tolist()[:20])
== 72 b'EDF+C' n 189 nrec 11592 dur 0.125 ns {np.int64(250), np.int64(125)} units {'uV': 188, '': 1} gain 3.0518043793392844e-05 0.49999237048905165 0.49999237048905165
   ch missing in edf ['LTP1', 'LTP2', 'LTP3', 'LTP4', 'LTP5', 'LTP6', 'LTP7', 'LTP8'] extra ['LTP1-20000', 'LTP2-20000', 'LTP3-20000', 'LTP4-20000', 'LTP5-20000']
   tsv units of used {'na': 174} unused: [['LAMY2', 'bad', nan], ['LAH6', 'bad', nan], ['LAH9', 'bad', nan], ['LAH16', 'bad', nan], ['LITG10', 'bad', nan], ['LITG14', 'bad', nan], ['EKG+RES1', 'good', nan], ['EKG+RES2', 'good', nan], ['EKG+RES3', 'good', nan], ['EKG+RES4', 'good', nan], ['EKG+RES5', 'good', nan], ['EKG+RES6', 'good', nan], ['EKG+RES7', 'good', nan], ['EKG+RES8', 'good', nan]]
   auditory 57 cue start 57
   cue-cuestart vs table dur maxdiff 0.0004900000000445104 0
   onset-fix minus beh: med -0.0000 absmax 0.0005 n>50ms 0
   dfix minus dfix_beh: med 0.0003 absmax 0.0481 n>50ms 0 []
   fix->onset range 1.0960000000000036 1.1110000000000184  iti onset-stim  [1.003 1.02  1.174]  next fix-iti [ 2.39  2.44  7.01 29.73] next fix-cue(end) [0.95 3.44]
== 73 b'EDF+C' n 201 nrec 7608 dur 0.125 ns {np.int64(250), np.int64(125)} units {'uV': 200, '': 1} gain 3.0518043793392844e-05 0.49999237048905165 0.49999237048905165
   ch missing in edf ['LOFC1', 'LOFC2', 'LOFC3', 'LOFC4', 'LOFC5', 'LOFC6', 'LOFC7', 'LOFC8'] extra ['LOFC1-20000', 'LOFC2-20000', 'LOFC3-20000', 'LOFC4-20000', 'LOFC5-20000']
   tsv units of used {'V': 189} unused: [['LSMAINS6', 'bad', 'V'], ['LSMAINS7', 'bad', 'V'], ['RPHIPP8', 'bad', 'V'], [
[... 94 more lines not kept]
```

```
derivatives/freesurfer/sub-92/mri/T1.mgz 3127464 
derivatives/freesurfer/sub-92/mri/wmparc.mgz 386988 
derivatives/freesurfer/sub-91/mri/T1.mgz 2692312 
derivatives/freesurfer/sub-91/mri/wmparc.mgz 420627 
derivatives/freesurfer/sub-90/mri/T1.mgz 3037067 
derivatives/freesurfer/sub-90/mri/wmparc.mgz 401529 
derivatives/freesurfer/sub-86/mri/T1.mgz 2826693 
derivatives/freesurfer/sub-86/mri/wmparc.mgz 452488 
derivatives/freesurfer/sub-85/mri/T1.mgz 2707219 
derivatives/freesurfer/sub-85/mri/wmparc.mgz 401759 
derivatives/freesurfer/sub-84/mri/T1.mgz 2973965 
derivatives/freesurfer/sub-84/mri/wmparc.mgz 420555 
derivatives/freesurfer/sub-83/mri/T1.mgz 2618933 
derivatives/freesurfer/sub-83/mri/wmparc.mgz 396717 
derivatives/freesurfer/sub-82/mri/T1.mgz 4971743 
derivatives/freesurfer/sub-82/mri/wmparc.mgz 453495 
derivatives/freesurfer/sub-80/mri/T1.mgz 2807251 
derivatives/freesurfer/sub-80/mri/wmparc.mgz 491586 
derivatives/freesurfer/sub-79/mri/T1.mgz 3235017 
derivatives/freesurfer/sub-79/mri/wmparc.mgz 456509 
[... 15 more lines not kept]
```

**Agent**

Two things stand out. The files have no jitter: fixation to stimulus is always about 1.1 s. And in sub-84 the events disagree with the behaviour table, so I'm looking at that now.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s84.py <<'E'
import json,requests,io,pandas as pd,numpy as np
f={x["filename"]:x for x in json.load(open("files.json"))}
def tsv(n): return pd.read_csv(io.StringIO(requests.get(f[n]["urls"][0]).content.decode("utf-8-sig")),sep="\t")
for s in "84 85 86 90 91 92".split():
    b=f"sub-{s}/ieeg/sub-{s}_"
    ev=tsv(b+"task-numbers_run-1_events.tsv");be=tsv(f"sub-{s}/beh/sub-{s}_task-numbers_run-1_beh.tsv")
    fx=ev[ev.trial_type=="FixationOnset"].onset.values
    d=be[be.pd_parser_sample.notna()].reset_index()
    fs=2000 if s in("90","91") else (2000 if s=="92" else 1000)
    ps=d.pd_parser_sample.values/ (1000 if s not in ("90","91") else 1000)
    off=ps[:len(fx)]-fx; print(s,"offset pd_sample - onset: med",np.median(off),"uniq",np.unique(off.round(2))[:12], len(np.unique(off.round(2))))
    print("  raw sample first",d.pd_parser_sample.values[:4], fx[:4])
s="84";b=f"sub-{s}/ieeg/sub-{s}_"
ev=tsv(b+"task-numbers_run-1_events.tsv");be=tsv(f"sub-{s}/beh/sub-{s}_task-numbers_run-1_beh.tsv")
fx=ev[ev.trial_type=="FixationOnset"].onset.values
d=be[be.pd_parser_sample.notna()].reset_index()
print(d[["index","number","trial_type","response_trial","fixation_start","stimulus_start","iti_start","pd_parser_sample"]].head(12)); print(fx[:12]); print(ev.head(24))
print(d.tail(4)[["index","fixation_start","pd_parser_sample"]],fx[-4:])
S=set(np.round(d.pd_parser_sample/1000,3)); print("event fix in beh samples",np.mean([round(x,3) in S for x in fx]), "beh samples not in events",[x for x in S if x not in set(fx.round(3))],"events not in beh",[x for x in fx.round(3) if x not in S])
# clock fit
t=d.fixation_start.values; 
for lag in(-2,-1,0,1,2):
    a=fx[max(0,lag):len(fx)+min(0,lag)]; c=t[max(0,-lag):len(t)-max(0,lag)]
    m=min(len(a),len(c)); r=np.diff(a[:m])-np.diff(c[:m]); print(lag,"diff>50ms",(abs(r)>.05).sum(),"of",m-1)
E
uv run --no-project --with requests,pandas python s84.py
```

```
84 offset pd_sample - onset: med -4.52800000000002 uniq [-60.27 -31.73 -26.03 -11.64 -10.95  -9.07  -9.04  -8.46  -8.25  -6.61
  -6.5   -6.47] 34
  raw sample first [-30761.    968.   5509.  10010.] [ 0.968  5.509 10.01  19.08 ]
85 offset pd_sample - onset: med 131.615 uniq [131.61 131.62] 2
  raw sample first [136615. 141151. 194044. 198576.] [ 5.     9.536 62.429 66.961]
86 offset pd_sample - onset: med 240.959 uniq [240.96] 1
  raw sample first [245959. 255028. 264062. 268607.] [ 5.    14.069 23.103 27.648]
90 offset pd_sample - onset: med 788.361 uniq [227.86 232.39 238.37 242.89 247.44 252.03 256.61 261.12 265.65 270.19
 274.71 279.25] 218
  raw sample first [232856. 241925. 253891. 262923.] [ 5.      9.5345 15.5175 20.0335]
91 offset pd_sample - onset: med 779.5504999999999 uniq [210.83 215.35 229.91 234.47 238.99 252.57 257.12 270.74 294.99 299.53
 304.08 308.62] 157
  raw sample first [215830. 224862. 253995. 263102.] [ 5.      9.516  24.0825 28.636 ]
92 offset pd_sample - onset: med 724.196 uniq [141.04 145.55 150.08 154.63 163.71 168.26 182.61 187.14 196.27 200.81
 205.33 209.89] 215
  raw sample first [146035. 155063. 164129. 173225.] [ 4.999  9.513 14.046 18.594]
    index number trial_type  ...  stimulus_start  iti_start  pd_parser_sample
0       2  eight    written  ...          1.0951     2.0989          -30761.0
1       9      4       dots  ...          1.0980     2.1044             968.0
2      10      3     arabic  ...          1.0944     2.0967            5509.0
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p entries/rockhill-2024; cat > entries/rockhill-2024/numbers_seeg.py <<'E'
"""Loading and measures for OpenNeuro ds005415 (snapshot 1.0.0), the "Numbers" sEEG dataset of Rockhill et al. (2024).

Where the parameters come from. M1 to M11 are the method items at the top of claims/rockhill-2024.yaml, which cite the
paper's Methods or its code (github.com/alexrockhill/numbers at ccbf710). In this file:
- channels, average reference, 1000 Hz: M1. Trials, rejection epochs of -2.5 to 2 s, linear detrend, the
  rule for channels that cause many rejections: M2 (utils.reject_epochs).
- 50 Morlet frequencies with 7 cycles, the 0.1 to 40 Hz voltage row, median and standard deviation over -2.5 to 2 s: M3.
- stimulus and inter-trial windows: M4, M5. Sound durations: 00_ieeg_preprocessing.py, BEEP_DURATIONS, SOUND_DURATIONS.
- six shuffled folds, 50 whitened components, linear SVC with C = 1: M6. Threshold 27/40: M7. Labels: M8.
- images and cluster tests: M11, with MNE's cluster definition (4-neighbour lattice, positive and negative apart, the
  cluster's sum of t compared with the largest absolute sum of each permutation, the observed data counted as one).
Standard choices that do not come from the paper:
- the spectrograms are read every 4 ms (DECIM), not every 1 ms, for the PCA and the cluster tests, and the median and
  standard deviation every 4 ms too. The notebook compares accuracies at 1 and 4 ms.
- PCA is computed from the trial by trial Gram matrix, which gives the exact components; the code uses a randomized
  solver. With fewer than 51 training spectrograms the components are limited to the rank (training trials - 1).
- wavelets are applied in the frequency domain as untruncated Gaussians (MNE cuts them at 5 standard deviations).
"""
import gzip
import io
import json
import multiprocessing as mp
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
from numba import njit
from sklearn.svm import SVC

DATASET, TAG = "ds005415", "1.0.0"
PAPER = "rockhill-2024"
SUBJECTS = "72 73 78 79 80 82 83 84 85 86 90 91 92".split()
FORMATS = ["arabic", "dots", "spoken", "beeps"]
FREQS = np.concatenate([np.linspace(1, 10, 10), np.logspace(np.log(11), np.log(250), 40, base=np.e)])
N_CYCLES = 7.0
FS = 1000
DECIM = 4
BEEP_DURATIONS = [0.130612, 0.600816, 1.071020, 1.541224, 2.011429]
SOUND_DURATIONS = [1.175510, 1.097143, 1.123265, 1.201633, 1.280000, 1.201633, 1.280000, 1.044898, 1.280000]
THRESH = 27 / 40
TIMES = np.arange(-1000, 1001, DECIM) / FS
IGNORE = ("unknown", "unsegmented", "ventricle", "cerebellum", "choroid-plexus", "vessel", "csf", "stem", "vent",
          "wm-hypointensities", "optic-chiasm", "cc_")


def seed(claim, extra=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# --- files ---------------------------------------------------------------------------------------------------------
_files = {}


def files():
    """The snapshot's files: name -> {size, id, urls}."""
    if not _files:
        q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, TAG)
        r = _retry(lambda: requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120))
        _files.update({f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]})
    return _files


def _retry(fn, n=6):
    for k in range(n):
        try:
            r = fn()
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == n - 1:
                raise
            time.sleep(2 ** k)


def read(name, start=None, stop=None):
    """Bytes of a file of the snapshot, at its pinned address."""
    h = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    return _retry(lambda: requests.get(files()[name]["urls"][0], headers=h, timeout=120)).content


def tsv(name):
    return pd.read_csv(io.StringIO(read(name).decode("utf-8-sig")), sep="\t")


def ieeg_name(sub, what):
    return f"sub-{sub}/ieeg/sub-{sub}_{what}"


def tables(sub):
    t = {k: tsv(ieeg_name(sub, f"task-numbers_run-1_{k}.tsv")) for k in ("channels", "events")}
    t["electrodes"] = tsv(ieeg_name(sub, "space-ACPC_electrodes.tsv"))
    t["beh"] = tsv(f"sub-{sub}/beh/sub-{sub}_task-numbers_run-1_beh.tsv")
    t["sidecar"] = json.loads(read(ieeg_name(sub, "task-numbers_run-1_ieeg.json")))
    return t


def duration(kind, number):
    if kind == "beeps":
        return BEEP_DURATIONS[int(number) - 1]
    if kind == "spoken":
        return SOUND_DURATIONS[int(number) - 1]
    return 0.0


def trials(sub, t, as_filed=False):
    """One row per trial with a photodiode event: fixation, stimulus onset, `cue` (the code's time zero, the end of the
    sound for auditory trials), format, number, catch flag. Behaviour rows and events are paired in order, as in the
    code (utils.load_df). In sub-84 the events are one trial late against the behaviour rows, so they are paired by
    the photodiode sample (`pd_parser_sample`), unless as_filed."""
    ev, beh = t["events"], t["beh"]
    if "pd_parser_sample" in beh:
        beh = beh[beh.pd_parser_sample.notna()]
    beh = beh.reset_index(drop=True)
    fix = ev[ev.trial_type == "FixationOnset"].onset.values
    cue = ev[ev.trial_type == "Cue"].onset.values
    start = ev[ev.trial_type == "Cue Start"].onset.values
    onset = np.array([start[(start > f) & (start < f + 30) & (start <= c)][0] if ((start > f) & (start <= c)).any() else c
                      for f, c in zip(fix, cue)])
    if sub == "84" and not as_filed:
        fix, onset, beh = fix[:-1], onset[:-1], beh.iloc[1:].reset_index(drop=True)
        assert np.allclose(fix * 1000, beh.pd_parser_sample, atol=1)
        cue = onset + np.array([duration(k, n) for k, n in zip(beh.trial_type, beh.number)])
    return pd.DataFrame(dict(fixation=fix, onset=onset, cue=cue, format=beh.trial_type, number=beh.number,
                             catch=beh.response_trial.astype(bool)))


def used_channels(t):
    """Good sEEG channels with a position (M1)."""
    pos = t["electrodes"].dropna(subset=["x", "y", "z"]).set_index("name")
    ch = t["channels"]
    names = [n for n in ch[(ch.type == "SEEG") & (ch.status == "good")].name if n in pos.index]
    return names, pos.loc[names, ["x", "y", "z"]].values


def edf_header(sub):
    name = ieeg_name(sub, "task-numbers_run-1_ieeg.edf")
    h = read(name, 0, 256)
    n = int(h[252:256])
    H = read(name, 256, 256 + 256 * n)
    out, p = dict(n=n, nrec=int(h[236:244]), dur=float(h[244:252]), offset=256 * (n + 1)), 0
    for k, w in (("label", 16), ("trans", 80), ("unit", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8), ("dmax", 8),
                 ("prefilter", 80), ("ns", 8)):
        out[k] = [H[p + i * w:p + (i + 1) * w].decode("latin1").strip() for i in range(n)]
        p += n * w
    out["ns"] = np.array(out["ns"], int)
    return out


def load_recording(sub, t, names, threads=8, max_seconds=None):
    """The used channels in microvolts at 1000 Hz, average referenced (float32), from 6 s before the first event to
    7 s after the last, and the time in seconds of the first sample. Read as ranges of the EDF file, in memory."""
    from scipy.signal import resample_poly
    name, h = ieeg_name(sub, "task-numbers_run-1_ieeg.edf"), edf_header(sub)
    labels = [x.split("-20000")[0] for x in h["label"][:-1]]
    assert labels == [c[:16].strip() for c in t["channels"].name] or \
        [x.replace(" ", "") for x in labels] == [c.replace(" ", "") for c in t["channels"].name], "channel order"
    idx = np.array([list(t["channels"].name).index(n) for n in names])
    spr = h["ns"][0]
    assert (h["ns"][:-1] == spr).all()
    fs = round(spr / h["dur"])
    rec_bytes = int(h["ns"].sum()) * 2
    on = t["events"].onset
    r0 = max(0, int((on.min() - 6) / h["dur"]))
    r1 = min(h["nrec"], int(np.ceil((on.max() + 7) / h["dur"])))
    if max_seconds:
        r1 = min(r1, r0 + int(max_seconds / h["dur"]))
    raw = np.empty((len(idx), (r1 - r0) * spr), "int16")
    step = max(1, 32_000_000 // rec_bytes)

    def fetch(a):
        b = min(a + step, r1)
        buf = np.frombuffer(read(name, h["offset"] + a * rec_bytes, h["offset"] + b * rec_bytes), "<i2")
        d = buf.reshape(b - a, -1)[:, :(h["n"] - 1) * spr].reshape(b - a, h["n"] - 1, spr)[:, idx]
        raw[:, (a - r0) * spr:(b - r0) * spr] = d.transpose(1, 0, 2).reshape(len(idx), -1)
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(fetch, range(r0, r1, step)))
    gain = [(float(h["pmax"][i]) - float(h["pmin"][i])) / (float(h["dmax"][i]) - float(h["dmin"][i])) for i in idx]
    if fs == FS:
        x = raw.astype("float32")
    else:
        def down(row):
            return resample_poly(row.astype("float32"), FS, fs).astype("float32")
        with ThreadPoolExecutor(4) as ex:
            x = np.stack(list(ex.map(down, raw)))
    x *= np.array(gain, "float32")[:, None]
    x -= x.mean(0, keepdims=True)
    return x, r0 * h["dur"], fs


# --- rejection (M2) ------------------------------------------------------------------------------------------------
def rejection(x, t0, fixation, names):
    """utils.reject_epochs with autoreject's global threshold. Returns the kept trials, the threshold (uV) and the
    channels the rule marks bad. The epochs are read every 4 ms (standard choice, to fit in memory)."""
    import mne
    from autoreject import get_rejection_threshold
    mne.set_log_level("ERROR")
    first = np.round((fixation - t0) * FS).astype(int) - 2500
    inside = (first >= 0) & (first + 4501 <= x.shape[1])
    n = np.arange(0, 4501, DECIM)
    A = np.stack([np.ones(4501), np.linspace(-1, 1, 4501)], 1)
    P = np.linalg.pinv(A)
    ep = np.empty((inside.sum(), len(x), len(n)), "float32")
    for k, s in enumerate(first[inside]):
        seg = x[:, s:s + 4501]
        ep[k] = seg[:, n] - ((seg @ P.T.astype("float32")) @ A[n].T.astype("float32"))
    ptp = np.ptp(ep, axis=2)
    ok = np.ones(len(names), bool)
    for step in range(2):
        info = mne.create_info([str(i) for i in np.flatnonzero(ok)], FS / DECIM, "seeg")
        e = mne.EpochsArray(ep[:, ok].astype("float64") * 1e-6, info, verbose=False)
        thr = get_rejection_threshold(e, random_state=0, verbose=False)["seeg"] * 1e6
        over = ptp > thr
        over[:, ~ok] = False
        good = ~over.any(1)
        bad = over.sum(0) > good.sum() / 4
        if step == 1 or not bad.any():
            break
        ok &= ~bad
    keep = np.zeros(len(fixation), bool)
    keep[np.flatnonzero(inside)[good]] = True
    return keep, thr, [names[i] for i in np.flatnonzero(~ok)]


# --- spectrograms (M3 to M5) ---------------------------------------------------------------------------------------
class Spectrogram:
    """Power of one channel at the 50 frequencies, on demand, with the voltage row first."""

    def __init__(self, x, xf, step=DECIM):
        self.step, self.xf = step, xf
        self.n = sfft.next_fast_len(len(x) + 6 * FS)
        self.n += (-self.n) % 4
        while sfft.next_fast_len(self.n) != self.n or self.n % 4:
            self.n = sfft.next_fast_len(self.n + 1)
        self.X = sfft.fft(x, self.n)
        self.nu = np.fft.fftfreq(self.n, 1 / FS).astype("float32")

    def rows(self):
        """Yields (row, signal at 1000 Hz)."""
        yield 0, self.xf
        half = self.n // 2
        for k, f in enumerate(FREQS):
            s = f / N_CYCLES
            lo, hi = np.searchsorted(self.nu[:half], [f - 6 * s, f + 6 * s])
            Y = np.zeros(self.n, "complex64")
            Y[lo:hi] = self.X[lo:hi] * np.exp(-0.5 * ((self.nu[lo:hi] - f) / s) ** 2)
            y = sfft.ifft(Y, overwrite_x=True)
            yield k + 1, y.real ** 2 + y.imag ** 2


def index(times, t0, a, b, step=DECIM):
    """Sample indices (trials x points) of windows a..b (ms) around times (s)."""
    return np.round((times - t0) * FS).astype(int)[:, None] + np.arange(a, b + 1, step)[None]


def mirror(n, times):
    """Indices that repeat an n-point period, each time reversed in time, `times` times."""
    fwd = np.arange(n)
    return np.concatenate([fwd if k % 2 == 0 else fwd[::-1] for k in range(times)])


WINDOWS = {"main": (-1000, 1000), "code": (-250, 750)}


def spectrograms(x, xf, t0, tr, step=DECIM, want=("stim", "iti_a", "iti_b", "stim_code", "iti_code", "stim_onset")):
    """Normalised spectrograms, trials x 51 x time, float32. tr: the kept trials.
    stim: -1 to 1 s around `cue`; stim_onset: around stimulus onset; iti_a: M5 reading (a); iti_b: M5 reading (b);
    stim_code, iti_code: the final code's windows."""
    fix, cue, on = tr.fixation.values, tr.cue.values, tr.onset.values
    norm = index(fix, t0, -2500, 2000, step)
    base = index(fix, t0, -510, -10, step)
    ix = {"stim": index(cue, t0, -1000, 1000, step), "stim_onset": index(on, t0, -1000, 1000, step),
          "iti_a": base[:, mirror(base.shape[1], 4)[:2000 // step + 1]], "iti_b": index(fix, t0, -2010, -10, step),
          "stim_code": index(cue, t0, -250, 750, step),
          "iti_code": base[:, mirror(base.shape[1], 2)[:1000 // step + 1]]}
    ix = {k: ix[k] for k in want}
    out = {k: np.empty((len(fix), 51, v.shape[1]), "float32") for k, v in ix.items()}
    for r, y in Spectrogram(x, xf, step).rows():
        z = y[norm]
        sd = z.std(1, keepdims=True)
        mid = z.shape[1] // 2
        med = np.partition(z, mid, axis=1)[:, mid:mid + 1] if z.shape[1] % 2 else np.median(z, 1, keepdims=True)
        for k, v in ix.items():
            out[k][:, r] = (y[v] - med) / sd
    return out


# --- classifier (M6) -----------------------------------------------------------------------------------------------
def folds(n, rng, k=6):
    """Shuffled K folds, as scikit-learn's KFold (the first n % k folds have one more)."""
    p = rng.permutation(n)
    return np.array_split(p, k)


def classify(G, y, n_comp, rng, image=False):
    """Mean accuracy over six folds from the Gram matrix G of the spectrograms (trials x trials). With image, also the
    weights that turn the training spectrograms of the last fold into the coefficient image."""
    acc, n = [], len(y)
    for test in folds(n, rng):
        train = np.setdiff1d(np.arange(n), test)
        K = G[np.ix_(train, train)]
        m = K.mean(0)
        Kc = K - m[None] - m[:, None] + m.mean()
        Kt = G[np.ix_(test, train)]
        Kt = Kt - Kt.mean(1, keepdims=True) - m[None] + m.mean()
        lam, U = np.linalg.eigh(Kc)
        q = min(n_comp, len(train) - 1)
        lam, U = lam[::-1][:q], U[:, ::-1][:, :q]
        s = np.sqrt(len(train) - 1)
        clf = SVC(kernel="linear").fit(U * s, y[train])
        acc.append((clf.predict(Kt @ U / lam * s) == y[test]).mean())
    if not image:
        return np.mean(acc)
    w = U @ (clf.coef_[0] / np.sqrt(lam))           # sum of coefficient x component, over training spectrograms
    full = np.zeros(n)
    full[train] = w - w.mean()                      # centring of the training data
    return np.mean(acc), full


def gram(a, b):
    X = np.concatenate([a, b]).reshape(len(a) + len(b), -1)
    return (X @ X.T).astype("float64"), np.repeat([0, 1], [len(a), len(b)])


# --- cluster tests (M11) -------------------------------------------------------------------------------------------
@njit(cache=False, nogil=True)
def _label(mask_val, nf, nt, thr, lab, parent, sums):
    """Labels clusters of values above thr (label > 0) and below -thr; returns the largest absolute sum."""
    k = 0
    for i in range(nf):
        for j in range(nt):
            p = i * nt + j
            v = mask_val[p]
            s = 1 if v > thr else (-1 if v < -thr else 0)
            if s == 0:
                lab[p] = 0
                continue
            a = 0
            if j > 0 and lab[p - 1] and mask_val[p - 1] * s > 0:
                a = lab[p - 1]
                while parent[a] != a:
                    a = parent[a]
            if i > 0 and lab[p - nt] and mask_val[p - nt] * s > 0:
                b = lab[p - nt]
                while parent[b] != b:
                    b = parent[b]
                if a == 0:
                    a = b
                elif a != b:
                    if b < a:
                        a, b = b, a
                    parent[b] = a
                    sums[a] += sums[b]
            if a == 0:
                k += 1
                a = k
                parent[a] = a
                sums[a] = 0.0
            lab[p] = a
            sums[a] += v
    best = 0.0
    for c in range(1, k + 1):
        if parent[c] == c and abs(sums[c]) > best:
            best = abs(sums[c])
    return best


@njit(cache=False, nogil=True)
def _max_stats(T, nf, nt, thr):
    n, m = T.shape
    lab, parent, sums = np.zeros(m, np.int32), np.zeros(m + 1, np.int32), np.zeros(m + 1)
    out = np.empty(n)
    for k in range(n):
        out[k] = _label(T[k], nf, nt, thr, lab, parent, sums)
    return out


def _clusters(t, thr):
    nf, nt = t.shape
    v = t.ravel().astype("float32")
    lab, parent, sums = np.zeros(v.size, np.int32), np.zeros(v.size + 1, np.int32), np.zeros(v.size + 1)
    _label(v, nf, nt, thr, lab, parent, sums)
    root = parent.copy()
    for c in range(1, len(root)):
        r = c
        while root[r] != r:
            r = root[r]
        root[c] = r
    L = root[lab]
    return L.reshape(nf, nt), sums


def one_sample_clusters(d, thr, seeds, n_perm=1024, alpha=0.01):
    """MNE's permutation_cluster_1samp_test on d (trials x freqs x times): one mask per seed, clusters at p <= alpha."""
    n, nf, nt = d.shape
    X = d.reshape(n, -1)
    ss = (X ** 2).sum(0)

    def tmap(S):
        return S / np.sqrt(np.maximum(ss - S ** 2 / n, 1e-12) * n / (n - 1))
    t = tmap(X.sum(0))
    L, sums = _clusters(t.reshape(nf, nt), thr)
    out = []
    for s in seeds:
        rng = np.random.default_rng(s)
        H = [np.abs(sums[np.unique(L[L > 0])]).max() if (L > 0).any() else 0.0]
        for a in range(0, n_perm - 1, 128):
            m = min(128, n_perm - 1 - a)
            signs = rng.choice(np.array([-1, 1], "float32"), size=(m, n))
            H.extend(_max_stats(tmap(signs @ X).astype("float32"), nf, nt, thr))
        H = np.sort(H)
        p = 1 - np.searchsorted(H, np.abs(sums) * (1 - 1e-6), side="left") / len(H)
        p[0] = 1
        out.append((p <= alpha)[L] & (L > 0))
    return out


def two_sample_clusters(a, b, thr, seed_, n_perm=1024, alphas=(0.01, 0.05)):
    """MNE's permutation_cluster_test (one-way F) on two groups of trials: a mask per alpha."""
    X = np.concatenate([a, b]).reshape(len(a) + len(b), -1)
    X = X - X.mean(0)
    n, na, nb = len(X), len(a), len(b)
    ss = (X ** 2).sum(0)

    def fmap(S):                                   # S: sum over group a of the centred data
        between = S ** 2 * (1 / na + 1 / nb)
        return between / np.maximum(ss - between, 1e-12) * (n - 2)
    g = np.zeros(n, "float32")
    g[:na] = 1
    L, sums = _clusters(fmap(g @ X).reshape(a.shape[1:]), thr)
    rng = np.random.default_rng(seed_)
    H = [sums[np.unique(L[L > 0])].max() if (L > 0).any() else 0.0]
    for k in range(0, n_perm - 1, 128):
        m = min(128, n_perm - 1 - k)
        G = np.stack([rng.permutation(g) for _ in range(m)])
        H.extend(_max_stats(fmap(G @ X).astype("float32"), *a.shape[1:], thr))
    H = np.sort(H)
    p = 1 - np.searchsorted(H, sums * (1 - 1e-6), side="left") / len(H)
    p[0] = 1
    return [(p <= al)[L] & (L > 0) for al in alphas]


# --- anatomy (M8) --------------------------------------------------------------------------------------------------
def labels(sub, xyz, radius=3.0):
    """The wmparc label of each contact, as 02_find_ch_pos.py: the label with the largest distance-weighted voxel count
    within 3 mm. Positions are scanner RAS in meters (ACPC)."""
    import mne
    import nibabel as nib
    lut = {v: k for k, v in mne._freesurfer.read_freesurfer_lut()[0].items()}
    img = nib.MGHImage.from_bytes(gzip.decompress(read(f"derivatives/freesurfer/sub-{sub}/mri/wmparc.mgz")))
    seg = np.asarray(img.dataobj).astype(int)
    inv = np.linalg.inv(img.affine)
    out = []
    g = np.stack(np.meshgrid(*[np.arange(-4, 5)] * 3, indexing="ij"), -1).reshape(-1, 3)
    for p in xyz * 1000:
        v = inv[:3, :3] @ p + inv[:3, 3]
        c = np.round(v).astype(int) + g
        c = c[((c >= 0) & (c < seg.shape)).all(1)]
        d = np.linalg.norm(c - v, axis=1)
        c, d = c[d < radius], d[d < radius]
        s = seg[tuple(c.T)]
        w = {r: ((1 - d[s == r] / 3) ** 3).sum() for r in np.unique(s) if r > 0}
        out.append(lut[max(w, key=w.get)] if w else "none")
    return out
E
cat > entries/rockhill-2024/requirements.in <<'E'
autoreject
matplotlib
mne
nibabel
numba
numpy
pandas
requests
scikit-learn
scipy
E
cd $TMPDIR && uv venv -q --python 3.13 venv && . venv/bin/activate && uv pip install -q -r entries/rockhill-2024/requirements.in nbformat pyyaml jsonschema && python -c "
import mne,autoreject,numpy,sklearn;print(mne.__version__,autoreject.__version__,numpy.__version__,sklearn.__version__)"; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'E'
import inspect,autoreject
from autoreject import autoreject as a
print(inspect.getsource(a.get_rejection_threshold)); print(inspect.getsource(a.validation_curve)[:100])
from autoreject import autoreject
print(inspect.getsource(a._GlobalAutoReject))
E
cat > t1.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/rockhill-2024")
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
import numbers_seeg as ns, numpy as np, pickle
s=sys.argv[1]
t=ns.tables(s); names,xyz=ns.used_channels(t)
a=time.time(); x,t0,fs=ns.load_recording(s,t,names); print("load",time.time()-a,x.shape,t0,fs,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
tr=ns.trials(s,t); a=time.time(); keep,thr,bad=ns.rejection(x,t0,tr.fixation.values,names); print("rej",time.time()-a,keep.sum(),len(keep),thr,bad,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print("uV sd range",np.percentile(x.std(1),[0,50,100]))
a=time.time(); L=ns.labels(s,xyz); print("lab",time.time()-a); 
pickle.dump((x[:40],t0,tr,keep,names,L,xyz),open(f"s{s}.pkl","wb"))
import collections; print(collections.Counter(L).most_common(60))
E
python t1.py 73
```

```
1.13.2 0.5.2 2.5.5 1.10.0
Wed Dec 30 02:18:53 UTC 2026
Shell cwd was reset to
```

```
def get_rejection_threshold(epochs, decim=1, random_state=None,
                            ch_types=None, cv=5, verbose=True):
    """Compute global rejection thresholds.

    Parameters
    ----------
    epochs : mne.Epochs
        The epochs from which to estimate the epochs dictionary
    decim : int
        The decimation factor: Increment for selecting every nth time slice.
    random_state : int | np.random.RandomState | None
        Unused, as the threshold estimation is deterministic. It will be
        removed in a future release.

        .. deprecated:: 0.5
    ch_types : str | list of str | None
        The channel types for which to find the rejection dictionary.
        e.g., ['mag', 'grad']. If None, the rejection dictionary
        will have keys ['mag', 'grad', 'eeg', 'eog', 'hbo', 'hbr',
        'ecog', 'seeg'].
[... 124 more lines not kept]
```

**Agent**

Loading is fast. Now I'm timing the per-contact analysis on sub-73 and checking it against sklearn and MNE, while loading other participants in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > t2.py <<'E'
import sys,time,os; sys.path.insert(0,"entries/rockhill-2024")
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[v]="1"
import numbers_seeg as ns, numpy as np, pickle, mne
from scipy import stats
mne.set_log_level("ERROR")
x,t0,tr,keep,names,L,xyz=pickle.load(open("s73.pkl","rb"))
tk=tr[keep].reset_index(drop=True); c=[i for i in range(40)][8]
a=time.time(); xf=mne.filter.filter_data(x[c:c+2].astype(float),1000,.1,40).astype("float32"); print("filt/2",time.time()-a)
def tm(s,f,*A,**k):
    a=time.time(); r=f(*A,**k); print("%-12s %.3f"%(s,time.time()-a)); return r
sp=tm("spec4",ns.spectrograms,x[c],xf[0],t0,tk); 
sp1=tm("spec1",ns.spectrograms,x[c],xf[0],t0,tk,1,("stim","iti_a"))
# compare to MNE tfr
i=10; e0=int(round((tk.cue[i]-t0)*1000)); seg=x[c][max(0,e0-20000):e0+20000]
P=mne.time_frequency.tfr_array_morlet(seg[None,None].astype(float),1000,ns.FREQS,output="power")[0,0]
Y=np.stack([y for _,y in ns.Spectrogram(seg,seg,1).rows()][1:])[:,:len(seg)]
mid=slice(12000,28000); r=[np.corrcoef(P[k,mid],Y[k,mid])[0,1] for k in range(50)]; print("corr with mne min",min(r)); 
ra=(P[:,mid]/Y[:,mid]); print("ratio spread",(ra.std(1)/ra.mean(1)).max())
m=(~tk.catch)&(tk.format=="beeps"); m=m.values
for d in (sp,sp1):
    G,y=tm("gram",ns.gram,d["iti_a"][m],d["stim"][m])
    a=time.time(); print([round(ns.classify(G,y,q,np.random.default_rng(5)),3) for q in(50,20)],"2 classifies",time.time()-a)
# sklearn reference
from sklearn.decomposition import PCA; from sklearn.svm import SVC
X=np.concatenate([sp["iti_a"][m],sp["stim"][m]]).reshape(2*m.sum(),-1)
for q in(50,20):
    acc=[]
    for te in ns.folds(len(y),np.random.default_rng(5)):
        trn=np.setdiff1d(np.arange(len(y)),te); p=PCA(q,svd_solver="randomized",whiten=True,random_state=0).fit(X[trn]); cl=SVC(kernel="linear").fit(p.transform(X[trn]),y[trn]); acc.append(cl.score(p.transform(X[te]),y[te]))
    img=(cl.coef_[0][:,None]*p.components_).sum(0)
    a_,w=ns.classify(G if 0 else ns.gram(sp["iti_a"][m],sp["stim"][m])[0],y,q,np.random.default_rng(5),image=True); im=w.astype("float32")@X
    print(q,"sklearn",np.mean(acc),"gram",a_,"image corr",np.corrcoef(img,im)[0,1],"abs>0.025*",(abs(im)>.025).mean(),abs(im).max(),abs(img).max())
d=sp["stim"][m]-sp["iti_a"][m]; thr=stats.t.ppf(.99,keep.sum()-1)
ns.one_sample_clusters(d[:,:,:20],thr,[1],20); ns.two_sample_clusters(sp["stim"][m][:,:,:20],sp["iti_a"][m][:,:,:20],4.,1,20)
M=tm("1samp",ns.one_sample_clusters,d,thr,[1])
T,cl,p,H=tm("mne1samp",mne.stats.permutation_cluster_1samp_test,d,n_permutations=1024,threshold=thr,out_type="mask",seed=1)
mm=np.zeros(T.shape,bool)
for q,pv in zip(cl,p):
    if pv<=.01: mm[q]=1
print("one-sample masks agree",(mm==M[0]).mean(),mm.mean(),M[0].mean())
fthr=stats.f.ppf(.95,1,2*m.sum()-2)
M=tm("2samp",ns.two_sample_clusters,sp["stim"][m],sp["iti_a"][m],fthr,1)
T,cl,p,H=tm("mne2samp",mne.stats.permutation_cluster_test,[sp["stim"][m],sp["iti_a"][m]],n_permutations=1024,out_type="mask",seed=1)
mm=np.zeros(T.shape,bool)
for q,pv in zip(cl,p):
    if pv<=.01: mm[q]=1
print("two-sample masks agree",(mm==M[0]).mean(),mm.mean(),M[0].mean())
E
(timeout 170 python t2.py > t2.log 2>&1 &  for s in 72 84; do timeout 170 python t1.py $s > l$s.log 2>&1; done; wait); cat t2.log l72.log l84.log
```

```
filt/2 0.2452409267425537
spec4        1.092
spec1        1.483
corr with mne min 0.9999999991481189
ratio spread 0.0001491243866234842
gram         0.005
[np.float64(0.347), np.float64(0.514)] 2 classifies 0.033448219299316406
gram         0.019
[np.float64(0.319), np.float64(0.528)] 2 classifies 0.028222322463989258
50 sklearn 0.34722222222222215 gram 0.34722222222222215 image corr 0.9999999969724106 abs>0.025* 0.1003483229619193 0.07661121 0.07661078245619789
20 sklearn 0.513888888888889 gram 0.513888888888889 image corr 0.9922487309503015 abs>0.025* 0.07412625728934288 0.13009647 0.14854650936370467
1samp        0.143
mne1samp     1.709
one-sample masks agree 1.0 0.0 0.0
2samp        0.187
mne2samp     3.261
two-sample masks agree 1.0 0.0 0.0
load 2.857079029083252 (174, 930000) 0.0 1000 1.498
rej 12.908071041107178 146 146 2966.01611328125 [] 2.183168
uV sd range [ 17.91934013  42.97984505 190.3394928 ]
[... 8 more lines not kept]
```

**Agent**

The measures match sklearn and MNE, and the MNE comparison runs about 12 to 17 times faster. Now I'm adding the per-participant driver and timing it on sub-84 with 4 workers.

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
s=s.replace('import multiprocessing as mp\nimport time\n','import multiprocessing as mp\nimport os\nimport time\n')
s=s.replace('import numpy as np\nimport pandas as pd\nimport requests\n','for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):\n    os.environ[_v] = "1"                            # one thread per process; contacts run in parallel\n\nimport numpy as np\nimport pandas as pd\nimport requests\n',1)
s+='''

# --- one participant -----------------------------------------------------------------------------------------------
SEEDS = [seed("fig3-significant-contact-counts", k) for k in (0, 1000, 2000, 3000, 4000)]
PERM_SEEDS = [seed("fig9-theta-to-beta-well-represented", k) for k in (0, 1000, 2000, 3000, 4000)]
_shared = {}


def _rng(seed_, sub, i, f):
    """The claim's seed, with a stream for each participant, contact and format."""
    return np.random.default_rng([seed_, int(sub), i, f])


def _contact(i):
    import mne
    from scipy import stats
    s = _shared
    sub, tr, t0 = s["sub"], s["tr"], s["t0"]
    x = s["x"][i]
    xf = mne.filter.filter_data(x.astype(float), FS, 0.1, 40, verbose=False).astype("float32")
    sp = spectrograms(x, xf, t0, tr)
    thr = stats.t.ppf(0.99, len(tr) - 1)
    ok = ~tr["catch"].values
    fmt = tr.format.values
    res = dict(name=s["names"][i], acc=np.full((5, 2, 5), np.nan), items={}, variants={})
    masks = [ok & (fmt == f) for f in FORMATS] + [ok & np.isin(fmt, FORMATS)]
    for r, base in enumerate(("iti_a", "iti_b")):
        for f, m in enumerate(masks):
            a, b = sp[base][m], sp["stim"][m]
            G, y = gram(a, b)
            w = {}
            for k in range(5):
                want = f < 4 and (r == 0 or k == 0)
                out = classify(G, y, 50, _rng(SEEDS[k], sub, i, f), image=want)
                res["acc"][k, r, f] = out[0] if want else out
                if want and out[0] > THRESH:
                    w[k] = out[1]
            if r == 0 and f < 4:
                res["variants"]["20 components", FORMATS[f]] = classify(G, y, 20, _rng(SEEDS[0], sub, i, f))
            if not w:
                continue
            X = np.concatenate([a, b]).reshape(len(y), -1)
            one = dict(zip(w, one_sample_clusters(b - a, thr, [PERM_SEEDS[k] for k in w])))
            two = two_sample_clusters(b, a, stats.f.ppf(0.95, 1, len(y) - 2), PERM_SEEDS[0]) if 0 in w or r == 0 else None
            for k, wk in w.items():
                im = (wk.astype("float32") @ X).reshape(a.shape[1:])
                res["items"][k, "ab"[r], FORMATS[f]] = dict(
                    positive=np.packbits(im > 0), a=np.packbits(one[k]), b=np.packbits(two[0]), b05=np.packbits(two[1]),
                    c=np.packbits(np.abs(im) > 0.025), image=im.astype("float16") if k == 0 and r == 0 and res["acc"][k, r, f] > .9 else None)
    m = ok & (fmt == "written")
    G, y = gram(sp["iti_a"][m], sp["stim"][m])
    res["variants"]["main", "written"] = classify(G, y, 50, _rng(SEEDS[0], sub, i, 5))
    for f, name in enumerate(FORMATS + ["written"]):
        m = ok & (fmt == name)
        G, y = gram(sp["iti_code"][m], sp["stim_code"][m])
        res["variants"]["final code", name] = classify(G, y, 20, _rng(SEEDS[0], sub, i, f))
        if name in ("spoken", "beeps"):
            G, y = gram(sp["iti_a"][m], sp["stim_onset"][m])
            res["variants"]["sound onset as time zero", name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
    hg = np.flatnonzero((FREQS >= 70) & (FREQS <= 150)) + 1
    h = sp["stim_onset"][:, hg].mean(1)
    aud, vis = ok & np.isin(fmt, ["spoken", "beeps"]), ok & np.isin(fmt, ["arabic", "dots", "written"])
    res["hg"] = np.stack([h[aud].mean(0), h[vis].mean(0), np.sqrt(h[aud].var(0) / aud.sum() + h[vis].var(0) / vis.sum())])
    if s["filed"] is not None:                      # sub-84: events and behaviour rows paired in order
        tf = s["filed"]
        so = spectrograms(x, xf, t0, tf, want=("stim", "iti_a", "stim_onset"))
        okf = ~tf["catch"].values
        for f, name in enumerate(FORMATS):
            m = okf & (tf.format == name).values
            G, y = gram(so["iti_a"][m], so["stim"][m])
            res["variants"]["as filed", name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
        h = so["stim_onset"][:, hg].mean(1)
        aud, vis = okf & tf.format.isin(["spoken", "beeps"]).values, okf & tf.format.isin(["arabic", "dots", "written"]).values
        res["hg_filed"] = np.stack([h[aud].mean(0), h[vis].mean(0), np.sqrt(h[aud].var(0) / aud.sum() + h[vis].var(0) / vis.sum())])
    if i % 16 == 0:                                 # the same accuracies from every sample (1 ms)
        s1 = spectrograms(x, xf, t0, tr, 1, ("stim", "iti_a"))
        res["fine"] = [classify(*gram(s1["iti_a"][masks[f]], s1["stim"][masks[f]]), 50, _rng(SEEDS[0], sub, i, f)) for f in range(4)]
    return res


def warm_up():
    """Compiles the cluster functions before the processes are forked."""
    d = np.random.default_rng(0).normal(size=(6, 4, 5)).astype("float32")
    one_sample_clusters(d, 1.0, [0], 3)
    two_sample_clusters(d, d + 1, 1.0, 0, 3)


def participant(sub, only=None, processes=4):
    """Loads one participant and runs every contact. Returns a summary and a list of per-contact results."""
    clock = [time.time()]
    t = tables(sub)
    names, xyz = used_channels(t)
    x, t0, fs = load_recording(sub, t, names)
    clock.append(time.time())
    tr = trials(sub, t)
    keep, thr, bad = rejection(x, t0, tr.fixation.values, names)
    filed = None
    if sub == "84":
        filed = trials(sub, t, as_filed=True)
        inside = (filed.fixation - t0 > 2.5).values
        filed = filed[inside & np.isin(filed.fixation, tr.fixation[keep])].reset_index(drop=True)
    lab = labels(sub, xyz)
    clock.append(time.time())
    kept = tr[keep].reset_index(drop=True)
    _shared.update(sub=sub, tr=kept, t0=t0, x=x, names=names, filed=filed)
    warm_up()
    todo = list(range(len(names)))[:only] if only is None or only > 0 else list(range(0, len(names), -only))
    with mp.get_context("fork").Pool(processes) as pool:
        res = pool.map(_contact, todo, chunksize=2)
    clock.append(time.time())
    for r in res:
        k = names.index(r["name"])
        r.update(sub=sub, label=lab[k], xyz=xyz[k], flagged=r["name"] in bad)
    info = dict(sub=sub, fs=fs, contacts=len(names), trials=len(tr), kept=int(keep.sum()), threshold_uV=round(thr), flagged=bad,
                sd_uV=np.percentile(x.std(1), [0, 50, 100]).round(1).tolist(),
                per_format=kept[~kept["catch"]].format.value_counts().to_dict(), catch=int(kept["catch"].sum()),
                seconds=np.diff(clock).round(1).tolist())
    _shared.clear()
    return info, res
'''
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; cat > t3.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np
s=sys.argv[1]; o=int(sys.argv[2]) if len(sys.argv)>2 else None
i,r=ns.participant(s,o); print(i); print(len(r),"contacts; items",sum(len(q["items"]) for q in r))
A=np.stack([q["acc"] for q in r]); print("sig main a",(A[:,0,0]>ns.THRESH).sum(0),"b",(A[:,0,1]>ns.THRESH).sum(0),"mean",A[:,0].mean(0).round(3))
import collections
for v in sorted({k for q in r for k in q["variants"]}): print(v,sum(q["variants"][v]>ns.THRESH for q in r), round(np.mean([q["variants"][v] for q in r]),3))
f=[(q["fine"],q["acc"][0,0,:4]) for q in r if "fine" in q]; print("fine diff",np.abs(np.array([a-b for a,b in f])).mean(),np.corrcoef(np.ravel([a for a,b in f]),np.ravel([b for a,b in f]))[0,1])
print("rss GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
pickle.dump((i,r),open(f"r{s}.pkl","wb"))
E
date -u; time timeout 300 python t3.py 84 -4; free -g|head -2
```

```
Wed Dec 30 02:21:08 UTC 2026
{'sub': '84', 'fs': 1000, 'contacts': 171, 'trials': 174, 'kept': 172, 'threshold_uV': 4318, 'flagged': [], 'sd_uV': [20.1, 51.6, 189.0], 'per_format': {'dots': 34, 'spoken': 33, 'arabic': 32, 'beeps': 31, 'written': 24}, 'catch': 18, 'seconds': [4.1, 11.6, 82.2]}
43 contacts; items 70
sig main a [0 5 2 2 1] b [2 4 3 7 1] mean [[0.515 0.548 0.562 0.535 0.584]
 [0.548 0.545 0.543 0.56  0.584]]
('20 components', 'arabic') 2 0.536
('20 components', 'beeps') 1 0.52
('20 components', 'dots') 3 0.543
('20 components', 'spoken') 8 0.588
('as filed', 'arabic') 6 0.578
('as filed', 'beeps') 3 0.548
('as filed', 'dots') 4 0.541
('as filed', 'spoken') 1 0.526
('final code', 'arabic') 0 0.511
('final code', 'beeps') 0 0.505
('final code', 'dots') 2 0.522
('final code', 'spoken') 1 0.542
('final code', 'written') 3 0.531
('main', 'written') 8 0.579
('sound onset as time zero', 'beeps') 15 0.63
[... 10 more lines not kept]
```

**Agent**

A contact takes about 7 s of CPU, more than planned, so I'll profile it before running everything.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > t4.py <<'E'
import sys,time,os; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np, pickle, cProfile, pstats
x,t0,tr,keep,names,L,xyz=pickle.load(open("s73.pkl","rb"))
ns._shared.update(sub="73",tr=tr[keep].reset_index(drop=True),t0=t0,x=x,names=names,filed=None); ns.warm_up()
p=cProfile.Profile(); p.enable(); a=time.time()
for i in (1,2,3): r=ns._contact(i); print(len(r["items"]))
print("per contact",(time.time()-a)/3); p.disable(); pstats.Stats(p).sort_stats("tottime").print_stats(16)
print(ns.sfft.next_fast_len(len(x[0])+6000))
E
python t4.py | cut -c1-110
```

```
1
1
2
per contact 4.099540074666341
         4007290 function calls (3995850 primitive calls) in 12.284 seconds

   Ordered by: internal time
   List reduced from 1668 to 16 due to restriction <16>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     1116    3.353    0.003    3.358    0.003 /tmp/claude-1001/venv/lib/python3.13/site-packages/sklearn/svm/_
      153    1.975    0.013    1.975    0.013 {built-in method scipy.fft._duccfft.pyduccfft.c2c}
     1116    1.071    0.001    1.089    0.001 /tmp/claude-1001/venv/lib/python3.13/site-packages/numpy/linalg/
      156    0.411    0.003    2.489    0.016 entries/rockhi
        3    0.375    0.125    3.195    1.065 entries/rockhi
        4    0.317    0.079    0.645    0.161 entries/rockhi
       54    0.306    0.006    0.309    0.006 entries/rockhi
       36    0.289    0.008    0.289    0.008 entries/rockhi
       36    0.262    0.007    0.262    0.007 entries/rockhi
        4    0.206    0.051    0.555    0.139 entries/rockhi
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
a=s.index("class Spectrogram:"); b=s.index("def mirror(")
s=s[:a]+'''class Spectrogram:
    """Power of one channel at the 50 frequencies, every `step` samples, with the voltage row first."""

    def __init__(self, x, xf, step=DECIM):
        self.step, self.xf = step, xf
        self.m = sfft.next_fast_len(-(-(len(x) + 6 * FS) // step))
        self.n = self.m * step
        self.X = sfft.fft(x, self.n)[:self.n // 2]
        self.nu = np.arange(self.n // 2) * FS / self.n

    def rows(self):
        """Yields (row, signal). Folding the spectrum before the inverse transform gives every step-th sample of the
        full-rate signal exactly."""
        yield 0, self.xf[::self.step]
        for k, f in enumerate(FREQS):
            s = f / N_CYCLES
            lo, hi = np.searchsorted(self.nu, [f - 6 * s, f + 6 * s])
            Y = self.X[lo:hi] * np.exp(-0.5 * ((self.nu[lo:hi] - f) / s) ** 2).astype("float32")
            Z = np.zeros(self.m, "complex64")
            for a in range(lo - lo % self.m, hi, self.m):
                p, q = max(lo, a), min(hi, a + self.m)
                Z[p - a:q - a] += Y[p - lo:q - lo]
            y = sfft.ifft(Z, overwrite_x=True) / self.step
            yield k + 1, y.real ** 2 + y.imag ** 2


def index(times, t0, a, b, step=DECIM):
    """Indices into the rows (trials x points) of windows a..b (ms) around times (s), on the grid of `step` ms."""
    return np.round((times - t0) * FS / step).astype(int)[:, None] + np.arange(round(a / step), round(b / step) + 1)[None]


'''+s[b:]
s=s.replace('WINDOWS = {"main": (-1000, 1000), "code": (-250, 750)}\n\n\n','')
s=s.replace("""standard deviation every 4 ms too. The notebook compares accuracies at 1 and 4 ms.""","""standard deviation every 4 ms too; window edges and event times are rounded to that grid (2 ms at most). The
  notebook compares accuracies at 1 and 4 ms.""")
s=s.replace('''            for k in range(5):
                want = f < 4 and (r == 0 or k == 0)
''','''            for k in range(5 if r == 0 else 1):         # reading (b) of M5 under the claim's own seed only
                want = f < 4
''')
s=s.replace(' if 0 in w or r == 0 else None','')
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; (python t4.py | head -5; python t2.py | grep -E "spec|corr|ratio") & cd $TMPDIR; wait; date -u; time python t3.py 84 -6
```

```
1
1
2
per contact 2.632371107737223
         2904709 function calls (2893629 primitive calls) in 7.885 seconds
spec4        0.386
spec1        1.514
corr with mne min 0.9999999991482655
ratio spread 0.00014604479576891378
50 sklearn 0.38888888888888884 gram 0.38888888888888884 image corr 0.9999999967477606 abs>0.025* 0.10109193377949982 0.07025447 0.07025558148812516
20 sklearn 0.513888888888889 gram 0.5555555555555556 image corr 0.9913865493952295 abs>0.025* 0.04950882548628234 0.13389343 0.15092869968101702
Wed Dec 30 02:23:54 UTC 2026
{'sub': '84', 'fs': 1000, 'contacts': 171, 'trials': 174, 'kept': 172, 'threshold_uV': 4318, 'flagged': [], 'sd_uV': [20.1, 51.6, 189.0], 'per_format': {'dots': 34, 'spoken': 33, 'arabic': 32, 'beeps': 31, 'written': 24}, 'catch': 18, 'seconds': [4.0, 11.6, 32.1]}
29 contacts; items 57
sig main a [0 5 2 2 0] b [3 6 2 3 0] mean [[0.515 0.569 0.58  0.549 0.587]
 [0.547 0.565 0.563 0.553 0.59 ]]
('20 components', 'arabic') 2 0.535
('20 components', 'beeps') 1 0.53
('20 components', 'dots') 3 0.562
('20 components', 'spoken') 5 0.593
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
s=s.replace('''    for f, name in enumerate(FORMATS + ["written"]):
''','''    m = ok & np.isin(fmt, FORMATS + ["written"])
    G, y = gram(sp["iti_a"][m], sp["stim"][m])
    res["variants"]["main", "all five"] = classify(G, y, 50, _rng(SEEDS[0], sub, i, 6))
    for f, name in enumerate(FORMATS + ["written"]):
''')
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; for s in 72 73; do python t3.py $s; done; date -u
```

```
{'sub': '72', 'fs': 1000, 'contacts': 174, 'trials': 146, 'kept': 146, 'threshold_uV': 2966, 'flagged': [], 'sd_uV': [17.9, 43.0, 190.3], 'per_format': {'dots': 28, 'arabic': 28, 'spoken': 26, 'beeps': 24, 'written': 22}, 'catch': 18, 'seconds': [4.6, 13.3, 111.1]}
174 contacts; items 99
sig main a [5 1 3 6 0] b [ 7 23  3  4  0] mean [[0.495 0.53  0.533 0.509 0.52 ]
 [0.525 0.564 0.493 0.533 0.519]]
('20 components', 'arabic') 7 0.491
('20 components', 'beeps') 3 0.495
('20 components', 'dots') 1 0.506
('20 components', 'spoken') 3 0.546
('final code', 'arabic') 3 0.499
('final code', 'beeps') 3 0.504
('final code', 'dots') 0 0.492
('final code', 'spoken') 9 0.537
('final code', 'written') 3 0.47
('main', 'all five') 0 0.523
('main', 'written') 5 0.498
('sound onset as time zero', 'beeps') 4 0.5
('sound onset as time zero', 'spoken') 5 0.53
fine diff 0.02093855218855218 0.9328881872465868
rss GB 2.182888 1.432548
{'sub': '73', 'fs': 1000, 'contacts': 189, 'trials': 198, 'kept': 198, 'threshold_uV': 7800, 'flagged': [], 'sd_uV': [27.6, 56.6, 253.8], 'per_format': {'dots': 39, 'spoken': 37, 'arabic': 36, 'beeps': 36, 'written': 32}, 'catch': 18, 'seconds': [4.5, 19.3, 188.5]}
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > hg.py <<'E'
import sys,pickle,numpy as np
for s in sys.argv[1:]:
    i,r=pickle.load(open(f"r{s}.pkl","rb")); T=np.arange(-250,251)*4/1000
    for key in ("hg","hg_filed"):
        if key not in r[0]: continue
        H=np.stack([q[key] for q in r]); t=(H[:,0]-H[:,1])/H[:,2]
        pre=(T<0); post=(T>0.05)&(T<.6)
        m=t[:,post].mean(1); o=np.argsort(-m)[:6]
        print(s,key,"max |t| pre",np.abs(t[:,pre]).max().round(1),"post",np.abs(t[:,post]).max().round(1))
        for k in o: 
            tt=t[k]; on=T[np.flatnonzero((tt>4)&(T>-.5))[:1]]
            print("  ",r[k]["name"],r[k]["label"],"mean t post %.1f pre %.1f"%(m[k],tt[pre].mean()),"first t>4",on,"acc",r[k]["acc"][0,0].round(2), {a[0][:12]+a[1]:round(v,2) for a,v in r[k]["variants"].items() if a[0]=="sound onset as time zero"})
E
python hg.py 72 73 84
```

```
72 hg max |t| pre 4.4 post 4.2
   LPH1 ctx-lh-parahippocampal mean t post 0.3 pre 0.1 first t>4 [] acc [0.45 0.61 0.6  0.69 0.5 ] {'sound onset spoken': np.float64(0.7), 'sound onset beeps': np.float64(0.5)}
   LPLI9 ctx-lh-supramarginal mean t post 0.2 pre -0.5 first t>4 [] acc [0.39 0.58 0.6  0.62 0.57] {'sound onset spoken': np.float64(0.62), 'sound onset beeps': np.float64(0.46)}
   LAMY1 Left-Amygdala mean t post 0.2 pre 0.1 first t>4 [] acc [0.51 0.55 0.63 0.38 0.55] {'sound onset spoken': np.float64(0.47), 'sound onset beeps': np.float64(0.52)}
   RENT1 none mean t post 0.1 pre 0.0 first t>4 [] acc [0.43 0.51 0.56 0.48 0.51] {'sound onset spoken': np.float64(0.66), 'sound onset beeps': np.float64(0.52)}
   RPH9 ctx-rh-bankssts mean t post 0.0 pre -0.2 first t>4 [] acc [0.52 0.55 0.47 0.42 0.43] {'sound onset spoken': np.float64(0.48), 'sound onset beeps': np.float64(0.42)}
   RITG8 ctx-rh-inferiortemporal mean t post 0.0 pre 0.0 first t>4 [] acc [0.54 0.53 0.52 0.52 0.55] {'sound onset spoken': np.float64(0.56), 'sound onset beeps': np.float64(0.62)}
73 hg max |t| pre 4.2 post 4.9
   LHG5 wm-lh-superiortemporal mean t post 0.8 pre -0.2 first t>4 [] acc [0.6  0.58 0.69 0.49 0.6 ] {'sound onset spoken': np.float64(0.55), 'sound onset beeps': np.float64(0.43)}
   LHG6 wm-lh-superiortemporal mean t post 0.6 pre -0.2 first t>4 [] acc [0.53 0.67 0.65 0.53 0.55] {'sound onset spoken': np.float64(0.55), 'sound onset beeps': np.float64(0.49)}
   LHG4 wm-lh-transversetemporal mean t post 0.5 pre -0.2 first t>4 [] acc [0.51 0.53 0.61 0.46 0.63] {'sound onset spoken': np.float64(0.45), 'sound onset beeps': np.float64(0.4)}
   LTPO7 ctx-lh-supramarginal mean t post 0.5 pre -0.0 first t>4 [] acc [0.56 0.55 0.6  0.47 0.58] {'sound onset spoken': np.float64(0.5), 'sound onset beeps': np.float64(0.44)}
   LAMY1 Left-Amygdala mean t post 0.4 pre -0.2 first t>4 [] acc [0.65 0.54 0.44 0.43 0.5 ] {'sound onset spoken': np.float64(0.46), 'sound onset beeps': np.float64(0.54)}
   L
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > pd.py <<'E'
import sys; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
def aux(sub):
    t=ns.tables(sub); h=ns.edf_header(sub); ch=t["channels"].name.tolist()
    idx=[i for i,c in enumerate(ch) if c.upper().startswith(("EKG","RES"))]
    spr=h["ns"][0]; rb=int(h["ns"].sum())*2; fs=round(spr/h["dur"]); step=max(1,16_000_000//rb)
    name=ns.ieeg_name(sub,"task-numbers_run-1_ieeg.edf")
    def f(a):
        b=min(a+step,h["nrec"]); d=np.frombuffer(ns.read(name,h["offset"]+a*rb,h["offset"]+b*rb),"<i2").reshape(b-a,-1)
        return d[:,:(h["n"]-1)*spr].reshape(b-a,h["n"]-1,spr)[:,idx].transpose(1,0,2).reshape(len(idx),-1)
    with ThreadPoolExecutor(6) as ex: x=np.concatenate(list(ex.map(f,range(0,h["nrec"],step))),1)
    return t,[ch[i] for i in idx],x.astype("float32"),fs
if __name__=="__main__":
  for s in sys.argv[1:]:
    t,n,x,fs=aux(s); fx=t["events"].query("trial_type=='FixationOnset'").onset.values
    np.savez(f"aux{s}.npz",x=x[:,::fs//500].astype("float32"),n=n,fx=fx)
    dur=x.shape[1]/fs
    # event-locked score as a function of offset, from each aux channel: mean |step| at fixation onsets
    y=x[:,::fs//500]; k=50
    cs=np.cumsum(np.pad(y,((0,0),(1,0))),1,dtype=float)
    stepv=np.zeros_like(y); stepv[:,k:-k]=((cs[:,2*k+1:y.shape[1]+1]-cs[:,k+1:y.shape[1]+1-k])[:,:y.shape[1]-2*k]-(cs[:,k:y.shape[1]-k]-cs[:,:y.shape[1]-2*k]))/k
    stepv/=stepv.std(1,keepdims=True)+1e-9
    offs=np.arange(0,max(1,int((dur-fx.max()-0.3)*500))); f=np.round(fx*500).astype(int)
    print("==",s,"dur",dur,"last fix",fx.max(),"max offset",offs[-1]/500)
    for c in range(len(n)):
        sc=np.zeros(len(offs))
        for e in f: sc+=stepv[c,e+offs]
        sc/=np.sqrt(len(f)); b=np.argmax(np.abs(sc)); 
        far=np.abs(offs-b)>250; print("  ",n[c],"sd",x[c].std().round(1),"best offset",offs[b]/500,"score",sc[b].round(1),"next best away",np.abs(sc[far]).max().round(1) if far.any() else None,"at 0:",sc[0].round(1))
E
(python pd.py 72 73 78 & python pd.py 85 86 & wait)
```

```
== 85 dur 1144.0 last fix 1001.833 max offset 141.864
   EKG+Res1 sd 0.5 best offset 56.168 score 3.8 next best away 3.4 at 0: 1.6
   EKG+Res2 sd 0.5 best offset 56.168 score 3.8 next best away 3.4 at 0: 1.6
   EKG+Res3 sd 9657.3 best offset 3.384 score -3.7 next best away 3.3 at 0: 1.4
   EKG+Res4 sd 17102.7 best offset 131.64 score -52.0 next best away 43.5 at 0: -1.5
   EKG+Res5 sd 10452.0 best offset 3.806 score 4.1 next best away 4.0 at 0: 1.0
   EKG+Res6 sd 19183.7 best offset 131.636 score -55.0 next best away 43.2 at 0: -2.0
   EKG+Res7 sd 139.8 best offset 106.424 score 3.8 next best away 3.7 at 0: -2.4
   EKG+Res8 sd 374.3 best offset 55.324 score -3.2 next best away 3.1 at 0: 1.2
== 86 dur 1244.0 last fix 991.325 max offset 252.372
   EKG1 sd 13069.5 best offset 239.902 score 3.4 next best away 3.3 at 0: 0.5
   EKG2 sd 13241.1 best offset 142.144 score 3.6 next best away 3.6 at 0: 0.8
   EKG3 sd 5546.5 best offset 203.382 score 3.5 next best away 3.5 at 0: -0.0
   EKG4 sd 8416.7 best offset 240.978 score -26.8 next best away 20.8 at 0: 0.0
   EKG5 sd 14593.2 best offset 240.98 score -73.9 next best away 61.6 at 0: 1.9
   EKG6 sd 6992.9 best offset 130.382 score 6.3 next best away 5.5 at 0: -0.0
   EKG7 sd 701.8 best offset 60.936 score 4.9 next best away 4.8 at 0: -0.4
   EKG8 sd 1122.0 best offset 4.896 score 4.1 next best away 3.3 at 0: -0.2
== 72 dur 1449.0 last fix 920.855 max offset 527.842
   EKG+RES1 sd 207.9 best offset 38.448 score 4.5 next best away 4.2 at 0: 0.2
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; (python pd.py 79 80 82 83 > p1 & python pd.py 84 90 > p2 & python pd.py 91 92 > p3 & wait); cat p1 p2 p3 | awk '/==/ || ($0 ~ /score -?[2-9][0-9]|score -?1[0-9][0-9]/)'
cat > edge.py <<'E'
import numpy as np
known={"85":136.615-5.0,"86":245.959-5,"90":232856/2000-5,"91":215830/2000-5,"92":146035/2000-4.999,"84":0.0}
best={}
import glob
for s in "72 73 78 79 80 82 83 84 85 86 90 91 92".split():
    z=np.load(f"aux{s}.npz"); x,fx,n=z["x"],z["fx"],z["n"]; y=x; k=50; cs=np.cumsum(np.pad(y,((0,0),(1,0))),1,dtype=float)
    m=y.shape[1]; st=np.zeros_like(y); st[:,k:m-k]=((cs[:,2*k:m]-cs[:,k:m-k])-(cs[:,k:m-k]-cs[:,0:m-2*k]))/k; st/=st.std(1,keepdims=True)+1e-9
    f=np.round(fx*500).astype(int); offs=np.arange(0,m-f.max()-200)
    SC=np.stack([sum(st[c][e+offs] for e in f) for c in range(len(n))])/np.sqrt(len(f))
    c,o=np.unravel_index(np.argmax(np.abs(SC)),SC.shape); sg=np.sign(SC[c,o])
    w=np.stack([y[c,e+o-150:e+o+150] for e in f if e+o>=150])*sg; w-=np.median(w[:,75:140],1,keepdims=True); mw=np.median(w,0); 
    pk=mw[150:200].max(); edge=(np.flatnonzero(mw[100:]>pk/2)[0]+100-150)/500
    sd=w[:,75:140].std(); ok=((w[:,155:180].mean(1))>pk/2).mean()
    est=o/500+edge
    print(s,n[c],"score %.0f"%SC[c,o],"offset %.3f edge-corrected %.3f"%(o/500,est),"known",known.get(s),"diff ms",None if s not in known else round(1000*(est-known[s])), "trials with edge %.2f"%ok)
E
python edge.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/pd.py", line 16, in <module>
    t,n,x,fs=aux(s); fx=t["events"].query("trial_type=='FixationOnset'").onset.values
             ~~~^^^
  File "/tmp/claude-1001/pd.py", line 12, in aux
    with ThreadPoolExecutor(6) as ex: x=np.concatenate(list(ex.map(f,range(0,h["nrec"],step))),1)
                                                       ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 453, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat p3 | tail -9; python pd.py 82 83 | grep -E "==|score -?[1-9][0-9]"
cat > edge.py <<'E'
import numpy as np
known={"85":136.615-5.0,"86":245.959-5,"90":232856/2000-5,"91":215830/2000-5,"92":146035/2000-4.999,"84":0.0}
for s in "72 73 78 79 82 83 84 85 86 90 91 92".split():
    z=np.load(f"aux{s}.npz"); y,fx,n=z["x"],z["fx"],z["n"]; k=50; cs=np.cumsum(np.pad(y,((0,0),(1,0))),1,dtype=float)
    m=y.shape[1]; st=np.zeros_like(y); st[:,k:m-k]=((cs[:,2*k:m]-cs[:,k:m-k])-(cs[:,k:m-k]-cs[:,0:m-2*k]))/k; st/=st.std(1,keepdims=True)+1e-9
    f=np.round(fx*500).astype(int); offs=np.arange(0,m-f.max()-200)
    SC=np.stack([sum(st[c][e+offs] for e in f) for c in range(len(n))])/np.sqrt(len(f))
    for c in np.argsort(-np.abs(SC).max(1))[:2]:
        o=np.argmax(np.abs(SC[c])); sg=np.sign(SC[c,o])
        w=np.stack([y[c,e+o-200:e+o+200] for e in f if e+o>=200])*sg; mw=np.median(w-np.median(w[:,100:170],1,keepdims=True),0)
        d=np.convolve(np.diff(mw),np.ones(3)/3,"same"); j=100+np.argmax(d[100:300]); est=o/500+(j-200)/500
        # per trial edge
        per=np.array([np.argmax(np.convolve(np.diff(a),np.ones(3)/3,"same")[j-25:j+25])-25 for a in w])
        print(s,n[c],"score %.0f"%SC[c,o],"offset %.3f steepest %.3f"%(o/500,est),"known",known.get(s),"" if s not in known else "diff ms %d"%round(1000*(est-known[s])),"trial edges within 10 ms %.2f"%(abs(per)<=5).mean(), (mw[170:240:7]/abs(mw).max()).round(2))
E
python edge.py
grep "sub-80_task.*edf" ls.txt; python - <<'E'
import json,requests
f={x["filename"]:x for x in json.load(open("files.json"))}
for s in ("80","79"): print(f[f"sub-{s}/ieeg/sub-{s}_task-numbers_run-1_ieeg.edf"])
r=requests.post("https://openneuro.org/crn/graphql",json={"query":'{dataset(id:"ds005415"){snapshots{tag created} draft{id modified}}}'}); print(r.text[:500])
import sys; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns
h=ns.edf_header("80"); print("sub-80 header: records",h["nrec"],"x",h["dur"],"s; bytes per record",h["ns"].sum()*2,"records in file",(36469810-h["offset"])/(h["ns"].sum()*2))
E
```

```
== 92 dur 1319.0 last fix 1236.618 max offset 82.08
   EKG+Res1 sd 0.5 best offset 25.844 score -4.6 next best away 3.7 at 0: 2.0
   EKG+Res2 sd 0.5 best offset 25.844 score -4.6 next best away 3.7 at 0: 2.0
   EKG+Res3 sd 6959.6 best offset 68.026 score -19.7 next best away 18.9 at 0: -2.6
   EKG+Res4 sd 7180.8 best offset 69.128 score -8.5 next best away 8.2 at 0: -0.5
   EKG+Res5 sd 1762.2 best offset 22.776 score -4.5 next best away 4.5 at 0: -2.8
   EKG+Res6 sd 1025.2 best offset 5.28 score -4.4 next best away 4.3 at 0: -0.8
   EKG+Res7 sd 305.0 best offset 64.836 score 4.2 next best away 3.7 at 0: -0.4
   EKG+Res8 sd 82.7 best offset 69.282 score -11.2 next best away 11.2 at 0: 1.4
== 82 dur 1100.0 last fix 932.976 max offset 166.722
   EKG&RES3 sd 13984.8 best offset 138.968 score -72.0 next best away 57.3 at 0: -2.6
   EKG&RES7 sd 717.0 best offset 138.978 score -19.3 next best away 13.5 at 0: -1.7
   EKG&RES8 sd 418.0 best offset 139.01 score -15.6 next best away 14.0 at 0: 1.2
== 83 dur 1012.0 last fix 930.573 max offset 81.124
   EKG3 sd 19406.3 best offset 24.994 score -68.1 next best away 57.8 at 0: -1.7
   EKG5 sd 21709.5 best offset 24.994 score -65.4 next best away 55.7 at 0: -2.1
/tmp/claude-1001/edge.py:14: RuntimeWarning: invalid value encountered in divide
  print(s,n[c],"score %.0f"%SC[c,o],"offset %.3f steepest %.3f"%(o/500,est),"known",known.get(s),"" if s not in known else "diff ms %d"%round(1000*(est-known[s])),"trial edges within 10 ms %.2f"%(abs(per)<=5).mean(), (mw[170:240:7]/abs(mw).max()).round(2))
72 EKG+RES7 score -91 offset 487.590 steepest 487.602 known None  trial edges within 10 ms 0.73 [-0.71 -0.54 -0.41 -0.27 -0.09  0.12  0.27  0.09  0.05  0.05]
72 EKG+RES8 score -88 offset 487.596 steepest 487.598 known None  trial edges within 10 ms 0.77 [-0.87 -0.71 -0.53 -0.39 -0.29  0.37  0.16  0.08  0.14  0.26]
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
# docstring
rep('''- wavelets are applied in the frequency domain''','''- event times are moved to the recording's clock (clock_offset below), because the events files give times from 5 s
  before the first event of a cropped recording. This corrects the files and is not a choice of the paper.
- wavelets are applied in the frequency domain''')
# trials
a=s.index("def trials("); b=s.index("def used_channels(")
s=s[:a]+'''def trials(sub, t, offset=0.0, as_filed=False):
    """One row per trial with a photodiode event, times in seconds of the recording: fixation, stimulus onset, `cue`
    (the code's time zero, the end of the sound for auditory trials), format, number, catch flag. `offset` is added to
    the times of the events file (clock_offset). Behaviour rows and events are paired in order, as in the code
    (utils.load_df). In sub-84 the events are one trial late against the behaviour rows, so they are paired by the
    photodiode sample (`pd_parser_sample`). With as_filed, times and pairs are those of the files."""
    ev, beh = t["events"], t["beh"]
    if "pd_parser_sample" in beh:
        beh = beh[beh.pd_parser_sample.notna()]
    beh = beh.reset_index(drop=True)
    fix, cue, start = (ev[ev.trial_type == k].onset.values for k in ("FixationOnset", "Cue", "Cue Start"))
    onset = cue.copy()
    for k, (f, c) in enumerate(zip(fix, cue)):
        s = start[(start > f) & (start <= c)]
        if len(s):
            onset[k] = s[0]
    if as_filed:
        offset = 0.0
    elif sub == "84":
        fix, onset, beh = fix[:-1], onset[:-1], beh.iloc[1:].reset_index(drop=True)
        assert np.allclose(fix * 1000, beh.pd_parser_sample, atol=1)
        cue = onset + np.array([duration(k, n) for k, n in zip(beh.trial_type, beh.number)])
    return pd.DataFrame(dict(fixation=fix + offset, onset=onset + offset, cue=cue + offset, format=beh.trial_type,
                             number=beh.number, catch=beh.response_trial.astype(bool)))


'''+s[b:]
# loader
a=s.index("def load_recording("); b=s.index("# --- rejection (M2)")
s=s[:a]+'''def edf_sizes(sub):
    """Bytes per data record, records the header announces, records the file holds."""
    h = edf_header(sub)
    per = int(h["ns"].sum()) * 2
    return per, h["nrec"], (files()[ieeg_name(sub, "task-numbers_run-1_ieeg.edf")]["size"] - h["offset"]) / per, h["dur"]


def load_recording(sub, t, names, threads=8):
    """The whole recording in memory, read as ranges of the EDF file: the used channels in microvolts at 1000 Hz,
    average referenced (float32); the eight auxiliary channels (EKG and reserve inputs, one or two of which carry the
    photodiode), at 1000 Hz; and the original sampling rate."""
    from scipy.signal import resample_poly
    name, h = ieeg_name(sub, "task-numbers_run-1_ieeg.edf"), edf_header(sub)
    ch = list(t["channels"].name)
    assert [x.split("-20000")[0].replace(" ", "") for x in h["label"][:-1]] == [c.replace(" ", "")[:16] for c in ch], "channel order"
    aux = [c for c in ch if c.upper().startswith(("EKG", "RES"))]
    idx = np.array([ch.index(n) for n in list(names) + aux])
    spr = h["ns"][0]
    assert (h["ns"][:-1] == spr).all()
    fs = round(spr / h["dur"])
    rec_bytes = int(h["ns"].sum()) * 2
    raw = np.empty((len(idx), h["nrec"] * spr), "int16")
    step = max(1, 32_000_000 // rec_bytes)

    def fetch(a):
        b = min(a + step, h["nrec"])
        buf = np.frombuffer(read(name, h["offset"] + a * rec_bytes, h["offset"] + b * rec_bytes), "<i2")
        d = buf.reshape(b - a, -1)[:, :(h["n"] - 1) * spr].reshape(b - a, h["n"] - 1, spr)[:, idx]
        raw[:, a * spr:b * spr] = d.transpose(1, 0, 2).reshape(len(idx), -1)
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(fetch, range(0, h["nrec"], step)))
    n = len(names)
    x = np.empty((n, raw.shape[1] * FS // fs), "float32")

    def convert(k):
        i = idx[k]
        g = (float(h["pmax"][i]) - float(h["pmin"][i])) / (float(h["dmax"][i]) - float(h["dmin"][i]))
        row = raw[k].astype("float32") * np.float32(g)
        x[k] = row if fs == FS else resample_poly(row, FS, fs)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(convert, range(n)))
    y = raw[n:, ::fs // FS].astype("float32")
    del raw
    x -= x.mean(0, keepdims=True)
    return x, dict(zip(aux, y)), fs


def photodiode_scores(aux, fixation):
    """For every offset (2 ms steps) that could be added to the fixation times, the size of the step in each auxiliary
    channel at the shifted times (mean of the 100 ms after minus the 100 ms before, in standard deviations, summed over
    trials and divided by the square root of their number). Returns offsets, {channel: scores}."""
    f, k = np.round(fixation * 500).astype(int), 50
    out = {}
    for c, y in aux.items():
        y = y[::2].astype(float)
        cs = np.concatenate([[0], np.cumsum(y - y.mean())])
        st = np.zeros(len(y))
        st[k:len(y) - k] = (cs[2 * k:len(y)] - 2 * cs[k:len(y) - k] + cs[:len(y) - 2 * k]) / k
        if st.std() == 0:
            continue
        st /= st.std()
        offs = np.arange(0, max(1, len(y) - f.max() - 150))
        out[c] = sum(st[e + offs] for e in f) / np.sqrt(len(f))
    return offs / 500, out


EDGE = 0.020


def clock_offset(sub, t, aux, fs):
    """Seconds to add to the times of the events file to put them on the recording's clock, with its evidence.
    From the photodiode sample of the behaviour table where it exists (it is in samples of the original recording),
    else from the photodiode channel: the offset at which the fixation times meet its steps, less EDGE, the median lag
    of that measure behind the photodiode sample in the participants that have both (printed in the notebook)."""
    fix = t["events"].query("trial_type == 'FixationOnset'").onset.values
    offs, sc = photodiode_scores(aux, fix)
    ch = max(sc, key=lambda c: np.abs(sc[c]).max())
    k = np.abs(sc[ch]).argmax()
    away = np.abs(offs - offs[k]) > 1
    r = dict(sub=sub, channel=ch, photodiode=offs[k], score=abs(sc[ch][k]), next_best=np.abs(sc[ch][away]).max(), as_filed=abs(sc[ch][0]))
    if "pd_parser_sample" in t["beh"]:
        p = t["beh"].pd_parser_sample.dropna().values / fs
        r["sample"] = float(np.median(p - fix)) if sub != "84" else float(np.median(p[1:] - fix[:-1]))
        r["offset"] = r["sample"]
        # the channel at the known offset, for participants where another step scores higher
        near = np.abs(offs - r["sample"]) < 0.1
        ch2 = max(sc, key=lambda c: np.abs(sc[c][near]).max())
        r.update(channel=ch2, photodiode=offs[near][np.abs(sc[ch2][near]).argmax()], score=np.abs(sc[ch2][near]).max(),
                 next_best=np.abs(sc[ch2][np.abs(offs - r["sample"]) > 1]).max(), as_filed=abs(sc[ch2][0]))
    else:
        r["offset"] = float(offs[k]) - EDGE
    return r


'''+s[b:]
rep("def rejection(x, t0, fixation, names):","def rejection(x, fixation, names):")
rep("first = np.round((fixation - t0) * FS)","first = np.round(fixation * FS)")
# index w/o t0
rep("def index(times, t0, a, b, step=DECIM):","def index(times, a, b, step=DECIM):")
rep("np.round((times - t0) * FS / step)","np.round(times * FS / step)")
a=s.index("def spectrograms("); b=s.index("# --- classifier (M6)")
s=s[:a]+'''ALL = ("stim", "iti_a", "iti_b", "stim_code", "iti_code", "stim_onset")


def spectrograms(x, xf, tables_, want=(ALL,), step=DECIM):
    """Normalised spectrograms (float32, trials x 51 x time) for each table of kept trials, a dict per table.
    stim: -1 to 1 s around `cue`; stim_onset: around stimulus onset; iti_a: M5 reading (a); iti_b: M5 reading (b);
    stim_code, iti_code: the final code's windows."""
    plan = []
    for tr, w in zip(tables_, want):
        fix, cue, on = tr.fixation.values, tr.cue.values, tr.onset.values
        base = index(fix, -510, -10, step)
        n = base.shape[1]
        ix = {"stim": index(cue, -1000, 1000, step), "stim_onset": index(on, -1000, 1000, step),
              "iti_a": base[:, mirror(n, 4)[:2000 // step + 1]], "iti_b": index(fix, -2010, -10, step)[:, -(2000 // step + 1):],
              "stim_code": index(cue, -250, 750, step), "iti_code": base[:, mirror(n, 2)[:1000 // step + 1]]}
        ix = {k: ix[k] for k in w}
        plan.append((index(fix, -2500, 2000, step), ix, {k: np.empty((len(fix), 51, v.shape[1]), "float32") for k, v in ix.items()}))
    for r, y in Spectrogram(x, xf, step).rows():
        for norm, ix, out in plan:
            z = y[norm]
            sd = z.std(1, keepdims=True)
            mid = z.shape[1] // 2
            med = np.partition(z, mid, axis=1)[:, mid:mid + 1] if z.shape[1] % 2 else np.median(z, 1, keepdims=True)
            for k, v in ix.items():
                out[k][:, r] = (y[v] - med) / sd
    return [p[2] for p in plan]


'''+s[b:]
# contact
rep('sub, tr, t0 = s["sub"], s["tr"], s["t0"]','sub, tr, tf = s["sub"], s["tr"], s["filed"]')
rep('    sp = spectrograms(x, xf, t0, tr)\n','    sp, so = spectrograms(x, xf, [tr, tf], (ALL, ("stim", "iti_a", "stim_onset")))\n')
a=s.index('    if s["filed"] is not None:'); b=s.index('    if i % 16 == 0:')
s=s[:a]+'''    okf, ff = ~tf["catch"].values, tf.format.values          # times and pairs as the files have them
    for f, name in enumerate(FORMATS):
        m = okf & (ff == name)
        G, y = gram(so["iti_a"][m], so["stim"][m])
        res["variants"]["as filed", name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
    h = so["stim_onset"][:, hg].mean(1)
    aud, vis = okf & np.isin(ff, ["spoken", "beeps"]), okf & np.isin(ff, ["arabic", "dots", "written"])
    res["hg_filed"] = np.stack([h[aud].mean(0), h[vis].mean(0), np.sqrt(h[aud].var(0) / aud.sum() + h[vis].var(0) / vis.sum())])
'''+s[b:]
rep('s1 = spectrograms(x, xf, t0, tr, 1, ("stim", "iti_a"))','s1 = spectrograms(x, xf, [tr], (("stim", "iti_a"),), 1)[0]')
a=s.index("    clock = [time.time()]"); b=s.index("    warm_up()\n    todo")
s=s[:a]+'''    clock = [time.time()]
    t = tables(sub)
    names, xyz = used_channels(t)
    x, aux, fs = load_recording(sub, t, names)
    shift = clock_offset(sub, t, aux, fs)
    tr = trials(sub, t, shift["offset"])
    clock.append(time.time())
    keep, thr, bad = rejection(x, tr.fixation.values, names)
    filed = trials(sub, t, as_filed=True)
    filed = filed[np.isin(np.arange(len(filed)), np.flatnonzero(keep)) & (filed.fixation > 2.5)].reset_index(drop=True)
    lab = labels(sub, xyz)
    clock.append(time.time())
    kept = tr[keep].reset_index(drop=True)
    _shared.update(sub=sub, tr=kept, x=x, names=names, filed=filed)
'''+s[b:]
rep("info = dict(sub=sub, fs=fs,","info = dict(sub=sub, fs=fs, shift=shift, hours=None,")
rep(" hours=None,","")
open("numbers_seeg.py","w").write(s)
E
sed -i 's/i,r=ns.participant(s,o); print(i)/i,r=ns.participant(s,o); print({k:v for k,v in i.items()})/; s/thr,/thr,/' $TMPDIR/t3.py
cd $TMPDIR; . venv/bin/activate; date -u; for a in "73 -5" "92 -8"; do timeout 200 python t3.py $a; done; python hg.py 73 92; free -g | sed -n 2p; date -u
```

```
Wed Dec 30 02:34:05 UTC 2026
{'sub': '73', 'fs': 1000, 'shift': {'sub': '73', 'channel': 'EKG+RES4', 'photodiode': np.float64(10.244), 'score': np.float64(111.68628861400526), 'next_best': np.float64(94.98283317315324), 'as_filed': np.float64(0.7074278497390496), 'offset': 10.224}, 'contacts': 189, 'trials': 198, 'kept': 198, 'threshold_uV': 7845, 'flagged': [], 'sd_uV': [27.6, 56.5, 254.3], 'per_format': {'dots': 39, 'spoken': 37, 'arabic': 36, 'beeps': 36, 'written': 32}, 'catch': 18, 'seconds': [4.4, 21.4, 51.0]}
38 contacts; items 132
sig main a [ 1  0 16  4  2] b [ 1  2 22  2  7] mean [[0.52  0.541 0.676 0.549 0.588]
 [0.546 0.569 0.702 0.593 0.602]]
('20 components', 'arabic') 1 0.527
('20 components', 'beeps') 2 0.558
('20 components', 'dots') 1 0.528
('20 components', 'spoken') 13 0.658
('as filed', 'arabic') 0 0.52
('as filed', 'beeps') 0 0.526
('as filed', 'dots') 3 0.56
('as filed', 'spoken') 7 0.596
('final code', 'arabic') 0 0.528
('final code', 'beeps') 3 0.553
('final code', 'dots') 3 0.525
('final code', 'spoken') 5 0.579
('final code', 'written') 2 0.566
('main', 'all five') 2 0.586
('main', 'written') 2 0.534
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("for k in range(5 if r == 0 else 1):         # reading (b) of M5 under the claim's own seed only","for k in range(5 if r == 0 and f < 4 else 1):   # reading (b) of M5, and all formats pooled: the claim's own seed only")
rep("            two = two_sample_clusters(b, a, stats.f.ppf(0.95, 1, len(y) - 2), PERM_SEEDS[0])\n","            two = two_sample_clusters(b, a, stats.f.ppf(0.95, 1, len(y) - 2), PERM_SEEDS[0]) if r == 0 else None\n")
rep('''                    positive=np.packbits(im > 0), a=np.packbits(one[k]), b=np.packbits(two[0]), b05=np.packbits(two[1]),
''','''                    positive=np.packbits(im > 0), a=np.packbits(one[k]),
                    b=np.packbits(two[0]) if two else None, b05=np.packbits(two[1]) if two else None,
''')
rep('res["acc"][k, r, f] > .9','res["acc"][k, r, f] > .8')
rep("if i % 16 == 0:","if i % 48 == 0:")
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; date -u; for s in 72 73; do python t3.py $s | grep -E "^\{|sig|items|as filed|rss"; done; date -u
```

```
Wed Dec 30 02:36:48 UTC 2026
{'sub': '72', 'fs': 1000, 'shift': {'sub': '72', 'channel': 'EKG+RES7', 'photodiode': np.float64(487.59), 'score': np.float64(91.35380495897601), 'next_best': np.float64(77.24006602887238), 'as_filed': np.float64(2.4191619836341283), 'offset': 487.57}, 'contacts': 174, 'trials': 146, 'kept': 146, 'threshold_uV': 3315, 'flagged': [], 'sd_uV': [18.1, 44.3, 154.4], 'per_format': {'dots': 28, 'arabic': 28, 'spoken': 26, 'beeps': 24, 'written': 22}, 'catch': 18, 'seconds': [5.8, 12.5, 155.7]}
174 contacts; items 641
sig main a [19 25 38 17  6] b [38 55 31 21 11] mean [[0.558 0.567 0.6   0.562 0.566]
('as filed', 'arabic') 5 0.495
('as filed', 'beeps') 6 0.509
('as filed', 'dots') 1 0.53
('as filed', 'spoken') 3 0.533
rss GB 2.674232 1.91048
{'sub': '73', 'fs': 1000, 'shift': {'sub': '73', 'channel': 'EKG+RES4', 'photodiode': np.float64(10.244), 'score': np.float64(111.68628861400526), 'next_best': np.float64(94.98283317315324), 'as_filed': np.float64(0.7074278497390496), 'offset': 10.224}, 'contacts': 189, 'trials': 198, 'kept': 198, 'threshold_uV': 7845, 'flagged': [], 'sd_uV': [27.6, 56.5, 254.3], 'per_format': {'dots': 39, 'spoken': 37, 'arabic': 36, 'beeps': 36, 'written': 32}, 'catch': 18, 'seconds': [4.6, 20.8, 179.0]}
189 contacts; items 661
sig main a [ 6  4 79 18 13] b [ 7 17 93 14 27] mean [[0.525 0.529 0.679 0.546 0.58 ]
('as filed', 'arabic') 1 0.525
('as filed', 'beeps') 2 0.518
('as filed', 'dots') 5 0.554
('as filed', 'spoken') 30 0.592
rss GB 2.726004 1.681176
Wed Dec 30 02:43:10 UTC 2026
Shell cwd was reset to
```

**Agent**

About 0.9 s per contact on 4 cores, so roughly 43 minutes for the whole notebook. I'm running the rest in batches.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 78 79 82; do python t3.py $s | grep -E "^\{|sig|items|as filed|rss" > o$s; done; cat o78 o79 o82 | cut -c1-420; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 83 84 85; do python t3.py $s | grep -E "^\{|sig|items|as filed|rss" > o$s; done; cat o83 o84 o85 | cut -c1-420; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 86 90; do python t3.py $s | grep -E "^\{|sig|items|as filed|rss" > o$s; done; cat o86 o90 | cut -c1-420; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 91 92; do python t3.py $s | grep -E "^\{|sig|items|as filed|rss" > o$s; done; cat o91 o92 | cut -c1-420; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t3.py", line 4, in <module>
    i,r=ns.participant(s,o); print({k:v for k,v in i.items()}); print(len(r),"contacts; items",sum(len(q["items"]) for q in r))
        ~~~~~~~~~~~~~~^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 628, in participant
    x, aux, fs = load_recording(sub, t, names)
                 ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 178, in load_recording
    assert [x.split("-20000")[0].replace(" ", "") for x in h["label"][:-1]] == [c.replace(" ", "")[:16] for c in ch], "channel order"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: channel order
{'sub': '79', 'fs': 1000, 'shift': {'sub': '79', 'channel': 'EKG+RES6', 'photodiode': np.float64(343.974), 'score': np.float64(74.46545661748118), 'next_best': np.float64(69.30657834229989), 'as_filed': np.float64(1.3408247812753598), 'offset': 343.954}, 'contacts': 186, 'trials': 182, 'kept': 182, 'threshold_uV': 1585, 'flagged': [], 'sd_uV': [16.4, 43.8, 151.5], 'per_format': {'dots': 35, 'beeps': 35, 'arabic': 33,
186 contacts; items 967
sig main a [42 17 81 18 30] b [46 25 95 27 39] mean [[0.621 0.582 0.667 0.597 0.624]
('as filed', 'arabic') 0 0.49
('as filed', 'beeps') 0 0.491
('as filed', 'dots') 0 0.498
('as filed', 'spoken') 1 0.495
rss GB 2.782892 1.845652
{'sub': '82', 'fs': 1000, 'shift': {'sub': '82', 'channel': 'EKG&RES3', 'photodiode': np.float64(138.968), 'score': np.float64(72.38735691251598), 'next_best': np.float64(57.635660359725684), 'as_filed': np.float64(2.590627269899979), 'offset': 138.94799999999998}, 'contacts': 248, 'trials': 194, 'kept': 194, 'threshold_uV': 7939, 'flagged': [], 'sd_uV': [24.4, 66.4, 254.9], 'per_format': {'spoken': 37, 'dots': 37, '
[... 9 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t3.py", line 4, in <module>
    i,r=ns.participant(s,o); print({k:v for k,v in i.items()}); print(len(r),"contacts; items",sum(len(q["items"]) for q in r))
        ~~~~~~~~~~~~~~^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 628, in participant
    x, aux, fs = load_recording(sub, t, names)
                 ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 178, in load_recording
    assert [x.split("-20000")[0].replace(" ", "") for x in h["label"][:-1]] == [c.replace(" ", "")[:16] for c in ch], "channel order"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: channel order
{'sub': '84', 'fs': 1000, 'shift': {'sub': '84', 'channel': 'EKG+Res4', 'photodiode': np.float64(0.024), 'score': np.float64(69.59457046083313), 'next_best': np.float64(55.89799159797863), 'as_filed': np.float64(54.402364359166285), 'sample': 0.0, 'offset': 0.0}, 'contacts': 171, 'trials': 174, 'kept': 172, 'threshold_uV': 4318, 'flagged': [], 'sd_uV': [20.1, 51.8, 189.9], 'per_format': {'dots': 34, 'spoken': 33, 'ar
171 contacts; items 302
sig main a [ 4 18 14 15  1] b [ 9 20 11 16  2] mean [[0.523 0.549 0.575 0.542 0.591]
('as filed', 'arabic') 27 0.57
('as filed', 'beeps') 6 0.547
('as filed', 'dots') 15 0.551
('as filed', 'spoken') 3 0.534
rss GB 2.364772 1.569752
{'sub': '85', 'fs': 1000, 'shift': {'sub': '85', 'channel': 'EKG+Res6', 'photodiode': np.float64(131.636), 'score': np.float64(55.424846482571226), 'next_best': np.float64(43.432567590028754), 'as_filed': np.float64(2.0448473205770084), 'sample': 131.615, 'offset': 131.615}, 'contacts': 222, 'trials': 151, 'kept': 150, 'threshold_uV': 5169, 'flagged': [], 'sd_uV': [16.7, 44.2, 212.6], 'per_format': {'beeps': 30, 'dot
[... 9 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t3.py", line 4, in <module>
    i,r=ns.participant(s,o); print({k:v for k,v in i.items()}); print(len(r),"contacts; items",sum(len(q["items"]) for q in r))
        ~~~~~~~~~~~~~~^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 628, in participant
    x, aux, fs = load_recording(sub, t, names)
                 ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 178, in load_recording
    assert [x.split("-20000")[0].replace(" ", "") for x in h["label"][:-1]] == [c.replace(" ", "")[:16] for c in ch], "channel order"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: channel order
{'sub': '90', 'fs': 2000, 'shift': {'sub': '90', 'channel': 'EKG+RES5', 'photodiode': np.float64(111.44), 'score': np.float64(57.120708057997106), 'next_best': np.float64(51.71594109631741), 'as_filed': np.float64(1.6127163684033639), 'sample': 111.428, 'offset': 111.428}, 'contacts': 230, 'trials': 218, 'kept': 217, 'threshold_uV': 2298, 'flagged': [], 'sd_uV': [22.6, 61.2, 185.2], 'per_format': {'beeps': 35, 'dots'
230 contacts; items 150
sig main a [11  1  6  5  0] b [13  0  8  9  0] mean [[0.526 0.501 0.533 0.504 0.531]
('as filed', 'arabic') 7 0.491
('as filed', 'beeps') 0 0.516
('as filed', 'dots') 1 0.486
('as filed', 'spoken') 3 0.524
rss GB 3.784216 2.287492
Wed Dec 30 02:59:30 UTC 2026
[... 1 more lines not kept]
```

```
{'sub': '91', 'fs': 2000, 'shift': {'sub': '91', 'channel': 'EKG3', 'photodiode': np.float64(102.926), 'score': np.float64(74.13056083040851), 'next_best': np.float64(58.38958214121171), 'as_filed': np.float64(0.4935589454173063), 'sample': 102.91499999999999, 'offset': 102.91499999999999}, 'contacts': 214, 'trials': 157, 'kept': 156, 'threshold_uV': 3551, 'flagged': [], 'sd_uV': [10.6, 29.3, 117.7], 'per_format': {'
214 contacts; items 684
sig main a [32 35 22 26 12] b [32 47 24 32 20] mean [[0.536 0.578 0.544 0.546 0.578]
('as filed', 'arabic') 11 0.517
('as filed', 'beeps') 1 0.497
('as filed', 'dots') 4 0.478
('as filed', 'spoken') 5 0.5
rss GB 2.998968 2.009356
{'sub': '92', 'fs': 2000, 'shift': {'sub': '92', 'channel': 'EKG+Res3', 'photodiode': np.float64(68.028), 'score': np.float64(19.8089943811669), 'next_best': np.float64(19.00049905534613), 'as_filed': np.float64(2.6151518204516417), 'sample': 68.01800000000003, 'offset': 68.01800000000003}, 'contacts': 181, 'trials': 215, 'kept': 215, 'threshold_uV': 2343, 'flagged': [], 'sd_uV': [12.3, 35.3, 117.2], 'per_format': {'
181 contacts; items 619
sig main a [23  9 37 19 16] b [37 29 48 31 26] mean [[0.551 0.523 0.601 0.577 0.576]
('as filed', 'arabic') 9 0.511
('as filed', 'beeps') 5 0.544
('as filed', 'dots') 1 0.508
('as filed', 'spoken') 2 0.505
rss GB 3.033 1.971052
Wed Dec 30 03:05:58 UTC 2026
Shell cwd was reset to
```

**Agent**

Three participants failed my strict channel-name check, so I'm looking at those names and checking the auditory response in each participant so far.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'E'
import sys; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns
for s in ("78","83","86"):
    h=ns.edf_header(s); ch=list(ns.tables(s)["channels"].name); lab=h["label"][:-1]
    d=[(i,a,b) for i,(a,b) in enumerate(zip(lab,ch)) if a.split("-20000")[0].replace(" ","")!=b.replace(" ","")[:16]]
    print(s,len(ch),len(d),d[:14], "as sets, tsv prefix match", )
E
python hg.py 72 79 82 84 85 90 91 | grep -E "hg|mean" | awk '/max/{c=0;print;next}{c++; if(c<=3)print}' | cut -c1-150
python - <<'E'
import pickle,numpy as np
V={}
A=[]
for s in "72 73 79 82 84 85 90 91 92".split():
    i,r=pickle.load(open(f"r{s}.pkl","rb")); A+=[q["acc"] for q in r]
    for q in r:
        for k,v in q["variants"].items(): V.setdefault(k,[]).append(v)
A=np.stack(A); print(len(A),"a",((A[:,0,0]>.675).mean(0)*100).round(1),"b",((A[:,0,1]>.675).mean(0)*100).round(1)," paper 14 13.3 37.5 30.4")
print("seeds",((A[:,:,0,:4]>.675).mean(0)*100).round(1).tolist(),"all four",((A[:,:,0,:4]>.675).all(2).sum(0)))
for k,v in sorted(V.items()): print(k,round(100*np.mean(np.array(v)>.675),1),round(np.mean(v),3))
E
```

```
78 192 14 [(25, 'RMFGACING10-2000', 'RMFGACING10'), (26, 'RMFGACING11-2000', 'RMFGACING11'), (27, 'RMFGACING12-2000', 'RMFGACING12'), (28, 'RMFGACING13-2000', 'RMFGACING13'), (29, 'RMFGACING14-2000', 'RMFGACING14'), (30, 'RMFGACING15-2000', 'RMFGACING15'), (31, 'RMFGACING16-2000', 'RMFGACING16'), (151, 'RTPOPCING10-2000', 'RTPOPCING10'), (152, 'RTPOPCING11-2000', 'RTPOPCING11'), (153, 'RTPOPCING12-2000', 'RTPOPCING12'), (154, 'RTPOPCING13-2000', 'RTPOPCING13'), (155, 'RTPOPCING14-2000', 'RTPOPCING14'), (156, 'RTPOPCING15-2000', 'RTPOPCING15'), (157, 'RTPOPCING16-2000', 'RTPOPCING16')] as sets, tsv prefix match
83 210 10 [(55, 'LSTG-PHIP10-2000', 'LSTG-PHIP10'), (56, 'LSTG-PHIP11-2000', 'LSTG-PHIP11'), (57, 'LSTG-PHIP12-2000', 'LSTG-PHIP12'), (58, 'LSTG-PHIP13-2000', 'LSTG-PHIP13'), (59, 'LSTG-PHIP14-2000', 'LSTG-PHIP14'), (181, 'RSTG-PHIP10-2000', 'RSTG-PHIP10'), (182, 'RSTG-PHIP11-2000', 'RSTG-PHIP11'), (183, 'RSTG-PHIP12-2000', 'RSTG-PHIP12'), (184, 'RSTG-PHIP13-2000', 'RSTG-PHIP13'), (185, 'RSTG-PHIP14-2000', 'RSTG-PHIP14')] as sets, tsv prefix match
86 224 7 [(135, 'RTPOPCING10-2000', 'RTPOPCING10'), (136, 'RTPOPCING11-2000', 'RTPOPCING11'), (137, 'RTPOPCING12-2000', 'RTPOPCING12'), (138, 'RTPOPCING13-2000', 'RTPOPCING13'), (139, 'RTPOPCING14-2000', 'RTPOPCING14'), (140, 'RTPOPCING15-2000', 'RTPOPCING15'), (141, 'RTPOPCING16-2000', 'RTPOPCING16')] as sets, tsv prefix match
72 hg max |t| pre 4.3 post 7.0
   LHSESH5 wm-lh-transversetemporal mean t post 4.1 pre -1.3 first t>4 [0.1] acc [0.47 0.29 0.94 0.81 0.59] {'sound onset spoken': np.float64(0.98), '
   RPH12 ctx-rh-bankssts mean t post 4.1 pre -1.0 first t>4 [0.112] acc [0.41 0.41 0.92 0.73 0.67] {'sound onset spoken': np.float64(0.98), 'sound ons
   LHSESH4 wm-lh-transversetemporal mean t post 3.9 pre -1.2 first t>4 [0.1] acc [0.7  0.48 0.82 0.73 0.62] {'sound onset spoken': np.float64(1.0), 's
72 hg_filed max |t| pre 4.4 post 4.2
   LPH1 ctx-lh-parahippocampal mean t post 0.3 pre 0.1 first t>4 [] acc [0.58 0
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'E'
import pickle,numpy as np
T=np.arange(-250,251)*4/1000
for s in "72 73 79 92 82 84 85 90 91".split():
    i,r=pickle.load(open(f"r{s}.pkl","rb")); H=np.stack([q["hg"] for q in r]); t=(H[:,0]-H[:,1])/H[:,2]
    ts=np.stack([np.convolve(x,np.ones(9)/9,"same") for x in t]); 
    o=np.argsort(-ts.max(1))[:4]
    print("==",s)
    for k in o:
        b=ts[k].argmax(); above=T[ts[k]>4]; print("  %-10s %-32s peak t %.1f at %+.2f s; >4 from %+.2f to %+.2f"%(r[k]["name"],r[k]["label"],ts[k].max(),T[b],above.min() if len(above) else np.nan,above.max() if len(above) else np.nan), "spoken/beeps",r[k]["acc"][0,0,2:4].round(2))
    # visual: occipital/any contact most modulated by visual relative to its prestim
    v=H[:,1]-H[:,0]; tv=-t; tv=np.stack([np.convolve(x,np.ones(9)/9,"same") for x in tv]); k=tv.max(1).argmax(); print("  visual-best",r[k]["name"],r[k]["label"],"peak t %.1f at %+.2f"%(tv[k].max(),T[tv[k].argmax()]))
E
```

```
== 72
  LHSESH6    ctx-lh-superiortemporal          peak t 6.3 at +0.20 s; >4 from +0.16 to +0.56 spoken/beeps [0.96 0.77]
  RPH12      ctx-rh-bankssts                  peak t 6.2 at +0.24 s; >4 from +0.11 to +0.55 spoken/beeps [0.92 0.73]
  LHSESH4    wm-lh-transversetemporal         peak t 6.1 at +0.21 s; >4 from +0.10 to +0.51 spoken/beeps [0.82 0.73]
  RPH13      ctx-rh-superiortemporal          peak t 6.1 at +0.15 s; >4 from +0.12 to +0.38 spoken/beeps [0.84 0.77]
  visual-best RPH2 ctx-rh-fusiform peak t 5.6 at +0.17
== 73
  LHG5       wm-lh-superiortemporal           peak t 8.3 at +0.54 s; >4 from +0.11 to +0.64 spoken/beeps [0.99 0.64]
  LHG2       wm-lh-insula                     peak t 8.3 at +0.36 s; >4 from +0.11 to +0.72 spoken/beeps [0.97 0.72]
  LHG1       wm-lh-insula                     peak t 8.3 at +0.30 s; >4 from +0.10 to +0.61 spoken/beeps [0.99 0.76]
  LTPO2      ctx-lh-superiortemporal          peak t 8.1 at +0.32 s; >4 from +0.11 to +0.64 spoken/beeps [0.97 0.83]
  visual-best LTPO2 ctx-lh-superiortemporal peak t 4.6 at -0.94
== 79
  RSTGPH11   wm-rh-superiortemporal           peak t 4.5 at +0.42 s; >4 from +0.41 to +0.77 spoken/beeps [0.95 0.71]
  RSTGPH12   wm-rh-superiortemporal           peak t 4.3 at +0.44 s; >4 from +0.42 to +0.51 spoken/beeps [0.95 0.78]
  RSTGPH13   ctx-rh-superiortemporal          peak t 4.2 at +0.39 s; >4 from +0.38 to +0.62 spoken/beeps [0.97 0.7 ]
  LSTGPH9    wm-lh-bankssts                   peak t 3.8 at +0.28 s; >4 from +nan to +nan spoken/beeps [0.92 0.78]
  visual-best LPLAN6 wm-lh-superiortemporal peak t 2.9 at +0.01
== 92
  LPH12      wm-lh-superiortemporal           peak t 9.5 at +0.13 s; >4 from +0.06 to +0.55 spoken/beeps [0.98 0.86]
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
a='''    assert [x.split("-20000")[0].replace(" ", "") for x in h["label"][:-1]] == [c.replace(" ", "")[:16] for c in ch], "channel order"'''
assert a in s
s=s.replace(a,'''    lab = [x.replace(" ", "") for x in h["label"][:-1]]        # the EDF labels are cut to 16 characters: "LTP1-20000"
    assert len(lab) == len(ch) and all(x.startswith(c.replace(" ", "") + "-2000"[:max(0, 16 - len(c.replace(" ", "")))])
                                       for x, c in zip(lab, ch)), "channel order"''')
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; python pd.py 86 | grep -E "=="
cat > wave.py <<'E'
import sys; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
S="72 73 78 79 82 83 84 85 86 90 91 92".split(); fig,ax=plt.subplots(12,3,figsize=(15,26))
for j,s in enumerate(S):
    z=np.load(f"aux{s}.npz"); aux={n:np.repeat(x,2) for n,x in zip(z["n"],z["x"])}
    t=ns.tables(s); fs=2000 if s in("90","91","92") else 1000
    r=ns.clock_offset(s,t,aux,fs); tr=ns.trials(s,t,r["offset"]); tr=tr[(tr.fixation>4)&(tr.fixation+5<len(z["x"][0])/500)]
    offs,sc=ns.photodiode_scores(aux,tr.fixation.values-tr.fixation.values.min())
    near=np.abs(offs-tr.fixation.values.min())<3.5
    rank=sorted(sc,key=lambda c:-np.abs(sc[c][near]).max())[:3]
    T=np.arange(-1500,2000)/500
    for k,c in enumerate(rank):
        y=z["x"][list(z["n"]).index(c)]
        vis=~tr["catch"].values&tr.format.isin(["arabic","dots","written"]).values; aud=~tr["catch"].values&tr.format.isin(["spoken","beeps"]).values
        for m,col in ((vis,"b"),(aud,"r")):
            w=np.stack([y[i-1500:i+2000] for i in np.round(tr.fixation.values[m]*500).astype(int)]); q=np.percentile(w,[25,50,75],0); ax[j,k].plot(T,q[1],col,lw=1); ax[j,k].fill_between(T,q[0],q[2],color=col,alpha=.2)
        ax[j,k].set_title(f"{s} {c}"); ax[j,k].axvline(0,color="k",lw=.5); ax[j,k].axvline(1.1,color="k",lw=.5,ls=":")
    print(s,{k:(round(float(v),3) if not isinstance(v,str) else v) for k,v in r.items()})
fig.tight_layout(); fig.savefig("wave.png",dpi=55)
E
python wave.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/wave.png"
}
```

```
== 86 dur 1244.0 last fix 991.325 max offset 252.372
72 {'sub': '72', 'channel': np.str_('EKG+RES7'), 'photodiode': 487.59, 'score': 91.354, 'next_best': 77.24, 'as_filed': 2.419, 'offset': 487.57}
73 {'sub': '73', 'channel': np.str_('EKG+RES4'), 'photodiode': 10.244, 'score': 111.686, 'next_best': 94.983, 'as_filed': 0.707, 'offset': 10.224}
78 {'sub': '78', 'channel': np.str_('Res3'), 'photodiode': 36.752, 'score': 59.177, 'next_best': 45.474, 'as_filed': 1.564, 'offset': 36.732}
79 {'sub': '79', 'channel': np.str_('EKG+RES6'), 'photodiode': 343.974, 'score': 74.465, 'next_best': 69.307, 'as_filed': 1.341, 'offset': 343.954}
82 {'sub': '82', 'channel': np.str_('EKG&RES3'), 'photodiode': 138.968, 'score': 72.387, 'next_best': 57.636, 'as_filed': 2.591, 'offset': 138.948}
83 {'sub': '83', 'channel': np.str_('EKG3'), 'photodiode': 24.994, 'score': 68.244, 'next_best': 58.129, 'as_filed': 1.698, 'offset': 24.974}
84 {'sub': '84', 'channel': np.str_('EKG+Res4'), 'photodiode': 0.024, 'score': 69.595, 'next_best': 55.898, 'as_filed': 54.402, 'sample': 0.0, 'offset': 0.0}
85 {'sub': '85', 'channel': np.str_('EKG+Res6'), 'photodiode': 131.636, 'score': 55.425, 'next_best': 43.433, 'as_filed': 2.045, 'sample': 131.615, 'offset': 131.615}
86 {'sub': '86', 'channel': np.str_('EKG5'), 'photodiode': 240.98, 'score': 74.438, 'next_best': 61.963, 'as_filed': 1.921, 'sample': 240.959, 'offset': 240.959}
90 {'sub': '90', 'channel': np.str_('EKG+RES5'), 'photodiode': 111.44, 'score': 57.121, 'next_best': 51.716, 'as_filed': 1.613, 'sample': 111.428, 'offset': 111.428}
91 {'sub': '91', 'channel': np.str_('EKG3'), 'photodiode': 102.926, 'score': 74.131, 'next_best': 58.39, 'as_filed': 0.494, 'sample': 102.915, 'offset': 102.915}
92 {'sub': '92', 'channel': np.str_('EKG+Res3'), 'photodiode': 68.028, 'score': 19.809, 'next_best': 19.0, 'as_filed': 2.615, 'sample': 68.018, 'offset': 68.018}
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('def trials(sub, t, offset=0.0, as_filed=False):','def trials(sub, t, offset=0.0, late=False, as_filed=False):')
rep('''the times of the events file (clock_offset). Behaviour rows''','''the times of the events file (clock_offset). With `late`, the photodiode edge the files call FixationOnset is the
    stimulus (clock_offset), so each trial moves earlier by its fixation to stimulus time (about 1.1 s). Behaviour rows''')
rep('''        cue = onset + np.array([duration(k, n) for k, n in zip(beh.trial_type, beh.number)])
    return''','''        cue = onset + np.array([duration(k, n) for k, n in zip(beh.trial_type, beh.number)])
    if late and not as_filed:
        lag = np.where(beh.response_trial.astype(bool), np.median(onset - fix), onset - fix)
        fix, onset, cue = fix - lag, onset - lag, cue - lag
    return''')
rep('''    return r


# --- rejection''','''    # The photodiode is lit from fixation to stimulus (about 1.1 s). Steps of the channel 1.1 s before and after the marked
    # fixation, in units of the step at the mark; a step of the opposite sign before it means that the mark is the end
    # of the pulse, which is the stimulus.
    here = sc[r["channel"]][np.abs(offs - r["photodiode"]).argmin()]
    y = aux[r["channel"]]
    plain = ~trials(sub, t)["catch"].values
    f = trials(sub, t).fixation.values[plain] + r["photodiode"]
    f = f[(f > 2.5) & (f < len(y) / FS - 3)]

    def step(lag):
        a = np.round((f + lag) * FS).astype(int)
        return np.median([y[k + 10:k + 90].mean() - y[k - 90:k - 10].mean() for k in a])
    ref = step(0)
    r["before"], r["after"] = (max(-step(sg * (1.1 + d)) / ref for d in np.arange(-0.04, 0.041, 0.01)) for sg in (-1, 1))
    r["late"] = bool(r["before"] > 0.3 and r["before"] > 3 * r["after"])
    r["score"] = abs(here)
    return r


# --- rejection''')
rep('tr = trials(sub, t, shift["offset"])','tr = trials(sub, t, shift["offset"], shift["late"])')
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; cat > fast.py <<'E'
import sys; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np
for s in sys.argv[1:]:
    t=ns.tables(s); names,xyz=ns.used_channels(t); x,aux,fs=ns.load_recording(s,t,names); r=ns.clock_offset(s,t,aux,fs)
    tr=ns.trials(s,t,r["offset"],r["late"]); L=ns.labels(s,xyz); print(s,"late",r["late"],"before %.2f after %.2f"%(r["before"],r["after"]),"offset",round(r["offset"],3))
    T=np.arange(-250,251)*4/1000; best=[]
    for i,l in enumerate(L):
        if "superiortemporal" in l or "transversetemporal" in l:
            sp=ns.spectrograms(x[i],x[i],[tr],(("stim_onset",),))[0]["stim_onset"][:,38:46].mean(1); ok=~tr["catch"].values; a=ok&tr.format.isin(["spoken","beeps"]).values; v=ok&~a
            d=(sp[a].mean(0)-sp[v].mean(0))/np.sqrt(sp[a].var(0)/a.sum()+sp[v].var(0)/v.sum()); d=np.convolve(d,np.ones(9)/9,"same"); best.append((d.max(),T[d.argmax()],T[d>4].min() if (d>4).any() else np.nan,names[i],l))
    for b in sorted(best)[-2:]: print("    peak t %.1f at %+.2f, >4 from %+.2f"%b[:3],*b[3:])
E
date -u; (python fast.py 72 73 78 79 92 & python fast.py 82 83 84 85 86 & python fast.py 90 91 & wait); date -u
```

```
Wed Dec 30 03:07:48 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/fast.py", line 5, in <module>
    tr=ns.trials(s,t,r["offset"],r["late"]); L=ns.labels(s,xyz); print(s,"late",r["late"],"before %.2f after %.2f"%(r["before"],r["after"]),"offset",round(r["offset"],3))
                                               ~~~~~~~~~^^^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 541, in labels
    lut = {v: k for k, v in mne._freesurfer.read_freesurfer_lut()[0].items()}
                            ^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/lazy_loader/__init__.py", line 110, in __getattr__
    raise AttributeError(f"No {package_name} attribute {name}")
AttributeError: No mne attribute _freesurfer
Traceback (most recent call last):
  File "/tmp/claude-1001/fast.py", line 5, in <module>
    tr=ns.trials(s,t,r["offset"],r["late"]); L=ns.labels(s,xyz); print(s,"late",r["late"],"before %.2f after %.2f"%(r["before"],r["after"]),"offset",round(r["offset"],3))
                                               ~~~~~~~~~^^^^^^^
  File "entries/rockhill-2024/numbers_seeg.py", line 541, in labels
    lut = {v: k for k, v in mne._freesurfer.read_freesurfer_lut()[0].items()}
                            ^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/lazy_loader/__init__.py", line 110, in __getattr__
    raise AttributeError(f"No {package_name} attribute {name}")
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; sed -i '/^def labels/,/^    return out/{s/^    import mne$/    from mne._freesurfer import read_freesurfer_lut/;s/mne._freesurfer.read_freesurfer_lut()/read_freesurfer_lut()/}' numbers_seeg.py
cd $TMPDIR; . venv/bin/activate; (python fast.py 72 73 78 79 92 & python fast.py 82 83 84 85 86 & python fast.py 90 91 & wait) 2>&1 | grep -v Warn; date -u
```

```
90 late True before 1.02 after 0.20 offset 111.428
    peak t 8.8 at +0.20, >4 from +0.09 LSTGPH15 ctx-lh-superiortemporal
    peak t 9.0 at +0.19, >4 from +0.08 LSTGPH14 wm-lh-superiortemporal
91 late True before 0.64 after 0.01 offset 102.915
    peak t 6.8 at +0.16, >4 from +0.08 RSTGPH13 ctx-rh-superiortemporal
    peak t 7.8 at +0.17, >4 from +0.10 RSTGPH14 ctx-rh-superiortemporal
82 late True before 0.87 after 0.03 offset 138.948
    peak t 7.2 at +0.26, >4 from +0.16 RSTGPHIP16 wm-rh-superiortemporal
    peak t 7.4 at +0.25, >4 from +0.15 RSTGPHIP15 wm-rh-superiortemporal
83 late True before 0.59 after 0.01 offset 24.974
    peak t 7.4 at +0.20, >4 from +0.15 LSTG-PHIP10 wm-lh-superiortemporal
    peak t 7.8 at +0.20, >4 from +0.14 LSTG-PHIP9 wm-lh-superiortemporal
84 late True before 0.86 after 0.00 offset 0.0
    peak t 9.2 at +0.20, >4 from +0.08 LHG4 ctx-lh-superiortemporal
    peak t 9.3 at +0.20, >4 from +0.08 LHG3 wm-lh-superiortemporal
85 late True before 0.85 after 0.03 offset 131.615
    peak t 5.9 at +0.22, >4 from +0.08 RSTGPH11 ctx-rh-superiortemporal
    peak t 6.1 at +0.24, >4 from +0.10 LPPSTG8 ctx-lh-superiortemporal
86 late True before 0.89 after 0.03 offset 240.959
    peak t 6.0 at +0.20, >4 from +0.10 LSTGPH13 wm-lh-superiortemporal
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("numbers_seeg.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('sub, tr, tf = s["sub"], s["tr"], s["filed"]','sub, tr, tf, tm = s["sub"], s["tr"], s["filed"], s["marks"]')
rep('    sp, so = spectrograms(x, xf, [tr, tf], (ALL, ("stim", "iti_a", "stim_onset")))\n','''    sp, so, *sm = spectrograms(x, xf, [tr, tf] + ([tm] if tm is not None else []),
                               (ALL, ("stim", "iti_a", "stim_onset"), ("stim", "iti_a", "stim_onset")))
''')
a=s.index("    okf, ff = ~tf"); b=s.index("    if i % 48 == 0:")
s=s[:a]+'''    # "as filed": times and pairs of the files. "marks as fixation": the recording's clock, but with every photodiode mark
    # taken as fixation, as the files have it (the same as the main analysis where the mark is the fixation).
    for key, table, z in (("as filed", tf, so), ("marks as fixation", tm, sm[0] if sm else None)):
        if z is None:
            for name in FORMATS:
                res["variants"][key, name] = res["acc"][0, 0, FORMATS.index(name)]
            for name in ("spoken", "beeps"):
                res["variants"][key + ", sound onset", name] = res["variants"]["sound onset as time zero", name]
            continue
        okf, ff = ~table["catch"].values, table.format.values
        for f, name in enumerate(FORMATS):
            m = okf & (ff == name)
            G, y = gram(z["iti_a"][m], z["stim"][m])
            res["variants"][key, name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
            if name in ("spoken", "beeps") and key != "as filed":
                G, y = gram(z["iti_a"][m], z["stim_onset"][m])
                res["variants"][key + ", sound onset", name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
        h = z["stim_onset"][:, hg].mean(1)
        aud, vis = okf & np.isin(ff, ["spoken", "beeps"]), okf & np.isin(ff, ["arabic", "dots", "written"])
        res["hg " + key] = np.stack([h[aud].mean(0), h[vis].mean(0), np.sqrt(h[aud].var(0) / aud.sum() + h[vis].var(0) / vis.sum())])
'''+s[b:]
rep('''    _shared.update(sub=sub, tr=kept, x=x, names=names, filed=filed)''','''    marks = trials(sub, t, shift["offset"])[keep].reset_index(drop=True) if shift["late"] else None
    _shared.update(sub=sub, tr=kept, x=x, names=names, filed=filed, marks=marks)''')
open("numbers_seeg.py","w").write(s)
E
cd $TMPDIR; . venv/bin/activate; mkdir -p run2; sed -i 's#open(f"r{s}.pkl","wb")#open(f"run2/r{s}.pkl","wb")#; s/^f=\[/f=[] and [/; /fine diff/d' t3.py; date -u; for s in 72 82 91; do python t3.py $s | grep -E "Error|^\{|sig|items|as filed|marks|onset|rss" >run2/o$s 2>&1; done; cut -c1-500 run2/o*; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 73 78 79 83; do python t3.py $s > run2/o$s 2>&1; done; tail -n 25 run2/o83 | cut -c1-300; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 84 85 86; do python t3.py $s > run2/o$s 2>&1; done; grep -h "sig main" run2/o*; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; for s in 90 92; do python t3.py $s > run2/o$s 2>&1; done; ls run2; date -u; python - <<'E'
import pickle,numpy as np,glob
V={};A=[];sec=[]
for p in sorted(glob.glob("run2/r*.pkl")):
    i,r=pickle.load(open(p,"rb")); A+=[q["acc"] for q in r]; sec.append(i["seconds"])
    for q in r:
        for k,v in q["variants"].items(): V.setdefault(k,[]).append(v)
A=np.stack(A); print(len(A),"seconds",np.sum(sec,0)); print("a",((A[:,0,0]>.675).mean(0)*100).round(1),"b",((A[:,0,1]>.675).mean(0)*100).round(1)," paper 14 13.3 37.5 30.4")
print("all four",((A[:,:,0,:4]>.675).all(2).sum(0)),"b",(A[:,0,1,:4]>.675).all(1).sum())
for k,v in sorted(V.items()): print(k,(np.array(v)>.675).sum(),round(100*np.mean(np.array(v)>.675),1),round(np.mean(v),3))
E
```

```
Wed Dec 30 03:10:16 UTC 2026
{'sub': '72', 'fs': 1000, 'shift': {'sub': '72', 'channel': 'EKG+RES7', 'photodiode': np.float64(487.59), 'score': np.float64(91.35380495897601), 'next_best': np.float64(77.24006602887238), 'as_filed': np.float64(2.4191619836341283), 'offset': 487.57, 'before': np.float32(0.0003811218), 'after': np.float32(0.0035531921), 'late': False}, 'contacts': 174, 'trials': 146, 'kept': 146, 'threshold_uV': 3315, 'flagged': [], 'sd_uV': [18.1, 44.3, 154.4], 'per_format': {'dots': 28, 'arabic': 28, 'spoken'
174 contacts; items 641
sig main a [19 25 38 17  6] b [38 55 31 21 11] mean [[0.558 0.567 0.6   0.562 0.566]
('as filed', 'arabic') 5 0.495
('as filed', 'beeps') 6 0.509
('as filed', 'dots') 1 0.53
('as filed', 'spoken') 3 0.533
('marks as fixation', 'arabic') 19 0.558
('marks as fixation', 'beeps') 17 0.562
('marks as fixation', 'dots') 25 0.567
('marks as fixation', 'spoken') 38 0.6
('marks as fixation, sound onset', 'beeps') 34 0.601
('marks as fixation, sound onset', 'spoken') 47 0.608
('sound onset as time zero', 'beeps') 34 0.601
('sound onset as time zero', 'spoken') 47 0.608
rss GB 2.674428 1.908048
{'sub': '82', 'fs': 1000, 'shift': {'sub': '82', 'channel': 'EKG&RES3', 'photodiode': np.float64(138.968), 'score': np.float64(72.38735691251598), 'next_best': np.float64(57.635660359725684), 'as_filed': np.float64(2.590627269899979), 'offset': 138.94799999999998, 'before': np.float32(0.86984164), 'after': np.float32(0.029466437), 'late': True}, 'contacts': 248, 'trials': 194, 'kept': 193, 'threshold_uV': 8027, 'flagged': [], 'sd_uV': [24.4, 66.4, 254.9], 'per_format': {'spoken': 37, 'beeps': 36
248 contacts; items 614
sig main a [17  6 66  8  4] b [16 19 69 16 13] mean [[0.551 0.51  0.617 0.52  0.558]
[... 31 more lines not kept]
```

```
[0.726 0.653 0.749 0.645 0.705]]
('20 components', 'arabic') 130 0.713
('20 components', 'beeps') 89 0.662
('20 components', 'dots') 54 0.617
('20 components', 'spoken') 136 0.752
('as filed', 'arabic') 6 0.52
('as filed', 'beeps') 0 0.522
('as filed', 'dots') 1 0.484
('as filed', 'spoken') 34 0.601
('final code', 'arabic') 100 0.676
('final code', 'beeps') 57 0.626
('final code', 'dots') 51 0.605
('final code', 'spoken') 90 0.657
('final code', 'written') 47 0.6
('main', 'all five') 114 0.685
('main', 'written') 45 0.609
('marks as fixation', 'arabic') 88 0.664
('marks as fixation', 'beeps') 25 0.561
('marks as fixation', 'dots') 55 0.623
('marks as fixation', 'spoken') 36 0.601
[... 7 more lines not kept]
```

```
sig main a [19 25 38 17  6] b [38 55 31 21 11] mean [[0.558 0.567 0.6   0.562 0.566]
sig main a [ 6  4 79 18 13] b [ 7 17 93 14 27] mean [[0.525 0.529 0.679 0.546 0.58 ]
sig main a [28 14 57  9  7] b [59 24 67 29 25] mean [[0.559 0.559 0.645 0.532 0.591]
sig main a [42 17 81 18 30] b [46 25 95 27 39] mean [[0.621 0.582 0.667 0.597 0.624]
sig main a [17  6 66  8  4] b [16 19 69 16 13] mean [[0.551 0.51  0.617 0.52  0.558]
sig main a [112  44 126  63 117] b [126  85 138  70 124] mean [[0.701 0.616 0.739 0.635 0.691]
sig main a [ 6  6 68 12 10] b [10 15 79 17 16] mean [[0.519 0.517 0.669 0.528 0.558]
sig main a [15 17 66  8  4] b [38 14 67 14  8] mean [[0.526 0.557 0.642 0.517 0.564]
sig main a [35 27 80 48 22] b [ 54  98 109  70  79] mean [[0.573 0.556 0.653 0.603 0.595]
sig main a [33 42 73 46 34] b [47 51 96 81 48] mean [[0.541 0.565 0.651 0.593 0.597]
Wed Dec 30 03:48:59 UTC 2026
Shell cwd was reset to
```

```
o72
o73
o78
o79
o82
o83
o84
o85
o86
o90
o91
o92
r72.pkl
r73.pkl
r78.pkl
r79.pkl
r82.pkl
r83.pkl
r84.pkl
r85.pkl
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; cat > claim_tests.py <<'E'
"""The criteria of claims/rockhill-2024.yaml, applied to the results of numbers_seeg.participant.

A run of the tests is described by `View`: a seed (0 to 4), a reading of M5 (inter-trial window, "a" or "b"), of M8 (value
of an area, "a" each label by itself, "b" cortex and white matter pooled), of M9 (all formats, "a" lowest accuracy, "b"
all trials together), of M11 (significant points, "a" one-sample cluster test, "b" two-sample cluster test, "b05" the
same at alpha 0.05, "c" image above 0.025) and of the parietal lobe (with or without postcentral). The defaults are the
readings the claims file calls best supported. Lobes, bands and rules are those of M8, M11 and the criteria.
Band edges are taken as 4 <= theta < 8 <= alpha < 13 <= beta <= 30 < gamma (standard choice).
"""
from dataclasses import dataclass, replace
from itertools import combinations, permutations

import numpy as np
import pandas as pd

from numbers_seeg import FORMATS, FREQS, IGNORE, THRESH, TIMES

FRONTAL = ("superiorfrontal rostralmiddlefrontal caudalmiddlefrontal parsopercularis parstriangularis parsorbitalis "
           "lateralorbitofrontal medialorbitofrontal precentral paracentral frontalpole").split()
PARIETAL = "superiorparietal inferiorparietal supramarginal precuneus".split()
TEMPORAL = ("superiortemporal middletemporal inferiortemporal bankssts fusiform transversetemporal entorhinal temporalpole "
            "parahippocampal").split()
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
F = np.concatenate([[np.nan], FREQS])              # row 0 is the voltage, in no band
BANDS = {"theta": (F >= 4) & (F < 8), "alpha": (F >= 8) & (F < 13), "beta": (F >= 13) & (F <= 30), "gamma": F > 30,
         "high-frequency broadband": (F >= 70) & (F <= 150), "theta to low beta": (F >= 4) & (F <= 20),
         "4 to 30 Hz": (F >= 4) & (F <= 30), "other": (F < 4) | (F > 30)}


@dataclass(frozen=True)
class View:
    seed: int = 0
    m5: str = "a"
    m8: str = "a"
    m9: str = "a"
    m11: str = "a"
    postcentral: bool = False


class Results:
    def __init__(self, contacts):
        self.c = contacts
        self.acc = np.stack([q["acc"] for q in contacts])             # contacts x seeds x M5 readings x (4 formats, all)
        self.label = np.array([q["label"] for q in contacts])
        self.sub = np.array([q["sub"] for q in contacts])
        self.name = np.array([q["name"] for q in contacts])
        self.used = np.array([lab != "none" and not any(k in lab.lower() for k in IGNORE) for lab in self.label])
        self.pooled = np.array([lab[4:] if lab.startswith("ctx-") else lab[3:] if lab.startswith("wm-") else lab for lab in self.label])
        self.parcel = np.array([p[3:] if p[:3] in ("lh-", "rh-") else p for p in self.pooled])
        self.hemi = np.array(["left" if p.startswith(("lh-", "Left")) else "right" if p.startswith(("rh-", "Right")) else "" for p in self.pooled])
        self.maps = {}

    def score(self, fmt, v):
        a = self.acc[:, v.seed, "ab".index(v.m5)]
        if fmt == "all formats":
            return a[:, :4].min(1) if v.m9 == "a" else (a[:, 4] if v.seed == 0 else np.full(len(a), np.nan))
        return a[:, FORMATS.index(fmt)]

    def variant(self, key, fmt):
        return np.array([q["variants"][key, fmt] for q in self.c])

    def lobe(self, v, arabic=False):
        par = PARIETAL + (["postcentral"] if v.postcentral and not arabic else [])
        d = {**{p: "frontal" for p in FRONTAL}, **{p: "parietal" for p in par}, **{p: "temporal" for p in TEMPORAL}}
        return np.array([d.get(p, "other") for p in self.parcel])

    # --- M8
    def regions(self, score, v):
        """Value (mean accuracy of significant contacts), significant contacts and contacts of every region."""
        key = self.label if v.m8 == "a" else self.pooled
        d = pd.DataFrame(dict(region=key, parcel=self.parcel, hemi=self.hemi, s=score))[self.used]
        g = d.groupby("region").agg(parcel=("parcel", "first"), hemi=("hemi", "first"), contacts=("s", "size"))
        sig = d[d.s > THRESH].groupby("region").s.agg(["mean", "size"])
        g["value"], g["significant"] = sig["mean"], sig["size"]
        return g.dropna(subset="value").sort_values("value", ascending=False)

    def area(self, score, v, parcels, hemi, regions=None):
        """An area's value: M8 (a) its highest label, M8 (b) the mean over its significant contacts pooled."""
        g = self.regions(score, v) if regions is None else regions
        m = g.parcel.isin(parcels) & (g.hemi == hemi)
        if not m.any():
            return np.nan
        return g.value[m].max() if v.m8 == "a" else np.average(g.value[m], weights=g.significant[m])

    def count(self, score, parcels, hemi):
        m = self.used & np.isin(self.parcel, parcels) & (self.hemi == hemi)
        return int((score[m] > THRESH).sum()), int(m.sum()), len(set(self.sub[m]))

    # --- M10
    def best(self, score, n=3):
        """Every ordered set of the n contacts with the highest accuracy, ties giving more than one (at most 5000)."""
        cut = np.sort(score)[::-1][n - 1]
        top = np.flatnonzero(score > cut)
        tie = np.flatnonzero(np.isclose(score, cut))
        out = []
        for extra in combinations(tie, n - len(top)):
            s = np.concatenate([top, extra]).astype(int)
            for p in permutations(s):
                if all(score[p[i]] >= score[p[i + 1]] - 1e-9 for i in range(n - 1)):
                    out.append(p)
            if len(out) > 5000:
                break
        return out

    def show(self, i, score):
        return f"sub-{self.sub[i]} {self.name[i]} ({self.label[i]}) {score[i]:.3f}"

    # --- M11
    def points(self, i, fmt, v):
        """(significant, positive) masks, 51 x 501, of one contact."""
        it = self.c[i]["items"].get((v.seed, v.m5, fmt))
        if it is None or it[v.m11] is None:
            return None
        shape = (51, len(TIMES))
        return tuple(np.unpackbits(it[k], count=shape[0] * shape[1]).reshape(shape).astype(bool) for k in (v.m11, "positive"))

    def feature_maps(self, fmt, v):
        """Figure 9: contacts in which a point is significant, those where it is positive, summed accuracy."""
        key = (fmt, v.seed, v.m5, v.m11)
        if key not in self.maps:
            s = self.score(fmt, v)
            m = np.zeros((3, 51, len(TIMES)))
            for i in np.flatnonzero(s > THRESH):
                sig, pos = self.points(i, fmt, v)
                m[0] += sig
                m[1] += sig & pos
                m[2] += sig * s[i]
            self.maps[key] = m
        return self.maps[key]


def rank(ok, partial):
    return R if ok else P if partial else N


def best_outcome(outs):
    return R if R in outs else P if P in outs else N


def median(g):
    return g.value.median()


# --- regions ---------------------------------------------------------------------------------------------------------
def left_parietal_lingual(res, v):
    g = res.regions(res.score("all formats", v), v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    isl, isp = (g.hemi == "left") & (g.parcel == "lingual"), (g.hemi == "left") & g.parcel.isin(par)
    s = res.score("all formats", v)
    a, b = res.area(s, v, ["lingual"], "left", g), res.area(s, v, par, "left", g)
    rest = g.value[~(isl | isp)].max()
    return rank(a > rest and b > rest, a > median(g) and b > median(g)), dict(lingual=a, left_parietal=b, best_other=rest, median=median(g))


def bilateral_parietal(res, v):
    s = res.score("all formats", v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    g = res.regions(s, v)
    L, Rr = res.count(s, par, "left"), res.count(s, par, "right")
    x = res.area(s, v, ["inferiorparietal"], "left", g)
    one, two = L[0] > 0 and Rr[0] > 0, x > median(g)
    return rank(one and two, one or two), dict(left=L, right=Rr, left_inferiorparietal=x, median=median(g))


def above_median(res, v, fmt, areas, partial):
    s = res.score(fmt, v)
    g = res.regions(s, v)
    val = {f"{h} {n}": res.area(s, v, p, h, g) for n, p, h in areas}
    n = sum(x > median(g) for x in val.values())
    return rank(n == len(areas), n >= partial), dict(val, median=median(g))


def putamen_first(res, v):
    out, info = [], {}
    for fmt in ("beeps", "spoken"):
        g = res.regions(res.score(fmt, v), v)
        g = g[~g.index.str.startswith(("ctx-", "wm-", "lh-", "rh-"))]
        out.append(len(g) > 0 and g.index[0] == "Left-Putamen")
        info[fmt] = [f"{k} {r.value:.3f} ({r.significant:.0f}/{r.contacts})" for k, r in g.iterrows()]
    return rank(all(out), any(out)), info


def putamen_similar(res, v):
    s = res.score("spoken", v)
    p = res.area(s, v, ["Left-Putamen"], "left")
    st = [res.area(s, v, ["superiortemporal"], h) for h in ("left", "right")]
    n = sum(abs(p - x) <= 0.1 * x for x in st)
    return rank(n == 2, n == 1), dict(putamen=p, left_superiortemporal=st[0], right_superiortemporal=st[1])


def spoken_best_cortex(res, v, parcels=("superiortemporal",)):
    s = res.score("spoken", v)
    g = res.regions(s, v)
    pre = ("ctx-", "wm-") if v.m8 == "a" else ("lh-", "rh-")
    c = g[g.index.str.startswith(pre)]
    val = [res.area(s, v, parcels, h, g) for h in ("left", "right")]
    rest = c.value[~c.parcel.isin(parcels)]
    return rank(min(val) > rest.max(), min(val) > median(g)), dict(left=val[0], right=val[1], best_other=f"{rest.idxmax()} {rest.max():.3f}",
                                                                 above_right=int((rest > val[1]).sum()), above_left=int((rest > val[0]).sum()), median=median(g))


def dots_left_parietal(res, v, lobes=False):
    s = res.score("dots", v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    g = res.regions(s, v)
    x = res.area(s, v, par, "left", g)
    if lobes:                                     # second form of M8 (b): against the other lobes of both hemispheres
        lb = res.lobe(v)
        rest = pd.Series({f"{h} {l}": s[(lb == l) & (res.hemi == h) & (s > THRESH)].mean() for l in ("frontal", "parietal", "temporal")
                          for h in ("left", "right") if (l, h) != ("parietal", "left")})
    else:
        rest = g.value[~(g.parcel.isin(par) & (g.hemi == "left"))]
    return rank(x > rest.max(), x > median(g)), dict(left_parietal=x, best_other=f"{rest.idxmax()} {rest.max():.3f}", above=int((rest > x).sum()), median=median(g))


def dots_right_lower(res, v, which="a"):
    s, lb = res.score("dots", v), res.lobe(v)
    m = lambda h: (lb == "parietal") & (res.hemi == h) & ((s > THRESH) if which == "a" else True)
    a, b = s[m("left")].mean(), s[m("right")].mean()
    return R if b < a else N, dict(left=a, right=b, n=(int(m("left").sum()), int(m("right").sum())))


# --- best contacts ---------------------------------------------------------------------------------------------------
def top_three(res, v, fmt, test):
    s = res.score(fmt, v)
    sets = res.best(s)
    outs = [test(res, t) for t in sets]
    k = outs.index(best_outcome(outs))
    return outs[k], dict(contacts=[res.show(i, s) for i in sets[k]], choices=len({frozenset(t) for t in sets}), idx=sets[k])


def t_all(res, t):
    want = [("lingual", "left"), ("fusiform", "right"), ("superiorfrontal", None)]
    hit = lambda i, w: res.used[i] and res.parcel[i] == w[0] and (w[1] is None or res.hemi[i] == w[1])
    return rank(all(hit(i, w) for i, w in zip(t, want)), sum(any(hit(i, w) for i in t) for w in want) >= 2)


def t_beeps(res, t, parcels=("superiortemporal",)):
    h = [res.hemi[i] for i in t if res.parcel[i] in parcels]
    return rank(sorted(h) == ["left", "right", "right"], len(h) >= 2)


def t_spoken(res, t, parcels=("superiortemporal",)):
    n = sum(res.parcel[i] in parcels and res.hemi[i] == "left" for i in t)
    return rank(n == 3, n == 2)


def t_arabic(res, t, border=("lateraloccipital",)):
    groups = [set(border), {"middletemporal"}, {"superiorparietal"}]
    n = max(sum(res.parcel[i] in g for i, g in zip(p, groups)) for p in permutations(t))
    return rank(n == 3, n == 2)


def t_dots(res, t):
    near = "superiorparietal inferiorparietal supramarginal precuneus postcentral lateraloccipital cuneus".split()
    m = [i for i in t if res.parcel[i] in near]
    return rank(len(m) == 3 and any(res.parcel[i] == "superiorparietal" for i in m) and len({res.hemi[i] for i in m}) == 2, len(m) >= 2)


# --- spectral features -----------------------------------------------------------------------------------------------
def share(sig, pos, band):
    """Significant points of a band and the share of them that are positive."""
    m = sig[BANDS[band]]
    return int(m.sum()), (pos[BANDS[band]][m].mean() if m.any() else np.nan)


def over_sets(res, v, fmt, test):
    s = res.score(fmt, v)
    seen, outs = set(), []
    for t in res.best(s):
        if frozenset(t) in seen:
            continue
        seen.add(frozenset(t))
        pts = [res.points(i, fmt, v) for i in t]
        if any(p is None for p in pts):
            outs.append((N, dict(note="a best contact is below the threshold")))
            continue
        o, info = test(res, t, pts)
        outs.append((o, dict(info, contacts=[res.show(i, s) for i in t], choices=len(seen))))
    k = [o for o, _ in outs].index(best_outcome([o for o, _ in outs]))
    outs[k][1]["choices"] = len(seen)
    return outs[k]


def s_beeps(res, t, pts):
    held, first, info = 0, 0, {}
    for i, (sig, pos) in zip(t, pts):
        g, lo = share(sig, pos, "gamma"), share(sig, pos, "theta to low beta")
        b = BANDS["gamma"] | BANDS["theta to low beta"]
        p = (sig & pos)[b]
        early = p[:, TIMES < 0].sum() / max(p.sum(), 1)
        a = g[0] > 0 and g[1] > 0.5 and lo[0] > 0 and lo[1] > 0.5
        first += a
        held += a and early > 0.5
        info[res.name[i]] = f"gamma {g[0]} points, {g[1]:.2f} positive; theta to low beta {lo[0]}, {lo[1]:.2f}; positive before 0 s {early:.2f}"
    return rank(held == 3, held >= 1 or first == 3), info


def s_spoken(res, t, pts, parcels=("superiortemporal",)):
    use = [(i, p) for i, p in zip(t, pts) if res.parcel[i] in parcels]
    one, two, info = [], [], {}
    for i, (sig, pos) in use:
        h, th, al = (share(sig, pos, b) for b in ("high-frequency broadband", "theta", "alpha"))
        one.append(h[0] > 0 and h[1] > 0.5)
        two.append(th[0] > 0 and th[1] < 0.5 and al[0] > 0 and al[1] < 0.5)
        neg = (sig & ~pos)[BANDS["theta"] | BANDS["alpha"]].any(0)
        span = f"{TIMES[neg].min():.2f} to {TIMES[neg].max():.2f} s, {neg.mean() * 2:.2f} s in all" if neg.any() else "none"
        info[res.name[i]] = f"high-frequency {h[0]} points, {h[1]:.2f} positive; theta {th[0]}, {th[1]:.2f}; alpha {al[0]}, {al[1]:.2f}; decreases {span}"
    ok = lambda x: len(x) > 0 and (all(x) or sum(x) >= 2)          # readings (a) all of them, (b) at least two
    both = [a and b for a, b in zip(one, two)]
    return rank(ok(both), ok(one) or ok(two)), dict(info, superior_temporal=len(use))


def pooled(pts, band):
    k = [share(*p, band) for p in pts]
    n = sum(a for a, _ in k)
    return n, sum(a * b for a, b in k if a) / n if n else np.nan


def s_arabic(res, t, pts):
    al, h = pooled(pts, "alpha"), pooled(pts, "high-frequency broadband")
    one, two = al[0] > 0 and 0 < al[1] < 1, h[0] > 0 and h[1] > 0.5
    tot = sum(p[0][1:].sum() for p in pts)
    info = {b: f"{pooled(pts, b)[0]} points ({pooled(pts, b)[0] / max(tot, 1):.2f} of all), {pooled(pts, b)[1]:.2f} positive" for b in ("theta", "alpha", "beta", "gamma", "high-frequency broadband")}
    return rank(one and two, one or two), info


def s_dots(res, t, pts):
    al, be, h = (pooled(pts, b) for b in ("alpha", "beta", "high-frequency broadband"))
    n = sum([al[0] > 0 and al[1] < 0.5, be[0] > 0 and be[1] < 0.5, h[0] > 0 and h[1] > 0.5])
    info = {b: f"{pooled(pts, b)[0]} points, {pooled(pts, b)[1]:.2f} positive" for b in ("alpha", "beta", "high-frequency broadband")}
    for i, p in zip(t, pts):
        info[res.name[i]] = ", ".join(f"{b} {share(*p, b)[0]}/{share(*p, b)[1]:.2f}" for b in ("alpha", "beta", "high-frequency broadband"))
    return rank(n == 3, n == 2), info


# --- feature maps (Figure 9) -----------------------------------------------------------------------------------------
def well_represented(res, v):
    info, n = {}, 0
    for f in FORMATS:
        m = res.feature_maps(f, v)[0]
        q = m / max(m[1:].max(), 1)
        a, b = q[BANDS["4 to 30 Hz"]].mean(), q[BANDS["other"]].mean()
        n += a > b
        info[f] = f"4 to 30 Hz {a:.3f}, other {b:.3f}, contacts at the peak {m[1:].max():.0f}"
    return rank(n == 4, n >= 2), info


def auditory_high(res, v):
    info, inc, full = {}, [], []
    for f in ("spoken", "beeps", "arabic", "dots"):
        m = res.feature_maps(f, v)
        q = m[0] / max(m[0][1:].max(), 1)
        h = BANDS["high-frequency broadband"]
        n = m[0][h].sum()
        pos = m[1][h].sum() / n if n else np.nan
        a, b = q[h].mean(), q[BANDS["4 to 30 Hz"]].mean()
        info[f] = f"70 to 150 Hz map {a:.3f}, {pos:.2f} positive; 4 to 30 Hz map {b:.3f}"
        if f in ("spoken", "beeps"):
            inc.append(n > 0 and pos > 0.5)
            full.append(n > 0 and pos > 0.5 and a < b)
    return rank(all(full), all(inc) or any(full)), info


def positive_share(m, band):
    with np.errstate(invalid="ignore", divide="ignore"):
        return (m[1] / m[0])[BANDS[band]]


def direction(res, v):
    info, one = {}, True
    for f in FORMATS:
        m = res.feature_maps(f, v)
        th, be = (np.nanmean(positive_share(m, b)) if m[0][BANDS[b]].any() else np.nan for b in ("theta", "beta"))
        info[f] = f"theta {th:.2f}, beta {be:.2f} positive"
        if f != "spoken":
            one &= th > 0.5 and be > 0.5
        else:
            y = positive_share(m, "beta")
            has = ~np.isnan(y).all(0)
            y, t = np.nanmean(y[:, has], 0), TIMES[has]
            cuts = [c for c in TIMES[(TIMES >= -0.75) & (TIMES <= 0.75)] if (t < c).any() and (t >= c).any()
                    and y[t < c].mean() > 0.5 and y[t >= c].mean() < 0.5]
            two = th > 0.5 and len(cuts) > 0
            info["spoken beta"] = f"cuts with an increase before and a decrease after: {len(cuts)}" + (f", {cuts[0]:.2f} to {cuts[-1]:.2f} s" if cuts else "") + \\
                f"; share by quarter of the window " + " ".join(f"{y[(t >= a) & (t < a + 0.5)].mean():.2f}" if ((t >= a) & (t < a + 0.5)).any() else "none" for a in (-1, -0.5, 0, 0.5))
    return rank(one and two, one or two), info


def band_accuracy(res, f, v):
    m = res.feature_maps(f, v)
    out = {}
    for b in ("theta", "alpha", "beta", "high-frequency broadband"):
        k = m[:, BANDS[b]].reshape(3, -1)
        use = k[0] > 0
        if b.startswith("high"):
            use &= k[1] > 0.5 * k[0]
        out[b] = (k[2][use] / k[0][use]).mean() if use.any() else np.nan
    return out


def high_frequency_best(res, v):
    d = pd.DataFrame({f: band_accuracy(res, f, v) for f in FORMATS})
    h, low = d.loc["high-frequency broadband"], d.drop("high-frequency broadband")
    each = (h > low.max()).values & ~low.isna().any().values
    mean = h.mean() > low.mean(axis=1).max()
    return rank(mean and each.all(), mean or each.sum() >= 2), dict(d.round(3).to_dict(), mean=d.mean(axis=1).round(3).to_dict())


def below_30(res, v):
    d = pd.DataFrame({f: band_accuracy(res, f, v) for f in FORMATS}).drop("high-frequency broadband")
    ok = d > THRESH
    return rank(ok.values.all(), ok.all(axis=1).sum() == 2 or ok.all().sum() in (2, 3)), d.round(3).to_dict()


def sweep(res, test, vary=(), base=View(), seeds=True, **kw):
    """The outcome under the adopted readings, under each combination of the open readings, and under the five seeds."""
    from itertools import product
    opts = dict(m5=("a", "b"), m8=("a", "b"), m9=("a", "b"), m11=("a", "b", "b05", "c"), postcentral=(False, True))
    main = test(res, base, **kw)
    rows = []
    for combo in product(*[opts[k] for k in vary]):
        d = dict(zip(vary, combo))
        if d.get("m5") == "b" and d.get("m11") in ("b", "b05"):     # not run: two-sample test with M5 (b)
            continue
        rows.append(dict(d, outcome=test(res, replace(base, **d), **kw)[0]))
    s = [test(res, replace(base, seed=k), **kw) for k in range(5)] if seeds else []
    return main, pd.DataFrame(rows), s
E
cd $TMPDIR; cat > dev.py <<'E'
import sys,pickle,glob; sys.path.insert(0,"entries/rockhill-2024")
import warnings; warnings.filterwarnings("ignore")
import claim_tests as ct, numpy as np, pandas as pd
from claim_tests import *
C=[]
for p in sorted(glob.glob("run2/r*.pkl")): C+=pickle.load(open(p,"rb"))[1]
res=Results(C); V=View()
def go(name,test,vary,seeds=True,**k):
    m,t,s=sweep(res,test,vary,seeds=seeds,**k); print("\n##",name,"->",m[0]); print("  ",{a:(b if not isinstance(b,float) else round(b,3)) for a,b in m[1].items()})
    print("   readings:",t.groupby("outcome").size().to_dict(), "" if t.outcome.nunique()==1 else "\n"+t.to_string()); print("   seeds:",[x[0] for x in s])
sc=lambda f,v=V: res.score(f,v)
for m5 in "ab": print(m5,[(f,(sc(f,View(m5=m5))>THRESH).sum()) for f in FORMATS])
go("4a lingual",left_parietal_lingual,("m5","m8","m9","postcentral"))
go("4a bilateral",bilateral_parietal,("m5","m8","m9","postcentral"))
go("4b top",lambda r,v:top_three(r,v,"all formats",t_all),("m5","m9"))
go("5a beeps",lambda r,v:above_median(r,v,"beeps",[("st",["superiortemporal"],"left"),("st",["superiortemporal"],"right"),("ip",["inferiorparietal"],"right")],2),("m5","m8"))
go("putamen first",putamen_first,("m5","m8")); go("putamen similar",putamen_similar,("m5","m8"))
go("5b beeps top",lambda r,v:top_three(r,v,"beeps",t_beeps),("m5",)); go("5b spectral",lambda r,v:over_sets(r,v,"beeps",s_beeps),("m5","m11"))
go("6a spoken",spoken_best_cortex,("m5","m8")); go("6b top",lambda r,v:top_three(r,v,"spoken",t_spoken),("m5",)); go("6b spectral",lambda r,v:over_sets(r,v,"spoken",s_spoken),("m5","m11"))
go("7a",lambda r,v:above_median(r,v,"arabic",[("frontal",FRONTAL,"left"),("frontal",FRONTAL,"right"),("parietal",PARIETAL,"left"),("it",["inferiortemporal"],"left"),("it",["inferiortemporal"],"right")],3),("m5","m8"))
go("7b top a",lambda r,v:top_three(r,v,"arabic",t_arabic),("m5",)); go("7b top b",lambda r,v:top_three(r,v,"arabic",lambda r,t:t_arabic(r,t,"lateraloccipital bankssts fusiform inferiortemporal inferiorparietal".split())),("m5",))
go("7b spectral",lambda r,v:over_sets(r,v,"arabic",s_arabic),("m5","m11"))
go("8a best",dots_left_parietal,("m5","m8","postcentral")); go("8a lobes",dots_left_parietal,("m5","postcentral"),lobes=True)
go("8a frontal",lambda r,v:above_median(r,v,"dots",[("frontal",FRONTAL,"left"),("frontal",FRONTAL,"right")],1),("m5","m8"))
go("8a right a",dots_right_lower,("m5","postcentral")); go("8a right b",dots_right_lower,("m5","postcentral"),which="b")
go("8b top",lambda r,v:top_three(r,v,"dots",t_dots),("m5",)); go("8b spectral",lambda r,v:over_sets(r,v,"dots",s_dots),("m5","m11"))
for n,t in (("9 well",well_represented),("9 aud",auditory_high),("9 dir",direction),("9 best",high_frequency_best),("9 below",below_30)): go(n,t,("m5","m11"))
E
. venv/bin/activate; time python dev.py > dev.txt 2>&1; cat dev.txt | cut -c1-1200; date -u
```

```
real	0m0.031s
user	0m0.023s
sys	0m0.008s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 3, in <module>
    import claim_tests as ct, numpy as np, pandas as pd
  File "entries/rockhill-2024/claim_tests.py", line 385
    info["spoken beta"] = f"cuts with an increase before and a decrease after: {len(cuts)}" + (f", {cuts[0]:.2f} to {cuts[-1]:.2f} s" if cuts else "") + \\
                                                                                                                                                          ^
SyntaxError: unexpected character after line continuation character
Wed Dec 30 03:58:09 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; sed -i '385s/\\\\$/\\/' claim_tests.py; cd $TMPDIR; . venv/bin/activate; time python dev.py > dev.txt 2>&1; cut -c1-1100 dev.txt | head -c 28000; date -u
```

```
real	0m5.178s
user	0m5.214s
sys	0m0.273s
a [('arabic', np.int64(345)), ('dots', np.int64(212)), ('spoken', np.int64(792)), ('beeps', np.int64(272))]
b [('arabic', np.int64(491)), ('dots', np.int64(435)), ('spoken', np.int64(920)), ('beeps', np.int64(399))]

## 4a lingual -> not_reproduced
   {'lingual': nan, 'left_parietal': np.float64(0.76), 'best_other': np.float64(0.78), 'median': np.float64(0.698)}
   readings: {'not_reproduced': 12, 'partially_reproduced': 4} 
   m5 m8 m9  postcentral               outcome
0   a  a  a        False        not_reproduced
1   a  a  a         True        not_reproduced
2   a  a  b        False        not_reproduced
3   a  a  b         True        not_reproduced
4   a  b  a        False        not_reproduced
5   a  b  a         True        not_reproduced
6   a  b  b        False        not_reproduced
7   a  b  b         True        not_reproduced
8   b  a  a        False        not_reproduced
9   b  a  a         True        not_reproduced
[... 236 more lines not kept]
```

**Agent**

All the tests run in seconds on the saved results. The notebook will have a few figures, so I'm loading the chart guidance before writing it.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/004b1a1456b5a948ce217fe7291e9a19/dataviz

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
sed -n 200,420p tools/entry.py; cat schemas/entry.schema.json | head -c 5000; python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
print(json.dumps(s["properties"]["findings"],indent=1)[:6000]); print(json.dumps(s["properties"]["inputs"])[:900])
print(open("schemas/attempt.schema.json").read()[-3500:])
E
grep -rn "questions" tools/entry.py | head; ls questions | head -3; f=$(ls questions/*.yaml | head -1); head -40 $f; python3 -c "
import nbformat;nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:4]: print(c.cell_type,c.metadata,c.source[:1800]);print('---')
print(nb.metadata)"
```

```
<persisted-output>
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111/tool-results/bk2hpdsec.txt

Preview (first 2KB):
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

    requirements, lock = entry_dir / "requirements.in", entry_dir / "requirements.lock.txt"
    if not requirements.is_file():
        report.error(rel, "no requirements.in")
    elif not lock.is_file():
        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
    else:
        locked_for = LOCK_VERSION.search(lock.read_text()[:2000])
        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
                         f"says {entry['python']}; run `tools/entry.py lock`")
        pinned = {re.split(r"[=<>!~\[ ]", line, maxsplit=1)[0].lower().replace("_", "-")
                  for line in lock.read_text().splitlines() if line and not line.startswith((" ", "#"))}
        for line in requirements.read_text().splitlines():
            name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
it=s["properties"]["findings"]["items"]
for k,v in it["properties"].items(): print(k,json.dumps(v)[:420])
print(it.get("required")); print(json.dumps(it.get("allOf"))[:1500]); print(json.dumps(s["properties"]["inputs"])[:900])
e=json.load(open("schemas/entry.schema.json")); print(json.dumps(e["properties"])[:3000],e["required"])
E
ls questions | head -3; f=$(ls questions/*.yaml | head -1); head -30 $f; grep -n "summary\|sanity\|finding-\|embedded" tools/entry.py | head -40; grep -n -A12 -i "categorical" /tmp/claude-1001/bundled-skills/*/*/dataviz/references/palette.md | head -50; python3 -c "
import nbformat;nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
print(nb.metadata); print(nb.cells[0].source[:1500]); print([c.metadata for c in nb.cells[:6]])"
```

```
kind {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}
statement {"type": "string", "minLength": 1}
found {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}
about {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_und
severity {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that pa
datasets {"description": "For a finding about the data, in an attempt that used several datasets: the folders of the datasets it is about (000147, crcns-hc-18). Unset: the attempt's one dataset, or all of them.", "type": "array", "minItems": 1, "items": {"type": "string"}}
versions {"description": "For a finding about the data: the versions of the dataset the finding was seen in, as the archive names them (0.240503.0152). Unset: the version the attempt read. Give it when the finding was seen in another version, such as the one the paper cites, and list the version the attempt read too if t
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("claim_tests.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    postcentral: bool = False


class''','''    postcentral: bool = False
    onset: bool = False                            # variant: auditory formats with time zero at the sound's onset


class''')
rep('''        return a[:, FORMATS.index(fmt)]

    def variant''','''        if v.onset and fmt in ("spoken", "beeps"):
            return self.variant("sound onset as time zero", fmt)
        return a[:, FORMATS.index(fmt)]

    def variant''')
rep('d = pd.DataFrame(dict(region=key, parcel=self.parcel, hemi=self.hemi, s=score))[self.used]','d = pd.DataFrame(dict(region=key, parcel=self.parcel, hemi=self.hemi, s=score, sub=self.sub))[self.used]')
rep('''sig["mean"], sig["size"]
''','''sig["mean"], sig["size"]
        g["participants"] = d[d.s > THRESH].groupby("region")["sub"].nunique()
''')
rep('''(at most 5000)."""''','''(at most 60000)."""''')
rep("if len(out) > 5000:","if len(out) >= 60000:")
rep('''    seen, outs = set(), []
    for t in res.best(s):
''','''    seen, outs = set(), []
    sets = res.best(s)
    if prefer:                                     # among tied choices, those with most contacts in the named parcel
        n = [sum(res.parcel[i] == prefer for i in t) for t in sets]
        sets = [t for t, k in zip(sets, n) if k == max(n)]
    for t in sets:
''')
rep("def over_sets(res, v, fmt, test):","def over_sets(res, v, fmt, test, prefer=None):")
rep('''    outs[k][1]["choices"] = len(seen)
''','''    outs[k][1].update(choices=len(seen), choices_by_outcome={o: sum(x == o for x, _ in outs) for o in (R, P, N) if any(x == o for x, _ in outs)})
''')
rep('''    return outs[k], dict(contacts=''','''    by = {o: len({frozenset(t) for t, x in zip(sets, outs) if x == o}) for o in (R, P, N) if o in outs}
    return outs[k], dict(choices_by_outcome=by, contacts=''')
s=s[:s.index("def sweep(")]+'''# --- counts (Figure 3) -----------------------------------------------------------------------------------------------
PAPER = dict(zip(FORMATS, (360, 342, 962, 781)))      # Results, SVM classifier accuracy, paragraph 1 (expected values)


def judge_counts(n, total):
    """The criterion of fig3-significant-contact-counts on counts n (a dict by format)."""
    a = {f: abs(n[f] - PAPER[f]) <= 0.1 * PAPER[f] for f in FORMATS}
    b = {f: abs(n[f] / total - PAPER[f] / 2567) <= 0.1 * PAPER[f] / 2567 for f in FORMATS}
    k = max(sum(a.values()), sum(b.values()))
    order = min(n["spoken"], n["beeps"]) > max(n["arabic"], n["dots"])
    return rank(k == 4, k >= 2 or order), dict(n, matches_as_count=[f for f in a if a[f]], matches_as_fraction=[f for f in b if b[f]], auditory_above_visual=order)


def counts(res, v):
    return judge_counts({f: int((res.score(f, v) > THRESH).sum()) for f in FORMATS}, len(res.c))


def above_chance(res, v):
    from scipy import stats
    n, info = 0, {}
    for f in FORMATS:
        s = res.score(f, v)
        t = stats.ttest_1samp(s, 0.5)
        n += t.pvalue < 0.001 and s.mean() > 0.5
        info[f] = f"mean {s.mean():.4f}, t {t.statistic:.1f}, p {t.pvalue:.1e}"
    return rank(n == 4, n >= 2), info


def all_four(res, v, scores=None):
    s = np.stack([res.score(f, v) for f in FORMATS] if scores is None else scores)
    n = int((s > THRESH).all(0).sum())
    a, b = abs(n - 74) <= 7.4, abs(n / len(res.c) - 74 / 2567) <= 0.1 * 74 / 2567
    return rank(a or b, False), dict(contacts=n, fraction=n / len(res.c), as_count=a, as_fraction=b)


def network(res, v, any_format=False):
    s = np.stack([res.score(f, v) > THRESH for f in FORMATS])
    m, lb = (s.any(0) if any_format else s.all(0)), res.lobe(v)
    n = {l: int((m & (lb == l)).sum()) for l in ("frontal", "parietal", "temporal")}
    base = np.isin(lb, list(n)).mean()
    one, two = min(n.values()) > 0, sum(n.values()) > 0.5 * m.sum()
    return rank(one and two, one or two), dict(n, contacts=int(m.sum()), share=sum(n.values()) / max(m.sum(), 1), share_of_all_contacts=base,
                                               participants=dict(pd.Series(res.sub[m]).value_counts()))


# --- running a claim over its readings and the five seeds ------------------------------------------------------------
OUT = {}


def _short(x):
    if isinstance(x, (float, np.floating)):
        return round(float(x), 3)
    if isinstance(x, dict):
        return {str(k): _short(y) for k, y in x.items() if k != "idx"}
    if isinstance(x, (tuple, list)):
        return [_short(y) for y in x]
    return x.item() if isinstance(x, np.generic) else x


def sweep(res, claim, test, vary=(), quiet=False, **kw):
    """Prints and returns the outcome under the adopted readings, under each combination of the open readings, and under
    the five seeds. The final code's alpha of 0.05 (M11 b05) is a variant and does not count as a reading."""
    from itertools import product
    opts = dict(m5=("a", "b"), m8=("a", "b"), m9=("a", "b"), m11=("a", "b", "c", "b05"), postcentral=(False, True))
    main = test(res, View(), **kw)
    rows = []
    for combo in product(*[opts[k] for k in vary]):
        d = dict(zip(vary, combo))
        if d.get("m5") == "b" and d.get("m11") in ("b", "b05"):     # the two-sample test is run with M5 (a) only
            continue
        rows.append((d, test(res, View(**d), **kw)[0]))
    seeds = [test(res, View(seed=k), **kw) for k in range(5)]
    print(f"{claim}: {main[0]}")
    for k, x in _short(main[1]).items():
        print(f"    {k}: {x}")
    if rows:
        print("  every reading:")
        for d, o in rows:
            print("    " + ", ".join(f"{k} {x}" for k, x in d.items()) + f": {o}")
    print("  five seeds:", ", ".join(o for o, _ in seeds))
    differ = len({o for d, o in rows if d.get("m11") != "b05"} | {main[0]}) > 1
    if not quiet:
        OUT[claim] = dict(outcome=main[0], readings_differ=differ, seed_sensitive=len({o for o, _ in seeds}) > 1)
    return main, rows, seeds
'''
open("claim_tests.py","w").write(s)
E
cat > $TMPDIR/build.py <<'E'
import nbformat as nf, sys, os
sys.path.insert(0,os.path.dirname(__file__))
import texts
C=[]
def md(s): C.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*tags): 
    c=nf.v4.new_code_cell(s.strip()); 
    if tags: c.metadata["tags"]=list(tags)
    C.append(c)
T=texts.T
def concl(k): md("**Result: "+T[k][0]+".** "+T[k][1])
md(texts.HEADER)
code('''
import warnings
warnings.filterwarnings("ignore")
import numbers_seeg as ns            # first: it sets one linear-algebra thread per process
import claim_tests as ct
from claim_tests import FRONTAL, PARIETAL, TEMPORAL, View, sweep
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
pd.set_option("display.width", 200, "display.max_columns", 30, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8a8a"
''')
md('''## 1. The dataset

First the files themselves: which recordings are complete, what the tables hold, and how the trials compare with the paper's
description.''')
code('''
rows, tab = [], {}
for s in ns.SUBJECTS:
    t = tab[s] = ns.tables(s)
    names, _ = ns.used_channels(t)
    beh = t["beh"]
    if "pd_parser_sample" in beh:
        beh = beh[beh.pd_parser_sample.notna()]
    n = beh[~beh.response_trial.astype(bool)].trial_type.value_counts()
    rows.append(dict(sub=s, channels=len(t["channels"]), bad=(t["channels"].status == "bad").sum(), used=len(names), Hz=t["sidecar"]["SamplingFrequency"],
                     behaviour_rows=len(t["beh"]), with_photodiode=len(beh), fixation_events=(t["events"].trial_type == "FixationOnset").sum(),
                     catch=int(beh.response_trial.sum()), **{f: n.get(f, 0) for f in ns.FORMATS + ["written", "letter"]}))
d = pd.DataFrame(rows).set_index("sub")
print(d.to_string())
print("\\ncontacts with a position, not marked bad:", d.used.sum(), "(paper: 2,567 in the Results, 2,482 in the Methods)")
print("format columns: trials with a photodiode event, without catch trials (paper: 40 per format, 200 in all)")
print("beep numbers used:", sorted({int(x) for t in tab.values() for x in t["beh"][t["beh"].trial_type == "beeps"].number}))
top = [f for f in ns.files() if "/" not in f]
print("top-level files:", top, "| participants.tsv:", "participants.tsv" in top, "| event or behaviour descriptions:", [f for f in ns.files() if f.endswith(("events.json", "beh.json"))])
ids = [ns.files()[ns.ieeg_name(s, "task-numbers_run-1_ieeg.edf")]["id"] for s in ns.SUBJECTS]
print("distinct recordings by checksum:", len(set(ids)), "of", len(ids))
for s, i in zip(ns.SUBJECTS, ids):
    print("  sub-" + s, i)
''')
md('''### The recording of sub-80 is cut off

The header of each EDF file says how many data records follow. For sub-80 the deposited file holds 99 s of 1,141 s.''')
code('''
import numbers_seeg as ns
for s in ns.SUBJECTS:
    per_record, announced, held, seconds = ns.edf_sizes(s)
    print(f"sub-{s}: header {announced} records ({announced * seconds:.0f} s), file {held:.1f} records ({held * seconds:.0f} s)", "" if held == announced else "  <-- truncated")
''',"finding-truncated-recording")
md('''### The event times are not on the recording's clock

In the events files the first fixation is at 5.0 s for every participant but sub-84. That is what the published code leaves when it rewrites
the events file from a recording it has cropped to 5 s before the first event (`00_ieeg_preprocessing.py`, "fix audio timing", which
calls `utils.load_raw`). The deposited recordings are not cropped. Two signals inside the recordings show the shift: the photodiode, which
is on one of the auxiliary channels, and the response of auditory cortex to the sounds.''')
code('''
import numbers_seeg as ns, numpy as np
def auditory_t(x, fs, tr):
    """t of the 70 to 150 Hz power, auditory minus visual trials, from -1 to 1 s around the marked stimulus onset."""
    z = ns.spectrograms(x, x, [tr], (("stim_onset",),))[0]["stim_onset"][:, 1:][:, (ns.FREQS >= 70) & (ns.FREQS <= 150)].mean(1)
    a = tr.format.isin(["spoken", "beeps"]).values & ~tr["catch"].values
    v = tr.format.isin(["arabic", "dots", "written"]).values & ~tr["catch"].values
    t = (z[a].mean(0) - z[v].mean(0)) / np.sqrt(z[a].var(0) / a.sum() + z[v].var(0) / v.sum())
    return np.convolve(t, np.ones(9) / 9, "same")
for s, contact in (("73", "LHG3"), ("92", "LPH9")):
    t = ns.tables(s)
    names, _ = ns.used_channels(t)
    x, aux, fs = ns.load_recording(s, t, names)
    c = ns.clock_offset(s, t, aux, fs)
    print(f"sub-{s}: photodiode step at the fixation times as filed {c['as_filed']:.1f}, shifted by {c['photodiode']:.2f} s {c['score']:.1f} (channel {c['channel']})")
    if "sample" in c:
        print(f"   shift from pd_parser_sample in the behaviour table: {c['sample']:.3f} s")
    for name, tr in (("as filed", ns.trials(s, t, as_filed=True)), ("shifted", ns.trials(s, t, c["offset"], c["late"]))):
        y = auditory_t(x[names.index(contact)], fs, tr[tr.fixation > 3])
        print(f"   {contact} (Heschl's gyrus), auditory minus visual high-gamma power, {name}: peak t {y.max():.1f} at {ns.TIMES[y.argmax()]:+.2f} s")
del x
''',"finding-event-clock")
md('''### In seven participants the event called FixationOnset is the stimulus

The photodiode is lit from the fixation cross to the stimulus, about 1.1 s. In sub-78, 79 and 92 the marked fixation is where the
pulse begins. In sub-82, 83, 84, 85, 86, 90 and 91 it is where the pulse ends, so every event of those participants is about 1.1 s late. In sub-72 and 73 the
photodiode gives only a short pulse at the mark, and the auditory response (below) shows the mark is right.''')
code('''
import numbers_seeg as ns, numpy as np
for s in ("79", "84"):
    t = ns.tables(s)
    x, aux, fs = ns.load_recording(s, t, ns.used_channels(t)[0][:2])
    c = ns.clock_offset(s, t, aux, fs)
    tr = ns.trials(s, t, c["photodiode"])
    f = np.round(tr.fixation[~tr["catch"]].values * 1000).astype(int)
    f = f[(f > 3000) & (f < len(aux[c["channel"]]) - 3000)]
    w = np.median([aux[c["channel"]][i - 1600:i + 1600] for i in f], 0)
    print(f"sub-{s}, median photodiode ({c['channel']}) at times from the marked FixationOnset:", {float(k): int(w[1600 + round(k * 1000)]) for k in (-1.4, -1.2, -1.0, -0.6, -0.1, 0.1, 0.6, 1.0, 1.2, 1.4)})
    print("   step 1.1 s before the mark %.2f, 1.1 s after %.2f (share of the step at the mark, opposite sign); mark is the end of the pulse: %s" % (c["before"], c["after"], c["late"]))
''',"finding-fixation-mark")
md('''### In sub-84 the events are one trial out of step with the behaviour table

The behaviour table gives each trial's photodiode sample. In sub-84 its first row lies 31 s before the recording and has no event, and the last event has no row,
so the k-th event belongs to the (k+1)-th row. The sound durations added to the auditory events went to the wrong trials too.''')
code('''
import numbers_seeg as ns, numpy as np
t = ns.tables("84")
fix = t["events"].query("trial_type == 'FixationOnset'").onset.values
row = t["beh"][t["beh"].pd_parser_sample.notna()]
sample = row.pd_parser_sample.values / 1000
print("events", len(fix), "rows", len(sample))
print("first events (s)", fix[:4], " first rows (s)", sample[:4])
print("last events (s)", fix[-3:], " last rows (s)", sample[-3:])
print("events equal to the row of the same rank:", np.isclose(fix, sample).sum(), "; to the next row:", np.isclose(fix[:-1], sample[1:]).sum())
kind = row.trial_type.values
print("rows whose format changes when paired by the photodiode sample:", (kind[1:] != kind[:-1]).sum(), "of", len(kind) - 1)
''',"finding-sub84-trial-order")
md('''### Smaller points: sample column, units, auxiliary channels, trial timing''')
code('''
import numbers_seeg as ns, numpy as np
gap, iti = [], []
for s in ns.SUBJECTS:
    t = ns.tables(s)
    ev, tr = t["events"], ns.trials(s, t, as_filed=True)
    ok = ~tr["catch"].values
    if s != "84":
        gap += list((tr.onset - tr.fixation)[ok])
        off = ev[ev.trial_type == "ISI Onset"].onset.values
        iti += list((tr.fixation.values[1:] - off[:-1])[ok[1:] & ok[:-1]])
    ch = t["channels"]
    aux = [c for c in ch.name if c.upper().startswith(("EKG", "RES"))]
    print(f"sub-{s}: sample/onset {np.median(ev['sample'] / ev.onset):.0f} at {t['sidecar']['SamplingFrequency']:.0f} Hz; units column {ch.units.fillna('n/a').value_counts().to_dict()}, EDF header {sorted(set(ns.edf_header(s)['unit'][:-1]))}; "
          f"{len(aux)} auxiliary channels typed {set(ch[ch.name.isin(aux)].type)}")
print("fixation to stimulus, s, percentiles 0, 5, 50, 95, 100:", np.percentile(gap, [0, 5, 50, 95, 100]).round(3), "(paper: uniform, 0.5 to 1.5)")
print("end of stimulus to next fixation, s, percentiles 5, 25, 50, 75, 90:", np.percentile(iti, [5, 25, 50, 75, 90]).round(3), "(paper: uniform, 1.5 to 3.5)")
''',"finding-metadata-and-timing")
md('''## 2. The analysis

Every participant with a complete recording, on corrected times: load, reject trials, spectrograms of every contact, classification under every
reading, cluster tests at the significant contacts. This is the long cell (about 45 minutes, four processes).''')
code('''
INFO, CONTACTS = [], []
for s in ns.SUBJECTS:
    per_record, announced, held, _ = ns.edf_sizes(s)
    if held < announced:
        print(f"sub-{s} left out: truncated recording")
        continue
    info, contacts = ns.participant(s)
    INFO.append(info)
    CONTACTS += contacts
    print(f"sub-{s}: {info['contacts']} contacts, {sum(info['seconds']):.0f} s", flush=True)
res = ct.Results(CONTACTS)
''')
code('''
d = pd.DataFrame([dict(sub=i["sub"], contacts=i["contacts"], trials=i["trials"], kept=i["kept"], threshold_uV=i["threshold_uV"], flagged=len(i["flagged"]),
                       sd_uV=i["sd_uV"], catch=i["catch"], **{f: i["per_format"][f] for f in ns.FORMATS}) for i in INFO]).set_index("sub")
print(d.to_string())
print("contacts:", d.contacts.sum(), "; trials rejected:", (d.trials - d.kept).sum(), "of", d.trials.sum(), "; contacts marked bad by the rejection rule:", d.flagged.sum())
print("sd_uV: smallest, median and largest standard deviation over contacts, microvolts\\n")
c = pd.DataFrame([i["shift"] for i in INFO]).set_index("sub")
print("Shift of the events to the recording's clock (s), photodiode step at the shifted, next best (over 1 s away) and filed times")
print(c[["channel", "sample", "photodiode", "offset", "score", "next_best", "as_filed", "before", "after", "late"]].round(3).to_string())
k = c["sample"].notna()
print("photodiode step behind the photodiode sample, ms:", ((c.photodiode - c["sample"])[k] * 1000).round(0).to_dict(), "-> EDGE", ns.EDGE * 1000)

T = ns.TIMES
def response(q, key):
    m = q[key]
    return np.convolve((m[0] - m[1]) / m[2], np.ones(9) / 9, "same")
rows = []
for i in INFO:
    mine = [q for q in CONTACTS if q["sub"] == i["sub"] and ("superiortemporal" in q["label"] or "transversetemporal" in q["label"])]
    row = dict(sub=i["sub"], contacts=len(mine))
    for key, name in (("hg", "corrected"), ("hg marks as fixation", "clock only"), ("hg as filed", "as filed")):
        if mine and key in mine[0]:
            y = max((response(q, key) for q in mine), key=lambda y: y.max())
            row[name] = f"{y.max():.1f} at {T[y.argmax()]:+.2f} s"
    rows.append(row)
print("\\nResponse to sounds in superior temporal and Heschl contacts: highest t of auditory minus visual 70 to 150 Hz power, and its time from the sound's onset")
print(pd.DataFrame(rows).set_index("sub").fillna("same as corrected").to_string())

f = np.array([(q["fine"], q["acc"][0, 0, :4]) for q in CONTACTS if "fine" in q])
print(f"\\nAccuracies from every sample against every 4 ms, {len(f)} contacts x 4 formats: r {np.corrcoef(f[:, 0].ravel(), f[:, 1].ravel())[0, 1]:.3f}, mean difference {(f[:, 0] - f[:, 1]).mean():+.4f}, "
      f"mean absolute difference {np.abs(f[:, 0] - f[:, 1]).mean():.4f}, significant {(f[:, 0] > ns.THRESH).sum()} against {(f[:, 1] > ns.THRESH).sum()}")
print("labels: ", res.used.sum(), "contacts in a named region,", (~res.used).sum(), "unlabelled or in an ignored label")
print(pd.crosstab(res.sub, pd.Series(res.lobe(View()) + " " + res.hemi, name="lobe")).to_string())
''',"sanity")
md('''## 3. Claims

Each claim is run by `sweep` in `claim_tests.py`: its outcome under the adopted readings, under each combination of the readings the claims file leaves open, and under
five seeds. Readings: M5 inter-trial window (a) 0.5 s mirrored to 2 s, (b) unrepeated 2 s; M8 areas (a) each label, (b) pooled; M9 all formats (a) lowest accuracy, (b) trials
pooled; M11 significant points (a) one-sample cluster test, (b) two-sample cluster test, (c) image above 0.025; b05 is the final code's alpha, a variant. The first reading of each is the one the
claims file calls best supported and is adopted where they differ.

### How many contacts classify each format (Figure 3)''')
def quote(*ids):
    md("\n\n".join(f"`{i}`: {texts.Q[i]}" for i in ids))
quote("fig3-significant-contact-counts")
code('''
sweep(res, "fig3-significant-contact-counts", ct.counts, ("m5",))
print("\\nseeds, contacts per format:", [[int((res.score(f, View(seed=k)) > ns.THRESH).sum()) for f in ns.FORMATS] for k in range(5)], ns.FORMATS)
print("total classified:", len(res.c), "(paper 2,567; 2,403 of its contacts are in complete recordings)")
rows = []
def line(name, s):
    n = {f: int((s[f] > ns.THRESH).sum()) for f in ns.FORMATS}
    o, i = ct.judge_counts(n, len(res.c))
    rows.append(dict(analysis=name, **{f: f"{n[f]} ({100 * n[f] / len(res.c):.1f}%)" for f in ns.FORMATS}, match=" ".join(i["matches_as_fraction"]) or "none", outcome=o))
rows.append(dict(analysis="paper", **{f: f"{ct.PAPER[f]} ({100 * ct.PAPER[f] / 2567:.1f}%)" for f in ns.FORMATS}, match="", outcome=""))
line("main, M5 (a)", {f: res.score(f, View()) for f in ns.FORMATS})
line("M5 (b)", {f: res.score(f, View(m5="b")) for f in ns.FORMATS})
line("sounds from onset", {f: res.score(f, View(onset=True)) for f in ns.FORMATS})
for key in ("20 components", "final code", "marks as fixation", "as filed"):
    line(key, {f: res.variant(key, f) for f in ns.FORMATS})
line("marks as fixation, sounds from onset", {f: res.variant("marks as fixation" + (", sound onset" if f in ("spoken", "beeps") else ""), f) for f in ns.FORMATS})
print(pd.DataFrame(rows).to_string(index=False))
print("expected by chance above 0.675:", round(100 * __import__("scipy.stats").stats.binom.sf(27, 40, 0.5), 2), "%")
print("\\nMain analysis by participant, % of contacts significant")
print(pd.DataFrame({f: pd.Series(res.score(f, View()) > ns.THRESH).groupby(res.sub).mean() * 100 for f in ns.FORMATS}).round(1).assign(contacts=pd.Series(res.sub).value_counts()).to_string())
''',"claim:fig3-significant-contact-counts")
code('''
fig, ax = plt.subplots(1, 4, figsize=(12, 2.6), sharey=True, layout="constrained")
b = np.arange(0.15, 1.026, 0.025)
for a, f in zip(ax, ns.FORMATS):
    s = res.score(f, View())
    a.hist(s[s <= ns.THRESH], b, color=GREY, rwidth=0.9, label="not significant")
    a.hist(s[s > ns.THRESH], b, color=BLUE, rwidth=0.9, label="significant (above 0.675)")
    a.axvline(0.5, color="black", lw=0.8)
    a.set(title=f, xlabel="Accuracy")
    print(f, "accuracy from", round(s.min(), 3), "to", round(s.max(), 3), "; outside the axis:", int(((s < b[0]) | (s > b[-1])).sum()))
ax[0].set_ylabel("Contacts")
ax[0].legend(frameon=False, fontsize=7)
plt.show()
''')
concl("fig3-significant-contact-counts")
quote("fig3-accuracy-above-chance")
code('''sweep(res, "fig3-accuracy-above-chance", ct.above_chance, ("m5",))
print("\\nmean accuracy by participant")
print(pd.DataFrame({f: pd.Series(res.score(f, View())).groupby(res.sub).mean() for f in ns.FORMATS}).round(3).to_string())''',"claim:fig3-accuracy-above-chance")
concl("fig3-accuracy-above-chance")
quote("results-all-four-formats-74")
code('''
m, _, seeds = sweep(res, "results-all-four-formats-74", ct.all_four, ("m5",))
print("  contacts under five seeds:", [i["contacts"] for _, i in seeds], "; M5 (b):", ct.all_four(res, View(m5="b"))[1]["contacts"])
main = [res.score(f, View()) for f in ns.FORMATS]
print("  with the written format too:", ct.all_four(res, View(), main + [res.variant("main", "written")])[1]["contacts"], "; sounds from onset:", ct.all_four(res, View(onset=True))[1]["contacts"],
      "; 20 components:", ct.all_four(res, View(), [res.variant("20 components", f) for f in ns.FORMATS])[1]["contacts"])
print("  by participant:", dict(pd.Series(res.sub[(np.stack(main) > ns.THRESH).all(0)]).value_counts()))
''',"claim:results-all-four-formats-74")
concl("results-all-four-formats-74")
md("### All number formats together (Figure 4)")
quote("fig4a-left-parietal-lingual-highest","fig4a-parietal-bilateral-left-inferior")
code('''
sweep(res, "fig4a-left-parietal-lingual-highest", ct.left_parietal_lingual, ("m5", "m8", "m9", "postcentral"))
for v in (View(), View(m9="b"), View(m5="b"), View(m5="b", m9="b")):
    s = res.score("all formats", v)
    print(f"\\nM5 ({v.m5}), M9 ({v.m9}): left lingual {res.count(s, ['lingual'], 'left')} (significant contacts, contacts, participants); highest labels")
    print(res.regions(s, v)[["value", "significant", "contacts", "participants"]].head(8).round(3).to_string())
''',"claim:fig4a-left-parietal-lingual-highest")
concl("fig4a-left-parietal-lingual-highest")
code('''
sweep(res, "fig4a-parietal-bilateral-left-inferior", ct.bilateral_parietal, ("m5", "m8", "m9", "postcentral"))
print("  left, right: significant contacts, contacts, participants")
for v in (View(m8="b"), View(m8="b", m9="b"), View(m5="b", m8="b"), View(m5="b", m8="b", m9="b")):
    s = res.score("all formats", v)
    lb = res.lobe(v)
    x = pd.Series(s)[s > ns.THRESH].groupby([lb[s > ns.THRESH], res.hemi[s > ns.THRESH]]).agg(["mean", "size"]).drop("other", errors="ignore").sort_values("mean", ascending=False)
    print(f"  lobes ranked, M5 ({v.m5}), M9 ({v.m9}):", "; ".join(f"{h} {l} {r['mean']:.3f} (n {r['size']:.0f})" for (l, h), r in x.iterrows()))
''',"claim:fig4a-parietal-bilateral-left-inferior")
concl("fig4a-parietal-bilateral-left-inferior")
quote("fig4b-top-three-contacts")
code('''
t = lambda r, v: ct.top_three(r, v, "all formats", ct.t_all)
sweep(res, "fig4b-top-three-contacts", t, ("m5", "m9"))
for v in (View(m9="b"), View(m5="b"), View(m5="b", m9="b")):
    print(f"  M5 ({v.m5}), M9 ({v.m9}):", t(res, v)[1]["contacts"])
''',"claim:fig4b-top-three-contacts")
concl("fig4b-top-three-contacts")
quote("fig4-frontoparietotemporal-network")
code('''
sweep(res, "fig4-frontoparietotemporal-network", ct.network, ("m5",))
print("\\nRead as contacts significant for any one format:")
sweep(res, "fig4-frontoparietotemporal-network (any format)", ct.network, ("m5",), quiet=True, any_format=True)
''',"claim:fig4-frontoparietotemporal-network")
concl("fig4-frontoparietotemporal-network")
md("### Sounds: beeps and spoken numbers (Figures 5 and 6)")
code('''
def table(fmt, v=View(), n=10):
    print(f"\\n{fmt}, highest labels (M8 a)" + (", sounds from onset" if v.onset else ""))
    print(res.regions(res.score(fmt, v), v)[["value", "significant", "contacts", "participants"]].head(n).round(3).to_string())
''')
quote("fig5a-beeps-temporal-parietal")
code('''
AREAS = [("superiortemporal", ["superiortemporal"], "left"), ("superiortemporal", ["superiortemporal"], "right"), ("inferiorparietal", ["inferiorparietal"], "right")]
t = lambda r, v: ct.above_median(r, v, "beeps", AREAS, 2)
_, _, seeds = sweep(res, "fig5a-beeps-temporal-parietal", t, ("m5", "m8"))
print("  right inferior parietal and median under five seeds:", [(round(i["right inferiorparietal"], 3), round(i["median"], 3)) for _, i in seeds])
s = res.score("beeps", View())
print("  significant contacts, contacts, participants:", {f"{h} {n}": res.count(s, p, h) for n, p, h in AREAS})
print("  sounds from onset:", t(res, View(onset=True)))
table("beeps")
''',"claim:fig5a-beeps-temporal-parietal")
concl("fig5a-beeps-temporal-parietal")
quote("fig5a-6a-left-putamen-best-subcortical","fig6a-putamen-similar-to-superior-temporal")
code('''
sweep(res, "fig5a-6a-left-putamen-best-subcortical", ct.putamen_first, ("m5", "m8"))
for name, v in (("M5 (b)", View(m5="b")), ("sounds from onset", View(onset=True))):
    print(" ", name, ct.putamen_first(res, v)[1])
for f in ("beeps", "spoken"):
    s = res.score(f, View())
    print(f"  {f}: left putamen {res.count(s, ['Left-Putamen'], 'left')}, right putamen {res.count(s, ['Right-Putamen'], 'right')} (significant, contacts, participants); right value {res.area(s, View(), ['Right-Putamen'], 'right')}")
''',"claim:fig5a-6a-left-putamen-best-subcortical")
concl("fig5a-6a-left-putamen-best-subcortical")
code('''
m, _, _ = sweep(res, "fig6a-putamen-similar-to-superior-temporal", ct.putamen_similar, ("m5", "m8"))
print("  putamen as a share of left and right superior temporal:", round(m[1]["putamen"] / m[1]["left_superiortemporal"], 3), round(m[1]["putamen"] / m[1]["right_superiortemporal"], 3))
print("  sounds from onset:", ct.putamen_similar(res, View(onset=True)))
''',"claim:fig6a-putamen-similar-to-superior-temporal")
concl("fig6a-putamen-similar-to-superior-temporal")
quote("fig5b-beeps-top-three-contacts","fig5b-beeps-spectral-features")
code('''
HESCHL = ("superiortemporal", "transversetemporal")
sweep(res, "fig5b-beeps-top-three-contacts", lambda r, v: ct.top_three(r, v, "beeps", ct.t_beeps), ("m5",))
print("  M5 (b):", ct.top_three(res, View(m5="b"), "beeps", ct.t_beeps)[1]["contacts"])
print("  counting Heschl's gyrus as superior temporal:", [ct.top_three(res, v, "beeps", lambda r, t: ct.t_beeps(r, t, HESCHL))[0] for v in (View(), View(m5="b"))], "(M5 a, b)")
print("  sounds from onset:", ct.top_three(res, View(onset=True), "beeps", ct.t_beeps))
''',"claim:fig5b-beeps-top-three-contacts")
concl("fig5b-beeps-top-three-contacts")
code('''
def images(fmt, idx):
    """Coefficient images of three contacts, with the clusters of M11 (a) outlined."""
    fig, ax = plt.subplots(1, 3, figsize=(12, 3), sharey=True, layout="constrained")
    ext = [ns.TIMES[0], ns.TIMES[-1], 0.5, 50.5]
    for a, i in zip(ax, idx):
        im = res.c[i]["items"][0, "a", fmt]["image"].astype(float)[1:]
        sig, _ = res.points(i, fmt, View())
        h = a.imshow(im, origin="lower", aspect="auto", extent=ext, cmap="RdBu_r", vmin=-0.05, vmax=0.05)
        if sig[1:].any():
            a.contour(ns.TIMES, np.arange(1, 51), sig[1:].astype(float), [0.5], colors="black", linewidths=0.7)
        k = [0, 3, 7, 12, 19, 26, 33, 40, 49]
        a.set(title=f"sub-{res.sub[i]} {res.name[i]}", xlabel="Time from time zero (s)")
        a.set_yticks([j + 1 for j in k], [f"{ns.FREQS[j]:.0f}" for j in k])
        a.axvline(0, color="black", lw=0.6)
        print(f"{res.name[i]}: image from {im.min():.3f} to {im.max():.3f}; {100 * (np.abs(im) > 0.05).mean():.1f}% of points beyond the colour scale; {sig[1:].sum()} points in clusters")
    ax[0].set_ylabel("Frequency (Hz)")
    fig.colorbar(h, ax=ax, label="Coefficient (red: more during stimulus)")
    plt.show()
t = lambda r, v: ct.over_sets(r, v, "beeps", ct.s_beeps)
sweep(res, "fig5b-beeps-spectral-features", t, ("m5", "m11"))
print("  M11 (b):", t(res, View(m11="b"))[1])
images("beeps", ct.top_three(res, View(), "beeps", ct.t_beeps)[1]["idx"])
''',"claim:fig5b-beeps-spectral-features")
concl("fig5b-beeps-spectral-features")
quote("fig6a-spoken-superior-temporal-best")
code('''
sweep(res, "fig6a-spoken-superior-temporal-best", ct.spoken_best_cortex, ("m5", "m8"))
print("  M8 (b):", ct._short(ct.spoken_best_cortex(res, View(m8="b"))[1]))
print("  Heschl's gyrus joined to superior temporal, M8 (a), (b):", [ct.spoken_best_cortex(res, View(m8=k), HESCHL) for k in "ab"])
print("  sounds from onset, M8 (a), (b):", [ct.spoken_best_cortex(res, View(m8=k, onset=True)) for k in "ab"])
table("spoken")
''',"claim:fig6a-spoken-superior-temporal-best")
concl("fig6a-spoken-superior-temporal-best")
quote("fig6b-spoken-top-three-contacts","fig6b-spoken-spectral-features")
code('''
t = lambda r, v: ct.top_three(r, v, "spoken", ct.t_spoken)
m, _, seeds = sweep(res, "fig6b-spoken-top-three-contacts", t, ("m5",))
def tied(v):
    s = res.score("spoken", v)
    k = np.flatnonzero(s >= np.sort(s)[-3] - 1e-9)
    return k, f"{len(k)} contacts at or above the third highest accuracy ({np.sort(s)[-3]:.3f}); by label {pd.Series(res.label[k]).value_counts().to_dict()}; by participant {pd.Series(res.sub[k]).value_counts().to_dict()}"
print(" ", tied(View())[1])
print("  M5 (b):", tied(View(m5="b"))[1])
print("  choices by outcome under five seeds:", [i["choices_by_outcome"] for _, i in seeds])
print("  counting Heschl's gyrus:", ct.top_three(res, View(), "spoken", lambda r, t: ct.t_spoken(r, t, HESCHL))[1]["choices_by_outcome"])
''',"claim:fig6b-spoken-top-three-contacts")
concl("fig6b-spoken-top-three-contacts")
code('''
t = lambda r, v: ct.over_sets(r, v, "spoken", ct.s_spoken, prefer="superiortemporal")
m, _, _ = sweep(res, "fig6b-spoken-spectral-features", t, ("m5", "m11"))
print("\\nEvery contact tied for the best accuracy that lies in superior temporal cortex:")
for i in tied(View())[0]:
    if res.parcel[i] == "superiortemporal":
        sig, pos = res.points(i, "spoken", View())
        print("  ", res.show(i, res.score("spoken", View())), {b: "%d points, %.2f positive" % ct.share(sig, pos, b) for b in ("high-frequency broadband", "theta", "alpha")})
images("spoken", [i for i in tied(View())[0] if res.parcel[i] == "superiortemporal"][:3])
''',"claim:fig6b-spoken-spectral-features")
concl("fig6b-spoken-spectral-features")
md("### Arabic numerals (Figure 7)")
quote("fig7a-arabic-regions")
code('''
AREAS7 = [("frontal", FRONTAL, "left"), ("frontal", FRONTAL, "right"), ("parietal", PARIETAL, "left"), ("inferiortemporal", ["inferiortemporal"], "left"), ("inferiortemporal", ["inferiortemporal"], "right")]
t = lambda r, v: ct.above_median(r, v, "arabic", AREAS7, 3)
sweep(res, "fig7a-arabic-regions", t, ("m5", "m8"))
print("  M8 (b):", ct._short(t(res, View(m8="b"))[1]), "\\n  M5 (b), M8 (b):", ct._short(t(res, View(m5="b", m8="b"))[1]))
s = res.score("arabic", View())
print("  significant contacts, contacts, participants:", {f"{h} {n}": res.count(s, p, h) for n, p, h in AREAS7})
table("arabic")
''',"claim:fig7a-arabic-regions")
concl("fig7a-arabic-regions")
quote("fig7b-arabic-top-three-contacts","fig7b-arabic-spectral-features")
code('''
BORDER = "lateraloccipital bankssts fusiform inferiortemporal inferiorparietal".split()
wide = lambda r, v: ct.top_three(r, v, "arabic", lambda r, t: ct.t_arabic(r, t, BORDER))
_, _, seeds = sweep(res, "fig7b-arabic-top-three-contacts", wide, ("m5",))
print("  that was the junction as any bordering parcel (reading b); as lateraloccipital only (reading a):", [ct.top_three(res, v, "arabic", ct.t_arabic)[0] for v in (View(), View(m5="b"))], "(M5 a, b)")
print("  M5 (b):", wide(res, View(m5="b"))[1]["contacts"])
for k, (_, i) in enumerate(seeds):
    print("  seed", k, i["contacts"])
''',"claim:fig7b-arabic-top-three-contacts")
concl("fig7b-arabic-top-three-contacts")
code('''
t = lambda r, v: ct.over_sets(r, v, "arabic", ct.s_arabic)
_, _, seeds = sweep(res, "fig7b-arabic-spectral-features", t, ("m5", "m11"))
for k, (o, i) in enumerate(seeds):
    print("  seed", k, o, "alpha", i.get("alpha"), "; high-frequency", i.get("high-frequency broadband"))
images("arabic", wide(res, View())[1]["idx"])
''',"claim:fig7b-arabic-spectral-features")
concl("fig7b-arabic-spectral-features")
md("### Dots (Figure 8)")
quote("fig8a-dots-left-parietal-best","fig8a-dots-frontal-robust","fig8a-dots-right-parietal-lower")
code('''
sweep(res, "fig8a-dots-left-parietal-best", ct.dots_left_parietal, ("m5", "m8", "postcentral"))
print("\\nSecond form of M8 (b), against the other lobes of both hemispheres:")
sweep(res, "fig8a-dots-left-parietal-best (lobes)", ct.dots_left_parietal, ("m5", "postcentral"), quiet=True, lobes=True)
print("  M8 (b):", ct._short(ct.dots_left_parietal(res, View(m8="b"))[1]))
s, lb = res.score("dots", View()), res.lobe(View())
print("  contacts per lobe:", {f"{h} {l}": int(((lb == l) & (res.hemi == h)).sum()) for l in ("frontal", "parietal", "temporal") for h in ("left", "right")})
print("  left parietal: significant contacts, contacts, participants", res.count(s, PARIETAL, "left"))
table("dots")
''',"claim:fig8a-dots-left-parietal-best")
concl("fig8a-dots-left-parietal-best")
code('''
AREAS8 = [("frontal", FRONTAL, "left"), ("frontal", FRONTAL, "right")]
t = lambda r, v: ct.above_median(r, v, "dots", AREAS8, 1)
sweep(res, "fig8a-dots-frontal-robust", t, ("m5", "m8"))
print("  M8 (b):", ct._short(t(res, View(m8="b"))[1]), "\\n  M5 (b), M8 (b):", ct._short(t(res, View(m5="b", m8="b"))[1]))
print("  significant contacts, contacts, participants:", {h: res.count(res.score("dots", View()), FRONTAL, h) for h in ("left", "right")})
''',"claim:fig8a-dots-frontal-robust")
concl("fig8a-dots-frontal-robust")
code('''
def both(r, v):
    a, b = ct.dots_right_lower(r, v, "a"), ct.dots_right_lower(r, v, "b")
    return a[0] if a[0] == b[0] else a[0] + " (a) " + b[0] + " (b)", dict(significant_contacts=a[1], all_contacts=b[1])
sweep(res, "fig8a-dots-right-parietal-lower", both, ("m5", "postcentral"))
print("  with postcentral:", ct._short(both(res, View(postcentral=True))[1]))
s, lb = res.score("dots", View()), res.lobe(View())
for h in ("left", "right"):
    m = (lb == "parietal") & (res.hemi == h)
    print(f"  {h}:", {p: f"mean {s[m & (res.sub == p)].mean():.3f}, {int((s[m & (res.sub == p)] > ns.THRESH).sum())}/{int((m & (res.sub == p)).sum())}" for p in sorted(set(res.sub[m]))})
from scipy import stats
m = lb == "parietal"
print("  Mann-Whitney, all parietal contacts, left against right (not a test of the paper): p", round(stats.mannwhitneyu(s[m & (res.hemi == "left")], s[m & (res.hemi == "right")]).pvalue, 3))
''',"claim:fig8a-dots-right-parietal-lower")
concl("fig8a-dots-right-parietal-lower")
quote("fig8b-dots-top-three-contacts","fig8b-dots-spectral-features")
code('''
t = lambda r, v: ct.top_three(r, v, "dots", ct.t_dots)
sweep(res, "fig8b-dots-top-three-contacts", t, ("m5",))
print("  M5 (b):", t(res, View(m5="b"))[1]["contacts"])
''',"claim:fig8b-dots-top-three-contacts")
concl("fig8b-dots-top-three-contacts")
code('''
sweep(res, "fig8b-dots-spectral-features", lambda r, v: ct.over_sets(r, v, "dots", ct.s_dots), ("m5", "m11"))
images("dots", ct.top_three(res, View(), "dots", ct.t_dots)[1]["idx"])
''',"claim:fig8b-dots-spectral-features")
concl("fig8b-dots-spectral-features")
md("### Feature maps over all significant contacts (Figure 9)")
quote("fig9-theta-to-beta-well-represented","fig9-auditory-high-frequency-increases","fig9-theta-beta-direction")
code('''
sweep(res, "fig9-theta-to-beta-well-represented", ct.well_represented, ("m5", "m11"))
print("  M11 (c):", ct.well_represented(res, View(m11="c"))[1])
''',"claim:fig9-theta-to-beta-well-represented")
code('''
fig, ax = plt.subplots(3, 4, figsize=(12, 7), sharex=True, sharey=True, layout="constrained")
ext, k = [ns.TIMES[0], ns.TIMES[-1], 0.5, 50.5], [0, 3, 7, 12, 19, 26, 33, 40, 49]
for j, f in enumerate(ns.FORMATS):
    m = res.feature_maps(f, View())[:, 1:]
    with np.errstate(invalid="ignore", divide="ignore"):
        rows = (m[0] / m[0].max(), "Blues", 0, 1), (m[1] / m[0], "RdBu_r", 0, 1), (m[2] / m[0], "Blues", ns.THRESH, 1)
    for a, (y, cm, lo, hi) in zip(ax[:, j], rows):
        h = a.imshow(y, origin="lower", aspect="auto", extent=ext, cmap=cm, vmin=lo, vmax=hi)
        a.axvline(0, color="black", lw=0.6)
        if j == 3:
            fig.colorbar(h, ax=a)
    ax[0, j].set_title(f)
    ax[2, j].set_xlabel("Time from time zero (s)")
    print(f"{f}: at most {m[0].max():.0f} contacts at a point; {100 * (m[0] == 0).mean():.0f}% of points in no cluster (blank below); accuracy map {np.nanmin(rows[2][0]):.3f} to {np.nanmax(rows[2][0]):.3f}")
for a, t in zip(ax[:, 0], ("Contacts, share of peak", "Share positive", "Mean accuracy")):
    a.set_ylabel(t + "\\nFrequency (Hz)")
    a.set_yticks([i + 1 for i in k], [f"{ns.FREQS[i]:.0f}" for i in k])
plt.show()
''')
concl("fig9-theta-to-beta-well-represented")
code('''
sweep(res, "fig9-auditory-high-frequency-increases", ct.auditory_high, ("m5", "m11"))
print("  largest number of contacts at a 70 to 150 Hz point:", {f: int(res.feature_maps(f, View())[0][ct.BANDS["high-frequency broadband"]].max()) for f in ns.FORMATS})
print("  M11 (c):", ct.auditory_high(res, View(m11="c"))[1])
''',"claim:fig9-auditory-high-frequency-increases")
concl("fig9-auditory-high-frequency-increases")
code('''
sweep(res, "fig9-theta-beta-direction", ct.direction, ("m5", "m11"))
for v in (View(m5="b"), View(m11="b"), View(m11="c")):
    print(f"  M5 ({v.m5}), M11 ({v.m11}):", ct.direction(res, v)[1])
print("  share positive before and after 0 s:", {f: {b: [round(float(np.nanmean(ct.positive_share(res.feature_maps(f, View())[:, :, w], b))), 2) for w in (ns.TIMES < 0, ns.TIMES >= 0)] for b in ("theta", "beta")} for f in ns.FORMATS})
''',"claim:fig9-theta-beta-direction")
concl("fig9-theta-beta-direction")
quote("fig9-high-frequency-highest-accuracy","fig9-below-30hz-above-chance")
code('''
sweep(res, "fig9-high-frequency-highest-accuracy", ct.high_frequency_best, ("m5", "m11"))
print("  M11 (c):", ct.high_frequency_best(res, View(m11="c"))[1])
''',"claim:fig9-high-frequency-highest-accuracy")
concl("fig9-high-frequency-highest-accuracy")
code('''
sweep(res, "fig9-below-30hz-above-chance", ct.below_30, ("m5", "m11"))
print("  significant contacts whose clusters reach each band:", {f: {b: int(sum(res.points(i, f, View())[0][ct.BANDS[b]].any() for i in np.flatnonzero(res.score(f, View()) > ns.THRESH))) for b in ("theta", "alpha", "beta")} for f in ns.FORMATS},
      "of", {f: int((res.score(f, View()) > ns.THRESH).sum()) for f in ns.FORMATS})
''',"claim:fig9-below-30hz-above-chance")
concl("fig9-below-30hz-above-chance")
md("## Summary\n\n"+texts.SUMMARY)
code('''print(pd.DataFrame(ct.OUT).T.to_string())''')
nb=nf.v4.new_notebook(cells=C); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
out=sys.argv[1]
if len(sys.argv)>2:
    i=[k for k,c in enumerate(nb.cells) if "import claim_tests as ct" in c.source][0]
    nb.cells[i].source+="\nimport pickle\nns.participant = lambda s: pickle.load(open(f'%s/run2/r{s}.pkl','rb'))"%os.environ["TMPDIR"]
nf.write(nb,out)
E
cat > $TMPDIR/texts0.py <<'E'
import yaml,os
ROOT="
cl=yaml.safe_load(open(ROOT+"/claims/rockhill-2024.yaml"))["claims"]
Q={c["id"]:c["statement"].strip()+"\n\n> "+c["quote"].strip()+"\n\n("+c["source"]+")" for c in cl}
E
cat > $TMPDIR/texts.py <<'E'
from texts0 import *
HEADER="# x"; SUMMARY="x"
T={k:("x","x") for k in Q}
E
cd $TMPDIR; . venv/bin/activate; python build.py dev.ipynb dev && uv pip install -q ipykernel nbconvert && cp dev.ipynb entries/rockhill-2024/_dev.ipynb && cd entries/rockhill-2024 && time jupyter nbconvert --to notebook --execute --allow-errors --output-dir $TMPDIR --output devout.ipynb _dev.ipynb 2>&1 | tail -3; rm _dev.ipynb; cd $TMPDIR; cat > show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type!="code": continue
    print("\n#####",c.metadata.get("tags"))
    for o in c.outputs:
        if o.output_type=="stream": print(o.text)
        elif o.output_type=="error": print("ERROR",o.ename,o.evalue,"\n".join(o.traceback)[-1200:])
        elif "text/plain" in o.get("data",{}): print(o.data["text/plain"][:300])
E
python show.py devout.ipynb > devout.txt; wc devout.txt; grep -n ERROR devout.txt; date -u
```

```
[NbConvertApp] Converting notebook _dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2194227 bytes to /tmp/claude-1001/devout.ipynb

real	2m11.156s
user	1m32.904s
sys	0m5.492s
 1012  7368 66333 devout.txt
Wed Dec 30 04:03:28 UTC 2026
Shell cwd was reset to
```

**Agent**

No errors. I'm reading the full development output before writing any conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,330p devout.txt | cut -c1-700
```

```
##### None

##### None
     channels  bad  used      Hz  behaviour_rows  with_photodiode  fixation_events  catch  arabic  dots  spoken  beeps  written  letter
sub                                                                                                                                    
72        188    6   174  1000.0             146              146              146     18      28    28      26     24       22       0
73        200    3   189  1000.0             198              198              198     18      36    39      37     36       32       0
78        192    6   180  1000.0             188              188              188     19      34    36      34     36       29       0
79        202    8   186  1000.0             182              182              182     20      33    35      31     35       28       0
80        182   10   164  1000.0             166              166              166     18      28    32      31     33       24       0
82        266   10   248  1000.0             194              194              194     19      34    37      37     36       31       0
83        210    7   195  1000.0             194              194              194     19      35    37      37     36       30       0
84        182    3   171  1000.0             200              175              175     18      32    35      34     31       25       0
85        230    0   222  1000.0             200              151              151     15      26    29      25     30       26       0
86        224    3   213  1000.0             200              174              174     18      28    34      33     34       27       0
90        246    8   230  2000.0             250              218              218     21      27    35      32     36       33      34
91        228    6   214  2000.0             250              157              157     19      20    20      22     24       24      28
92        194    5   181  2000.0             250              215        
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 330,640p devout.txt | cut -c1-900
```

```
m5 a, m8 a, m9 a, postcentral True: not_reproduced
    m5 a, m8 a, m9 b, postcentral False: not_reproduced
    m5 a, m8 a, m9 b, postcentral True: not_reproduced
    m5 a, m8 b, m9 a, postcentral False: not_reproduced
    m5 a, m8 b, m9 a, postcentral True: not_reproduced
    m5 a, m8 b, m9 b, postcentral False: not_reproduced
    m5 a, m8 b, m9 b, postcentral True: not_reproduced
    m5 b, m8 a, m9 a, postcentral False: not_reproduced
    m5 b, m8 a, m9 a, postcentral True: not_reproduced
    m5 b, m8 a, m9 b, postcentral False: partially_reproduced
    m5 b, m8 a, m9 b, postcentral True: partially_reproduced
    m5 b, m8 b, m9 a, postcentral False: not_reproduced
    m5 b, m8 b, m9 a, postcentral True: not_reproduced
    m5 b, m8 b, m9 b, postcentral False: partially_reproduced
    m5 b, m8 b, m9 b, postcentral True: partially_reproduced
  five seeds: not_reproduced, not_reproduced, not_reproduced, not_reproduced, not_reproduced

M5 (a), M9 (a): left lingual (0, 6, 2) (significant contacts, contacts, participants); highest labels

                         value  significant  contacts  participants
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 640,1012p devout.txt | cut -c1-1000
```

```
LSTG-PHIP6: high-frequency 1013 points, 1.00 positive; theta 511, 1.00; alpha 384, 1.00; decreases none
    RSTG-PHIP10: high-frequency 696 points, 1.00 positive; theta 774, 0.00; alpha 907, 0.00; decreases -0.91 to 0.02 s, 0.93 s in all
    LHG1: high-frequency 1084 points, 1.00 positive; theta 466, 0.22; alpha 958, 0.00; decreases -0.82 to 0.23 s, 1.06 s in all
    superior_temporal: 3
    contacts: ['sub-83 LSTG-PHIP6 (wm-lh-superiortemporal) 1.000', 'sub-83 RSTG-PHIP10 (ctx-rh-superiortemporal) 1.000', 'sub-84 LHG1 (wm-lh-superiortemporal) 1.000']
    choices: 1540
    choices_by_outcome: {'reproduced': 880, 'partially_reproduced': 660}
  every reading:
    m5 a, m11 a: reproduced
    m5 a, m11 b: reproduced
    m5 a, m11 c: partially_reproduced
    m5 a, m11 b05: reproduced
    m5 b, m11 a: reproduced
    m5 b, m11 c: partially_reproduced
  five seeds: reproduced, reproduced, reproduced, reproduced, reproduced

Every contact tied for the best accuracy that lies in superior temporal cortex:
   sub-83 LSTG-PHIP6 (wm-lh-superiortemporal) 1.000 {'high-frequency broadband': '1013 points, 1.00 positive', 'theta': '511 points, 1.00 positive', 'alpha': '384 points, 1.00 positive'}
   sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000 {'high-frequency broadband': '1019 points, 1.00 positive', 'theta': '584 points, 0.78 positive', 'alpha': '712 points, 0.46 positive'}
   sub-83 LSTG-PHIP12 (ctx-lh-superiortemporal) 1.000 {'high-frequency broadband': '951 points, 1.00 positive', 'theta': '724 points, 0.65 positive', 'alpha': '1459 points, 0.09 positive'}
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E'
s=open("claim_tests.py").read()
s=s.replace('self.sub = np.array([q["sub"] for q in contacts])','self.sub = np.array([q["sub"] for q in contacts], dtype=object)').replace('self.name = np.array([q["name"] for q in contacts])','self.name = np.array([q["name"] for q in contacts], dtype=object)')
s=s.replace('cortex and white matter pooled), of M9','cortex and white matter pooled), of M9')
open("claim_tests.py","w").write(s)
b=open("/tmp/claude-1001/build.py").read()
b=b.replace('pd.set_option("display.width"','np.set_printoptions(legacy="1.25")          # plain numbers in printed tuples\npd.set_option("display.width"')
b=b.replace("ct.network, (\"m5\",), quiet=True, any_format=True)\n","ct.network, (\"m5\",), quiet=True, any_format=True);\n")
b=b.replace('''print("  M8 (b):", ct._short(ct.dots_left_parietal(res, View(m8="b"))[1]))''','''ct.OUT["fig8a-dots-left-parietal-best"]["readings_differ"] = True          # the second form of M8 (b) differs
print("  M8 (b):", ct._short(ct.dots_left_parietal(res, View(m8="b"))[1]))''')
b=b.replace('''for s, i in zip(ns.SUBJECTS, ids):
    print("  sub-" + s, i)''','''print("\\\\nchecksums (snapshot ids) of the files read, by participant: recording; channels, events, sidecar, electrodes, behaviour, wmparc")
for s, i in zip(ns.SUBJECTS, ids):
    small = [ns.ieeg_name(s, f"task-numbers_run-1_{k}") for k in ("channels.tsv", "events.tsv", "ieeg.json")] + [ns.ieeg_name(s, "space-ACPC_electrodes.tsv"),
             f"sub-{s}/beh/sub-{s}_task-numbers_run-1_beh.tsv", f"derivatives/freesurfer/sub-{s}/mri/wmparc.mgz"]
    print(f"  sub-{s}", i, "\\\\n       ", " ".join(ns.files()[f]["id"] for f in small))''')
open("/tmp/claude-1001/build.py","w").write(b)
E
cat > $TMPDIR/texts.py <<'E'
from texts0 import *
R,P,N="Reproduced","Partially reproduced","Not reproduced"
T={
"fig3-significant-contact-counts":(N,"""Under the adopted readings 345 contacts (14.4% of 2,403) classify Arabic numerals, 212 (8.8%) dots, 792 (33.0%)
spoken numbers and 272 (11.3%) beeps, where the paper has 14.0%, 13.3%, 37.5% and 30.4%. Only the Arabic count matches, and beeps do not exceed Arabic numerals. With the unrepeated
inter-trial window (M5 b) only spoken numbers match. All five seeds agree. The outcome turns on time zero for the sounds: taken from the sound's onset, a variant in
the claims file, 40.4% of contacts classify spoken numbers and 28.3% beeps, three of four formats match and the outcome would be partially reproduced. With the event times as filed, 1.1% to 4.4% of
contacts are significant."""),
"fig3-accuracy-above-chance":(R,"""The mean accuracy is above 0.5 for every format (0.547 to 0.643), with p below 1e-100 for all four, under both inter-trial windows and all five seeds. The
test treats contacts of one participant as independent, as the paper's does. By participant, 47 of the 48 means are above 0.5 (dots in sub-90 are at 0.498)."""),
"results-all-four-formats-74":(N,"""21 contacts (0.9%) are significant for all four formats, against 74 (2.9%); 21 to 28 over the five seeds, 15 of the 21 in sub-83. With the unrepeated inter-trial
window (M5 b) there are 69, which matches, so the outcome rests on the claims file's choice of the mirrored window. With sounds taken from their onset there are 58."""),
"fig4a-left-parietal-lingual-highest":(N,"""Left parietal labels rank near the top (left supramarginal 0.760, second of the labels, from one participant), but none of the six left lingual contacts is significant for all four
formats, so left lingual cortex has no value. With all trials classified together it has three significant contacts and does not lead. No reading reproduces the claim; two of the four combinations of M5 and M9 with M5 (b)
and M9 (b) give both areas above the median. Two participants have lingual contacts on the left."""),
"fig4a-parietal-bilateral-left-inferior":(N,"""Seven left and no right parietal contacts are significant for all four formats, and no left inferior parietal contact is, so neither part holds under the adopted readings.
The outcome depends on them: classifying all trials together gives one of the two parts, and the unrepeated inter-trial window gives both. Two of the five seeds give a partial result. The left parietal lobe has the highest mean of the lobes under
all four readings shown; the right one ranks between second and last or has no significant contact."""),
"fig4b-top-three-contacts":(N,"""The three best contacts are in left supramarginal (two) and left superior temporal cortex, all in sub-83. None of the paper's three areas is among them. With all trials
together one is under the right fusiform gyrus. No reading or seed reaches two of the three areas."""),
"fig4-frontoparietotemporal-network":(R,"""Of the 21 contacts significant in all four formats, 6 are frontal, 7 parietal and 7 temporal (95%, against 70% of all contacts). For contacts significant in any format the three
lobes hold 74%. Both inter-trial windows and all seeds agree. The criterion is easy to meet, since the implants themselves are mostly in these lobes, and 15 of the 21 contacts are from one participant."""),
"fig5a-beeps-temporal-parietal":(R,"""Left (0.787) and right (0.772) superior temporal and right inferior parietal cortex (0.732) are above the median of all labels (0.726), under every reading. The parietal part is
marginal: it rests on 3 of 23 contacts and falls just below the median in two of the five seeds, which then give a partial result."""),
"fig5a-6a-left-putamen-best-subcortical":(N,"""For beeps no left putamen contact is significant, and for spoken numbers the left putamen ranks third of the subcortical structures (0.719, 5 of 13 contacts), behind the left
amygdala (one contact) and hippocampus. With the unrepeated window (M5 b) it is first for spoken numbers only. When the sounds are taken from their onset, a variant, it is first for both (0.808 and 0.763). No participant has a right putamen contact."""),
"fig6a-putamen-similar-to-superior-temporal":(N,"""The left putamen's value (0.719) is 79% and 80% of those of left (0.910) and right (0.897) superior temporal cortex, outside the 10% margin under every reading and
seed, and with sounds taken from their onset."""),
"fig5b-beeps-top-three-contacts":(N,"""The three best contacts for beeps (0.958, 0.953, 0.944) are all in the white matter under left Heschl's gyrus, a parcel of its own in this atlas. Counted as superior temporal, the result would be
partial, since none is on the right. With sounds taken from their onset many contacts reach the same top accuracy and some choices of three match the paper."""),
"fig5b-beeps-spectral-features":(P,"""In all three best contacts the significant theta to low beta points are increases, and 77% to 85% of the positive points come before the end of the sound. Gamma has significant points in one
contact only, and only two of them, so all three parts hold in one contact. The outcome is weak: one of the five seeds gives not reproduced, as does the cut on the image (M11 c), and the final code's alpha of 0.05 gives reproduced."""),
"fig6a-spoken-superior-temporal-best":(P,"""Left (0.910) and right (0.897) superior temporal cortex are well above the median (0.736), but four labels rank higher: those of left Heschl's gyrus and the banks of the left superior temporal
sulcus, both next to it. Pooling cortex and white matter, or joining Heschl's gyrus, does not put both first. All readings and seeds agree."""),
"fig6b-spoken-top-three-contacts":(R,"""28 contacts reach an accuracy of 1, so the three best are not defined; 15 of them are in left superior temporal cortex, and by the claims file's rule for ties any choice counts. 455 of the 3,276 possible
choices (14%) are all in left superior temporal cortex. The result shows that such contacts are among the best, not that they are better than the right superior temporal (7) or left Heschl's (4) contacts."""),
"fig6b-spoken-spectral-features":(R,"""All 22 superior temporal contacts tied for the best accuracy have high-frequency broadband points in significant clusters, all of them increases. Theta and alpha are both mostly decreases in 13 of the
22. In the three contacts tested, two show the decreases, lasting about 1 s. With the cut on the image (M11 c) only one part holds."""),
"fig7a-arabic-regions":(R,"""All five areas are above the median label (0.732): left and right frontal (0.896, 0.899), left parietal (0.855), left and right inferior temporal (0.754, 0.766). An area counts by its best label, which favours
large ones; with each area pooled all five still pass, and only pooled values with the unrepeated window drop one (right inferior temporal)."""),
"fig7b-arabic-top-three-contacts":(N,"""The best contacts are under left lateral occipital cortex, in left supramarginal and under right fusiform cortex. They cover the temporal-occipital junction, but no middle temporal or superior parietal contact is
among them, under either reading of the junction. The order of the best contacts changes with the folds; one of the five seeds brings in a superior parietal contact and a partial result."""),
"fig7b-arabic-spectral-features":(R,"""Pooled over the three best contacts, significant alpha points go both ways (25% positive) and all high-frequency broadband points are increases. The result is fragile: in the other four seeds, whose best
contacts differ, alpha has no significant point or goes one way only, and the result is partial."""),
"fig8a-dots-left-parietal-best":(P,"""The best left parietal label (superior parietal, 0.852) is well above the median (0.725) but fifth of all labels, behind lateral occipital, parahippocampal and right postcentral labels with one to three significant contacts each. Compared lobe
by lobe, the left parietal lobe is first (0.759 pooled, next 0.745 for the left temporal lobe). It has fewer contacts (143) than the left temporal and both frontal lobes, as the paper says."""),
"fig8a-dots-frontal-robust":(R,"""The left (0.798) and right (0.750) frontal lobes, each valued by its best label, are above the median label (0.725). Pooled over their significant contacts (0.729 and 0.720 against a median of 0.721) they are at the median and the result is
partial. 16 of 262 left and 12 of 194 right frontal contacts are significant."""),
"fig8a-dots-right-parietal-lower":(R,"""Right parietal contacts have a lower mean than left ones, among significant contacts (0.728 against 0.759) and among all (0.572 against 0.575). The second difference is negligible (Mann-Whitney p = 0.98), and
both reverse when postcentral cortex is counted as parietal. The adopted lobe is the claims file's first, without it."""),
"fig8b-dots-top-three-contacts":(P,"""The three best contacts for dots are under left superior parietal cortex (0.983), under left lateral occipital cortex and in left supramarginal cortex: in and around the superior parietal lobule, but only on the left. All
five seeds agree. With the unrepeated window two of the three are in temporal cortex and the claim fails."""),
"fig8b-dots-spectral-features":(R,"""Over the three best contacts, alpha (0% positive) and beta (1% positive) points are decreases and high-frequency broadband points are all increases. No single contact shows all three. The five seeds agree; the cut on the image
(M11 c) does not."""),
"fig9-theta-to-beta-well-represented":(R,"""In every format the map of significant clusters is higher between 4 and 30 Hz (0.170 to 0.255 of its peak) than at other frequencies (0.022 to 0.104), under both cluster tests, both windows and all seeds. With the
published code's cut on the image (M11 c) in place of clusters it is not, in any format."""),
"fig9-auditory-high-frequency-increases":(R,"""For spoken numbers and beeps the significant 70 to 150 Hz points are all increases and rarer than those at 4 to 30 Hz. For spoken numbers up to 178 contacts share such a point. For beeps at most two do, no more than
for Arabic numerals, so there the finding rests on very few contacts."""),
"fig9-theta-beta-direction":(N,"""Neither part holds. Beta clusters are more often decreases for Arabic numerals (42% positive) and dots (36%), and close to even for beeps (49%). For spoken numbers beta goes the other way from the paper: decreases before the end of the
sound (19% positive) and increases after it (67%). Every reading and seed agrees."""),
"fig9-high-frequency-highest-accuracy":(R,"""Contacts with significant high-frequency broadband increases have the highest mean accuracy in every format (0.854 to 0.951, against 0.771 to 0.898 for theta, alpha and beta). For Arabic numerals, dots and beeps these are
at most three contacts at any point, so the high value there is that of a few very accurate contacts. With the cut on the image (M11 c) the order holds in the mean and not for Arabic numerals."""),
"fig9-below-30hz-above-chance":(R,"""Theta, alpha and beta have significant points in every format, in contacts whose mean accuracy is 0.771 to 0.898. The maps hold only contacts already above the threshold of 0.675, so the test shows that these bands take part in
significant contacts, not that they would classify alone. No classifier was run on them alone, here or in the paper."""),
}
TITLES={c["id"]:c["statement"] for c in cl}
OUTC={k:v[0] for k,v in T.items()}
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method."
HEADER="""
# Reproducing Rockhill et al. (2024) from OpenNeuro ds005415

Paper: Rockhill AP, et al. (2024). Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography. *PLOS ONE*.
[doi:10.1371/journal.pone.0313155](https://doi.org/10.1371/journal.pone.0313155). The claims file was written from the version of record (PMC11614211), the response to reviewers and the code the
paper links ([alexrockhill/numbers](https://github.com/alexrockhill/numbers), commit ccbf710).

Dataset: [OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0,
[doi:10.18112/openneuro.ds005415.v1.0.0](https://doi.org/10.18112/openneuro.ds005415.v1.0.0). It is the only published snapshot, so there was no choice to make. Files are read at their pinned
addresses, in memory; their checksums are printed in section 1.

What it holds: depth electrode (sEEG) recordings of the paper's 13 participants during its number task, with event and behaviour tables, contact positions and FreeSurfer
reconstructions. All 28 claims can be tested on it, on 12 participants, since one recording is cut off.

The event times in the files do not match the recordings, in three ways shown in section 1. The analysis corrects them, using the photodiode channel and the photodiode samples in the behaviour tables. With the
times as they are filed almost nothing can be classified.

| Claim | Status |
|---|---|
"""+"\n".join(f"| `{k}` | tested |" for k in Q)+"\n\nNo claim is blocked."
NAMES={R:"Reproduced",P:"Partially reproduced",N:"Not reproduced"}
SUMMARY="| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| `{k}` | {OUTC[k]} |" for k in Q)+"""

"""+FAIL+"""

How the analysis differs from the paper's:

- 12 of 13 participants (2,403 of 2,567 contacts), because the recording of sub-80 is truncated.
- Event times are corrected: moved to the recording's clock in 11 participants, 1.1 s earlier in 7, and paired again with the behaviour table in sub-84. Whether the published analysis used
  the times as filed is not known.
- Where the paper leaves the method open, the readings of the claims file are all run and the one it calls best supported is adopted. The inter-trial window (M5) and the definition of a significant point (M11)
  matter most.
- The paper's Methods centre the window on "number stimulus presentation"; the claims file takes the end of the sound for auditory formats, from the Results and the code. The sound's onset gives counts closer to the paper's, and is shown as a variant.
- Spectrograms are read every 4 ms, not every 1 ms, and the principal components are exact, not randomized. Accuracies from every sample agree (r = 0.96, mean difference 0.003).

What was found about the dataset:

- Event times count from 5 s before the first event of a cropped recording, 10 to 488 s away from the deposited recording's clock, in every complete recording but that of sub-84.
- In seven participants the event called FixationOnset is the stimulus, so all their events are 1.1 s late.
- In sub-84 the events are one trial out of step with the behaviour table.
- The recording of sub-80 holds 99 of 1,141 s.
- The fixation lasts 1.1 s and the next one follows the stimulus by 2.4 s in almost every trial; the paper describes both as random.
- The photodiode channels are not named, units and one sample column are wrong, and a fifth format (written) and letters are not described.
- The files give exactly the 2,567 contacts of the paper's Results.

The table below is the outcome of each claim as computed above, whether its open readings disagree, and whether the five seeds do.
"""
E
cd $TMPDIR; . venv/bin/activate; E=entries/rockhill-2024; python build.py $E/reproduce_rockhill_2024.ipynb && grep -n -i "rather\|—" texts.py build.py $E/*.py; python - <<'P'
# facts used in texts
import re
t=open("devout.txt").read()
i=t.index("Every contact tied for the best"); L=[l for l in t[i:].splitlines()[1:24] if "sub-" in l and "high-freq" in l]
n=0;lab={}
for l in L:
    th=re.search(r"'theta': '(\d+) points, (\S+) ",l); al=re.search(r"'alpha': '(\d+) points, (\S+) ",l)
    n+= th[2]!='nan' and float(th[2])<.5 and float(al[2])<.5
print(len(L),"both decreases",n)
P
date -u
```

```
22 both decreases 12
Wed Dec 30 04:04:44 UTC 2026
Shell cwd was reset to
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo checked out at ` branch `attempt/rockhill-2024`). The user's requests, in full substance:
- Follow `docs/protocol.md` exactly (version **`pilot-20`**), "Author" steps 1 to 5, then step 6 `python tools/entry.py handover entries/<name>`. Do not verify my own work. Entry name: `rockhill-2024`.
- Target: doi:10.1371/journal.pone.0313155, "Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography", OPENNEURO:ds005415, pinned snapshot **1.0.0**, DOI `10.18112/openneuro.ds005415.v1.0.0`.
- `claims/rockhill-2024.yaml` binds: do not change a claim's statement, expected values or criterion. Take missing method details from the paper (`paper/`), citing the passage; where the paper is open, step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block, and record the question for the paper's authors). Ask a reader only when I believe the claims file misreads the paper (`questions/rockhill-2024.yaml`; does not exist yet).
- Read the data anonymously at `urls[0]` from the GraphQL listing, in memory; no downloads of data files to disk; no unversioned bucket keys. Record in the notebook header why the version was chosen.
- Do NOT read `docs/pilot-notes.md` or other attempts (only fouke-2025 as a format example).
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. **Do not commit or push.**
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52658905201". Date 2026-12-30.
- Prose: plain; **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": ".
- Final message = report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked of a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed. Concise.
- Run every command in the foreground and wait. Time long commands on a subset first.
- Time: started 01:59 UTC, hard stop 06:59 UTC. At **06:14 UTC** stop analysing and finish (record untested claims as blocked, write the record, run checks). Check with `date -u`.

## 2. Key Technical Concepts
sEEG spectrograms (Morlet, 50 frequencies 1-250 Hz, 7 cycles, plus 0.1-40 Hz voltage row), z-scoring by median/sd over -2.5..2 s around fixation, PCA through the Gram matrix (50 whitened components, limited to rank n_train-1), linear SVC, six shuffled folds, threshold 27/40 = 0.675, cluster permutation tests (numba, MNE's definition), wmparc labels within 3 mm, five seeds, readings M5/M8/M9/M11/postcentral, photodiode clock alignment, BIDS/OpenNeuro.

## 3. Files and Code Sections
**In the entry dir `entries/rockhill-2024/` (all created by me):**
- `numbers_seeg.py`: loader/analysis helper. Functions: `files, read, tsv, tables, duration, trials(sub,t,offset,late,as_filed), used_channels, edf_header, edf_sizes, load_recording (whole EDF, x, aux, fs), photodiode_scores, clock_offset (returns channel, photodiode, score, next_best, as_filed, sample, offset, before, after, late), rejection, Spectrogram, index, mirror, spectrograms, folds, classify, gram, one_sample_clusters, two_sample_clusters, labels, participant(sub)` -> (info, contacts). `EDGE=0.020`, `DECIM=4`, `SEEDS` from `fig3-significant-contact-counts` (+0,1000..4000), `PERM_SEEDS` from `fig9-theta-to-beta-well-represented`. Its docstring documents the source of each parameter. **Unchanged since the run2 pickles were made**, so the pickled results equal what the real run should give.
- `claim_tests.py`: criteria (`View`, `Results`, one test per claim, `sweep`, `OUT`).
- `requirements.in`: autoreject, matplotlib, mne, nibabel, numba, numpy, pandas, requests, scikit-learn, scipy.
- STILL TO CREATE: `entry.yaml`, `requirements.lock.txt` (by lock), the notebook `reproduce_rockhill_2024.ipynb`, `README.md`.

**In `$TMPDIR` = `/tmp/claude-1001`:** `venv/` (activate with `. venv/bin/activate`; has the entry's packages plus nbformat, pyyaml, jsonschema, ipykernel, nbconvert); `run2/r<sub>.pkl` (full results for 12 participants, final helper code); `build.py` (notebook builder: `python build.py <out.ipynb> [dev]`; with `dev` it patches `ns.participant` to load run2 pickles; **the deposited notebook must be built WITHOUT `dev`**); `texts0.py` (Q quotes from claims); `texts.py` (currently PLACEHOLDERS: must define `HEADER`, `SUMMARY`, and `T = {claim id: (label, text)}`; build.py makes "**Result: label.** text" cells); `show.py` (prints outputs of an executed notebook); `devout.txt` (full dev output, 1012 lines; numbers below); `repo/` (clone of the paper's code at ccbf710).

build.py layout: header, 1. dataset with tagged cells `finding-truncated-recording`, `finding-event-clock`, `finding-fixation-mark`, `finding-sub84-trial-order`, `finding-metadata-and-timing`; 2. analysis (long cell), `sanity` cell; 3. claims (`claim:<id>` tags, all 28 claims tested); "## Summary" + a cell printing `ct.OUT`.

**Formats:** entry.yaml like fouke-2025 (schema_version 1, name, type reproduction, title, description, license Apache-2.0, python set by lock, notebooks [path,title,runtime_minutes], helpers, related [`openneuro:ds005415/1.0.0` uses_data, `doi:10.1371/journal.pone.0313155` reproduces]). README like fouke's: intro, outcome table, required sentence, what was checked, file list. Attempt record `attempts/rockhill-2024-01.yaml`: schema_version 3, id, datasets [archive openneuro, id ds005415, version "1.0.0", doi, relation primary], paper, date, entry, provenance, inputs (what, source), outcomes (claim, outcome, notebook, output, measured, assumed, seed_sensitive, notes, deviations), findings (kind, about, severity, statement, notebook, output). Questions file format: `dataset:`, `paper:`, `questions:` list with claim, asked, question, passage, why (see questions/adams-2017.yaml head; one-dataset papers used `dataset: physionet:tappy`, so `dataset: openneuro:ds005415`).

I changed no file I did not create. (A temporary `_dev.ipynb` in the entry dir was removed. A `__pycache__` may exist in the entry dir; it is mine and can be deleted.)

## 4. Errors and fixes
- sub-80 read failed: its EDF is truncated (see findings); participant left out.
- Channel-name assertion failed for 78, 83, 86: EDF labels are cut to 16 characters ("RMFGACING10-2000"); assertion relaxed, order confirmed.
- `mne._freesurfer` attribute error: now `from mne._freesurfer import read_freesurfer_lut`.
- Line continuation typo in claim_tests.py fixed.
- First runs used event times as filed and gave almost no significant contacts; discovered the clock errors and corrected (below). Older `r*.pkl` directly in $TMPDIR are obsolete.
- Repeated system/user notes: make slow commands finish sooner, run independent parts in parallel, keep checks to about a minute unless needed, do not skip checks, do not overload the machine, look before deleting things I did not create.

## 5. Problem Solving: findings and results
**Checks run and results**
- Morlet power vs MNE: r > 0.9999999. Classifier vs sklearn randomized PCA: identical at 50 components (image r 0.99999999), 20 components identical accuracy on one contact and image r 0.99, in a second test 0.514 vs 0.556. One- and two-sample cluster masks agreed with MNE on one contact, but both were empty there (weak check). 1 ms vs 4 ms sampling: r 0.956, mean difference +0.0027, mean absolute 0.0253, significant 38 vs 36 over 55 contacts x 4 formats.
- Dev notebook executed end to end on pickles with no errors (2 min 11 s). **Not yet run:** `entry.py lock`, `check`, `run`/`all`, `handover`. Figures have not been looked at.
- Analysis time over 12 participants 2,746 s (45.8 min), peak memory about 3.8 GB. Expected notebook total about 49 min (limit 60).

**Dataset findings**
1. (critical; `finding-event-clock`; metadata_error) events.tsv onsets are not on the recording's clock in 11 of the 12 readable participants (all but 84; 80 unknown): first fixation is at about 5.0 s; real shifts (s) 72 487.57, 73 10.22, 78 36.73, 79 343.95, 82 138.95, 83 24.97, 85 131.615, 86 240.959, 90 111.428, 91 102.915, 92 68.018. Shown by the photodiode in an auxiliary channel, `pd_parser_sample` (85, 86, 90, 91, 92) and auditory cortex response (e.g. sub-73 LHG3 peak t 1.5 as filed, 7.9 at +0.27 s shifted; sub-92 LPH9 1.3 vs 9.2 at +0.22 s). Consistent with the published code `00_ieeg_preprocessing.py` "fix audio timing", which rewrites events from a recording cropped by `utils.load_raw`.
2. (critical; `finding-fixation-mark`) In 82, 83, 84, 85, 86, 90, 91 the event called FixationOnset is the END of the 1.1 s photodiode pulse, i.e. the stimulus, so all events are about 1.1 s late. In 78, 79, 92 the mark is the pulse start; 72, 73 have only a short pulse at the mark and auditory response shows the mark is right. Auditory response at +0.15 to +0.26 s after correction vs -0.84 to -0.91 s with clock-only correction.
3. (critical; `finding-sub84-trial-order`) sub-84: 0 of 175 events match the same-rank behaviour row, 174 match the next; first row at -30.761 s, last event 923.239 s has no row; 137 of 174 rows change format; sound durations were added to wrong trials.
4. (major; `finding-truncated-recording`; format_error or data_missing) sub-80 EDF header 9,128 records (1,141 s), file holds 791.8 (99 s); 164 contacts lost. Only snapshot is 1.0.0 and the draft is unchanged, so no fixed version.
5. (minor; `finding-metadata-and-timing`) sub-92 `sample` column at 1000 Hz while recording is 2000 Hz; units column n/a or V for 72, 73, 78, 79, 80, 82, 83 while EDF says uV; 6 to 8 EKG/reserve channels typed SEEG, photodiode channel among them undocumented; no participants.tsv (age, sex), no events.json/beh.json; "written" (all) and "letter" (90, 91, 92; 250 trials) formats not described in README or paper.
6. (minor; same cell) no jitter: fixation to stimulus 1.093 to 1.121 s (paper uniform 0.5 to 1.5); stimulus end to next fixation median 2.429 s, 5th to 75th percentile 2.41 to 2.44 (paper 1.5 to 3.5).
7. Trials with photodiode events fewer than the paper's 40 per format: non-catch per format 20 to 39 (e.g. sub-91 20/20/22/24); rows 146 to 218 with photodiode.
8. Contacts with position and not bad: exactly 2,567 (Results' total; Methods say 2,482): paper_inconsistency. 2,403 analysed. All 13 EDF checksums distinct.
Paper findings: methods_unavailable (inter-trial window construction M5; time zero for sounds; what is mapped for "all formats" M9; area values M8; which test/points M11), code_mismatch (final code 20 components, -0.25 to 0.75 s, five formats vs Methods 50, -1 to 1 s, four; code's audio-timing step writes cropped event times), paper_inconsistency (2,482 vs 2,567).

**Outcomes (adopted readings M5 a, M8 a, M9 a, M11 a, no postcentral; seed 0). "A" = readings differ, so `assumed: true`; "S" = seed_sensitive**
| claim | outcome | key numbers |
|---|---|---|
| fig3-significant-contact-counts | not_reproduced | arabic 345 (14.4%), beeps 272 (11.3%), spoken 792 (33.0%), dots 212 (8.8%), total 2403; measured order Arabic, beeps, spoken, dots, total = [345,272,792,212,2403]; five seeds arabic 324-350, dots 208-221, spoken 788-806, beeps 272-288. M5(b) 491/399/920/435(dots) also not. Variant sounds from onset: spoken 972 (40.4%), beeps 681 (28.3%) -> 3 of 4 match, partially. 20 comps 331/317/678/243; final code 252/223/284/199; marks as fixation 325/191/425/275; as filed 65/27/105/35 (2.7/1.1/4.4/1.5%); marks+onset 325/750/1053/275 partially. Chance 0.83% |
| fig3-accuracy-above-chance | reproduced | means arabic .5615, dots .5472, spoken .6430, beeps .5597; p <= 9.6e-116 |
| results-all-four-formats-74 | not_reproduced A | 21 (0.9%), seeds 21-28; M5(b) 69 matches; with written 15; onset 58; 20 comps 32; 15 of 21 in sub-83 |
| fig4a-left-parietal-lingual-highest | not_reproduced A | left lingual 0 of 6 significant (2 participants); left parietal .760, best other .780 (ctx-lh-superiortemporal), median .698; partial under M5b+M9b |
| fig4a-parietal-bilateral-left-inferior | not_reproduced A S | left 7/143, right 0/75, left inferiorparietal none; reproduced under M5(b), partial under M5(a)+M9(b); seeds N,N,N,P,P; left parietal ranks first among lobes in all four |
| fig4b-top-three-contacts | not_reproduced | sub-83 LTPO2, LTPO5 (lh supramarginal) .833, .811, LTPO1 (lh superiortemporal) .780; no reading matches |
| fig4-frontoparietotemporal-network | reproduced | frontal 6, parietal 7, temporal 7 of 21 (95% vs 70% of all contacts), 15 from sub-83; any format 184/101/519 of 1089 (74%) |
| fig5a-beeps-temporal-parietal | reproduced S | left ST .787, right ST .772, right IP .732 (3/23), median .726; seeds R,R,R,P,P |
| fig5a-6a-left-putamen-best-subcortical | not_reproduced A | putamen beeps 0/13, spoken 5/13 .719 third (Left-Amygdala .786 from 1 contact, Left-Hippocampus .729); M5(b) partial (spoken first .751); onset variant first in both (.808, .763); no right putamen contacts |
| fig6a-putamen-similar-to-superior-temporal | not_reproduced | .719 vs .910 and .897 (79%, 80%) |
| fig5b-beeps-top-three-contacts | not_reproduced | sub-83 LHESCHL1 .958, sub-92 LPH8 .953, sub-83 LHESCHL3 .944, all wm-lh-transversetemporal; with Heschl partial; onset variant reproduced only via ties (285 of 7,770 choices) |
| fig5b-beeps-spectral-features | partially_reproduced A S | one contact holds (LHESCHL1 gamma only 2 points); theta to low beta positive in all, 77-85% before 0 s; M11c not; b05 reproduced; seeds P,P,P,N,P |
| fig6a-spoken-superior-temporal-best | partially_reproduced | left .910, right .897; 4 labels above (transversetemporal 1.000, bankssts .948), median .736 |
| fig6b-spoken-top-three-contacts | reproduced | tie: 28 contacts at 1.000, 15 in left superiortemporal; 455 of 3,276 choices reproduce, 1,365 partial, 1,456 not |
| fig6b-spoken-spectral-features | reproduced A | 880 of 1,540 choices reproduce, 660 partial; high-frequency positive in all 22 tied STG contacts; decreases about 1 s; sub-83 left contacts show theta increases; M11c partial |
| fig7a-arabic-regions | reproduced A | left/right frontal .896/.899, left parietal .855, left/right IT .754/.766, median .732; partial under M5b+M8b |
| fig7b-arabic-top-three-contacts | not_reproduced S | sub-92 LOLES2 (wm-lh-lateraloccipital) .967, sub-83 LTPO5 (lh supramarginal) .957, sub-91 RITGFUS3 (wm-rh-fusiform) .952; seeds N,N,N,N,P |
| fig7b-arabic-spectral-features | reproduced A S | alpha 1026 points 25% positive, HF 1102 100% positive; seeds R,P,P,P,P |
| fig8a-dots-left-parietal-best | partially_reproduced (A: second form of M8 b, lobes, gives reproduced) | .852 (21/143), 4 labels above, best wm-lh-lateraloccipital .890, median .725; M8b .759, 7 above; against lobes first (.852 is max-label value printed; best other lobe left temporal .745; pooled .759 also above it) |
| fig8a-dots-frontal-robust | reproduced A | left .798, right .750, median .725; partial under M8b |
| fig8a-dots-right-parietal-lower | reproduced A | significant .728 vs .759 (n 11, 21), all .572 vs .575 (75, 143); with postcentral not (.762 vs .759, .583 vs .573); Mann-Whitney p .983 |
| fig8b-dots-top-three-contacts | partially_reproduced A | sub-72 LPLS1 (wm-lh-superiorparietal) .983, sub-92 LOLES2 .956, sub-83 LTPO2 (lh supramarginal) .934, all left; M5b not |
| fig8b-dots-spectral-features | reproduced A | alpha 0%, beta 1%, HF 100% positive; M11c not |
| fig9-theta-to-beta-well-represented | reproduced A | 4-30 Hz vs other: arabic .178/.023, dots .170/.022, spoken .255/.104, beeps .203/.048; M11c not (M5a) |
| fig9-auditory-high-frequency-increases | reproduced A | spoken map .138, beeps .003 (at most 2 contacts at any point), 100% positive; M11c partial |
| fig9-theta-beta-direction | not_reproduced | theta/beta positive share arabic .86/.42, dots .36/.36, beeps .67/.49, spoken theta .43; spoken beta by quarter .10 .28 .64 .89 (decrease then increase, opposite); not under every reading |
| fig9-high-frequency-highest-accuracy | reproduced A | mean HF .920 vs theta .801, alpha .798, beta .815; each format; M11c partial |
| fig9-below-30hz-above-chance | reproduced | bands .771 to .898, all above .675; by construction (maps hold only significant contacts) |

Tally: reproduced 14, partial 4 (5b spectral, 6a, 8a best, 8b top), not reproduced 10.

**Assumptions/deviations to record:** event times corrected (three corrections); sub-80 missing; catch trials left out (code 08); 4 ms sampling and event rounding (max 2 ms); components limited to training rank (n_train-1) when below 51; Gram PCA; pooled "all" at a 0.675 threshold and only seed 0 (seed runs of M9 b not made); M5(b) and pooled formats only under the claim's own seed; two-sample test with M5(a) only; rejection threshold by autoreject 0.5.2 on 4 ms data (9 of 2,191 trials rejected, no contact flagged so that variant is moot); offset for participants without photodiode sample = channel step minus 20 ms (about 10 ms accuracy); 223 contacts unlabelled/ignored; fewer trials than 40; band edges; FreeSurfer lookup table from MNE. Contact tie rule. The paper's images not seen.
**Inputs:** paper's code github.com/alexrockhill/numbers at commit ccbf7103c0feff096f03bf6c2566906398e47948 (sound durations, analysis parameters; earlier commits 7bc383f, cb58c09); MNE's FreeSurfer LUT.
**Question to a reader (planned, claim fig3-significant-contact-counts, also the auditory claims):** Methods, Classification says "-1 s prior to number stimulus presentation to 1 s afterward", which reads as sound onset, while the claims file (M4) sets the end of the sound from "before the end of the audio presentation at 0 s" (Results, auditory, paragraph 1) with onset only as a variant; onset gives 3 of 4 counts (partially reproduced), and puts putamen first in both formats. Also a question for the paper's authors, together with M5 and whether their analysis used the event times as deposited.

**Protocol points to report:** e.g. how to treat corrected event times/labels (correction vs deviation, variant as filed); a claim whose outcome is reached only through ties; seeds for a computation shared by many claims (used seeds of two claims); readings run for M5(b)/M9(b) under the own seed only; claims file's M8(b) has two forms; finding cells "load only what they need" but must stream a recording; runtime limit vs number of readings.

## 6. All user messages
- The initial task message (quoted in substance in section 1), with git-status and attribution reminders. (Attribution lines apply only to commits/PRs; none are to be made.) Security/data constraints: "Read the files of the pinned snapshot ... anonymously"; "Do not download files to disk, and do not read the bucket's unversioned keys"; "do not read docs/pilot-notes.md or other attempts"; "Do not commit or push: the workflow commits your changes."; stay inside the sandbox's boundaries, do not use `dangerouslyDisableSandbox` except after a sandbox-caused failure; never include the user's personal details in requests to outside services.
- Repeated note: "One of your commands was slow. From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would, and keep working if the user asked you to."

## 7. Pending Tasks
1. Write `$TMPDIR/texts.py`: HEADER (paper, dataset and version with why 1.0.0: the only snapshot, the paper cites none; text the claims were written from; checksums are printed; table of claims, all tested, none blocked; corrections made), T conclusions for all 28 claims (every sentence backed by printed numbers), SUMMARY (table of outcomes, differences from the paper's method, dataset findings, and the exact sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.").
2. Optionally look at the figures in `devout.ipynb`; small fixes in build.py (add a `;` or assignment after the two `quiet=True` sweeps so the cells do not echo the returned tuple; for `fig8a` set assumed; optionally print mask agreement checks).
3. Build the final notebook without `dev` to `entries/rockhill-2024/reproduce_rockhill_2024.ipynb`; write entry.yaml, README.md; `python tools/entry.py lock`, `check`, then `all` (about 50 min, one full run; start as early as possible, no later than about 05:15 UTC); compare executed output to the conclusions.
4. Write `attempts/rockhill-2024-01.yaml` and `questions/rockhill-2024.yaml` (can be written before the run; any edit to entry files after the run forces a rerun, attempt/questions files are outside the entry), run `entry.py check`, then `handover`.
5. Final report.

## 8. Current Work
I had just executed the dev notebook on the saved full results and read all its output (numbers above). `texts.py` still holds placeholders; no conclusions, README, entry.yaml, lock, attempt record or questions file exist yet. Last clock reading: 04:03 UTC.

## 9. Optional Next Step
Check `date -u`, write the real `texts.py`, fix the two echoing cells, build the final notebook, write entry.yaml and README.md, lock, check, and start the single full run with `python tools/entry.py all entries/rockhill-2024`; then the attempt record, questions file and handover. This follows my last stated step, "I'm reading the full development output before writing any conclusions.", and the user's "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The theta/alpha count in my text (13 of 22) doesn't match the output (12). I'll rebuild the dev notebook and check every number in the conclusions against its own cell's output before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; E=entries/rockhill-2024
sed -n 1,30p show.py; python build.py $E/_dev.ipynb dev && cd $E && time jupyter nbconvert --to notebook --execute _dev.ipynb --output-dir $TMPDIR --output devout2.ipynb 2>&1 | tail -5; rm -f $E/_dev.ipynb
cd $TMPDIR; cat > numcheck.py <<'P'
import json,re,sys
from texts import T,Q
nb=json.load(open(sys.argv[1])); 
def txt(c):
    o=""
    for x in c.get("outputs",[]): o+="".join(x.get("text",[]) if "text" in x else x.get("data",{}).get("text/plain",[]))
    return o
full="\n".join(txt(c) for c in nb["cells"]); by={}
for c in nb["cells"]:
    for t in c["metadata"].get("tags",[]): by[t]=by.get(t,"")+txt(c)
print("errors",[x for c in nb["cells"] for x in c.get("outputs",[]) if x["output_type"]=="error"])
for k,(lab,t) in T.items():
    o=by.get("claim:"+k,"")
    n=re.findall(r"(?<![\w.])\d[\d,]*\.?\d*%?",t); miss=[]
    for v in n:
        v=v.rstrip(",.").replace(",",""); p=v.rstrip("%")
        if len(p)<2: continue
        c=[p]; 
        if "%" in v: c+= [f"{float(p)/100:.3f}"[:4], f"{float(p)/100:.3f}"]
        if p.startswith("0."): c.append(p[1:])
        if not any(q in o.replace(",","") for q in c): miss.append(v)
    print(k,len(o),"not in cell:",miss)
P
python numcheck.py devout2.ipynb; date -u
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; ls attempts | head; cat attempts/fouke-2025-01.yaml | head -90; head -30 questions/adams-2017.yaml; ls -la entries/rockhill-2024
```

```
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type!="code": continue
    print("\n#####",c.metadata.get("tags"))
    for o in c.outputs:
        if o.output_type=="stream": print(o.text)
        elif o.output_type=="error": print("ERROR",o.ename,o.evalue,"\n".join(o.traceback)[-1200:])
        elif "text/plain" in o.get("data",{}): print(o.data["text/plain"][:300])
[NbConvertApp] Converting notebook _dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2211391 bytes to /tmp/claude-1001/devout2.ipynb

real	2m9.133s
user	1m31.956s
sys	0m5.363s
errors []
fig3-significant-contact-counts 2548 not in cell: []
fig3-accuracy-above-chance 802 not in cell: ['100']
results-all-four-formats-74 477 not in cell: ['2.9%']
[... 27 more lines not kept]
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 173 more lines not kept]
```

**Agent**

Most numbers are in their cells. Next I'll look directly at the flagged cells and the figures, both of which are quick.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'P'
import json,base64
nb=json.load(open("devout2.ipynb")); i=0
want={"fig3-accuracy-above-chance","fig6a-putamen-similar-to-superior-temporal","fig8a-dots-frontal-robust","fig6b-spoken-spectral-features","fig4-frontoparietotemporal-network","fig4a-left-parietal-lingual-highest","fig4a-parietal-bilateral-left-inferior","fig9-theta-beta-direction","fig9-auditory-high-frequency-increases","fig8a-dots-left-parietal-best"}
for n,c in enumerate(nb["cells"]):
    tg=c["metadata"].get("tags",[])
    for x in c.get("outputs",[]):
        if "image/png" in x.get("data",{}):
            open(f"fig{i}.png","wb").write(base64.b64decode(x["data"]["image/png"])); print("FIG",i,tg); i+=1
        if any(t[6:] in want for t in tg) or n==len(nb["cells"])-1:
            t="".join(x.get("text",[]) if "text" in x else x.get("data",{}).get("text/plain",[])); print("##",tg,"\n",t[:4600])
P
```

```
FIG 0 []
## ['claim:fig3-accuracy-above-chance'] 
 fig3-accuracy-above-chance: reproduced
    arabic: mean 0.5615, t 27.8, p 3.8e-148
    dots: mean 0.5472, t 24.2, p 9.6e-116
    spoken: mean 0.6430, t 52.8, p 0.0e+00
    beeps: mean 0.5597, t 29.7, p 4.6e-165
  every reading:
    m5 a: reproduced
    m5 b: reproduced
  five seeds: reproduced, reproduced, reproduced, reproduced, reproduced

mean accuracy by participant
    arabic   dots  spoken  beeps
72   0.558  0.567   0.600  0.562
73   0.525  0.529   0.679  0.546
78   0.559  0.559   0.645  0.532
79   0.621  0.582   0.667  0.597
82   0.551  0.510   0.617  0.520
83   0.701  0.616   0.739  0.635
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/## Author/,/^## [B-Z]/p' docs/protocol.md | head -330; ls schemas tools 2>/dev/null
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'P'
import re
s=open("texts.py").read()
a="Theta and alpha are both mostly decreases in 13 of the\n22."; assert a in s
s=s.replace(a,"Theta and alpha are both mostly decreases in 12 of the\n22.")
a="No reading reproduces the claim; two of the four combinations of M5 and M9 with M5 (b)\nand M9 (b) give both areas above the median."; assert a in s
s=s.replace(a,"No reading reproduces the claim; only M5 (b) with M9 (b)\ngives a partial result.")
open("texts.py","w").write(s)
from PIL import Image
for g,o in (((0,1,2),"a.png"),((3,4,5),"b.png")):
    im=[Image.open(f"fig{i}.png").convert("RGB") for i in g]
    W=max(i.width for i in im);H=sum(i.height for i in im);c=Image.new("RGB",(W,H),"white");y=0
    for i in im: c.paste(i,(0,y)); y+=i.height
    c.save(o); print(c.size)
P
```

```
(1211, 893)
(1211, 1333)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  sed -n '/^### 5. Record the attempt/,/^## Verif/p' docs/protocol.md | sed -n 38,230p; python3 -c "
import json;print(json.dumps(json.load(open('schemas/attempt.schema.json')))[:7000])"
```

```
- **`notes`**: the numbers behind the outcome, stated factually.
- **`measured`**: the value obtained, or one per expected value in the same
  order. When several readings match, record the first reading the criterion
  lists.
- **`seed_sensitive`**: `true` on an outcome that is not the same under all
  five seeds (step 3). The notes give the measured value under each.
- **`provenance: author_notes`**: the notes from the paper's authors that
  the attempt used, each by its issue's address (step 1, "Notes from the
  paper's authors").
- **`proposed`**: on an outcome, a change of outcome found after the last
  verification round, with its `reason` (see "Hand over for verification").
- **`inputs`**: everything used that is not in the dataset, each with where
  it came from (a DOI, or a repository at a commit).
- **`findings`**: the problems the attempt found, whatever the outcomes.
  A finding says what is wrong, missing or unclear; a check that passed is
  not one (step 2). Each is about one of two things, and is shown where it
  belongs:
  - **the data** (`about: data`): the dataset's files or metadata. Something
    is wrong, missing, undocumented or mislabelled, or differs from what the
    paper says the files hold. These are for the data owner and the archive,
[... 174 more lines not kept]
```

**Agent**

The protocol also wants the range of measured values over the five seeds, and most of my cells only print the outcomes. I'll fix that before the full run and check the figures at the same time.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/rockhill-2024; grep -n "def \|^OUT" claim_tests.py; sed -n '/^def sweep/,/^def /p' claim_tests.py; sed -n '/^def _short/,/^def /p' claim_tests.py; grep -n "seed" $TMPDIR/build.py | head -40; grep -n "expected\|^- id\|  id:" ../../claims/rockhill-2024.yaml | head -80
```

```
42:    def __init__(self, contacts):
54:    def score(self, fmt, v):
62:    def variant(self, key, fmt):
65:    def lobe(self, v, arabic=False):
71:    def regions(self, score, v):
81:    def area(self, score, v, parcels, hemi, regions=None):
89:    def count(self, score, parcels, hemi):
94:    def best(self, score, n=3):
109:    def show(self, i, score):
113:    def points(self, i, fmt, v):
121:    def feature_maps(self, fmt, v):
136:def rank(ok, partial):
140:def best_outcome(outs):
144:def median(g):
149:def left_parietal_lingual(res, v):
159:def bilateral_parietal(res, v):
169:def above_median(res, v, fmt, areas, partial):
177:def putamen_first(res, v):
187:def putamen_similar(res, v):
195:def spoken_best_cortex(res, v, parcels=("superiortemporal",)):
[... 113 more lines not kept]
```

**Agent**

The figures are sound, apart from overlapping time tick labels. I'll fix those and add per-seed value ranges for every claim.

**Agent calls Bash**

```bash
cd entries/rockhill-2024; grep -n "Time from time zero\|set_xticks\|imshow\|pcolormesh" $TMPDIR/build.py *.py | head
python3 - <<'P'
s=open("claim_tests.py").read()
s=s.replace('''def sweep(res, claim''','''def _seed_values(infos):
    """One line per measured value: its range over the five seeds, or the five values where it is not a number."""
    flat = []
    for info in infos:
        d = {}
        for k, x in _short(info).items():
            if isinstance(x, dict):
                d.update({f"{k}, {j}": y for j, y in x.items()})
            elif isinstance(x, list):
                d.update({f"{k} {j + 1}": y for j, y in enumerate(x)})
            else:
                d[k] = x
        flat.append(d)
    lines = []
    for k in dict.fromkeys(k for d in flat for k in d):
        v = [d.get(k) for d in flat]
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v):
            lines.append(f"    {k}: {min(v)} to {max(v)}" if np.isfinite(v).all() else f"    {k}: {v}")
        else:
            lines.append(f"    {k}: " + (str(v[0]) + " in all five" if all(x == v[0] for x in v) else " | ".join(str(x) for x in v)))
    return lines


def sweep(res, claim''',1)
s=s.replace('''    print("  five seeds:", ", ".join(o for o, _ in seeds))
''','''    print("  five seeds:", ", ".join(o for o, _ in seeds))
    if not quiet:
        print("  values under the five seeds (range, or one per seed):")
        print("\\n".join(_seed_values([i for _, i in seeds])))
''',1)
open("claim_tests.py","w").write(s)
P
grep -n "ax.set_x\|xticks" $TMPDIR/build.py
```

```
/tmp/claude-1001/build.py:348:        h = a.imshow(im, origin="lower", aspect="auto", extent=ext, cmap="RdBu_r", vmin=-0.05, vmax=0.05)
/tmp/claude-1001/build.py:352:        a.set(title=f"sub-{res.sub[i]} {res.name[i]}", xlabel="Time from time zero (s)")
/tmp/claude-1001/build.py:493:        h = a.imshow(y, origin="lower", aspect="auto", extent=ext, cmap=cm, vmin=lo, vmax=hi)
/tmp/claude-1001/build.py:498:    ax[2, j].set_xlabel("Time from time zero (s)")
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; E=entries/rockhill-2024
sed -i '352s/xlabel="Time from time zero (s)")/xlabel="Time from time zero (s)", xticks=[-1, -0.5, 0, 0.5, 1])/' build.py
python build.py $E/_dev.ipynb dev && cd $E && jupyter nbconvert --to notebook --execute _dev.ipynb --output-dir $TMPDIR --output devout2.ipynb 2>&1 | tail -1; rm -f _dev.ipynb; cd $TMPDIR
python numcheck.py devout2.ipynb | head -3
python - <<'P'
import json
nb=json.load(open("devout2.ipynb"))
for c in nb["cells"]:
    tg=[t for t in c["metadata"].get("tags",[]) if t.startswith("claim")]
    if tg:
        t="".join("".join(x.get("text",[])) for x in c["outputs"])
        if "values under the five" in t:
            print("##",tg[0]); print(t.split("values under the five")[1].split("\n\n")[0][:1500])
P
date -u
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111/tool-results/ba2myacq4.txt

Preview (first 2KB):
[NbConvertApp] Writing 2220850 bytes to /tmp/claude-1001/devout2.ipynb
errors []
fig3-significant-contact-counts 2827 not in cell: []
fig3-accuracy-above-chance 1570 not in cell: ['100']
## claim:fig3-significant-contact-counts
 seeds (range, or one per seed):
    arabic: 324 to 350
    dots: 208 to 221
    spoken: 788 to 806
    beeps: 272 to 288
    matches_as_count 1: arabic in all five
    matches_as_fraction 1: arabic in all five
    auditory_above_visual: False in all five
## claim:fig3-accuracy-above-chance
 seeds (range, or one per seed):
    arabic: mean 0.5615, t 27.8, p 3.8e-148 | mean 0.5606, t 27.4, p 6.4e-144 | mean 0.5606, t 27.4, p 1.8e-144 | mean 0.5613, t 28.0, p 2.6e-149 | mean 0.5609, t 27.9, p 9.6e-149
[... 26 more lines not kept]
```

**Agent**

Seed ranges now print. Next: the entry files, the final build and the lock.

**Agent calls Bash**

```bash
cd entries/rockhill-2024; rm -rf __pycache__
cat > entry.yaml <<'E'
schema_version: 1
name: rockhill-2024
type: reproduction
title: The Triple Code Model in stereotactic EEG (Rockhill et al. 2024)
description: Tests the findings of Rockhill et al. (2024) on OpenNeuro ds005415, depth electrode
  recordings of 13 participants during a task with Arabic numerals, dots, spoken numbers and beeps.
  It classifies stimulus against inter-trial spectrograms at each of 2,403 contacts in 12
  participants, compares accuracies between brain areas and formats, and maps the time-frequency
  features that carry them. Event times are first put on the recordings' clock, as those in the
  files are not.
license: Apache-2.0
notebooks:
- path: reproduce_rockhill_2024.ipynb
  title: Reproducing Rockhill et al. (2024) from OpenNeuro ds005415
  runtime_minutes: 50
helpers:
- numbers_seeg.py
- claim_tests.py
related:
- id: openneuro:ds005415/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0313155
  relation: reproduces
E
cat > README.md <<'E'
# Rockhill et al. (2024) from OpenNeuro ds005415

Tests the findings of [Rockhill et al. (2024)](https://doi.org/10.1371/journal.pone.0313155) on
[OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0:
depth electrode (sEEG) recordings of 13 participants who saw or heard numbers as Arabic numerals,
dots, spoken numbers and beeps. One recording is truncated, so 12 participants are analysed.

| Claim | Outcome |
|---|---|
| Counts of significant contacts per format (Figure 3) | Not reproduced |
| Mean accuracy above chance in every format | Reproduced |
| 74 contacts significant for all four formats | Not reproduced |
| All formats: left parietal and lingual cortex highest | Not reproduced |
| All formats: parietal cortex on both sides, left inferior parietal | Not reproduced |
| All formats: areas of the three best contacts | Not reproduced |
| All formats: frontal, parietal and temporal contacts | Reproduced |
| Beeps: superior temporal and right inferior parietal cortex | Reproduced |
| Beeps and spoken: left putamen best subcortical area | Not reproduced |
| Spoken: putamen similar to superior temporal cortex | Not reproduced |
| Beeps: areas of the three best contacts | Not reproduced |
| Beeps: spectral features | Partially reproduced |
| Spoken: superior temporal cortex best | Partially reproduced |
| Spoken: three best contacts in left superior temporal cortex | Reproduced |
| Spoken: spectral features | Reproduced |
| Arabic: frontal, left parietal and inferior temporal areas | Reproduced |
| Arabic: areas of the three best contacts | Not reproduced |
| Arabic: spectral features | Reproduced |
| Dots: left parietal cortex best | Partially reproduced |
| Dots: frontal cortex | Reproduced |
| Dots: right parietal lower than left | Reproduced |
| Dots: areas of the three best contacts | Partially reproduced |
| Dots: spectral features | Reproduced |
| Theta to beta well represented in every format | Reproduced |
| Auditory formats: high-frequency increases | Reproduced |
| Direction of theta and beta changes | Not reproduced |
| High-frequency increases go with the highest accuracy | Reproduced |
| Features below 30 Hz go with accuracy above chance | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**The event times in the files need correcting before use.** In 11 of the 12 readable recordings
they are 10 to 488 s away from the recording's clock, in seven participants the event called
fixation is the stimulus, and in sub-84 events and behaviour are one trial out of step.
`numbers_seeg.py` makes the corrections, and the notebook shows each problem in a cell of its own.

Many outcomes rest on details the paper leaves open, and several change with the reading. The
notebook shows each reading. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/rockhill-2024-01.yaml`](../../attempts/rockhill-2024-01.yaml).

Checks made on the data: recordings deposited twice (none), length of each recording against its
header, event times against the photodiode and the response of auditory cortex, order of events
and behaviour rows, sampling rates and units, channel names against the header, contact counts
against the paper (2,567, as in its Results), and trials per format.

- `reproduce_rockhill_2024.ipynb`: the analysis. It takes about 50 minutes, most of it the
  classification of every contact.
- `numbers_seeg.py`: streaming the files, correcting the event times, spectrograms, the
  classifier, cluster tests and contact labels. Other notebooks on this dataset can import it.
- `claim_tests.py`: the criterion of each claim under each reading and seed.
E
python3 - <<'E'
s=open("README.md").read()
s=s.replace("**The event times in the files need correcting before use.** In","The event times in the files need correcting before use. In")
open("README.md","w").write(s)
E
(cd $TMPDIR && . venv/bin/activate && python build.py $OLDPWD/reproduce_rockhill_2024.ipynb); grep -c "run2\|_dev" reproduce_rockhill_2024.ipynb
cd ../..; time python tools/entry.py lock entries/rockhill-2024 2>&1 | tail -5; python tools/entry.py check entries/rockhill-2024 2>&1 | tail -20
grep -n -i "\brather\b\|—" entries/rockhill-2024/*.{md,py,yaml,ipynb}; ls executed 2>/dev/null; date -u
```

**Agent calls Bash**

```bash
cat "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c34fc997-3c94-4d93-a766-59cf3e8fa111/tool-results/ba2myacq4.txt" | sed -n '/fig4a-parietal-bil/,$p' | grep -v "in all five$" | cut -c1-900 | grep -A400 "^## claim:fig4a-parietal"
```

```
0
wrote rockhill-2024/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.273s
user	0m0.174s
sys	0m0.041s
0 error(s)
Wed Dec 30 04:11:34 UTC 2026
```

```
## claim:fig4a-parietal-bilateral-left-inferior
 seeds (range, or one per seed):
    left 1: 6 to 7
    left 2: 143 to 143
    left 3: 10 to 10
    right 1: 0 to 2
    right 2: 75 to 75
    right 3: 7 to 7
    left_inferiorparietal: [nan, nan, nan, nan, nan]
    median: 0.689 to 0.698
  left, right: significant contacts, contacts, participants
  lobes ranked, M5 (a), M9 (a): left parietal 0.760 (n 7); left temporal 0.726 (n 3); right frontal 0.707 (n 3); right temporal 0.699 (n 4); left frontal 0.691 (n 3)
  lobes ranked, M5 (a), M9 (b): left parietal 0.745 (n 22); left frontal 0.730 (n 31); left temporal 0.722 (n 91); right frontal 0.719 (n 12); right temporal 0.717 (n 49); right parietal 0.710 (n 11)
  lobes ranked, M5 (b), M9 (a): left parietal 0.791 (n 8); right parietal 0.738 (n 2); right temporal 0.731 (n 9); left frontal 0.723 (n 6); right frontal 0.718 (n 13); left temporal 0.712 (n 16)
  lobes ranked, M5 (b), M9 (b): left parietal 0.755 (n 30); left frontal 0.737 (n 39); left temporal 0.734 (n 119); right frontal 0.734 (n 27); right parietal 0.722 (n 19); right temporal 0.721 (n 97)

## claim:fig4b-top-three-contacts
 seeds (range, or one per seed):
    choices_by_outcome, not_reproduced: 1 to 1
    contacts 1: sub-83 LTPO2 (ctx-lh-supramarginal) 0.833 | sub-83 LTPO2 (ctx-lh-supramarginal) 0.833 | sub-83 LTPO2 (ctx-lh-supramarginal) 0.819 | sub-83 LTPO2 (ctx-lh-supramarginal) 0.847 | sub-83 LTPO2 (ctx-lh-supramarginal) 0.819
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/rockhill-2024 > $TMPDIR/all.log 2>&1; tail -15 $TMPDIR/all.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import yaml
R,P,N="reproduced","partially_reproduced","not_reproduced"
NB="reproduce_rockhill_2024.ipynb"
CLOCK="Event times are corrected before use (three corrections, see the findings). Whether the paper's analysis used the times as deposited is not known."
SOUND="Time zero of the auditory formats is the end of the sound, as the claims file sets it; the sound's onset is shown as a variant and is asked of a reader."
M5="Assumed for M5, the inter-trial window: 0.5 s of the inter-trial interval mirrored to 2 s, as the claims file calls best supported. The other reading, an unrepeated 2 s window, is shown."
M8="Assumed for M8, the value of an area: the highest value among its atlas labels, each label being the mean over its significant contacts. The other reading, pooling, is shown."
M9="Assumed for M9, all formats together: the lowest of a contact's four accuracies. The other reading, one classifier on the trials of all formats, is shown under the claim's own seed only."
M11="Assumed for M11, a significant time-frequency point: the one-sample cluster test over trials. The two-sample test (with M5 (a) only) and the published code's cut on the image are shown."
LOBE="Assumed for the parietal lobe: without postcentral cortex. The lobe with it is shown."
o=[]
def a(c,out,notes,dev=(),assumed=False,seed=False,measured=None):
    d=dict(claim=c,outcome=out,notebook=NB,output="claim:"+c)
    if measured: d["measured"]=measured
    if assumed: d["assumed"]=True
    if seed: d["seed_sensitive"]=True
    d["notes"]=notes; d["deviations"]=list(dev)
    o.append(d)
a("fig3-significant-contact-counts",N,"""Of 2,403 contacts, 345 (14.4%) are significant for Arabic numerals, 272 (11.3%) for beeps, 792 (33.0%) for spoken numbers and 212 (8.8%) for dots. Only Arabic numerals match, and beeps do not exceed Arabic numerals. Over the five seeds Arabic 324 to 350, beeps 272 to 288, spoken 788 to 806, dots 208 to 221. With M5 (b) the counts are 491, 399, 920 and 435 and only spoken numbers match. With the sounds taken from their onset, spoken numbers reach 972 (40.4%) and beeps 681 (28.3%), three of four formats match, and the outcome would be partially reproduced; this is asked in questions/rockhill-2024.yaml. With the event times as filed 1.1% to 4.4% of contacts are significant. With 20 components (the code's final value) 331, 317, 678 and 243. A contact without signal passes the threshold of 27 of 40 with probability 0.8%. Open for the paper's authors are how the inter-trial window was built, where time zero lies for sounds, and which event times were used.""",
 [CLOCK,"12 of 13 participants and 2,403 of 2,567 contacts, as the recording of sub-80 is truncated.",SOUND,M5,
  "Trials per format are 20 to 39 in most participants, below the 40 the paper states; the threshold of 27 of 40 is applied as a fraction, 0.675.",
  "Catch trials (code 08) are left out. The classifier holds out whole trials in six shuffled folds.",
  "Spectrograms are kept every 4 ms, not every 1 ms, with events rounded to that grid (at most 2 ms). Over 55 contacts and four formats the two agree with r 0.96 and a mean difference of 0.003 (a check made while preparing, not run in the notebook).",
  "Principal components come from an exact decomposition, not a randomized one, and are limited to the rank of the training set where it has fewer than 51 trials.",
  "Trials are rejected at a peak-to-peak threshold set by autoreject 0.5.2 on the 4 ms data; it rejects few."],measured=[345,272,792,212,2403])
S="The deviations of fig3-significant-contact-counts on event times, participants, trials, sampling and components apply."
a("fig3-accuracy-above-chance",R,"Mean accuracies are 0.5615 for Arabic numerals, 0.5472 for dots, 0.6430 for spoken numbers and 0.5597 for beeps, with t from 24.2 to 52.8 and p at most 9.6e-116. Over the five seeds the means move by at most 0.003. M5 (b) agrees. The test treats contacts of one participant as independent. By participant, 47 of 48 means are above 0.5.",[S,M5])
a("results-all-four-formats-74",N,"21 contacts (0.9%) against 74 (2.9%); 21 to 28 over the five seeds; 15 of the 21 are in sub-83. M5 (b) gives 69, which matches, so the outcome rests on that choice. Requiring the written format too gives 15, sounds from onset 58, 20 components 32. Open for the paper's authors is how the inter-trial window was built.",[S,M5,SOUND],assumed=True,measured=[21])
a("fig4a-left-parietal-lingual-highest",N,"None of 6 left lingual contacts (2 participants) is significant for all four formats, so left lingual cortex has no value, under all five seeds. The best left parietal label is left supramarginal, 0.760 (0.760 to 0.767 over the seeds), against 0.780 for the best other label (left superior temporal, one contact) and a median of 0.698. Only M5 (b) with M9 (b) differs, giving partially reproduced. Open for the paper's authors is what the maps of all formats show.",[S,M5,M8,M9,LOBE],assumed=True)
a("fig4a-parietal-bilateral-left-inferior",N,"7 of 143 left and none of 75 right parietal contacts are significant for all four formats, and no left inferior parietal contact is. Over the five seeds left has 6 to 7 and right 0 to 2 contacts, and seeds 4 and 5 give partially reproduced. M5 (b) gives reproduced and M5 (a) with M9 (b) partially reproduced. The left parietal lobe has the highest mean among the lobes under all four combinations of M5 and M9. Open for the paper's authors are the inter-trial window and what the maps of all formats show.",[S,M5,M8,M9,LOBE],assumed=True,seed=True)
a("fig4b-top-three-contacts",N,"The three best contacts are sub-83 LTPO2 (0.833) and LTPO5 (0.811) in left supramarginal and LTPO1 (0.780) in left superior temporal cortex. The third is 0.778 to 0.806 over the five seeds, and all five give contacts of sub-83 in these two areas. No reading of M5 or M9 reproduces the claim.",[S,M5,M9])
a("fig4-frontoparietotemporal-network",R,"Of the 21 contacts significant in all four formats 6 are frontal, 7 parietal and 7 temporal (95%, against 70% of all contacts). Over the five seeds the share is 0.808 to 0.952. For contacts significant in any format, 184, 101 and 519 of 1,089 (74%). 15 of the 21 contacts are in sub-83, and the implants are mostly in these lobes.",[S,M5])
a("fig5a-beeps-temporal-parietal",R,"Left superior temporal 0.787, right superior temporal 0.772, right inferior parietal 0.732, median label 0.726. The parietal value rests on 3 of 23 contacts. Over the five seeds it is 0.713 to 0.733 against medians of 0.709 to 0.726, and seeds 4 and 5 put it just below the median (partially reproduced). Every reading of M5 and M8 agrees, as do sounds taken from their onset.",[S,M5,M8,SOUND],seed=True)
a("fig5a-6a-left-putamen-best-subcortical",N,"For beeps none of 13 left putamen contacts is significant. For spoken numbers 5 of 13 are, with a mean of 0.719 (0.686 to 0.728 over the five seeds), third behind left amygdala (0.786, one contact) and left hippocampus (0.729). M5 (b) puts it first for spoken numbers only (0.751), partially reproduced. With sounds from their onset it is first in both (0.808 and 0.763). No participant has a right putamen contact. Open for the paper's authors are the inter-trial window and time zero for sounds.",[S,M5,SOUND],assumed=True)
a("fig6a-putamen-similar-to-superior-temporal",N,"Left putamen 0.719 against 0.910 (left) and 0.897 (right) superior temporal cortex, 79% and 80%. Over the five seeds 0.686 to 0.728, 0.910 to 0.919 and 0.874 to 0.904. No reading of M5 or M8 and no seed agrees with the claim, nor do sounds taken from their onset (0.763 against 0.922 and 0.931).",[S,M5,M8,SOUND])
a("fig5b-beeps-top-three-contacts",N,"sub-83 LHESCHL1 (0.958), sub-92 LPH8 (0.953) and sub-83 LHESCHL3 (0.944), all in white matter under left Heschl's gyrus, a label of its own. The third is 0.936 to 0.952 over the five seeds, whose best contacts all lie there. Counting Heschl's gyrus as superior temporal gives partially reproduced. With sounds from their onset many contacts tie and 285 of 7,770 choices of three reproduce the claim.",[S,M5,SOUND])
a("fig5b-beeps-spectral-features",P,"Theta to low beta points are all increases in the three contacts, and 77% to 85% of the positive points come before 0 s. Gamma has significant points in LHESCHL1 only (2 points, both positive), so all parts hold in one contact. Of the five seeds four give partially and one not reproduced, as their best contacts differ. The two-sample test and M5 (b) are shown; M11 (c) gives not reproduced, and the final code's alpha of 0.05 reproduced. Open for the paper's authors is which test marks a point as significant.",[S,M5,M11,SOUND],assumed=True,seed=True)
a("fig6a-spoken-superior-temporal-best",P,"Left 0.910 (0.910 to 0.919 over the five seeds) and right 0.897 (0.874 to 0.904), median label 0.736. Four labels rank above the right side, among them left Heschl's gyrus (up to 1.000) and the banks of the left superior temporal sulcus (0.948). Pooling, joining Heschl's gyrus and taking sounds from their onset give the same outcome.",[S,M5,M8,SOUND])
a("fig6b-spoken-top-three-contacts",R,"28 contacts are tied at an accuracy of 1.000, 15 of them in left superior temporal cortex. Of the 3,276 possible choices of three, 455 reproduce the claim, 1,365 do so in part and 1,456 do not. The claims file counts any choice among ties, so the outcome is reproduced. Over the five seeds 455 to 816 choices reproduce it.",[S,M5,SOUND,"Ties are treated as the claims file says; the outcome is that of the choice that agrees best."])
a("fig6b-spoken-spectral-features",R,"All 22 superior temporal contacts tied for the best accuracy have significant high-frequency broadband points, all increases, and in 12 of them theta and alpha are both mostly decreases. The three contacts tested are sub-83 LSTG-PHIP6, sub-83 RSTG-PHIP10 and sub-84 LHG1; the decreases last 0.93 and 1.06 s in the last two, and the first has increases only. Of 1,540 choices of three, 880 reproduce the claim and 660 do so in part. All five seeds agree. M11 (c) gives partially reproduced. Open for the paper's authors is which test marks a point as significant.",[S,M5,M11,SOUND],assumed=True)
a("fig7a-arabic-regions",R,"Left and right frontal 0.896 and 0.899, left parietal 0.855, left and right inferior temporal 0.754 and 0.766, median label 0.732. Over the five seeds 0.882 to 0.934, 0.816 to 0.899, 0.810 to 0.855, 0.741 to 0.773 and 0.766 to 0.841. Pooled values also pass (M8 b); with M5 (b) as well right inferior temporal falls below the median (0.739 against 0.747), partially reproduced. Open for the paper's authors is how an area's value was taken from the map.",[S,M5,M8],assumed=True)
a("fig7b-arabic-top-three-contacts",N,"sub-92 LOLES2 under left lateral occipital (0.967), sub-83 LTPO5 in left supramarginal (0.957) and sub-91 RITGFUS3 under right fusiform cortex (0.952). The third is 0.950 to 0.967 over the five seeds. Seed 5 brings in sub-72 LPLS1 under left superior parietal cortex and gives partially reproduced. Both readings of the temporal-occipital junction and of M5 give not reproduced.",[S,M5],seed=True)
a("fig7b-arabic-spectral-features",R,"Pooled over the three best contacts, 25% of 1,026 significant alpha points and all of 1,102 high-frequency broadband points are positive. In seeds 2 and 3 alpha has no significant point, in seed 4 all 1,458 are positive and in seed 5 none of 231 is, each partially reproduced, as the best contacts differ. Open for the paper's authors is which test marks a point as significant.",[S,M5,M11],assumed=True,seed=True)
a("fig8a-dots-left-parietal-best",P,"The best left parietal label (superior parietal) has 0.852 (0.803 to 0.852 over the five seeds), against a median of 0.725. Four labels are higher, the best being white matter under left lateral occipital cortex, 0.890; over the seeds 3 to 10 are. Pooled 0.759 with seven above. Compared with the other lobes, the second form of M8 (b) in the claims file, it is first (pooled 0.759, next left temporal 0.745), which gives reproduced. 21 of 143 left parietal contacts are significant.",[S,M5,M8,LOBE],assumed=True)
a("fig8a-dots-frontal-robust",R,"Left frontal 0.798 and right frontal 0.750 against a median label of 0.725. Over the five seeds 0.733 to 0.838, 0.723 to 0.778 and 0.722 to 0.734. Pooled, 0.729 and 0.720 against 0.721, partially reproduced. 16 of 262 left and 12 of 194 right contacts are significant. Open for the paper's authors is how an area's value was taken from the map.",[S,M5,M8],assumed=True)
a("fig8a-dots-right-parietal-lower",R,"Significant contacts have a mean of 0.728 on the right (n 11) and 0.759 on the left (n 21), all contacts 0.572 (n 75) and 0.575 (n 143). Over the five seeds 0.717 to 0.743, 0.757 to 0.763, 0.550 to 0.572 and 0.575 to 0.582. The difference over all contacts is negligible (Mann-Whitney p 0.98). With postcentral cortex both reverse (0.762 against 0.759, 0.583 against 0.573), not reproduced. Open for the paper's authors is which parcels their parietal lobe holds.",[S,M5,LOBE],assumed=True)
a("fig8b-dots-top-three-contacts",P,"sub-72 LPLS1 under left superior parietal (0.983), sub-92 LOLES2 under left lateral occipital (0.956) and sub-83 LTPO2 in left supramarginal cortex (0.934). All are on the left, where the paper has both sides. The third is 0.934 to 0.957 over the five seeds, which agree. M5 (b) gives not reproduced. Open for the paper's authors is how the inter-trial window was built.",[S,M5],assumed=True)
a("fig8b-dots-spectral-features",R,"Pooled over the three best contacts, none of 1,056 alpha points, 1% of 928 beta points and all high-frequency broadband points are positive. No single contact shows all three. Over the five seeds alpha has 465 to 1,056 points and stays at 0%, beta at 1%. M11 (c) gives not reproduced. Open for the paper's authors is which test marks a point as significant.",[S,M5,M11],assumed=True)
a("fig9-theta-to-beta-well-represented",R,"Mean of the map of significant clusters, as a share of its peak, between 4 and 30 Hz and at other frequencies, is 0.178 and 0.023 for Arabic numerals, 0.170 and 0.022 for dots, 0.255 and 0.104 for spoken numbers and 0.203 and 0.048 for beeps. Over the five seeds the first moves by at most 0.02. The two cluster tests and M5 (b) agree. M11 (c) gives not reproduced.",[S,M5,M11],assumed=True)
a("fig9-auditory-high-frequency-increases",R,"All significant 70 to 150 Hz points are increases, and the map is lower there than at 4 to 30 Hz, 0.138 against 0.255 for spoken numbers and 0.003 against 0.203 for beeps. Over the five seeds 0.134 to 0.138 and 0.003 to 0.006. At most 178 contacts share such a point for spoken numbers and 2 for beeps, no more than for Arabic numerals (2) or dots (3). M11 (c) gives partially reproduced.",[S,M5,M11,SOUND],assumed=True)
a("fig9-theta-beta-direction",N,"Share of significant points that are increases, theta and beta, is 0.86 and 0.42 for Arabic numerals, 0.36 and 0.36 for dots, and 0.67 and 0.49 for beeps. For spoken numbers beta goes from decreases to increases (0.10, 0.28, 0.64 and 0.89 by quarter of the window), the opposite of the paper. Over the five seeds Arabic theta 0.81 to 0.86 and beta 0.40 to 0.43, dots 0.30 to 0.41 and 0.26 to 0.36, beeps 0.67 to 0.71 and 0.49 to 0.59. No reading of M5 or M11 agrees with the claim.",[S,M5,M11,SOUND])
a("fig9-high-frequency-highest-accuracy",R,"Mean accuracy at significant high-frequency broadband increases is 0.920 over formats, against 0.801 for theta, 0.798 for alpha and 0.815 for beta, and it is highest in each format. Over the five seeds 0.920 to 0.930 against at most 0.815. For Arabic numerals, dots and beeps at most three contacts share such a point. M11 (c) gives partially reproduced (0.742 against at most 0.731, not for Arabic numerals).",[S,M5,M11],assumed=True)
a("fig9-below-30hz-above-chance",R,"Mean accuracies at significant theta, alpha and beta points are 0.771 to 0.898 over the formats (0.762 to 0.898 over the five seeds). The maps hold only contacts above the threshold of 0.675, so the test cannot fail once such contacts have points there; no classifier was run on these bands alone, here or in the paper.",[S,M5,M11])

def f(kind,about,st,sev=None,out=None):
    d=dict(kind=kind,about=about)
    if sev: d["severity"]=sev
    d["statement"]=st
    if out: d["notebook"]=NB; d["output"]=out
    return d
F=[
f("metadata_error","data","Event times in events.tsv are not on the clock of the EDF recordings in 11 of the 12 participants whose recording can be read (all but sub-84). The first fixation is at about 5.0 s in every file, while the photodiode channel in the recording shows it 10.2 to 487.6 s later, depending on the participant. The photodiode samples in the behaviour tables of sub-85, 86, 90, 91 and 92, and the response of auditory cortex to the sounds, agree with the photodiode channel. The times appear to come from a cropped copy of each recording, as the paper's preprocessing code writes them. With the times as filed 1.1% to 4.4% of contacts classify a format, against 8.8% to 33.0% with them corrected. Sub-80 could not be checked.","critical","finding-event-clock"),
f("metadata_error","data","In sub-82, 83, 84, 85, 86, 90 and 91 the event named as the fixation's onset is at the end of the photodiode's 1.1 s pulse, which is the onset of the stimulus, so every event of these participants is about 1.1 s late, after the clock is corrected. In sub-78, 79 and 92 it is at the start of the pulse, and in sub-72 and 73 the response of auditory cortex shows that it is right.","critical","finding-fixation-mark"),
f("metadata_error","data","In sub-84 the events are one trial out of step with the behaviour table. None of 175 fixation events agrees with the behaviour row of the same rank, and 174 agree with the next row. 137 of the 174 rows change format, so sounds, formats and responses are given to the wrong trials.","critical","finding-sub84-trial-order"),
f("data_missing","data","The EDF recording of sub-80 is truncated. Its header gives 9,128 records (1,141 s), and the file holds 791.8 (99 s). The participant's 164 contacts cannot be analysed. 1.0.0 is the only published snapshot, and the archive's draft holds the same file.","major","finding-truncated-recording"),
f("metadata_error","data","Smaller errors and gaps in the metadata. The sample column of sub-92's events counts at 1000 Hz while its recording is at 2000 Hz. Units in channels.tsv are n/a or V for sub-72, 73, 78, 79, 80, 82 and 83, where the EDF headers say microvolts. EKG and reserve channels are typed as SEEG, and the one that carries the photodiode is not named. There is no participants.tsv with age and sex, and no description of the columns of the events and behaviour tables. A fifth format, written number words, and a letter format in sub-90, 91 and 92 are described neither in the README nor in the paper.","minor","finding-metadata-and-timing"),
f("metadata_error","data","The timing of trials differs from the paper's description. The stimulus follows the fixation by 1.09 to 1.12 s in every trial, where the paper has a uniform 0.5 to 1.5 s, and the next fixation follows the stimulus's end by a median of 2.43 s with little spread, where the paper has 1.5 to 3.5 s. Trials per format are 20 to 39 in most participants, where the paper has 40.","minor","finding-metadata-and-timing"),
f("methods_unavailable","paper","How was the inter-trial comparison window made as long as the 2 s stimulus window? The Methods and the published code allow a 0.5 s piece mirrored four times or an unrepeated 2 s window. The choice changes the number of contacts significant in all four formats from 21 to 69 (the paper has 74) and several outcomes with it."),
f("methods_unavailable","paper","Is time zero for spoken numbers and beeps the start or the end of the sound? The Methods centre the window on stimulus presentation, the Results describe 0 s as the end of the audio. From the onset the counts of significant contacts for sounds are 972 and 681, near the paper's fractions, and from the end 792 and 272."),
f("methods_unavailable","paper","Were the event times used in the published analysis the ones deposited, or times on the clock of the full recordings? As deposited they do not match the recordings."),
f("methods_unavailable","paper","Three further choices are open. What do the maps for all formats show, the lowest of a contact's four accuracies or a classifier on all trials? How is the value of a brain area taken from the map? Which test and threshold mark a time-frequency point as significant in Figures 5 to 9?"),
f("code_mismatch","paper","The final version of the published code (commit ccbf710) uses 20 principal components, a window of -0.25 to 0.75 s and five formats, where the Methods have 50 components, -1 to 1 s and four formats. With the code's final settings 199 to 284 contacts are significant per format. Its audio timing step also writes events with times counted from the start of a cropped recording."),
f("paper_inconsistency","paper","The Methods give 2,482 contacts and the Results 2,567. The files hold exactly 2,567 contacts with a position that are not marked bad, over all 13 participants."),
]
rec=dict(schema_version=3,id="rockhill-2024-01",
 datasets=[dict(archive="openneuro",id="ds005415",version="1.0.0",doi="10.18112/openneuro.ds005415.v1.0.0",relation="primary")],
 paper="doi:10.1371/journal.pone.0313155",date=__import__("datetime").date(2026,12,30),entry="rockhill-2024",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),
  runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52658905201")),
 inputs=[dict(what="The paper's analysis code. Durations of the sound files, which the dataset does not hold, and analysis parameters the Methods do not give (named in the docstring of numbers_seeg.py).",
   source="https://github.com/alexrockhill/numbers at commit ccbf7103c0feff096f03bf6c2566906398e47948, with earlier versions of the analysis at 7bc383f and cb58c09"),
  dict(what="FreeSurfer's lookup table of label numbers and names, for the wmparc volumes, as shipped with the Python package MNE.",source="https://pypi.org/project/mne/ at the version in the entry's requirements.lock.txt")],
 outcomes=o,findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=96,allow_unicode=True)
root=""
open(root+"attempts/rockhill-2024-01.yaml","w").write(s)
q="""# Questions from attempt rockhill-2024-01 (author, 2026-12-30) about the claims file
# claims/rockhill-2024.yaml, asked under docs/protocol.md, Author, step 1.6. The attempt applied the
# criteria as written.
"""+yaml.dump(dict(dataset="openneuro:ds005415",paper="doi:10.1371/journal.pone.0313155",questions=[dict(claim="fig3-significant-contact-counts",asked=__import__("datetime").date(2026,12,30),
question="The claims file (M4) puts time zero of the auditory formats at the end of the sound and lists the onset as a variant only. The Methods centre the window on the presentation of the stimulus, which reads as the onset for every format. Should the onset be a reading of its own, or the adopted one, for this claim and the others on spoken numbers and beeps?",
passage='Methods, Classification, "-1 s prior to number stimulus presentation to 1 s afterward"; against it Results, auditory formats, paragraph 1, "before the end of the audio presentation at 0 s".',
why="From the end of the sound 792 contacts classify spoken numbers and 272 beeps, and the claim is not reproduced. From the onset 972 (40.4%) and 681 (28.3%) do, three of the four formats match, and it would be partially reproduced. The left putamen would also rank first of the subcortical areas for both formats (fig5a-6a-left-putamen-best-subcortical).")]),sort_keys=False,width=96,allow_unicode=True)
open(root+"questions/rockhill-2024.yaml","w").write(q)
import re
for t in (s,q): print(len(t), re.findall(r".{30}(?:—|\*\*|\brather\b).{10}",t))
print(len(o),[x["outcome"] for x in o].count(R),[x["outcome"] for x in o].count(P))
E
cd $TMPDIR; . venv/bin/activate; python record.py; grep -n "': \|^ *- '\|: '" attempts/rockhill-2024-01.yaml | head; for k in M4 "end of the audio" "0 s"; do grep -n "$k" claims/rockhill-2024.yaml | head -4; done; grep -o "prior to number stimulus presentation.\{40\}" -r paper | head -2; grep -oh ".\{60\}end of the audio.\{40\}" -r paper | head -2
```

```
Wed Dec 30 04:11:41 UTC 2026

real	48m36.389s
user	160m56.667s
sys	5m17.180s
Installed kernelspec registry-rockhill-2024 in executed/rockhill-2024/.venv/share/jupyter/kernels/registry-rockhill-2024
0 error(s)
pass  reproduce_rockhill_2024.ipynb  (2901 s)
Wed Dec 30 05:00:18 UTC 2026
```

```
40538 []
1307 []
28 14 4
59:  - 'Assumed for M5, the inter-trial window: 0.5 s of the inter-trial interval mirrored to 2 s, as
82:  - 'Assumed for M5, the inter-trial window: 0.5 s of the inter-trial interval mirrored to 2 s, as
98:  - 'Assumed for M5, the inter-trial window: 0.5 s of the inter-trial interval mirrored to 2 s, as
115:  - 'Assumed for M5, the inter-trial window: 0.5 s of the inter-trial interval mirrored to 2 s, as
117:  - 'Assumed for M8, the value of an area: the highest value among its atlas labels, each label being
119:  - 'Assumed for M9, all formats together: the lowest of a contact''s four accuracies. The other reading,
121:  - 'Assumed for the parietal lobe: without postcentral cortex. The lobe with it is shown.'
137:  - 'Assumed for M5, the inter-trial window: 0.5 s of the inter-trial interval mirrored to 2 s, as
139:  - 'Assumed for M8, the value of an area: the highest value among its atlas labels, each label being
141:  - 'Assumed for M9, all formats together: the lowest of a contact''s four accuracies. The other reading,
53:# M4 Stimulus window. -1 to 1 s around the stimulus (Methods, Classification). Time zero is stimulus
173:    code's window and 20 components (M4, M6) are shown as variants.
323:    zero at the end of the sound (M4). Per contact, (i) gamma (above 30 Hz) and (ii) theta to low
561:  - Opening comment, M4 and M5, the code before cf10e1d has the -1 to 1 s window and repeats the
55:#    Classification of auditory representation formats, paragraph 1, "the end of the audio
319:    before the end of the audio presentation at 0 s.
56:#    presentation at 0 s"; the code moves the event "Cue" by the sound's duration and keeps the
[... 4 more lines not kept]
```

**Agent**

The full run passed in 48.4 minutes with no errors. Now I'll compare its output line by line with the development output and check the record's numbers against it.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; REPO= X=$(ls $REPO/executed/rockhill-2024/*.ipynb | head -1); echo $X
sed -i 's/Assumed for M5, the inter-trial window: /Assumed for M5, the inter-trial window, is /; s/Assumed for M8, the value of an area: /Assumed for M8, the value of an area, is /; s/Assumed for M9, all formats together: /Assumed for M9, all formats together, is /; s/Assumed for M11, a significant time-frequency point: /Assumed for M11, a significant time-frequency point, is /; s/Assumed for the parietal lobe: /The parietal lobe is assumed to be /; s/is 0.5 s of the inter-trial/is 0.5 s of the inter-trial/' record.py
sed -i 's/The parietal lobe is assumed to be without/The parietal lobe is assumed to be the claims file'"'"'s first, without/' record.py; python record.py; grep -c "^ *- '\|: '" $REPO/attempts/rockhill-2024-01.yaml; grep -n "^ *- '\|: '" $REPO/attempts/rockhill-2024-01.yaml | head
python show.py $X > full.txt; python show.py devout2.ipynb > dev2.txt; diff dev2.txt full.txt | head -40; wc -l full.txt
python numcheck.py $X | grep -v "\[\]$"
cat > reccheck.py <<'P'
import yaml,json,re,sys
r=yaml.safe_load(open(sys.argv[1])); nb=json.load(open(sys.argv[2])); by={}
for c in nb["cells"]:
    t="".join("".join(x.get("text",[])) or "".join(x.get("data",{}).get("text/plain",[])) for x in c.get("outputs",[]))
    for g in c["metadata"].get("tags",[]): by[g]=by.get(g,"")+t
for d in [*r["outcomes"],*r["findings"]]:
    o=by.get(d.get("output"),"").replace(",",""); o2=re.findall(r"\d+\.?\d*",o); vals=[float(v) for v in o2]
    if "output" not in d: continue
    miss=[]
    for v in re.findall(r"(?<![\w.])\d[\d,]*\.?\d*%?",d.get("notes") or d["statement"]):
        v=v.rstrip(".,").replace(",",""); p=v.rstrip("%"); x=float(p); k=len(p.split(".")[1]) if "." in p else 0
        c=[round(a,k)==x for a in vals]+([round(a*100,k)==x for a in vals] if "%" in v else [])
        if len(p)>1 and not any(c): miss.append(v)
    print(d["output"],miss)
P
python reccheck.py $REPO/attempts/rockhill-2024-01.yaml $X
cd $REPO; python tools/entry.py check entries/rockhill-2024 2>&1 | tail; python tools/entry.py handover entries/rockhill-2024 2>&1 | tail -5; find executed/rockhill-2024/handover; git status --short; date -u
```

```
executed/rockhill-2024/reproduce_rockhill_2024.ipynb
40695 []
1307 []
28 14 4
0
146c146
< sub-72: 174 contacts, 167 s
---
> sub-72: 174 contacts, 176 s
148c148
< sub-73: 189 contacts, 208 s
---
> sub-73: 189 contacts, 209 s
150c150
< sub-78: 180 contacts, 195 s
---
> sub-78: 180 contacts, 186 s
152c152
< sub-79: 186 contacts, 224 s
---
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; diff dev2.txt full.txt | grep '^[<>]' | grep -v "contacts, [0-9]* s$"; sed -n '/finding-truncated/,/sanity/p' full.txt | cut -c1-260 | head -150; grep -n "Trials\|trials per format\|non-catch" full.txt | head; ls executed 2>/dev/null; grep -c "Result:" executed/rockhill-2024/handover/reproduce_rockhill_2024.ipynb
```

```
> 
< 
> 
< 
<   beeps: left putamen (0, 13, 4), right putamen (0, 0, 0) (significant, contacts, participants); right value nan
>   beeps: left putamen (0, 13, 4), right putamen (0, 0, 0) (significant, contacts, participants); right value nan
##### ['finding-truncated-recording']
sub-72: header 11592 records (1449 s), file 11592.0 records (1449 s) 

sub-73: header 7608 records (951 s), file 7608.0 records (951 s) 

sub-78: header 7952 records (994 s), file 7952.0 records (994 s) 

sub-79: header 9592 records (1199 s), file 9592.0 records (1199 s) 

sub-80: header 9128 records (1141 s), file 791.8 records (99 s)   <-- truncated

sub-82: header 44000 records (1100 s), file 44000.0 records (1100 s) 

sub-83: header 8096 records (1012 s), file 8096.0 records (1012 s) 
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/sanity/,/#####.*claim:fig3-sig/p' full.txt | cut -c1-300 | head -110
```

```
##### ['sanity']
     contacts  trials  kept  threshold_uV  flagged                sd_uV  catch  arabic  dots  spoken  beeps
sub                                                                                                        
72        174     146   146          3315        0  [18.1, 44.3, 154.4]     18      28    28      26     24
73        189     198   198          7845        0  [27.6, 56.5, 254.3]     18      36    39      37     36
78        180     188   188          5059        0  [13.7, 35.9, 161.2]     19      34    36      34     36
79        186     182   182          1585        0  [16.4, 43.8, 151.5]     20      33    35      31     35
82        248     194   193          8027        0  [24.4, 66.4, 254.9]     19      34    36      37     36
83        195     194   193          5132        0  [15.0, 42.8, 160.9]     19      34    37      37     36
84        171     174   173          4289        0  [20.1, 51.8, 189.9]     18      32    34      34     31
85        222     151   151          5181        0  [16.7, 44.2, 212.6]     15      26    29      25     30
86        213     174   173          6628        0  [17.0, 54.1, 328.1]     17      28    34      33     34
90        230     218   217          2295        0  [22.6, 61.2, 185.2]     21      27    35      32     35
91        214     157   153          1322        0  [10.6, 29.3, 117.7]     19      20    20      21     22
92        181     215   215          2343        0  [12.3, 35.3, 117.2]     19      30    34      33     32
contacts: 2403 ; trials rejected: 9 of 2191 ; contacts marked bad by the rejection rule: 0
sd_uV: smallest, median and largest standard deviation over contacts, microvolts

Shift of the events to the recording's clock (s), photodiode step at the shifted, next best (over 1 s away) and filed times
      channel   sample  photodiode   offset    score  next_best  as_filed  before  after   late
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; REPO=
cd $REPO/entries/rockhill-2024; PYTHONDONTWRITEBYTECODE=1 python - <<'P'
import numbers_seeg as ns
for s in ns.SUBJECTS:
    e=ns.tsv(ns.ieeg_name(s,"task-numbers_run-1_events.tsv")); print(s, e[["onset","trial_type"]].iloc[0].tolist() if "trial_type" in e else e.iloc[0].tolist())
P
cd $TMPDIR; python - <<'P'
s=open("record.py").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("(a check made while preparing, not run in the notebook)","(shown in the sanity cell)")
r("Trials per format are 20 to 39 in most participants, below","Trials per format are 20 to 39 in every participant, below")
r("Trials per format are 20 to 39 in most participants, where","Trials per format are 20 to 39 in every participant (the sanity cell), where")
r("it rejects few.","it rejects 9 of 2,191.")
r("The first fixation is at about 5.0 s in every file, while","The first fixation is at about 5.0 s in each of these files, while")
r("Sub-80 could not be checked.","Sub-80 could not be checked. The cell shows sub-73 and sub-92; the notebook's sanity cell gives the shift, the photodiode step and the auditory response of every participant.")
r("shows that it is right.\"","shows that it is right. The cell shows one participant of each kind, sub-79 and sub-84; the sanity cell gives all.\"")
open("record.py","w").write(s)
P
python record.py; cd $REPO; python tools/entry.py check entries/rockhill-2024 | tail -3; for t in tools/claims_check.py; do python $t rockhill-2024 2>&1 | tail -3; done
$TMPDIR/venv/bin/python -c "
import json,yaml,jsonschema
r=yaml.safe_load(open('attempts/rockhill-2024-01.yaml')); jsonschema.validate(json.loads(json.dumps(r,default=str)),json.load(open('schemas/attempt.schema.json'))); print('schema ok')"
ls -a entries/rockhill-2024; git status --short attempts entries questions claims docs; git diff --stat; date -u
```

```
72 [np.float64(5.0), 'FixationOnset']
73 [np.float64(5.0), 'FixationOnset']
78 [np.float64(5.0), 'FixationOnset']
79 [np.float64(5.0), 'FixationOnset']
80 [np.float64(5.0), 'FixationOnset']
82 [np.float64(5.0), 'FixationOnset']
83 [np.float64(5.0), 'FixationOnset']
84 [np.float64(0.968), 'FixationOnset']
85 [np.float64(5.0), 'FixationOnset']
86 [np.float64(5.0), 'FixationOnset']
90 [np.float64(5.0), 'FixationOnset']
91 [np.float64(5.0), 'FixationOnset']
92 [np.float64(4.999), 'FixationOnset']
40949 []
1307 []
28 14 4
0 error(s)
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  rm -rf entries/rockhill-2024/__pycache__; timeout 60 python tools/entry.py all entries/rockhill-2024 2>&1 | tail -4; git status --short --untracked-files=all entries | head; ls -laR entries/rockhill-2024/.claude 2>/dev/null | head; date -u
```

```
0 error(s)
pass  reproduce_rockhill_2024.ipynb  (2901 s, reused)
reused the executed copies of 2026-12-30 05:00 UTC: nothing the run reads has changed since (hash 5b28fa564a63). Nothing was executed and no environment was built; --fresh runs it again.
?? entries/rockhill-2024/README.md
?? entries/rockhill-2024/claim_tests.py
?? entries/rockhill-2024/entry.yaml
?? entries/rockhill-2024/numbers_seeg.py
?? entries/rockhill-2024/reproduce_rockhill_2024.ipynb
?? entries/rockhill-2024/requirements.in
?? entries/rockhill-2024/requirements.lock.txt
entries/rockhill-2024/.claude:
total 12
drwxr-xr-x 3 runner runner 4096 Dec 30 04:08 .
drwxr-xr-x 3 runner runner 4096 Dec 30 05:01 ..
drwx------ 2 runner runner 4096 Dec 30 04:08 .cc-writes

entries/rockhill-2024/.claude/.cc-writes:
total 8
drwx------ 2 runner runner 4096 Dec 30 04:08 .
drwxr-xr-x 3 runner runner 4096 Dec 30 04:08 ..
[... 1 more lines not kept]
```

**Agent**

# Report: `rockhill-2024`, attempt 01

The attempt is finished: 28 claims tested and none blocked. 14 were reproduced, 4 partially reproduced and 10 not reproduced. The entry is locked, checked with 0 errors, run once in full, and the handover is built. Nothing was committed or pushed, and I did not verify my own work.

The main result for data users is that **the event times in the dataset do not match the recordings**. I corrected them before the analysis.

## 1. Outcomes

A = rests on an assumption, because the possible readings of the paper disagree. S = changes with the random seed.

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig3-significant-contact-counts` | not reproduced | Arabic 14.4%, beeps 11.3%, spoken 33.0%, dots 8.8% (paper 14.0, 30.4, 37.5, 13.3) |
| `fig3-accuracy-above-chance` | reproduced | means 0.547 to 0.643 |
| `results-all-four-formats-74` | not reproduced (A) | 21 against 74; 69 under the other inter-trial window |
| `fig4a-left-parietal-lingual-highest` | not reproduced (A) | 0 of 6 left lingual contacts |
| `fig4a-parietal-bilateral-left-inferior` | not reproduced (A, S) | 7 left, 0 right |
| `fig4b-top-three-contacts` | not reproduced | all in sub-83 |
| `fig4-frontoparietotemporal-network` | reproduced | 95% of 21 contacts |
| `fig5a-beeps-temporal-parietal` | reproduced (S) | right parietal value rests on 3 contacts |
| `fig5a-6a-left-putamen-best-subcortical` | not reproduced (A) | beeps 0 of 13; third for spoken |
| `fig6a-putamen-similar-to-superior-temporal` | not reproduced | 0.719 against 0.910 and 0.897 |
| `fig5b-beeps-top-three-contacts` | not reproduced | all under left Heschl's gyrus |
| `fig5b-beeps-spectral-features` | partially reproduced (A, S) | holds in one contact |
| `fig6a-spoken-superior-temporal-best` | partially reproduced | four labels rank higher |
| `fig6b-spoken-top-three-contacts` | reproduced | only through ties: 455 of 3,276 choices |
| `fig6b-spoken-spectral-features` | reproduced (A) | high-frequency increases in all 22 tied contacts |
| `fig7a-arabic-regions` | reproduced (A) | 0.754 to 0.899, median 0.732 |
| `fig7b-arabic-top-three-contacts` | not reproduced (S) | lateral occipital, supramarginal, fusiform |
| `fig7b-arabic-spectral-features` | reproduced (A, S) | partial in the other four seeds |
| `fig8a-dots-left-parietal-best` | partially reproduced (A) | 0.852, fifth label; first among lobes |
| `fig8a-dots-frontal-robust` | reproduced (A) | 0.798 and 0.750, median 0.725 |
| `fig8a-dots-right-parietal-lower` | reproduced (A) | 0.572 against 0.575 over all contacts, negligible |
| `fig8b-dots-top-three-contacts` | partially reproduced (A) | left side only |
| `fig8b-dots-spectral-features` | reproduced (A) | alpha and beta decrease, high frequencies increase |
| `fig9-theta-to-beta-well-represented` | reproduced (A) | all four formats |
| `fig9-auditory-high-frequency-increases` | reproduced (A) | at most 2 contacts at any point for beeps |
| `fig9-theta-beta-direction` | not reproduced | spoken beta goes the opposite way |
| `fig9-high-frequency-highest-accuracy` | reproduced (A) | 0.920 against at most 0.815 |
| `fig9-below-30hz-above-chance` | reproduced | the test could hardly fail |

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** event times are 10 to 488 s off the recording's clock in 11 of the 12 readable participants. With the times as filed, only 1.1% to 4.4% of contacts are significant.
- **Critical:** in seven participants the "fixation" event is really the stimulus, so all their events are 1.1 s late.
- **Critical:** in sub-84, events and behaviour rows are one trial out of step.
- **Major:** the sub-80 recording holds 99 of its 1,141 s, so I analysed 12 participants and 2,403 of 2,567 contacts.
- **Minor:**
  - Some units and one sample column are wrong, and the photodiode channel is not named.
  - Two formats are undocumented.
  - There is no timing jitter, and there are 20 to 39 trials per format where the paper has 40.

**Main assumptions**
- The inter-trial window is 0.5 s mirrored to 2 s.
- An area's value is that of its best label.
- "All formats" means the lowest of a contact's four accuracies.
- A significant point comes from the one-sample cluster test.
- The parietal lobe excludes postcentral cortex.

**Questions for the paper's authors**
- How was the inter-trial window built?
- Is time zero for sounds their start or their end?
- Were the deposited event times the ones used in the analysis?
- What do the "all formats" maps show, how is an area's value taken, and which test marks a significant point?

The record also notes that the final code differs from the Methods, and that the paper gives both 2,482 and 2,567 contacts.

**Question for a reader (one):** should sound onset be time zero for the auditory formats? With onset, three of the four Figure 3 counts match, that claim becomes partially reproduced, and the left putamen ranks first among subcortical areas for both sounds.

## 3. Protocol points

1. **Correcting wrong event times:** the protocol says to trust the data, but not whether a correction this large is a deviation. I recorded it as a deviation and a finding, and show the result with times as filed.
2. **Outcomes reached only through ties:** there is no general rule. I followed the claims file (any choice counts) and report how many choices agree.
3. **Seeds for a computation shared by many claims:** seeds are defined per claim. I used the Figure 3 claim's seed for classification and one Figure 9 claim's seed for the cluster tests.
4. **Five seeds for every reading:** this does not fit in 60 minutes. The alternative inter-trial window and the pooled-formats reading were run under the first seed only.
5. **Two forms of one reading:** the claims file gives two forms of the pooled-area reading for `fig8a-dots-left-parietal-best`, and they disagree. I ran both and marked the outcome as assumed.
6. **Finding cells that "load only what they need":** showing a clock error means streaming a whole recording. Those cells show two participants, and the `sanity` cell covers all.
7. **Tests that can hardly fail:** the protocol does not cover claims true by construction, such as `fig9-below-30hz-above-chance`. I kept the outcome and said so in the notes.

## 4. Runtime and failures

- The full run took 48.4 minutes (limit 60) and passed the first time. Peak memory was about 3.8 GB in development.
- sub-80 could not be analysed. No other participant failed.
- My comparison of the cluster tests with MNE's is weak: they agreed on one contact, but neither found a cluster there.
- After the run I corrected wording in the attempt record only. The entry is unchanged since the run.

The record is `attempts/rockhill-2024-01.yaml`, the reader question is in `questions/rockhill-2024.yaml`, and the verifier's files are in `executed/rockhill-2024/handover/`.

## End of run

83 turns, 168 minutes, $8.63 at API prices, result: success.
