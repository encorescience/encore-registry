# jacobsen-2022-mobile · author · run 52644332446

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries claims paper attempts docs docs/archives tools
```

```
<persisted-output>
Output too large (88.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a630ebc-6f1b-43ff-835e-f4b6b695246f/tool-results/b6wmz03gv.txt

Preview (first 2KB):
Wed Dec 30 00:33:17 UTC 2026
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

**Agent calls Bash**

```bash
cat claims/jacobsen-2022-mobile.yaml docs/archives/openneuro.md; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md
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
[... 438 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 docs/protocol.md | tail -c 28000
```

```
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 docs/protocol.md | head -c 29500
```

````
not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
[... 322 more lines not kept]
````

**Agent calls Bash**

```bash
tail -c +59501 docs/protocol.md
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 29000 claims/jacobsen-2022-mobile.yaml
```

```
# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
# captures differences of walking over even and uneven terrain but not of single and dual-task
# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
# article's figures were not at hand; their legends were. No claim rests on a value that only a
# figure shows. The dataset's data and files were not looked at.
#
# Code read:
# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
#   tables were read (group statistics), not the data stored in them.
# - github.com/NadineJac/gaitEEGfootprint, tag v1.2 (commit 8788f1a), "the footprint code":
#   the folder gaitEEGfootprint_lite is the one the analysis code uses.
# - github.com/NadineJac/gaitEEG_postICAopt (commit b05a668), "the pipeline comparison code":
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/jacobsen-2022-mobile.yaml; cat docs/archives/openneuro.md; wc paper/* ; ls entries claims attempts tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +31800 claims/jacobsen-2022-mobile.yaml | head -c 29500
```

```
ny atlas, which is taken as a standard choice. Reproduced when the largest
    absolute activity lies in the lingual or isthmus cingulate region of either hemisphere and the
    mean over the precentral, postcentral and paracentral regions exceeds the mean over the whole
    cortex; partially reproduced when one of the two holds. The paper gives no threshold for
    activity at sensorimotor areas, so the comparison with the whole cortex is an assumption.
- id: footprint-features-decrease
  statement: All five features of the gait artifact footprint are smaller with artifact attenuation
    than without.
  source: Results, EEG data quality, paragraph 1; Figure 4A
  quote: Descriptively, all footprint features decreased due to artifact attenuation
  criterion: >-
    FEATURES (Methods, EEG data quality; definitions from the footprint code and the channel and
    sample lists of the analysis code's configuration). Computed per participant from the gait
    ERSP of all conditions together, in dB to the standing baseline, 64 channels, 2 to 60 Hz, 100
    points. B, the squared mean correlation between the time courses of all pairs of frequencies,
    after averaging over channels (Pearson, averaged as Fisher z). C, mean power at lateral
    channels over mean power at the remaining channels, positive values only; lateral are Fp1,
    Fp2, Fpz, AF7, AF8, F7, F8, F9, F10, FT7, FT8, FT9, FT10, T7, T8, TP7, TP8, TP9, TP10, P7,
    P8, P9, P10, PO7, PO8, PO9, PO10, O1, Oz, O2, I1 and I2. D, summed power at neck channels
    contralateral to the last heel strike over the ipsilateral sum in double support, positive
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; wc paper/* ; ls -d entries/fouke* entries/*/ | head -5; ls claims questions papers| head -40; ls attempts tools; nproc; free -g; which octave matlab; ls ~/.claude 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A45 "id: terrain-cluster-sources" claims/jacobsen-2022-mobile.yaml; cat papers/datasets/jacobsen-2022-mobile.yaml; ls papers/author-notes | grep jacob; ls questions | grep jacob; ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; head -c 14000 attempts/fouke-2025-01.yaml
```

```
471:- id: terrain-cluster-sources
472-  statement: Source modeling of the terrain effect shows activity in central sensorimotor areas, but
473-    the greatest activity is estimated in the lingual gyrus and isthmus.
474-  source: Results, Gait-phase related power modulations; Figure 6, right side
475-  quote: Source modeling also indicated activity at central sensorimotor areas below these electrode
476-    locations. Yet, the greatest activity was estimated to originate from the lingual gyrus and
477-    isthmus (not visualized)
478-  depends_on:
479-  - gpm-terrain-cluster
480-  criterion: The group mean difference map of terrain-cluster-topography is projected with
481-    Brainstorm's default anatomy, electrodes projected on the scalp, a three-layer boundary element
482-    model in openMEEG, and dynamical statistical parametric mapping with a minimum norm estimator,
483-    constrained orientations and an identity noise matrix (Methods, Source modeling; further
484-    settings in task_prepKernel_BS.m). The paper names no atlas; the names it uses are regions of
485-    the Desikan-Killiany atlas, which is taken as a standard choice. Reproduced when the largest
486-    absolute activity lies in the lingual or isthmus cingulate region of either hemisphere and the
487-    mean over the precentral, postcentral and paracentral regions exceeds the mean over the whole
488-    cortex; partially reproduced when one of the two holds. The paper gives no threshold for
489-    activity at sensorimotor areas, so the comparison with the whole cortex is an assumption.
490-- id: footprint-features-decrease
[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.3389-fspor.2022.945341.txt').read()
i=t.find('Materials and methods'); print(t[:300]); print(t[i:i+27000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds003039",tag:"1.0.2"){files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
f=json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
json.dump(f,open("/tmp/claude/files.json","w")) if False else None
import os
json.dump(f,open(os.environ["TMPDIR"]+"/files.json","w"))
print(len(f))
for x in f:
    if x["filename"].count("/")==0 or "sub-001" in x["filename"] or not x["filename"].startswith("sub"): print(x["filename"],x["size"],x["id"],x["urls"][0][:110])
E
python3 $TMPDIR/ls.py; which python3; python3 -V; python3 -c "import mne"
```

```
Exit code 1
160
CHANGES 420 de419feab12629a0166b088f7926fab1ded89fd4 https://s3.amazonaws.com/openneuro.org/ds003039/CHANGES?versionId=yq4wdLKYKACeCS1KyOZK3.r0YRn7C3xH
README 281 a980737d63807f03fc0824e5bd1d528fa94cb486 https://s3.amazonaws.com/openneuro.org/ds003039/README?versionId=R1o.6l1B4eMF5VP3z2OXd5pYbTLLywrD
dataset_description.json 552 65ad843fda4cccb8eff76917d0f36b039f7a5cf4 https://s3.amazonaws.com/openneuro.org/ds003039/dataset_description.json?versionId=yTpo5l1KiInbJhZF4ki30jEW7_d
.gitattributes 284 cbe8be6ae0096250c16bdc3640e50742989569e1 https://s3.amazonaws.com/openneuro.org/ds003039/.gitattributes?versionId=6L42uFDTclZ3Vns5_sYjMj.HfChuedrM
participants.json 519 5e986cc60eb1b115ef2901e769362c7a66c86771 https://s3.amazonaws.com/openneuro.org/ds003039/participants.json?versionId=wcLUCothnNEHQiGpIVzqDBZIUbbTTdX6
participants.tsv 322 47c71f937d3c0b8909ddfcc5f800ddf56fd4ea7c https://s3.amazonaws.com/openneuro.org/ds003039/participants.tsv?versionId=gf7xcyGW8XPEKhdnyrLpCDqSIFi5y0mS
sub-001/eeg/sub-001_task-neurCorrYoung_channels.tsv 994 b8acffb9bbfe09acc67c255df436c33dc1326e2d https://s3.amazonaws.com/openneuro.org/ds003039/sub-019/eeg/sub-019_task-neurCorrYoung_channels.tsv?versionId=
sub-001/eeg/sub-001_task-neurCorrYoung_coordsystem.json 99 091aea35af72e96956afebbbbf33d0b20feba39f https://s3.amazonaws.com/openneuro.org/ds003039/sub-019/eeg/sub-019_task-neurCorrYoung_coordsystem.json?versio
sub-001/eeg/sub-001_task-neurCorrYoung_eeg.fdt 402013936 MD5E-s402013936--514acf07d5919249ce5762a3b8dfd58d.fdt https://s3.amazonaws.com/openneuro.org/ds003039/sub-01/eeg/sub-01_task-freeWalking_eeg.fdt?versionId=4DbYAJ0da
sub-001/eeg/sub-001_task-neurCorrYoung_eeg.json 581 767860fa92fe70c5a5b220f5172fab5029625f00 https://s3.amazonaws.com/openneuro.org/ds003039/sub-001/eeg/sub-001_task-neurCorrYoung_eeg.json?versionId=65lr
sub-001/eeg/sub-001_task-neurCorrYoung_eeg.set 13225096 MD5E-s13225096--aafeb36f8f5d27a071e2e6e90e27aefe.set https://s3.amazonaws.com/openneuro.org/
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > meta.py <<'E'
import json,os,io,urllib.request
f=json.load(open("files.json"))
g=lambda u: urllib.request.urlopen(u).read()
U={x["filename"]:x for x in f}
for k in ["README","CHANGES","dataset_description.json","participants.json","participants.tsv"]: print("##",k);print(g(U[k]["urls"][0]).decode())
b="sub-001/eeg/sub-001_task-neurCorrYoung_"
for s in ["channels.tsv","coordsystem.json","electrodes.tsv","eeg.json","events.json"]: print("##",s);print(g(U[b+s]["urls"][0]).decode()[:5200])
print(g(U[b+"events.tsv"]["urls"][0]).decode()[:1500])
for x in f:
    if x["filename"].endswith((".fdt",".set")): print(x["filename"],x["size"],x["id"][:60])
E
python3 meta.py
for r in gaitEEG_task_terrain/tar.gz/refs/tags/v1.0.1 gaitEEGfootprint/tar.gz/refs/tags/v1.2 gaitEEG_postICAopt/tar.gz/b05a668; do curl -sSL -o $(echo $r|cut -d/ -f1).tgz https://codeload.github.com/NadineJac/$r -w "%{http_code} %{size_download}\n"; done; uv --version; uv python list | head -5
```

**Agent calls Bash**

```bash
cd  python3 tools/entry.py --help | head -40; grep -n "timeout\|python_version\|memory\|3600\|4800" tools/entry.py tools/run_entry.py | head -20; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in n['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500]);print('-----')
E
```

Result: the fetched text is not kept.

```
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

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code; for t in *.tgz; do mkdir -p code/${t%.tgz}; tar xzf $t -C code/${t%.tgz} --strip-components=1; done; find code -name "*.m" | grep -v -i "toolbox\|plugins" | head -120; 
cat > ver.py <<'E'
import json,urllib.request
def q(s):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":s}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
d=q('{dataset(id:"ds003039"){snapshots{tag created}}}');print(d)
for t in [s["tag"] for s in d["data"]["dataset"]["snapshots"]]:
    f=q('{snapshot(datasetId:"ds003039",tag:"%s"){files(recursive:true){filename size id}}}'%t)["data"]["snapshot"]["files"]
    print(t,len(f))
    for x in sorted(f,key=lambda x:x["filename"]):
        if x["filename"].endswith((".fdt",".set","events.tsv")): print("  ",x["filename"].split("/")[-1],x["size"],x["id"][-40:])
E
python3 ver.py
```

```
code/gaitEEG_postICAopt/task_clean_e.m
code/gaitEEG_postICAopt/task_footprint.m
code/gaitEEG_postICAopt/naj_postICAopt_paths.m
code/gaitEEG_postICAopt/task_gaitERSP_clean.m
code/gaitEEG_postICAopt/task_clean_c.m
code/gaitEEG_postICAopt/plot_footprint.m
code/gaitEEG_postICAopt/task_clean_a.m
code/gaitEEG_postICAopt/plot_Cz_ERSP_all_clean.m
code/gaitEEG_postICAopt/naj_postICAopt_config.m
code/gaitEEG_postICAopt/task_sPCA_sensor_condTogether.m
code/gaitEEG_postICAopt/task_gaitERSP_cluster.m
code/gaitEEG_postICAopt/task_gaitERP.m
code/gaitEEG_postICAopt/codebase/createFolders.m
code/gaitEEG_postICAopt/codebase/naj_scriptModified.m
code/gaitEEG_postICAopt/codebase/plot_gaitERSP.m
code/gaitEEG_postICAopt/codebase/specPCAdenoising.m
code/gaitEEG_postICAopt/codebase/gait_ersp.m
code/gaitEEG_postICAopt/codebase/baselineF.m
code/gaitEEG_postICAopt/codebase/threshContinous.m
code/gaitEEG_postICAopt/codebase/visChanRej.m
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q --python 3.12 v && . v/bin/activate && uv pip install -q numpy scipy pandas mne mne-icalabel onnxruntime scikit-learn fsspec aiohttp requests h5py asrpy meegkit statsmodels nibabel joblib matplotlib threadpoolctl numba 2>&1 | tail -5; uv pip list 2>/dev/null | grep -i "mne\|asr\|meeg\|torch\|onnx\|numba\|numpy"; uv pip compile - <<< "python-picard
amica-python" 2>&1 | tail -20
```

```
asrpy              0.0.8
meegkit            0.2.0
mne                1.13.2
mne-icalabel       0.10.0
numba              0.68.1
numpy              2.5.5
onnxruntime        1.32.0
    # via amica-python
pygments==2.21.1
    # via rich
python-picard==0.8.3
requests==2.34.2
    # via pooch
rich==15.0.0
    # via amica-python
scikit-learn==1.10.0
    # via
    #   amica-python
    #   python-picard
scipy==1.18.1
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > ev.py <<'E'
import json,urllib.request,io,pandas as pd,numpy as np
def q(t):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":'{snapshot(datasetId:"ds003039",tag:"%s"){files(recursive:true){filename size id urls}}}'%t}).encode(),headers={"Content-Type":"application/json"})
    return {x["filename"]:x for x in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]}
g=lambda u: urllib.request.urlopen(u).read()
A=q("1.0.0");B=q("1.0.2")
print(g(A["participants.tsv"]["urls"][0]).decode()); print(g(A["README"]["urls"][0]).decode())
cond=["restEEG","standing","easy","easy_button","difficult","difficult_button"]
ev={}
for V,n in ((B,"B"),(A,"A")):
  for k in sorted(V):
    if k.endswith("events.tsv"):
        d=pd.read_csv(io.BytesIO(g(V[k]["urls"][0])),sep="\t"); s=n+k.split("/")[0]; ev[s]=d
        fdt=[x for x in V if k.split("_events")[0] in x and x.endswith(".fdt")][0]
        js=json.loads(g(V[k.replace("events.tsv","eeg.json")]["urls"][0]))
        out=[]
        for c in cond:
            a=d.onset[d.value=="start_"+c].values;b=d.onset[d.value=="end_"+c].values
            out.append(c[:3]+("B" if "but" in c else "")+":"+"/".join("%.0f"%x for x in a)+"-"+"/".join("%.0f"%x for x in b)+" RHS%d"%(sum(((d.value=="RightHS")&(d.onset>a[0])&(d.onset<b[-1]))) if len(a) and len(b) else -1))
        print(s,"%.2f"%(V[fdt]["size"]/4/67/500),js["RecordingDuration"],"last %.0f"%d.onset.max()," ".join(out))
print(sorted(set(ev["Bsub-015"].value.dropna())))
pd.to_pickle(ev,"ev.pkl")
E
python ev.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain; cat naj_neurCorGait_config.m task_prep_ICA.m task_ICA_decomp.m task_ICA_rej.m task_rawERSP_sensor.m task_sPCA_sensor.m codebase/gait_ersp.m codebase/baselineF.m codebase/specPCAdenoising.m codebase/threshContinous.m codebase/validStrides.m codebase/ASR.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain; cat naj_neurCorGait_gait_perf.m task_footprint.m task_ERSP_stats.m task_clusterEffectSize.m task_prepKernel_BS.m task_GA_ERSP.m; cat ../gaitEEGfootprint/gaitEEGfootprint_lite/*.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain; cat naj_neurCorGait_info.m naj_neurCorGait_master.m task_GA_ERSP_projectSources.m| head -330; ls -R . | head -80; cat README*
```

```
participant_id	gender	age	handedness
sub-01	F	26	R
sub-02	M	28	R
sub-03	F	25	R
sub-04	F	19	R
sub-07	F	21	R
sub-08	M	26	R
sub-10	F	32	R
sub-11	F	19	R
sub-13	F	24	R
sub-15	F	29	R
sub-17	F	23	R
sub-18	M	23	R
sub-19	F	23	R
sub-20	M	32	R
sub-23	M	25	R
sub-26	M	20	R

This free walking experiment consists of 16 participants.
Subjects walked two different routes outdoors
[... 41 more lines not kept]
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a630ebc-6f1b-43ff-835e-f4b6b695246f/tool-results/bob4zo28u.txt

Preview (first 2KB):
function cfg = naj_neurCorGait_config(file_out)%% Config file
% Configuration parameters for the study.
% These are all the relevant parameters for the analysis organized
% according to the script they are used in
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-11-2022

subjects = 1:19;
tmp = dir(file_out);
info_file = fullfile(tmp.folder, 'naj_neurCorGait_info.mat');
naj_neurCorGait_info(subjects,info_file);

%% task_prepICA ____________________________
% prune data
startExperiment = {'start_restEEG'};
[... 51 more lines not kept]
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a630ebc-6f1b-43ff-835e-f4b6b695246f/tool-results/bysdln1h8.txt

Preview (first 2KB):
function naj_neurCorGait_gait_perf(sii, PATH, cfg)
% calculate stride time and stride time variability, save as .csv
% load file_in from PATHIN and store file_out in PATHOUT. Reports saved as
% reportNames
%
% INPUT
% - sii: vector of subject IDs to be processed
% - PATH:   structure with all paths leading to diff processing steps
% generated in naj_neurCorGait_paths
% - cfg:    structure with all processing variables generated in naj_neurCorGait_config
%
% overview of performed tasks:
% - load data
% - extract walking conditions
% - get valid strides
% - claculate papameters
[... 45 more lines not kept]
```

```
function procInfo = naj_neurCorGait_info(sii,file_out);

if isfile(file_out)
    load(file_out);
else
    %% store processing results
    procInfo = [];
    for si = sii
        procInfo(si).ID  = sprintf('sub-%03d', si);
    end
    save(file_out, 'procInfo');
end%% naj_neurCorGait_master
% This is the master script calling all other scripts for the publication
% [final title and link here]
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-11-2022

%% Preperation

[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain; tail -n +60 naj_neurCorGait_config.m; for f in task_prep_ICA.m task_ICA_decomp.m codebase/ASR.m; do echo "=== $f"; grep -v "^ *%" $f | grep -v "^\s*$"; done | head -c 24000
```

```
%% task_ICArej
%IC label thresholds
IC_eye = .9;
IC_muscle = .9;

%% spectral denoising
V_tsh = 300; % threshold for marking "bad" data sections to be excluded, as Seeber in his scripts
gait_event = 'RightHS'; % event for extracting gait epochs and warping
gait_event_order = {'RightHS', 'LeftTO', 'LeftHS', 'RightTO', 'RightHS'};% order of gait events within each gait cycle
gait_timeNextHs = [.5 1.5]; % time of next RHS in s

% wavelet parameters for time-frequency decomposition
f_axis = 2:2:60; % data filtered at 60 so going up until 80 does not make sense!
t_axis = 1:100;
FWHM = log2(f_axis);
N_freq = length(f_axis);
N_ds = 8;

% events for extracting data
cond_stand ={'start_standing', 'end_standing'};
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain; for f in task_ICA_rej.m task_rawERSP_sensor.m task_sPCA_sensor.m codebase/gait_ersp.m codebase/baselineF.m codebase/specPCAdenoising.m codebase/threshContinous.m codebase/validStrides.m; do echo "=== $f"; grep -v "^ *%" $f | grep -v "^\s*$"; done | head -c 29000
```

```
=== task_ICA_rej.m
function task_ICA_rej(sii, PATH, cfg)
PATHIN = PATH.ICAdecomp;
PATHOUT = PATH.ICAclean;
load(cfg.info_file);
for si = sii % loop through all subjects
    ID = sprintf('sub-%03d',si);
    PATHOUTsi = fullfile(PATHOUT, ID);
    if ~exist(PATHOUTsi), mkdir(PATHOUTsi);end
    file_in = fullfile(PATHIN, ID,[ID,'_ICAdecomp.set']);
    file_out = fullfile(PATHOUTsi,[ID,'_ICArej.set']); % file
    reportNames = {'_allIC_rej.png'};
    runScript = naj_scriptModified([mfilename('fullpath'),'.m'], file_out);
    if runScript
        disp('entering loop')
        EEG = pop_loadset(file_in);
        rmEye = EEG.etc.ic_classification.ICLabel.classifications(:,3)>cfg.IC_eye;
        EEG.ect.ICArej.IClabelEye = sum(rmEye);
        procInfo(si).IC_eye = EEG.ect.ICArej.IClabelEye;
        nComp = size(EEG.icawinv,2);
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/gaitEEG_task_terrain; for f in task_footprint.m task_ERSP_stats.m task_clusterEffectSize.m task_prepKernel_BS.m ../gaitEEGfootprint/gaitEEGfootprint_lite/*.m naj_neurCorGait_gait_perf.m; do echo "=== $f"; grep -v "^ *%" $f | grep -v "^\s*$"; done | head -c 29500
```

```
=== task_footprint.m
function task_footprint(sii, PATH, cfg)
PATHIN = PATH.sPCAsensor;
PATHOUT = PATH.footprint;
load(cfg.info_file);
FILES = dir([PATHIN, filesep,'*sensor.mat']);
for ci = 1:length(FILES) % loop through all processing stages
    file_in = fullfile(PATHIN, FILES(ci).name);
    file_out = fullfile(PATHOUT, [FILES(ci).name(1:end-4), '_footprint.mat']); % file
    reportName = {'sub-all_footprint_pre_post_cleaning';'sub-all_distances_pre_post_cleaning'};
    runScript = naj_scriptModified([mfilename('fullpath'),'.m'], file_out);
    if runScript
        load(file_in);
        if contains(file_in, 'raw') % use uncorrected data
            ERSP = permute(gaitERSP.ERSP_uncor(:,cfg.idx_EEG_chan,:,:), [2 3 1 4]);
        else % otherwise data after sPCA
            ERSP = permute(gaitERSP.ERSP(:,cfg.idx_EEG_chan,:,:), [2 3 1 4]);
        end
        for si = sii % subject loop
            ERSPsi = ERSP(:,:,:,si); % get subjects data
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; date -u; python - <<'E'
import pandas as pd
ev=pd.read_pickle("ev.pkl")
print(ev["Bsub-018"].value.value_counts().to_string())
print(ev["Bsub-015"].value.value_counts().to_string())
E
python - <<'E'
import scipy.io as s
d=s.loadmat("code/gaitEEG_task_terrain/BS_kernel.mat",squeeze_me=True)
for k,v in d.items():
    if not k.startswith("__"): print(k,getattr(v,"shape",v) if getattr(v,"size",1)>10 else v)
E
cd code/gaitEEG_task_terrain/behavioral_analysis_JASP; ls -la; python - <<'E'
import zipfile,glob
for f in glob.glob("*.jasp"): print(f,zipfile.ZipFile(f).namelist()[:12])
E
```

```
Wed Dec 30 00:35:06 UTC 2026
value
LeftStep                     1022
RightStep                    1006
IC_Left                       800
IC_Right                      800
TO_Left                       800
TO_Right                      772
RightButtonPress              172
LeftButtonPress               153
Play                          107
initiation                     99
standingStill                  98
initiationHeadRight            95
initiationRight                95
MissLeftButtonPress            41
MissRightButtonPress           14
initiationHeadLeft              3
initiationLeft                  3
start_pause                     2
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q pymupdf; python - <<'E'
import fitz
d=fitz.open("paper/10.3389-fspor.2022.945341.supp-Data_Sheet_1.pdf")
print("\n".join(p.get_text() for p in d)[:27000])
E
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 - <<'E'
import json
c=json.load(open('schemas/claims.schema.json')); print(json.dumps(c["properties"]["claims"]["items"]["properties"]["data"] if "claims" in c["properties"] else list(c)),json.dumps(c["properties"]["claims"]["items"]["properties"].get("where")))
print(json.dumps(json.load(open('schemas/attempt.schema.json')))[:7000])
E
grep -n "data:\|where:" claims/jacobsen-2022-mobile.yaml; grep -rln "archive: openneuro" attempts | head -3; grep -h -A3 "data: elsewhere" claims/*.yaml | head -12
```

Result: not kept, because it reads the paper's text.

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{"description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.", "enum": ["dataset", "with_labels", "with_inputs", "elsewhere"]} {"description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.", "type": "string", "minLength": 1}
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import zipfile,json,struct,numpy as np
b="code/gaitEEG_task_terrain/behavioral_analysis_JASP/"
for f in ["naj_surface_difficulty","sub-all_strideTime","sub-all_strideTimeVar","participants"]:
    z=zipfile.ZipFile(b+f+".jasp"); m=json.loads(z.read("metadata.json")); x=json.loads(z.read("xdata.json"))
    print(f, json.dumps(m)[:1800]); print("xdata",str(x)[:1500]); print(len(z.read("data.bin")))
E
curl -sSL -o bst.html -w "%{http_code}\n" "https://api.github.com/repos/brainstorm-tools/brainstorm3/contents/defaults/anatomy?ref=master"; head -c 1500 bst.html
curl -s "https://api.github.com/repos/brainstorm-tools/brainstorm3/commits?until=2020-02-01T00:00:00Z&per_page=1" | head -5
python - <<'E'
import json,os,time,fsspec,numpy as np,resource
f={x["filename"]:x for x in json.load(open("files.json"))}
import scipy.io,io,urllib.request
for s in (1,17,18,19):
    k=f"sub-{s:03d}/eeg/sub-{s:03d}_task-neurCorrYoung_eeg.set"
    t=time.time();d=scipy.io.loadmat(io.BytesIO(urllib.request.urlopen(f[k]["urls"][0]).read()),squeeze_me=True,struct_as_record=False)
    E=d.get("EEG",None); g=(lambda n:getattr(E,n)) if E is not None else (lambda n:d[n])
    print(s,g("nbchan"),g("pnts"),g("srate"),g("datfile") if 1 else "",[c.labels for c in g("chanlocs")][62:],g("chanlocs")[23].labels,g("chanlocs")[23].X,g("chanlocs")[0].X,g("chanlocs")[0].Y,g("ref"),time.time()-t)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import json,urllib.request
g=lambda u:json.load(urllib.request.urlopen(u))
t=g("https://api.github.com/repos/brainstorm-tools/brainstorm3/git/trees/c7a8356442d100f2986785a2685c1de263cd7f78?recursive=1")
print(t["truncated"],[ (x["path"],x.get("size")) for x in t["tree"] if "anatomy" in x["path"] or "tess_cortex" in x["path"]][:40])
print([x["path"] for x in t["tree"] if x["path"].startswith("defaults")][:30])
t=g("https://api.github.com/repos/brainstorm-tools/brainstorm3/git/trees/master?recursive=1")
print([ (x["path"],x.get("size")) for x in t["tree"] if "ICBM" in x["path"] or "tess_" in x["path"]][:40])
E
for u in "https://neuroimage.usc.edu/bst/getupdate.php?t=ICBM152_2019" "https://neuroimage.usc.edu/bst/getupdate.php?t=ICBM152_2023b"; do curl -sIL -m 20 "$u" | head -12; done
curl -s -m 20 "https://zenodo.org/api/records?q=brainstorm+ICBM152+default+anatomy&size=5" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > jasp.py <<'E'
import zipfile,json,numpy as np,pandas as pd
b="code/gaitEEG_task_terrain/behavioral_analysis_JASP/"
def rd(f):
    z=zipfile.ZipFile(b+f+".jasp");m=json.loads(z.read("metadata.json"))["dataSet"];raw=z.read("data.bin");n=m["rowCount"];o=0;d={}
    x=json.loads(z.read("xdata.json"))
    for F in m["fields"]:
        if F["type"]=="number": d[F["name"]]=np.frombuffer(raw,"<f8",n,o);o+=8*n
        else:
            v=np.frombuffer(raw,"<i4",n,o);o+=4*n
            L={a[0]:a[1] for a in x[F["name"]]["labels"]}; d[F["name"]]=[L.get(int(i)) for i in v]
    return pd.DataFrame(d)
D={k:rd(k) for k in ["naj_surface_difficulty","sub-all_strideTime","sub-all_strideTimeVar"]}
print(D["naj_surface_difficulty"].drop(columns=["remarks","date","note"]).to_string())
print(D["sub-all_strideTime"].to_string());print(D["sub-all_strideTimeVar"].to_string())
ev=pd.read_pickle("ev.pkl")
C=["easy_button","easy","difficult_button","difficult"]
M={"IC_Right":"RightHS","IC_Left":"LeftHS","TO_Right":"RightTO","TO_Left":"LeftTO"}
order=["RightHS","LeftTO","LeftHS","RightTO","RightHS"]
for s,d in ev.items():
    v=d.value.replace(M).values;t=d.onset.values;r=[]
    for c in C:
        a=t[v=="start_"+c][0];b=t[v=="end_"+c][0];k=np.where((v=="RightHS")&(t>=a)&(t<=b))[0]
        A=[];B=[]
        for i,j in zip(k[:-1],k[1:]):
            q=[x for x in v[i:j+1] if x in order]; dt=t[j]-t[i]
            if .5<=dt<=1.5:
                A.append(dt)
                if q==order:B.append(dt)
        r+= [len(k)-1,len(B),round(np.mean(A),4),round(np.mean(B),4),round(np.std(A,ddof=1)/np.mean(A)*100,2),round(np.std(B,ddof=1)/np.mean(B)*100,2)]
    print(s,r)
E
python jasp.py
```

```
ID age handedness sex control balance difficulty_easy difficulty_difficult
0    1.0  26      right   f   right   right               2                    4
1    2.0  28      right   m   right   right               2                    2
2    3.0  25      right   f   right    left               1                    2
3    4.0  19      right   f   right   right               1                    2
4    7.0  21      right   f   right   right               1                    2
5    8.0  26      right   m   right    left               1                    3
6   10.0  32      right   f   right    left               1                    3
7   11.0  19      right   f   right   right               1                    3
8   13.0  24      right   f   right    left               1                    2
9   15.0  29      right   f   right   right               1                    4
10  17.0  23      right   f   right   right               2                    4
11  18.0  23      right   m    left    left               1                    2
12  19.0  23      right   f   right   right               1                    2
13  20.0  32      right   m   right    left               1                    5
14  22.0  21      right   f   right   right               1                    4
15  23.0  25      right   m   right   right               1                    2
16  24.0  26      right   f   right   right               1                    2
17  25.0  25      right   f   right    left               1                    3
18  26.0  20      right   m   right   right               1                    2
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; date -u; uv pip install -q python-picard; python - <<'E'
import inspect,asrpy
from asrpy import asr_calibrate,asr_process
print(inspect.signature(asr_calibrate),inspect.signature(asr_process))
src=inspect.getsource(asr_process); print(src[:200]); print(src[src.find('"""',300)+3:][-5200:])
import mne_icalabel; from mne_icalabel.iclabel import iclabel_label_components, get_iclabel_features, run_iclabel
print(inspect.signature(iclabel_label_components),inspect.signature(run_iclabel))
from mne.channels.interpolation import _make_interpolation_matrix; print(inspect.signature(_make_interpolation_matrix))
E
sed -n '1,60p' code/gaitEEG_postICAopt/task_clean_a.m | grep -v "^%" ; grep -v "^ *%" code/gaitEEG_postICAopt/task_clean_c.m | head -150; grep -v "^ *%" code/gaitEEG_postICAopt/task_GA_footprint.m | head -60; grep -n "thresh\|V_tsh\|f_axis\|600\|300" code/gaitEEG_postICAopt/naj_postICAopt_config.m code/gaitEEG_postICAopt/task_gaitERSP_raw.m
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import json,time,urllib.request,numpy as np,scipy.io as s,io
from concurrent.futures import ThreadPoolExecutor
f={x["filename"]:x for x in json.load(open("files.json"))}
u=f["sub-001/eeg/sub-001_task-neurCorrYoung_eeg.fdt"]["urls"][0];print(u)
def rng(a,b):
    r=urllib.request.Request(u,headers={"Range":f"bytes={a}-{b-1}"});return urllib.request.urlopen(r).read()
t=time.time();n=60_000_000;x=rng(0,n);print("1 stream",n/1e6/(time.time()-t),"MB/s")
t=time.time()
with ThreadPoolExecutor(4) as e: y=list(e.map(lambda i:rng(i*n//4,(i+1)*n//4),range(4)))
print("4 streams",n/1e6/(time.time()-t))
raw="https://raw.githubusercontent.com/brainstorm-tools/brainstorm3/c7a8356442d100f2986785a2685c1de263cd7f78/defaults/anatomy/ICBM152/tess_cortex_pial_low.mat"
d=s.loadmat(io.BytesIO(urllib.request.urlopen(raw).read()),squeeze_me=True,struct_as_record=False)
print(d["Vertices"].shape,[a.Name for a in d["Atlas"]])
for a in d["Atlas"]:
    if a.Name.startswith("Desikan"): print([ (q.Label,q.Region,len(q.Vertices)) for q in a.Scouts])
E
```

```
Wed Dec 30 00:37:14 UTC 2026
(X, sfreq, cutoff=20, blocksize=100, win_len=0.5, win_overlap=0.66, max_dropout_fraction=0.1, min_clean_fraction=0.25, ab=None, method='euclid') (data, sfreq, M, T, windowlen=0.5, lookahead=0.25, stepsize=32, maxdims=0.66, ab=None, R=None, Zi=None, cov=None, carry=None, return_states=False, method='euclid', mem_splits=3)
def asr_process(data, sfreq, M, T, windowlen=0.5, lookahead=0.25, stepsize=32,
                maxdims=0.66, ab=None, R=None, Zi=None, cov=None, carry=None,
                return_states=False, method

    if method == "riemann":
        warnings.warn("Riemannian ASR is not yet supported. Switching back to"
                      " Euclidean ASR.")
        method == "euclid"

    # calculate the the actual max dims based on the fraction parameter
    if maxdims < 1:
        maxdims = np.round(len(data) * maxdims)

    # set initial filter conditions of none was passed
    if Zi is None:
        _, Zi = yulewalk_filter(data, ab=ab, sfreq=sfreq,
                                zi=np.ones([len(data), 8]))

[... 248 more lines not kept]
```

```
https://s3.amazonaws.com/openneuro.org/ds003039/sub-01/eeg/sub-01_task-freeWalking_eeg.fdt?versionId=4DbYAJ0daZGoy2Os5IPRqxb3c57Br9l0
1 stream 46.321144758363026 MB/s
4 streams 104.39751146717155
(15002, 3) ['User scouts', 'Destrieux', 'Desikan-Killiany', 'Brodmann', 'Brodmann-thresh', 'Mindboggle', 'Structures']
[('bankssts L', 'LT', 76), ('bankssts R', 'RT', 70), ('caudalanteriorcingulate L', 'LL', 48), ('caudalanteriorcingulate R', 'RL', 68), ('caudalmiddlefrontal L', 'LF', 224), ('caudalmiddlefrontal R', 'RF', 186), ('cuneus L', 'LO', 93), ('cuneus R', 'RO', 99), ('entorhinal L', 'LT', 30), ('entorhinal R', 'RT', 32), ('frontalpole L', 'LPF', 22), ('frontalpole R', 'RPF', 30), ('fusiform L', 'LT', 268), ('fusiform R', 'RT', 255), ('inferiorparietal L', 'LP', 351), ('inferiorparietal R', 'RP', 421), ('inferiortemporal L', 'LT', 307), ('inferiortemporal R', 'RT', 316), ('insula L', 'LT', 174), ('insula R', 'RT', 196), ('isthmuscingulate L', 'LL', 81), ('isthmuscingulate R', 'RL', 91), ('lateraloccipital L', 'LO', 371), ('lateraloccipital R', 'RO', 367), ('lateralorbitofrontal L', 'LPF', 221), ('lateralorbitofrontal R', 'RPF', 206), ('lingual L', 'LO', 246), ('lingual R', 'RO', 227), ('medialorbitofrontal L', 'LPF', 155), ('medialorbitofrontal R', 'RPF', 170), ('middletemporal L', 'LT', 277), ('middletemporal R', 'RT', 324), ('paracentral L', 'LC', 110), ('paracentral R', 'RC', 128), ('parahippocampal L', 'LT', 68), ('parahippocampal R', 'RT', 66), ('parsopercularis L', 'LF', 139), ('parsopercularis R', 'RF', 118), ('parsorbitalis L', 'LPF', 72), ('parsorbitalis R', 'RPF', 68), ('parstriangularis L', 'LF', 101), ('parstriangularis R', 'RF', 148), ('pericalcarine L', 'LO', 109), ('pericalcarine R', 'RO', 110), ('postcentral L', 'LC', 333), ('postcentral R', 'RC', 307), ('posteriorcingulate L', 'LL', 85), ('posteriorcingulate R', 'RL', 93), ('precentral L', 'LC', 339), ('precentral R', 'RC', 353), ('precuneus L', 'LP', 314), ('precuneus R', 'RP', 325), ('rostralanter
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/jacobsen-2022-mobile; cat > entries/jacobsen-2022-mobile/gaiteeg.py <<'E'
"""Loading and EEG measures for OPENNEURO:ds003039 (walking over even and uneven terrain).

Data are streamed from the pinned snapshot 1.0.2 (openneuro:ds003039/1.0.2). Four recordings that
1.0.2 lost are read from the earlier snapshot 1.0.0 (openneuro:ds003039/1.0.0) for a variant only.

Where the parameters come from. "Criterion" is the criterion of gpm-cz-pattern-all-conditions or
stride-time-terrain in claims/jacobsen-2022-mobile.yaml, which cites the Methods and the authors'
code. "Code" is github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1.

- 250 Hz, FIR 0.2 to 60 Hz (orders 4126 and 56), channel rejection (5 s, 0.8, 4), ASR (cut-off 20,
  calibrated on standing), zapline at 50 Hz, spherical interpolation, full-rank average reference,
  ICA on 1-s epochs after a 1 Hz high-pass, 350 microvolts and 3 SD, IClabel eye > 0.9, wavelets of
  2 to 60 Hz with FWHM log2(f) at 1 Hz, 100 points per stride, dB to standing: criterion.
- Data span, from 60 s before start_restEEG to the last event: code (task_prep_ICA.m).
- ASR window 0.5 s, step half a window, at most 66% of dimensions: defaults of clean_rawdata 2.3.
- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 40% broken time):
  defaults of clean_rawdata 2.3.

Substitutions, as the MATLAB tools cannot run here: extended Infomax by Picard for AMICA (both are
maximum-likelihood ICA; only eye components are removed), ONNX IClabel (same network), an own
zapline with 150-s chunks for zapline plus, and a spherical head for the dipole fits of pipelines C
and D.
"""
import io
import json
import re
import urllib.request
import warnings
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import fft as sfft
from scipy import signal

DATASET = "ds003039"
VERSION = "1.0.2"
EARLIER = "1.0.0"
CODE_URL = "https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1/"
BST_URL = ("https://raw.githubusercontent.com/brainstorm-tools/brainstorm3/"
           "c7a8356442d100f2986785a2685c1de263cd7f78/defaults/anatomy/ICBM152/tess_cortex_pial_low.mat")

CONDITIONS = {"ST even": "easy", "DT even": "easy_button", "ST uneven": "difficult",
              "DT uneven": "difficult_button"}
CONDS = list(CONDITIONS)
ORDER = ["RightHS", "LeftTO", "LeftHS", "RightTO", "RightHS"]
# sub-018 of 1.0.2 names its gait events differently (IC = initial contact, TO = toe-off)
ALIASES = {"IC_Right": "RightHS", "IC_Left": "LeftHS", "TO_Right": "RightTO", "TO_Left": "LeftTO"}
FREQS = np.arange(2, 61, 2)
FS = 250
LATERAL = ("Fp1 Fp2 Fpz AF7 AF8 F7 F8 F9 F10 FT7 FT8 FT9 FT10 T7 T8 TP7 TP8 TP9 TP10 P7 P8 P9 P10 "
           "PO7 PO8 PO9 PO10 O1 Oz O2 I1 I2").split()
NECK_L, NECK_R = ["PO9", "PO7", "O1", "I1"], ["PO10", "PO8", "O2", "I2"]
RHS_PNTS, LHS_PNTS = np.arange(0, 18), np.arange(49, 68)  # points 1 to 18 and 50 to 68


# ---------------------------------------------------------------- reading
def get(url, start=None, stop=None):
    headers = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
                data = r.read()
            if start is None or len(data) == stop - start:
                return data
        except OSError:
            if attempt == 4:
                raise
    raise OSError(f"short read of {url}")


def list_files(tag):
    query = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
             % (DATASET, tag))
    request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     data=json.dumps({"query": query}).encode(),
                                     headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def recording(files, subject, kind):
    """The file of a subject that ends in `kind`, such as events.tsv or eeg.fdt."""
    return next(f for name, f in files.items() if name.startswith(subject + "/") and name.endswith(kind))


def read_table(entry):
    return pd.read_csv(io.BytesIO(get(entry["urls"][0])), sep="\t")


def read_events(entry):
    d = read_table(entry)
    d["name"] = d["value"].replace(ALIASES)
    return d


def bounds(events, name):
    return (events.onset[events["name"] == "start_" + name].iloc[0],
            events.onset[events["name"] == "end_" + name].iloc[-1])


def strides(events):
    """Every interval between successive right heel strikes within each walking condition, with the
    time limits (0.5 to 1.5 s) and the event order of the criterion, and the code's looser check."""
    rows, name, t = [], events["name"].to_numpy(), events.onset.to_numpy()
    for cond, key in CONDITIONS.items():
        a, b = bounds(events, key)
        hs = np.flatnonzero((name == "RightHS") & (t >= a) & (t <= b))
        for i, j in zip(hs[:-1], hs[1:]):
            seq = [n for n in name[i:j + 1] if n in ORDER]
            dt = t[j] - t[i]
            rows.append({"cond": cond, "start": t[i], "stop": t[j], "dt": dt, "time_ok": 0.5 <= dt <= 1.5,
                         "order_ok": seq == ORDER,
                         "code_ok": 0.5 <= dt * FS and dt <= 1.5 and set(ORDER) <= set(seq)})
    d = pd.DataFrame(rows)
    d["plausible"] = d.time_ok & d.order_ok
    return d


def load_eeg(fdt, n_chan, start, stop, streams=4):
    """64 EEG channels, start to stop in seconds at 500 Hz, by range requests into memory."""
    a, b = int(round(start * 500)), int(round(stop * 500))
    step, edges = 4 * n_chan, np.linspace(a, b, streams + 1).astype(int)
    with ThreadPoolExecutor(streams) as pool:
        parts = pool.map(lambda k: np.frombuffer(get(fdt["urls"][0], edges[k] * step, edges[k + 1] * step),
                                                 "<f4").reshape(-1, n_chan)[:, :64].copy(), range(streams))
    return np.concatenate(list(parts)).T


# ---------------------------------------------------------------- preprocessing
def fir(x, order, cutoff, kind):
    h = signal.firwin(order + 1, cutoff, window="hamming", pass_zero=(kind == "low"), fs=FS)
    pad = order // 2
    ext = np.concatenate([np.repeat(x[:, :1], pad, 1), x, np.repeat(x[:, -1:], pad, 1)], axis=1)
    return signal.oaconvolve(ext, h[None].astype(np.float32), mode="valid", axes=1).astype(np.float32)


def highpass(x, passband):
    """EEGLAB's pop_eegfiltnew: cut-off half the transition band below the passband edge."""
    order, cutoff = {0.2: (4126, 0.1), 1: (826, 0.5), 2: (414, 1.0)}[passband]
    return fir(x, order, cutoff, "high")


def spline(pos_from, pos_to):
    from mne.channels.interpolation import _make_interpolation_matrix
    return _make_interpolation_matrix(pos_from, pos_to, alpha=1e-5)


def bad_channels(x, pos, rng):
    """clean_rawdata 2.3: flat for 5 s, RANSAC correlation below 0.8, line noise above 4 SD."""
    flat = np.array([max((len(m) for m in re.findall(b"\x01+", (np.abs(np.diff(c)) < 20 * np.finfo(np.float32).eps)
                                                    .astype(np.uint8).tobytes())), default=0) > 5 * FS for c in x])
    h = signal.firwin2(101, [0, 90 / FS, 100 / FS, 1], [1, 1, 0, 0])
    low = signal.oaconvolve(x, np.convolve(h, h[::-1])[None].astype(np.float32), mode="same", axes=1)
    mad = lambda a: np.median(np.abs(a - np.median(a, -1, keepdims=True)), -1)
    noise = mad(x - low) / np.maximum(mad(low), 1e-12)
    z = (noise - np.median(noise)) / (1.4826 * np.median(np.abs(noise - np.median(noise))))
    n, size, win = len(x), int(round(0.25 * len(x))), 5 * FS
    projectors = np.zeros((50, n, n), np.float32)
    for k in range(50):
        pick = rng.choice(n, size, replace=False)
        projectors[k][:, pick] = spline(pos[pick], pos)
    n_win = low.shape[1] // win
    flagged = np.zeros((n, n_win), bool)
    for w in range(n_win):
        s = low[:, w * win:(w + 1) * win]
        guess = np.sort(projectors @ s, axis=0)[24]
        r = (s * guess).sum(1) / np.sqrt((s ** 2).sum(1) * (guess ** 2).sum(1) + 1e-20)
        flagged[:, w] = r < 0.8
    return flat | (flagged.mean(1) > 0.4) | (z > 4)


def asr(x, calibration, cutoff=20):
    """Artifact subspace reconstruction (clean_asr 2.3), calibrated on the standing baseline."""
    from asrpy import asr_calibrate
    from asrpy.asr import yulewalk_filter
    m, t = asr_calibrate(calibration.astype(float), FS, cutoff=cutoff)
    c, n = x.shape
    win, look, step = FS // 2, FS // 4, FS // 4
    ext = np.concatenate([x, 2 * x[:, -1:] - x[:, -2:-2 - look, -1]], axis=1).astype(float)
    filtered = yulewalk_filter(ext, FS)[0]
    out, floor = x.copy(), np.arange(c) + 1 < c - round(0.66 * c)
    last, last_trivial, begin, changed = np.eye(c), True, 0, 0
    for end in range(step, n + step, step):
        end = min(end, n)
        if end <= begin:
            break
        seg = filtered[:, max(0, end + look - win):end + look]
        d, v = np.linalg.eigh(seg @ seg.T / seg.shape[1])
        keep = (d < ((t @ v) ** 2).sum(0)) | floor
        trivial = keep.all()
        r = np.eye(c) if trivial else m @ np.linalg.pinv(keep[:, None] * (v.T @ m)) @ v.T
        if not (trivial and last_trivial):
            blend = (1 - np.cos(np.pi * np.arange(1, end - begin + 1) / (end - begin))) / 2
            out[:, begin:end] = blend * (r @ x[:, begin:end]) + (1 - blend) * (last @ x[:, begin:end])
            changed += end - begin
        begin, last, last_trivial = end, r, trivial
    return out, changed / n


def zapline(x, line=50, chunk=150):
    """Line-noise removal after zapline plus: in each chunk, spatial filters (DSS) that maximise
    power at 50 Hz in what a one-period smoother leaves; components beyond 3 SD of the scores are
    removed (at least 1, at most a fifth)."""
    out, edges = x.copy(), np.linspace(0, x.shape[1], max(1, x.shape[1] // (chunk * FS)) + 1).astype(int)
    period, removed = FS // line, []
    for a, b in zip(edges[:-1], edges[1:]):
        s = x[:, a:b].astype(float)
        smooth = signal.oaconvolve(np.pad(s, ((0, 0), (period // 2, period // 2)), "edge"),
                                   np.ones((1, period)) / period, "valid", axes=1)
        res = s - smooth
        spectrum = sfft.rfft(res, axis=1)
        f = sfft.rfftfreq(res.shape[1], 1 / FS)
        narrow = sfft.irfft(spectrum * (np.abs(f - line) < 0.25), res.shape[1], axis=1)
        d, v = np.linalg.eigh(res @ res.T)
        good = d > d.max() * 1e-9
        white = v[:, good] / np.sqrt(d[good])
        score, u = np.linalg.eigh(white.T @ (narrow @ narrow.T) @ white)
        score, w = score[::-1], (white @ u)[:, ::-1]
        n = 0
        while n < len(x) // 5 and score[n] > score[n:].mean() + 3 * score[n:].std():
            n += 1
        n = max(n, 1)
        noise = w[:, :n].T @ res
        out[:, a:b] = smooth + res - (res @ noise.T) @ np.linalg.inv(noise @ noise.T) @ noise
        removed.append(n)
    return out, removed


def average_reference(x):
    """fullRankAveRef 0.10: the (zero) online reference counts as a channel in the mean."""
    return x - x.sum(0, keepdims=True) / (len(x) + 1)


def joint_probability(e):
    """EEGLAB's jointprob: minus the summed log density (1000 bins) of an epoch, as z over epochs."""
    lo, hi = e.min(), e.max()
    idx = np.minimum(((e - lo) / (hi - lo) * 1000).astype(int), 999)
    p = np.bincount(idx.ravel(), minlength=1000) / idx.size
    j = -np.log(p[idx]).sum(1)
    return (j - j.mean()) / j.std(ddof=1)


def decompose(x, n_comp, passband, labels):
    """ICA on clean 1-s epochs of a high-passed copy; returns unmixing, maps and IClabel output."""
    import mne
    from mne_icalabel.iclabel import get_iclabel_features, run_iclabel
    mne.set_log_level("ERROR")
    h = highpass(x, passband)
    n_ep = h.shape[1] // FS
    e = h[:, :n_ep * FS].reshape(len(h), n_ep, FS)
    small = (np.abs(e) <= 350).all(axis=(0, 2))
    e = e[:, small]
    local = np.array([joint_probability(c) for c in e])
    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    ok = (np.abs(local) <= 3).all(0) & (np.abs(glob) <= 3)
    train = e[:, ok].reshape(len(h), -1)
    info = mne.create_info(labels, FS, "eeg")
    info.set_montage("standard_1005")
    ica = mne.preprocessing.ICA(n_comp, method="picard", max_iter=500,
                                fit_params=dict(ortho=False, extended=True, tol=1e-4, w_init=np.eye(n_comp)))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ica.fit(mne.io.RawArray(train * 1e-6, info))
        raw = mne.io.RawArray(x * 1e-6, info).set_eeg_reference("average")
        proba = run_iclabel(*get_iclabel_features(raw, ica), backend="onnx")
    unmix = ica.unmixing_matrix_ @ ica.pca_components_[:n_comp] / ica.pre_whitener_.T
    return {"unmix": unmix, "maps": np.linalg.pinv(unmix), "proba": proba, "n_iter": ica.n_iter_,
            "epochs": n_ep, "epochs_used": int(ok.sum())}


# ---------------------------------------------------------------- time-frequency
def wavelets(n):
    """Transforms of Brainstorm's complex Morlet wavelets, central frequency 1 Hz, FWHM log2(f) s."""
    t = np.fft.fftfreq(n, 1 / n) / FS
    sigma = np.log2(FREQS) / FREQS / np.sqrt(8 * np.log(2))
    w = np.exp(-t ** 2 / (2 * sigma[:, None] ** 2)) * np.exp(2j * np.pi * FREQS[:, None] * t)
    return sfft.fft(w / np.abs(w).sum(1, keepdims=True), axis=1).astype(np.complex64)


def magnitude(x, w):
    """Channels in chunks: |TF| of one channel (frequencies by samples)."""
    n = w.shape[1]
    return np.abs(sfft.ifft(sfft.fft(x.astype(np.complex64), n) * w, axis=1))[:, :len(x)]


def gait_ersp(x, t0, stand, segments, st, rules, plaus):
    """Mean |TF| per condition over the kept strides, and over standing.

    x: 64 by samples from time t0. rules: name -> (threshold, margin in s, stride column of st).
    Returns for each rule the dB change to standing, per condition and for all strides together, as
    points by channels by frequencies, and the numbers of strides kept. The code's average with
    rows of zeros is the same map lowered by 20 log10(kept / detected)."""
    x = x - x.mean(0, keepdims=True)
    peak = plaus  # maximum absolute amplitude per sample before the mean is subtracted
    ix = lambda t: int(round((t - t0) * FS))
    a, b = ix(stand[0]), ix(stand[1])
    n_sfft = sfft.next_fast_len(b - a + 2 * FS)
    ws = wavelets(n_sfft)
    names = list(rules)

    def bad(thr, margin):
        flag = peak > thr
        return np.convolve(flag, np.ones(2 * int(margin * FS) + 1), "same") > 0.5 if margin else flag
    masks = {r: bad(*rules[r][:2]) for r in names}
    stand_w = np.array([~masks[r][a + 10:b - 10] for r in names], np.float32)
    rest = np.zeros((len(names), len(x), len(FREQS)))
    for c in range(len(x)):
        m = magnitude(x[c, a:b], ws)[:, 10:b - a - 10]
        rest[:, c] = (stand_w @ m.T) / stand_w.sum(1, keepdims=True)
    total = np.zeros((len(names), len(CONDS), 100, len(x), len(FREQS)))
    count = np.zeros((len(names), len(CONDS)), int)
    for k, cond in enumerate(CONDS):
        s = st[st.cond == cond]
        lo, hi = ix(segments[cond][0]) - FS, ix(segments[cond][1]) + FS
        e0 = np.array([ix(v) for v in s.start]) - lo
        length = np.array([ix(v) for v in s.stop]) - lo - e0
        cum = {r: np.concatenate([[0], np.cumsum(masks[r][lo:hi])]) for r in names}
        keep = np.array([s[rules[r][2]].to_numpy() & (cum[r][e0 + length] - cum[r][e0] == 0) for r in names])
        count[:, k] = keep.sum(1)
        used = keep.any(0)
        if not used.any():
            continue
        pos = e0[used, None] + np.arange(100) * length[used, None] / 100
        i0 = pos.astype(int)
        frac, weight = (pos - i0).astype(np.float32), keep[:, used].astype(np.float32)
        w = wavelets(sfft.next_fast_len(hi - lo + 2 * FS))
        for c in range(len(x)):
            m = magnitude(x[c, lo:hi], w)
            for f in range(len(FREQS)):
                mf = m[f]
                total[:, k, :, c, f] = weight @ (mf[i0] * (1 - frac) + mf[i0 + 1] * frac)
    out = {}
    for r, name in enumerate(names):
        with np.errstate(divide="ignore", invalid="ignore"):
            db = 20 * np.log10(total[r] / count[r][:, None, None, None] / rest[r])
            all_ = 20 * np.log10(total[r].sum(0) / count[r].sum() / rest[r])
        out[name] = {"cond": db.astype(np.float32), "all": all_.astype(np.float32), "kept": count[r]}
    return out


def process(job):
    """The whole chain for one recording; only small arrays come back."""
    import time

    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        t_start = time.time()
        ev, labels, pos = job["events"], job["labels"], job["pos"]
        stand = bounds(ev, "standing")
        seg = {c: bounds(ev, k) for c, k in CONDITIONS.items()}
        t0 = ev.onset[ev["name"] == "start_restEEG"].iloc[0] - 60
        end = min(ev.onset.max(), job["duration"] - 0.1)
        x = load_eeg(job["fdt"], job["n_chan"], t0, end)
        t_read = time.time() - t_start
        x = signal.resample_poly(x - x[:, :1], 1, 2, axis=1).astype(np.float32)
        x = fir(highpass(x, 0.2), 56, 67.5, "low")
        bads = [bad_channels(x, pos, np.random.default_rng(s)) for s in job["seeds"]]
        out = {"bads": [[labels[i] for i in np.flatnonzero(b)] for b in bads], "t_read": t_read,
               "strides": job["strides"], "versions": {}}
        done = {}
        for k, bad in enumerate(bads):
            if k and not job.get("reseed", False):
                break
            key = bad.tobytes()
            if key in done:
                out.setdefault("reseeded", {})[k] = done[key]
                continue
            res = after_channels(x, bad, job, stand, seg, t0, labels, pos, full=(k == 0))
            done[key] = None if k == 0 else res["versions"]["main"]["350"]
            if k == 0:
                out.update(res)
            else:
                out.setdefault("reseeded", {})[k] = done[key]
        out["seconds"] = time.time() - t_start
        return out


def after_channels(x, bad, job, stand, seg, t0, labels, pos, full):
    good = ~bad
    n_comp = 64 - int(bad.sum()) - 1
    fill = spline(pos[good], pos[bad]) if bad.any() else None

    def finish(y):
        z = np.empty((64, y.shape[1]), np.float32)
        z[good] = y
        if bad.any():
            z[bad] = fill @ y
        return average_reference(z)
    peak = lambda y: np.abs(y).max(0)
    st = job["strides"]
    out = {"versions": {}, "n_bad": int(bad.sum())}
    a, b = int((stand[0] - t0) * FS), int((stand[1] - t0) * FS)
    y, out["asr_changed"] = asr(x[good], x[good][:, a:b])
    zap, out["zap_removed"] = zapline(y)
    ref = {"zap": finish(zap)}
    main_rules = {"350": (350, 0, "plausible"), "300+-1s": (300, 1, "code_ok")}
    ica = decompose(ref["zap"], n_comp, 1, labels)
    eye = ica["proba"][:, 2] > 0.9

    def clean(data, dec, drop):
        return (dec["maps"][:, ~drop] @ (dec["unmix"][~drop] @ data)).astype(np.float32)
    z = clean(ref["zap"], ica, eye)
    out["versions"]["main"] = gait_ersp(z, t0, stand, seg, st, main_rules, peak(z))
    if not full:
        return out
    out["ica"] = {k: v for k, v in ica.items()}
    out["eye"] = eye
    one = {"350": (350, 0, "plausible")}
    p = ica["proba"]
    for name, drop in {"A": p[:, 0] < 0.7, "B": (p[:, 2] >= 0.9) | (p[:, 1] >= 0.9)}.items():
        z = clean(ref["zap"], ica, drop)
        out["versions"][name] = gait_ersp(z, t0, stand, seg, st, one, peak(z))
    if job.get("keep_sources", True):
        span = {"stand": stand, **seg}
        act = ica["unmix"] @ ref["zap"]
        out["sources"] = {k: act[:, int((v[0] - t0 - 1) * FS):int((v[1] - t0 + 1) * FS)].astype(np.float32)
                          for k, v in span.items()}
        out["t_sources"] = {k: v[0] - 1 for k, v in span.items()}
        out["features"] = component_features(act, st, t0)
    dec = decompose(ref["zap"], n_comp, 2, labels)
    drop = dec["proba"][:, 2] > 0.9
    z = clean(ref["zap"], dec, drop)
    out["versions"]["hp2"] = gait_ersp(z, t0, stand, seg, st, one, peak(z))
    plain = finish(y)
    dec = decompose(plain, n_comp, 2, labels)
    drop = dec["proba"][:, 2] > 0.9
    z = clean(plain, dec, drop)
    out["versions"]["nozap"] = gait_ersp(z, t0, stand, seg, st, main_rules, peak(z))
    out["code_components"] = (n_comp, int(drop.sum()))
    raw = finish(x[good])
    out["versions"]["raw"] = gait_ersp(raw, t0, stand, seg, st, {
        "350": (350, 0, "plausible"), "600": (600, 0, "plausible"), "600+-1s": (600, 1, "code_ok")}, peak(raw))
    return out


def component_features(act, st, t0):
    """Per component, for the clustering of pipelines C and D: gait ERP (0 to 1.2 s after RHS, epoch
    mean subtracted, 3 to 25 Hz) and log spectrum from 3 to 25 Hz (supplement, section 1.3)."""
    sos = signal.butter(4, [3, 25], "band", fs=FS, output="sos")
    s = st[st.order_ok]
    first = np.array([int(round((v - t0) * FS)) for v in s.start])
    n = int(1.2 * FS)
    first = first[first + n < act.shape[1]]
    e = np.stack([act[:, i:i + n] for i in first], 1)
    e = e - e.mean(2, keepdims=True)
    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    local = np.array([joint_probability(c) for c in e])
    e = e[:, (np.abs(glob) <= 3) & (np.abs(local) <= 3).all(0)] if (
        ((np.abs(glob) <= 3) & (np.abs(local) <= 3).all(0)).sum() > 20) else e[:, np.abs(glob) <= 3]
    erp = signal.sosfiltfilt(sos, e.mean(1), axis=1)[:, ::3]
    f, p = signal.welch(e, FS, nperseg=n, axis=2)
    keep = (f >= 3) & (f <= 25)
    return {"erp": erp, "spec": 10 * np.log10(p.mean(1)[:, keep]), "epochs": e.shape[1]}


# ---------------------------------------------------------------- group measures
def spca(all_, conds):
    """Spectral PCA (specPCAdenoising.m): the first eigenvector of the frequency covariance, over
    channels, of the time-averaged ERSP of all conditions is removed from every map."""
    d, v = np.linalg.eigh(np.cov(all_.mean(0), rowvar=False))
    first = v[:, [np.argmax(d)]]
    strip = lambda m: m - (m @ first) @ first.T
    return strip(all_), np.array([strip(m) for m in conds])


def gpm(ersp):
    return ersp - ersp.mean(axis=-3, keepdims=True)


def footprint(ersp, labels):
    """Features B to F of the footprint code (gaitEEGfootprint_lite); ersp points x chan x freq."""
    ix = lambda names: [labels.index(n) for n in names]
    lat = np.isin(np.arange(64), ix(LATERAL))
    r = np.corrcoef(ersp.mean(1).T)[np.triu_indices(ersp.shape[2], 1)]
    b = np.tanh(np.arctanh(np.clip(r, -1 + 1e-12, 1 - 1e-12)).mean()) ** 2
    plus = np.where(ersp < 0, np.nan, ersp)
    c = np.nanmean(plus[:, lat]) / np.nanmean(plus[:, ~lat])
    part = lambda p, n: np.nansum(plus[np.ix_(p, ix(n))])
    d = (part(RHS_PNTS, NECK_L) + part(LHS_PNTS, NECK_R)) / (part(LHS_PNTS, NECK_L) + part(RHS_PNTS, NECK_R))
    double = ersp[np.concatenate([RHS_PNTS, LHS_PNTS])].sum()
    return np.array([b, c, d, double / (ersp.sum() - double), ersp.mean()])


def cluster_test(diff, rng, n_perm=4000, alpha=0.05):
    """Cluster-based permutation test of paired differences (units x freq x points): dependent-samples
    t, two-sided cluster-forming p 0.05, maximum summed t, sign flips, two-sided p (criterion of
    gpm-terrain-effect). Returns the t map and the clusters, smallest p first."""
    from scipy import ndimage, stats
    n = len(diff)
    crit = stats.t.ppf(1 - alpha / 2, n - 1)
    flat = diff.reshape(n, -1).astype(np.float64)
    ss = (flat ** 2).sum(0)

    def tmaps(signs):
        m = signs @ flat / n
        return m / np.sqrt((ss / n - m ** 2) / (n - 1))

    def sums(tm):
        res = []
        for sgn in (1, -1):
            lab, k = ndimage.label(sgn * tm > crit)
            res.append((lab, ndimage.sum(tm, lab, np.arange(1, k + 1)) if k else np.zeros(0)))
        return res
    t = tmaps(np.ones((1, n)))[0].reshape(diff.shape[1:])
    signs = rng.choice([-1.0, 1.0], size=(n_perm, n))
    null = np.zeros((n_perm, 2))
    for start in range(0, n_perm, 500):
        for k, tm in enumerate(tmaps(signs[start:start + 500])):
            (_, up), (_, down) = sums(tm.reshape(diff.shape[1:]))
            null[start + k] = up.max(initial=0), down.min(initial=0)
    out = []
    for side, (lab, values) in enumerate(sums(t)):
        for k, v in enumerate(values):
            hits = (null[:, 0] >= v).sum() if side == 0 else (null[:, 1] <= v).sum()
            out.append({"p": min(1.0, 2 * (hits + 1) / (n_perm + 1)), "sum_t": v, "mask": lab == k + 1})
    return t, sorted(out, key=lambda c: (c["p"], -abs(c["sum_t"])))


def rm_anova(table):
    """2 x 2 repeated measures ANOVA from participants x [ST even, DT even, ST uneven, DT uneven].
    With two levels per factor each effect is a paired t-test, F = t squared."""
    from scipy import stats
    y = np.asarray(table, float)
    n = len(y)
    out = {}
    for name, w in {"terrain": [.5, .5, -.5, -.5], "task": [.5, -.5, .5, -.5],
                    "interaction": [1, -1, -1, 1]}.items():
        d = y @ np.array(w)
        t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
        out[name] = {"F": t ** 2, "df": n - 1, "p": 2 * stats.t.sf(abs(t), n - 1),
                     "eta2p": t ** 2 / (t ** 2 + n - 1), "d": d.mean() / d.std(ddof=1)}
    return pd.DataFrame(out).T
E
cd $TMPDIR; . v/bin/activate; uv pip install -q asrpy; cat > dev1.py <<'E'
import sys,time,pickle,resource,numpy as np
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g, json
F=g.list_files("1.0.2")
s=sys.argv[1]; 
e=g.read_table(g.recording(F,s,"electrodes.tsv")).iloc[:64]
ev=g.read_events(g.recording(F,s,"events.tsv")); js=json.loads(g.get(g.recording(F,s,"eeg.json")["urls"][0]))
nch=js["EEGChannelCount"]+js["MiscChannelCount"]; print(nch)
fd=g.recording(F,s,"eeg.fdt"); 
p=e[["x","y","z"]].to_numpy(float);p/=np.linalg.norm(p,axis=1,keepdims=True)
import cProfile,pstats
job=dict(events=ev,labels=list(e.name),pos=p,fdt=fd,n_chan=nch,duration=js["RecordingDuration"],strides=g.strides(ev),seeds=[1,2,3,4,5])
pr=cProfile.Profile();pr.enable();r=g.process(job);pr.disable()
pickle.dump(r,open(f"r_{s}.pkl","wb"))
pstats.Stats(pr).sort_stats("cumtime").print_stats(35)
print(r["seconds"],r["t_read"],r["bads"],r["asr_changed"],r["zap_removed"],r["eye"].sum(),r["ica"]["n_iter"],r["ica"]["epochs"],r["ica"]["epochs_used"],r["code_components"])
for v in r["versions"]:
    for q in r["versions"][v]: print(v,q,r["versions"][v][q]["kept"])
print("GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
timeout 900 python dev1.py sub-001 2>&1 | tail -70
```

```
67
Traceback (most recent call last):
  File "/tmp/claude-1001/dev1.py", line 13, in <module>
    pr=cProfile.Profile();pr.enable();r=g.process(job);pr.disable()
                                        ^^^^^^^^^^^^^^
  File "entries/jacobsen-2022-mobile/gaiteeg.py", line 370, in process
    res = after_channels(x, bad, job, stand, seg, t0, labels, pos, full=(k == 0))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/jacobsen-2022-mobile/gaiteeg.py", line 395, in after_channels
    y, out["asr_changed"] = asr(x[good], x[good][:, a:b])
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/jacobsen-2022-mobile/gaiteeg.py", line 178, in asr
    m, t = asr_calibrate(calibration.astype(float), FS, cutoff=cutoff)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/asrpy/asr.py", line 459, in asr_calibrate
    mu[ichan], sig[ichan], alpha, beta = fit_eeg_distribution(
                                         ^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/asrpy/asr_utils.py", line 107, in fit_eeg_distribution
    rows = np.arange(0, int(np.round(n * max_width)))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/x\[:, -2:-2 - look, -1\]/x[:, -2:-2 - look:-1]/' entries/jacobsen-2022-mobile/gaiteeg.py
cd $TMPDIR; . v/bin/activate; date -u; uv pip install -q "numpy<2.4"; python -c "import numpy;print(numpy.__version__)"
(timeout 1200 python dev1.py sub-001 > d1.txt 2>&1 &  timeout 1200 python dev1.py sub-018 > d18.txt 2>&1 & wait); tail -62 d1.txt; tail -14 d18.txt; date -u
```

```
Wed Dec 30 00:40:16 UTC 2026
2.3.5
[0;93m2026-12-30 00:43:00.264158977 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
67
         21706598 function calls (21577420 primitive calls) in 513.817 seconds

   Ordered by: cumulative time
   List reduced from 9435 to 35 due to restriction <35>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        3    0.429    0.143  298.910   99.637 /tmp/claude-1001/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:634(__init__)
        3    0.000    0.000  269.197   89.732 <decorator-gen-261>:1(fit)
        3    0.004    0.001  269.197   89.732 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/preprocessing/ica.py:609(fit)
        3    0.000    0.000  266.102   88.701 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/preprocessing/ica.py:795(_fit_raw)
        3    0.002    0.001  265.976   88.659 /home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/contextlib.py:78(inner)
        3    0.065    0.022  265.967   88.656 /tmp/claude-1001/v/lib/python3.12/site-packages/mne/preprocessing/ica.py:906(_fit)
        3    0.392    0.131  256.227   85.409 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/solver.py:16(picard)
        3   61.398   20.466  255.509   85.170 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/_core_picard.py:13(core_picard)
        1  113.956  113.956  160.617  160.617 /tmp/claude-1001/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:383(run)
      246   57.549    0.234  140.794    0.572 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/_core_picard.py:195(_line_search)
[... 55 more lines not kept]
```

**Agent**

Reading is fast, at 1.4 s per recording. Three things need fixing: a slow ONNX session, sub-018's scale, and an ASR correction rate that looks high.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q numexpr; head -1 d18.txt; cat > t18.py <<'E'
import sys,numpy as np,json
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
F=g.list_files("1.0.2"); fd=g.recording(F,"sub-018","eeg.fdt")
def seg(n,a,b,fd=fd): 
    x=np.frombuffer(g.get(fd["urls"][0],a*500*n*4,b*500*n*4),"<f4").reshape(-1,n); return x
for n in (73,67):
    x=seg(n,1700,1710); d=np.diff(x,axis=0); print(n,"sd",np.round(x.std(0),1)[:12],"diff sd",np.round(d.std(0)[:12],2), "tail sd",x.std(0)[-9:].round(3))
for n in (73,):
  for a in (100,900,1700,1850,2200,2600,2800,3000,3200):
    x=seg(n,a,a+5); print(a,"median EEG sd",np.median(x.std(0)[:64]).round(2),"max",x.std(0)[:64].max().round(1),"acc sd",x.std(0)[64:].round(2),"nan",np.isnan(x).any())
fd1=g.recording(F,"sub-017","eeg.fdt")
for a in (1100,2000,2300):
    x=seg(67,a,a+5,fd1); print("017",a,np.median(x.std(0)[:64]).round(2),x.std(0)[:64].max().round(1),x.std(0)[64:].round(3))
print(json.loads(g.get(g.recording(F,"sub-018","eeg.json")["urls"][0])))
E
python t18.py
cat > tonnx.py <<'E'
import time,numpy as np,onnxruntime as ort,mne_icalabel.iclabel as ic,inspect,os
from mne_icalabel.iclabel import _onnx if False else network
E
python - <<'E'
import mne_icalabel,os,inspect,time,numpy as np
d=os.path.dirname(mne_icalabel.__file__); 
for r,_,f in os.walk(d):
    for x in f:
        if x.endswith((".onnx",".pt")) or "network" in r: print(r,x)
import mne_icalabel.iclabel.network as n; print(open(os.path.dirname(n.__file__)+"/onnx.py").read()[:2500])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > tasr.py <<'E'
import sys,numpy as np,json,time
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
from threadpoolctl import threadpool_limits
from scipy import signal
s=sys.argv[1]
with threadpool_limits(1):
    F=g.list_files("1.0.2"); ev=g.read_events(g.recording(F,s,"events.tsv"))
    e=g.read_table(g.recording(F,s,"electrodes.tsv")).iloc[:64]
    st=g.bounds(ev,"standing"); w=g.bounds(ev,"difficult")
    t0=st[0]-20; x=g.load_eeg(g.recording(F,s,"eeg.fdt"),67,t0,w[1]+5 if w[1]-t0<1000 else t0+900)
    x=signal.resample_poly(x-x[:,:1],1,2,axis=1).astype(np.float32); x=g.fir(g.highpass(x,.2),56,67.5,"low")
    a,b=5000,65000
    from asrpy import asr_calibrate
    from asrpy.asr import yulewalk_filter
    m,t=asr_calibrate(x[:,a:b].astype(float),250,cutoff=20)
    y=yulewalk_filter(x.astype(float),250)[0]
    d,v=np.linalg.eigh(m); print("eig M",d[:3],d[-3:]); print("T row norms",np.linalg.norm(t,axis=1)[[0,1,-2,-1]])
    # ratio of each window's component power to threshold
    for nm,lo in (("stand",a),("walk",x.shape[1]-60000)):
        r=[];k=[]
        for i in range(lo,lo+50000,500):
            q=y[:,i:i+125]; D,V=np.linalg.eigh(q@q.T/125); th=((t@V)**2).sum(0); r.append((D/th).max()); k.append((D>=th).sum())
        print(nm,"max D/th quantiles",np.quantile(r,[.1,.5,.9]).round(2),"n removed",np.quantile(k,[.1,.5,.9]))
    z,c=g.asr(x,x[:,a:b]); print("changed",c)
    for nm,lo in (("stand",a),("walk",x.shape[1]-60000)):
        print(nm,"sd before",np.median(x[:,lo:lo+50000].std(1)).round(1),"after",np.median(z[:,lo:lo+50000].std(1)).round(1), "diff sd",np.median((x-z)[:,lo:lo+50000].std(1)).round(1), "frac samples altered >1uV", (np.abs(x-z)[:,lo:lo+50000]>1).any(0).mean().round(2))
E
(python tasr.py sub-001 & python tasr.py sub-010 & wait)
```

```
67
73 sd [34.8 12.6 14.3 15.5 18.2 20.4  5.6 15.4 21.4 18.8 13.9 11.5] diff sd [6.19 1.62 3.79 2.35 2.76 2.43 1.02 1.56 9.59 8.1  2.44 1.29] tail sd [8.305 6.292 5.047 1.942 2.234 2.656 2.428 2.353 3.076]
67 sd [3429.6 3429.7 3429.7 3427.3 3427.8 3428.1 3430.5 3430.  3429.7 3427.3
 3427.9 3428.1] diff sd [5099.67 5101.1  5101.26 5095.57 5094.05 5095.47 5100.75 5101.43 5101.26
 5096.28 5095.33 5095.35] tail sd [3427.796 3426.57  3428.249 3429.627 3430.992 3429.362 3427.617 3426.478
 3428.256]
100 median EEG sd 16.6 max 58.2 acc sd [ 60.96  59.07  65.2  320.46 209.35 243.4  284.04 304.17 244.13] nan False
900 median EEG sd 34.48 max 93.1 acc sd [75.83 44.75 14.65 21.41 19.94  9.34 10.28  6.63  4.98] nan False
1700 median EEG sd 13.14 max 21.0 acc sd [9.12 5.98 4.97 1.94 2.22 2.73 2.42 2.31 3.09] nan False
1850 median EEG sd 13.29 max 38.5 acc sd [10.15  7.55  4.79  1.94  2.06  2.93  2.27  2.19  3.07] nan False
2200 median EEG sd 24.28 max 211.5 acc sd [115.08  99.89 267.06 661.67 383.67 771.6  606.22 397.36 540.69] nan False
2600 median EEG sd 22.39 max 68.8 acc sd [ 81.39 119.69 270.43 642.17 434.96 737.68 641.38 386.   597.86] nan False
2800 median EEG sd 18.76 max 50.9 acc sd [ 88.41 102.23 244.27 626.13 368.65 603.86 618.7  403.19 460.45] nan False
3000 median EEG sd 31.56 max 85.4 acc sd [131.71 116.95 329.68 656.55 468.91 656.23 616.82 398.28 454.46] nan False
3200 median EEG sd 33.62 max 70.9 acc sd [113.2   38.81  30.89   2.79   7.82   3.44   2.83   4.17   3.42] nan False
017 1100 16.06 32.7 [7.286 5.449 3.705]
017 2000 40.83 124.1 [ 85.201 123.339 334.066]
017 2300 43.58 327.0 [113.805 155.388 347.018]
{'InstitutionAddress': 'Ammerlaender Heerstr. 114-118, 26129 Oldenburg, Germany', 'InstitutionName': 'University of Oldenburg', 'InstitutionalDepartmentName': 'Department of Psychology', 'PowerLineFrequency': 50, 'ManufacturersModelName': 'LiveAmp', 'TaskName': 'neurCorrYoung', 'EEGChannelCount': 64, 'MiscChannelCount': 3, 'EEGReference': 'common', 'RecordingTy
[... 49 more lines not kept]
```

```
eig M [1.15752991 1.46319727 1.57193505] [ 34.10200644  54.62535706 104.89546491]
T row norms [  3.53057146   4.12947551 181.24094502 463.62382719]
stand max D/th quantiles [0.07 0.14 0.56] n removed [0. 0. 0.]
walk max D/th quantiles [0.25 0.49 2.42] n removed [0. 0. 1.]
changed 0.5311728395061729
stand sd before 13.8 after 13.0 diff sd 4.6 frac samples altered >1uV 0.1
walk sd before 21.1 after 16.6 diff sd 9.5 frac samples altered >1uV 0.34
eig M [0.43534461 0.77690142 0.8783363 ] [24.19300235 41.86780598 62.89112189]
T row norms [  1.35876056   2.33516547 122.10605884 318.62018343]
stand max D/th quantiles [0.08 0.13 1.55] n removed [0. 0. 1.]
walk max D/th quantiles [ 1.56  7.42 71.91] n removed [1.  2.  7.1]
changed 0.7577866666666667
stand sd before 11.9 after 10.2 diff sd 4.4 frac samples altered >1uV 0.14
walk sd before 29.1 after 15.3 diff sd 25.6 frac samples altered >1uV 0.97
Shell cwd was reset to
```

**Agent**

ASR behaves sensibly, and sub-018 is really a 73-channel file. Next I'll speed up the ICA and IClabel steps with a single-threaded ONNX session and warm starts for the repeated decompositions.

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
a=s.index("def decompose("); b=s.index("# ---------------------------------------------------------------- time-frequency")
new='''def iclabel(raw, ica):
    """The IClabel network (ONNX copy in mne-icalabel) in a single-threaded session."""
    from importlib.resources import files

    import onnxruntime as ort
    from mne_icalabel.iclabel import get_iclabel_features
    from mne_icalabel.iclabel.network.onnx import _format_input_for_onnx
    from mne_icalabel.iclabel.network.utils import _format_input
    options = ort.SessionOptions()
    options.intra_op_num_threads = options.inter_op_num_threads = 1
    options.log_severity_level = 3
    net = ort.InferenceSession(files("mne_icalabel.iclabel.network") / "assets" / "ICLabelNet.onnx", options)
    topo, psd, auto = _format_input_for_onnx(*_format_input(*get_iclabel_features(raw, ica)))
    return net.run(None, {"topo": topo, "psds": psd, "autocorr": auto})[0]


def warm_start(unmix, back):
    """An earlier unmixing matrix expressed in a new whitened space (components by dimensions)."""
    from scipy.linalg import null_space, qr
    w = unmix @ back
    n = back.shape[1]
    w = w / np.linalg.norm(w, axis=1, keepdims=True)
    if len(w) > n:
        w = w[np.sort(qr(w.T, pivoting=True)[2][:n])]
    return np.concatenate([w, null_space(w).T]) if len(w) < n else w


def decompose(x, n_comp, passband, labels, start=None):
    """ICA on clean 1-s epochs of a high-passed copy; returns unmixing, maps and IClabel output.
    `start` is an unmixing matrix to begin from, which saves iterations; without it the ICA begins
    at the whitened axes, so nothing here is random."""
    import mne
    from picard import picard
    mne.set_log_level("ERROR")
    h = highpass(x, passband)
    n_ep = h.shape[1] // FS
    e = h[:, :n_ep * FS].reshape(len(h), n_ep, FS)
    e = e[:, (np.abs(e) <= 350).all(axis=(0, 2))]
    local = np.array([joint_probability(c) for c in e])
    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    ok = (np.abs(local) <= 3).all(0) & (np.abs(glob) <= 3)
    train = e[:, ok].reshape(len(h), -1).astype(float)
    train -= train.mean(1, keepdims=True)
    d, v = np.linalg.eigh(train @ train.T / train.shape[1])
    d, v = d[::-1][:n_comp], v[:, ::-1][:, :n_comp]
    white, back = (v / np.sqrt(d)).T, v * np.sqrt(d)
    w0 = np.eye(n_comp) if start is None else warm_start(start, back)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        _, w, _, n_iter = picard(white @ train, whiten=False, centering=False, ortho=False, extended=True,
                                 w_init=w0, max_iter=300, tol=1e-3, return_n_iter=True)
        unmix = w @ white
        unmix /= (unmix @ train).std(1, keepdims=True)
        # an mne ICA object with this solution, for the IClabel features
        info = mne.create_info(labels, FS, "eeg")
        info.set_montage("standard_1005")
        raw = mne.io.RawArray(x * 1e-6, info).set_eeg_reference("average")
        ica = mne.preprocessing.ICA(n_comp, method="picard", max_iter=1,
                                    fit_params=dict(ortho=False, extended=True, w_init=np.eye(n_comp)))
        ica.fit(mne.io.RawArray(train[:, :60 * FS] * 1e-6, info))
        ica.pca_components_ = np.linalg.svd(back, full_matrices=False)[0].T
        ica.n_components_ = n_comp
        ica.pre_whitener_ = np.ones_like(ica.pre_whitener_)
        ica.pca_mean_ = np.zeros(ica.pca_components_.shape[1])
        ica.unmixing_matrix_ = unmix * 1e6 @ ica.pca_components_.T
        ica.mixing_matrix_ = np.linalg.pinv(ica.unmixing_matrix_)
        proba = iclabel(raw, ica)
    return {"unmix": unmix, "maps": np.linalg.pinv(unmix), "proba": proba, "n_iter": n_iter,
            "epochs": n_ep, "epochs_used": int(ok.sum())}


'''
s=s[:a]+new+s[b:]
s=s.replace('dec = decompose(ref["zap"], n_comp, 2, labels)','dec = decompose(ref["zap"], n_comp, 2, labels, ica["unmix"])')
s=s.replace('dec = decompose(plain, n_comp, 2, labels)','dec = decompose(plain, n_comp, 2, labels, dec["unmix"])')
s=s.replace('def after_channels(x, bad, job, stand, seg, t0, labels, pos, full):','def after_channels(x, bad, job, stand, seg, t0, labels, pos, full, start=None):')
s=s.replace('ica = decompose(ref["zap"], n_comp, 1, labels)\n','ica = decompose(ref["zap"], n_comp, 1, labels, start)\n')
s=s.replace('pos, full=(k == 0))','pos, k == 0,\n                                 None if k == 0 else out["ica"]["unmix"])')
s=s.replace("    d, v = d[::-1]","    d, v = d[::-1]")
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; python - <<'E'
s=open("dev1.py").read()
s=s.replace('nch=js["EEGChannelCount"]+js["MiscChannelCount"]; print(nch)\n','')
s=s.replace('fd=g.recording(F,s,"eeg.fdt"); ','fd=g.recording(F,s,"eeg.fdt"); nch=round(fd["size"]/4/500/js["RecordingDuration"]);print(nch)')
s=s.replace("print_stats(35)","print_stats(22)")
s=s.replace('import cProfile,pstats','import cProfile,pstats,time')
open("dev1.py","w").write(s)
E
date -u; (python dev1.py sub-001 > d1.txt 2>&1 & python dev1.py sub-018 > d18.txt 2>&1 & python dev1.py sub-010 > d10.txt 2>&1 & wait); for f in d1 d18 d10; do grep -v "^ *$" $f.txt | cut -c1-150| tail -36; done; date -u
```

```
Wed Dec 30 00:48:11 UTC 2026
   List reduced from 8259 to 22 due to restriction <22>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        3    1.687    0.562  156.598   52.199 /tmp/claude-1001/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:711
        6    0.407    0.068  145.371   24.229 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/solver.py:16(picard)
        1    0.069    0.069  145.210  145.210 /tmp/claude-1001/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:634
        6   25.803    4.301  144.641   24.107 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/_core_picard.py:13(core_picard)
       66   19.732    0.299   88.940    1.348 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/_core_picard.py:195(_line_search)
     8978    0.092    0.000   78.413    0.009 /tmp/claude-1001/v/lib/python3.12/site-packages/numexpr/necompiler.py:935(evaluate)
     8978   77.417    0.009   77.556    0.009 /tmp/claude-1001/v/lib/python3.12/site-packages/numexpr/necompiler.py:1045(re_evaluate)
      151    4.139    0.027   69.202    0.458 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/_core_picard.py:180(_loss)
        5   17.451    3.490   62.765   12.553 entries/jacobsen-2022-mobile/gaiteeg.py:150(bad_channe
        6    6.597    1.100   61.700   10.283 entries/jacobsen-2022-mobile/gaiteeg.py:331(gait_ersp)
     8909    0.037    0.000   60.323    0.007 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/densities.py:43(log_lik)
     1920    8.725    0.005   50.198    0.026 entries/jacobsen-2022-mobile/gaiteeg.py:325(magnitude)
     3961    0.029    0.000   48.989    0.012 /tmp/claude-1001/v/lib/python3.12/site-packages/scipy/fft/_backend.py:19(__ua_function__)
     3898    0.049    0.000   45.131    0.012 /tmp/claude-1001/v/lib/python3.12/site-packages/scipy/fft/_basic_backend.py:27(_execute_1D)
     3870    0.038    0.000   43.034    0.011 /tmp/claud
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > tt.py <<'E'
import time,numpy as np,onnxruntime as ort
from importlib.resources import files
rng=np.random.default_rng(0)
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1;o.log_severity_level=3
t=time.time();n=ort.InferenceSession(files("mne_icalabel.iclabel.network")/"assets"/"ICLabelNet.onnx",o);print("init",time.time()-t)
from mne_icalabel.iclabel.network.utils import _format_input
from mne_icalabel.iclabel.network.onnx import _format_input_for_onnx
a=rng.normal(size=(32,32,1,8)).astype("f4");b=rng.normal(size=(1,100,1,8)).astype("f4");c=rng.normal(size=(1,100,1,8)).astype("f4")
x=_format_input_for_onnx(*_format_input(a,b,c));print([q.shape for q in x])
t=time.time();r=n.run(None,dict(topo=x[0],psds=x[1],autocorr=x[2]))[0];print("run 8 comps",time.time()-t,r.shape)
# picard cost per variant
from picard import picard
import numexpr; numexpr.set_num_threads(1)
from threadpoolctl import threadpool_limits
for dt in ("f8","f4"):
  X=rng.laplace(size=(59,300000)).astype(dt)
  with threadpool_limits(1):
    t=time.time();k,w,s,i=picard(X,whiten=False,centering=False,ortho=False,extended=True,w_init=np.eye(59).astype(dt)+.05*rng.normal(size=(59,59)).astype(dt),max_iter=10,tol=1e-9,return_n_iter=True);print(dt,"10 iters",time.time()-t,s.dtype,i)
E
python -W ignore tt.py; python - <<'E'
import pickle
for s in ("sub-001","sub-018","sub-010"):
    r=pickle.load(open(__import__("os").environ["TMPDIR"]+f"/r_{s}.pkl","rb"));print(s,r["ica"]["n_iter"],r["eye"].sum(),r["code_components"],r["bads"],(r["ica"]["proba"][:,0]>=.7).sum(),(r["ica"]["proba"][:,1]>=.9).sum(),r["ica"]["epochs_used"],r["ica"]["epochs"])
E
```

```
[0;93m2026-12-30 00:54:45.066623700 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
init 1.3633174896240234
[(32, 1, 32, 32), (32, 1, 1, 100), (32, 1, 1, 100)]
run 8 comps 0.05517411231994629 (8, 7)
f8 10 iters 32.91520285606384 float64 9
f4 10 iters 27.74705982208252 float64 9
sub-001 51 2 (59, 2) [['Fz', 'FC1', 'P9', 'PO8'], ['Fz', 'FC1', 'P9', 'PO8'], ['Fz', 'FC1', 'P9', 'PO9', 'PO8'], ['Fz', 'P9', 'PO8'], ['Fz', 'FC1', 'P8', 'P9', 'PO8']] 11 4 1479 1798
sub-018 59 3 (56, 2) [['FC1', 'T7', 'TP9', 'P7', 'T8', 'FC2', 'TP7'], ['F9', 'FC1', 'T7', 'TP9', 'P7', 'T8', 'TP7'], ['FC1', 'T7', 'TP9', 'P7', 'T8', 'FC2', 'TP7'], ['FC1', 'T7', 'TP9', 'P7', 'T8', 'TP7'], ['FC1', 'T7', 'TP9', 'P7', 'T8', 'TP7']] 8 2 1445 1819
sub-010 47 2 (60, 2) [['Fz', 'FC2', 'FT7'], ['Fz', 'FT7'], [], [], ['FT7']] 9 2 1552 1962
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
s=s.replace('''        _, w, _, n_iter = picard(white @ train, whiten=False, centering=False, ortho=False, extended=True,
                                 w_init=w0, max_iter=300, tol=1e-3, return_n_iter=True)
        unmix = w @ white
        unmix /= (unmix @ train).std(1, keepdims=True)
''','''        settings = dict(whiten=False, centering=False, ortho=False, extended=True, tol=1e-3,
                        return_n_iter=True)
        # first on every fifth sample, to come near the optimum cheaply, then on all of them
        z = white @ train
        w0, n_first = picard(z[:, ::5].copy(), w_init=w0, max_iter=300, **settings)[1::2]
        w, n_iter = picard(z, w_init=w0, max_iter=100, **settings)[1::2]
        del z
        unmix = w @ white
        unmix /= (unmix @ train).std(1, keepdims=True)
        train = train[:, :60 * FS].copy()
''')
s=s.replace("ica.fit(mne.io.RawArray(train[:, :60 * FS] * 1e-6, info))","ica.fit(mne.io.RawArray(train * 1e-6, info))")
s=s.replace('''"proba": proba, "n_iter": n_iter,
            "epochs"''','''"proba": proba, "n_iter": (n_first, n_iter),
            "epochs"''')
s=s.replace('''    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    ok = (np.abs(local) <= 3).all(0) & (np.abs(glob) <= 3)
    train = e[:, ok].reshape(len(h), -1).astype(float)
''','''    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    ok = (np.abs(local) <= 3).all(0) & (np.abs(glob) <= 3)
    train = e[:, ok].reshape(len(x), -1).astype(float)
    del h, e
''')
s=s.replace("guess = np.sort(projectors @ s, axis=0)[24]","guess = np.partition(projectors @ s, 24, axis=0)[24]")
s=s.replace('''        out[:, a:b] = smooth''','''        out[:, a:b] = smooth''')
s=s.replace('''        out = {"bads"''','''        out = {"bads"''')
s=s.replace("projectors[k][:, pick] = spline(pos[pick], pos)","projectors[k][:, pick] = spline(pos[pick], pos)")
# timing marks
s=s.replace('''    out["ica"] = {k: v for k, v in ica.items()}
''','''    out["ica"] = ica
''')
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; cat > dev2.py <<'E'
import sys,time,pickle,resource,numpy as np,json,threading
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
for n in ("load_eeg","bad_channels","asr","zapline","decompose","iclabel","gait_ersp","component_features","highpass"):
    def wrap(f,n=n):
        def h(*a,**k):
            t=time.time();r=f(*a,**k);print(n,round(time.time()-t,1),"peakGB",round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),flush=True);return r
        return h
    setattr(g,n,wrap(getattr(g,n)))
F=g.list_files("1.0.2");s=sys.argv[1]
e=g.read_table(g.recording(F,s,"electrodes.tsv")).iloc[:64]
ev=g.read_events(g.recording(F,s,"events.tsv")); js=json.loads(g.get(g.recording(F,s,"eeg.json")["urls"][0]))
fd=g.recording(F,s,"eeg.fdt"); nch=round(fd["size"]/4/500/js["RecordingDuration"])
p=e[["x","y","z"]].to_numpy(float);p/=np.linalg.norm(p,axis=1,keepdims=True)
r=g.process(dict(events=ev,labels=list(e.name),pos=p,fdt=fd,n_chan=nch,duration=js["RecordingDuration"],strides=g.strides(ev),seeds=[1,2,3],reseed=True))
o=pickle.load(open(f"r_{s}.pkl","rb")); pickle.dump(r,open(f"n_{s}.pkl","wb"))
print("TOTAL",r["seconds"],r["ica"]["n_iter"],r["eye"].sum(),r["code_components"])
A=o["versions"]["main"]["350"]["all"];B=r["versions"]["main"]["350"]["all"];print("vs previous solver: max |dB diff|",np.abs(A-B).max(),"rms",np.sqrt(((A-B)**2).mean()))
for k,v in r.get("reseeded",{}).items(): 
    if v: print("seed",k,"rms at Cz vs main",np.sqrt(((v["all"][:,23]-B[:,23])**2).mean()))
E
date -u; (python -W ignore dev2.py sub-001 > e1.txt 2>&1 & python -W ignore dev2.py sub-010 > e10.txt 2>&1 & python -W ignore dev2.py sub-018 > e18.txt 2>&1 & wait); date -u; grep -v onnx e1.txt; tail -5 e10.txt; tail -5 e18.txt
```

```
Wed Dec 30 00:56:16 UTC 2026
Wed Dec 30 01:01:57 UTC 2026
load_eeg 1.6 peakGB 0.61
highpass 0.7 peakGB 0.9
bad_channels 14.3 peakGB 1.0
bad_channels 13.9 peakGB 1.0
bad_channels 14.1 peakGB 1.0
asr 14.1 peakGB 1.02
zapline 3.0 peakGB 1.02
highpass 0.6 peakGB 1.34
iclabel 12.5 peakGB 2.09
decompose 48.8 peakGB 2.09
gait_ersp 11.1 peakGB 2.09
gait_ersp 9.2 peakGB 2.09
gait_ersp 9.1 peakGB 2.09
component_features 0.7 peakGB 2.09
highpass 0.5 peakGB 2.09
iclabel 8.7 peakGB 2.55
decompose 19.6 peakGB 2.55
gait_ersp 11.0 peakGB 2.55
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
s=s.replace('''            done[key] = None if k == 0 else res["versions"]["main"]["350"]
''','''            done[key] = {v: res["versions"][v]["350"] for v in ("main", "raw")}
''')
a=s.index("    out[\"versions\"][\"main\"] = gait_ersp("); b=s.index("    out[\"ica\"] = ica\n")
s=s[:a]+'''    raw = finish(x[good])
    raw_rules = {"350": (350, 0, "plausible"), "600": (600, 0, "plausible"), "600+-1s": (600, 1, "code_ok")}
    one = {"350": (350, 0, "plausible")}
    out["versions"]["main"] = gait_ersp(z, t0, stand, seg, st, main_rules if full else one, peak(z))
    out["versions"]["raw"] = gait_ersp(raw, t0, stand, seg, st, raw_rules if full else one, peak(raw))
    if not full:
        return out
    alt = job.get("alt_strides")  # a second set of gait events for the same recording
    if alt is not None:
        out["versions"]["main_alt"] = gait_ersp(z, t0, stand, seg, alt, main_rules, peak(z))
        out["versions"]["raw_alt"] = gait_ersp(raw, t0, stand, seg, alt, raw_rules, peak(raw))
    del raw
'''+s[b:]
s=s.replace('''    one = {"350": (350, 0, "plausible")}
    p = ica["proba"]''','''    p = ica["proba"]''')
a=s.index('    raw = finish(x[good])\n    out["versions"]["raw"]'); b=s.index("    return out\n\n\ndef component_features")
s=s[:a]+'''    if alt is not None:
        out["versions"]["nozap_alt"] = gait_ersp(z, t0, stand, seg, alt, main_rules, peak(z))
'''+s[b:]
s=s.replace('''def process(job):
''','''def make_jobs(files, earlier, distinct, restored, seeds):
    """One job per distinct recording: `distinct` from 1.0.2, `restored` (new name -> name in 1.0.0)."""
    jobs = {}
    for name, (table, subject) in {**{s: (files, s) for s in distinct},
                                   **{n: (earlier, o) for n, o in restored.items()}}.items():
        ev = read_events(recording(table, subject, "events.tsv"))
        el = read_table(recording(files, "sub-001", "electrodes.tsv")).iloc[:64]
        pos = el[["x", "y", "z"]].to_numpy(float)
        fdt = recording(table, subject, "eeg.fdt")
        duration = json.loads(get(recording(table, subject, "eeg.json")["urls"][0]))["RecordingDuration"]
        jobs[name] = {"events": ev, "labels": list(el["name"]), "duration": duration, "fdt": fdt,
                      "pos": pos / np.linalg.norm(pos, axis=1, keepdims=True), "strides": strides(ev),
                      "n_chan": round(fdt["size"] / 4 / 500 / duration), "seeds": seeds,
                      "reseed": name in distinct}
    return jobs


def run_jobs(jobs, workers=3):
    """Process the recordings in parallel, each worker single-threaded; prints progress."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as pool:
        waiting = {pool.submit(process, job): name for name, job in jobs.items()}
        for done in as_completed(waiting):
            name = waiting[done]
            out[name] = done.result()
            print(f"{name} {out[name]['seconds']:.0f} s", flush=True)
    return {k: out[k] for k in jobs}


def process(job):
''')
s=s.replace('''    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):''','''    import numexpr
    from threadpoolctl import threadpool_limits
    numexpr.set_num_threads(1)
    with threadpool_limits(1):''')
# dipoles + sources + clustering
s=s.replace('''def cluster_test(''','''def dipoles(maps, labels, step=0.006):
    """Best equivalent dipole of each scalp map: grid search in a three-shell sphere fitted to the
    standard 10-05 positions (pipelines C and D fit in a BEM). Returns MNI-like coordinates in mm and
    the residual variance."""
    import mne
    mne.set_log_level("ERROR")
    info = mne.create_info(labels, FS, "eeg")
    montage = mne.channels.make_standard_montage("standard_1005")
    info.set_montage(montage)
    sphere = mne.make_sphere_model("auto", "auto", info, relative_radii=(0.88, 0.92, 1.0),
                                   sigmas=(0.33, 0.0042, 0.33))
    radius, centre = 0.88 * sphere["layers"][-1]["rad"] - 0.004, sphere["r0"]
    axis = np.arange(-0.1, 0.1, step)
    grid = np.array(np.meshgrid(axis, axis, axis, indexing="ij")).reshape(3, -1).T
    grid = grid[np.linalg.norm(grid, axis=1) < radius] + centre
    src = mne.setup_volume_source_space(pos=dict(rr=grid, nn=np.tile([0, 0, 1.0], (len(grid), 1))))
    fwd = mne.make_forward_solution(info, trans=None, src=src, bem=sphere, meg=False, mindist=0)
    lead = fwd["sol"]["data"].reshape(64, len(grid), 3).transpose(1, 0, 2)
    lead = lead - lead.mean(1, keepdims=True)
    q = np.linalg.qr(lead)[0]
    m = maps - maps.mean(0)
    m = m / np.linalg.norm(m, axis=0)
    rv = 1 - ((q.transpose(0, 2, 1) @ m) ** 2).sum(1)
    best = rv.argmin(0)
    back = mne.transforms.invert_transform(mne.channels.compute_native_head_t(montage))
    return 1000 * mne.transforms.apply_trans(back, grid[best]), rv.min(0)


def talairach(mni):
    """Brett's mni2tal, the piecewise linear transform EEGLAB uses."""
    up = np.array([[.99, 0, 0], [0, .9688, .0460], [0, -.0485, .9189]])
    down = np.array([[.99, 0, 0], [0, .9688, .0420], [0, -.0485, .8390]])
    return np.where(mni[:, 2:] >= 0, mni @ up.T, mni @ down.T)


def repeated_clustering(blocks, xyz, rv, subject, rng, n_rep=1000, k=50, roi=(-1, -26, 62)):
    """Repetitive clustering (supplement, section 1.3). blocks: component arrays with their weights,
    each reduced to at most 10 principal components and scaled to unit variance of the first; k-means with 50
    clusters, outliers beyond 3 SD of the distances to the centroid; each solution's cluster nearest
    the region of interest is scored by the weights 3, -1, -1, -1, -2, -1."""
    from sklearn.cluster import KMeans
    parts = []
    for data, weight in blocks:
        u, d, _ = np.linalg.svd(data - data.mean(0), full_matrices=False)
        pc = (u * d)[:, :min(10, data.shape[1])]
        parts.append(weight * pc / pc[:, 0].std())
    z = np.concatenate(parts, 1)
    solutions = []
    for _ in range(n_rep):
        fit = KMeans(k, n_init=1, max_iter=100, random_state=int(rng.integers(2 ** 31))).fit(z)
        dist = np.linalg.norm(z - fit.cluster_centers_[fit.labels_], axis=1)
        inside = dist <= dist.mean() + 3 * dist.std()
        centres = np.array([xyz[inside & (fit.labels_ == j)].mean(0) if (inside & (fit.labels_ == j)).any()
                            else [1e3] * 3 for j in range(k)])
        j = np.linalg.norm(centres - roi, axis=1).argmin()
        m = np.flatnonzero(inside & (fit.labels_ == j))
        n_sub = len(set(subject[m]))
        solutions.append((m, [n_sub, len(m) / n_sub, ((xyz[m] - centres[j]) ** 2).sum(1).mean(),
                              rv[m].mean(), np.linalg.norm(centres[j] - roi)]))
    q = np.array([s[1] for s in solutions])
    dev = q - np.median(q, 0)
    maha = np.sqrt(np.maximum((dev @ np.linalg.pinv(np.cov(q, rowvar=False)) * dev).sum(1), 0))
    q = np.column_stack([q, maha])
    spread = q.std(0)
    score = ((q - q.mean(0)) / np.where(spread > 0, spread, 1)) @ np.array([3, -1, -1, -1, -2, -1])
    best = score.argmax()
    return solutions[best][0], q[best]


def source_model():
    """The authors' Brainstorm inversion kernel (BS_kernel.mat in the analysis code, dSPM with fixed
    orientations, sources by the 64 channels) and the regions of the Desikan-Killiany atlas on the
    same default cortex, from brainstorm3 at a commit of January 2020."""
    from scipy.io import loadmat
    load = lambda url: loadmat(io.BytesIO(get(url)), squeeze_me=True, struct_as_record=False)
    kernel = load(CODE_URL + "BS_kernel.mat")
    cortex = load(BST_URL)
    atlas = next(a for a in cortex["Atlas"] if a.Name == "Desikan-Killiany")
    regions = {s.Label: (s.Region, np.atleast_1d(s.Vertices).astype(int) - 1) for s in atlas.Scouts}
    return kernel, cortex, regions


def cluster_test(''')
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; cat > full.py <<'E'
import sys,pickle,zlib,time
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
if __name__=="__main__":
    B=g.list_files("1.0.2");A=g.list_files("1.0.0")
    D=[f"sub-{i:03d}" for i in (1,2,3,4,7,8,10,11,12,13,14,15,16,17,18)]
    R={"sub-005*":"sub-07","sub-006*":"sub-08","sub-009*":"sub-13","sub-019*":"sub-26"}
    s0=zlib.crc32(b"jacobsen-2022-mobile/gpm-cz-pattern-all-conditions")
    J=g.make_jobs(B,A,D,R,[s0+1000*k for k in range(5)])
    J["sub-008"]["alt_strides"]=g.strides(g.read_events(g.recording(B,"sub-006","events.tsv")))
    import os
    todo={k:v for k,v in J.items() if not os.path.exists(f"res_{k}.pkl")}
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor,as_completed
    t=time.time()
    with ProcessPoolExecutor(3,mp_context=mp.get_context("spawn"),max_tasks_per_child=1) as p:
        w={p.submit(g.process,v):k for k,v in todo.items()}
        for d in as_completed(w):
            k=w[d]
            try: pickle.dump(d.result(),open(f"res_{k}.pkl","wb")); print(k,"ok",round(time.time()-t),flush=True)
            except Exception as e: print(k,repr(e)[:300],flush=True)
E
cat > tg.py <<'E'
import sys,pickle,numpy as np,time
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
from scipy.io import loadmat
t=time.time();k,c,reg=g.source_model();print("model",time.time()-t,[x for x in k if x[0]!="_"],len(reg))
K=k["Inv_kernel"] if "Inv_kernel" in k else k
print(type(K)); 
F=g.list_files("1.0.2");lab=list(g.read_table(g.recording(F,"sub-001","electrodes.tsv")).name[:64])
S=["sub-001","sub-010","sub-018"];R=[pickle.load(open(f"n_{s}.pkl","rb")) for s in S]
t=time.time();xyz,rv=g.dipoles(R[0]["ica"]["maps"],lab);print("dip",time.time()-t);tal=g.talairach(xyz)
p=R[0]["ica"]["proba"];o=np.argsort(rv)[:12];print(np.c_[tal[o].round(0),rv[o].round(3),p[o,0].round(2)]);print((rv<.15).sum())
import mne;m=mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"];print("Cz",m["Cz"],m["T7"])
for s,r in zip(S,R):
    for v in ("main","raw","nozap"):
        w=r["versions"][v]["350"];a,cc=g.spca(w["all"],w["cond"])
        if v=="raw": print(s,"raw fp",g.footprint(w["all"],lab).round(2))
        else: print(s,v,"before",g.footprint(w["all"],lab).round(2),"after",g.footprint(a,lab).round(2))
t=time.time();d=np.random.default_rng(0).normal(size=(15,18,100));T,cl=g.cluster_test(d,np.random.default_rng(1));print("cluster",time.time()-t,cl[0]["p"])
E
date -u; (python -W ignore full.py 2>&1 | grep -v onnx & python -W ignore tg.py 2>&1 | grep -v onnx > tg.txt & sleep 60; cat tg.txt; wait); date -u
```

```
Wed Dec 30 01:02:55 UTC 2026
model 0.7939484119415283 ['Inv_kernel'] 68
<class 'scipy.io.matlab._mio5_params.mat_struct'>
dip 6.957879543304443
[[ 9.00000000e+00 -1.00000000e+01  5.20000000e+01  1.60000000e-02
   9.70000029e-01]
 [ 3.00000000e+00 -7.90000000e+01  1.80000000e+01  1.90000000e-02
   1.00000000e+00]
 [ 3.00000000e+00 -9.00000000e+00  1.90000000e+01  2.60000000e-02
   1.00000000e+00]
 [-3.30000000e+01 -2.10000000e+01  5.20000000e+01  3.00000000e-02
   9.90000010e-01]
 [ 3.90000000e+01 -2.10000000e+01  5.20000000e+01  3.90000000e-02
   9.90000010e-01]
 [-9.00000000e+00 -9.00000000e+01 -2.30000000e+01  5.10000000e-02
   5.19999981e-01]
 [ 3.90000000e+01 -7.80000000e+01 -2.80000000e+01  5.10000000e-02
   6.70000017e-01]
 [ 8.00000000e+01 -1.50000000e+01 -8.00000000e+00  5.20000000e-02
   0.00000000e+00]
[... 41 more lines not kept]
```

**Agent**

All 19 recordings are processed (46 minutes with seed repeats). The footprint features already look close to the paper's table. Next, the group analysis for every claim.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > grp.py <<'E'
import sys,pickle,numpy as np,time,zlib,pandas as pd
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
from scipy import stats
F=g.list_files("1.0.2");lab=list(g.read_table(g.recording(F,"sub-001","electrodes.tsv")).name[:64]);Cz=lab.index("Cz")
D=[f"sub-{i:03d}" for i in (1,2,3,4,7,8,10,11,12,13,14,15,16,17,18)];X=[f"sub-{i}*" for i in ("005","006","009","019")]
R={k:pickle.load(open(f"res_{k}.pkl","rb")) for k in D+X}
print("bads",{k:len(r["bads"][0]) for k,r in R.items()},"seeds sets",{k:[len(b) for b in r["bads"]] for k,r in R.items()})
print("comp/eye/kept",{k:(len(r["eye"]),int(r["eye"].sum())) for k,r in R.items()})
paper=["sub-001","sub-002","sub-003","sub-004","sub-007","sub-008~","sub-007","sub-008","sub-013"]+[f"sub-{i:03d}" for i in range(10,19)]+["sub-019*"]
SETS={"distinct15":D,"restored19":D+X,"paper19":paper}
def ver(k,v,rule):
    alt=k.endswith("~");k=k.strip("~");w=R[k]["versions"][v+("_alt" if alt else "")][rule]
    return w
def nd(k):
    return g.strides if 0 else None
def group(S,v,rule,zero=False):
    A=[];C=[];U=[];kept=[]
    for k in S:
        w=ver(k,v,rule);al,co=w["all"].astype(float),w["cond"].astype(float)
        st=J[k]
        if zero:
            n=st.groupby("cond").size().reindex(g.CONDS).to_numpy();al=al+20*np.log10(w["kept"].sum()/n.sum());co=co+20*np.log10(w["kept"]/n)[:,None,None,None]
        a,c=g.spca(al,co) if v!="raw" else (al,co)
        A.append(a);C.append(c);U.append(al);kept.append(w["kept"])
    return np.array(A),np.array(C),np.array(U),np.array(kept)
J={k:R[k]["strides"] for k in R}
J["sub-008~"]=g.strides(g.read_events(g.recording(F,"sub-006","events.tsv")))
f=g.FREQS;b=lambda lo,hi:(f>=lo)&(f<=hi)
pt=np.arange(100)
ds=np.r_[0:16,50:66];ss=np.r_[16:50,66:100]
seed=zlib.crc32(b"jacobsen-2022-mobile/gpm-terrain-effect")
for sn,S in SETS.items():
  for v,rule,zero in (("main","350",0),("nozap","300+-1s",1)) if sn!="distinct15" else (("main","350",0),("hp2","350",0),("nozap","350",0),("main","300+-1s",0),("nozap","300+-1s",1)):
    A,C,U,kept=group(S,v,rule,zero); G=g.gpm(C); 
    print("\n=====",sn,v,rule,"n",len(S),"kept mean",kept.mean(0).round(0),kept.mean().round(0),"min",kept.min(0),"max",kept.max(0))
    m=G.mean(0)[:,:,Cz]
    for n,bb in (("th",b(6,8)),("al",b(10,16)),("be",b(20,40))): print(n,"DS",m[:,ds][:,:,bb].mean((1,2)).round(3),"SS",m[:,ss][:,:,bb].mean((1,2)).round(3))
    P=G[:,:,:,Cz][...,b(6,40)].transpose(0,1,3,2) # subj cond freq time
    ST_e,DT_e,ST_u,DT_u=P.transpose(1,0,2,3)
    ter=(ST_e+DT_e-ST_u-DT_u)/2;tas=(ST_e+ST_u-DT_e-DT_u)/2
    ff=f[b(6,40)]
    for n,d in (("terrain",ter),("task",tas),("inter-paper",ter-tas),("inter-usual",ST_e-ST_u-DT_e+DT_u),("terrain pairs",np.concatenate([ST_e-ST_u,DT_e-DT_u])),("task pairs",np.concatenate([ST_e-DT_e,ST_u-DT_u]))):
        T,cl=g.cluster_test(d,np.random.default_rng(seed)); 
        for c in cl[:3 if cl and cl[0]["p"]<.05 else 1]:
            fi,ti=np.where(c["mask"]);x=(ter if n.startswith("terr") else d)[:,c["mask"]].mean(1)
            print(n,"p",round(c["p"],4),"sumt",round(c["sum_t"],1),"f",ff[fi.min()],ff[fi.max()],"mean",ff[fi].mean().round(1),"t",ti.min()+1,ti.max()+1,"mean",ti.mean().round(1),"d",(x.mean()/x.std(ddof=1)).round(2),"n",len(fi))
E
date -u; timeout 600 python -W ignore grp.py; date -u
```

```
Wed Dec 30 01:49:59 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/grp.py", line 1, in <module>
    import sys,pickle,numpy as np,time,zlib,pandas as pd
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/frame.py", line 150, in <module>
    from pandas.core.generic import NDFrame
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/generic.py", line 123, in <module>
    from pandas.core.methods.describe import describe_ndframe
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/methods/describe.py", line 38, in <module>
    from pandas.io.formats.format import format_percentiles
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/io/formats/format.py", line 89, in <module>
    from pandas.io.common import (
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > beh.py <<'E'
import sys,numpy as np,pandas as pd
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
B=g.list_files("1.0.2");A=g.list_files("1.0.0")
ST={f"sub-{i:03d}":g.strides(g.read_events(g.recording(B,f"sub-{i:03d}","events.tsv"))) for i in range(1,20)}
for n,o in {"sub-005*":"sub-07","sub-006*":"sub-08","sub-009*":"sub-13"}.items(): ST[n]=g.strides(g.read_events(g.recording(A,o,"events.tsv")))
al=[f"sub-{i:03d}" for i in range(1,20)];di=[s for s in al if s not in("sub-005","sub-006","sub-009")]
for sn,S in (("distinct16",di),("restored19",di+["sub-005*","sub-006*","sub-009*"]),("paper19",al)):
  for col in ("plausible","time_ok"):
    m=pd.DataFrame({s:ST[s][ST[s][col]].groupby("cond").dt.mean().reindex(g.CONDS) for s in S}).T
    v=pd.DataFrame({s:ST[s][ST[s][col]].groupby("cond").dt.agg(lambda x:100*x.std(ddof=1)/x.mean()).reindex(g.CONDS) for s in S}).T
    print("\n==",sn,col);print("time",m.mean().round(4).to_dict());print(g.rm_anova(m).round(4));print("cv",v.mean().round(3).to_dict());print(g.rm_anova(v).round(4))
  n=pd.DataFrame({s:ST[s].groupby("cond").size().reindex(g.CONDS) for s in S}).T;p=pd.DataFrame({s:ST[s].groupby("cond").plausible.sum().reindex(g.CONDS) for s in S}).T
  print("detected",n.mean().round(1).to_dict(),n.min().to_dict(),n.max().to_dict(),n.values.mean().round(1));print("plausible",p.mean().round(1).to_dict(),p.min().to_dict(),p.max().to_dict(),p.values.mean().round(1))
E
python -W ignore beh.py; sed -n 1,400p code/gaitEEG_task_terrain/behavioral_analysis_JASP/x 2>/dev/null; python - <<'E'
import zipfile,re
for f in ("sub-all_strideTime","sub-all_strideTimeVar"):
    h=zipfile.ZipFile(f"code/gaitEEG_task_terrain/behavioral_analysis_JASP/{f}.jasp").read("index.html").decode("utf8","ignore")
    t=re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",h)); i=t.find("Descriptive"); print(f,t[max(0,t.find("Within")):][:900],"...",t[i:i+500])
E
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/beh.py", line 1, in <module>
    import sys,numpy as np,pandas as pd
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/__init__.py", line 46, in <module>
    from pandas.core.api import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/api.py", line 46, in <module>
    from pandas.core.groupby import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/groupby/__init__.py", line 1, in <module>
    from pandas.core.groupby.generic import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/groupby/generic.py", line 62, in <module>
    from pandas.core.frame import DataFrame
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/frame.py", line 150, in <module>
    from pandas.core.generic import NDFrame
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/generic.py", line 123, in <module>
    from pandas.core.methods.describe import describe_ndframe
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/core/methods/describe.py", line 38, in <module>
    from pandas.io.formats.format import format_percentiles
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/io/formats/format.py", line 89, in <module>
    from pandas.io.common import (
  File "/tmp/claude-1001/v/lib/python3.12/site-packages/pandas/io/common.py", line 33, in <module>
[... 13 more lines not kept]
```

**Agent**

My script's name shadowed the stdlib module `grp`. I'll rename it and rerun both.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; mv grp.py an_group.py; (timeout 900 python -W ignore an_group.py > g.txt 2>&1 & python -W ignore beh.py > b.txt 2>&1 & wait); cat b.txt; cat g.txt; date -u
```

```
== distinct16 plausible
time {'ST even': 1.1056, 'DT even': 1.1267, 'ST uneven': 1.1451, 'DT uneven': 1.1813}
                   F    df       p   eta2p       d
terrain      73.2513  15.0  0.0000  0.8300 -2.1397
task         17.0718  15.0  0.0009  0.5323 -1.0330
interaction   1.4569  15.0  0.2461  0.0885  0.3018
cv {'ST even': 3.048, 'DT even': 2.863, 'ST uneven': 3.592, 'DT uneven': 3.338}
                  F    df       p   eta2p       d
terrain      8.9650  15.0  0.0091  0.3741 -0.7485
task         2.0279  15.0  0.1749  0.1191  0.3560
interaction  0.0871  15.0  0.7720  0.0058 -0.0738

== distinct16 time_ok
time {'ST even': 1.1059, 'DT even': 1.1268, 'ST uneven': 1.1438, 'DT uneven': 1.1818}
                   F    df       p   eta2p       d
terrain      77.2591  15.0  0.0000  0.8374 -2.1974
task         17.1608  15.0  0.0009  0.5336 -1.0356
interaction   1.6270  15.0  0.2215  0.0979  0.3189
cv {'ST even': 3.071, 'DT even': 2.863, 'ST uneven': 4.19, 'DT uneven': 3.422}
                  F    df       p   eta2p       d
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > an_rest.py <<'E'
src=open("an_group.py").read().split("seed=zlib")[0]
exec(src)
K,cx,reg=g.source_model();K=K["Inv_kernel"].ImagingKernel
def lobes(m):
    a=np.abs(K@m);o={}
    for r,(L,v) in reg.items(): o.setdefault(L[1:],[]).append(v)
    return {k:a[np.concatenate(v)].mean() for k,v in o.items()},a
def regmean(a): return {r:a[v].mean() for r,(L,v) in reg.items()}
lat=np.isin(lab,g.LATERAL);neck=np.isin(lab,g.NECK_L+g.NECK_R)
for sn,S in SETS.items():
    A,C,U,k=group(S,"main","350")
    out={}
    for rr in ("350","600","600+-1s"):
        out["raw"+rr]=group(S,"raw",rr,zero=rr.endswith("s"))[0]
    A2=group(S,"nozap","300+-1s",True)[0]; A3=group(S,"nozap","350")[0]
    print("\n#######",sn)
    fp=lambda M:np.array([g.footprint(m,lab) for m in M])
    F1=fp(A);
    for rr,W,Q in (("350",out["raw350"],F1),("600",out["raw600"],F1),("code",out["raw600+-1s"],fp(A2))):
        F0=fp(W);di=np.linalg.norm(F0-Q,axis=1);print("fp",rr,"raw",F0.mean(0).round(3),"clean",Q.mean(0).round(3),"dist median",np.median(di).round(3),"rng",di.min().round(2),di.max().round(2),"SW p",stats.shapiro(di).pvalue.round(4),"T",stats.wilcoxon(di).statistic,stats.wilcoxon(di,alternative="greater").statistic,"p",stats.wilcoxon(di).pvalue)
    R0=out["raw350"].mean(0);R6=out["raw600"].mean(0);M=A.mean(0)
    sp=lambda m:m[:,Cz].mean(0)
    for n,m in (("raw350",R0),("raw600",R6),("clean",M),("clean nozap",A3.mean(0)),("code clean",A2.mean(0)),("code raw",out["raw600+-1s"].mean(0))):
        s=sp(m);print("ersp",n,"8-12",s[b(8,12)].mean().round(3),"18-32",s[b(18,32)].mean().round(3),"50",s[f==50].round(3),"48-52",s[b(48,52)].mean().round(3)," spectrum",s.round(2))
    print("corr",np.corrcoef(sp(R0),sp(M))[0,1].round(3))
    d5=np.r_[0:15,50:65];r5=np.setdiff1d(pt,d5)
    for n,W in (("350",out["raw350"]),("600",out["raw600"])):
        q=lambda X:(X[:,d5,Cz].mean((1,2)),X[:,d5,Cz].mean((1,2))-X[:,r5,Cz].mean((1,2)))
        print("dsupport",n,[ (x.mean().round(3),y.mean().round(3),int((y<x).sum())) for x,y in zip(q(W),q(A))])
    bb=b(20,30)
    for n,m in (("raw350",R0),("raw600",R6),("clean",M),("code clean",A2.mean(0))):
        t=m[:,:,bb].mean((0,2));o=np.argsort(t);l,a=lobes(t);print("topo",n,"lat",t[lat].mean().round(3),"neck",t[neck].mean().round(3),"otherlat",t[lat&~neck].mean().round(3),"lowest",[(lab[i],t[i].round(2)) for i in o[:5]],"lobes",{k:round(v) for k,v in l.items()})
        gp=g.gpm(m);l2=np.abs(np.einsum("sc,tcf->stf",K,gp[:,:,bb])).mean((1,2));lb={}
        for r,(L,v) in reg.items(): lb.setdefault(L[1:],[]).append(v)
        print("   gpm lobes",{k:round(l2[np.concatenate(v)].mean()) for k,v in lb.items()})
        z=gp[:,Cz]; print("   gpm cz DS",[z[d5][:,b(*w)].mean().round(3) for w in ((4,16),(18,40),(42,60))],"SS",[z[r5][:,b(*w)].mean().round(3) for w in ((4,16),(18,40),(42,60))])
    ab=lambda X:np.abs(g.gpm(X)).mean((0,1))
    for n,W in (("350",out["raw350"]),("600",out["raw600"])):
        x=ab(W)[Cz];y=ab(A)[Cz];lo=(x-y)[b(2,28)].mean();hi=(x-y)[b(32,60)].mean();print("5H",n,"red lo",lo.round(4),"hi",hi.round(4),"lo/hi",(lo/hi).round(3),"lo/val",(lo/x[b(2,28)].mean()).round(3),"hi/val",(hi/x[b(32,60)].mean()).round(3))
        x=ab(W)[:,bb].mean(1);y=ab(A)[:,bb].mean(1);o=[i for i in np.argsort(-y) if not neck[i]];print("  neck",x[neck].mean().round(3),y[neck].mean().round(3),"median all",np.median(y).round(3),"top nonneck",[(lab[i],y[i].round(3)) for i in o[:6]])
    for ci,c in enumerate(g.CONDS):
        y=np.abs(g.gpm(C[:,ci])).mean((0,1))[:,bb].mean(1);o=[i for i in np.argsort(-y) if not neck[i]];print("  cond",c,[lab[i] for i in o[:5]])
    G=g.gpm(C);E=(G[:,0]+G[:,1])/2;N=(G[:,2]+G[:,3])/2
    for w in ((6,8),(10,16),(20,40)):
        q=b(*w);aE=np.abs(E[:,:,Cz]).mean(1)[:,q].mean(1);aN=np.abs(N[:,:,Cz]).mean(1)[:,q].mean(1);rE=np.ptp(E.mean(0)[:,Cz],axis=0)[q].mean();rN=np.ptp(N.mean(0)[:,Cz],axis=0)[q].mean();print("depth",w,"a",aE.mean().round(3),aN.mean().round(3),int((aN>aE).sum()),"p",stats.wilcoxon(aE,aN).pvalue.round(3),"b",rE.round(3),rN.round(3))
    D_=(E-N)[:,:,:,b(6,40)];T,cl=g.cluster_test(D_[:,:,Cz].transpose(0,2,1),np.random.default_rng(1));c=cl[0];mk=c["mask"].T
    tp=D_.mean(0)[...].transpose(1,0,2)[:,mk].mean(1);o=np.argsort(-np.abs(tp));print("clust p",c["p"],"topo top",[(lab[i],tp[i].round(2)) for i in o[:8]],"even",E.mean(0)[:,Cz][:,b(6,40)][mk].mean().round(3),"uneven",N.mean(0)[:,Cz][:,b(6,40)][mk].mean().round(3))
    a=np.abs(K@tp);rm=regmean(a);pk=a.argmax();print("source peak region",[r for r,(L,v) in reg.items() if pk in v],"top regions",[(r,round(rm[r])) for r in sorted(rm,key=rm.get)[::-1][:8]],"sm",np.mean(np.concatenate([a[v] for r,(L,v) in reg.items() if r.split()[0] in("precentral","postcentral","paracentral")])).round(0),"cortex",a.mean().round(0))
    # table
    print("Table2: ")
    for lo in (2,6):
        q=f>=lo
        for n,m in (("raw350",R0),("raw600",R6),("coderaw",out["raw600+-1s"].mean(0)),("A",group(S,"A","350") if sn!="paper19" else None),("B",group(S,"B","350") if sn!="paper19" else None),("E",M),("codeE",A2.mean(0))):
            if m is None: continue
            if isinstance(m,tuple): m=m[2].mean(0)
            print("  ",lo,n,g.footprint(m[:,:,q],lab).round(3))
    print("IC A",[int((R[k.strip('~')]["ica"]["proba"][:,0]>=.7).sum()) for k in S],"muscle",[int((R[k.strip('~')]["ica"]["proba"][:,1]>=.9).sum()) for k in S])
E
timeout 900 python -W ignore an_rest.py > rest.txt 2>&1; date -u; cat rest.txt | cut -c1-900
```

```
Wed Dec 30 01:51:42 UTC 2026
bads {'sub-001': 3, 'sub-002': 2, 'sub-003': 5, 'sub-004': 4, 'sub-007': 4, 'sub-008': 9, 'sub-010': 2, 'sub-011': 4, 'sub-012': 3, 'sub-013': 1, 'sub-014': 6, 'sub-015': 6, 'sub-016': 4, 'sub-017': 5, 'sub-018': 7, 'sub-005*': 4, 'sub-006*': 4, 'sub-009*': 8, 'sub-019*': 3} seeds sets {'sub-001': [3, 3, 3, 2, 2], 'sub-002': [2, 2, 2, 1, 2], 'sub-003': [5, 5, 7, 5, 6], 'sub-004': [4, 2, 4, 2, 4], 'sub-007': [4, 5, 6, 6, 5], 'sub-008': [9, 6, 7, 8, 9], 'sub-010': [2, 0, 2, 0, 0], 'sub-011': [4, 4, 3, 4, 3], 'sub-012': [3, 2, 2, 3, 2], 'sub-013': [1, 1, 0, 1, 1], 'sub-014': [6, 8, 10, 8, 7], 'sub-015': [6, 6, 5, 5, 6], 'sub-016': [4, 4, 3, 3, 3], 'sub-017': [5, 6, 7, 5, 6], 'sub-018': [7, 7, 8, 7, 7], 'sub-005*': [4, 3, 3, 3, 4], 'sub-006*': [4, 4, 4, 5, 4], 'sub-009*': [8, 8, 6, 6, 7], 'sub-019*': [3, 3, 4, 3, 3]}
comp/eye/kept {'sub-001': (60, 2), 'sub-002': (61, 2), 'sub-003': (58, 2), 'sub-004': (59, 2), 'sub-007': (59, 2), 'sub-008': (54, 2), 'sub-010': (61, 2), 'sub-011': (59, 2), 'sub-012': (60, 2), 'sub-013': (62, 2), 'sub-014': (57, 2), 'sub-015': (57, 3), 'sub-016': (59, 2), 'sub-017': (58, 2), 'sub-018': (56, 3), 'sub-005*': (59, 2), 'sub-006*': (59, 2), 'sub-009*': (55, 2), 'sub-019*': (60, 1)}

####### distinct15
fp 350 raw [0.845 1.732 1.55  0.971 2.601] clean [0.003 1.236 1.219 0.713 0.357] dist median 2.112 rng 1.24 7.2 SW p 0.0031 T 0.0 120.0 p 6.103515625e-05
fp 600 raw [0.86  1.723 1.543 0.941 2.726] clean [0.003 1.236 1.219 0.713 0.357] dist median 2.138 rng 1.24 7.35 SW p 0.0038 T 0.0 120.0 p 6.103515625e-05
fp code raw [0.864 1.7   1.64  0.846 1.936] clean [0.003 1.108 1.184 0.715 0.266] dist median 2.163 rng 1.26 7.21 SW p 0.0002 T 0.0 120.0 p 6.103515625e-05
ersp raw350 8-12 0.876 18-32 0.529 50 [-0.512] 48-52 -0.066  spectrum [ 6.48  2.3   1.65  0.75  0.7   1.18  1.13  0.65  0.25  0.27  0.38  0.3
  0.35  0.59  0.88  1.2   1.6   1.99  2.26  2.41  2.44  2.31  1.57  0.15
 -0.51  0.16  1.46  2.36  2.68  2.8 ]
ersp raw6
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
s=s.replace("def gait_ersp(x, t0, stand, segments, st, rules, plaus):","def gait_ersp(x, t0, stand, segments, st, rules, peak, center=True):")
s=s.replace("    x = x - x.mean(0, keepdims=True)\n    peak = plaus  # maximum absolute amplitude per sample before the mean is subtracted\n",'''    if center:
        x = x - x.mean(0, keepdims=True)
''')
s=s.replace('''    x: 64 by samples from time t0. rules''','''    x: 64 by samples from time t0. peak: largest absolute amplitude per sample, before the channel mean
    is subtracted (`center`, as the code does before the wavelets). rules''')
s=s.replace('''def repeated_clustering(''','''def cluster_maps(job):
    """ERSPs of a participant's components in the best cluster: projected to the 64 channels and
    summed (for the footprint), and each component's own (for the cluster GPM)."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        src, begin, ics = job["sources"], job["t_sources"], job["ics"]
        t0 = min(begin.values())
        n = max(int((begin[k] - t0) * FS) + v.shape[1] for k, v in src.items())
        act = np.zeros((len(ics), n), np.float32)
        for k, v in src.items():
            i = int((begin[k] - t0) * FS)
            act[:, i:i + v.shape[1]] = v
        rule, stand, seg = {"350": (350, 0, "plausible")}, job["stand"], job["segments"]
        x = (job["maps"][:, ics] @ act).astype(np.float32)
        chan = gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
        own = gait_ersp(act, t0, stand, seg, job["strides"], rule, np.abs(x).max(0), center=False)["350"]["all"]
        return chan, own


def cluster_job(args):
    blocks, xyz, rv, subject, seed = args
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        return repeated_clustering(blocks, xyz, rv, subject, np.random.default_rng(seed))


def pool_map(f, jobs, workers=3):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        return list(pool.map(f, jobs))


def repeated_clustering(''')
s=s.replace('''        out = {"bads": ''','''        out = {"stand": stand, "segments": seg, "bads": ''')
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; cat > cd1.py <<'E'
if __name__=="__main__":
    exec(open("an_group.py").read().split("seed=zlib")[0])
    B=g.list_files("1.0.2");A_=g.list_files("1.0.0");OLD={"sub-005*":"sub-07","sub-006*":"sub-08","sub-009*":"sub-13","sub-019*":"sub-26"}
    for k in D: 
        ev=g.read_events(g.recording(B,k,"events.tsv")); R[k]["stand"]=g.bounds(ev,"standing");R[k]["segments"]={c:g.bounds(ev,n) for c,n in g.CONDITIONS.items()}
    M=np.concatenate([R[k]["ica"]["maps"] for k in D],1);su=np.concatenate([[k]*R[k]["ica"]["maps"].shape[1] for k in D]);ix=np.concatenate([np.arange(R[k]["ica"]["maps"].shape[1]) for k in D])
    t=time.time();xyz,rv=g.dipoles(M,lab);tal=g.talairach(xyz);print("dip",time.time()-t)
    ERP=np.concatenate([R[k]["features"]["erp"] for k in D]);SPE=np.concatenate([R[k]["features"]["spec"] for k in D]);print("epochs",[R[k]["features"]["epochs"] for k in D])
    sg=np.sign(M[np.abs(M).argmax(0),np.arange(M.shape[1])]);TOP=(M*sg/np.linalg.norm(M,axis=0)).T;ERP=ERP*sg[:,None]
    s0=zlib.crc32(b"jacobsen-2022-mobile/supp-dipolar-clustering-similar")
    jobs=[];dip=rv<.15
    print("n all",len(rv)/15,"dipolar per subj",[int((dip&(su==k)).sum()) for k in D],dip.sum()/15)
    for use in (np.ones(len(rv),bool),dip):
        for q in range(5): jobs.append(([(ERP[use],1),(TOP[use],1),(SPE[use],1),(tal[use],3)],tal[use],rv[use],su[use],s0+1000*q))
    t=time.time();res=g.pool_map(g.cluster_job,jobs);print("clust",time.time()-t)
    for j,(m,q) in enumerate(res):
        use=np.flatnonzero(np.ones(len(rv),bool) if j<5 else dip);w=use[m];print("CD"[j//5],j%5,"n",len(w),"subj",len(set(su[w])),"rv",rv[w].mean().round(3),"spread",q[2].round(0),"dist",q[4].round(1),tal[w].mean(0).round(0))
        S=sorted(set(su[w]));cj=[dict(sources={a:b[ix[w][su[w]==k]] for a,b in R[k]["sources"].items()},t_sources=R[k]["t_sources"],ics=ix[w][su[w]==k],maps=R[k]["ica"]["maps"],stand=R[k]["stand"],segments=R[k]["segments"],strides=R[k]["strides"]) for k in S]
        t=time.time();o=g.pool_map(g.cluster_maps,cj);ch=np.array([a for a,_ in o]).mean(0);own=np.concatenate([b for _,b in o],1)
        G=g.gpm(own).mean(1);bb=b(24,32);print("   fp",g.footprint(ch,lab).round(2),"GPM 25-50",G[25:50][:,bb].mean().round(3),"75-95",G[75:95][:,bb].mean().round(3),"t",round(time.time()-t))
E
date -u; python -W ignore cd1.py 2>&1 | tail -n +3; date -u
```

```
Wed Dec 30 01:52:26 UTC 2026
dip 1.7681834697723389
epochs [474, 516, 482, 427, 538, 386, 452, 602, 564, 489, 640, 500, 457, 549, 424]
n all 58.666666666666664 dipolar per subj [19, 21, 25, 27, 22, 24, 13, 16, 23, 25, 14, 32, 17, 17, 17] 20.8
clust 31.000455379486084
C 0 n 22 subj 13 rv 0.34 spread 507.0 dist 2.5 [ -0. -27.  60.]
   fp [0.74 1.01 1.02 0.83 1.42] GPM 25-50 -0.091 75-95 -0.013 t 57
C 1 n 19 subj 12 rv 0.317 spread 494.0 dist 3.7 [  1. -27.  59.]
   fp [0.62 1.02 0.99 0.81 1.04] GPM 25-50 -0.071 75-95 0.014 t 51
C 2 n 21 subj 12 rv 0.381 spread 472.0 dist 2.1 [  0. -27.  63.]
   fp [0.65 0.99 1.   0.86 0.9 ] GPM 25-50 -0.095 75-95 -0.01 t 52
C 3 n 22 subj 14 rv 0.357 spread 603.0 dist 6.4 [  0. -30.  57.]
   fp [0.71 1.03 1.   0.81 1.04] GPM 25-50 -0.071 75-95 -0.025 t 60
C 4 n 17 subj 11 rv 0.347 spread 418.0 dist 3.4 [ -0. -29.  62.]
   fp [0.79 1.02 1.   0.93 0.9 ] GPM 25-50 -0.131 75-95 0.014 t 49
D 0 n 13 subj 11 rv 0.052 spread 353.0 dist 22.1 [ -1. -18.  42.]
   fp [0.54 1.   0.99 0.9  0.58] GPM 25-50 0.071 75-95 0.006 t 50
D 1 n 13 subj 10 rv 0.048 spread 393.0 dist 23.3 [ -4. -18.  40.]
   fp [0.5  1.   0.99 0.97 0.52] GPM 25-50 0.1 75-95 0.031 t 44
D 2 n 10 subj 9 rv 0.032 spread 375.0 dist 24.1 [ -3. -37.  41.]
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > chk.py <<'E'
import sys,numpy as np,pandas as pd,json,urllib.request
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
from collections import Counter
B=g.list_files("1.0.2");A=g.list_files("1.0.0")
ch=g.read_table(g.recording(B,"sub-018","channels.tsv"));print("018 channels.tsv",len(ch),list(ch.name[-9:]),list(ch.units[-9:]))
ej=json.loads(g.get(g.recording(B,"sub-018","events.json")["urls"][0]));print("IC_Right described:", "IC_Right" in json.dumps(ej))
for s in ("sub-001","sub-018"):
    e=g.read_events(g.recording(B,s,"events.tsv"));print(s,"trial_type nonnull",e.trial_type.notna().sum(),"of",len(e),e.value.notna().sum())
def seqs(V,s):
    e=g.read_events(g.recording(V,s,"events.tsv"));n=e["name"].to_numpy();t=e.onset.to_numpy();c={}
    for cond,k in g.CONDITIONS.items():
        a,b=g.bounds(e,k);h=np.flatnonzero((n=="RightHS")&(t>=a)&(t<=b));c[cond]=Counter("".join({"RightHS":"R","LeftTO":"l","LeftHS":"L","RightTO":"r"}[x] for x in n[i:j+1] if x in g.ORDER) for i,j in zip(h[:-1],h[1:])).most_common(4)
    return c
print("008",seqs(B,"sub-008"));print("006",seqs(B,"sub-006"));print("016",seqs(B,"sub-016"));print("018",seqs(B,"sub-018"))
# timing of LTO relative to RHS in 008 
e=g.read_events(g.recording(B,"sub-008","events.tsv"))
try:
    r=json.load(urllib.request.urlopen("https://api.osf.io/v2/nodes/a8qcm/files/osfstorage/"));print("OSF",[ (x["attributes"]["name"],x["attributes"]["kind"],x["attributes"]["size"]) for x in r["data"]])
    for x in r["data"]:
        if x["attributes"]["kind"]=="folder":
            q=json.load(urllib.request.urlopen(x["relationships"]["files"]["links"]["related"]["href"]));print(x["attributes"]["name"],[ (y["attributes"]["name"],y["attributes"]["size"]) for y in q["data"]])
    print(json.load(urllib.request.urlopen("https://api.osf.io/v2/nodes/a8qcm/"))["data"]["attributes"]["title"])
except Exception as x: print("OSF",x)
# clock check
def acc(V,s):
    e=g.read_events(g.recording(V,s,"events.tsv"));f=g.recording(V,s,"eeg.fdt");d=json.loads(g.get(g.recording(V,s,"eeg.json")["urls"][0]))["RecordingDuration"];n=round(f["size"]/4/500/d);st=g.strides(e);W=[]
    for c in g.CONDS:
        q=st[(st.cond==c)&st.time_ok].iloc[20:80];a=q.start.min()-1;b=q.stop.max()+1.5
        x=np.frombuffer(g.get(f["urls"][0],int(a*500)*4*n,int(b*500)*4*n),"<f4").reshape(-1,n)[:,64:67];x=x-x.mean(0)
        W.append(np.mean([x[int((t-a)*500)-100:int((t-a)*500)+500] for t in q.start],0))
    lag=[];r0=[]
    for w in W[1:]:
        cc=[np.corrcoef(W[0][60:-60].ravel(),w[60+k:len(w)-60+k].ravel())[0,1] for k in range(-60,61)];lag.append((np.argmax(cc)-60)*2);r0.append(round(cc[60],2))
    return lag,r0
for s in ("sub-001","sub-008","sub-016","sub-017","sub-018"): print(s,"lag ms",*acc(B,s))
print("26",*acc(A,"sub-26"))
E
python -W ignore chk.py; sed -n 1,200p code/gaitEEG_postICAopt/task_gaitERSP_cluster.m | grep -v "^ *%" | sed -n 30,80p
```

```
018 channels.tsv 67 ['C2', 'FC4', 'FT8', 'F6', 'AF4', 'AF8', 'x_dir', 'y_dir', 'z_dir'] ['microV', 'microV', 'microV', 'microV', 'microV', 'microV', nan, nan, nan]
IC_Right described: False
sub-001 trial_type nonnull 0 of 4496 4496
sub-018 trial_type nonnull 0 of 6111 6111
008 {'ST even': [('RLrR', 118), ('RlLrR', 116), ('RrR', 2)], 'DT even': [('RlLrR', 221), ('RLrR', 17)], 'ST uneven': [('RlLrR', 232), ('RlLlrR', 16), ('RLlLrR', 13), ('RlLlrLR', 12)], 'DT uneven': [('RLrR', 111), ('RlLrR', 63), ('RrR', 16), ('RLLrR', 1)]}
006 {'ST even': [('RlLrR', 105), ('RLrR', 92), ('RrR', 39)], 'DT even': [('RlLrR', 202), ('RrR', 19), ('RLrR', 16)], 'ST uneven': [('RlLrR', 279), ('RlLlLrR', 3)], 'DT uneven': [('RrR', 178), ('RLrR', 9), ('RlLrR', 4), ('RR', 1)]}
016 {'ST even': [('RlLrR', 235), ('RLrR', 1)], 'DT even': [('RlLrR', 233), ('RlLR', 1), ('RlLLrR', 1)], 'ST uneven': [('RlLrR', 172), ('RlLlLR', 1)], 'DT uneven': [('RlLrR', 177), ('RlLlLR', 1)]}
018 {'ST even': [('RlLrR', 216)], 'DT even': [('RlLrR', 219), ('RlLR', 1)], 'ST uneven': [('RlLrR', 152), ('RlLR', 22), ('RlrLR', 3), ('RLrR', 1)], 'DT uneven': [('RlLrR', 179), ('RlrLR', 2), ('RlLR', 1)]}
OSF [('naj_gait.exp', 'file', 22229), ('naj_gait.sce', 'file', 9649), ('naj_gait_training.exp', 'file', 22265), ('naj_gait_training.sce', 'file', 6173), ('stimuli', 'folder', None)]
stimuli [('sound_1000.wav', 5514), ('sound_800.wav', 5514)]
Self-paced button pressing experiment
sub-001 lag ms [np.int64(16), np.int64(10), np.int64(64)] [np.float64(0.87), np.float64(0.94), np.float64(0.68)]
sub-008 lag ms [np.int64(-2), np.int64(12), np.int64(40)] [np.float64(0.99), np.float64(0.93), np.float64(0.8)]
sub-016 lag ms [np.int64(-24), np.int64(-14), np.int64(10)] [np.float64(0.86), np.float64(0.92), np.float64(0.97)]
sub-017 lag ms [np.int64(-120), np.int64(-120), np.int64(-120)] [np.float64(-0.19), np.float64(-0.19), np.float64(0.3)]
sub-018 lag ms [np.int64(-2), np.int64(-8), np.int64(-4)] [np.float64(0.99), np.float64(0.96), np
[... 11 more lines not kept]
```

**Agent**

In sub-017 the gait events don't line up with the head accelerometer the way they do in the other recordings. That could be a clock problem, so I'll test it properly in every recording.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > clk.py <<'E'
import sys,numpy as np,json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
B=g.list_files("1.0.2");A=g.list_files("1.0.0")
def run(a):
    V,s=a;e=g.read_events(g.recording(V,s,"events.tsv"));f=g.recording(V,s,"eeg.fdt");d=json.loads(g.get(g.recording(V,s,"eeg.json")["urls"][0]))["RecordingDuration"];n=round(f["size"]/4/500/d);st=g.strides(e);out=[]
    off=np.arange(-12,12.01,.1)
    for c in g.CONDS:
        q=st[(st.cond==c)&st.time_ok];a=q.start.min()-16;b=q.stop.max()+16
        x=np.frombuffer(g.get(f["urls"][0],int(a*500)*4*n,int(b*500)*4*n),"<f4").reshape(-1,n)[:,64:67][::5].astype(float)
        # strides time-normalised to 50 points
        t=(q.start.to_numpy()[:,None]+np.arange(50)/50*q.dt.to_numpy()[:,None]-a)
        L=[]
        for o in off:
            i=((t+o)*100).astype(int);w=x[i];w=w-w.mean((0,1));L.append((w.mean(0)**2).sum()/((w**2).mean(0).sum()))
        L=np.array(L);out.append((c,round(L[np.abs(off)<.05][0],2),round(L.max(),2),round(off[L.argmax()],1),round(np.median(L[np.abs(off)>8]),2)))
    return s,out
J=[(B,f"sub-{i:03d}") for i in (1,2,3,4,7,8,10,11,12,13,14,15,16,17,18)]+[(A,s) for s in("sub-07","sub-08","sub-13","sub-26")]
with ThreadPoolExecutor(3) as p:
    for s,o in p.map(run,J): print(s,"locking at 0 | max | at offset s | far:",o,flush=True)
E
date -u;python -W ignore clk.py;date -u
```

```
Wed Dec 30 02:02:40 UTC 2026
sub-001 locking at 0 | max | at offset s | far: [('ST even', np.float64(0.84), np.float64(0.84), np.float64(-0.0), np.float64(0.2)), ('DT even', np.float64(0.84), np.float64(0.84), np.float64(-0.0), np.float64(0.16)), ('ST uneven', np.float64(0.74), np.float64(0.75), np.float64(0.2), np.float64(0.12)), ('DT uneven', np.float64(0.79), np.float64(0.79), np.float64(-0.1), np.float64(0.03))]
sub-002 locking at 0 | max | at offset s | far: [('ST even', np.float64(0.9), np.float64(0.9), np.float64(0.1), np.float64(0.22)), ('DT even', np.float64(0.9), np.float64(0.9), np.float64(0.1), np.float64(0.28)), ('ST uneven', np.float64(0.83), np.float64(0.84), np.float64(0.2), np.float64(0.13)), ('DT uneven', np.float64(0.82), np.float64(0.82), np.float64(0.1), np.float64(0.14))]
sub-003 locking at 0 | max | at offset s | far: [('ST even', np.float64(0.92), np.float64(0.92), np.float64(0.1), np.float64(0.08)), ('DT even', np.float64(0.92), np.float64(0.92), np.float64(-0.0), np.float64(0.2)), ('ST uneven', np.float64(0.87), np.float64(0.87), np.float64(0.1), np.float64(0.13)), ('DT uneven', np.float64(0.84), np.float64(0.85), np.float64(0.1), np.float64(0.25))]
sub-004 locking at 0 | max | at offset s | far: [('ST even', np.float64(0.87), np.float64(0.87), np.float64(-0.0), np.float64(0.27)), ('DT even', np.float64(0.83), np.float64(0.84), np.float64(-0.1), np.float64(0.05)), ('ST uneven', np.float64(0.76), np.float64(0.76), np.float64(-0.0), np.float64(0.09)), ('DT uneven', np.float64(0.78), np.float64(0.78), np.float64(0.1), np.float64(0.15))]
sub-007 locking at 0 | max | at offset s | far: [('ST even', np.float64(0.83), np.float64(0.83), np.float64(-0.1), np.float64(0.15)), ('DT even', np.float64(0.81), np.float64(0.82), np.float64(-0.1), np.float64(0.26)), ('ST uneven', np.float64(0.72), np.float64(0.72), np.float64(-0.1), np.float64(0.15)), ('DT uneven', np.float64(0.72), np.float64(0.72), np.float64(0.1), np.float64(0.06))]
sub-008 locking at 0 |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > clk2.py <<'E'
import sys,numpy as np,json
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
B=g.list_files("1.0.2")
def acc(s,a,b):
    f=g.recording(B,s,"eeg.fdt");d=json.loads(g.get(g.recording(B,s,"eeg.json")["urls"][0]))["RecordingDuration"];n=round(f["size"]/4/500/d);a=max(a,0);b=min(b,d-.1)
    from concurrent.futures import ThreadPoolExecutor
    e=np.linspace(int(a*500),int(b*500),5).astype(int)
    with ThreadPoolExecutor(4) as p: x=np.concatenate(list(p.map(lambda k:np.frombuffer(g.get(f["urls"][0],e[k]*4*n,e[k+1]*4*n),"<f4").reshape(-1,n)[:,64:67][::5].astype(float).copy(),range(4))))
    return x,a
def lock(x,a,q,off):
    t=(q.start.to_numpy()[:,None]+np.arange(25)/25*q.dt.to_numpy()[:,None]-a);L=[]
    for o in off:
        i=((t+o)*100).astype(int);ok=(i.min(1)>=0)&(i.max(1)<len(x))
        if ok.sum()<20: L.append(np.nan);continue
        w=x[i[ok]];w=w-w.mean((0,1));L.append((w.mean(0)**2).sum()/((w**2).mean(0).sum()))
    return np.array(L)
for s in ("sub-017","sub-011","sub-010"):
    e=g.read_events(g.recording(B,s,"events.tsv"));st=g.strides(e);st=st[st.time_ok]
    x,a=acc(s,0 if s=="sub-017" else st.start.min()-40,1e9)
    if s=="sub-017":
        # when does the accelerometer say the participant walks?
        sd=np.array([x[i:i+500].std(0).mean() for i in range(0,len(x)-500,500)]);T=np.arange(len(sd))*5
        for c,k in g.CONDITIONS.items():
            u,v=g.bounds(e,k);print(s,c,"block",round(u),round(v),"acc sd in block",sd[(T>u+5)&(T<v-10)].mean().round(0),"60 s before",sd[(T>u-60)&(T<u-10)].mean().round(0),"events first/last RHS",st[st.cond==c].start.min().round(1),st[st.cond==c].stop.max().round(1))
    for c in g.CONDS:
        q=st[st.cond==c]
        off=np.arange(-600,600,.12) if s=="sub-017" else np.arange(-15,15,.05)
        L=lock(x,a,q,off);i=np.nanargmax(L);L2=lock(x,a,q.iloc[:50],off);j=np.nanargmax(L2);L3=lock(x,a,q.iloc[-50:],off);k=np.nanargmax(L3)
        # centre of the locking peak
        near=np.abs(off-off[i])<3; ce=(off[near]*np.nan_to_num(L[near]-L[near].min())**4).sum()/(np.nan_to_num(L[near]-L[near].min())**4).sum()
        print(s,c,"best",L[i].round(2),"at",off[i].round(2),"centre",ce.round(2),"| first 50:",L2[j].round(2),off[j].round(2),"last 50:",L3[k].round(2),off[k].round(2))
E
date -u;python -W ignore clk2.py;date -u
```

```
Wed Dec 30 02:03:27 UTC 2026
sub-017 ST even block 2410 2634 acc sd in block 211.0 60 s before 199.0 events first/last RHS 2411.8 2622.6
sub-017 DT even block 1857 2180 acc sd in block 172.0 60 s before 152.0 events first/last RHS 1858.5 2170.0
sub-017 ST uneven block 2207 2400 acc sd in block 209.0 60 s before 148.0 events first/last RHS 2208.8 2398.5
sub-017 DT uneven block 1622 1838 acc sd in block 164.0 60 s before 90.0 events first/last RHS 1623.4 1829.6
sub-017 ST even best 0.13 at 74.04 centre 74.02 | first 50: 0.75 33.24 last 50: 0.59 -2.76
sub-017 DT even best 0.09 at 75.24 centre 75.72 | first 50: 0.65 -5.52 last 50: 0.55 -2.88
sub-017 ST uneven best 0.14 at 2.52 centre 2.61 | first 50: 0.54 -1.2 last 50: 0.5 -2.28
sub-017 DT uneven best 0.08 at -14.76 centre -15.1 | first 50: 0.56 -3.36 last 50: 0.5 -4.08
sub-011 ST even best 0.77 at -0.5 centre -0.59 | first 50: 0.83 -0.65 last 50: 0.85 -0.9
sub-011 DT even best 0.76 at -1.1 centre -1.02 | first 50: 0.82 -0.65 last 50: 0.86 -0.75
sub-011 ST uneven best 0.7 at -0.75 centre -0.62 | first 50: 0.74 -0.8 last 50: 0.81 -0.6
sub-011 DT uneven best 0.67 at -0.55 centre -0.68 | first 50: 0.71 -0.7 last 50: 0.72 -0.65
sub-010 ST even best 0.82 at 0.05 centre -0.09 | first 50: 0.81 0.1 last 50: 0.86 0.1
sub-010 DT even best 0.84 at -0.1 centre -0.18 | first 50: 0.82 0.05 last 50: 0.85 -0.1
sub-010 ST uneven best 0.77 at -0.1 centre 0.07 | first 50: 0.75 0.15 last 50: 0.79 -0.05
sub-010 DT uneven best 0.76 at -0.05 centre -0.07 | first 50: 0.73 -0.2 last 50: 0.78 -0.15
Wed Dec 30 02:03:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > clk3.py <<'E'
exec(open("clk2.py").read().split('for s in ("sub-017"')[0])
from scipy import signal
for s in ("sub-010","sub-017","sub-015"):
    e=g.read_events(g.recording(B,s,"events.tsv"));st=g.strides(e);st=st[st.time_ok]
    x,a=acc(s,st.start.min()-30,st.stop.max()+30)
    y=signal.sosfiltfilt(signal.butter(3,[.5,8],"band",fs=100,output="sos"),x,axis=0)
    for c in g.CONDS:
        q=st[st.cond==c];mid=q.start.to_numpy();r=[];E=[];C=[];Tm=[]
        for u in np.arange(mid[0]+6,mid[-1]-6,6):
            w=y[int((u-a-6)*100):int((u-a+6)*100)];f=np.abs(np.fft.rfft(w*np.hanning(len(w))[:,None],2**17,axis=0))**2
            w=w-w.mean(0);ac=sum(signal.correlate(w[:,k],w[:,k],"full") for k in range(3))[len(w)-1:]
            ev=q.dt[(mid>u-6)&(mid<u+6)]
            if len(ev)<6: continue
            lo,hi=int(80),int(160);k=lo+np.argmax(ac[lo:hi]);E.append(ev.mean());C.append(k/100);Tm.append(u)
        E,C=np.array(E),np.array(C);ok=np.abs(C/E-1)<.15
        print(s,c,"n",len(E),"median ratio acc/events",np.median(C/E).round(4),"IQR",np.quantile(C/E,[.25,.75]).round(3),"corr",np.corrcoef(E[ok],C[ok])[0,1].round(2))
E
python -W ignore clk3.py
cat > clk4.py <<'E'
exec(open("clk2.py").read().split('for s in ("sub-017"')[0])
s="sub-017";e=g.read_events(g.recording(B,s,"events.tsv"));st=g.strides(e);st=st[st.time_ok]
x,a=acc(s,1500,2729)
# scan clock rate and offset jointly: t_eeg = t + o + r*(t-t_mid)
for c in g.CONDS:
    q=st[st.cond==c];mid=q.start.mean();best=[]
    for r in np.arange(-.06,.0601,.001):
        p=q.copy();p["start"]=mid+(q.start-mid)*(1+r);p["dt"]=q.dt*(1+r)
        off=np.arange(-25,25,.1);L=lock(x,a,p,off);i=np.nanargmax(L);best.append((L[i],r,off[i]))
    best.sort(reverse=True);print(c,"mid",round(mid),[(round(u,2),round(v,3),round(w,1)) for u,v,w in best[:4]])
v=e.dropna(subset=["value"]);print(v[v.value.isin(["RightHS","LeftHS","start_difficult_button","end_experiment","RightStep"])].groupby("value").onset.agg(["min","max","size"]))
E
python -W ignore clk4.py; date -u
```

```
sub-010 ST even n 46 median ratio acc/events 0.9978 IQR [0.994 1.001] corr 0.8
sub-010 DT even n 46 median ratio acc/events 0.9974 IQR [0.988 1.   ] corr 0.81
sub-010 ST uneven n 39 median ratio acc/events 0.9993 IQR [0.996 1.001] corr 0.92
sub-010 DT uneven n 38 median ratio acc/events 0.9984 IQR [0.996 1.001] corr 0.94
sub-017 ST even n 33 median ratio acc/events 1.0023 IQR [0.998 1.004] corr 0.91
sub-017 DT even n 50 median ratio acc/events 1.0019 IQR [0.997 1.006] corr 0.92
sub-017 ST uneven n 29 median ratio acc/events 0.9998 IQR [0.997 1.003] corr 0.97
sub-017 DT uneven n 33 median ratio acc/events 1.0005 IQR [0.992 1.005] corr 0.84
sub-015 ST even n 50 median ratio acc/events 0.999 IQR [0.997 1.002] corr 0.91
sub-015 DT even n 53 median ratio acc/events 0.9974 IQR [0.995 0.999] corr 0.92
sub-015 ST uneven n 43 median ratio acc/events 0.9988 IQR [0.996 1.001] corr 0.96
sub-015 DT uneven n 44 median ratio acc/events 0.9986 IQR [0.994 1.003] corr 0.95
ST even mid 2517 [(np.float64(0.79), np.float64(0.004), np.float64(-1.4)), (np.float64(0.64), np.float64(0.003), np.float64(-1.4)), (np.float64(0.29), np.float64(0.005), np.float64(-1.6)), (np.float64(0.16), np.float64(0.002), np.float64(-0.5))]
DT even mid 2015 [(np.float64(0.77), np.float64(0.004), np.float64(-3.9)), (np.float64(0.56), np.float64(0.003), np.float64(-1.8)), (np.float64(0.22), np.float64(0.005), np.float64(-6.3)), (np.float64(0.11), np.float64(0.002), np.float64(1.6))]
ST uneven mid 2300 [(np.float64(0.76), np.float64(0.004), np.float64(-2.1)), (np.float64(0.66), np.float64(0.003), np.float64(-2.6)), (np.float64(0.43), np.float64(0.005), np.float64(-1.4)), (np.float64(0.3), np.float64(0.002), np.float64(-3.4))]
DT uneven mid 1726 [(np.float64(0.72), np.float64(0.004), np.float64(-4.6)), (np.float64(0.65), np.float64(0.003), np.float64(-4.1)), (np.float64(0.35), np.float64(0.005), np.float64(-5.1)), (np.float64(0.27), np.float64(0.002), np.float64(-3.0))]
                                min         
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
s=s.replace('''# ---------------------------------------------------------------- preprocessing
''','''# ---------------------------------------------------------------- the clock of the gait events
def head_acceleration(job):
    """The head accelerometer (channels x_dir, y_dir, z_dir) at 100 Hz over the four walks."""
    st = job["strides"]
    start, stop = max(st.start.min() - 20, 0), min(st.stop.max() + 20, job["duration"] - 0.1)
    a, b = int(start * 500), int(stop * 500)
    step, edges = 4 * job["n_chan"], np.linspace(a, b, 5).astype(int)
    with ThreadPoolExecutor(4) as pool:
        parts = pool.map(lambda k: np.frombuffer(get(job["fdt"]["urls"][0], edges[k] * step, edges[k + 1] * step),
                                                 "<f4").reshape(-1, job["n_chan"])[:, 64:67].copy(), range(4))
    return np.concatenate(list(parts))[::5].astype(float), a / 500


def stride_waveform(acc, t0, st, offset=0.0, rate=0.0, mid=0.0, points=25):
    """Head acceleration of each stride on a common 0 to 100% axis, with the event times moved to
    t + offset + rate * (t - mid). Returns the mean waveform and the locking, the share of the
    variance that the mean waveform explains (1 when every stride is alike, near 0 when the events
    are unrelated to the movement)."""
    s = st[st.time_ok]
    t = s.start.to_numpy()[:, None] + np.arange(points) / points * s.dt.to_numpy()[:, None]
    i = ((t + offset + rate * (t - mid) - t0) * 100).astype(int)
    i = i[(i.min(1) >= 0) & (i.max(1) < len(acc))]
    w = acc[i] - acc[i].mean((0, 1))
    mean = w.mean(0)
    return mean, (mean ** 2).sum() / (w ** 2).mean(0).sum()


def circular_lag(wave, template):
    """Shift, as a fraction of a stride (-0.5 to 0.5), that best aligns a waveform to a template."""
    n = len(wave)
    fit = [np.corrcoef(np.roll(wave, -k, 0).ravel(), template.ravel())[0, 1] for k in range(n)]
    k = int(np.argmax(fit))
    return (k if k <= n // 2 else k - n) / n, fit[k], fit[0]


def fit_clock(acc, t0, st, template):
    """Offset and rate of the gait events' clock against the EEG file's, from the summed locking
    of the four walks, then the phase within the stride from the template of other participants."""
    mid = st.start.mean()
    walks = [st[st.cond == c] for c in CONDS]
    score = lambda o, r: np.mean([stride_waveform(acc, t0, w, o, r, mid, 12)[1] for w in walks])
    grid = [(score(o, r), o, r) for r in np.arange(-0.006, 0.00601, 0.0005) for o in np.arange(-6, 6.01, 0.2)]
    _, o, r = max(grid)
    fine = [(score(u, v), u, v) for v in r + np.arange(-5, 6) * 1e-4 for u in o + np.arange(-6, 7) * 0.1]
    best, o, r = max(fine)
    wave = stride_waveform(acc, t0, st, o, r, mid, 50)[0]
    lag, _, _ = circular_lag(wave, template)
    return {"offset": o + lag * st.dt[st.time_ok].mean(), "rate": r, "mid": mid, "locking": best}


def move(st, clock):
    out = st.copy()
    for col in ("start", "stop"):
        out[col] = st[col] + clock["offset"] + clock["rate"] * (st[col] - clock["mid"])
    return out


# ---------------------------------------------------------------- preprocessing
''')
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; cat > clk5.py <<'E'
import sys,numpy as np,time
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
from concurrent.futures import ThreadPoolExecutor
B=g.list_files("1.0.2");A=g.list_files("1.0.0");D=[f"sub-{i:03d}" for i in (1,2,3,4,7,8,10,11,12,13,14,15,16,17,18)]
J=g.make_jobs(B,A,D,{"sub-005*":"sub-07","sub-006*":"sub-08","sub-009*":"sub-13","sub-019*":"sub-26"},[1])
t=time.time()
with ThreadPoolExecutor(3) as p: AC=dict(zip(J,p.map(g.head_acceleration,J.values())))
print("read",time.time()-t);W={};
nz=lambda w:w/np.linalg.norm(w)
for k in J: W[k]={c:g.stride_waveform(*AC[k],J[k]["strides"][J[k]["strides"].cond==c],points=50) for c in g.CONDS}
for k in J:
    T=np.mean([nz(W[o][c][0]) for o in J if o not in (k,"sub-011","sub-017") for c in g.CONDS],0)
    print(k,"lock",[round(W[k][c][1],2) for c in g.CONDS],"lag",[ (round(l,2),round(a,2),round(b,2)) for l,a,b in (g.circular_lag(nz(W[k][c][0]),T) for c in g.CONDS)])
for k in ("sub-011","sub-017","sub-010","sub-008","sub-001"):
    t=time.time();T=np.mean([nz(W[o][c][0]) for o in J if o not in (k,"sub-011","sub-017") for c in g.CONDS],0)
    f=g.fit_clock(*AC[k],J[k]["strides"],T);m=g.move(J[k]["strides"],f);w=g.stride_waveform(*AC[k],m,points=50);print(k,f,"after: lock",round(w[1],2),"lag",g.circular_lag(w[0],T),round(time.time()-t))
E
python -W ignore clk5.py; date -u
```

```
read 7.900219202041626
sub-001 lock [np.float64(0.83), np.float64(0.84), np.float64(0.73), np.float64(0.79)] lag [(0.0, np.float64(0.92), np.float64(0.92)), (0.0, np.float64(0.92), np.float64(0.92)), (0.0, np.float64(0.95), np.float64(0.95)), (0.0, np.float64(0.96), np.float64(0.96))]
sub-002 lock [np.float64(0.9), np.float64(0.9), np.float64(0.83), np.float64(0.82)] lag [(0.0, np.float64(0.94), np.float64(0.94)), (0.0, np.float64(0.94), np.float64(0.94)), (0.0, np.float64(0.94), np.float64(0.94)), (0.0, np.float64(0.94), np.float64(0.94))]
sub-003 lock [np.float64(0.92), np.float64(0.92), np.float64(0.87), np.float64(0.85)] lag [(0.0, np.float64(0.92), np.float64(0.92)), (0.0, np.float64(0.92), np.float64(0.92)), (0.0, np.float64(0.93), np.float64(0.93)), (0.0, np.float64(0.94), np.float64(0.94))]
sub-004 lock [np.float64(0.86), np.float64(0.83), np.float64(0.75), np.float64(0.78)] lag [(0.02, np.float64(0.92), np.float64(0.9)), (0.02, np.float64(0.92), np.float64(0.91)), (0.0, np.float64(0.96), np.float64(0.96)), (0.0, np.float64(0.96), np.float64(0.96))]
sub-007 lock [np.float64(0.83), np.float64(0.82), np.float64(0.72), np.float64(0.72)] lag [(0.02, np.float64(0.91), np.float64(0.88)), (0.02, np.float64(0.91), np.float64(0.87)), (0.02, np.float64(0.9), np.float64(0.87)), (0.02, np.float64(0.89), np.float64(0.86))]
sub-008 lock [np.float64(0.82), np.float64(0.83), np.float64(0.64), np.float64(0.66)] lag [(0.0, np.float64(0.92), np.float64(0.92)), (0.0, np.float64(0.93), np.float64(0.93)), (0.02, np.float64(0.95), np.float64(0.94)), (0.02, np.float64(0.96), np.float64(0.93))]
sub-010 lock [np.float64(0.84), np.float64(0.85), np.float64(0.77), np.float64(0.77)] lag [(0.02, np.float64(0.86), np.float64(0.86)), (0.02, np.float64(0.86), np.float64(0.86)), (0.02, np.float64(0.92), np.float64(0.92)), (0.02, np.float64(0.94), np.float64(0.94))]
sub-011 lock [np.float64(0.72), np.float64(0.66), np.float64(0.65), np.float64(0.62)] lag [(0.16, np.float64(0.95), np.float64(-
[... 18 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/d4a2bee2c1055d402f9b5ccf745a2398/dataviz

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
cd $TMPDIR; . v/bin/activate; cat > rerun.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
from concurrent.futures import ThreadPoolExecutor
if __name__=="__main__":
    B=g.list_files("1.0.2");D=[f"sub-{i:03d}" for i in (1,2,3,4,7,8,10,11,12,13,14,15,16,17,18)]
    import zlib
    s0=zlib.crc32(b"jacobsen-2022-mobile/gpm-cz-pattern-all-conditions")
    J=g.make_jobs(B,B,D,{},[s0])
    with ThreadPoolExecutor(3) as p: AC=dict(zip(J,p.map(g.head_acceleration,J.values())))
    nz=lambda w:w/np.linalg.norm(w)
    T=np.mean([nz(g.stride_waveform(*AC[k],J[k]["strides"][J[k]["strides"].cond==c],points=50)[0]) for k in D if k not in("sub-011","sub-017") for c in g.CONDS],0)
    jj={}
    for k in ("sub-011","sub-017"): J[k]["alt_strides"]=g.move(J[k]["strides"],g.fit_clock(*AC[k],J[k]["strides"],T));jj[k]=J[k]
    r=g.run_jobs(jj)
    for k,v in r.items():
        o=pickle.load(open(f"res_{k}.pkl","rb"));print(k,"same main",np.abs(o["versions"]["main"]["350"]["all"]-v["versions"]["main"]["350"]["all"]).max());v["reseeded"]=o["reseeded"];v["bads"]=o["bads"];pickle.dump(v,open(f"res_{k}.pkl","wb"))
    B2={k:(g.bounds(J[k]["events"],"standing"),{c:g.bounds(J[k]["events"],n) for c,n in g.CONDITIONS.items()}) for k in D}
    pickle.dump(B2,open("bounds.pkl","wb"))
E
python -W ignore rerun.py 2>&1 | grep -v onnx; date -u
```

```
sub-011 179 s
sub-017 182 s
sub-011 same main 0.0
sub-017 same main 0.0
Wed Dec 30 02:10:11 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n -i -A14 "categorical\b.*\|diverging" /tmp/claude-1001/bundled-skills/2.1.354/d4a2bee2c1055d402f9b5ccf745a2398/dataviz/references/palette.md | grep "#" | head -30; cd entries/jacobsen-2022-mobile; cat >> gaiteeg.py <<'E'


# ---------------------------------------------------------------- group samples
def sample(results, tables, members, version="main", rule="350", raw_rule="350", zero_rows=False, seed=0):
    """Group arrays for a list of participants (a name ending in ~ uses the recording's second set of
    gait events). all: cleaned ERSP of all conditions; cond: per condition; before: with the eye
    components removed but no spectral PCA; raw: without attenuation. zero_rows lowers each map by
    20 log10(kept / detected), as the released code's average with rows of zeros does. seed > 0
    takes the run with another random draw in the channel rejection."""
    out = {k: [] for k in ("all", "cond", "raw", "kept", "raw_kept", "detected")}
    for m in members:
        name, alt = m.rstrip("~"), "_alt" if m.endswith("~") else ""
        r = results[name]
        if seed:
            again = r["reseeded"][seed]
            clean, raw = again["main"], again["raw"]
        else:
            clean, raw = r["versions"][version + alt][rule], r["versions"]["raw" + alt][raw_rule]
        n = tables[m].groupby("cond").size().reindex(CONDS).to_numpy()

        def lower(w):
            a, c = w["all"].astype(float), w["cond"].astype(float)
            if zero_rows:
                a = a + 20 * np.log10(w["kept"].sum() / n.sum())
                c = c + 20 * np.log10(w["kept"] / n)[:, None, None, None]
            return a, c
        a, c = spca(*lower(clean))
        out["all"].append(a)
        out["cond"].append(c)
        out["raw"].append(lower(raw)[0])
        out["kept"].append(clean["kept"])
        out["raw_kept"].append(raw["kept"])
        out["detected"].append(n)
    return {k: np.array(v) for k, v in out.items()}
E
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
35-  --surface-1:      #191919;
47:## Categorical palette
54-| 1 | blue | `#257de0` | `#338ced` |
55-| 2 | orange | `#f47230` | `#e76624` |
56-| 3 | aqua | `#00b894` | `#00a888` |
57-| 4 | yellow | `#f2a600` | `#d28e05` |
58-| 5 | magenta | `#ee7fac` | `#e24d8b` |
59-| 6 | green | `#008a17` | `#0aac23` |
60-| 7 | violet | `#6a4ce2` | `#9887ef` |
61-| 8 | red | `#ec4647` | `#eb6263` |
98-| 100 | `#cce3fd` | 250 | `#84b9f3` | 400 | `#338ced` | 550 | `#1b64be` |
99-| 150 | `#b6d5f8` | 300 | `#6aabf1` | 450 | `#257de0` | 600 | `#1757ac` |
100-| 200 | `#9dc8f7` | 350 | `#519ced` | 500 | `#2370cd` | 650 | `#0f4a96` |
101-| | | | | | | 700 | `#0e3d7e` |
107-must still clear 2:1: on light, start no lighter than **step 250** (`#84b9f3`,
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > cells.py <<'PY'
# list of (kind, tags, text). RESULT markdown is filled from results.json-like dict R
def cells(R):
    C=[]
    md=lambda t:C.append(("markdown",[],t.strip()))
    co=lambda t,*tags:C.append(("code",list(tags),t.strip()))
    res=lambda k:md("**Result: "+R.get(k,"TODO.**"))
    md(R["header"])
    co('''
import json
import time
import warnings
import zipfile
import io
import zlib
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats

import gaiteeg as g

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_colwidth", 70, "display.max_rows", 200)
STARTED = time.time()
KEY = "jacobsen-2022-mobile/"
seed_of = lambda claim, k=0: zlib.crc32((KEY + claim).encode()) + 1000 * k
FILES, EARLIER = g.list_files(g.VERSION), g.list_files(g.EARLIER)
SUBJECTS = [f"sub-{i:03d}" for i in range(1, 20)]
print(f"{g.DATASET} {g.VERSION}: {len(FILES)} files; {g.EARLIER}: {len(EARLIER)} files")
''')
    md('''## Data check

What the snapshot holds, checked against its description, its earlier snapshot and the paper. Each problem has a cell of its own.''')
    co('''
people, before = g.read_table(FILES["participants.tsv"]), g.read_table(EARLIER["participants.tsv"])
print("Participants:", len(people), "; gender", people.gender.value_counts().to_dict(),
      f"; age {people.age.mean():.1f} +/- {people.age.std():.1f} ({people.age.min()} to {people.age.max()}), handedness",
      people.handedness.unique().tolist())
print("Paper: 19 analysed, 13 female, 6 male, age 25 +/- 4.\\n")
rows = []
for s in SUBJECTS:
    fdt, meta = g.recording(FILES, s, "eeg.fdt"), json.loads(g.get(g.recording(FILES, s, "eeg.json")["urls"][0]))
    ev = g.read_events(g.recording(FILES, s, "events.tsv"))
    b = {k: g.bounds(ev, k) for k in ["standing", *g.CONDITIONS.values()]}
    described = meta["EEGChannelCount"] + meta["MiscChannelCount"]
    rows.append({"subject": s, "sidecar_s": meta["RecordingDuration"], "channels": described,
                 "file_s": fdt["size"] / 4 / 500 / described, "events": len(ev), "last_event_s": ev.onset.max(),
                 **{k + "_s": v[1] - v[0] for k, v in b.items()}, "RHS": (ev["name"] == "RightHS").sum(),
                 "id": fdt["id"][:22] + fdt["id"][-12:]})
inventory = pd.DataFrame(rows)
print(inventory.round(1).to_string(index=False))
print("\\nUnits: microvolts and seconds in the sidecars; EEG at 500 Hz. Block lengths are 2.8 to 5.7 min of walking and 4 min of standing.")
''',"sanity")
    co('''
# Recordings deposited more than once: the same checksum for the EEG binary under two subjects.
for tag, files in ((g.VERSION, FILES), (g.EARLIER, EARLIER), ("1.0.1", g.list_files("1.0.1"))):
    ids = pd.Series({name.split("/")[0]: f["id"] for name, f in files.items() if name.endswith("eeg.fdt")})
    print(tag, "EEG files", len(ids), "distinct", ids.nunique(), "repeated:", [sorted(v.index) for _, v in ids.groupby(ids) if len(v) > 1])
old = pd.Series({f["id"]: name.split("/")[0] for name, f in EARLIER.items() if name.endswith("eeg.fdt")})
for a, b in (("sub-005", "sub-007"), ("sub-006", "sub-008"), ("sub-009", "sub-013")):
    ea, eb = (g.recording(FILES, s, "events.tsv")["id"] for s in (a, b))
    lost = before.index[(before.gender == people.gender[int(a[-3:]) - 1]) & (before.age == people.age[int(a[-3:]) - 1])]
    print(f"{a} = {b}: same events file {ea == eb}; both hold what {g.EARLIER} calls {old[g.recording(FILES, b, 'eeg.fdt')['id']]};",
          "participants.tsv:", *people.loc[people.participant_id.isin([a, b])].iloc[:, :3].values.tolist(),
          f"; {g.EARLIER} subjects with the gender and age of {a}: {before.participant_id[lost].tolist()}")
''',"finding-duplicate-recordings")
    co('''
# sub-019: the EEG binary stops long before the events do; the earlier snapshot has it whole, as sub-26.
f, whole = g.recording(FILES, "sub-019", "eeg.fdt"), g.recording(EARLIER, "sub-26", "eeg.fdt")
print("sub-019 bytes", f["size"], "=", round(f["size"] / 4 / 67 / 500, 1), "s of 67 channels; whole samples:", f["size"] % (4 * 67) == 0)
print("sidecar", inventory.sidecar_s[18], "s; first walk starts at", g.read_events(g.recording(FILES, "sub-019", "events.tsv")).pipe(lambda e: g.bounds(e, "difficult"))[0].round(1), "s")
print(g.EARLIER, "sub-26 bytes", whole["size"], "=", round(whole["size"] / 4 / 67 / 500, 1), "s")
ea, eb = g.read_events(g.recording(FILES, "sub-019", "events.tsv")), g.read_events(g.recording(EARLIER, "sub-26", "events.tsv"))
print("same events:", len(ea) == len(eb) and np.allclose(ea.onset, eb.onset))
''',"finding-truncated-recording")
    co('''
# sub-018: 73 channels in the binary, 67 in its description, and gait events under undocumented names.
f = g.recording(FILES, "sub-018", "eeg.fdt")
print("channels.tsv rows", len(g.read_table(g.recording(FILES, "sub-018", "channels.tsv"))), "; channels that fit the sidecar's duration:", f["size"] / 4 / 500 / 3260.758)
for n in (67, 73):
    x = np.frombuffer(g.get(f["urls"][0], 1700 * 500 * n * 4, 1705 * 500 * n * 4), "<f4").reshape(-1, n)[:, :64]
    print(f"read as {n} channels, 5 s of standing: median channel SD {np.median(x.std(0)):.1f} microvolts")
raw_names = g.read_table(g.recording(FILES, "sub-018", "events.tsv")).value
doc = g.get(g.recording(FILES, "sub-018", "events.json")["urls"][0]).decode()
print({n: (int((raw_names == n).sum()), "described" if n in doc else "not described") for n in ("RightHS", "LeftTO", "LeftHS", "RightTO", *g.ALIASES)})
''',"finding-sub-018-description")
    co('''
# Gait events: how many of the strides within the time limits have the four events in order.
TABLES = {s: g.strides(g.read_events(g.recording(FILES, s, "events.tsv"))) for s in SUBJECTS}
OLD = {"sub-005*": "sub-07", "sub-006*": "sub-08", "sub-009*": "sub-13", "sub-019*": "sub-26"}
for new, name in OLD.items():
    TABLES[new] = g.strides(g.read_events(g.recording(EARLIER, name, "events.tsv")))
share = pd.DataFrame({s: t[t.time_ok].groupby("cond").order_ok.mean().reindex(g.CONDS) for s, t in TABLES.items()}).T
print("Share of strides of 0.5 to 1.5 s with the order RHS, LTO, LHS, RTO, RHS (names with * are from 1.0.0):")
print(share.round(2).to_string())
total = pd.DataFrame({s: t.agg({"time_ok": "sum", "plausible": "sum", "dt": "size"}) for s, t in TABLES.items()}).T
print("\\nStrides out of the time limits:", int((total.dt - total.time_ok).sum()), "of", int(total.dt.sum()))
''',"finding-gait-event-order")
    md('''### Do the gait events share the EEG's clock?

The gait events come from foot sensors with their own clock (Methods, Materials), the head accelerometer is in the EEG file. If the clocks agree, the head's acceleration repeats from stride to stride when cut at the heel strikes. *Locking* is the share of its variance that the mean stride explains, and *lag* is the shift, as a share of the stride, that best aligns the mean stride with that of the other participants.''')
    co('''
DISTINCT = [s for s in SUBJECTS if s not in ("sub-005", "sub-006", "sub-009", "sub-019")]   # readable, each once
SEEDS = [seed_of("gpm-cz-pattern-all-conditions", k) for k in range(5)]
JOBS = g.make_jobs(FILES, EARLIER, DISTINCT, OLD, SEEDS)
with ThreadPoolExecutor(3) as pool:
    HEAD = dict(zip(JOBS, pool.map(g.head_acceleration, JOBS.values())))
unit = lambda w: w / np.linalg.norm(w)
part = lambda k, c: JOBS[k]["strides"][JOBS[k]["strides"].cond == c]
WAVE = {k: {c: g.stride_waveform(*HEAD[k], part(k, c), points=50) for c in g.CONDS} for k in JOBS}
SUSPECT = ["sub-011", "sub-017"]
template = lambda k: np.mean([unit(WAVE[o][c][0]) for o in JOBS if o not in (k, *SUSPECT) for c in g.CONDS], 0)
rows = []
for k in JOBS:
    lags = [g.circular_lag(unit(WAVE[k][c][0]), template(k)) for c in g.CONDS]
    shifted = np.mean([g.stride_waveform(*HEAD[k], part(k, c), offset=10)[1] for c in g.CONDS])
    rows.append([k, *[WAVE[k][c][1] for c in g.CONDS], shifted, *[v[0] for v in lags]])
clock_table = pd.DataFrame(rows, columns=["recording", *["lock " + c for c in g.CONDS], "lock, events 10 s late", *["lag " + c for c in g.CONDS]])
print(clock_table.round(2).to_string(index=False))
CLOCKS = {k: g.fit_clock(*HEAD[k], JOBS[k]["strides"], template(k)) for k in SUSPECT}
print()
for k, c in CLOCKS.items():
    moved = g.move(JOBS[k]["strides"], c)
    wave, lock = g.stride_waveform(*HEAD[k], moved, points=50)
    first, last = moved.start.min() - JOBS[k]["strides"].start.min(), moved.stop.max() - JOBS[k]["strides"].stop.max()
    print(f"{k}: the events fit the EEG file when moved by {first:.2f} s at the first stride and {last:.2f} s at the last (rate {100 * c['rate']:.2f}%); "
          f"locking over all strides {g.stride_waveform(*HEAD[k], JOBS[k]['strides'])[1]:.2f} before, {lock:.2f} after; "
          f"correlation with the others' mean stride {np.corrcoef(wave.ravel(), template(k).ravel())[0, 1]:.2f} after")
same = g.read_events(g.recording(EARLIER, "sub-17", "events.tsv"))
now = g.read_events(g.recording(FILES, "sub-011", "events.tsv"))
rhs = lambda e: e.onset[e["name"] == "RightHS"].to_numpy()
print("sub-011 has the same right heel strikes as sub-17 of 1.0.0:", len(rhs(same)) == len(rhs(now)) and np.allclose(rhs(same), rhs(now), atol=1e-3))
''',"finding-gait-event-clock")
    md('''The other recordings lock well and lie within 6% of a stride of the common waveform. In sub-011 the events come late by most of a stride, and in sub-017 they run at another rate, so that a heel strike in the table falls anywhere in the EEG's stride. The criterion takes the gait events stored with the recordings, as the paper did, so the main results use them as they are. A variant uses the corrected times of these two.

### Did the paper's own analysis hold the repeated recordings?

The authors' repository (tag v1.0.1) keeps the per-participant stride times that went into the paper's ANOVA. They are read here only to compare.''')
    co('''
def jasp(name):
    """Data of one of the authors' JASP files (columns of 8-byte numbers or 4-byte labels)."""
    z = zipfile.ZipFile(io.BytesIO(g.get(g.CODE_URL + "behavioral_analysis_JASP/" + name)))
    meta, labels, raw = json.loads(z.read("metadata.json"))["dataSet"], json.loads(z.read("xdata.json")), z.read("data.bin")
    at, out = 0, {}
    for field in meta["fields"]:
        kind = "<f8" if field["type"] == "number" else "<i4"
        v = np.frombuffer(raw, kind, meta["rowCount"], at)
        at += v.nbytes
        names = {a[0]: a[1] for a in labels[field["name"]]["labels"]} if kind == "<i4" else None
        out[field["name"]] = v if names is None else [names.get(int(i)) for i in v]
    return pd.DataFrame(out)

COLS = {"ST even": "STeasy", "DT even": "DTeasy", "ST uneven": "STdifficult", "DT uneven": "DTdifficult"}
theirs = jasp("sub-all_strideTime.jasp")[list(COLS.values())].set_axis(g.CONDS, axis=1).set_axis(SUBJECTS)
theirs_cv = jasp("sub-all_strideTimeVar.jasp")[list(COLS.values())].set_axis(g.CONDS, axis=1).set_axis(SUBJECTS)
mean_time = lambda members, col="time_ok": pd.DataFrame({s: TABLES[s][TABLES[s][col]].groupby("cond").dt.mean().reindex(g.CONDS) for s in members}).T
print("Stride times in the authors' file, s:")
print(theirs.loc[["sub-005", "sub-007", "sub-006", "sub-008", "sub-009", "sub-013"]].round(4).to_string())
twice = [(a, b) for i, a in enumerate(SUBJECTS) for b in SUBJECTS[i + 1:] if np.allclose(theirs.loc[a], theirs.loc[b])]
print("Pairs of participants with identical values in all four conditions:", twice)
gap = (mean_time(SUBJECTS) - theirs).abs()
print(f"Difference from the values computed here from {g.VERSION} (time limits only, as the code): median {1000 * np.median(gap):.1f} ms, largest {1000 * gap.to_numpy().max():.1f} ms ({gap.max(axis=1).idxmax()})")
''',"finding-paper-counts-duplicates")
    md('''The paper's 19 rows are the 19 folders of 1.0.2. So three of its participants are in the analysis twice, and three others are missing. The protocol counts each recording once, so the **main results here rest on the distinct recordings of 1.0.2**: 16 with gait events, 15 of them with whole EEG. Two more samples are shown for every claim:

- **19 restored**: these with the four recordings that 1.0.2 lost, read from the published snapshot 1.0.0, so 19 different people;
- **paper's 19 folders**: the folders of 1.0.2 as the paper used them, repeats included.

## Behaviour''')
    co('''
BEHAVED = [s for s in SUBJECTS if s not in ("sub-005", "sub-006", "sub-009")]
SAMPLES = {"main, 16 distinct": BEHAVED, "19 restored": BEHAVED + ["sub-005*", "sub-006*", "sub-009*"], "paper's 19 folders": SUBJECTS}
cv = lambda x: 100 * x.std(ddof=1) / x.mean()
MEASURES = {"stride time": lambda x: x.mean(), "variability": cv}
TESTS, MEANS = {}, []
for label, members in SAMPLES.items():
    for rule, col in (("order and time", "plausible"), ("time only", "time_ok")):
        for m, fun in MEASURES.items():
            y = pd.DataFrame({s: TABLES[s][TABLES[s][col]].groupby("cond").dt.agg(fun).reindex(g.CONDS) for s in members}).T
            TESTS[label, rule, m] = g.rm_anova(y)
            MEANS.append([m, label, rule, *y.mean()])
            if label.startswith("main") and rule.startswith("order"):
                main_values = {**globals().get("main_values", {}), m: y}
for m, y in (("stride time", theirs), ("variability", theirs_cv)):
    TESTS["authors' file", "", m] = g.rm_anova(y)
    MEANS.append([m, "authors' file", "", *y.mean()])
print("Condition means (s and %):")
print(pd.DataFrame(MEANS, columns=["measure", "sample", "strides kept by", *g.CONDS]).sort_values("measure", kind="stable").round(3).to_string(index=False))

def anova_rows(measure, effect):
    d = pd.DataFrame({k[:2]: t.loc[effect] for k, t in TESTS.items() if k[2] == measure}).T
    print(d.assign(F=d.F.round(2), p=d.p.map("{:.2g}".format), eta2p=d.eta2p.round(3), d=d.d.round(3)).to_string())

fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
for ax, (m, y), unit_ in zip(axes, main_values.items(), ("s", "%")):
    for task, color in (("ST", "#257de0"), ("DT", "#f47230")):
        v = y[[task + " even", task + " uneven"]]
        ax.errorbar([0, 1], v.mean(), v.sem(), color=color, lw=2, marker="o", ms=8, label={"ST": "single task", "DT": "dual task"}[task])
    ax.set(xticks=[0, 1], xticklabels=["even", "uneven"], xlim=(-.3, 1.3), ylabel=f"{m} ({unit_})")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].legend(frameon=False)
fig.suptitle("Mean and standard error, 16 distinct participants")
plt.tight_layout(); plt.show()
''')
    Q=R["quotes"]
    def claim(cid,code,extra=None):
        md(f"### {cid}\n\n> {Q[cid]}"+("\n\n"+extra if extra else ""))
        co(code,"claim:"+cid)
        res(cid)
    claim("terrain-difficulty-rating",'''
ratings = jasp("naj_surface_difficulty.jasp")
even, uneven = (ratings[c].astype(int).to_numpy() for c in ("difficulty_easy", "difficulty_difficult"))
diff = uneven - even
w = stats.wilcoxon(diff, zero_method="wilcox", alternative="two-sided")
ranks = stats.rankdata(np.abs(diff[diff != 0]))
T = ranks[diff[diff != 0] > 0].sum()
print("participants", len(diff), "; ages match participants.tsv in order:", ratings.age.astype(int).tolist() == people.age.tolist())
print("ratings, even", pd.Series(even).value_counts().sort_index().to_dict(), "; uneven", pd.Series(uneven).value_counts().sort_index().to_dict())
print(f"median even {np.median(even):.0f}, uneven {np.median(uneven):.0f}; Shapiro-Wilk of the differences p = {stats.shapiro(diff).pvalue:.4f}")
print(f"Wilcoxon: T (positive ranks) = {T:.0f}, zero differences {int((diff == 0).sum())}, p = {w.pvalue:.2g}, rank-biserial R = {2 * T / ranks.sum() - 1:.2f}")
print("ds003039 holds no ratings: participants.tsv columns are", list(people.columns))
''',"The dataset holds no ratings. The authors' repository does, in the JASP file the criterion names, so the claim is tested on that file (`data: elsewhere`).")
    claim("stride-time-terrain",'''anova_rows("stride time", "terrain")
d = main_values["stride time"]
diff = d[["ST uneven", "DT uneven"]].mean(axis=1) - d[["ST even", "DT even"]].mean(axis=1)
print("\\nParticipants with longer strides on uneven terrain:", int((diff > 0).sum()), "of", len(diff), f"; differences {1000 * diff.min():.0f} to {1000 * diff.max():.0f} ms")''')
    claim("stride-time-task",'''anova_rows("stride time", "task")
diff = d[["DT even", "DT uneven"]].mean(axis=1) - d[["ST even", "ST uneven"]].mean(axis=1)
print("\\nParticipants with longer strides in the dual task:", int((diff > 0).sum()), "of", len(diff), f"; differences {1000 * diff.min():.0f} to {1000 * diff.max():.0f} ms")''')
    claim("stride-time-no-interaction",'''anova_rows("stride time", "interaction")''')
    claim("stride-variability-terrain",'''anova_rows("variability", "terrain")
d = main_values["variability"]
diff = d[["ST uneven", "DT uneven"]].mean(axis=1) - d[["ST even", "DT even"]].mean(axis=1)
print("\\nParticipants with larger variability on uneven terrain:", int((diff > 0).sum()), "of", len(diff))''')
    claim("stride-variability-no-task-effect",'''anova_rows("variability", "task")''')
    claim("stride-variability-no-interaction",'''anova_rows("variability", "interaction")''')
    claim("gait-cycles-detected",'''
rows = []
for label, members in SAMPLES.items():
    for reading, col in (("(a) every interval", None), ("(b) plausible", "plausible")):
        n = pd.DataFrame({s: (TABLES[s] if col is None else TABLES[s][TABLES[s][col]]).groupby("cond").size().reindex(g.CONDS) for s in members}).T
        rows.append([label, reading, n.to_numpy().mean(), *n.mean(), " ".join(f"{a}-{b}" for a, b in zip(n.min(), n.max()))])
rows.append(["paper", "", 209, 227, 235, 189, 188, "202-281 206-285 160-291 160-234"])
print(pd.DataFrame(rows, columns=["sample", "reading", "all", *g.CONDS, "ranges"]).round(1).to_string(index=False))
''')
    md('''## EEG processing

The chain of the criterion of `gpm-cz-pattern-all-conditions`, run once per distinct recording (`gaiteeg.process`). The substitutions for MATLAB tools are listed in the module's docstring. Channel rejection draws random subsets of channels, so it and everything after it is repeated under five seeds for the recordings of 1.0.2. Permutations and k-means use the seed of their own claim.''')
    co('''
JOBS["sub-008"]["alt_strides"] = TABLES["sub-006"]          # the older gait events of the same recording
for k in SUSPECT:
    JOBS[k]["alt_strides"] = g.move(JOBS[k]["strides"], CLOCKS[k])
RESULTS = g.run_jobs(JOBS)
''',"run")
    co('''
TABLES.update({"sub-008~": TABLES["sub-006"], **{k + "~": JOBS[k]["alt_strides"] for k in SUSPECT}})
LABELS = JOBS["sub-001"]["labels"]
CZ, F = LABELS.index("Cz"), g.FREQS
band = lambda lo, hi: (F >= lo) & (F <= hi)
RESTORED = DISTINCT + list(OLD)
FOLDERS = ["sub-001", "sub-002", "sub-003", "sub-004", "sub-007", "sub-008~", "sub-007", "sub-008", "sub-013",
           *[f"sub-{i:03d}" for i in range(10, 19)], "sub-019*"]    # what sub-001 to sub-019 hold, sub-019 whole
clocked = lambda members: [m + "~" if m in SUSPECT else m for m in members]
make = lambda members, **k: g.sample(RESULTS, TABLES, members, **k)
CODE = dict(version="nozap", rule="300+-1s", raw_rule="600+-1s", zero_rows=True)
VARIANTS = {
    "main, 15 distinct": make(DISTINCT),
    "raw threshold 600": make(DISTINCT, raw_rule="600"),
    "gait clocks corrected": make(clocked(DISTINCT)),
    "ICA high-pass 2 Hz": make(DISTINCT, version="hp2"),
    "2 Hz, no zapline": make(DISTINCT, version="nozap"),
    "released code": make(DISTINCT, **CODE),
    "19 restored": make(RESTORED),
    "19 restored, clocks corrected": make(clocked(RESTORED)),
    "paper's 19 folders": make(FOLDERS),
    "19 folders, released code": make(FOLDERS, **CODE),
}
MAIN = VARIANTS["main, 15 distinct"]
RESEEDED = [MAIN] + [make(DISTINCT, seed=k) for k in range(1, 5)]

def judge(claim, measure, seeds=True):
    """The claim's measure and outcome in every variant, and under five seeds."""
    rows = {name: measure(s, np.random.default_rng(seed_of(claim))) for name, s in VARIANTS.items()}
    print(pd.DataFrame(rows).T.to_string())
    if seeds:
        again = {f"seed + {1000 * k}": measure(s, np.random.default_rng(seed_of(claim, k))) for k, s in enumerate(RESEEDED)}
        print("\\nMain analysis under five seeds:")
        print(pd.DataFrame(again).T.to_string())

r3 = lambda v: np.round(float(v), 3)
grade = lambda full, part: "reproduced" if full else "partially_reproduced" if part else "not_reproduced"
ic = pd.DataFrame({k: {"channels removed": len(r["bads"][0]), "under 5 seeds": str([len(b) for b in r["bads"]]) if k in DISTINCT else "",
                      "which": " ".join(r["bads"][0]), "ICs": len(r["eye"]), "eye ICs": int(r["eye"].sum()),
                      "brain >= 0.7": int((r["ica"]["proba"][:, 0] >= .7).sum()), "muscle >= 0.9": int((r["ica"]["proba"][:, 1] >= .9).sum()),
                      "ICA epochs used": f"{r['ica']['epochs_used']}/{r['ica']['epochs']}", "ASR changed": round(r["asr_changed"], 2),
                      "strides kept": int(r["versions"]["main"]["350"]["kept"].sum()), "of": len(TABLES[k])} for k, r in RESULTS.items()}).T
print(ic.to_string())
''')
    claim("eeg-preprocessing-yield",'''
LOW = np.array([1.5, 52.2, 173.7, 189.9, 202.5, 153.9, 149.4])
HIGH = np.array([2.5, 63.8, 212.3, 232.1, 247.5, 188.1, 182.6])
rows = {}
for label, members in (("15 distinct", DISTINCT), ("19 restored", RESTORED), ("19 folders", FOLDERS)):
    removed = [len(RESULTS[m.rstrip("~")]["bads"][0]) for m in members]
    kept_ic = [len(RESULTS[m.rstrip("~")]["eye"]) - RESULTS[m.rstrip("~")]["eye"].sum() for m in members]
    for thr, kw in (("350 (Methods)", {}), ("300, 1 s each side (code)", dict(rule="300+-1s"))):
        k = make(members, **kw)["kept"]
        v = np.array([np.mean(removed), np.mean(kept_ic), k.mean(), *k.mean(0)])
        rows[label, thr] = [*v.round(1), int(((v >= LOW) & (v <= HIGH)).sum())]
rows["paper", ""] = [2, 58, 193, 211, 225, 171, 166, ""]
print(pd.DataFrame(rows, index=["channels removed", "ICs kept", "cycles", *g.CONDS, "within tolerance"]).T.to_string())
kept = MAIN["kept"]
print("\\nRanges, main: channels", ic.loc[DISTINCT, "channels removed"].min(), "to", ic.loc[DISTINCT, "channels removed"].max(), "; cycles", [f"{a}-{b}" for a, b in zip(kept.min(0), kept.max(0))])
print("Under five seeds: mean channels removed", [round(np.mean([len(RESULTS[k]["bads"][s]) for k in DISTINCT]), 2) for s in range(5)],
      "; values within tolerance", [int(((v >= LOW) & (v <= HIGH)).sum()) for v in (np.array([np.mean([len(RESULTS[k]["bads"][s]) for k in DISTINCT]),
      np.mean([64 - len(RESULTS[k]["bads"][s]) - 1 - RESULTS[k]["eye"].sum() for k in DISTINCT]), q["kept"].mean(), *q["kept"].mean(0)]) for s, q in enumerate(RESEEDED))])
''')
    md('## Gait-phase related power modulations (GPMs)')
    claim("gpm-cz-pattern-all-conditions",'''
DOUBLE, SINGLE = np.r_[0:16, 50:66], np.r_[16:50, 66:100]
BANDS = {"theta": band(6, 8), "alpha": band(10, 16), "beta": band(20, 40)}
def phases(m, double=DOUBLE, single=SINGLE, bands=BANDS):
    return {b: (m[double][:, f].mean(), m[single][:, f].mean()) for b, f in bands.items()}
def pattern(s, rng):
    m = g.gpm(s["cond"]).mean(0)[:, :, CZ]
    row, ok = {}, []
    for k, c in enumerate(g.CONDS):
        p = phases(m[k])
        row[c + ": th, al, be in double | single"] = " ".join(f"{p[b][0]:+.2f}" for b in p) + " | " + " ".join(f"{p[b][1]:+.2f}" for b in p)
        ok.append([p["theta"][0] > 0 > p["theta"][1], p["alpha"][0] > 0 > p["alpha"][1], p["beta"][0] < 0 < p["beta"][1]])
    ok = np.array(ok)
    row["outcome"] = grade(ok.all(), ok[:, 1:].all() or ok.all(1).sum() >= 2)
    return row
judge("gpm-cz-pattern-all-conditions", pattern)
per = g.gpm(MAIN["cond"])[:, :, :, CZ].mean(1)
print("\\nParticipants (mean of conditions) with the sign of the claim in double support:", {b: int(((per[:, DOUBLE][:, :, f].mean((1, 2)) * (-1 if b == "beta" else 1)) > 0).sum()) for b, f in BANDS.items()}, "of 15")
peak = {b: [int(np.argmax(g.gpm(MAIN["cond"]).mean((0, 1))[:50, CZ][:, f].mean(1))) for _ in [0]][0] for b, f in list(BANDS.items())[:2]}
print("Point of the first half cycle with the highest GPM:", peak, "% (theta is said to be slightly later)")
DIVERGE = LinearSegmentedColormap.from_list("d", ["#0e3d7e", "#257de0", "#efefef", "#ec4647", "#8c1c1d"])
maps = g.gpm(MAIN["cond"]).mean(0)[:, :, CZ][:, :, band(6, 40)]
print(f"Range of the plotted maps: {maps.min():.2f} to {maps.max():.2f} dB")
fig, axes = plt.subplots(1, 4, figsize=(13, 3), sharey=True)
for ax, m, c in zip(axes, maps, g.CONDS):
    im = ax.imshow(m.T, origin="lower", aspect="auto", extent=(0, 100, 5, 41), cmap=DIVERGE, vmin=-1.2, vmax=1.2)
    ax.set(title=c, xlabel="gait cycle (%)")
axes[0].set_ylabel("frequency (Hz)")
fig.colorbar(im, ax=axes, label="GPM at Cz (dB)"); plt.show()
''')
    claim("gpm-terrain-effect",'''
TEST_F = F[band(6, 40)]
def contrasts(s):
    p = g.gpm(s["cond"])[:, :, :, CZ][..., band(6, 40)].transpose(1, 0, 3, 2)   # condition, participant, frequency, point
    ste, dte, stu, dtu = p
    return {"terrain": (ste + dte - stu - dtu) / 2, "task": (ste + stu - dte - dtu) / 2,
            "written interaction": (ste + dte - stu - dtu) / 2 - (ste + stu - dte - dtu) / 2,
            "usual interaction": (ste - stu) - (dte - dtu),
            "terrain, pairs": np.concatenate([ste - stu, dte - dtu]), "task, pairs": np.concatenate([ste - dte, stu - dtu])}
def extent(c):
    f, t = np.where(c["mask"])
    return f"{TEST_F[f.min()]}-{TEST_F[f.max()]} Hz, {t.min() + 1}-{t.max() + 1}%"
def clusters(name, s, rng):
    found = g.cluster_test(contrasts(s)[name], rng)[1]
    return found
def first_cluster(name, absence=False, pairs=None):
    def f(s, rng):
        c = clusters(name, s, rng)
        n = sum(x["p"] < 0.05 for x in c)
        row = {"smallest p": r3(c[0]["p"]) if c else 1.0, "its extent": extent(c[0]) if c else "", "sum of t": r3(c[0]["sum_t"]) if c else 0,
               "significant clusters": n, "outcome": grade((n == 0) if absence else (n > 0), False)}
        if pairs:
            q = clusters(pairs, s, rng)
            row["38-pair test, p"] = r3(q[0]["p"]); row["its cluster"] = extent(q[0])
        return row
    return f
judge("gpm-terrain-effect", first_cluster("terrain", pairs="terrain, pairs"))
''')
    claim("gpm-terrain-cluster",'''
target = np.outer((TEST_F >= 18) & (TEST_F <= 34), (np.arange(1, 101) >= 2) & (np.arange(1, 101) <= 15))
def chosen(name, s, rng):
    found = [c for c in clusters(name, s, rng) if c["p"] < 0.05]
    return max(found, key=lambda c: (c["mask"] & target).sum()) if found else None
def effect(s, mask):
    x = contrasts(s)["terrain"][:, mask].mean(1)
    return x, x.mean() / x.std(ddof=1)
def beta_cluster(s, rng):
    c = chosen("terrain", s, rng)
    if c is None:
        return {"outcome": "not_reproduced"}
    f, t = np.where(c["mask"])
    x, d = effect(s, c["mask"])
    m = g.gpm(s["cond"]).mean(0)[:, :, CZ][:, :, band(6, 40)].transpose(0, 2, 1)[:, c["mask"]].mean(1)
    even, uneven = m[:2].mean(), m[2:].mean()
    placed = 18 <= TEST_F[f].mean() <= 34 and 2 <= t.mean() + 1 <= 15 and uneven < even < 0
    q = chosen("terrain, pairs", s, rng)
    return {"extent": extent(c), "mean Hz": r3(TEST_F[f].mean()), "mean %": r3(t.mean() + 1), "GPM even": r3(even), "GPM uneven": r3(uneven),
            "d": r3(d), "sign": f"{(x > 0).sum()}/{len(x)}", "d, 38-pair cluster": r3(effect(s, q["mask"])[1]) if q else np.nan, "outcome": grade(placed and 1.098 <= d <= 1.342, placed)}
judge("gpm-terrain-cluster", beta_cluster)
CLUSTER = chosen("terrain", MAIN, np.random.default_rng(seed_of("gpm-terrain-cluster")))
fig, axes = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
two = [maps[:2].mean(0), maps[2:].mean(0)]
for ax, m, name in zip(axes, (*two, two[0] - two[1]), ("even", "uneven", "even minus uneven")):
    im = ax.imshow(m.T, origin="lower", aspect="auto", extent=(0, 100, 5, 41), cmap=DIVERGE, vmin=-1.2, vmax=1.2)
    ax.contour(np.arange(100) + .5, TEST_F, CLUSTER["mask"], levels=[.5], colors="k", linewidths=1.5)
    ax.set(title=name, xlabel="gait cycle (%)")
axes[0].set_ylabel("frequency (Hz)")
fig.colorbar(im, ax=axes, label="GPM at Cz (dB)"); plt.show()
''')
    claim("gpm-no-task-effect",'''judge("gpm-no-task-effect", first_cluster("task", absence=True, pairs="task, pairs"))''')
    claim("gpm-no-interaction",'''
def interaction(s, rng):
    row = first_cluster("written interaction", absence=True)(s, rng)
    c = clusters("usual interaction", s, rng)
    return {**row, "usual interaction, p": r3(c[0]["p"]), "its extent ": extent(c[0])}
judge("gpm-no-interaction", interaction)
''')
    claim("gpm-modulation-greater-uneven",'''
def depth(s, rng):
    m = g.gpm(s["cond"])[:, :, :, CZ]
    even, uneven = m[:, :2].mean(1), m[:, 2:].mean(1)
    row, ok = {}, []
    for b, f in BANDS.items():
        a = [np.abs(v).mean(1)[:, f].mean(1) for v in (even, uneven)]
        r = [np.ptp(v.mean(0), axis=0)[f].mean() for v in (even, uneven)]
        row[b + " (a)"] = f"{a[0].mean():.3f} {a[1].mean():.3f}"
        row[b + " n up"] = int((a[1] > a[0]).sum())
        row[b + " (b)"] = f"{r[0]:.2f} {r[1]:.2f}"
        if b != "theta":
            ok.append([a[1].mean() > a[0].mean(), r[1] > r[0]])
    ok = np.array(ok)
    row["outcome"] = grade(ok.all(0).any(), ok.any())
    return row
print("Mean GPM depth in dB, even then uneven; n up = participants with the larger value on uneven terrain")
judge("gpm-modulation-greater-uneven", depth)
a = [np.abs(g.gpm(MAIN["cond"])[:, k, :, CZ].mean(1)).mean(1) for k in ([0, 1], [2, 3])]
print("\\nMain, reading (a), Wilcoxon p over participants:", {b: round(stats.wilcoxon(a[0][:, f].mean(1), a[1][:, f].mean(1)).pvalue, 3) for b, f in BANDS.items()})
''')
    claim("terrain-cluster-topography",'''
AROUND = {"a": ["Cz", "C1", "C2", "FC1", "FC2", "Fz"]}
AROUND["b"] = AROUND["a"] + ["CPz", "CP1", "CP2"]
def cluster_map(s, rng, mask=None):
    if mask is None:
        c = chosen("terrain", s, rng)
        if c is None:
            return None
        mask = c["mask"]
    m = g.gpm(s["cond"])[..., band(6, 40)]
    d = (m[:, :2].mean(1) - m[:, 2:].mean(1)).mean(0)           # point, channel, frequency
    return d.transpose(1, 2, 0)[:, mask].mean(1)
def topography(s, rng):
    v = cluster_map(s, rng)
    if v is None:
        return {"outcome": "not_reproduced"}
    order = np.argsort(-np.abs(v))
    top = LABELS[order[0]]
    signed = LABELS[int(np.argmax(v))]
    return {"largest |difference| (dB)": " ".join(f"{LABELS[i]} {v[i]:+.2f}" for i in order[:6]), "largest positive": signed,
            "outcome": grade(top in AROUND["b"], False)}
judge("terrain-cluster-topography", topography)
v = cluster_map(MAIN, None, target)
print("\\nVariant, window 18 to 34 Hz at 2 to 15%:", " ".join(f"{LABELS[i]} {v[i]:+.2f}" for i in np.argsort(-np.abs(v))[:6]))
def topo(ax, v, lim, title):
    import mne
    info = mne.create_info(LABELS, 250, "eeg").set_montage("standard_1005")
    im, _ = mne.viz.plot_topomap(v, info, axes=ax, cmap=DIVERGE, vlim=(-lim, lim), show=False, sensors=True, contours=0)
    ax.set_title(title); return im
fig, ax = plt.subplots(figsize=(3.6, 3))
v = cluster_map(MAIN, np.random.default_rng(seed_of("terrain-cluster-topography")))
fig.colorbar(topo(ax, v, .5, "even minus uneven, cluster"), label="dB"); plt.show()
print(f"range of the map {v.min():.2f} to {v.max():.2f} dB")
''')
    claim("terrain-cluster-sources",'''
KERNEL_FILE, CORTEX, REGIONS = g.source_model()
KERNEL = KERNEL_FILE["Inv_kernel"].ImagingKernel
print("kernel", KERNEL.shape, KERNEL_FILE["Inv_kernel"].Comment, "; surface", KERNEL_FILE["Inv_kernel"].SurfaceFile, "; vertices of the atlas surface", CORTEX["Vertices"].shape)
gather = lambda names: np.unique(np.concatenate([v for r, (_, v) in REGIONS.items() if r.split()[0] in names]))
SENSORIMOTOR, TARGET = gather(["precentral", "postcentral", "paracentral"]), gather(["lingual", "isthmuscingulate"])
def sources(s, rng):
    v = cluster_map(s, rng)
    if v is None:
        return {"outcome": "not_reproduced"}
    a = np.abs(KERNEL @ v)
    peak = [r for r, (_, i) in REGIONS.items() if a.argmax() in i]
    means = pd.Series({r: a[i].mean() for r, (_, i) in REGIONS.items()}).sort_values(ascending=False)
    ratio = a[SENSORIMOTOR].mean() / a.mean()
    one, two_ = a.argmax() in TARGET, ratio > 1
    return {"peak vertex in": peak, "highest region means": ", ".join(means.index[:4]), "sensorimotor / cortex": r3(ratio), "outcome": grade(one and two_, one or two_)}
judge("terrain-cluster-sources", sources)
''',"The inversion kernel is the authors' own, from their repository. The atlas is that of Brainstorm's default cortex at a commit of January 2020 (`with_inputs`).")
    md('## Artifact attenuation')
    claim("footprint-features-decrease",'''
def features(s):
    return [np.array([g.footprint(m, LABELS) for m in s[k]]) for k in ("raw", "all")]
def decrease(s, rng):
    raw, clean = features(s)
    lower = clean.mean(0) < raw.mean(0)
    return {"without: B C D E F": raw.mean(0).round(2), "with": clean.mean(0).round(2), "participants lower": (clean < raw).sum(0),
            "outcome": grade(lower.all(), lower.sum() >= 3)}
judge("footprint-features-decrease", decrease)
''')
    claim("footprint-distance",'''
def distance(s, rng):
    raw, clean = features(s)
    d = np.linalg.norm(raw - clean, axis=1)
    w = stats.wilcoxon(d, alternative="two-sided")
    T = stats.rankdata(d).sum()
    return {"median": r3(np.median(d)), "range": f"{d.min():.2f} to {d.max():.2f}", "Shapiro p": r3(stats.shapiro(d).pvalue), "T": T, "Wilcoxon p": f"{w.pvalue:.1g}",
            "median, F left out": r3(np.median(np.linalg.norm((raw - clean)[:, :4], axis=1))), "outcome": grade(w.pvalue < .05 and 2.646 <= np.median(d) <= 3.234, w.pvalue < .05)}
judge("footprint-distance", distance)
''')
    claim("ersp-cz-power-decreases",'''
def spectrum(s):
    return s["raw"].mean(0)[:, CZ].mean(0), s["all"].mean(0)[:, CZ].mean(0)
def decreases(s, rng):
    row, n = {}, {"a": 0, "b": 0}
    for name, m in zip(("without", "with"), spectrum(s)):
        v = [m[band(8, 12)].mean(), m[band(18, 32)].mean(), m[F == 50][0], m[band(48, 52)].mean()]
        row[name + ": 8-12, 18-32, 50, 48-52 Hz"] = " ".join(f"{x:+.2f}" for x in v)
        n["a"] += sum(x < 0 for x in v[:3]); n["b"] += sum(x < 0 for x in (v[0], v[1], v[3]))
    row["below 0 dB (a), (b)"] = (n["a"], n["b"])
    row["r of spectra"] = r3(np.corrcoef(*spectrum(s))[0, 1])
    row["outcome"] = grade(max(n.values()) == 6, max(n.values()) >= 4)
    return row
judge("ersp-cz-power-decreases", decreases)
fig, axes = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for ax, name in zip(axes, ("main, 15 distinct", "19 folders, released code")):
    for y, color, label in zip(spectrum(VARIANTS[name]), ("#f47230", "#257de0"), ("without attenuation", "with attenuation")):
        ax.plot(F, y, color=color, lw=2, label=label)
    ax.axhline(0, color="#9c9c9c", lw=.8); ax.set(title=name, xlabel="frequency (Hz)"); ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("ERSP at Cz (dB)"); axes[0].legend(frameon=False); plt.show()
''')
    claim("ersp-double-support-broadband-reduced",'''
D15, S15 = np.r_[0:15, 50:65], np.setdiff1d(np.arange(100), np.r_[0:15, 50:65])
def broadband(s, rng):
    v = {}
    for k in ("raw", "all"):
        m = s[k][:, :, CZ].mean(2)
        v[k] = (m[:, D15].mean(1), m[:, D15].mean(1) - m[:, S15].mean(1))
    row = {f"({r}) without, with": f"{v['raw'][i].mean():.2f} {v['all'][i].mean():.2f}" for i, r in enumerate("ab")}
    row.update({f"({r}) n lower": int((v["all"][i] < v["raw"][i]).sum()) for i, r in enumerate("ab")})
    row["outcome"] = grade(any(v["all"][i].mean() < v["raw"][i].mean() for i in (0, 1)), False)
    return row
judge("ersp-double-support-broadband-reduced", broadband)
''')
    claim("ersp-beta-topography",'''
LAT, NECK = np.isin(LABELS, g.LATERAL), np.isin(LABELS, g.NECK_L + g.NECK_R)
PARIETAL = {"a": ["Pz", "P3", "P4", "P5", "P6"]}
PARIETAL["b"] = PARIETAL["a"] + ["CP1", "CP2", "CP3", "CP4", "CP5", "CP6", "CPz", "PO3", "PO4"]
BETA = band(20, 30)
beta_maps = lambda s: [s[k].mean(0)[:, :, BETA].mean((0, 2)) for k in ("raw", "all")]
def beta_topography(s, rng):
    raw, clean = beta_maps(s)
    low = np.argsort(clean)[:4]
    parts = [raw[LAT].mean() > 0, raw[NECK].mean() > raw[LAT & ~NECK].mean(), clean[LAT].mean() <= 0]
    where = [LABELS[low[0]] in PARIETAL[r] for r in "ab"]
    return {"without: lateral, neck, other lateral": f"{raw[LAT].mean():.2f} {raw[NECK].mean():.2f} {raw[LAT & ~NECK].mean():.2f}", "with: lateral": r3(clean[LAT].mean()),
            "lowest with": " ".join(f"{LABELS[i]} {clean[i]:.2f}" for i in low), "outcome": grade(all(parts) and any(where), parts[0] and parts[2] and (parts[1] or any(where)))}
judge("ersp-beta-topography", beta_topography)
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3))
for ax, v, lim, title in zip(axes, beta_maps(MAIN), (5, 1.2), ("without attenuation", "with attenuation")):
    fig.colorbar(topo(ax, v, lim, title), ax=ax, label="ERSP, 20 to 30 Hz (dB)")
plt.show(); print("ranges", [f"{v.min():.2f} to {v.max():.2f}" for v in beta_maps(MAIN)])
''')
    claim("ersp-beta-sources",'''
# Lobes of the atlas file: temporal (with insula), occipital, parietal, frontal, prefrontal, central, limbic (cingulate).
NAMES = {"T": "temporal", "O": "occipital", "P": "parietal", "F": "frontal", "PF": "prefrontal", "C": "central", "L": "limbic"}
LOBES = {n: np.unique(np.concatenate([v for l, v in REGIONS.values() if l[1:] == k])) for k, n in NAMES.items()}
in_lobes = lambda a: {n: a[i].mean() / 1000 for n, i in LOBES.items()}
def beta_sources(s, rng):
    raw, clean = (in_lobes(np.abs(KERNEL @ v)) for v in beta_maps(s))
    less = all(clean[k] < raw[k] for k in ("temporal", "occipital"))
    parietal = max(clean, key=clean.get) == "parietal" and clean["parietal"] < min(raw["temporal"], raw["occipital"])
    return {"without": " ".join(f"{k[:4]} {v:.0f}" for k, v in raw.items()), "with": " ".join(f"{k[:4]} {v:.0f}" for k, v in clean.items()), "outcome": grade(less and parietal, less)}
judge("ersp-beta-sources", beta_sources)
''')
    claim("gpm-cz-artifact-attenuation-pattern",'''
WIDE = {"4-16": band(4, 16), "18-40": band(18, 40), "42-60": band(42, 60)}
def replaced(s, rng):
    p = {k: phases(g.gpm(s[k].mean(0))[:, CZ], D15, S15, WIDE) for k in ("raw", "all")}
    text = lambda q: " ".join(f"{v[0]:+.2f}" for v in q.values()) + " | " + " ".join(f"{v[1]:+.2f}" for v in q.values())
    raw_ok = all(v[0] > 0 > v[1] for v in p["raw"].values())
    flip = p["all"]["18-40"][0] < 0 < p["all"]["18-40"][1]
    rest = all(p["all"][b][0] > 0 > p["all"][b][1] for b in ("4-16", "42-60"))
    return {"without: double | single": text(p["raw"]), "with": text(p["all"]), "outcome": grade(raw_ok and flip and rest, flip and p["raw"]["18-40"][0] > 0)}
judge("gpm-cz-artifact-attenuation-pattern", replaced)
''')
    claim("gpm-cz-spectra-high-frequency-reduction",'''
def reduction(s, rng):
    raw, clean = (np.abs(g.gpm(s[k][:, :, CZ][:, :, None])).mean((0, 1))[0] for k in ("raw", "all"))
    low, high = (raw - clean)[band(2, 28)].mean(), (raw - clean)[band(32, 60)].mean()
    one, two_ = low / high, low / raw[band(2, 28)].mean()
    return {"reduction 2-28, 32-60 Hz (dB)": f"{low:.3f} {high:.3f}", "low / high": r3(one), "low / value without": r3(two_), "high / value without": r3(high / raw[band(32, 60)].mean()),
            "outcome": grade(high > 0 and min(one, two_) < .1, high > low)}
judge("gpm-cz-spectra-high-frequency-reduction", reduction)
''')
    claim("gpm-beta-topography",'''
CENTRE = AROUND["a"]
beta_gpm = lambda x: np.abs(g.gpm(x)).mean((0, 1))[:, BETA].mean(1)
def modulation(s, rng):
    raw, clean = beta_gpm(s["raw"]), beta_gpm(s["all"])
    best = lambda v: [LABELS[i] for i in np.argsort(-v) if not NECK[i]]
    each = [best(beta_gpm(s["cond"][:, k]))[0] for k in range(4)]
    parts = [clean[NECK].mean() < raw[NECK].mean(), clean[NECK].mean() > np.median(clean), best(clean)[0] in CENTRE or all(e in CENTRE for e in each)]
    return {"neck without, with": f"{raw[NECK].mean():.2f} {clean[NECK].mean():.2f}", "median channel": r3(np.median(clean)), "highest outside neck": " ".join(f"{c} {clean[LABELS.index(c)]:.2f}" for c in best(clean)[:4]),
            "highest per condition": " ".join(each), "outcome": grade(all(parts), parts[0] and any(parts[1:]))}
judge("gpm-beta-topography", modulation)
''')
    claim("gpm-beta-sources",'''
def gpm_sources(s, rng):
    v = [in_lobes(np.abs(np.einsum("sc,tcf->stf", KERNEL, g.gpm(s[k].mean(0))[:, :, BETA])).mean((1, 2))) for k in ("raw", "all")]
    less = v[1]["occipital"] < v[0]["occipital"]
    return {n: " ".join(f"{k[:4]} {x:.0f}" for k, x in q.items()) for n, q in zip(("without", "with"), v)} | {"outcome": grade(less and max(v[0], key=v[0].get) == "occipital", less)}
judge("gpm-beta-sources", gpm_sources)
''')
    md('''## The five pipelines of the supplement

Pipelines A and B reject components by their IClabel probabilities. C and D cluster the components of the 15 distinct recordings 1000 times and project the best cluster back.''')
    co('''
maps_ = np.concatenate([RESULTS[k]["ica"]["maps"] for k in DISTINCT], 1)
owner = np.concatenate([[k] * RESULTS[k]["ica"]["maps"].shape[1] for k in DISTINCT])
index = np.concatenate([np.arange(RESULTS[k]["ica"]["maps"].shape[1]) for k in DISTINCT])
mni, RV = g.dipoles(maps_, LABELS)
TAL = g.talairach(mni)
sign = np.sign(maps_[np.abs(maps_).argmax(0), np.arange(len(owner))])      # polarity of a component is arbitrary
shape = (maps_ * sign / np.linalg.norm(maps_, axis=0)).T
erp = np.concatenate([RESULTS[k]["features"]["erp"] for k in DISTINCT]) * sign[:, None]
spec = np.concatenate([RESULTS[k]["features"]["spec"] for k in DISTINCT])
pools = {"C": np.ones(len(RV), bool), "D": RV < .15}
print(f"components per participant: all {len(RV) / 15:.1f} (paper 60.6), dipolar {pools['D'].sum() / 15:.1f} (paper 23.0); brain >= 70%: {ic.loc[DISTINCT, 'brain >= 0.7'].mean():.1f} (paper 13.9); "
      f"eye {ic.loc[DISTINCT, 'eye ICs'].mean():.2f} (2.63); muscle {ic.loc[DISTINCT, 'muscle >= 0.9'].mean():.2f} (6.74)")
seeds_ = {"C": "supp-pipeline-comparison", "D": "supp-dipolar-clustering-similar"}
todo = [(p, k) for p in "CD" for k in range(5)]
solved = g.pool_map(g.cluster_job, [([(erp[pools[p]], 1), (shape[pools[p]], 1), (spec[pools[p]], 1), (TAL[pools[p]], 3)], TAL[pools[p]], RV[pools[p]], owner[pools[p]], seed_of(seeds_[p], k)) for p, k in todo])
CLUST = {}
jobs_, slots = [], []
for (p, k), (m, q) in zip(todo, solved):
    w = np.flatnonzero(pools[p])[m]
    CLUST[p, k] = {"ICs": len(w), "participants": len(set(owner[w])), "mean RV": RV[w].mean(), "spread": q[2], "distance to ROI": q[4], "chan": [], "own": []}
    for s in sorted(set(owner[w])):
        r, ics = RESULTS[s], index[w][owner[w] == s]
        jobs_.append(dict(sources={a: b[ics] for a, b in r["sources"].items()}, t_sources=r["t_sources"], maps=r["ica"]["maps"][:, ics], stand=r["stand"], segments=r["segments"], strides=r["strides"]))
        slots.append((p, k))
for slot, (chan, own) in zip(slots, g.pool_map(g.cluster_maps, jobs_)):
    CLUST[slot]["chan"].append(chan); CLUST[slot]["own"].append(own)
print(pd.DataFrame({f"{p}, seed + {1000 * k}": {n: v for n, v in c.items() if n not in ("chan", "own")} for (p, k), c in CLUST.items()}).T.astype(float).round(2).to_string())
print("Paper: C 23 ICs from 15 participants, RV 0.307, distance 14.2; D 14 ICs from 12, RV 0.071, distance 19.4")
''')
    claim("supp-pipeline-comparison",'''
PRINTED = pd.DataFrame({"raw": [.97, 1.96, 1.60, 1.01, 1.82], "A": [.93, 1.38, 1.17, 1.00, .82], "B": [.97, 1.70, 1.86, 1.42, 1.22], "C": [.97, 1.94, 1.75, 1.02, 1.37],
                        "D": [.96, 1.79, 1.80, 1.09, 1.13], "E": [.00, .82, 1.24, .84, .16]}, index=list("BCDEF"))
TOL = pd.DataFrame({"raw": .1 * PRINTED.raw, "E": [.097, .082, .124, .084, .016]}, index=list("BCDEF"))
def table2(k, low=2, thr="350"):
    keep = F >= low
    mean = {"raw": VARIANTS["main, 15 distinct" if thr == "350" else "raw threshold 600"]["raw"].mean(0), "E": MAIN["all"].mean(0),
            **{p: np.mean([RESULTS[s]["versions"][p]["350"]["all"] for s in DISTINCT], 0) for p in "AB"}, **{p: np.mean(CLUST[p, k]["chan"], 0) for p in "CD"}}
    return pd.DataFrame({p: g.footprint(mean[p][:, :, keep].astype(float), LABELS) for p in ["raw", *"ABCDE"]}, index=list("BCDEF"))
def verdict(t):
    fits = int(((t[["raw", "E"]] - PRINTED[["raw", "E"]]).abs() <= TOL).to_numpy().sum())
    far = {p: np.linalg.norm(t[p] - t.raw) for p in "ABCDE"}
    drop = {p: t.raw.sum() - t[p].sum() for p in "ABCDE"}
    first = max(far, key=far.get) == "E" or max(drop, key=drop.get) == "E"
    return {"(a) distance from raw": " ".join(f"{p} {v:.2f}" for p, v in far.items()), "(b) fall of the sum": " ".join(f"{p} {v:.2f}" for p, v in drop.items()), "values within tolerance": f"{fits}/10", "outcome": grade(first and fits >= 8, first)}
print("Footprint of the group mean, 15 distinct, 2 to 60 Hz, threshold 350:"); print(table2(0).round(2).to_string())
print("\\nPrinted (Supplementary Table 2):"); print(PRINTED.to_string())
print("\\n6 to 60 Hz:"); print(table2(0, 6).round(2).to_string(), "\\n")
print(pd.DataFrame({"main": verdict(table2(0)), "raw threshold 600": verdict(table2(0, 2, "600")), "6 to 60 Hz": verdict(table2(0, 6)), **{f"clustering seed + {1000 * k}": verdict(table2(k)) for k in range(5)}}).T.to_string())
code = VARIANTS["19 folders, released code"]
both = pd.DataFrame({"raw": g.footprint(code["raw"].mean(0), LABELS), "E": g.footprint(code["all"].mean(0), LABELS)}, index=list("BCDEF"))
print("\\nReleased code's settings on the paper's 19 folders, repeats included:"); print(both.round(2).T.to_string())
print("within tolerance:", int(((both - PRINTED[["raw", "E"]]).abs() <= TOL).to_numpy().sum()), "of 10; raw alone", int(((both.raw - PRINTED.raw).abs() <= TOL.raw).sum()), "of 5")
''')
    claim("supp-dipolar-clustering-similar",'''
def windows(k):
    own = np.concatenate(CLUST["D", k]["own"], 1)
    m = g.gpm(own)[:, :, band(24, 32)].mean(2)
    v = [m[25:50].mean(), m[75:95].mean()]
    per = [(m[a:b].mean(0) > 0).sum() for a, b in ((25, 50), (75, 95))]
    return {"ICs": own.shape[1], "GPM 25-50% (dB)": r3(v[0]), "GPM 75-95%": r3(v[1]), "ICs above 0": tuple(int(p) for p in per), "outcome": grade(min(v) > 0, max(v) > 0)}
print(pd.DataFrame({f"seed + {1000 * k}": windows(k) for k in range(5)}).T.to_string())
cz = g.gpm(MAIN["all"].mean(0))[:, CZ][:, band(24, 32)].mean(1)
print(f"\\nFor comparison, the main analysis (pipeline E) at Cz: {cz[25:50].mean():+.3f} and {cz[75:95].mean():+.3f} dB")
''')
    md(R["summary"])
    co('print(f"Whole notebook: {(time.time() - STARTED) / 60:.0f} min")')
    return C
PY
cat > quotes.py <<'E'
import yaml,re
D=yaml.safe_load(open("claims/jacobsen-2022-mobile.yaml"))
QUOTES={c["id"]:c.get("quote","").strip() for c in D["claims"]}
IDS=list(QUOTES)
E
cat > dev.py <<'E'
import sys,os,pickle,io,contextlib,time,traceback
sys.path[:0]=["entries/jacobsen-2022-mobile",os.environ["TMPDIR"]]
import matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cells import cells;from quotes import QUOTES
import collections
R=collections.defaultdict(str);R["quotes"]=QUOTES;R["header"]="x";R["summary"]="y"
def cached(jobs):
    import gaiteeg as g
    b=pickle.load(open("bounds.pkl","rb"));o={}
    for k in jobs:
        o[k]=pickle.load(open(f"res_{k}.pkl","rb"))
        if k in b:o[k]["stand"],o[k]["segments"]=b[k]
    return o
if __name__=="__main__":
    n=[0]
    def show(*a,**k): 
        n[0]+=1;plt.gcf().savefig(f"fig{n[0]}.png",dpi=70,bbox_inches="tight");plt.close("all")
    plt.show=show
    ns={"__name__":"nb"}
    for kind,tags,t in cells(R):
        if kind!="code":continue
        t0=time.time();print("\n#### ",tags,flush=True)
        ns["cached"]=cached
        try: exec(t.replace("g.run_jobs(JOBS)","cached(JOBS)"),ns)
        except Exception: traceback.print_exc(limit=3,file=sys.stdout)
        print("   [%.0f s]"%(time.time()-t0),flush=True)
E
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
# faster cluster maps: rank-one shortcut
a=s.index("        x = (job[\"maps\"][:, ics] @ act)"); b=s.index("        return chan, own\n")
s=s[:a]+'''        x = (job["maps"] @ act).astype(np.float32)
        own = gait_ersp(act, t0, stand, seg, job["strides"], rule, np.abs(x).max(0), center=False)["350"]["all"]
        if len(act) == 1:  # one component: its change from standing is the same at every channel
            chan = np.repeat(own, 64, axis=1)
        else:
            chan = gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
'''+s[b:]
s=s.replace('''src, begin, ics = job["sources"], job["t_sources"], job["ics"]''','''src, begin = job["sources"], job["t_sources"]''').replace("act = np.zeros((len(ics), n), np.float32)",'act = np.zeros((job["maps"].shape[1], n), np.float32)')
s=s.replace('''    components removed but no spectral PCA; raw:''','''    components removed but no spectral PCA; raw:''').replace('''cond: per condition; before: with the eye
    components removed but no spectral PCA; raw: without attenuation.''','''cond: the same per condition; raw: ERSP
    without attenuation.''')
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; uv pip install -q pyyaml; date -u; python -W ignore dev.py > dev.txt 2>&1; date -u; grep -c . dev.txt; grep -n "Error" dev.txt; head -c 28000 dev.txt
```

```
Wed Dec 30 02:13:07 UTC 2026
Wed Dec 30 02:20:08 UTC 2026
680

####  []
ds003039 1.0.2: 160 files; 1.0.0: 136 files
   [1 s]

####  ['sanity']
Participants: 19 ; gender {'F': 13, 'M': 6} ; age 24.6 +/- 3.8 (19 to 32), handedness ['R']
Paper: 19 analysed, 13 female, 6 male, age 25 +/- 4.

subject  sidecar_s  channels  file_s  events  last_event_s  standing_s  easy_s  easy_button_s  difficult_s  difficult_button_s  RHS                                 id
sub-001     3000.1        67  3000.1    4496        3000.1       240.0   204.6          229.6        169.7               192.8  750 MD5E-s402013936--514acb8dfd58d.fdt
sub-002     3586.2        67  3586.2    5004        3586.2       240.0   263.0          272.4        221.3               229.0  874 MD5E-s480552944--e2ca1c3d5fc29.fdt
sub-003     3312.6        67  3312.6    4537        3312.6       240.0   226.1          233.5        190.6               197.5  805 MD5E-s443886524--62d4aead5ab9d.fdt
sub-004     3172.9        67  3172.9    4624        3172.9       240.0   238.7          267.1        211.7               213.1  831 MD5E-s425168868--603ead1fd491f.fdt
sub-005     3326.7        67  3326.7    5142        3326.7       240.0   242.6          254.3        224.2               230.5  883 MD5E-s445779140--af52a27f3cf72.fdt
sub-006     3372.8        67  3372.8    4562        3372.8       240.0   275.8          276.2        339.9               252.3  952 MD5E-s451953592--c5b3dc921a90b.fdt
sub-007     3326.7        67  3326.7    5142        3326.7       240.0   242.6          254.3        224.2               230.5  883 MD5E-s445779140--af52a27f3cf72.fdt
[... 306 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user's (single) task: be the **author** of a reproduction attempt in the reproduction registry (repo root ` the shell cwd is now `entries/jacobsen-2022-mobile`). Follow `docs/protocol.md` exactly (version **`pilot-20`**), do steps 1 to 5 of its Author section, then step 6 `python tools/entry.py handover entries/<name>`. Do not verify own work. Target: doi:10.3389/fspor.2022.945341 on OPENNEURO:ds003039, pinned snapshot 1.0.2 (DOI 10.18112/openneuro.ds003039.v1.0.2). Claims file `claims/jacobsen-2022-mobile.yaml` is binding.

Constraints stated by the user (verbatim where important):
- "do not read docs/pilot-notes.md or other attempts" (only fouke-2025 entry/claims/attempt as format example; there is an unrelated-looking `attempts/jacobsen-2022-01/02` and `questions/jacobsen-2022.yaml`: do not read them).
- "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it." Read at `urls[0]`, into memory.
- "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52644332446". Date 2026-12-30.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)."
- "never choose a claim's method silently"; where paper leaves it open follow step 1.6 (run every reading, adopt best-supported as stated assumption or block; record question for paper's authors). "Ask a reader only when you believe the claims file misreads the paper."
- Final message is a concise report with: (1) outcome per claim table; (2) what was found about the dataset, assumptions made and questions for paper's authors, questions asked a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) the runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish"; before a long command, time it on a subset and estimate.
- Time: run started 00:18 UTC, hard stop 05:18 UTC. "Check the clock with `date -u` between steps. At 04:33 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks.

Repeated system instruction (system-reminders): make slow commands finish sooner, still run every check; split independent slow commands and run in parallel in one tool call; measurement scripts about a minute unless longer needed; don't overload the computer, damage the project or make results less reliable; before deleting something not created by me, look at it and ask if it holds anything unmentioned. Also system rules: use sandbox by default, `$TMPDIR` for temp files, never commit secrets, private data not sent to outside services, use they/them for people.

## 2. Key Technical Concepts
- Protocol essentials: entry dir holds `entry.yaml`, `requirements.in`, notebook(s) without outputs, helper module, README.md, `requirements.lock.txt`. Notebook order: header (paper, dataset+version, why pinned, text the claims file was written from, ids of files read, claims table tested/blocked) → data check cell tagged `sanity` → one section per tested claim with cells tagged `claim:<id>`, ending in a conclusion starting "**Result: ...**" where every sentence is backed by printed numbers → Summary (table of all claims, differences from paper's method, dataset findings). Each data problem has its own cell tagged `finding-<short-name>`, short and copy-runnable, printing the values. No embedded numbers/arrays/images. Notebook must run <60 min (own run), memory <12 GB (runner 16 GB, 4 CPUs).
- Seeds: `zlib.crc32(b"jacobsen-2022-mobile/<claim-id>")`; repeat with +1000, +2000, +3000, +4000; report range; `seed_sensitive: true` when outcomes differ; outcome is the one under the claim's own seed.
- Report per-participant breakdowns, ranges, dropped counts, threshold sensitivity, null comparisons.
- If any outcome is not/partially reproduced, README.md and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Attempt record `attempts/jacobsen-2022-mobile-01.yaml`, schema_version 3 (fields: id, datasets [archive openneuro, id ds003039, version, doi, relation primary], paper, date, entry, provenance, inputs [what, source], outcomes [claim, outcome, blocked_by, notebook, output `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive], findings [kind, about, statement, severity, notebook, output, versions, fixed_in...]). Check `schemas/attempt.schema.json` for the exact findings fields (only the first 7000 chars were seen) and the end of `attempts/fouke-2025-01.yaml` for the findings format. Finding kinds: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient (data); methods_unavailable, code_mismatch, paper_inconsistency (paper); selection_undocumented, other (give `about`). Severity critical/major/minor for data findings; critical/major need notebook+output cell.
- entry.yaml format: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path,title,runtime_minutes], helpers, related [id `openneuro:ds003039/1.0.2` relation uses_data; id `doi:10.3389/fspor.2022.945341` relation reproduces]. (Consider also listing `openneuro:ds003039/1.0.0`.)
- Pipeline: 250 Hz, FIR 0.2 to 60 Hz, clean_rawdata RANSAC channel rejection, ASR (asrpy calibration), zapline at 50 Hz, spherical interpolation, full-rank average ref, ICA (Picard extended Infomax substituting AMICA), IClabel (ONNX) eye >0.9, Morlet wavelets 2 to 60 Hz, 100-point strides, dB to standing, spectral PCA (first component removed), GPM, cluster permutation tests (sign flips, maxsum, 4000 perms, two-sided p doubled), footprint features B to F, dipoles in spherical head, repeated k-means clustering (pipelines C/D), Brainstorm kernel projection.

## 3. Files and Code Sections
Changed/created in the repo so far (only this): 
- **`entries/jacobsen-2022-mobile/gaiteeg.py`** (created; helper module, all working). Contents: constants (DATASET, VERSION "1.0.2", EARLIER "1.0.0", CODE_URL raw github NadineJac/gaitEEG_task_terrain v1.0.1, BST_URL brainstorm3 commit c7a8356442d100f2986785a2685c1de263cd7f78 tess_cortex_pial_low.mat, CONDITIONS/CONDS = "ST even","DT even","ST uneven","DT uneven", ORDER, ALIASES for sub-018, FREQS, FS, LATERAL, NECK_L/R, RHS_PNTS, LHS_PNTS); reading: `get, list_files(tag), recording(files, subject, kind), read_table, read_events, bounds, strides, load_eeg`; clock: `head_acceleration(job)->(acc,t0)`, `stride_waveform(acc,t0,st,offset,rate,mid,points)->(mean,locking)`, `circular_lag(wave,template)->(lag,r_best,r_at_0)`, `fit_clock(acc,t0,st,template)->{offset,rate,mid,locking}`, `move(st,clock)`; preprocessing: `fir, highpass, spline, bad_channels, asr, zapline, average_reference, joint_probability, iclabel, warm_start, decompose`; TF: `wavelets, magnitude, gait_ersp(x,t0,stand,segments,st,rules,peak,center=True)`; `make_jobs(files, earlier, distinct, restored, seeds)`, `run_jobs(jobs, workers=3)`, `process(job)`, `after_channels`, `component_features`; group: `spca, gpm, footprint(ersp,labels), dipoles(maps,labels), talairach, cluster_maps(job), cluster_job(args), pool_map(f,jobs,workers=3), repeated_clustering, source_model()->(kernel,cortex,regions), cluster_test(diff[units,freq,points],rng)->(t,clusters[p,sum_t,mask]), rm_anova(table), sample(results, tables, members, version, rule, raw_rule, zero_rows, seed)` (just appended, NOT yet tested).
  - `process` result dict: stand, segments, bads (one list per seed), strides, versions {main, raw, A, B, hp2, nozap, main_alt, raw_alt, nozap_alt} each {rule: {cond [4,100,64,30], all [100,64,30], kept[4]}} with rules main/nozap: "350","300+-1s"; raw: "350","600","600+-1s"; ica {unmix, maps, proba, n_iter, epochs, epochs_used}, eye, sources, t_sources, features {erp, spec, epochs}, code_components, reseeded {1..4: {"main":…, "raw":…}} (rule 350), asr_changed, zap_removed, seconds.
  - `job["alt_strides"]` gives the "_alt" versions (sub-008: sub-006's older gait events; sub-011, sub-017: clock-corrected events).
  - Kernel: `K["Inv_kernel"].ImagingKernel` (15002 x 64). Region codes: second+ letters LO/RO etc. give lobes T,L,F,O,PF,P,C.
  - Known possible improvements not yet made: `bad_channels` for the 4 restored recordings needs only the first seed (saves ~75 s); `cluster_maps` should shortcut participants with a single IC (channel ERSP equals the IC's own ERSP, tile it) to cut C/D from ~50 s to ~15 s per solution; module docstring says zero_rows/`before` key in `sample` docstring is described but not returned (fix docstring).
  - The docstring's `sample` key "before" is not produced; footprints for A/B use `versions["A"]["350"]["all"]` directly (no sPCA).
- Not yet created: notebook (e.g. `reproduce_jacobsen_2022_mobile.ipynb`), `entry.yaml`, `requirements.in`, `README.md`, lock file, `attempts/jacobsen-2022-mobile-01.yaml`. No claims-file edits made yet.
- Dev files in `$TMPDIR` (=/tmp/claude-1001): venv `v` (python 3.12; numpy 2.3.5 because asrpy fails on numpy 2.5, so pin `numpy<2.4`; scipy, pandas, mne 1.13.2, mne-icalabel 0.10.0, onnxruntime, scikit-learn, asrpy 0.0.8, python-picard, numexpr, numba, threadpoolctl, statsmodels, matplotlib etc.), `res_<name>.pkl` cached `process` results for all 19 recordings (names sub-001,002,003,004,007,008,010 to 018 and `sub-005*`,`sub-006*`,`sub-009*`,`sub-019*`); sub-011/017 pickles include alt (clock-corrected) versions; pickles from before the last edit lack `stand`/`segments` (in `bounds.pkl`: {k:(stand,segments)} for the 15 distinct); authors' code extracted under `code/` (gaitEEG_task_terrain, gaitEEGfootprint, gaitEEG_postICAopt); `jasp.py` (reads JASP data.bin: doubles for type "number", int32 indices with xdata labels otherwise), `an_group.py`, `an_rest.py`, `beh.py`, `cd1.py`, `clk*.py`, `full.py`, `rerun.py` analysis drafts to reuse for the notebook.
- requirements.in should have: asrpy, fsspec (not needed), matplotlib, mne, mne-icalabel, numexpr, numpy<2.4, onnxruntime, pandas, python-picard, scikit-learn, scipy, threadpoolctl (+ whatever ipykernel/nbconvert the tool adds; look at fouke's).
- Palette (dataviz skill loaded): static images; blue #257de0, orange #f47230, aqua #00b894; diverging blue↔red (#ec4647/#dc3c3d) with neutral midpoint #efefef; one axis, legend for ≥2 series, thin marks, text in neutral ink; render and look at the figures.

## 4. Errors and fixes
- numpy 2.5 broke asrpy ("only 0-dimensional arrays can be converted") → numpy<2.4 (2.3.5).
- ASR slice typo fixed (`x[:, -2:-2 - look:-1]`).
- sub-018 read with 67 channels gave garbage (sd ~3400) → channel count computed from file size / duration (73).
- Memory: asrpy's own process would need >5 GB → own `asr`.
- Slow Picard (3 s/iteration) → first converge on every 5th sample, then full data; warm starts. Result vs earlier solver: rms diff 0.004, 0.023 and 0.035 dB in three recordings (pass).
- Script named `grp.py` shadowed stdlib module → renamed `an_group.py`.
- No user corrections beyond the automated "make slow commands finish sooner" reminders.

## 5. Problem Solving: checks run and results
**Dataset facts (all checked with code):**
- Snapshots: 1.0.0, 1.0.1 (identical files), 1.0.2 (newest; cited by paper). 1.0.0: 16 subjects, all distinct fdt. Lookup of file ids by checksum.
- 1.0.2 duplicates (same .fdt MD5): sub-005=sub-007 (events.tsv identical), sub-009=sub-013 (events identical), sub-006=sub-008 (same EEG, different gait events, 006 has the older detection). So 16 distinct recordings, not 19. Originals are in 1.0.0 as sub-07, sub-08, sub-13 (participants.tsv sex/age match: F21, M26, F24).
- sub-019's .fdt is truncated: 108,569,620 bytes = 810 s of 3554.7 s, not a whole number of samples; intact in 1.0.0 as sub-26 (476,330,872 bytes, same event times).
- sub-018: 73 channels in the .set/.fdt (extra Left/Right_Accelerometer_X/Y/Z), but channels.tsv (67 rows) and eeg.json (64+3) do not say so; gait events named IC_Right/IC_Left/TO_Right/TO_Left (800/800/772/800) which events.json does not describe; no RightHS, so the released code would find no strides.
- trial_type column all n/a in events.tsv (names are in `value`) though events.json documents trial_type levels.
- Foot accelerometers absent for all others (cannot redo gait detection); no difficulty ratings in dataset; no motion capture; OSF A8QCM holds only Presentation files (naj_gait.exp/.sce, training, stimuli wavs).
- sub-008 gait events often lack left toe-off (ST even 118 of 236 strides RLrR; DT uneven 111 of 194); sub-006's version DT uneven 178 RrR; only 60 of 194 (008) and 3 of 193 (006) strides pass the order rule in DT uneven.
- Clock check with head accelerometer (locking, circular lag vs template of others): 17 of 19 recordings lag within 0.06 stride (018 about −0.04 to −0.06), locking 0.64 to 0.92. **sub-017**: locking 0.01 to 0.10 at the stored times; fit offset −2.87 s at mid 2137.6 s, rate +0.0036 → locking 0.85 (0.78 with 50 points), lag 0, r 0.97 (offsets drift from about −4.6 s to −1.4 s). **sub-011**: events about 0.77 s late (offset −0.766 s, rate −0.0003), locking 0.80, r 0.96 after correction. sub-011 is sub-17 in 1.0.0 (same fdt; event times look identical, to be verified in notebook → versions 1.0.0, 1.0.1, 1.0.2); sub-017 is new in 1.0.2. Finding: critical.
- **The authors' own JASP data have the same duplicates**: stride time rows 5/7 and 9/13 identical, 6/8 near identical; so the paper's N=19 rests on duplicates. Also the released-code settings on the 19 folders give raw footprint 0.977/1.918/1.562/1.000/1.826 vs printed 0.97/1.96/1.60/1.01/1.82. My paper-19-folder ANOVA (time limits only) F=101.8 terrain, 26.84 task, 2.48 interaction vs JASP 102.145, 27.101, 2.478 (p .133). CV: F 12.1 vs 16.2 terrain, 3.60 vs 3.616 task, 1.72 vs 2.152 (differs in outlier strides, e.g. sub-018 ST uneven CV 3.16 vs 4.61).
- JASP condition means: stride time DT even 1.122, ST even 1.100, DT uneven 1.182, ST uneven 1.141; CV ST even 3.065, DT even 2.903, ST uneven 4.206, DT uneven 3.520.

**Sample definitions decided:** MAIN = distinct readable recordings of 1.0.2 with stored gait events and the Methods: behaviour n=16 (001,002,003,004,007,008,010 to 019; 019's events are complete), EEG n=15 (without 019). Variants shown for each claim: restored 19 (adding 1.0.0 sub-07, 08, 13, 26 as sub-005*,006*,009*,019*), paper's 19 folders with duplicates (001,002,003,004,007,"sub-008~"(006's events),007,008,013,010..018,019*), clock-corrected (sub-011~, sub-017~), hp2 (2 Hz ICA high-pass), nozap, code rule (nozap, 300±1 s, zero rows, raw 600±1 s), all combined "released code on 19 folders".

**Results under MAIN (dev run) and provisional outcomes:**
- terrain-difficulty-rating: ratings only in `naj_surface_difficulty.jasp` (19 people, all distinct original IDs); set claim's `data: elsewhere` with `where` = GitHub NadineJac/gaitEEG_task_terrain v1.0.1 (commit ac695c5) JASP file; compute Shapiro, Wilcoxon T (expect 171, medians 2 and 1) → expected reproduced (compute in notebook).
- stride-time-terrain: eta2p 0.830, d −2.14, F 73.25, p<.001 → reproduced. (means ST even 1.1056, DT even 1.1267, ST uneven 1.1451, DT uneven 1.1813)
- stride-time-task: eta2p 0.532, d −1.033, F 17.07, p .0009 → partially (values outside tolerance).
- stride-time-no-interaction: F 1.457, p .246, eta .089 → reproduced.
- stride-variability-terrain: eta 0.374, d −0.749, F 8.97, p .0091 → partially.
- stride-variability-no-task-effect: F 2.03, p .175 → reproduced (restored19 with time limits only p .048).
- stride-variability-no-interaction: F 0.087, p .772 → reproduced.
- gait-detection-accuracy: blocked, data_missing (no motion capture; looked in dataset and OSF).
- gait-cycles-detected: reading (a) means ST even 227.6, DT even 236.5, ST uneven 191.6, DT uneven 189.2, all 211.2 → reproduced (measured order: 211.2, 227.6, 236.5, 191.6, 189.2); (b) 219.1/235.1/185.2/178.8/204.6.
- eeg-preprocessing-yield: channels removed mean 4.33 (range 1 to 9; paper 2, fails), ICs kept ~56.5 (54..62 minus 2 to 3 eye), cycles kept 205 all, 219/236/185/178 → 6 of 7 → partially.
- gpm-cz-pattern-all-conditions: all signs as claimed in all four conditions → reproduced.
- gpm-terrain-effect: cluster p .0085 (20 to 28 Hz, 4 to 16%) → reproduced (sig. in all variants, p .0065 to .045; 38 pairs p .0015).
- gpm-terrain-cluster: mean 24.1 Hz, ~8.5%; even −0.046, uneven −0.397, d 1.31 (tolerance 1.098 to 1.342) → reproduced.
- gpm-no-task-effect: smallest p .139 → reproduced (but code variants find p .02 to .04 at 18 to 26 Hz, 69 to 83%).
- gpm-no-interaction: p .259 → reproduced (restored19 main p .024; paper19 main .044).
- gpm-modulation-greater-uneven: (a) alpha .408→.463, beta .280→.310; (b) .904→1.039, .436→.615 → reproduced.
- terrain-cluster-topography: largest |diff| at I1 (−0.39), Cz second (0.35) → not reproduced on MAIN; Cz largest in restored19 and paper19 (check seeds).
- terrain-cluster-sources: peak vertex in lingual L (ok), sensorimotor mean 12961 < cortex 13868 → partially; paper19: 16260 > 14790 with lingual R peak.
- footprint-features-decrease: raw350 .845/1.732/1.55/.971/2.601 → clean .003/1.236/1.219/.713/.357 → reproduced.
- footprint-distance: median 2.112 (350), 2.138 (600), Shapiro p .003, T 120, p 6e-5 → partially.
- ersp-cz-power-decreases: raw 8–12 +.876, 18–32 +.529, 50 Hz −.512; clean +.532, −.825, +.394 → only 2 of 6 below 0 → not reproduced; released code on paper19 gives 5 of 6 (−.027,−.228,−1.076; +.03,−.527,−1.531); spectra correlation .804.
- ersp-double-support-broadband-reduced: 2.015→.434, relative .844→.080, 15/15 → reproduced.
- ersp-beta-topography: lateral 3.26→−.058, neck 4.40 > other lateral 2.88, lowest channel Cz (not parietal) → partially.
- ersp-beta-sources: T, O reduced; with attenuation limbic highest, parietal not → partially.
- gpm-cz-artifact-attenuation-pattern: → reproduced (raw DS .481/.470/.875; clean .294/−.121/.104).
- gpm-cz-spectra-high-frequency-reduction: reduction .069 low vs .435 high (ratio .159; 16.9% of value) → partially.
- gpm-beta-topography: neck 1.385→.358, median .232, top non-neck Oz → partially.
- gpm-beta-sources: occipital highest without (81873), reduced to 18608 → reproduced.
- supp-pipeline-comparison: E largest decrease (distance ~2.53 vs D 2.33, C 1.58, A ~0.95); 4 of 10 expected values match on MAIN → partially; order fails under cluster seed 2 (D 3.15) → seed_sensitive to evaluate. Group footprints: raw350 .973/1.974/1.409/.827/2.601; A .951/1.522/1.372/.873/1.793; B .968/1.849/1.525/.914/2.084; E .002/1.356/1.264/.696/.357; C .74/1.01/1.02/.83/1.42; D .54/1.00/.99/.90/.58 (seed 0 of supp-dipolar claim).
- supp-dipolar-clustering-similar: best cluster 13 ICs from 11 participants, RV 5.2%, distance 22.1; GPM 24–32 Hz +0.071 (25–50%) and +0.006 (75–95%) → reproduced; seeds 1,3,4 also both positive, seed 2 (−0.031, +0.044) → partially → `seed_sensitive: true`.
- Reseeded channel rejection runs for the 15 distinct recordings exist in pickles, but group outcomes under seeds 1 to 4 have NOT been evaluated yet.
- brain ≥70% ICs 7 to 24 (supp. mean 13.9), muscle 0 to 8.
- Runtime: full `run_jobs` for 19 recordings with 5-seed repeats, 3 workers: 46.5 min (per worker peak ~3 GB); alts add ~30 s each; must stay under 60 min total.

**Planned findings.** Data: (1) critical duplicates (versions 1.0.2 only; cell finding-duplicates); (2) critical gait-event clock wrong in sub-017 (1.0.2) and sub-011 (all versions, verify); (3) major format_error truncated sub-019 fdt; (4) sub-018 undocumented event names/73 channels vs sidecars (minor or major); (5) sub-008 gait events missing left toe-offs; (6) ratings and foot accelerometers not in dataset (minor data_missing); (7) trial_type empty (minor). Paper: N=19 includes three recordings counted twice (JASP rows identical); printed F values 102.15.21, 4.68, 1.31 inconsistent (paper_inconsistency); code_mismatch: average with zero rows, zapline output discarded, thresholds 300/600 ±1 s vs 350, order check compares list with itself, 0.5 s limit vs samples, 2 Hz high-pass, 38 pairs, interaction test reduces to DT even minus ST uneven; methods_unavailable questions: "negligible", sensorimotor activity, persisting parietal activity, "not fully diminished", how footprint features combine, clustering details. Outcomes resting on the claims file's assumed rules get `assumed: true`: gpm-cz-spectra-high-frequency-reduction, terrain-cluster-sources, ersp-beta-sources, gpm-beta-topography (also consider supp-*).

**Claims-file `data` field plan:** set terrain-difficulty-rating to `data: elsewhere` + `where`, and the three source claims (terrain-cluster-sources, ersp-beta-sources, gpm-beta-sources) to `data: with_inputs` (kernel and atlas are outside inputs); only this field, report it. Inputs to list: NadineJac/gaitEEG_task_terrain v1.0.1 commit ac695c5 (kernel, JASP reference values and ratings), brainstorm3 commit c7a8356… (cortex and atlas); list 1.0.0 snapshot use for the variant.

**Deviations to record:** Picard for AMICA; mne-icalabel ONNX; own zapline with 150-s chunks, no adaptive sigma; standard_1005 positions for IClabel/dipoles; spherical head grid (6 mm) dipoles; linear interpolation for stride resampling (paper "linearly resampled"); wavelets run on continuous data per condition; RANSAC random; clustering dimension reduction to 10 PCs; 15/16 distinct recordings; RANSAC seed shared across EEG claims (seed of gpm-cz-pattern-all-conditions).

Protocol-unclear points noted so far: whether the main sample is distinct recordings when the paper itself counted duplicates; using an earlier version of the same dataset to restore recordings; whether the author may set a claim's `data` field; GitHub as "another public archive"; five-seed repeats for expensive shared pipelines (runtime); the criterion binding to stored events that are on a wrong clock.

## 6. All user messages
- The initial task message (full content captured in section 1: author role, target, constraints, provenance, style rules, report format, foreground commands, time limits 00:18 start / 04:33 stop analysing / 05:18 hard stop).
- No other genuine user messages; the later user-role turns were system-reminders (speed instruction, task-tool nudges) and the dataviz skill text, plus this summary request.

## 7. Pending Tasks
1. (Optional small helper edits: restored recordings only first RANSAC seed; single-IC shortcut in `cluster_maps`; fix `sample` docstring.) If `gaiteeg.py` processing code changes, results must stay the same.
2. Write the notebook (builder script with nbformat), developing with cached pickles instead of `run_jobs` (patch stand/segments from `bounds.pkl`), including per-claim judge functions over all variants and 5 seeds, finding cells, clock pre-pass (head_acceleration for all 19, ~8 s read, template without 011/017, `fit_clock` 3 s each, alt strides for 011, 017, and 006's events for 008), figures, conclusions, summary.
3. Write `entry.yaml`, `requirements.in`, `README.md`; `python tools/entry.py lock entries/jacobsen-2022-mobile`; `python tools/entry.py all entries/jacobsen-2022-mobile` (≈50 min; run from the repo root; plan start by ~02:45 to 03:00 UTC so that a rerun is possible; notebook text edits force a rerun).
4. Confirm conclusions against `executed/jacobsen-2022-mobile/`; write `attempts/jacobsen-2022-mobile-01.yaml`; minimal `data` edits in the claims file; run `entry.py check`; then `python tools/entry.py handover entries/jacobsen-2022-mobile`.
5. Final report as specified. Do not commit or push.

## 8. Current Work
Clock was 02:10:11 UTC at the last check. I had just rerun sub-011 and sub-017 with clock-corrected alternative strides (main results identical to before, difference 0.0; pickles updated), loaded the dataviz skill and palette values, and appended `sample()` to `gaiteeg.py` (untested). The next thing was to write the notebook builder.

## 9. Optional Next Step
Write the notebook builder and dev-run it on the cached pickles (test `sample()`, evaluate the clock-corrected variant and seeds 1 to 4 for each EEG claim), then lock and do the clean run. From my last working message: "The claims file says to use the stored gait events, so those stay the main result, with the corrected clocks as a variant." and the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a630ebc-6f1b-43ff-835e-f4b6b695246f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +27800 dev.txt | head -c 29000
```

```
-16%  153.896                    1  reproduced           0.002  20-28 Hz, 3-16%
seed + 3000      0.013  20-28 Hz, 4-16%  164.111                    1  reproduced           0.002  20-28 Hz, 3-17%
seed + 4000      0.007  20-28 Hz, 3-16%  163.242                    1  reproduced           0.002  20-28 Hz, 3-16%
   [25 s]

####  ['claim:gpm-terrain-cluster']
                                        extent mean Hz  mean % GPM even GPM uneven      d   sign d, 38-pair cluster               outcome
main, 15 distinct              20-28 Hz, 4-16%  24.078   9.471   -0.046     -0.397  1.313  13/15              1.272            reproduced
raw threshold 600              20-28 Hz, 4-16%  24.078   9.471   -0.046     -0.397  1.313  13/15              1.272            reproduced
gait clocks corrected                      NaN     NaN     NaN      NaN        NaN    NaN    NaN                NaN        not_reproduced
ICA high-pass 2 Hz             20-28 Hz, 3-16%  23.843    9.51   -0.033     -0.388  1.335  13/15              1.318            reproduced
2 Hz, no zapline               20-28 Hz, 3-16%   23.84    9.38    -0.04     -0.395  1.327  14/15              1.287            reproduced
released code                  20-28 Hz, 5-16%  24.222   9.511   -0.054     -0.396  1.368  13/15              1.325  partially_reproduced
19 restored                    22-28 Hz, 5-16%  24.905  10.286   -0.106     -0.429  1.087  16/19              1.061  partially_reproduced
19 restored, clocks corrected  6-14 Hz, 22-45%   9.245  33.774   -0.195     -0.432  1.586  18/19              0.941        not_reproduced
paper's 19 folders             20-28 Hz, 5-16%  24.217  10.565   -0.068     -0.435  1.088  16/19              1.077  partially_reproduced
19 folders, released code      22-28 Hz, 5-16%  24.176  10.588   -0.059     -0.406  1.161  16/19              1.173            reproduced

Main analysis under five seeds:
                      extent mean Hz mean % GPM even GPM uneven      d   sign d, 38-pair clu
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +56800 dev.txt; ls -la fig*.png; date -u
```

```
uble | single                                   with     outcome
main, 15 distinct              +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.10 | -0.13 +0.05 -0.04  reproduced
raw threshold 600              +0.48 +0.47 +0.89 | -0.21 -0.20 -0.38  +0.29 -0.12 +0.10 | -0.13 +0.05 -0.04  reproduced
gait clocks corrected          +0.52 +0.51 +1.07 | -0.22 -0.22 -0.46  +0.34 -0.18 +0.16 | -0.14 +0.08 -0.07  reproduced
ICA high-pass 2 Hz             +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.10 | -0.13 +0.05 -0.04  reproduced
2 Hz, no zapline               +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.10 | -0.12 +0.05 -0.04  reproduced
released code                  +0.48 +0.48 +0.90 | -0.21 -0.21 -0.39  +0.29 -0.11 +0.10 | -0.13 +0.05 -0.04  reproduced
19 restored                    +0.43 +0.48 +0.88 | -0.19 -0.20 -0.38  +0.25 -0.13 +0.12 | -0.11 +0.05 -0.05  reproduced
19 restored, clocks corrected  +0.47 +0.51 +1.04 | -0.20 -0.22 -0.44  +0.28 -0.17 +0.16 | -0.12 +0.07 -0.07  reproduced
paper's 19 folders             +0.45 +0.52 +0.92 | -0.19 -0.22 -0.40  +0.25 -0.12 +0.11 | -0.11 +0.05 -0.05  reproduced
19 folders, released code      +0.45 +0.53 +0.95 | -0.19 -0.23 -0.41  +0.25 -0.11 +0.10 | -0.11 +0.05 -0.04  reproduced

Main analysis under five seeds:
                          without: double | single                                   with     outcome
seed + 0     +0.48 +0.47 +0.87 | -0.21 -0.20 -0.37  +0.29 -0.12 +0.10 | -0.13 +0.05 -0.04  reproduced
seed + 1000  +0.54 +0.46 +0.86 | -0.23 -0.20 -0.37  +0.34 -0.12 +0.10 | -0.15 +0.05 -0.04  reproduced
seed + 2000  +0.55 +0.46 +0.85 | -0.24 -0.20 -0.36  +0.35 -0.12 +0.09 | -0.15 +0.05 -0.04  reproduced
seed + 3000  +0.55 +0.46 +0.86 | -0.24 -0.20 -0.37  +0.36 -0.12 +0.10 | -0.15 +0.05 -0.04  reproduced
seed + 4000  +0.54 +0.46 +0.85 | -0.23 -0.20 -0.37  +0.34 -0.12 +0.10 | -0.14 +0.05 -0.04  reproduced
   [0 s]
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; wc -l gaiteeg.py; grep -n "^def \|^    def " gaiteeg.py; sed -n '/^def make_jobs/,/^def component_features/p' gaiteeg.py; cd $TMPDIR; . v/bin/activate; python - <<'E'
import pickle,glob
for f in sorted(glob.glob("res_*.pkl")):
    r=pickle.load(open(f,"rb"));print(f,r["seconds"],r["ica"]["n_iter"],list(r["reseeded"]))
E
cd -; grep -n -i "minute\|timeout" ../../tools/entry.py | head -20; free -g | head -2; nproc
```

```
835 gaiteeg.py
58:def get(url, start=None, stop=None):
72:def list_files(tag):
83:def recording(files, subject, kind):
88:def read_table(entry):
92:def read_events(entry):
98:def bounds(events, name):
103:def strides(events):
121:def load_eeg(fdt, n_chan, start, stop, streams=4):
132:def head_acceleration(job):
144:def stride_waveform(acc, t0, st, offset=0.0, rate=0.0, mid=0.0, points=25):
158:def circular_lag(wave, template):
166:def fit_clock(acc, t0, st, template):
181:def move(st, clock):
189:def fir(x, order, cutoff, kind):
196:def highpass(x, passband):
202:def spline(pos_from, pos_to):
207:def bad_channels(x, pos, rng):
231:def asr(x, calibration, cutoff=20):
259:def zapline(x, line=50, chunk=150):
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^def cluster_maps/,$p' entries/jacobsen-2022-mobile/gaiteeg.py; sed -n '/^def repeated/,/^def /p;/^def cluster_job/,/^def /p' entries/jacobsen-2022-mobile/gaiteeg.py | head -90
```

```
def cluster_maps(job):
    """ERSPs of a participant's components in the best cluster: projected to the 64 channels and
    summed (for the footprint), and each component's own (for the cluster GPM)."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        src, begin = job["sources"], job["t_sources"]
        t0 = min(begin.values())
        n = max(int((begin[k] - t0) * FS) + v.shape[1] for k, v in src.items())
        act = np.zeros((job["maps"].shape[1], n), np.float32)
        for k, v in src.items():
            i = int((begin[k] - t0) * FS)
            act[:, i:i + v.shape[1]] = v
        rule, stand, seg = {"350": (350, 0, "plausible")}, job["stand"], job["segments"]
        x = (job["maps"] @ act).astype(np.float32)
        own = gait_ersp(act, t0, stand, seg, job["strides"], rule, np.abs(x).max(0), center=False)["350"]["all"]
        if len(act) == 1:  # one component: its change from standing is the same at every channel
            chan = np.repeat(own, 64, axis=1)
        else:
            chan = gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
        return chan, own
[... 189 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > prof.py <<'E'
import sys,os,pickle,cProfile,pstats,time
sys.path[:0]=["entries/jacobsen-2022-mobile"]
import gaiteeg as g,zlib
F=g.list_files(g.VERSION);E=g.list_files(g.EARLIER)
S=[zlib.crc32(b"jacobsen-2022-mobile/gpm-cz-pattern-all-conditions")+1000*k for k in range(4)]
j=g.make_jobs(F,E,["sub-001"],{},S)["sub-001"]
p=cProfile.Profile();p.enable();r=g.process(j);p.disable()
print(r["seconds"],r["bads"]);pstats.Stats(p).sort_stats("cumtime").print_stats("gaiteeg|numexpr|solve|onnx|resample|label_comp",40)
E
/usr/bin/time -v python -W ignore prof.py 2>&1 | grep -v "^$" | cut -c1-150 | head -70
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; head -60 attempts/fouke-2025-01.yaml; ls entries/fouke-2025; grep -n "assum" -B3 claims/jacobsen-2022-mobile.yaml | grep -n "id:\|assum" | cut -c1-330; python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"));print(json.dumps(s["properties"].get("findings"),indent=0)[:7000]); print(json.dumps(s["properties"]["outcomes"])[:5000])
E
```

**Agent calls Bash**

```bash
cd  sed -n '1,60p' claims/jacobsen-2022-mobile.yaml; python3 - <<'E'
import re
s=open("claims/jacobsen-2022-mobile.yaml").read()
for i in ("terrain-difficulty-rating","gait-detection-accuracy","gpm-cz-spectra-high-frequency-reduction","terrain-cluster-sources"):
    a=s.index("id: "+i);print(s[a:a+2600]);print("=======")
E
grep -n "assumed\|with_inputs\|data: elsewhere\|elsewhere" docs/protocol.md schemas/claims.schema.json | cut -c1-600
```

```
[0;93m2026-12-30 02:23:30.646794469 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNX
283.96606516838074 [['Fz', 'FC1', 'PO8'], ['Fz', 'F10', 'PO8'], ['Fz', 'FC1', 'PO8'], ['Fz', 'PO8']]
         39303449 function calls (39177624 primitive calls) in 281.513 seconds
   Ordered by: cumulative time
   List reduced from 8264 to 165 due to restriction <'gaiteeg|numexpr|solve|onnx|resample|label_comp'>
   List reduced from 165 to 40 due to restriction <40>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        5    1.860    0.372   91.429   18.286 /tmp/claude-1001/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:711
       15    0.610    0.041   80.395    5.360 /tmp/claude-1001/v/lib/python3.12/site-packages/picard/solver.py:16(picard)
       10    6.655    0.665   64.041    6.404 entries/jacobsen-2022-mobile/gaiteeg.py:395(gait_ersp)
    21383    0.055    0.000   53.125    0.002 /tmp/claude-1001/v/lib/python3.12/site-packages/numexpr/necompiler.py:935(evaluate)
    21383   52.304    0.002   52.485    0.002 /tmp/claude-1001/v/lib/python3.12/site-packages/numexpr/necompiler.py:1045(re_evaluate)
     3200   11.556    0.004   52.291    0.016 entries/jacobsen-2022-mobile/gaiteeg.py:389(magnitude)
      3/1    0.157    0.052   40.716   40.716 /tmp/claude-1001/v/lib/python3.12/site-packages/onnxruntime/capi/onnxruntime_inference_collection.py:634
        4    9.127    2.282   38.182    9.546 entries/jacobsen-2022-mobile/gaiteeg.py:207(bad_channe
        3    2.935    0.978   32.530   10.843 entries/jacobsen-2022-mobile/gaiteeg.py:231(asr)
        3    1.286    0.429    6.582    2.194 entries/jacobsen-2022-mobile/gaiteeg.py:259(zapline)
       50    2.880    0.058    4.743    0.095 entries/jacobsen-2022-mobile/gaiteeg.py:381(wavelets)
        8    0.423    0.053    4.598    0.575 entries/jacobsen-2022-mobile/gaiteeg.py:213(<lambda>)
      386    2.556    0
[... 51 more lines not kept]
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
[... 261 more lines not kept]
```

```
# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
# captures differences of walking over even and uneven terrain but not of single and dual-task
# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
# article's figures were not at hand; their legends were. No claim rests on a value that only a
# figure shows. The dataset's data and files were not looked at.
#
# Code read:
# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
#   tables were read (group statistics), not the data stored in them.
# - github.com/NadineJac/gaitEEGfootprint, tag v1.2 (commit 8788f1a), "the footprint code":
#   the folder gaitEEGfootprint_lite is the one the analysis code uses.
# - github.com/NadineJac/gaitEEG_postICAopt (commit b05a668), "the pipeline comparison code":
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^def iclabel/,/^def decompose/p' entries/jacobsen-2022-mobile/gaiteeg.py; cat $TMPDIR/v/lib/python3.12/site-packages/mne_icalabel/iclabel/network/onnx.py | tail -60; sed -n '/^def decompose/,/^def wavelets/p' entries/jacobsen-2022-mobile/gaiteeg.py; sed -n 230,350p docs/protocol.md
```

```
def iclabel(raw, ica):
    """The IClabel network (ONNX copy in mne-icalabel) in a single-threaded session."""
    from importlib.resources import files

    import onnxruntime as ort
    from mne_icalabel.iclabel import get_iclabel_features
    from mne_icalabel.iclabel.network.onnx import _format_input_for_onnx
    from mne_icalabel.iclabel.network.utils import _format_input
    options = ort.SessionOptions()
    options.intra_op_num_threads = options.inter_op_num_threads = 1
    options.log_severity_level = 3
    net = ort.InferenceSession(files("mne_icalabel.iclabel.network") / "assets" / "ICLabelNet.onnx", options)
    topo, psd, auto = _format_input_for_onnx(*_format_input(*get_iclabel_features(raw, ica)))
    return net.run(None, {"topo": topo, "psds": psd, "autocorr": auto})[0]


def warm_start(unmix, back):
    """An earlier unmixing matrix expressed in a new whitened space (components by dimensions)."""
    from scipy.linalg import null_space, qr
    w = unmix @ back
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; python3 - <<'E'
s=open("gaiteeg.py").read()
s=s.replace('''(ONNX copy in mne-icalabel) in a single-threaded session."""''','''(ONNX copy in mne-icalabel); two threads that do not spin while idle."""''')
s=s.replace('''    options.intra_op_num_threads = options.inter_op_num_threads = 1
''','''    options.intra_op_num_threads, options.inter_op_num_threads = 2, 1
    options.add_session_config_entry("session.intra_op.allow_spinning", "0")
''')
a='''        bads = [bad_channels(x, pos, np.random.default_rng(s)) for s in job["seeds"]]
'''
assert a in s
s=s.replace(a,'''        draws = job["seeds"] if job.get("reseed", False) else job["seeds"][:1]
        bads = [bad_channels(x, pos, np.random.default_rng(s)) for s in draws]
''')
s=s.replace('''            if k and not job.get("reseed", False):
                break
''','')
s=s.replace("def pool_map(f, jobs, workers=3)","def pool_map(f, jobs, workers=4)")
open("gaiteeg.py","w").write(s)
E
sed -n 1,56p gaiteeg.py
cd $TMPDIR; . v/bin/activate; cat > ort.py_ <<'E'
import onnxruntime as ort,numpy as np,time
from importlib.resources import files
n=60;r=np.random.default_rng(0)
f={"topo":r.normal(size=(4*n,1,32,32)).astype("f"),"psds":r.normal(size=(4*n,1,1,100)).astype("f"),"autocorr":r.normal(size=(4*n,1,1,100)).astype("f")}
o={}
for t in (1,2):
    q=ort.SessionOptions();q.intra_op_num_threads=t;q.log_severity_level=3
    q.add_session_config_entry("session.intra_op.allow_spinning","0")
    s=ort.InferenceSession(files("mne_icalabel.iclabel.network")/"assets"/"ICLabelNet.onnx",q)
    t0=time.time();o[t]=s.run(None,f)[0];print(t,time.time()-t0)
print(abs(o[1]-o[2]).max())
E
python ort.py_
python - <<'E'
import re
s=open("cells.py").read()
s=s.replace("a = [np.abs(g.gpm(MAIN[\"cond\"])[:, k, :, CZ].mean(1)).mean(1) for k in ([0, 1], [2, 3])]","a = [np.abs(g.gpm(MAIN[\"cond\"])[:, :, :, CZ][:, k].mean(1)).mean(1) for k in ([0, 1], [2, 3])]")
s=s.replace("round(stats.wilcoxon(a[0][:, f].mean(1), a[1][:, f].mean(1)).pvalue, 3)","r3(stats.wilcoxon(a[0][:, f].mean(1), a[1][:, f].mean(1)).pvalue)")
# plain floats
s=s.replace("r3 = lambda v: np.round(float(v), 3)","r3 = lambda v: round(float(v), 3)")
s=s.replace("[round(np.mean([len(RESULTS[k][\"bads\"][s]) for k in DISTINCT]), 2) for s in range(5)]","[r3(np.mean([len(RESULTS[k][\"bads\"][s]) for k in DISTINCT])) for s in range(5)]")
s=s.replace('peak = {b: [int(np.argmax(g.gpm(MAIN["cond"]).mean((0, 1))[:50, CZ][:, f].mean(1))) for _ in [0]][0] for b, f in list(BANDS.items())[:2]}','peak = {b: int(np.argmax(g.gpm(MAIN["cond"]).mean((0, 1))[:50, CZ][:, f].mean(1))) + 1 for b, f in list(BANDS.items())[:2]}')
s=s.replace('"without: B C D E F": raw.mean(0).round(2), "with": clean.mean(0).round(2), "participants lower": (clean < raw).sum(0)','"without: B C D E F": " ".join(f"{v:.2f}" for v in raw.mean(0)), "with": " ".join(f"{v:.2f}" for v in clean.mean(0)), "participants lower": " ".join(map(str, (clean < raw).sum(0)))')
open("cells.py","w").write(s)
E
grep -n "wide\|theta (a)" cells.py | head; date -u
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
D=yaml.safe_load(open("claims/jacobsen-2022-mobile.yaml"))
for c in D["claims"]:
    if c["id"].startswith(("supp","terrain-cluster-top","gpm-beta-t","ersp-b","ersp-cz","gpm-terrain","gpm-no-int","eeg-pre","gpm-mod")): print(c["id"],"\n  ",c["criterion"][:1700],"\n   DATA",c.get("data"))
E
sed -n 700,775p claims/jacobsen-2022-mobile.yaml; sed -n 279,300p docs/protocol.md; sed -n 520,560p docs/protocol.md
```

```
"""Loading and EEG measures for OPENNEURO:ds003039 (walking over even and uneven terrain).

Data are streamed from the pinned snapshot 1.0.2 (openneuro:ds003039/1.0.2). Four recordings that
1.0.2 lost are read from the earlier snapshot 1.0.0 (openneuro:ds003039/1.0.0) for a variant only.

Where the parameters come from. "Criterion" is the criterion of gpm-cz-pattern-all-conditions or
stride-time-terrain in claims/jacobsen-2022-mobile.yaml, which cites the Methods and the authors'
code. "Code" is github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1.

- 250 Hz, FIR 0.2 to 60 Hz (orders 4126 and 56), channel rejection (5 s, 0.8, 4), ASR (cut-off 20,
  calibrated on standing), zapline at 50 Hz, spherical interpolation, full-rank average reference,
  ICA on 1-s epochs after a 1 Hz high-pass, 350 microvolts and 3 SD, IClabel eye > 0.9, wavelets of
  2 to 60 Hz with FWHM log2(f) at 1 Hz, 100 points per stride, dB to standing: criterion.
- Data span, from 60 s before start_restEEG to the last event: code (task_prep_ICA.m).
- ASR window 0.5 s, step half a window, at most 66% of dimensions: defaults of clean_rawdata 2.3.
- Channel rejection by RANSAC (50 samples of 25% of channels, 5-s windows, at most 40% broken time):
  defaults of clean_rawdata 2.3.

Substitutions, as the MATLAB tools cannot run here: extended Infomax by Picard for AMICA (both are
maximum-likelihood ICA; only eye components are removed), ONNX IClabel (same network), an own
[... 42 more lines not kept]
```

```
eeg-preprocessing-yield 
   The EEG processing is that of gpm-cz-pattern-all-conditions. A gait cycle is kept when it is plausible (stride-time-terrain) and no sample exceeds the amplitude threshold, with both readings of the threshold given there run. The tolerance on the channels is 0.5 because the paper gives that mean as a whole number. The analysis code's own count of kept cycles starts at one, so it is one too high. Reproduced when all means are within tolerance under one reading of the threshold; partially reproduced when four to six of the seven are. 
   DATA None
gpm-terrain-effect 
   The GPMs come from the EEG processing of gpm-cz-pattern-all-conditions. Each participant's mean map of ST even and DT even is compared with the mean of ST uneven and DT uneven, at Cz, from 6 to 40 Hz over the whole gait cycle, with a nonparametric cluster-based dependent samples permutation test at alpha 0.05 (Methods, Gait-phase related power modulations, and Statistical analysis). The Methods do not give the cluster statistic, the cluster-forming threshold, the tail or the number of permutations. The analysis code sets the summed t value (maxsum) as cluster statistic and FieldTrip's Monte Carlo method, and leaves the rest to EEGLAB 2020.0 and FieldTrip, whose defaults are a dependent samples t with a two-sided test at 0.05 overall, 4000 permutations, and a cluster-forming threshold of 0.05. These are followed. Reproduced when at least one cluster is significant and not reproduced otherwise. The paper prints no p-value for this test. The code enters the maps of the two tasks as separate units (38 pairs from 19 participants) where the Methods average them; the Methods' test with 19 pairs is the main result and the code's a variant. 
   DATA None
gpm-terrain-cluster 
   The significant cluster is the one found in gpm-terrain-effect; if there are several, the one that shares most time-frequency points with 18 to 34 Hz at 2 to 15%. The condition difference is averaged over the c
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > pf2.py_ <<'E'
import sys,pickle,cProfile,pstats,numpy as np,mne,time
sys.path[:0]=["entries/jacobsen-2022-mobile"]
import gaiteeg as g
from threadpoolctl import threadpool_limits
mne.set_log_level("ERROR")
r=pickle.load(open("res_sub-001.pkl","rb"));u=r["ica"]["unmix"];n=len(u)
from mne_icalabel.iclabel import get_iclabel_features
import mne_icalabel.iclabel.features as F
info=mne.create_info(mne.channels.make_standard_montage("standard_1005").ch_names[:64],250,"eeg")
el=g.read_table(g.recording(g.list_files("1.0.2"),"sub-001","electrodes.tsv")).iloc[:64]
info=mne.create_info(list(el["name"]),250,"eeg");info.set_montage("standard_1005")
x=(np.random.default_rng(0).normal(size=(64,250*1800))*1e-5)
with threadpool_limits(1):
    raw=mne.io.RawArray(x,info).set_eeg_reference("average")
    ica=mne.preprocessing.ICA(n,method="picard",max_iter=1,fit_params=dict(ortho=False,extended=True,w_init=np.eye(n)))
    ica.fit(mne.io.RawArray(x[:,:15000],info))
    p=cProfile.Profile();t=time.time();p.enable();f=get_iclabel_features(raw,ica);p.disable();print(time.time()-t)
pstats.Stats(p).sort_stats("tottime").print_stats(14)
E
python -W ignore pf2.py_ 2>&1 | grep -v "^$" | cut -c1-170; sed -n '/^def _eeg_topoplot/,/^def _eeg_rpsd/p;/^def _topoplotFast/,/^def /p' v/lib/python3.12/site-packages/mne_icalabel/iclabel/features.py | head -150
```

```
8.340048789978027
         4910748 function calls (4910183 primitive calls) in 8.339 seconds
   Ordered by: internal time
   List reduced from 425 to 14 due to restriction <14>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      121    2.029    0.017    2.029    0.017 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/fft/_pocketfft.py:58(_raw_fft)
        1    1.248    1.248    2.403    2.403 /tmp/claude-1001/v/lib/python3.12/site-packages/mne_icalabel/iclabel/features.py:323(_eeg_rpsd_compute_psdmed)
        1    0.900    0.900    2.620    2.620 /tmp/claude-1001/v/lib/python3.12/site-packages/mne_icalabel/iclabel/features.py:398(_eeg_autocorr_welch)
       60    0.646    0.011    2.995    0.050 /tmp/claude-1001/v/lib/python3.12/site-packages/mne_icalabel/iclabel/_utils.py:87(_gdatav4)
    61440    0.644    0.000    1.489    0.000 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/numeric.py:2373(isclose)
       60    0.362    0.006    0.362    0.006 {method 'partition' of 'numpy.ndarray' objects}
   122880    0.255    0.000    0.691    0.000 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/lib/_shape_base_impl.py:518(expand_dims)
   131475    0.226    0.000    0.226    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       62    0.209    0.003    0.289    0.005 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/shape_base.py:295(hstack)
   122940    0.179    0.000    0.292    0.000 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/numeric.py:1420(normalize_axis_tuple)
   123007    0.135    0.000    0.433    0.000 /tmp/claude-1001/v/lib/python3.12/site-packages/numpy/_core/fromnumeric.py:89(_wrapreduction_any_all)
        1    0.131    0.131    0.182    0.182 /tmp/claude-1001/v/lib/python3.12/site-packages/mne_icalabel/iclabel/features.py:156(_compute_ica_activations)
       61    0.113    0.002    0.113    0.002 {method 'take' of 'numpy.ndarray' objects}
   307200    0.091    0.000    0.133    0.000 /t
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jacobsen-2022-mobile; cp gaiteeg.py $TMPDIR/gaiteeg_old.py_; python3 - <<'E'
s=open("gaiteeg.py").read()
a=s.index("    def sums(tm):\n"); b=s.index("    out = []\n    for side, (lab, values) in enumerate(sums(t)):")
s=s[:a]+'''    def sums(tm):
        """Label the clusters of a stack of maps at once: points join within a map, never across."""
        res = []
        for sgn in (1, -1):
            lab, k = ndimage.label(sgn * tm > crit, structure=[np.zeros((3, 3)), [[0, 1, 0], [1, 1, 1], [0, 1, 0]],
                                                               np.zeros((3, 3))])
            res.append((lab, np.bincount(lab.ravel(), tm.ravel(), k + 1)[1:]))
        return res
    shape = diff.shape[1:]
    t = tmaps(np.ones((1, n)))[0].reshape(shape)
    signs = rng.choice([-1.0, 1.0], size=(n_perm, n))
    null = np.zeros((n_perm, 2))
    for start in range(0, n_perm, 500):
        tm = tmaps(signs[start:start + 500]).reshape(-1, *shape)
        for side, (lab, values) in enumerate(sums(tm)):
            owner = np.zeros(len(values), int)  # the map each cluster is in
            owner[lab[lab > 0] - 1] = np.nonzero(lab)[0]
            np.maximum.at(null[start:, side], owner, np.abs(values))
    null[:, 1] *= -1
'''+s[b:].replace("enumerate(sums(t)):","enumerate(sums(t[None])):").replace('"mask": lab == k + 1','"mask": lab[0] == k + 1')
open("gaiteeg.py","w").write(s)
E
cd $TMPDIR; . v/bin/activate; cat > ct.py_ <<'E'
import sys,time,importlib.util,numpy as np
from importlib.machinery import SourceFileLoader
sys.path[:0]=["entries/jacobsen-2022-mobile"]
import gaiteeg as n
o=SourceFileLoader("old","gaiteeg_old.py_").load_module()
from scipy.ndimage import gaussian_filter
r=np.random.default_rng(1);d=np.array([gaussian_filter(r.normal(size=(18,100)),(1.5,5)) for _ in range(15)])
d+=.02
for f in (o,n):
    t=time.time();q=f.cluster_test(d,np.random.default_rng(3));print(time.time()-t,[(c["p"],round(c["sum_t"],6),c["mask"].sum()) for c in q[1]][:5])
E
python -W ignore ct.py_; date -u
```

```
0.7694699764251709 [(np.float64(0.31992001999500125), np.float64(122.910698), np.int64(39)), (1.0, np.float64(-43.315984), np.int64(17)), (1.0, np.float64(34.821693), np.int64(14)), (1.0, np.float64(33.882308), np.int64(13)), (1.0, np.float64(25.400629), np.int64(11))]
0.3299896717071533 [(np.float64(0.31992001999500125), np.float64(122.910698), np.int64(39)), (1.0, np.float64(-43.315984), np.int64(17)), (1.0, np.float64(34.821693), np.int64(14)), (1.0, np.float64(33.882308), np.int64(13)), (1.0, np.float64(25.400629), np.int64(11))]
Wed Dec 30 02:27:57 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > prose.py <<'PY'
from quotes import QUOTES
NB="reproduce_jacobsen_2022_mobile.ipynb"
R_,P_,N_,B_="Reproduced","Partially reproduced","Not reproduced","Blocked: data missing"
T=[
("terrain-difficulty-rating","Uneven terrain is rated harder to walk on (medians 2 and 1)",R_),
("stride-time-terrain","Strides take longer on uneven terrain",R_),
("stride-time-task","Strides take longer in the dual task",P_),
("stride-time-no-interaction","No interaction of terrain and task on stride time",R_),
("stride-variability-terrain","Stride time varies more on uneven terrain",P_),
("stride-variability-no-task-effect","No task effect on stride time variability",R_),
("stride-variability-no-interaction","No interaction on stride time variability",R_),
("gait-detection-accuracy","Gait events agree with motion capture within about 2 ms",B_),
("gait-cycles-detected","209 gait cycles per participant and condition",R_),
("eeg-preprocessing-yield","Two channels removed, 58 components and 193 cycles kept",P_),
("gpm-cz-pattern-all-conditions","Theta and alpha rise and beta falls in double support, at Cz, in all conditions",R_),
("gpm-terrain-effect","Terrain changes the power modulation at Cz",R_),
("gpm-terrain-cluster","The change is a stronger beta decrease after heel strike on uneven terrain (d = 1.22)",R_),
("gpm-no-task-effect","The task does not change the power modulation",R_),
("gpm-no-interaction","No interaction in the power modulation",R_),
("gpm-modulation-greater-uneven","Alpha and beta are modulated more on uneven terrain",R_),
("terrain-cluster-topography","The terrain effect is largest around the vertex",N_),
("terrain-cluster-sources","Its sources: lingual gyrus and isthmus, with sensorimotor activity",P_),
("footprint-features-decrease","All five artifact features fall with artifact attenuation",R_),
("footprint-distance","The footprint moves by a median distance of 2.94",P_),
("ersp-cz-power-decreases","Power at Cz falls below standing in alpha, beta and at 50 Hz",N_),
("ersp-double-support-broadband-reduced","Attenuation reduces the broadband power in double support",R_),
("ersp-beta-topography","Lateral and neck beta power vanishes, leaving a parietal decrease",P_),
("ersp-beta-sources","The same in source space",P_),
("gpm-cz-artifact-attenuation-pattern","Attenuation turns the beta modulation at Cz around",R_),
("gpm-cz-spectra-high-frequency-reduction","Attenuation reduces modulation above 30 Hz and hardly below",P_),
("gpm-beta-topography","Neck beta modulation is reduced, and a frontocentral one emerges",P_),
("gpm-beta-sources","Occipital beta modulation is reduced",R_),
("supp-pipeline-comparison","Of five pipelines, spectral PCA reduces the artifact most",P_),
("supp-dipolar-clustering-similar","Clustering dipolar components gives a similar beta increase",R_),
]
from quotes import IDS
assert [t[0] for t in T]==IDS, set(IDS)^{t[0] for t in T}
DISC="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
SENS={"gpm-terrain-cluster","supp-pipeline-comparison","supp-dipolar-clustering-similar"}
tab="| Claim | Finding | Outcome |\n|---|---|---|\n"+"\n".join(f"| `{a}` | {b} | {c}{' (differs between seeds)' if a in SENS else ''} |" for a,b,c in T)
R={"quotes":QUOTES}
R["header"]=f"""# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039

This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).

**Dataset version.** Snapshot 1.0.2 (doi:10.18112/openneuro.ds003039.v1.0.2) is the one the paper cites and the newest. Variants also read four recordings from the published snapshot 1.0.0, because 1.0.2 lost them (see the data check). Every file is read at its versioned address.

**Claims.** They come from `claims/jacobsen-2022-mobile.yaml`, written from the version of record in PubMed Central (PMC9582531), its supplement and the authors' code. The criteria used below are in that file.

**Files read.** From 1.0.2: `participants.tsv`; the `eeg.json`, `eeg.fdt` and `events.tsv` files of sub-001 to sub-019 (the EEG of sub-005, sub-006, sub-009 and sub-019 is only compared by checksum and size); one electrode table, and the channel table and event description of sub-018. From 1.0.0: `participants.tsv`, and the same files of sub-07, sub-08, sub-13 and sub-26, with the events of sub-17. The checksums of the EEG files are printed below.

**From outside the dataset.** The authors' [analysis code](https://github.com/NadineJac/gaitEEG_task_terrain), tag v1.0.1 (commit ac695c5): the difficulty ratings, the per-participant stride times (for comparison only) and the source model's kernel. The cortex atlas of [Brainstorm](https://github.com/brainstorm-tools/brainstorm3) at commit c7a8356.

{tab}

{DISC}

Blocked. `gait-detection-accuracy` needs motion capture recorded together with the shoe sensors. Neither is in ds003039, and the paper's OSF record (doi:10.17605/OSF.IO/A8QCM) holds only the files that ran the experiment.""".replace("**Dataset version.**","Dataset version.").replace("**Claims.**","Claims.").replace("**Files read.**","Files read.").replace("**From outside the dataset.**","From outside the dataset.")
def r(k,o,t): R[k]=f"{o}.** {t}"
r("terrain-difficulty-rating","reproduced","The medians are 2 on uneven and 1 on even terrain. The differences deviate from normality (p = 0.0108), and the Wilcoxon test gives T = 171, p = 0.00015 and R = 1.00, as printed: 18 of 19 participants rated the lawn as harder and one rated both alike.")
r("stride-time-terrain","reproduced","Partial eta squared is 0.830 (paper 0.85) and d is -2.140 (paper -2.32), both within tolerance, with F(1, 15) = 73.25. All 16 participants have longer strides on uneven terrain. The paper's 19 folders give F = 101.83 with the time limits alone, close to the 102.15 of the authors' file. In 19 different people the effect is as clear and somewhat smaller (0.786 and -1.865), below the tolerance.")
r("stride-time-task","partially reproduced","Strides are longer in the dual task (F(1, 15) = 17.07, p = 0.00089, 14 of 16 participants), but the effect is smaller than stated: partial eta squared 0.532 and d = -1.033, against 0.601 and -1.194 in the authors' file, outside the tolerance. With the paper's 19 folders the values are 0.599 and -1.190, so the difference comes from the recordings counted twice. With 19 different people they are 0.440 and -0.862.")
r("stride-time-no-interaction","reproduced","The interaction is not significant (F(1, 15) = 1.46, p = 0.25), nor in any other sample or with the time limits alone (p from 0.13 to 0.29).")
r("stride-variability-terrain","partially reproduced","Variability is higher on uneven terrain (F(1, 15) = 8.97, p = 0.0091, 12 of 16 participants), but the effect is smaller than stated: partial eta squared 0.374 and d = -0.749, against 0.474 and -0.924 in the authors' file, outside the tolerance. The effect is significant in every sample. Even the paper's 19 folders with the time limits alone give less than the authors' file (0.402 and -0.799), as a few long or short strides weigh heavily in this measure.")
r("stride-variability-no-task-effect","reproduced","The task has no significant effect (F(1, 15) = 2.03, p = 0.17). This rests on a small margin: variability is lower in the dual task in every sample, and with 19 different people and the time limits alone the test gives p = 0.048.")
r("stride-variability-no-interaction","reproduced","The interaction is not significant (F(1, 15) = 0.09, p = 0.77), nor in any other sample (smallest p 0.16).")
r("gait-cycles-detected","reproduced","Counting every interval between right heel strikes, reading (a), gives 211.2 cycles over all conditions and 227.6, 236.5, 191.6 and 189.2 for ST even, DT even, ST uneven and DT uneven. The paper has 209, 227, 235, 189 and 188. Reading (b) is within tolerance too (204.6; 219.1, 235.1, 185.2, 178.8). With the four restored recordings the ranges are exactly those of the paper (202 to 281, 206 to 285, 160 to 291 and 160 to 234), and the 19 folders of 1.0.2 do not reach the lowest counts. So these numbers in the paper were counted in the 19 different people.")
r("eeg-preprocessing-yield","partially reproduced","Six of the seven means are within tolerance. The mean number of components kept is 56.5 (paper 58), and 204.6 cycles are kept (paper 193), with 219.5, 236.3, 184.8 and 177.8 per condition (211, 225, 171, 166). More channels are removed, 4.3 on average (1 to 9) against 2. The five seeds give means of 4.0 to 4.6, so the random draw does not explain it. The number may differ because the RANSAC step was rewritten here. Fz goes in many recordings, Cz in none.")
r("gpm-cz-pattern-all-conditions","reproduced","In all four conditions the theta and alpha GPMs at Cz are positive in double support and negative in single support, and the beta GPM is the reverse. This holds in every variant and under all five seeds. The group effects are small (beta in double support -0.07 to -0.19 dB), and 11, 12 and 12 of 15 participants show the sign of theta, alpha and beta. Theta peaks slightly later than alpha (point 15 against 12), as the paper says.")
r("gpm-terrain-effect","reproduced","One cluster is significant, p = 0.008, at 20 to 28 Hz and 4 to 16% of the gait cycle. All five seeds agree (p from 0.007 to 0.023), and so does the code's test with pairs of both tasks (p = 0.002). The result depends on the gait events of two recordings. With their clocks corrected, no cluster is significant in the 15 recordings (smallest p 0.087). With 19 people and corrected clocks one is (p = 0.013), but at 6 to 14 Hz and 22 to 45%. So a terrain effect is found with the deposited events, and its place in beta is not robust.")
r("gpm-terrain-cluster","reproduced","The cluster lies at a mean of 24.1 Hz and 9.5% of the cycle. Its mean GPM is -0.046 dB on even and -0.397 dB on uneven terrain, and d is 1.313 (paper 1.22, tolerance 1.098 to 1.342), with 13 of 15 participants in the same direction. The placement and signs hold under all five seeds, but d is above the tolerance under three of them (1.39, 1.43 and 1.395), so the outcome depends on the seed. With corrected gait clocks the beta cluster is not significant.")
r("gpm-no-task-effect","reproduced","No cluster is significant (smallest p 0.15), under all five seeds (0.111 to 0.219). The absence is not firm. A cluster at 18 to 26 Hz and about 70 to 80% of the cycle recurs in most variants, and it is significant with the released code's settings (p = 0.02), on the paper's 19 folders (p = 0.049) and with both together (p = 0.017). The authors' own settings on their own folders therefore find a task effect here, where the paper reports none.")
r("gpm-no-interaction","reproduced","The test as written finds no significant cluster (smallest p 0.262; 0.262 to 0.338 under five seeds). The usual interaction finds none either (p = 0.206). With 19 different people the test as written is significant (p = 0.019, 14 to 20 Hz), as it is on the paper's 19 folders (p = 0.049). As the claims file explains, this contrast is the difference between DT even and ST uneven, so a significant result there is no interaction.")
r("gpm-modulation-greater-uneven","reproduced","Both bands are modulated more on uneven terrain, under both readings. The mean absolute GPM rises from 0.408 to 0.463 dB in alpha and from 0.280 to 0.310 dB in beta; the range of the group mean rises from 0.90 to 1.04 and from 0.44 to 0.62 dB. All variants and seeds agree. The rise is descriptive, as in the paper: 10 of 15 participants show it in each band, and the printed Wilcoxon tests over participants are not significant.")
r("terrain-cluster-topography","not reproduced","The largest absolute difference is at I1, at the back of the neck (-0.39 dB), and Cz comes second (+0.35 dB), under all five seeds. The map does have a focus at the vertex: Cz has the largest positive difference (less power on uneven terrain), with C1, C2 and FC1 next to it. The difference at I1 has the opposite sign, which fits muscle activity left over the neck. With 19 people, or the paper's 19 folders, Cz comes first. So the miss is narrow and depends on the sample.")
r("terrain-cluster-sources","partially reproduced","The largest activity is in the left lingual gyrus, as the paper says. The mean over the sensorimotor regions is below that of the whole cortex (ratio 0.935), under all five seeds (0.834 to 0.935). On the paper's 19 folders both parts hold (ratio 1.099, peak in the right lingual gyrus). The comparison with the whole cortex is an assumption, as the paper gives no measure for activity at sensorimotor areas.")
r("footprint-features-decrease","reproduced","All five features fall: B from 0.85 to 0.00, C from 1.73 to 1.24, D from 1.55 to 1.22, E from 0.97 to 0.71 and F from 2.60 to 0.36. B and F fall in all 15 participants, C in 14, D in 12 and E in 12. Every variant and seed agrees. B falls to zero by construction, as the first spectral component, which carries what all frequencies share, is removed.")
r("footprint-distance","partially reproduced","The distance differs from zero (T = 120, p = 6e-05), but its median is 2.112 (range 1.24 to 7.20), below the paper's 2.94 and its tolerance (2.646). No variant reaches it (2.11 to 2.30). Any set of distances that are not all zero passes this test, so the median is what the claim turns on. It depends mostly on feature F, a ratio with a small denominator: without F it is 1.105.")
r("ersp-cz-power-decreases","not reproduced","Only two of the six values are below 0 dB: 50 Hz without attenuation (-0.51) and 18 to 32 Hz with it (-0.82). Power in the alpha band is above standing in both versions (+0.88 and +0.53). With the released code's settings the average contains rejected strides as zeros, which lowers every value; four of six are then below 0, and five of six on the paper's 19 folders, where only alpha with attenuation stays above (+0.03). So the decreases in the paper come in part from that average. The dip at 50 Hz with attenuation appears only without the zapline step. The two spectra correlate at 0.804 and part above 25 Hz.")
r("ersp-double-support-broadband-reduced","reproduced","The broadband power at Cz in double support falls from 2.02 to 0.43 dB, and its excess over single support from 0.84 to 0.08 dB, in all 15 participants.")
r("ersp-beta-topography","partially reproduced","Three of the four parts hold. Without attenuation, lateral channels are above standing (3.26 dB) and neck channels are higher (4.40) than the other lateral ones (2.88); with attenuation the lateral mean is -0.058 dB. The lowest power is at Cz (-0.91 dB), not at a parietal channel, though CPz (-0.85) and P3 (-0.80) follow closely. Without the zapline step the lowest channels are parietal, as in the paper, but the lateral mean stays just above 0 (0.068).")
r("ersp-beta-sources","partially reproduced","Activity falls from 133 to 25 in the temporal and from 158 to 35 in the occipital lobe (arbitrary units). With attenuation the limbic (cingulate) regions are highest (43) and the parietal lobe is not (28). Without the zapline step the parietal lobe is highest (45) and the claim's rule is met, on 15 recordings and on the paper's 19 folders. The paper gives no measure for the parietal part, so its rule is an assumption.")
r("gpm-cz-artifact-attenuation-pattern","reproduced","Without attenuation all three bands are higher in double support (+0.48, +0.47 and +0.87 dB) and lower in single support. With attenuation 18 to 40 Hz turns around (-0.12 in double, +0.05 in single support), while 4 to 16 and 42 to 60 Hz keep their direction. Every variant and seed agrees.")
r("gpm-cz-spectra-high-frequency-reduction","partially reproduced","Attenuation lowers the absolute GPM by 0.435 dB above 30 Hz and by 0.069 dB below. The lower reduction is 15.9% of the upper one and 16.9% of the value without attenuation, so neither reading meets the 10% that the criterion assumes for negligible. The five seeds give 15.9 to 17.7% and 16.9 to 17.5%. The contrast between the two ranges is as the paper describes; the paper gives no limit for negligible.")
r("gpm-beta-topography","partially reproduced","The neck GPM falls from 1.39 to 0.36 dB and stays above the median channel (0.232). Outside the listed neck channels the largest modulation is at Oz (0.34 dB), in every condition, and the frontocentral channels FC1 (0.31), Cz and C1 (0.30) follow. Oz lies between the neck channels O1 and O2, so what is left there may be neck muscle too; the authors' list, which the criterion uses, leaves it out.")
r("gpm-beta-sources","reproduced","Without attenuation the beta modulation is highest in the occipital lobe (82, arbitrary units), and attenuation reduces it to 19. Every variant and seed agrees.")
r("supp-pipeline-comparison","partially reproduced","Pipeline E changes the footprint most under both readings: distances of 2.53 for E, 2.32 for D, 2.14 for C, 0.93 for A and 0.55 for B. Only 4 of the 10 expected values are within tolerance. With the released code's settings on the paper's 19 folders, all five values without attenuation match the printed table (0.98, 1.92, 1.56, 1.00, 1.83), and 7 of 10 in total, so the printed values rest on those settings and on the recordings counted twice. The order depends on the random clustering: under one of five seeds D comes before E (3.15), which would be not reproduced.")
r("supp-dipolar-clustering-similar","reproduced","The best cluster has 13 components from 11 participants, a mean residual variance of 5% and lies 22.1 mm from the region of interest (paper: 14 from 12, 7.1%, 19.4 mm). Its GPM at 24 to 32 Hz is above 0 in both windows, +0.071 and +0.006 dB. The second is close to zero, and 7 and 9 of the 13 components are above 0. Four of five seeds agree; one gives -0.031 dB in the first window. The increase is as visible at Cz in the main analysis (+0.175 and +0.152 dB), where the supplement says it is not.")
R["summary"]=f"""## Summary

{tab}

{DISC}

What the results say together. The behavioural effects of terrain and task are there. The power modulation at Cz has the pattern the paper describes in all conditions, and artifact attenuation does what the paper says to the broadband activity. The central finding, a stronger beta decrease after heel strike on uneven terrain, appears with the deposited gait events, and it is no longer significant once the gait clocks of two recordings are corrected. The absence of a task effect in the EEG holds in the main analysis but not with the authors' settings.

Differences from the paper's method:

- Sample. The paper's 19 participants include three recordings counted twice. The main results use the 16 distinct recordings with gait events, and 15 for the EEG, as that of sub-019 is cut short.
- ICA by extended Infomax (Picard) for AMICA, the ONNX copy of the IClabel network, standard 10-05 positions for it, and new Python versions of the channel rejection, ASR and zapline steps, with zapline in chunks of 150 s and no adaptive limit.
- Dipoles for pipelines C and D are fitted in a spherical head on a 6 mm grid, and each clustering measure is reduced to 10 principal components.
- Where the paper's text and its code differ, the text is followed and the code is the variant called released code: amplitude limits of 300 and 600 microvolts with 1 s around each stride, no order rule, rejected strides averaged as zeros, a 2 Hz high-pass before the ICA, and the zapline output unused.

What was found about the dataset:

- Three recordings of 1.0.2 are deposited twice, and the recordings they replaced are only in the earlier snapshots.
- The gait events of sub-011 are late by 0.6 to 0.9 s, and those of sub-017 run on another clock, 4.7 s off at the first stride and 1.1 s at the last.
- The EEG file of sub-019 ends after 810 of 3555 s.
- sub-018 has 73 channels where its description has 67, and its gait events have names that nothing describes.
- In sub-008 (and sub-006) many strides lack an event or have them out of order.
- The difficulty ratings and the shoe sensors are not in the dataset."""
import re
for k,v in R.items():
    if isinstance(v,str):
        assert "—" not in v and " rather" not in v,k
        assert v.count("**") in (0,1),(k,v.count("**"))
missing=set(IDS)-set(R); print("no result:",missing)
if __name__=="__main__":
    import nbformat as nf,os
    from cells import cells
    nb=nf.v4.new_notebook()
    nb.metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}}
    for i,(k,t,s) in enumerate(cells(R)):
        c=(nf.v4.new_markdown_cell if k=="markdown" else nf.v4.new_code_cell)(s)
        c["id"]=f"c{i:03d}"
        if t:c.metadata["tags"]=t
        nb.cells.append(c)
    E="entries/jacobsen-2022-mobile/"
    nf.write(nb,E+NB)
    open(E+"requirements.in","w").write("\n".join("asrpy matplotlib mne mne-icalabel numexpr numpy<2.4 onnxruntime pandas python-picard scikit-learn scipy threadpoolctl".split())+"\n")
    open(E+"entry.yaml","w").write(f"""schema_version: 1
name: jacobsen-2022-mobile
type: reproduction
title: Mobile EEG of walking over even and uneven terrain (Jacobsen et al. 2022)
description: Tests the behavioural and EEG findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022)
  on OpenNeuro ds003039, 64-channel EEG recorded outdoors while people walked over even and uneven
  terrain, with and without a second task. It runs the paper's artifact attenuation and compares
  stride times, gait-phase related power modulations and the gait artifact footprint, on the
  distinct recordings and on the 19 folders the paper counted.
license: Apache-2.0
notebooks:
- path: {NB}
  title: Reproducing Jacobsen et al. (2022) from ds003039
  runtime_minutes: 50
helpers:
- gaiteeg.py
related:
- id: openneuro:ds003039/1.0.2
  relation: uses_data
- id: openneuro:ds003039/1.0.0
  relation: uses_data
- id: doi:10.3389/fspor.2022.945341
  relation: reproduces
""")
    rows="\n".join(f"| {b} | {c}{' (differs between seeds)' if a in SENS else ''} |" for a,b,c in T)
    open(E+"README.md","w").write(f"""# Jacobsen, Blum, Scanlon, Witt & Debener (2022) from ds003039

Tests the findings of [Jacobsen et al. (2022)](https://doi.org/10.3389/fspor.2022.945341) on
[OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2), snapshot 1.0.2:
64-channel EEG of people walking outdoors over even and uneven terrain, with and without a second
task (pressing a button).

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Before using the dataset, note that snapshot 1.0.2 holds three recordings twice (sub-005 = sub-007,
sub-006 = sub-008, sub-009 = sub-013), as the paper's own analysis does. The gait events of sub-011
and sub-017 are not on the clock of the EEG, and the EEG file of sub-019 is cut short. The main
results rest on the distinct recordings, 16 for behaviour and 15 for the EEG. Every claim is also
shown with the lost recordings restored from snapshot 1.0.0, on the paper's 19 folders, and with
the settings of the released code.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jacobsen-2022-mobile-01.yaml`](../../attempts/jacobsen-2022-mobile-01.yaml).

- `{NB}`: the analysis. It takes about 50 minutes, most of it the
  EEG processing of 19 recordings.
- `gaiteeg.py`: reading the recordings and gait events, the check of the gait clock against the
  head's accelerometer, the EEG processing, and the measures. Other notebooks on this dataset can
  import it.
""")
PY
. v/bin/activate; uv pip install -q nbformat; python prose.py; grep -n "nbconvert\|ipykernel\|def lock" -A3 tools/entry.py | head -30; grep -n "Wilcoxon p over\|Point of" dev.txt; date -u
```

```
no result: {'gait-detection-accuracy'}
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
68-STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
69-RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
70-REUSE_DAYS = 30                           # executed copies older than this are made again
--
535:def lock(entry_dir: Path, version: str | None = None) -> int:
536-    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
537-    version = version or python_of(entry_dir)
538-    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
--
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
649-    kernel = f"registry-{entry_dir.name}"
650-    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
651-                ["uv", "pip", "install", "--quiet", "--python", str(python),
--
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
654-        if subprocess.run(cmd).returncode != 0:
655-            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
656-            return 1
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
s=open("cells.py").read()
s=s.replace('''    "19 restored, clocks corrected": make(clocked(RESTORED)),
''','''    "19 restored, clocks corrected": make(clocked(RESTORED)),
    "19 restored, released code": make(RESTORED, **CODE),
''')
a=s.index('code = VARIANTS["19 folders, released code"]'); b=s.index("''')",a)
s=s[:a]+'''print("\\\\nReleased code's settings, group mean, on the paper's 19 folders (repeats included) and on 19 different people:")
for name in ("19 folders, released code", "19 restored, released code"):
    code = VARIANTS[name]
    both = pd.DataFrame({k: g.footprint(code[v].mean(0), LABELS) for k, v in (("raw", "raw"), ("E", "all"))}, index=list("BCDEF"))
    fits = (both - PRINTED[["raw", "E"]]).abs() <= TOL
    print(name); print(both.round(2).T.to_string()); print("within tolerance:", int(fits.to_numpy().sum()), "of 10; raw alone", int(fits.raw.sum()), "of 5")
'''+s[b:]
open("cells.py","w").write(s)
E
python -W ignore dev.py > dev2.txt 2>&1; date -u; grep -n "Error\|\[.* s\]$" dev2.txt | awk '{print}' | sort -t'[' -k2 -n | tail -12; grep -n "restored, released" -A5 dev2.txt | grep "restored, rel\|raw \|E  \|within" ; grep -A3 "Wilcoxon p over" dev2.txt; tail -40 dev2.txt
```

```
Wed Dec 30 02:36:01 UTC 2026
261:   [3 s]
85:   [7 s]
701:   [8 s]
32:   [9 s]
446:   [9 s]
470:   [9 s]
325:   [13 s]
371:   [13 s]
394:   [13 s]
348:   [15 s]
112:   [25 s]
717:   [257 s]
287:19 restored, released code     +0.10 +0.26 -0.08 | -0.05 -0.12 +0.04  +0.12 +0.22 -0.10 | -0.06 -0.10 +0.05    +0.27 +0.37 -0.18 | -0.13 -0.17 +0.08    +0.28 +0.38 -0.18 | -0.13 -0.18 +0.08  reproduced
314:19 restored, released code         0.042  22-30 Hz, 5-16%  129.743                    1      reproduced           0.012  22-30 Hz, 4-15%
337:19 restored, released code     22-30 Hz, 5-16%  25.238  10.143   -0.128     -0.421    1.1  16/19              1.088            reproduced
360:19 restored, released code         0.039  18-26 Hz, 68-82% -119.851                    1  not_reproduced           0.022  18-26 Hz, 68-82%
383:19 restored, released code         0.028  14-20 Hz, 68-90%  142.737                    1  not_reproduced                0.398  26-30 Hz, 19-29%
407:19 restored, released code     0.319 0.436         15  0.53 1.06  0.382 0.445         13  0.77 0.98  0.283 0.315        14  0.43 0.61  reproduced
432:19 restored, released code         Cz +0.29 I1 -0.28 C2 +0.24 CPz +0.24 C1 +0.22 PO9 -0.21               Cz      reproduced
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
s=open("prose.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("and the printed Wilcoxon tests over participants are not significant.","and the printed Wilcoxon tests over participants are not significant in these two bands (p = 0.229 and 0.135). In theta the rise is clearer (0.331 to 0.447 dB, p = 0.003).")
rep("(0.786 and -1.865), below the tolerance.","(0.786 and -1.865), and d is then outside the tolerance.")
rep("With 19 people, or the paper's 19 folders, Cz comes first.","With 19 people and the deposited events, or the paper's 19 folders, Cz comes first.")
rep("So these numbers in the paper were counted in the 19 different people.","This suggests that the paper counted these cycles in the 19 different people, unlike its stride times.")
rep("but the lateral mean stays just above 0 (0.068).","but the lateral mean stays just above 0 (0.068). All four parts hold in one variant, 19 different people with the released code's settings.")
rep("so the printed values rest on those settings and on the recordings counted twice.","while 19 different people match 3 of the 5, so the printed values seem to rest on those settings and on the recordings counted twice.")
rep("and is significant","and is significant") if s.count("and is significant")==1 else None
rep("The authors' own settings on their own folders therefore find a task effect here, where the paper reports none.","The authors' own settings on their own folders therefore find a task effect here, where the paper reports none; with 19 different people they do too (p = 0.039).")
open("prose.py","w").write(s)
g="entries/jacobsen-2022-mobile/gaiteeg.py"
t=open(g).read().replace("def pool_map(f, jobs, workers=4)","def pool_map(f, jobs, workers=3)");open(g,"w").write(t)
c="claims/jacobsen-2022-mobile.yaml"
t=open(c).read()
import re
for i in ("terrain-difficulty-rating","terrain-cluster-sources","ersp-beta-sources","gpm-beta-sources"):
    a=t.index("- id: "+i+"\n"); b=t.index("  criterion:",a)
    add="  data: with_inputs\n" if "sources" in i else "  data: elsewhere\n  where: GitHub NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), behavioral_analysis_JASP/naj_surface_difficulty.jasp\n"
    t=t[:b]+add+t[b:]
open(c,"w").write(t)
E
python prose.py; cd  git diff --stat; git diff | grep "^[+-]"; grep -n "data: with_inputs\|data: elsewhere" -A2 claims/fouke-2025.yaml | head -4
grep -n "commit\|ac695c5" $TMPDIR/code/gaitEEG_task_terrain/.git* 2>/dev/null | head -3
which python; python tools/entry.py lock entries/jacobsen-2022-mobile 2>&1 | tail -5; python tools/entry.py check entries/jacobsen-2022-mobile 2>&1 | tail -20; date -u
```

```
no result: {'gait-detection-accuracy'}
 claims/jacobsen-2022-mobile.yaml | 5 +++++
 1 file changed, 5 insertions(+)
--- a/claims/jacobsen-2022-mobile.yaml
+++ b/claims/jacobsen-2022-mobile.yaml
+  data: elsewhere
+  where: GitHub NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), behavioral_analysis_JASP/naj_surface_difficulty.jasp
+  data: with_inputs
+  data: with_inputs
+  data: with_inputs
/tmp/claude-1001/v/bin/python
wrote jacobsen-2022-mobile/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec 30 02:36:36 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
for c in yaml.safe_load(open("claims/jacobsen-2022-mobile.yaml"))["claims"]:
    e=c.get("expected")
    if e:
        e=e if isinstance(e,list) else [e]
        print(c["id"],[(x["quantity"][:70],x["value"],x.get("tolerance")) for x in e])
E
sed -n 560,640p docs/protocol.md; ls attempts | grep jacobsen; sed -n 350,400p docs/protocol.md
```

```
terrain-difficulty-rating [('median difficulty rating, uneven terrain', 2, 0.2), ('median difficulty rating, even terrain', 1, 0.1), ('Wilcoxon signed-rank statistic (sum of positive ranks, uneven minus ev', 171, 17.1)]
stride-time-terrain [('partial eta squared, main effect of terrain on stride time', 0.85, 0.085), ("Cohen's d, stride time, even minus uneven", -2.32, 0.232)]
stride-time-task [('partial eta squared, main effect of task on stride time', 0.6, 0.06), ("Cohen's d, stride time, ST minus DT", -1.19, 0.119)]
stride-variability-terrain [('partial eta squared, main effect of terrain on stride time variability', 0.47, 0.047), ("Cohen's d, stride time variability, even minus uneven", -0.95, 0.095)]
gait-detection-accuracy [('average temporal error of gait events against motion capture', 2, 0.2)]
gait-cycles-detected [('mean number of gait cycles detected, all conditions', 209, 20.9), ('mean number of gait cycles detected, ST even', 227, 22.7), ('mean number of gait cycles detected, DT even', 235, 23.5), ('mean number of gait cycles detected, ST uneven', 189, 18.9), ('mean number of gait cycles detected, DT uneven', 188, 18.8)]
eeg-preprocessing-yield [('mean number of channels removed per participant', 2, 0.5), ('mean number of independent components kept per participant', 58, 5.8), ('mean number of gait cycles kept, all conditions', 193, 19.3), ('mean number of gait cycles kept, ST even', 211, 21.1), ('mean number of gait cycles kept, DT even', 225, 22.5), ('mean number of gait cycles kept, ST uneven', 171, 17.1), ('mean number of gait cycles kept, DT uneven', 166, 16.6)]
gpm-terrain-cluster [("Cohen's d of the mean terrain difference within the cluster, even minu", 1.22, 0.122)]
footprint-distance [('median Euclidean distance between footprint vectors with and without a', 2.94, 0.294)]
supp-pipeline-comparison [('footprint feature B, group average, without attenuation', 0.97, 0.097), ('footprint feature C, group average, without attenuation', 1.96, 0.196), (
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
s=open("prose.py").read()
a="The attempt record, with the reasons and the differences from the paper's method, is\n[`attempts"
assert s.count(a)==1
s=s.replace(a,"""Checks made on the data: checksums of every EEG file against each other and the earlier snapshots,
file size against the stated duration and channel count, amplitudes, participant table, block
lengths, stride counts and event order, and the clock of the gait events against the head's
accelerometer in the EEG file. In 17 of the 19 recordings processed the two clocks are consistent.

"""+a)
open("prose.py","w").write(s)
E
python prose.py; ls papers/author-notes 2>/dev/null
cd  date -u; time python tools/entry.py all entries/jacobsen-2022-mobile 2>&1 | tail -40; date -u; ls -la executed/jacobsen-2022-mobile; free -g | head -2
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > attempt.py <<'PY'
import yaml,re
from prose import R,T,NB,SENS
M={"terrain-difficulty-rating":[2,1,171],"stride-time-terrain":[.830,-2.140],"stride-time-task":[.532,-1.033],"stride-variability-terrain":[.374,-.749],
"gait-cycles-detected":[211.2,227.6,236.5,191.6,189.2],"eeg-preprocessing-yield":[4.3,56.5,204.6,219.5,236.3,184.8,177.8],"gpm-terrain-cluster":1.313,"footprint-distance":2.112,
"supp-pipeline-comparison":[.97,1.97,1.41,.83,2.60,.00,1.36,1.26,.70,.36]}
ASSUMED={"terrain-cluster-sources":"Assumed, as the claims file does, that activity at sensorimotor areas means a mean above that of the whole cortex. The paper gives no measure.",
"ersp-beta-sources":"Assumed, as the claims file does, that parietal activity persists when the parietal lobe has the highest mean with attenuation. The paper shows this for illustration and gives no measure.",
"gpm-cz-spectra-high-frequency-reduction":"Assumed, as the claims file does, that negligible means under 10%, of the reduction above 30 Hz or of the value without attenuation. The paper gives no limit.",
"gpm-beta-topography":"Assumed, as the claims file does, that not fully diminished means that the neck mean stays above the median channel. The paper gives no measure."}
Q={"terrain-cluster-sources":"Question for the paper's authors. On what measure was activity at central sensorimotor areas judged?",
"ersp-beta-sources":"Question for the paper's authors. On what measure was parietal activity judged to persist?",
"gpm-cz-spectra-high-frequency-reduction":"Question for the paper's authors. Which reduction counts as negligible?",
"gpm-beta-topography":"Question for the paper's authors. What does not fully diminished mean, and were Oz and other posterior midline channels counted as neck?",
"supp-pipeline-comparison":"Question for the paper's authors. How do the five features combine into the decrease that ranks the pipelines?",
"supp-dipolar-clustering-similar":"Question for the paper's authors. How many principal components did each clustering measure keep, and how was similar judged?",
"gpm-terrain-effect":"Question for the paper's authors. Were the gait events used in the analysis on the clocks of 1.0.2 in sub-011 and sub-017, and did the printed cluster come from the 19 participant means or from the 38 pairs of the code?",
"ersp-cz-power-decreases":"Question for the paper's authors. Do the published spectra come from the average that holds rejected strides as zeros?",
"gpm-no-task-effect":"Question for the paper's authors. Did the released code, on the published snapshot, find the task cluster that it finds here?"}
SB="Sample. 16 distinct recordings of 1.0.2 in place of the paper's 19 folders, of which three are repeats. The three samples (16 distinct, 19 with the lost recordings from 1.0.0, the paper's 19 folders) are all shown."
SE="Sample. 15 distinct recordings of 1.0.2 with whole EEG in place of the paper's 19 folders, of which three are repeats and one (sub-019) is cut short. Variants use 19 different people, with four recordings from 1.0.0, and the paper's 19 folders."
PIPE="EEG processing in Python. ICA by extended Infomax (Picard) for AMICA, the ONNX copy of the IClabel network with standard 10-05 positions, and rewritten channel rejection, ASR and zapline steps (chunks of 150 s, no adaptive limit). The Methods' tools are MATLAB toolboxes."
SPEC="Strides are resampled to 100 points by linear interpolation (Methods, linearly resampled), and the wavelets run on the continuous data of each condition."
CLK="The stored gait events are used as they are, as the criterion asks, although those of sub-011 and sub-017 are not on the EEG's clock. A variant corrects them."
SEED="Channel rejection draws random subsets of channels. Its seed is that of gpm-cz-pattern-all-conditions, shared by the EEG claims; permutations and k-means use the claim's own seed. Each seed was also run with 1000, 2000, 3000 and 4000 added."
CD="The clustering of pipelines C and D reduces each measure to at most 10 principal components, a choice the supplement does not state, and fits dipoles in a spherical head on a 6 mm grid. Only the clustering is repeated under five seeds here."
SRC="The kernel is the authors' own (BS_kernel.mat). The regions are the Desikan-Killiany atlas of Brainstorm's default cortex at commit c7a8356, with its lobe grouping, as the paper names no atlas."
CLEAN=lambda s:re.sub(r"\s+"," ",s).strip()
out=[]
beh=[a for a,_,_ in T if a.startswith("stride")]+["gait-cycles-detected"]
for a,_,c in T:
    if a=="gait-detection-accuracy":
        out.append({"claim":a,"outcome":"blocked","blocked_by":"data_missing","notes":"Needs motion capture recorded together with the shoe sensors. ds003039 (1.0.0 to 1.0.2) holds neither, and the paper's OSF record (doi:10.17605/OSF.IO/A8QCM) holds only the files that ran the experiment. The paper names no other deposit. The head accelerometer in the EEG files confirms that 17 of 19 recordings share the clock of their gait events within about 6% of a stride, which is far coarser than 2 ms."})
        continue
    o={"claim":a,"outcome":c.lower().replace(" ","_"),"notebook":NB,"output":"claim:"+a}
    if a in M:o["measured"]=M[a]
    n=R[a].split(".** ",1)[1]
    if a in ("terrain-cluster-sources","ersp-beta-sources","gpm-beta-sources"):
        n+=" The kernel and atlas come from outside the dataset. The paper publishes no source values, so the outputs do not show whether a difference comes from them or from the EEG."
    if a in Q:n+=" "+Q[a]
    o["notes"]=n
    if a=="terrain-difficulty-rating": d=["The ratings are read from the data of the authors' JASP file, as ds003039 holds none. The test is computed here."]
    elif a in beh:
        d=[SB]
        if a!="gait-cycles-detected": d.append("Strides are kept by the order and time limits of the Methods, where the released code applies only the time limits. Both are shown.")
        else: d.append("The gait events of sub-019 are complete, so this recording is counted although its EEG is not.")
    else:
        d=[SE,PIPE]
        if a!="eeg-preprocessing-yield": d.append(SPEC)
        if a.startswith("supp"): d.append(CD)
        else: d+=[CLK,SEED]
        if "sources" in a: d.append(SRC)
        if a in ("gpm-terrain-effect","gpm-terrain-cluster","gpm-no-task-effect","gpm-no-interaction"): d.append("Cluster statistic, thresholds, tail and 4000 permutations are the defaults of the toolboxes the released code calls, as the claims file lists them. The permutations are random sign flips.")
    if a in ASSUMED: d.append(ASSUMED[a]); 
    o["deviations"]=d
    if a in ASSUMED:o["assumed"]=True
    if a in SENS:o["seed_sensitive"]=True
    if a=="gpm-terrain-cluster": o["notes"]+=" d under the five seeds is 1.313, 1.296, 1.39, 1.43 and 1.395."
    if a=="supp-pipeline-comparison": o["notes"]+=" The order (distance) under the five seeds of the clustering is E first with D at 2.32, 2.39, 3.15, 2.39 and 2.33 against 2.53 for E; the ten values do not depend on it."
    if a=="supp-dipolar-clustering-similar": o["notes"]+=" The two windows under the five seeds are 0.071 and 0.006, 0.1 and 0.031, -0.031 and 0.044, 0.076 and 0.029, 0.081 and 0.01 dB."
    out.append(o)
def D(kind,sev,st,cell=None,ver=None,**k):
    f={"kind":kind,**k,"severity":sev,"statement":st}
    if cell:f.update(notebook=NB,output="finding-"+cell)
    if ver:f["versions"]=ver
    return f
P=lambda kind,st,cell=None:{"kind":kind,"statement":st,**({"notebook":NB,"output":cell} if cell else {})}
F=[
D("identifier_missing","critical","Three recordings are deposited twice under different subjects, with different entries in participants.tsv. The EEG binaries of sub-005 and sub-007, of sub-006 and sub-008, and of sub-009 and sub-013 are identical, so 1.0.2 holds 16 people, not 19. Snapshot 1.0.0 has 16 distinct recordings, and the three that were replaced seem to be its sub-07, sub-08 and sub-13, which have the gender and age that participants.tsv of 1.0.2 gives for sub-005, sub-006 and sub-009.","duplicate-recordings",["1.0.2"]),
D("metadata_error","critical","The gait events of two recordings are not on the clock of the EEG. The head acceleration in the EEG file, cut at the right heel strikes, does not repeat from stride to stride as in the other 17. In sub-011 the events are late by 0.60 s at the first stride and 0.92 s at the last. In sub-017 they are late by 4.73 s at the first and 1.13 s at the last, a drift of 0.36%. Moved by these amounts, the events fit as well as in the other recordings. sub-011 is sub-17 of 1.0.0 with the same heel strikes; sub-017 is new in 1.0.2. The correction removes the significant beta cluster of the terrain effect in the 15 distinct recordings.","gait-event-clock",["1.0.0","1.0.2"]),
D("format_error","major","The EEG binary of sub-019 is cut short. It has 108569620 bytes, which is 810 s of the stated 3554.7 s and not a whole number of samples, and it ends before the first walk. The whole file is in 1.0.0 as sub-26, with the same events.","truncated-recording",["1.0.2"]),
D("metadata_error","major","The EEG binary of sub-018 has 73 channels, while channels.tsv and eeg.json describe 67. Read as described, the samples are scrambled. Its gait events are named IC_Right, IC_Left, TO_Right and TO_Left, which events.json does not describe, where all other recordings have RightHS, LeftHS, RightTO and LeftTO.","sub-018-description",["1.0.2"]),
D("other","major","Many strides of the recording stored as sub-006 and sub-008 lack a gait event or have them out of order. In sub-008 only 49, 93, 80 and 32% of the strides of ST even, DT even, ST uneven and DT uneven have the four events in order, and in sub-006, which holds other gait events for the same EEG, 45, 85, 100 and 2%. In the other recordings it is 85% or more.","gait-event-order",["1.0.2"],about="data"),
D("data_missing","minor","The difficulty ratings and the signals of the two shoe accelerometers, from which the gait events were detected, are not in the dataset. The ratings are in the authors' code repository; the shoe signals were not found, so the gait detection cannot be repeated or checked."),
D("metadata_insufficient","minor","The trial_type column of events.tsv, whose levels events.json documents, is empty (n/a) in all recordings. The event names are in the column value."),
P("other","The paper's 19 participants include three recordings counted twice. The stride times in the authors' JASP file are identical for sub-005 and sub-007 and for sub-009 and sub-013, and nearly so for sub-006 and sub-008, as in the published snapshot. The printed effect sizes of stride time are matched only with the repeats. The printed footprint without artifact attenuation is matched in all five features with them, and in three with 19 different people. The ranges of detected gait cycles fit 19 different people instead.","finding-paper-counts-duplicates")|{"about":"paper"},
P("paper_inconsistency","The printed F values for the terrain effects are misprints or do not agree with the authors' statistics output. Stride time has F(1.18) = 102.15.21 where the output gives 102.145, and stride time variability has 4.68 where it gives 16.205. The printed d of variability is -0.95 and the output's -0.924."),
P("code_mismatch","The released time-frequency code (gait_ersp.m) averages rejected strides as rows of zeros, so that each map is lowered by a constant that depends on how many strides were rejected. This changes the sign of power changes from standing. At Cz it moves two of six band values below 0 dB here, or three on the paper's 19 folders, and the Results describe all of them as decreases. The gait-phase related modulations are not affected.","claim:ersp-cz-power-decreases"),
P("code_mismatch","The released code differs from the Methods in further ways. The output of the zapline step is not used, the amplitude limits are 300 and 600 microvolts with 1 s around each stride where the Methods give 350, the check of the event order compares a list with itself, the lower time limit of 0.5 s is compared with samples, and the ICA is fitted after a 2 Hz high-pass."),
P("code_mismatch","The cluster tests of the released code enter the two levels of the other factor as separate units, 38 pairs where the Methods average to 19. Its interaction test reduces to DT even against ST uneven, which is not the interaction of the design. With the code's settings the task effect that the paper reports as absent is significant here, at 18 to 26 Hz late in the gait cycle.","claim:gpm-no-task-effect"),
P("methods_unavailable","The paper gives no measure for a negligible reduction below 30 Hz (Results, EEG data quality), activity at sensorimotor areas (Results, Gait-phase related power modulations), persisting parietal activity, or neck activity that is not fully diminished. Which measures did the authors use?"),
P("methods_unavailable","The supplement does not say how the five footprint features combine into the decrease that ranks the pipelines, how many principal components each clustering measure kept, or how similar results of pipelines D and E were judged. What was used?"),
]
F[7]={"kind":"other","about":"paper",**{k:v for k,v in F[7].items() if k not in("kind","about")}}
rec={"schema_version":3,"id":"jacobsen-2022-mobile-01","datasets":[{"archive":"openneuro","id":"ds003039","version":"1.0.2","doi":"10.18112/openneuro.ds003039.v1.0.2","relation":"primary"}],
"paper":"doi:10.3389/fspor.2022.945341","date":"2026-12-30","entry":"jacobsen-2022-mobile",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/52644332446"}},
"inputs":[{"what":"Difficulty ratings of the 19 participants (naj_surface_difficulty.jasp), used for terrain-difficulty-rating; stride times and their variability per participant (sub-all_strideTime.jasp, sub-all_strideTimeVar.jasp), used only for comparison; and the source model's inversion kernel (BS_kernel.mat).","source":"https://github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1, commit ac695c5"},
{"what":"The default cortex surface with the Desikan-Killiany atlas and its lobes (tess_cortex_pial_low.mat), used for the three source claims.","source":"https://github.com/brainstorm-tools/brainstorm3 at commit c7a8356442d100f2986785a2685c1de263cd7f78"},
{"what":"An earlier snapshot of the same dataset, for the variants with 19 different people (its sub-07, sub-08, sub-13 and sub-26) and to trace the findings. No outcome rests on it.","source":"doi:10.18112/openneuro.ds003039.v1.0.0"}],
"outcomes":out,"findings":F}
rec=yaml.safe_load(yaml.safe_dump(rec))
def walk(x):
    if isinstance(x,str): assert "—" not in x and " rather" not in x and ": " not in x.replace("",""),x[:300]
    elif isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
Dm.add_representer(float,lambda d,v:d.represent_scalar("tag:yaml.org,2002:float",repr(v)))
if __name__=="__main__":
    def fix(x):
        if isinstance(x,str): return x.replace(": "," - ") if ": " in x and not x.startswith("http") else x
        if isinstance(x,dict): return {k:fix(v) for k,v in x.items()}
        if isinstance(x,list): return [fix(v) for v in x]
        return x
    def seek(x,p=""):
        if isinstance(x,str) and ": " in x: print("COLON",p,x[max(0,x.index(": ")-60):x.index(": ")+30])
        if isinstance(x,dict): [seek(v,p+"/"+k) for k,v in x.items()]
        if isinstance(x,list): [seek(v,p+"/"+(v.get("claim","") if isinstance(v,dict) else "")) for v in x]
    seek(rec)
    head="# Attempt to reproduce Jacobsen et al. (2022) on OPENNEURO:ds003039, snapshot 1.0.2.\n"
    open("attempts/jacobsen-2022-mobile-01.yaml","w").write(head+yaml.dump(rec,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
PY
echo ok
```

```
no result: {'gait-detection-accuracy'}
Wed Dec 30 02:36:49 UTC 2026
Installed kernelspec registry-jacobsen-2022-mobile in executed/jacobsen-2022-mobile/.venv/share/jupyter/kernels/registry-jacobsen-2022-mobile
0 error(s)
pass  reproduce_jacobsen_2022_mobile.ipynb  (3183 s)

real	53m24.293s
user	146m32.104s
sys	8m49.309s
Wed Dec 30 03:30:14 UTC 2026
total 916
drwxr-xr-x 3 runner runner   4096 Dec 30 03:30 .
drwxr-xr-x 3 runner runner   4096 Dec 30 02:37 ..
-rw-r--r-- 1 runner runner    335 Dec 30 03:30 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 02:37 .venv
-rw-r--r-- 1 runner runner 915682 Dec 30 03:30 reproduce_jacobsen_2022_mobile.ipynb
-rw-r--r-- 1 runner runner    189 Dec 30 03:30 result.json
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           5          14
```

```
ok
Shell cwd was reset to
```

**Agent**

The clean run passed in 53 minutes, under the 60-minute limit. Next I'm comparing its outputs with the development run the conclusions were written from.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > ext.py_ <<'E'
import nbformat,base64
nb=nbformat.read("executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb",4)
o=open("clean.txt","w");k=0
for c in nb.cells:
    if c.cell_type!="code":continue
    print("\n#### ",c.metadata.get("tags",[]),file=o)
    for x in c.outputs:
        if x.output_type=="stream":
            print(x.text.rstrip("\n"),file=o)
            if x.name=="stderr":print("STDERR",x.text[:500])
        elif "image/png" in x.get("data",{}): k+=1;open(f"cl{k}.png","wb").write(base64.b64decode(x.data["image/png"]))
E
python ext.py_; diff -b <(grep -v "^   \[" dev2.txt | grep -v "^$") <(grep -v "^$" clean.txt) | cut -c1-260 | head -150; tail -3 clean.txt
```

```
STDERR [0;93m2026-12-30 02:40:06.508443718 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

STDERR [0;93m2026-12-30 02:40:09.095700261 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

STDERR [0;93m2026-12-30 02:40:14.570920410 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

STDERR [0;93m2026-12-30 02:46:40.971218814 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

STDERR [0;93m2026-12-30 02:46:50.649984629 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

STDERR [0;93m2026-12-30 02:49:14.188203728 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > num.py_ <<'E'
import re
from prose import R,IDS
t=open("clean.txt").read()
cells={}
for b in re.split(r"\n####  ",t)[1:]:
    h,_,body=b.partition("\n");m=re.search(r"claim:([\w-]+)",h)
    if m:cells[m[1]]=body
exp=__import__("yaml").safe_load(open("claims/jacobsen-2022-mobile.yaml"))
exp={c["id"]:str(c) for c in exp["claims"]}
for i in IDS:
    if i not in R: continue
    nums=set(float(x) for x in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?",cells[i]))
    miss=[]
    for x in re.findall(r"(?<![\w-])-?\d+\.\d+(?:e-?\d+)?",R[i]):
        v=abs(float(x));d=len(x.split(".")[1]) if "e" not in x else 9
        if not any(abs(round(abs(n),d)-v)<1e-9 or abs(abs(n)-v)<=.5*10**-d+1e-9 for n in nums): miss.append(x+("(claim)" if x in exp[i] else ""))
    print(i,miss)
E
python num.py_ | grep -v "\[\]$"; grep -n "Point of" clean.txt; date -u; grep -n "def entry_hash" -A16 tools/entry.py; sed -i 's/^D("identifier_missing","critical"/D("metadata_error","critical"/' attempt.py; python attempt.py; cd  python tools/entry.py check entries/jacobsen-2022-mobile | tail; python tools/entry.py handover --help | head -20
```

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4 5 6; do cmp cl$i.png fig$i.png >/dev/null; done; . v/bin/activate; python - <<'E'
from PIL import Image
ims=[Image.open(f"cl{i}.png").convert("RGB") for i in range(1,7)]
w=max(i.width for i in ims);h=sum(i.height for i in ims)
o=Image.new("RGB",(w,h),"white");y=0
for i in ims:o.paste(i,(0,y));y+=i.height
o.save("all.png")
E
```

**Agent calls Bash**

```bash
cd  sed -n 640,720p docs/protocol.md; sed -n 400,500p docs/protocol.md
```

```
no result: {'gait-detection-accuracy'}
gait-cycles-detected ['1.0']
gpm-terrain-cluster ['1.22(claim)', '1.098', '1.342']
footprint-distance ['2.94(claim)', '2.646']
gpm-cz-spectra-high-frequency-reduction ['15.9', '16.9', '15.9', '17.7', '16.9', '17.5']
supp-dipolar-clustering-similar ['22.1', '7.1', '19.4']
317:Point of the first half cycle with the highest GPM: {'theta': 15, 'alpha': 12} % (theta is said to be slightly later)
Wed Dec 30 03:30:29 UTC 2026
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
[... 42 more lines not kept]
```

```
Shell cwd was reset to
```

```
Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
tested on the claims file, and a later attempt takes up any change.

After the first round, fix what it found, re-run, and hand over the full
executed notebook for the second round. Record each round under
`verifications`, saying what was reviewed. Give the verifier's reasons in its
own words, and what you changed in reply under `response`. An outcome the verifier disagrees
[... 161 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; sed -n 10,24p attempts/jacobsen-2022-mobile-01.yaml; python - <<'E'
s=open("prose.py").read()
a='tab="| Claim'
s=s.replace(a,'''head="| Claim | Finding | Here |\\n|---|---|---|\\n"+"\\n".join(f"| `{a}` | {b} | {'blocked, data missing' if c==B_ else 'tested'} |" for a,b,c in T)
'''+a,1)
i=s.index('R["header"]=');j=s.index('def r(k,o,t)')
h=s[i:j]; assert h.count("{tab}")==1 and h.count("{DISC}\n\n")==1
h=h.replace("{tab}","{head}").replace("{DISC}\n\n","")
s=s[:i]+h+s[j:]
s=s.replace("runtime_minutes: 50","runtime_minutes: 53").replace("It takes about 50 minutes","It takes about 53 minutes")
open("prose.py","w").write(s)
t=open("attempt.py").read()
t=t.replace('''    o["notes"]=n
''','''    o["notes"]=n.replace("(paper: ","(paper ").replace(": ","; ")
''')
open("attempt.py","w").write(t)
E
python prose.py; python attempt.py; python - <<'E'
import nbformat
nb=nbformat.read("entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb",4)
print(nb.cells[0].source[:900]); print([c.source[:80] for c in nb.cells if c.cell_type=="markdown" and "eproduced" in c.source and "**Result" not in c.source])
E
cd  python tools/entry.py check entries/jacobsen-2022-mobile | tail -5
```

```
entry: jacobsen-2022-mobile
findings:
-
kind: metadata_error
notebook: reproduce_jacobsen_2022_mobile.ipynb
output: finding-duplicate-recordings
severity: critical
statement: Three recordings are deposited twice under different subjects, with different entries in participants.tsv.
The EEG binaries of sub-005 and sub-007, of sub-006 and sub-008, and of sub-009 and sub-013 are identical,
so 1.0.2 holds 16 people, not 19. Snapshot 1.0.0 has 16 distinct recordings, and the three that were replaced
seem to be its sub-07, sub-08 and sub-13, which have the gender and age that participants.tsv of 1.0.2
gives for sub-005, sub-006 and sub-009.
versions:
- 1.0.2
-
no result: {'gait-detection-accuracy'}
no result: {'gait-detection-accuracy'}
# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039

This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; sed -i 's/super().increase_indent(flow,True)/super().increase_indent(flow,False)/; s/yaml.safe_load(yaml.safe_dump(rec))/__import__("copy").deepcopy(rec)/' attempt.py; sed -i 's/^class Dm(yaml.SafeDumper):/class Dm(yaml.SafeDumper):\n    def ignore_aliases(self,d): return True/' attempt.py
python attempt.py; cd  python tools/entry.py check entries/jacobsen-2022-mobile | tail -8; sed -n 1,75p attempts/jacobsen-2022-mobile-01.yaml; wc attempts/jacobsen-2022-mobile-01.yaml; cat entries/jacobsen-2022-mobile/entry.yaml entries/jacobsen-2022-mobile/README.md; date -u
```

```
no result: {'gait-detection-accuracy'}
error: attempts/jacobsen-2022-mobile-01.yaml: dataset ds003039 version '1.0.2' differs from '1.0.0' in entry.yaml
1 error(s)
# Attempt to reproduce Jacobsen et al. (2022) on OPENNEURO:ds003039, snapshot 1.0.2.
schema_version: 3
id: jacobsen-2022-mobile-01
datasets:
  - archive: openneuro
    id: ds003039
    version: 1.0.2
    doi: 10.18112/openneuro.ds003039.v1.0.2
    relation: primary
paper: doi:10.3389/fspor.2022.945341
date: '2026-12-30'
entry: jacobsen-2022-mobile
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
s=open("prose.py").read()
s=s.replace("""- id: openneuro:ds003039/1.0.0
  relation: uses_data
""","").replace("Every claim is also\nshown with","Most claims are also\nshown with")
open("prose.py","w").write(s)
E
python prose.py; cd  cp entries/jacobsen-2022-mobile/requirements.lock.txt $TMPDIR/lock_before; python tools/entry.py lock entries/jacobsen-2022-mobile; diff $TMPDIR/lock_before entries/jacobsen-2022-mobile/requirements.lock.txt && echo same lock; grep -n python entries/jacobsen-2022-mobile/entry.yaml; python tools/entry.py check entries/jacobsen-2022-mobile | tail -4 ; cp executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb $TMPDIR/first_run.ipynb; mv $TMPDIR/clean.txt $TMPDIR/clean1.txt; ls entries/jacobsen-2022-mobile
date -u; time python tools/entry.py all entries/jacobsen-2022-mobile 2>&1 | tail -10; date -u
```

**Agent calls Bash**

```bash
cd  sed -n '/^findings/,$p' attempts/jacobsen-2022-mobile-01.yaml; grep -n "claim: gpm-terrain-effect" -A45 attempts/jacobsen-2022-mobile-01.yaml; git status --short
```

```
no result: {'gait-detection-accuracy'}
wrote jacobsen-2022-mobile/requirements.lock.txt (Python 3.13, with hashes)
same lock
11:python: "3.13"
0 error(s)
README.md
__pycache__
entry.yaml
gaiteeg.py
reproduce_jacobsen_2022_mobile.ipynb
requirements.in
requirements.lock.txt
Wed Dec 30 03:32:01 UTC 2026
Installed kernelspec registry-jacobsen-2022-mobile in executed/jacobsen-2022-mobile/.venv/share/jupyter/kernels/registry-jacobsen-2022-mobile
0 error(s)
pass  reproduce_jacobsen_2022_mobile.ipynb  (3110 s)

real	52m14.849s
user	143m10.984s
sys	8m17.626s
[... 1 more lines not kept]
```

```
findings:
  - kind: metadata_error
    severity: critical
    statement: Three recordings are deposited twice under different subjects, with different entries in
      participants.tsv. The EEG binaries of sub-005 and sub-007, of sub-006 and sub-008, and of sub-009
      and sub-013 are identical, so 1.0.2 holds 16 people, not 19. Snapshot 1.0.0 has 16 distinct recordings,
      and the three that were replaced seem to be its sub-07, sub-08 and sub-13, which have the gender
      and age that participants.tsv of 1.0.2 gives for sub-005, sub-006 and sub-009.
    notebook: reproduce_jacobsen_2022_mobile.ipynb
    output: finding-duplicate-recordings
    versions:
      - 1.0.2
  - kind: metadata_error
    severity: critical
    statement: The gait events of two recordings are not on the clock of the EEG. The head acceleration
      in the EEG file, cut at the right heel strikes, does not repeat from stride to stride as in the
      other 17. In sub-011 the events are late by 0.60 s at the first stride and 0.92 s at the last. In
      sub-017 they are late by 4.73 s at the first and 1.13 s at the last, a drift of 0.36%. Moved by
      these amounts, the events fit as well as in the other recordings. sub-011 is sub-17 of 1.0.0 with
      the same heel strikes; sub-017 is new in 1.0.2. The correction removes the significant beta cluster
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python ext.py_ >/dev/null; diff -b <(grep -v "\[W:onnx\|^$\| s$" clean1.txt) <(grep -v "\[W:onnx\|^$\| s$" clean.txt) | cut -c1-250
python num.py_ | grep -v "\[\]$"
python - <<'E'
s=open("attempt.py").read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('"gait-event-clock",["1.0.0","1.0.2"]','"gait-event-clock",["1.0.0","1.0.1","1.0.2"]')
rep("At Cz it moves two of six band values below 0 dB here, or three on the paper's 19 folders, and the Results describe all of them as decreases.","Without artifact attenuation, power at Cz over 18 to 32 Hz is 0.53 dB above standing with the Methods' settings and 0.24 dB below it with the code's, which also differ in the amplitude limits. The Results describe it as a decrease.")
rep("The printed footprint without artifact attenuation is matched in all five features with them, and in three with 19 different people.","With the released code's settings, the printed group footprint without artifact attenuation is matched in all five features with them, and in three with 19 different people.")
open("attempt.py","w").write(s)
E
python attempt.py
python - <<'E'
import sys;sys.path.insert(0,"entries/jacobsen-2022-mobile")
import gaiteeg as g
a,b,c=[g.list_files(v) for v in ("1.0.0","1.0.1","1.0.2")]
k="sub-17";f=lambda x:[(n,v["id"][-20:]) for n,v in x.items() if n.startswith(k) and "events.tsv" in n]
print(f(a),f(b)); 
import collections
print([n for n in a if n in b and a[n]["id"]!=b[n]["id"]][:5], len(a),len(b))
E
cd  rm -rf entries/jacobsen-2022-mobile/__pycache__; python tools/entry.py check entries/jacobsen-2022-mobile | tail -4; python tools/entry.py handover entries/jacobsen-2022-mobile | tail -8; find executed/jacobsen-2022-mobile/handover -type f; grep -c "Result: \|## Summary" executed/jacobsen-2022-mobile/handover/*.ipynb; ls -la scripts .idea | head; git status --short; date -u
```

```
660c660
< Whole notebook: 53 min
---
> Whole notebook: 52 min
no result: {'gait-detection-accuracy'}
gait-cycles-detected ['1.0']
gpm-terrain-cluster ['1.22(claim)', '1.098', '1.342']
footprint-distance ['2.94(claim)', '2.646']
gpm-cz-spectra-high-frequency-reduction ['15.9', '16.9', '15.9', '17.7', '16.9', '17.5']
supp-dipolar-clustering-similar ['22.1', '7.1', '19.4']
no result: {'gait-detection-accuracy'}
[('sub-17/eeg/sub-17_task-freeWalking_events.tsv', 'de060b6953c21c87198d')] [('sub-17/eeg/sub-17_task-freeWalking_events.tsv', 'de060b6953c21c87198d')]
['CHANGES', 'dataset_description.json'] 136 136
0 error(s)
wrote executed/jacobsen-2022-mobile/handover
executed/jacobsen-2022-mobile/handover/reproduce_jacobsen_2022_mobile.ipynb
executed/jacobsen-2022-mobile/handover/jacobsen-2022-mobile.yaml
executed/jacobsen-2022-mobile/handover/gaiteeg.py
0
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 00:17 .idea
[... 16 more lines not kept]
```

**Agent**

The attempt is finished and ready for verification. Of 30 claims, 17 reproduced, 10 partially reproduced, 2 did not reproduce and 1 is blocked. The clean run passed, `entry.py check` gives 0 errors, and the handover package is in `executed/jacobsen-2022-mobile/handover/`. I haven't committed anything.

The paper's central result, a stronger beta decrease after heel strike on uneven terrain, reproduces with the gait events as deposited. **It is no longer significant once the gait clocks of two recordings are corrected** (smallest p 0.087).

## 1. Outcomes

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| terrain-difficulty-rating | reproduced | medians 2 and 1, T = 171 (same) |
| stride-time-terrain | reproduced | eta² 0.830, d −2.14 (0.85, −2.32) |
| stride-time-task | partial | eta² 0.532, d −1.03 (0.60, −1.19) |
| stride-time-no-interaction | reproduced | p = 0.25 |
| stride-variability-terrain | partial | eta² 0.374, d −0.75 (0.47, −0.95) |
| stride-variability-no-task-effect | reproduced | p = 0.17 |
| stride-variability-no-interaction | reproduced | p = 0.77 |
| gait-detection-accuracy | blocked, `data_missing` | no motion capture is shared |
| gait-cycles-detected | reproduced | 211 per condition (209) |
| eeg-preprocessing-yield | partial | 6 of 7 values fit; 4.3 channels removed (2) |
| gpm-cz-pattern-all-conditions | reproduced | all signs hold in all four conditions |
| gpm-terrain-effect | reproduced | p = 0.008 |
| gpm-terrain-cluster | reproduced, seed-sensitive | d = 1.31 (1.22) |
| gpm-no-task-effect | reproduced | p = 0.15 |
| gpm-no-interaction | reproduced | p = 0.26 |
| gpm-modulation-greater-uneven | reproduced | alpha and beta both larger |
| terrain-cluster-topography | not reproduced | largest at I1, Cz second |
| terrain-cluster-sources | partial, assumed | lingual gyrus yes, sensorimotor no |
| footprint-features-decrease | reproduced | all five fall |
| footprint-distance | partial | 2.11 (2.94) |
| ersp-cz-power-decreases | not reproduced | 2 of 6 values below 0 dB |
| ersp-double-support-broadband-reduced | reproduced | 2.02 to 0.43 dB |
| ersp-beta-topography | partial | 3 of 4 parts; lowest at Cz, not parietal |
| ersp-beta-sources | partial, assumed | temporal and occipital fall; parietal not highest |
| gpm-cz-artifact-attenuation-pattern | reproduced | beta reverses |
| gpm-cz-spectra-high-frequency-reduction | partial, assumed | low-band reduction is 16% of the high-band one (limit 10%) |
| gpm-beta-topography | partial, assumed | largest at Oz outside the neck |
| gpm-beta-sources | reproduced | occipital 82 to 19 |
| supp-pipeline-comparison | partial, seed-sensitive | order holds, 4 of 10 values fit |
| supp-dipolar-clustering-similar | reproduced, seed-sensitive | +0.071 and +0.006 dB |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Repeated recordings (critical):** in 1.0.2, sub-005 = sub-007, sub-006 = sub-008 and sub-009 = sub-013, so it holds 16 people, not 19. The authors' own stride-time file has the same repeats.
- **Wrong gait clock (critical):** gait events are 0.6 to 0.9 s late in sub-011, and drift from 4.7 to 1.1 s late in sub-017.
- **Major:**
  - The EEG file of sub-019 stops at 810 of 3555 s.
  - sub-018 has 73 channels where 67 are described, and its gait event names are undocumented.
  - Many strides in sub-006 and sub-008 have missing or misordered events.
- **Minor:** the ratings and shoe-sensor signals are not in the dataset, and the `trial_type` column is empty.

**Paper and code findings**
- **Task effect:** with the released code's settings, the task effect the paper reports as absent is significant (p = 0.02 on the main sample, 0.017 on the paper's 19 folders).
- **Averaging:** the code averages rejected strides as zeros, which lowers the power values.

**Assumptions**
- **Sample:** main results use distinct recordings only, 16 for behaviour and 15 for EEG. Variants use 19 different people (four recordings from snapshot 1.0.0) and the paper's 19 folders.
- **Undefined terms:** four outcomes rest on the claims file's own rules for terms the paper leaves undefined, and are marked `assumed`.
- **Software:** Python substitutes replace the MATLAB tools, for example Picard for AMICA.

**Questions for the paper's authors** (in the record)
- Which gait clocks were used for sub-011 and sub-017?
- Did the printed cluster come from 19 means or 38 pairs?
- Do the published spectra include the zero rows?
- Did the released code find the task cluster on the published snapshot?
- What measures lie behind "negligible", sensorimotor activity, persisting parietal activity and "not fully diminished"?
- How do the footprint features combine, and what were the clustering settings?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Duplicates the paper itself counted.** It doesn't say which sample is the main one. I used distinct recordings and showed the paper's 19 folders as a variant.
2. **Restoring recordings from an earlier snapshot.** Not covered. I used 1.0.0 for variants only and listed it under `inputs`.
3. **Two versions in `entry.yaml`.** The check fails if `related` also lists 1.0.0, so I left it out.
4. **Who sets a claim's `data` field.** I set four: `elsewhere` for the ratings, `with_inputs` for the three source claims. Nothing else in the claims file changed.
5. **GitHub as "another public archive".** Not stated. I treated the tagged repository as one.
6. **A criterion tied to stored events that are on the wrong clock.** I kept the stored events as the main result and showed the correction as a variant.
7. **Seeds for a step many claims share.** Channel rejection uses the seed of `gpm-cz-pattern-all-conditions` for all EEG claims. For the two pipeline claims, only the clustering was repeated under five seeds.
8. **Header table and blind verification.** The handover strips conclusions but not the header. My first header listed outcomes, so I changed it to tested or blocked and ran again.

## 4. Runtime and failures

- The final run took 52 minutes (the limit is 60), and the first took 53. Their results were identical. A slower machine could come close to the limit.
- No claim was blocked for time, and no run failed. The attempt record failed the check twice while I was writing it (invalid YAML, then the version mismatch in point 3); both are fixed.
- `git status` also lists empty placeholders such as `.bashrc`, `.mcp.json` and `scripts`. The sandbox creates these, so the workflow should not commit them.

## End of run

91 turns, 232 minutes, $9.61 at API prices, result: success.
