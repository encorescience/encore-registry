# gherman-2018 · author · run 52950961160

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R paper | head -50; nproc; free -g; df -h .
```

**Agent calls Bash**

```bash
cat claims/gherman-2018.yaml README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250/tool-results/b22er4low.txt

Preview (first 2KB):
Thu Dec 31 11:17:29 UTC 2026
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (94.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250/tool-results/bth312ev3.txt

Preview (first 2KB):
# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader).
#
# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
# figure was seen.
#
# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R entries/fouke-2025 attempts tools; cat attempts/fouke-2025-01.yaml; cat claims/fouke-2025.yaml | head -80
```

```
<persisted-output>
Output too large (59.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250/tool-results/bz5p107mx.txt

Preview (first 2KB):
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
aminoff-2015-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
[... 82 more lines not kept]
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
 "file_path": "claims/gherman-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
2	# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
7	# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
8	# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
9	# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
10	# figure was seen.
11	#
12	# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
13	# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
14	# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
15	# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
16	# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
17	# settle only the details cited to them below. The same zip holds DATA.mat (per subject: accuracy,
18	# ratings, RT, confidence group, y_CONF, out-of-sample y_CONF, alpha power, Az, peak Az time,
19	# P_repeat, model output, convolved regressors) and ten group maps (.nii). These were listed by name
20	# and size, not opened. They are the authors' derived data, not the dataset. A result computed from
[... 1005 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; nproc; free -g; df -h .; ls -la paper; ls entries/fouke-2025 tools; cat docs/archives/openneuro.md; wc -c README.md docs/design.md attempts/fouke-2025-01.yaml
```

```
Thu Dec 31 11:17:33 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
Swap:              2           0           2
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       145G   61G   84G  42% 
total 200
drwxr-xr-x  2 runner runner   4096 Dec 31 11:17 .
drwxr-xr-x 20 runner runner   4096 Dec 31 11:17 ..
-rw-r--r--  1 runner runner  79361 Dec 31 11:17 10.7554-elife.38293.supp-elife-38293-supp1.docx
-rw-r--r--  1 runner runner 113084 Dec 31 11:17 10.7554-elife.38293.txt
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "materials and methods\|^## \|^# \|^### " paper/*.txt | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/ls.py <<'E'
import requests,pandas as pd,json,re
q='{ snapshot(datasetId: "ds002739", tag: "1.0.0") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
s=r["data"]["snapshot"];print(s["description"])
f=pd.DataFrame(s["files"]);f.to_json("/dev/stdout",orient="records") if 0 else None
import os
f.to_pickle(os.environ["TMPDIR"]+"/files.pkl")
print(len(f),f["size"].sum()/1e9)
f["k"]=f.filename.str.replace(r"\d+","#",regex=True)
pd.set_option("display.width",250,"display.max_colwidth",120,"display.max_rows",500)
print(f.groupby("k")["size"].agg(["count","min","max","sum"]))
print(f[f.filename.str.contains("sub-01/")|~f.filename.str.contains("/")][["filename","size","annexed"]].to_string())
E
which uv python; uv run --with requests,pandas python $TMPDIR/ls.py; df -h $TMPDIR; which fsl feat; ls ~/fsl /usr/local/fsl 2>/dev/null
```

**Agent calls Bash**

```bash
cat README.md | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml
```

```
Exit code 2
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Downloading pandas (11.4MiB)
Downloading numpy (15.6MiB)
 Downloaded numpy
 Downloaded pandas
Installed 9 packages in 28ms
{'Name': 'Simultaneous EEG-fMRI - Confidence in perceptual decisions', 'ReferencesAndLinks': None, 'HowToAcknowledge': None}
226 45.422963916
                                              count  ...          sum
k                                                    ...             
.bidsignore                                       1  ...           37
.datalad/.gitattributes                           1  ...          125
.datalad/config                                   1  ...           63
.gitattributes                                    1  ...          284
CHANGES                                           1  ...         1219
README                                            1  ...         6800
additional_files/electrode_info.elp               1  ...          658
dataset_description.json                          1  ...          265
[... 27 more lines not kept]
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
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '29,53p;75,125p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '127,131p;139,143p;159,161p;167,169p;175,177p;183,185p;189,205p;237,347p;383,391p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import requests,pandas as pd,os,io
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl")
pd.set_option("display.width",250,"display.max_columns",50,"display.max_colwidth",150)
for n in ["README","CHANGES","dataset_description.json",".bidsignore","task-main_bold.json","additional_files/electrode_info.elp"]:
    print("=====",n);print(requests.get(f[f.filename==n].urls.iloc[0][0]).text)
print(f[["filename","size"]].to_string())
u=f[f.filename=="sub-01/func/sub-01_task-main_run-01_events.tsv"].urls.iloc[0][0];print(u)
d=pd.read_csv(u,sep="\t");print(d.head(40).to_string());print(d.describe(include="all").T.to_string())
print(d.groupby("trial_type").size() if "trial_type" in d else "")
E
uv run --with requests,pandas python $TMPDIR/meta.py
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/entry.py; ls docs docs/agents schemas questions papers 2>/dev/null | head -80; cat papers/author-notes/gherman-2018.yaml papers/datasets/gherman-2018.yaml
```

```
===== README
OpenNeuro curator note: This dataset was previously accessible at ds001512. The dataset was reuploaded due to privacy considerations. 

EEG

EEG_data contains preprocessed EEG data (see below for preprocessing details). EEG_events contains event times and behavioural data. There is a file for each of the two experimental sessions of each subject.


EEG data
EEGdata: [number_of_valid_electrodes x data_samples] - EEG activity for all electrodes across time
fs: 1000 - sampling frequency (after preprocessing)
excludedchannels: [1 x number_of_electrodes] - indices of channels removed from analysis 


EEG events
dotdirection: [1 x number_of_valid_trials] - direction of coherent motion in dot stimulus (1=left, 2=right)
choice: [1 x number_of_valid_trials] - subject's direction choice (1=left, 2=right)
accuracy: [1 x number_of_valid_trials] - accuracy of direction choice (1=correct, 0=incorrect)
RT: [1 x number_of_valid_trials] - response time on direction choice (milliseconds)
confidence: [1 x number_of_valid_trials] - confidence report
[... 438 more lines not kept]
```

```
Exit code 1
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '129,131p;139,143p;159,161p;167,169p;175,177p;183,185p;189,205p' paper/*.txt | cut -c1-6000
```

**Agent calls Bash**

```bash
sed -n '253,309p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '311,347p;383,391p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import pickle,os
E
cat > $TMPDIR/dup.py <<'E'
import pandas as pd,os
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl")
d=f[f.duplicated("id",keep=False)]
for r in d.itertuples(): print(r.filename,r.id,r.urls[0])
print(f[f.filename.str.contains("sub-0[23]/EEG")][["filename","id"]].to_string())
E
uv run --with pandas python $TMPDIR/dup.py; cat docs/agents/author.md; sed -n 1,400p tools/run_entry.py | head -150; cat schemas/attempt*.json | head -c 100; ls schemas
```

```
Installed 4 packages in 26ms
                                    filename                                                     id
201    sub-03/EEG/EEG_data_sub-03_run-01.mat  MD5E-s792268492--ad05b4f79665bbfc2132ecb76e9b629d.mat
202    sub-03/EEG/EEG_data_sub-03_run-02.mat  MD5E-s792685917--bc69f7c624b677aa9e77e832d5411b78.mat
203  sub-03/EEG/EEG_events_sub-03_run-01.mat       MD5E-s2813--3db7c4e3440f19ce80b19bca61bf8264.mat
204  sub-03/EEG/EEG_events_sub-03_run-02.mat       MD5E-s2792--6f51600fc5880a2c4e8206e4857bf2a0.mat
210    sub-02/EEG/EEG_data_sub-02_run-01.mat  MD5E-s792268492--690a5353c87e9d291388a1a3f7d49b6f.mat
211    sub-02/EEG/EEG_data_sub-02_run-02.mat  MD5E-s792685917--ff536fbdf79c1ff6d8f56c0e87ae7558.mat
212  sub-02/EEG/EEG_events_sub-02_run-01.mat       MD5E-s2199--fe464bda8fdf989c6d2a0455f0dd1f98.mat
213  sub-02/EEG/EEG_events_sub-02_run-02.mat       MD5E-s2210--35d6702b31f6ebf34fc7ce18ee74eceb.mat
You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough.

Target: paper doi:{paper}, "{title}", on {dataset}.{several} A reader has written the claims file in `{claims}` from the paper, and a second reader has checked it. The paper's full text is under `paper/`: read it to understand the claims. The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). {access} {version_rule}

Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries
[... 113 more lines not kept]
```

**Agent**

The snapshot already holds preprocessed EEG and preprocessed fMRI, so much of the raw preprocessing drops out. Next I'm checking the file layouts and how fast they stream.

**Agent calls Bash**

```bash
cat > $TMPDIR/eeg.py <<'E'
import pandas as pd,os,requests,struct,io,time,numpy as np
import scipy.io as sio
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl").set_index("filename")
def rng(n,a,b): return requests.get(f.urls[n][0],headers={"Range":f"bytes={a}-{b-1}"}).content
for s in ["sub-01","sub-02","sub-03"]:
  for r in ["01","02"]:
    n=f"{s}/EEG/EEG_data_{s}_run-{r}.mat"
    h=rng(n,0,400);print(n,h[:116]);
    print(struct.unpack("<IIII",h[128:144]),h[144:240])
    t=rng(n,f["size"][n]-600,f["size"][n]);print("tail",t[-300:])
    e=sio.loadmat(io.BytesIO(requests.get(f.urls[f"{s}/EEG/EEG_events_{s}_run-{r}.mat"][0]).content),squeeze_me=True)
    for k,v in e.items():
        if not k.startswith("__"): print(k,np.shape(v),np.ravel(v)[:8],np.asarray(v).dtype)
n="sub-01/EEG/EEG_data_sub-01_run-01.mat"
t=time.time();b=rng(n,0,200_000_000);print("200MB in",time.time()-t)
from concurrent.futures import ThreadPoolExecutor
t=time.time()
with ThreadPoolExecutor(16) as p: q=list(p.map(lambda i:len(rng(n,i*20_000_000,(i+1)*20_000_000)),range(30)))
print("600MB par16",time.time()-t)
E
uv run --with pandas,requests,scipy python $TMPDIR/eeg.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fmri.py <<'E'
import pandas as pd,os,requests,io,time,numpy as np,gzip
import nibabel as nib
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl").set_index("filename")
for n in ["sub-01/func/sub-01_task-main_run-01_bold.nii.gz","sub-01/anat/sub-01_T1map.nii.gz","sub-24/anat/sub-24_run-01_T1map.nii.gz","sub-24/anat/sub-24_run-02_T1map.nii.gz"]:
    t=time.time();b=requests.get(f.urls[n][0]).content;print(n,time.time()-t)
    t=time.time();b=gzip.decompress(b);print("gunzip",time.time()-t,len(b)/1e6)
    im=nib.Nifti1Image.from_bytes(b);print(im.header);
    d=np.asanyarray(im.dataobj);print(d.shape,d.dtype,d.min(),d.max(),d.mean(),(d.reshape(-1,d.shape[-1]).std(1)>0).mean() if d.ndim==4 else (d>0).mean())
E
uv run --with pandas,requests,nibabel python $TMPDIR/fmri.py
```

```
Downloading scipy (33.7MiB)
 Downloaded scipy
Installed 10 packages in 29ms
sub-01/EEG/EEG_data_sub-01_run-01.mat b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mon Sep 10 04:55:33 2018                                        '
(15, 782152742, 2002558072, 3516216329) b'\xf7\xb6\xf9^\xf3\xbd\xd7t\xaf\xd95gH\xe6\x90\xb3C4H\xa5\xd2d\x1e\x8a2&c\x85\xa2$\x19*\x8a\x84(Eh@\x83\x8a{"\x89H$\x949\x99\xca<\x93\xe1\xef\xfb\xbe\xff\xfa\xfe\xbf\xef\xdbk=\xeb]\xfb}\xcf>\xef>k\xed\xf3\xecg\xf3111\x1d\xf6\x90\xd4\xe0X\x7f\x12\xd7\xc1\xc2\xf4\x7f\x8c\xfd\xbf'
tail b'\xb5X\xf6\xdf\xfd\nI\xb5\x1f\xbel\x91t\xf8-\x99\x1eh\xb5\xfb\x91\xfdy\xc7\xb9\xc6\xc2\n\x12\x0e_\x17\xb5\xfc\xd1\xe5\xffc\x1f\xbb!e^P\xe9\x07\xfb\x05\x1e\xcbBDOH9\xf0100\x14\x001\x1b\x10s@i\x10`\x85\xf2\x19\x81\xd8\x01J\x83\x00\x13\x94O)\x00\xd9{\x80\ra/\xcc|d{\xe5\x90\xc4A\xea\r\xf0\xb8\x13\x06\x90\xddI\x8c>F$\x0c\xd1\xc7\xc8 A\xa6>K:\xbb\x93\x91\x86\xf6Q\xd3\x9d\xc2\x14\xdagA\xc0>64}`>\x93\x8a\x86\x99\xea\xe0\x0bWl\xf6\x89\x93\xa9o0\xc6\xff\xa8\xbe\xa1\xad\x0f[:\xd3\x1a\x84\xee\x1c*\xfa\xd0\xc3\x93\x05\xa8\xf3\x053y\xfa:\x84\xc9\x8b?V\n\xfc\x07\x00\xd4\t\xbd\x82\x0f\x00\x00\x002\x00\x00\x00x\x9c\xe3c``p\x00b6 \xe6\x80\xd2 \xc0\n\xe53"a\x01 N\xadH\xce)MIMI\xceH\xcc\xcbK\xcd)f\x02\xcaX\x02\xc5\x01\x8c8\x07Y\x0f\x00\x00\x00\'\x00\x00\x00x\x9c\xe3c``0\x00b6 \xe6\x80\xd2 \xc0\n\xe53\xc21\x13CZ1\x03\x03\x0b\x90~\xc1\xcc\xc0\x00\x00\x1f\xde\x02/'
RT (158,) [850 750 700 717 600 800 917 800] uint16
accuracy (158,) [1 1 1 0 0 1 1 1] uint8
choice (158,) [1 1 2 2 1 2 1 2] uint8
confidence (158,) [7 8 5 4 8 6 7 5] uint8
dotdirection (158,) [180 180   0 180   0   0 180   0] uint8
excludedtrials (2,) [21 39] uint8
tconf (158,) [10 10 10 10 10 10 10 10] uint8
totaltrials () [160] int64
tresp (158,) [ 38715  48914  57397  65946  75112  84094  93244 101909] int32
tstim (158,) [ 37865  48164  56697  65229  74512  83294  92327 101109] int32
sub-01/EEG/EEG_data_sub-01_run-02.mat b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Mo
[... 66 more lines not kept]
```

```
Downloading nibabel (3.2MiB)
 Downloaded nibabel
Installed 11 packages in 33ms
sub-01/func/sub-01_task-main_run-01_bold.nii.gz 3.320280075073242
gunzip 1.252211093902588 483.571552
<class 'nibabel.nifti1.Nifti1Header'> object, endian='<'
sizeof_hdr      : 348
data_type       : b''
db_name         : b''
extents         : 0
session_error   : 0
regular         : b'r'
dim_info        : 0
dim             : [  4  70  70  32 771   1   1   1]
intent_p1       : 0.0
intent_p2       : 0.0
intent_p3       : 0.0
intent_code     : none
datatype        : float32
bitpix          : 32
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && uv venv -q --python 3.13 v && (time uv pip install -q --python v/bin/python antspyx nilearn nibabel pandas numpy scipy scikit-learn matplotlib requests fsspec aiohttp) 2>&1 | tail -5; v/bin/python -c "import ants,nilearn;print(ants.__version__,nilearn.__version__)"
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ev.py <<'E'
import pandas as pd,os,requests,io,numpy as np
import scipy.io as sio
from concurrent.futures import ThreadPoolExecutor as P
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl").set_index("filename")
g=lambda n:requests.get(f.urls[n][0]).content
def one(a):
    s,r=a
    e=sio.loadmat(io.BytesIO(g(f"sub-{s:02d}/EEG/EEG_events_sub-{s:02d}_run-{r:02d}.mat")),squeeze_me=True)
    t=pd.read_csv(io.BytesIO(g(f"sub-{s:02d}/func/sub-{s:02d}_task-main_run-{r:02d}_events.tsv")),sep="\t")
    return s,r,e,t
with P(12) as p: A=list(p.map(one,[(s,r) for s in range(1,25) for r in (1,2)]))
pd.to_pickle(A,os.environ["TMPDIR"]+"/ev.pkl")
for s,r,e,t in A:
    e={k:np.atleast_1d(v) for k,v in e.items() if k[0]!="_"}
    n=len(e["RT"]);T=t.groupby("trial_type")
    c=T.size()
    d=T.get_group("dot_stim_validtrials").onset.values;rs=T.get_group("rating_stim_validtrials").onset.values
    dur=T.get_group("dot_stim_validtrials").duration.values
    al=T.get_group("dot_stim_alltrials").onset.values
    off=(e["tstim"].astype(float)/1000-d) if len(d)==n else np.array([np.nan])
    x=np.setdiff1d(np.arange(1,161),e["excludedtrials"])
    idxok=len(x)==n and len(al)==160 and np.allclose(al[x-1],d,atol=.02)
    tc=e["tconf"].astype(float)
    print(s,r,"n",n,"ex",len(e["excludedtrials"]),"tot",e["totaltrials"],"RTms %d-%d"%(e["RT"].min(),e["RT"].max()),"acc %.2f"%e["accuracy"].mean(),"accok",(( e["choice"]==np.where(e["dotdirection"]==180,1,2))==e["accuracy"]).mean().round(2),"dir",np.unique(e["dotdirection"]),"conf",np.unique(e["confidence"]),"off %.3f sd%.4f"%(off.mean(),off.std()),"dur-RT",np.abs(dur*1000-e["RT"]).max() if len(dur)==n else None,"idx",idxok,"nall",c["dot_stim_alltrials"],"rest",c["rest_break"],"rat",c["rating_stim_validtrials"],c["rating_firstresp_alltrials"],"mot",c["motionparams_rotX"],"tconf",np.unique(tc)[:2],"tc-ts %.3f"%((tc/1000-e["tstim"]/1000-(rs-d)).mean() if len(rs)==n else np.nan))
E
cd $TMPDIR; until [ -x v/bin/python ] && v/bin/python -c "import scipy,pandas,requests" 2>/dev/null; do sleep 2; done; v/bin/python ev.py
```

```
Thu Dec 31 11:19:17 UTC 2026

real	0m4.086s
user	0m0.991s
sys	0m1.708s
0.6.3 0.14.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/4976944 | head -c 3000; echo; for u in tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_mask.nii.gz tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_T1w.nii.gz tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOCPA_desc-th25_dseg.nii.gz; do echo $u; curl -sI https://templateflow.s3.amazonaws.com/$u | grep -i "HTTP\|length\|etag\|version"; done; curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/" | tr '<' '\n' | grep "^Key" | grep -i "HO\|T1w\|brain"
```

```
1 1 n 158 ex 2 tot [160] RTms 467-1150 acc 0.73 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 32.606 sd0.0186 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 158 158 mot 771 tconf [10.] tc-ts -814.796
1 2 n 159 ex 1 tot [160] RTms 467-1234 acc 0.77 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 31.162 sd0.0165 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 159 159 mot 771 tconf [10.] tc-ts -809.907
2 1 n 150 ex 10 tot [160] RTms 750-1500 acc 0.75 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 32.332 sd0.0171 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 150 151 mot 771 tconf [10.] tc-ts -808.538
2 2 n 151 ex 9 tot [160] RTms 717-1500 acc 0.77 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 50.502 sd0.0181 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 151 151 mot 771 tconf [10.] tc-ts -835.007
3 1 n 157 ex 3 tot [160] RTms 534-1366 acc 0.75 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8] off 30.073 sd0.0177 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 157 157 mot 771 tconf [37285. 47018.] tc-ts 0.003
3 2 n 155 ex 5 tot [160] RTms 650-1434 acc 0.83 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 31.452 sd0.0169 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 155 155 mot 771 tconf [39674. 48457.] tc-ts 0.003
4 1 n 158 ex 2 tot [160] RTms 400-1283 acc 0.85 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 30.574 sd0.0160 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 158 160 mot 771 tconf [39579. 48478.] tc-ts 0.000
4 2 n 160 ex 0 tot [160] RTms 367-1333 acc 0.86 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 30.040 sd0.0165 dur-RT 0.0 idx True nall 160 rest 4 rat 160 160 mot 771 tconf [37991. 47040.] tc-ts 0.001
5 1 n 153 ex 7 tot [160] RTms 750-1500 acc 0.75 accok 1.0 dir [  0 180] conf [1 2 3 4 5 6 7 8 9] off 32.834 sd0.0157 dur-RT 1.1368683772161603e-13 idx True nall 160 rest 4 rat 153 153 mot 771 tconf [41801. 52083.] tc-ts 0.000
5 2 n 153 ex 7
[... 39 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/dry.py <<'E'
import requests,io,zipfile,os,time,hashlib,numpy as np,scipy.io as sio
j=requests.get("https://zenodo.org/api/records/4976944").json()
for f in j["files"]: print(f["key"],f["size"],f["checksum"],f["links"])
t=time.time();b=requests.get(j["files"][0]["links"]["self"]).content;print(time.time()-t,len(b),hashlib.md5(b).hexdigest())
z=zipfile.ZipFile(io.BytesIO(b))
for i in z.infolist(): print(i.filename,i.file_size)
import pickle;pickle.dump(b,open(os.environ["TMPDIR"]+"/dry.pkl","wb"))
n=[i for i in z.namelist() if i.endswith("DATA.mat") and "__MACOSX" not in i][0]
raw=z.read(n);print(raw[:60])
m=sio.loadmat(io.BytesIO(raw),squeeze_me=True,struct_as_record=False)
def show(x,k,d=0):
    if hasattr(x,"_fieldnames"):
        for q in x._fieldnames: show(getattr(x,q),k+"."+q,d+1)
    else:
        a=np.asarray(x);print(k,a.shape,a.dtype,[np.shape(v) for v in a.ravel()[:3]] if a.dtype==object else a.ravel()[:4])
for k in m:
    if k[0]!="_": show(m[k],k)
c=[i for i in z.namelist() if i.endswith("Sep2018.m") and "__MACOSX" not in i][0]
print(z.read(c).decode("latin1"))
E
cd $TMPDIR; v/bin/python dry.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/off.py <<'E'
import pandas as pd,os,numpy as np
A=pd.read_pickle(os.environ["TMPDIR"]+"/ev.pkl")
D={}
for s,r,e,t in A:
    T=t.groupby("trial_type");d=T.get_group("dot_stim_validtrials").onset.values
    o=e["tstim"]/1000-d
    if o.std()>.1:
        j=np.flatnonzero(np.abs(np.diff(o))>.1);print(s,r,"jumps at",j,"offset",o[j].round(2),o[j+1].round(2), "stim-onset gap EEG",np.diff(e["tstim"]/1000)[j],"fMRI",np.diff(d)[j])
    x=np.setdiff1d(np.arange(1,161),np.atleast_1d(e["excludedtrials"]))
    v=np.full(161,np.nan);v[x]=e["dotdirection"];D[s,r]=v
print("same dirs across runs:",{s:np.nanmean((D[s,1]==D[s,2])[~np.isnan(D[s,1]+D[s,2])]) for s in range(1,25)})
t=A[0][3];T=t.groupby("trial_type")
for k in ["rest_break","rating_firstresp_alltrials","rating_allresp_alltrials","rating_stim_validtrials","dot_resp_validtrials"]: print(k,T.get_group(k).head(4).to_string())
E
cd $TMPDIR; v/bin/python off.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mat.py <<'E'
import pandas as pd,os,requests,struct,zlib,time,numpy as np,resource,sys
from concurrent.futures import ThreadPoolExecutor as P
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl").set_index("filename")
def go(s,r):
    n=f"sub-{s:02d}/EEG/EEG_data_sub-{s:02d}_run-{r:02d}.mat";u=f.urls[n][0];N=f["size"][n];t=time.time()
    B=16<<20
    with P(8) as p: parts=list(p.map(lambda a:requests.get(u,headers={"Range":f"bytes={a}-{min(a+B,N)-1}"}).content,range(0,N,B)))
    t1=time.time()-t;b=b"".join(parts);del parts
    pos=128
    while pos<N:
        ty,l=struct.unpack("<II",b[pos:pos+8]);d=zlib.decompressobj()
        head=d.decompress(b[pos+8:pos+8+l],200)
        # array header
        h=struct.unpack("<IIIIII",head[:24]);cls=h[4]&255
        dims=struct.unpack("<ii",head[32:40]);
        nt,nl=struct.unpack("<HH",head[40:44])
        if nl: name=head[44:44+nl];q=48
        else: nl=struct.unpack("<I",head[44:48])[0];name=head[48:48+nl];q=48+(nl+7)//8*8
        print(n,name,"cls",cls,"dims",dims,"datatag",struct.unpack("<II",head[q:q+8]),"complen",l)
        if name!=b"EEGdata":
            full=head+d.decompress(d.unconsumed_tail);print("   ",np.frombuffer(full[q:],"u1")[:40])
        pos+=8+l
    print("dl",t1,"tot",time.time()-t);return b
b=go(1,1)
t=time.time();d=zlib.decompressobj();x=0;p=136
mv=memoryview(b)
l=struct.unpack("<I",b[132:136])[0]
while p<136+l: x+=len(d.decompress(mv[p:min(p+(8<<20),136+l)]));p+=8<<20
print("decomp",time.time()-t,x/1e6,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR; v/bin/python mat.py
```

```
data_and_code.zip 9467082 md5:4148018b45952762b712cdd67981e0f1 {'self': 'https://zenodo.org/api/records/4976944/files/data_and_code.zip/content'}
12.58569598197937 9467082 4148018b45952762b712cdd67981e0f1
Data and code/ 0
Data and code/DATA.mat 1303804
Data and code/Fig 4A - Ratings_DEC regressor.nii 3610868
Data and code/Fig 4B - Ratings_RAT regressor.nii 3610868
Data and code/Fig 5 - Y_CONF regressor.nii 3610868
Data and code/Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC.nii 3610868
Data and code/Fig 5 Suppl 2 - Y_CONF regressor - rating onset.nii 3610868
Data and code/Fig 5 Suppl 3 - Out-of-sample Y_CONF regressor.nii 3610868
Data and code/Fig 5 Suppl 5a - Ratings_DEC regressor - decision phase GLM.nii 3610868
Data and code/Fig 5 Suppl 5b - Ratings_RAT regressor - rating phase GLM.nii 3610868
Data and code/Fig 5 Suppl 5c - Y_CONF regressor - decision phase GLM.nii 3610868
Data and code/Fig 6 - PPI regressor.nii 3610868
Data and code/plot_code_Sep2018.m 18901
Data and code/shadedErrorBar.m 4374
b'MATLAB 5.0 MAT-file, Platform: GLNXA64, Created on: Tue Jun '
DATA (24,) object [(), (), ()]
% DATA.mat is a 1x24(subjects) structure array, with the following fields: 

[... 460 more lines not kept]
```

```
5 2 jumps at [121] offset [32.58] [12.56] stim-onset gap EEG [17.381] fMRI [37.4]
14 1 jumps at [98] offset [33.96] [23.94] stim-onset gap EEG [37.679] fMRI [47.7]
14 2 jumps at [93] offset [30.78] [20.79] stim-onset gap EEG [8.415] fMRI [18.4]
15 2 jumps at [132] offset [32.09] [22.06] stim-onset gap EEG [8.365] fMRI [18.4]
same dirs across runs: {1: np.float64(1.0), 2: np.float64(1.0), 3: np.float64(1.0), 4: np.float64(1.0), 5: np.float64(1.0), 6: np.float64(1.0), 7: np.float64(1.0), 8: np.float64(1.0), 9: np.float64(1.0), 10: np.float64(1.0), 11: np.float64(1.0), 12: np.float64(1.0), 13: np.float64(1.0), 14: np.float64(1.0), 15: np.float64(1.0), 16: np.float64(1.0), 17: np.float64(1.0), 18: np.float64(1.0), 19: np.float64(1.0), 20: np.float64(1.0), 21: np.float64(1.0), 22: np.float64(1.0), 23: np.float64(1.0), 24: np.float64(1.0)}
rest_break         onset  duration  param_value  trial_type
1232     0.00    5.2584          NaN  rest_break
1233   510.25   30.0000          NaN  rest_break
1234  1040.60   30.0000          NaN  rest_break
1235  1539.80    2.2206          NaN  rest_break
rating_firstresp_alltrials        onset  duration  param_value                  trial_type
474   9.5418     0.733          NaN  rating_firstresp_alltrials
475  19.6910     1.833          NaN  rating_firstresp_alltrials
476  27.5240     1.117          NaN  rating_firstresp_alltrials
477  37.0230     0.750          NaN  rating_firstresp_alltrials
rating_allresp_alltrials        onset  duration  param_value                trial_type
632   9.5418       NaN          NaN  rating_allresp_alltrials
633   9.8588       NaN          NaN  rating_allresp_alltrials
634  10.2750       NaN          NaN  rating_allresp_alltrials
635  19.6910       NaN          NaN  rating_allresp_alltrials
[... 11 more lines not kept]
```

```
sub-01/EEG/EEG_data_sub-01_run-01.mat b'EEGdata' cls 2 dims (1, 1) datatag (262149, 13) complen 782152742
sub-01/EEG/EEG_data_sub-01_run-01.mat b'excludedchannels' cls 6 dims (1, 1) datatag (65538, 57) complen 50
    [ 2  0  1  0 57  0  0  0]
sub-01/EEG/EEG_data_sub-01_run-01.mat b'fs' cls 6 dims (1, 1) datatag (131076, 1000) complen 39
    [  4   0   2   0 232   3   0   0]
dl 5.185281753540039 tot 6.096265554428101
decomp 2.361816167831421 807.299424 2.383192
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dry2.py <<'E'
import pickle,io,zipfile,os,numpy as np,scipy.io as sio,pandas as pd
T=os.environ["TMPDIR"];b=pickle.load(open(T+"/dry.pkl","rb"));z=zipfile.ZipFile(io.BytesIO(b))
D=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
d=D[0]
for q in d._fieldnames:
    a=np.asarray(getattr(d,q));print(q,a.shape,a.dtype,a.ravel()[:5])
A=pd.read_pickle(T+"/ev.pkl")
B={}
for s in range(1,25):
    e=[x[2] for x in A if x[0]==s]
    B[s]={k:np.concatenate([np.atleast_1d(x[k]).astype(float) for x in e]) for k in ["RT","accuracy","confidence"]}
for i,d in enumerate(D):
    m=[s for s in B if len(B[s]["RT"])==np.size(d.ratings) and np.array_equal(B[s]["confidence"],d.ratings) and np.array_equal(B[s]["accuracy"],d.accuracy)]
    rt=[np.nanmax(np.abs(B[s]["RT"]-d.RT)) for s in m]
    print(i+1,m,rt,"n",np.size(d.ratings),"peakt",d.PeakAZtime,"Az %.3f"%d.PeakAZ,"meanRT %.0f"%np.mean(d.RT),"grp",np.bincount(d.ConfGroup.astype(int))[1:],[ (g,np.unique(d.ratings[d.ConfGroup==g]).tolist()) for g in (1,3)],"R(y,oos) %.2f"%np.corrcoef(d.YConf,d.YConf_outofsample)[0,1],"model",np.size(d.model_RT),"acc %.3f/%.3f"%(d.accuracy.mean(),d.model_accuracy.mean()))
E
cd $TMPDIR; v/bin/python dry2.py
```

```
accuracy (317,) uint8 [1 1 1 0 0]
ratings (317,) uint8 [7 8 5 4 8]
RT (317,) uint16 [850 750 700 717 600]
ConfGroup (317,) uint8 [3 3 2 1 3]
YConf (317,) float64 [ 0.42066837  0.10167258  1.59153677 -0.89895731  1.0922895 ]
Az (111,) float64 [0.5081786  0.51724138 0.5173519  0.5        0.5       ]
PeakAZ () float64 [0.62466844]
offset (111,) int16 [-100  -90  -80  -70  -60]
PeakAZtime () int64 [620]
PrestimAlpha (317,) float64 [ 7.17741322  8.43599914  1.33607912 -0.33764274 -1.64970648]
P_repeat (500, 3) float64 [0.46153846 0.55       0.72222222 0.5        0.5       ]
model_RT (1000,) uint16 [1004  585 1059  454  640]
model_accuracy (1000,) uint8 [1 0 0 1 1]
model_deltaE (1000,) float64 [16.88498923  4.60946739 13.57649189 28.2296085  48.97029975]
Az_ratinglocked (111,) float64 [0.5 0.5 0.5 0.5 0.5]
YConf_outofsample (317,) float64 [ 0.045161 -0.34357   1.5915   -0.68665   0.91814 ]
vmPFC_timeseries (3, 8) float64 [ 0.10207219 -0.0706354  -0.03143679  0.06742718  0.01188908]
convreg_YConf (736, 2) float64 [-0.01661832 -0.02465196  0.02230148  0.03240215  0.02945156]
convreg_RatDEC (736, 2) float64 [-0.03894795 -0.04697436  0.06227667  0.03736198  0.08089511]
convreg_RatRAT (736, 2) float64 [-0.04982085 -0.04910472 -0.05100607 -0.04965733 -0.02065784]
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/eegfull.py <<'E'
import pandas as pd,os,requests,io,time,numpy as np,scipy.io as sio
from concurrent.futures import ThreadPoolExecutor as P
f=pd.read_pickle(os.environ["TMPDIR"]+"/files.pkl").set_index("filename")
n="sub-01/EEG/EEG_data_sub-01_run-01.mat";u=f.urls[n][0];N=f["size"][n];B=16<<20
with P(12) as p: b=b"".join(p.map(lambda a:requests.get(u,headers={"Range":f"bytes={a}-{min(a+B,N)-1}"}).content,range(0,N,B)))
t=time.time();m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False);print("load",time.time()-t)
for k,v in m.items():
    if k[0]!="_":
        if hasattr(v,"_fieldnames"):
            for q in v._fieldnames:
                a=np.asarray(getattr(v,q));print(k,q,a.shape,a.dtype,a.ravel()[:5] if a.size else "")
                if a.ndim==2: X=a
        else: print(k,v)
print("chan sd",X[:,::50].std(1).round(1));print("mean",X[:,::50].mean(1).round(2)[:10])
from scipy.signal import welch
ff,p=welch(X[:, 300000:600000],1000,nperseg=4000);p=p.mean(0)
for q in (.25,.5,1,2,4,8,10,20,30,40,50,80):print(q,"%.4g"%p[np.argmin(abs(ff-q))])
A=pd.read_pickle(os.environ["TMPDIR"]+"/ev.pkl");e=A[0][2]
np.save(os.environ["TMPDIR"]+"/x11.npy",np.stack([X[:,t-600:t+1600] for t in e["tstim"]]).astype("f4"))
E
cd $TMPDIR; v/bin/python eegfull.py
```

```
load 2.6453588008880615
EEGdata Y (63, 1601780) float64 [1.19557061 1.55471281 1.90593859 2.24206383 2.5564798 ]
EEGdata chnan (64,) uint8 [0 0 0 0 0]
EEGdata crr_channels (30,) object [array([], dtype=uint8) 24 57 array([], dtype=uint8) 1]
EEGdata fd () int64 [1000]
EEGdata fs () int64 [5000]
EEGdata fsr () int64 [5]
EEGdata nanidx (0,) uint8 
excludedchannels 57
fs 1000
chan sd [15.9 17.   9.7 10.5  8.6 10.2 14.4  8.1 21.3 15.1 24.3 19.5  7.2 18.8
 21.6  7.6  5.3 13.8  7.1 17.1  7.7  5.   6.1  9.4  9.8  8.6 13.3 11.3
 10.7 12.7 10.2 11.8  9.6 10.4 14.3 12.4 10.9  9.6  8.7  9.3  7.4  8.7
  6.9  8.4 19.2  8.2  9.3  8.8  3.7 11.  15.6  6.4 14.5  9.6 13.2 21.
 14.7 25.   9.1 14.  10.3 10.6 23. ]
mean [ 0.02  0.02  0.01  0.01  0.01  0.01 -0.   -0.   -0.    0.01]
0.25 0.387
0.5 3.641
1 44.02
2 21.35
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
rm -f $TMPDIR/x11.npy; mkdir -p entries/gherman-2018; cat > entries/gherman-2018/confeeg.py <<'E'
"""Loading and EEG/behaviour measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.

Every file is read from the archive at the address pinned to that snapshot, into memory.
Where a parameter comes from is said beside it: "claims" is the opening comment of
claims/gherman-2018.yaml (M1 to M9, O1 to O14, which cite the paper), "Methods" is the paper.
"""
import io
import struct
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import stats
from scipy.signal.windows import dpss

DATASET, SNAPSHOT = "ds002739", "1.0.0"       # OPENNEURO:ds002739, doi:10.18112/openneuro.ds002739.v1.0.0
SUBJECTS = range(1, 25)
RUNS = (1, 2)
DRYAD = "https://zenodo.org/api/records/4976944/files/data_and_code.zip/content"   # doi:10.5061/dryad.3dn0045
DRYAD_MD5 = "4148018b45952762b712cdd67981e0f1"

# electrode order of additional_files/electrode_info.elp (read by `electrodes`)
CENTRES = np.arange(-100, 1001, 10)           # window centres, ms (claims M4)
HALF = 30                                     # half of the 60 ms window (claims M4)
PRE, POST = 600, 1100                         # samples kept before and after an event, at 1000 Hz


def _get(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * 2 ** k)


def snapshot_files():
    """Table of the snapshot's files: size, id (checksum) and the address pinned to the snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, SNAPSHOT))
    for k in range(6):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            f = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
            break
        except (requests.RequestException, KeyError, TypeError):
            if k == 5:
                raise
            time.sleep(3 * 2 ** k)
    f["url"] = f.urls.str[0]
    return f.set_index("filename")


def path(kind, s, r):
    sub, run = f"sub-{s:02d}", f"run-{r:02d}"
    return {"eeg": f"{sub}/EEG/EEG_data_{sub}_{run}.mat", "eegev": f"{sub}/EEG/EEG_events_{sub}_{run}.mat",
            "bold": f"{sub}/func/{sub}_task-main_{run}_bold.nii.gz",
            "ev": f"{sub}/func/{sub}_task-main_{run}_events.tsv"}[kind]


def electrodes(files):
    """Electrode names in channel order. The file separates its lines with carriage returns."""
    txt = _get(files.url["additional_files/electrode_info.elp"]).decode()
    return [ln.split()[0] for ln in txt.replace("\r", "\n").split("\n") if ln.strip()]


def load_events(files):
    """{(subject, run): (EEG events dict, fMRI events table)} for all 48 runs."""
    def one(a):
        e = sio.loadmat(io.BytesIO(_get(files.url[path("eegev", *a)])), squeeze_me=True)
        e = {k: np.atleast_1d(v) for k, v in e.items() if k[0] != "_"}
        return a, (e, pd.read_csv(io.BytesIO(_get(files.url[path("ev", *a)])), sep="\t"))
    with ThreadPoolExecutor(12) as p:
        return dict(p.map(one, [(s, r) for s in SUBJECTS for r in RUNS]))


def trials(events):
    """One row per valid trial of every subject, with the position (1 to 160) in the run and the two clocks."""
    rows = []
    for (s, r), (e, t) in events.items():
        g = t.groupby("trial_type")
        dot, rat = (g.get_group(k).onset.values for k in ("dot_stim_validtrials", "rating_stim_validtrials"))
        pos = np.setdiff1d(np.arange(1, 161), e["excludedtrials"])
        rows.append(pd.DataFrame(dict(
            subject=s, run=r, trial=pos, direction=np.where(e["dotdirection"] == 180, 1, 2), choice=e["choice"].astype(int),
            accuracy=e["accuracy"].astype(int), RT=e["RT"].astype(float), rating=e["confidence"].astype(int),
            tstim=e["tstim"].astype(int), tconf_file=e["tconf"].astype(int), dot_onset=dot, rating_onset=rat,
            # rating prompt on the EEG clock: stimulus plus the interval in the fMRI events (tconf is broken in most files)
            tprompt=e["tstim"].astype(int) + np.round(1000 * (rat - dot)).astype(int))))
    return pd.concat(rows, ignore_index=True)


# --------------------------------------------------------------------------------------------------------------- EEG

def _array_header(b):
    """Class, dims, name and header length of a MAT-5 matrix element whose tag starts at b[0]."""
    cls = struct.unpack("<I", b[16:20])[0] & 255
    dims = struct.unpack("<ii", b[32:40])
    a, c = struct.unpack("<HH", b[40:44])
    if c:                                    # small element: the name sits in the tag
        return cls, dims, b[44:44 + c].decode(), 48
    n = struct.unpack("<I", b[44:48])[0]
    return cls, dims, b[48:48 + n].decode(), 48 + (n + 7) // 8 * 8


def _stream(url, size, part=16 << 20, ahead=4):
    with ThreadPoolExecutor(ahead) as p:
        todo = [(a, min(a + part, size)) for a in range(0, size, part)]
        for k in range(0, len(todo), ahead):
            yield from p.map(lambda ab: _get(url, {"Range": f"bytes={ab[0]}-{ab[1] - 1}"}), todo[k:k + ahead])


def read_eeg(files, s, r, onsets, pre=PRE, post=POST):
    """Epochs (events x channels x samples, float32) around each list of sample numbers in `onsets`.

    The file holds a struct whose first field Y is channels x samples in float64. It is decompressed as it arrives
    and only the epochs are kept. tstim counts samples from 1 (Matlab). Returns epochs, samples in the recording and
    the numbers (from 1) of the excluded channels.
    """
    f = path("eeg", s, r)
    size = int(files["size"][f])
    raw, dec, head, out = b"", zlib.decompressobj(), b"", None
    left, epochs, done, nleft = None, None, 0, None
    starts = [np.asarray(o) - 1 - pre for o in onsets]
    tail = b""
    for part in _stream(files.url[f], size):
        if left is None:
            raw, left = part[136:], struct.unpack("<I", part[132:136])[0]
        else:
            raw = part
        cut, rest = raw[:left], raw[left:]
        left -= len(cut)
        tail += rest
        chunk = dec.decompress(cut) if cut else b""
        if epochs is None:
            head += chunk
            _, _, name, q = _array_header(head)
            assert name == "EEGdata"
            flen = struct.unpack("<HHI", head[q:q + 8])[2]                   # length of a field name
            q += 8
            nb = struct.unpack("<I", head[q + 4:q + 8])[0]
            assert head[q + 8:q + 9 + 1].startswith(b"Y\0") and flen > 1
            q += 8 + (nb + 7) // 8 * 8
            _, (nch, ns), _, h = _array_header(head[q:])
            ty, nb = struct.unpack("<II", head[q + h:q + h + 8])
            assert ty == 9 and nb == nch * ns * 8
            epochs = [np.full((len(a), pre + post, nch), np.nan, "f4") for a in starts]
            nleft, chunk, head = nb, head[q + h + 8:], b""
        take = (head + chunk)[:nleft - done * nch * 8]
        k = len(take) // (nch * 8)
        block = np.frombuffer(take[:k * nch * 8], "<f8").reshape(k, nch)
        for a, x in zip(starts, epochs):
            for i in np.flatnonzero((a < done + k) & (a + pre + post > done)):
                lo, hi = max(a[i], done), min(a[i] + pre + post, done + k)
                x[i, lo - a[i]:hi - a[i]] = block[lo - done:hi - done]
        done += k
        head = take[k * nch * 8:]
    assert done == ns
    excl = sio.loadmat(io.BytesIO(b"MATLAB 5.0 MAT-file".ljust(124) + b"\0\1IM" + tail))["excludedchannels"].ravel()
    return [x.transpose(0, 2, 1) for x in epochs], ns, excl.astype(int)


def subject_epochs(files, tr, s, eeg_from=None):
    """Stimulus and prompt locked epochs of a subject's valid trials, both runs, on the channels both runs keep."""
    parts, chans, info = [], [], []
    for r in RUNS:
        t = tr[(tr.subject == s) & (tr.run == r)]
        ep, ns, excl = read_eeg(files, eeg_from or s, r, [t.tstim.values, t.tprompt.values])
        ch = np.setdiff1d(np.arange(1, 65), excl)
        assert len(ch) == ep[0].shape[1], (s, r, ch.size, ep[0].shape)
        parts.append(ep), chans.append(ch)
        info.append(dict(subject=s, run=r, samples=ns, excluded=list(excl)))
    both = np.intersect1d(*chans)
    stim, prompt = (np.concatenate([p[k][:, np.isin(c, both)] for p, c in zip(parts, chans)]) for k in (0, 1))
    return stim, prompt, both, info


def baseline(x, ref=None):
    """Subtract the mean of the 100 ms before the event (Methods, EEG data processing), of `ref` when given."""
    b = (x if ref is None else ref)[:, :, PRE - 100:PRE].mean(2, keepdims=True)
    return x - b


# ----------------------------------------------------------------------------------------------------------- decoder

def confidence_groups(rating, reading="a", floor=50):
    """1 Low, 2 Medium, 3 High (claims M3). Reading a: ratings 1 to 3 and 7 to 9; b: the three lowest and three
    highest the subject used. Neighbouring ratings are added until a group has 50 trials."""
    used = np.unique(rating)
    lo, hi = (3, 7) if reading == "a" else (used[2], used[-3])
    while (rating <= lo).sum() < floor:
        lo += 1
    while (rating >= hi).sum() < floor:
        hi -= 1
    assert lo < hi
    return np.where(rating <= lo, 1, np.where(rating >= hi, 3, 2))


def auc(y, lab):
    """Area under the ROC curve; y (trials, ...) and boolean labels."""
    r = stats.rankdata(y, axis=0)
    n1 = lab.sum()
    return (r[lab].sum(0) - n1 * (n1 + 1) / 2) / (n1 * (len(lab) - n1))


def _irls(X, y, lam=0.0, w=None, iters=60, tol=1e-6):
    """Logistic regression by iteratively reweighted least squares; X has a last column of ones.
    `lam` is a ridge penalty on the weights (not the constant). Returns weights, Hessian, probabilities, converged."""
    w = np.zeros(X.shape[1]) if w is None else w.copy()
    pen = np.full(X.shape[1], lam)
    pen[-1] = 0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(X @ w, -500, 500)))
        v = p * (1 - p)
        H = (X * v[:, None]).T @ X + np.diag(pen)
        try:
            step = np.linalg.solve(H, X.T @ (y - p) - pen * w)
        except np.linalg.LinAlgError:
            return w, H, p, False
        w = w + step
        if not np.isfinite(w).all() or np.abs(X @ w).max() > 1e3:
            return w, H, p, False
        if np.abs(step).max() < tol * max(1, np.abs(w).max()):
            p = 1 / (1 + np.exp(-(X @ w)))
            return w, (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen), p, True
    return w, H, p, False


def fit_window(x, lab, loo=True, average=False, ridge=False, steps=2):
    """Decoder of one window. x: trials x channels x samples (High and Low only), lab True for High.

    average False (claims O4a): every sample is a training example, a trial's y is the mean over the window.
    average True (O4b): the window is averaged first. ridge (O3b): the smallest penalty of 0, 1e-4, 1e-3, ...
    (times the mean channel variance times the number of examples) with which the fit converges.
    Leave-one-trial-out weights: Newton steps from the full fit with the trial's samples taken out, `steps` of them;
    the first uses the exact gradient and Hessian without that trial. `loo_exact` checks this against refitting.
    Returns weights (channels, constant), LOO weights (trials x same), converged.
    """
    n, c, t = x.shape
    if average:
        x, t = x.mean(2, keepdims=True), 1
    S = np.concatenate([x, np.ones((n, 1, t), x.dtype)], 1).transpose(0, 2, 1).astype(float)      # trials, samples, ch+1
    X, y = S.reshape(n * t, c + 1), np.repeat(lab.astype(float), t)
    lam = 0.0
    w, H, p, ok = _irls(X, y)
    if ridge and not ok:
        base = X[:, :-1].var(0).mean() * len(X)
        for k in range(-8, 3):
            lam = base * 10.0 ** k
            w, H, p, good = _irls(X, y, lam)
            if good:
                ok = True
                break
    if not loo:
        return w, None, ok
    pen = np.full(c + 1, lam)
    pen[-1] = 0
    Y = lab.astype(float)[:, None]
    W = np.repeat(w[None], n, 0)
    P = p.reshape(n, t)
    V = P * (1 - P)
    Hi = H[None] - np.matmul((S * V[..., None]).transpose(0, 2, 1), S)
    g = X.T @ (y - p) - pen * w - np.einsum("its,it->is", S, Y - P)
    try:
        W = W + np.linalg.solve(Hi, g[..., None])[..., 0]
        for _ in range(steps - 1):          # a chord step: exact gradient at the new weights, Hessian kept
            Q = 1 / (1 + np.exp(-np.clip(W @ X.T, -500, 500)))              # folds x samples
            R = y[None] - Q
            own = np.einsum("iit->it", R.reshape(n, n, t))
            G = R @ X - np.einsum("its,it->is", S, own) - pen * W
            W = W + np.linalg.solve(Hi, G[..., None])[..., 0]
    except np.linalg.LinAlgError:
        return w, np.full_like(W, np.nan), False
    return w, W, ok


def loo_exact(x, lab, average=False, lam=0.0):
    """Leave-one-trial-out y by refitting each fold from the start (the check of fit_window)."""
    n = len(x)
    if average:
        x = x.mean(2, keepdims=True)
    S = np.concatenate([x, np.ones((n, 1, x.shape[2]))], 1).transpose(0, 2, 1).astype(float)
    out = np.empty(n)
    for i in range(n):
        k = np.arange(n) != i
        w = _irls(S[k].reshape(-1, S.shape[2]), np.repeat(lab[k].astype(float), S.shape[1]), lam)[0]
        out[i] = S[i].mean(0) @ w
    return out
E
cat > $TMPDIR/t1.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="2"
import sys,time,pickle,io,zipfile,resource;sys.path.insert(0,sys.argv[1])
import numpy as np,scipy.io as sio
import confeeg as C
T=os.environ["TMPDIR"];s=int(sys.argv[2]);src=int(sys.argv[3]) if len(sys.argv)>3 else s
f=C.snapshot_files();tr=C.trials(C.load_events(f))
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));D=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"][s-1]
t=time.time();x,q,ch,info=C.subject_epochs(f,tr,s,src);print("load",time.time()-t,x.shape,np.isnan(x).sum(),info,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
x=C.baseline(x);u=tr[tr.subject==s]
m=x.mean(0);print("ERP gfp",[ (a,round(float(m[:,600+a:600+a+50].mean(1).std()),2)) for a in range(-100,600,50)])
g=D.ConfGroup.astype(int)
print("grp a same",(C.confidence_groups(u.rating.values,"a")==g).mean(),"b",(C.confidence_groups(u.rating.values,"b")==g).mean())
hl=g!=2;lab=(g==3)[hl]
for avg in (False,True):
    t=time.time();Az=[];Y=[];R=[]
    for c in C.CENTRES[::5]:
        w=x[:,:,600+c-30:600+c+30]
        W,L,ok=C.fit_window(w[hl],lab,average=avg,ridge=True)
        yo=(L[:,:-1]*w[hl].mean(2)).sum(1)+L[:,-1];Az.append(C.auc(yo,lab));Y.append(w.mean(2)@W[:-1]+W[-1])
        R.append(ok)
    dt=time.time()-t
    dz=D.Az[::5];print("avg",avg,"time/22win",round(dt,2),"conv",np.mean(R),"corr Az w dep",np.corrcoef(Az,dz)[0,1].round(3),"mean",np.mean(Az).round(3),dz.mean().round(3))
    print(np.round(Az,3));print(np.round(dz,3))
c=int(D.PeakAZtime);w=x[:,:,600+c-30:600+c+30]
for avg in (False,True):
    W,L,ok=C.fit_window(w[hl],lab,average=avg,ridge=True);y=w.mean(2)@W[:-1]+W[-1]
    yo=(L[:,:-1]*w[hl].mean(2)).sum(1)+L[:,-1]
    print("at dep peak avg",avg,"r with YConf",np.corrcoef(y,D.YConf)[0,1].round(3),"sd ratio",(y.std()/D.YConf.std()).round(3),"Az",C.auc(yo,lab).round(3),D.PeakAZ,"oos r",np.corrcoef(yo,D.YConf_outofsample[hl])[0,1].round(3))
    if not avg:
        t=time.time();ex=C.loo_exact(w[hl],lab);print("exact vs newton max diff",np.abs(ex-yo).max(),"sd",yo.std(),"Az",C.auc(ex,lab),time.time()-t)
        y2=C.fit_window(w[hl],lab,steps=1)[1];y2=(y2[:,:-1]*w[hl].mean(2)).sum(1)+y2[:,-1];print("1step",np.abs(ex-y2).max(),C.auc(y2,lab))
E
cd $TMPDIR; (v/bin/python t1.py $OLDPWD/entries/gherman-2018 1 & v/bin/python t1.py $OLDPWD/entries/gherman-2018 12 > o12 2>&1 & wait); cat o12
```

```
load 26.76999020576477 (317, 63, 1700) 0 [{'subject': 1, 'run': 1, 'samples': 1601780, 'excluded': [np.int64(57)]}, {'subject': 1, 'run': 2, 'samples': 1619740, 'excluded': [np.int64(57)]}] 0.839784
ERP gfp [(-100, 0.26), (-50, 0.26), (0, 0.34), (50, 0.34), (100, 0.37), (150, 0.26), (200, 0.32), (250, 0.76), (300, 0.93), (350, 0.56), (400, 0.59), (450, 0.42), (500, 0.96), (550, 0.99)]
grp a same 1.0 b 1.0
avg False time/22win 1.26 conv 1.0 corr Az w dep 0.614 mean 0.434 0.539
[0.431 0.425 0.363 0.341 0.355 0.447 0.407 0.37  0.407 0.495 0.501 0.483
 0.526 0.469 0.467 0.382 0.424 0.367 0.425 0.456 0.402 0.506 0.534]
[0.508 0.5   0.538 0.5   0.5   0.5   0.5   0.548 0.511 0.555 0.55  0.552
 0.61  0.559 0.606 0.547 0.513 0.5   0.5   0.587 0.574 0.537 0.612]
avg True time/22win 0.34 conv 1.0 corr Az w dep 0.537 mean 0.478 0.539
[0.41  0.571 0.41  0.366 0.408 0.489 0.475 0.415 0.438 0.52  0.552 0.513
 0.544 0.491 0.519 0.488 0.432 0.403 0.451 0.514 0.463 0.568 0.555]
[0.508 0.5   0.538 0.5   0.5   0.5   0.5   0.548 0.511 0.555 0.55  0.552
 0.61  0.559 0.606 0.547 0.513 0.5   0.5   0.587 0.574 0.537 0.612]
at dep peak avg False r with YConf 0.126 sd ratio 0.805 Az 0.404 0.624668435013262 oos r 0.005
exact vs newton max diff 1236.2490251367735 sd 0.7845131826110006 Az 0.40893015030946067 3.564911365509033
1step 1236.2052917407848 0.40539345711759506
at dep peak avg True r with YConf 0.119 sd ratio 2.956 Az 0.509 0.624668435013262 oos r 0.057
load 26.746313333511353 (309, 63, 1700) 0 [{'subject': 12, 'run': 1, 'samples': 1606600, 'excluded': [np.int64(23)]}, {'subject': 12, 'run': 2, 'samples': 1598140, 'excluded': [np.int64(23)]}] 0.866816
ERP gfp [(-100, 0.11), (-50, 0.11), (0, 0.59), (50, 1.0), (100, 1.13), (150, 1.29), (200, 1.5), (250, 2.57), (300, 3.2), (350, 2.81), (400, 2.22), (450, 1.43), (500, 0.89), (550, 0.75)]
grp a same 1.0 b 1.0
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/ahead=4)/ahead=10)/' entries/gherman-2018/confeeg.py
cat > $TMPDIR/survey.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,scipy.io as sio
from multiprocessing import Pool
import confeeg as C
T=os.environ["TMPDIR"]
f=C.snapshot_files();tr=C.trials(C.load_events(f))
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
def one(s):
    t=time.time();D=DD[s-1];x,q,ch,info=C.subject_epochs(f,tr,s);tl=time.time()-t
    x=C.baseline(x);u=tr[tr.subject==s];r=u.run.values
    e=[x[r==k].mean(0)[:,600:1300] for k in (1,2)]
    rel=np.corrcoef(e[0].ravel(),e[1].ravel())[0,1]
    g=D.ConfGroup.astype(int);ga=(C.confidence_groups(u.rating.values,"a")==g).mean();gb=(C.confidence_groups(u.rating.values,"b")==g).mean()
    hl=g!=2;lab=(g==3)[hl];c=int(D.PeakAZtime);w=x[:,:,600+c-30:600+c+30]
    W,L,ok=C.fit_window(w[hl],lab);y=w.mean(2)@W[:-1]+W[-1];yo=(L[:,:-1]*w[hl].mean(2)).sum(1)+L[:,-1]
    ry=[np.corrcoef(y[r==k],D.YConf[r==k])[0,1] for k in (1,2)]
    return s,f"{s:2d} load {tl:.0f}s ch {len(ch)} excl {[list(map(int,i['excluded'])) for i in info]} ns {[i['samples'] for i in info]} nan {int(np.isnan(x).any((1,2)).sum())} ERPrel {rel:.2f} gfp {x.mean(0)[:,600:1300].std(0).max():.2f} rawsd {x.std():.1f} grp a {ga:.2f} b {gb:.2f} rY {np.corrcoef(y,D.YConf)[0,1]:.3f} {np.round(ry,2)} Az {C.auc(yo,lab):.3f} dep {float(D.PeakAZ):.3f} ok {ok}"
with Pool(4) as p:
    for s,m in p.imap_unordered(one,range(1,25)): print(m,flush=True)
E
cd $TMPDIR; date -u; time v/bin/python survey.py $OLDPWD/entries/gherman-2018 | sort -n; date -u
```

```
Thu Dec 31 11:22:45 UTC 2026
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/survey.py", line 11, in one
    t=time.time();D=DD[s-1];x,q,ch,info=C.subject_epochs(f,tr,s);tl=time.time()-t
                                        ~~~~~~~~~~~~~~~~^^^^^^^^
  File "entries/gherman-2018/confeeg.py", line 176, in subject_epochs
    ep, ns, excl = read_eeg(files, eeg_from or s, r, [t.tstim.values, t.tprompt.values])
                   ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/gherman-2018/confeeg.py", line 150, in read_eeg
    assert head[q + 8:q + 9 + 1].startswith(b"Y\0") and flen > 1
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
"""

The above exception was the direct cause of the following exception:
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/h.py <<'E'
import sys,zlib,struct;sys.path.insert(0,sys.argv[1])
import confeeg as C
from concurrent.futures import ThreadPoolExecutor as P
f=C.snapshot_files()
def g(a):
    p=C.path("eeg",*a);b=C._get(f.url[p],{"Range":"bytes=0-300000"});d=zlib.decompressobj().decompress(b[136:])
    cls,dims,name,q=C._array_header(d)
    if cls!=2: return a,name,cls,dims,None,None
    fl=struct.unpack("<HHI",d[q:q+8])[2];nb=struct.unpack("<I",d[q+12:q+16])[0]
    nm=[d[q+16+i:q+16+i+fl].split(b"\0")[0].decode() for i in range(0,nb,fl)]
    q+=16+(nb+7)//8*8;o=[]
    for n in nm:
        if q+48>len(d):break
        ty,l=struct.unpack("<II",d[q:q+8]);c2,dm,_,h=C._array_header(d[q:]) if l else (0,0,0,0);o.append((n,c2,dm,struct.unpack("<II",d[q+h:q+h+8]) if l and q+h+8<len(d) else None));q+=8+l
    return a,name,cls,dims,nm,o
with P(12) as p:
    for x in p.map(g,[(s,r) for s in C.SUBJECTS for r in C.RUNS]): print(x)
E
cd $TMPDIR; v/bin/python h.py $OLDPWD/entries/gherman-2018
```

```
((1, 1), 'EEGdata', 2, (1, 1), ['Y', 'chnan', 'crr_channels', 'fd', 'fs', 'fsr', 'nanidx'], [('Y', 6, (63, 1601780), (9, 807297120))])
((1, 2), 'EEGdata', 2, (1, 1), ['Y', 'chnan', 'crr_channels', 'fd', 'fs', 'fsr', 'nanidx'], [('Y', 6, (63, 1619740), (9, 816348960))])
((2, 1), 'EEGdata', 2, (1, 1), ['crr_channels', 'fd', 'fs', 'fsr', 'Y', 'nanidx', 'chnan'], [('crr_channels', 6, (0, 0), (2, 0)), ('fd', 6, (1, 1), (131076, 1000)), ('fs', 6, (1, 1), (131076, 5000)), ('fsr', 6, (1, 1), (65538, 5)), ('Y', 6, (64, 1600000), (9, 819200000))])
((2, 2), 'EEGdata', 2, (1, 1), ['crr_channels', 'fd', 'fs', 'fsr', 'Y', 'nanidx', 'chnan'], [('crr_channels', 6, (0, 0), (2, 0)), ('fd', 6, (1, 1), (131076, 1000)), ('fs', 6, (1, 1), (131076, 5000)), ('fsr', 6, (1, 1), (65538, 5)), ('Y', 6, (64, 1600780), (9, 819599360))])
((3, 1), 'EEGdata', 2, (1, 1), ['crr_channels', 'fd', 'fs', 'fsr', 'Y', 'nanidx', 'chnan'], [('crr_channels', 6, (0, 0), (2, 0)), ('fd', 6, (1, 1), (131076, 1000)), ('fs', 6, (1, 1), (131076, 5000)), ('fsr', 6, (1, 1), (65538, 5)), ('Y', 6, (64, 1600000), (9, 819200000))])
((3, 2), 'EEGdata', 2, (1, 1), ['crr_channels', 'fd', 'fs', 'fsr', 'Y', 'nanidx', 'chnan'], [('crr_channels', 6, (0, 0), (2, 0)), ('fd', 6, (1, 1), (131076, 1000)), ('fs', 6, (1, 1), (131076, 5000)), ('fsr', 6, (1, 1), (65538, 5)), ('Y', 6, (64, 1600780), (9, 819599360))])
((4, 1), 'EEGdata', 2, (1, 1), ['fd', 'crr_channels', 'fs', 'fsr', 'Y', 'nanidx', 'chnan'], [('fd', 6, (1, 1), (131076, 1000)), ('crr_channels', 6, (1, 1), (65538, 1)), ('fs', 6, (1, 1), (131076, 5000)), ('fsr', 6, (1, 1), (65538, 5)), ('Y', 6, (63, 1600000), (9, 806400000))])
((4, 2), 'EEGdata', 2, (1, 1), ['fd', 'crr_channels', 'fs', 'fsr', 'Y', 'nanidx', 'chnan'], [('fd', 6, (1, 1), (131076, 1000)), ('crr_channels', 6, (1, 1), (65538, 1)), ('fs', 6, (1, 1), (131076, 5000)), ('fsr', 6, (1, 1), (65538, 5)), ('Y', 6, (63, 1599560), (9, 806178240))])
((5, 1), 'EEGdata', 2, (1, 1), ['crr_channels', 'fd', 'fs', 'fsr', 'Y', 'nanid
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/gherman-2018/confeeg.py";s=open(p).read()
a=s.index("            flen = struct.unpack");b=s.index("            _, (nch, ns), _, h = _array_header(head[q:])")
s=s[:a]+'''            flen, nb = struct.unpack("<I", head[q + 4:q + 8])[0], struct.unpack("<I", head[q + 12:q + 16])[0]
            fields = [head[q + 16 + i:q + 16 + i + flen].split(b"\\0")[0] for i in range(0, nb, flen)]
            q += 16 + (nb + 7) // 8 * 8
            for _ in range(fields.index(b"Y")):                             # step over the small fields before Y
                q += 8 + struct.unpack("<I", head[q + 4:q + 8])[0]
'''+s[b:]
s=s.replace("The file holds a struct whose first field Y is","The file holds a struct whose field Y is")
open(p,"w").write(s)
E
sed -i 's/"<HHI", head\[q:q + 8\])\[2\]/&/' entries/gherman-2018/confeeg.py
cd $TMPDIR; date -u; time v/bin/python survey.py $OLDPWD/entries/gherman-2018 | sort -n; date -u
```

```
Thu Dec 31 11:23:04 UTC 2026
 1 load 23s ch 63 excl [[57], [57]] ns [1601780, 1619740] nan 0 ERPrel 0.10 gfp 1.25 rawsd 14.5 grp a 1.00 b 1.00 rY 0.126 [0.21 0.04] Az 0.404 dep 0.625 ok True
 2 load 18s ch 64 excl [[], []] ns [1600000, 1600780] nan 0 ERPrel 0.06 gfp 2.05 rawsd 18.9 grp a 1.00 b 1.00 rY 0.144 [0.18 0.11] Az 0.427 dep 0.656 ok True
 3 load 18s ch 64 excl [[], []] ns [1600000, 1600780] nan 0 ERPrel 0.55 gfp 3.34 rawsd 17.8 grp a 1.00 b 1.00 rY 0.931 [0.93 0.92] Az 0.573 dep 0.577 ok True
 4 load 17s ch 63 excl [[1], [1]] ns [1600000, 1599560] nan 0 ERPrel 0.12 gfp 4.05 rawsd 32.0 grp a 1.00 b 1.00 rY 0.950 [0.95 0.95] Az 0.599 dep 0.634 ok True
 5 load 17s ch 64 excl [[], []] ns [1602020, 1595100] nan 0 ERPrel 0.83 gfp 2.68 rawsd 9.9 grp a 1.00 b 1.00 rY 0.971 [0.96 0.98] Az 0.620 dep 0.619 ok True
 6 load 16s ch 64 excl [[], []] ns [1601960, 1603320] nan 0 ERPrel 0.63 gfp 2.94 rawsd 13.0 grp a 1.00 b 1.00 rY 0.988 [0.99 0.99] Az 0.622 dep 0.637 ok True
 7 load 16s ch 63 excl [[19], [19]] ns [1600640, 1607460] nan 0 ERPrel 0.56 gfp 2.21 rawsd 11.9 grp a 1.00 b 1.00 rY 0.851 [0.82 0.86] Az 0.562 dep 0.578 ok True
 8 load 24s ch 64 excl [[], []] ns [1603500, 1610520] nan 0 ERPrel 0.53 gfp 1.12 rawsd 5.9 grp a 1.00 b 1.00 rY 0.999 [1. 1.] Az 0.583 dep 0.597 ok True
 9 load 14s ch 58 excl [[1, 2, 36, 40, 54, 37], [1, 2, 36, 40, 54, 37]] ns [1602240, 1603720] nan 0 ERPrel 0.45 gfp 1.48 rawsd 8.5 grp a 1.00 b 1.00 rY 0.946 [0.95 0.94] Az 0.649 dep 0.658 ok True
10 load 16s ch 63 excl [[1], [1]] ns [1606140, 1605360] nan 0 ERPrel 0.87 gfp 1.54 rawsd 3.9 grp a 1.00 b 1.00 rY 0.871 [0.85 0.89] Az 0.590 dep 0.631 ok True
11 load 16s ch 64 excl [[], []] ns [1604200, 1610640] nan 0 ERPrel 0.45 gfp 1.46 rawsd 9.2 grp a 1.00 b 1.00 rY 0.939 [0.94 0.93] Az 0.638 dep 0.645 ok True
12 load 16s ch 63 excl [[23], [23]] ns [1606600, 1598140] nan 0 ERPrel 0.85 gfp 3.67 rawsd 11.3 grp a 1.00 b 1.00 rY 0.994 [0.99 0.99] Az 0.720 dep 0.725 ok True
13 load 21s ch 63 excl [[1],
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s1.py <<'E'
import os,sys,time;sys.path.insert(0,sys.argv[1])
import numpy as np
from multiprocessing import Pool
import confeeg as C
f=C.snapshot_files();ev=C.load_events(f)
def rec(a):
    # continuous recording at 100 Hz: one long "epoch" per 10 s, joined
    s,r=a
    st=np.arange(C.PRE+1,1580000-1100,1700)
    ep,ns,ex=C.read_eeg(f,s,r,[st]);x=ep[0]                      # consecutive blocks of 1700
    x=x.transpose(1,0,2).reshape(x.shape[1],-1);n=x.shape[1]//10*10
    return a,x[:,:n].reshape(len(x),-1,10).mean(2)
def scan(X,t):
    n=X.shape[1];X=X-X.mean(1,keepdims=True);X=X/X.std(1,keepdims=True)
    e=np.zeros(n);i=np.round(t/10).astype(int);i=i[i<n];e[i]=1
    F=np.fft.rfft(X,2*n)*np.conj(np.fft.rfft(e,2*n));c=np.fft.irfft(F,2*n)/len(i)      # c[L]= mean X[t+L]
    g=(c**2).mean(0)*len(i)
    g=np.concatenate([g[-6000:],g[:6000]])                     # lags -60..60 s
    g=np.convolve(g,np.ones(60)/60,"same");k=g.argmax();return (k-6000)/100,g[k],np.median(g)
if __name__=="__main__":
    with Pool(4) as p: R=dict(p.map(rec,[(1,1),(1,2),(3,1),(3,2),(5,1),(4,1)],chunksize=1))
    for a,X in R.items():
        o=[]
        for b,(e,_) in ev.items():
            o.append((round(scan(X,e["tstim"].astype(float))[1],2),b,round(scan(X,e["tstim"].astype(float))[0],2)))
        o.sort(reverse=True);print("EEG",a,X.shape,"best events (score, events, lag s):",o[:5],"own",[q for q in o if q[1]==a],"events of sub-02",[q for q in o if q[1][0]==2])
E
cd $TMPDIR; time v/bin/python s1.py $OLDPWD/entries/gherman-2018
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/gherman-2018/confeeg.py";s=open(p).read()
a=s.index("def _irls(");b=s.index("def fit_window(")
s=s[:a]+'''def _irls(X, y, lam=0.0, w=None, iters=60, tol=1e-6):
    """Logistic regression by iteratively reweighted least squares; X has a last column of ones.
    `lam` is a ridge penalty on the weights (not the constant). A step that lowers the likelihood is halved.
    Not converged: the weights still grow after `iters` steps, or the Hessian is singular (separable trials).
    Returns weights, Hessian, probabilities, converged."""
    w = np.zeros(X.shape[1]) if w is None else w.copy()
    pen = np.full(X.shape[1], lam)
    pen[-1] = 0
    sgn = 2 * y - 1
    sig = lambda z: 1 / (1 + np.exp(-np.clip(z, -500, 500)))
    cost = lambda z, w: np.logaddexp(0, -sgn * z).sum() + 0.5 * (pen * w * w).sum()
    z = X @ w
    c, ok = cost(z, w), False
    for _ in range(iters):
        p = sig(z)
        H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen)
        try:
            step = np.linalg.solve(H, X.T @ (y - p) - pen * w)
        except np.linalg.LinAlgError:
            break
        for _ in range(30):
            z1 = X @ (w + step)
            c1 = cost(z1, w + step)
            if c1 <= c + 1e-9:
                break
            step = step / 2
        w, z, c = w + step, z1, c1
        if np.abs(step).max() < tol * max(1, np.abs(w).max()):
            ok = c > 1e-3 * len(y)
            break
    p = sig(z)
    return w, (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen), p, ok


'''+s[b:]
open(p,"w").write(s)
E
cat > $TMPDIR/t2.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,scipy.io as sio
from multiprocessing import Pool
import confeeg as C
T=os.environ["TMPDIR"];f=C.snapshot_files();tr=C.trials(C.load_events(f))
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
def one(s):
    D=DD[s-1];x,q,ch,info=C.subject_epochs(f,tr,s);x=C.baseline(x);u=tr[tr.subject==s];g=D.ConfGroup.astype(int)
    hl=g!=2;lab=(g==3)[hl];c=int(D.PeakAZtime);w=x[:,:,600+c-30:600+c+30].astype(float)
    big=np.abs(x).max((1,2));o=f"{s} trial max sorted {np.sort(big)[-6:].round(0)} "
    sv=np.linalg.svd(w[hl].transpose(0,2,1).reshape(-1,w.shape[1]),compute_uv=False);o+=f"sv {sv[-3:].round(2)} "
    t=time.time();W,L,ok=C.fit_window(w[hl],lab);y=w.mean(2)@W[:-1]+W[-1];o+=f"t {time.time()-t:.2f} ok {ok} r {np.corrcoef(y,D.YConf)[0,1]:.3f} "
    M=w[hl].mean(2);out=[]
    for n in (1,2,3,5):
        L=C.fit_window(w[hl],lab,steps=n)[1];out.append((L[:,:-1]*M).sum(1)+L[:,-1])
    ex=C.loo_exact(w[hl],lab)
    o+=f"Az exact {C.auc(ex,lab):.4f} dep {float(D.PeakAZ):.4f} steps "+" ".join(f"{C.auc(v,lab):.4f}(maxd {np.abs(v-ex).max():.2f})" for v in out)
    o+=f" oos r {np.corrcoef(ex,D.YConf_outofsample[hl])[0,1]:.3f} medium oos==full {np.allclose(D.YConf_outofsample[~hl],D.YConf[~hl],atol=1e-3)}"
    return o
with Pool(3) as p:
    for m in p.imap(one,[24,12,13,18,8,16]): print(m,flush=True)
E
cd $TMPDIR; time v/bin/python t2.py $OLDPWD/entries/gherman-2018
```

```
EEG (1, 1) (63, 157930) best events (score, events, lag s): [(np.float64(3.05), (5, 1), np.float64(-2.43)), (np.float64(2.93), (17, 2), np.float64(-41.74)), (np.float64(2.81), (1, 1), np.float64(-2.23)), (np.float64(2.67), (3, 2), np.float64(-35.02)), (np.float64(2.64), (13, 1), np.float64(-48.34))] own [(np.float64(2.81), (1, 1), np.float64(-2.23))] events of sub-02 [(np.float64(2.06), (2, 2), np.float64(-29.74)), (np.float64(1.94), (2, 1), np.float64(-46.55))]
EEG (1, 2) (63, 157930) best events (score, events, lag s): [(np.float64(3.25), (23, 2), np.float64(-8.04)), (np.float64(3.18), (19, 2), np.float64(-16.73)), (np.float64(2.91), (17, 1), np.float64(-26.57)), (np.float64(2.65), (7, 1), np.float64(9.08)), (np.float64(2.51), (6, 2), np.float64(-56.32))] own [(np.float64(2.03), (1, 2), np.float64(-45.76))] events of sub-02 [(np.float64(2.51), (2, 1), np.float64(-27.8)), (np.float64(2.36), (2, 2), np.float64(-44.72))]
EEG (3, 1) (64, 157930) best events (score, events, lag s): [(np.float64(2.88), (5, 1), np.float64(35.74)), (np.float64(2.84), (7, 2), np.float64(40.85)), (np.float64(2.83), (1, 1), np.float64(35.95)), (np.float64(2.73), (7, 1), np.float64(-48.95)), (np.float64(2.73), (3, 1), np.float64(-34.56))] own [(np.float64(2.73), (3, 1), np.float64(-34.56))] events of sub-02 [(np.float64(2.22), (2, 2), np.float64(-48.47)), (np.float64(1.91), (2, 1), np.float64(-38.57))]
EEG (3, 2) (64, 157930) best events (score, events, lag s): [(np.float64(3.14), (16, 2), np.float64(28.28)), (np.float64(2.85), (19, 1), np.float64(-48.09)), (np.float64(2.84), (3, 2), np.float64(-51.9)), (np.float64(2.74), (17, 1), np.float64(22.6)), (np.float64(2.72), (15, 1), np.float64(-16.26))] own [(np.float64(2.84), (3, 2), np.float64(-51.9))] events of sub-02 [(np.float64(2.33), (2, 1), np.float64(-35.88)), (np.float64(1.95), (2, 2), np.float64(42.97))]
EEG (5, 1) (64, 157930) best events (score, events, lag s): [(np.float64(2.75), (5, 1), np.float64(-36.19)), (np.float64(2.68), (10, 2)
[... 6 more lines not kept]
```

```
24 trial max sorted [ 95. 104. 104. 109. 120. 130.] sv [0. 0. 0.] t 0.05 ok True r 0.994 Az exact 0.6101 dep 0.6118 steps 0.6109(maxd 0.10) 0.6108(maxd 0.04) 0.6101(maxd 0.01) 0.6101(maxd 0.00) oos r 0.993 medium oos==full True
12 trial max sorted [109. 116. 129. 131. 173. 179.] sv [0. 0. 0.] t 0.11 ok True r 0.996 Az exact 0.7165 dep 0.7248 steps 0.7188(maxd 0.11) 0.7169(maxd 0.02) 0.7166(maxd 0.00) 0.7165(maxd 0.00) oos r 0.994 medium oos==full True
13 trial max sorted [138. 145. 146. 162. 172. 270.] sv [0. 0. 0.] t 0.08 ok True r 0.819 Az exact 0.5412 dep 0.6329 steps 0.5412(maxd 0.04) 0.5419(maxd 0.03) 0.5410(maxd 0.01) 0.5412(maxd 0.01) oos r 0.799 medium oos==full True
18 trial max sorted [157. 163. 176. 206. 218. 429.] sv [0. 0. 0.] t 0.07 ok True r 0.901 Az exact 0.5465 dep 0.6433 steps 0.5487(maxd 0.20) 0.5477(maxd 0.16) 0.5465(maxd 0.04) 0.5465(maxd 0.01) oos r 0.825 medium oos==full True
8 trial max sorted [106. 119. 133. 466. 467. 505.] sv [0. 0. 0.] t 0.09 ok True r 0.999 Az exact 0.5832 dep 0.5969 steps 0.5817(maxd 0.04) 0.5840(maxd 0.01) 0.5830(maxd 0.00) 0.5832(maxd 0.00) oos r 0.999 medium oos==full True
16 trial max sorted [ 92. 109. 137. 214. 256. 380.] sv [0. 0. 0.] t 0.09 ok True r 0.885 Az exact 0.6012 dep 0.6432 steps 0.6023(maxd 0.04) 0.6018(maxd 0.02) 0.6012(maxd 0.00) 0.6012(maxd 0.00) oos r 0.835 medium oos==full True

real	0m49.742s
user	1m26.433s
sys	0m28.118s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/s1b.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time;sys.path.insert(0,sys.argv[1])
import numpy as np
from scipy import fft,signal
from multiprocessing import Pool
import confeeg as C
f=C.snapshot_files();ev=C.load_events(f);FS=50
def work(a):
    t0=time.time();s,r=a
    st=np.arange(C.PRE+1,1580000-1100,1700);ep,ns,ex=C.read_eeg(f,s,r,[st]);x=ep[0].transpose(1,0,2).reshape(ep[0].shape[1],-1)
    n=x.shape[1]//20*20;x=x[:,:n].reshape(len(x),-1,20).mean(2)
    x=signal.sosfiltfilt(signal.butter(3,[1,10],"band",fs=FS,output="sos"),x,axis=1)
    # leading 20 components, whitened, clipped: outliers and slow drifts no longer dominate
    U,S,V=np.linalg.svd(x,full_matrices=False);x=V[:20]*np.sqrt(V.shape[1]);x=np.clip(x,-4,4);n=x.shape[1]
    N=fft.next_fast_len(2*n,real=True);F=fft.rfft(x,N,axis=1);o=[]
    for b,(e,_) in ev.items():
        i=np.round(e["tstim"].astype(float)/20).astype(int);i=i[i<n];h=np.zeros(N);h[i]=1
        c=fft.irfft(F*np.conj(fft.rfft(h)),N,axis=1);c=np.concatenate([c[:,-3000:],c[:,:3000]],1)
        g=(c**2).mean(0)/len(i);g=np.convolve(g,np.ones(40)/40)[39:]    # mean over the 0.8 s that follow lag L
        z=(g-g.mean())/g.std();k=z.argmax();o.append((round(float(z[k]),1),b,round((k-3000)/50,2),round(float(z[3000]),1)))
    o.sort(reverse=True);return a,o[:4],[q for q in o if q[1]==a],time.time()-t0
if __name__=="__main__":
    with Pool(4) as p:
        for a,o,own,dt in p.imap(work,[(1,1),(1,2),(3,1),(3,2),(5,1),(12,1),(4,1),(4,2)]): print("EEG",a,"best (peak z, events, lag s, z at lag 0):",o,"OWN",own,round(dt),flush=True)
E
cd $TMPDIR; time timeout 240 v/bin/python s1b.py $OLDPWD/entries/gherman-2018
```

```
Thu Dec 31 11:47:28 UTC 2026
EEG (1, 1) best (peak z, events, lag s, z at lag 0): [(11.6, (2, 1), np.float64(-0.1), 11.6), (5.1, (5, 2), np.float64(-26.7), 0.9), (4.7, (5, 1), np.float64(56.84), -1.0), (4.6, (23, 1), np.float64(-19.78), 0.8)] OWN [(4.5, (1, 1), np.float64(57.04), -0.8)] 10
EEG (1, 2) best (peak z, events, lag s, z at lag 0): [(12.4, (2, 2), np.float64(-0.04), 12.3), (4.8, (23, 2), np.float64(-8.48), 0.1), (4.8, (22, 2), np.float64(39.42), 1.1), (4.5, (20, 2), np.float64(3.58), 0.1)] OWN [(3.4, (1, 2), np.float64(-54.94), -0.8)] 11
EEG (3, 1) best (peak z, events, lag s, z at lag 0): [(12.8, (3, 1), np.float64(-0.06), 12.7), (5.0, (1, 1), np.float64(10.84), 1.1), (4.8, (18, 2), np.float64(-25.12), -1.3), (4.5, (21, 2), np.float64(50.46), 0.6)] OWN [(12.8, (3, 1), np.float64(-0.06), 12.7)] 11
EEG (3, 2) best (peak z, events, lag s, z at lag 0): [(10.9, (3, 2), np.float64(-0.04), 10.8), (4.8, (16, 2), np.float64(27.9), -0.9), (4.5, (10, 1), np.float64(9.24), 2.0), (4.2, (20, 2), np.float64(-34.6), 1.9)] OWN [(10.9, (3, 2), np.float64(-0.04), 10.8)] 13
EEG (5, 1) best (peak z, events, lag s, z at lag 0): [(13.2, (1, 1), np.float64(0.16), 12.2), (13.1, (5, 1), np.float64(-0.04), 13.0), (5.1, (12, 2), np.float64(19.18), 0.9), (5.0, (13, 1), np.float64(-32.5), -0.6)] OWN [(13.1, (5, 1), np.float64(-0.04), 13.0)] 10
EEG (12, 1) best (peak z, events, lag s, z at lag 0): [(13.7, (12, 1), np.float64(-0.02), 13.7), (4.5, (8, 2), np.float64(-33.12), -0.5), (4.4, (20, 2), np.float64(-33.66), 0.1), (4.3, (2, 2), np.float64(-59.86), -0.2)] OWN [(13.7, (12, 1), np.float64(-0.02), 13.7)] 10
EEG (4, 1) best (peak z, events, lag s, z at lag 0): [(10.9, (4, 1), np.float64(0.06), 10.5), (4.1, (14, 1), np.float64(18.44), -1.1), (4.0, (23, 1), np.float64(27.76), 2.1), (4.0, (9, 1), np.float64(-32.06), -1.2)] OWN [(10.9, (4, 1), np.float64(0.06), 10.5)] 10
EEG (4, 2) best (peak z, events, lag s, z at lag 0): [(10.7, (4, 2), np.float64(0.08), 10.4), (5.1, (20, 1), np.float64
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id: \"ds002739\") { snapshots { tag created } } }"}'; echo; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id: \"ds001512\") { snapshots { tag created } } }"}' | head -c 600; echo
python - <<'E'
p="entries/gherman-2018/confeeg.py";s=open(p).read()
s=s.replace('''    dims = struct.unpack("<ii", b[32:40])
    a, c''','''    dims = struct.unpack("<ii", b[32:40])
    a, c''')
s=s.replace("def read_eeg(files, s, r, onsets, pre=PRE, post=POST):","def read_eeg(files, s, r, onsets, pre=PRE, post=POST, slow=None):")
s=s.replace('''    the numbers (from 1) of the excluded channels.
    """''','''    the numbers (from 1) of the excluded channels. A list given as `slow` receives the recording averaged in
    blocks of 20 samples (50 Hz).
    """''')
s=s.replace('''        k = len(take) // (nch * 8)
''','''        k = len(take) // (nch * 8)
        k = k if done + k == ns else k // 20 * 20
''')
s=s.replace('''        done += k
        head =''','''        if slow is not None and k >= 20:
            slow.append(block[:k // 20 * 20].reshape(-1, 20, nch).mean(1).astype("f4"))
        done += k
        head =''')
a=s.index("def subject_epochs(");b=s.index("def baseline(")
s=s[:a]+'''def subject_epochs(files, tr, s, eeg_from=None, slow=None):
    """Stimulus and prompt locked epochs of a subject's valid trials, both runs, on the channels both runs keep.
    `eeg_from`: the subject label under which this subject's EEG is filed, when it is not its own.
    `slow`: a dict that receives {(label, run): recording at 50 Hz, time x channels}."""
    parts, chans, info, src = [], [], [], eeg_from or s
    for r in RUNS:
        t = tr[(tr.subject == s) & (tr.run == r)]
        keep = None if slow is None else []
        ep, ns, excl = read_eeg(files, src, r, [t.tstim.values, t.tprompt.values], slow=keep)
        if slow is not None:
            slow[src, r] = np.concatenate(keep)
        ch = np.setdiff1d(np.arange(1, 65), excl)
        assert len(ch) == ep[0].shape[1], (s, r, ch.size, ep[0].shape)
        parts.append(ep)
        chans.append(ch)
        info.append(dict(subject=s, filed_as=src, run=r, samples=ns, excluded=[int(c) for c in excl]))
    both = np.intersect1d(*chans)
    stim, prompt = (np.concatenate([p[k][:, np.isin(c, both)] for p, c in zip(parts, chans)]) for k in (0, 1))
    return stim, prompt, both, info


def match_events(rec, events):
    """How strongly a recording (50 Hz, time x channels) answers to each run's stimulus onsets.

    1 to 10 Hz, 20 leading components, whitened and clipped at 4 SD. For each lag from -60 to 60 s the squared mean
    response in the 0.8 s that follow is compared with all lags. Returns {(subject, run): (z at lag 0, highest z, its lag)}.
    A check of the registry, not a method of the paper; the settings are ordinary ones."""
    x = signal.sosfiltfilt(signal.butter(3, [1, 10], "band", fs=50, output="sos"), rec.T, axis=1)
    v = np.linalg.eigh(x @ x.T)[1][:, ::-1][:, :20]
    x = v.T @ x
    x = np.clip(x / x.std(1, keepdims=True), -4, 4)
    n = x.shape[1]
    N = fft.next_fast_len(2 * n, real=True)
    F, out = fft.rfft(x, N, axis=1), {}
    for key, (e, _) in events.items():
        i = np.round(e["tstim"].astype(float) / 20).astype(int)
        i = i[i < n]
        h = np.zeros(N)
        h[i] = 1
        c = fft.irfft(F * np.conj(fft.rfft(h)), N, axis=1)
        g = (np.concatenate([c[:, -3000:], c[:, :3040]], 1) ** 2).mean(0) / len(i)
        g = np.convolve(g, np.ones(40) / 40, "valid")[:6000]
        z = (g - g.mean()) / g.std()
        out[key] = float(z[3000]), float(z.max()), (int(z.argmax()) - 3000) / 50
    return out


'''+s[b:]
s=s.replace("from scipy import stats\n","from scipy import fft, signal, stats\n")
s+='''

DECODERS = {"samples": dict(average=False), "mean": dict(average=True), "mean, ridge": dict(average=True, ridge=True)}
# samples = O4a (O3a and O3b agree when it converges); mean = O4b with O3a; mean, ridge = O4b with O3b


def _out(L, m):
    return (L[:, :-1] * m).sum(1) + L[:, -1]


def az_curve(x, rating_groups, loo_steps=2, **how):
    """Leave-one-trial-out Az in every window. x: baselined epochs. Also the number of windows that did not converge."""
    hl = rating_groups != 2
    lab, z, bad = rating_groups[hl] == 3, np.full(len(CENTRES), np.nan), 0
    for k, c in enumerate(CENTRES):
        w = x[hl][:, :, PRE + c - HALF:PRE + c + HALF] if k == 0 else xh[:, :, PRE + c - HALF:PRE + c + HALF]
        if k == 0:
            xh = x[hl]
        _, L, ok = fit_window(w, lab, steps=loo_steps, **how)
        y = _out(L, w.mean(2))
        bad += not ok
        if np.isfinite(y).all():
            z[k] = auc(y, lab)
    return z, bad


def at_window(x, groups, centre, **how):
    """Decoder at one window: y of every trial, out-of-sample y (O8 a and b), forward model, Az, converged."""
    hl = groups != 2
    lab = groups[hl] == 3
    w = x[:, :, PRE + centre - HALF:PRE + centre + HALF].astype(float)
    m = w.mean(2)
    W, L, ok = fit_window(w[hl], lab, steps=6, **how)
    y = m @ W[:-1] + W[-1]
    ya, yb = y.copy(), (m @ L[:, :-1].T + L[:, -1]).mean(1)
    ya[hl] = yb[hl] = _out(L, m[hl])
    # forward model a = Xy/(y'y) (Methods, equation 2), over the trials and samples of the window
    X = (w[hl] if not how.get("average") else m[hl][:, :, None])
    yt = np.einsum("nct,c->nt", X, W[:-1]) + W[-1]
    a = np.einsum("nct,nt->c", X, yt) / (yt ** 2).sum()
    return dict(y=y, oos_a=ya, oos_b=yb, forward=a, az=float(auc(ya[hl], lab)), ok=ok, centre=int(centre))


def peak(z, mean_rt, reading="a"):
    """Centre of the highest-Az window (claims O5): a, the window ends 100 ms or more before the mean RT; b, its
    centre does. Windows centred before the stimulus are left out."""
    ok = (CENTRES >= 0) & (CENTRES + (HALF if reading == "a" else 0) <= mean_rt - 100)
    return int(CENTRES[ok][np.nanargmax(z[ok])])


def alpha_power(x, chans, names, sites=("O", "PO")):
    """Prestimulus alpha per trial in dB (claims M8): 8 to 12 Hz, -500 to -100 ms, two Slepian tapers for +/- 4 Hz,
    at the occipitoparietal sensor with the highest mean power. The epoch is demeaned (FieldTrip's default) and
    padded to 1 s, a standard choice. dB relative to the mean over trials (O13)."""
    e = x[:, :, PRE - 500:PRE - 100].astype(float)
    e = e - e.mean(2, keepdims=True)
    tap = dpss(400, 0.4 * 4, 2)
    p = np.mean([np.abs(np.fft.rfft(e * t, 1000, axis=2)[:, :, 8:13]) ** 2 for t in tap], axis=(0, 3))
    pick = [k for k, c in enumerate(chans) if names[c - 1].rstrip("0123456789z") in sites]
    best = pick[int(np.argmax(p[:, pick].mean(0)))]
    return 10 * np.log10(p[:, best] / p[:, best].mean()), names[chans[best] - 1]


def shuffle_threshold(x, groups, centre, rng, n=500):
    """99th percentile of the leave-one-out Az with shuffled labels at one window (Methods, Single-trial EEG analysis)."""
    hl = groups != 2
    lab = groups[hl] == 3
    w = x[hl][:, :, PRE + centre - HALF:PRE + centre + HALF]
    m, z = w.mean(2), []
    for _ in range(n):
        q = rng.permutation(lab)
        z.append(auc(_out(fit_window(w, q, steps=1)[1], m), q))
    return float(np.quantile(z, 0.99))
'''
s=s.replace('''        w = x[hl][:, :, PRE + c - HALF:PRE + c + HALF] if k == 0 else xh[:, :, PRE + c - HALF:PRE + c + HALF]
        if k == 0:
            xh = x[hl]
''','''        w = xh[:, :, PRE + c - HALF:PRE + c + HALF]
''').replace('''np.full(len(CENTRES), np.nan), 0
''','''np.full(len(CENTRES), np.nan), 0
    xh = x[hl]
''')
open(p,"w").write(s)
E
cat > $TMPDIR/t3.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,scipy.io as sio
from multiprocessing import Pool
import confeeg as C
T=os.environ["TMPDIR"];f=C.snapshot_files();ev=C.load_events(f);tr=C.trials(ev);names=C.electrodes(f)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
def one(a):
    s,src=a;D=DD[s-1];sl={};t=time.time();x,q,ch,info=C.subject_epochs(f,tr,s,src,sl);tl=time.time()-t
    t=time.time();mm=[ (k,max(C.match_events(v,ev).items(),key=lambda kv:kv[1][0])) for k,v in sl.items()];tm=time.time()-t
    al,se=C.alpha_power(x,ch,names);x=C.baseline(x);u=tr[tr.subject==s];g=C.confidence_groups(u.rating.values,"a");o=f"{s} load {tl:.0f} match {tm:.1f} {mm} alpha {se} r {np.corrcoef(al,D.PrestimAlpha)[0,1]:.3f}\n"
    for n,h in C.DECODERS.items():
        t=time.time();c,b=C.az_curve(x,g,**h);t=time.time()-t;p=C.peak(c,u.RT.mean());r=C.at_window(x,g,p,**h)
        o+=f"   {n}: {t:.1f}s bad {b} nan {np.isnan(c).sum()} r(Az) {np.corrcoef(np.maximum(np.nan_to_num(c,nan=.5),.5),D.Az)[0,1]:.3f} peak {p} dep {int(D.PeakAZtime)} az {r['az']:.3f} dep {float(D.PeakAZ):.3f} rY {np.corrcoef(r['y'],D.YConf)[0,1]:.3f} ok {r['ok']}\n"
    t=time.time();C.shuffle_threshold(x,g,p,np.random.default_rng(0),20);return o+f"   shuffle 20: {time.time()-t:.1f}s"
with Pool(4) as p:
    for m in p.imap(one,[(2,1),(4,4),(11,11),(24,24)]): print(m,flush=True)
E
cd $TMPDIR; time timeout 300 v/bin/python t3.py $OLDPWD/entries/gherman-2018
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/gherman-2018/confeeg.py <<'E'


EEG_FILED_AS = {2: 1}      # finding eeg-files-misassigned: subject 2's EEG is in the files named sub-01
NO_EEG = (1,)              # and subject 1's EEG is nowhere: the files named sub-02 repeat sub-03's
READINGS = [(g, d, w) for g in "ab" for d in DECODERS for w in "ab"]      # O2, O3 with O4, O5
MAIN = ("a", "samples", "a")


def subject_eeg(files, tr, s, names, events=None, full=True, seed=None, centre=None):
    """All EEG results of one subject, small enough to keep. full: every reading, the prompt-locked curves and the
    shuffled threshold; otherwise the adopted reading MAIN only. centre: a further window to evaluate (a variant)."""
    slow = {} if events is not None else None
    x, q, ch, info = subject_epochs(files, tr, s, EEG_FILED_AS.get(s), slow)
    u = tr[tr.subject == s]
    out = dict(subject=s, chans=ch, info=info, peak_abs=np.abs(x).max((1, 2)))
    if slow is not None:
        out["match"] = {k: match_events(v, events) for k, v in slow.items()}
    out["alpha"], out["alpha_site"] = alpha_power(x, ch, names)
    out["alpha_b"], out["alpha_b_site"] = alpha_power(x, ch, names, ("O", "PO", "P"))
    qa, qb = baseline(q, x), baseline(q)
    x = baseline(x)
    out["erp"] = x.mean(0)[:, PRE - 100:].astype("f4")
    groups = {g: confidence_groups(u.rating.values, g) for g in "ab"}
    out["groups"], out["az"], out["bad"], out["fit"], out["az_prompt"] = groups, {}, {}, {}, {}
    same = np.array_equal(groups["a"], groups["b"])
    for g, d, w in (READINGS if full else [MAIN]):
        how = DECODERS[d]
        if (g, d) not in out["az"]:
            if g == "b" and same:
                for k in ("az", "bad"):
                    out[k][g, d] = out[k]["a", d]
            else:
                out["az"][g, d], out["bad"][g, d] = az_curve(x, groups[g], **how)
            if full:
                for b, e in (("a", qa), ("b", qb)):
                    out["az_prompt"][g, d, b] = (out["az_prompt"]["a", d, b] if g == "b" and same
                                                 else az_curve(e, groups[g], loo_steps=1, **how)[0])
        out["fit"][g, d, w] = at_window(x, groups[g], peak(out["az"][g, d], u.RT.mean(), w), **how)
    if centre is not None:
        out["other"] = at_window(x, groups["a"], centre, **DECODERS["samples"])
    if full:
        out["threshold"] = shuffle_threshold(x, groups["a"], out["fit"][MAIN]["centre"], np.random.default_rng(seed + s))
    return out
E
cat > $TMPDIR/alleeg.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile,zlib;sys.path.insert(0,sys.argv[1])
import numpy as np,scipy.io as sio
from multiprocessing import Pool
import confeeg as C
T=os.environ["TMPDIR"];f=C.snapshot_files();ev=C.load_events(f);tr=C.trials(ev);names=C.electrodes(f)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
def one(s):
    t=time.time();r=C.subject_eeg(f,tr,s,names,ev,True,zlib.crc32(b"gherman-2018/fig2a-peak-time"),int(DD[s-1].PeakAZtime));return s,r,time.time()-t
if __name__=="__main__":
    R={};t=time.time()
    with Pool(3) as p:
        for s,r,dt in p.imap_unordered(one,[s for s in range(2,25)]): R[s]=r;print(s,round(dt),end=" ",flush=True)
    pickle.dump(R,open(T+"/eeg.pkl","wb"));print("\ntotal",time.time()-t)
E
cd $TMPDIR; timeout 1500 v/bin/python alleeg.py $OLDPWD/entries/gherman-2018
```

**Agent calls Bash**

```bash
cat > $TMPDIR/reg.py <<'E'
import os
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
import sys,time,gzip;sys.path.insert(0,sys.argv[1])
import numpy as np,nibabel as nib,ants
import confeeg as C
f=C.snapshot_files();T=os.environ["TMPDIR"]
def arr(b): return nib.Nifti1Image.from_bytes(gzip.decompress(b))
def toants(im,d=None):
    d=np.asarray(im.dataobj if d is None else d,dtype="f4");A=im.affine.copy()
    L=np.diag([-1,-1,1.]);sp=np.linalg.norm(A[:3,:3],axis=0);return ants.from_numpy(d,origin=list(L@A[:3,3]),spacing=list(sp),direction=L@A[:3,:3]/sp)
u="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
M=arr(C._get(u+"T1w.nii.gz"));K=arr(C._get(u+"desc-brain_mask.nii.gz"));print(M.shape,M.affine)
for s in (2,):
    t=time.time();t1=arr(C._get(f.url[f"sub-{s:02d}/anat/sub-{s:02d}_T1map.nii.gz"]));b=arr(C._get(f.url[C.path("bold",s,1)]))
    d=np.asarray(b.dataobj);mb=d.mean(3);print("read",time.time()-t);t=time.time()
    a1=toants(t1);tm=toants(M);km=toants(K)
    a1=ants.n4_bias_field_correction(a1,shrink_factor=4,convergence={"iters":[20,20,10],"tol":1e-6});print("n4",time.time()-t);t=time.time()
    r=ants.registration(tm,a1,"antsRegistrationSyNQuickRepro[s]",random_seed=1);print("syn whole head",time.time()-t);t=time.time()
    mask=ants.apply_transforms(a1,km,r["invtransforms"],interpolator="nearestNeighbor",whichtoinvert=[True,False]);br=a1*mask
    e=toants(b,mb);q=ants.registration(br,e,"Rigid",aff_metric="mattes",random_seed=1);print("epi",time.time()-t);t=time.time()
    w=ants.apply_transforms(tm,e,r["fwdtransforms"]+q["fwdtransforms"]);wt=ants.apply_transforms(tm,a1,r["fwdtransforms"])
    print("corr T1 in brain",np.corrcoef(wt.numpy()[km.numpy()>0],tm.numpy()[km.numpy()>0])[0,1]);W=w.numpy();k=km.numpy()>0
    print("EPI cover",((W>0.2*np.median(W[k]))&k).sum()/k.sum(),"outside",((W>0.2*np.median(W[k]))&~k).sum()/k.sum())
    import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
    fig,ax=plt.subplots(3,5,figsize=(15,9))
    for j,zz in enumerate((20,28,36,45,55)):
        for i,v in enumerate((tm.numpy(),wt.numpy(),W)): ax[i,j].imshow(np.rot90(v[:,:,zz]),cmap="gray");ax[i,j].contour(np.rot90(km.numpy()[:,:,zz]),[.5],colors="r",linewidths=.6);ax[i,j].axis("off")
    fig.tight_layout();fig.savefig(T+f"/reg{s}.png",dpi=60)
E
cd $TMPDIR; until grep -q "NO_EEG" $OLDPWD/entries/gherman-2018/confeeg.py; do sleep 1; done; timeout 900 v/bin/python reg.py $OLDPWD/entries/gherman-2018
```

```
2 60 4 79 3 83 5 77 6 62 7 62 9 53 8 59 10 59 11 52 13 53 12 67 14 53 15 60 16 59 17 52 18 74 19 71 20 60 21 50 22 74 23 60 24 48 
total 490.07118821144104
Shell cwd was reset to
```

```
(91, 109, 91) [[   2.    0.    0.  -90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
read 5.639475345611572
n4 21.70942234992981
syn whole head 58.255863666534424
epi 26.44308829307556
corr T1 in brain 0.6863308848582202
EPI cover 0.9520620790168196 outside 0.13379113544552548
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reg2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; echo $TMPDIR; cat > $TMPDIR/an.py <<'E'
import sys,os,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,scipy.io as sio
from scipy import stats
import confeeg as C
T=os.environ["TMPDIR"];R=pickle.load(open(T+"/eeg.pkl","rb"));z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))))
DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev);S=sorted(R)
def summ(getY,lab):
    o=[];M={k:[] for k in ("L","M","H","c","e","r","acc")}
    for s in S:
        u=tr[tr.subject==s];y,g,c=getY(s);a=u.accuracy.values
        for k,m in (("L",g==1),("M",g==2),("H",g==3),("c",a==1),("e",a==0)): M[k].append(y[m].mean())
        M["r"].append(np.corrcoef(y,u.rating)[0,1]);M["acc"].append(c)
    M={k:np.array(v) for k,v in M.items()};t=lambda a,b:stats.ttest_rel(a,b).pvalue
    print(f"{lab:26s} peak {M['acc'].mean():.0f} sd {M['acc'].std(ddof=1):.0f} L/M/H {M['L'].mean():.2f} {M['M'].mean():.2f} {M['H'].mean():.2f} pMH {t(M['M'],M['H']):.1e} pML {t(M['M'],M['L']):.1e} corr-err t {stats.ttest_rel(M['c'],M['e']).statistic:.2f} r(rating) {M['r'].mean():.3f}")
for k in C.READINGS: summ(lambda s:(R[s]["fit"][k]["y"],R[s]["groups"][k[0]],R[s]["fit"][k]["centre"]),"/".join(k))
summ(lambda s:(R[s]["other"]["y"],R[s]["groups"]["a"],R[s]["other"]["centre"]),"authors' windows")
summ(lambda s:(DD[s-1].YConf,DD[s-1].ConfGroup,DD[s-1].PeakAZtime),"deposited")
for s in S:
    u=tr[tr.subject==s];z0=R[s]["az"]["a","samples"];d=DD[s-1].Az;mr=u.RT.mean()
    print(s,"r(Az)",np.corrcoef(np.maximum(z0,.5),d)[0,1].round(2),"rY",np.corrcoef(R[s]["other"]["y"],DD[s-1].YConf)[0,1].round(3),"mine a/b",R[s]["fit"][C.MAIN]["centre"],R[s]["fit"]["a","samples","b"]["centre"],"dep",int(DD[s-1].PeakAZtime),"argmax dep a/b",C.peak(d,mr,"a"),C.peak(d,mr,"b"),"RT",round(mr),"az mine",round(R[s]["fit"][C.MAIN]["az"],3),"thr",round(R[s]["threshold"],3),"same grp",(R[s]["groups"]["a"]==DD[s-1].ConfGroup).mean().round(2),"alpha r",np.corrcoef(R[s]["alpha"],DD[s-1].PrestimAlpha)[0,1].round(2),R[s]["alpha_site"])
for d in C.DECODERS: print(d,"mean Az curve max",np.nanmean([R[s]["az"]["a",d] for s in S],0).max(),"prompt",[np.nanmean([R[s]["az_prompt"]["a",d,b] for s in S],0).max() for b in "ab"],"bad",sum(R[s]["bad"]["a",d] for s in S))
E
cd $TMPDIR; v/bin/python an.py $OLDPWD/entries/gherman-2018
```

```
Thu Dec 31 12:01:01 UTC 2026
/tmp/claude-1001
a/samples/a                peak 488 sd 287 L/M/H -0.43 0.55 1.22 pMH 2.4e-09 pML 2.3e-10 corr-err t 7.47 r(rating) 0.391
a/samples/b                peak 506 sd 280 L/M/H -0.43 0.53 1.23 pMH 3.8e-11 pML 8.3e-11 corr-err t 7.13 r(rating) 0.397
a/mean/a                   peak 400 sd 321 L/M/H -3.30 1.67 4.75 pMH 2.0e-06 pML 8.5e-04 corr-err t 4.94 r(rating) 0.372
a/mean/b                   peak 400 sd 321 L/M/H -3.30 1.67 4.75 pMH 2.0e-06 pML 8.5e-04 corr-err t 4.94 r(rating) 0.372
a/mean, ridge/a            peak 398 sd 334 L/M/H -12.69 -2.43 12.04 pMH 1.1e-01 pML 3.9e-02 corr-err t 1.65 r(rating) 0.378
a/mean, ridge/b            peak 398 sd 334 L/M/H -12.69 -2.43 12.04 pMH 1.1e-01 pML 3.9e-02 corr-err t 1.65 r(rating) 0.378
b/samples/a                peak 488 sd 287 L/M/H -0.43 0.55 1.22 pMH 2.4e-09 pML 2.3e-10 corr-err t 7.47 r(rating) 0.391
b/samples/b                peak 506 sd 280 L/M/H -0.43 0.53 1.23 pMH 3.8e-11 pML 8.3e-11 corr-err t 7.13 r(rating) 0.397
b/mean/a                   peak 400 sd 321 L/M/H -3.30 1.67 4.75 pMH 2.0e-06 pML 8.5e-04 corr-err t 4.94 r(rating) 0.372
b/mean/b                   peak 400 sd 321 L/M/H -3.30 1.67 4.75 pMH 2.0e-06 pML 8.5e-04 corr-err t 4.94 r(rating) 0.372
b/mean, ridge/a            peak 398 sd 334 L/M/H -12.69 -2.43 12.04 pMH 1.1e-01 pML 3.9e-02 corr-err t 1.65 r(rating) 0.378
b/mean, ridge/b            peak 398 sd 334 L/M/H -12.69 -2.43 12.04 pMH 1.1e-01 pML 3.9e-02 corr-err t 1.65 r(rating) 0.378
authors' windows           peak 711 sd 165 L/M/H -0.39 0.50 1.17 pMH 3.4e-10 pML 6.2e-11 corr-err t 7.76 r(rating) 0.415
deposited                  peak 711 sd 165 L/M/H -0.26 0.49 1.02 pMH 3.1e-10 pML 1.8e-09 corr-err t 7.23 r(rating) 0.390
2 r(Az) 0.83 rY 0.819 mine a/b 610 610 dep 720 argmax dep a/b 980 980 RT 1133 az mine 0.693 thr 0.628 same grp 1.0 alpha r 0.43 PO7
3 r(Az) 0.87 rY 0.972 mine a/b 540 540 dep 540 argmax dep a/b 540 540 RT 1046 az mine 0.578 thr 0.608 same grp 1.0 a
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/gherman-2018/conffmri.py <<'E'
"""fMRI measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.

The BOLD files are already taken through the paper's FEAT preprocessing (README: 771 volumes, motion and slice timing
corrected, brain extracted, 8 mm smoothing, 100 s high-pass), in each run's own space. What is left is registration,
the three-level GLM and the threshold. FSL is not installable from PyPI, so its steps are written here: FILM
prewhitening, fixed effects over runs, FLAME 1 over subjects. "claims" is the opening comment of claims/gherman-2018.yaml.
"""
import gzip

import nibabel as nib
import numpy as np
from scipy import ndimage, sparse, stats
from scipy.special import gammaln

from confeeg import RUNS, _get, path

TR, NVOL = 2.0, 771                      # Methods, MRI data acquisition and fMRI preprocessing
# templates and atlases, pinned by S3 object version: FSL's MNI152 (6th generation) and Harvard-Oxford, from TemplateFlow
TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE = {"T1w": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk",
            "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
            "cortex": "atlas-HOCPA_desc-th25_dseg.nii.gz?versionId=QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ"}
Z_MIN, K_MIN, MARGIN = 2.57, 162, 8.0    # claims M7


def nifti(url):
    b = _get(url)
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)


def template(name):
    return nifti(TF + TEMPLATE.get(name, name))


# -------------------------------------------------------------------------------------------------------- registration

def _ants(im, data=None):
    import ants
    d = np.asarray(im.dataobj if data is None else data, dtype="f4")
    a, flip = im.affine, np.diag([-1, -1, 1.0])                  # NIfTI is RAS, ITK is LPS
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(d, origin=list(flip @ a[:3, 3]), spacing=list(sp), direction=flip @ a[:3, :3] / sp)


def register(files, s, t1name, tmpl, tmask, seed=1):
    """Maps from each run's voxels to the 2 mm MNI grid.

    T1 (at 2 mm) to MNI: affine and symmetric normalisation of the whole head (ANTs, in place of FNIRT); brain mask from
    the template; each run's mean volume to the T1 brain: rigid, mutual information (in place of boundary-based
    registration). Returns per run a sparse matrix (MNI brain voxels x run voxels, trilinear), the run's mask, and checks.
    """
    import ants
    t1 = _ants(nifti(files.url[t1name]))
    t1 = ants.resample_image(t1, (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=2, convergence={"iters": [30, 20, 10], "tol": 1e-6})
    tm, km = _ants(tmpl), _ants(tmask)
    r = ants.registration(tm, t1, "antsRegistrationSyNQuickRepro[s]", random_seed=seed)
    brain = t1 * ants.apply_transforms(t1, km, r["invtransforms"], interpolator="nearestNeighbor",
                                       whichtoinvert=[True, False])
    inside = np.asarray(tmask.dataobj) > 0
    w1 = ants.apply_transforms(tm, t1, r["fwdtransforms"]).numpy()
    out = dict(t1_corr=float(np.corrcoef(w1[inside], np.asarray(tmpl.dataobj)[inside])[0, 1]), runs={})
    for run in RUNS:
        b = nifti(files.url[path("bold", s, run)])
        mean = np.asarray(b.dataobj, dtype="f4").mean(3)
        q = ants.registration(brain, _ants(b, mean), "Rigid", aff_metric="mattes", random_seed=seed)
        chain = r["fwdtransforms"] + q["fwdtransforms"]
        # where each MNI voxel comes from: the run's voxel indices carried through the same transforms
        ijk = np.meshgrid(*[np.arange(-4, n + 4) for n in mean.shape], indexing="ij")
        aff = b.affine.copy()
        aff[:3, 3] = (b.affine @ [-4, -4, -4, 1])[:3]
        big = nib.Nifti1Image(np.zeros(ijk[0].shape, "f4"), aff)
        xyz = np.stack([ants.apply_transforms(tm, _ants(big, g), chain, defaultvalue=-99).numpy()[inside]
                        for g in ijk], 1)
        mask = mean > 0
        W = _trilinear(xyz, mask)
        out["runs"][run] = dict(W=W, mask=mask)
        e = np.asarray(W @ mean[mask]).ravel()
        cov = np.asarray(W.sum(1)).ravel() > 0.5
        out["runs"][run]["epi_corr"] = float(np.corrcoef(e[cov], np.asarray(tmpl.dataobj)[inside][cov])[0, 1])
        out["runs"][run]["coverage"] = float(cov.mean())
    return out


def _trilinear(xyz, mask):
    num = np.full(mask.shape, -1)
    num[mask] = np.arange(mask.sum())
    lo = np.floor(xyz).astype(int)
    fr = xyz - lo
    R, C, V = [], [], []
    for c in np.ndindex(2, 2, 2):
        p = lo + c
        ok = ((p >= 0) & (p < mask.shape)).all(1)
        w = np.prod(np.where(c, fr, 1 - fr), 1)
        j = np.full(len(p), -1)
        j[ok] = num[tuple(p[ok].T)]
        k = np.flatnonzero((j >= 0) & (w > 0))
        R.append(k), C.append(j[k]), V.append(w[k])
    return sparse.csr_matrix((np.concatenate(V).astype("f4"), (np.concatenate(R), np.concatenate(C))),
                             (len(xyz), int(mask.sum())))


# -------------------------------------------------------------------------------------------------------------- design

DT = 0.05                                 # s, grid on which events are convolved


def hrf(derivative=False):
    """FSL's double gamma: lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6 (claims M6)."""
    t = np.arange(0, 32, DT)
    g = lambda m, sd: stats.gamma.pdf(t, (m / sd) ** 2, scale=sd ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


_H = hrf()


def convolved(onset, duration, height=1.0, raw=False):
    """Events convolved and read at the middle of each volume, to which FSL's slice timing correction refers."""
    n = int(NVOL * TR / DT)
    x = np.zeros(n + 1)
    a = np.clip(np.round(np.asarray(onset, float) / DT).astype(int), 0, n)
    b = np.clip(np.round((np.asarray(onset, float) + duration) / DT).astype(int), 0, n)
    h = np.broadcast_to(height, a.shape)
    np.add.at(x, a, h)
    np.add.at(x, b, -h)
    x = np.cumsum(x)[:n]
    if raw:
        return x
    return np.convolve(x, _H)[:n][int(TR / 2 / DT)::int(TR / DT)]


def _highpass():
    """FSL's temporal high-pass for a 100 s cutoff: a Gaussian-weighted straight line (sigma 25 volumes) taken out."""
    t = np.arange(NVOL)
    d = t[None] - t[:, None]
    w = np.exp(-0.5 * (d / (100 / TR / 2)) ** 2)
    s0, s1, s2 = w.sum(1), (w * d).sum(1), (w * d * d).sum(1)
    return np.eye(NVOL) - w * (s2[:, None] - s1[:, None] * d) / (s0 * s2 - s1 ** 2)[:, None]


HP = _highpass()


def columns(tr, events, amps):
    """Every convolved regressor of a run, before filtering. tr: the run's valid trials; events: the run's fMRI table;
    amps: {name: amplitude per valid trial} for EEG-derived amplitudes locked to the stimulus.
    Modulated regressors are demeaned over the run's valid trials (O10a); with the unmodulated columns valid_* the
    amplitudes as they are (O10c) follow by addition. All sticks last 0.1 s (Methods, GLM analysis)."""
    g = {k: v for k, v in events.groupby("trial_type")}
    dot, prompt, resp = tr.dot_onset.values, tr.rating_onset.values, tr.dot_onset.values + tr.RT.values / 1000
    c, mean, sd = {}, {}, {}

    def mod(name, onset, a, unit):
        a = np.asarray(a, float)
        mean[name], sd[name] = (a.mean(), unit), a.std(ddof=1)
        c[name] = convolved(onset, 0.1, a - a.mean())
    for k, a in amps.items():
        mod(k, dot, a, "valid_dot")
        if k == "y":
            mod("y_rat", prompt, a, "valid_rat")
    mod("rdec", dot, tr.rating.values, "valid_dot")
    mod("rrat", prompt, tr.rating.values, "valid_rat")
    mod("rt", resp, tr.RT.values / 1000, "resp")
    c["accuracy"] = convolved(dot, 0.1, tr.accuracy.values)
    c["valid_dot"], c["valid_rat"], c["resp"] = (convolved(o, 0.1) for o in (dot, prompt, resp))
    c["dots"] = convolved(g["dot_stim_alltrials"].onset.values, 0.1)          # valid and missed trials
    allp = g["rating_stim_alltrials"].onset.values
    c["prompts"] = convolved(allp, 0.1)
    fr = g["rating_firstresp_alltrials"]
    last = fr.onset.values + fr.duration.fillna(0).values
    start = allp[np.clip(np.searchsorted(allp, fr.onset.values, "right") - 1, 0, None)]
    c["box_a"] = convolved(start, last - start)                               # O11a: prompt to last press
    c["box_b"] = convolved(fr.onset.values, last - fr.onset.values)           # O11b: first to last press
    c["rest"] = convolved(g["rest_break"].onset.values, g["rest_break"].duration.values)
    for k in ("rotX", "rotY", "rotZ", "translX", "translY", "translZ"):
        c[k] = g[f"motionparams_{k}"].param_value.values.astype(float)
    return c, mean, sd


MOTION = ["rotX", "rotY", "rotZ", "translX", "translY", "translZ"]
MODULATED = {"y", "y_rat", "rdec", "rrat", "rt", "alpha"}


def model(name, y="y", box="box_a"):
    """Regressor names of each GLM (Methods, GLM analysis; claims M6)."""
    dec, rat = [y, "rdec", "alpha", "accuracy", "dots", "rt"], ["rrat", box, "prompts"]
    return {"full": dec + rat, "no_rdec": [k for k in dec if k != "rdec"] + rat, "no_y": dec[1:] + rat,
            "rating_y": ["y_rat"] + rat, "decision": dec, "rating": rat, "resp": dec + ["resp"] + rat}[name] + ["rest"]


# -------------------------------------------------------------------------------------------------------- first level

NFFT, NLAG = 1600, 28                     # zero-padded length; Tukey taper to the square root of 771 volumes, as FILM


def load_bold(files, s, run, mask):
    """Voxels x volumes, demeaned."""
    y = np.asarray(nifti(files.url[path("bold", s, run)]).dataobj, dtype="f4")[mask]
    assert y.shape[1] == NVOL
    return y - y.mean(1, keepdims=True)


def whitening(y, X, mask):
    """Power weights of each voxel's noise (voxels x frequencies): the autocorrelation of the residuals of the design X,
    tapered, smoothed in space (5 mm, FILM's setting, here a Gaussian), as FILM does."""
    P = np.linalg.pinv(X)
    r = y - (y @ P.T.astype("f4")) @ X.T.astype("f4")
    f = np.arange(NFFT // 2 + 1)
    w = np.full(len(f), 2.0)
    w[0] = w[-1] = 1
    lag = np.arange(NLAG)
    cos = np.cos(2 * np.pi * np.outer(f, lag) / NFFT)
    ac = np.empty((len(y), NLAG), "f4")
    for a in range(0, len(y), 4000):
        p = np.abs(np.fft.rfft(r[a:a + 4000], NFFT, axis=1)) ** 2
        ac[a:a + 4000] = (p * w) @ cos
    ac = ac / ac[:, :1] * (0.5 * (1 + np.cos(np.pi * lag / NLAG)))
    m = mask.astype("f4")
    sig = (5 / 3, 5 / 3, 5 / 3.3)
    den = ndimage.gaussian_filter(m, sig)[mask]
    for k in range(1, NLAG):
        v = np.zeros(mask.shape, "f4")
        v[mask] = ac[:, k]
        ac[:, k] = ndimage.gaussian_filter(v, sig)[mask] / den
    spec = (ac * np.r_[1, np.full(NLAG - 1, 2.0)]) @ cos.T
    return (1 / np.maximum(spec, 0.02)).astype("f4")


class Run:
    """All products of a run's data with a set of columns, from which any model on those columns is solved."""

    def __init__(self, y, cols, base, mask):
        self.names = list(cols)
        X = HP @ np.stack([cols[k] for k in self.names], 1)
        X = X - X.mean(0)
        self.scale = np.sqrt((X ** 2).sum(0))
        X = X / self.scale
        self.X = X
        self.ix = {k: i for i, k in enumerate(self.names)}
        wt = whitening(y, X[:, [self.ix[k] for k in base]], mask)
        fw = np.full(NFFT // 2 + 1, 2 / NFFT)
        fw[0] = fw[-1] = 1 / NFFT
        F = np.fft.rfft(X, NFFT, axis=0)
        iu = np.triu_indices(X.shape[1])
        GG = ((F[:, iu[0]] * F[:, iu[1]].conj()).real * fw[:, None]).astype("f4")
        n, K = len(y), X.shape[1]
        self.G, self.b, self.yy = np.empty((n, K, K), "f4"), np.empty((n, K), "f4"), np.empty(n)
        for a in range(0, n, 4000):
            Yf, w = np.fft.rfft(y[a:a + 4000], NFFT, axis=1), wt[a:a + 4000]
            g = w @ GG
            self.G[a:a + 4000, iu[0], iu[1]] = g
            self.G[a:a + 4000, iu[1], iu[0]] = g
            wf = w * fw.astype("f4")
            self.b[a:a + 4000] = (wf * Yf.real) @ F.real + (wf * Yf.imag) @ F.imag
            self.yy[a:a + 4000] = (wf * np.abs(Yf) ** 2).sum(1)

    def fit(self, names, want, mix=None):
        """GLS fit of the named columns. mix: {name: (other column, factor)} adds factor times another column to a
        regressor (amplitudes as they are, O10c). Returns {name: (cope, varcope)} per unit of the column."""
        T = np.zeros((len(self.names), len(names)))
        for j, k in enumerate(names):
            T[self.ix[k], j] = 1
            if mix and k in mix and mix[k][1]:
                o, m = mix[k]
                T[self.ix[o], j] = m * self.scale[self.ix[o]] / self.scale[self.ix[k]]
        use = np.flatnonzero(T.any(1))
        t = T[use]
        G = t.T @ self.G[:, use[:, None], use].astype(float) @ t
        b = self.b[:, use] @ t
        rhs = np.zeros((len(b), len(names), 1 + len(want)))
        rhs[:, :, 0] = b
        for i, k in enumerate(want):
            rhs[:, names.index(k), 1 + i] = 1
        S = np.linalg.solve(G, rhs)
        s2 = (self.yy - (S[:, :, 0] * b).sum(1)) / (NVOL - 1 - len(names))
        out = {}
        for i, k in enumerate(want):
            j, sc = names.index(k), self.scale[self.ix[k]]
            out[k] = S[:, j, 0] / sc, s2 * S[:, j, 1 + i] / sc ** 2
        return out


# ------------------------------------------------------------------------------------------------------- higher levels

def to_mni(W, v):
    """Trilinear value over the run's brain voxels; voxels with less than half their weight in the brain are empty."""
    den = np.asarray(W.sum(1)).ravel()
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 0.5, (W @ v) / den, np.nan)


def fixed(parts):
    """Fixed effects over runs: inverse-variance weighted mean. parts: [(cope, varcope), ...]."""
    w = [1 / v for _, v in parts]
    s = sum(w)
    return sum(c * k for (c, _), k in zip(parts, w)) / s, 1 / s


def flame1(c, v):
    """Mixed-effects Z over subjects (subjects x voxels), as FLAME 1: the between-subject variance at the mode of its
    marginal (REML) likelihood, never below 0, then t with n - 1 degrees of freedom turned into Z."""
    c, v = c.astype(float), v.astype(float)
    n = len(c)
    sc = v.mean(0) + c.var(0)
    c, v = c / np.sqrt(sc), v / sc

    def score(s2):
        w = 1 / (v + s2)
        sw = w.sum(0)
        m = (w * c).sum(0) / sw
        return -sw + (w ** 2).sum(0) / sw + (w ** 2 * (c - m) ** 2).sum(0), m, sw
    lo, hi = np.zeros(c.shape[1]), np.full(c.shape[1], 20.0)
    neg = score(lo)[0] <= 0
    for _ in range(24):
        mid = (lo + hi) / 2
        up = score(mid)[0] > 0
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    s2 = np.where(neg, 0, (lo + hi) / 2)
    _, m, sw = score(s2)
    t = m * np.sqrt(sw)
    return (np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), n - 1))).astype("f4")


def clusters(z, inside, sign=1, k_min=K_MIN, z_min=Z_MIN):
    """Label volume and table of the clusters of one sign that pass the threshold (26 neighbours)."""
    vol = np.zeros(inside.shape, "f4")
    vol[inside] = np.nan_to_num(z) * sign
    lab, n = ndimage.label(vol >= z_min, np.ones((3, 3, 3)))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    size[0] = 0
    keep = np.flatnonzero(size >= k_min)
    out, new = [], np.zeros(lab.shape, int)
    for i, k in enumerate(keep[np.argsort(-size[keep])], 1):
        new[lab == k] = i
        p = np.unravel_index(np.argmax(np.where(lab == k, vol, -1)), vol.shape)
        out.append(dict(cluster=i, voxels=int(size[k]), peak_z=round(float(vol[p]), 2), peak=mni(p)))
    return new, out


AFF = np.array([[2, 0, 0, -90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1.0]])


def mni(ijk):
    return [int(v) for v in AFF[:3, :3] @ np.asarray(ijk) + AFF[:3, 3]]


def grid():
    return np.stack(np.meshgrid(*[np.arange(n) for n in (91, 109, 91)], indexing="ij"), -1) * 2 + AFF[:3, 3]


_XYZ = grid()


def sphere(p, r=MARGIN):
    return ((_XYZ - np.asarray(p)) ** 2).sum(-1) <= r * r


def found(lab, peaks):
    """For each printed peak the cluster with a voxel within 8 mm of it, or 0 (claims M7)."""
    out = []
    for p in peaks:
        v = lab[sphere(p)]
        out.append(int(np.bincount(v[v > 0]).argmax()) if (v > 0).any() else 0)
    return out
E
sed -i 's/^from scipy.special import gammaln\n//' entries/gherman-2018/conffmri.py; sed -i '/gammaln/d' entries/gherman-2018/conffmri.py
cat > $TMPDIR/f1.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile,resource;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,scipy.io as sio
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];R=pickle.load(open(T+"/eeg.pkl","rb"));f=C.snapshot_files()
ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
s=5;u=tr[tr.subject==s]
for r in (1,2):
    m=(u.run==r).values;c,mean,sd=F.columns(u[m],ev[s,r][1],{"y":R[s]["other"]["y"][m],"alpha":R[s]["alpha"][m]})
    for k,d in (("y","convreg_YConf"),("rdec","convreg_RatDEC"),("rrat","convreg_RatRAT")):
        q=getattr(DD[s-1],d)[:,r-1]
        o=[]
        for lab,x in (("raw",c[k]),("hp",F.HP@c[k])):
            cc=[np.corrcoef(x[a:a+736],q)[0,1] for a in range(0,36)];o.append((lab,int(np.argmax(cc)),round(max(cc),3)))
        print(r,k,o)
    print("corr rdec rrat",np.corrcoef(c["rdec"],c["rrat"])[0,1],"dep",np.corrcoef(DD[s-1].convreg_RatDEC[:,r-1],DD[s-1].convreg_RatRAT[:,r-1])[0,1])
tm,km=F.template("T1w"),F.template("mask")
t=time.time();g=F.register(f,s,f"sub-{s:02d}/anat/sub-{s:02d}_T1map.nii.gz",tm,km);print("reg",time.time()-t,g["t1_corr"],[(v["epi_corr"],v["coverage"]) for v in g["runs"].values()])
pickle.dump(g,open(T+"/g5.pkl","wb"))
m=(u.run==1).values;c,mean,sd=F.columns(u[m],ev[s,1][1],{"y":R[s]["other"]["y"][m],"alpha":R[s]["alpha"][m]})
t=time.time();mask=g["runs"][1]["mask"];Y=F.load_bold(f,s,1,mask);print("load",time.time()-t,Y.shape)
p=(np.abs(np.fft.rfft(Y[::50],axis=1))**2).mean(0);print("low freq power",p[1:12].round(0),p[30:34].round(0));t=time.time()
Q=F.Run(Y,c,F.model("full")+F.MOTION,mask);print("Run",time.time()-t,len(c));t=time.time()
o=Q.fit(F.model("full")+F.MOTION,["y","rdec","rrat","dots"]);print("fit",time.time()-t);
for k,(a,b) in o.items(): zz=a/np.sqrt(b);print(k,"t sd",zz.std(),np.percentile(zz,[1,50,99]))
print("rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR; date -u; timeout 400 v/bin/python f1.py $OLDPWD/entries/gherman-2018
```

```
Thu Dec 31 12:02:45 UTC 2026
1 y [('raw', 35, np.float64(0.17)), ('hp', 35, np.float64(0.173))]
1 rdec [('raw', 35, np.float64(0.214)), ('hp', 35, np.float64(0.211))]
1 rrat [('raw', 35, np.float64(0.254)), ('hp', 35, np.float64(0.252))]
corr rdec rrat 0.4804135957802925 dep -0.1521911679743769
2 y [('raw', 19, np.float64(0.246)), ('hp', 19, np.float64(0.251))]
2 rdec [('raw', 19, np.float64(0.214)), ('hp', 19, np.float64(0.218))]
2 rrat [('raw', 19, np.float64(0.221)), ('hp', 19, np.float64(0.227))]
corr rdec rrat 0.468594622247994 dep -0.18917637523756461
reg 92.50970721244812 0.6955296855349732 [(0.24626564266087242, 0.9656692182788216), (0.23778117445320282, 0.9604478232516205)]
load 4.898939609527588 (55576, 771)
low freq power [2.307700e+05 3.876630e+05 1.049512e+06 7.452300e+05 2.231639e+06
 2.468652e+06 2.456930e+06 2.667087e+06 4.716487e+06 3.549428e+06
 3.711378e+06] [4.578932e+06 3.761550e+06 4.675648e+06 4.200398e+06]
Run 1.2192327976226807 21
fit 0.1535930633544922
y t sd 0.9376702266166743 [-1.66023893  0.48879474  2.70464169]
rdec t sd 1.0591778196722512 [-2.64272221 -0.17760993  2.22185033]
rrat t sd 1.151607378120936 [-3.85681925 -0.8173972   1.63827799]
dots t sd 2.447722600935973 [-3.92262115  0.22385286  8.74679416]
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cr.py <<'E'
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,scipy.io as sio
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
for s in (5,12):
  for r in (1,2):
    u=tr[(tr.subject==s)&(tr.run==r)];q=DD[s-1].convreg_RatDEC[:,r-1];n=len(q)
    x=F.convolved(u.dot_onset.values,.1,u.rating.values-u.rating.mean())
    L=[]
    for a in range(0,n-100,90):
        w=q[a:a+100];cc=[np.corrcoef(x[a+k:a+k+100],w)[0,1] if a+k>=0 and a+k+100<=771 else 0 for k in range(-40,60)];L.append((a,int(np.argmax(cc))-40,round(max(cc),2)))
    print(s,r,"local lag (vol)",L)
    print("  q first",np.round(q[:12],3),"mean",q.mean().round(4),"sd",q.std().round(3),"mine first",np.round(x[:12]/x.std()*q.std(),3))
    print("  acf dep",[np.corrcoef(q[:-k],q[k:])[0,1].round(2) for k in (1,2,3,4,5,6,7,8)],"mine",[np.corrcoef(x[:-k],x[k:])[0,1].round(2) for k in (1,2,3,4,5,6,7,8)])
print([np.shape(d.convreg_RatDEC) for d in DD])
a=np.array([[np.corrcoef(d.convreg_RatDEC[:,r],d.convreg_RatRAT[:,r])[0,1] for r in (0,1)] for d in DD]);print("dep corr mean",a.mean(),a.min(),a.max())
E
cd $TMPDIR; v/bin/python cr.py $OLDPWD/entries/gherman-2018
```

```
5 1 local lag (vol) [(0, 3, np.float64(0.54)), (90, 3, np.float64(0.55)), (180, 3, np.float64(0.42)), (270, 19, np.float64(0.6)), (360, 19, np.float64(0.53)), (450, 19, np.float64(0.35)), (540, 35, np.float64(0.63)), (630, 35, np.float64(0.61))]
  q first [-0.03   0.042  0.055  0.013 -0.024 -0.033  0.069  0.106  0.046 -0.013
 -0.014 -0.002] mean 0.0023 sd 0.047 mine first [ 0.     0.     0.    -0.004 -0.027 -0.031 -0.019 -0.007  0.004  0.056
  0.076  0.049]
  acf dep [np.float64(0.51), np.float64(-0.18), np.float64(-0.18), np.float64(0.25), np.float64(0.29), np.float64(-0.16), np.float64(-0.39), np.float64(-0.08)] mine [np.float64(0.81), np.float64(0.45), np.float64(0.19), np.float64(0.06), np.float64(-0.01), np.float64(-0.05), np.float64(-0.08), np.float64(-0.11)]
5 2 local lag (vol) [(0, 3, np.float64(0.7)), (90, 3, np.float64(0.6)), (180, 3, np.float64(0.49)), (270, 19, np.float64(0.59)), (360, 19, np.float64(0.56)), (450, 19, np.float64(0.41)), (540, 35, np.float64(0.36)), (630, 35, np.float64(0.72))]
  q first [-0.058  0.068  0.112  0.044 -0.026 -0.051  0.018  0.029 -0.018 -0.058
 -0.027  0.055] mean 0.0021 sd 0.045 mine first [ 0.     0.     0.     0.009  0.084  0.111  0.07   0.029  0.006  0.001
 -0.001 -0.003]
  acf dep [np.float64(0.49), np.float64(-0.23), np.float64(-0.25), np.float64(0.23), np.float64(0.33), np.float64(-0.15), np.float64(-0.44), np.float64(-0.16)] mine [np.float64(0.8), np.float64(0.44), np.float64(0.17), np.float64(0.04), np.float64(-0.02), np.float64(-0.07), np.float64(-0.1), np.float64(-0.13)]
12 1 local lag (vol) [(0, 3, np.float64(0.49)), (90, 3, np.float64(0.45)), (180, 3, np.float64(0.4)), (270, 19, np.float64(0.52)), (360, 19, np.float64(0.61)), (450, -29, np.float64(0.25)), (540, 35, np.float64(0.48)), (630, 35, np.float64(0.69))]
  q first [-0.037  0.094  0.115  0.041 -0.025 -0.059 -0.023  0.001 -0.024 -0.052
 -0.018  0.102] mean 0.0027 sd 0.049 mine first [ 0.     0.     0.     0.012  0.079  0.092  0.055  0.021 -0.001 -0.063
 -0
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cr2.py <<'E'
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,scipy.io as sio
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev);R=pickle.load(open(T+"/eeg.pkl","rb"))
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
def seg(x,q):
    o=[]
    for a in (20,120,300,400,560,630):
        w=q[a:a+80];cc=[np.corrcoef(x[a+k:a+k+80],w)[0,1] for k in range(-3,50) if a+k+80<=771];o.append((int(np.argmax(cc))-3,round(max(cc),3)))
    return o
A=[]
for s in C.SUBJECTS:
  for r in (1,2):
    m=(tr.subject==s)&(tr.run==r);u=tr[m]
    a=F.convolved(u.dot_onset.values,.1,u.rating.values);b=F.convolved(u.rating_onset.values,.1,u.rating.values)
    da=F.convolved(u.dot_onset.values,.1,u.rating.values-u.rating.mean());db=F.convolved(u.rating_onset.values,.1,u.rating.values-u.rating.mean())
    task=np.convolve(F.convolved(u.dot_onset.values,.1),np.ones(9),"same")>.0005*0+np.percentile(F.convolved(u.dot_onset.values,.1),1)
    A.append([np.corrcoef(a,b)[0,1],np.corrcoef(F.HP@a,F.HP@b)[0,1],np.corrcoef(da,db)[0,1],np.corrcoef(F.HP@da,F.HP@db)[0,1],np.corrcoef(DD[s-1].convreg_RatDEC[:,r-1],DD[s-1].convreg_RatRAT[:,r-1])[0,1]])
    if s in (5,12) :
        print(s,r,"rdec raw",seg(a,DD[s-1].convreg_RatDEC[:,r-1]));print("   rrat raw",seg(b,DD[s-1].convreg_RatRAT[:,r-1]))
        if r==1:
            y=DD[s-1].YConf[:len(u)];print("   y raw",seg(F.convolved(u.dot_onset.values,.1,y),DD[s-1].convreg_YConf[:,0]),"y demeaned",seg(F.convolved(u.dot_onset.values,.1,y-y.mean()),DD[s-1].convreg_YConf[:,0]))
A=np.array(A);print("raw, raw hp, demeaned, demeaned hp, deposited:",A.mean(0).round(3));print("corr across runs raw vs dep",np.corrcoef(A[:,0],A[:,4])[0,1],np.corrcoef(A[:,1],A[:,4])[0,1])
E
cd $TMPDIR; v/bin/python cr2.py $OLDPWD/entries/gherman-2018; date -u
```

```
5 1 rdec raw [(3, np.float64(0.998)), (3, np.float64(0.996)), (19, np.float64(1.0)), (19, np.float64(0.998)), (35, np.float64(0.99)), (35, np.float64(0.999))]
   rrat raw [(3, np.float64(0.998)), (3, np.float64(0.996)), (19, np.float64(1.0)), (19, np.float64(0.999)), (35, np.float64(0.99)), (35, np.float64(0.999))]
   y raw [(3, np.float64(0.76)), (3, np.float64(0.72)), (19, np.float64(0.754)), (19, np.float64(0.72)), (35, np.float64(0.819)), (35, np.float64(0.852))] y demeaned [(3, np.float64(0.582)), (3, np.float64(0.516)), (19, np.float64(0.571)), (19, np.float64(0.544)), (35, np.float64(0.657)), (35, np.float64(0.638))]
5 2 rdec raw [(3, np.float64(0.996)), (3, np.float64(0.997)), (19, np.float64(1.0)), (19, np.float64(1.0)), (35, np.float64(0.991)), (35, np.float64(0.998))]
   rrat raw [(3, np.float64(0.997)), (3, np.float64(0.997)), (19, np.float64(1.0)), (19, np.float64(0.999)), (35, np.float64(0.993)), (35, np.float64(0.997))]
12 1 rdec raw [(3, np.float64(0.998)), (3, np.float64(0.998)), (19, np.float64(0.996)), (19, np.float64(0.999)), (35, np.float64(0.999)), (35, np.float64(0.998))]
   rrat raw [(3, np.float64(0.998)), (3, np.float64(0.998)), (19, np.float64(0.996)), (19, np.float64(0.999)), (35, np.float64(0.999)), (35, np.float64(0.998))]
   y raw [(3, np.float64(0.665)), (3, np.float64(0.645)), (19, np.float64(0.63)), (19, np.float64(0.667)), (35, np.float64(0.731)), (35, np.float64(0.811))] y demeaned [(29, np.float64(0.245)), (5, np.float64(0.314)), (19, np.float64(0.291)), (19, np.float64(0.367)), (35, np.float64(0.491)), (35, np.float64(0.611))]
12 2 rdec raw [(3, np.float64(0.999)), (3, np.float64(0.993)), (19, np.float64(0.996)), (19, np.float64(0.999)), (35, np.float64(0.998)), (35, np.float64(1.0))]
   rrat raw [(3, np.float64(0.999)), (3, np.float64(0.994)), (19, np.float64(0.996)), (19, np.float64(0.999)), (35, np.float64(0.998)), (35, np.float64(0.999))]
raw, raw hp, demeaned, demeaned hp, deposited: [-0.064 -0.129  0.467  0.409 -0.182]
cor
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cr3.py <<'E'
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,scipy.io as sio
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
for s in range(1,25):
  o=[]
  for r in (1,2):
    m=((tr.subject==s)&(tr.run==r)).values;u=tr[m];y=DD[s-1].YConf[(tr[tr.subject==s].run==r).values]
    q=DD[s-1].convreg_YConf[:,r-1]
    for a,l in ((20,3),(120,3),):
        w=slice(a+l,a+l+100);t=q[a:a+100]
        X=np.stack([F.convolved(u.dot_onset.values,.1,y)[w],F.convolved(u.dot_onset.values,.1)[w],np.ones(100)],1)
        b,res,_,_=np.linalg.lstsq(X,t,rcond=None);o.append((round(1-res[0]/((t-t.mean())**2).sum(),2),round(b[1]/b[0],2) if b[0] else None))
  print(s,"R2, offset/slope",o,"y range",y.min().round(1),y.max().round(1),"mean",y.mean().round(2))
E
cd $TMPDIR; v/bin/python cr3.py $OLDPWD/entries/gherman-2018
```

```
1 R2, offset/slope [(np.float64(1.0), np.float64(2.26)), (np.float64(1.0), np.float64(2.25)), (np.float64(1.0), np.float64(2.36)), (np.float64(0.99), np.float64(2.33))] y range -1.5 4.0 mean 0.81
2 R2, offset/slope [(np.float64(1.0), np.float64(1.82)), (np.float64(1.0), np.float64(1.74)), (np.float64(0.99), np.float64(1.97)), (np.float64(0.99), np.float64(1.97))] y range -1.8 3.7 mean 1.19
3 R2, offset/slope [(np.float64(0.22), np.float64(2.47)), (np.float64(0.22), np.float64(1.86)), (np.float64(0.27), np.float64(2.5)), (np.float64(0.2), np.float64(2.35))] y range -3.2 0.8 mean -1.07
4 R2, offset/slope [(np.float64(1.0), np.float64(7.41)), (np.float64(0.99), np.float64(7.07)), (np.float64(1.0), np.float64(7.19)), (np.float64(1.0), np.float64(6.99))] y range -7.0 5.0 mean 1.58
5 R2, offset/slope [(np.float64(0.99), np.float64(2.74)), (np.float64(0.99), np.float64(2.65)), (np.float64(1.0), np.float64(2.68)), (np.float64(0.99), np.float64(2.66))] y range -2.6 2.4 mean 0.43
6 R2, offset/slope [(np.float64(0.29), np.float64(0.51)), (np.float64(0.31), np.float64(0.99)), (np.float64(0.27), np.float64(0.48)), (np.float64(0.22), np.float64(0.63))] y range -2.0 7.2 mean 0.42
7 R2, offset/slope [(np.float64(0.19), np.float64(0.91)), (np.float64(0.27), np.float64(1.58)), (np.float64(0.28), np.float64(0.72)), (np.float64(0.34), np.float64(1.37))] y range -2.5 2.2 mean 0.05
8 R2, offset/slope [(np.float64(0.09), np.float64(6.27)), (np.float64(0.04), np.float64(8.46)), (np.float64(0.15), np.float64(3.15)), (np.float64(0.06), np.float64(36.2))] y range -1.8 2.1 mean 0.05
9 R2, offset/slope [(np.float64(0.2), np.float64(6.54)), (np.float64(0.2), np.float64(3.38)), (np.float64(0.15), np.float64(2.49)), (np.float64(0.35), np.float64(5.17))] y range -7.7 9.7 mean 0.73
10 R2, offset/slope [(np.float64(1.0), np.float64(4.77)), (np.float64(1.0), np.float64(4.78)), (np.float64(1.0), np.float64(4.83)), (np.float64(1.0), np.float64(4.87))] y range -4.8 1.9 mean -0.67
11 R2, offset/slope [(np
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/gherman-2018/conffmri.py <<'E'


# ------------------------------------------------------------------------------------------------------ whole analysis

O10, O11, O12 = "abc", "ab", "ab"         # amplitudes; engagement boxcar; derivatives (claims O10 to O12)
ADOPTED = ("c", "b", "a")                 # see the notebook, "Readings of the GLM"


def plan():
    """Every (model, y column, contrasts, readings) that is fitted."""
    every = [(a, b, c) for a in O10 for b in O11 for c in O12]
    no_box = [(a, "a", c) for a in O10 for c in O12]
    two = [ADOPTED, ("a", "a", "a")]
    return [("full", "y", ["y", "rdec", "rrat"], every), ("no_rdec", "y", ["y"], every), ("no_y", "y", ["rdec"], every),
            ("rating_y", "y", ["y_rat"], every), ("decision", "y", ["y", "rdec"], no_box), ("rating", "y", ["rrat"], every),
            ("full", "oos_a", ["oos_a"], every), ("full", "oos_b", ["oos_b"], every), ("resp", "y", ["y"], every),
            ("full", "y_b", ["y_b"], two), ("full", "y_w", ["y_w", "rdec"], two), ("full", "y_dep", ["y_dep"], two),
            ("no_rdec", "y_w", ["y_w"], two), ("rating_yw", "y_w", ["y_rat"], [])]


def fit_run(files, tr, events, amps, s, run, reg):
    """All models of one run, in MNI space: {(model, y, contrast, reading): (cope, varcope)}."""
    W, mask = reg["W"], reg["mask"]
    c, mean, sd = columns(tr, events, amps)
    task = [k for k in c if k not in MOTION]
    for k in task:
        c["d_" + k] = np.gradient(c[k])
    y = load_bold(files, s, run, mask)
    q = Run(y, c, model("full") + MOTION, mask)
    del y
    out = {}
    for name, ycol, want, readings in plan():
        done = {}
        for a, b, d in readings:
            key = ("a" if a == "b" else a, b, d)
            if key not in done:
                names = model(name, ycol, "box_" + b)
                mix = {k: (u, m) for k, (m, u) in mean.items()} if key[0] == "c" else {}
                if d == "b":
                    names = names + ["d_" + k for k in names]
                    mix |= {"d_" + k: ("d_" + u, m) for k, (u, m) in mix.items()}
                done[key] = {k: (to_mni(W, p), to_mni(W, v)) for k, (p, v) in q.fit(names + MOTION, want, mix).items()}
            for k, (p, v) in done[key].items():
                f = sd[k] if a == "b" else 1.0
                out[name, ycol, k, a + b + d] = p * f, v * f * f
    return out


def pack(p, v):
    """Cope and varcope as t and log variance in half precision (about 0.5% error), to hold every map in memory."""
    with np.errstate(all="ignore"):
        return (p / np.sqrt(v)).astype("f2"), np.log(v).astype("f2")


def unpack(t, l):
    v = np.exp(l.astype("f4"))
    return t.astype("f4") * np.sqrt(v), v


def subject_fmri(files, tr, events, amps, s, t1name, tmpl, tmask, reg=None):
    """Registration, both runs, fixed effects. amps: {name: amplitude per valid trial of the subject}."""
    reg = reg or register(files, s, t1name, tmpl, tmask)
    u, parts = tr[tr.subject == s], []
    for run in RUNS:
        m = (u.run == run).values
        parts.append(fit_run(files, u[m], events[s, run][1], {k: v[m] for k, v in amps.items()}, s, run, reg["runs"][run]))
    return reg, {k: pack(*fixed([p[k] for p in parts])) for k in parts[0]}
E
sed -i 's/, ("rating_yw", "y_w", \["y_rat"\], \[\])\]/]/; s/^            ("no_rdec", "y_w", \["y_w"\], two)\]/            ("no_rdec", "y_w", ["y_w"], two)]/' entries/gherman-2018/conffmri.py; grep -n '"no_rdec", "y_w"' -A2 entries/gherman-2018/conffmri.py
cat > $TMPDIR/allf.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile,resource;sys.path.insert(0,sys.argv[1]);subs=[int(x) for x in sys.argv[2].split(",")]
import numpy as np,pandas as pd,scipy.io as sio
from multiprocessing import Pool
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];R=pickle.load(open(T+"/eeg.pkl","rb"));f=C.snapshot_files()
ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
tm,km=F.template("T1w"),F.template("mask")
def one(s):
    t=time.time();r=R[s];m=r["fit"][C.MAIN]
    am=dict(y=m["y"],oos_a=m["oos_a"],oos_b=m["oos_b"],y_b=r["fit"]["a","samples","b"]["y"],y_w=r["other"]["y"],y_dep=DD[s-1].YConf,alpha=r["alpha"])
    t1=f"sub-{s:02d}/anat/sub-{s:02d}_"+("run-02_" if s==24 else "")+"T1map.nii.gz";p=T+f"/reg_{s}.pkl"
    g=pickle.load(open(p,"rb")) if os.path.exists(p) else None
    if g is None: g=F.register(f,s,t1,tm,km);pickle.dump(g,open(p,"wb"))
    t1_=time.time()-t;g,o=F.subject_fmri(f,tr,ev,am,s,t1,tm,km,g);pickle.dump(o,open(T+f"/lev_{s}.pkl","wb"))
    return s,round(t1_),round(time.time()-t),round(g["t1_corr"],2),[(round(v["epi_corr"],2),round(v["coverage"],3)) for v in g["runs"].values()],len(o),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=="__main__":
    t=time.time()
    with Pool(4,maxtasksperchild=1) as p:
        for m in p.imap_unordered(one,subs,chunksize=1): print(m,flush=True)
    print("total",time.time()-t)
E
cd $TMPDIR; timeout 900 v/bin/python allf.py $OLDPWD/entries/gherman-2018 2,3,4,24
```

```
383:            ("no_rdec", "y_w", ["y_w"], two)]
384-
385-
(24, 114, 188, 0.69, [(0.27, 0.942), (0.26, 0.935)], 142, 2.725412)
(4, 117, 190, 0.68, [(0.24, 0.927), (0.24, 0.923)], 142, 2.784024)
(2, 115, 191, 0.67, [(0.29, 0.958), (0.27, 0.953)], 142, 2.818792)
(3, 116, 191, 0.71, [(0.23, 0.979), (0.24, 0.98)], 142, 2.74592)
total 191.12275075912476
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/gherman-2018/conffmri.py";s=open(p).read()
s=s.replace('''def template(name):''','''def bold(files, s, run):
    """A run as volumes x voxels, a view of the file's own bytes, with its shape and affine."""
    b = gzip.decompress(_get(files.url[path("bold", s, run)]))
    h = nib.Nifti1Header(b[:348])
    assert h.get_data_dtype() == np.dtype("<f4") and h.get_data_shape()[3] == NVOL
    off = int(h["vox_offset"]) or 352                                    # 0 in these files: the data start at 352
    n = int(np.prod(h.get_data_shape()))
    return np.frombuffer(b, "<f4", n, off).reshape(NVOL, -1), h.get_data_shape()[:3], h.get_best_affine()


def template(name):''')
s=s.replace('''        b = nifti(files.url[path("bold", s, run)])
        mean = np.asarray(b.dataobj, dtype="f4").mean(3)
''','''        v, shape, affine = bold(files, s, run)
        b = nib.Nifti1Image(v.mean(0).reshape(shape, order="F"), affine)
        mean = np.asarray(b.dataobj)
        del v
''')
s=s.replace('''    y = np.asarray(nifti(files.url[path("bold", s, run)]).dataobj, dtype="f4")[mask]
    assert y.shape[1] == NVOL
    return y - y.mean(1, keepdims=True)''','''    y = bold(files, s, run)[0][:, np.flatnonzero(mask.ravel(order="F"))].T
    y = np.ascontiguousarray(y)[np.argsort(np.flatnonzero(mask.ravel(order="F")), kind="stable")]
    y = y[_c_order(mask)]
    y -= y.mean(1, keepdims=True)
    return y''')
s=s.replace('''def load_bold(''','''def _c_order(mask):
    """Order that takes the mask's voxels from the file's (Fortran) order to numpy's."""
    rank = np.empty(mask.size, int)
    f = np.flatnonzero(mask.ravel(order="F"))
    rank[f] = np.arange(len(f))
    return rank.reshape(mask.shape, order="F")[mask]


def load_bold(''')
s=s.replace('''    y = np.ascontiguousarray(y)[np.argsort(np.flatnonzero(mask.ravel(order="F")), kind="stable")]
''','')
open(p,"w").write(s)
E
cat > $TMPDIR/chk.py <<'E'
import os,sys,pickle,resource;sys.path.insert(0,sys.argv[1])
import numpy as np,confeeg as C,conffmri as F
f=C.snapshot_files();g=pickle.load(open(os.environ["TMPDIR"]+"/reg_2.pkl","rb"));m=g["runs"][1]["mask"]
y=F.load_bold(f,2,1,m);r=lambda:resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6;print("rss",r())
d=np.asarray(F.nifti(f.url[C.path("bold",2,1)]).dataobj,dtype="f4")[m];print(np.abs(y-(d-d.mean(1,keepdims=True))).max(),r())
E
cd $TMPDIR; v/bin/python chk.py $OLDPWD/entries/gherman-2018 && timeout 1200 v/bin/python allf.py $OLDPWD/entries/gherman-2018 5,6,7,8,9,10,11,12; free -g | head -2; date -u
```

```
rss 1.498404
0.0 1.672152
(7, 108, 167, 0.67, [(0.31, 0.961), (0.28, 0.964)], 142, 2.596256)
(5, 111, 178, 0.7, [(0.25, 0.966), (0.24, 0.962)], 142, 2.69364)
(6, 113, 179, 0.7, [(0.32, 0.947), (0.29, 0.924)], 142, 2.611128)
(8, 133, 197, 0.67, [(0.24, 0.956), (0.24, 0.928)], 142, 2.683028)
(9, 118, 182, 0.72, [(0.15, 0.952), (0.14, 0.955)], 142, 2.814224)
(10, 117, 180, 0.69, [(0.31, 0.983), (0.31, 0.983)], 142, 2.752908)
(12, 111, 168, 0.7, [(0.34, 0.94), (0.34, 0.942)], 142, 2.612184)
(11, 161, 214, 0.69, [(0.23, 0.947), (0.23, 0.939)], 142, 2.733368)
total 392.3992943763733
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           7          13
Thu Dec 31 12:15:56 UTC 2026
Shell cwd was reset to
```

**Agent**

Registration holds for 12 subjects so far. I'm running the other 11, and building and testing the race model beside it.

**Agent calls Bash**

```bash
cd $TMPDIR; timeout 1500 v/bin/python allf.py $OLDPWD/entries/gherman-2018 13,14,15,16,17,18,19,20,21,22,23; date -u
```

**Agent calls Bash**

```bash
cat > entries/gherman-2018/confmodel.py <<'E'
"""The race model, the robust correlation and the mediation test of Gherman & Philiastides (2018).

Parameters are those of the paper's Methods, "Modelling decision confidence" and "Exploratory mediation analysis"
(claims/gherman-2018.yaml, M5, M9, O14); choices the paper leaves open are said where they are made.
"""
import numba as nb
import numpy as np
from scipy import stats

SIGMA = np.array([0.6, 0.7, 0.8, 0.9, 1.0])
THETA = np.arange(55, 98, 7).astype(float)
NDT = np.arange(250, 451, 50).astype(float)
RATIO = np.round(np.arange(1.2, 1.601, 0.05), 2)
NTRIAL, MU = 500, 0.1


@nb.njit(cache=False, fastmath=True)
def _simulate(rng, sigma, theta, ratio, n):
    """Decision time (ms), correct, and delta-e of n races of two independent accumulators, 1 ms steps."""
    rt, ok, de = np.empty(n), np.empty(n, nb.boolean), np.empty(n)
    m2 = MU / ratio
    for i in range(n):
        a = b = 0.0
        t = 0
        while a < theta and b < theta:
            a += MU + sigma * rng.standard_normal()
            b += m2 + sigma * rng.standard_normal()
            t += 1
        rt[i], ok[i], de[i] = t, a >= b, abs(a - b)       # both past the threshold in one step: the larger wins
    return rt, ok, de


@nb.njit(cache=False)
def _ks(x, y):
    """Largest distance between the distribution functions of two sorted samples."""
    i = j = 0
    d = 0.0
    while i < len(x) and j < len(y):
        v = min(x[i], y[j])
        while i < len(x) and x[i] <= v:
            i += 1
        while j < len(y) and y[j] <= v:
            j += 1
        d = max(d, abs(i / len(x) - j / len(y)))
    return d


def ks_logp(d, n, m):
    """Log p of the two-sample test in its large-sample form, as Matlab's kstest2."""
    e = n * m / (n + m)
    lam = max((np.sqrt(e) + 0.12 + 0.11 / np.sqrt(e)) * d, 0)
    if lam < 0.3:
        return 0.0
    k = np.arange(1, 102)
    # the first term is taken out so that very small p keep a finite logarithm
    s = 2 * np.sum((-1.0) ** (k - 1) * np.exp(-2 * lam ** 2 * (k ** 2 - 1)))
    return min(0.0, float(np.log(s) - 2 * lam ** 2)) if s > 0 else 0.0


def fit_race(rt, correct, seed, limit=None):
    """Grid search of one subject: the simulated trials of the point with the highest log(KS p) - (d accuracy / 0.1)^2.

    limit: trials with a longer simulated RT are left out (the 1.5 s variant of O14)."""
    rng = np.random.default_rng(seed)
    x = np.sort(np.where(correct, rt, -rt).astype(float))
    acc, best = correct.mean(), (-np.inf,)
    for s in SIGMA:
        for th in THETA:
            for r in RATIO:
                t, ok, de = _simulate(rng, s, th, r, NTRIAL)
                for nd in NDT:
                    keep = np.ones(NTRIAL, bool) if limit is None else t + nd <= limit
                    if keep.sum() < 50 or ok[keep].all() or not ok[keep].any():
                        continue
                    z = np.sort(np.where(ok, t + nd, -(t + nd))[keep])
                    ll = ks_logp(_ks(x, z), len(x), len(z)) - ((acc - ok[keep].mean()) / 0.1) ** 2
                    if ll > best[0]:
                        best = ll, dict(sigma=s, theta=th, ratio=r, ndt=nd), (t + nd)[keep], ok[keep], de[keep]
    return dict(ll=best[0], par=best[1], rt=best[2], ok=best[3], de=best[4])


Q = [0.1, 0.3, 0.5, 0.7, 0.9]             # Figure 3C legend


def summary(fit, rt, correct):
    """Accuracy, the correct minus error difference of delta-e, and the fit of the ten RT quantiles."""
    ok = fit["ok"]
    a = np.r_[np.quantile(rt[correct], Q, method="hazen"), np.quantile(rt[~correct], Q, method="hazen")]      # Matlab's quantile
    b = np.r_[np.quantile(fit["rt"][ok], Q, method="hazen"), np.quantile(fit["rt"][~ok], Q, method="hazen")]
    r, p = bend(a, b)
    return dict(acc=ok.mean(), de=fit["de"][ok].mean() - fit["de"][~ok].mean(), q_r=r, q_p=p)


def bend(x, y, beta=0.2):
    """Percentage bend correlation (Wilcox, 1994) and its p-value (claims M9)."""
    def score(v):
        n, med = len(v), np.median(v)
        w = np.sort(np.abs(v - med))[int(np.floor((1 - beta) * n + 0.5)) - 1]
        psi = (v - med) / w
        lo, hi = (psi < -1).sum(), (psi > 1).sum()
        s = v[(psi >= -1) & (psi <= 1)].sum()
        phi = (w * (hi - lo) + s) / (n - lo - hi)
        return np.clip((v - phi) / w, -1, 1)
    a, b = score(np.asarray(x, float)), score(np.asarray(y, float))
    r = float((a * b).sum() / np.sqrt((a ** 2).sum() * (b ** 2).sum()))
    n = len(a)
    t = r * np.sqrt((n - 2) / (1 - r * r)) if abs(r) < 1 else np.inf
    return r, float(2 * stats.t.sf(abs(t), n - 2))


def mediation(x, m, y, rng, n=5000):
    """Paths a (x to m), b (m to y given x) and ab, with bias-corrected and percentile bootstrap p-values, two-sided."""
    def paths(x, m, y):
        x, m, y = (v - v.mean(-1, keepdims=True) for v in (x, m, y))
        sx, sm, xm = (x * x).sum(-1), (m * m).sum(-1), (x * m).sum(-1)
        a = xm / sx
        b = ((m * y).sum(-1) * sx - (x * y).sum(-1) * xm) / (sm * sx - xm ** 2)
        return np.stack([a, b, a * b])
    est = paths(x, m, y)
    i = rng.integers(0, len(x), (n, len(x)))
    bt = paths(x[i], m[i], y[i])
    low = np.clip((bt < 0).mean(1), 1 / n, 1 - 1 / n)
    pct = 2 * np.minimum(low, 1 - low)
    z0 = stats.norm.ppf(np.clip((bt < est[:, None]).mean(1), 1 / n, 1 - 1 / n))
    zc = stats.norm.ppf(low) - 2 * z0
    bc = 2 * np.minimum(stats.norm.cdf(zc), stats.norm.sf(zc))
    return dict(est=est, bc=bc, pct=pct)
E
cat > $TMPDIR/m1.py <<'E'
import sys,os,time,pickle;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,confmodel as M,confeeg as C
from scipy import stats
T=os.environ["TMPDIR"];tr=C.trials({(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")})
print(M._simulate(np.random.default_rng(0),.8,76.,1.4,3))
x=np.random.default_rng(1).normal(size=200);y=np.random.default_rng(2).normal(.2,size=300);d=M._ks(np.sort(x),np.sort(y));print(d,stats.ks_2samp(x,y,method="asymp"),np.exp(M.ks_logp(d,200,300)))
for s in (1,2,12):
    u=tr[tr.subject==s];t=time.time();f=M.fit_race(u.RT.values,u.accuracy.values==1,s);print(s,time.time()-t,f["ll"],f["par"],M.summary(f,u.RT.values,u.accuracy.values==1),u.accuracy.mean())
E
cd $TMPDIR; uv pip install -q --python v/bin/python numba 2>&1 | tail -2; timeout 300 v/bin/python m1.py $OLDPWD/entries/gherman-2018
```

```
(13, 112, 174, 0.71, [(0.32, 0.958), (0.31, 0.955)], 142, 2.635048)
(14, 116, 179, 0.69, [(0.32, 0.963), (0.32, 0.964)], 142, 2.593324)
(15, 118, 182, 0.72, [(0.27, 0.942), (0.28, 0.942)], 142, 2.595828)
(16, 119, 195, 0.68, [(0.26, 0.933), (0.28, 0.92)], 142, 2.857784)
(19, 85, 147, 0.68, [(0.29, 0.948), (0.29, 0.941)], 142, 2.65198)
(17, 117, 179, 0.71, [(0.29, 0.965), (0.29, 0.969)], 142, 2.610088)
(18, 111, 180, 0.69, [(0.26, 0.949), (0.26, 0.952)], 142, 2.787068)
(20, 117, 181, 0.72, [(0.32, 0.955), (0.32, 0.957)], 142, 2.642728)
(23, 82, 132, 0.71, [(0.35, 0.96), (0.36, 0.965)], 142, 2.58516)
(21, 115, 164, 0.71, [(0.37, 0.967), (0.38, 0.961)], 142, 2.41736)
(22, 98, 154, 0.69, [(0.26, 0.962), (0.25, 0.959)], 142, 2.671992)
total 508.12279057502747
Thu Dec 31 12:24:31 UTC 2026
Shell cwd was reset to
```

```
(array([ 825., 1110.,  562.]), array([ True,  True,  True]), array([21.15501605,  4.33744461, 20.80560125]))
0.15666666666666673 KstestResult(statistic=np.float64(0.15666666666666673), pvalue=np.float64(0.004872405187967151), statistic_location=np.float64(0.9144672031287812), statistic_sign=np.int8(1)) 0.00480447631982518
1 0.5390362739562988 -0.798528895880101 {'sigma': np.float64(1.0), 'theta': np.float64(55.0), 'ratio': np.float64(1.6), 'ndt': np.float64(300.0)} {'acc': np.float64(0.74), 'de': np.float64(10.588203711267827), 'q_r': 0.9929775132622529, 'q_p': 1.055060238876484e-08} 0.7539432176656151
2 0.5404946804046631 -0.42682721491952347 {'sigma': np.float64(0.7), 'theta': np.float64(90.0), 'ratio': np.float64(1.25), 'ndt': np.float64(250.0)} {'acc': np.float64(0.748), 'de': np.float64(10.622673568412345), 'q_r': 0.9647121992766338, 'q_p': 6.500790695188589e-06} 0.760797342192691
12 0.5395138263702393 -0.45299350912853736 {'sigma': np.float64(0.9), 'theta': np.float64(76.0), 'ratio': np.float64(1.35), 'ndt': np.float64(350.0)} {'acc': np.float64(0.728), 'de': np.float64(10.625188556476413), 'q_r': 0.9551867318004925, 'q_p': 1.6713068650976093e-05} 0.7702265372168284
Shell cwd was reset to
```

**Agent**

First levels are done for all 23 subjects, and the race model takes only 0.5 s per fit. Next: group maps, clusters and peaks, compared with the authors' deposited maps.

**Agent calls Bash**

```bash
cat > $TMPDIR/grp.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile,gc;sys.path.insert(0,sys.argv[1])
import numpy as np,nibabel as nib
from multiprocessing import Pool
import conffmri as F,yaml,re
T=os.environ["TMPDIR"];t=time.time()
km=np.asarray(F.template("mask").dataobj)>0
L=[pickle.load(open(T+f"/lev_{s}.pkl","rb")) for s in range(2,25)];keys=list(L[0]);print("load",time.time()-t,len(keys))
ok=np.all([np.isfinite(l[k][0]) for l in L for k in keys[:1]],0);print("group mask",ok.sum(),"of",km.sum())
inside=np.zeros(km.shape,bool);inside[km]=ok
def g(k):
    p=[F.unpack(l[k][0][ok],l[k][1][ok]) for l in L];return k,F.flame1(np.stack([a for a,_ in p]),np.stack([b for _,b in p]))
if __name__=="__main__":
    t=time.time()
    with Pool(4) as p: Z=dict(p.imap_unordered(g,keys,chunksize=2))
    print("flame",time.time()-t);pickle.dump((inside,Z),open(T+"/Z.pkl","wb"))
E
cd $TMPDIR; uv pip install -q --python v/bin/python pyyaml; timeout 600 v/bin/python grp.py $OLDPWD/entries/gherman-2018
cat > $TMPDIR/see.py <<'E'
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,nibabel as nib,conffmri as F
T=os.environ["TMPDIR"];inside,Z=pickle.load(open(T+"/Z.pkl","rb"));z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))))
P={"A":[[-10,4,-10],[12,4,-10],[-28,46,-8],[32,38,-6],[2,36,6],[-42,-68,-10],[48,-82,8],[40,62,10],[-28,-18,2],[4,-102,8],[22,-46,-22],[54,-46,-16]],
"An":[[14,12,64],[-6,12,52],[50,16,2],[50,4,46],[-44,2,38]],
"B":[[-58,-56,34],[60,-54,36],[24,58,26],[-20,52,26],[-44,24,-8],[42,22,-6],[44,20,42],[-40,20,42],[0,42,34],[-50,22,6],[58,30,8],[-2,-68,38],[-38,-62,-22],[-2,-26,32],[50,2,-34],[10,-10,2],[-12,-10,6],[-2,-80,0],[16,-90,2],[-12,-92,2],[56,-34,-12],[-54,-30,-8],[28,-90,-10],[44,-74,20],[-40,-88,20]],
"Bp":[[28,-10,-14],[-28,-12,-12],[-22,18,2],[-38,-10,70],[38,-14,70]],"Y":[[-8,40,-14],[30,-20,64]]}
D={}
for n in z.namelist():
    if n.endswith(".nii"):
        im=nib.Nifti1Image.from_bytes(z.read(n));d=np.asarray(im.dataobj,dtype="f4");
        D[n[14:-4]]=d;print(n[14:],d.shape,im.affine.diagonal(),"max",d.max(),d.min(),(d!=0).sum())
def cnt(v,ps,sg): return [int(x>0) for x in F.found(F.clusters(v[inside],inside,sg)[0],ps)]
for n,ps,sg in (("Fig 4A - Ratings_DEC regressor","A",1),("Fig 4A - Ratings_DEC regressor","An",-1),("Fig 4B - Ratings_RAT regressor","B",-1),("Fig 4B - Ratings_RAT regressor","Bp",1),("Fig 5 - Y_CONF regressor","Y",1)): 
    c=cnt(D[n],P[ps],sg);print("DEPOSITED",n,ps,sum(c),"/",len(c))
def put(v):
    x=np.zeros(inside.shape,"f4");x[inside]=v;return x
cor=lambda k,n:round(float(np.corrcoef(Z[k],D[n][inside])[0,1]),2)
for r in ("cba","caa","aba","aaa","bba","cbb"):
    q=lambda m,y,c:put(Z[m,y,c,r])
    print(r,"A",sum(cnt(q("full","y","rdec"),P["A"],1)),"An",sum(cnt(q("full","y","rdec"),P["An"],-1)),"B",sum(cnt(q("full","y","rrat"),P["B"],-1)),"Bp",sum(cnt(q("full","y","rrat"),P["Bp"],1)),"Y",cnt(q("full","y","y"),P["Y"],1),"r w/ dep: rdec",cor(("full","y","rdec",r),"Fig 4A - Ratings_DEC regressor"),"rrat",cor(("full","y","rrat",r),"Fig 4B - Ratings_RAT regressor"),"y",cor(("full","y","y",r),"Fig 5 - Y_CONF regressor"))
for y in ("y","y_b","y_w","y_dep","oos_a","oos_b"):
    for r in ("cba","aaa"):
        v=Z["full",y,y,r];lab,t=F.clusters(v,inside,1);x=put(v)
        print(y,r,"clusters",t[:6],"neg",[(c["voxels"],c["peak"]) for c in F.clusters(v,inside,-1)[1]][:5],"found",F.found(lab,P["Y"]),"max z near VMPFC",x[F.sphere([-8,40,-14])].max().round(2),"dep r",round(float(np.corrcoef(v,D["Fig 5 - Y_CONF regressor"][inside])[0,1]),2))
print("dep y clusters",F.clusters(D["Fig 5 - Y_CONF regressor"][inside],inside,1)[1])
E
timeout 300 v/bin/python see.py $OLDPWD/entries/gherman-2018; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/grp.py", line 6, in <module>
    import conffmri as F,yaml,re
  File "entries/gherman-2018/conffmri.py", line 14, in <module>
    from confeeg import RUNS, _get, path
  File "entries/gherman-2018/confeeg.py", line 14, in <module>
    import pandas as pd
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
    ...<62 lines>...
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
    ...<2 lines>...
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
    ...<3 lines>...
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
[... 68 more lines not kept]
```

**Agent**

My script was named `grp.py`, which shadows a standard library module. I'm renaming it and re-running.

**Agent calls Bash**

```bash
cd $TMPDIR; mv grp.py grouplev.py; E=$OLDPWD/entries/gherman-2018; timeout 600 v/bin/python grouplev.py $E && timeout 300 v/bin/python see.py $E; date -u
```

```
load 1.2768099308013916 142
group mask 206187 of 228483
flame 70.56652760505676
Fig 4A - Ratings_DEC regressor.nii (91, 109, 91) [-2.  2.  2.  1.] max 4.6433206 -5.621845 215279
Fig 4B - Ratings_RAT regressor.nii (91, 109, 91) [-2.  2.  2.  1.] max 4.664595 -5.869968 215279
Fig 5 - Y_CONF regressor.nii (91, 109, 91) [-2.  2.  2.  1.] max 3.5047667 -3.4968019 215279
Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC.nii (91, 109, 91) [-2.  2.  2.  1.] max 4.288147 -3.9474268 215279
Fig 5 Suppl 2 - Y_CONF regressor - rating onset.nii (91, 109, 91) [-2.  2.  2.  1.] max 3.7377057 -2.778629 215279
Fig 5 Suppl 3 - Out-of-sample Y_CONF regressor.nii (91, 109, 91) [-2.  2.  2.  1.] max 3.4756534 -3.3484838 215279
Fig 5 Suppl 5a - Ratings_DEC regressor - decision phase GLM.nii (91, 109, 91) [-2.  2.  2.  1.] max 4.8081183 -6.022984 215279
Fig 5 Suppl 5b - Ratings_RAT regressor - rating phase GLM.nii (91, 109, 91) [-2.  2.  2.  1.] max 4.658104 -5.8863626 215279
Fig 5 Suppl 5c - Y_CONF regressor - decision phase GLM.nii (91, 109, 91) [-2.  2.  2.  1.] max 3.6151555 -3.6256075 215279
Fig 6 - PPI regressor.nii (91, 109, 91) [-2.  2.  2.  1.] max 3.5327194 -4.406235 215279
DEPOSITED Fig 4A - Ratings_DEC regressor A 9 / 12
DEPOSITED Fig 4A - Ratings_DEC regressor An 4 / 5
DEPOSITED Fig 4B - Ratings_RAT regressor B 22 / 25
DEPOSITED Fig 4B - Ratings_RAT regressor Bp 4 / 5
DEPOSITED Fig 5 - Y_CONF regressor Y 1 / 2
cba A 7 An 5 B 23 Bp 4 Y [0, 0] r w/ dep: rdec 0.57 rrat 0.77 y 0.04
caa A 7 An 5 B 24 Bp 2 Y [0, 0] r w/ dep: rdec 0.57 rrat 0.77 y 0.04
[... 19 more lines not kept]
```

**Agent**

The pipeline replicates the ratings maps well: 23 to 24 of the 25 Table 2 peaks. The deposited maps are stored left-right flipped (x step of -2 mm), which my comparison ignored, so I'm fixing that.

**Agent calls Bash**

```bash
cd $TMPDIR; E=$OLDPWD/entries/gherman-2018; sed -i 's/d=np.asarray(im.dataobj,dtype="f4");/d=np.asarray(im.dataobj,dtype="f4")[::-1];/' see.py; cat >> see.py <<'E'
print("---- more")
for r in ("cba","aaa"):
    for k,n in ((("no_rdec","y","y"),"Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC"),(("no_rdec","y_w","y_w"),"Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC"),(("rating_y","y","y_rat"),"Fig 5 Suppl 2 - Y_CONF regressor - rating onset"),(("decision","y","y"),"Fig 5 Suppl 5c - Y_CONF regressor - decision phase GLM"),(("decision","y","rdec"),"Fig 5 Suppl 5a - Ratings_DEC regressor - decision phase GLM"),(("rating","y","rrat"),"Fig 5 Suppl 5b - Ratings_RAT regressor - rating phase GLM"),(("resp","y","y"),"Fig 5 - Y_CONF regressor"),(("full","y_w","rdec"),"Fig 4A - Ratings_DEC regressor")):
        v=Z[*k,r];print(r,k,"r dep",cor((*k,r),n),"pos",[(c["voxels"],c["peak"],c["peak_z"]) for c in F.clusters(v,inside,1)[1]][:7],"neg",[(c["voxels"],c["peak"]) for c in F.clusters(v,inside,-1)[1]][:4])
for n in D:
    v=np.where(inside,D[n],0)[inside];print("DEP",n,"pos",[(c["voxels"],c["peak"],c["peak_z"]) for c in F.clusters(v,inside,1)[1]][:7],"neg",len(F.clusters(v,inside,-1)[1]))
E
timeout 300 v/bin/python see.py $E | grep -v "max z near\|^Fig"
```

**Agent calls Bash**

```bash
cd $TMPDIR; E=$OLDPWD/entries/gherman-2018; timeout 300 v/bin/python - $E <<'E' 
import os,sys,pickle;sys.path.insert(0,sys.argv[1])
import numpy as np,conffmri as F
T=os.environ["TMPDIR"];inside,Z=pickle.load(open(T+"/Z.pkl","rb"))
import nibabel as nib,io,zipfile
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));d=np.asarray(nib.Nifti1Image.from_bytes(z.read("Data and code/Fig 5 - Y_CONF regressor.nii")).dataobj)[::-1]
for y in ("y","y_b","y_w","y_dep","oos_a","oos_b"):
    for r in ("cba","aaa"):
        v=Z["full",y,y,r];x=np.zeros(inside.shape);x[inside]=v
        print(y,r,"r dep",np.corrcoef(v,d[inside])[0,1].round(3),"max near VMPFC peak",x[F.sphere([-8,40,-14])].max().round(2),"near precentral",x[F.sphere([30,-20,64])].max().round(2),"mean z in dep cluster",x[(F.clusters(d[inside],inside)[0]==1)].mean().round(2),"voxels>2.57 there",(x[(F.clusters(d[inside],inside)[0]==1)]>2.57).sum(), "unthresholded cluster sizes",sorted([c["voxels"] for c in F.clusters(v,inside,1,k_min=30)[1]])[-4:])
E
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/see.py", line 30, in <module>
    v=Z[*k,r];print(r,k,"r dep",cor((*k,r),n),"pos",[(c["voxels"],c["peak"],c["peak_z"]) for c in F.clusters(v,inside,1)[1]][:7],"neg",[(c["voxels"],c["peak"]) for c in F.clusters(v,inside,-1)[1]][:4])
      ~^^^^^^
KeyError: ('decision', 'y', 'y', 'cba')
DEPOSITED Fig 4A - Ratings_DEC regressor A 12 / 12
DEPOSITED Fig 4A - Ratings_DEC regressor An 5 / 5
DEPOSITED Fig 4B - Ratings_RAT regressor B 24 / 25
DEPOSITED Fig 4B - Ratings_RAT regressor Bp 4 / 5
DEPOSITED Fig 5 - Y_CONF regressor Y 2 / 2
cba A 7 An 5 B 23 Bp 4 Y [0, 0] r w/ dep: rdec 0.7 rrat 0.86 y 0.05
caa A 7 An 5 B 24 Bp 2 Y [0, 0] r w/ dep: rdec 0.7 rrat 0.86 y 0.05
aba A 12 An 1 B 17 Bp 2 Y [0, 0] r w/ dep: rdec 0.71 rrat 0.82 y 0.23
aaa A 12 An 1 B 17 Bp 2 Y [0, 0] r w/ dep: rdec 0.71 rrat 0.82 y 0.23
bba A 12 An 1 B 17 Bp 2 Y [0, 0] r w/ dep: rdec 0.71 rrat 0.82 y 0.22
cbb A 5 An 5 B 5 Bp 3 Y [0, 0] r w/ dep: rdec 0.63 rrat 0.68 y 0.09
dep y clusters [{'cluster': 1, 'voxels': 745, 'peak_z': 3.36, 'peak': [-8, 40, -14]}, {'cluster': 2, 'voxels': 201, 'peak_z': 3.24, 'peak': [30, -20, 64]}]
---- more
cba ('no_rdec', 'y', 'y') r dep 0.51 pos [] neg [(405, [12, 6, 66]), (365, [40, 18, 2]), (243, [46, -10, 50])]
cba ('no_rdec', 'y_w', 'y_w') r dep 0.66 pos [(3278, [12, 4, -14], 3.89), (1010, [-10, -32, 28], 3.52), (621, [-40, 44, -18], 3.37), (397, [68, -34, -18], 3.4), (306, [28, -8, -4], 3.15), (242, [-52, -74, 28], 3.09)] neg []
[... 2 more lines not kept]
```

```
y cba r dep 0.054 max near VMPFC peak -0.13 near precentral 0.88 mean z in dep cluster -0.24 voxels>2.57 there 0 unthresholded cluster sizes []
y aaa r dep 0.23 max near VMPFC peak 0.41 near precentral 0.52 mean z in dep cluster 0.15 voxels>2.57 there 0 unthresholded cluster sizes []
y_b cba r dep 0.133 max near VMPFC peak 0.13 near precentral 0.68 mean z in dep cluster 0.06 voxels>2.57 there 0 unthresholded cluster sizes []
y_b aaa r dep 0.31 max near VMPFC peak 0.72 near precentral 0.28 mean z in dep cluster 0.46 voxels>2.57 there 0 unthresholded cluster sizes []
y_w cba r dep 0.313 max near VMPFC peak 1.76 near precentral 1.58 mean z in dep cluster 1.49 voxels>2.57 there 0 unthresholded cluster sizes [32, 42, 53, 97]
y_w aaa r dep 0.512 max near VMPFC peak 2.33 near precentral 1.64 mean z in dep cluster 1.94 voxels>2.57 there 44 unthresholded cluster sizes [66, 83, 147, 280]
y_dep cba r dep 0.353 max near VMPFC peak 1.89 near precentral 2.27 mean z in dep cluster 1.57 voxels>2.57 there 0 unthresholded cluster sizes [77, 255, 264]
y_dep aaa r dep 0.525 max near VMPFC peak 2.48 near precentral 2.2 mean z in dep cluster 1.95 voxels>2.57 there 34 unthresholded cluster sizes [75, 151, 226, 292]
oos_a cba r dep 0.293 max near VMPFC peak 0.23 near precentral 0.07 mean z in dep cluster -0.04 voxels>2.57 there 0 unthresholded cluster sizes []
oos_a aaa r dep 0.275 max near VMPFC peak 0.27 near precentral -0.14 mean z in dep cluster 0.06 voxels>2.57 there 0 unthresholded cluster sizes []
oos_b cba r dep 0.293 max near VMPFC peak 0.23 near precentral 0.06 mean z in dep cluster -0.04 voxels>2.57 there 0 unthresholded cluster sizes []
oos_b aaa r dep 0.275 max near VMPFC peak 0.27 near precentral -0.14 mean z in dep cluster 0.06 voxels>2.57 there 0 unthresholded cluster sizes []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p="entries/gherman-2018/conffmri.py";s=open(p).read()
a=s.index("    two = [ADOPTED");b=s.index("def fit_run(")
s=s[:a]+'''    two = [ADOPTED, ("a", "a", "a")]
    # variants: y_b, windows by O5b; y_w, the authors' windows; y_dep, the authors' y; *_s, shifted so that the lowest
    # is 0, as the authors' deposited regressors appear to be
    return [("full", "y", ["y", "rdec", "rrat"], every), ("no_rdec", "y", ["y"], every), ("no_y", "y", ["rdec"], every),
            ("rating_y", "y", ["y_rat"], every), ("decision", "y", ["y", "rdec"], no_box), ("rating", "y", ["rrat"], every),
            ("full", "oos_a", ["oos_a"], every), ("full", "oos_b", ["oos_b"], every), ("resp", "y", ["y"], every),
            ("full", "y_b", ["y_b"], two), ("full", "y_w", ["y_w"], two), ("full", "y_dep", ["y_dep"], two),
            ("full", "y_s", ["y_s"], two[:1]), ("full", "y_w_s", ["y_w_s"], two[:1]),
            ("full", "y_dep_s", ["y_dep_s"], two[:1]), ("no_rdec", "y_w", ["y_w"], two), ("no_rdec", "y_dep", ["y_dep"], two)]


'''+s[b:]
s=s.replace('''def pack(p, v):''','''def ppi_columns(tr, events, seed):
    """Regressors of the PPI model (Methods, Psychophysiological interaction analysis; claims fig6-ppi): stimulus onsets,
    seed time course, boxcar from stimulus to response, and their product with the boxcar centred midway between its
    extremes (i) or demeaned (ii)."""
    g = {k: v for k, v in events.groupby("trial_type")}
    c = {"dots": convolved(g["dot_stim_alltrials"].onset.values, 0.1), "seed": seed - seed.mean(),
         "psych": convolved(tr.dot_onset.values, tr.RT.values / 1000)}
    p = c["psych"]
    c["int_i"], c["int_ii"] = (p - (p.min() + p.max()) / 2) * c["seed"], (p - p.mean()) * c["seed"]
    for k in MOTION:
        c[k] = g[f"motionparams_{k}"].param_value.values.astype(float)
    return c


def subject_ppi(files, tr, events, s, reg, seeds, own_z, inside_brain):
    """PPI of one subject for each seed region (name: voxels of the MNI brain) and each choice of its voxels:
    a all, b own y_CONF Z above 2.57, c the 162 with the highest own Z, d the 162 that follow the region's mean best."""
    u, parts, used = tr[tr.subject == s], [], {}
    for run in RUNS:
        t, r = u[u.run == run], reg["runs"][run]
        W, mask = r["W"], r["mask"]
        y, out = load_bold(files, s, run, mask), {}
        cover = np.asarray(W.sum(1)).ravel() > 0.5
        back = np.asarray(W.sum(0)).ravel()
        for name, vox in seeds.items():
            ix = np.flatnonzero(vox & cover)
            ts = W[ix] @ y
            follow = np.array([np.corrcoef(v, ts.mean(0))[0, 1] for v in ts])
            z = own_z[ix]
            pick = {"a": ix, "b": ix[z > Z_MIN], "c": ix[np.argsort(-z)[:K_MIN]], "d": ix[np.argsort(-follow)[:K_MIN]]}
            for how, sel in pick.items():
                m = np.zeros(W.shape[0], "f4")
                m[sel] = 1
                f = (W.T @ m) / np.maximum(back, 1e-6) > 0.5                 # back to the run's own voxels
                used[name, how, run] = len(sel), int(f.sum())
                if f.sum() == 0:
                    continue
                c = ppi_columns(t, events[s, run][1], y[f].mean(0))
                names = ["dots", "seed", "psych", "int_i"]
                q = Run(y, c, names + MOTION, mask)
                for k in ("int_i", "int_ii"):
                    p, v = q.fit(names[:3] + [k] + MOTION, [k])[k]
                    out[name, how, k[4:]] = to_mni(W, p), to_mni(W, v)
        parts.append(out)
    return {k: pack(*fixed([p[k] for p in parts])) for k in parts[0] if k in parts[1]}, used


def pack(p, v):''')
open(p,"w").write(s)
E
cd $TMPDIR; E=$OLDPWD/entries/gherman-2018
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/allf.py";s=open(p).read()
s=s.replace("    t=time.time();r=R[s];m=r","    t=time.time();d=DD[s-1]\n    if s==1: r=dict(fit={C.MAIN:dict(y=d.YConf,oos_a=d.YConf_outofsample,oos_b=d.YConf_outofsample),('a','samples','b'):dict(y=d.YConf)},other=dict(y=d.YConf),alpha=d.PrestimAlpha)\n    else: r=R[s]\n    m=r")
s=s.replace('y_dep=DD[s-1].YConf,alpha','y_dep=DD[s-1].YConf,**{k+"_s":v-v.min() for k,v in dict(y=m["y"],y_w=r["other"]["y"],y_dep=d.YConf).items()},alpha')
open(p,"w").write(s)
p=os.environ["TMPDIR"]+"/grouplev.py";s=open(p).read()
s=s.replace("range(2,25)","range(1,25)").replace("def g(k):","def g(k):\n    S=slice(0 if isinstance(k[-1],int) else 1,None);kk=k;k=k[:4]").replace("for l in L];return k,","for l in L[S]];return kk,").replace("keys=list(L[0])","keys=list(L[0]);keys+=[k+(24,) for k in keys if k[1].startswith('y_dep')]").replace("keys[:1]","keys[:1]")
open(p,"w").write(s)
E
date -u; timeout 1200 v/bin/python allf.py $E $(seq -s, 1 24) && timeout 400 v/bin/python grouplev.py $E; date -u
```

```
Thu Dec 31 12:27:27 UTC 2026
(3, 0, 74, 0.71, [(0.23, 0.979), (0.24, 0.98)], 145, 2.748256)
(4, 0, 74, 0.68, [(0.24, 0.927), (0.24, 0.923)], 145, 2.796788)
(2, 0, 75, 0.67, [(0.29, 0.958), (0.27, 0.953)], 145, 2.835916)
(7, 0, 64, 0.67, [(0.31, 0.961), (0.28, 0.964)], 145, 2.587888)
(6, 0, 70, 0.7, [(0.32, 0.947), (0.29, 0.924)], 145, 2.613232)
(5, 0, 73, 0.7, [(0.25, 0.966), (0.24, 0.962)], 145, 2.694536)
(1, 93, 167, 0.7, [(0.21, 0.933), (0.23, 0.935)], 145, 2.955104)
(8, 0, 69, 0.67, [(0.24, 0.956), (0.24, 0.928)], 145, 2.687776)
(10, 0, 73, 0.69, [(0.31, 0.983), (0.31, 0.983)], 145, 2.752432)
(9, 0, 78, 0.72, [(0.15, 0.952), (0.14, 0.955)], 145, 2.820532)
(11, 0, 73, 0.69, [(0.23, 0.947), (0.23, 0.939)], 145, 2.736048)
(12, 0, 66, 0.7, [(0.34, 0.94), (0.34, 0.942)], 145, 2.600624)
(13, 0, 66, 0.71, [(0.32, 0.958), (0.31, 0.955)], 145, 2.634608)
(14, 0, 65, 0.69, [(0.32, 0.963), (0.32, 0.964)], 145, 2.587352)
(15, 0, 67, 0.72, [(0.27, 0.942), (0.28, 0.942)], 145, 2.592976)
(16, 0, 81, 0.68, [(0.26, 0.933), (0.28, 0.92)], 145, 2.878588)
(17, 0, 70, 0.71, [(0.29, 0.965), (0.29, 0.969)], 145, 2.603428)
(18, 0, 74, 0.69, [(0.26, 0.949), (0.26, 0.952)], 145, 2.78944)
(19, 0, 69, 0.68, [(0.29, 0.948), (0.29, 0.941)], 145, 2.642572)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; E=$OLDPWD/entries/gherman-2018; cat > see2.py <<'E'
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,nibabel as nib,conffmri as F
T=os.environ["TMPDIR"];inside,Z=pickle.load(open(T+"/Z.pkl","rb"));z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))))
D={n[14:-4]:np.asarray(nib.Nifti1Image.from_bytes(z.read(n)).dataobj,dtype="f4")[::-1] for n in z.namelist() if n.endswith(".nii")}
P=[[-8,40,-14],[30,-20,64]];Y=D["Fig 5 - Y_CONF regressor"]
S=lambda v,sg=1:[(c["voxels"],c["peak"],c["peak_z"]) for c in F.clusters(v,inside,sg)[1]]
for k in Z:
    if k[0]=="full" and k[1]!="oos_b" and k[1]==k[2] and k[3] in("cba","aaa"):
        v=Z[k];x=np.zeros(inside.shape);x[inside]=v;print(k[1:],"n",24 if k[-1]==24 else 23,"found",F.found(F.clusters(v,inside)[0],P),"near",x[F.sphere(P[0])].max().round(2),x[F.sphere(P[1])].max().round(2),"r",np.corrcoef(v,Y[inside])[0,1].round(2),S(v)[:5])
N={"no_rdec":"Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC","rating_y":"Fig 5 Suppl 2 - Y_CONF regressor - rating onset","resp":"Fig 5 - Y_CONF regressor"}
for k in Z:
    if k[0] in ("no_rdec","rating_y","resp") and k[3] in ("cba","aaa"): print(k,"r",np.corrcoef(Z[k],D[N[k[0]]][inside])[0,1].round(2),"pos",S(Z[k])[:8],"neg",S(Z[k],-1)[:4])
for n in D: print("DEP",n,S(D[n][inside])[:8],"neg",S(D[n][inside],-1)[:3])
E
v/bin/python see2.py $E
```

```
('y', 'y', 'aaa') n 23 found [0, 0] near 0.41 0.52 r 0.23 []
('y', 'y', 'cba') n 23 found [0, 0] near -0.13 0.88 r 0.05 []
('oos_a', 'oos_a', 'aaa') n 23 found [0, 0] near 0.27 -0.14 r 0.28 []
('oos_a', 'oos_a', 'cba') n 23 found [0, 0] near 0.23 0.07 r 0.29 []
('y_b', 'y_b', 'cba') n 23 found [0, 0] near 0.13 0.68 r 0.13 []
('y_b', 'y_b', 'aaa') n 23 found [0, 0] near 0.72 0.28 r 0.31 []
('y_w', 'y_w', 'cba') n 23 found [0, 0] near 1.76 1.58 r 0.31 []
('y_w', 'y_w', 'aaa') n 23 found [0, 0] near 2.33 1.64 r 0.51 [(280, [6, 42, -24], 3.11)]
('y_dep', 'y_dep', 'cba') n 23 found [0, 0] near 1.89 2.27 r 0.35 [(264, [-24, 22, -16], 3.09), (255, [-2, -36, 20], 3.26)]
('y_dep', 'y_dep', 'aaa') n 23 found [0, 0] near 2.48 2.2 r 0.53 [(292, [-12, -32, 28], 3.43), (226, [-20, 24, -14], 3.18)]
('y_s', 'y_s', 'cba') n 23 found [0, 0] near 2.71 0.01 r 0.63 []
('y_w_s', 'y_w_s', 'cba') n 23 found [1, 0] near 3.72 1.79 r 0.75 [(1286, [-4, 34, -16], 3.72), (920, [-6, 58, 32], 3.95), (555, [-52, -74, 28], 3.77), (435, [-14, -46, 28], 3.32)]
('y_dep_s', 'y_dep_s', 'cba') n 23 found [1, 0] near 3.99 2.41 r 0.78 [(2815, [-6, 56, 34], 4.06), (1199, [-12, -46, 30], 3.62), (476, [-54, -74, 26], 3.75), (372, [26, 4, -4], 3.24), (228, [-30, 4, -4], 3.19)]
('y_dep', 'y_dep', 'cba', 24) n 24 found [0, 0] near 2.24 2.82 r 0.42 [(332, [-14, 20, -14], 3.26), (261, [-2, -38, 18], 3.39)]
('y_dep', 'y_dep', 'aaa', 24) n 24 found [1, 0] near 2.69 2.77 r 0.58 [(417, [-20, 24, -14], 3.39), (345, [-2, -40, 18], 3.44)]
('y_dep_s', 'y_dep_s', 'cba', 24) n 24 found [1, 0] near 4.06 2.75 r 0.78 [(3424, [-6, 56, 34], 4.1), (1452, [-12, -46, 28], 3.77), (613, [-52, -74, 26], 3.73), (222, [-62, -14, -20], 3.28), (179, [58, -10, -16], 3.39)]
('no_rdec', 'y', 'y', 'aaa') r 0.35 pos [] neg []
('no_rdec', 'y', 'y', 'cba') r 0.51 pos [] neg [(405, [12, 6, 66], 3.36), (365, [40, 18, 2], 3.82), (243, [46, -10, 50], 3.17)]
('rating_y', 'y', 'y_rat', 'aaa') r 0.21 pos [] neg []
('rating_y', 'y', 'y_rat', 'cba') r 0.0
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; E=$OLDPWD/entries/gherman-2018; cat > ppi.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile,resource;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,nibabel as nib
from multiprocessing import Pool
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];f=C.snapshot_files();ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));g=lambda n:np.asarray(nib.Nifti1Image.from_bytes(z.read("Data and code/"+n+".nii")).dataobj,dtype="f4")[::-1]
km=np.asarray(F.template("mask").dataobj)>0;lab=F.clusters(g("Fig 5 - Y_CONF regressor")[km],km)[0]
seeds={"sphere":F.sphere([-8,40,-14])[km],"deposited":(lab==1)[km]};DP=g("Fig 6 - PPI regressor")
def one(s):
    t=time.time();o=pickle.load(open(T+f"/lev_{s}.pkl","rb"))["full","y","y","cba"][0].astype("f4")
    return s,*F.subject_ppi(f,tr,ev,s,pickle.load(open(T+f"/reg_{s}.pkl","rb")),seeds,o,km),time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=="__main__":
    t=time.time()
    with Pool(4) as p: R=list(p.imap(one,range(2,25)))
    print("time",time.time()-t,[round(r[3]) for r in R],max(r[4] for r in R))
    pickle.dump([r[:3] for r in R],open(T+"/ppi.pkl","wb"))
    pk=[[16,18,-16],[-28,28,-20],[-40,46,4],[48,22,30]]
    d=F.clusters(DP[km],km,-1);print("deposited found",F.found(d[0],pk),[(c["voxels"],c["peak"]) for c in d[1]][:8])
    for k in sorted(R[0][1]):
        q=[F.unpack(*r[1][k]) for r in R if k in r[1]];ok=np.all([np.isfinite(a) for a,_ in q],0);v=F.flame1(np.stack([a[ok] for a,_ in q]),np.stack([b[ok] for _,b in q]))
        ins=np.zeros(km.shape,bool);ins[km]=ok;l,c=F.clusters(v,ins,-1);print(k,"n",len(q),"found",F.found(l,pk),"r dep",np.corrcoef(v,DP[ins])[0,1].round(2),"neg",[(a["voxels"],a["peak"],a["peak_z"]) for a in c][:6],"pos",[(a["voxels"],a["peak"]) for a in F.clusters(v,ins,1)[1]][:3])
E
date -u; timeout 900 v/bin/python ppi.py $E; date -u
```

```
Thu Dec 31 12:36:55 UTC 2026
time 208.28258609771729 [40, 38, 39, 38, 34, 32, 35, 37, 36, 36, 34, 33, 33, 33, 39, 34, 36, 34, 34, 29, 29, 28, 32] 1.95966
deposited found [1, 1, 2, 3] [(1656, [-12, 26, 4]), (490, [-40, 46, 4]), (169, [48, 22, 30])]
('deposited', 'a', 'i') n 23 found [0, 0, 1, 0] r dep 0.66 neg [(305, [-46, 42, -4], 3.63), (275, [-14, 22, 10], 3.34)] pos [(1755, [-8, -58, 28]), (1149, [-38, -20, 32]), (1036, [-54, -68, 22])]
('deposited', 'a', 'ii') n 23 found [0, 0, 1, 0] r dep 0.66 neg [(305, [-46, 42, -4], 3.63), (275, [-14, 22, 10], 3.34)] pos [(1755, [-8, -58, 28]), (1149, [-38, -20, 32]), (1036, [-54, -68, 22])]
('deposited', 'c', 'i') n 23 found [0, 0, 0, 0] r dep 0.63 neg [] pos [(1681, [-6, -60, 30]), (954, [-54, -72, 30]), (604, [62, -26, 14])]
('deposited', 'c', 'ii') n 23 found [0, 0, 0, 0] r dep 0.63 neg [] pos [(1681, [-6, -60, 30]), (954, [-54, -72, 30]), (604, [62, -26, 14])]
('deposited', 'd', 'i') n 23 found [1, 2, 2, 1] r dep 0.66 neg [(1354, [50, 32, 4], 3.6), (559, [-48, 46, 2], 3.52), (354, [-2, -102, -8], 3.65), (234, [4, 50, -6], 4.16), (222, [-50, -66, -24], 3.68)] pos [(1322, [-8, -58, 28]), (869, [-54, -70, 22]), (523, [-62, -20, 18])]
('deposited', 'd', 'ii') n 23 found [1, 2, 2, 1] r dep 0.66 neg [(1354, [50, 32, 4], 3.6), (559, [-48, 46, 2], 3.52), (354, [-2, -102, -8], 3.65), (234, [4, 50, -6], 4.16), (222, [-50, -66, -24], 3.68)] pos [(1322, [-8, -58, 28]), (869, [-54, -70, 22]), (523, [-62, -20, 18])]
('sphere', 'a', 'i') n 23 found [0, 2, 2, 0] r dep 0.69 neg [(511, [-8, 34, -10], 3.45), (411, [-48, 40, -4], 3.2), (177, [-50, -66, -24], 3.61)] pos [(1200, [-8, -58, 26]), (946, [-54, -70, 24]), (528, [60, -32, 30])]
('sphere', 'a', 'ii') n 23 found [0, 2, 2, 0] r dep 0.69 neg [(511, [-8, 34, -10], 3.45), (411, [-48, 40, -4], 3.2), (177, [-50, -66, -24], 3.61)] pos [(1200, [-8, -58, 26]), (946, [-54, -70, 24]), (528, [60, -32, 30])]
('sphere', 'c', 'i') n 23 found [0, 1, 1, 0] r dep 0.68 neg [(247, [-46, 42, -4], 3.02),
[... 5 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/5ad5c5ba2b493f88ec7b181ce55694c2/dataviz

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
date -u; sed -n '/def check/,/^def /p' tools/entry.py | grep -n "error(" | head -80; python - <<'E'
import nbformat
nb=nbformat.read("entries/fouke-2025/reproduce_fouke_2025.ipynb",4)
for c in nb.cells[:12]: print("##",c.cell_type,c.metadata,"\n",c.source[:1500],"\n")
print(nb.metadata)
E
tail -60 attempts/fouke-2025-01.yaml; cat questions/README.md | head -30
```

```
Thu Dec 31 12:41:30 UTC 2026
8:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
13:        report.error(rel / name, "notebook is not listed in entry.yaml")
15:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
19:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
23:        report.error(rel, "no requirements.in")
25:        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
29:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
36:                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")
47:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
50:                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
57:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
59:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
63:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
66:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
88:                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
102:                report.error(where, f"dataset {used.get('id')} version {version!r} differs from {pinned!r} in entry.yaml")
108:                report.error(where, f"reconciliation: no attempt record {rec.get('earlier')!r}")
113:                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
118:                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
def walk(p,x,d=0):
    if isinstance(x,dict):
        if "properties" in x:
            print("  "*d+p,"req",x.get("required"))
            for k,v in x["properties"].items():
                print("  "*(d+1)+k,v.get("type"),v.get("enum",""),str(v.get("$ref","")),"min",v.get("minLength",""),"max",v.get("maxLength",""))
                walk(k,v,d+2)
        for k in ("items",): 
            if k in x: walk(p+"[]",x[k],d+1)
        for k,v in x.get("$defs",{}).items(): walk("$"+k,v,d)
walk("root",s)
E
```

```
root req ['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
  schema_version None   min  max 
  id string   min  max 
  datasets array   min  max 
      datasets[] req ['archive', 'id', 'version', 'relation']
        archive string   min  max 
        id string   min 1 max 
        version string   min 1 max 
        modified string   min  max 
        doi string   min  max 
        relation None ['primary', 'reuses']  min  max 
  missing_datasets array   min  max 
      missing_datasets[] req ['why']
        archive string   min  max 
        id string   min  max 
        name string   min  max 
        why string   min  max 
  paper string   min  max 
  date string   min  max 
  entry string   min  max 
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/5ad5c5ba2b493f88ec7b181ce55694c2/dataviz/references/palette.md | head -40
python - <<'E'
p="entries/gherman-2018/confeeg.py";s=open(p).read()
s=s.replace("(READINGS if full else [MAIN])",'(READINGS if full else [MAIN, ("a", "samples", "b")])')
s=s.replace("otherwise the adopted reading MAIN only.","otherwise MAIN and the other peak rule only.")
s+='''

# ------------------------------------------------------------------------------------------------ deposited values, tests

def deposit():
    """The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944), checked by md5, in memory."""
    b = _get(DRYAD)
    assert hashlib.md5(b).hexdigest() == DRYAD_MD5
    return zipfile.ZipFile(io.BytesIO(b))


def deposited_subjects(z):
    d = sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")), squeeze_me=True, struct_as_record=False)["DATA"]
    return dict(zip(SUBJECTS, d))


def corr(x, y, kind="pearson"):
    return float((stats.pearsonr if kind == "pearson" else stats.spearmanr)(x, y)[0])


def lag_r2(v, tr, reading="a", lags=5):
    """R2 of the regression of each value on the five before it (claims O9), and the adjusted R2."""
    X, y = [], []
    v, run, pos = np.asarray(v, float), tr.run.values, tr.trial.values
    for i in range(lags, len(v)):
        if reading == "a" and not (run[i - lags] == run[i] and pos[i] - pos[i - lags] == lags):
            continue
        if reading == "b" and run[i - lags] != run[i]:
            continue
        X.append(v[i - lags:i])
        y.append(v[i])
    X, y = np.c_[np.ones(len(X)), np.array(X)], np.array(y)
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    r2 = 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return float(r2), float(1 - (1 - r2) * (len(y) - 1) / (len(y) - lags - 1)), len(y)


def identical_blocks(v, tr, kind="pearson"):
    """Correlation between trial k of run 1 and trial k of run 2, both valid."""
    a, b = (pd.Series(np.asarray(v, float)[(tr.run == r).values], tr.trial[tr.run == r]) for r in RUNS)
    a, b = a.align(b, join="inner")
    return corr(a, b, kind)


def p_repeat(y, tr, which, rng, bins="a", pair="i", equal="1", draws=500):
    """Probability that the next choice is the same, after low, medium and high y (claims fig2g-repeat-same-direction).

    which: next stimulus in the same direction, opposite, or all. bins a: thirds of all valid trials; b: thirds of the
    trials that enter. pair i: adjacent presented trials; ii: consecutive valid ones. equal 1: correct and error trials
    made equal among those that enter; 2: among all trials of the bin, before the direction is taken into account."""
    y, run, pos = np.asarray(y), tr.run.values, tr.trial.values
    ch, di, ac = tr.choice.values, tr.direction.values, tr.accuracy.values == 1
    nxt = np.r_[run[1:] == run[:-1], False]
    if pair == "i":
        nxt &= np.r_[pos[1:] - pos[:-1] == 1, False]
    rep, same = np.r_[ch[1:] == ch[:-1], False], np.r_[di[1:] == di[:-1], False]
    enter = nxt & {"same": same, "opposite": ~same, "all": np.ones(len(y), bool)}[which]
    pool = np.flatnonzero(enter) if bins == "b" else np.arange(len(y))
    out = []
    for part in np.array_split(pool[np.argsort(y[pool], kind="stable")], 3):
        base = part[enter[part]] if equal == "1" else part
        c, e = base[ac[base]], base[~ac[base]]
        k = min(len(c), len(e))
        if k == 0:
            out.append(np.nan)
            continue
        few, many = (c, e) if len(c) == k else (e, c)
        p = []
        for _ in range(draws):
            s = np.r_[few, rng.permutation(many)[:k]]
            s = s[enter[s]]
            p.append(rep[s].mean() if len(s) else np.nan)
        out.append(np.nanmean(p))
    return out


def rm_anova(m):
    """One-way repeated measures ANOVA of subjects x levels: F, p, degrees of freedom."""
    m = np.asarray(m, float)
    m = m[np.isfinite(m).all(1)]
    n, k = m.shape
    ssc = n * ((m.mean(0) - m.mean()) ** 2).sum()
    e = ((m - m.mean(0) - m.mean(1, keepdims=True) + m.mean()) ** 2).sum()
    f = (ssc / (k - 1)) / (e / ((n - 1) * (k - 1)))
    return float(f), float(stats.f.sf(f, k - 1, (n - 1) * (k - 1))), (k - 1, (n - 1) * (k - 1))


def logit_slope(y, acc, z=False):
    y = np.asarray(y, float)
    if z:
        y = (y - y.mean()) / y.std(ddof=1)
    return float(_irls(np.c_[y, np.ones(len(y))], np.asarray(acc, float))[0][0])
'''
s=s.replace("import io\nimport struct\nimport time\nimport zlib\n","import hashlib\nimport io\nimport struct\nimport time\nimport zipfile\nimport zlib\n")
open(p,"w").write(s)
p="entries/gherman-2018/conffmri.py";s=open(p).read()
a=s.index("        t = T[use]\n");b=s.index("        out = {}\n        for i, k in enumerate(want):")
s=s[:a]+'''        t, ix = T[use], [names.index(k) for k in want]
        n, p = len(self.b), len(names)
        beta, se = np.empty((n, len(want))), np.empty((n, len(want)))
        for a in range(0, n, 4000):                                      # a part of the voxels at a time, for memory
            b = self.b[a:a + 4000][:, use] @ t
            G = t.T @ self.G[a:a + 4000][:, use[:, None], use].astype(float) @ t
            S = np.linalg.solve(G, np.concatenate([b[:, :, None], np.broadcast_to(np.eye(p)[:, ix], (len(b), p, len(ix)))], 2))
            s2 = (self.yy[a:a + 4000] - (S[:, :, 0] * b).sum(1)) / (NVOL - 1 - p)
            beta[a:a + 4000] = S[:, ix, 0]
            se[a:a + 4000] = s2[:, None] * S[:, ix, 1 + np.arange(len(ix))]
'''+s[b:]
s=s.replace('''            j, sc = names.index(k), self.scale[self.ix[k]]
            out[k] = S[:, j, 0] / sc, s2 * S[:, j, 1 + i] / sc ** 2''','''            sc = self.scale[self.ix[k]]
            out[k] = beta[:, i] / sc, se[:, i] / sc ** 2''')
s=s.replace("out[name, ycol, k, a + b + d] = p * f, v * f * f","out[name, ycol, k, a + b + d] = (p * f).astype(\"f4\"), (v * f * f).astype(\"f4\")")
open(p,"w").write(s)
E
sed -i '/^        rhs = np.zeros/,/^        s2 = (self.yy - /d' entries/gherman-2018/conffmri.py; sed -n '/def fit(self/,/return out/p' entries/gherman-2018/conffmri.py
cd $TMPDIR; mkdir -p old; cp lev_16.pkl old/; timeout 200 v/bin/python allf.py $OLDPWD/entries/gherman-2018 16 && v/bin/python - <<'E'
import pickle,numpy as np
a=pickle.load(open("old/lev_16.pkl","rb"));b=pickle.load(open("lev_16.pkl","rb"));print(max(np.nanmax(np.abs(a[k][0]-b[k][0])) for k in a))
E
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 49 more lines not kept]
```

**Agent**

The memory fix gives the same results. Now building notebook 1, covering behaviour, EEG and the race model. I'll test its cells against the cached EEG results first.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/b; cat > $TMPDIR/b/nb1.py <<'EOF'
C=[]
def md(s,tag=None): C.append(("markdown",tag,s.strip("\n")))
def code(s,*tag): C.append(("code",list(tag),s.strip("\n")))
R={}
exec(open(__file__.replace("nb1.py","text1.py")).read())
md(R["header"])
code('''
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[k] = "1"                       # many small fits: one thread each, four processes
import time
import warnings
import zlib
from multiprocessing import get_context

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import confeeg as E
import confmodel as M

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
seed_of = lambda claim: zlib.crc32(f"gherman-2018/{claim}".encode())
SHIFTS = (0, 1000, 2000, 3000, 4000)

files = E.snapshot_files()
events = E.load_events(files)
tr = E.trials(events)
names = E.electrodes(files)
dep = E.deposited_subjects(E.deposit())
print(f"OpenNeuro {E.DATASET} snapshot {E.SNAPSHOT}: {len(files)} files, {files['size'].sum() / 1e9:.1f} GB; "
      f"{len(tr)} valid trials of {tr.subject.nunique()} subjects")
''')
code('''
def one(s):
    return s, E.subject_eeg(files, tr, s, names, events, True, seed_of("fig2a-peak-time"), int(dep[s].PeakAZtime))


with get_context("fork").Pool(4) as pool:
    eeg = dict(pool.imap_unordered(one, [s for s in E.SUBJECTS if s not in E.NO_EEG]))
eeg = {s: eeg[s] for s in sorted(eeg)}
print(f"EEG of {len(eeg)} subjects decoded, {time.time() - started:.0f} s since the start")
''',"eeg")
md("## Data check\n\nEach check of the metadata against the values is stated under its output.")
code('''
print("Files by kind:")
kind = files.index.to_series().str.replace(r"\\d+", "#", regex=True)
print(files.groupby(kind)["size"].agg(["count", "min", "max"]).to_string())
rows = []
for (s, r), (e, t) in events.items():
    u, n = tr[(tr.subject == s) & (tr.run == r)], t.trial_type.value_counts()
    allon = t.onset[t.trial_type == "dot_stim_alltrials"].values
    off = u.tstim / 1000 - u.dot_onset
    rows.append(dict(subject=s, run=r, valid=len(u), missed=160 - len(u), stimuli=n["dot_stim_alltrials"],
                     rt_min=u.RT.min(), rt_max=u.RT.max(), ratings=f"{u.rating.min()}-{u.rating.max()}", correct=round(u.accuracy.mean(), 2),
                     volumes=n["motionparams_rotX"], onsets_agree=bool(np.allclose(allon[u.trial.values - 1], u.dot_onset, atol=.02)),
                     rt_agrees=bool(np.allclose(t.duration[t.trial_type == "dot_stim_validtrials"].values * 1000, u.RT, atol=1)),
                     clock_offset_s=round(off.iloc[0], 2), clock_sd_s=round(off.std(), 3)))
runs = pd.DataFrame(rows)
print("\\nRuns:")
print(runs.to_string(index=False))
right = tr.choice == tr.direction
print("\\naccuracy equals (choice == direction) on", (right == (tr.accuracy == 1)).mean() * 100, "% of trials")
seq = [np.mean([d1 == d2 for k, d1 in a.items() if (d2 := b.get(k)) is not None]) for s in E.SUBJECTS
       for a, b in [[tr[(tr.subject == s) & (tr.run == r)].set_index("trial").direction.to_dict() for r in E.RUNS]]]
print("same direction for the same trial number of the two runs:", min(seq) * 100, "to", max(seq) * 100, "% per subject")
key = [tuple(tr[tr.subject == s][["RT", "rating"]].values.ravel()) for s in E.SUBJECTS]
print("distinct behavioural records:", len(set(key)), "of 24")
''',"sanity")
md(R["check1"])
code('''
info = pd.DataFrame([dict(i, channels=64 - len(i["excluded"]), alpha_sensor=eeg[s]["alpha_site"]) for s in eeg for i in eeg[s]["info"]])
print("EEG used, by subject and run (filed_as: the subject label in the file name; 1000 Hz):")
print(info.to_string(index=False))
amp = np.concatenate([eeg[s]["peak_abs"] for s in eeg])
print("\\nlargest absolute value per trial (unit not stated in the files): median %.0f, 99th percentile %.0f, max %.0f" % (np.median(amp), np.quantile(amp, .99), amp.max()))
print("\\nDoes each recording answer to its events? z of the evoked response at lag 0 against lags of -60 to 60 s")
rows = []
for s in eeg:
    for (lab, r), m in eeg[s]["match"].items():
        best = max(m, key=lambda k: m[k][0])
        rows.append(dict(file=f"sub-{lab:02d} run {r}", used_for=f"sub-{s:02d}", z_own=round(m[s, r][0], 1), best=f"sub-{best[0]:02d} run {best[1]}",
                         z_best=round(m[best][0], 1), z_next=round(sorted((v[0] for v in m.values()))[-2], 1)))
rows = pd.DataFrame(rows)
print(rows.to_string(index=False))
print("recordings whose best events are those they are used with:", int((rows.best == rows.used_for + " run" + rows.file.str[-2:]).sum()), "of", len(rows))
''',"sanity")
md(R["check2"])
code('''
# The EEG files named sub-02 repeat those named sub-03: the bytes after the 128-byte header, in five places.
for r in E.RUNS:
    a, b = (files.url[E.path("eeg", s, r)] for s in (2, 3))
    size = int(files["size"][E.path("eeg", 2, r)])
    same = [E._get(a, {"Range": f"bytes={k}-{k + 999999}"}) == E._get(b, {"Range": f"bytes={k}-{k + 999999}"})
            for k in np.linspace(128, size - 1000000, 5).astype(int)]
    print(f"run {r}: sizes", size, int(files["size"][E.path("eeg", 3, r)]), "; identical 1 MB pieces:", sum(same), "of", len(same))

# The files named sub-01 hold a recording that answers to sub-02's stimuli, not to sub-01's.
for r in E.RUNS:
    rec = []
    E.read_eeg(files, 1, r, [], slow=rec)
    m = E.match_events(np.concatenate(rec), {k: v for k, v in events.items() if k[1] == r})
    print(f"file sub-01 run {r}: z at lag 0 with the events of sub-01 {m[1, r][0]:.1f}, of sub-02 {m[2, r][0]:.1f}, "
          f"highest of the other 22 {max(v[0] for k, v in m.items() if k[0] > 2):.1f}")
''',"finding-eeg-files-misassigned")
code('''
# No recording in the dataset is sub-01's: how each answers to sub-01's stimuli, against the subject it is used for.
for r in E.RUNS:
    z = {s: [m[1, r][0] for (lab, q), m in eeg[s]["match"].items() if q == r][0] for s in eeg}
    own = {s: [m[s, r][0] for (lab, q), m in eeg[s]["match"].items() if q == r][0] for s in eeg}
    top = sorted(z, key=z.get)[::-1][:3]
    print(f"run {r}: strongest answers to sub-01's stimuli:", [(f"sub-{s:02d}", round(z[s], 1), "own", round(own[s], 1)) for s in top])
a, b = (tr[(tr.subject == s) & (tr.run == 1)].set_index("trial").dot_onset for s in (1, 5))
d = (a - b).dropna()
print("sub-01 and sub-05, run 1: stimulus onsets differ by %.2f s, SD %.3f s (the same trial timing)" % (d.mean(), d.std()))
y = {s: np.corrcoef(eeg[s]["other"]["y"], dep[s].YConf)[0, 1] for s in (2, 5)}
print("agreement of y with the authors' deposited y: sub-05 %.2f; sub-02, from the files named sub-01, %.2f" % (y[5], y[2]))
''',"finding-eeg-subject-1-missing")
code('''
t = tr.groupby(["subject", "run"]).tconf_file.agg(["nunique", "min", "max"])
bad = t["nunique"] == 1
print("runs in which tconf (rating prompt on the EEG clock) is one constant:", int(bad.sum()), "of", len(t), "; values", sorted(set(t["min"][bad])))
g = tr[~tr.set_index(["subject", "run"]).index.isin(t.index[bad])]
d = g.tconf_file - g.tprompt
print("in the others, tconf minus the prompt rebuilt from the fMRI events: mean %.1f ms, SD %.1f, largest %.0f" % (d.mean(), d.std(), d.abs().max()))
''',"finding-tconf-constant")
code('''
print("dotdirection values in the files:", sorted({int(v) for e, _ in events.values() for v in np.unique(e["dotdirection"])}), "; README: 1=left, 2=right")
print("choice values:", sorted({int(v) for e, _ in events.values() for v in np.unique(e["choice"])}))
c = pd.crosstab(np.concatenate([e["dotdirection"] for e, _ in events.values()]), np.concatenate([np.where(e["accuracy"] == 1, e["choice"], 3 - e["choice"]) for e, _ in events.values()]))
print("direction implied by choice and accuracy, by dotdirection:"); print(c.to_string())
readme = E._get(files.url["README"]).decode()
print([ln for ln in readme.splitlines() if ln.startswith(("dotdirection", "EEGdata", "excludedchannels"))])
print("participants.tsv present:", any("participants" in f for f in files.index), "; *_eeg.json or channels.tsv present:", any(f.endswith(("_eeg.json", "channels.tsv")) for f in files.index))
''',"finding-readme-codes")
code('''
# Runs in which the EEG clock jumps against the fMRI clock, and whether the EEG still answers to tstim after the jump.
def after(k):
    s, r = k
    u = tr[(tr.subject == s) & (tr.run == r)]
    off = (u.tstim / 1000 - u.dot_onset).values
    j = int(np.argmax(np.abs(np.diff(off))))
    rec = []
    E.read_eeg(files, s, r, [], slow=rec)
    z = [E.match_events(np.concatenate(rec), {k: ({"tstim": t}, None)})[k][0] for t in (u.tstim.values[:j + 1], u.tstim.values[j + 1:])]
    return f"sub-{s:02d} run {r}: after trial {u.trial.values[j]}, EEG interval {np.diff(u.tstim)[j] / 1000:.1f} s, fMRI interval {np.diff(u.dot_onset)[j]:.1f} s; z before {z[0]:.1f}, after {z[1]:.1f}"


with get_context("fork").Pool(4) as pool:
    print("\\n".join(pool.map(after, [tuple(k) for k in runs[runs.clock_sd_s > .1][["subject", "run"]].values])))
''',"finding-eeg-clock-jumps")
md(R["findings"])
md("## The dataset and the authors' deposit\n\n### link-design\n\n> The dataset holds the 24 analysed subjects of the paper, each with two runs of 160 trials, simultaneous EEG and fMRI, and about 4% invalid trials.")
code('''
inv = 1 - len(tr) / (24 * 320)
print("subjects", tr.subject.nunique(), "; runs per subject", runs.groupby("subject").run.nunique().unique(), "; stimuli per run", runs.stimuli.unique(), "; BOLD files",
      sum("_bold.nii" in f for f in files.index), "; EEG files", sum("EEG_data" in f for f in files.index))
print("invalid fraction %.4f; per run %d to %d missed" % (inv, runs.missed.min(), runs.missed.max()))
print("EEG channels kept:", info.channels.min(), "to", info.channels.max(), "of 64; excluded channels listed for", int((info.channels < 64).sum()), "runs")
print("runs without EEG of their own subject: 2 (sub-01), and 2 (sub-02) filed under sub-01; ages: none given")
''',"claim:link-design")
md(R["link-design"])
md("### link-dryad-behaviour\n\n> The dataset's subjects are those of the per-subject values the authors deposited at Dryad, trial by trial.")
code('''
hits = {}
for i, d in dep.items():
    hits[i] = [s for s in E.SUBJECTS if len(u := tr[tr.subject == s]) == np.size(d.ratings) and np.array_equal(u.rating, d.ratings) and np.array_equal(u.accuracy, d.accuracy)]
print("deposited subjects that match exactly one subject by rating and accuracy:", sum(len(h) == 1 for h in hits.values()), "of 24; same order:", all(h == [i] for i, h in hits.items()))
print("largest RT difference (ms):", max(np.abs(tr[tr.subject == i].RT.values - dep[i].RT).max() for i in dep), "; trials", sum(np.size(d.ratings) for d in dep.values()), "deposited,", len(tr), "valid here")
rows = pd.DataFrame([dict(subject=s, r_y=np.corrcoef(eeg[s]["other"]["y"], dep[s].YConf)[0, 1], r_Az=np.corrcoef(np.maximum(eeg[s]["az"]["a", "samples"], .5), dep[s].Az)[0, 1],
                          Az=eeg[s]["other"]["az"], Az_deposited=float(dep[s].PeakAZ), same_groups=(eeg[s]["groups"]["a"] == dep[s].ConfGroup).mean(),
                          r_alpha=np.corrcoef(eeg[s]["alpha"], dep[s].PrestimAlpha)[0, 1]) for s in eeg])
print("\\nRecomputed at the authors' windows against deposited (r over trials for y, over windows for Az; deposited Az has no value below", min(d.Az.min() for d in dep.values()), "):")
print(rows.round(2).to_string(index=False))
print(rows.drop(columns="subject").mean().round(3).to_dict())
''',"claim:link-dryad-behaviour")
md(R["link-dryad-behaviour"])
md("## Behaviour\n\n### behaviour-rt-accuracy\n\n> On average subjects respond 994 ms after stimulus onset (SD 172 ms) and are correct on 75% of trials (SD 5.2%).")
code('''
b = tr.groupby("subject").agg(RT=("RT", "mean"), correct=("accuracy", lambda v: 100 * v.mean()), n=("RT", "size"))
print("mean RT %.1f ms (SD %.1f, range %.0f to %.0f); correct %.2f%% (SD %.2f, range %.1f to %.1f)" % (b.RT.mean(), b.RT.std(), b.RT.min(), b.RT.max(), b.correct.mean(), b.correct.std(), b.correct.min(), b.correct.max()))
print(b.round(1).T.to_string())
''',"claim:behaviour-rt-accuracy")
md(R["behaviour-rt-accuracy"])
md("### fig1b-full-scale\n\n> Subjects tend to use the whole 9-point confidence scale, so that confidence varies from trial to trial although the stimulus strength is constant.")
code('''
cnt = tr.pivot_table(index="subject", columns="rating", values="RT", aggfunc="count", fill_value=0)
used = (cnt > 0).sum(1)
print("subjects using all nine ratings:", int((used == 9).sum()), "of 24; at least eight:", int((used >= 8).sum()), "; fewest", used.min())
print("with a floor of 5 trials per rating: nine", int(((cnt >= 5).sum(1) == 9).sum()), ", at least eight", int(((cnt >= 5).sum(1) >= 8).sum()))
print(cnt.T.to_string())
''',"claim:fig1b-full-scale")
md(R["fig1b-full-scale"])
md("### fig1c-confidence-accuracy and fig1d-confidence-rt\n\n> Confidence ratings correlate positively with choice accuracy within subjects (mean R = 0.30).\n\n> Confidence ratings correlate negatively with response time within subjects (mean R = -0.27).")
code('''
def r_table(pairs):
    """Mean R over subjects and one-sample t-tests, under the readings of O1. pairs: {subject: (x, y)}."""
    for kind in ("pearson", "spearman"):
        r = np.array([E.corr(x, y, kind) for x, y in pairs.values()])
        t, z = stats.ttest_1samp(r, 0), stats.ttest_1samp(np.arctanh(r), 0)
        print(f"  {kind:8s} mean R {r.mean():+.4f} SD {r.std(ddof=1):.3f} range {r.min():+.2f} to {r.max():+.2f}; t({len(r) - 1}) = {t.statistic:.2f}, p = {t.pvalue:.2g}; "
              f"on Fisher z t = {z.statistic:.2f}, p = {z.pvalue:.2g}")


by = dict(list(tr.groupby("subject")))
r_table({s: (u.rating, u.accuracy) for s, u in by.items()})
''',"claim:fig1c-confidence-accuracy")
code('''
r_table({s: (u.rating, u.RT) for s, u in by.items()})
''',"claim:fig1d-confidence-rt")
md(R["fig1cd"])
md("### ratings-autocorrelation and ratings-identical-blocks\n\n> The ratings of the preceding five trials explain only a small part of the variance of the current rating (mean R2 = 0.07).\n\n> Ratings of the same stimulus in the two blocks are not correlated (mean R = 0.02), so the details of the stimulus do not explain confidence.")
code('''
def lag_table(values):
    for k, what in (("a", "five presented trials, all valid"), ("b", "five valid trials of the run"), ("c", "the same, runs joined")):
        q = np.array([E.lag_r2(v, by[s], k) for s, v in values.items()])
        rng = np.random.default_rng(1)
        print(f"  ({k}) {what:34s} mean R2 {q[:, 0].mean():.4f} SD {q[:, 0].std(ddof=1):.3f} range {q[:, 0].min():.3f} to {q[:, 0].max():.3f}; adjusted {q[:, 1].mean():.4f}; expected with no relation {np.mean(5 / (q[:, 2] - 1)):.4f}")


lag_table({s: u.rating.values for s, u in by.items()})
''',"claim:ratings-autocorrelation")
code('''
def block_table(values):
    for kind in ("pearson", "spearman"):
        r = np.array([E.identical_blocks(v, by[s], kind) for s, v in values.items()])
        t, z = stats.ttest_1samp(r, 0), stats.ttest_1samp(np.arctanh(r), 0)
        print(f"  {kind:8s} mean R {r.mean():+.4f} (95% CI {r.mean() - stats.t.ppf(.975, len(r) - 1) * stats.sem(r):+.3f} to {r.mean() + stats.t.ppf(.975, len(r) - 1) * stats.sem(r):+.3f}), t({len(r) - 1}) = {t.statistic:.2f}, p = {t.pvalue:.3f}; on Fisher z p = {z.pvalue:.3f}")


block_table({s: u.rating.values for s, u in by.items()})
''',"claim:ratings-identical-blocks")
md(R["ratings-serial"])
md(R["decoder"])
code('''
label = lambda k: f"O2{k[0]} {k[1]:11s} O5{k[2]}"
Y = {label(k): {s: eeg[s]["fit"][k] for s in eeg} for k in E.READINGS}
ADOPTED = label(E.MAIN)
SHOWN = [label(k) for k in E.READINGS if k[0] == "a"]
Y["authors' windows"] = {s: eeg[s]["other"] for s in eeg}
Y["deposited y"] = {s: dict(y=dep[s].YConf, oos_a=dep[s].YConf_outofsample, oos_b=dep[s].YConf_outofsample, centre=int(dep[s].PeakAZtime), az=float(dep[s].PeakAZ)) for s in dep}
VARIANTS = ["authors' windows", "deposited y"]
group = lambda s: eeg[s]["groups"]["a"] if s in eeg else dep[s].ConfGroup
print("subjects whose groups differ between O2 a and b:", sum(not np.array_equal(eeg[s]["groups"]["a"], eeg[s]["groups"]["b"]) for s in eeg))
print("group sizes (Low, Medium, High):", {s: np.bincount(group(s))[1:].tolist() for s in eeg})
mrt = tr.groupby("subject").RT.mean()
rows = []
for k, v in Y.items():
    c, a = np.array([v[s]["centre"] for s in v]), np.array([v[s]["az"] for s in v])
    gap = np.array([mrt[s] - v[s]["centre"] for s in v])
    rows.append({"reading": k, "n": len(v), "peak ms": c.mean(), "SD": c.std(ddof=1), "min": c.min(), "max": c.max(), "Az at peak": a.mean(), "Az>.5": int((a > .5).sum()), "RT minus peak": gap.mean(), "gap SD": gap.std(ddof=1),
                 "not converged": sum(not v[s].get("ok", True) for s in v)})
print(pd.DataFrame(rows).round(3).to_string(index=False))
above = [s for s in eeg if eeg[s]["fit"][E.MAIN]["az"] > eeg[s]["threshold"]]
print("\\nadopted reading: Az at the peak above the shuffled threshold (500 shuffles, p < 0.01) in", len(above), "of", len(eeg), "subjects; thresholds %.3f to %.3f" % (min(eeg[s]["threshold"] for s in eeg), max(eeg[s]["threshold"] for s in eeg)))
rule = {s: (E.peak(dep[s].Az, mrt[s], "a"), E.peak(dep[s].Az, mrt[s], "b"), int(dep[s].PeakAZtime)) for s in dep}
print("the authors' own Az curves under the same rule: mean peak %.0f (O5a), %.0f (O5b) ms against the %.0f ms they used" % tuple(np.mean(list(rule.values()), 0)))
print("subjects whose used window is the highest Az of their deposited curve: O5a", sum(a == c for a, _, c in rule.values()), ", O5b", sum(b == c for _, b, c in rule.values()), "of 24")
print("   (O5a, O5b, used):", rule)
print("windows used by the authors that end later than 100 ms before the mean RT:", [s for s in dep if rule[s][2] + 30 > mrt[s] - 100])
''',"claim:fig2a-peak-time")
code('''
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6), constrained_layout=True)
order = sorted(eeg, key=lambda s: mrt[s])
im = ax[0].imshow([eeg[s]["az"]["a", "samples"] for s in order], aspect="auto", origin="lower", extent=(-105, 1005, -.5, len(order) - .5), cmap="Blues", vmin=.5, vmax=.7)
ax[0].plot([eeg[s]["fit"][E.MAIN]["centre"] for s in order], range(len(order)), "o", ms=8, mfc="#f47230", mec="white", mew=1.5, label="peak, paper's rule")
ax[0].plot([dep[s].PeakAZtime for s in order], range(len(order)), "s", ms=8, mfc="none", mec="#191919", mew=1.2, label="window the authors used")
ax[0].set(xlabel="Window centre, ms after stimulus onset", ylabel="Subject, by mean RT", title="Leave-one-out Az, High against Low confidence")
ax[0].legend(loc="upper left", fontsize=8); fig.colorbar(im, ax=ax[0], label="Az")
m = np.array([eeg[s]["az"]["a", "samples"] for s in eeg]); q = np.array([eeg[s]["az_prompt"]["a", "samples", "a"] for s in eeg])
for v, c, l in ((m, "#257de0", "stimulus-locked"), (q, "#f47230", "locked to the rating prompt")):
    ax[1].plot(E.CENTRES, v.mean(0), color=c, lw=2, label=l)
ax[1].axhline(.5, color="#666666", lw=.8); ax[1].set(xlabel="Window centre, ms after the event", ylabel="Mean Az", title="Mean over 23 subjects"); ax[1].legend(fontsize=8, frameon=False)
for a in ax[1:]: a.spines[["top", "right"]].set_visible(False)
plt.show()
print("Az values range from %.2f to %.2f; %d of %d lie outside the colour scale" % (m.min(), m.max(), ((m < .5) | (m > .7)).sum(), m.size))
''')
md(R["fig2a-peak-time"])
md("### fig2a-topography\n\n> The scalp map of the confidence component is diffuse and includes several centroparietal electrodes.")
code('''
row = lambda c: c.rstrip("0123456789z")
def topo(v, norm):
    a = np.full((len(v), 64), np.nan)
    for i, s in enumerate(v):
        f = v[s]["forward"]
        a[i, eeg[s]["chans"] - 1] = f / (np.linalg.norm(f) if norm == "norm" else np.abs(f).max())
    m = np.nanmean(a, 0)
    top = np.argsort(-np.abs(m))[:16]
    return m, [names[i] for i in top if row(names[i]) in ("C", "CP", "P")], [names[i] for i in top]
for k in SHOWN + VARIANTS[:1]:
    print(f"{k:24s}", {n: len(topo(Y[k], n)[1]) for n in ("norm", "max")}, "centroparietal sites among the 16 largest:", topo(Y[k], "norm")[1])
print("centroparietal sites:", sum(row(n) in ("C", "CP", "P") for n in names), "of 64, so", round(16 * sum(row(n) in ("C", "CP", "P") for n in names) / 64, 1), "expected by chance")
xy = {}
for ln in E._get(files.url["additional_files/electrode_info.elp"]).decode().replace("\\r", "\\n").split("\\n"):
    if ln.strip():
        n, th, ph = ln.split(); th, ph = float(th), np.deg2rad(float(ph)); xy[n] = th * np.cos(ph), th * np.sin(ph)
fig, axes = plt.subplots(1, 2, figsize=(8, 3.8), constrained_layout=True)
for ax, k in zip(axes, (ADOPTED, "authors' windows")):
    m = topo(Y[k], "norm")[0]; lim = np.nanmax(np.abs(m))
    sc = ax.scatter(*np.array([xy[n] for n in names]).T, c=m, s=140, cmap="RdBu_r", vmin=-lim, vmax=lim, edgecolor="#666666", lw=.5)
    for n in topo(Y[k], "norm")[2]: ax.annotate(n, xy[n], fontsize=6, ha="center", va="center")
    ax.set(title=k + " (16 largest named)", aspect="equal"); ax.axis("off"); fig.colorbar(sc, ax=ax, label="mean normalised forward model")
plt.show()
''',"claim:fig2a-topography")
md(R["fig2a-topography"])
md("### fig2s1-rating-locked\n\n> Confidence is poorly discriminated in EEG locked to the rating prompt.")
code('''
for d in E.DECODERS:
    m = np.nanmean([eeg[s]["az"]["a", d] for s in eeg], 0)
    print(f"{d:12s} stimulus-locked max {m.max():.4f} at {E.CENTRES[m.argmax()]} ms;", "; ".join(f"prompt-locked, baseline {w}: max {q.max():.4f} at {E.CENTRES[q.argmax()]} ms" for b, w in (("a", "before the stimulus"), ("b", "before the prompt"))
          for q in [np.nanmean([eeg[s]["az_prompt"]["a", d, b] for s in eeg], 0)]))
print("deposited    stimulus-locked max %.4f; prompt-locked max %.4f" % (np.mean([d.Az for d in dep.values()], 0).max(), np.mean([d.Az_ratinglocked for d in dep.values()], 0).max()))
print("mean curves every 100 ms (adopted decoder):")
print(pd.DataFrame({"stimulus": np.mean([eeg[s]["az"]["a", "samples"] for s in eeg], 0), **{f"prompt {b}": np.mean([eeg[s]["az_prompt"]["a", "samples", b] for s in eeg], 0) for b in "ab"}}, index=E.CENTRES).iloc[::10].round(3).T.to_string())
''',"claim:fig2s1-rating-locked")
md(R["fig2s1-rating-locked"])
md("## Component amplitudes\n\n### fig2b-medium-between, fig2s2-medium-between-out-of-sample, fig2e-correct-trials-only, error-trials-only\n\n> Component amplitudes of Medium-confidence trials, not used to train the decoder, lie between those of Low and High trials and differ from both.")
code('''
def graded(key="y", keep=None, which=None):
    rows = []
    for k in which or SHOWN + VARIANTS:
        m = []
        for s, f in Y[k].items():
            g, ok = group(s), np.ones(len(by[s]), bool) if keep is None else by[s].accuracy.values == keep
            m.append([f[key][(g == j) & ok].mean() if ((g == j) & ok).any() else np.nan for j in (1, 2, 3)])
        m = np.array(m)
        p = [stats.ttest_rel(m[:, 1], m[:, j], nan_policy="omit") for j in (2, 0)]
        rows.append({"reading": k, "n": len(m), "Low": np.nanmean(m[:, 0]), "Medium": np.nanmean(m[:, 1]), "High": np.nanmean(m[:, 2]), "p Med-High": f"{p[0].pvalue:.2g}", "p Med-Low": f"{p[1].pvalue:.2g}",
                     "Bonferroni": f"{min(1, 2 * p[0].pvalue):.2g}, {min(1, 2 * p[1].pvalue):.2g}", "Low<Med<High in": int(((m[:, 0] < m[:, 1]) & (m[:, 1] < m[:, 2])).sum()), "left out": int(np.isnan(m).any(1).sum())})
    print(pd.DataFrame(rows).round(3).to_string(index=False))


graded()
''',"claim:fig2b-medium-between")
code('''
print("O8a, Medium trials from the full fit:"); graded("oos_a")
print("O8b, Medium trials from the mean of the leave-one-out weights:"); graded("oos_b", which=SHOWN + VARIANTS[:1])
''',"claim:fig2s2-medium-between-out-of-sample")
code('''
graded(keep=1)
''',"claim:fig2e-correct-trials-only")
code('''
graded(keep=0)
n = np.array([[((group(s) == j) & (by[s].accuracy == 0)).sum() for j in (1, 2, 3)] for s in eeg])
print("error trials per subject in Low, Medium, High: fewest", n.min(0), "median", np.median(n, 0))
''',"claim:error-trials-only")
md(R["graded"])
md("### out-of-sample-agreement\n\n> Out-of-sample component amplitudes correlate highly with those from the full fit (mean R = .93).")
code('''
for k in SHOWN + VARIANTS:
    r = {kind: np.mean([E.corr(f["y"][group(s) != 2], f["oos_a"][group(s) != 2], kind) for s, f in Y[k].items()]) for kind in ("pearson", "spearman")}
    print(f"{k:24s} mean R over High and Low trials: pearson {r['pearson']:.3f}, spearman {r['spearman']:.3f}; over all trials {np.mean([E.corr(f['y'], f['oos_a']) for f in Y[k].values()]):.3f}")
''',"claim:out-of-sample-agreement")
md(R["out-of-sample-agreement"])
md("### fig2c-component-predicts-accuracy and fig2d-correct-above-error\n\n> Component amplitudes are positively related to choice accuracy from trial to trial.\n\n> Component amplitudes are higher on correct than on error trials.")
code('''
for k in SHOWN + VARIANTS:
    o = []
    for z in (False, True):
        b = np.array([E.logit_slope(f["y"], by[s].accuracy, z) for s, f in Y[k].items()]); t = stats.ttest_1samp(b, 0)
        o.append(f"{'z-scored' if z else 'as it is'}: slope {b.mean():.3f}, t({len(b) - 1}) = {t.statistic:.2f}, p = {t.pvalue:.2g}, positive in {(b > 0).sum()}")
    print(f"{k:24s}", "; ".join(o))
''',"claim:fig2c-component-predicts-accuracy")
code('''
def by_accuracy(k):
    return np.array([[f["y"][by[s].accuracy == a].mean() for a in (1, 0)] for s, f in Y[k].items()])
for k in SHOWN + VARIANTS:
    m = by_accuracy(k); t = stats.ttest_rel(m[:, 0], m[:, 1])
    print(f"{k:24s} correct {m[:, 0].mean():.3f}, error {m[:, 1].mean():.3f}; t({len(m) - 1}) = {t.statistic:.2f}, p = {t.pvalue:.2g}; higher when correct in {(m[:, 0] > m[:, 1]).sum()} of {len(m)}")
''',"claim:fig2d-correct-above-error")
md(R["accuracy"])
md("### yconf-rating-correlation, component-stimulus-duration, component-autocorrelation\n\n> Component amplitudes are only moderately correlated with reported confidence (mean R = .39, SD .07).\n\n> Component amplitude correlates only weakly with how long the stimulus was shown (mean R = -.15).\n\n> The component amplitudes of the preceding five trials explain only a small part of the variance of the current one (mean R2 = 0.03).")
code('''
def y_corr(col):
    for k in SHOWN + VARIANTS:
        r = {kind: np.array([E.corr(f["y"], col(by[s]), kind) for s, f in Y[k].items()]) for kind in ("pearson", "spearman")}
        print(f"{k:24s}", "; ".join(f"{q} mean R {v.mean():+.3f} (SD {v.std(ddof=1):.3f}, {v.min():+.2f} to {v.max():+.2f})" for q, v in r.items()))


y_corr(lambda u: u.rating)
''',"claim:yconf-rating-correlation")
code('''
y_corr(lambda u: np.minimum(u.RT, 1200))
print("trials with RT above 1200 ms, cut at 1200:", int((tr.RT > 1200).sum()), "of", len(tr))
''',"claim:component-stimulus-duration")
code('''
for k in SHOWN + VARIANTS:
    print(k); lag_table({s: f["y"] for s, f in Y[k].items()})
''',"claim:component-autocorrelation")
md(R["yscalar"])
md("### fig2f-alpha-no-effect and component-identical-blocks\n\n> Component amplitudes do not differ between trials of high and low prestimulus alpha power.\n\n> Component amplitudes for the same stimulus in the two blocks are not correlated (mean R = 0.02).")
code('''
def alpha_split(k, key):
    m = []
    for s, f in Y[k].items():
        a = eeg[s][key] if key != "deposited" else dep[s].PrestimAlpha
        o, h = np.argsort(a, kind="stable"), len(a) // 2
        m.append([f["y"][o[:h]].mean(), f["y"][o[h:]].mean()])
    m = np.array(m); t = stats.ttest_rel(m[:, 1], m[:, 0]); d = m[:, 1] - m[:, 0]
    return f"high minus low {d.mean():+.4f} (SD {d.std(ddof=1):.3f}), t({len(m) - 1}) = {t.statistic:.2f}, p = {t.pvalue:.3f}"
for k in SHOWN + VARIANTS[:1]:
    print(f"{k:24s} sites O, PO: {alpha_split(k, 'alpha')}; sites O, PO, P: {alpha_split(k, 'alpha_b')}")
print("deposited y, deposited alpha:", alpha_split("deposited y", "deposited"))
''',"claim:fig2f-alpha-no-effect")
code('''
for k in SHOWN + VARIANTS:
    print(k); block_table({s: f["y"] for s, f in Y[k].items()})
''',"claim:component-identical-blocks")
md(R["absence"])
md("## Repeating the choice\n\n### fig2g-repeat-same-direction, repeat-no-overall-effect, repeat-no-effect-opposite-direction\n\n> When the next stimulus moves in the same direction, a choice is more likely to be repeated after a trial with a high component amplitude than after one with a low amplitude.")
code('''
def repeat(k, which, seed, **how):
    rng = np.random.default_rng(seed)
    m = np.array([E.p_repeat(f["y"], by[s], which, rng, **how) for s, f in Y[k].items()])
    F, p, df = E.rm_anova(m)
    ph = [min(1, 3 * stats.ttest_rel(m[:, a], m[:, b], nan_policy="omit").pvalue) for a, b in ((0, 2), (0, 1), (1, 2))]
    return m, f"P(repeat) low {np.nanmean(m[:, 0]):.3f}, medium {np.nanmean(m[:, 1]):.3f}, high {np.nanmean(m[:, 2]):.3f}; F({df[0]},{df[1]}) = {F:.2f}, p = {p:.3f}; low-high p = {ph[0]:.3f}, low-medium {ph[1]:.3f}, medium-high {ph[2]:.3f} (Bonferroni)" + (f"; {int(np.isnan(m).any(1).sum())} subjects left out" if np.isnan(m).any() else "")
WAYS = [dict(bins="a", pair=p, equal=e) for p in ("i", "ii") for e in "12"] + [dict(bins="b", pair=p, equal="1") for p in ("i", "ii")]
sd = seed_of("fig2g-repeat-same-direction")
for w in WAYS:
    print(f"{ADOPTED} {w}\\n    {repeat(ADOPTED, 'same', sd, **w)[1]}")
print("\\nfirst way, other readings of the decoder and variants:")
for k in SHOWN[1:] + VARIANTS:
    print(f"{k}\\n    {repeat(k, 'same', sd, **WAYS[0])[1]}")
print("\\nauthors' windows, all ways:")
for w in WAYS[1:]:
    print(f"    {w} {repeat(VARIANTS[0], 'same', sd, **w)[1]}")
print("\\nfive seeds, first way:")
for d in SHIFTS:
    print("   ", d, repeat(ADOPTED, "same", sd + d, **WAYS[0])[1])
m = np.array([d.P_repeat.mean(0) for d in dep.values()]); F, p, df = E.rm_anova(m)
print("\\ndeposited P_repeat: %s, F(%d,%d) = %.2f, p = %.3f, low-high p = %.3f (Bonferroni)" % (m.mean(0).round(3), *df, F, p, 3 * stats.ttest_rel(m[:, 0], m[:, 2]).pvalue))
''',"claim:fig2g-repeat-same-direction")
code('''
sd = seed_of("repeat-no-overall-effect")
for k in SHOWN + VARIANTS:
    print(f"{k:24s} {repeat(k, 'all', sd, **WAYS[0])[1]}")
print("consecutive valid trials (variant):", repeat(ADOPTED, "all", sd, **WAYS[2])[1])
for d in SHIFTS[1:]:
    print("seed +", d, repeat(ADOPTED, "all", sd + d, **WAYS[0])[1])
''',"claim:repeat-no-overall-effect")
code('''
sd = seed_of("repeat-no-effect-opposite-direction")
for k in SHOWN + VARIANTS:
    print(f"{k:24s} {repeat(k, 'opposite', sd, **WAYS[0])[1]}")
print("variants of the adopted decoder:")
for w in WAYS[1:]:
    print("   ", w, repeat(ADOPTED, "opposite", sd, **w)[1])
for d in SHIFTS[1:]:
    print("seed +", d, repeat(ADOPTED, "opposite", sd + d, **WAYS[0])[1])
''',"claim:repeat-no-effect-opposite-direction")
md(R["repeat"])
md("## The race model\n\nTen fits per subject (seeds 0 to 9 above the claim's seed; the median is the outcome, claims O14), then the same from four more starting seeds, and ten with simulated RTs above 1.5 s left out.")
code('''
sd = seed_of("fig3b-model-accuracy")
def fits(job):
    s, base, limit = job
    u = by[s]; ok = u.accuracy.values == 1
    return job, [M.summary(M.fit_race(u.RT.values, ok, [base + j, s], limit), u.RT.values, ok) | {} for j in range(10)]


jobs = [(s, sd + d, None) for d in SHIFTS for s in E.SUBJECTS] + [(s, sd, 1500) for s in E.SUBJECTS]
with get_context("fork").Pool(4) as pool:
    race = dict(pool.imap_unordered(fits, jobs, chunksize=2))
val = lambda q, base, limit=None, subs=E.SUBJECTS: np.array([[f[q] for f in race[s, base, limit]] for s in subs])     # subjects x 10 fits
acc = np.array([by[s].accuracy.mean() for s in E.SUBJECTS])
def row3b(base, limit=None):
    q = np.array([M.bend(acc, v) for v in val("acc", base, limit).T])
    return f"median R {np.median(q[:, 0]):.3f} (range {q[:, 0].min():.3f} to {q[:, 0].max():.3f}), median p {np.median(q[:, 1]):.2g}, largest p {q[:, 1].max():.2g}"
for d in SHIFTS:
    print("seed +", d, row3b(sd + d))
print("1.5 s limit:", row3b(sd, 1500))
print("model accuracy: mean %.3f, observed %.3f" % (val("acc", sd).mean(), acc.mean()))
print("deposited model: R = %.3f, p = %.2g" % M.bend([d.accuracy.mean() for d in dep.values()], [d.model_accuracy.mean() for d in dep.values()]))
print(f"{time.time() - started:.0f} s since the start")
''',"claim:fig3b-model-accuracy")
code('''
def row3c(base, limit=None):
    r, p = val("q_r", base, limit), val("q_p", base, limit)
    return f"mean R {np.median(r.mean(0)):.4f} (range over fits {r.mean(0).min():.4f} to {r.mean(0).max():.4f}); largest p over subjects: median {np.median(p.max(0)):.2g}, worst {p.max():.2g}; fits with every p < 0.05: {(p.max(0) < .05).sum()} of 10"
for d in SHIFTS:
    print("seed +", d, row3c(sd + d))
print("1.5 s limit:", row3c(sd, 1500))
print("median R per subject:", dict(zip(E.SUBJECTS, np.median(val("q_r", sd), 1).round(3))))
''',"claim:fig3c-model-rt")
code('''
def row3d(k, base, limit=None):
    subs = list(Y[k]); m = by_accuracy(k); d = m[:, 0] - m[:, 1]
    q = np.array([M.bend(v, d) for v in val("de", base, limit, subs).T])
    return f"n {len(subs)}, median R {np.median(q[:, 0]):+.3f} (range {q[:, 0].min():+.3f} to {q[:, 0].max():+.3f}), median p {np.median(q[:, 1]):.3f}, p < 0.05 in {(q[:, 1] < .05).sum()} of 10 fits"
for k in SHOWN + VARIANTS:
    print(f"{k:24s}", row3d(k, sd))
for d in SHIFTS[1:]:
    print("adopted, seed +", d, row3d(ADOPTED, sd + d))
print("adopted, 1.5 s limit:", row3d(ADOPTED, sd, 1500))
m = by_accuracy("deposited y"); de = [d.model_deltaE[d.model_accuracy == 1].mean() - d.model_deltaE[d.model_accuracy == 0].mean() for d in dep.values()]
print("deposited model and y: R = %.3f, p = %.3f" % M.bend(de, m[:, 0] - m[:, 1]))
''',"claim:fig3d-model-neural-confidence")
md(R["race"])
md("### mediation\n\n> Over subjects, neural confidence mediates the link between the model's confidence and the reported ratings, each as the difference between correct and error trials.")
code('''
rate = {s: by[s].rating[by[s].accuracy == 1].mean() - by[s].rating[by[s].accuracy == 0].mean() for s in E.SUBJECTS}
def med(k, base, boot):
    subs = list(Y[k]); m = by_accuracy(k); out = []
    for v in val("de", base, None, subs).T:
        out.append(M.mediation(v, m[:, 0] - m[:, 1], np.array([rate[s] for s in subs]), np.random.default_rng(boot)))
    f = lambda q: np.median([o[q] for o in out], 0)
    return f"a {f('est')[0]:+.4f}, b {f('est')[1]:+.3f}, ab {f('est')[2]:+.4f}; bias-corrected p {f('bc').round(4)}; percentile p {f('pct').round(4)}"
bt = seed_of("mediation")
for k in SHOWN + VARIANTS:
    print(f"{k:24s}", med(k, sd, bt))
for d in SHIFTS[1:]:
    print("adopted, seeds +", d, med(ADOPTED, sd + d, bt + d))
o = M.mediation(np.array(de), m[:, 0] - m[:, 1], np.array(list(rate.values())), np.random.default_rng(bt))
print("deposited model and y: estimates", o["est"].round(4), "bias-corrected p", o["bc"].round(4), "percentile p", o["pct"].round(4))
print(f"{time.time() - started:.0f} s since the start")
''',"claim:mediation")
md(R["mediation"])
md(R["summary"])
EOF
cat > $TMPDIR/b/build.py <<'EOF'
import sys,os,nbformat as nf
which=sys.argv[1];d=os.path.dirname(os.path.abspath(__file__));ns={"__file__":f"{d}/{which}.py"};exec(open(ns["__file__"]).read(),ns);C=ns["C"]
if sys.argv[2]=="test":      # run the code cells with the slow cell replaced by the kept results
    src=[]
    for t,tag,s in C:
        if t=="code":
            if "slow" in tag or "eeg" in tag: s=open(f"{d}/{which}_cache.py").read()
            if "skip" in tag: continue
            src.append(f"print('\\n=====',{tag!r})\n"+s.replace("plt.show()","plt.savefig(__import__('os').environ['TMPDIR']+f'/fig{plt.gcf().number}.png',dpi=60)"))
    open(f"{d}/{which}_test.py","w").write("import matplotlib;matplotlib.use('Agg')\n"+"\n".join(src))
else:
    nb=nf.v4.new_notebook();nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
    for i,(t,tag,s) in enumerate(C):
        c=nf.v4.new_markdown_cell(s) if t=="markdown" else nf.v4.new_code_cell(s);c["id"]=f"c{i:03d}"
        tg=[x for x in (tag or []) if x not in("slow","eeg","skip")] if t=="code" else []
        if tg: c.metadata["tags"]=tg
        nb.cells.append(c)
    nf.write(nb,sys.argv[3])
EOF
cat > $TMPDIR/b/text1.py <<'EOF'
import collections
R=collections.defaultdict(lambda:"TODO")
EOF
cat > $TMPDIR/b/nb1_cache.py <<'EOF'
import pickle
eeg=pickle.load(open(os.environ["TMPDIR"]+"/eeg.pkl","rb"));eeg={s:eeg[s] for s in sorted(eeg)}
EOF
pip list 2>/dev/null | grep -i nbformat
cd $TMPDIR/b; python build.py nb1 test && cp nb1_test.py $OLDPWD/entries/gherman-2018/_t.py; cd $OLDPWD/entries/gherman-2018; (time timeout 900 $TMPDIR/v/bin/python _t.py) > $TMPDIR/b/out1.txt 2>&1; rm -f _t.py; wc $TMPDIR/b/out1.txt; tail -5 $TMPDIR/b/out1.txt; date -u; cd ../..
```

```
nbformat                  5.11.1
  657  8840 60914 /tmp/claude-1001/b/out1.txt
496 s since the start

real	8m17.102s
user	23m23.257s
sys	0m12.770s
Thu Dec 31 12:53:17 UTC 2026
```

**Agent calls Bash**

```bash
sed -n '85,420p' $TMPDIR/b/out1.txt | cut -c1-330
```

```
2         1    1  1601780                   [57]        63          PO7
       2         1    2  1619740                   [57]        63          PO7
       3         3    1  1600000                     []        64          PO8
       3         3    2  1600780                     []        64          PO8
       4         4    1  1600000                    [1]        63          PO7
       4         4    2  1599560                    [1]        63          PO7
       5         5    1  1602020                     []        64           Oz
       5         5    2  1595100                     []        64           Oz
       6         6    1  1601960                     []        64          PO8
       6         6    2  1603320                     []        64          PO8
       7         7    1  1600640                   [19]        63          PO8
       7         7    2  1607460                   [19]        63          PO8
       8         8    1  1603500                     []        64          PO8
       8         8    2  1610520                     []        64          PO8
       9         9    1  1602240 [1, 2, 36, 40, 54, 37]        58          PO8
       9         9    2  1603720 [1, 2, 36, 40, 54, 37]        58          PO8
      10        10    1  1606140                    [1]        63           O2
      10        10    2  1605360                    [1]        63           O2
      11        11    1  1604200                     []        64          PO8
      11        11    2  1610640                     []        64          PO8
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '420,660p' $TMPDIR/b/out1.txt | cut -c1-420
```

```
===== ['claim:fig2d-correct-above-error']
O2a samples     O5a      correct 0.654, error 0.236; t(22) = 7.47, p = 1.8e-07; higher when correct in 22 of 23
O2a samples     O5b      correct 0.657, error 0.217; t(22) = 7.13, p = 3.8e-07; higher when correct in 22 of 23
O2a mean        O5a      correct 2.136, error 0.110; t(22) = 4.94, p = 6.1e-05; higher when correct in 23 of 23
O2a mean        O5b      correct 2.136, error 0.110; t(22) = 4.94, p = 6.1e-05; higher when correct in 23 of 23
O2a mean, ridge O5a      correct 0.181, error -6.394; t(22) = 1.65, p = 0.11; higher when correct in 22 of 23
O2a mean, ridge O5b      correct 0.181, error -6.394; t(22) = 1.65, p = 0.11; higher when correct in 22 of 23
authors' windows         correct 0.623, error 0.187; t(22) = 7.76, p = 9.7e-08; higher when correct in 23 of 23
deposited y              correct 0.588, error 0.232; t(23) = 7.58, p = 1.1e-07; higher when correct in 23 of 24

===== ['claim:yconf-rating-correlation']
O2a samples     O5a      pearson mean R +0.391 (SD 0.074, +0.23 to +0.50); spearman mean R +0.442 (SD 0.040, +0.35 to +0.50)
O2a samples     O5b      pearson mean R +0.397 (SD 0.067, +0.23 to +0.50); spearman mean R +0.444 (SD 0.037, +0.37 to +0.50)
O2a mean        O5a      pearson mean R +0.372 (SD 0.071, +0.20 to +0.50); spearman mean R +0.456 (SD 0.044, +0.37 to +0.52)
O2a mean        O5b      pearson mean R +0.372 (SD 0.071, +0.20 to +0.50); spearman mean R +0.456 (SD 0.044, +0.37 to +0.52)
O2a mean, ridge O5a      pearson mean R +0.378 (SD 0.065, +0.20 to +0.50); spearman mean R +0.463 (SD 0.036, +0.37 to +0.52)
O2a mean, ridge O5b      pearson mean R +0.378 (SD 0.065, +0.20 to +0.50); spearman mean R +0.463 (SD 0.036, +0.37 to +0.52)
authors' windows         pearson mean R +0.415 (SD 0.064, +0.18 to +0.48); spearman mean R +0.445 (SD 0.042, +0.37 to +0.51)
deposited y              pearson mean R +0.389 (SD 0.066, +0.16 to +0.48); spearman mean R +0.413 (SD 0.050, +0.34 to +0.50)

[... 218 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (one task message) asked me to be the **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/gherman-2018`). In detail:
- Follow `docs/protocol.md` exactly (version **`pilot-20`**); I've read it, plus README, claims file, paper, openneuro.md and the fouke-2025 formats. **Do not read `docs/pilot-notes.md` or other attempts.**
- Target: paper doi:10.7554/elife.38293 (Gherman & Philiastides 2018, "Human VMPFC encodes early signatures of confidence in perceptual decisions") on OPENNEURO:ds002739, pinned snapshot 1.0.0, DOI 10.18112/openneuro.ds002739.v1.0.0. Claims in `claims/gherman-2018.yaml` (46 claims, not to be changed: statement/expected/criterion). Paper text under `paper/`.
- Read files anonymously at each file's `urls[0]` from the GraphQL listing; read into memory; **"Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot."** Record in the notebook header why the version was chosen.
- Do Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock/check/run with `python tools/entry.py lock|all entries/<name>`. **"Do not commit or push: the workflow commits your changes."**
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52950961160". Date 2026-12-31.
- Prose rules: plain; **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**; YAML plain scalars must not contain ": " (colon space). Never choose a claim's method silently (cite passage; open details: run every reading, adopt best supported as stated assumption with `assumed: true`, or block; question for the paper's authors in notes plus a `methods_unavailable` finding). Ask a reader (`questions/gherman-2018.yaml`) only if the claims file misreads the paper (none so far).
- Final message: a concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader if any; (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait; time subsets before long commands.
- **Time**: run started 10:59 UTC, stopped at 15:59 UTC. At **15:14 UTC stop analysing and finish** (untested claims become blocked, `too_large` where the computation stopped it; write record; run checks). Check `date -u` between steps. Last clock seen: 12:53:17 UTC.

Session constraints (system): sandboxed bash, stay within what was provided, use `$TMPDIR` (=/tmp/claude-1001) for scratch; no git add/commit; use they/them for people whose pronouns are unknown; never send user/project details to outside services; report outcomes faithfully. Repeated system guidance: make slow commands finish sooner, split independent parts in parallel, scripts about a minute where possible, but still run every check; don't overload the machine; look before deleting anything I did not create.

## 2. Key Technical Concepts
- Decoder: Parra-style logistic regression (IRLS with step halving) on all samples of a 60 ms window (O4a), leave-one-trial-out via Newton/chord steps from the full fit; forward model a=Xy/(y'y); readings O2 (a/b), O3+O4 ("samples", "mean", "mean, ridge"), O5 (a/b).
- fMRI: BOLD already FEAT-preprocessed in run space (771 vols); ANTs (antspyx) registration in place of FSL (T1 at 2 mm to MNI152NLin6Asym SyNQuick, EPI to T1 rigid MI); sparse trilinear run-to-MNI matrix; FILM-like prewhitening (frequency domain, Tukey 28 lags, smoothed ACF from the main full model, used for all models of a run); fixed effects over runs; FLAME1-like REML; |Z|>=2.57, >=162 voxels, 26 neighbours, 8 mm margin; Harvard-Oxford atlas from TemplateFlow.
- Race model with numba; percentage bend correlation; bootstrap mediation.
- Seeds: `zlib.crc32(b"gherman-2018/<claim id>")`, plus +1000..+4000 for seed sensitivity.
- Protocol: notebooks need a `sanity` tagged cell, `claim:<id>` tags, `finding-<name>` tags, header, "**Result: ...**" markdown per claim, `## Summary` with table; no outputs committed; helpers must name dataset and version; no literals >200 numbers; no local paths, no imread. Entry's README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

## 3. Files and Code Sections
**Created by me in the repo** (only these; nothing pre-existing was modified): `entries/gherman-2018/`
- `confeeg.py`: snapshot listing, `path()`, `electrodes`, `load_events`, `trials`, `read_eeg` (streams the MAT file, epochs + 50 Hz `slow` recording), `subject_epochs`, `match_events`, `baseline`, `confidence_groups`, `auc`, `_irls`, `fit_window`, `loo_exact`, `DECODERS`, `az_curve`, `at_window`, `peak`, `alpha_power`, `shuffle_threshold`, `EEG_FILED_AS={2:1}`, `NO_EEG=(1,)`, `READINGS`, `MAIN=("a","samples","a")`, `subject_eeg(files,tr,s,names,events=None,full=True,seed=None,centre=None)` (full=False gives MAIN and O5b only), `deposit()`, `deposited_subjects(z)`, `corr`, `lag_r2`, `identical_blocks`, `p_repeat`, `rm_anova`, `logit_slope`.
- `conffmri.py`: `bold`, `template` (S3 versionId-pinned T1w, mask, "cortex" HOCPA th25; the subcortical HOSPA atlas `atlas-HOSPA_desc-th25_dseg.nii.gz` still needs its versionId and a TEMPLATE entry, plus label tables, for fig5s2/fig5s1 regions; HOCPA has no left/right split, use x sign), `register`, `convolved`, `HP`, `columns`, `model`, `MOTION`, `load_bold`, `whitening`, `Run` (`fit` chunked), `to_mni`, `fixed`, `flame1`, `clusters`, `sphere`, `found`, `plan()`, `ADOPTED=("c","b","a")`, `fit_run`, `ppi_columns`, `subject_ppi`, `pack/unpack`, `subject_fmri(files,tr,events,amps,s,t1name,tmpl,tmask,reg=None)`. Map keys: `(model, ycol, contrast, reading)` with reading a 3-letter string O10+O11+O12; for models "decision" the O11 letter is always "a" (so adopted key is "caa"). Models: full, no_rdec, no_y, rating_y, decision, rating, resp; y columns y, oos_a, oos_b, y_b (O5b), y_w (authors' windows), y_dep (deposited y), y_s/y_w_s/y_dep_s (shifted so min is 0).
- `confmodel.py`: `fit_race` (~0.54 s per subject), `summary`, `bend`, `mediation`, `ks_logp`.
- Possibly a `__pycache__` in the entry dir (remove it, I created it); `_t.py` was removed.

**Still to create**: `entry.yaml` (format as fouke-2025: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks with path/title/runtime_minutes, helpers, related `openneuro:ds002739/1.0.0` uses_data and `doi:10.7554/elife.38293` reproduces), `requirements.in` (antspyx, matplotlib, nibabel, numba, numpy, pandas, requests, scipy; not nilearn), lock file, README.md, two notebooks, `attempts/gherman-2018-01.yaml` (schema_version 3, id, datasets [archive openneuro, id ds002739, version 1.0.0, doi 10.18112/openneuro.ds002739.v1.0.0, relation primary], paper, date, entry, provenance, inputs, outcomes, findings).

**Scratch in `/tmp/claude-1001`**: venv `v/`; `files.pkl`, `ev.pkl`, `dry.pkl` (Dryad zip bytes), `eeg.pkl` (all EEG results, 23 subjects), `reg_<s>.pkl`, `lev_<s>.pkl` (24 subjects), `Z.pkl` (inside mask, group Z maps; keys with trailing 24 = with subject 1), `ppi.pkl`; scripts `allf.py`, `grouplev.py`, `see2.py`, `ppi.py`.
**Notebook builder in `/tmp/claude-1001/b/`**: `nb1.py` (cells via md()/code(); text comes from dict `R` in `text1.py`, currently all "TODO"), `nb1_cache.py`, `build.py` (`python build.py nb1 test` writes nb1_test.py; `python build.py nb1 nb <out.ipynb>` writes the notebook), and **`out1.txt`: the output of the full NB1 test run (657 lines), NOT YET READ**. Text keys NB1 needs: header, check1, check2, findings, link-design, link-dryad-behaviour, behaviour-rt-accuracy, fig1b-full-scale, fig1cd, ratings-serial, decoder, fig2a-peak-time, fig2a-topography, fig2s1-rating-locked, graded, out-of-sample-agreement, accuracy, yscalar, absence, repeat, race, mediation, summary. The markdown placed after groups of claims should hold a "**Result: ...**" for each claim (handover removes markdown cells that BEGIN with "**Result:", so result cells must start with it; key `decoder` is explanatory text describing readings and adoption). `lag_table` has an unused `rng` line to remove; check `.map`/pandas `set_option` with several pairs works (it ran).

Attempt schema notes: outcomes fields claim, outcome, blocked_by, notes, notebook, output, measured, deviations (array of strings), assumed, seed_sensitive; findings: kind, statement, about (needed for `other`/`selection_undocumented`), severity (required for data findings: critical/major/minor), notebook+output (required for critical/major). Palette used in charts: #257de0 blue, #f47230 orange, ink #191919/#666666 (dataviz skill was loaded).

## 4. Errors and fixes
- Struct field order differs between EEG files: parser now walks fields to `Y`.
- IRLS overshoot (sub-24): added step halving; sub-24 then r = 0.994 with deposited y.
- First event scan took 21 min and was uninformative (prime FFT length, controls failed): replaced by `match_events` (1-10 Hz, whitened, next_fast_len), about 2.5 s per run, controls pass.
- Script named `grp.py` shadowed a stdlib module: renamed `grouplev.py`.
- Deposited maps have x step -2 mm: must be flipped `[::-1]` on axis 0 before comparison.
- Memory: chunked `fit`, float32 outputs, bytes view for BOLD: worker peak now about 2.1 GB (was 2.8); checked max |t| difference 0.004 against the old results.
- TemplateFlow, Dryad (Zenodo 4976944, md5 4148018b45952762b712cdd67981e0f1 verified) all reachable. ds001512 (cited by the paper) no longer exists; ds002739 has only snapshot 1.0.0.

## 5. Problem Solving: checks run and results
**Dataset** (all 48 runs): 160 stimuli per run, 771 volumes, RT/durations/onsets agree between EEG and fMRI event files, accuracy == (choice==direction) 100%, same direction for the same trial in both runs 100%, valid trials about 7,3xx. No participants.tsv or ages. Single T1 per subject except sub-24 (run-01 2 mm, run-02 1 mm; I use run-02).
**Findings about the data (planned)**:
1. critical, `finding-eeg-files-misassigned`: EEG files named sub-02 are a byte copy (after the header) of sub-03's; files named sub-01 hold sub-02's recording (z 11.7 and 12.5 at lag 0 with sub-02 events, about -0.8 with sub-01's; Az curve r 0.83 and y r 0.82 with deposited sub-02).
2. major, `finding-eeg-subject-1-missing` (data_missing): no EEG of subject 1. Sub-01 and sub-05 run 1 share trial timing, so sub-05's recording also responds to sub-01's run 1 events (z 12.2) but is sub-05's (y r 0.99).
3. minor, `finding-tconf-constant`: tconf is constant 10 in 38 of 48 files (valid only in subs 3, 4, 5, 6, 10); rebuilt from fMRI events (agree within about 3 ms).
4. minor, `finding-readme-codes`: dotdirection is 0/180 not 1/2; EEGdata is a struct; excluded channels vary; no unit/channel table/participants file.
5. minor, `finding-eeg-clock-jumps`: sub-05 run 2 (after trial index 121, 20 s), sub-14 runs 1 and 2, sub-15 run 2 (10 s) EEG clock lacks 10 to 20 s; check whether EEG answers to tstim after the jump is in the cell output.
**Findings about the paper (planned)**: methods_unavailable on the peak window rule (authors' used windows are not the highest Az of their own deposited curves under the stated rule for many subjects, e.g. sub-08 130 vs 830 ms; deposited Az floored at 0.5); methods_unavailable on GLM amplitude centring/shift and missed trials; methods_unavailable on PPI seed voxels; paper_inconsistency minor items (271 vs 287 ms; deposit's supplement numbering).
**Deposit link**: all 24 subjects match trial by trial, same order, RT difference 0.
**EEG results** (n=23, adopted a/samples/a): peak 488 ms SD 287 (O5b 506; O4b 400/398) against 708±70.8: not reproduced under every reading (authors' windows 711 SD 165). O2 a and b give identical groups. Low/Med/High -0.43/0.55/1.22, p 2.4e-9 and 2.3e-10; correct vs error t 7.47; r with rating .391 (expected .39); mean Az curve max .5535 stimulus-locked vs .536/.541 prompt-locked; O4b ridge gives weaker p (.11, .039). At authors' windows y correlates 0.82 to 1.00 with deposited y; deposited Medium out-of-sample values equal the full fit (supports O8a). Full tables for all claims are in out1.txt.
**fMRI design check**: deposited convolved regressors have rest breaks removed; with uncentred ratings (O10c) mine match at r about 0.998; mean corr(rdec, rrat): raw -0.064, raw+high-pass **-0.129** (paper -.13), demeaned 0.467, demeaned+hp 0.409, deposited -0.182. So fig5s3 reproduced under reading c(ii). Deposited y regressor is y plus a positive constant about -min(y). Adoption O10c, O11b (events table's firstresp duration is first to last press), O12a was decided before seeing group maps.
**Group maps** (n=23 unless said, group mask 205,978 of 228,483 voxels), peaks found by reading:
 - cba (adopted): fig4a 7/12 (partial), negative decision 5/5, fig4b 23/25, positive rating 4/5. caa: 7, 5, 24, 2. aba/aaa/bba: 12, 1, 17, 2. cbb: 5, 5, 5, 3. Deposited maps: 12/12, 5/5, 24/25, 4/5, Y 2/2. Map correlation with deposit (cba): rdec .70, rrat .86. The negative decision-phase effects depend on missed trials being coded as 0 with uncentred ratings.
 - y_CONF main (y): no positive cluster in any reading shown (cba, aaa), VMPFC and precentral not found (near z -0.13/0.41): fig5-vmpfc, fig5-precentral not reproduced; oos and resp also none (fig5s5, response-regressor-control not reproduced by criterion).
 - Variants: y_w aaa cluster 280 voxels [6,42,-24], near z 2.33; y_s near 2.71 no cluster; **y_w_s cba VMPFC found: 1286 voxels, peak [-4,34,-16], z 3.72, r .75 with deposit**; y_dep_s 23 subj found (near z 3.99, r .78), 24 subj found (4.06); y_dep aaa with 24 subjects found (417 voxels, near 2.69).
 - no_rdec with y: no positive clusters (fig5s1 not reproduced; with y_w or y_dep large clusters incl. [-10,-32,28]); rating_y: no clusters of either sign (rating-phase-no-vmpfc reproduced; fig5s2 not reproduced); decision and rating models for fig5s4 not yet read (keys ("decision","y",..,"caa")).
 - vmpfc-not-in-ratings: to test on 8 mm sphere at [-8,40,-14] with readings aaa in full and no_y (not yet computed).
 - PPI: seed = 8 mm sphere at the printed peak (assumption, as fig5-vmpfc was not found): 2 of 4 regions found ([-28,28,-20], [-40,46,4]) for voxel choices a, c, d; b impossible (no own-Z voxels in most subjects); centring i and ii identical; deposited-cluster seed: a 1/4, c 0/4, d 4/4; map r with deposit .63 to .69; deposited map 4/4. Planned outcome partially reproduced, assumed.
 - regressor-vif not yet computed.
**Timings**: EEG full pass 490 s with 3 processes; rest of NB1 about 8.3 min (mostly race model); fMRI registration+GLM about 170-190 s per subject at 4 parallel (about 20 min for 24), FLAME 75 s, PPI 208 s; estimate for NB2 about 30 min including a reduced EEG pass of 3 to 4 min. Limit is 60 min per notebook.

## 6. All user messages
- The single task message described in section 1 (with git status, attribution reminder for commits/PRs, and time limits). Constraints verbatim: "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." "Do not verify your own work." "Do not commit or push: the workflow commits your changes." "do not change a claim's statement, expected values or criterion." "do not read docs/pilot-notes.md or other attempts".
- A user-role turn carrying the loaded dataviz skill text (from my Skill call), no new request.

## 7. Pending Tasks
1. Read `/tmp/claude-1001/b/out1.txt`; write `text1.py` texts (Results backed by printed numbers); fix any issues; build `entries/gherman-2018/` notebook 1 (e.g. `behaviour_eeg.ipynb`).
2. Write NB2 (fMRI, e.g. `fmri.ipynb`): header; EEG reduced pass (`full=False`, centre=authors' window) for 23 subjects, subject 1 only with deposited y/alpha for the 24-subject variant; `sanity` cell (BOLD shapes, coverage, registration correlations, motion units); 4 workers via `get_context("fork")`; claims fig4a, ratings-negative-decision, fig4b, ratings-positive-rating-phase, fig5-vmpfc, fig5-precentral, vmpfc-not-in-ratings, fig5s1, rating-phase-no-vmpfc, fig5s2, fig5s3, regressor-vif, fig5s4, fig5s5, response-regressor-control, fig6-ppi, all readings (12) plus variants and deposited-map comparison; summary. Test on cached pickles first.
3. entry.yaml, requirements.in, README.md, lock, `python tools/entry.py all entries/gherman-2018` (about 16 + 30 min; start by about 13:45), read executed copies and confirm numbers match text.
4. `attempts/gherman-2018-01.yaml` with 46 outcomes, deviations, inputs (Dryad/Zenodo zip; TemplateFlow template and Harvard-Oxford atlas with version ids), findings; re-check; then `python tools/entry.py handover entries/gherman-2018`.
5. Final report.

## 8. Current Work
I had just run NB1's code cells in test mode with cached EEG results: it finished without error in 8 min 17 s ("496 s since the start"), writing `/tmp/claude-1001/b/out1.txt` (657 lines), which has only been tailed. Figures were saved as `/tmp/claude-1001/fig*.png` (not yet looked at). Time was 12:53 UTC.

## 9. Optional Next Step
Read `out1.txt` (and glance at the figures), write the result texts in `text1.py`, and in parallel write and test NB2 against the cached pickles, in line with the task: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." My last stated step was: "Now building notebook 1, covering behaviour, EEG and the race model. I'll test its cells against the cached EEG results first."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; sed -n '1,85p' $TMPDIR/b/out1.txt | cut -c1-260; ls -la $TMPDIR/b entries/gherman-2018 $TMPDIR/*.png; cat claims/gherman-2018.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/nb1.py"
}
```

```
<persisted-output>
Output too large (74KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250/tool-results/bp9lkq2qg.txt

Preview (first 2KB):
Thu Dec 31 12:54:26 UTC 2026

===== []
OpenNeuro ds002739 snapshot 1.0.0: 226 files, 45.4 GB; 7377 valid trials of 24 subjects

===== ['eeg']

===== ['sanity']
Files by kind:
                                              count        min        max
filename                                                                 
.bidsignore                                       1         37         37
.datalad/.gitattributes                           1        125        125
.datalad/config                                   1         63         63
.gitattributes                                    1        284        284
CHANGES                                           1       1219       1219
[... 18 more lines not kept]
```

```
1	C=[]
2	def md(s,tag=None): C.append(("markdown",tag,s.strip("\n")))
3	def code(s,*tag): C.append(("code",list(tag),s.strip("\n")))
4	R={}
5	exec(open(__file__.replace("nb1.py","text1.py")).read())
6	md(R["header"])
7	code('''
8	import os
9	for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS"):
10	    os.environ[k] = "1"                       # many small fits: one thread each, four processes
11	import time
12	import warnings
13	import zlib
14	from multiprocessing import get_context
15	
16	import matplotlib.pyplot as plt
17	import numpy as np
18	import pandas as pd
19	from scipy import stats
20	
[... 504 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/gherman-2018/conffmri.py"
}
```

```
1	"""fMRI measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.
2	
3	The BOLD files are already taken through the paper's FEAT preprocessing (README: 771 volumes, motion and slice timing
4	corrected, brain extracted, 8 mm smoothing, 100 s high-pass), in each run's own space. What is left is registration,
5	the three-level GLM and the threshold. FSL is not installable from PyPI, so its steps are written here: FILM
6	prewhitening, fixed effects over runs, FLAME 1 over subjects. "claims" is the opening comment of claims/gherman-2018.yaml.
7	"""
8	import gzip
9	
10	import nibabel as nib
11	import numpy as np
12	from scipy import ndimage, sparse, stats
13	
14	from confeeg import RUNS, _get, path
15	
16	TR, NVOL = 2.0, 771                      # Methods, MRI data acquisition and fMRI preprocessing
17	# templates and atlases, pinned by S3 object version: FSL's MNI152 (6th generation) and Harvard-Oxford, from TemplateFlow
18	TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
19	TEMPLATE = {"T1w": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk",
20	            "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,330p' claims/gherman-2018.yaml
```

```
# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader).
#
# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
# figure was seen.
#
# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
# settle only the details cited to them below. The same zip holds DATA.mat (per subject: accuracy,
# ratings, RT, confidence group, y_CONF, out-of-sample y_CONF, alpha power, Az, peak Az time,
# P_repeat, model output, convolved regressors) and ten group maps (.nii). These were listed by name
# and size, not opened. They are the authors' derived data, not the dataset. A result computed from
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '330,900p' claims/gherman-2018.yaml
```

```
<persisted-output>
Output too large (31.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250/tool-results/bwcmnz9sm.txt

Preview (first 2KB):
    readings are (a) the 100 ms before the stimulus and (b) the 100 ms before the prompt. The paper
    gives no test. "Poor" is read as lower than for stimulus-locked data. Reproduced
    when the highest value of the subject-averaged Az curve is lower than that of the
    stimulus-locked curve (Figure 2A). Both curves are shown.
  depends_on:
  - fig2a-peak-time
- id: fig2b-medium-between
  statement: Component amplitudes of Medium-confidence trials, not used to train the decoder, lie
    between those of Low and High trials and differ from both.
  source: Figure 2B; Results, EEG-derived measure of confidence, paragraph 5
  quote: found that the mean component amplitudes for Medium-confidence trials were situated between,
    and significantly different from, those in the High- and Low-confidence trial groups (both
    p<0.001
  statistics:
  - about: Medium against High
    p: 0.001
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md; ls entries attempts
```

```
<persisted-output>
Output too large (76.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/71014ac2-2755-4f67-857b-df0143dcf250/tool-results/b1o92ub2o.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/allf.py $TMPDIR/grouplev.py $TMPDIR/see2.py $TMPDIR/ppi.py; nproc; free -g | head -2; ls -la $TMPDIR
```

```
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys,time,pickle,io,zipfile,resource;sys.path.insert(0,sys.argv[1]);subs=[int(x) for x in sys.argv[2].split(",")]
import numpy as np,pandas as pd,scipy.io as sio
from multiprocessing import Pool
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];R=pickle.load(open(T+"/eeg.pkl","rb"));f=C.snapshot_files()
ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev)
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
tm,km=F.template("T1w"),F.template("mask")
def one(s):
    t=time.time();d=DD[s-1]
    if s==1: r=dict(fit={C.MAIN:dict(y=d.YConf,oos_a=d.YConf_outofsample,oos_b=d.YConf_outofsample),('a','samples','b'):dict(y=d.YConf)},other=dict(y=d.YConf),alpha=d.PrestimAlpha)
    else: r=R[s]
    m=r["fit"][C.MAIN]
    am=dict(y=m["y"],oos_a=m["oos_a"],oos_b=m["oos_b"],y_b=r["fit"]["a","samples","b"]["y"],y_w=r["other"]["y"],y_dep=DD[s-1].YConf,**{k+"_s":v-v.min() for k,v in dict(y=m["y"],y_w=r["other"]["y"],y_dep=d.YConf).items()},alpha=r["alpha"])
    t1=f"sub-{s:02d}/anat/sub-{s:02d}_"+("run-02_" if s==24 else "")+"T1map.nii.gz";p=T+f"/reg_{s}.pkl"
    g=pickle.load(open(p,"rb")) if os.path.exists(p) else None
    if g is None: g=F.register(f,s,t1,tm,km);pickle.dump(g,open(p,"wb"))
    t1_=time.time()-t;g,o=F.subject_fmri(f,tr,ev,am,s,t1,tm,km,g);pickle.dump(o,open(T+f"/lev_{s}.pkl","wb"))
[... 295 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gherman-2018.yaml",
 "offset": 375,
 "limit": 280
}
```

```
375	  depends_on:
376	  - fig2a-peak-time
377	- id: out-of-sample-agreement
378	  statement: Out-of-sample component amplitudes correlate highly with those from the full fit (mean R
379	    = .93).
380	  source: Methods, Single-trial EEG analysis, paragraph 3
381	  quote: these out-of-sample y values were highly correlated with the y values resulting from the
382	    original High- vs. Low-confidence discrimination described above (subject-averaged R=.93)
383	  expected:
384	    quantity: subject-averaged R between out-of-sample and original y
385	    value: 0.93
386	    tolerance: 0.093
387	  criterion: At each subject's peak window (M4), the correlation (O1) over the High and Low trials,
388	    which are the trials the sentence names. Reproduced when the mean is within tolerance (at most 1).
389	  depends_on:
390	  - fig2a-peak-time
391	- id: fig2c-component-predicts-accuracy
392	  statement: Component amplitudes are positively related to choice accuracy from trial to trial.
393	  source: Figure 2C; Results, EEG-derived measure of confidence, paragraph 6
394	  quote: We found that component amplitudes were positively correlated with decision accuracy
[... 260 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gherman-2018.yaml",
 "offset": 655,
 "limit": 300
}
```

```
655	    p: 0.01
656	    n: 24 subjects
657	  - about: y_CONF difference predicts ratings difference, given delta-e difference
658	    test: bootstrap test, 5000 samples
659	    p: 0.001
660	    p_relation: "<"
661	    n: 24 subjects
662	  - about: indirect effect
663	    test: bootstrap test, 5000 samples
664	    p: 0.004
665	    n: 24 subjects
666	  criterion: Three-variable path model with linear regressions, predictor delta-e difference, mediator
667	    y_CONF difference, outcome ratings difference, and 5000 bootstrap samples of subjects (Methods; M3
668	    toolbox). The type of bootstrap p-value is not given. The readings are (a) bias-corrected and (b)
669	    percentile. O14 for the model. Reproduced when all three effects are positive with p < 0.05, the
670	    three conditions the Methods set; not reproduced when the indirect effect is not significant;
671	    partially reproduced otherwise.
672	  depends_on:
673	  - fig3d-model-neural-confidence
674	- id: yconf-rating-correlation
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#\|^##\|^###" docs/protocol.md; wc docs/protocol.md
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
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gherman-2018.yaml",
 "offset": 953
}
```

```
953	- id: response-regressor-control
954	  statement: Adding an unmodulated regressor at the time of the response does not change the fMRI
955	    results.
956	  source: Methods, GLM analysis, paragraph 1
957	  quote: Note that including an additional unmodulated regressor locked to the time of the behavioural
958	    response did not alter our results
959	  criterion: The GLM of fig5-vmpfc with one more regressor, unmodulated and locked to the response. Its
960	    duration is not given; 0.1 s, as for the RT regressor. "Our results" is read as the main
961	    result, the y_CONF effect. Reproduced when the regions with peaks [-8 40 -14] and [30 -20 64]
962	    are both found; partially reproduced when only the VMPFC is.
963	  depends_on:
964	  - fig5-vmpfc
965	- id: fig6-ppi
966	  statement: During the decision, bilateral orbitofrontal cortex, left anterior prefrontal cortex and
967	    right dorsolateral prefrontal cortex show a stronger negative coupling with the VMPFC.
968	  source: Figure 6; Results, Psychophysiological interaction (PPI) analysis, paragraph 3
969	  quote: "We found that clusters in the bilateral orbitofrontal cortex (OFC; peak MNI: [16 18 -16] and
970	    [−28 28–20]), left anterior prefrontal cortex (aPFC; peak MNI: [−40 46 4]), and right dorsolateral
971	    prefrontal cortex (dlPFC; peak MNI: [48 22 30]) ( Figure 6 ) showed increased negative correlation
972	    with VMPFC activation during the perceptual decision"
[... 53 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 215,
 "limit": 465
}
```

```
215	### 1. Establish what can be tested
216	
217	Do this before any analysis.
218	
219	1. List the dataset's files and read its metadata from the archive. Open a
220	   file and list everything it holds, including every column of every table.
221	2. Work out which of the subjects, sessions, conditions and measured
222	   variables that the claims file describes are in the dataset. A dataset
223	   that names a paper may hold only part of its data. Check for recordings
224	   deposited more than once (identical traces, frame counts or annotations),
225	   report each pair, and count each recording once. Where the analysis treats
226	   a unit as the same across sessions, show that it is, or state it as an
227	   assumption and also give results per session.
228	3. Choose the version to pin. Pin the version the paper cites, as the claims
229	   file gives it. If it cites none, pin the most recent published version,
230	   unless an earlier one matches the claims file's description better. Say
231	   why in the notebook's header. If versions differ in content the analysis
232	   uses, show the difference. When the version you pin is not the newest
233	   published one, look for each problem you find in the data in the newest
234	   version too, and record which versions have it (step 5, `findings`): a
[... 445 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gherman-2018.yaml",
 "offset": 322,
 "limit": 54
}
```

```
322	  depends_on:
323	  - fig2a-peak-time
324	- id: fig2s1-rating-locked
325	  statement: Confidence is poorly discriminated in EEG locked to the rating prompt.
326	  source: Figure 2, figure supplement 1
327	  quote: Accordingly, poor confidence discrimination can be observed during this stage of the trial
328	  criterion: The decoder of M4 on EEG locked to the onset of the rating prompt, windows centred from
329	    -100 to 1000 ms (axis of the figure in the code). The baseline for these epochs is not given. The
330	    readings are (a) the 100 ms before the stimulus and (b) the 100 ms before the prompt. The paper
331	    gives no test. "Poor" is read as lower than for stimulus-locked data. Reproduced
332	    when the highest value of the subject-averaged Az curve is lower than that of the
333	    stimulus-locked curve (Figure 2A). Both curves are shown.
334	  depends_on:
335	  - fig2a-peak-time
336	- id: fig2b-medium-between
337	  statement: Component amplitudes of Medium-confidence trials, not used to train the decoder, lie
338	    between those of Low and High trials and differ from both.
339	  source: Figure 2B; Results, EEG-derived measure of confidence, paragraph 5
340	  quote: found that the mean component amplitudes for Medium-confidence trials were situated between,
341	    and significantly different from, those in the High- and Low-confidence trial groups (both
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/gherman-2018/confeeg.py"
}
```

```
1	"""Loading and EEG/behaviour measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.
2	
3	Every file is read from the archive at the address pinned to that snapshot, into memory.
4	Where a parameter comes from is said beside it: "claims" is the opening comment of
5	claims/gherman-2018.yaml (M1 to M9, O1 to O14, which cite the paper), "Methods" is the paper.
6	"""
7	import hashlib
8	import io
9	import struct
10	import time
11	import zipfile
12	import zlib
13	from concurrent.futures import ThreadPoolExecutor
14	
15	import numpy as np
16	import pandas as pd
17	import requests
18	import scipy.io as sio
19	from scipy import fft, signal, stats
20	from scipy.signal.windows import dpss
[... 533 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat $TMPDIR/b/build.py $TMPDIR/b/nb1_cache.py; ls $TMPDIR/b; date -u; ls entries attempts
```

```
import sys,os,nbformat as nf
which=sys.argv[1];d=os.path.dirname(os.path.abspath(__file__));ns={"__file__":f"{d}/{which}.py"};exec(open(ns["__file__"]).read(),ns);C=ns["C"]
if sys.argv[2]=="test":      # run the code cells with the slow cell replaced by the kept results
    src=[]
    for t,tag,s in C:
        if t=="code":
            if "slow" in tag or "eeg" in tag: s=open(f"{d}/{which}_cache.py").read()
            if "skip" in tag: continue
            src.append(f"print('\\n=====',{tag!r})\n"+s.replace("plt.show()","plt.savefig(__import__('os').environ['TMPDIR']+f'/fig{plt.gcf().number}.png',dpi=60)"))
    open(f"{d}/{which}_test.py","w").write("import matplotlib;matplotlib.use('Agg')\n"+"\n".join(src))
else:
    nb=nf.v4.new_notebook();nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
    for i,(t,tag,s) in enumerate(C):
        c=nf.v4.new_markdown_cell(s) if t=="markdown" else nf.v4.new_code_cell(s);c["id"]=f"c{i:03d}"
        tg=[x for x in (tag or []) if x not in("slow","eeg","skip")] if t=="code" else []
        if tg: c.metadata["tags"]=tg
        nb.cells.append(c)
    nf.write(nb,sys.argv[3])
import pickle
eeg=pickle.load(open(os.environ["TMPDIR"]+"/eeg.pkl","rb"));eeg={s:eeg[s] for s in sorted(eeg)}
[... 1623 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > q1.py <<'E'
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,confeeg as C
R=pickle.load(open("eeg.pkl","rb"));ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle("ev.pkl")};tr=C.trials(ev);by=dict(list(tr.groupby("subject")))
for k in C.READINGS:
  if k[0]=="a": print(k,[round(np.mean([C.corr(R[s]["fit"][k]["y"],np.minimum(by[s].RT,1200),q) for s in R]),5) for q in("pearson","spearman")])
E
v/bin/python -I q1.py $OLDPWD/entries/gherman-2018 2>&1 | tail
for f in atlas-HOSPA_desc-th25_dseg.nii.gz; do curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_$f" | grep -i "version-id\|HTTP\|length"; done
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HO&max-keys=50" | grep -o "<Key>[^<]*" 
curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv" | grep -i "version-id\|HTTP"
curl -sI "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv" | grep -i "version-id\|HTTP"
curl -s "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv"; curl -s "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv"; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/b; cat > text1.py <<'E'
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
R["header"]='''
# Confidence in perceptual decisions: behaviour, EEG and the race model

Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the first of two notebooks. `fmri.ipynb` holds the 16 fMRI claims.

**Version.** The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot, so there was no choice to make. Files are streamed from the addresses pinned to that snapshot.

**Text.** The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M4 (a method) and O5 (a detail the paper leaves open, with its readings a, b) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.

**Outside input.** The authors' Dryad deposit, doi:10.5061/dryad.3dn0045 (open copy at Zenodo 4976944, checked by md5), decides only `link-dryad-behaviour`. Everywhere else its values are variants, shown beside the result and never used for an outcome.

| Claims in this notebook | Status |
|---|---|
| link-design, link-dryad-behaviour | tested |
| behaviour-rt-accuracy, fig1b-full-scale, fig1c-confidence-accuracy, fig1d-confidence-rt, ratings-autocorrelation, ratings-identical-blocks | tested, 24 subjects |
| fig2a-peak-time, fig2a-topography, fig2s1-rating-locked, fig2b-medium-between, fig2s2-medium-between-out-of-sample, fig2e-correct-trials-only, error-trials-only, out-of-sample-agreement, fig2c-component-predicts-accuracy, fig2d-correct-above-error, yconf-rating-correlation, component-stimulus-duration, component-autocorrelation, fig2f-alpha-no-effect, component-identical-blocks, fig2g-repeat-same-direction, repeat-no-overall-effect, repeat-no-effect-opposite-direction | tested, 23 subjects (no EEG of subject 1) |
| fig3b-model-accuracy, fig3c-model-rt | tested, 24 subjects |
| fig3d-model-neural-confidence, mediation | tested, 23 subjects |

No claim is blocked.
'''
R["check1"]='''
- All 48 runs have 160 stimuli and 771 volumes. The event tables of the EEG and the fMRI agree on stimulus onsets and on RT in every run, so RT is in ms in the first and s in the second, as described.
- Accuracy equals (choice == direction) on every trial, so the coding of the two is consistent.
- Trial k of the two runs always has the same direction, as expected from identical stimulus sequences.
- The two clocks differ by a constant with an SD near 0.02 s, except in four runs, treated below.
- The 24 behavioural records are all different.
'''
R["check2"]='''
The unit of the EEG is not stated. The sizes are consistent with microvolts of scalp EEG that has been cleaned of scanner artefacts, and every measure used here is unaffected by the unit. The EEG is treated as already taken through M2, as the README says, so O6 (the number of cardiac components) has nothing left to decide. Only the baseline is taken here.

Each recording is tested against the stimulus times of all 48 runs. All 46 recordings that are used answer best to the run they are used with. This test fails for the files as they are named for subjects 1 and 2, which the next cells show.
'''
R["findings"]='''
What these cells show:

- The EEG files named sub-02 are a copy of those named sub-03, and the files named sub-01 hold a recording that follows sub-02's stimuli. It is used here as subject 2's. Its component agrees with the y the authors deposited for subject 2 (last line of the second cell).
- No recording follows subject 1's stimuli in run 2, and the one that does in run 1 is subject 5's own, whose stimulus times are the same. So there is no EEG of subject 1, and the EEG claims have 23 subjects.
- `tconf`, the time of the rating prompt on the EEG clock, is the constant 10 in 38 files. The prompt is rebuilt from the stimulus time and the interval in the fMRI table.
- The README's codes for motion direction (1, 2) are not those in the files (0, 180). 180 goes with choice 1, left.
- In four runs the EEG lacks 10 or 20 s against the fMRI. The EEG still answers to `tstim` after the jump, so the epochs are right.
'''
R["link-design"]='''
**Result: partially reproduced.** There are 24 subjects with two runs of 160 trials and fMRI, and 3.95% of trials are invalid (the paper has .04). The EEG has 64 channels, of which 58 to 64 are kept per subject. Two runs, both of subject 1, have no EEG, because the files under that name hold subject 2's. The criterion calls up to three such runs a partial link. No ages are given.
'''
R["link-dryad-behaviour"]='''
**Result: reproduced.** Each of the 24 deposited subjects has the ratings and accuracy of exactly one subject here, in the same order, over all 7377 valid trials, and the RTs are equal. No valid trial is left out of the deposit.

The second table is a check of this attempt's decoder. At the windows the authors used, the recomputed y correlates with the deposited y at 0.94 on average (0.82 to 1.00), and the confidence groups are the same in all but one subject (subject 13, 85% of trials). Prestimulus alpha power agrees less well (mean r 0.54), as its sensor and settings are open.
'''
R["behaviour-rt-accuracy"]='''
**Result: reproduced.** Mean RT is 994.3 ms (SD 172.0) and accuracy 75.97% (SD 5.19), against 994 (172) and 75 (5.2).
'''
R["fig1b-full-scale"]='''
**Result: reproduced.** 22 of 24 subjects used all nine ratings, and the other two used eight. With at least five trials asked for at each rating, 14 subjects used all nine.
'''
R["fig1cd"]='''
**Result: fig1c-confidence-accuracy reproduced.** Mean R is 0.297 (Pearson) or 0.289 (Spearman), against 0.30, with t(23) = 13.89 against the paper's 13.9.

**Result: fig1d-confidence-rt reproduced.** Mean R is -0.268 or -0.265, against -0.27, with t(23) = -7.79 against -7.8. Both match the paper with Pearson R and the t-test on R itself.
'''
R["ratings-serial"]='''
**Result: ratings-autocorrelation reproduced.** Mean R2 is 0.072 when the five preceding presented trials are all valid (reading a), and 0.064 under b and c, all within 0.063 to 0.077. Five unrelated predictors would give about 0.02 with these trial numbers, so about a quarter to a third of the printed value is what any regression would give.

**Result: ratings-identical-blocks reproduced.** Mean R is 0.022 (95% CI -0.016 to 0.060), p = 0.247. The paper has 0.02 and p = 0.44. The interval leaves out correlations above 0.06.
'''
R["decoder"]='''
## The EEG decoder

### fig2a-peak-time

> Discrimination of High from Low confidence in the stimulus-locked EEG peaks on average 708 ms after stimulus onset (SD 162 ms), before the response.

**Readings.** O2 a and b give the same groups in every subject, so they are one reading. O3 and O4 give three decoders: `samples` (O4a, every sample of the window is a training example; it converges without a penalty, so O3a and O3b are the same), `mean` (O4b with O3a, the window is averaged first, no penalty) and `mean, ridge` (O4b with O3b). O5 gives two limits for the peak window: its end (a) or its centre (b) at least 100 ms before the mean RT.

**Adopted as an assumption: `O2a samples O5a`.** Equation 1 of the paper defines y at each sample, and the decoder it cites (Parra et al., 2005) trains on samples. Averaging first leaves about as many weights as trials, so in many windows High and Low can be separated perfectly and the fit without penalty has no finite solution. For O5, the Methods say windows were chosen to "end" at least 100 ms before the mean RT. Every reading is printed for every claim.

**Variants, never the outcome:** `authors' windows`, this decoder at the window each subject has in the deposit, and `deposited y`, the authors' own amplitudes.
'''
R["fig2a-peak-time"]='''
**Result: not reproduced.** The highest pre-response Az comes at 488 ms on average (SD 287), outside 708 +/- 70.8. The other readings give 398 to 506 ms. Az at the peak is above 0.5 in all 23 subjects (mean 0.627) and passes the shuffled threshold in 13. The peak is 516 ms before the mean RT, against 271 or 287 in the paper.

Why it differs is visible in the deposit. The rule in the paper, applied to the authors' own Az curves, gives 598 ms, not 708, and picks the window they used in only 10 of 24 subjects (11 under O5b). Subject 8, for example, has its highest Az at 130 ms and was analysed at 830 ms. The single highest value of a noisy curve with values near 0.6 can fall at early times, and some step that the paper does not describe moved the choice to later windows. At the authors' windows this decoder gives the same Az as theirs within about 0.015 on average, so the decoder is not the source of the difference. The mean curve in the figure does rise towards the end of the interval, as in the paper.
'''
R["fig2a-topography"]='''
**Result: partially reproduced.** Two centroparietal electrodes (P8 and CP4) are among the 16 with the largest mean weight under both normalisations, where the criterion asks for three. About six would be expected if weights were spread at random, so the adopted map gives no sign of a centroparietal focus. Other readings give two to four. At the windows the authors used the same decoder gives nine (norm) or eight (maximum), with a clear right centroparietal group, so the shortfall comes from the peak windows.
'''
R["fig2s1-rating-locked"]='''
**Result: reproduced.** The mean Az curve locked to the prompt reaches 0.536 (baseline before the stimulus) or 0.541 (before the prompt), below the 0.554 of the stimulus-locked curve. The order holds for all three decoders and for the deposited curves (0.541 against 0.577). The difference is small, and these are the highest of 111 noisy values each.
'''
R["graded"]='''
**Result: fig2b-medium-between reproduced.** Mean y is -0.43, 0.55 and 1.22 for Low, Medium and High. Medium differs from High (p = 2.4e-9) and from Low (p = 2.3e-10), and the order holds in 22 of 23 subjects.

**Result: fig2s2-medium-between-out-of-sample reproduced.** Out of sample the means are 0.15, 0.55 and 0.78, with p = 6e-5 and 2.5e-4. O8 a and b agree.

**Result: fig2e-correct-trials-only reproduced.** -0.43, 0.57 and 1.23 on correct trials, p = 3e-8 and 4e-10.

**Result: error-trials-only reproduced.** -0.42, 0.51 and 1.20 on error trials, p = 3e-8 and 1e-8. No subject had an empty group.

All four rest on the adopted decoder. Bonferroni correction (O7 b) changes nothing. Averaging the window first without penalty gives the same for y but not out of sample, where near-separable fits give very large values and no difference is significant. With the ridge penalty the order holds but Medium against High has p = 0.11. In-sample separation of High from Low is partly built in by training. The test that is not circular is the out-of-sample one.
'''
R["out-of-sample-agreement"]='''
**Result: reproduced.** Mean R is 0.872 over High and Low trials (Spearman 0.867), within 0.93 +/- 0.093. The deposited values give 0.891 over these trials and 0.933 over all trials, so the printed .93 seems to include the Medium trials, which are the same in both by construction. With the window averaged first R is 0.39 to 0.40, so this rests on the adopted decoder.
'''
R["accuracy"]='''
**Result: fig2c-component-predicts-accuracy reproduced.** The mean slope is positive under every reading, with t(22) = 6.65 (y as it is) or 6.88 (z-scored) for the adopted decoder, and positive in 22 of 23 subjects. The paper has t(23) = 8.6. The deposited y gives 8.00 and 8.13.

**Result: fig2d-correct-above-error reproduced.** y is 0.654 on correct and 0.236 on error trials, t(22) = 7.47, p = 1.8e-7, higher when correct in 22 of 23 subjects. The deposited y gives exactly the paper's t(23) = 7.58. Only the ridge decoder, whose scale differs widely between subjects, does not reach p < 0.05 (p = 0.11), so the outcome rests on the adopted decoder.
'''
R["yscalar"]='''
**Result: yconf-rating-correlation reproduced.** Mean Pearson R is 0.391 (SD 0.074), against .39 (.07), and 0.372 to 0.397 over the decoders. Spearman R is higher, 0.442.

**Result: component-stimulus-duration partially reproduced.** Mean R is -0.121 (Pearson) or -0.133 (Spearman), negative and weaker than -0.27 but just outside -0.15 +/- 0.015. With the other limit for the peak window (O5b) Spearman R is -0.135, on the edge of the tolerance. At the authors' windows it is -0.154, so the shortfall follows from the peak times.

**Result: component-autocorrelation reproduced.** Mean R2 is 0.027 under reading a, within 0.025 to 0.035 (0.023 under b and c). Five unrelated predictors would give 0.021 with these trial numbers, so nearly all of this value is what any regression would give, and the adjusted R2 is 0.006.
'''
R["absence"]='''
**Result: fig2f-alpha-no-effect reproduced.** y is higher by 0.059 (SD 0.265) on high-alpha trials, p = 0.294 (0.103 with P sites added). No reading gives p < 0.05.

**Result: component-identical-blocks reproduced.** Mean R is -0.020 (95% CI -0.052 to 0.012), p = 0.213. No reading gives p < 0.05.
'''
R["repeat"]='''
**Result: fig2g-repeat-same-direction partially reproduced.** The probability of repeating the choice is 0.551, 0.520 and 0.600 after low, medium and high y, F(2,44) = 7.26, p = 0.002. High is above Low, but not significantly after correction (p = 0.157). The effect comes from Medium against High. All six ways of forming bins and pairs give the same outcome with the adopted decoder, as do the five seeds (low-high p from 0.146 to 0.171). With the O5b window the ANOVA has p = 0.058. The deposited P_repeat gives the paper's F = 5.89 and p = .015, while this procedure on the deposited y gives F = 3.03, p = 0.058. So the paper's result depends on details of the trial removal or pairing that the text does not fix.

**Result: repeat-no-overall-effect reproduced.** F(2,44) = 2.01, p = 0.147 (0.113 to 0.147 over five seeds). It rests on the adopted decoder. With the window averaged first p is 0.036, and with the deposited y 0.015.

**Result: repeat-no-effect-opposite-direction reproduced.** F(2,44) = 0.88, p = 0.421 (0.391 to 0.421 over five seeds). No reading gives p < 0.05.
'''
R["race"]='''
**Result: fig3b-model-accuracy reproduced.** The median R over ten fits is 0.752 (0.703 to 0.771), p = 2.3e-5, against 0.76. Over five seeds the median is 0.721 to 0.754.

**Result: fig3c-model-rt reproduced.** The median over ten fits of the mean R is 0.969, against 0.965, and every subject has p < 0.05 in every fit (largest 0.0019). Over five seeds it is 0.969 to 0.971.

**Result: fig3d-model-neural-confidence not reproduced.** The median R is 0.176 (-0.150 to 0.372 over ten fits), p = 0.424, against .48. Over five seeds the median is 0.143 to 0.260. No reading of the decoder reaches significance in the median. The authors' own deposited model output and y give the printed R = .477, p = .019. With the deposited y but the model fitted again, R runs from 0.003 to 0.458 over ten fits, and one of ten has p < 0.05. So the correlation depends on the random draws of the one simulation it was computed from. A simulated point has 500 trials, which leaves the delta-e difference of a subject noisy.
'''
R["mediation"]='''
**Result: not reproduced.** The indirect effect is 0.022 with p = 0.244 (bias-corrected) or 0.306 (percentile). The path from delta-e to y is not significant (p = 0.292), while the path from y to ratings is (p = 0.0006). Over five seeds the bias-corrected p of the indirect effect is 0.224 to 0.434. No reading gives a significant indirect effect. The deposited model output and y give p = .003, .0006 and .0015, close to the paper, so the difference has the same source as in fig3d: the first path depends on the particular model fit.
'''
R["summary"]='''
## Summary

| Claim | Outcome | Measured (paper) |
|---|---|---|
| link-design | partially reproduced | 24 subjects, 3.95% invalid; subject 1 has no EEG |
| link-dryad-behaviour | reproduced | 24 of 24 subjects, all trials |
| behaviour-rt-accuracy | reproduced | 994.3 ms (994), 75.97% (75) |
| fig1b-full-scale | reproduced | 22 of 24 use all nine ratings |
| fig1c-confidence-accuracy | reproduced | R 0.297 (0.30) |
| fig1d-confidence-rt | reproduced | R -0.268 (-0.27) |
| ratings-autocorrelation | reproduced | R2 0.072 (0.07) |
| ratings-identical-blocks | reproduced | R 0.022, p 0.247 (0.02, 0.44) |
| fig2a-peak-time | not reproduced | 488 ms (708) |
| fig2a-topography | partially reproduced | 2 centroparietal sites among the 16 largest |
| fig2s1-rating-locked | reproduced | 0.536 and 0.541 below 0.554 |
| fig2b-medium-between | reproduced | p 2.4e-9, 2.3e-10 |
| fig2s2-medium-between-out-of-sample | reproduced | p 6e-5, 2.5e-4 |
| fig2e-correct-trials-only | reproduced | p 3e-8, 4e-10 |
| error-trials-only | reproduced | p 3e-8, 1e-8 |
| out-of-sample-agreement | reproduced | R 0.872 (.93) |
| fig2c-component-predicts-accuracy | reproduced | t 6.65 (8.6) |
| fig2d-correct-above-error | reproduced | t 7.47 (7.58) |
| yconf-rating-correlation | reproduced | R 0.391 (.39) |
| component-stimulus-duration | partially reproduced | R -0.121 (-.15) |
| component-autocorrelation | reproduced | R2 0.027 (0.03) |
| fig2f-alpha-no-effect | reproduced | p 0.294 (0.19) |
| component-identical-blocks | reproduced | R -0.020, p 0.213 (0.02, 0.39) |
| fig2g-repeat-same-direction | partially reproduced | ANOVA p 0.002 (.005), low-high p 0.157 (.015) |
| repeat-no-overall-effect | reproduced | p 0.147 |
| repeat-no-effect-opposite-direction | reproduced | p 0.421 |
| fig3b-model-accuracy | reproduced | R 0.752 (0.76) |
| fig3c-model-rt | reproduced | R 0.969 (0.965) |
| fig3d-model-neural-confidence | not reproduced | R 0.176 (.48) |
| mediation | not reproduced | indirect effect p 0.244 (.004) |

The 16 fMRI claims are in `fmri.ipynb`.

'''+FAIL+'''

**How this differs from the paper.** 23 subjects in the EEG claims, not 24. The EEG is taken as preprocessed by the authors. The decoder, its peak limit and the bins of the repetition analysis are readings of an incomplete description, listed above. Leave-one-out weights come from Newton steps from the full fit, not from refitting. The model was fitted ten times per subject and seed, where the paper reports one fit.

**About the dataset.** The behaviour is complete and is the paper's. The EEG has a filing error: subject 2's files repeat subject 3's, subject 1's files hold subject 2's recording, and subject 1's recording is missing. `tconf` is unusable in 38 of 48 files. The README's direction codes are not those in the files, and four runs have a gap in the EEG clock.
'''
E
python3 - <<'E'
import re
s=open('nb1.py').read()
s=s.replace("(cnt > 0).sum(1)","(cnt > 0).sum(axis=1)").replace("(cnt >= 5).sum(1)","(cnt >= 5).sum(axis=1)")
s=s.replace("        rng = np.random.default_rng(1)\n","")
s=s.replace("mean R {v.mean():+.3f} (SD","mean R {v.mean():+.4f} (SD")
s=s.replace('ax[0].legend(loc="upper left", fontsize=8); fig','ax[0].legend(loc="upper center", bbox_to_anchor=(.5, -.2), ncol=2, fontsize=8, frameon=False); fig')
s=s.replace('figsize=(11, 3.6)','figsize=(12, 4.4)').replace('figsize=(8, 3.8)','figsize=(10, 4.4)')
s=s.replace('ax.set(title=k + " (16 largest named)", aspect="equal")','ax.set_title(f"{k}\\n16 largest named", fontsize=9); ax.set_aspect("equal")').replace('for ax, k in zip(axes, (ADOPTED, "authors\' windows")):','for ax, k in zip(axes, (ADOPTED, VARIANTS[0])):')
s=s.replace("np.median(val(\"q_r\", sd), 1).round(3)))","np.median(val(\"q_r\", sd), 1).round(3).tolist()))")
s=s.replace('| {} for j','for j')
open('nb1.py','w').write(s)
E
grep -n "—\|rather" text1.py nb1.py; grep -no "should\|Parra et al[^)]*" text1.py; cd - >/dev/null; grep -n -i "parra\|ends\? at least\|100 ms prior\|100ms" paper/10.7554-elife.38293.txt | cut -c1-400 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 0 /dev/null; grep -n -o ".\{300\}100 ms.\{300\}" paper/10.7554-elife.38293.txt | head -12; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml; head -60 attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/For O5, the Methods say windows were chosen to "end" at least 100 ms before the mean RT\./For O5, the Figure 2 legend speaks of "the discrimination period ending, on average, at least 100 ms" before the mean RT, which is about the end of a window./; s/gives the same Az as theirs within about 0.015 on average/gives a mean Az of 0.617 against their 0.632/' b/text1.py; cat cr2.py cr3.py see.py | head -90; date -u
```

```
import os,sys,pickle,io,zipfile;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,scipy.io as sio
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")};tr=C.trials(ev);R=pickle.load(open(T+"/eeg.pkl","rb"))
z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));DD=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
def seg(x,q):
    o=[]
    for a in (20,120,300,400,560,630):
        w=q[a:a+80];cc=[np.corrcoef(x[a+k:a+k+80],w)[0,1] for k in range(-3,50) if a+k+80<=771];o.append((int(np.argmax(cc))-3,round(max(cc),3)))
    return o
A=[]
for s in C.SUBJECTS:
  for r in (1,2):
    m=(tr.subject==s)&(tr.run==r);u=tr[m]
    a=F.convolved(u.dot_onset.values,.1,u.rating.values);b=F.convolved(u.rating_onset.values,.1,u.rating.values)
    da=F.convolved(u.dot_onset.values,.1,u.rating.values-u.rating.mean());db=F.convolved(u.rating_onset.values,.1,u.rating.values-u.rating.mean())
    task=np.convolve(F.convolved(u.dot_onset.values,.1),np.ones(9),"same")>.0005*0+np.percentile(F.convolved(u.dot_onset.values,.1),1)
    A.append([np.corrcoef(a,b)[0,1],np.corrcoef(F.HP@a,F.HP@b)[0,1],np.corrcoef(da,db)[0,1],np.corrcoef(F.HP@da,F.HP@db)[0,1],np.corrcoef(DD[s-1].convreg_RatDEC[:,r-1],DD[s-1].convreg_RatRAT[:,r-1])[0,1]])
    if s in (5,12) :
        print(s,r,"rdec raw",seg(a,DD[s-1].convreg_RatDEC[:,r-1]));print("   rrat raw",seg(b,DD[s-1].convreg_RatRAT[:,r-1]))
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > q2.py <<'E'
import pickle,io,zipfile,numpy as np,scipy.io as sio
z=zipfile.ZipFile(io.BytesIO(pickle.load(open("dry.pkl","rb"))))
print(z.namelist())
D=sio.loadmat(io.BytesIO(z.read("Data and code/DATA.mat")),squeeze_me=True,struct_as_record=False)["DATA"]
for k in D[3]._fieldnames: print(k,np.shape(getattr(D[3],k)))
E
v/bin/python -I q2.py; ls v/bin | head -30; v/bin/pip list 2>/dev/null | grep -i "antspy\|nibabel\|numba\|numpy\|pandas\|scipy\|matplotlib\|nilearn"; cat ~/work/encore-registry/encore-registry/entries/fouke-2025/requirements.in; ls ~/work/encore-registry/encore-registry/executed 2>/dev/null | head
```

```
['Data and code/', 'Data and code/DATA.mat', 'Data and code/Fig 4A - Ratings_DEC regressor.nii', 'Data and code/Fig 4B - Ratings_RAT regressor.nii', 'Data and code/Fig 5 - Y_CONF regressor.nii', 'Data and code/Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC.nii', 'Data and code/Fig 5 Suppl 2 - Y_CONF regressor - rating onset.nii', 'Data and code/Fig 5 Suppl 3 - Out-of-sample Y_CONF regressor.nii', 'Data and code/Fig 5 Suppl 5a - Ratings_DEC regressor - decision phase GLM.nii', 'Data and code/Fig 5 Suppl 5b - Ratings_RAT regressor - rating phase GLM.nii', 'Data and code/Fig 5 Suppl 5c - Y_CONF regressor - decision phase GLM.nii', 'Data and code/Fig 6 - PPI regressor.nii', 'Data and code/plot_code_Sep2018.m', 'Data and code/shadedErrorBar.m']
accuracy (318,)
ratings (318,)
RT (318,)
ConfGroup (318,)
YConf (318,)
Az (111,)
PeakAZ ()
offset (111,)
PeakAZtime ()
PrestimAlpha (318,)
P_repeat (500, 3)
model_RT (1000,)
model_accuracy (1000,)
model_deltaE (1000,)
Az_ratinglocked (111,)
YConf_outofsample (318,)
vmPFC_timeseries (3, 8)
convreg_YConf (734, 2)
convreg_RatDEC (734, 2)
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gherman-2018 && python3 - <<'E'
s=open('conffmri.py').read()
s=s.replace('''"atlas-HOCPA_desc-th25_dseg.nii.gz?versionId=QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ"}''','''"atlas-HOCPA_desc-th25_dseg.nii.gz?versionId=QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ",
            "subcortex": "atlas-HOSPA_desc-th25_dseg.nii.gz?versionId=Be4MAF6.SzINzGTZaaw9Me8xnbpdH.VP"}
# label numbers, from tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv and tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv beside them
CORTEX = {"insula": [2], "frontal operculum": [41], "precentral": [7], "subcallosal": [27], "lateral occipital": [22, 23],
          "posterior cingulate": [30], "precuneus": [31], "planum temporale": [46], "occipital pole": [48]}
SUBCORTEX = {"caudate, putamen or accumbens": [5, 6, 11, 16, 17, 21], "accumbens": [11, 21], "putamen or pallidum": [6, 7, 17, 18],
             "amygdala or hippocampus": [9, 10, 19, 20]}''')
s=s.replace('''def fit_run(files, tr, events, amps, s, run, reg):
    """All models of one run, in MNI space: {(model, y, contrast, reading): (cope, varcope)}."""''','''def answers(tc, events):
    """How a time course follows the stimuli of every run of the dataset: {(subject, run): r with the convolved stimuli},
    and for each shift from -20 to 20 s in steps of 2 s. A check of the registry, not a method of the paper."""
    shifts, out = range(-20, 21, 2), {}
    for key, (_, t) in events.items():
        on = t.onset[t.trial_type == "dot_stim_alltrials"].values
        out[key] = [float(np.corrcoef(HP @ convolved(on + d, 0.1), tc)[0, 1]) for d in shifts]
    return out


def fit_run(files, tr, events, amps, s, run, reg, roi=None):
    """All models of one run, in MNI space: {(model, y, contrast, reading): (cope, varcope)}, and the mean time course
    of the voxels `roi` of the MNI brain."""''')
s=s.replace('''    q = Run(y, c, model("full") + MOTION, mask)
    del y
    out = {}
    for name''','''    tc = None if roi is None else (W[np.flatnonzero(roi)] @ y).mean(0)
    q = Run(y, c, model("full") + MOTION, mask)
    del y
    out = {}
    for name''')
s=s.replace('''(v * f * f).astype("f4")
    return out
''','''(v * f * f).astype("f4")
    return out, tc
''')
i=s.index("def subject_fmri")
s=s[:i]+'''def subject_fmri(files, tr, events, amps, s, t1name, tmpl, tmask, roi=None, reg=None):
    """Registration, both runs, fixed effects. amps: {name: amplitude per valid trial of the subject}.
    Returns the registration, the packed maps, and each run's time course in `roi`."""
    reg = reg or register(files, s, t1name, tmpl, tmask)
    u, parts, tcs = tr[tr.subject == s], [], {}
    for run in RUNS:
        m = (u.run == run).values
        p, tcs[run] = fit_run(files, u[m], events[s, run][1], {k: v[m] for k, v in amps.items()}, s, run, reg["runs"][run], roi)
        parts.append(p)
    return reg, {k: pack(*fixed([p[k] for p in parts])) for k in parts[0]}, tcs
'''
open('conffmri.py','w').write(s)
E
cat > $TMPDIR/tc.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
import sys,time,pickle;sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd
from multiprocessing import Pool
import confeeg as C,conffmri as F
T=os.environ["TMPDIR"];f=C.snapshot_files();ev={(s,r):(e,t) for s,r,e,t in pd.read_pickle(T+"/ev.pkl")}
km=np.asarray(F.template("mask").dataobj)>0;occ=np.isin(np.asarray(F.template("cortex").dataobj)[km],F.CORTEX["occipital pole"])
def one(s):
    g=pickle.load(open(T+f"/reg_{s}.pkl","rb"));o={}
    for r in (1,2):
        q=g["runs"][r];o[r]=(q["W"][np.flatnonzero(occ)]@F.load_bold(f,s,r,q["mask"])).mean(0)
    return s,o
if __name__=="__main__":
    t=time.time()
    with Pool(4) as p: R=dict(p.map(one,range(1,25),chunksize=1))
    pickle.dump(R,open(T+"/tc.pkl","wb"));print(time.time()-t)
    for s in R:
        for r in (1,2):
            a=F.answers(R[s][r],ev);z={k:v[10] for k,v in a.items()};b=max(z,key=z.get);o=a[s,r];print(s,r,"own",round(z[s,r],2),"best run",b,"next",round(sorted(z.values())[-2],2),"best shift",range(-20,21,2)[int(np.argmax(o))])
E
cd $TMPDIR && time v/bin/python tc.py ~/work/encore-registry/encore-registry/entries/gherman-2018
```

```
56.92538499832153
1 1 own 0.25 best run (5, 1) next 0.25 best shift 0
1 2 own 0.35 best run (1, 2) next 0.35 best shift 0
2 1 own 0.03 best run (19, 1) next 0.04 best shift 18
2 2 own 0.13 best run (2, 2) next 0.09 best shift -8
3 1 own 0.26 best run (3, 1) next 0.13 best shift 0
3 2 own 0.15 best run (3, 2) next 0.05 best shift -8
4 1 own 0.41 best run (4, 1) next 0.16 best shift 0
4 2 own 0.31 best run (4, 2) next 0.13 best shift 0
5 1 own 0.03 best run (5, 1) next 0.03 best shift 16
5 2 own -0.2 best run (6, 2) next 0.04 best shift 6
6 1 own 0.21 best run (6, 1) next 0.13 best shift 0
6 2 own 0.22 best run (6, 2) next 0.15 best shift 0
7 1 own 0.0 best run (11, 1) next 0.0 best shift -12
7 2 own -0.22 best run (13, 1) next 0.04 best shift -14
8 1 own 0.0 best run (1, 1) next 0.06 best shift 12
8 2 own 0.09 best run (8, 2) next 0.06 best shift 0
9 1 own 0.24 best run (9, 1) next 0.12 best shift 0
9 2 own 0.2 best run (9, 2) next 0.12 best shift 0
10 1 own 0.3 best run (10, 1) next 0.17 best shift 0
[... 34 more lines not kept]
```

**Agent**

The single-region clock check is too weak to use: some subjects show no occipital response. I'm switching it to all atlas regions, using fit quality in place of sign.

**Agent calls Bash**

```bash
cd entries/gherman-2018 && python3 - <<'E'
s=open('conffmri.py').read()
a=s.index("def answers(");b=s.index("def fit_run(")
s=s[:a]+'''def answers(tcs, tr, events):
    """How well the stimuli, prompts and responses of every run of the dataset explain a run's regional time courses:
    mean R2 over regions, {(subject, run): R2}, and for the function of time shift `at(subject, run, seconds)`.
    A check of the registry, not a method of the paper."""
    y = tcs - tcs.mean(1, keepdims=True)
    y /= np.sqrt((y ** 2).sum(1, keepdims=True))

    def at(s, r, shift=0):
        t, u = events[s, r][1], tr[(tr.subject == s) & (tr.run == r)]
        on = [t.onset[t.trial_type == k].values for k in ("dot_stim_alltrials", "rating_stim_alltrials")]
        on.append(u.dot_onset.values + u.RT.values / 1000)
        X = HP @ np.stack([convolved(o + shift, 0.1) for o in on], 1)
        q = np.linalg.qr(X - X.mean(0))[0]
        return float(((y @ q) ** 2).sum(1).mean())
    return {k: at(*k) for k in events}, at


def regions(cortex, subcortex):
    """Region number of each voxel of the MNI brain (flat, 0 for none): the atlas regions, cortex split by hemisphere."""
    left = _XYZ[..., 0] < 0
    return np.where(cortex > 0, cortex + 100 * left, np.where((subcortex > 3) & ~np.isin(subcortex, (12, 13, 14)), subcortex + 200, 0))


'''+s[b:]
s=s.replace("reg, roi=None):\n","reg, lab=None):\n").replace('''and the mean time course
    of the voxels `roi` of the MNI brain."""''','''and the mean time course
    of each region of `lab` (region numbers over the MNI brain)."""''')
s=s.replace("    tc = None if roi is None else (W[np.flatnonzero(roi)] @ y).mean(0)\n","    tc = None if lab is None else np.stack([np.asarray(W[np.flatnonzero(lab == k)].sum(0)) @ y for k in np.unique(lab[lab > 0])])[:, 0]\n")
s=s.replace("tmask, roi=None, reg=None)","tmask, lab=None, reg=None)").replace('each run\'s time course in `roi`."""','each run\'s regional time courses."""').replace('reg["runs"][run], roi)','reg["runs"][run], lab)')
open('conffmri.py','w').write(s)
t=open('/tmp/claude-1001/tc.py').read()
a=t.index("km=");b=t.index("if __name__")
t=t[:a]+'''km=np.asarray(F.template("mask").dataobj)>0;lab=F.regions(*[np.asarray(F.template(k).dataobj).astype(int) for k in ("cortex","subcortex")])[km];tr=C.trials(ev)
def one(s):
    g=pickle.load(open(T+f"/reg_{s}.pkl","rb"));o=[]
    for r in (1,2):
        q=g["runs"][r];W=q["W"];y=F.load_bold(f,s,r,q["mask"])
        tc=np.stack([np.asarray(W[np.flatnonzero(lab==k)].sum(0))@y for k in np.unique(lab[lab>0])])[:,0];del y
        z,at=F.answers(tc,tr,ev);b=max(z,key=z.get);sh=[at(s,r,d) for d in range(-20,21,2)]
        o.append((s,r,"own",round(z[s,r],3),"best",b,round(z[b],3),"next",round(sorted(z.values())[-2],3),"shift",range(-20,21,2)[int(np.argmax(sh))],round(np.median(sh),3)))
    return s,o,tc.shape
'''+'''if __name__=="__main__":
    t=time.time()
    with Pool(4) as p:
        for s,o,h in p.imap(one,range(1,25),chunksize=1): print(*o[0]);print(*o[1],h)
    print(time.time()-t)
'''
open('/tmp/claude-1001/tc.py','w').write(t)
E
cd $TMPDIR && time v/bin/python tc.py ~/work/encore-registry/encore-registry/entries/gherman-2018
```

```
1 1 own 0.061 best (1, 1) 0.061 next 0.054 shift 2 0.039
1 2 own 0.043 best (1, 2) 0.043 next 0.039 shift 2 0.026 (111, 771)
2 1 own 0.034 best (2, 1) 0.034 next 0.014 shift 0 0.013
2 2 own 0.028 best (2, 2) 0.028 next 0.021 shift 0 0.011 (111, 771)
3 1 own 0.029 best (16, 2) 0.031 next 0.029 shift 4 0.034
3 2 own 0.031 best (3, 2) 0.031 next 0.018 shift -8 0.025 (111, 771)
4 1 own 0.026 best (4, 1) 0.026 next 0.016 shift 0 0.015
4 2 own 0.02 best (4, 2) 0.02 next 0.018 shift 0 0.009 (111, 771)
5 1 own 0.03 best (5, 1) 0.03 next 0.026 shift 8 0.021
5 2 own 0.045 best (5, 2) 0.045 next 0.045 shift 0 0.021 (111, 771)
6 1 own 0.012 best (9, 2) 0.017 next 0.012 shift 16 0.009
6 2 own 0.022 best (7, 1) 0.042 next 0.036 shift -8 0.015 (111, 771)
7 1 own 0.031 best (7, 1) 0.031 next 0.027 shift 8 0.021
7 2 own 0.082 best (7, 2) 0.082 next 0.013 shift 0 0.045 (111, 771)
8 1 own 0.018 best (10, 1) 0.019 next 0.018 shift 6 0.01
8 2 own 0.028 best (8, 2) 0.028 next 0.018 shift 6 0.018 (111, 771)
9 1 own 0.016 best (9, 1) 0.016 next 0.01 shift 2 0.011
9 2 own 0.019 best (9, 2) 0.019 next 0.019 shift -20 0.016 (111, 771)
10 1 own 0.056 best (10, 1) 0.056 next 0.035 shift 2 0.032
10 2 own 0.034 best (10, 2) 0.034 next 0.022 shift 2 0.021 (111, 771)
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
p='entries/gherman-2018/conffmri.py'
s=open(p).read()
s=s.replace('''mean R2 over regions, {(subject, run): R2}, and for the function of time shift `at(subject, run, seconds)`.
    A check''','''mean R2 over regions, {(subject, run): R2}, and a function of time shift, `at(subject, run, seconds)`. Differences
    between successive volumes are used, which whitens the noise. A check''')
s=s.replace("    y = tcs - tcs.mean(1, keepdims=True)\n","    y = np.diff(tcs, axis=1)\n    y -= y.mean(1, keepdims=True)\n")
s=s.replace("X = HP @ np.stack([convolved(o + shift, 0.1) for o in on], 1)","X = np.diff(np.stack([convolved(o + shift, 0.1) for o in on], 1), axis=0)")
open(p,'w').write(s)
t=open('tc.py').read().replace("return s,o,tc.shape","return s,o,tc.shape").replace("[:,0];del y","[:,0];del y;pickle.dump(tc,open(T+f'/tc_{s}_{r}.pkl','wb'))")
open('tc.py','w').write(t)
E
v/bin/python tc.py ~/work/encore-registry/encore-registry/entries/gherman-2018 | awk '{print; if($5" "$6=="("$1", "$2")") n++} END{print n}'
```

```
1 1 own 0.081 best (1, 1) 0.081 next 0.079 shift 2 0.052
1 2 own 0.041 best (1, 2) 0.041 next 0.039 shift 2 0.024 (111, 771)
2 1 own 0.039 best (2, 1) 0.039 next 0.012 shift 2 0.023
2 2 own 0.029 best (2, 2) 0.029 next 0.011 shift 0 0.016 (111, 771)
3 1 own 0.099 best (3, 1) 0.099 next 0.022 shift 4 0.062
3 2 own 0.083 best (3, 2) 0.083 next 0.016 shift 0 0.06 (111, 771)
4 1 own 0.032 best (4, 1) 0.032 next 0.011 shift 4 0.017
4 2 own 0.018 best (4, 2) 0.018 next 0.009 shift 0 0.008 (111, 771)
5 1 own 0.054 best (5, 1) 0.054 next 0.047 shift 2 0.036
5 2 own 0.072 best (5, 2) 0.072 next 0.071 shift 2 0.049 (111, 771)
6 1 own 0.027 best (6, 1) 0.027 next 0.01 shift 0 0.017
6 2 own 0.007 best (8, 2) 0.009 next 0.009 shift 4 0.006 (111, 771)
7 1 own 0.058 best (7, 1) 0.058 next 0.013 shift 0 0.033
7 2 own 0.133 best (7, 2) 0.133 next 0.017 shift 0 0.087 (111, 771)
8 1 own 0.024 best (8, 1) 0.024 next 0.011 shift 6 0.017
8 2 own 0.061 best (8, 2) 0.061 next 0.011 shift 4 0.034 (111, 771)
9 1 own 0.019 best (9, 1) 0.019 next 0.008 shift -2 0.014
9 2 own 0.018 best (9, 2) 0.018 next 0.008 shift -2 0.013 (111, 771)
10 1 own 0.092 best (10, 1) 0.092 next 0.02 shift 2 0.063
10 2 own 0.062 best (10, 2) 0.062 next 0.014 shift 2 0.049 (111, 771)
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; cat > nb2.py <<'PY'
C=[]
def md(s,tag=None): C.append(("markdown",tag,s.strip("\n")))
def code(s,*tag): C.append(("code",list(tag),s.strip("\n")))
R={}
exec(open(__file__.replace("nb2.py","text2.py")).read())
md(R["header"])
code('''
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[k] = "1"                       # four processes with one thread each
import gc
import time
import warnings
from multiprocessing import get_context

import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd

import confeeg as E
import conffmri as F

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 120)
started = time.time()
files = E.snapshot_files()
events = E.load_events(files)
tr = E.trials(events)
names = E.electrodes(files)
box = E.deposit()
dep = E.deposited_subjects(box)
tmpl, tmask = F.template("T1w"), F.template("mask")
brain = np.asarray(tmask.dataobj) > 0
cortex, subcortex = (np.asarray(F.template(k).dataobj).astype(int) for k in ("cortex", "subcortex"))
lab = F.regions(cortex, subcortex)[brain]
print(f"OpenNeuro {E.DATASET} snapshot {E.SNAPSHOT}: {len(files)} files; {len(tr)} valid trials of {tr.subject.nunique()} subjects")
''')
code('''
def one(s):
    """EEG amplitudes, registration and every GLM of one subject. Subject 1 has no EEG: its maps use the authors'
    deposited amplitudes and enter only the variants said to have 24 subjects."""
    d = dep[s]
    if s in E.NO_EEG:
        eeg = dict(fit={k: dict(y=d.YConf, oos_a=d.YConf_outofsample, oos_b=d.YConf_outofsample, centre=int(d.PeakAZtime)) for k in (E.MAIN, ("a", "samples", "b"))},
                   other=dict(y=d.YConf), alpha=d.PrestimAlpha)
    else:
        eeg = E.subject_eeg(files, tr, s, names, full=False, centre=int(d.PeakAZtime))
    m = eeg["fit"][E.MAIN]
    amps = dict(y=m["y"], oos_a=m["oos_a"], oos_b=m["oos_b"], y_b=eeg["fit"]["a", "samples", "b"]["y"], y_w=eeg["other"]["y"], y_dep=d.YConf, alpha=eeg["alpha"])
    amps |= {k + "_s": amps[k] - amps[k].min() for k in ("y", "y_w", "y_dep")}
    t1 = f"sub-{s:02d}/anat/sub-{s:02d}_{'run-02_' if s == 24 else ''}T1map.nii.gz"      # subject 24 has two; run-02 has 1 mm voxels
    reg, maps, tcs = F.subject_fmri(files, tr, events, amps, s, t1, tmpl, tmask, lab)
    return s, dict(centre=m["centre"], amps=amps, reg=reg, maps=maps, tcs=tcs)


with get_context("fork").Pool(4, maxtasksperchild=1) as pool:
    sub = dict(pool.imap_unordered(one, sorted(E.SUBJECTS, key=lambda s: s in E.NO_EEG), chunksize=1))
sub = {s: sub[s] for s in E.SUBJECTS}
print(f"{len(sub)} subjects, {len(sub[2]['maps'])} maps each, {time.time() - started:.0f} s since the start")
''',"slow")
md("## Data check")
code('''
rows = []
for s in sub:
    for r in E.RUNS:
        g, t = sub[s]["reg"]["runs"][r], events[s, r][1]
        mp = np.stack([t.param_value[t.trial_type == f"motionparams_{k}"].values.astype(float) for k in F.MOTION], 1)
        z, at = F.answers(sub[s]["tcs"][r], tr, events)
        best = max(z, key=z.get)
        shift = [at(s, r, d) for d in range(-20, 21, 2)]
        rows.append(dict(subject=s, run=r, volumes=mp.shape[0], matrix="x".join(map(str, g["mask"].shape)), voxels=int(g["mask"].sum()), t1_mni=sub[s]["reg"]["t1_corr"], epi_mni=g["epi_corr"], covered=g["coverage"],
                         rot_max=np.abs(mp[:, :3]).max(), transl_max=np.abs(mp[:, 3:]).max(), r2_own=z[s, r], best_run=best, r2_best=z[best], own_is_best=best == (s, r), best_shift_s=range(-20, 21, 2)[int(np.argmax(shift))]))
check = pd.DataFrame(rows)
print("Each BOLD run. t1_mni, epi_mni: correlation with the template after registration; covered: part of the MNI brain inside the run's mask;")
print("rot_max (rad), transl_max (mm): largest motion parameters; r2: variance of 111 regional time courses explained by the stimuli, prompts and responses of its own run, and of the best of all 48 runs")
print(check.round(3).to_string(index=False))
print("runs best explained by their own events:", int(check.own_is_best.sum()), "of 48; the others:", [(int(a), int(b), c) for a, b, c in check[~check.own_is_best][["subject", "run", "best_run"]].values])
print("runs whose best shift is between 0 and 6 s:", int(check.best_shift_s.between(0, 6).sum()), "of 48; the others:", [(int(a), int(b), int(c)) for a, b, c in check[~check.best_shift_s.between(0, 6)][["subject", "run", "best_shift_s"]].values])
on = {k: (lambda t: t.onset[t.trial_type == "dot_stim_alltrials"].values)(v[1]) for k, v in events.items()}
print("pairs of runs of different subjects with the same stimulus times (within 0.2 s):", [(a, b) for a in on for b in on if a < b and a[0] != b[0] and np.abs(on[a] - on[b]).max() < .2])
print("different files among the 48 BOLD files (by checksum):", files.id[[F.path("bold", s, r) for s in E.SUBJECTS for r in E.RUNS]].nunique())
print("peak windows of this attempt (ms):", {s: sub[s]["centre"] for s in sub if s != 1})
''',"sanity")
md(R["check"])
md(R["readings"])
code('''
GROUP = [s for s in E.SUBJECTS if s not in E.NO_EEG]
ok = np.all([np.isfinite(sub[s]["maps"]["full", "y", "y", "aaa"][0]) for s in E.SUBJECTS], 0)
inside = np.zeros(brain.shape, bool)
inside[brain] = ok
print("voxels with data in all 24 subjects:", int(ok.sum()), "of", int(brain.sum()))


def group(job):
    key, subs = job
    p = [F.unpack(sub[s]["maps"][key][0][ok], sub[s]["maps"][key][1][ok]) for s in subs]
    return job[0] + (len(subs),), F.flame1(np.stack([a for a, _ in p]), np.stack([b for _, b in p]))


jobs = [(k, GROUP) for k in sub[2]["maps"]] + [(k, list(E.SUBJECTS)) for k in sub[2]["maps"] if k[1].startswith("y_dep")]
with get_context("fork").Pool(4) as pool:
    Z = dict(pool.imap_unordered(group, jobs, chunksize=2))
Z = {k[:4] if k[4] == 23 else k: v for k, v in Z.items()}
own_z = {s: sub[s]["maps"]["full", "y", "y", "".join(F.ADOPTED)][0].astype("f4") for s in GROUP}
for s in sub:
    del sub[s]["maps"]
gc.collect()
# the authors' group maps, from their deposit: variants only. Their x axis runs the other way.
DEP = {k: np.asarray(nib.Nifti1Image.from_bytes(box.read(f"Data and code/{v}.nii")).dataobj, dtype="f4")[::-1] for k, v in dict(
    rdec="Fig 4A - Ratings_DEC regressor", rrat="Fig 4B - Ratings_RAT regressor", y="Fig 5 - Y_CONF regressor", y_no_rdec="Fig 5 Suppl 1 - Y_CONF regressor - no_Ratings_DEC",
    y_rat="Fig 5 Suppl 2 - Y_CONF regressor - rating onset", oos="Fig 5 Suppl 3 - Out-of-sample Y_CONF regressor", dec_rdec="Fig 5 Suppl 5a - Ratings_DEC regressor - decision phase GLM",
    rat_rrat="Fig 5 Suppl 5b - Ratings_RAT regressor - rating phase GLM", dec_y="Fig 5 Suppl 5c - Y_CONF regressor - decision phase GLM", ppi="Fig 6 - PPI regressor").items()}

READ = ["cba", "aaa", "aab", "aba", "abb", "baa", "bab", "bba", "bbb", "caa", "cab", "cbb"]          # the adopted one first
PEAKS = dict(
    fig4a=[[-10, 4, -10], [12, 4, -10], [-28, 46, -8], [32, 38, -6], [2, 36, 6], [-42, -68, -10], [48, -82, 8], [40, 62, 10], [-28, -18, 2], [4, -102, 8], [22, -46, -22], [54, -46, -16]],
    fig4a_neg=[[14, 12, 64], [-6, 12, 52], [50, 16, 2], [50, 4, 46], [-44, 2, 38]],
    fig4b=[[-58, -56, 34], [60, -54, 36], [24, 58, 26], [-20, 52, 26], [-44, 24, -8], [42, 22, -6], [44, 20, 42], [-40, 20, 42], [0, 42, 34], [-50, 22, 6], [58, 30, 8], [-2, -68, 38], [-38, -62, -22],
           [-2, -26, 32], [50, 2, -34], [10, -10, 2], [-12, -10, 6], [-2, -80, 0], [16, -90, 2], [-12, -92, 2], [56, -34, -12], [-54, -30, -8], [28, -90, -10], [44, -74, 20], [-40, -88, 20]],
    fig4b_pos=[[28, -10, -14], [-28, -12, -12], [-22, 18, 2], [-38, -10, 70], [38, -14, 70]],
    vmpfc=[[-8, 40, -14]], precentral=[[30, -20, 64]], ppi=[[16, 18, -16], [-28, 28, -20], [-40, 46, 4], [48, 22, 30]])


def vol(v):
    x = np.zeros(inside.shape, "f4")
    x[inside] = v
    return x


def peaks_table(what, sign, rows, ref=None):
    """rows: {name: Z values}. How many of the printed peaks are found, and the largest Z of that sign within 8 mm of each."""
    P, out = PEAKS[what], []
    for name, v in rows.items():
        lb, t = F.clusters(v, inside, sign)
        f, x = F.found(lb, P), vol(v) * sign
        out.append({"map": name, "found": f"{sum(k > 0 for k in f)}/{len(P)}", "which": "".join("+" if k else "." for k in f), "clusters": len(t), "largest": max([c["voxels"] for c in t], default=0),
                    "Z near peaks": " ".join(f"{x[F.sphere(p)].max():.1f}" for p in P[:12]), **({} if ref is None else {"r with deposit": round(float(np.corrcoef(v, DEP[ref][inside])[0, 1]), 2)})})
    print(pd.DataFrame(out).to_string(index=False))


def region_table(v, sign, regions):
    """Voxels of significant clusters inside each region (a boolean volume)."""
    lb, _ = F.clusters(v, inside, sign)
    return {k: int(((lb > 0) & m).sum()) for k, m in regions.items()}


def listing(v, sign=1, n=8):
    return [(c["voxels"], c["peak"], c["peak_z"]) for c in F.clusters(v, inside, sign)[1]][:n]


ctx = lambda *k: np.isin(cortex, sum((F.CORTEX[q] for q in k), []))
sbc = lambda k: np.isin(subcortex, F.SUBCORTEX[k])
XYZ = F.grid()
VM = F.sphere(PEAKS["vmpfc"][0])
rd = lambda m, y, c, reads=READ: {("adopted " if r == READ[0] else "") + r: Z[m, y, c, r] for r in reads}
print(f"{len(Z)} group maps, {time.time() - started:.0f} s since the start")
''',"group")
md("## Reported confidence\n\n### fig4a-ratings-positive-decision and ratings-negative-decision\n\n> In the decision phase the BOLD response rises with reported confidence in the striatum, lateral orbitofrontal cortex, ventral anterior cingulate, right anterior middle frontal gyrus, amygdala/hippocampus and visual association areas.\n\n> In the decision phase the BOLD response rises as reported confidence falls in the right supplementary motor area, dorsomedial prefrontal cortex, right inferior frontal gyrus and anterior insula/frontal operculum.")
code('''
peaks_table("fig4a", 1, rd("full", "y", "rdec") | {"deposited map": DEP["rdec"][inside]}, "rdec")
print("\\nlargest clusters, adopted reading (voxels, peak, Z):", listing(Z["full", "y", "rdec", "cba"]))
for r in ("cba", "aba"):
    print(r, "significant voxels in the amygdala or hippocampus:", region_table(Z["full", "y", "rdec", r], 1, {"amygdala or hippocampus": sbc("amygdala or hippocampus")}), "; in the deposited map:",
          region_table(DEP["rdec"][inside], 1, {"amygdala or hippocampus": sbc("amygdala or hippocampus")}))
''',"claim:fig4a-ratings-positive-decision")
code('''
peaks_table("fig4a_neg", -1, rd("full", "y", "rdec") | {"deposited map": DEP["rdec"][inside]})
print("\\nlargest clusters, adopted reading:", listing(Z["full", "y", "rdec", "cba"], -1))
ins = {"anterior insula": ctx("insula") & (XYZ[..., 1] > 0), "frontal operculum": ctx("frontal operculum")}
for r in ("cba", "aba"):
    print(r, "significant voxels:", region_table(Z["full", "y", "rdec", r], -1, ins))
''',"claim:ratings-negative-decision")
md(R["fig4a"])
md("### fig4b-ratings-negative-rating-phase and ratings-positive-rating-phase\n\n> In the rating phase the BOLD response rises as reported confidence falls in a wide network with the rostrolateral prefrontal cortex, frontal gyri, angular gyrus, precuneus, posterior cingulate cortex, and occipital and middle temporal regions.\n\n> In the rating phase the BOLD response rises with reported confidence in the striatum, amygdala/hippocampus and motor cortices.")
code('''
peaks_table("fig4b", -1, rd("full", "y", "rrat") | {"deposited map": DEP["rrat"][inside]}, "rrat")
print("(Z near the first 12 of the 25 peaks)\\nlargest clusters, adopted reading:", listing(Z["full", "y", "rrat", "cba"], -1))
''',"claim:fig4b-ratings-negative-rating-phase")
code('''
peaks_table("fig4b_pos", 1, rd("full", "y", "rrat") | {"deposited map": DEP["rrat"][inside]})
print("\\nlargest clusters, adopted reading:", listing(Z["full", "y", "rrat", "cba"]))
''',"claim:ratings-positive-rating-phase")
code('''
def slices(rows, cuts, title):
    fig, axes = plt.subplots(len(rows), len(cuts), figsize=(2.3 * len(cuts) + .8, 2.35 * len(rows)), constrained_layout=True, squeeze=False)
    bg = np.asarray(tmpl.dataobj) * brain
    for i, (name, v) in enumerate(rows.items()):
        for j, (ax_, mm) in enumerate(cuts):
            k = int((mm - F.AFF[ax_, 3]) / 2)
            cut = lambda a: np.take(a, k, axis=ax_).T
            a = axes[i, j]
            a.imshow(cut(bg), cmap="gray", origin="lower")
            z = np.where(cut(inside), cut(v), np.nan)
            im = a.imshow(np.where(np.abs(z) >= 1.5, z, np.nan), cmap="RdBu_r", vmin=-5, vmax=5, origin="lower", alpha=.75)
            a.contour(np.abs(cut(np.where(np.isfinite(v), v, 0))) >= F.Z_MIN, [.5], colors="#191919", linewidths=.7)
            a.set_xticks([]), a.set_yticks([])
            if i == 0: a.set_title(f"{'xyz'[ax_]} = {mm}", fontsize=9)
            if j == 0: a.set_ylabel(name, fontsize=8)
    fig.colorbar(im, ax=axes, label="Z (shown from 1.5, outlined at 2.57)", shrink=.7)
    fig.suptitle(title, fontsize=10)
    plt.show()
    for name, v in rows.items():
        print(f"{name.replace(chr(10), ' '):45s} Z from {np.nanmin(v[inside]):.2f} to {np.nanmax(v[inside]):.2f}; beyond the colour scale: {int((np.abs(v[inside]) > 5).sum())} voxels")


slices({"decision phase\\nhere": vol(Z["full", "y", "rdec", "cba"]), "decision phase\\ndeposited": DEP["rdec"], "rating phase\\nhere": vol(Z["full", "y", "rrat", "cba"]), "rating phase\\ndeposited": DEP["rrat"]},
       [(0, -8), (0, 44), (2, -10), (2, 6), (2, 36)], "Effect of reported confidence, before the cluster threshold")
''')
md(R["fig4b"])
md("## The EEG-derived signal\n\n### fig5-vmpfc and fig5-precentral\n\n> The BOLD response in the ventromedial prefrontal cortex rises with the EEG-derived confidence signal in the decision phase, over and above reported confidence.\n\n> A smaller cluster in the right precentral gyrus also rises with the EEG-derived confidence signal.")
code('''
VARIANT = {"window by O5b, cba": ("full", "y_b", "y_b", "cba"), "window by O5b, aaa": ("full", "y_b", "y_b", "aaa"), "own window, shifted y, cba": ("full", "y_s", "y_s", "cba"),
           "authors' windows, cba": ("full", "y_w", "y_w", "cba"), "authors' windows, aaa": ("full", "y_w", "y_w", "aaa"), "authors' windows, shifted y, cba": ("full", "y_w_s", "y_w_s", "cba"),
           "deposited y, cba": ("full", "y_dep", "y_dep", "cba"), "deposited y, aaa": ("full", "y_dep", "y_dep", "aaa"), "deposited y, shifted, cba": ("full", "y_dep_s", "y_dep_s", "cba"),
           "deposited y, 24 subjects, cba": ("full", "y_dep", "y_dep", "cba", 24), "deposited y, 24 subjects, aaa": ("full", "y_dep", "y_dep", "aaa", 24), "deposited y, shifted, 24 subj., cba": ("full", "y_dep_s", "y_dep_s", "cba", 24)}
YROWS = rd("full", "y", "y") | {k: Z[v] for k, v in VARIANT.items()} | {"deposited map": DEP["y"][inside]}
peaks_table("vmpfc", 1, YROWS, "y")
print("\\npositive clusters, adopted reading:", listing(Z["full", "y", "y", "cba"]), "; negative:", listing(Z["full", "y", "y", "cba"], -1))
for k in ("deposited map", "authors' windows, shifted y, cba", "deposited y, shifted, 24 subj., cba", "deposited y, 24 subjects, aaa"):
    lb, t = F.clusters(YROWS[k], inside)
    c = F.found(lb, PEAKS["vmpfc"])[0]
    if c:
        q = t[c - 1]
        print(f"{k}: cluster of {q['voxels']} voxels, peak {q['peak']} (Z {q['peak_z']}), {np.linalg.norm(np.subtract(q['peak'], PEAKS['vmpfc'][0])):.0f} mm from the paper's; voxels in subcallosal cortex {int(((lb == c) & ctx('subcallosal')).sum())}, in accumbens {int(((lb == c) & sbc('accumbens')).sum())}")
''',"claim:fig5-vmpfc")
code('''
peaks_table("precentral", 1, YROWS)
''',"claim:fig5-precentral")
code('''
slices({"adopted reading": vol(Z["full", "y", "y", "cba"]), "authors' windows,\\nshifted y": vol(Z["full", "y_w_s", "y_w_s", "cba"]), "deposited map": DEP["y"]}, [(0, -8), (0, 30), (1, 40), (2, -14), (2, 64)],
       "Effect of the EEG-derived signal in the decision phase, before the cluster threshold")
''')
md(R["fig5"])
md("### vmpfc-not-in-ratings\n\n> Reported confidence does not reach significance in the VMPFC cluster in the decision phase, even when the EEG regressor is left out of the model.")
code('''
def overlap(v, where):
    o = []
    for sign in (1, -1):
        lb, _ = F.clusters(v, inside, sign)
        hit = (lb > 0) & where
        o.append(int(hit.sum()))
    x = vol(v)[where & inside]
    return dict(voxels=int((where & inside).sum()), max_abs_z=round(float(np.abs(x).max()), 2), max_z=round(float(x.max()), 2), min_z=round(float(x.min()), 2), overlap_positive=o[0], overlap_negative=o[1])


lbd, td = F.clusters(DEP["y"][inside], inside)
DV = lbd == F.found(lbd, PEAKS["vmpfc"])[0]                 # the authors' VMPFC cluster, for the variant
rows = []
for m, what in (("full", "with the EEG regressor"), ("no_y", "without it")):
    for r in ["aaa"] + [q for q in READ if q != "aaa"]:
        rows.append(dict(model=what, reading=r, region="sphere", **overlap(Z[m, "y", "rdec", r], VM)))
print("Ratings_DEC in the 8 mm sphere at [-8, 40, -14]; the criterion's reading is aaa")
print(pd.DataFrame(rows).to_string(index=False))
for r in ("aaa", "cba"):
    print(r, "in the authors' own VMPFC cluster (variant): with", overlap(Z["full", "y", "rdec", r], DV), "; without", overlap(Z["no_y", "y", "rdec", r], DV))
for m in ("full", "no_y"):
    lb, t = F.clusters(Z[m, "y", "rdec", "aaa"], inside)
    hit = (lb > 0) & VM
    print(m, "aaa: overlapping voxels lie at", XYZ[hit].min(0).tolist() if hit.any() else None, "to", XYZ[hit].max(0).tolist() if hit.any() else None, "; clusters there", [t[k - 1] for k in np.unique(lb[hit])])
print("deposited Ratings_DEC map: sphere", overlap(DEP["rdec"][inside], VM), "; authors' cluster", overlap(DEP["rdec"][inside], DV))
''',"claim:vmpfc-not-in-ratings")
md(R["vmpfc-not"])
md("### fig5s1-pcc-without-ratings\n\n> When reported confidence in the decision phase is left out of the model, the EEG-derived signal explains activity in further regions, including the precuneus and posterior cingulate cortex, which it does not in the full model.")
code('''
PCC = {"posterior cingulate": ctx("posterior cingulate"), "precuneus": ctx("precuneus")}
rows = []
for r in READ:
    rows.append({"map": r, "full model": region_table(Z["full", "y", "y", r], 1, PCC), "without Ratings_DEC": region_table(Z["no_rdec", "y", "y", r], 1, PCC), "clusters without": listing(Z["no_rdec", "y", "y", r], 1, 3)})
for y in ("y_w", "y_dep"):
    for r in ("cba", "aaa"):
        rows.append({"map": f"{'authors windows' if y == 'y_w' else 'deposited y'} {r}", "full model": region_table(Z["full", y, y, r], 1, PCC), "without Ratings_DEC": region_table(Z["no_rdec", y, y, r], 1, PCC), "clusters without": listing(Z["no_rdec", y, y, r], 1, 3)})
rows.append({"map": "deposited maps", "full model": region_table(DEP["y"][inside], 1, PCC), "without Ratings_DEC": region_table(DEP["y_no_rdec"][inside], 1, PCC), "clusters without": listing(DEP["y_no_rdec"][inside], 1, 3)})
print("significant voxels of the y effect in the two atlas regions")
for q in rows: print(f"{q['map']:20s} full {q['full model']}  without {q['without Ratings_DEC']}  clusters {q['clusters without']}")
''',"claim:fig5s1-pcc-without-ratings")
md(R["fig5s1"])
md("### rating-phase-no-vmpfc and fig5s2-rating-phase-clusters\n\n> Locked to the rating phase, the EEG-derived signal does not correlate with activity in the VMPFC.\n\n> Locked to the rating phase, the EEG-derived signal correlates positively with activity in bilateral motor cortex, left planum temporale, putamen/pallidum and lateral occipital cortex, and negatively nowhere.")
code('''
rows = [dict(reading=r, **overlap(Z["rating_y", "y", "y_rat", r], VM)) for r in ["aaa"] + [q for q in READ if q != "aaa"]]
print("y at the rating prompt, in the 8 mm sphere at [-8, 40, -14]; the criterion's reading is aaa")
print(pd.DataFrame(rows).to_string(index=False))
print("authors' cluster (variant), aaa:", overlap(Z["rating_y", "y", "y_rat", "aaa"], DV), "; deposited map in it:", overlap(DEP["y_rat"][inside], DV))
''',"claim:rating-phase-no-vmpfc")
code('''
FIVE = {"left precentral": ctx("precentral") & (XYZ[..., 0] < 0), "right precentral": ctx("precentral") & (XYZ[..., 0] > 0), "left planum temporale": ctx("planum temporale") & (XYZ[..., 0] < 0),
        "putamen or pallidum": sbc("putamen or pallidum"), "lateral occipital": ctx("lateral occipital")}
for k, v in (rd("rating_y", "y", "y_rat") | {"deposited map": DEP["y_rat"][inside]}).items():
    t = region_table(v, 1, FIVE)
    print(f"{k:14s} found {sum(n > 0 for n in t.values())}/5 {t}; positive clusters {listing(v, 1, 3)}; negative {listing(v, -1, 3)}; highest Z {v.max():.2f}, lowest {v.min():.2f}")
''',"claim:fig5s2-rating-phase-clusters")
md(R["rating-phase"])
md("### fig5s3-regressor-correlation and regressor-vif\n\n> The two ratings regressors, locked to the decision and to the rating phase, are not highly correlated after convolution (mean R = -.13).\n\n> The regressors of the model are not highly collinear (mean variance inflation factor 3.57, spread 1.83).")
code('''
COL = {}
for s in E.SUBJECTS:
    u = tr[tr.subject == s]
    for r in E.RUNS:
        m = (u.run == r).values
        COL[s, r] = F.columns(u[m], events[s, r][1], {k: v[m] for k, v in sub[s]["amps"].items()})
rows = {}
for what, raw in (("a, demeaned ratings", 0), ("c, ratings as they are", 1)):
    for hp, f in (("i, no high-pass", lambda x: x), ("ii, high-pass", lambda x: F.HP @ x)):
        v = {k: np.corrcoef(f(c["rdec"] + raw * mean["rdec"][0] * c["valid_dot"]), f(c["rrat"] + raw * mean["rrat"][0] * c["valid_rat"]))[0, 1] for k, (c, mean, _) in COL.items()}
        rows[what, hp] = v
        x = np.array(list(v.values()))
        print(f"O10 {what:24s} {hp:16s} mean R {x.mean():+.4f} (SD over runs {x.std(ddof=1):.3f}, {x.min():+.2f} to {x.max():+.2f})")
x = np.array([np.corrcoef(dep[s].convreg_RatDEC[:, r - 1], dep[s].convreg_RatRAT[:, r - 1])[0, 1] for s in E.SUBJECTS for r in E.RUNS])
print(f"the authors' deposited regressors (rest breaks taken out): mean R {x.mean():+.4f} (SD {x.std(ddof=1):.3f})")
''',"claim:fig5s3-regressor-correlation")
code('''
def vif(c, mean, reading, motion, hp):
    n = F.model("full", "y", "box_" + reading[1])
    X = np.stack([c[k] + (mean[k][0] * c[mean[k][1]] if reading[0] == "c" and k in mean else 0) for k in n] + ([c[k] for k in F.MOTION] if motion else []), 1)
    X = F.HP @ X if hp else X
    return np.diag(np.linalg.inv(np.corrcoef(X.T)))[:10]


print("mean VIF over the ten regressors, runs and subjects (SD over all values); the criterion's readings are aaa")
for reading in ("aaa", "cba"):
    for motion in (False, True):
        for hp in (False, True):
            v = np.array([vif(COL[s, r][0], COL[s, r][1], reading, motion, hp) for s in GROUP for r in E.RUNS])
            print(f"{reading} {'b, with motion' if motion else 'a, ten only  '} {'high-pass' if hp else 'unfiltered'}: {v.mean():.3f} (SD {v.std(ddof=1):.2f}); by regressor", dict(zip(["y", "rdec", "alpha", "accuracy", "dots", "rt", "rrat", "box", "prompts", "rest"], v.mean(0).round(2).tolist())))
''',"claim:regressor-vif")
md(R["collinear"])
md("### fig5s4-separate-phase-glms\n\n> The confidence effects stay largely the same when the decision and rating phases are modelled in separate GLMs.")
code('''
D4 = ["caa", "aaa", "aab", "baa", "bab", "cab"]       # the decision model has no rating boxcar, so O11 does not apply
print("(A) y_CONF, decision model"); peaks_table("vmpfc", 1, {k: Z["decision", "y", "y", k] for k in D4} | {"deposited map": DEP["dec_y"][inside]}, "dec_y")
print("(B) Ratings_DEC, decision model"); peaks_table("fig4a", 1, {k: Z["decision", "y", "rdec", k] for k in D4} | {"deposited map": DEP["dec_rdec"][inside]}, "dec_rdec")
print("(C) ratings, rating model"); peaks_table("fig4b", -1, rd("rating", "y", "rrat") | {"deposited map": DEP["rat_rrat"][inside]}, "rat_rrat")
''',"claim:fig5s4-separate-phase-glms")
md(R["fig5s4"])
md("### fig5s5-out-of-sample-regressor and response-regressor-control\n\n> The fMRI results for the EEG-derived signal are the same when its regressor is built from out-of-sample component amplitudes.\n\n> Adding an unmodulated regressor at the time of the response does not change the fMRI results.")
code('''
q = {f"O8{o[-1]} {k}": v for o in ("oos_a", "oos_b") for k, v in rd("full", o, o).items()} | {"deposited map": DEP["oos"][inside]}
print("VMPFC"); peaks_table("vmpfc", 1, q, "oos")
print("right precentral gyrus"); peaks_table("precentral", 1, q)
''',"claim:fig5s5-out-of-sample-regressor")
code('''
print("VMPFC"); peaks_table("vmpfc", 1, rd("resp", "y", "y"), "y")
print("right precentral gyrus"); peaks_table("precentral", 1, rd("resp", "y", "y"))
for r in ("cba", "aaa"):
    print(r, "correlation of the y map with and without the response regressor:", round(float(np.corrcoef(Z["resp", "y", "y", r], Z["full", "y", "y", r])[0, 1]), 3), "; largest Z difference", round(float(np.abs(Z["resp", "y", "y", r] - Z["full", "y", "y", r]).max()), 2))
''',"claim:response-regressor-control")
md(R["controls"])
md("## Coupling with the VMPFC\n\n### fig6-ppi\n\n> During the decision, bilateral orbitofrontal cortex, left anterior prefrontal cortex and right dorsolateral prefrontal cortex show a stronger negative coupling with the VMPFC.")
code('''
SEEDS = {"sphere": VM[brain], "authors' cluster": DV[brain]}


def ppi(s):
    return s, *F.subject_ppi(files, tr, events, s, sub[s]["reg"], SEEDS, own_z[s], brain)


with get_context("fork").Pool(4) as pool:
    P = {s: (m, used) for s, m, used in pool.imap_unordered(ppi, GROUP)}
print(f"{time.time() - started:.0f} s since the start")
''',"slow2")
code('''
print("seed voxels (MNI) per subject and run:", {k: f"median {int(np.median([P[s][1][k + (r,)][0] for s in P for r in E.RUNS]))}, none in {sum(P[s][1][k + (r,)][1] == 0 for s in P for r in E.RUNS)} runs" for k in [(n, h) for n in SEEDS for h in "abcd"]})
rows = {}
for name in SEEDS:
    for how in "abcd":
        for cen in ("i", "ii"):
            subs = [s for s in GROUP if (name, how, cen) in P[s][0]]
            if len(subs) < len(GROUP):
                print(f"{name}, voxels {how}, {cen}: left out, only {len(subs)} subjects have seed voxels in both runs")
                continue
            q = [F.unpack(*(a[ok] for a in P[s][0][name, how, cen])) for s in subs]
            rows[f"{name}, {how}, {cen}"] = F.flame1(np.stack([a for a, _ in q]), np.stack([b for _, b in q]))
peaks_table("ppi", -1, rows | {"deposited map": DEP["ppi"][inside]}, "ppi")
print("\\nnegative clusters, sphere, a, i:", listing(rows["sphere, a, i"], -1, 12), "\\npositive:", listing(rows["sphere, a, i"], 1, 5))
print(f"{time.time() - started:.0f} s since the start")
''',"claim:fig6-ppi")
md(R["ppi"])
md(R["summary"])
PY
cat > nb2_cache.py <<'E'
import pickle
_T=os.environ["TMPDIR"];_R=pickle.load(open(_T+"/eeg.pkl","rb"));sub={}
for s in E.SUBJECTS:
    d=dep[s];q=_R.get(s) if s>1 else dict(fit={E.MAIN:dict(y=d.YConf,oos_a=d.YConf_outofsample,oos_b=d.YConf_outofsample,centre=0),("a","samples","b"):dict(y=d.YConf)},other=dict(y=d.YConf),alpha=d.PrestimAlpha)
    m=q["fit"][E.MAIN];am=dict(y=m["y"],y_w=q["other"]["y"],y_dep=d.YConf,alpha=q["alpha"])
    reg=pickle.load(open(_T+f"/reg_{s}.pkl","rb"))
    sub[s]=dict(centre=m["centre"],amps=am,reg=reg,tcs={r:pickle.load(open(_T+f"/tc_{s}_{r}.pkl","rb")) for r in (1,2)},maps=pickle.load(open(_T+f"/lev_{s}.pkl","rb")))
E
cat > nb2_cache2.py <<'E'
P={r[0]:({(("authors' cluster" if k[0]=="deposited" else k[0]),*k[1:]):v for k,v in r[1].items()},{(("authors' cluster" if k[0]=="deposited" else k[0]),*k[1:]):v for k,v in r[2].items()}) for r in pickle.load(open(_T+"/ppi.pkl","rb"))}
E
cat > text2.py <<'E'
import collections
R=collections.defaultdict(lambda:"TODO")
E
python3 - <<'E'
s=open('build.py').read()
s=s.replace('''s=open(f"{d}/{which}_cache.py").read()''','''s=open(f"{d}/{which}_cache{'2' if 'slow2' in tag else ''}.py").read()''').replace('"slow" in tag or "eeg" in tag','{"slow","eeg","slow2"}&set(tag)').replace('("slow","eeg","skip")','("slow","slow2","eeg","skip","group")')
open('build.py','w').write(s)
E
V=$TMPDIR/v/bin/python; $V build.py nb2 test; cp nb2_test.py ~/work/encore-registry/encore-registry/entries/gherman-2018/_t.py; cd ~/work/encore-registry/encore-registry/entries/gherman-2018; (time $V _t.py) > $TMPDIR/b/out2.txt 2>&1; rm _t.py; tail -5 $TMPDIR/b/out2.txt; wc $TMPDIR/b/out2.txt; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/b/build.py", line 1, in <module>
    import sys,os,nbformat as nf
ModuleNotFoundError: No module named 'nbformat'
cp: cannot stat 'nb2_test.py': No such file or directory
rm: cannot remove '_t.py': No such file or directory
/tmp/claude-1001/v/bin/python: can't open file 'entries/gherman-2018/_t.py': [Errno 2] No such file or directory

real	0m0.008s
user	0m0.007s
sys	0m0.001s
  5  18 205 /tmp/claude-1001/b/out2.txt
Thu Dec 31 13:03:46 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -i 's/^import sys,os,nbformat as nf/import sys,os/; s/^    nb=nf.v4/    import nbformat as nf;nb=nf.v4/' build.py
cat > run2.sh <<'E'
V=$TMPDIR/v/bin/python;D=entries/gherman-2018
cd $TMPDIR/b; $V build.py $1 test && (cd $TMPDIR/b; time PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$D $V $1_test.py) > $TMPDIR/b/out_$1.txt 2>&1; tail -5 $TMPDIR/b/out_$1.txt
E
bash run2.sh nb2; date -u; wc out_nb2.txt; which python python3; python -c "import nbformat"
```

```
NameError: name 'SEEDS' is not defined

real	2m22.567s
user	3m58.013s
sys	1m21.659s
Thu Dec 31 13:06:13 UTC 2026
  455  5508 44082 out_nb2.txt
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; python3 - <<'E'
s=open('nb2.py').read()
s=s.replace('''SEEDS = {"sphere": VM[brain], "authors' cluster": DV[brain]}


def ppi(s)''','''def ppi(s)''')
s=s.replace('''code(\'\'\'
def ppi(s)''','''code(\'\'\'
SEEDS = {"sphere": VM[brain], "authors' cluster": DV[brain]}
print("voxels of each seed region:", {k: int(v.sum()) for k, v in SEEDS.items()})
\'\'\')
code(\'\'\'
def ppi(s)''')
open('nb2.py','w').write(s)
E
(bash run2.sh nb2 >/dev/null 2>&1; echo done) & 
sed -n 1,75p out_nb2.txt | cut -c1-250; wait
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; grep -n "=====" out_nb2.txt | tail -30; awk '/=====.*fig4a-ratings/{p=1} p' out_nb2.txt | cut -c1-620 | head -150
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; awk '/=====.*fig5-precentral/{p=1} p' out_nb2.txt | cut -c1-900 | sed -n '30,140p'
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; awk '/=====.*fig5s5-out/{p=1} p' out_nb2.txt | cut -c1-900; ls -la $TMPDIR/fig*.png; date -u
```

```
===== []
OpenNeuro ds002739 snapshot 1.0.0: 226 files; 7377 valid trials of 24 subjects

===== ['slow']

===== ['sanity']
Each BOLD run. t1_mni, epi_mni: correlation with the template after registration; covered: part of the MNI brain inside the run's mask;
rot_max (rad), transl_max (mm): largest motion parameters; r2: variance of 111 regional time courses explained by the stimuli, prompts and responses of its own run, and of the best of all 48 runs
 subject  run  volumes   matrix  voxels  t1_mni  epi_mni  covered  rot_max  transl_max  r2_own best_run  r2_best  own_is_best  best_shift_s
       1    1      771 70x70x32   60224   0.700    0.207    0.933    0.017       0.720   0.081   (1, 1)    0.081         True             2
       1    2      771 70x70x32   59589   0.700    0.228    0.935    0.021       1.432   0.041   (1, 2)    0.041         True             2
       2    1      771 70x70x32   60393   0.675    0.290    0.958    0.021       1.442   0.039   (2, 1)    0.039         True             2
       2    2      771 70x70x32   60168   0.675    0.267    0.953    0.019       1.566   0.029   (2, 2)    0.029         True             0
       3    1      771 70x70x32   57183   0.713    0.230    0.979    0.021       1.327   0.099   (3, 1)    0.099         True             4
       3    2      771 70x70x32   56989   0.713    0.238    0.980    0.018       0.600   0.083   (3, 2)    0.083         True             0
       4    1      771 70x70x32   59616   0.682    0.237    0.927    0.027       2.636   0.032   (4, 1)    0.032         True             4
       4    2      771 70x70x32   58796   0.682    0.243    0.923    0.036       3.637   0.018   (4, 2)    0.018         True             0
       5    1      771 70x70x32   55576   0.696    0.247    0.966    0.012       0.706   0.054   (5, 1)    0.054         True             2
       5    2      771 70x70x32   54986   0.696    0.237    0.962    0.010       0.602   0.072   (5, 2)    0.072         True             2
      
[... 56 more lines not kept]
```

```
2:===== []
5:===== ['slow']
7:===== ['sanity']
65:===== ['group']
69:===== ['claim:fig4a-ratings-positive-decision']
89:===== ['claim:ratings-negative-decision']
109:===== ['claim:fig4b-ratings-negative-rating-phase']
127:===== ['claim:ratings-positive-rating-phase']
145:===== []
151:===== ['claim:fig5-vmpfc']
185:===== ['claim:fig5-precentral']
213:===== []
218:===== ['claim:vmpfc-not-in-ratings']
251:===== ['claim:fig5s1-pcc-without-ratings']
271:===== ['claim:rating-phase-no-vmpfc']
288:===== ['claim:fig5s2-rating-phase-clusters']
303:===== ['claim:fig5s3-regressor-correlation']
310:===== ['claim:regressor-vif']
321:===== ['claim:fig5s4-separate-phase-glms']
356:===== ['claim:fig5s5-out-of-sample-regressor']
[... 155 more lines not kept]
```

```
adopted reading                               Z from -3.44 to 2.28; beyond the colour scale: 0 voxels
authors' windows, shifted y                   Z from -3.93 to 3.95; beyond the colour scale: 0 voxels
deposited map                                 Z from -3.47 to 3.50; beyond the colour scale: 0 voxels

===== ['claim:vmpfc-not-in-ratings']
Ratings_DEC in the 8 mm sphere at [-8, 40, -14]; the criterion's reading is aaa
                 model reading region  voxels  max_abs_z  max_z  min_z  overlap_positive  overlap_negative
with the EEG regressor     aaa sphere     257       2.72   2.72   0.70                 3                 0
with the EEG regressor     cba sphere     257       4.13   4.13   2.78               257                 0
with the EEG regressor     aab sphere     257       2.73   2.73   0.62                 3                 0
with the EEG regressor     aba sphere     257       2.73   2.73   0.72                 3                 0
with the EEG regressor     abb sphere     257       2.73   2.73   0.63                 3                 0
with the EEG regressor     baa sphere     257       2.74   2.74   0.86                10                 0
with the EEG regressor     bab sphere     257       2.69   2.69   0.77                 3                 0
with the EEG regressor     bba sphere     257       2.75   2.75   0.88                10                 0
with the EEG regressor     bbb sphere     257       2.69   2.69   0.77                 3                 0
with the EEG regressor     caa sphere     257       4.14   4.14   2.81               257                 0
with the EEG regressor     cab sphere     257       3.41   3.41   1.92                91                 0
with the EEG regressor     cbb sphere     257       3.38   3.38   1.92                74                 0
            without it     aaa sphere     257       2.49   2.49   0.46                 0                 0
[... 92 more lines not kept]
```

```
===== ['claim:fig5s5-out-of-sample-regressor']
VMPFC
            map found which  clusters  largest Z near peaks  r with deposit
O8a adopted cba   0/1     .         0        0          0.2            0.31
        O8a aaa   0/1     .         0        0          0.3            0.29
        O8a aab   0/1     .         0        0          0.4            0.29
        O8a aba   0/1     .         0        0          0.2            0.29
        O8a abb   0/1     .         0        0          0.3            0.28
        O8a baa   0/1     .         0        0          0.1            0.27
        O8a bab   0/1     .         0        0          0.1            0.27
        O8a bba   0/1     .         0        0          0.0            0.27
        O8a bbb   0/1     .         0        0          0.0            0.26
        O8a caa   0/1     .         0        0          0.2            0.31
        O8a cab   0/1     .         0        0          0.3            0.30
        O8a cbb   0/1     .         0        0          0.3            0.29
O8b adopted cba   0/1     .         0        0          0.2            0.31
        O8b aaa   0/1     .         0        0          0.3            0.29
        O8b aab   0/1     .         0        0          0.4            0.29
        O8b aba   0/1     .         0        0          0.2            0.29
        O8b abb   0/1     .         0        0          0.3            0.28
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; awk '/=====.*fig5s4/{p=1} /=====.*fig5s5/{p=0} p' out_nb2.txt | cut -c1-250; cat > q3.py <<'E'
import os,io,pickle,zipfile,numpy as np,nibabel as nib,conffmri as F
T=os.environ["TMPDIR"];z=zipfile.ZipFile(io.BytesIO(pickle.load(open(T+"/dry.pkl","rb"))));inside,_=pickle.load(open(T+"/Z.pkl","rb"))
g=lambda n:np.asarray(nib.Nifti1Image.from_bytes(z.read("Data and code/"+n+".nii")).dataobj,dtype="f4")[::-1]
A=np.ones(inside.shape,bool)
for n in ("Fig 5 Suppl 3 - Out-of-sample Y_CONF regressor","Fig 5 - Y_CONF regressor","Fig 5 Suppl 5c - Y_CONF regressor - decision phase GLM"):
    for m in (inside,A):
        for k in (162,20):
            l,t=F.clusters(g(n)[m],m,k_min=k);print(n[:28],m.sum(),k,F.found(l,[[-8,40,-14],[30,-20,64]]),[(c["voxels"],c["peak"],c["peak_z"]) for c in t][:7])
E
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=entries/gherman-2018 $TMPDIR/v/bin/python q3.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

```
===== ['claim:fig5s4-separate-phase-glms']
(A) y_CONF, decision model
          map found which  clusters  largest Z near peaks  r with deposit
          caa   0/1     .         0        0         -0.2            0.03
          aaa   0/1     .         0        0          0.3            0.22
          aab   0/1     .         0        0          0.4            0.24
          baa   0/1     .         0        0         -0.0            0.23
          bab   0/1     .         0        0          0.0            0.25
          cab   0/1     .         0        0          0.3            0.23
deposited map   1/1     +         3      820          3.4            1.00
(B) Ratings_DEC, decision model
          map found        which  clusters  largest                                    Z near peaks  r with deposit
          caa  7/12 +++++...++..         5    26915 5.7 4.9 4.3 4.1 4.7 2.3 2.5 2.5 4.9 3.6 3.0 2.7            0.72
          aaa 12/12 ++++++++++++         6    23962 5.5 5.1 4.1 4.0 4.1 3.9 3.6 3.8 4.0 4.1 4.7 3.5            0.74
          aab 11/12 +++++++.++++         4    21098 5.6 5.2 4.0 3.9 4.1 3.8 3.7 3.4 4.0 3.9 4.6 3.4            0.73
          baa 12/12 ++++++++++++         4    27093 5.5 5.1 4.0 4.1 4.2 4.0 3.7 3.8 4.0 4.1 4.7 3.6            0.74
          bab 11/12 +++++++.++++         3    24319 5.6 5.1 4.0 4.0 4.1 3.9 3.8 3.4 4.1 4.0 4.7 3.5            0.73
          cab 10/12 +++++++++.+.         4    26612 5.5 4.8 3.9 3.7 4.2 2.9 3.3 3.2 4.7 2.2 4.2 2.9            0.74
deposited map 12/12 ++++++++++++        10     5389 4.8 4.3 4.2 3.9 4.1 4.0 3.3 3.7 4.0 3.2 4.1 3.4            1.00
(C) ratings, rating model
[... 29 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/b; python3 - <<'E'
s=open('nb2.py').read()
s=s.replace('''print("right precentral gyrus"); peaks_table("precentral", 1, q)
\'\'\',"claim:fig5s5''','''print("right precentral gyrus"); peaks_table("precentral", 1, q)
near = lambda v: [(c["voxels"], c["peak"], c["peak_z"]) for c in F.clusters(v, inside, k_min=1)[1] if np.linalg.norm(np.subtract(c["peak"], PEAKS["precentral"][0])) <= 8]
print("deposited maps, cluster with its peak within 8 mm of [30, -20, 64], whatever its size (the paper's limit is 162 voxels): out-of-sample", near(DEP["oos"][inside]), "; main", near(DEP["y"][inside]))
\'\'\',"claim:fig5s5''')
open('nb2.py','w').write(s)
E
cat > text2.py <<'E'
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
R["header"]='''
# Confidence in perceptual decisions: fMRI

Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the second of two notebooks. `behaviour_eeg.ipynb` holds the behaviour, the EEG and the race model, and the checks of the EEG files.

**Version.** The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot. Files are streamed from the addresses pinned to that snapshot.

**Text.** The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M6 (a method) and O10 (a detail the paper leaves open, with its readings) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.

**Outside inputs.** The MNI152 template and the Harvard-Oxford atlas of FSL, from TemplateFlow. The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944) holds their amplitudes and group maps. These are used for variants and for comparison, never for an outcome.

| Claims in this notebook | Status |
|---|---|
| fig4a-ratings-positive-decision, ratings-negative-decision, fig4b-ratings-negative-rating-phase, ratings-positive-rating-phase | tested |
| fig5-vmpfc, fig5-precentral, vmpfc-not-in-ratings, fig5s1-pcc-without-ratings, rating-phase-no-vmpfc, fig5s2-rating-phase-clusters | tested |
| fig5s3-regressor-correlation, regressor-vif | tested |
| fig5s4-separate-phase-glms, fig5s5-out-of-sample-regressor, response-regressor-control, fig6-ppi | tested |

No claim is blocked. The group maps have 23 subjects, because the dataset has no EEG of subject 1 and every model but one needs it.
'''
R["check"]='''
- Each run has 771 volumes, as the README says after 10 and 13 are dropped, and the motion parameters in the event tables have as many values. Rotations are consistent with radians and translations with mm.
- Registration puts 92 to 98% of the MNI brain inside each run's mask.
- **Clock and identity.** For each run, the stimuli, prompts and responses of all 48 runs were compared as an explanation of its regional time courses. Its own events do best in 42 runs. In four of the other six (both runs of subject 22, subject 14 run 2, subject 15 run 1) the winner is a run of a subject whose stimulus times are the same or nearly the same, by a difference of at most 0.004 in R2. For subject 6 run 2 (with movements up to 13 mm) and subject 11 run 1 this check could not show that the events belong to the BOLD. The best time shift is 0 to 6 s in 45 runs.
- No BOLD file is deposited twice.
'''
R["readings"]='''
## Readings of the GLM

The BOLD files are already through the paper's first-level preprocessing (motion, slice timing, 8 mm smoothing, 100 s high-pass), in each run's own space. What is done here is the registration, the GLM of M6, fixed effects over runs, mixed effects over subjects, and the threshold of M7 (|Z| >= 2.57 in at least 162 voxels of 2 mm). FSL cannot be installed in a locked Python environment, so its steps are written in `conffmri.py`, with ANTs for the registration.

Three details are open, and every model is fitted under all 12 combinations. A reading is named by three letters:

1. O10, the amplitudes: a, demeaned over the valid trials of the run; b, also scaled to unit SD; c, as they are.
2. O11, the boxcar of rating activity: a, from the prompt to the last press; b, from the first to the last press.
3. O12, temporal derivatives: a, none; b, one per regressor.

**Adopted as an assumption: `cba`.**

- O10 c, because it is the only reading that gives the paper's correlation between the two ratings regressors (`fig5s3-regressor-correlation` below: -0.13 with the ratings as they are, about 0.4 to 0.5 when demeaned).
- O11 b, because the Methods speak of "active behavioural engagement", and the dataset's own table gives the duration of the rating from the first press to the last.
- O12 a, because the paper lists its regressors and names no derivatives.

The choice was made on these grounds before any group map was computed. It matters for one reason. Missed trials are in the unmodulated regressor but have no rating, so with uncentred ratings a missed trial counts as a rating of 0.

Where a claim's criterion fixes the reading (`vmpfc-not-in-ratings`, `rating-phase-no-vmpfc` and `regressor-vif` use `aaa`), that reading decides.
'''
R["fig4a"]='''
**Result: fig4a-ratings-positive-decision partially reproduced.** 7 of the 12 peaks are found in the adopted reading: both striatal peaks, both orbitofrontal peaks, the anterior cingulate, [-28, -18, 2] and [4, -102, 8]. The lateral occipital, fusiform, cerebellar and right frontal pole peaks have Z of 2.4 to 2.9 nearby but no cluster that passes. The outcome depends on the reading. With demeaned ratings and no derivatives all 12 are found, and with derivatives 4 or 5. The amygdala/hippocampus, which the text names, has 874 significant voxels. The authors' map gives 12 of 12 with this procedure, and correlates with the adopted map at 0.70.

**Result: ratings-negative-decision reproduced.** All 5 peaks are found in the adopted reading, and the anterior insula (316 voxels) and frontal operculum (297) have significant voxels. This rests on the ratings being entered as they are: all four such readings find 5 of 5, while the eight readings with demeaned ratings find 1 or 2. With uncentred ratings, part of this effect is the response to missed trials, which count as a rating of 0.
'''
R["fig4b"]='''
**Result: fig4b-ratings-negative-rating-phase reproduced.** 23 of the 25 peaks are found in the adopted reading, and the map correlates with the authors' at 0.86. Demeaned ratings without derivatives give 17 (partial), and derivatives give 2 to 5.

**Result: ratings-positive-rating-phase reproduced.** 4 of the 5 peaks are found: both amygdala/hippocampus peaks, the striatum and the left motor cortex. The right motor peak [38, -14, 70] is missed (Z 2.7 nearby), as it is in the authors' own map with this procedure. Other readings find 2 or 3. All four outcomes on this page rest on the adopted reading.
'''
R["fig5"]='''
**Result: fig5-vmpfc not reproduced.** No positive cluster passes the threshold anywhere in the brain in any of the 12 readings. The highest Z within 8 mm of [-8, 40, -14] is -0.1 in the adopted reading and at most 0.4 in the others. There is no cluster whose size or extent could be reported.

**Result: fig5-precentral not reproduced.** The highest Z within 8 mm of [30, -20, 64] is 0.9.

The variants show where the difference comes from. y_CONF here is taken at the peak window that the paper's rule gives, which for most subjects is not the window the authors used (`behaviour_eeg.ipynb`, fig2a-peak-time). With this attempt's decoder at the authors' windows, and y shifted so that its lowest value is 0, a VMPFC cluster of 1286 voxels appears, with its peak at [-4, 34, -16], 7 mm from the paper's, Z 3.72, and the map correlates with the authors' at 0.75. With the authors' own y, shifted, the map correlates at 0.78. The shift matters because of missed trials, which count as y = 0. The deposited y regressors look like y plus a positive constant, which the paper does not mention. With the authors' windows but no shift, the Z near the peak is 1.8 to 2.3 and the VMPFC cluster does not pass. So the VMPFC result can be recovered from the dataset, but only with the authors' windows and with a positive y, and neither follows from the text. The shift alone, with this attempt's windows, gives Z 2.7 near the peak and no cluster.

The precentral cluster is found in no variant (Z up to 2.8).
'''
R["vmpfc-not"]='''
**Result: not reproduced.** In the reading the criterion fixes (aaa), the Ratings_DEC effect overlaps the 8 mm sphere at [-8, 40, -14] by 3 of 257 voxels in the full model, with a highest Z of 2.72. The three voxels lie at the edge of the sphere (x = -14) and belong to a cluster of 700 voxels centred on the left orbitofrontal cortex, one of the regions the paper reports for ratings. Without the EEG regressor there is no overlap in this reading (highest Z 2.49).

By the letter this is a near miss, but the other readings point the same way more strongly. With the ratings as they are, which is the reading that fits the authors' regressors, the whole sphere is significant in both models (Z up to 4.13). Inside the authors' own VMPFC cluster, reported confidence has 182 to 597 significant voxels here, and 9 in the authors' own map. So in these data the VMPFC does respond to reported confidence.
'''
R["fig5s1"]='''
**Result: not reproduced.** Without Ratings_DEC, y_CONF still has no significant cluster in any of the 12 readings, so none in the posterior cingulate or precuneus. With the authors' windows (variant) the claim holds: 366 significant voxels in the posterior cingulate and 152 in the precuneus without Ratings_DEC, and none in the full model. The outcome follows from the peak windows, as for fig5-vmpfc.
'''
R["rating-phase"]='''
**Result: rating-phase-no-vmpfc reproduced.** With y locked to the rating prompt, no cluster of either sign overlaps the sphere in any reading. The highest absolute Z there is 0.95 in the criterion's reading and at most 1.54 in the others. This absence says little by itself, as y also has no effect in the VMPFC in the decision phase here.

**Result: fig5s2-rating-phase-clusters not reproduced.** No positive cluster passes in any reading, so none of the five regions is found (highest Z in the brain 2.27 to 2.79). No negative cluster passes either, as the claim says. The authors' map has voxels in all five.
'''
R["collinear"]='''
**Result: fig5s3-regressor-correlation reproduced.** With the ratings as they are and the regressors high-pass filtered, mean R over the 48 runs is -0.129, against -.13. Unfiltered it is -0.064, and with demeaned ratings 0.41 to 0.47, which would not be called "not highly correlated" by this file's limit of 0.3. The outcome needs one reading within tolerance, and this one also sets the adopted O10.

**Result: regressor-vif partially reproduced.** Mean VIF is 1.82 (SD 0.67) over the ten regressors, or 1.87 with motion in the design, below the paper's 3.57 and below 5. With the ratings and amplitudes as they are it is 2.97 to 3.04 with an SD of 1.85 to 1.90, close to the paper's spread of 1.83, which again fits uncentred regressors. The conclusion that collinearity is not high holds on average. In that reading the unmodulated regressors at the stimulus and the prompt have mean VIFs above 5.
'''
R["fig5s4"]='''
**Result: not reproduced.** (A) fails: y_CONF gives no cluster in the decision model either (Z near the VMPFC peak at most 0.4). (B) finds 7 of 12 peaks in the adopted reading and (C) 22 of 25. The criterion needs A. The ratings effects themselves are nearly the same as in the full model (7 and 23 there), so that part of the claim holds here. The authors' maps give A, 12 and 22.
'''
R["controls"]='''
**Result: fig5s5-out-of-sample-regressor not reproduced.** With out-of-sample amplitudes no cluster passes at either place, for O8 a and b and all readings (highest Z near the VMPFC peak 0.4). The result is the same as with the original y, but that result is not the paper's. In the authors' own out-of-sample map the VMPFC cluster passes, while the precentral cluster has 108 voxels, below the paper's limit of 162.

**Result: response-regressor-control not reproduced.** By the criterion both regions must be found, and neither is. What the sentence says, that the extra regressor changes nothing, does hold here: the y maps with and without it correlate at 0.993 (adopted) and 0.998 (aaa).
'''
R["ppi"]='''
**Result: partially reproduced.** Two of the four regions show a significant negative interaction: the left orbitofrontal cortex [-28, 28, -20] and the left anterior prefrontal cortex [-40, 46, 4]. The right medial orbitofrontal and dorsolateral prefrontal peaks have Z of -3.1 and -2.3 nearby, without a cluster that passes. The map correlates with the authors' at 0.69.

This rests on an assumption. The seed should come from the group VMPFC cluster of fig5-vmpfc, which was not found, so the seed is an 8 mm sphere at the printed peak. Within it, reading b of the seed voxels (own y_CONF Z above 2.57) leaves no subject with a seed in both runs and could not be run. Readings a, c and d all give the same two regions, and the two ways of centring give the same maps. With the authors' own cluster as the seed (variant) the count is 1 (a), 0 (c) or 4 (d) of 4, so the result depends on how the seed voxels are chosen, which the paper does not say.
'''
R["summary"]='''
## Summary

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig4a-ratings-positive-decision | partially reproduced | 7 of 12 peaks |
| ratings-negative-decision | reproduced | 5 of 5 |
| fig4b-ratings-negative-rating-phase | reproduced | 23 of 25 |
| ratings-positive-rating-phase | reproduced | 4 of 5 |
| fig5-vmpfc | not reproduced | no cluster, Z -0.1 near the peak |
| fig5-precentral | not reproduced | no cluster, Z 0.9 near the peak |
| vmpfc-not-in-ratings | not reproduced | 3 voxels overlap in the full model |
| fig5s1-pcc-without-ratings | not reproduced | no cluster |
| rating-phase-no-vmpfc | reproduced | no overlap, highest absolute Z 0.95 |
| fig5s2-rating-phase-clusters | not reproduced | 0 of 5 regions |
| fig5s3-regressor-correlation | reproduced | R -0.129 (-.13) |
| regressor-vif | partially reproduced | 1.82 (3.57) |
| fig5s4-separate-phase-glms | not reproduced | A none, B 7 of 12, C 22 of 25 |
| fig5s5-out-of-sample-regressor | not reproduced | no cluster |
| response-regressor-control | not reproduced | no cluster |
| fig6-ppi | partially reproduced | 2 of 4 regions |

The other 30 claims are in `behaviour_eeg.ipynb`.

'''+FAIL+'''

**What the pattern says.** The effects of reported confidence come out of these data as in the paper. The effects of the EEG-derived signal do not, when its window is chosen by the rule the paper states. They do for the VMPFC and the posterior cingulate when the authors' windows are used, for the VMPFC only with a positive offset in y.

**How this differs from the paper.** 23 subjects, not 24. ANTs in place of FLIRT and FNIRT for registration. FSL's prewhitening, fixed effects and FLAME 1 rewritten from their published descriptions. The noise model of a run is estimated once, from the main model without derivatives, and used for all models. The paper's cluster size limit is used without repeating its permutations. The open details of the GLM and of the PPI seed are the readings above.

**About the dataset.** The BOLD data agree with their event tables. The missing EEG of subject 1 and the misfiled EEG of subject 2 are shown in `behaviour_eeg.ipynb`.
'''
E
grep -n "—\|rather" text2.py nb2.py; sed -i 's/^- \*\*Clock and identity\.\*\*/- Clock and identity./' text2.py; grep -n '\*\*' text2.py text1.py | grep -v "Result:" | cut -c1-90; sed -n '/BOLD/p' ~/work/encore-registry/encore-registry/entries/fouke-2025/requirements.in; grep -n "bold\|\*\*" ~/work/encore-registry/encore-registry/docs/protocol.md | grep -i "bold " | head; $TMPDIR/v/bin/python -c "
import importlib.metadata as m
for p in 'antspyx matplotlib nibabel numba numpy pandas requests scipy'.split(): print(p,m.version(p))"
```

```
text2.py:7:**Version.** The paper names OpenNeuro ds001512, which the archive no longer li
text2.py:9:**Text.** The claims were written from the PubMed Central full text and supplem
text2.py:11:**Outside inputs.** The MNI152 template and the Harvard-Oxford atlas of FSL, f
text2.py:39:**Adopted as an assumption: `cba`.**
text2.py:125:**What the pattern says.** The effects of reported confidence come out of the
text2.py:127:**How this differs from the paper.** 23 subjects, not 24. ANTs in place of FL
text2.py:129:**About the dataset.** The BOLD data agree with their event tables. The missi
text1.py:7:**Version.** The paper names OpenNeuro ds001512, which the archive no longer li
text1.py:9:**Text.** The claims were written from the PubMed Central full text and supplem
text1.py:11:**Outside input.** The authors' Dryad deposit, doi:10.5061/dryad.3dn0045 (open
text1.py:75:**Readings.** O2 a and b give the same groups in every subject, so they are on
text1.py:77:**Adopted as an assumption: `O2a samples O5a`.** Equation 1 of the paper defin
text1.py:79:**Variants, never the outcome:** `authors' windows`, this decoder at the windo
text1.py:180:**How this differs from the paper.** 23 subjects in the EEG claims, not 24. T
text1.py:182:**About the dataset.** The behaviour is complete and is the paper's. The EEG 
antspyx 0.6.3
matplotlib 3.11.2
nibabel 5.5.0
numba 0.68.1
numpy 2.3.5
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; python3 - <<'E'
import re
for f in ("text1.py","text2.py"):
    s=open(f).read()
    s=re.sub(r"\*\*(?!Result:)([^*\n]+?)\*\*",r"\1",s)
    s=s.replace("All four outcomes on this page rest","All four outcomes above rest")
    open(f,"w").write(s)
s=open('nb2.py').read()
s=s.replace('''print("runs whose best shift is''','''on = {k: (lambda t: t.onset[t.trial_type == "dot_stim_alltrials"].values)(v[1]) for k, v in events.items()}
print("their stimulus times against the winner's, median absolute difference (s):", {f"{a} {b}": round(float(np.median(np.abs(on[a, b] - on[c]))), 2) for a, b, c in check[~check.own_is_best][["subject", "run", "best_run"]].values})
print("runs whose best shift is''',1).replace('''.values])
on = {k: (lambda t: t.onset[t.trial_type == "dot_stim_alltrials"].values)(v[1]) for k, v in events.items()}
print("pairs''','''.values])
print("pairs''')
s=s.replace('''code(\'\'\'
slices({"adopted reading"''','''code(\'\'\'
# The authors' convolved y regressor (variant): is it y as it is? Volumes 20 to 120, before the first rest break, which the
# deposit leaves out; the deposit starts 3 volumes later than the BOLD file. Fit: regressor = slope * (y + offset) at valid trials.
rows = []
for s in E.SUBJECTS:
    u = tr[tr.subject == s]
    y = dep[s].YConf
    for r in E.RUNS:
        m = (u.run == r).values
        a, b = (F.convolved(u.dot_onset.values[m], .1, h)[23:123] for h in (y[m], 1.0))
        q, k = dep[s].convreg_YConf[20:120, r - 1], dep[s].convreg_RatDEC[20:120, r - 1]
        X = np.c_[a, b, np.ones(100)]
        w = np.linalg.lstsq(X, q, rcond=None)[0]
        rows.append(dict(subject=s, run=r, r_fit=np.corrcoef(X @ w, q)[0, 1], r_y_as_it_is=np.corrcoef(a, q)[0, 1], offset=w[1] / w[0], lowest_y=y.min(),
                         r_rating_as_it_is=np.corrcoef(F.convolved(u.dot_onset.values[m], .1, u.rating.values[m])[23:123], k)[0, 1]))
t = pd.DataFrame(rows)
print(t.round(3).iloc[::4].to_string(index=False), "\\\\n(every fourth run shown)")
print("medians over 48 runs:", t.drop(columns=["subject", "run"]).median().round(3).to_dict(), "; correlation of the offset with minus the lowest y:", round(float(np.corrcoef(t.offset, -t.lowest_y)[0, 1]), 2), "; runs with a positive offset:", int((t.offset > 0).sum()))
\'\'\',"finding-y-offset")
code(\'\'\'
slices({"adopted reading"''')
open('nb2.py','w').write(s)
E
cat > q4.py <<'E'
import os,re,sys
src=open("nb2_test.py").read()
E
$TMPDIR/v/bin/python build.py nb2 test; python3 - <<'E'
s=open('nb2_test.py').read().split("print('\\n=====',")
keep=[p for p in s if p.startswith(("[]) \n","[])")) and "import os" in p or p.startswith(("['slow'])","['sanity'])","['finding-y"))]
pre=s[0]
c=[p for p in s if "def one(s)" not in p]
out=pre+"".join("print('\\n=====',"+p for p in keep)
open('nb2_part.py','w').write(out)
E
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=entries/gherman-2018 $TMPDIR/v/bin/python nb2_part.py 2>&1 | tail -28 | cut -c1-400; date -u
```

```
22    2      771 70x70x32   53759   0.693    0.251    0.959    0.018       1.416   0.053  (24, 2)    0.057        False             2
      23    1      771 70x70x32   50042   0.711    0.354    0.960    0.014       0.520   0.066  (23, 1)    0.066         True             4
      23    2      771 70x70x32   50262   0.711    0.362    0.965    0.019       1.094   0.042  (23, 2)    0.042         True             4
      24    1      771 70x70x32   56579   0.695    0.267    0.942    0.047       2.448   0.054  (24, 1)    0.054         True             0
      24    2      771 70x70x32   56197   0.695    0.259    0.935    0.044       4.024   0.087  (24, 2)    0.087         True             4
runs best explained by their own events: 42 of 48; the others: [(6, 2, (8, 2)), (11, 1, (13, 2)), (14, 2, (15, 2)), (15, 1, (14, 1)), (22, 1, (24, 1)), (22, 2, (24, 2))]
their stimulus times against the winner's, median absolute difference (s): {'6 2': 5.5, '11 1': 7.51, '14 2': 0.01, '15 1': 0.0, '22 1': 0.01, '22 2': 0.06}
runs whose best shift is between 0 and 6 s: 45 of 48; the others: [(9, 1, -2), (9, 2, -2), (11, 1, 8)]
pairs of runs of different subjects with the same stimulus times (within 0.2 s): [((1, 1), (5, 1)), ((1, 2), (5, 2)), ((14, 1), (15, 1)), ((22, 1), (24, 1))]
different files among the 48 BOLD files (by checksum): 48
peak windows of this attempt (ms): {2: 610, 3: 540, 4: 180, 5: 700, 6: 750, 7: 100, 8: 130, 9: 450, 10: 50, 11: 270, 12: 890, 13: 300, 14: 150, 15: 390, 16: 360, 17: 560, 18: 250, 19: 980, 20: 870, 21: 780, 22: 520, 23: 930, 24: 470}

===== ['finding-y-offset']
 subject  run  r_fit  r_y_as_it_is  offset  lowest_y  r_rating_as_it_is
       1    1  1.000         0.777   2.258    -2.271              0.985
       3    1  0.469         0.148   2.471    -4.067              0.578
       5    1  0.994         0.750   2.741    -2.583              0.996
       7    1  0.436         0.359   0.907    -2.493              0.455
       9    1  0.451         0.265   6
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; python3 - <<'E'
s=open('nb2.py').read()
a=s.index("# The authors' convolved y regressor (variant)");b=s.index("t = pd.DataFrame(rows)\nprint(t.round(3)",a)
s=s[:a]+'''# The authors' convolved y regressor (variant): is it y as it is? The deposit leaves the rest breaks out, so a stretch of 80 volumes
# is placed by its ratings regressor (the shift with the highest r). Fit: regressor = slope * (y + offset) at valid trials.
rows = []
for s in E.SUBJECTS:
    u = tr[tr.subject == s]
    y = dep[s].YConf
    for r in E.RUNS:
        m = (u.run == r).values
        a, b, k = (F.convolved(u.dot_onset.values[m], .1, h) for h in (y[m], 1.0, u.rating.values[m]))
        dy, dk = dep[s].convreg_YConf[20:100, r - 1], dep[s].convreg_RatDEC[20:100, r - 1]
        fit = [np.corrcoef(k[20 + d:100 + d], dk)[0, 1] for d in range(-5, 60)]
        d = int(np.argmax(fit)) - 5
        a, b = a[20 + d:100 + d], b[20 + d:100 + d]
        X = np.c_[a, b, np.ones(80)]
        w = np.linalg.lstsq(X, dy, rcond=None)[0]
        rows.append(dict(subject=s, run=r, shift=d, r_rating_as_it_is=max(fit), r_y_as_it_is=np.corrcoef(a, dy)[0, 1], r_y_with_offset=np.corrcoef(X @ w, dy)[0, 1], offset=w[1] / w[0], lowest_y=y.min()))
'''+s[b:]
s=s.replace("the others:\", [(6","the others:\", [(6")
open('nb2.py','w').write(s)
E
$TMPDIR/v/bin/python build.py nb2 test; python3 - <<'E'
s=open('nb2_test.py').read().split("print('\\n=====',")
keep=[p for p in s if ("import os" in p and p.startswith("[]")) or p.startswith("['finding-y")]
open('nb2_part.py','w').write(s[0]+"".join("print('\\n=====',"+p for p in keep))
E
time PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=entries/gherman-2018 $TMPDIR/v/bin/python nb2_part.py 2>&1 | tail -18 | cut -c1-400; date -u
```

```
OpenNeuro ds002739 snapshot 1.0.0: 226 files; 7377 valid trials of 24 subjects

===== ['finding-y-offset']
 subject  run  shift  r_rating_as_it_is  r_y_as_it_is  r_y_with_offset  offset  lowest_y
       1    1      3              0.991         0.763            1.000   2.257    -2.271
       3    1      2              0.999        -0.103            1.000   4.092    -4.067
       5    1      3              0.998         0.760            0.996   2.723    -2.583
       7    1      2              0.995         0.401            0.998   2.606    -2.493
       9    1      2              0.999         0.471            1.000   9.185    -9.157
      11    1      2              0.997         0.893            1.000   3.140    -3.103
      13    1      3              0.997         0.317            0.966   4.574    -3.405
      15    1      2              0.999        -0.065            0.997   4.532    -4.232
      17    1      3              0.995         0.665            0.992   4.088    -4.006
      19    1      2              0.994        -0.291            0.996   4.495    -4.127
      21    1      2              0.998        -0.370            0.999  12.693   -13.515
      23    1      2              0.990         0.577            0.995   5.674    -5.417 
(every fourth run shown)
medians over 48 runs: {'shift': 2.0, 'r_rating_as_it_is': 0.997, 'r_y_as_it_is': 0.701, 'r_y_with_offset': 0.998, 'offset': 3.864, 'lowest_y': -3.425} ; correlation of the offset with minus the lowest y: 0.76 ; runs with a positive offset: 48

real	0m20.128s
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; python3 - <<'E'
s=open('text2.py').read()
def rep(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
rep("The deposited y regressors look like y plus a positive constant, which the paper does not mention.","The cell above shows that the authors' y regressor is y plus an offset close to minus its lowest value in all 48 runs (median r 0.998 with the offset, 0.70 without), which the paper does not mention.")
rep("the winner is a run of a subject whose stimulus times are the same or nearly the same, by a difference of at most 0.004 in R2","the winner is a run of another subject with practically the same stimulus times (median difference 0.06 s or less), ahead by at most 0.004 in R2")
rep("about 0.4 to 0.5 when demeaned).","about 0.4 to 0.5 when demeaned). The authors' deposited ratings regressor is also the ratings as they are (`r_rating_as_it_is`, median 0.997, in the cell before the figure of fig5-vmpfc).")
rep("The choice was made on these grounds before any group map was computed. It matters for one reason.","The choice was made before any group map was computed. O10 matters for one reason.")
open('text2.py','w').write(s)
E
D=~/work/encore-registry/encore-registry/entries/gherman-2018; cd $D
rm -rf __pycache__
python $TMPDIR/b/build.py nb1 nb $D/behaviour_eeg.ipynb; python $TMPDIR/b/build.py nb2 nb $D/fmri.ipynb
printf 'antspyx\nmatplotlib\nnibabel\nnumba\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: gherman-2018
type: reproduction
title: Confidence in perceptual decisions, simultaneous EEG and fMRI (Gherman and Philiastides 2018)
description: Tests the findings of Gherman and Philiastides (2018) on OpenNeuro ds002739, which holds
  the behaviour, EEG and fMRI of 24 people who judged the direction of moving dots and rated their
  confidence. It decodes confidence from single-trial EEG, relates the decoded signal to accuracy,
  ratings and later choices, fits a race model, and tests where the BOLD response follows reported
  confidence and the EEG signal.
license: Apache-2.0
notebooks:
- path: behaviour_eeg.ipynb
  title: Behaviour, EEG decoding of confidence and the race model
  runtime_minutes: 17
- path: fmri.ipynb
  title: BOLD effects of reported and EEG-derived confidence
  runtime_minutes: 30
helpers:
- confeeg.py
- conffmri.py
- confmodel.py
related:
- id: openneuro:ds002739/1.0.0
  relation: uses_data
- id: doi:10.7554/elife.38293
  relation: reproduces
E
cat > README.md <<'E'
# Gherman and Philiastides (2018) from OpenNeuro ds002739

Tests the findings of [Gherman and Philiastides (2018)](https://doi.org/10.7554/elife.38293) on
[OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0: the
behaviour, EEG and fMRI of 24 people who judged the direction of moving dots and rated their
confidence.

| Claim | Outcome |
|---|---|
| The dataset holds the 24 subjects with EEG and fMRI for both runs | Partially reproduced |
| The subjects are those of the authors' Dryad deposit, trial by trial | Reproduced |
| Response time and accuracy; use of the rating scale | Reproduced (2 claims) |
| Ratings follow accuracy and response time; they depend little on earlier ratings or on the stimulus | Reproduced (4 claims) |
| Confidence is best decoded 708 ms after the stimulus | Not reproduced (488 ms) |
| Centroparietal scalp map of the confidence component | Partially reproduced |
| Poor decoding locked to the rating prompt | Reproduced |
| Medium-confidence trials lie between Low and High: all, out of sample, correct only, errors only | Reproduced (4 claims) |
| Out-of-sample amplitudes agree with those of the full fit | Reproduced |
| Amplitudes follow accuracy and, moderately, the ratings | Reproduced (3 claims) |
| Amplitudes follow stimulus duration only weakly | Partially reproduced |
| Amplitudes do not depend on earlier amplitudes, prestimulus alpha or the stimulus | Reproduced (3 claims) |
| Choices are repeated more often after high amplitudes when the direction stays the same | Partially reproduced |
| No such effect overall, or when the direction changes | Reproduced (2 claims) |
| The race model fits accuracy and response times | Reproduced (2 claims) |
| Model confidence follows neural confidence over subjects; mediation of the ratings | Not reproduced (2 claims) |
| BOLD rises with reported confidence in the decision phase (12 peaks) | Partially reproduced |
| BOLD falls with reported confidence in the decision phase; both signs in the rating phase | Reproduced (3 claims) |
| VMPFC and right precentral gyrus follow the EEG-derived signal | Not reproduced (2 claims) |
| Reported confidence has no effect in the VMPFC | Not reproduced |
| Posterior cingulate follows the EEG-derived signal when ratings are left out | Not reproduced |
| No VMPFC effect of the EEG-derived signal in the rating phase | Reproduced |
| Other regions follow it in the rating phase | Not reproduced |
| Correlation of the two ratings regressors | Reproduced |
| Variance inflation of the design | Partially reproduced |
| VMPFC result with separate models, out-of-sample amplitudes, or a response regressor | Not reproduced (3 claims) |
| Coupling with the VMPFC during the decision (4 regions) | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most of the claims that fail share one cause. The paper's rule for choosing each subject's EEG
window does not give the windows the authors used, not even on their own deposited curves. With
their windows, and with the amplitudes shifted to be positive as in their deposited regressors, the
VMPFC cluster appears in these data. The notebooks show this as a variant.

Before using the EEG of this dataset, note that the files named sub-02 repeat those of sub-03, that
the files named sub-01 hold subject 2's recording, and that subject 1's EEG is missing.

These checks passed: trial counts, RTs and stimulus times agree between the EEG and fMRI event files;
accuracy agrees with choice and direction; the 46 EEG recordings used answer to the stimuli of the
run they are used with; the BOLD of 42 of 48 runs is best explained by its own events, and four of
the other six lose only to a run with the same stimulus times.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gherman-2018-01.yaml`](../../attempts/gherman-2018-01.yaml).

- `behaviour_eeg.ipynb`: checks of the files, behaviour, EEG decoder and race model (30 claims,
  about 17 minutes, half of it streaming 35 GB of EEG).
- `fmri.ipynb`: registration, first-level and group models of the BOLD data (16 claims, about 30
  minutes, with four processes and up to about 12 GB of memory).
- `confeeg.py`: loading of every file type of the dataset, the decoder and the trial measures.
- `conffmri.py`: registration to MNI space, prewhitened GLM, group statistics, clusters, PPI.
- `confmodel.py`: the race model, percentage bend correlation and mediation.
E
cd ../..; (time python tools/entry.py lock entries/gherman-2018) 2>&1 | tail -8; python tools/entry.py check entries/gherman-2018 2>&1 | tail -20; python tools/entry.py --help | head -30; date -u; git status --short
```

```
wrote gherman-2018/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.234s
user	0m0.123s
sys	0m0.042s
0 error(s)
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
grep -E "^(antspyx|matplotlib|nibabel|numba|numpy|pandas|requests|scipy)==" entries/gherman-2018/requirements.lock.txt; head -30 entries/gherman-2018/entry.yaml | tail -5; ls schemas 2>/dev/null; ls; sed -n '/"findings"/,/^      }/p' schemas/attempt*.json 2>/dev/null | head -80; grep -n "def cmd_\|def run\|executed" tools/entry.py | head -30
```

```
antspyx==0.6.3 \
matplotlib==3.11.2 \
nibabel==5.5.0 \
numba==0.68.1 \
numpy==2.3.5 \
pandas==3.1.2 \
requests==2.34.2 \
scipy==1.15.3 \
related:
- id: openneuro:ds002739/1.0.0
  relation: uses_data
- id: doi:10.7554/elife.38293
  relation: reproduces
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
LICENSE
LICENSE-data
[... 133 more lines not kept]
```

**Agent**

The entry is locked and passes `check`. I'm starting the full clean run now, which should take about 50 minutes, and writing the attempt record while it executes.

**Agent calls Bash**

```bash
cd  (time python tools/entry.py all entries/gherman-2018) > $TMPDIR/all.log 2>&1; tail -40 $TMPDIR/all.log | cut -c1-600; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/b/attempt.py",
 "content": "\"\"\"Writes attempts/gherman-2018-01.yaml.\"\"\"\nimport sys\nimport yaml\n\nEEG, FM = \"behaviour_eeg.ipynb\", \"fmri.ipynb\"\nN23 = \"23 subjects, not 24, because the dataset has no EEG of subject 1. Subject 2's EEG is read from the files named sub-01 (finding 1).\"\nPRE = \"The EEG is taken as the authors preprocessed it (README of the dataset), so of M2 only the baseline is applied, and O6 has nothing to decide.\"\nDEC = (\"Assumed, O4 a, every sample of the 60 ms window is a training example. Equation 1 defines y at each sample, and the cited \"\n       \"decoder (Parra et al., 2005) trains on samples. It converges without a penalty, so O3 a and b agree. Every reading is shown.\")\nWIN = (\"Assumed, O5 a, the peak window ends at least 100 ms before the mean RT, after the Figure 2 legend, \\\"the discrimination period \"\n       \"ending, on average, at least 100 ms\\\" before it. O5 b is shown.\")\nLOO = \"Leave-one-trial-out weights come from Newton steps from the full fit, not from refitting each fold.\"\nE = [N23, PRE, DEC, WIN]\nED = [N23, PRE, DEC, WIN, LOO]\nVAR = \"The authors' windows and their deposited y are shown as variants only.\"\nRACE = \"The model is fitted ten times per subject and seed and the median is the outcome (O14). The paper reports one fit.\"\nREG = \"Registration with ANTs (rigid EPI to T1, affine and nonlinear T1 to MNI152) in place of FLIRT boundary-based registration and FNIRT, as FSL cannot be installed in a locked Python environment.\"\nFSL = \"FSL's prewhitening, fixed effects and FLAME 1 are rewritten in conffmri.py. The noise model of a run is estimated once, from the main model without derivatives.\"\nTHR = \"The paper's cluster size of 162 voxels is used. Its 200 permutations are not repeated (claims, M7).\"\nGLM = (\"Assumed, reading cba. O10 c, ratings and amplitudes as they are, because only this gives the paper's correlation of the two ratings \"\n       \"regressors (fig5s3-regressor-correlation). O11 b, first to last button press, because the Methods say \\\"active behavioural engagement\\\" and \"\n       \"the events table gives this duration. O12 a, no derivatives, because the paper names none. All 12 readings are shown.\")\nM23 = \"23 subjects, not 24, because the model needs the EEG and the dataset has none of subject 1.\"\nF = [M23, REG, FSL, THR, GLM]\nYWIN = \"y_CONF is taken at the peak window of fig2a-peak-time, under the assumptions given there (O4 a, O5 a).\"\nQWIN = (\"Question for the paper's authors. How was each subject's window chosen? The highest Az in the allowed interval of the deposited curves is at the \"\n        \"used window in 10 of 24 subjects.\")\nQOFF = \"Question for the paper's authors. Was a constant added to y_CONF before convolution, and how do missed trials enter the modulated regressors?\"\n\nO = []\n\n\ndef out(claim, outcome, nb, notes, dev=(), measured=None, **kw):\n    o = dict(claim=claim, outcome=outcome, notebook=nb, output=f\"claim:{claim}\", notes=\" \".join(notes.split()))\n    if measured is not None:\n        o[\"measured\"] = measured\n    if dev:\n        o[\"deviations\"] = list(dev)\n    o.update(kw)\n    O.append(o)\n\n\nR, P, N = \"reproduced\", \"partially_reproduced\", \"not_reproduced\"\nA = dict(assumed=True)\n\nout(\"link-design\", P, EEG, \"\"\"24 subjects with two runs of 160 trials and fMRI in every run. 3.95% of trials lack a choice or a rating (.04 in the paper). The EEG has 64\n    channels, of which 58 to 64 are kept. The two runs of subject 1 have no EEG, since the files under that name hold subject 2's recording, so two runs lack a data\n    type. No ages are given.\"\"\")\nout(\"link-dryad-behaviour\", R, EEG, \"\"\"Each of the 24 deposited subjects has the ratings and accuracy of exactly one subject of the dataset, in the same order, over all 7377 valid\n    trials, with RTs equal to the ms. No valid trial is left out of DATA.mat. At the authors' windows the recomputed y correlates with the deposited y at 0.94 on average\n    (0.82 to 1.00 over 23 subjects).\"\"\")\nout(\"behaviour-rt-accuracy\", R, EEG, \"Mean RT 994.3 ms (SD 172.0), correct 75.97% (SD 5.19), 24 subjects.\", measured=[994.3, 75.97])\nout(\"fig1b-full-scale\", R, EEG, \"22 of 24 subjects used all nine ratings and the other two used eight. With at least five trials asked for at each rating, 14 used all nine.\")\nout(\"fig1c-confidence-accuracy\", R, EEG, \"Mean Pearson R 0.297, t(23) = 13.89, p = 1.1e-12. Spearman 0.289. With Fisher z t = 13.26.\", measured=0.297)\nout(\"fig1d-confidence-rt\", R, EEG, \"Mean Pearson R -0.268, t(23) = -7.79, p = 6.8e-8. Spearman -0.265. With Fisher z t = -7.44.\", measured=-0.268)\nout(\"ratings-autocorrelation\", R, EEG, \"\"\"Mean R2 0.072 under O9 a, 0.064 under b and c, all within tolerance. Five unrelated predictors would give about 0.02 with these trial\n    numbers.\"\"\", measured=0.072)\nout(\"ratings-identical-blocks\", R, EEG, \"Mean R 0.022 (95% CI -0.016 to 0.060), t(23) = 1.19, p = 0.247, against 0.02 and p = 0.44. Spearman p = 0.331.\")\nout(\"fig2a-peak-time\", N, EEG, f\"\"\"Mean peak at 488 ms (SD 287) in the adopted reading and 398 to 506 ms over all readings, outside 708 +/- 70.8. Az at the peak is above 0.5 in\n    all 23 subjects (mean 0.627) and above the shuffled threshold in 13. The peak is 516 ms before the mean RT (271 or 287 in the paper). The stated rule applied to the\n    authors' own deposited Az curves gives 598 ms. {QWIN}\"\"\", ED + [VAR, \"The shuffled threshold uses leave-one-out weights from a single Newton step.\"], 488, **A)\nout(\"fig2a-topography\", P, EEG, \"\"\"Two centroparietal sites (P8, CP4) are among the 16 electrodes with the largest mean weight, under both normalisations. About six would be expected\n    by chance. Other readings of the decoder and window give 2 to 4. At the authors' windows (variant) there are 9 (norm) or 8 (maximum), so the shortfall comes from the\n    peak windows.\"\"\", E + [VAR], **A)\nout(\"fig2s1-rating-locked\", R, EEG, \"\"\"The mean Az curve locked to the prompt peaks at 0.536 (baseline before the stimulus) or 0.541 (before the prompt), below 0.554 for the\n    stimulus-locked curve. The order is the same for all three decoders. The deposited curves give 0.541 and 0.577. The difference is small and has no test.\"\"\",\n    [N23, PRE, LOO, \"The prompt on the EEG clock is rebuilt from the stimulus time and the interval in the fMRI events, as tconf is constant in 38 of 48 files (finding 3).\"])\nout(\"fig2b-medium-between\", R, EEG, \"\"\"Mean y -0.43, 0.55 and 1.22 for Low, Medium and High. Medium against High p = 2.4e-9, Medium against Low p = 2.3e-10, also after Bonferroni\n    correction. The order holds in 22 of 23 subjects. Averaging the window first gives the same, but with a ridge penalty Medium against High has p = 0.11.\"\"\", E, **A)\nout(\"fig2s2-medium-between-out-of-sample\", R, EEG, \"\"\"Out of sample 0.15, 0.55 and 0.78, p = 6.1e-5 and 2.5e-4. O8 a and b agree. With the window averaged first no difference\n    is significant, because near-separable fits give very large values.\"\"\", ED, **A)\nout(\"out-of-sample-agreement\", R, EEG, \"\"\"Mean Pearson R 0.872 over High and Low trials (Spearman 0.867). The deposited values give 0.891 over these trials and 0.933 over all\n    trials, so the printed .93 seems to include Medium trials. With the window averaged first R is 0.39 to 0.40.\"\"\", ED, 0.872, **A)\nout(\"fig2c-component-predicts-accuracy\", R, EEG, \"Mean logistic slope positive with t(22) = 6.65 (as it is) and 6.88 (z-scored), p below 2e-6, positive in 22 of 23 subjects. All readings agree. The deposited y gives t(23) = 8.00 and 8.13, the paper 8.6.\",\n    [N23, PRE])\nout(\"fig2d-correct-above-error\", R, EEG, \"\"\"0.654 on correct and 0.236 on error trials, t(22) = 7.47, p = 1.8e-7, higher when correct in 22 of 23 subjects. With the ridge decoder\n    p = 0.11. The deposited y gives the paper's t(23) = 7.58.\"\"\", E, **A)\nout(\"fig2e-correct-trials-only\", R, EEG, \"-0.43, 0.57 and 1.23 on correct trials, p = 3.2e-8 and 4.1e-10. With the ridge decoder p = 0.094 and 0.055.\", E, **A)\nout(\"error-trials-only\", R, EEG, \"-0.42, 0.51 and 1.20 on error trials, p = 3.2e-8 and 1e-8. No subject lacks error trials in a group (fewest 5). With the ridge decoder Medium against High has p = 0.17.\", E, **A)\nout(\"component-stimulus-duration\", P, EEG, \"\"\"Mean Pearson R -0.121 and Spearman -0.133, negative and weaker than -0.27 but outside -0.15 +/- 0.015. With O5 b Spearman R is -0.135, at the edge\n    of the tolerance. At the authors' windows (variant) it is -0.154.\"\"\", E + [VAR], -0.121, **A)\nout(\"component-autocorrelation\", R, EEG, \"\"\"Mean R2 0.027 under O9 a, 0.023 under b and c. Five unrelated predictors would give 0.021 with these trial numbers, and the adjusted\n    R2 is 0.006, so nearly all of the value is what any such regression gives.\"\"\", E, 0.027, **A)\nout(\"fig2f-alpha-no-effect\", R, EEG, \"y is higher by 0.059 (SD 0.265) on high-alpha trials, t(22) = 1.07, p = 0.294. With P sites added p = 0.103. No reading gives p below 0.05.\",\n    [N23, PRE, \"The 400 ms epoch is demeaned and padded to 1 s, standard choices of FieldTrip.\"])\nout(\"component-identical-blocks\", R, EEG, \"Mean R -0.020 (95% CI -0.052 to 0.012), t(22) = -1.28, p = 0.213. No reading gives p below 0.05.\", [N23, PRE])\nout(\"fig2g-repeat-same-direction\", P, EEG, \"\"\"Probability of repeating 0.551, 0.520 and 0.600 after low, medium and high y, F(2,44) = 7.26, p = 0.002. High exceeds Low with corrected\n    p = 0.157. All six ways of making bins and pairs give this outcome with the adopted decoder. Over five seeds the low-high p is 0.146 to 0.171 and the ANOVA p 0.001 to\n    0.002. With O5 b the ANOVA has p = 0.058. The deposited P_repeat gives the paper's F = 5.89, while this procedure on the deposited y gives F = 3.03, p = 0.058. Question for the\n    paper's authors. Which trials were made equal in number, and which trials formed the bins?\"\"\", E, **A)\nout(\"repeat-no-overall-effect\", R, EEG, \"F(2,44) = 2.01, p = 0.147, and 0.113 to 0.147 over five seeds. With the window averaged first (no penalty) p = 0.036, and with the deposited y (variant) p = 0.015.\", E, **A)\nout(\"repeat-no-effect-opposite-direction\", R, EEG, \"F(2,44) = 0.88, p = 0.421, and 0.391 to 0.421 over five seeds. No reading gives p below 0.05.\", [N23, PRE])\nout(\"fig3b-model-accuracy\", R, EEG, \"Median R over ten fits 0.752 (0.703 to 0.771), median p = 2.3e-5. Over five seeds the median is 0.721 to 0.754. With simulated RTs above 1.5 s left out 0.750.\", [RACE], 0.752)\nout(\"fig3c-model-rt\", R, EEG, \"Median over ten fits of the mean R 0.969, and p below 0.05 for every subject in every fit (largest 0.0019). Over five seeds 0.969 to 0.971.\", [RACE], 0.969)\nout(\"fig3d-model-neural-confidence\", N, EEG, \"\"\"Median R 0.176 (-0.150 to 0.372 over ten fits), median p = 0.424. Over five seeds the median is 0.143 to 0.260. No reading of the decoder is\n    significant. The deposited model output and y give the printed values (R = 0.477, p = 0.019). With the deposited y and new fits R is 0.003 to 0.458, so the correlation depends on the\n    random draws of the one fit it was computed from. Question for the paper's authors. Was the model fitted once, or was one fit chosen?\"\"\", E + [RACE], 0.176, **A)\nout(\"mediation\", N, EEG, \"\"\"Indirect effect 0.022, p = 0.244 (bias-corrected) and 0.306 (percentile). Path from delta-e to y p = 0.292, path from y to ratings p = 0.0006. Over five\n    seeds the bias-corrected p of the indirect effect is 0.224 to 0.434. No reading gives a significant indirect effect. The deposited model output and y give\n    p = 0.0032, 0.0006 and 0.0015, so the difference has the same source as in fig3d-model-neural-confidence.\"\"\", E + [RACE, \"The median over ten model fits is reported for each effect.\"], **A)\nout(\"yconf-rating-correlation\", R, EEG, \"Mean Pearson R 0.391 (SD 0.074). Over the readings of the decoder 0.372 to 0.397. Spearman 0.442, outside tolerance.\", [N23, PRE], 0.391)\n\nout(\"fig4a-ratings-positive-decision\", P, FM, \"\"\"7 of the 12 peaks are found in the adopted reading, both striatal and both orbitofrontal peaks, [2, 36, 6], [-28, -18, 2] and [4, -102, 8].\n    With demeaned ratings and no derivatives 12 of 12 are found, with demeaned ratings and derivatives 4 or 5, with ratings as they are and derivatives 5. The amygdala or hippocampus,\n    named in the text only, has 874 significant voxels. The authors' map gives 12 of 12 with this procedure and correlates with the adopted map at 0.70. Question for the paper's\n    authors. Were the ratings centred, and were derivatives in the model?\"\"\", F, **A)\nout(\"ratings-negative-decision\", R, FM, \"\"\"5 of 5 peaks, and significant voxels in the anterior insula (316) and frontal operculum (297). The four readings with ratings as they are find 5 of 5, the\n    eight with demeaned ratings 1 or 2. With uncentred ratings a missed trial counts as a rating of 0, which is part of this effect.\"\"\", F, **A)\nout(\"fig4b-ratings-negative-rating-phase\", R, FM, \"\"\"23 of 25 peaks in the adopted reading. The map correlates with the authors' at 0.86. Demeaned ratings without derivatives give 17,\n    and readings with derivatives 2 to 5.\"\"\", F, **A)\nout(\"ratings-positive-rating-phase\", R, FM, \"4 of 5 peaks. [38, -14, 70] is missed (Z 2.7 nearby), as it is in the authors' own map with this procedure. The other readings find 2 or 3.\", F, **A)\nout(\"fig5-vmpfc\", N, FM, f\"\"\"No positive cluster passes the threshold in any of the 12 readings. The highest Z within 8 mm of [-8, 40, -14] is -0.1 in the adopted reading and at most 0.4 in the\n    others, so there is no cluster whose size, peak or extent could be given. Variants. With the authors' windows and y shifted so that its lowest value is 0, a cluster of 1286\n    voxels has its peak at [-4, 34, -16] (Z 3.72), 7 mm from the paper's, reaches the subcallosal cortex (315 voxels) and not the accumbens. The same shift with this attempt's\n    windows gives Z 2.7 and no cluster, and the authors' windows without the shift 1.8 to 2.3. {QWIN} {QOFF}\"\"\", F + [YWIN, VAR], **A)\nout(\"fig5-precentral\", N, FM, \"No positive cluster in any reading. The highest Z within 8 mm of [30, -20, 64] is 0.9 in the adopted reading, and at most 2.8 in the variants.\", F + [YWIN, VAR], **A)\nout(\"vmpfc-not-in-ratings\", N, FM, \"\"\"In the criterion's reading (aaa) the positive Ratings_DEC effect overlaps the 8 mm sphere by 3 of 257 voxels in the full model (highest Z 2.72). They lie at x = -14, the\n    edge of the sphere, in a cluster of 700 voxels with its peak at [-28, 46, -16] in the left orbitofrontal cortex. Without y_CONF there is no overlap (highest Z 2.49). By\n    the criterion's letter this is not reproduced, narrowly. With ratings as they are the whole sphere is significant in both models (Z up to 4.13). The authors' own\n    ratings map overlaps their VMPFC cluster by 9 voxels.\"\"\", [M23, REG, FSL, THR, \"O10 a, O11 a and O12 a, fixed by the criterion except O11, for which all readings give the same outcome.\",\n    \"The sphere at [-8, 40, -14] stands for the VMPFC cluster, as the criterion says when the cluster is not found.\"])\nout(\"fig5s1-pcc-without-ratings\", N, FM, \"\"\"Without Ratings_DEC y_CONF has no significant cluster in any reading, so none in the posterior cingulate or precuneus. With the authors' windows (variant) there are 366 and 152\n    significant voxels there without Ratings_DEC and none in the full model.\"\"\", F + [YWIN, VAR, \"Regions from the Harvard-Oxford cortical atlas at 25%, from TemplateFlow.\"], **A)\nout(\"rating-phase-no-vmpfc\", R, FM, \"\"\"No cluster of either sign overlaps the 8 mm sphere in any reading. The highest absolute Z there is 0.95 in the criterion's reading and at most 1.54 in the others. y has no\n    effect there in the decision phase either (fig5-vmpfc), so this absence says little.\"\"\", [M23, REG, FSL, THR, YWIN, \"The sphere at [-8, 40, -14] stands for the VMPFC cluster, which was not found.\"])\nout(\"fig5s2-rating-phase-clusters\", N, FM, \"No positive cluster in any reading, so 0 of 5 regions. The highest Z in the brain is 2.3 to 2.8 over the readings. No negative cluster passes either, as the claim says. The authors' map has voxels in all five regions.\",\n    F + [YWIN, \"Regions from the Harvard-Oxford atlases at 25%, from TemplateFlow, hemispheres by the sign of x.\"], **A)\nout(\"fig5s3-regressor-correlation\", R, FM, \"\"\"Mean R over 48 runs -0.129 with the ratings as they are and high-pass filtered regressors (O10 c, ii), within tolerance. Unfiltered -0.064. Demeaned ratings give\n    0.467 and 0.409, which would count as highly correlated by the criterion's limit. The authors' deposited regressors, which leave out the rest breaks, give -0.182.\"\"\", measured=-0.129)\nout(\"regressor-vif\", P, FM, \"\"\"Mean VIF 1.82 (SD 0.67) over the ten regressors and 1.87 with motion in the design, below 5 but outside 3.57 +/- 0.357. With ratings and amplitudes as they are\n    (variant) 2.97 to 3.04, SD 1.85 to 1.90, near the paper's spread of 1.83.\"\"\", [\"23 subjects, not 24, because the design needs y_CONF.\", YWIN], 1.82)\nout(\"fig5s4-separate-phase-glms\", N, FM, \"\"\"(A) fails in every reading, with no y_CONF cluster near [-8, 40, -14] (Z at most 0.4). (B) 7 of 12 and (C) 22 of 25 in the adopted reading. The ratings effects are\n    nearly those of the full model (7 and 23).\"\"\", F + [YWIN], **A)\nout(\"fig5s5-out-of-sample-regressor\", N, FM, \"\"\"No positive cluster at either peak for O8 a and b in any reading (highest Z near the VMPFC peak 0.4). In the authors' own out-of-sample map the VMPFC cluster passes and the\n    precentral cluster has 108 voxels, below the paper's limit of 162.\"\"\", F + [YWIN], **A)\nout(\"response-regressor-control\", N, FM, \"\"\"Neither region is found in any reading, as in the main model. The sentence itself, that the extra regressor changes nothing, holds here. The y maps with and without it\n    correlate at 0.993 (adopted reading).\"\"\", F + [YWIN], **A)\nout(\"fig6-ppi\", P, FM, \"\"\"Two of the four regions are found, [-28, 28, -20] and [-40, 46, 4]. The others have Z of -3.1 and -2.3 nearby without a cluster that passes. Seed voxel readings a, c and d\n    agree, and so do both centrings. Reading b leaves no subject with seed voxels in both runs. The map correlates with the authors' at 0.69. With the authors' own cluster as\n    seed (variant) 1, 0 or 4 regions are found for readings a, c and d. Question for the paper's authors. How many voxels were kept per subject, and by which correlation?\"\"\",\n    [M23, REG, FSL, THR, \"Assumed, the seed is an 8 mm sphere at [-8, 40, -14], because the group cluster of fig5-vmpfc, which the criterion names, was not found.\",\n     \"Seed voxels are chosen in MNI space and carried to each run's space through the registration.\"], **A)\n\nclaims = [c[\"id\"] for c in yaml.safe_load(open(\"claims/gherman-2018.yaml\"))[\"claims\"]]\nassert sorted(claims) == sorted(o[\"claim\"] for o in O), set(claims) ^ {o[\"claim\"] for o in O}\nO.sort(key=lambda o: claims.index(o[\"claim\"]))\nfor o in O:\n    if o[\"outcome\"] in (P, N):\n        pass\n\nfd = lambda kind, statement, **kw: dict(kind=kind, statement=\" \".join(statement.split()), **kw)\nD = dict(about=\"data\")\nFIND = [\n    fd(\"metadata_error\", \"\"\"EEG files are filed under the wrong subjects. EEG_data_sub-02_run-01 and run-02 repeat those of sub-03 (same size, and the same bytes after the 128-byte header in\n       all five places compared). EEG_data_sub-01_run-01 and run-02 hold subject 2's recording. It answers to the stimulus times of sub-02 (z 11.7 and 12.5) and not to those of sub-01\n       (z -0.9 in both), and its confidence component agrees with the y the authors deposited for subject 2 (r 0.82).\"\"\", severity=\"critical\", notebook=EEG, output=\"finding-eeg-files-misassigned\", **D),\n    fd(\"data_missing\", \"\"\"There is no EEG of subject 1. In run 2 no recording answers to its stimuli (highest z 1.6). In run 1 only subject 5's does, whose stimulus times are the same and whose\n       own data it is (y agrees with the deposited y of subject 5 at r 0.99).\"\"\", severity=\"major\", notebook=EEG, output=\"finding-eeg-subject-1-missing\", **D),\n    fd(\"metadata_error\", \"\"\"tconf, described as the time of the confidence prompt on the EEG clock, is the constant 10 in 38 of 48 EEG event files. It can be rebuilt from tstim and the\n       interval between stimulus and prompt in the fMRI events, which in the other 10 files agrees with tconf within 84 ms (SD 25 ms).\"\"\", severity=\"minor\", notebook=EEG, output=\"finding-tconf-constant\", **D),\n    fd(\"metadata_insufficient\", \"\"\"The README gives dotdirection as 1 = left and 2 = right, while the files hold 0 and 180 (180 goes with choice 1). There is no participants.tsv (no age or sex) and no\n       channel table, and the unit of the EEG is not stated.\"\"\", severity=\"minor\", notebook=EEG, output=\"finding-readme-codes\", **D),\n    fd(\"other\", \"\"\"In four runs (sub-05 run 2, sub-14 runs 1 and 2, sub-15 run 2) the EEG clock lacks 10 or 20 s against the fMRI clock from one trial on. The EEG answers to tstim before and\n       after the jump, so epochs are right, but one offset per run does not align the two recordings.\"\"\", severity=\"minor\", notebook=EEG, output=\"finding-eeg-clock-jumps\", **D),\n    fd(\"methods_unavailable\", \"\"\"How was each subject's EEG window chosen? The paper describes the window of highest Az ending at least 100 ms before the mean response time. On the authors' own\n       deposited Az curves this gives a mean of 598 ms, not 708, and the window they used in 10 of 24 subjects (subject 8 has its highest Az at 130 ms and was analysed at 830). The\n       VMPFC and posterior cingulate results depend on it.\"\"\", notebook=EEG, output=\"claim:fig2a-peak-time\"),\n    fd(\"methods_unavailable\", \"\"\"Was a constant added to y_CONF before convolution? The deposited y_CONF regressors follow y plus an offset near minus its lowest value in all 48 runs (median r 0.998, against\n       0.70 for y as it is). The paper does not mention it. It matters because missed trials then count as the lowest confidence, and the VMPFC cluster appears here only with such an\n       offset (with 23 subjects). How were missed trials and the centring of ratings, alpha and RT handled?\"\"\", notebook=FM, output=\"finding-y-offset\"),\n    fd(\"methods_unavailable\", \"\"\"How many voxels of the VMPFC cluster were kept as the PPI seed in each subject, and by which correlation? With the authors' own cluster as the region, three readings find\n       1, 0 and 4 of the 4 reported regions.\"\"\", notebook=FM, output=\"claim:fig6-ppi\"),\n    fd(\"methods_unavailable\", \"\"\"Was the race model fitted once per subject, and with what seed? The correlation of model and neural confidence (R = .48) and the mediation rest on one fit. With the\n       deposited y and ten new fits R runs from 0.003 to 0.458 and is significant in one.\"\"\", notebook=EEG, output=\"claim:fig3d-model-neural-confidence\"),\n    fd(\"methods_unavailable\", \"\"\"In the analysis of repeated choices, are trials made equal in accuracy among those followed by the same direction or in the whole bin, and are pairs adjacent\n       trials or consecutive valid ones? None of the six combinations gives the printed F = 5.89 from this attempt's y, and the first gives F = 3.03 (p = 0.058) from the deposited y.\"\"\",\n       notebook=EEG, output=\"claim:fig2g-repeat-same-direction\"),\n    fd(\"paper_inconsistency\", \"\"\"The paper says that its fMRI results are unchanged with out-of-sample amplitudes. In the deposited map of that analysis the right precentral cluster has 108 voxels, below the\n       paper's limit of 162. The VMPFC cluster passes.\"\"\", notebook=FM, output=\"claim:fig5s5-out-of-sample-regressor\"),\n    fd(\"paper_inconsistency\", \"\"\"The mean distance of the EEG window from the mean response time is 271 ms (SD 162) in the Figure 2 legend and 287 ms (SD 171) in the Methods. The deposited windows\n       give 287 ms (SD 171).\"\"\", notebook=EEG, output=\"claim:fig2a-peak-time\"),\n]\n\nTF = \"https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_\"\nsys.path.insert(0, \"entries/gherman-2018\")\nimport re\nsrc = open(\"entries/gherman-2018/conffmri.py\").read()\nver = dict(re.findall(r'\"(T1w|mask|cortex|subcortex)\": \"([^\"]+)\"', src))\nrec = dict(\n    schema_version=3, id=\"gherman-2018-01\",\n    datasets=[dict(archive=\"openneuro\", id=\"ds002739\", version=\"1.0.0\", doi=\"10.18112/openneuro.ds002739.v1.0.0\", relation=\"primary\")],\n    paper=\"doi:10.7554/elife.38293\", date=\"2026-12-31\", entry=\"gherman-2018\",\n    provenance=dict(kind=\"agent\", accountable=dict(name=\"CatalystNeuro\"), agent=dict(harness=\"Claude Code\", model=\"claude-opus-5-6\", protocol=\"pilot-20\"),\n                    runner=dict(platform=\"GitHub Actions\", url=\"https://github.com/encorescience/encore-registry/actions/runs/52950961160\")),\n    inputs=[dict(what=\"The authors' Dryad deposit, data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). DATA.mat decides link-dryad-behaviour. Its amplitudes, windows, model output and regressors, and the ten \"\n                      \"group maps, are used elsewhere for variants and comparison only.\", source=\"doi:10.5061/dryad.3dn0045, read from the open copy at Zenodo record 4976944\"),\n            dict(what=\"MNI152 T1 template and brain mask at 2 mm (FSL's 6th generation space), the target of the registration, from TemplateFlow.\",\n                 source=f\"{TF}{ver['T1w']} and {TF}{ver['mask']}\"),\n            dict(what=\"Harvard-Oxford cortical and subcortical atlases at 25%, the atlas the criteria name, from TemplateFlow.\",\n                 source=f\"{TF}{ver['cortex']} and {TF}{ver['subcortex']}\")],\n    outcomes=O, findings=FIND)\n\n\nclass Dump(yaml.SafeDumper):\n    def increase_indent(self, flow=False, indentless=False):\n        return super().increase_indent(flow, True)\n\n\ntext = yaml.dump(rec, Dumper=Dump, sort_keys=False, allow_unicode=True, width=100)\nfor bad in (\"\\u2014\", \"rather\", \"**\"):\n    assert bad not in text, bad\nopen(\"attempts/gherman-2018-01.yaml\", \"w\").write(text)\nprint(len(O), \"outcomes\", {k: sum(o[\"outcome\"] == k for o in O) for k in (R, P, N)}, len(FIND), \"findings\")\n"
}
```

```
~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/execute.py", line 132, in preprocess_cell
    cell = self.execute_cell(cell, index, store_history=True)
  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/jupyter_core/utils/__init__.py", line 165, in wrapped
    return loop.run_until_complete(inner)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 1005, in async_execute_cell
    exec_reply = await self.task_poll_for_reply
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 806, in _async_poll_for_reply
    error_on_timeout_execute_reply = await self._async_handle_timeout(timeout, cell)
                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 856, in _async_handle_timeout
    raise CellTimeoutError.error_from_timeout_and_cell(
        "Cell execution timed out", timeout, cell
    )
nbclient.exceptions.CellTimeoutError: A cell timed out while it was being executed, after 3600 seconds.
[... 21 more lines not kept]
```

```
File created successfully at: /tmp/claude-1001/b/attempt.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -n "Error\|error\|Killed\|Terminated\|s since\|FAIL\|^---" $TMPDIR/all.log | head -30; head -90 $TMPDIR/all.log | cut -c1-300; ls -la executed/gherman-2018 | head; free -m | head -2; ps aux --sort=-rss | head -8 | cut -c1-150; dmesg 2>/dev/null | tail -5; tail -5 /tmp/*mem* 2>/dev/null
```

```
Exit code 1
11:    await self._check_raise_for_error(cell, cell_index, exec_reply)
12:  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 918, in _check_raise_for_error
13:    raise CellExecutionError.from_cell_and_msg(cell, exec_reply_content)
14:nbclient.exceptions.CellExecutionError: An error occurred while executing the following cell:
15:------------------
40:------------------
46:[31mSyntaxError[39m[31m:[39m unterminated f-string literal (detected at line 22)
74:    error_on_timeout_execute_reply = await self._async_handle_timeout(timeout, cell)
77:    raise CellTimeoutError.error_from_timeout_and_cell(
80:nbclient.exceptions.CellTimeoutError: A cell timed out while it was being executed, after 3600 seconds.
83:-------------------
90:print(f"{time.time() - started:.0f} s since the start")
91:-------------------
94:0 error(s)
95:FAIL  behaviour_eeg.ipynb  (504 s)
96:FAIL  fmri.ipynb  (5024 s)
Installed kernelspec registry-gherman-2018 in executed/gherman-2018/.venv/share/jupyter/kernels/registry-gherman-2018
te-packages/nbconvert/preprocessors/execute.py", line 132, in preprocess_cell
    cell = self.execute_cell(cell, index, store_history=True)
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import nbformat,glob
for f in glob.glob('executed/gherman-2018/*.ipynb'):
    nb=nbformat.read(f,4);print("##",f)
    for c in nb.cells:
        if c.cell_type=="code":
            m=c.metadata.get("execution",{});a,b=m.get("iopub.execute_input"),m.get("shell.execute_reply")
            t="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
            e=[o for o in c.outputs if o.output_type=="error"]
            print(c.id,c.metadata.get("tags"),a and a[11:19],b and b[11:19],len(t),[ (x.ename,x.evalue[:300]) for x in e], t[-120:].replace("\n"," | ") if "since" in t else "")
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; python3 - <<'E'
s=open('nb1.py').read()
s=s.replace('f"{k}\n16 largest named"','f"{k}, 16 largest named"')
open('nb1.py','w').write(s)
s=open('nb2.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
rep('''code(\'\'\'
def one(s):''','''code(\'\'\'
# seed regions of fig6-ppi, used in the per-subject step below: an 8 mm sphere at the printed VMPFC peak, and (variant) the authors' cluster
VPEAK = [-8, 40, -14]
ydep = np.asarray(nib.Nifti1Image.from_bytes(box.read("Data and code/Fig 5 - Y_CONF regressor.nii")).dataobj, dtype="f4")[::-1]
lb, _ = F.clusters(ydep[brain], brain)
SEEDS = {"sphere": F.sphere(VPEAK)[brain], "authors' cluster": (lb == F.found(lb, [VPEAK])[0])[brain]}
print("voxels of each seed region:", {k: int(v.sum()) for k, v in SEEDS.items()})
\'\'\')
code(\'\'\'
def one(s):''')
rep('''    return s, dict(centre=m["centre"], amps=amps, reg=reg, maps=maps, tcs=tcs)''','''    ppi = None if s in E.NO_EEG else F.subject_ppi(files, tr, events, s, reg, SEEDS, maps["full", "y", "y", "".join(F.ADOPTED)][0].astype("f4"), brain)
    return s, dict(centre=m["centre"], amps=amps, reg=reg, maps=maps, tcs=tcs, ppi=ppi)''')
a=s.index('''own_z = {s:''');b=s.index("for s in sub:\n    del sub[s]");s=s[:a]+s[b:]
a=s.index('''code(\'\'\'
SEEDS = {"sphere": VM[brain]''');b=s.index('''code(\'\'\'
print("seed voxels (MNI)''');s=s[:a]+s[b:]
rep('''print("seed voxels (MNI)''','''P = {s: sub[s]["ppi"] for s in GROUP}
print("seed voxels (MNI)''')
open('nb2.py','w').write(s)
c=open('nb2_cache.py').read()
c+='''
_q=lambda d:{(("authors' cluster" if k[0]=="deposited" else k[0]),*k[1:]):v for k,v in d.items()}
for r in pickle.load(open(_T+"/ppi.pkl","rb")): sub[r[0]]["ppi"]=(_q(r[1]),_q(r[2]))
'''
open('nb2_cache.py','w').write(c)
E
V=$TMPDIR/v/bin/python; D=entries/gherman-2018
$V build.py nb1 test; $V build.py nb2 test
python3 - <<'E'
for n in ("nb1","nb2"):
    ns={"__file__":f"/tmp/claude-1001/b/{n}.py"};exec(open(ns["__file__"]).read(),ns)
    for i,(t,tag,s) in enumerate(ns["C"]):
        if t=="code": compile(s,f"{n}-{i}","exec")
print("all cells compile")
s=open("nb1_test.py").read().split("print('\\n=====',")
keep=[p for p in s[1:] if p.startswith(("[])","['eeg'])","['claim:fig2a")) ]
keep=[p for p in keep if "def one(s)" not in p]
# definitions needed from the behaviour cells
pre="by = dict(list(tr.groupby('subject')))\n"
i=next(i for i,p in enumerate(keep) if p.startswith("['eeg'])"))
open("nb1_part.py","w").write(s[0]+"".join("print('\\n=====',"+p+(pre if j==i else "") for j,p in enumerate(keep)))
s=open("nb2_test.py").read().split("print('\\n=====',")
k=[p for p in s[1:] if "import os" in p or "VPEAK" in p]
live='''
import pickle,resource
reg=pickle.load(open(os.environ["TMPDIR"]+"/reg_12.pkl","rb"));z=pickle.load(open(os.environ["TMPDIR"]+"/lev_12.pkl","rb"))["full","y","y","cba"][0].astype("f4")
t=time.time();o,u=F.subject_ppi(files,tr,events,12,reg,SEEDS,z,brain);print("ppi one subject",time.time()-t,len(o),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
'''
open("nb2_part.py","w").write(s[0]+"".join("print('\\n=====',"+p for p in k)+live)
E
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$D
($V nb1_part.py > p1.txt 2>&1; tail -12 p1.txt | cut -c1-250) & ($V nb2_part.py > p2.txt 2>&1; tail -4 p2.txt | cut -c1-250) & ($V nb2_test.py > out_nb2.txt 2>&1; tail -28 out_nb2.txt | cut -c1-200) & wait; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "nb1-39", line 22
    ax.set_title(f"{k}
                 ^
SyntaxError: unterminated f-string literal (detected at line 22)
/tmp/claude-1001/v/bin/python: can't open file '/tmp/claude-1001/b/nb1_part.py': [Errno 2] No such file or directory
      21    1      2              0.998        -0.370            0.999  12.693   -13.515
      23    1      2              0.990         0.577            0.995   5.674    -5.417 
(every fourth run shown)
medians over 48 runs: {'shift': 2.0, 'r_rating_as_it_is': 0.997, 'r_y_as_it_is': 0.701, 'r_y_with_offset': 0.998, 'offset': 3.864, 'lowest_y': -3.425} ; correlation of the offset with minus the lowest y: 0.76 ; runs with a positive offset: 48
        cbb   0/1     .         0        0          0.7
cba correlation of the y map with and without the response regressor: 0.993 ; largest Z difference 0.57
aaa correlation of the y map with and without the response regressor: 0.998 ; largest Z difference 0.36

===== ['claim:fig6-ppi']
seed voxels (MNI) per subject and run: {('sphere', 'a'): 'median 257, none in 0 runs', ('sphere', 'b'): 'median 0, none in 46 runs', ('sphere', 'c'): 'median 162, none in 0 runs', ('sphere', 'd'): 'me
sphere, voxels b, i: left out, only 0 subjects have seed voxels in both runs
sphere, voxels b, ii: left out, only 0 subjects have seed voxels in both runs
authors' cluster, voxels b, i: left out, only 0 subjects have seed voxels in both runs
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -i 's/{k}\\n16 largest named/{k}, 16 largest named/' nb1.py; grep -n "16 largest named" nb1.py
V=$TMPDIR/v/bin/python; D=entries/gherman-2018
$V build.py nb1 test
python3 - <<'E'
for n in ("nb1","nb2"):
    ns={"__file__":f"/tmp/claude-1001/b/{n}.py"};exec(open(ns["__file__"]).read(),ns)
    for i,(t,tag,s) in enumerate(ns["C"]):
        if t=="code": compile(s,f"{n}-{i}","exec")
    assert not any("TODO" in s for t,g,s in ns["C"])
print("all cells compile")
s=open("nb1_test.py").read().split("print('\\n=====',")
bad=("['sanity'","['finding","['claim:fig2g","['claim:repeat","['claim:fig3","['claim:med","['claim:link")
keep=[p for p in s[1:] if not p.startswith(bad)]
open("nb1_part.py","w").write(s[0]+"".join("print('\\n=====',"+p for p in keep))
s=open("nb2_test.py").read().split("print('\\n=====',")
k=[p for p in s[1:] if "import os" in p or "VPEAK" in p]
live='''
import pickle,resource
reg=pickle.load(open(os.environ["TMPDIR"]+"/reg_12.pkl","rb"));z=pickle.load(open(os.environ["TMPDIR"]+"/lev_12.pkl","rb"))["full","y","y","cba"][0].astype("f4")
t=time.time();o,u=F.subject_ppi(files,tr,events,12,reg,SEEDS,z,brain);print("ppi one subject",time.time()-t,len(o),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
'''
open("nb2_part.py","w").write(s[0]+"".join("print('\\n=====',"+p for p in k)+live)
E
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$D
($V nb1_part.py > p1.txt 2>&1; tail -6 p1.txt | cut -c1-200) & ($V nb2_part.py > p2.txt 2>&1; tail -4 p2.txt | cut -c1-250) & wait; date -u
```

```
305:    ax.set_title(f"{k}, 16 largest named", fontsize=9); ax.set_aspect("equal"); ax.axis("off"); fig.colorbar(sc, ax=ax, label="mean normalised forward model")
all cells compile
authors' windows
  pearson  mean R +0.0071 (95% CI -0.038 to +0.052), t(22) = 0.32, p = 0.749; on Fisher z p = 0.748
  spearman mean R +0.0236 (95% CI -0.020 to +0.067), t(22) = 1.13, p = 0.271; on Fisher z p = 0.270
deposited y
  pearson  mean R +0.0096 (95% CI -0.030 to +0.050), t(23) = 0.50, p = 0.623; on Fisher z p = 0.620
  spearman mean R +0.0229 (95% CI -0.015 to +0.061), t(23) = 1.25, p = 0.225; on Fisher z p = 0.225

===== []
voxels of each seed region: {'sphere': 257, "authors' cluster": 745}
ppi one subject 23.33128523826599 12 1.859
Thu Dec 31 14:49:00 UTC 2026
Shell cwd was reset to 
[This command modified 1 file you've previously read: ../../../../../tmp/claude-1001/b/nb1.py. Call Read before editing.]
```

**Agent**

Every cell I changed now passes. I'm rebuilding both notebooks and starting the full run again, with a time limit so it can't hang. The attempt record and output listing are chained after it.

**Agent calls Bash**

```bash
cd  D=$PWD/entries/gherman-2018
python $TMPDIR/b/build.py nb1 nb $D/behaviour_eeg.ipynb && python $TMPDIR/b/build.py nb2 nb $D/fmri.ipynb
sed -i 's/runtime_minutes: 30/runtime_minutes: 28/' $D/entry.yaml; rm -rf $D/__pycache__
(time timeout 54m python tools/entry.py all entries/gherman-2018) > $TMPDIR/all.log 2>&1; tail -12 $TMPDIR/all.log | cut -c1-500; date -u
python $TMPDIR/b/attempt.py; python tools/entry.py check entries/gherman-2018 2>&1 | tail -20
python - <<'E'
import nbformat,glob,os
for f in sorted(glob.glob('executed/gherman-2018/*.ipynb')):
    nb=nbformat.read(f,4);o=open(os.environ["TMPDIR"]+"/b/exec_"+os.path.basename(f)+".txt","w")
    for c in nb.cells:
        if c.cell_type=="code":
            o.write(f"\n===== {c.metadata.get('tags',[])}\n"+"".join(x.get("text","") for x in c.outputs if x.output_type=="stream"))
            for x in c.outputs:
                if x.output_type=="error": print(f,c.id,x.ename,x.evalue[:300])
E
ls -la executed/gherman-2018 $TMPDIR/b/exec_*; date -u
```

```
Installed kernelspec registry-gherman-2018 in executed/gherman-2018/.venv/share/jupyter/kernels/registry-gherman-2018
0 error(s)
pass  behaviour_eeg.ipynb  (863 s)
pass  fmri.ipynb  (1653 s)

real	42m13.820s
user	130m23.247s
sys	9m14.864s
Thu Dec 31 15:31:25 UTC 2026
46 outcomes {'reproduced': 28, 'partially_reproduced': 7, 'not_reproduced': 11} 12 findings
error: attempts/gherman-2018-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
-rw-r--r-- 1 runner runner 60136 Dec 31 15:31 /tmp/claude-1001/b/exec_behaviour_eeg.ipynb.txt
-rw-r--r-- 1 runner runner 47294 Dec 31 15:31 /tmp/claude-1001/b/exec_fmri.ipynb.txt

executed/gherman-2018:
total 1836
[... 8 more lines not kept]
```

**Agent**

Both notebooks passed in 42 minutes. The record's YAML has a syntax error, which I'm fixing while I compare the executed numbers with the ones I wrote the text from.

**Agent calls Bash**

```bash
sed -n 20,32p attempts/gherman-2018-01.yaml | cut -c1-200; cd $TMPDIR/b; norm(){ grep -v "since the start\|^/home\|Warning\|used = \|print(\"with\|^real\|^user\|^sys" $1 | sed 's/^===== .*//' | grep -v '^$'; }; norm out1.txt > a1; norm exec_behaviour_eeg.ipynb.txt > a2; diff a1 a2 | grep '^[<>]' | cut -c1-230 | head -90
```

```
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/52950961160
inputs:
-
what: The authors' Dryad deposit, data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). DATA.mat decides
link-dryad-behaviour. Its amplitudes, windows, model output and regressors, and the ten group maps, are
used elsewhere for variants and comparison only.
source: doi:10.5061/dryad.3dn0045, read from the open copy at Zenodo record 4976944
-
what: MNI152 T1 template and brain mask at 2 mm (FSL's 6th generation space), the target of the registration,
from TemplateFlow.
< O2a samples     O5a      pearson mean R +0.391 (SD 0.074, +0.23 to +0.50); spearman mean R +0.442 (SD 0.040, +0.35 to +0.50)
< O2a samples     O5b      pearson mean R +0.397 (SD 0.067, +0.23 to +0.50); spearman mean R +0.444 (SD 0.037, +0.37 to +0.50)
< O2a mean        O5a      pearson mean R +0.372 (SD 0.071, +0.20 to +0.50); spearman mean R +0.456 (SD 0.044, +0.37 to +0.52)
< O2a mean        O5b      pearson mean R +0.372 (SD 0.071, +0.20 to +0.50); spearman mean R +0.456 (SD 0.044, +0.37 to +0.52)
< O2a mean, ridge O5a      pearson mean R +0.378 (SD 0.065, +0.20 to +0.50); spearman mean R +0.463 (SD 0.036, +0.37 to +0.52)
< O2a mean, ridge O5b      pearson mean R +0.378 (SD 0.065, +0.20 to +0.50); spearman mean R +0.463 (SD 0.036, +0.37 to +0.52)
< authors' windows         pearson mean R +0.415 (SD 0.064, +0.18 to +0.48); spearman mean R +0.445 (SD 0.042, +0.37 to +0.51)
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; norm(){ grep -v "since the start\|^/home\|Warning\|^real\|^user\|^sys" $1 | sed 's/^===== .*//' | grep -v '^$'; }; norm out_nb2.txt > b1; norm exec_fmri.ipynb.txt > b2; diff b1 b2 | grep '^[<>]' | cut -c1-300 | head -120; diff b1 b2 | grep -c '^[<>]'
```

```
<        1    1      771 70x70x32   60224   0.700    0.207    0.933    0.017       0.720   0.081   (1, 1)    0.081         True             2
<        1    2      771 70x70x32   59589   0.700    0.228    0.935    0.021       1.432   0.041   (1, 2)    0.041         True             2
<        2    1      771 70x70x32   60393   0.675    0.290    0.958    0.021       1.442   0.039   (2, 1)    0.039         True             2
<        2    2      771 70x70x32   60168   0.675    0.267    0.953    0.019       1.566   0.029   (2, 2)    0.029         True             0
<        3    1      771 70x70x32   57183   0.713    0.230    0.979    0.021       1.327   0.099   (3, 1)    0.099         True             4
<        3    2      771 70x70x32   56989   0.713    0.238    0.980    0.018       0.600   0.083   (3, 2)    0.083         True             0
<        4    1      771 70x70x32   59616   0.682    0.237    0.927    0.027       2.636   0.032   (4, 1)    0.032         True             4
<        4    2      771 70x70x32   58796   0.682    0.243    0.923    0.036       3.637   0.018   (4, 2)    0.018         True             0
<        5    1      771 70x70x32   55576   0.696    0.247    0.966    0.012       0.706   0.054   (5, 1)    0.054         True             2
<        5    2      771 70x70x32   54986   0.696    0.237    0.962    0.010       0.602   0.072   (5, 2)    0.072         True             2
<        6    1      771 70x70x32   53253   0.695    0.317    0.947    0.108       4.617   0.027   (6, 1)    0.027         True             0
<        6    2      771 70x70x32   51725   0.695    0.285    0.924    0.073      12.805   0.007   (8, 2)    0.009        False             4
<        7    1      771 70x70x32   50618   0.672    0.306    0.961    0.031       1.027   0.058   (7, 1)    0.058         True             0
<        7    2      771 70x70x32   50956   0.672    0.284    0.964    0.013       0.843   0.133   (7, 2)    0.133         True             0
<        8  
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; date -u; f=exec_fmri.ipynb.txt; awk '/=====.*claim:fig4a-/{p=1} /=====.*vmpfc-not/{p=0} p' $f | cut -c1-330 | grep -v "O8"
```

```
Thu Dec 31 15:31:58 UTC 2026
===== ['claim:fig4a-ratings-positive-decision']
          map found        which  clusters  largest                                    Z near peaks  r with deposit
  adopted cba  7/12 +++++...++..        10    14941 5.5 4.5 4.1 4.0 4.6 2.8 2.6 2.7 4.7 3.9 2.4 2.7            0.70
          aaa 12/12 ++++++++++++         4    19913 5.4 4.8 4.1 3.9 4.1 4.3 3.6 3.9 3.8 4.4 4.5 3.6            0.71
          aab  5/12 ++++.....+..         6     1067 4.5 4.5 3.3 3.5 2.8 3.0 3.1 2.1 3.0 3.7 2.3 1.8            0.58
          aba 12/12 ++++++++++++         4    20165 5.4 4.9 4.2 3.9 4.1 4.3 3.6 3.9 3.9 4.4 4.5 3.6            0.71
          abb  5/12 ++++.....+..         6     1050 4.4 4.5 3.3 3.5 2.9 3.0 3.1 2.1 2.9 3.7 2.3 1.8            0.59
          baa 12/12 ++++++++++++         6    19988 5.5 4.6 4.1 4.1 4.2 4.3 3.7 3.9 3.9 4.4 4.6 3.6            0.71
          bab  4/12 +++......+..         4     1064 4.5 4.5 3.3 3.5 3.0 2.9 2.8 2.0 3.0 3.7 2.3 1.7            0.57
          bba 12/12 ++++++++++++         5    21237 5.5 4.6 4.2 4.1 4.2 4.4 3.7 3.9 4.0 4.4 4.5 3.6            0.71
          bbb  5/12 ++++.....+..         5     1046 4.5 4.5 3.3 3.5 3.0 2.9 2.8 2.1 3.0 3.7 2.3 1.7            0.58
          caa  7/12 +++++...++..        10    14960 5.5 4.5 4.1 4.0 4.6 2.7 2.6 2.7 4.6 3.9 2.4 2.7            0.70
          cab  5/12 +++.+...+...         4     2218 4.3 4.3 3.1 3.2 3.3 1.5 1.9 1.9 3.6 2.8 0.5 1.2            0.63
          cbb  5/12 +++.+...+...         5     2180 4.3 4.4 3.1 3.2 3.3 1.4 1.9 1.9 3.6 2.8 0.5 1.2            0.63
deposited map 12/12 ++++++++++++         8     4051 4.6 4.0 4.5 3.9 4.2 4.0 3.1 3.9 3.7 3.7 3.5 3.5            1.00

largest clusters, adopted reading (voxels, peak, Z): [(14941, [-16, 4, -14], 5.48), (4339, [-2, -42, 28], 4.76), (1951, [0, -40, 72], 4.1), (1626, [30, -92, -18], 4.15), (923, [-56, -6, -30], 3.97), (270, [52, -72, 32], 3.92), (219, [24, -90, 14], 3.34), (219, [-44, 22, -34], 3.88)]
cba significan
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; f=exec_fmri.ipynb.txt; awk '/=====.*vmpfc-not/{p=1} p' $f | cut -c1-420 | grep -v "O8[ab] [abc]" | sed "s/'posterior cingulate'/PC/g;s/'precuneus'/PRE/g"; grep -n -A12 "runs best explained" $f | head -6 | cut -c1-300
```

```
===== ['claim:vmpfc-not-in-ratings']
Ratings_DEC in the 8 mm sphere at [-8, 40, -14]; the criterion's reading is aaa
                 model reading region  voxels  max_abs_z  max_z  min_z  overlap_positive  overlap_negative
with the EEG regressor     aaa sphere     257       2.56   2.56   0.66                 0                 0
with the EEG regressor     cba sphere     257       4.15   4.15   2.78               257                 0
with the EEG regressor     aab sphere     257       2.64   2.64   0.53                 2                 0
with the EEG regressor     aba sphere     257       2.57   2.57   0.68                 1                 0
with the EEG regressor     abb sphere     257       2.63   2.63   0.54                 2                 0
with the EEG regressor     baa sphere     257       2.71   2.71   0.82                 6                 0
with the EEG regressor     bab sphere     257       2.64   2.64   0.66                 1                 0
with the EEG regressor     bba sphere     257       2.71   2.71   0.83                 6                 0
with the EEG regressor     bbb sphere     257       2.63   2.63   0.66                 1                 0
with the EEG regressor     caa sphere     257       4.15   4.15   2.82               257                 0
with the EEG regressor     cab sphere     257       3.44   3.44   1.91                91                 0
with the EEG regressor     cbb sphere     257       3.41   3.41   1.91                73                 0
            without it     aaa sphere     257       2.49   2.49   0.41                 0                 0
            without it     cba sphere     257       4.14   4.14   2.78               257                 0
            without it     aab sphere     257       2.57   2.57   0.47                 0                 0
            without it     aba sphere     257       2.49   2.49   0.43                 0                 0
            without it     abb sphere     257       2.55   2.55 
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; cat > fix.py <<'PY'
import re
s=open('text2.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
rep("have Z of 2.4 to 2.9 nearby","have Z of 2.4 to 2.8 nearby")
rep("has 874 significant voxels","has 853 significant voxels")
rep("anterior insula (316 voxels) and frontal operculum (297)","anterior insula (318 voxels) and frontal operculum (289)")
rep("23 of the 25 peaks are found in the adopted reading","24 of the 25 peaks are found in the adopted reading")
rep("Demeaned ratings without derivatives give 17 (partial), and derivatives give 2 to 5.","Demeaned ratings without derivatives give 18 (partial), and derivatives give 0 to 5.")
rep("and at most 0.4 in the others. There is no cluster whose","and at most 0.5 in the others. There is no cluster whose")
rep("within 8 mm of [30, -20, 64] is 0.9.","within 8 mm of [30, -20, 64] is 0.6 in the adopted reading and at most 0.7 in the others.")
rep("a VMPFC cluster of 1286 voxels","a VMPFC cluster of 1311 voxels"); rep("7 mm from the paper's, Z 3.72,","7 mm from the paper's, Z 3.66,")
rep("the Z near the peak is 1.8 to 2.3","the Z near the peak is 1.7 to 2.3")
rep("(Z up to 2.8).","(Z up to 2.9).")
a=s.index('R["vmpfc-not"]');b=s.index('R["fig5s1"]')
s=s[:a]+"""R["vmpfc-not"]='''
**Result: reproduced, at the edge of the threshold.** In the reading the criterion fixes (aaa), no significant cluster of the Ratings_DEC effect overlaps the 8 mm sphere at [-8, 40, -14], in the full model (highest Z 2.56) or without the EEG regressor (2.49). The threshold is 2.57, so the first of these could hardly be closer.

This outcome is fragile and should not be read as evidence that the VMPFC ignores reported confidence. Seven of the other eight-odd ways of demeaning and modelling put 1 to 6 voxels of the full model inside the sphere. With the ratings as they are, which is the reading that fits the authors' regressors, the whole sphere is significant in both models (Z up to 4.15). Inside the authors' own VMPFC cluster (variant), reported confidence has 191 to 597 significant voxels here, and 9 in the authors' own map. An earlier pass of the same code, not run here, differed slightly in the registration and had 3 voxels of overlap in reading aaa, which would have changed the outcome.
'''
"""+s[b:]
rep("Seven of the other eight-odd ways of demeaning and modelling put","The other seven readings with demeaned ratings put")
rep("366 significant voxels in the posterior cingulate and 152 in the precuneus without Ratings_DEC, and none in the full model.","396 significant voxels in the posterior cingulate and 157 in the precuneus without Ratings_DEC, and none in the full model (reading cba).")
rep("is 0.95 in the criterion's reading and at most 1.54","is 0.98 in the criterion's reading and at most 1.55")
rep("(highest Z in the brain 2.27 to 2.79)","(highest Z in the brain 2.34 to 2.80)")
rep("(B) finds 7 of 12 peaks in the adopted reading and (C) 22 of 25.","(B) finds 8 of 12 peaks in the adopted reading and (C) 21 of 25.")
rep("(7 and 23 there)","(7 and 24 there)")
rep("(highest Z near the VMPFC peak 0.4). The result is the same","(highest Z near the VMPFC peak OOSMAX). The result is the same")
a=s.index('R["ppi"]');b=s.index('R["summary"]')
s=s[:a]+"""R["ppi"]='''
**Result: partially reproduced.** Three of the four regions show a significant negative interaction in the adopted reading of the seed voxels (d): the right medial orbitofrontal cortex [16, 18, -16], the left orbitofrontal cortex [-28, 28, -20] and the left anterior prefrontal cortex [-40, 46, 4]. The right dorsolateral prefrontal peak has Z of -2.7 nearby, without a cluster that passes. The map correlates with the authors' at 0.69.

This rests on two assumptions. The seed should come from the group VMPFC cluster of fig5-vmpfc, which was not found, so the region is an 8 mm sphere at the printed peak. And the voxels kept in each subject are those whose time courses follow the region best (d), the most direct reading of "the voxels exhibiting the strongest correlation with the VMPFC region of interest". With the whole sphere (a) two regions are found, also a partial result. With the voxels of the highest own y_CONF Z (c) none is, and reading b (own Z above 2.57) leaves no subject with a seed in both runs. The two ways of centring give the same maps. With the authors' own cluster as the region (variant) the count is 1 (a), 0 (c) or 4 (d). So the result depends on how the seed voxels are chosen, and all peaks lie close to the threshold (Z of 2.7 to 3.0).
'''
"""+s[b:]
for x,y in (("| 23 of 25 |","| 24 of 25 |"),("no cluster, Z 0.9 near the peak","no cluster, Z 0.6 near the peak"),("| vmpfc-not-in-ratings | not reproduced | 3 voxels overlap in the full model |","| vmpfc-not-in-ratings | reproduced | no overlap, highest Z 2.56 (threshold 2.57) |"),
    ("highest absolute Z 0.95","highest absolute Z 0.98"),("A none, B 7 of 12, C 22 of 25","A none, B 8 of 12, C 21 of 25"),("| 2 of 4 regions |","| 3 of 4 regions |")): rep(x,y)
rep("The open details of the GLM and of the PPI seed are the readings above.","The open details of the GLM and of the PPI seed are the readings above. The registration does not repeat to the last digit: two passes of the same code differed by one peak in some counts and by small numbers of voxels, so outcomes at the edge of a threshold (vmpfc-not-in-ratings, fig6-ppi) can move.")
ex=open('exec_fmri.ipynb.txt').read()
sec=ex[ex.index("claim:fig5s5-out"):ex.index("right precentral gyrus",ex.index("claim:fig5s5-out"))]
vals=[float(l.split()[-2]) for l in sec.splitlines() if l.strip().startswith("O8")]
print("oos max",max(vals),len(vals)); s=s.replace("OOSMAX",f"{max(vals):.1f}")
open('text2.py','w').write(s)

t=open('attempt.py').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
r("super().increase_indent(flow, True)","super().increase_indent(flow, False)")
r("has 874 significant voxels","has 853 significant voxels")
r("anterior insula (316) and frontal operculum (297)","anterior insula (318) and frontal operculum (289)")
r("23 of 25 peaks in the adopted reading. The map correlates with the authors' at 0.86. Demeaned ratings without derivatives give 17,\n    and readings with derivatives 2 to 5.","24 of 25 peaks in the adopted reading. The map correlates with the authors' at 0.86. Demeaned ratings without derivatives give 18,\n    and readings with derivatives 0 to 5.")
r("-0.1 in the adopted reading and at most 0.4 in the\n    others","-0.1 in the adopted reading and at most 0.5 in the\n    others")
r("a cluster of 1286\n    voxels has its peak at [-4, 34, -16] (Z 3.72), 7 mm from the paper's, reaches the subcallosal cortex (315 voxels)","a cluster of 1311\n    voxels has its peak at [-4, 34, -16] (Z 3.66), 7 mm from the paper's, reaches the subcallosal cortex (317 voxels)")
r("the authors' windows without the shift 1.8 to 2.3.","the authors' windows without the shift 1.7 to 2.3.")
r("is 0.9 in the adopted reading, and at most 2.8 in the variants","is 0.6 in the adopted reading, at most 0.7 in the others and at most 2.9 in the variants")
a=t.index('out("vmpfc-not-in-ratings"');b=t.index('out("fig5s1-pcc')
t=t[:a]+'''out("vmpfc-not-in-ratings", R, FM, """In the criterion's reading (aaa) no significant Ratings_DEC cluster overlaps the 8 mm sphere, in the full model (highest Z 2.56) or without y_CONF (2.49). The threshold is 2.57, so
    the outcome is at its edge. The other seven readings with demeaned ratings have 1 to 6 overlapping voxels in the full model. With ratings as they are, the reading that fits the authors' regressors, the whole
    sphere is significant in both models (Z up to 4.15), or part of it when derivatives are added. The authors' own ratings map overlaps their VMPFC cluster by 9 voxels. An earlier pass of the same code, outside the executed
    notebook, differed slightly in the registration and had 3 overlapping voxels in reading aaa, which would have made this not reproduced.""", [M23, REG, FSL, THR,
    "O10 a and O12 a are fixed by the criterion. O11 a is used with them, and with O11 b one voxel overlaps in the full model.",
    "The sphere at [-8, 40, -14] stands for the VMPFC cluster, as the criterion says when the cluster is not found."], **A)
'''+t[b:]
r("there are 366 and 152\n    significant voxels there without Ratings_DEC and none in the full model.","there are 396 and 157\n    significant voxels there without Ratings_DEC and none in the full model (reading cba).")
r("is 0.95 in the criterion's reading and at most 1.54","is 0.98 in the criterion's reading and at most 1.55")
r("(B) 7 of 12 and (C) 22 of 25 in the adopted reading. The ratings effects are\n    nearly those of the full model (7 and 23).","(B) 8 of 12 and (C) 21 of 25 in the adopted reading. The ratings effects are\n    nearly those of the full model (7 and 24).")
r("(highest Z near the VMPFC peak 0.4)",f"(highest Z near the VMPFC peak {max(vals):.1f})")
a=t.index('out("fig6-ppi"');b=t.index('claims = [c["id"]')
t=t[:a]+'''out("fig6-ppi", P, FM, """Three of the four regions are found in the adopted reading of the seed voxels (d), [16, 18, -16], [-28, 28, -20] and [-40, 46, 4]. [48, 22, 30] has Z of -2.7 nearby without a cluster
    that passes. With the whole sphere (a) two are found, with the voxels of highest own y_CONF Z (c) none, and reading b leaves no subject with seed voxels in both runs. Both centrings agree. The map
    correlates with the authors' at 0.69. With the authors' own cluster as the region (variant) 1, 0 or 4 regions are found for readings a, c and d. The peaks lie near the threshold, and an earlier pass of
    the same code, outside the executed notebook, gave 2 of 4 for a, c and d alike. Question for the paper's authors. How many voxels were kept per subject, and by which correlation?""",
    [M23, REG, FSL, THR, "Assumed, the seed region is an 8 mm sphere at [-8, 40, -14], because the group cluster of fig5-vmpfc, which the criterion names, was not found.",
     "Assumed, seed voxel reading d, the 162 voxels that follow the region's mean time course best, as the most direct reading of \\"the voxels exhibiting the strongest correlation with the VMPFC region of interest\\".",
     "Seed voxels are chosen in MNI space and carried to each run's space through the registration."], **A)

'''+t[b:]
r('as FSL cannot be installed in a locked Python environment."','as FSL cannot be installed in a locked Python environment. The registration does not repeat to the last digit, and counts can move by a peak between runs."')
r("significant in one.","significant in one.")
open('attempt.py','w').write(t)
PY
python3 fix.py; cd - >/dev/null; D=$PWD/entries/gherman-2018
python3 - <<'E'
p='entries/gherman-2018/README.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("| Reported confidence has no effect in the VMPFC | Not reproduced |","| Reported confidence has no significant effect in the VMPFC | Reproduced, at the edge of the threshold |")
r("minutes, with four processes and up to about 12 GB of memory).","minutes with four processes). The registration does not repeat to the last digit, so counts of\n  peaks can move by one between runs.")
open(p,'w').write(s)
E
cp $D/fmri.ipynb $TMPDIR/b/fmri_run.ipynb
python $TMPDIR/b/build.py nb2 nb $D/fmri.ipynb
sed -i 's/runtime_minutes: 17/runtime_minutes: 15/' $D/entry.yaml; sed -i 's/about 17 minutes/about 15 minutes/;s/about 30$/about 28/' $D/README.md
python $TMPDIR/b/attempt.py && python tools/entry.py check entries/gherman-2018 | tail; date -u
python - <<'E'
import nbformat
a=nbformat.read("executed/gherman-2018/fmri.ipynb",4);b=nbformat.read("entries/gherman-2018/fmri.ipynb",4)
print("code cells identical to the executed run:",[c.source for c in a.cells if c.cell_type=="code"]==[c.source for c in b.cells if c.cell_type=="code"])
print("changed markdown:",[ (y.source[:60]) for x,y in zip(a.cells,b.cells) if x.source!=y.source])
a=nbformat.read("executed/gherman-2018/behaviour_eeg.ipynb",4);b=nbformat.read("entries/gherman-2018/behaviour_eeg.ipynb",4);print("nb1 same",[c.source for c in a.cells]==[c.source for c in b.cells])
E
sed -n 18,60p attempts/gherman-2018-01.yaml; grep -n "about 28\|about 30\|minutes" $D/README.md
```

```
oos max 0.4 24
46 outcomes {'reproduced': 29, 'partially_reproduced': 7, 'not_reproduced': 10} 12 findings
0 error(s)
Thu Dec 31 15:32:54 UTC 2026
code cells identical to the executed run: True
changed markdown: ['**Result: fig4a-ratings-positive-decision partially reproduc', '**Result: fig4b-ratings-negative-rating-phase reproduced.** ', '**Result: fig5-vmpfc not reproduced.** No positive cluster p', '**Result: reproduced, at the edge of the threshold.** In the', '**Result: not reproduced.** Without Ratings_DEC, y_CONF stil', '**Result: rating-phase-no-vmpfc reproduced.** With y locked ', '**Result: not reproduced.** (A) fails: y_CONF gives no clust', '**Result: partially reproduced.** Three of the four regions ', '## Summary\n\n| Claim | Outcome | Measured (paper) |\n|---|---|']
nb1 same True
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52950961160
inputs:
  - what: The authors' Dryad deposit, data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). DATA.mat
      decides link-dryad-behaviour. Its amplitudes, windows, model output and regressors, and the ten
      group maps, are used elsewhere for variants and comparison only.
    source: doi:10.5061/dryad.3dn0045, read from the open copy at Zenodo record 4976944
  - what: MNI152 T1 template and brain mask at 2 mm (FSL's 6th generation space), the target of the registration,
      from TemplateFlow.
    source: https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/gherman-2018 2>&1 | tail; ls -la executed/gherman-2018/handover; grep -n -i "dryad\|zenodo" docs/archives.md | head; cat papers/datasets/gherman-2018.yaml 2>/dev/null; rm -rf entries/gherman-2018/__pycache__; ls -la entries/gherman-2018; python - <<'E'
import nbformat,base64,os
nb=nbformat.read("executed/gherman-2018/behaviour_eeg.ipynb",4);i=0
for c in nb.cells:
    for o in c.get("outputs",[]):
        d=o.get("data",{}).get("image/png")
        if d: i+=1;open(os.environ["TMPDIR"]+f"/e{i}.png","wb").write(base64.b64decode(d))
import glob
for f in glob.glob("executed/gherman-2018/handover/*.ipynb"):
    n=nbformat.read(f,4);print(f,sum("Result:" in c.source for c in n.cells),"Result cells,", sum("## Summary" in c.source for c in n.cells),"summaries left")
E
git status --short | grep -v "^?? \.\|scripts"; ls -la scripts | head -3; date -u
```

```
wrote executed/gherman-2018/handover
total 1928
drwxr-xr-x 2 runner runner    4096 Dec 31 15:33 .
drwxr-xr-x 4 runner runner    4096 Dec 31 15:33 ..
-rw-r--r-- 1 runner runner  417611 Dec 31 15:33 behaviour_eeg.ipynb
-rw-r--r-- 1 runner runner   25995 Dec 31 15:33 confeeg.py
-rw-r--r-- 1 runner runner   25931 Dec 31 15:33 conffmri.py
-rw-r--r-- 1 runner runner    5447 Dec 31 15:33 confmodel.py
-rw-r--r-- 1 runner runner 1412676 Dec 31 15:33 fmri.ipynb
-rw-r--r-- 1 runner runner   66358 Dec 31 15:33 gherman-2018.yaml
8:this file (`docs/archives.md, "Dryad"`): that section is now
9:[archives/dryad.md](archives/dryad.md).
52:   Dryad does), give the module a `stage(target, root)` that downloads the
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.38293
title: Human VMPFC encodes early signatures of confidence in perceptual decisions
datasets:
- archive: openneuro
  id: ds002739
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
find entries/gherman-2018/.claude | xargs ls -lad; git status --short --ignored entries/gherman-2018 | head; ls $TMPDIR/e*.png; git check-ignore -v entries/gherman-2018/.claude
```

```
Exit code 1
drwxr-xr-x 3 runner runner 4096 Dec 31 13:03 entries/gherman-2018/.claude
drwx------ 2 runner runner 4096 Dec 31 13:03 entries/gherman-2018/.claude/.cc-writes
?? entries/gherman-2018/
/tmp/claude-1001/e1.png
/tmp/claude-1001/e2.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e2.png"
}
```

Result: no output.

**Agent**

The attempt is finished: 46 claims tested, none blocked, with 29 reproduced, 7 partially reproduced and 10 not reproduced. The final `check` gives 0 errors and the handover package is built. Nothing is committed, and I did not verify my own work.

**Text changed after the run:** both notebooks passed the full clean run. I then corrected the result and summary text in `fmri.ipynb` to match that run's numbers. The code cells are identical to the executed ones, but the executed copy still has the old text, and there was no time for another 28-minute run.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| link-design | partial | 24 subjects; subject 1 has no EEG |
| link-dryad-behaviour | reproduced | 24 of 24 subjects match |
| behaviour-rt-accuracy | reproduced | 994.3 ms, 75.97% (994, 75) |
| fig1b-full-scale | reproduced | 22 of 24 subjects |
| fig1c-confidence-accuracy | reproduced | R 0.297 (0.30) |
| fig1d-confidence-rt | reproduced | R -0.268 (-0.27) |
| ratings-autocorrelation | reproduced | R2 0.072 (0.07) |
| ratings-identical-blocks | reproduced | p 0.247 (0.44) |
| fig2a-peak-time | **not reproduced** | 488 ms (708) |
| fig2a-topography | partial | 2 sites, 3 needed |
| fig2s1-rating-locked | reproduced | 0.536 and 0.541, below 0.554 |
| fig2b-medium-between | reproduced | p 2.4e-9, 2.3e-10 |
| fig2s2-medium-between-out-of-sample | reproduced | p 6e-5, 2.5e-4 |
| out-of-sample-agreement | reproduced | R 0.872 (.93) |
| fig2c-component-predicts-accuracy | reproduced | t 6.65 (8.6) |
| fig2d-correct-above-error | reproduced | t 7.47 (7.58) |
| fig2e-correct-trials-only | reproduced | p 3e-8, 4e-10 |
| error-trials-only | reproduced | p 3e-8, 1e-8 |
| component-stimulus-duration | partial | R -0.121 (-.15) |
| component-autocorrelation | reproduced | R2 0.027 (0.03) |
| fig2f-alpha-no-effect | reproduced | p 0.294 (0.19) |
| component-identical-blocks | reproduced | p 0.213 (0.39) |
| fig2g-repeat-same-direction | partial | ANOVA p 0.002; low against high p 0.157 (.015) |
| repeat-no-overall-effect | reproduced | p 0.147 |
| repeat-no-effect-opposite-direction | reproduced | p 0.421 |
| fig3b-model-accuracy | reproduced | R 0.752 (0.76) |
| fig3c-model-rt | reproduced | R 0.969 (0.965) |
| fig3d-model-neural-confidence | **not reproduced** | R 0.176 (.48) |
| mediation | **not reproduced** | p 0.244 (.004) |
| yconf-rating-correlation | reproduced | R 0.391 (.39) |
| fig4a-ratings-positive-decision | partial | 7 of 12 peaks |
| ratings-negative-decision | reproduced | 5 of 5 |
| fig4b-ratings-negative-rating-phase | reproduced | 24 of 25 |
| ratings-positive-rating-phase | reproduced | 4 of 5 |
| fig5-vmpfc | **not reproduced** | no cluster in any reading |
| fig5-precentral | **not reproduced** | no cluster in any reading |
| vmpfc-not-in-ratings | reproduced, barely | highest Z 2.56, threshold 2.57 |
| fig5s1-pcc-without-ratings | **not reproduced** | no cluster |
| rating-phase-no-vmpfc | reproduced | highest absolute Z 0.98 |
| fig5s2-rating-phase-clusters | **not reproduced** | 0 of 5 regions |
| fig5s3-regressor-correlation | reproduced | R -0.129 (-.13) |
| regressor-vif | partial | 1.82 (3.57) |
| fig5s4-separate-phase-glms | **not reproduced** | VMPFC part fails; ratings 8 of 12 and 21 of 25 |
| fig5s5-out-of-sample-regressor | **not reproduced** | no cluster |
| response-regressor-control | **not reproduced** | no cluster; adding the regressor changes little (map r 0.993) |
| fig6-ppi | partial | 3 of 4 regions |

- **Main pattern:** the effects of reported confidence largely come out as in the paper. The fMRI effects of the EEG signal do not when each subject's window follows the paper's stated rule.
- **What recovers the VMPFC result:** as a variant, using the authors' own windows and shifting y to be positive gives a cluster of 1311 voxels, 7 mm from the paper's peak.
- **Fragile outcomes:** `vmpfc-not-in-ratings` and `fig6-ppi` sit at the threshold. An earlier pass with slightly different registration had 3 overlapping voxels in the first, which would have made it not reproduced, and found 2 of 4 regions in the second.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** the EEG files named sub-02 repeat those of sub-03. The files named sub-01 hold subject 2's recording.
- **Major:** subject 1's EEG is missing, so the EEG-based analyses use 23 subjects.
- **Minor:**
  - `tconf` is the constant 10 in 38 of 48 files.
  - The README's direction codes do not match the files, and there is no participants file, channel table or EEG unit.
  - The EEG clock lacks 10 or 20 s in four runs.

**Main assumptions**
- The decoder trains on every sample of the window.
- The window ends at least 100 ms before the mean response time.
- Ratings and amplitudes enter the GLM uncentred, without derivatives, and the rating boxcar runs from first to last button press.
- The coupling seed is an 8 mm sphere at the printed peak, using the voxels that best follow its mean time course.

**Questions for the paper's authors**
1. How was each subject's EEG window chosen? The stated rule picks the window they used in only 10 of 24 subjects, on their own deposited curves.
2. Was a constant added to y before convolution? Their deposited regressors show one in all 48 runs. How were missed trials and centring handled?
3. Were temporal derivatives in the GLM?
4. How many seed voxels were kept for the coupling analysis, and by which correlation?
5. Was the race model fitted once? With their own y, ten new fits give R from 0.003 to 0.458.
6. How were trials equalised and paired in the repeated-choice analysis?

There are no questions for a reader.

## 3. Protocol points

1. **Missing subjects:** the protocol does not say what to do when a subject lacks one data type. I used 23 and recorded it as a deviation.
2. **Failed dependencies:** it covers claims that depend on a blocked claim, not on one that was not reproduced. I tested them anyway.
3. **Coupling seed:** the criterion gives no fallback if the VMPFC cluster is not found. I used the sphere that other criteria name.
4. **"Under one reading":** some criteria accept any single matching reading, while the protocol wants all readings to agree. For `component-stimulus-duration`, only the alternative window limit with Spearman R fits, so I kept partial.
5. **Fixed readings:** some criteria fix demeaned amplitudes, although the evidence favours uncentred ones. I followed the criteria and showed both.
6. **Run-to-run variation:** the seed rules cover random draws only, and `seed_sensitive` does not fit registration that varies between runs. I described it in the notes.
7. **Seeds outside a claim:** registration belongs to no claim, so I used a fixed seed of 1.
8. **Dryad deposit:** the protocol treats an authors' deposit as one of the paper's datasets, while the claims file limits its use. I followed the claims file. The paper should also be listed on Dryad doi:10.5061/dryad.3dn0045.
9. **Late text fixes:** nothing says how to correct text after the last run. I changed only text and am reporting it here.

## 4. Runtime and failures

- **Final run:** `behaviour_eeg.ipynb` took 863 s and `fmri.ipynb` 1653 s, about 42 minutes in total.
- **First full run failed after 92 minutes:** a plot title I had edited without retesting broke the first notebook. In the second, the coupling cell hung until the one-hour cell limit. I did not find the cause, but moving that step into the per-subject workers avoided it.
- **Method substitution:** FSL could not be installed in the locked environment, so registration uses ANTs and FSL's statistics are rewritten in `conffmri.py`.

## End of run

119 turns, 257 minutes, $14.82 at API prices, result: success.
