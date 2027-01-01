# mazor-2020 · author · run 52965944700

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls * | head -80; cat docs/protocol.md
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/bssyvmlf7.txt

Preview (first 2KB):
Thu Dec 31 12:56:25 UTC 2026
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
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mazor-2020.yaml; cat README.md; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (77.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/bs0suooa1.txt

Preview (first 2KB):
# Claims for the paper doi:10.7554/elife.53900, "Distinct neural contributions to metacognition
# for detecting, but not discriminating visual stimuli" (Mazor, Friston and Fleming, eLife 2020),
# on OpenNeuro ds003669.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC7170652, JATS), in
# paper/10.7554-elife.53900.txt, with the Methods, all legends and Appendices 1 to 11. No PDF was
# supplied and no figure was seen. Numbers shown only in a figure (the mean AUROC2 values of
# Figure 2, the zROC slopes, the marks of significance in Figures 3 to 5) are not given here.
#
# Code read.
# - github.com/matanmazor/detectionVsDiscrimination_fMRI at 300b454 ("the code"). It holds the
#   behavioural analysis (analysis/BehaviourElaborated.mlx, makeFig2.mlx), the extraction of
#   confidence curves from fitted models (extractROIRespByConf2DMs.m), the polynomial fit
#   (printConfByResp.m), its tests (compareCoefs.m), the decoding scripts, the experiment and the
[... 13 more lines not kept]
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
 "file_path": "claims/mazor-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for the paper doi:10.7554/elife.53900, "Distinct neural contributions to metacognition
2	# for detecting, but not discriminating visual stimuli" (Mazor, Friston and Fleming, eLife 2020),
3	# on OpenNeuro ds003669.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The published article as served by PubMed Central (PMC7170652, JATS), in
8	# paper/10.7554-elife.53900.txt, with the Methods, all legends and Appendices 1 to 11. No PDF was
9	# supplied and no figure was seen. Numbers shown only in a figure (the mean AUROC2 values of
10	# Figure 2, the zROC slopes, the marks of significance in Figures 3 to 5) are not given here.
11	#
12	# Code read.
13	# - github.com/matanmazor/detectionVsDiscrimination_fMRI at 300b454 ("the code"). It holds the
14	#   behavioural analysis (analysis/BehaviourElaborated.mlx, makeFig2.mlx), the extraction of
15	#   confidence curves from fitted models (extractROIRespByConf2DMs.m), the polynomial fit
16	#   (printConfByResp.m), its tests (compareCoefs.m), the decoding scripts, the experiment and the
17	#   model simulations (simulation/simulations.mlx). It holds no preprocessing script, no script
18	#   that builds or fits a design matrix (makeManyDMs.m calls tsv2DM functions that are absent),
19	#   no ROI mask, no zROC fit and no repeat/switch analysis.
20	# - The time-locked protocol in the same repository ("protocol folder/docs", "the
[... 1043 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls entries/fouke-2025 paper paper/*; nproc; free -g; df -h .; wc -c README.md docs/design.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md | cut -c1-900 | head -330; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat papers/datasets/mazor-2020.yaml; ls papers/author-notes questions | grep -i mazor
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
mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; cat > ls.py <<'E'
import json,urllib.request,collections,re
q='{ snapshot(datasetId: "ds003669", tag: "1.0.0") { created description { Name BIDSVersion ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"python"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
json.dump(d,open("files.json","w"))
print(d["created"],d["description"])
F=[f for f in d["files"] if not f["directory"]]
print(len(F),sum(f["size"] for f in F)/1e9)
c=collections.defaultdict(list)
for f in F: c[re.sub(r"sub-\d+","sub-X",f["filename"])].append(f["size"])
for k,v in sorted(c.items()): print(k,len(v),min(v),max(v))
E
python3 ls.py
python3 -c "
import json,urllib.request
q='{ dataset(id: \"ds003669\") { snapshots { tag created } } }'
r=urllib.request.Request('https://openneuro.org/crn/graphql',data=json.dumps({'query':q}).encode(),headers={'Content-Type':'application/json','User-Agent':'python'})
print(urllib.request.urlopen(r).read())"
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat attempts/fouke-2025-01.yaml | cut -c1-500 | head -230; cat entries/fouke-2025/README.md | head -60
```

```
<persisted-output>
Output too large (77KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/bxq0kqmq8.txt

Preview (first 2KB):
/tmp/claude-1001
2021-05-29T21:50:50.000Z {'Name': 'Confidence in Detection and Discrimination', 'BIDSVersion': '1.1.0', 'ReferencesAndLinks': ['https://elifesciences.org/articles/53900', 'Mazor, M., Friston, K. J., & Fleming, S. M. (2020). Distinct neural contributions to metacognition for detecting, but not discriminating visual stimuli. ELife, 9, e53900.'], 'HowToAcknowledge': 'Please cite this paper: https://elifesciences.org/articles/53900'}
1095 17.784945293
.bidsignore 1 23 23
.datalad/.gitattributes 1 125 125
.datalad/config 1 63 63
.gitattributes 1 284 284
CHANGES 1 36 36
dataset_description.json 1 1512 1512
sub-MP02312/anat/sub-MP02312_T1w.json 1 768 768
sub-MP02312/anat/sub-MP02312_T1w.nii 1 23069760 23069760
sub-MP02312/fmap/sub-MP02312_magnitude1.json 1 858 858
sub-MP02312/fmap/sub-MP02312_magnitude1.nii 1 524640 524640
sub-MP02312/fmap/sub-MP02312_magnitude2.json 1 858 858
sub-MP02312/fmap/sub-MP02312_magnitude2.nii 1 524640 524640
sub-MP02312/fmap/sub-MP02312_phasediff.json 1 821 821
[... 15 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
import json,collections,re
d=json.load(open("files.json"));F=[f for f in d["files"] if not f["directory"]]
c=collections.defaultdict(list)
for f in F: c[re.sub(r"sub-[A-Za-z0-9]+","sub-X",f["filename"])].append(f["size"])
for k,v in sorted(c.items()): print(k,len(v),min(v),max(v),len(set(v)))
subs=sorted({f["filename"].split("/")[0] for f in F if f["filename"].startswith("sub-")});print(len(subs),subs)
for s in subs: 
  n=[f["filename"] for f in F if f["filename"].startswith(s)]
  if len(n)!=23: print(s,len(n))
import urllib.request
U={f["filename"]:f["urls"][0] for f in F}
s=subs[0]
for k in U:
  if not k.startswith("sub-") or (k.startswith(s) and (k.endswith("json"))) and not "run-02" in k and not "run-03" in k and not "run-04" in k: print("==",k,U[k]); print(urllib.request.urlopen(U[k]).read().decode()[:3500])
k=[k for k in U if k.startswith(s) and k.endswith("run-01_events.tsv")][0]
t=urllib.request.urlopen(U[k]).read().decode();print(U[k]);print(t[:3000]);print(t[-600:])
E
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/10.7554-elife.53900.txt | cut -c1-3000
```

```
Thu Dec 31 12:57:11 UTC 2026
.bidsignore 1 23 23 1
.datalad/.gitattributes 1 125 125 1
.datalad/config 1 63 63 1
.gitattributes 1 284 284 1
CHANGES 1 36 36 1
dataset_description.json 1 1512 1512 1
sub-X/anat/sub-X_T1w.json 46 768 795 3
sub-X/anat/sub-X_T1w.nii 46 23069760 23069792 3
sub-X/fmap/sub-X_magnitude1.json 42 775 885 5
sub-X/fmap/sub-X_magnitude1.nii 42 524640 524640 1
sub-X/fmap/sub-X_magnitude2.json 42 775 885 5
sub-X/fmap/sub-X_magnitude2.nii 42 524640 524640 1
sub-X/fmap/sub-X_phasediff.json 42 802 848 5
sub-X/fmap/sub-X_phasediff.nii 42 525344 525456 3
sub-X/fmap/sub-X_run-01_magnitude1.json 4 858 884 2
sub-X/fmap/sub-X_run-01_magnitude1.nii 4 524640 524640 1
sub-X/fmap/sub-X_run-01_magnitude2.json 4 858 884 2
sub-X/fmap/sub-X_run-01_magnitude2.nii 4 524640 524640 1
sub-X/fmap/sub-X_run-01_phasediff.json 4 821 847 2
[... 309 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" paper/10.7554-elife.53900.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; git clone -q https://github.com/matanmazor/detectionVsDiscrimination_fMRI code 2>&1 | tail -2; cd code && git checkout -q 300b454 && git ls-files | head -150; git ls-files | wc -l
```

```
.gitignore
LICENSE
README.md
analysis/BehaviourElaborated.mlx
analysis/CCW_pattern.mat
analysis/CW_pattern.mat
analysis/M_ratio.mat
analysis/Maniscalo2011/SDT_MLE_fit.m
analysis/Maniscalo2011/fit_rs_meta_d_MLE.m
analysis/RT.mlx
analysis/cb.mat
analysis/checkConfidenceMapping.m
analysis/checkT.m
analysis/compareCoefs.m
analysis/confButtonCorrelation.mlx
analysis/confcb.mat
analysis/decodeConfidence.m
analysis/decodeConfidenceCross.m
analysis/decodeConfidencePerResponse.m
analysis/decodeConfidenceSearchlight.m
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; git ls-files | grep -v DM200 | sed -n 45,400p | awk -F/ '{print $1"/"$2"/"(NF>3?"*/"$NF:$NF)}' | sort | uniq -c | head -90; git ls-files | grep DM200 | awk -F/ '{print $NF}' | sort | uniq -c; cat README.md .gitignore; python3 -c "import scipy,numpy,nibabel" ; python3 -V; which uv; git ls-files | grep -i -E "nii|slice|mask|physio"|head
```

```
1 analysis/project_params.mat/project_params.mat
      1 analysis/regression.mlx/regression.mlx
      1 analysis/regression.pdf/regression.pdf
      1 analyzed/DM101_unsmoothed/group_accuracy.mat
      1 analyzed/DM102_unsmoothed/group_accuracy_cross1.mat
      1 analyzed/DM102_unsmoothed/group_accuracy_cross2.mat
      1 analyzed/DM102_unsmoothed/group_accuracy_detection.mat
      1 analyzed/DM102_unsmoothed/group_accuracy_discrimination.mat
      1 analyzed/DM103_unsmoothed/group_accuracy_YN.mat
      1 analyzed/DM103_unsmoothed/group_accuracy_cross1.mat
      1 analyzed/DM103_unsmoothed/group_accuracy_cross2.mat
      1 analyzed/DM431555/*/BA46.mat
      1 analyzed/DM431555/*/BoormanlFPC.mat
      1 analyzed/DM431555/*/BoormanrFPC.mat
      1 analyzed/DM431555/*/FPL_l.mat
      1 analyzed/DM431555/*/FPL_r.mat
      1 analyzed/DM431555/*/FPl.mat
      1 analyzed/DM431555/*/FPm.mat
      1 analyzed/DM431555/*/FPm_l.mat
      1 analyzed/DM431555/*/FPm_r.mat
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 129,360p paper/10.7554-elife.53900.txt | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/../attempts/fouke-2025-01.yaml | sed -n '/^findings/,$p' | cut -c1-300 | head -90; python tools/entry.py --help | head -30; ls tools; python -c "
import nbformat;nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:7]: print('-----',c.cell_type,c.metadata,c.source[:1800])"
```

```
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
    only if the fish turn with lateral motion.
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q --python 3.13 v 2>&1|tail -1; time uv pip install -q --python v/bin/python numpy scipy pandas nibabel antspyx scikit-learn scikit-image h5py matplotlib nilearn threadpoolctl requests fsspec aiohttp statsmodels numba 2>&1 | tail -3
cat > mat.py <<'E'
import scipy.io as sio,sys,glob,numpy as np
for f in ["code/analyzed/DM431555/sub-MP02312/SPM.mat","code/analyzed/DM200/sub-MP02312/SPM.mat"]:
    try:
        m=sio.loadmat(f,struct_as_record=False,squeeze_me=True)
    except Exception as e: print(f,"ERR",e); continue
    S=m["SPM"]; print("=====",f,S._fieldnames)
    for k in ["nscan","xGX","xVi","SPMid"]:
        o=getattr(S,k,None)
        if hasattr(o,"_fieldnames"): print(k,{n:(getattr(o,n) if np.size(getattr(o,n))<8 and not hasattr(getattr(o,n),'_fieldnames') else "...") for n in o._fieldnames})
        else: print(k,o)
    b=S.xBF; print("xBF",{n:(getattr(b,n) if np.size(getattr(b,n))<8 else np.shape(getattr(b,n))) for n in b._fieldnames})
    X=S.xX; print("xX",X._fieldnames, np.shape(X.X))
    names=list(np.atleast_1d(X.name)); print(len(names),names[:60],names[-14:])
    K=np.atleast_1d(X.K); print([(k.HParam,k.RT,np.size(k.row),np.shape(k.X0)) for k in K])
    s=np.atleast_1d(S.Sess)[0]; print(s._fieldnames, [ (u.name if np.ndim(u.name)==0 else list(u.name)[:3], getattr(u,'orth',None)) for u in np.atleast_1d(s.U)][:20], getattr(s.C,'name',None) if hasattr(s.C,'name') else None)
    print(str(np.atleast_1d(S.xY.P)[0]))
E
v/bin/python mat.py 2>&1 | cut -c1-3000
v/bin/python - <<'E'
import scipy.io as sio
m=sio.loadmat("code/analysis/project_params.mat",struct_as_record=False,squeeze_me=True)
def show(o,p,d=0):
    if hasattr(o,"_fieldnames"):
        for n in o._fieldnames: show(getattr(o,n),p+"."+n,d+1)
    else: print(p,str(o)[:200])
for k,v in m.items():
    if k[0]!="_": show(v,k)
E
```

```
Exit code 1

hint: `llvmlite` (v0.36.0) was included because `numba` (v0.53.1) depends on `llvmlite`
hint: Build failures usually indicate a problem with the package or the build environment

real	0m1.431s
user	0m2.259s
sys	0m0.923s
Traceback (most recent call last):
  File "/tmp/claude-1001/w/mat.py", line 1, in <module>
    import scipy.io as sio,sys,glob,numpy as np
ModuleNotFoundError: No module named 'scipy'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat > ../mlx.py <<'E'
import zipfile,re,sys,html
for f in sys.argv[1:]:
    x=zipfile.ZipFile(f).read("matlab/document.xml").decode()
    out=[]
    for p in re.findall(r"<w:p>.*?</w:p>|<w:p .*?</w:p>",x,re.S):
        c=re.findall(r"<!\[CDATA\[(.*?)\]\]>",p,re.S)
        t=re.findall(r"<w:t[^>]*>(?!<!\[CDATA)(.*?)</w:t>",p,re.S)
        out.append("".join(c) if c else "%% "+html.unescape("".join(t)))
    print("#####",f);print("\n".join(out))
E
python3 ../mlx.py analysis/BehaviourElaborated.mlx | head -420; cat analysis/excludeSubjects.m analysis/extractAUROC.m
```

```
##### analysis/BehaviourElaborated.mlx
%% Behaviour: Elaborated analysis
%% 0. Load data
%% 
%load Data and exclusion files
load(fullfile('..','data','data_struct.mat'));
subjects = subjects(relevant_ss);
%the excludeSubjects scrips works block-wise. To convert to a trial-wise inclusion list, 
%replicate each entry 40 times. 
included_trials = rectpulse((toExclude'==0&toExcludeFromConfAnalyses'==0)+0,40)';

%add nice things to path
load('cb.mat')
%% 
%% 
% addpath('D:\Documents\software\raincloud_plots') %for rainclouds
% addpath('D:\Documents\software\mseb'); %for nice shaded errors
lineProps.width=1; lineProps.col = {cb(1,:), cb(4,:)};
linePropsDiff.width=1; linePropsDiff.col = {'k'}; linePropsDiff.style = '-';

[... 587 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat analysis/printConfByResp.m analysis/compareCoefs.m analysis/extractROIRespByConf2DMs.m analysis/decodeYNcross.m analysis/makeEventsTSV.m analysis/checkConfidenceMapping.m
```

```
function [ax1,ax2, coefs] = printConfByResp(project_params, subjects, ROI_label, ROI_name)

p=project_params;
load(fullfile(p.raw_dir,'subject_details.mat'));

%this is from colorbrewer: http://colorbrewer2.org/#type=sequential&scheme=BuGn&n=3
load('cb.mat');


A_num_trials = nan(35,6);
C_num_trials = nan(35,6);
Y_num_trials = nan(35,6);
N_num_trials = nan(35,6);

i=1;
%% get trial count
for i_s = subjects
    
    rTPJ = load(fullfile(p.stats_dir,...
        'DM200',['sub-',subj{i_s}.scanid],'rTPJ.mat'));
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; git ls-files | grep -i simul; python3 ../mlx.py simulation/simulations.mlx; sed -n 640,734p ../../../..paper/10.7554-elife.53900.txt 2>/dev/null || sed -n 640,734p paper/10.7554-elife.53900.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; grep -n -i "python" $OLDPWD/tools/entry.py | head -30; time uv pip install -q --python v/bin/python numpy scipy pandas nibabel antspyx scikit-learn scikit-image matplotlib threadpoolctl requests fsspec aiohttp statsmodels 2>&1 | tail -3
v/bin/python mat.py 2>&1 | cut -c1-3500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s -o /dev/null -w "%{http_code} %{speed_download}\n" -r 0-72353119 "$(python3 -c "
import json;d=json.load(open('files.json'))
print([f['urls'][0] for f in d['files'] if f['filename'].endswith('run-01_bold.nii')][0])")"
for u in https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/repodata.json https://neurovault.org/api/collections/6065/images/ https://git.fmrib.ox.ac.uk/fsl https://raw.githubusercontent.com/spm/spm12/main/spm_P_RF.m https://api.github.com/repos/spm/spm12/contents/tpm https://templateflow.s3.amazonaws.com/ ; do curl -s -m 60 -o x.tmp -w "%{http_code} %{size_download} $u\n" $u; done
curl -s https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/repodata.json | python3 -c "
import json,sys
d=json.load(sys.stdin)
for s in ('packages','packages.conda'):
  for k,v in d.get(s,{}).items():
    if 'atlas' in k or 'standard' in k: print(k,v['size'],v.get('sha256'))"
curl -s https://api.github.com/repos/spm/spm12/contents/tpm | python3 -c "import json,sys;[print(f['name'],f['size']) for f in json.load(sys.stdin)]"
curl -s "https://neurovault.org/api/collections/6065/images/" | python3 -c "import json,sys;[print(f['id'],f['name'],f['file'],f.get('thresholded'),f.get('modify_date')) for f in json.load(sys.stdin)['results']]"
```

```
Thu Dec 31 12:58:20 UTC 2026
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
66:PYTHON_VERSION = "3.13"
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
210:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
507:def python_of(entry_dir: Path) -> str:
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
509:    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
511:    if entry.get("python"):
512:        return str(entry["python"])
518:    return PYTHON_VERSION
521:def set_python(entry_dir: Path, version: str) -> None:
[... 23 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P="numpy scipy pandas nibabel scikit-learn scikit-image matplotlib threadpoolctl requests statsmodels"
timeout 100 uv pip install -q --only-binary :all: --python v/bin/python $P 2>&1 | tail -3; v/bin/python -c "import scipy,skimage,nibabel,sklearn;print(scipy.__version__)"
for py in 3.13 3.12 3.11; do echo "== $py"; for q in antspyx dipy numba SimpleITK; do echo "$q" | timeout 60 uv pip compile -q --only-binary :all: --python-version $py - 2>&1 | grep -i -E "^$q|No solution|no wheels|hint" | head -2; done; done
v/bin/python mat.py 2>&1 | cut -c1-3500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p spm atl; for f in spm_P_RF spm_uc_RF spm_P_clusterFDR spm_ECdensity spm_est_smoothness spm_resels_vol spm_realign spm_uw_estimate spm_slice_timing spm_hrf spm_get_bf spm_get_ons spm_orth spm_filter spm_fmri_concatenate spm_dctmtx spm_P spm_non_sphericity spm_est_non_sphericity spm_Ce spm_ce; do curl -s -f -o spm/$f.m https://raw.githubusercontent.com/spm/spm12/main/$f.m || echo miss $f; done
curl -s "https://api.github.com/repos/spm/spm12/commits?per_page=1" | grep -m1 sha
curl -s "https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2" | python3 -c "
import sys,tarfile
t=tarfile.open(fileobj=sys.stdin.buffer,mode='r|bz2')
for m in t:
    if any(k in m.name.lower() for k in ('striat','neubert','sallet')):
        print(m.name,m.size)
        if m.name.endswith('xml'): print(t.extractfile(m).read().decode()[:3000])
"
```

```
1.18.1
== 3.13
antspyx==0.6.3
dipy==1.12.1
numba==0.68.1
simpleitk==2.6.0
== 3.12
antspyx==0.6.3
dipy==1.12.1
numba==0.68.1
simpleitk==2.6.0
== 3.11
antspyx==0.6.3
dipy==1.12.1
numba==0.68.1
simpleitk==2.6.0
===== code/analyzed/DM431555/sub-MP02312/SPM.mat ['xY', 'xBF', 'nscan', 'Sess', 'factor', 'xGX', 'xM', 'xX', 'xVi', 'SPMid', 'xsDes', 'swd', 'xVol', 'Vbeta', 'VResMS', 'VM', 'xCon']
nscan [179 179 179 179 179]
xGX {'iGXcalc': 'None', 'sGXcalc': 'mean voxel value', 'sGMsca': 'session specific', 'rg': '...', 'GM': 100, 'gSF': '...'}
xVi {'form': 'AR(0.2)', 'Vi': '...', 'UFp': 0.001, 'h': '...', 'V': '...', 'Cy': '...'}
[... 26 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; git clone -q https://github.com/metacoglab/MetaLabCore mlc; cd mlc; git log -1 --format=%H; git checkout -q 5b540b3; git ls-files | head -60; grep -rn -i -E "slice|nslices|sliceorder|ta =|refslice|mthresh|hpf|fwhm|voxel|bb |mask|resolEPI|blip|tert|\.et|ajm|epifm" --include=*.m . | cut -c1-200 | head -110
```

```
5b540b3640fb0a00957ee74621ceecdae908bbd1
.DS_Store
FIL/fil_mri_organise.m
FIL/fil_mri_unzip.m
FIL/fil_subject_details.m
FIL/getDropbox.m
MEGPreprocessing/AlignPDiode.m
MEGPreprocessing/PreprocessingICA.m
MEGPreprocessing/PreprocessingTrialsPD.m
MEGPreprocessing/PreprocessingVAR.m
MEGPreprocessing/Utilities/.DS_Store
MEGPreprocessing/Utilities/fixsampleinfo.m
MEGPreprocessing/Utilities/get_dataset_info.m
MEGPreprocessing/Utilities/get_dir_info.m
MEGPreprocessing/Utilities/get_vars_from_struct.m
MEGPreprocessing/Utilities/getdimord.m
MEGPreprocessing/Utilities/getdimsiz.m
MEGPreprocessing/Utilities/str2fullfile.m
MEGPreprocessing/example_main.m
Preprocessing/check_mask.m
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > m2.py <<'E'
import scipy.io as sio,glob,numpy as np
m=sio.loadmat("code/analyzed/DM431555/sub-MP02312/SPM.mat",struct_as_record=False,squeeze_me=True)["SPM"]
xM=m.xM; print("xM",xM._fieldnames, np.unique(np.round(xM.TH,3))[:4] , xM.T if np.size(xM.T)<5 else (np.shape(xM.T),xM.T[:3]), xM.I, getattr(xM,'xs',None) and {n:getattr(xM.xs,n) for n in xM.xs._fieldnames})
print("xVol",m.xVol._fieldnames, m.xVol.M, m.xVol.DIM, m.xVol.S, m.xVol.FWHM)
U=np.atleast_1d(m.Sess)[()] if not hasattr(m.Sess,'U') else m.Sess
U=(np.atleast_1d(m.Sess)[0]).U
for u in U: print(u.name if np.ndim(u.name)==0 else u.name[0], np.ravel(u.ons)[:4], np.ravel(u.dur)[:4], np.size(u.ons), [ (p.name,np.shape(p.P)) for p in np.atleast_1d(u.P)][:2])
gs=sorted(glob.glob("code/analyzed/DM431555/sub-*/SPM.mat"))
print(len(gs),[ (g.split('/')[3][6:],np.atleast_1d(sio.loadmat(g,struct_as_record=False,squeeze_me=True)["SPM"].nscan).tolist().__len__()) for g in gs])
for f in glob.glob("code/data/BIDSdata/**/dcmHeaders.mat",recursive=True)[:1]:
    h=sio.loadmat(f,struct_as_record=False,squeeze_me=True)["h"]
    print(f,h._fieldnames)
    for n in h._fieldnames:
        s=getattr(h,n)
        if 'bold' in n: print(n,s._fieldnames); break
E
v/bin/python m2.py 2>&1 | cut -c1-2500; grep -rn -i "slice" code/analysis/*.m | head; ls code/"protocol folder"/ -R | head -40; git -C code ls-files | grep -v -E "analyzed|BIDSdata|data/data/sub" | sed -n 35,120p
```

```
xM ['T', 'TH', 'gMT', 'I', 'VM', 'xs'] [-inf] ((895,), array([1, 1, 1], dtype=uint8)) 0 {'Masking': 'analysis threshold+explicit mask'}
xVol ['XYZ', 'M', 'iM', 'DIM', 'FWHM', 'R', 'S', 'VRpv'] [[  -3    0    0   81]
 [   0    3    0 -115]
 [   0    0    3  -73]
 [   0    0    0    1]] [53 63 52] 69879 [3.47224271 3.45665442 3.33708923]
trial [10.093 17.363 23.843 32.183] [4.3 4.3 4.3 4.3] 390 [('Y1', (390,)), ('Y2', (390,))]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/m2.py", line 7, in <module>
    for u in U: print(u.name if np.ndim(u.name)==0 else u.name[0], np.ravel(u.ons)[:4], np.ravel(u.dur)[:4], np.size(u.ons), [ (p.name,np.shape(p.P)) for p in np.atleast_1d(u.P)][:2])
                                                                                                                                                ^^^
AttributeError: 'mat_struct' object has no attribute 'P'
code/analysis/decodeConfidence.m:38:        % reslice masks
code/analysis/decodeConfidencePerResponse.m:37:        % reslice masks
code/analysis/decodeConfidenceSeparately.m:45:        % reslice masks
code/analysis/decodeYN.m:45:        % reslice masks
code/protocol folder/:
docs
experiment
instructions

[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > m3.py <<'E'
import scipy.io as sio,glob,numpy as np
m=sio.loadmat("code/analyzed/DM431555/sub-MP02312/SPM.mat",struct_as_record=False,squeeze_me=True)["SPM"]
U=(np.atleast_1d(m.Sess)[0]).U
for u in U: print(u.name if np.ndim(u.name)==0 else u.name[0], np.ravel(u.ons)[:4], np.ravel(u.dur)[:4], np.size(u.ons))
print(m.xM.VM if not hasattr(m.xM.VM,'fname') else m.xM.VM.fname)
gs=sorted(glob.glob("code/analyzed/DM431555/sub-*/SPM.mat"))
print(len(gs),{g.split('/')[3][6:]:int(np.size(sio.loadmat(g,struct_as_record=False,squeeze_me=True)["SPM"].nscan)) for g in gs})
def show(o,p,d=0):
    if hasattr(o,"_fieldnames"):
        for n in o._fieldnames: show(getattr(o,n),p+"."+n,d+1)
    else: print(p,str(o)[:150])
show(sio.loadmat("code/analysis/project_params.mat",struct_as_record=False,squeeze_me=True)["project_params"],"pp") if "project_params" in sio.loadmat("code/analysis/project_params.mat") else print(sio.loadmat("code/analysis/project_params.mat").keys())
s=sio.loadmat("code/analyzed/DM431555/sub-MP02312/specify.mat",struct_as_record=False,squeeze_me=True)
b=s["matlabbatch"]
def w(o,p):
    if isinstance(o,np.ndarray) and o.dtype==object and o.size<4:
        for i,x in enumerate(o.ravel()): w(x,p+f"[{i}]")
    elif hasattr(o,"_fieldnames"):
        for n in o._fieldnames: w(getattr(o,n),p+"."+n)
    else: print(p,str(o)[:160].replace("\n"," "))
w(b,"b")
for f in glob.glob("code/data/BIDSdata/**/dcmHeaders.mat",recursive=True)[:1]:
    h=sio.loadmat(f,struct_as_record=False,squeeze_me=True)["h"]
    for n in h._fieldnames:
        s=getattr(h,n)
        if 'bold' in n:
            for k in s._fieldnames:
                if any(q in k.lower() for q in ("slice","mosaic","phase","acquisitionmatrix","rows","accel","csa")): print(n,k,str(getattr(s,k))[:300])
            break
E
v/bin/python m3.py 2>&1 | cut -c1-1500 | head -120; cat code/data/pp_data/*/note.txt | head; for f in code/data/pp_data/*/func/exclusion.txt; do echo $f; cat $f; done | head; grep -n -i "slice\|sliceorder" -r code/analysis/*.m | head -3
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hdr.py <<'E'
import json,io,requests,nibabel as nib,numpy as np
d=json.load(open("files.json"));U={f["filename"]:(f["urls"][0],f["size"]) for f in d["files"] if not f["directory"]}
S=requests.Session()
def head(k,n=2000):
    u,_=U[k]; b=S.get(u,headers={"Range":f"bytes=0-{n-1}"}).content
    return nib.Nifti1Header.from_fileobj(io.BytesIO(b[:348]),check=False)
import collections
C=collections.Counter()
for k in U:
    if k.endswith(".nii") and ("run-01_bold" in k or "run-05_bold" in k or "phasediff" in k or "T1w" in k):
        h=head(k); C[(k.split("_")[-1],h.get_data_shape(),tuple(np.round(h.get_zooms(),3)),int(h["slice_code"]),float(h["slice_duration"]),int(h["dim_info"]),h.get_data_dtype().str,float(h["scl_slope"]),float(h["scl_inter"]))]+=1
        if "MP02312" in k: print(k,h.get_best_affine(),h["descrip"],h["vox_offset"])
for k,v in C.items(): print(k,v)
E
v/bin/python hdr.py
curl -s -r 0-1400 "$(python3 -c "
import json;d=json.load(open('files.json'))
print([f['urls'][0] for f in d['files'] if f['filename'].endswith('MP02312_task-detectdiscrim_run-01_bold.nii')][0])")" | strings | head -40
```

```
trial [10.093 17.363 23.843 32.183] [4.3 4.3 4.3 4.3] 390
index_finger_press [24.633 33.123 41.353 62.013] [0 0 0 0] 231
middle_finger_press [11.103 18.143 47.323 53.303] [0 0 0 0] 172
thumb_press [12.223 12.753 13.033 13.283] [0 0 0 0] 861
missed_trials [163.873 263.243 463.523 507.643] [4.3 4.3 4.3 4.3] 10
instructions [  0.    300.223 601.44  895.753] [5 5 5 5] 10
D:\Documents\software\spm12\tpm\mask_ICV.nii
35 {'02312': 5, '02319': 4, '02320': 4, '02324': 5, '02325': 5, '02327': 5, '02328': 4, '02332': 3, '02333': 5, '02336': 4, '02337': 3, '02338': 5, '02339': 4, '02341': 4, '02348': 5, '02350': 5, '02351': 3, '02353': 5, '02360': 3, '02361': 5, '02363': 4, '02364': 2, '02376': 4, '02377': 4, '02378': 3, '02399': 5, '02407': 5, '02417': 4, '02425': 4, '02440': 5, '02500': 4, '02504': 5, '02522': 4, '02546': 5, '02552': 4}
pp.spm_dir D:\Documents\software\spm12
pp.raw_dir ..\data\data
pp.data_dir ..\data\pp_data
pp.hostname palladium
pp.n_dum 5
pp.dir_epi func
pp.dir_struct anat
pp.dir_fm fmap
pp.TR 3.36
pp.nslices 48
pp.hpcutoff 128
pp.timeNorm 1000
[... 26 more lines not kept]
```

```
sub-MP02312/func/sub-MP02312_task-detectdiscrim_run-01_bold.nii [[  -3.           -0.            0.           96.        ]
 [  -0.            2.59807611   -1.5         -52.01349258]
 [   0.            1.5           2.59807611 -103.56079102]
 [   0.            0.            0.            1.        ]] np.bytes_(b'phase=-y;readout=0.0306;dwell=0.486;TE=30;dTE=0;time=20180814155811.340;') 1376.0
sub-MP02312/func/sub-MP02312_task-detectdiscrim_run-05_bold.nii [[  -3.           -0.            0.           96.        ]
 [  -0.            2.59807611   -1.5         -52.01349258]
 [   0.            1.5           2.59807611 -103.56079102]
 [   0.            0.            0.            1.        ]] np.bytes_(b'phase=-y;readout=0.0306;dwell=0.486;TE=30;dTE=0;time=20180814164637.837;') 1392.0
sub-MP02312/fmap/sub-MP02312_phasediff.nii [[-3.00000000e+00 -1.46910002e-11  0.00000000e+00  9.60000000e+01]
 [-1.46910002e-11  3.00000000e+00  0.00000000e+00 -8.86819305e+01]
 [ 0.00000000e+00 -0.00000000e+00  3.00000000e+00 -9.88180695e+01]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]] np.bytes_(b'phase=x;readout=127;dwell=2.01e+03;TE=10;dTE=2.46;time=20180814155459.462;') 1136.0
sub-MP02312/anat/sub-MP02312_T1w.nii [[  -1.           -0.           -0.           87.5       ]
 [  -0.            1.           -0.         -110.9774704 ]
 [   0.           -0.            1.         -162.80867004]
 [   0.            0.            0.            1.        ]] np.bytes_(b'phase=-y;TE=3.34;time=20180814154555.952;') 1088.0
('bold.nii', (64, 64, 48, 184), (np.float32(3.0), np.float32(3.0), np.float32(3.0), np.float32(0.07)), 0, 0.0, 185, '<i2', 1.0, 0.0) 47
('phasediff.nii', (64, 64, 64), (np.float32(3.0), np.float32(3.0), np.float32(3.0)), 0, 0.0, 118, '<i2', 1.0, 0.0) 50
('T1w.nii', (176, 256, 256), (np.float32(1.0), np.float32(1.0), np.float32(1.0)), 0, 0.0, 155, '<i2', 1.0, 0.0) 46
('bold.nii', (64, 64, 48, 184), (np.float32(3.0), np.float32(3.0), np.float32(3.0), np.float32(0
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/mazor-2020; cat > entries/mazor-2020/detconf.py <<'E'
"""Loading and behavioural measures for OpenNeuro ds003669 (Mazor, Friston and Fleming 2020).

Every file is read from the snapshot 1.0.0 (doi:10.18112/openneuro.ds003669.v1.0.0) at the address the
archive's API gives for that snapshot, into memory. "M1", "O1" and so on are the numbered methods and open
details in the opening comment of claims/mazor-2020.yaml, which cites the paper and its code.
"""
import io
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import integrate, optimize, stats

DATASET = "ds003669"
VERSION = "1.0.0"
API = "https://openneuro.org/crn/graphql"
TR = 3.36           # s; Methods, Scanning parameters, and task-detectdiscrim_bold.json
N_DUMMY = 5         # volumes discarded; Methods, fMRI data preprocessing
RESPONSES = ["yes", "no", "clockwise", "anticlockwise"]


def get(url, tries=5):
    """Bytes at a URL, retrying on a dropped connection."""
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files():
    """The snapshot's files, by name, each with its size, id and version-pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size directory id urls } } }' % (DATASET, VERSION))
    r = requests.post(API, json={"query": query}, timeout=120)
    r.raise_for_status()
    files = r.json()["data"]["snapshot"]["files"]
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in files if not f["directory"]}


def load_events(files):
    """Every events file, as one table of rows with the subject and run."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(12) as pool:
        blobs = list(pool.map(lambda n: get(files[n]["url"]), names))
    out = []
    for n, b in zip(names, blobs):
        d = pd.read_csv(io.BytesIO(b), sep="\t", na_values=["n/a"])
        d.insert(0, "run", int(n.split("run-")[1][:2]))
        d.insert(0, "subject", n.split("/")[0][4:])
        out.append(d)
    return pd.concat(out, ignore_index=True)


def trials_of(events):
    """One row per trial, with the task, block, signal, correctness and response named."""
    t = events[events.trial_type != "button press"].copy()
    t["task"] = np.where(t.detection == 1, "detection", "discrimination")
    t["missed"] = t.trial_type == "missed_trial"
    t["trial"] = t.groupby(["subject", "run"]).cumcount()
    t["block"] = t.trial // 40
    det = t.detection == 1
    # stimulus: 0 none, 1 clockwise, 3 anticlockwise; response: 0 no and 1 yes, or 1 clockwise and 3 anticlockwise
    t["signal"] = np.where(det, t.stimulus > 0, t.stimulus == 1).astype(int)
    t["said"] = np.where(t.response.isna(), np.nan, (t.response == 1).astype(float))
    t["correct"] = np.where(t.missed, np.nan, (t.said == t.signal).astype(float))
    t["resp"] = np.select([t.missed, det & (t.response == 1), det & (t.response == 0),
                           ~det & (t.response == 1), ~det & (t.response == 3)],
                          ["missed", "yes", "no", "clockwise", "anticlockwise"], "?")
    return t.reset_index(drop=True)


def run_exclusions(t, per="task"):
    """M1 for each run, all rules but motion. `per` is reading (a) "task" or (b) "run" of O1."""
    rows = []
    for (s, r), g in t.groupby(["subject", "run"]):
        by = g.groupby("task")
        parts = by if per == "task" else [("run", g)]
        missed = max(x.missed.mean() for _, x in parts)
        acc = min(x.correct.mean() for _, x in parts)
        bias = max(max(x.said.mean(), 1 - x.said.mean()) for _, x in by)
        ok = g[~g.missed]
        share = [x.confidence.value_counts(normalize=True).max() for _, x in ok.groupby("resp")]
        share.append(ok.confidence.value_counts(normalize=True).max())
        rows.append({"subject": s, "run": r, "missed": missed, "accuracy": acc, "bias": bias,
                     "same_confidence": max(share), "x_missed": missed > .20, "x_accuracy": acc < .60,
                     "x_bias": bias > .80, "x_confidence": max(share) > .95})
    out = pd.DataFrame(rows)
    out["excluded"] = out[[c for c in out if c.startswith("x_")]].any(axis=1)
    return out


def subject_exclusions(t, per="task", last_run_only=False):
    """M1 for each participant, all rules but motion, over all of the participant's runs.

    `last_run_only` gives the variant of O1: the 80% confidence rule on the last run, as excludeSubjects.m has it.
    """
    rows = []
    for s, g in t.groupby("subject"):
        by = g.groupby("task")
        parts = by if per == "task" else [("all", g)]
        missed = max(x.missed.mean() for _, x in parts)
        # the code averages the runs' accuracies and response rates, each run counting once
        acc = min(x.groupby("run").correct.mean().mean() for _, x in parts)
        bias = max(abs(x.groupby("run").said.mean().mean() - .5) for _, x in by)
        ok = g[~g.missed]
        if last_run_only:
            ok = ok[ok.run == ok.run.max()]
        share = [x.confidence.value_counts(normalize=True).max() for _, x in ok.groupby("resp")]
        share.append(ok.confidence.value_counts(normalize=True).max())
        rows.append({"subject": s, "runs": g.run.nunique(), "missed": missed, "accuracy": acc, "bias": .5 + bias,
                     "same_confidence": max(share), "x_missed": missed > .20, "x_accuracy": acc < .60,
                     "x_bias": bias > .25, "x_confidence": max(share) > .80})
    out = pd.DataFrame(rows)
    out["excluded"] = out[[c for c in out if c.startswith("x_")]].any(axis=1)
    return out
E
cd $TMPDIR/w; cat > b1.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import detconf as dc,pandas as pd,numpy as np
pd.set_option("display.width",220,"display.max_columns",40,"display.max_rows",300)
F=dc.list_files();E=dc.load_events(F);E.to_pickle("ev.pkl");t=dc.trials_of(E);t.to_pickle("t.pkl")
print(E.dtypes);print(E.trial_type.value_counts());print(E.key_id.value_counts());print(t.resp.value_counts());print(t.duration.value_counts())
c=t.groupby(["subject","run"]).agg(n=("trial","size"),t0=("onset","min"),t1=("onset","max"),det=("detection","sum"));print(c.n.value_counts(),c.det.value_counts());print(c.describe());print(c[(c.n!=80)|(c.det!=40)])
print(t.groupby(["task","stimulus"]).size(), t.confidence.value_counts(), t.response_time.describe())
A={'02312': 5, '02319': 4, '02320': 4, '02324': 5, '02325': 5, '02327': 5, '02328': 4, '02332': 3, '02333': 5, '02336': 4, '02337': 3, '02338': 5, '02339': 4, '02341': 4, '02348': 5, '02350': 5, '02351': 3, '02353': 5, '02360': 3, '02361': 5, '02363': 4, '02364': 2, '02376': 4, '02377': 4, '02378': 3, '02399': 5, '02407': 5, '02417': 4, '02425': 4, '02440': 5, '02500': 4, '02504': 5, '02522': 4, '02546': 5, '02552': 4}
for per in ("task","run"):
  R=dc.run_exclusions(t,per)
  for lr in (False,True):
    S=dc.subject_exclusions(t,per,lr).set_index("subject")
    n=R[~R.excluded].groupby("subject").size().reindex(S.index).fillna(0).astype(int)
    kept=S.index[(~S.excluded)&(n>=2)]
    print(per,lr,len(kept),n[kept].value_counts().to_dict(),"mine not authors",[(s,n[s]) for s in kept if s[2:] not in A],"authors not mine",[a for a in A if "MP"+a not in kept])
    print("  run counts differ",{s:(n[s],A[s[2:]]) for s in kept if s[2:] in A and n[s]!=A[s[2:]]})
S["n"]=n; S["authors"]=[A.get(s[2:],0) for s in S.index]; print(S.round(3))
print(R[R.excluded].round(3))
E
v/bin/python b1.py
```

```
subject              str
run                int64
onset            float64
duration         float64
trial_type           str
response_time    float64
confidence       float64
detection        float64
stimulus         float64
response         float64
key_id           float64
dtype: object
trial_type
button press    61209
NN               3509
CC               3477
AA               3466
YY               3370
YN               1284
AC               1176
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > b2.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import pandas as pd,numpy as np,scipy.io as sio
E=pd.read_pickle("ev.pkl");t=pd.read_pickle("t.pkl")
a=t.groupby(["subject","run"]).onset.agg(["min","max"]);print(a[a["min"]<25]); print(a["min"].round(2).value_counts().to_dict())
x=E[E.subject=="MP02319"].drop(columns="subject").reset_index(drop=True);y=E[E.subject=="MP02340"].drop(columns="subject").reset_index(drop=True);print("dup",len(x),len(y),x.equals(y))
# any other duplicates run-wise
h={};
for k,g in t.groupby(["subject","run"]):
    key=tuple(g.stimulus)+tuple(g.response_time.fillna(-1)); h.setdefault(key,[]).append(k)
print([v for v in h.values() if len(v)>1])
print("runs of 2523",t[t.subject=="MP02523"].groupby("run").agg(o=("onset","min"),e=("onset","max"),acc=("correct","mean")))
# compare with the onsets in the authors' design files
for s in sorted(t.subject.unique()):
    try: S=sio.loadmat(f"code/analyzed/DM431555/sub-{s}/SPM.mat",struct_as_record=False,squeeze_me=True)["SPM"]
    except FileNotFoundError: continue
    U={str(np.ravel(u.name)[0]):u for u in np.atleast_1d(S.Sess)[0].U}
    ons=np.ravel(U["trial"].ons); n=np.size(S.nscan); L=179*3.36
    g=t[(t.subject==s)&~t.missed]
    # which run each authors' session is, and its offset
    out=[]
    for k in range(n):
        o=ons[(ons>=k*L)&(ons<(k+1)*L)]-k*L
        best=[(r,round(float(o[0]-q.onset.values[0]),3),len(o),len(q),round(float(np.abs((o-o[0])-(q.onset.values-q.onset.values[0])).max()),3) if len(o)==len(q) else None) for r,q in g.groupby("run") if len(o)==len(q) and np.abs((o-o[0])-(q.onset.values-q.onset.values[0])).max()<.05]
        out.append(best[0][:2] if best else ("?",len(o)))
    ins=np.ravel(U["instructions"].ons) if "instructions" in U else None
    print(s,n,out)
E
v/bin/python b2.py
v/bin/python - <<'E'
import pandas as pd,numpy as np,scipy.io as sio
E=pd.read_pickle("ev.pkl");t=pd.read_pickle("t.pkl")
g=t[(t.subject=="MP02312")]
for r,q in g.groupby("run"): print(r,q.onset.values[[0,38,39,40,41,79]], )
S=sio.loadmat("code/analyzed/DM431555/sub-MP02312/SPM.mat",struct_as_record=False,squeeze_me=True)["SPM"]
U={str(np.ravel(u.name)[0]):u for u in np.atleast_1d(S.Sess)[0].U};print(np.ravel(U["instructions"].ons)- np.repeat(np.arange(5),2)*601.44)
E
```

```
Thu Dec 31 13:02:55 UTC 2026
               min     max
subject run               
MP02376 1    10.08  595.10
        2    10.03  595.65
        3    10.03  592.85
        4    10.03  595.18
        5    10.03  594.70
MP02408 1    10.03  592.84
        2    10.03  594.05
        3    10.03  594.19
        4    10.03  595.25
        5    10.03  595.07
{26.83: 191, 26.86: 9, 26.84: 9, 10.03: 9, 26.87: 8, 26.88: 3, 26.85: 3, 26.89: 3, 10.08: 1}
dup 1664 1664 True
[[('MP02319', 1), ('MP02340', 1)], [('MP02319', 2), ('MP02340', 2)], [('MP02319', 3), ('MP02340', 3)], [('MP02319', 4), ('MP02340', 4)], [('MP02319', 5), ('MP02340', 5)]]
runs of 2523          o       e       acc
run                         
1    26.83  612.45  0.875000
2    26.83  610.75  0.850000
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,80p mlc/Preprocessing/check_motion.m; sed -n 85,130p mlc/Preprocessing/fil_fieldmap_preprocess.m; sed -n 100,175p mlc/Stats/getonsetsModel.m; cat code/analysis/makeManyDMs.m | head -80; cat > m4.py <<'E'
import scipy.io as sio,numpy as np
for s in ("MP02312","MP02319","MP02364","MP02376"):
    S=sio.loadmat(f"code/analyzed/DM431555/sub-{s}/SPM.mat",struct_as_record=False,squeeze_me=True)["SPM"]
    X=S.xX.X; names=list(S.xX.name); n=np.size(S.nscan); R=[i for i,x in enumerate(names) if ' R' in x]
    print(s,n,X.shape,len(R))
    act=[tuple(int(np.ptp(X[k*179:(k+1)*179,i])>1e-9) for k in range(n)) for i in R]
    import itertools
    print([(k,len(list(g))) for k,g in itertools.groupby(act)])
    print("ranges first cols",[round(float(np.ptp(X[:179,i])),3) for i in R[:20]])
    # do later columns equal differences of earlier ones
    print("vi h",S.xVi.h, len(S.xVi.Vi))
E
v/bin/python m4.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/spm; cat spm_P_RF.m | sed -n 40,120p; sed -n 60,250p spm_est_smoothness.m; cat spm_hrf.m | sed -n 30,70p
```

```
function out = check_motion(dir_base, name_subj, n_sess, rotation_cutoff, affine_cutoff);
% Check for motion artefacts
%
% SF 2015

cwd = pwd;
fs = filesep;
plots = 0;

addpath('~/Dropbox/Utils/spm12');

%% Change according to your directory strucutre and scan parameters
dir_epi     = 'Functional';
sess_prfx   = 'sess';
npanel = ceil(sqrt(length(name_subj)));

if ~exist('rotation_cutoff','var') || isempty(rotation_cutoff)
    rotation_cutoff = 0.1;
end
if ~exist('affine_cutoff','var') || isempty(affine_cutoff)
[... 183 more lines not kept]
```

```
% [1] Hasofer AM (1978) Upcrossings of random fields
% Suppl Adv Appl Prob 10:14-21
% [2] Friston KJ et al (1994) Assessing the Significance of Focal Activations
% Using Their Spatial Extent
% Human Brain Mapping 1:210-220
% [3] Worsley KJ et al (1996) A Unified Statistical Approach for Determining
% Significant Signals in Images of Cerebral Activation
% Human Brain Mapping 4:58-73
%__________________________________________________________________________
% Copyright (C) 1999-2013 Wellcome Trust Centre for Neuroimaging

% Karl Friston
% $Id: spm_P_RF.m 5770 2013-11-27 20:12:29Z karl $


%-Get expectations
%==========================================================================

% get EC densities
%--------------------------------------------------------------------------
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/mazor-2020/fmri.py <<'E'
"""Preprocessing, first-level models and group inference for the fMRI claims of Mazor et al. (2020).

SPM12 needs MATLAB, so its steps are written here in Python, in the order the Methods give (fMRI data
preprocessing): drop five volumes, realign and unwarp with the field map, slice timing, normalize to MNI,
smooth by 6 mm. "M4", "O3" and so on are the numbered notes of claims/mazor-2020.yaml. Settings marked
[code] come from the files the paper's repository holds (commit 300b454): analysis/project_params.mat (slice
order, 3 mm voxels, 6 mm kernel, 128 s) and the SPM.mat files of analyzed/DM431555 (AR(1), microtime 48 bins
with reference 24, modulators not orthogonalized, explicit ICV mask and no other threshold, motion columns
per run, event onsets).
"""
import io
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")   # before numpy: four participants run side by side

import tarfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
from scipy import ndimage, special, stats

import detconf as dc

TR, N_DUMMY, NVOL = dc.TR, dc.N_DUMMY, 179
BINS, REF_BIN = 48, 23             # [code] SPM.xBF.T and T0 (24, counted from 1)
DT = TR / BINS
TRIAL_S = 4.3                      # Methods, Main design matrix
FLASH_S = 0.033                    # Methods, Design; trials are modelled from stimulus offset
HPF_S = 128.0                      # [code]
CLOCK_S = N_DUMMY * TR             # the discarded volumes, 16.8 s
KEY_INDEX, KEY_MIDDLE, KEY_THUMB = (50,), (51,), (54, 55)   # [code] onsets of the three press regressors

# The bounding box of M4 at 3 mm. x runs from +78 to -78 in the SPM file; here it runs upwards.
MNI_AFFINE = np.array([[3., 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1]])
MNI_SHAPE = (53, 63, 52)

SPM_COMMIT = "03ac9473cad402407b6472228377c0167fdc54b8"
SPM_URL = f"https://raw.githubusercontent.com/spm/spm12/{SPM_COMMIT}/tpm/"
FSL_ATLASES = "https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2"
NEUROVAULT = "https://neurovault.org/media/images/6065/"


def nifti(blob):
    if blob[:2] == b"\x1f\x8b":
        blob = zlib.decompress(blob, 31)
    return nib.Nifti1Image.from_bytes(blob)


def vox_to_mm(affine, ijk):
    return ijk @ affine[:3, :3].T + affine[:3, 3]


def mm_to_vox(affine, xyz):
    return vox_to_mm(np.linalg.inv(affine), xyz)


def grid_mm(shape=MNI_SHAPE, affine=MNI_AFFINE):
    return vox_to_mm(affine, np.stack(np.meshgrid(*map(np.arange, shape), indexing="ij"), -1).reshape(-1, 3))


# ---------------------------------------------------------------- templates, masks, regions

def load_templates():
    """SPM's tissue probability maps as one T1-like image, and its ICV mask on the 3 mm grid."""
    with ThreadPoolExecutor(2) as pool:
        tpm, icv = [nifti(b) for b in pool.map(dc.get, [SPM_URL + "TPM.nii", SPM_URL + "mask_ICV.nii"])]
    p = np.asarray(tpm.dataobj, dtype=np.float32)
    # the usual T1 order of brightness: grey, white, CSF, bone, soft tissue, air
    t1 = (p * np.array([.6, 1., .2, .15, .55, 0.], np.float32)).sum(-1)
    v = mm_to_vox(icv.affine, grid_mm()).T
    mask = ndimage.map_coordinates(np.asarray(icv.dataobj).astype(np.float32), v, order=0).reshape(MNI_SHAPE) > 0
    v = mm_to_vox(tpm.affine, grid_mm()).T
    grey = ndimage.map_coordinates(p[..., 0], v, order=1).reshape(MNI_SHAPE)
    return {"t1": t1, "affine": tpm.affine, "mask": mask, "grey": grey}


def sphere(centre, radius=8.0):
    return (np.linalg.norm(grid_mm() - np.array(centre), axis=1) <= radius).reshape(MNI_SHAPE)


def load_atlases():
    """The two FSL atlases of M12, from FSL's own package, on the 3 mm grid. Returns masks by reading of O8."""
    want = {"Striatum/striatum-structural-1mm": "striatum",
            "NeubertVentralFrontalParcellation/VentralFrontal_thr25_1mm": "neubert",
            "NeubertVentralFrontalParcellation/VentralFrontal_thr75_summaryimage_1mm": "labels"}
    got = {}
    with tarfile.open(fileobj=io.BytesIO(dc.get(FSL_ATLASES)), mode="r:bz2") as tar:
        for m in tar:
            for k, name in want.items():
                if m.name.endswith(k + ".nii.gz"):
                    got[name] = nifti(tar.extractfile(m).read())
    return got


def atlas_masks(got):
    xyz = grid_mm()
    mirrored = xyz * [-1, 1, 1]

    def on_grid(vol, affine, pts, order):
        return ndimage.map_coordinates(vol.astype(np.float32), mm_to_vox(affine, pts).T, order=order).reshape(MNI_SHAPE)

    out = {"label": {}, "25": {}, "50": {}}
    st = got["striatum"]
    vs = on_grid(np.asarray(st.dataobj) == 1, st.affine, xyz, 1) >= .5   # label 1, ventral striatum, both sides
    nb = got["neubert"]
    prob = np.asarray(nb.dataobj, dtype=np.float32)
    best = prob.argmax(-1)
    for name, k in {"FPl": 10, "FPm": 11, "BA46": 9}.items():            # volume order of the atlas's XML
        vols = {"label": (best == k) & (prob[..., k] > 0), "25": prob[..., k] >= 25, "50": prob[..., k] >= 50}
        for reading, v in vols.items():
            # the atlas is of the right hemisphere; its mirror image gives the left (Methods, Regions of interest)
            out[reading][name] = (on_grid(v, nb.affine, xyz, 1) >= .5) | (on_grid(v, nb.affine, mirrored, 1) >= .5)
    for reading in out:
        out[reading]["ventral striatum"] = vs
        out[reading]["FPC"] = out[reading]["FPl"] | out[reading]["FPm"] | out[reading]["BA46"]
    return out


# ---------------------------------------------------------------- realignment

def rigid(q, centre):
    """4x4 matrix of a rotation (radians) about `centre` and a shift (mm)."""
    cx, cy, cz = np.cos(q[3:]); sx, sy, sz = np.sin(q[3:])
    rot = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
           @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    m = np.eye(4)
    m[:3, :3] = rot
    m[:3, 3] = centre + q[:3] - rot @ centre
    return m


class Realigner:
    """Least-squares rigid registration to a reference volume, as spm_realign does (5 mm smoothing)."""

    def __init__(self, ref, affine, fwhm=5.0):
        self.fwhm, self.affine = fwhm, affine
        r = self.smooth(ref)
        inside = ndimage.binary_dilation(r > r.mean() * .8, iterations=2)
        inside[1::2, ::2] = inside[::2, 1::2] = False                     # half the voxels are enough
        ijk = np.argwhere(inside)
        self.x = vox_to_mm(affine, ijk)
        self.r = r[inside]
        g = np.stack([d[inside] for d in np.gradient(r)], 1) @ np.linalg.inv(affine)[:3, :3]   # per mm
        self.centre = self.x.mean(0)
        eps, cols = 1e-4, []
        for k in range(6):
            q = np.zeros(6); q[k] = eps
            m = rigid(q, self.centre)
            cols.append(((self.x @ m[:3, :3].T + m[:3, 3] - self.x) / eps * g).sum(1))
        self.j = np.stack(cols + [-self.r], 1).astype(np.float64)
        self.pinv = np.linalg.pinv(self.j)

    def smooth(self, v):
        return ndimage.gaussian_filter(v.astype(np.float32), self.fwhm / 2.3548 / 3.0, truncate=3)

    def __call__(self, vol, affine, start=None, iterations=24):
        """The matrix that takes a point of the reference (mm) to its place in `vol` (mm)."""
        v = self.smooth(vol)
        m = np.eye(4) if start is None else start.copy()
        inv, scale = np.linalg.inv(affine), 1.0
        for _ in range(iterations):
            t = inv @ m
            y = ndimage.map_coordinates(v, (self.x @ t[:3, :3].T + t[:3, 3]).T, order=1, mode="nearest")
            step = self.pinv @ (y - scale * self.r)
            m = m @ np.linalg.inv(rigid(step[:6], self.centre))
            scale -= step[6]
            if np.abs(step[:3]).max() < .005 and np.abs(step[3:6]).max() < 5e-5:
                break
        return m


def motion_parameters(m):
    """Three shifts (mm, of the scanner's origin) and three rotations (radians) of a rigid matrix, as SPM's rp files."""
    r = m[:3, :3]
    return np.array([*m[:3, 3], np.arctan2(r[1, 2], r[2, 2]), np.arcsin(np.clip(r[0, 2], -1, 1)),
                     np.arctan2(r[0, 1], r[0, 0])])


# ---------------------------------------------------------------- reading a participant

def images(files, subject):
    p = f"sub-{subject}/"
    return {n[len(p):]: f for n, f in files.items() if n.startswith(p) and n.endswith(".nii")}


def load_run(files, subject, run):
    im = nifti(dc.get(files[f"sub-{subject}/func/sub-{subject}_task-detectdiscrim_run-{run:02d}_bold.nii"]["url"]))
    return np.asarray(im.dataobj)[..., N_DUMMY:], im.affine


def field_hz(files, subject):
    """The unwrapped, lightly smoothed field map in Hz, with its affine."""
    from skimage.restoration import unwrap_phase
    names = images(files, subject)
    phase = sorted(n for n in names if n.endswith("phasediff.nii"))[0]     # the first, when there are several
    mag = phase.replace("phasediff", "magnitude1")
    ph, mg = nifti(dc.get(names[phase]["url"])), nifti(dc.get(names[mag]["url"]))
    p = np.asarray(ph.dataobj, dtype=np.float32) / 4096 * np.pi            # Siemens units, -4096 to 4096 is -pi to pi
    m = np.asarray(mg.dataobj, dtype=np.float32)
    smooth = ndimage.gaussian_filter(m, 1)
    brain = ndimage.binary_fill_holes(ndimage.binary_opening(smooth > .3 * np.percentile(smooth, 98)))
    lab, _ = ndimage.label(brain)
    brain = lab == np.bincount(lab.ravel())[1:].argmax() + 1
    un = np.asarray(unwrap_phase(np.ma.array(p, mask=~brain), rng=0).filled(0), dtype=np.float32)
    un[brain] -= 2 * np.pi * np.round(np.median(un[brain]) / (2 * np.pi))
    hz = un / (2 * np.pi * .00246)                                         # the two echoes are 2.46 ms apart
    # weighted smoothing fills the edge of the brain with its neighbours' values
    w = ndimage.gaussian_filter(brain.astype(np.float32), 1.2)
    f = ndimage.gaussian_filter(np.where(brain, hz, 0), 1.2)
    out = np.where(w > .05, f / np.maximum(w, .05), 0)
    return out, ph.affine, {"range": (float(p.min()), float(p.max())), "file": phase}


def ants_image(data, affine):
    """An ANTs image from an array and its RAS affine (ANTs uses LPS)."""
    import ants
    a = np.diag([-1., -1, 1, 1]) @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.ascontiguousarray(data, dtype=np.float32), origin=a[:3, 3].tolist(),
                           spacing=sp.tolist(), direction=a[:3, :3] / sp)


def ants_points(xyz, transforms):
    import ants
    import pandas as pd
    d = pd.DataFrame(xyz * [-1, -1, 1], columns=["x", "y", "z"])
    return ants.apply_transforms_to_points(3, d, transforms)[["x", "y", "z"]].to_numpy() * [-1, -1, 1]


def resampled(data, affine, step):
    """The volume at a coarser isotropic step, after smoothing to match."""
    size = np.linalg.norm(affine[:3, :3], axis=0)
    f = step / size
    d = ndimage.gaussian_filter(data.astype(np.float32), .42 * np.maximum(f - 1, 0))
    shape = np.ceil(np.array(data.shape) / f).astype(int)
    a = affine.copy()
    a[:3, :3] = affine[:3, :3] * f
    v = mm_to_vox(affine, grid_mm(shape, a)).T
    return ndimage.map_coordinates(d, v, order=1).reshape(shape), a


def slice_timing(y, k):
    """Shift each voxel's series from the time of its slice to that of slice 24 (spm_slice_timing).

    y is voxels by time and k the slice of each voxel. Slices were taken in ascending order [code]; the
    dataset's own SliceTiming is all zeros.
    """
    n = y.shape[1]
    m = 2 ** int(np.ceil(np.log2(n + 48)))
    pad = m - n
    ramp = np.linspace(0, 1, pad, dtype=np.float32)
    f = np.fft.rfftfreq(m)
    out = np.empty_like(y)
    for s in np.unique(k):
        i = k == s
        full = np.concatenate([y[i], y[i][:, -1:] * (1 - ramp) + y[i][:, :1] * ramp], 1)
        lead = (REF_BIN - s) / BINS                                        # in volumes
        out[i] = np.fft.irfft(np.fft.rfft(full, axis=1) * np.exp(2j * np.pi * f * lead), m, axis=1)[:, :n]
    return out


def motion_only(files, subject, runs):
    """Largest displacement of each run, for the 4 mm rule (M1, O1)."""
    out = {}
    for run in runs:
        vols, a = load_run(files, subject, run)
        reg, m, ps = Realigner(vols[..., 0], a), None, []
        for t in range(vols.shape[3]):
            m = reg(vols[..., t], a, m)
            ps.append(motion_parameters(m))
        out[run] = np.array(ps)
    return out


def preprocess(files, subject, runs, tpl, unwarp_sign=-1, slice_first=False):
    """Normalized series of a participant on the voxels around the ICV mask, unsmoothed, with the motion."""
    import ants
    out = {"motion": {}, "qc": {}}
    wide = ndimage.binary_dilation(tpl["mask"], iterations=2)
    first, ref_affine, reg = None, None, None
    mats, data = {}, {}
    for run in runs:
        vols, a = load_run(files, subject, run)
        if reg is None:
            first, ref_affine = vols[..., 0].astype(np.float32), a
            reg, coarse = Realigner(first, a), Realigner(first, a, 12.0)
        m = coarse(vols[..., 0], a, iterations=60)
        ms = []
        for t in range(vols.shape[3]):
            m = reg(vols[..., t], a, m)
            ms.append(m)
        mats[run], data[run] = ms, (vols, a)
        rel = np.array([motion_parameters(x @ np.linalg.inv(ms[0])) for x in ms])
        out["motion"][run] = rel

    # displacement of every voxel of the reference along the phase-encoding axis, in voxels
    hz, fa, info = field_hz(files, subject)
    out["qc"]["phase_range"], out["qc"]["fieldmap"] = info["range"], info["file"]
    shape = first.shape
    ijk = np.stack(np.meshgrid(*map(np.arange, shape), indexing="ij"), -1).reshape(-1, 3).astype(float)
    mm = vox_to_mm(ref_affine, ijk)
    shift = ndimage.map_coordinates(hz, mm_to_vox(fa, mm).T, order=1) * .030625   # Hz times total readout time
    out["qc"]["shift_sd"] = float(shift[(first > first.mean()).ravel()].std())

    def reference(sign):
        w = ijk.copy(); w[:, 1] += sign * shift
        return ndimage.map_coordinates(first, w.T, order=1).reshape(shape)

    # structural to template, then the undistorted reference to the structural
    names = images(files, subject)
    t1im = nifti(dc.get(names[f"anat/sub-{subject}_T1w.nii"]["url"]))
    t1 = np.asarray(t1im.dataobj, dtype=np.float32)
    small, sa = resampled(t1, t1im.affine, 2.0)
    mov = ants_image(small / np.percentile(small, 99), sa)
    mov = ants.n4_bias_field_correction(mov, shrink_factor=4, convergence={"iters": [20, 20], "tol": 1e-6})
    tt, ta = resampled(tpl["t1"], tpl["affine"], 2.0)
    warp = ants.registration(ants_image(tt, ta), mov, "SyN", syn_metric="CC", syn_sampling=2,
                             reg_iterations=(40, 20, 8), random_seed=1, singleprecision=True)
    fixed = mov
    coreg = {}
    for sign in ({unwarp_sign} if unwarp_sign is not None else {-1, 0, 1}):
        ref = ants_image(reference(sign), ref_affine)
        r = ants.registration(fixed, ref, "Rigid", aff_metric="mattes", aff_sampling=48,
                              aff_random_sampling_rate=.5, random_seed=1)
        coreg[sign] = r
        out["qc"][f"mi_{sign}"] = float(ants.image_mutual_information(fixed, r["warpedmovout"]))
    if unwarp_sign is None:
        return out
    xyz = grid_mm()[wide.ravel()]
    in_t1 = ants_points(xyz, warp["fwdtransforms"])
    in_ref = ants_points(in_t1, coreg[unwarp_sign]["fwdtransforms"])
    target = mm_to_vox(ref_affine, in_ref)
    out["t1_mni"] = ndimage.map_coordinates(t1, mm_to_vox(t1im.affine, in_t1).T, order=1)
    out["qc"]["t1_corr"] = float(np.corrcoef(out["t1_mni"][tpl["mask"][wide]],
                                             ndimage.map_coordinates(tpl["t1"], mm_to_vox(
                                                 tpl["affine"], xyz).T, order=1)[tpl["mask"][wide]])[0, 1])

    # the voxels of the reference grid that the normalized image draws on
    need = np.zeros(shape, bool)
    i = np.round(target).astype(int)
    ok = ((i >= 0) & (i < shape)).all(1)
    need[tuple(i[ok].T)] = True
    need = ndimage.binary_dilation(need, iterations=3)
    n_ijk, n_mm = ijk[need.ravel()], None
    moved = n_ijk.copy(); moved[:, 1] += unwarp_sign * shift[need.ravel()]
    n_mm = vox_to_mm(ref_affine, moved)
    series = np.empty((len(xyz), NVOL * len(runs)), np.float32)
    for b, run in enumerate(runs):
        vols, a = data.pop(run)
        y = np.empty((len(n_ijk), NVOL), np.float32)
        if slice_first:
            s = np.broadcast_to(np.arange(shape[2]), shape).ravel()
            vols = slice_timing(vols.reshape(-1, NVOL).astype(np.float32), s).reshape(*shape, NVOL)
        for t in range(NVOL):
            tr = np.linalg.inv(a) @ mats[run][t]
            y[:, t] = ndimage.map_coordinates(vols[..., t].astype(np.float32),
                                              (n_mm @ tr[:3, :3].T + tr[:3, 3]).T, order=3)
        if not slice_first:
            y = slice_timing(y, n_ijk[:, 2])
        full = np.zeros(shape, np.float32)
        for t in range(NVOL):
            full[need] = y[:, t]
            series[:, b * NVOL + t] = ndimage.map_coordinates(full, target.T, order=3)
        del vols, y
    out["series"], out["wide"] = series, wide
    return out


def smooth_series(series, wide, mask, fwhm=6.0):
    """6 mm FWHM smoothing of each volume; returns time by voxels of `mask`."""
    out = np.empty((series.shape[1], int(mask.sum())), np.float32)
    box = np.zeros(wide.shape, np.float32)
    for t in range(series.shape[1]):
        box[wide] = series[:, t]
        out[t] = ndimage.gaussian_filter(box, fwhm / 2.3548 / 3.0, truncate=5)[mask]
    return out


# ---------------------------------------------------------------- first level

def spm_hrf():
    u = np.arange(int(np.ceil(32 / DT)) + 1)
    h = stats.gamma.pdf(u, 6, scale=1 / DT) - stats.gamma.pdf(u, 16, scale=1 / DT) / 6
    return h / h.sum()


HRF = spm_hrf()


def regressor(onsets, duration, weights, n_scans):
    """Boxcars (or sticks, duration 0) convolved with the canonical response, read at the middle slice."""
    n = n_scans * BINS
    u = np.zeros(n + BINS)
    for o, w in zip(onsets, np.broadcast_to(weights, len(onsets))):
        a = int(round(o / DT))
        b = a + max(int(round(duration / DT)), 1)
        if a < n and b > 0:
            u[max(a, 0):min(b, n)] += w
    return np.convolve(u, HRF)[:n][REF_BIN::BINS]


def model_events(events, trials, subject, runs, shift=0.0):
    """Trials and presses on the clock of the kept volumes, the runs end to end (M5).

    The onsets of 45 participants' files count from the first volume of the file, those of MP02376 and MP02408
    from the sixth (the notebook's data check). `shift` moves all events, for that check.
    """
    t = trials[(trials.subject == subject) & trials.run.isin(runs)].copy()
    e = events[(events.subject == subject) & events.run.isin(runs) & (events.trial_type == "button press")].copy()
    start = {}
    for k, r in enumerate(runs):
        early = t[t.run == r].onset.min() > 20
        start[r] = k * NVOL * TR - (CLOCK_S if early else 0.0) + FLASH_S + shift
    t["at"] = t.onset + t.run.map(start)
    e["at"] = e.onset + e.run.map(start)
    ins = []
    for k, r in enumerate(runs):   # [code] a 5 s screen when each block starts: the run's start, the first block's end
        ins += [k * NVOL * TR, t[(t.run == r) & (t.block == 0)]["at"].max() + 5.0]
    return t, e, np.array(ins)


def nuisance(t, e, ins, motion, runs):
    """M5's nuisance columns: missed trials, screens, three kinds of press, motion and its change, run means."""
    n = NVOL * len(runs)
    cols = [regressor(e[e.key_id.isin(k)]["at"], 0, 1.0, n) for k in (KEY_INDEX, KEY_MIDDLE, KEY_THUMB)]
    cols += [regressor(t[t.missed]["at"], TRIAL_S, 1.0, n), regressor(ins, 5.0, 1.0, n)]
    for k, r in enumerate(runs):
        m = motion[r]
        m = np.hstack([m, np.vstack([np.zeros(6), np.diff(m, axis=0)])])
        full = np.zeros((n, 13))
        full[k * NVOL:(k + 1) * NVOL, :12] = m - m.mean(0)
        full[k * NVOL:(k + 1) * NVOL, 12] = 1
        cols += list(full.T)
    x = np.stack(cols, 1)
    return x[:, np.ptp(x, axis=0) > 0] if len(runs) > 1 else x[:, (x != 0).any(0)]


def condition(cols, names, name, rows, n, powers=(1,)):
    """A trial regressor and its confidence modulators; one that is missing or constant is left out (O6)."""
    if not len(rows):
        return
    cols.append(regressor(rows["at"], TRIAL_S, 1.0, n)); names.append(name)
    c = rows.confidence - rows.confidence.mean()
    levels = rows.confidence.nunique()
    for p in powers:
        if levels > p:
            v = c ** p
            cols.append(regressor(rows["at"], TRIAL_S, (v - v.mean()).to_numpy(), n)); names.append(f"{name}*{p}")


def designs(t, n):
    """The design matrices of interest (M6 to M9 and the repeat and switch model), as {model: (names, X)}."""
    ok = t[~t.missed]
    out = {}

    def add(model, build):
        cols, names = [], []
        build(cols, names)
        out[model] = (names, np.stack(cols, 1))

    def dm1(c, k):
        for (task, st, resp), g in ok.assign(s=ok.signal).groupby(["task", "s", "resp"]):
            condition(c, k, f"{st}_{resp}", g, n)

    def gc(c, k):
        for v, name in ((1, "correct"), (0, "incorrect")):
            condition(c, k, name, ok[ok.correct == v], n)

    def qc(c, k):
        for resp in dc.RESPONSES:
            condition(c, k, resp, ok[ok.resp == resp], n, (1, 2))

    add("DM1", dm1); add("GC", gc); add("QC", qc)
    for task, pair in (("detection", ("yes", "no")), ("discrimination", ("clockwise", "anticlockwise"))):
        def cc(c, k):
            c.append(regressor(ok["at"], TRIAL_S, 1.0, n)); k.append("trial")
            for resp in pair:
                for lv in range(1, 7):
                    g = ok[(ok.resp == resp) & (ok.confidence == lv)]
                    if len(g):
                        c.append(regressor(g["at"], TRIAL_S, 1.0, n)); k.append(f"{resp}{lv}")
        add("CC " + task, cc)
    for reading in "ab":
        kind = pair_kind(t, reading)

        def sw(c, k):
            for task in ("detection", "discrimination"):
                for name in ("switch", "repeat"):
                    g = t[(kind == name) & (t.task == task)]
                    if len(g):
                        c.append(regressor(g["at"], TRIAL_S, 1.0, n)); k.append(f"{name} {task}")
            g = ok[kind[ok.index] == ""]
            c.append(regressor(g["at"], TRIAL_S, 1.0, n)); k.append("other")
        add("SW " + reading, sw)
    return out


def pair_kind(t, reading):
    """ "switch", "repeat" or "" for each trial; readings (a) and (b) of switch-against-repeat. Pairs with a
    missed trial are left out."""
    kind = t.trial_type.astype(object).copy()
    kind[:] = ""
    for _, g in t.groupby(["run", "block"]):
        last = {}
        rows = list(zip(g.index, g.stimulus, g.said, g.missed))
        for j, (i, s, r, miss) in enumerate(rows):
            before = (rows[j - 1] if j and rows[j - 1][1] == s else None) if reading == "a" else last.get(s)
            if before is not None and not miss and not before[3]:
                kind[i] = "repeat" if before[2] == r else "switch"
            last[s] = rows[j]
    return kind


class Whitener:
    """AR(1) whitening within each run, then SPM's 128 s cosine high-pass filter within each run."""

    def __init__(self, n_runs, rho=None):
        self.n_runs = n_runs
        self.rho = np.zeros(n_runs) if rho is None else np.asarray(rho)
        k = int(np.fix(2 * NVOL * TR / HPF_S + 1))
        i = np.arange(NVOL)
        self.dct = np.stack([np.sqrt(2 / NVOL) * np.cos(np.pi * (2 * i + 1) * j / (2 * NVOL)) for j in range(1, k)], 1)

    def __call__(self, y):
        out = np.empty(y.shape, np.float64 if y.shape[1] < 2000 else np.float32)
        for r in range(self.n_runs):
            s = slice(r * NVOL, (r + 1) * NVOL)
            v, p = y[s], self.rho[r]
            w = np.concatenate([v[:1], (v[1:] - p * v[:-1]) / np.sqrt(1 - p * p)]) if p else v
            c = self.dct.astype(w.dtype)
            out[s] = w - c @ (c.T @ w)
        return out


def estimate_rho(y, x, n_runs, n_interest):
    """AR(1) coefficient of each run, pooled over the voxels an F-test at p < 0.001 selects (as spm_est_non_sphericity
    pools), corrected for the pull of the fitted columns on the residuals' autocorrelation."""
    k = Whitener(n_runs)
    kx, ky = k(x), k(y)
    q, _ = np.linalg.qr(kx)
    q0, _ = np.linalg.qr(kx[:, n_interest:])
    total = (ky ** 2).sum(0)
    rss, rss0 = total - ((q.T @ ky) ** 2).sum(0), total - ((q0.T @ ky) ** 2).sum(0)
    df1, df2 = q.shape[1] - q0.shape[1], len(x) - q.shape[1] - n_runs * k.dct.shape[1]
    with np.errstate(all="ignore"):
        use = (rss0 - rss) / df1 / (rss / df2) > stats.f.isf(1e-3, df1, df2)
    if use.sum() < 50:
        use = rss > 0
    e = ky[:, use] - q @ (q.T @ ky[:, use])
    e /= e.std(0)
    n, grid = NVOL, np.linspace(-.1, .7, 9)
    res = np.eye(len(x)) - q @ q.T
    out = []
    for r in range(n_runs):
        s = slice(r * n, (r + 1) * n)
        seen = (e[s][1:] * e[s][:-1]).sum() / (e[s] ** 2).sum()
        f = res[s, s] @ (np.eye(n) - k.dct @ k.dct.T)
        want = []
        for p in grid:
            c = f @ p_toeplitz(p, n) @ f.T
            want.append(np.trace(c, 1) / np.trace(c))
        out.append(float(np.clip(np.interp(seen, want, grid), 0, .7)))
    return out


def p_toeplitz(p, n):
    d = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    return np.where(d == 0, 1.0, np.sign(p) ** d * np.abs(p) ** d) if p else np.eye(n)


def fit(y_white, x, whiten):
    """Generalized least squares betas; y_white is already whitened and filtered."""
    return np.linalg.pinv(whiten(x)) @ y_white


def participant(files, events, trials, subject, runs, tpl, rois, decode_rois=(), slice_first=False, keep_series=False):
    """All first-level results of one participant.

    `rois` are masks by name; for each the models are also fitted to the region's mean series with its own AR(1)
    (O7a). Voxelwise betas come back on the ICV mask. `decode_rois` get run-wise betas of unsmoothed data.
    """
    import time as clock
    t0 = clock.time()
    p = preprocess(files, subject, runs, tpl, slice_first=slice_first)
    mask, wide, series = tpl["mask"], p["wide"], p.pop("series")
    y = smooth_series(series, wide, mask)
    bad = ~(y.std(0) > 0)
    # scale each run to a mean of 100 over the brain (spm_global: voxels above an eighth of the mean)
    scale = []
    for r in range(len(runs)):
        s = slice(r * NVOL, (r + 1) * NVOL)
        g = y[s].mean(0)
        scale.append(100 / g[g > g.mean() / 8].mean())
        y[s] *= scale[-1]
    out = {"subject": subject, "runs": list(runs), "qc": p["qc"], "motion": p["motion"], "bad": bad,
           "mean": y.mean(0), "t1": p["t1_mni"][mask[wide]].astype(np.float32), "beta": {}, "roi": {}, "decode": {}}
    n = NVOL * len(runs)
    t, e, ins = model_events(events, trials, subject, runs)
    x0 = nuisance(t, e, ins, p["motion"], runs)
    models = designs(t, n)
    names, x = models["DM1"]
    rho = estimate_rho(y, np.hstack([x, x0]), len(runs), x.shape[1])
    out["rho"] = rho
    w = Whitener(len(runs), rho)
    yw = w(y)
    region = {k: y[:, m[mask]].mean(1, keepdims=True) for k, m in rois.items()}
    region_w = {}
    for k, v in region.items():
        r = estimate_rho(v, np.hstack([x, x0]), len(runs), x.shape[1])
        rw = Whitener(len(runs), r)
        region_w[k] = (rw, rw(v))
    for m, (names, x) in models.items():
        full = np.hstack([x, x0])
        if not m.startswith("SW"):
            out["beta"][m] = (names, fit(yw, full, w)[:len(names)].astype(np.float32))
        else:
            b = fit(yw, full, w)[:len(names)]
            out["beta"][m] = (names, b.astype(np.float32))
        for k, (rw, v) in region_w.items():
            out["roi"][k, m] = (names, fit(v, full, rw)[:len(names), 0])
    # switch against repeat, reading (ii): one regressor per trial, then averages (DM200 in the code)
    ok = t[~t.missed]
    x = np.stack([regressor([a], TRIAL_S, 1.0, n) for a in ok["at"]], 1)
    pi = np.linalg.pinv(w(np.hstack([x, x0])))[:len(ok)]
    for reading in "ab":
        kind = pair_kind(t, reading)[ok.index].to_numpy()
        c = (kind == "switch") / (kind == "switch").sum() - (kind == "repeat") / (kind == "repeat").sum()
        out["beta"]["ST " + reading] = (["switch-repeat"], ((c @ pi) @ yw)[None].astype(np.float32))
        for k, (rw, v) in region_w.items():
            out["roi"][k, "ST " + reading] = (["switch-repeat"], ((c @ np.linalg.pinv(rw(np.hstack([x, x0])))[:len(ok)]) @ v))
    if len(runs) >= 4:
        for name in decode_rois:
            out["decode"][name] = decode_betas(series[rois[name][wide]], t, e, ins, p["motion"], runs, scale, rho)
    if keep_series:
        out["y"] = y
    out["seconds"] = clock.time() - t0
    return out


def split_high(t, runs, reading, ties):
    """High or low confidence of correct discrimination trials, by a median split (cross-classification claim)."""
    c = t[(~t.missed) & (t.task == "discrimination") & (t.correct == 1)]
    med = c.groupby("run").confidence.transform("median") if reading == "b" else c.confidence.median()
    return (c.confidence > med) if ties == "i" else (c.confidence >= med)


def decode_betas(series, t, e, ins, motion, runs, scale, rho):
    """Run-wise betas (DM103 of the code) of hits, correct rejections and correct discrimination trials of high and
    low confidence, on unsmoothed voxels: {(split reading, ties): run by 4 by voxel}. NaN when a kind is absent."""
    y = series.T
    out = {}
    for reading in "ab":
        for ties in ("i", "ii"):
            high = split_high(t, runs, reading, ties)
            betas = np.full((len(runs), 4, y.shape[1]), np.nan, np.float32)
            for k, r in enumerate(runs):
                g = t[t.run == r].copy()
                g["at"] -= k * NVOL * TR
                h = e[e.run == r].copy(); h["at"] -= k * NVOL * TR
                ok = g[~g.missed]
                hi = high.reindex(ok.index)
                sets = [ok[(ok.resp == "yes") & (ok.correct == 1)], ok[(ok.resp == "no") & (ok.correct == 1)],
                        ok[hi == True], ok[hi == False]]                                       # noqa: E712
                rest = ok[(ok.correct == 0)]
                sets += [rest[rest.task == "detection"], rest[rest.task == "discrimination"]]
                have = [i for i, s in enumerate(sets) if len(s)]
                x = np.stack([regressor(sets[i]["at"], TRIAL_S, 1.0, NVOL) for i in have], 1)
                x0 = nuisance(g, h, ins[2 * k:2 * k + 2] - k * NVOL * TR, {r: motion[r]}, [r])
                w = Whitener(1, [rho[k]])
                b = fit(w(y[k * NVOL:(k + 1) * NVOL] * scale[k]), np.hstack([x, x0]), w)
                for j, i in enumerate(have):
                    if i < 4:
                        betas[k, i] = b[j]
            out[reading, ties] = betas
    return out


# ---------------------------------------------------------------- group level

def one_sample(y):
    """t, z-equivalent, residuals and df over the rows that are not missing."""
    y = y[~np.isnan(y).any(1)]
    n = len(y)
    m, sd = y.mean(0), y.std(0, ddof=1)
    with np.errstate(all="ignore"):
        t = m / (sd / np.sqrt(n))
    return t, y - m, n


def t_to_z(t, df):
    return np.where(t > 0, stats.norm.isf(stats.t.sf(np.abs(t), df)), -stats.norm.isf(stats.t.sf(np.abs(t), df)))


def ec_density(t, df):
    """Euler characteristic densities of a t field (spm_ECdensity)."""
    a = 4 * np.log(2)
    b = np.exp(special.gammaln((df + 1) / 2) - special.gammaln(df / 2))
    c = (1 + t * t / df) ** ((1 - df) / 2)
    return np.array([stats.t.sf(t, df), a ** .5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * t / (df / 2) ** .5 * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * t * t / df - 1)])


def resels(mask, fwhm):
    """Resel counts of a mask (spm_resels_vol): points, edges, faces and cubes of the voxel lattice."""
    m = mask.astype(bool)
    p = m.sum()
    ex, ey, ez = (m[1:] & m[:-1]), (m[:, 1:] & m[:, :-1]), (m[:, :, 1:] & m[:, :, :-1])
    fxy = ex[:, 1:] & ex[:, :-1]; fxz = ex[:, :, 1:] & ex[:, :, :-1]; fyz = ey[:, :, 1:] & ey[:, :, :-1]
    cu = fxy[:, :, 1:] & fxy[:, :, :-1]
    ex, ey, ez, fxy, fxz, fyz, cu = (v.sum() for v in (ex, ey, ez, fxy, fxz, fyz, cu))
    rx, ry, rz = 1 / np.array(fwhm)
    return np.array([p - ex - ey - ez + fxy + fxz + fyz - cu,
                     (ex - fxy - fxz + cu) * rx + (ey - fxy - fyz + cu) * ry + (ez - fxz - fyz + cu) * rz,
                     (fxy - cu) * rx * ry + (fxz - cu) * rx * rz + (fyz - cu) * ry * rz, cu * rx * ry * rz])


def smoothness(resid, mask):
    """FWHM in voxels from the residuals of the group model (spm_est_smoothness)."""
    n, df = len(resid), len(resid) - 1
    e = resid / np.sqrt((resid ** 2).sum(0) / df)
    box = np.full((n,) + mask.shape, np.nan, np.float32)
    box[:, mask] = e
    d = []
    for ax in (1, 2, 3):
        g = np.full_like(box, np.nan)
        lo = [slice(None)] * 4; hi = [slice(None)] * 4
        lo[ax], hi[ax] = slice(None, -1), slice(1, None)
        g[tuple(lo)] = box[tuple(hi)] - box[tuple(lo)]
        d.append(g[:, mask])
    lam = np.array([[(a * b).sum(0) for b in d] for a in d]) / df
    ok = np.isfinite(lam).all((0, 1))
    lam = lam[:, :, ok]
    det = np.linalg.det(np.moveaxis(lam, 2, 0))
    img = np.sqrt(np.maximum(det, 0) / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.stack([lam[i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    return 1 / (xyz * (img / xyz.prod()) ** (1 / 3))


def rf_p(k, t, df, r, n_clusters=1):
    """Corrected p of a cluster of k resels at height t (spm_P_RF); k = 0 gives the voxel-level p."""
    g = np.sqrt(np.pi) / special.gamma(np.arange(1, 5) / 2)
    ec = np.maximum(ec_density(t, df), np.finfo(float).eps)
    em = r / g * (ec * g)
    ek = ec[0] * r[3] / em[3]
    p = np.exp(-(special.gamma(2.5) / ek) ** (2 / 3) * k ** (2 / 3)) if k else 1.0
    return 1 - np.exp(-(em.sum() + np.finfo(float).eps) * p)


def clusters(t_map, resid, mask, df, search=None, height=.001):
    """Suprathreshold clusters of a t map with their FWE-corrected p over `search` (default the whole mask)."""
    fwhm = smoothness(resid, mask)
    where = mask if search is None else (search & mask)
    r = resels(where, fwhm)
    box = np.full(mask.shape, -np.inf)
    box[mask] = t_map
    box[~where] = -np.inf
    u = stats.t.isf(height, df)
    lab, n = ndimage.label(box > u, structure=ndimage.generate_binary_structure(3, 2))
    rows = []
    for c in range(1, n + 1):
        m = lab == c
        pk = np.unravel_index(np.where(m, box, -np.inf).argmax(), box.shape)
        rows.append({"voxels": int(m.sum()), "peak": tuple(int(v) for v in vox_to_mm(MNI_AFFINE, np.array(pk, float))),
                     "t": float(box[pk]), "z": float(t_to_z(box[pk], df)),
                     "p_cluster": float(rf_p(m.sum() / fwhm.prod(), u, df, r)),
                     "p_peak": float(rf_p(0, box[pk], df, r)), "mask": m})
    peak = np.unravel_index(box.argmax(), box.shape)
    info = {"fwhm": fwhm, "voxels": int(where.sum()), "max_t": float(box.max()),
            "max_at": tuple(int(v) for v in vox_to_mm(MNI_AFFINE, np.array(peak, float))),
            "max_p_fwe": float(rf_p(0, box.max(), df, r))}
    return sorted(rows, key=lambda v: v["p_cluster"]), info
E
cd $TMPDIR/w; cat > p1.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,resource,json,os
t0=time.time()
def lap(s):
    print(f"{time.time()-t0:6.1f}s {s} rss {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f}G",flush=True)
F=dc.list_files();lap("files")
if not os.path.exists("tpl.pkl"):
    tpl=fmri.load_templates();pickle.dump(tpl,open("tpl.pkl","wb"));at=fmri.load_atlases();am=fmri.atlas_masks(at);pickle.dump(am,open("am.pkl","wb"))
tpl=pickle.load(open("tpl.pkl","rb"));am=pickle.load(open("am.pkl","rb"));lap("templates")
print("ICV voxels",tpl["mask"].sum(),{k:{n:int(m.sum()) for n,m in v.items()} for k,v in am.items()})
s=sys.argv[1]
v,a=fmri.load_run(F,s,1);lap("run")
r=fmri.Realigner(v[...,0],a);m=None;ps=[]
for t in range(40): m=r(v[...,t],a,m);ps.append(fmri.motion_parameters(m))
lap("realign 40");print(np.round(np.abs(ps).max(0),3))
q=fmri.preprocess(F,s,[1],tpl,unwarp_sign=None);lap("reg");print(q["qc"])
E
v/bin/python p1.py MP02312 2>&1 | tail -20
```

```
0.3s files rss 0.15G
  10.5s templates rss 1.34G
ICV voxels 69879 {'label': {'FPl': 320, 'FPm': 614, 'BA46': 450, 'ventral striatum': 118, 'FPC': 1384}, '25': {'FPl': 388, 'FPm': 650, 'BA46': 626, 'ventral striatum': 118, 'FPC': 1524}, '50': {'FPl': 216, 'FPm': 500, 'BA46': 458, 'ventral striatum': 118, 'FPC': 1134}}
  12.3s run rss 1.34G
  12.7s realign 40 rss 1.34G
[0.065 0.228 0.301 0.003 0.003 0.003]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/p1.py", line 16, in <module>
    q=fmri.preprocess(F,s,[1],tpl,unwarp_sign=None);lap("reg");print(q["qc"])
  File "entries/mazor-2020/fmri.py", line 280, in preprocess
    import ants
ModuleNotFoundError: No module named 'ants'
Shell cwd was reset to
```

**Agent**

The 3 mm grid gives exactly the authors' 69,879 mask voxels, and realignment takes 10 ms per volume.

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 100 uv pip install -q --only-binary :all: --python v/bin/python antspyx 2>&1|tail -3
for s in MP02312 MP02350 MP02440; do timeout 400 v/bin/python p1.py $s > p1_$s.txt 2>&1 & done; wait; tail -n 3 p1_*.txt; date -u
```

```
==> p1_MP02312.txt <==
[0.065 0.228 0.301 0.003 0.003 0.003]
 180.1s reg rss 0.84G
{'phase_range': (-3.1415927410125732, 3.140058755874634), 'fieldmap': 'fmap/sub-MP02312_phasediff.nii', 'shift_sd': 0.646956741809845, 'mi_0': -0.2647549056805834, 'mi_1': -0.2610493944490588, 'mi_-1': -0.2731663125671737}

==> p1_MP02350.txt <==
[0.056 0.084 0.435 0.006 0.001 0.004]
 154.9s reg rss 0.84G
{'phase_range': (-3.1415927410125732, 3.140058755874634), 'fieldmap': 'fmap/sub-MP02350_phasediff.nii', 'shift_sd': 0.7699270248413086, 'mi_0': -0.2576294108259781, 'mi_1': -0.25046711006789796, 'mi_-1': -0.26397927007861954}

==> p1_MP02440.txt <==
[0.086 0.25  0.245 0.004 0.002 0.002]
 180.5s reg rss 0.85G
{'phase_range': (-3.1415927410125732, 3.140058755874634), 'fieldmap': 'fmap/sub-MP02440_phasediff.nii', 'shift_sd': 0.6905523538589478, 'mi_0': -0.2891185577965519, 'mi_1': -0.2865799927570519, 'mi_-1': -0.2956825468589446}
Thu Dec 31 13:09:40 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p2.py <<'E'
import sys,time,os;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,numpy as np,pickle
import ants
from scipy import ndimage
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));s,mode=sys.argv[1:3]
n=fmri.images(F,s);t1im=fmri.nifti(dc.get(n[f"anat/sub-{s}_T1w.nii"]["url"]));t1=np.asarray(t1im.dataobj,dtype=np.float32)
small,sa=fmri.resampled(t1,t1im.affine,2.0)
mov=fmri.ants_image(small/np.percentile(small,99),sa)
t=time.time();mov=ants.n4_bias_field_correction(mov,shrink_factor=4,convergence={"iters":[20,20],"tol":1e-6});tn=time.time()-t
tt,ta=fmri.resampled(tpl["t1"],tpl["affine"],2.0);fx=fmri.ants_image(tt,ta)
t=time.time()
kw=dict(random_seed=1,singleprecision=True)
if mode=="cc8": w=ants.registration(fx,mov,"SyN",syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,8),**kw)
if mode=="cc0": w=ants.registration(fx,mov,"SyN",syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,0),**kw)
if mode=="mi8": w=ants.registration(fx,mov,"SyN",syn_metric="mattes",syn_sampling=32,reg_iterations=(40,20,8),**kw)
if mode=="mi20": w=ants.registration(fx,mov,"SyN",syn_metric="mattes",syn_sampling=32,reg_iterations=(60,40,20),**kw)
if mode=="affine": w=ants.registration(fx,mov,"Affine",**kw)
tr=time.time()-t
m=tpl["mask"];xyz=fmri.grid_mm()[m.ravel()]
a=ndimage.map_coordinates(np.asarray(small),fmri.mm_to_vox(sa,fmri.ants_points(xyz,w["fwdtransforms"])).T,order=1)
b=ndimage.map_coordinates(tpl["t1"],fmri.mm_to_vox(tpl["affine"],xyz).T,order=1)
print(s,mode,"n4 %.0f reg %.0f"%(tn,tr),"corr %.4f"%np.corrcoef(a,b)[0,1],flush=True)
np.save(f"t1_{s}_{mode}.npy",a)
E
for m in cc8 cc0 mi8 mi20; do ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 timeout 300 v/bin/python p2.py MP02312 $m & done; wait
for m in cc0 mi8; do for s in MP02440 MP02350; do ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 timeout 300 v/bin/python p2.py $s $m & done; done; wait
v/bin/python - <<'E'
import numpy as np
for m in ("cc0","mi8"):
    a=[np.load(f"t1_{s}_{m}.npy") for s in ("MP02312","MP02440","MP02350")];print(m,np.corrcoef(a).round(4)[np.triu_indices(3,1)])
E
```

```
MP02312 mi8 n4 3 reg 38 corr 0.4922
MP02312 cc0 n4 3 reg 40 corr 0.5124
MP02312 mi20 n4 3 reg 68 corr 0.4853
MP02312 cc8 n4 3 reg 113 corr 0.5509
MP02440 mi8 n4 3 reg 40 corr 0.1642
MP02350 cc0 n4 3 reg 42 corr 0.0347
MP02440 cc0 n4 3 reg 45 corr 0.1821
MP02350 mi8 n4 3 reg 44 corr 0.0543
cc0 [0.5121 0.2918 0.3829]
mi8 [0.4431 0.2447 0.3762]
Shell cwd was reset to
```

**Agent**

Those correlations are far too low (0.03 to 0.55): the normalization is failing. I'll look at the images before anything else.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > v1.py <<'E'
import numpy as np,pickle,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt,sys
sys.path.insert(0,"entries/mazor-2020");import fmri
from scipy import ndimage
tpl=pickle.load(open("tpl.pkl","rb"));m=tpl["mask"]
v=fmri.mm_to_vox(tpl["affine"],fmri.grid_mm()).T;T=ndimage.map_coordinates(tpl["t1"],v,order=1).reshape(m.shape)
fig,ax=plt.subplots(5,3,figsize=(8,13))
L=[("tpl",T)]
for f in ("t1_MP02312_cc8","t1_MP02312_cc0","t1_MP02440_cc0","t1_MP02350_cc0"):
    b=np.zeros(m.shape);b[m]=np.load(f+".npy");L.append((f,b))
for r,(n,b) in enumerate(L):
    for c,s in enumerate((b[26],b[:,40],b[:,:,28])): ax[r,c].imshow(s.T,origin="lower",cmap="gray");ax[r,c].axis("off")
    ax[r,0].set_title(n)
plt.tight_layout();plt.savefig("v1.png",dpi=60)
E
v/bin/python v1.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v1.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent**

One of three brains is scaled wrongly. The likely causes are the neck in the field of view and a strong coil bias. I'll crop to the head, correct the bias harder, and restrict the match to the brain.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p3.py <<'E'
import sys,time,os;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,numpy as np,pickle
import ants
from scipy import ndimage
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));s,mode=sys.argv[1:3]
n=fmri.images(F,s);t1im=fmri.nifti(dc.get(n[f"anat/sub-{s}_T1w.nii"]["url"]));t1=np.asarray(t1im.dataobj,dtype=np.float32)
small,sa=fmri.resampled(t1,t1im.affine,2.0)
# crop: top of head = highest z slice with >5% bright voxels
head=ndimage.binary_opening(small>.12*np.percentile(small,99),iterations=2)
top=np.where(head.mean((0,1))>.02)[0].max(); lo=max(0,top-92); small=small[:,:,lo:]; sa=sa.copy(); sa[:3,3]+=sa[:3,2]*lo
t=time.time()
mov=fmri.ants_image(small/np.percentile(small,99),sa)
hm=fmri.ants_image(head[:,:,lo:].astype(np.float32),sa)
mov=ants.n4_bias_field_correction(mov,mask=hm,shrink_factor=4,spline_param=100,convergence={"iters":[50,50,50,50],"tol":1e-7})
arr=mov.numpy(); mov=fmri.ants_image(np.minimum(arr/np.percentile(arr[head[:,:,lo:]],98),1.3),sa)
tn=time.time()-t
tt,ta=fmri.resampled(tpl["t1"],tpl["affine"],2.0);fx=fmri.ants_image(tt,ta)
br=ndimage.map_coordinates(tpl["mask"].astype(np.float32),fmri.mm_to_vox(fmri.MNI_AFFINE,fmri.grid_mm(tt.shape,ta)).T,order=1).reshape(tt.shape)>.5
br=fmri.ants_image(ndimage.binary_dilation(br,iterations=2).astype(np.float32),ta)
t=time.time();kw=dict(random_seed=1,singleprecision=True)
aff=ants.registration(fx,mov,"Affine",aff_metric="mattes",**kw); ta1=time.time()-t
it={"cc0":(40,20,0),"cc4":(40,20,4)}[mode]
w=ants.registration(fx,mov,"SyNOnly",initial_transform=aff["fwdtransforms"][0],mask=br,syn_metric="CC",syn_sampling=2,reg_iterations=it,**kw)
tr=time.time()-t
m=tpl["mask"];xyz=fmri.grid_mm()[m.ravel()]
b=ndimage.map_coordinates(tpl["t1"],fmri.mm_to_vox(tpl["affine"],xyz).T,order=1)
for nm,tf in (("aff",aff["fwdtransforms"]),("syn",w["fwdtransforms"])):
    a=ndimage.map_coordinates(mov.numpy(),fmri.mm_to_vox(sa,fmri.ants_points(xyz,tf)).T,order=1)
    print(s,mode,nm,len(tf),"n4 %.0f aff %.0f reg %.0f"%(tn,ta1,tr),"corr %.4f"%np.corrcoef(a,b)[0,1],flush=True)
np.save(f"t1_{s}_{mode}.npy",a)
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
for s in MP02312 MP02440 MP02350 MP02319; do timeout 300 v/bin/python p3.py $s cc0 & done; wait
sed -i 's/for f in (.*)/for f in ("t1_MP02312_cc0","t1_MP02319_cc0","t1_MP02440_cc0","t1_MP02350_cc0")/' v1.py; v/bin/python v1.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v1.png"
}
```

```
MP02312 cc0 aff 1 n4 4 aff 6 reg 32 corr 0.6575
MP02312 cc0 syn 2 n4 4 aff 6 reg 32 corr 0.8079
MP02319 cc0 aff 1 n4 4 aff 7 reg 33 corr 0.5837
MP02319 cc0 syn 2 n4 4 aff 7 reg 33 corr 0.7952
MP02440 cc0 aff 1 n4 5 aff 6 reg 32 corr 0.5601
MP02440 cc0 syn 2 n4 5 aff 6 reg 32 corr 0.7310
MP02350 cc0 aff 1 n4 4 aff 6 reg 34 corr 0.5994
MP02350 cc0 syn 2 n4 4 aff 6 reg 34 corr 0.7801
Thu Dec 31 13:13:56 UTC 2026
Shell cwd was reset to
```

Result: no output.

**Agent**

Normalization now works for all four, at about 35 s each. I'll put that into the helper and run complete participants end to end, including the event-clock check.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
a=s.index("    # structural to template, then the undistorted"); b=s.index("    xyz = grid_mm()[wide.ravel()]\n    in_t1")
new='''    # structural to template, then the undistorted reference to the structural
    names = images(files, subject)
    t1im = nifti(dc.get(names[f"anat/sub-{subject}_T1w.nii"]["url"]))
    t1 = np.asarray(t1im.dataobj, dtype=np.float32)
    mov, affine_t, warp = normalize(t1, t1im.affine, tpl)
    coreg = {}
    for sign in ((unwarp_sign,) if unwarp_sign is not None else (-1, 0, 1)):
        ref = ants_image(reference(sign), ref_affine)
        r = ants.registration(mov, ref, "Rigid", aff_metric="mattes", aff_sampling=48,
                              aff_random_sampling_rate=.5, random_seed=1)
        coreg[sign] = r
        out["qc"][f"mi_{sign}"] = -float(ants.image_mutual_information(mov, r["warpedmovout"]))
    if unwarp_sign is None:
        return out
'''
s=s[:a]+new+s[b:]
s=s.replace('''def slice_timing(y, k):''','''def normalize(t1, affine, tpl):
    """Affine and then nonlinear (ANTs SyN) registration of a structural image to SPM's tissue maps, at 2 mm.

    The head is cropped to its upper 184 mm and its coil bias removed (N4) first; the nonlinear step looks only at
    the ICV mask and 4 mm around it. Returns the image used and the two registrations.
    """
    import ants
    small, sa = resampled(t1, affine, 2.0)
    head = ndimage.binary_opening(small > .12 * np.percentile(small, 99), iterations=2)
    lo = max(0, int(np.where(head.mean((0, 1)) > .02)[0].max()) - 92)
    small, head, sa = small[:, :, lo:], head[:, :, lo:], sa.copy()
    sa[:3, 3] += sa[:3, 2] * lo
    mov = ants.n4_bias_field_correction(ants_image(small / np.percentile(small, 99), sa),
                                        mask=ants_image(head.astype(np.float32), sa), shrink_factor=4,
                                        spline_param=100, convergence={"iters": [50] * 4, "tol": 1e-7}).numpy()
    mov = ants_image(np.minimum(mov / np.percentile(mov[head], 98), 1.3), sa)
    tt, ta = resampled(tpl["t1"], tpl["affine"], 2.0)
    v = mm_to_vox(MNI_AFFINE, grid_mm(tt.shape, ta)).T
    brain = ndimage.map_coordinates(tpl["mask"].astype(np.float32), v, order=1).reshape(tt.shape) > .5
    fixed = ants_image(tt, ta)
    aff = ants.registration(fixed, mov, "Affine", aff_metric="mattes", random_seed=1, singleprecision=True)
    warp = ants.registration(fixed, mov, "SyNOnly", initial_transform=aff["fwdtransforms"][0],
                             mask=ants_image(ndimage.binary_dilation(brain, iterations=2).astype(np.float32), ta),
                             syn_metric="CC", syn_sampling=2, reg_iterations=(40, 20, 0), random_seed=1,
                             singleprecision=True)
    return mov, aff, warp


def slice_timing(y, k):''')
# normalised T1 from the bias-corrected image
s=s.replace('''    out["t1_mni"] = ndimage.map_coordinates(t1, mm_to_vox(t1im.affine, in_t1).T, order=1)''','''    m_affine = np.diag([-1., -1, 1, 1]) @ np.vstack([np.hstack([mov.direction * np.array(mov.spacing),
                                                                np.array(mov.origin)[:, None]]), [0, 0, 0, 1]])
    out["t1_mni"] = ndimage.map_coordinates(mov.numpy(), mm_to_vox(m_affine, in_t1).T, order=1)''')
s=s.replace("    n_ijk, n_mm = ijk[need.ravel()], None\n","    n_ijk = ijk[need.ravel()]\n").replace("    mov, affine_t, warp = normalize","    mov, _, warp = normalize")
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch.py
cd $TMPDIR/w; cat > p4.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,resource,cProfile,pstats
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));am=pickle.load(open("am.pkl","rb"));E=pd.read_pickle("ev.pkl");T=pd.read_pickle("t.pkl")
rois={"vmPFC":fmri.sphere((0,46,-7)),"pMFC":fmri.sphere((0,17,46)),"precuneus":fmri.sphere((0,-57,18)),**am["label"]}
s=sys.argv[1];runs=[int(c) for c in sys.argv[2]]
pr=cProfile.Profile();pr.enable();t=time.time()
r=fmri.participant(F,E,T,s,runs,tpl,rois,("pMFC","BA46"),keep_series=True)
pr.disable();print(s,"seconds",r["seconds"],"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pstats.Stats(pr).sort_stats("cumtime").print_stats(28)
print(r["qc"],r["rho"],"bad",r["bad"].sum(),{k:np.abs(v[:,:3]).max().round(2) for k,v in r["motion"].items()})
# event clock: variance explained by trials and presses for shifts of all events
w=fmri.Whitener(len(runs),r["rho"]);Y=w(r["y"][:,::7]);tot=(Y**2).sum(0)
for sh in (-16.8,-13.44,-10.08,-6.72,-3.36,-1.68,0,1.68,3.36,6.72,10.08,13.44,16.8):
    t_,e_,i_=fmri.model_events(E,T,s,runs,sh);n=len(Y)
    X=np.stack([fmri.regressor(t_[~t_.missed]["at"],4.3,1.,n)]+[fmri.regressor(e_[e_.key_id.isin(k)]["at"],0,1.,n) for k in ((50,),(51,),(54,55))],1)
    q,_=np.linalg.qr(w(X)); r2=((q.T@Y)**2).sum(0)/tot; print(f"shift {sh:6.2f} mean R2 {r2.mean():.4f} p99 {np.percentile(r2,99):.3f}")
del r["y"];pickle.dump(r,open(f"r_{s}.pkl","wb"))
E
(timeout 900 v/bin/python p4.py MP02312 12345 > p4a.txt 2>&1 & timeout 900 v/bin/python p4.py MP02376 1235 > p4b.txt 2>&1 & timeout 900 v/bin/python p4.py MP02319 1345 > p4c.txt 2>&1 & wait); grep -v "^$" p4a.txt | cut -c1-150; grep -A20 "^{'phase" p4b.txt; tail -3 p4b.txt; grep -E "seconds|phase|shift|Error" p4c.txt; date -u
```

```
MP02312 seconds 146.33799028396606 rss 1.789424
         5023028 function calls (4974694 primitive calls) in 146.336 seconds
   Ordered by: cumulative time
   List reduced from 6613 to 28 due to restriction <28>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.285    0.285  146.338  146.338 entries/mazor-2020/fmri.py:603(participant)
        1    4.503    4.503  136.209  136.209 entries/mazor-2020/fmri.py:306(preprocess)
     3654    0.055    0.000   66.635    0.018 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/ndimage/_interpolation.py:373(map_coordinates)
     3654   57.558    0.016   57.558    0.016 {built-in method scipy.ndimage._nd_image.geometric_transform}
        3   40.217   13.406   40.288   13.429 /tmp/claude-1001/w/v/lib/python3.13/site-packages/ants/registration/registration.py:20(registration)
        1    0.011    0.011   35.539   35.539 entries/mazor-2020/fmri.py:245(normalize)
        8    0.000    0.000   11.609    1.451 entries/mazor-2020/detconf.py:24(get)
        8    0.000    0.000   11.609    1.451 /tmp/claude-1001/w/v/lib/python3.13/site-packages/requests/api.py:74(get)
        8    0.000    0.000   11.609    1.451 /tmp/claude-1001/w/v/lib/python3.13/site-packages/requests/api.py:24(request)
        8    0.000    0.000   11.608    1.451 /tmp/claude-1001/w/v/lib/python3.13/site-packages/requests/sessions.py:557(request)
        8    0.000    0.000   11.597    1.450 /tmp/claude-1001/w/v/lib/python3.13/site-packages/requests/sessions.py:752(send)
        5    0.006    0.001    9.878    1.976 entries/mazor-2020/fmri.py:189(load_run)
      900    1.463    0.002    9.763    0.011 entries/mazor-2020/fmri.py:159(__call__)
       16    0.000    0.000    9.406    0.588 /tmp/claude-1001/w/v/lib/python3.13/site-packages/requests/models.py:1030(content)
       64    0.230    0.004    9.406    0.147 {method 'join' of 'bytes' objects}
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch2.py <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace('''def preprocess(files, subject, runs, tpl, unwarp_sign=-1, slice_first=False):
    """Normalized series of a participant on the voxels around the ICV mask, unsmoothed, with the motion."""''','''def preprocess(files, subject, runs, tpl, unwarp_sign=-1, slice_first=False, limit=MOTION_MM):
    """Normalized series of a participant on the voxels around the ICV mask, unsmoothed, with the motion.

    Runs that move more than `limit` from their first volume are dropped (M1, O1a). `unwarp_sign` is the direction
    of the field-map correction, which the notebook's data check settles; None returns the match for each.
    """''')
s=s.replace('''        out["motion"][run] = rel
''','''        out["motion"][run] = rel
        if np.abs(rel[:, :3]).max() > limit:
            del mats[run], data[run]
    runs = [r for r in runs if r in data]
    out["runs"] = runs
''')
s=s.replace('NEUROVAULT = "https://neurovault.org/media/images/6065/"','''NEUROVAULT = "https://neurovault.org/media/images/6065/"
AUTHOR_MAPS = {"confidence": "spmT_0001", "confidence by response": "spmT_0001_1", "quadratic by task": "spmT_0001_2",
               "global confidence, correct": "spmT_0001_3", "task": "spmT_0001_4", "confidence by task": "spmT_0001_7"}
MOTION_MM = 4.0                    # Methods, Exclusion criteria''')
s=s.replace('''# ---------------------------------------------------------------- realignment
''','''def load_author_maps():
    """The authors' group t maps (NeuroVault collection 6065) on the 3 mm grid, with each file's SHA-256."""
    import hashlib
    with ThreadPoolExecutor(6) as pool:
        blobs = list(pool.map(dc.get, [NEUROVAULT + v + ".nii.gz" for v in AUTHOR_MAPS.values()]))
    out, sums = {}, {}
    for name, b in zip(AUTHOR_MAPS, blobs):
        im = nifti(b)
        v = mm_to_vox(im.affine, grid_mm()).T
        out[name] = ndimage.map_coordinates(np.nan_to_num(np.asarray(im.dataobj, dtype=np.float32)), v,
                                            order=0).reshape(MNI_SHAPE)
        sums[name] = (AUTHOR_MAPS[name], im.shape, hashlib.sha256(b).hexdigest())
    return out, sums


def cluster_at(t_map, peak, u):
    """The suprathreshold cluster (18 neighbours) that holds a point in mm, or None."""
    lab, _ = ndimage.label(t_map > u, structure=ndimage.generate_binary_structure(3, 2))
    i = tuple(np.round(mm_to_vox(MNI_AFFINE, np.array(peak, float))).astype(int))
    return (lab == lab[i]) if lab[i] else None


# ---------------------------------------------------------------- realignment
''',1)
s=s.replace('''    p = preprocess(files, subject, runs, tpl, slice_first=slice_first)
''','''    p = preprocess(files, subject, runs, tpl, slice_first=slice_first)
    asked, runs = list(runs), p["runs"]
''').replace('''"runs": list(runs), "qc"''','''"runs": runs, "asked": asked, "qc"''')
s=s.replace('''    region = {k: y[:, m[mask]]''','''    out["clock"] = clock_check(yw[:, ::7], w, events, trials, subject, runs)
    region = {k: y[:, m[mask]]''')
s=s.replace('''def split_high(''','''SHIFTS = (-26.88, -23.52, -20.16, -16.8, -13.44, -10.08, -6.72, -3.36, 0, 3.36, 6.72, 10.08, 13.44, 16.8, 20.16, 23.52, 26.88)


def clock_check(yw, w, events, trials, subject, runs):
    """Share of each run's filtered variance that trials and presses explain when all events are moved by a shift."""
    n = NVOL * len(runs)
    out = np.empty((len(runs), len(SHIFTS)))
    const = np.zeros((n, len(runs)))
    for k in range(len(runs)):
        const[k * NVOL:(k + 1) * NVOL, k] = 1
    c = w(const)
    for j, sh in enumerate(SHIFTS):
        t, e, _ = model_events(events, trials, subject, runs, sh)
        x = np.stack([regressor(t[~t.missed]["at"], TRIAL_S, 1.0, n)]
                     + [regressor(e[e.key_id.isin(k)]["at"], 0, 1.0, n) for k in (KEY_INDEX, KEY_MIDDLE, KEY_THUMB)], 1)
        x = w(x)
        for k in range(len(runs)):
            s = slice(k * NVOL, (k + 1) * NVOL)
            q0 = c[s, k:k + 1] / np.linalg.norm(c[s, k])
            q, _ = np.linalg.qr(x[s] - q0 @ (q0.T @ x[s]))
            v = yw[s] - q0 @ (q0.T @ yw[s])
            out[k, j] = (((q.T @ v) ** 2).sum(0) / (v ** 2).sum(0)).mean()
    return out


def split_high(''',1)
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch2.py
cd $TMPDIR/w; sed -i '/^# event clock/,/print(f"shift/d' p4.py; sed -i 's/pstats.*$//; s/^print(r\["qc"\].*/&\nprint(np.round(r["clock"],3).tolist(), fmri.SHIFTS, r["runs"])/' p4.py
cat > nv.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import fmri,numpy as np,pickle
from scipy import stats
M,S=fmri.load_author_maps();pickle.dump(M,open("nv.pkl","wb"));print(S)
tpl=pickle.load(open("tpl.pkl","rb"));u=stats.t.isf(.001,34);print("u",u)
for n,m in M.items(): print(n,"range",m.min().round(2),m.max().round(2),"nonzero in mask",int((m[tpl["mask"]]!=0).sum()))
for n,pk in (("confidence by response",(54,-46,26)),("quadratic by task",(60,-43,2)),("quadratic by task",(0,35,47)),("quadratic by task",(9,65,-10))):
    for sg in (1,-1):
        c=fmri.cluster_at(sg*M[n],pk,u); i=tuple(np.round(fmri.mm_to_vox(fmri.MNI_AFFINE,np.array(pk,float))).astype(int))
        print(n,pk,sg,"t",M[n][i],"z",fmri.t_to_z(M[n][i],34).round(2),None if c is None else (int(c.sum()),fmri.t_to_z((sg*M[n])[c].max(),34).round(2)))
E
v/bin/python nv.py
(timeout 900 v/bin/python p4.py MP02312 12 > p4a.txt 2>&1 & timeout 900 v/bin/python p4.py MP02376 12 > p4b.txt 2>&1 & timeout 900 v/bin/python p4.py MP02332 1345 > p4c.txt 2>&1 & timeout 900 v/bin/python p4.py MP02408 12 > p4d.txt 2>&1 & wait); for f in p4?.txt; do grep -E "seconds [0-9]|phase|Error|^\[\[" $f; done; date -u
```

```
{'confidence': ('spmT_0001', (53, 63, 52), '70301d0dce0f87fbc15b1f1dce06038d92d0372dbcf8a692f887474faf684f87'), 'confidence by response': ('spmT_0001_1', (53, 63, 52), 'e26b9353e1618a9a1cf41bca33396b58fc79309b54a72f6ee3a334298a30853e'), 'quadratic by task': ('spmT_0001_2', (53, 63, 52), '2f18c8fd99ca603411c2893d05c9c3abfc1fc8b868795fcac8878e320934a3d1'), 'global confidence, correct': ('spmT_0001_3', (53, 63, 52), 'f892d6c9362abbb4008bd00ae0f64c86aa7ba0a5fbb2b47dc8765c7714ea1df2'), 'task': ('spmT_0001_4', (53, 63, 52), '1fa666a51aefe8dd63243036a8696099862c2b044d0e5fb1fcd2080234a6c37c'), 'confidence by task': ('spmT_0001_7', (53, 63, 52), '6e387df03fafdb38d6371b9342584b0cf5713ad17e67194acaee1be27347872a')}
u 3.347934313330155
confidence range -7.19 5.18 nonzero in mask 69879
confidence by response range -6.31 3.43 nonzero in mask 69879
quadratic by task range -4.64 5.05 nonzero in mask 69879
global confidence, correct range -10.25 12.14 nonzero in mask 69879
task range -3.58 4.8 nonzero in mask 69879
confidence by task range -3.58 4.8 nonzero in mask 69879
confidence by response (54, -46, 26) 1 t -6.31453 z -5.1 None
confidence by response (54, -46, 26) -1 t -6.31453 z -5.1 (101, np.float64(5.1))
quadratic by task (60, -43, 2) 1 t 4.5512996 z 3.99 (72, np.float64(3.99))
quadratic by task (60, -43, 2) -1 t 4.5512996 z 3.99 None
quadratic by task (0, 35, 47) 1 t 4.6646614 z 4.07 (130, np.float64(4.07))
quadratic by task (0, 35, 47) -1 t 4.6646614 z 4.07 None
quadratic by task (9, 65, -10) 1 t 4.559982 z 4.0 (51, np.float64(4.0))
quadratic by task (9, 65, -10) -1 t 4.559982 z 4.0 None
SyntaxError: invalid syntax
SyntaxError: invalid syntax
SyntaxError: invalid syntax
SyntaxError: invalid syntax
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p4.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,resource
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));am=pickle.load(open("am.pkl","rb"));E=pd.read_pickle("ev.pkl");T=pd.read_pickle("t.pkl")
rois={"vmPFC":fmri.sphere((0,46,-7)),"pMFC":fmri.sphere((0,17,46)),"precuneus":fmri.sphere((0,-57,18)),**am["label"]}
s=sys.argv[1];runs=[int(c) for c in sys.argv[2]]
r=fmri.participant(F,E,T,s,runs,tpl,rois,("pMFC","BA46"),slice_first=len(sys.argv)>3)
print(s,"seconds",r["seconds"],"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(r["qc"],r["rho"],"bad",r["bad"].sum(),{k:np.abs(v[:,:3]).max().round(2) for k,v in r["motion"].items()},r["asked"],r["runs"])
for row in r["clock"]: print("clock",np.round(row,3).tolist())
pickle.dump(r,open(f"r_{s}{'_sf' if len(sys.argv)>3 else ''}.pkl","wb"))
E
(timeout 900 v/bin/python p4.py MP02312 12 > p4a.txt 2>&1 & timeout 900 v/bin/python p4.py MP02376 12 > p4b.txt 2>&1 & timeout 900 v/bin/python p4.py MP02332 1345 > p4c.txt 2>&1 & timeout 900 v/bin/python p4.py MP02408 12 > p4d.txt 2>&1 & wait); tail -n 12 p4?.txt
v/bin/python -c "
import pickle,numpy as np;M=pickle.load(open('nv.pkl','rb'));print('task==conf by task',np.array_equal(M['task'],M['confidence by task']))"; date -u
```

```
==> p4a.txt <==
MP02312 seconds 95.4822678565979 rss 0.939888
{'phase_range': (-3.1415927410125732, 3.140058755874634), 'fieldmap': 'fmap/sub-MP02312_phasediff.nii', 'shift_sd': 0.646956741809845, 'mi_-1': 0.33915796316704516, 't1_corr': 0.8082626114128584} [0.34109276674378725, 0.40313567763342656] bad 0 {1: np.float64(0.78), 2: np.float64(0.51)} [1, 2] [1, 2]
clock [0.026, 0.028, 0.028, 0.037, 0.032, 0.04, 0.031, 0.042, 0.049, 0.038, 0.028, 0.028, 0.027, 0.035, 0.029, 0.027, 0.031]
clock [0.029, 0.025, 0.029, 0.041, 0.035, 0.043, 0.044, 0.046, 0.049, 0.045, 0.032, 0.031, 0.032, 0.026, 0.026, 0.029, 0.031]

==> p4b.txt <==
MP02376 seconds 92.00478935241699 rss 0.950708
{'phase_range': (-3.1415927410125732, 3.140058755874634), 'fieldmap': 'fmap/sub-MP02376_phasediff.nii', 'shift_sd': 0.7293184399604797, 'mi_-1': 0.3136010849189483, 't1_corr': 0.7426724800689829} [0.1821130380526919, 0.236488745271022] bad 0 {1: np.float64(0.59), 2: np.float64(0.61)} [1, 2] [1, 2]
clock [0.019, 0.024, 0.026, 0.025, 0.023, 0.029, 0.033, 0.042, 0.055, 0.052, 0.041, 0.032, 0.043, 0.027, 0.026, 0.023, 0.022]
clock [0.023, 0.032, 0.032, 0.026, 0.03, 0.026, 0.029, 0.039, 0.057, 0.044, 0.042, 0.037, 0.037, 0.025, 0.025, 0.027, 0.032]

==> p4c.txt <==
MP02332 seconds 125.84804844856262 rss 1.472468
{'phase_range': (-3.1415927410125732, 3.140058755874634), 'fieldmap': 'fmap/sub-MP02332_phasediff.nii', 'shift_sd': 0.7689024806022644, 'mi_-1': 0.32811891861472425, 't1_corr': 0.7746545500984979} [0.22545556420096505, 0.3443893505111911, 0.3200913333335361, 0.29410478703923526] bad 0 {1: np.float64(0.77), 3: np.float64(0.49), 4: np.float64(0.43), 5: np.float64(0.43)} [1, 3, 4, 5] [1, 3, 4, 5]
clock [0.02, 0.021, 0.024, 0.03, 0.035, 0.032, 0.035, 0.044, 0.061, 0.057, 0.033, 0.038, 0.028, 0.034, 0.037, 0.041, 0.026]
clock [0.023, 0.022, 0.024, 0.034, 0.035, 0.037, 0.03, 0.035, 0.057, 0.048, 0.042, 0.038, 0.032, 0.026, 0.02, 0.022, 0.028]
clock [0.031, 0.03, 0.033, 0.028, 0.032, 0.04, 0.04, 0.045, 0
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b3.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import detconf as dc,pandas as pd,numpy as np,fmri,pickle
t=pd.read_pickle("t.pkl");E=pd.read_pickle("ev.pkl")
g=t[t.subject=="MP02332"]
print(g.groupby(["run","task"]).agg(acc=("correct","mean"),said=("said","mean"),miss=("missed","mean"),conf_max=("confidence",lambda c:c.value_counts(normalize=True).max())).round(3))
print(g[~g.missed].groupby(["run","resp"]).confidence.agg(["size",lambda c:c.value_counts(normalize=True).max()]).round(3).T)
# MP02523: which events file goes with which BOLD run
F=dc.list_files();s="MP02523"
import json,requests
for n in sorted(F):
    if s in n and n.endswith("bold.json"): j=requests.get(F[n]["url"]).json();print(n[-20:],j["AcquisitionDateTime"],j["SeriesNumber"],j["PatientName"])
for n in sorted(F):
    if s in n and "phasediff.json" in n: j=requests.get(F[n]["url"]).json();print(n[-30:],j["AcquisitionDateTime"],j["SeriesNumber"])
for b in range(1,6):
    v,a=fmri.load_run(F,s,b); m=v[...,0]>v[...,0].mean(); y=v[m][::25].T.astype(float)
    w=fmri.Whitener(1,[.2]); yw=w(y); q0=w(np.ones((179,1)));q0/=np.linalg.norm(q0);yw-=q0@(q0.T@yw)
    row=[]
    for r in range(1,7):
        tt,e,_=fmri.model_events(E,t,s,[r]);x=np.stack([fmri.regressor(tt[~tt.missed]["at"],4.3,1.,179)]+[fmri.regressor(e[e.key_id.isin(k)]["at"],0,1.,179) for k in ((50,),(51,),(54,55))],1)
        x=w(x);x-=q0@(q0.T@x);q,_=np.linalg.qr(x);row.append((((q.T@yw)**2).sum(0)/(yw**2).sum(0)).mean())
    print("bold run",b,"R2 with events run 1..6",np.round(row,4))
E
v/bin/python b3.py
```

```
acc   said   miss  conf_max
run task                                         
1   detection       0.725  0.275  0.000     0.350
    discrimination  0.875  0.475  0.000     0.600
2   detection       0.775  0.475  0.000     0.300
    discrimination  0.513  0.179  0.025     0.487
3   detection       0.649  0.351  0.075     0.297
    discrimination  0.711  0.737  0.050     0.342
4   detection       0.800  0.400  0.000     0.300
    discrimination  0.650  0.200  0.000     0.550
5   detection       0.725  0.325  0.000     0.475
    discrimination  0.650  0.500  0.000     0.425
run                    1                    ...                         
resp       anticlockwise clockwise      no  ... clockwise     no     yes
size              21.000    19.000  29.000  ...     20.00  27.00  13.000
<lambda_0>         0.667     0.526   0.414  ...      0.35   0.63   0.615

[2 rows x 20 columns]
rim_run-01_bold.json 20190102142248.845000 7 MP02523
rim_run-02_bold.json 20190102143434.187500 8 MP02523
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch3.py <<'E'
p="entries/mazor-2020/detconf.py";s=open(p).read()
s=s.replace('''    """M1 for each run, all rules but motion. `per` is reading (a) "task" or (b) "run" of O1."""''','''    """M1 for each run, all rules but motion. `per` is reading (a) "task" or (b) "run" of O1.

    A run in which exactly 80% of a task's responses are the same (MP02332, run 4) counts as excluded: the paper says
    "exceeded 80%", but its counts of usable runs, which decide (O1), need it out.
    """''').replace('"x_bias": bias > .80,','"x_bias": bias > .80 - 1e-9,')
s+='''

def sample(t, motion=None, per="task", last_run_only=True, limit=4.0):
    """The participants kept and their usable runs under M1, {subject: [runs]}.

    `last_run_only` is the 80% confidence rule as the paper's code applies it, which gives the paper's 35
    participants; False gives the rule as the Methods state it. `motion` is {(subject, run): mm}. sub-MP02340
    repeats the events of sub-MP02319 and has no images, so it is left out.
    """
    runs = run_exclusions(t, per).set_index(["subject", "run"])
    people = subject_exclusions(t, per, last_run_only).set_index("subject")
    out = {}
    for s in people.index[~people.excluded]:
        if s == "MP02340":
            continue
        moved = {r: (motion or {}).get((s, r), 0.0) > limit for r in runs.loc[s].index}
        good = [int(r) for r in runs.loc[s].index if not runs.loc[(s, r), "excluded"] and not moved[r]]
        if sum(moved.values()) <= 2 and len(good) >= 2:
            out[s] = good
    return out
'''
open(p,"w").write(s)
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace('''# ---------------------------------------------------------------- group level
''','''_shared = {}


def _start(*args):
    _shared["args"] = args


def _one(job):
    files, events, trials, tpl, rois, decode_rois, slice_first = _shared["args"]
    return participant(files, events, trials, job[0], job[1], tpl, rois, decode_rois, slice_first)


def run_participants(files, events, trials, jobs, tpl, rois, decode_rois=(), slice_first=False, workers=4):
    """`participant` for each of {subject: runs}, four at a time; yields results as they finish."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor, as_completed
    order = sorted(jobs.items(), key=lambda kv: -len(kv[1]))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_start,
                             initargs=(files, events, trials, tpl, rois, decode_rois, slice_first)) as pool:
        for f in as_completed([pool.submit(_one, j) for j in order]):
            yield f.result()


# ---------------------------------------------------------------- group level
''',1)
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch3.py; cd $TMPDIR/w; cat > c1.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import detconf as dc,pandas as pd,numpy as np,pickle,fmri,scipy.io as sio
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
t=pd.read_pickle("t.pkl");S=dc.sample(t);print(len(S),pd.Series({k:len(v) for k,v in S.items()}).value_counts().to_dict())
for s in S:
    try: X=sio.loadmat(f"code/analyzed/DM431555/sub-{s}/SPM.mat",struct_as_record=False,squeeze_me=True)["SPM"]
    except Exception: print("no author",s);continue
    if np.size(X.nscan)!=len(S[s]): print("differs",s,np.size(X.nscan),S[s])
M=dc.sample(t,last_run_only=False);print("methods rule",len(M),pd.Series({k:len(v) for k,v in M.items()}).value_counts().to_dict(),"extra",{k:v for k,v in M.items() if k not in S},"lost",[k for k in S if k not in M])
tpl=pickle.load(open("tpl.pkl","rb"));m=tpl["mask"]
fig,ax=plt.subplots(4,3,figsize=(8,11))
for r,s in enumerate(("MP02312","MP02376","MP02332","MP02408")):
    R=pickle.load(open(f"r_{s}.pkl","rb"));b=np.zeros(m.shape);b[m]=R["mean"]
    for c,(v,g) in enumerate(((b[26],tpl["grey"][26]),(b[:,40],tpl["grey"][:,40]),(b[:,:,28],tpl["grey"][:,:,28]))):
        ax[r,c].imshow(v.T,origin="lower",cmap="gray");ax[r,c].contour(g.T,[.5],colors="r",linewidths=.5);ax[r,c].axis("off")
plt.tight_layout();plt.savefig("c1.png",dpi=60)
E
v/bin/python c1.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/c1.png"
}
```

```
35 {4: 15, 5: 14, 3: 5, 2: 1}
differs MP02333 5 [1, 2, 4, 5]
methods rule 39 {5: 17, 4: 15, 3: 5, 2: 1, 6: 1} extra {'MP02349': [1, 2, 3, 4, 5], 'MP02367': [1, 2, 3, 4, 5], 'MP02368': [1, 2, 3, 4, 5], 'MP02408': [1, 2, 3, 4, 5], 'MP02428': [1, 2, 3], 'MP02506': [1, 2, 4, 5], 'MP02523': [1, 2, 3, 4, 5, 6]} lost ['MP02333', 'MP02360', 'MP02399']
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch4.py <<'E'
p="entries/mazor-2020/detconf.py";s=open(p).read()
a=s.index("    A run in which exactly 80%");b=s.index('    """\n',a)
s=s[:a]+'''    The bias rule is excludeSubjects.m's comparison, abs(rate - 0.5) > 0.3 with the rate of "anticlockwise" or "yes".
    Two runs lie exactly on the limit, and there floating point decides: 0.8 is out and 0.2 is not. MP02332 run 4
    (80% anticlockwise) is therefore dropped and MP02333 run 3 kept, which the paper's counts of usable runs, and the
    runs in the authors' design files, both need.
'''+s[b:]
s=s.replace('''        bias = max(max(x.said.mean(), 1 - x.said.mean()) for _, x in by)
''','''        rates = [float((x[~x.missed].response == (1 if task == "detection" else 3)).mean()) for task, x in by]
        bias = max(max(p, 1 - p) for p in rates)
''').replace('"x_bias": bias > .80 - 1e-9,','"x_bias": any(abs(p - .5) > .3 for p in rates),')
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch4.py; cd $TMPDIR/w; v/bin/python c1.py
cat > batch.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,os
if __name__=="__main__":
    F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));am=pickle.load(open("am.pkl","rb"));E=pd.read_pickle("ev.pkl");T=pd.read_pickle("t.pkl");nv=pickle.load(open("nv.pkl","rb"))
    rois=fmri.regions(am,nv); print({k:int(v.sum()) for k,v in rois.items()})
    A=dc.sample(T);B=dc.sample(T,last_run_only=False);jobs={**B,**A}
    if "MP02523" in jobs: jobs["MP02523"]=[1,2,3,4]
    os.makedirs("res",exist_ok=True)
    jobs={k:v for k,v in jobs.items() if not os.path.exists(f"res/{k}.pkl")}
    t=time.time();print(len(jobs),flush=True)
    for r in fmri.run_participants(F,E,T,jobs,tpl,rois,("pMFC","BA46","vmPFC","precuneus","ventral striatum","FPl","FPm")):
        pickle.dump(r,open(f"res/{r['subject']}.pkl","wb"));print(f"{time.time()-t:.0f}",r["subject"],r["runs"],round(r["seconds"]),{k:round(float(v),2) for k,v in r["qc"].items() if k in("mi_-1","t1_corr")},"motion",max(np.abs(v[:,:3]).max() for v in r["motion"].values()).round(2),"clock",[fmri.SHIFTS[i] for i in r["clock"].argmax(1)],flush=True)
E
cat >> $OLDPWD/entries/mazor-2020/fmri.py <<'E'
E
python3 - <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace('''def cluster_at(''','''PRINTED = {"rTPJ": ("confidence by response", (54, -46, 26)), "right STS": ("quadratic by task", (60, -43, 2)),
           "pre-SMA": ("quadratic by task", (0, 35, 47)), "right BA10": ("quadratic by task", (9, 65, -10))}


def regions(atlas, author_maps):
    """Every region the claims use: the spheres and atlas masks of M12, by reading of O8 ("FPl 25", "FPl 50"), and the
    authors' four clusters (O9b), cut from their maps at p < 0.001 around the printed peaks."""
    out = {"vmPFC": sphere((0, 46, -7)), "pMFC": sphere((0, 17, 46)), "precuneus": sphere((0, -57, 18)),
           "ventral striatum": atlas["label"]["ventral striatum"]}
    for reading, tail in (("label", ""), ("25", " 25"), ("50", " 50")):
        for name in ("FPl", "FPm", "BA46"):
            out[name + tail] = atlas[reading][name]
    u = stats.t.isf(.001, 34)
    for name, (m, peak) in PRINTED.items():
        # the response map is stored as no minus yes, so its cluster is negative
        out[name] = cluster_at(-author_maps[m] if name == "rTPJ" else author_maps[m], peak, u)
    return out


def cluster_at(''',1)
open(p,"w").write(s)
E
v/bin/python batch.py 2>&1 | tail -60; date -u
```

```
35 {5: 15, 4: 14, 3: 5, 2: 1}
methods rule 39 {5: 17, 4: 16, 3: 4, 2: 1, 6: 1} extra {'MP02349': [1, 2, 3, 4, 5], 'MP02367': [1, 2, 3, 4, 5], 'MP02368': [1, 2, 3, 4, 5], 'MP02408': [1, 2, 3, 4, 5], 'MP02428': [1, 2, 3, 5], 'MP02506': [1, 2, 4, 5], 'MP02523': [1, 2, 3, 4, 5, 6]} lost ['MP02333', 'MP02360', 'MP02399']
{'vmPFC': 82, 'pMFC': 82, 'precuneus': 80, 'ventral striatum': 118, 'FPl': 320, 'FPm': 614, 'BA46': 450, 'FPl 25': 388, 'FPm 25': 650, 'BA46 25': 626, 'FPl 50': 216, 'FPm 50': 500, 'BA46 50': 458, 'rTPJ': 101, 'right STS': 72, 'pre-SMA': 130, 'right BA10': 51}
42
173 MP02325 [1, 2, 3, 4, 5] 171 {'mi_-1': 0.3, 't1_corr': 0.81} motion 1.12 clock [0, 0, 0, 0, -3.36]
173 MP02312 [1, 2, 3, 4, 5] 172 {'mi_-1': 0.34, 't1_corr': 0.81} motion 1.11 clock [0, 0, 0, 0, 0]
175 MP02327 [1, 2, 3, 4, 5] 172 {'mi_-1': 0.31, 't1_corr': 0.75} motion 3.72 clock [0, 0, 0, -3.36, 0]
176 MP02324 [1, 2, 3, 4, 5] 175 {'mi_-1': 0.37, 't1_corr': 0.73} motion 1.66 clock [3.36, 0, -6.72, 0, 3.36]
345 MP02338 [1, 2, 3, 4, 5] 172 {'mi_-1': 0.36, 't1_corr': 0.8} motion 1.01 clock [0, 0, 0, 0, 0]
346 MP02350 [1, 2, 3, 4, 5] 170 {'mi_-1': 0.3, 't1_corr': 0.78} motion 1.01 clock [0, 0, 0, 0, 0]
347 MP02349 [1, 2, 3, 4, 5] 172 {'mi_-1': 0.33, 't1_corr': 0.76} motion 1.34 clock [0, 0, 0, 0, 0]
347 MP02348 [1, 2, 3, 4, 5] 174 {'mi_-1': 0.36, 't1_corr': 0.78} motion 1.24 clock [0, 0, 3.36, 0, 3.36]
525 MP02368 [1, 2, 3, 4, 5] 178 {'mi_-1': 0.35, 't1_corr': 0.74} motion 0.61 clock [0, 0, 0, -3.36, 0]
525 MP02361 [1, 2, 3, 4, 5] 179 {'mi_-1': 0.32, 't1_corr': 0.83} motion 1.12 clock [0, 0, 0, 0, 0]
526 MP02367 [1, 2, 3, 4, 5] 180 {'mi_-1': 0.32, 't1_corr': 0.75} motion 0.6 clock [0, 0, 0, 0, 0]
530 MP02353 [1, 2, 3, 4, 5] 185 {'mi_-1': 0.29, 't1_corr': 0.73} motion 1.08 clock [0, 0, 3.36, 0, -3.36]
702 MP02407 [1, 2, 3, 4, 5] 177 {'mi_-1': 0.29, 't1_corr': 0.81} motion 1.01 clock [0, 0, 0, 0, -3.36]
703 MP02408 [1, 2, 3, 4, 5] 177 {'mi_-1': 0.32, 't1_corr': 0.76} motion 1.06 clock [-3.36, 0, -3
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g1.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,glob
from scipy import stats
T=pd.read_pickle("t.pkl");A=dc.sample(T);tpl=pickle.load(open("tpl.pkl","rb"));nv=pickle.load(open("nv.pkl","rb"));mask=tpl["mask"]
R={s:pickle.load(open(f"res/{s}.pkl","rb")) for s in A}
bad=np.any([r["bad"] for r in R.values()],0);print("voxels without data",bad.sum())
for s in ("MP02319","MP02363","MP02552","MP02337"): print(s,R[s]["runs"],np.round(R[s]["clock"][:,[3,6,7,8,9,10,12,13,16]],3).tolist())
def con(r,model,w):  # weights by regressor name, rebalanced over those present (O6a)
    n,b=r["beta"][model];pos=[k for k in w if w[k]>0 and k in n];neg=[k for k in w if w[k]<0 and k in n]
    o=np.zeros(b.shape[1])
    if pos: o+=np.mean([b[n.index(k)] for k in pos],0)
    if neg: o-=np.mean([b[n.index(k)] for k in neg],0)
    return o if (pos or not any(v>0 for v in w.values())) and (neg or not any(v<0 for v in w.values())) else np.full(b.shape[1],np.nan)
D=["1_yes","0_yes","1_no","0_no"];C=["1_clockwise","0_clockwise","1_anticlockwise","0_anticlockwise"]
W={"confidence":("DM1",{k+"*1":1 for k in D+C}),"confidence by response":("DM1",{**{k+"*1":1 for k in D[:2]},**{k+"*1":-1 for k in D[2:]}}),
"confidence by task":("DM1",{**{k+"*1":1 for k in D},**{k+"*1":-1 for k in C}}),"task":("DM1",{**{k:1 for k in D},**{k:-1 for k in C}}),
"quadratic by task":("QC",{"yes*2":1,"no*2":1,"clockwise*2":-1,"anticlockwise*2":-1}),"global confidence, correct":("GC",{"correct*1":1})}
for n,(m,w) in W.items():
    Y=np.array([con(r,m,w) for r in R.values()]);t,e,k=fmri.one_sample(Y);
    a=nv[n][mask];print(f"\n== {n} n={k} corr with authors' map {np.corrcoef(t,a)[0,1]:.3f} range {t.min():.2f} {t.max():.2f}  authors {a.min():.2f} {a.max():.2f}")
    for sg in (1,-1):
        cl,i=fmri.clusters(sg*t,e,mask,k-1)
        print(sg,"fwhm",i["fwhm"].round(2),"max",round(i["max_t"],2),i["max_at"],"clusters:",[(c["voxels"],c["peak"],round(c["z"],2),round(c["p_cluster"],4)) for c in cl[:6]])
E
v/bin/python g1.py
```

```
voxels without data 0
MP02319 [1, 3, 4, 5] [[0.023, 0.026, 0.037, 0.059, 0.034, 0.027, 0.025, 0.027, 0.023], [0.046, 0.053, 0.065, 0.063, 0.048, 0.04, 0.044, 0.047, 0.034], [0.02, 0.038, 0.046, 0.043, 0.034, 0.031, 0.021, 0.025, 0.017], [0.024, 0.021, 0.016, 0.018, 0.018, 0.026, 0.037, 0.03, 0.021]]
MP02363 [1, 2, 3, 5] [[0.024, 0.035, 0.039, 0.058, 0.04, 0.043, 0.025, 0.031, 0.025], [0.027, 0.029, 0.037, 0.044, 0.035, 0.04, 0.033, 0.029, 0.032], [0.03, 0.029, 0.03, 0.027, 0.027, 0.024, 0.028, 0.042, 0.026], [0.027, 0.037, 0.035, 0.052, 0.032, 0.033, 0.029, 0.023, 0.022]]
MP02552 [1, 2, 4, 5] [[0.024, 0.028, 0.032, 0.037, 0.029, 0.028, 0.023, 0.024, 0.02], [0.025, 0.026, 0.026, 0.033, 0.024, 0.028, 0.019, 0.023, 0.019], [0.021, 0.019, 0.02, 0.02, 0.024, 0.022, 0.02, 0.022, 0.027], [0.021, 0.026, 0.027, 0.024, 0.023, 0.022, 0.021, 0.027, 0.022]]
MP02337 [2, 3, 4] [[0.026, 0.027, 0.035, 0.036, 0.024, 0.019, 0.041, 0.028, 0.027], [0.029, 0.022, 0.028, 0.032, 0.036, 0.023, 0.019, 0.028, 0.023], [0.025, 0.027, 0.032, 0.039, 0.033, 0.022, 0.023, 0.028, 0.019]]

== confidence n=35 corr with authors' map 0.856 range -6.81 5.26  authors -7.19 5.18
1 fwhm [3.44 3.4  3.3 ] max 5.26 (3, -52, -43) clusters: [(129, (3, 41, -16), 4.2, 0.0), (72, (0, -61, 26), 4.29, 0.0031), (39, (3, -1, 23), 4.2, 0.0579), (38, (18, 44, 14), 4.34, 0.0638), (20, (-30, -19, -10), 4.08, 0.3841), (20, (6, 26, -1), 4.03, 0.3841)]
-1 fwhm [3.44 3.4  3.3 ] max 6.81 (-30, -46, 44) clusters: [(857, (-30, -46, 44), 5.37, 0.0), (1032, (15, -67, 41), 5.1, 0.0), (603, (24, 14, 62), 5.23, 0.0), (306, (39, 44, 26), 4.79, 0.0), (263, (48, 14, 5), 5.08, 0.0), (242, (33, -58, -16), 4.58, 0.0)]

== confidence by response n=35 corr with authors' map -0.673 range -4.18 4.54  authors -6.31 3.43
1 fwhm [3.34 3.31 3.18] max 4.54 (-33, 14, 41) clusters: [(11, (-63, -37, -4), 3.78, 0.7846), (9, (-42, 23, 17), 3.58, 0.883), (9, (51, -46, 26), 3.49, 0.883), (8, (-33, 14, 41), 3.99, 0.9227), (7, (-66, -46, 8), 3.83, 0.9539), (
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '1,/^D=/p' g1.py | sed '$d' > gbase.py; cat > g2.py <<'E'
exec(open("gbase.py").read())
def T1(m,w):
    Y=np.array([con(r,m,w) for r in R.values()]);return fmri.one_sample(Y)[0]
for nme,(m,w) in {"GC confidence, correct":("GC",{"correct*1":1}),"GC main, correct":("GC",{"correct":1}),"GC main, incorrect":("GC",{"incorrect":1}),"GC conf incorrect":("GC",{"incorrect*1":1}),"GC correct-incorrect":("GC",{"correct":1,"incorrect":-1})}.items():
    t=T1(m,w);print(nme,"corr with authors' global-confidence map",np.corrcoef(t,nv["global confidence, correct"][mask])[0,1].round(3),"range",t.min().round(1),t.max().round(1))
X=[("vmPFC",-.35,-3.06),("pMFC",-.31,-2.48),("precuneus",.25,2.30),("ventral striatum",-.056,-1.51),("FPl",.16,1.52),("FPm",-.12,-1.46),("BA46",.37,3.77)]
rois=fmri.regions(pickle.load(open("am.pkl","rb")),nv)
for n,b,t in X:
    out=[]
    for k in ("correct*1","correct"):
        v=np.array([r["roi"][n,"GC"][1][r["roi"][n,"GC"][0].index(k)] for r in R.values()]);q=stats.ttest_1samp(v,0);out.append((v.mean().round(3),q.statistic.round(2)))
    print(f"{n:17s} table beta {b} T {t} | mine confidence {out[0]}  mine main {out[1]}  authors map mean t {nv['global confidence, correct'][rois[n]].mean():.2f}; general conf map: authors {nv['confidence'][rois[n]].mean():.2f}")
def curves(r,roi):
    o={}
    for m in ("CC detection","CC discrimination"):
        n,b=r["roi"][roi,m]
        for resp in dc.RESPONSES:
            if any(x.startswith(resp) for x in n if x!="trial" and x[:-1]==resp): o[resp]=np.array([b[n.index(f"{resp}{l}")] if f"{resp}{l}" in n else np.nan for l in range(1,7)])
    return o
def coefs(r,roi):
    c=curves(r,roi);out=np.full((4,2),np.nan)
    for i,k in enumerate(dc.RESPONSES):
        y=c.get(k,np.full(6,np.nan));ok=~np.isnan(y);l=np.arange(1,7)[ok]
        if ok.sum()>3: p=np.polyfit(l-l.mean(),y[ok]-y[ok].mean(),2);out[i]=p[1],p[0]
    return out
def tt(v): v=v[~np.isnan(v)];q=stats.ttest_1samp(v,0);return f"t({len(v)-1})={q.statistic:5.2f} p={q.pvalue:.3f}"
print("roi | quad all | quad det | quad disc | quad det-dis | quad y-n | lin all| lin det-dis | lin y-n")
for roi in rois:
    c=np.array([coefs(r,roi) for r in R.values()]);det=np.nanmean(c[:,:2],1);dis=np.nanmean(c[:,2:],1);al=np.nanmean(c,1)
    print(f"{roi:17s}",*[tt(v) for v in (al[:,1],det[:,1],dis[:,1],(det-dis)[:,1],(c[:,0]-c[:,1])[:,1],al[:,0],(det-dis)[:,0],(c[:,0]-c[:,1])[:,0])],sep=" | ")
E
v/bin/python -W ignore g2.py
```

```
voxels without data 0
MP02319 [1, 3, 4, 5] [[0.023, 0.026, 0.037, 0.059, 0.034, 0.027, 0.025, 0.027, 0.023], [0.046, 0.053, 0.065, 0.063, 0.048, 0.04, 0.044, 0.047, 0.034], [0.02, 0.038, 0.046, 0.043, 0.034, 0.031, 0.021, 0.025, 0.017], [0.024, 0.021, 0.016, 0.018, 0.018, 0.026, 0.037, 0.03, 0.021]]
MP02363 [1, 2, 3, 5] [[0.024, 0.035, 0.039, 0.058, 0.04, 0.043, 0.025, 0.031, 0.025], [0.027, 0.029, 0.037, 0.044, 0.035, 0.04, 0.033, 0.029, 0.032], [0.03, 0.029, 0.03, 0.027, 0.027, 0.024, 0.028, 0.042, 0.026], [0.027, 0.037, 0.035, 0.052, 0.032, 0.033, 0.029, 0.023, 0.022]]
MP02552 [1, 2, 4, 5] [[0.024, 0.028, 0.032, 0.037, 0.029, 0.028, 0.023, 0.024, 0.02], [0.025, 0.026, 0.026, 0.033, 0.024, 0.028, 0.019, 0.023, 0.019], [0.021, 0.019, 0.02, 0.02, 0.024, 0.022, 0.02, 0.022, 0.027], [0.021, 0.026, 0.027, 0.024, 0.023, 0.022, 0.021, 0.027, 0.022]]
MP02337 [2, 3, 4] [[0.026, 0.027, 0.035, 0.036, 0.024, 0.019, 0.041, 0.028, 0.027], [0.029, 0.022, 0.028, 0.032, 0.036, 0.023, 0.019, 0.028, 0.023], [0.025, 0.027, 0.032, 0.039, 0.033, 0.022, 0.023, 0.028, 0.019]]
GC confidence, correct corr with authors' global-confidence map -0.041 range -7.8 6.2
GC main, correct corr with authors' global-confidence map 0.891 range -11.0 12.8
GC main, incorrect corr with authors' global-confidence map 0.901 range -11.1 12.0
GC conf incorrect corr with authors' global-confidence map -0.087 range -7.1 5.0
GC correct-incorrect corr with authors' global-confidence map -0.03 range -6.5 6.1
vmPFC             table beta -0.35 T -3.06 | mine confidence (np.float64(0.04), np.float64(3.39))  mine main (np.float64(-0.222), np.float64(-3.21))  authors map mean t -2.62; general conf map: authors 2.93
pMFC              table beta -0.31 T -2.48 | mine confidence (np.float64(-0.065), np.float64(-5.6))  mine main (np.float64(-0.213), np.float64(-2.48))  authors map mean t -2.14; general conf map: authors -4.42
precuneus         table beta 0.25 T 2.3 | mine confidence (np.float64(0.018), np.float64(2.13))  m
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^for s in ("MP02319".*$//' gbase.py; cat > g3.py <<'E'
exec(open("gbase.py").read())
D=["1_yes","0_yes","1_no","0_no"];C=["1_clockwise","0_clockwise","1_anticlockwise","0_anticlockwise"]
t=T[(~T.missed)]
miss={}
for s,r in R.items():
    n=r["beta"]["DM1"][0];m=[k for k in D+C if k+"*1" not in n]
    if m: miss[s]=m
print("missing modulators",miss)
W={**{k+"*1":1 for k in D[:2]},**{k+"*1":-1 for k in D[2:]}}
u=lambda k:stats.t.isf(.001,k-1)
rt=nv["confidence by response"]<-3.348; rt=fmri.cluster_at(-nv["confidence by response"],(54,-46,26),3.348)[mask]
def rep(lbl,Y):
    t_,e,k=fmri.one_sample(Y);cl,i=fmri.clusters(t_,e,mask,k-1);cn,_=fmri.clusters(-t_,e,mask,k-1)
    q=stats.ttest_1samp(np.nanmean(Y[:,rt],1),0,nan_policy="omit")
    print(lbl,"n",k,"r",np.corrcoef(t_,-nv["confidence by response"][mask])[0,1].round(3),"rTPJ-ROI t",round(float(q.statistic),2),"+",[(c["voxels"],c["peak"],round(c["z"],2),round(c["p_cluster"],3)) for c in cl[:3]],"-",[(c["voxels"],c["peak"],round(c["z"],2)) for c in cn[:1]])
Y=np.array([con(r,"DM1",W) for r in R.values()]);rep("(a)",Y)
full=[s for s,r in R.items() if all(k in r["beta"]["DM1"][0] for k in W)];rep("(b)",np.array([con(R[s],"DM1",W) for s in full]))
def summed(r):
    n,b=r["beta"]["DM1"];return sum(w*b[n.index(k)] for k,w in W.items() if k in n)
rep("unbalanced sum",np.array([summed(r) for r in R.values()]))
rep("QC linear yes-no",np.array([con(r,"QC",{"yes*1":1,"no*1":-1}) for r in R.values()]))
for a,b in (("1_yes","1_no"),("0_yes","0_no"),("1_yes","0_no"),("0_yes","1_no")): rep(a+"-"+b,np.array([con(r,"DM1",{a+"*1":1,b+"*1":-1}) for r in R.values()]))
# map of quadratic: O6
E
v/bin/python -W ignore g3.py; date -u
```

```
voxels without data 0
missing modulators {'MP02333': ['0_yes', '0_clockwise'], 'MP02360': ['1_no']}
(a) n 35 r 0.673 rTPJ-ROI t 3.06 + [(11, (-63, -37, -4), 3.78, 0.785), (9, (-42, 23, 17), 3.58, 0.883), (9, (51, -46, 26), 3.49, 0.883)] - [(9, (-33, -91, 2), 3.53)]
(b) n 33 r 0.665 rTPJ-ROI t 2.9 + [(10, (-63, -37, -4), 3.73, 0.826), (8, (54, -49, 26), 3.44, 0.918), (6, (-66, -46, 8), 3.84, 0.975)] - [(24, (-33, -91, 2), 3.96)]
unbalanced sum n 35 r 0.674 rTPJ-ROI t 3.14 + [(12, (-63, -37, -4), 3.78, 0.732), (11, (51, -46, 26), 3.58, 0.786), (10, (-42, 23, 17), 3.67, 0.838)] - [(6, (-33, -91, 2), 3.37)]
QC linear yes-no n 35 r 0.53 rTPJ-ROI t 4.73 + [(71, (-51, -43, 41), 3.93, 0.002), (66, (54, -46, 26), 4.45, 0.003), (28, (-48, -58, 14), 4.33, 0.137)] - [(18, (15, -67, 56), 3.66)]
1_yes-1_no n 34 r 0.529 rTPJ-ROI t 4.22 + [(55, (60, -52, 26), 4.09, 0.008), (49, (-39, -58, 35), 4.04, 0.015), (46, (-3, -82, 32), 3.66, 0.02)] - [(95, (-33, -91, 2), 4.46)]
0_yes-0_no n 34 r 0.416 rTPJ-ROI t -0.2 + [(3, (-30, -1, 59), 3.16, 0.999), (2, (-42, -13, 26), 3.4, 1.0), (2, (-42, 23, 17), 3.24, 1.0)] - [(2, (-21, -76, 14), 3.68)]
1_yes-0_no n 35 r 0.519 rTPJ-ROI t 2.25 + [(6, (-45, 35, -4), 3.5, 0.978), (4, (-45, -61, 35), 3.2, 0.996), (4, (-3, -1, 32), 3.52, 0.996)] - [(5, (36, -61, -28), 3.43)]
0_yes-1_no n 33 r 0.531 rTPJ-ROI t 2.31 + [(7, (-15, -10, 71), 3.44, 0.948), (5, (-12, 14, 47), 3.35, 0.989), (5, (54, -46, 23), 3.56, 0.989)] - [(3, (-27, -97, -1), 3.46)]
Thu Dec 31 13:50:01 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch5.py <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
# preprocess: yield both orders
s=s.replace('def preprocess(files, subject, runs, tpl, unwarp_sign=-1, slice_first=False, limit=MOTION_MM):','def preprocess(files, subject, runs, tpl, unwarp_sign=-1, orders=(False,), limit=MOTION_MM):')
s=s.replace('''    of the field-map correction, which the notebook's data check settles; None returns the match for each.
''','''    of the field-map correction, which the notebook's data check settles; None returns the match for each.
    `orders` has False for slice timing after realignment (Methods), True for before it (the pipeline's order, the
    variant of O3); "series" holds one array for each.
''')
a=s.index("    series = np.empty((len(xyz), NVOL * len(runs)), np.float32)\n    for b, run in enumerate(runs):");b=s.index('    out["series"], out["wide"] = series, wide')
s=s[:a]+'''    series = {o: np.empty((len(xyz), NVOL * len(runs)), np.float32) for o in orders}
    in_slice = np.broadcast_to(np.arange(shape[2]), shape).ravel()
    for b, run in enumerate(runs):
        raw, a = data.pop(run)
        for slice_first, dest in series.items():
            vols = raw
            if slice_first:
                vols = slice_timing(raw.reshape(-1, NVOL).astype(np.float32), in_slice).reshape(*shape, NVOL)
            y = np.empty((len(n_ijk), NVOL), np.float32)
            for t in range(NVOL):
                tr = np.linalg.inv(a) @ mats[run][t]
                y[:, t] = ndimage.map_coordinates(vols[..., t].astype(np.float32),
                                                  (n_mm @ tr[:3, :3].T + tr[:3, 3]).T, order=3)
            if not slice_first:
                y = slice_timing(y, n_ijk[:, 2])
            full = np.zeros(shape, np.float32)
            for t in range(NVOL):
                full[need] = y[:, t]
                dest[:, b * NVOL + t] = ndimage.map_coordinates(full, target.T, order=3)
            del vols, y
'''+s[b:]
# participant
a=s.index("def participant(");b=s.index("SHIFTS = (")
s=s[:a]+'''def author_physio(subject):
    """The physiological columns of the authors' design, {position of the run: 179 by 14}.

    The dataset has no physiological recordings. The SPM.mat files in the paper's repository keep the nuisance
    columns of each run, 12 of motion and, where recordings existed, 14 more; those 14 are used in a variant only.
    """
    import scipy.io
    b = dc.get(f"{CODE_URL}analyzed/DM431555/sub-{subject}/SPM.mat")
    spm = scipy.io.loadmat(io.BytesIO(b), struct_as_record=False, squeeze_me=True, variable_names=["SPM"])["SPM"]
    names, x = list(spm.xX.name), spm.xX.X
    cols = [i for i, n in enumerate(names) if n.split(" ")[1].startswith("R") and n.split(" ")[1][1:].isdigit()]
    out, at = {}, 0
    for k in range(np.size(spm.nscan)):
        s = slice(k * NVOL, (k + 1) * NVOL)
        block = []
        while at < len(cols) and np.ptp(x[s, cols[at]]) > 0:
            block.append(cols[at]); at += 1
        if len(block) > 12:
            out[k] = x[s][:, block[12:]]
    return out


def scaled(y, n_runs):
    """Scale each run to a mean of 100 over the brain (spm_global: voxels above an eighth of the mean), in place."""
    scale = []
    for r in range(n_runs):
        s = slice(r * NVOL, (r + 1) * NVOL)
        g = y[s].mean(0)
        scale.append(100 / g[g > g.mean() / 8].mean())
        y[s] *= scale[-1]
    return scale


def fit_all(y, models, x0, n_runs, regions_y, which):
    """Voxelwise betas and region betas (each region with its own AR(1), O7a) of the named models."""
    x = models["DM1"][1]
    rho = estimate_rho(y, np.hstack([x, x0]), n_runs, x.shape[1])
    w = Whitener(n_runs, rho)
    yw = w(y)
    out = {"rho": rho, "beta": {}, "roi": {}}
    own = {}
    for k, v in regions_y.items():
        rw = Whitener(n_runs, estimate_rho(v, np.hstack([x, x0]), n_runs, x.shape[1]))
        own[k] = (rw, rw(v))
    for m in which:
        names, x = models[m]
        full = np.hstack([x, x0])
        out["beta"][m] = (names, fit(yw, full, w)[:len(names)].astype(np.float32))
        for k, (rw, v) in own.items():
            out["roi"][k, m] = (names, fit(v, full, rw)[:len(names), 0])
    return out, w, yw, own


def participant(files, events, trials, subject, runs, tpl, rois, decode_rois=(), variants=True):
    """All first-level results of one participant.

    `rois` are masks by name; for each the models are also fitted to the region's mean series with its own AR(1)
    (O7a). Voxelwise betas come back on the ICV mask. `decode_rois` get run-wise betas of unsmoothed data.
    `variants` adds DM1, QC and CC with slice timing first, and with the authors' physiological columns.
    """
    import time as clock
    t0 = clock.time()
    p = preprocess(files, subject, runs, tpl, orders=(False, True) if variants else (False,))
    asked, runs = list(runs), p["runs"]
    mask, wide, series = tpl["mask"], p["wide"], p.pop("series")
    n_runs, n = len(runs), NVOL * len(runs)
    t, e, ins = model_events(events, trials, subject, runs)
    x0 = nuisance(t, e, ins, p["motion"], runs)
    models = designs(t, n)

    def mean_series(y):
        return {k: y[:, m[mask]].mean(1, keepdims=True) for k, m in rois.items()}

    y = smooth_series(series[False], wide, mask)
    out = {"subject": subject, "runs": runs, "asked": asked, "qc": p["qc"], "motion": p["motion"],
           "bad": ~(y.std(0) > 0), "t1": p["t1_mni"][mask[wide]].astype(np.float32), "decode": {}, "variant": {}}
    scale = scaled(y, n_runs)
    out["mean"] = y.mean(0)
    main, w, yw, own = fit_all(y, models, x0, n_runs, mean_series(y), models)
    out.update(main)
    out["clock"] = clock_check(yw[:, ::7], w, events, trials, subject, runs)
    # switch against repeat, reading (ii): one regressor per trial, then averages (DM200 in the code)
    ok = t[~t.missed]
    x = np.hstack([np.stack([regressor([a], TRIAL_S, 1.0, n) for a in ok["at"]], 1), x0])
    pi = np.linalg.pinv(w(x))[:len(ok)]
    pis = {k: np.linalg.pinv(rw(x))[:len(ok)] for k, (rw, v) in own.items()}
    for reading in "ab":
        kind = pair_kind(t, reading)[ok.index].to_numpy()
        c = (kind == "switch") / (kind == "switch").sum() - (kind == "repeat") / (kind == "repeat").sum()
        out["beta"]["ST " + reading] = (["switch-repeat"], ((c @ pi) @ yw)[None].astype(np.float32))
        for k, (rw, v) in own.items():
            out["roi"][k, "ST " + reading] = (["switch-repeat"], (c @ pis[k]) @ v)
    if n_runs >= 4:
        for name in decode_rois:
            out["decode"][name] = decode_betas(series[False][rois[name][wide]], t, e, ins, p["motion"], runs, scale,
                                               main["rho"])
    del yw, own
    if variants:
        which = ("DM1", "QC", "CC detection", "CC discrimination")
        try:
            extra = author_physio(subject)
        except Exception as error:
            extra = {}
            out["physio_error"] = repr(error)
        out["physio_runs"] = sorted(extra)
        if extra:
            cols = []
            for k, v in extra.items():
                full = np.zeros((n, v.shape[1])); full[k * NVOL:(k + 1) * NVOL] = v - v.mean(0)
                cols.append(full)
            out["variant"]["physiology"] = fit_all(y, models, np.hstack([x0, *cols]), n_runs, mean_series(y), which)[0]
        del y
        y = smooth_series(series[True], wide, mask)
        scaled(y, n_runs)
        out["variant"]["slice timing first"] = fit_all(y, models, x0, n_runs, mean_series(y), which)[0]
    out["seconds"] = clock.time() - t0
    return out


'''+s[b:]
s=s.replace("decode_rois, slice_first = _shared","decode_rois, variants = _shared").replace("decode_rois, slice_first)\n\n\ndef run_part","decode_rois, variants and job[0] in variants)\n\n\ndef run_part")
s=s.replace("decode_rois=(), slice_first=False, workers=4):\n    \"\"\"`participant` for each of {subject: runs}, four at a time; yields results as they finish.\"\"\"","decode_rois=(), variants=(), workers=4):\n    \"\"\"`participant` for each of {subject: runs}, four at a time; yields results as they finish. `variants` names the\n    participants whose variants are fitted too.\"\"\"").replace("decode_rois, slice_first)) as pool","decode_rois, variants)) as pool")
s=s.replace('NEUROVAULT = "https','CODE_COMMIT = "@@"\nCODE_URL = f"https://raw.githubusercontent.com/matanmazor/detectionVsDiscrimination_fMRI/{CODE_COMMIT}/"\nNEUROVAULT = "https',1)
import subprocess,os
s=s.replace("@@",subprocess.check_output(["git","-C",os.environ["TMPDIR"]+"/w/code","rev-parse","HEAD"],text=True).strip())
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch5.py; grep -n "slice_first" entries/mazor-2020/fmri.py
cd $TMPDIR/w; cat > p5.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,resource
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));am=pickle.load(open("am.pkl","rb"));E=pd.read_pickle("ev.pkl");T=pd.read_pickle("t.pkl");nv=pickle.load(open("nv.pkl","rb"));rois=fmri.regions(am,nv)
s=sys.argv[1];r=fmri.participant(F,E,T,s,dc.sample(T)[s],tpl,rois,("pMFC","BA46"))
o=pickle.load(open(f"res/{s}.pkl","rb"))
print(s,round(r["seconds"]),"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"physio runs",r["physio_runs"],r.get("physio_error"))
for m in ("DM1","QC"):
    a=r["beta"][m][1];print(m,"same as first batch",np.abs(a-o["beta"][m][1]).max()," corr with variants",{v:round(float(np.mean([np.corrcoef(a[i],x["beta"][m][1][i])[0,1] for i in range(len(a))])),3) for v,x in r["variant"].items()})
print({k:v for k,v in r["variant"]["physiology"]["roi"].items() if k==("rTPJ","QC")} if "physiology" in r["variant"] else "", r["roi"]["rTPJ","QC"])
E
(v/bin/python p5.py MP02364 > q1.txt 2>&1 & v/bin/python p5.py MP02337 > q2.txt 2>&1 & v/bin/python p5.py MP02312 > q3.txt 2>&1 & v/bin/python p5.py MP02351 > q4.txt 2>&1 & wait); cat q?.txt; ls -la code/analyzed/DM431555/sub-MP02312/SPM.mat;date -u
```

```
434:        for slice_first, dest in series.items():
436:            if slice_first:
443:            if not slice_first:
MP02364 139 rss 1.140376 physio runs [0, 1] None
DM1 same as first batch 25.671988  corr with variants {'physiology': 0.931, 'slice timing first': 0.975}
QC same as first batch 19.380775  corr with variants {'physiology': 0.914, 'slice timing first': 0.97}
{('rTPJ', 'QC'): (['yes', 'yes*1', 'yes*2', 'no', 'no*1', 'no*2', 'clockwise', 'clockwise*1', 'clockwise*2', 'anticlockwise', 'anticlockwise*1', 'anticlockwise*2'], array([-0.19360121,  0.00831676, -0.00542717,  0.15631426, -0.24915572,
       -0.06905506, -0.0889481 , -0.10559881,  0.05056445, -0.5242244 ,
       -0.00585054,  0.20965143]))} (['yes', 'yes*1', 'yes*2', 'no', 'no*1', 'no*2', 'clockwise', 'clockwise*1', 'clockwise*2', 'anticlockwise', 'anticlockwise*1', 'anticlockwise*2'], array([ 0.1100791 ,  0.05426726,  0.0037238 ,  0.42678632, -0.28839271,
       -0.01593943,  0.23560007, -0.19146384, -0.08016123, -0.2222746 ,
       -0.08888325,  0.19671419]))
MP02337 174 rss 1.409172 physio runs [0, 1, 2] None
DM1 same as first batch 5.1944532  corr with variants {'physiology': 0.86, 'slice timing first': 0.982}
QC same as first batch 3.9649072  corr with variants {'physiology': 0.854, 'slice timing first': 0.983}
{('rTPJ', 'QC'): (['yes', 'yes*1', 'yes*2', 'no', 'no*1', 'no*2', 'clockwise', 'clockwise*1', 'clockwise*2', 'anticlockwise', 'anticlockwise*1', 'anticlockwise*2'], array([ 0.02627767,  0.05444517, -0.19397264,  0.21077292, -0.29994784,
        0.0158984 ,  0.23887722,  0.01368249, -0.08476676, -0.16155893,
        0.05804165,  0.01595476]))} (['yes', 'yes*1', 'yes*2', 'no', 'no*1', 'no*2', 'clockwise', 'clockwise*1', 'clockwise*2', 'anticlockwise', 'anticlockwise*1', 'anticlockwise*2'], array([-0.07999386, -0.07474045, -0.12453506,  0.05041115, -0.38825681,
       -0.0707539 ,  0.09122193,  0.04062414, -0.06247786, -0.14499417,
        0.0305351 ,  0.00866792]))
MP02312 235 rss 2.
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > d1.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,numpy as np,pickle,ants,os
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));s="MP02364"
n=fmri.images(F,s);im=fmri.nifti(dc.get(n[f"anat/sub-{s}_T1w.nii"]["url"]));t1=np.asarray(im.dataobj,dtype=np.float32)
xyz=fmri.grid_mm()[tpl["mask"].ravel()][::50]
mov,aff,w=fmri.normalize(t1,im.affine,tpl)
v,a=fmri.load_run(F,s,3);ref=fmri.ants_image(v[...,0].astype(np.float32),a)
r=ants.registration(mov,ref,"Rigid",aff_metric="mattes",aff_sampling=48,aff_random_sampling_rate=.5,random_seed=1)
np.savez(sys.argv[1],mov=mov.numpy(),aff=fmri.ants_points(xyz,aff["fwdtransforms"]),syn=fmri.ants_points(xyz,w["fwdtransforms"]),rig=fmri.ants_points(xyz,r["fwdtransforms"]))
E
v/bin/python d1.py d1a.npz & (cd $TMPDIR/w; v/bin/python d1.py d1b.npz) & wait
v/bin/python -c "
import numpy as np
a,b=np.load('d1a.npz'),np.load('d1b.npz')
for k in a: print(k,np.abs(a[k]-b[k]).max(), np.abs(a[k]-b[k]).mean())"
v/bin/python - <<'E'
import pickle,numpy as np
E
grep -n "random_seed" v/lib/python3.13/site-packages/ants/registration/registration.py | head
```

```
mov 0.0 0.0
aff 3.724882125854492 0.8966553700314173
syn 9.848453521728516 0.6479472984045985
rig 1.6089012622833252 0.5097105178589416
1028:    if ants.config._random_seed is not None:
1030:        args.append(str(ants.config._random_seed))
1609:        if ants.config._random_seed is not None:
1611:            args.append(str(ants.config._random_seed))
Shell cwd was reset to
```

**Agent**

ANTs ignored the seed I passed; it only honours its global setting. The affine step also wanders by about 0.9 mm between runs, so I'll sample more densely as well as fix the seed.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,60p v/lib/python3.13/site-packages/ants/config.py 2>/dev/null | head -60; grep -rn "def set_ants_deterministic" -A25 v/lib/python3.13/site-packages/ants/ | head -40; grep -n "aff_random_sampling_rate\|Regular\|Random" v/lib/python3.13/site-packages/ants/registration/registration.py | head -20
cat > patch6.py <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace(', random_seed=1, singleprecision=True)',', aff_random_sampling_rate=.6,\n                            singleprecision=True)',1)
s=s.replace(', random_seed=1,\n                             singleprecision=True)',',\n                             singleprecision=True)')
s=s.replace("aff_random_sampling_rate=.5, random_seed=1)","aff_random_sampling_rate=1.0)")
s=s.replace('''    import ants
    small, sa = resampled''','''    import ants
    ants.config.set_ants_deterministic(on=True, seed_value=1)   # its sampling of voxels; a standard choice of seed
    small, sa = resampled''')
open(p,"w").write(s)
p="d1.py";s=open(p).read();s=s.replace("aff_random_sampling_rate=.5,random_seed=1","aff_random_sampling_rate=1.0").replace("mov,aff,w=","import time;t=time.time();mov,aff,w=").replace("v,a=","print('norm',time.time()-t);v,a=").replace("np.savez","print('all',time.time()-t);np.savez").replace('s="MP02364"','s=sys.argv[2]');open(p,"w").write(s)
E
python3 patch6.py; grep -n "ants.registration" -A3 entries/mazor-2020/fmri.py
(v/bin/python d1.py d1a.npz MP02364 & v/bin/python d1.py d1b.npz MP02364 & v/bin/python d1.py d2a.npz MP02440 & v/bin/python d1.py d2b.npz MP02440 & wait)
v/bin/python -c "
import numpy as np
for p in 'd1','d2':
  a,b=np.load(p+'a.npz'),np.load(p+'b.npz')
  for k in a: print(p,k,np.abs(a[k]-b[k]).max())"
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
[... 81 more lines not kept]
```

**Agent**

Registration is now bit-for-bit repeatable, at about 20 s more per participant. A quick look at `MP02364`, the weakest alignment, before the final batch design is fixed:

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > v2.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import fmri,numpy as np,pickle,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
tpl=pickle.load(open("tpl.pkl","rb"));m=tpl["mask"]
fig,ax=plt.subplots(4,6,figsize=(15,10))
for r,s in enumerate(("MP02364","MP02337","MP02552","MP02440")):
    R=pickle.load(open(f"res/{s}.pkl","rb"))
    for j,k in enumerate(("t1","mean")):
        b=np.zeros(m.shape);b[m]=R[k]
        for c,(v,g) in enumerate(((b[26],tpl["grey"][26]),(b[:,40],tpl["grey"][:,40]),(b[:,:,28],tpl["grey"][:,:,28]))):
            ax[r,c+3*j].imshow(v.T,origin="lower",cmap="gray",vmax=np.percentile(b[m],99.5));ax[r,c+3*j].contour(g.T,[.5],colors="r",linewidths=.4);ax[r,c+3*j].axis("off")
    ax[r,0].set_title(s)
plt.tight_layout();plt.savefig("v2.png",dpi=55)
E
v/bin/python v2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v2.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch7.py <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace('''    warp = ants.registration(fixed, mov, "SyNOnly", initial_transform=aff["fwdtransforms"][0],
                             mask=ants_image(ndimage.binary_dilation(brain, iterations=2).astype(np.float32), ta),
                             syn_metric''','''    near = ants_image(ndimage.binary_dilation(brain, iterations=2).astype(np.float32), ta)
    aff = ants.registration(fixed, mov, "Affine", initial_transform=aff["fwdtransforms"][0], mask=near,
                            aff_metric="mattes", aff_random_sampling_rate=.6, singleprecision=True)
    warp = ants.registration(fixed, mov, "SyNOnly", initial_transform=aff["fwdtransforms"][0], mask=near,
                             syn_metric''')
s=s.replace('''coil bias removed (N4) first; the nonlinear step looks only at
    the ICV mask and 4 mm around it.''','''coil bias removed (N4) first; after a first affine fit to
    the whole head, the affine and nonlinear steps look only at the ICV mask and 4 mm around it.''')
open(p,"w").write(s)
E
cp $OLDPWD/entries/mazor-2020/fmri.py fmri_prev.py; mkdir -p old; cp fmri_prev.py old/fmri.py; cp $OLDPWD/entries/mazor-2020/detconf.py old/; python3 patch7.py
cat > n1.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import fmri,detconf as dc,numpy as np,pickle,time
from scipy import ndimage
F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));s=sys.argv[2]
n=fmri.images(F,s);im=fmri.nifti(dc.get(n[f"anat/sub-{s}_T1w.nii"]["url"]));t1=np.asarray(im.dataobj,dtype=np.float32)
xyz=fmri.grid_mm()[tpl["mask"].ravel()];t=time.time();mov,aff,w=fmri.normalize(t1,im.affine,tpl)
A=np.diag([-1.,-1,1,1])@np.vstack([np.hstack([mov.direction*np.array(mov.spacing),np.array(mov.origin)[:,None]]),[0,0,0,1]])
b=ndimage.map_coordinates(tpl["t1"],fmri.mm_to_vox(tpl["affine"],xyz).T,order=1);o=[]
for x in (aff,w): a=ndimage.map_coordinates(mov.numpy(),fmri.mm_to_vox(A,fmri.ants_points(xyz,x["fwdtransforms"])).T,order=1);o.append(np.corrcoef(a,b)[0,1].round(3))
print(sys.argv[1][-10:],s,round(time.time()-t),"affine, warp",o)
E
N=entries/mazor-2020
for s in MP02364 MP02337; do v/bin/python n1.py old $s & v/bin/python n1.py $N $s & done; wait
for s in MP02552 MP02440 MP02428 MP02324; do v/bin/python n1.py $N $s & done; wait; date -u
```

```
old MP02337 46 affine, warp [np.float64(0.518), np.float64(0.709)]
old MP02364 46 affine, warp [np.float64(0.55), np.float64(0.536)]
mazor-2020 MP02337 50 affine, warp [np.float64(0.585), np.float64(0.684)]
mazor-2020 MP02364 50 affine, warp [np.float64(0.57), np.float64(0.374)]
mazor-2020 MP02440 51 affine, warp [np.float64(0.595), np.float64(0.715)]
mazor-2020 MP02552 51 affine, warp [np.float64(0.567), np.float64(0.714)]
mazor-2020 MP02428 52 affine, warp [np.float64(0.589), np.float64(0.703)]
mazor-2020 MP02324 53 affine, warp [np.float64(0.588), np.float64(0.731)]
Thu Dec 31 13:59:08 UTC 2026
Shell cwd was reset to
```

**Agent**

The warp makes `MP02364` worse, so the skull is pulling it. I'll remove the skull from both images using the template mask before the nonlinear step.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > patch8.py <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
a=s.index("    warp = ants.registration(fixed, mov, \"SyNOnly\"");b=s.index("    return mov, aff, warp")
s=s[:a]+'''    # both images without what lies outside the brain mask, so that the skull cannot pull the warp
    own = ants.apply_transforms(mov, ants_image(brain.astype(np.float32), ta), aff["fwdtransforms"],
                                whichtoinvert=[True]).numpy()
    bare = ants_image(mov.numpy() * (own > .5), sa)
    warp = ants.registration(ants_image(tt * brain, ta), bare, "SyNOnly", initial_transform=aff["fwdtransforms"][0],
                             syn_metric="CC", syn_sampling=2, reg_iterations=(40, 20, 0), singleprecision=True)
'''+s[b:]
open(p,"w").write(s)
E
cp $N$OLDPWD/entries/mazor-2020/fmri.py old/fmri.py; python3 patch8.py; N=entries/mazor-2020
for s in MP02364 MP02337 MP02440 MP02552; do v/bin/python n1.py $N $s & done; wait
sed 's/^print(sys.argv.*$/np.save(f"n1_{s}.npy",a)\n&/' n1.py > n2.py; v/bin/python n2.py $N MP02364
cat > v3.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,numpy as np,pickle,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
tpl=pickle.load(open("tpl.pkl","rb"));m=tpl["mask"];b=np.zeros(m.shape);b[m]=np.load("n1_MP02364.npy")
F=dc.list_files();n=fmri.images(F,"MP02364");im=fmri.nifti(dc.get(n["anat/sub-MP02364_T1w.nii"]["url"]));t=np.asarray(im.dataobj)
fig,ax=plt.subplots(2,3,figsize=(9,7))
for c,(v,g) in enumerate(((b[26],tpl["grey"][26]),(b[:,40],tpl["grey"][:,40]),(b[:,:,28],tpl["grey"][:,:,28]))): ax[0,c].imshow(v.T,origin="lower",cmap="gray");ax[0,c].contour(g.T,[.5],colors="r",linewidths=.4)
for c,v in enumerate((t[88],t[:,128],t[:,:,170])): ax[1,c].imshow(v.T,origin="lower",cmap="gray",vmax=np.percentile(t,99.5))
plt.savefig("v3.png",dpi=55)
E
v/bin/python v3.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/v3.png"
}
```

```
mazor-2020 MP02440 59 affine, warp [np.float64(0.595), np.float64(0.736)]
mazor-2020 MP02337 61 affine, warp [np.float64(0.585), np.float64(0.696)]
mazor-2020 MP02364 61 affine, warp [np.float64(0.57), np.float64(0.618)]
mazor-2020 MP02552 61 affine, warp [np.float64(0.567), np.float64(0.731)]
mazor-2020 MP02364 44 affine, warp [np.float64(0.57), np.float64(0.618)]
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat >> entries/mazor-2020/detconf.py <<'E'


# ---------------------------------------------------------------- statistics

def paired(a, b=None, against=0.0):
    """Two-tailed t-test over participants of a minus b (or of a against a value), with the JZS Bayes factor BF01."""
    d = np.asarray(a, float) - (against if b is None else np.asarray(b, float))
    d = d[~np.isnan(d)]
    n = len(d)
    t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
    return {"mean": d.mean(), "t": t, "df": n - 1, "p": 2 * stats.t.sf(abs(t), n - 1), "d": t / np.sqrt(n),
            "BF01": jzs_bf01(t, n)}


def jzs_bf01(t, n):
    """Rouder et al. (2009), unit prior scale (Methods, Statistical inference)."""
    v = n - 1

    def f(g):
        return ((1 + n * g) ** -.5 * (1 + t * t / ((1 + n * g) * v)) ** (-(v + 1) / 2)
                * (2 * np.pi) ** -.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    return (1 + t * t / v) ** (-(v + 1) / 2) / integrate.quad(f, 0, np.inf)[0]


def show(name, r):
    return (f"{name:46s} mean {r['mean']:8.4f}  t({r['df']}) = {r['t']:6.2f}  p = {r['p']:.3g}  d = {r['d']:.2f}"
            f"  BF01 = {r['BF01']:.3g}")


# ---------------------------------------------------------------- behaviour, one row per participant (M2, M3)

def auroc2(conf, correct):
    """Area under the response-conditional type-II ROC, from confidence 6 down to 1 (M3)."""
    c, i = conf[correct == 1], conf[correct == 0]
    if not len(c) or not len(i):
        return np.nan
    x = [0] + [np.mean(i >= k) for k in range(6, 0, -1)]
    y = [0] + [np.mean(c >= k) for k in range(6, 0, -1)]
    return np.trapezoid(y, x)


def behaviour(t, chosen):
    """The measures of M2 and M3 for {subject: runs}, over their usable runs and answered trials."""
    rows = []
    for s, runs in chosen.items():
        g = t[(t.subject == s) & t.run.isin(runs) & ~t.missed]
        r = {"subject": s, "runs": len(runs), "trials": len(g)}
        for task, x in g.groupby("task"):
            r[f"accuracy {task}"] = x.correct.mean()
            r[f"dprime {task}"] = (stats.norm.ppf(x[x.signal == 1].said.mean())
                                   - stats.norm.ppf(x[x.signal == 0].said.mean()))
            r[f"rate {task}"] = x.said.mean()
            r[f"auroc {task}"] = auroc2(x.confidence.to_numpy(), x.correct.to_numpy())
        for resp, x in g.groupby("resp"):
            r[f"confidence {resp}"] = x.confidence.mean()
            r[f"top {resp}"] = (x.confidence == 6).mean()
            r[f"confidence below 6 {resp}"] = x[x.confidence < 6].confidence.mean()
            r[f"auroc {resp}"] = auroc2(x.confidence.to_numpy(), x.correct.to_numpy())
            for k in range(1, 7):
                r[f"count {resp} {k}"] = int((x.confidence == k).sum())
        sets = {"correct": g[g.correct == 1], "incorrect": g[g.correct == 0], "yes": g[g.resp == "yes"],
                "no": g[g.resp == "no"]}
        for k, x in sets.items():
            r[f"rt {k}"] = 1000 * x.response_time.mean()
            r[f"logrt {k}"] = np.log(x.response_time).mean()
        rows.append(r)
    return pd.DataFrame(rows).set_index("subject")


def presses(events, t, chosen):
    """Mean number of left-hand presses (keys 54 and 55) per participant, task and confidence level."""
    rows = []
    for s, runs in chosen.items():
        for r in runs:
            g = t[(t.subject == s) & (t.run == r)]
            k = events[(events.subject == s) & (events.run == r) & events.key_id.isin([54, 55])].onset.to_numpy()
            at = np.searchsorted(g.onset.to_numpy(), k, side="right") - 1
            rows.append(g.assign(presses=np.bincount(at[at >= 0], minlength=len(g))))
    g = pd.concat(rows)
    return g[~g.missed].groupby(["subject", "task", "confidence"]).presses.mean().unstack(["task", "confidence"])


def scale_counts(t, s, runs, task):
    """Trials of a task on the 12-step scale from the surest "no" to the surest "yes", noise and signal rows."""
    g = t[(t.subject == s) & t.run.isin(runs) & ~t.missed & (t.task == task)]
    step = np.where(g.said == 1, 5 + g.confidence, 6 - g.confidence).astype(int)   # 0 to 11
    return np.stack([np.bincount(step[g.signal == k], minlength=12) for k in (0, 1)])


def zroc(counts, pad=0.0):
    """z(false alarm rate) and z(hit rate) at the 11 criteria; points at rates of 0 or 1 are missing."""
    c = counts + pad
    rate = np.cumsum(c[:, ::-1], 1)[:, :-1] / c.sum(1, keepdims=True)
    z = stats.norm.ppf(np.where((rate <= 0) | (rate >= 1), np.nan, rate))
    z[:, np.isnan(z).any(0)] = np.nan
    return z


def line(x, y):
    ok = ~(np.isnan(x) | np.isnan(y))
    if ok.sum() < 3:
        return np.nan, np.nan
    b, a = np.polyfit(x[ok], y[ok], 1)
    return b, 1 - ((y[ok] - a - b * x[ok]) ** 2).sum() / ((y[ok] - y[ok].mean()) ** 2).sum()


def meta_d(counts, pad=0.1):
    """meta-d'/d' by the maximum-likelihood fit of Maniscalco and Lau (2012), 0.1 added to every count (the code)."""
    n = counts + pad
    z = stats.norm.ppf(n[:, 6:].sum(1) / n.sum(1))
    d, c = z[1] - z[0], -z.sum() / 2

    def nll(q):
        m = q[0]
        c1 = m * c / d                                    # the criterion keeps its place relative to the means
        up = c1 + np.cumsum(np.exp(q[1:6]))
        lo = c1 - np.cumsum(np.exp(q[6:11]))
        edges = np.concatenate([[-np.inf], lo[::-1], [c1], up, [np.inf]])
        out = 0
        for k, mu in enumerate((-m / 2, m / 2)):
            p = np.maximum(np.diff(stats.norm.cdf(edges, mu)), 1e-12)
            out -= (n[k, :6] * np.log(p[:6] / p[:6].sum())).sum() + (n[k, 6:] * np.log(p[6:] / p[6:].sum())).sum()
        return out
    best = min((optimize.minimize(nll, np.r_[m, np.full(10, np.log(.3))], method="L-BFGS-B",
                                  bounds=[(-5, 8)] + [(-8, 3)] * 10) for m in (.3, 1., 2.)), key=lambda r: r.fun)
    return best.x[0] / d, d


def quadratic(curve):
    """Linear and quadratic coefficients of six values against confidence (M10); missing when three or fewer."""
    y = np.asarray(curve, float)
    ok = ~np.isnan(y)
    if ok.sum() <= 3:
        return np.array([np.nan, np.nan])
    x = np.arange(1, 7)[ok]
    p = np.polyfit(x - x.mean(), y[ok] - y[ok].mean(), 2)
    return np.array([p[1], p[0]])
E
cat > entries/mazor-2020/models.py <<'E'
"""The three simulated models of Mazor et al. (2020), Appendices 9 to 11 and simulation/simulations.mlx.

Each returns, for 35 simulated participants, the linear and quadratic coefficients (M10) of the model's quantity
against six levels of confidence, for the responses yes, no, clockwise and anticlockwise. The Appendices give the
values; what they leave to the code (six equal-count bins, taken separately for yes and no, 200 trials per task) is
as the claims' criteria say.
"""
import numpy as np
from scipy.stats import norm

from detconf import quadratic

PEOPLE, TRIALS, BLOCK = 35, 200, 40


def level(x):
    """Six equal-count levels (MATLAB's prctile and discretize)."""
    edges = np.percentile(x, 100 / 6 * np.arange(7), method="hazen")
    return np.clip(np.searchsorted(edges, x, side="right"), 1, 6)


def curve(value, conf, which):
    with np.errstate(all="ignore"):
        return [np.nanmean(value[which & (conf == k)]) if np.any(which & (conf == k) & ~np.isnan(value)) else np.nan
                for k in range(1, 7)]


def coefficients(value_det, conf_det, yes, value_dis, conf_dis, cw):
    return [quadratic(curve(*a)) for a in ((value_det, conf_det, yes), (value_det, conf_det, ~yes),
                                           (value_dis, conf_dis, cw), (value_dis, conf_dis, ~cw))]


def split_levels(x_yes, x_no, yes):
    conf = np.empty(len(yes), int)
    conf[yes], conf[~yes] = level(x_yes[yes]), level(x_no[~yes])
    return conf


def llr(x, m1, s1, m0, s0):
    return norm.logpdf(x, m1, s1) - norm.logpdf(x, m0, s0)


def static(rng, signal_sd=2.0):
    """Appendix 9. The quantity is the absolute log likelihood ratio."""
    out = []
    for _ in range(PEOPLE):
        x = rng.normal(rng.integers(0, 2, TRIALS) - .5, 1)
        cw = x > 0
        s = rng.integers(0, 2, TRIALS)
        y = rng.normal(1.3 * s, np.where(s == 1, signal_sd, 1))
        c = np.median(y)
        yes = y > c
        out.append(coefficients(np.abs(llr(y, 1.3, signal_sd, 0, 1)), split_levels(y - c, c - y, yes), yes,
                                np.abs(llr(x, .5, 1, -.5, 1)), level(np.abs(x)), cw))
    return np.array(out)


GRID = np.arange(500, -501, -1) / 100


def criterion(a, b, rule):
    """Where the two estimated distributions are equally likely. "rightmost" is the right-hand crossing (Appendix 10),
    "minimum" the grid point of the smallest absolute ratio (the code)."""
    v = llr(GRID, a.mean(), a.std(ddof=1), b.mean(), b.std(ddof=1))
    if rule == "rightmost":
        i = np.flatnonzero(np.diff(np.sign(v)) != 0)
        if len(i):
            return GRID[i[0]]
    return GRID[np.abs(v).argmin()]


def _follow(rng, x, first1, first0, rule):
    """Criterion shifts, ratios and responses when beliefs rest on the last five samples given each label."""
    a, b = list(first1), list(first0)
    n = len(x)
    c, ratio, resp = np.empty(n), np.empty(n), np.empty(n, bool)
    for i in range(n):
        a5, b5 = np.array(a[-5:]), np.array(b[-5:])
        ratio[i] = llr(x[i], a5.mean(), a5.std(ddof=1), b5.mean(), b5.std(ddof=1))
        c[i] = criterion(a5, b5, rule)
        resp[i] = x[i] > c[i]
        (a if resp[i] else b).append(x[i])
    shift = np.full(n, np.nan)
    shift[:-1] = np.abs(np.diff(c))
    shift[BLOCK - 1::BLOCK] = np.nan                     # no shift is counted across blocks
    return shift, ratio, resp


def dynamic(rng, sds=(2.0, 1.0), start=(1.3, 2.0), rule="rightmost", signed=False):
    """Appendix 10. The quantity is the shift of the criterion after the trial."""
    out = []
    for _ in range(PEOPLE):
        x = rng.normal(rng.integers(0, 2, TRIALS) - .5, 1)
        dis = _follow(rng, x, rng.normal(.5, 1, 5), rng.normal(-.5, 1, 5), rule)
        s = rng.integers(0, 2, TRIALS)
        y = rng.normal(1.3 * s, np.where(s == 1, *sds))
        det = _follow(rng, y, rng.normal(*start, 5), rng.normal(0, 1, 5), rule)
        yes = det[2]
        conf = split_levels(det[1], -det[1], yes) if signed else split_levels(np.abs(det[1]), np.abs(det[1]), yes)
        out.append(coefficients(det[0], conf, yes, dis[0], level(np.abs(dis[1])), dis[2]))
    return np.array(out)


def attention(rng, dis_means=(.5, 2.0)):
    """Appendix 11. The quantity is onTask, the belief that one was attending."""
    def mix(on, x, low, high):
        return np.log(on * norm.pdf(x, high) + (1 - on) * norm.pdf(x, low))
    out = []
    for _ in range(PEOPLE):
        res = []
        for task in ("discrimination", "detection"):
            on_state = rng.integers(0, 2, TRIALS)
            on = rng.beta(1 + on_state, 2 - on_state)
            s = rng.integers(0, 2, TRIALS)
            low, high = dis_means if task == "discrimination" else (.5, 2.0)
            size = np.where(on_state == 1, high, low)
            if task == "discrimination":
                x = rng.normal(np.where(s == 1, size, -size), 1)
                r = mix(on, x, low, high) - mix(on, x, -low, -high)
                res += [on, level(np.abs(r)), r > 0]
            else:
                x = rng.normal(np.where(s == 1, size, 0), 1)
                r = mix(on, x, low, high) - norm.logpdf(x)
                res += [on, split_levels(np.abs(r), np.abs(r), r > 0), r > 0]
        out.append(coefficients(*res[3:], *res[:3]))
    return np.array(out)
E
python3 - <<'E'
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace('''def run_participants(''','''def _moves(job):
    return job, motion_only(_shared["args"][0], *job)


def run_motion(files, jobs, workers=4):
    """Motion of every volume against its run's first, {(subject, run): 179 by 6}, for {subject: runs}."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_start, initargs=(files,)) as pool:
        done = list(pool.map(_moves, [(s, [r]) for s, runs in jobs.items() for r in runs]))
    return {(s, r): m for (s, _), d in done for r, m in d.items()}


def run_participants(''',1)
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > b5.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import detconf as dc,models as md,pandas as pd,numpy as np,zlib,warnings;warnings.filterwarnings("ignore")
t=pd.read_pickle("t.pkl");E=pd.read_pickle("ev.pkl")
for nm,S in {"paper's 35":dc.sample(t),"Methods rule":dc.sample(t,last_run_only=False),"per run":dc.sample(t,per="run")}.items():
    b=dc.behaviour(t,S);print("\n###",nm,len(b));m=b.mean()
    print(m[[c for c in b if c.split()[0] in("accuracy","dprime","rate","top","rt","auroc")]].round(3).to_dict())
    P=lambda *a,**k:dc.paired(*a,**k)
    for n,a,c in (("acc","accuracy detection","accuracy discrimination"),("d'","dprime detection","dprime discrimination"),("conf y-n","confidence yes","confidence no"),("top","top yes","top no"),("below6","confidence below 6 yes","confidence below 6 no"),("auroc y-n","auroc yes","auroc no"),("cw-acw","auroc clockwise","auroc anticlockwise"),("rt","logrt incorrect","logrt correct"),("rt n-y","logrt no","logrt yes")): print(dc.show(n,P(b[a],b[c])))
    print(dc.show("yes rate",P(b["rate detection"],against=.5)),"\n",dc.show("cw rate",P(b["rate discrimination"],against=.5)))
    for l,base in (("a",(b["auroc clockwise"]+b["auroc anticlockwise"])/2),("b",b["auroc discrimination"])): print(l,dc.show("no-dis",P(b["auroc no"],base)),"\n ",dc.show("yes-dis",P(b["auroc yes"],base)))
    print({r:[round(b[f"count {r} {k}"].mean(),1) for k in range(1,7)] for r in dc.RESPONSES})
    pr=dc.presses(E,t,S);print(pr.mean().unstack(0).round(2).T);print([round(dc.paired(pr["detection"][k],pr["discrimination"][k])["p"],3) for k in range(1,7)])
    for pad in (0,.1):
        for task in ("detection","discrimination"):
            z=np.array([dc.zroc(dc.scale_counts(t,s,r,task),pad) for s,r in S.items()]);mean=np.nanmean(z,0);sl=np.array([dc.line(*q)[0] for q in z]);print(pad,task,"mean curve",np.round(dc.line(*mean),3),"per person",round(np.nanmean(sl),3))
S=dc.sample(t);mr=np.array([[dc.meta_d(dc.scale_counts(t,s,r,k))[0] for k in("detection","discrimination")] for s,r in S.items()]);print("Mratio",mr.mean(0),mr.min(0),mr.max(0))
def rng(c,k=0): return np.random.default_rng(zlib.crc32(f"mazor-2020/{c}".encode())+k)
q=lambda x:"  ".join(f"{r}: {v['mean']:.4f} t={v['t']:.1f}" for r,v in zip(("yes","no","cw","acw"),(dc.paired(x[:,i,1]) for i in range(4))))
t0=time.time()
for k in (0,1000,2000,3000,4000):
    a=md.static(rng("model-sdt",k));e=md.static(rng("model-sdt",k+1),1.0);print("SDT",q(a),"| eq",dc.paired(e[:,0,1],e[:,1,1])["p"].round(3),"| y>",[f"{dc.paired(a[:,0,1],a[:,i,1])['t']:.1f}" for i in(1,2,3)])
    for nmm,kw in {"App":{}, "App min":{"rule":"minimum"},"code":dict(sds=(1.15,.85),start=(1,1.3),rule="minimum",signed=True)}.items():
        a=md.dynamic(rng("model-dynamic-criterion",k),**kw);print(" dyn",nmm,"det",{x:round(float(v),4) for x,v in dc.paired(np.nanmean(a[:,:2,1],1)).items() if x in("mean","t","p")},"dis",{x:round(float(v),4) for x,v in dc.paired(np.nanmean(a[:,2:,1],1)).items() if x in("mean","t","p")})
    for nmm,dm in(("App",(.5,2.)),("code",(.25,1.))):
        a=md.attention(rng("model-attention-monitoring",k),dm);print(" att",nmm,q(a),"| lin y-n",{x:round(float(v),4) for x,v in dc.paired(a[:,0,0],a[:,1,0]).items() if x in("mean","t","p")})
print("sim s",time.time()-t0)
E
v/bin/python b5.py
```

```
### paper's 35 35
{'accuracy detection': 0.751, 'dprime detection': 1.479, 'rate detection': 0.493, 'auroc detection': 0.675, 'accuracy discrimination': 0.761, 'dprime discrimination': 1.502, 'rate discrimination': 0.503, 'auroc discrimination': 0.699, 'top anticlockwise': 0.286, 'auroc anticlockwise': 0.701, 'top clockwise': 0.287, 'auroc clockwise': 0.702, 'top no': 0.262, 'auroc no': 0.598, 'top yes': 0.455, 'auroc yes': 0.777, 'rt correct': 849.812, 'rt incorrect': 938.541, 'rt yes': 850.27, 'rt no': 896.119}
acc                                            mean  -0.0098  t(34) =  -0.90  p = 0.375  d = -0.15  BF01 = 5.15
d'                                             mean  -0.0231  t(34) =  -0.30  p = 0.764  d = -0.05  BF01 = 7.28
conf y-n                                       mean   0.6218  t(34) =   4.82  p = 2.98e-05  d = 0.81  BF01 = 0.00137
top                                            mean   0.1938  t(34) =   5.63  p = 2.61e-06  d = 0.95  BF01 = 0.000138
below6                                         mean   0.2117  t(34) =   2.39  p = 0.0224  d = 0.40  BF01 = 0.575
auroc y-n                                      mean   0.1786  t(34) =   8.29  p = 1.11e-09  d = 1.40  BF01 = 8.39e-08
cw-acw                                         mean   0.0013  t(34) =   0.06  p = 0.953  d = 0.01  BF01 = 7.6
rt                                             mean   0.0984  t(34) =  10.49  p = 3.38e-12  d = 1.77  BF01 = 3.19e-10
rt n-y                                         mean   0.0556  t(34) =   3.37  p = 0.0019  d = 0.57  BF01 = 0.0643
yes rate                                       mean  -0.0069  t(34) =  -0.39  p = 0.702  d = -0.07  BF01 = 7.08 
 cw rate                                        mean   0.0031  t(34) =   0.22  p = 0.826  d = 0.04  BF01 = 7.44
a no-dis                                         mean  -0.1036  t(34) =  -5.63  p = 2.58e-06  d = -0.95  BF01 = 0.000137 
  yes-dis                                        mean   0.0750  t(34) =   4.03  p = 0.000296  d = 0.68
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; rm -rf res_old; mv res res_old; date -u; cat > batch2.py <<'E'
import sys,time;sys.path.insert(0,"entries/mazor-2020")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,os
if __name__=="__main__":
    F=dc.list_files();tpl=pickle.load(open("tpl.pkl","rb"));am=pickle.load(open("am.pkl","rb"));E=pd.read_pickle("ev.pkl");T=pd.read_pickle("t.pkl");nv=pickle.load(open("nv.pkl","rb"))
    rois=fmri.regions(am,nv);A=dc.sample(T);B=dc.sample(T,last_run_only=False);jobs={**B,**A};jobs["MP02523"]=[1,2,3,4]
    os.makedirs("res",exist_ok=True);jobs={k:v for k,v in jobs.items() if not os.path.exists(f"res/{k}.pkl")};t=time.time()
    for r in fmri.run_participants(F,E,T,jobs,tpl,rois,("pMFC","BA46","vmPFC","precuneus","ventral striatum","FPl","FPm"),variants=set(A)):
        pickle.dump(r,open(f"res/{r['subject']}.pkl","wb"));print(f"{time.time()-t:.0f}",r["subject"],r["runs"],round(r["seconds"]),{k:round(float(v),2) for k,v in r["qc"].items() if k in("mi_-1","t1_corr")},r.get("physio_runs"),r.get("physio_error"),flush=True)
E
v/bin/python batch2.py 2>&1 | tail -50; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; python3 ../mlx.py analysis/makeFig2.mlx | grep -v "^%% $" | grep -n -i -E "auc|AUROC|ttest|trapz|cumsum|hist|included|mean\(" | head -80
```

```
Thu Dec 31 14:03:53 UTC 2026
303 MP02327 [1, 2, 3, 4, 5] 300 {'mi_-1': 0.31, 't1_corr': 0.78} [] None
308 MP02312 [1, 2, 3, 4, 5] 307 {'mi_-1': 0.34, 't1_corr': 0.81} [3, 4] None
309 MP02325 [1, 2, 3, 4, 5] 306 {'mi_-1': 0.3, 't1_corr': 0.82} [0, 1, 2, 3, 4] None
318 MP02324 [1, 2, 3, 4, 5] 317 {'mi_-1': 0.37, 't1_corr': 0.74} [0, 1, 2] None
506 MP02349 [1, 2, 3, 4, 5] 197 {'mi_-1': 0.32, 't1_corr': 0.77} None None
609 MP02338 [1, 2, 3, 4, 5] 305 {'mi_-1': 0.35, 't1_corr': 0.8} [0, 1, 2, 3, 4] None
614 MP02348 [1, 2, 3, 4, 5] 306 {'mi_-1': 0.37, 't1_corr': 0.77} [0, 1, 2, 3, 4] None
615 MP02350 [1, 2, 3, 4, 5] 297 {'mi_-1': 0.3, 't1_corr': 0.81} [0, 1, 2, 3, 4] None
801 MP02353 [1, 2, 3, 4, 5] 294 {'mi_-1': 0.29, 't1_corr': 0.74} [0, 1, 2, 4] None
805 MP02368 [1, 2, 3, 4, 5] 190 {'mi_-1': 0.35, 't1_corr': 0.75} None None
814 MP02367 [1, 2, 3, 4, 5] 200 {'mi_-1': 0.32, 't1_corr': 0.77} None None
910 MP02361 [1, 2, 3, 4, 5] 301 {'mi_-1': 0.32, 't1_corr': 0.83} [0, 1, 2, 3, 4] None
1005 MP02408 [1, 2, 3, 4, 5] 200 {'mi_-1': 0.32, 't1_corr': 0.77} None None
1098 MP02407 [1, 2, 3, 4, 5] 297 {'mi_-1': 0.3, 't1_corr': 0.83} [0, 1, 2, 3, 4] None
1123 MP02440 [1, 2, 3, 4, 5] 309 {'mi_-1': 0.34, 't1_corr': 0.74} [0, 1, 2, 3, 4] None
1209 MP02504 [1, 2, 3, 4, 5] 298 {'mi_-1': 0.32, 't1_corr': 0.78} [0, 1, 2, 3, 4] None
1313 MP02546 [1, 2, 3, 4, 5] 308 {'mi_-1': 0.31, 't1_corr': 0.74} [0, 1, 2, 3, 4] None
1395 MP02333 [1, 2, 3, 4, 5] 297 {'mi_-1': 0.32, 't1_corr': 0.78} [0, 1, 2, 3, 4] None
1419 MP02399 [1, 2, 3, 4, 5] 295 {'mi_-1': 0.29, 't1_corr': 0.81} [0, 1, 2, 3, 4] None
[... 25 more lines not kept]
```

```
7:included_trials = rectpulse((toExclude'==0&toExcludeFromConfAnalyses'==0)+0,40)';
15:meanAUROCDet = [];
16:meanAUROCDis = [];
22:    AccDet = subject.DetCorrect(find(included_trials(s,:)));
23:    AccDis = subject.DisCorrect(find(included_trials(s,:)));
25:    dprimeDet = norminv(nanmean(subject.DetResp(subject.DetSignal == 1 & included_trials(s,:)'))) - ...
26:        norminv(nanmean(subject.DetResp(subject.DetSignal == 0 & included_trials(s,:)')));
28:    dprimeDis = norminv(nanmean(subject.DisResp(subject.DisSignal == 1 & included_trials(s,:)'))) - ...
29:        norminv(nanmean(subject.DisResp(subject.DisSignal == 0 & included_trials(s,:)')));
31:    AUROCDet = extractAUROC(subject.DetSignal,subject.DetResp,subject.DetConf);
33:    AUROCDis = extractAUROC(subject.DisSignal,subject.DisResp,subject.DisConf);
35:    meanAccDet(s) = nanmean(AccDet);
36:    meanAccDis(s) = nanmean(AccDis);
41:    meanAUROCDet(s) = AUROCDet;
42:    meanAUROCDis(s) = AUROCDis;
56:    DisCC = histc(subject.DisConf(subject.DisSignal==1 & subject.DisResp==1 & included_trials(s,:)'),1:6);
57:    DisCA = histc(subject.DisConf(subject.DisSignal==1 & subject.DisResp==0 & included_trials(s,:)'),1:6);
58:    DisAC = histc(subject.DisConf(subject.DisSignal==0 & subject.DisResp==1 & included_trials(s,:)'),1:6);
59:    DisAA = histc(subject.DisConf(subject.DisSignal==0 & subject.DisResp==0 & included_trials(s,:)'),1:6);
60:    DetSignalYes = histc(subject.DetConf(subject.DetSignal==1 & subject.DetResp==1 & included_trials(s,:)'),1:6);
[... 61 more lines not kept]
```

**Agent**

The final batch took 45 minutes, which fits the one-hour limit. One line in the authors' AUROC code sits inside a condition, so I'm reading that, then running the group analysis on the final data.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; python3 ../mlx.py analysis/makeFig2.mlx | grep -v "^%% $" | sed -n '80,102p'; python3 ../mlx.py analysis/BehaviourElaborated.mlx | grep -n -i "auc" | head -40; cd ..; sed -i 's/^import fmri/import warnings;warnings.filterwarnings("ignore")\nimport fmri/' gbase.py; (v/bin/python g1.py > g1.txt; v/bin/python g3.py > g3.txt) & (v/bin/python g2.py > g2.txt) & wait; grep -v "^MP\|^voxels" g1.txt; cat g3.txt | head -8; cat g2.txt | tail -34; date -u
```

```
CAGroup = [CAGroup [0; cumsum(DisCA(end:-1:1))/sum(DisCA)]];
    
  
    %% plot detection
    if sum(subject.DetSignal==0 & subject.DetResp==1)>1
        
        yesAUC(s) = trapz([0; cumsum(DetNoiseYes(end:-1:1))/sum(DetNoiseYes)],...
            [0; cumsum(DetSignalYes(end:-1:1))/sum(DetSignalYes)]);
        
        noAUC(s) = trapz([0; cumsum(DetSignalNo(end:-1:1))/sum(DetSignalNo)],...
            [0; cumsum(DetNoiseNo(end:-1:1))/sum(DetNoiseNo)]);
    
        NoiseNoGroup = [NoiseNoGroup [0; cumsum(DetNoiseNo(end:-1:1))/sum(DetNoiseNo)]];
        SignalNoGroup = [SignalNoGroup [0;
            cumsum(DetSignalNo(end:-1:1))/sum(DetSignalNo)]];
        NoiseYesGroup = [NoiseYesGroup [0; cumsum(DetNoiseYes(end:-1:1))/sum(DetNoiseYes)]];
        SignalYesGroup = [SignalYesGroup [0; cumsum(DetSignalYes(end:-1:1))/sum(DetSignalYes)]];
        
     end
end
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a1.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import detconf as dc,pandas as pd,numpy as np
t=pd.read_pickle("t.pkl");S=dc.sample(t);b=dc.behaviour(t,S)
fa=pd.Series({s:int(((t.subject==s)&t.run.isin(r)&(t.resp=="yes")&(t.correct==0)).sum()) for s,r in S.items()});print(fa.sort_values().head(4).to_dict())
for lbl,mode in (("as defined",None),("zero",0.),("left out",np.nan)):
    c=b.copy()
    if mode is not None: c.loc[fa<=1,["auroc yes","auroc no"]]=mode
    base=(c["auroc clockwise"]+c["auroc anticlockwise"])/2
    print(lbl,"| y-n",round(dc.paired(c["auroc yes"],c["auroc no"])["t"],2),*[(n,round(dc.paired(c["auroc no"],x)["t"],2),round(dc.paired(c["auroc yes"],x)["t"],2),"p",round(dc.paired(c["auroc yes"],x)["p"],4)) for n,x in (("a",base),("b",c["auroc discrimination"]))])
print(b.loc[fa<=1,["auroc yes","auroc no","auroc clockwise","auroc anticlockwise"]])
E
v/bin/python a1.py
cat > g4.py <<'E'
exec(open("gbase.py").read())
D=["1_yes","0_yes","1_no","0_no"];C=["1_clockwise","0_clockwise","1_anticlockwise","0_anticlockwise"]
Wr={**{k+"*1":1 for k in D[:2]},**{k+"*1":-1 for k in D[2:]}};Wq={"yes*2":1,"no*2":1,"clockwise*2":-1,"anticlockwise*2":-1};Wt={**{k+"*1":1 for k in D},**{k+"*1":-1 for k in C}}
pk={"r":[(54,-46,26)],"q":[(60,-43,2),(0,35,47),(9,65,-10)],"t":[]}
def go(lbl,rs,m,w,peaks):
    Y=np.array([con(r,m,w) for r in rs]);t,e,k=fmri.one_sample(Y)
    for sg in (1,-1):
        cl,i=fmri.clusters(sg*t,e,mask,k-1);ok=[c for c in cl if c["p_cluster"]<.05]
        print(lbl,"n",k,"dir",sg,"max",round(i["max_t"],2),i["max_at"],"surviving",[(c["voxels"],c["peak"],round(c["z"],2),round(c["p_cluster"],4),[p for p in peaks if c["mask"][tuple(np.round(fmri.mm_to_vox(fmri.MNI_AFFINE,np.array(p,float))).astype(int))]]) for c in ok] or f"none; largest {cl[0]['voxels'] if cl else 0}")
    b=np.full(mask.shape,np.nan);b[mask]=t;print("    t at printed peaks",[round(float(b[tuple(np.round(fmri.mm_to_vox(fmri.MNI_AFFINE,np.array(p,float))).astype(int))]),2) for p in peaks])
RR=list(R.values())
B=dc.sample(T,last_run_only=False);RB=[pickle.load(open(f"res/{s}.pkl","rb")) for s in B]
for nm,rs in {"main":RR,"physio":[{**r,**r["variant"].get("physiology",{"beta":r["beta"]})} for r in RR],"slice first":[{**r,**r["variant"]["slice timing first"]} for r in RR],"Methods rule":RB}.items():
    print("#",nm);go("resp",rs,"DM1",Wr,pk["r"]);go("quad",rs,"QC",Wq,pk["q"]);go("conf x task",rs,"DM1",Wt,[])
E
v/bin/python g4.py
```

```
{'MP02333': 1, 'MP02341': 4, 'MP02378': 6, 'MP02332': 7}
as defined | y-n 8.29 ('a', np.float64(-5.63), np.float64(4.03), 'p', np.float64(0.0003)) ('b', np.float64(-5.45), np.float64(4.21), 'p', np.float64(0.0002))
zero | y-n 7.84 ('a', np.float64(-4.2), np.float64(1.41), 'p', np.float64(0.1676)) ('b', np.float64(-4.13), np.float64(1.49), 'p', np.float64(0.1449))
left out | y-n 8.05 ('a', np.float64(-5.41), np.float64(3.91), 'p', np.float64(0.0004)) ('b', np.float64(-5.22), np.float64(4.07), 'p', np.float64(0.0003))
         auroc yes  auroc no  auroc clockwise  auroc anticlockwise
subject                                                           
MP02333   0.974576  0.625359         0.910256              0.88587
voxels without data 0
# main
resp n 35 dir 1 max 4.49 (9, -7, 68) surviving none; largest 14
resp n 35 dir -1 max 3.85 (-30, -91, 5) surviving none; largest 4
    t at printed peaks [4.14]
quad n 35 dir 1 max 4.81 (6, 35, 32) surviving [(45, (6, 35, 32), 4.17, 0.0245, [])]
quad n 35 dir -1 max 3.95 (51, -4, -7) surviving none; largest 4
    t at printed peaks [1.94, 2.99, 3.26]
conf x task n 35 dir 1 max 4.49 (-42, -49, 2) surviving none; largest 10
conf x task n 35 dir -1 max 3.73 (-6, 50, 50) surviving none; largest 3
    t at printed peaks []
# physio
resp n 35 dir 1 max 5.73 (51, -46, 26) surviving [(40, (51, -46, 26), 4.76, 0.0231, [(54, -46, 26)])]
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/mazor-2020/fmri.py <<'E'


# ---------------------------------------------------------------- contrasts over participants

DET = ["1_yes", "0_yes", "1_no", "0_no"]
DIS = ["1_clockwise", "0_clockwise", "1_anticlockwise", "0_anticlockwise"]


def _w(plus, minus=(), tail=""):
    return {**{k + tail: 1 for k in plus}, **{k + tail: -1 for k in minus}}


# M6 to M8; names are signal_response, with *1 and *2 for the linear and quadratic confidence modulators
CONTRASTS = {
    "confidence": ("DM1", _w(DET + DIS, (), "*1")),
    "confidence by task": ("DM1", _w(DET, DIS, "*1")),
    "confidence by response": ("DM1", _w(DET[:2], DET[2:], "*1")),                       # yes minus no
    "confidence by orientation": ("DM1", _w([DIS[0], DIS[1]], [DIS[2], DIS[3]], "*1")),  # clockwise minus anticlockwise
    "task": ("DM1", _w(DET, DIS)),
    "quadratic by task": ("QC", _w(["yes", "no"], ["clockwise", "anticlockwise"], "*2")),
    "response, linear, QC-DM": ("QC", _w(["yes"], ["no"], "*1")),
    "confidence, correct trials": ("GC", {"correct*1": 1}),
    "correct trials, main effect": ("GC", {"correct": 1}),
}


def contrast(names, beta, weights, whole=False):
    """Weighted sum of betas. Weights are rebalanced over the regressors a participant has (O6a); with `whole`, a
    participant who lacks one gets a missing value (O6b)."""
    out = 0.0
    for sign in (1, -1):
        want = [k for k, v in weights.items() if np.sign(v) == sign]
        have = [names.index(k) for k in want if k in names]
        if want and (not have or (whole and len(have) < len(want))):
            return np.full(np.shape(beta)[1:], np.nan)
        if want:
            out = out + sign * np.mean([beta[i] for i in have], 0)
    return out


def group_map(results, name, whole=False):
    model, w = CONTRASTS[name]
    return np.array([contrast(*r["beta"][model], w, whole) for r in results])


def region_values(results, region, name, mask=None, whole=False):
    """A contrast in a region, one value per participant: from the model of its mean series (O7a), or, with the
    region's `mask` over the ICV voxels, from the mean of the voxels' betas (O7b)."""
    model, w = CONTRASTS[name] if isinstance(name, str) else name
    if mask is not None:
        return np.array([contrast(r["beta"][model][0], r["beta"][model][1][:, mask].mean(1), w, whole) for r in results])
    return np.array([contrast(*r["roi"][region, model], w, whole) for r in results], float)


def confidence_curves(results, region, mask=None):
    """CC-DM betas, participants by response (yes, no, clockwise, anticlockwise) by confidence level (M9, M10)."""
    out = np.full((len(results), 4, 6), np.nan)
    for i, r in enumerate(results):
        for j, resp in enumerate(dc.RESPONSES):
            model = "CC detection" if j < 2 else "CC discrimination"
            if mask is None:
                names, b = r["roi"][region, model]
            else:
                names, b = r["beta"][model][0], r["beta"][model][1][:, mask].mean(1)
            for lv in range(6):
                if f"{resp}{lv + 1}" in names:
                    out[i, j, lv] = b[names.index(f"{resp}{lv + 1}")]
    return out


def coefficients(curves):
    """Linear and quadratic coefficients (M10) and their combinations over participants, as compareCoefs.m makes them."""
    import warnings
    c = np.array([[dc.quadratic(v) for v in p] for p in curves])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        det, dis = np.nanmean(c[:, :2], 1), np.nanmean(c[:, 2:], 1)
        out = {}
        for k, name in enumerate(("linear", "quadratic")):
            out[name] = {"all": np.nanmean(c[:, :, k], 1), "detection": det[:, k], "discrimination": dis[:, k],
                         "task": det[:, k] - dis[:, k], "response": c[:, 0, k] - c[:, 1, k], "yes": c[:, 0, k],
                         "no": c[:, 1, k]}
    return out


def cross_classify(betas):
    """Mean of the two cross-classification accuracies, minus chance. Kinds are hits, correct rejections, high and low
    confidence; each run is left out in turn, the classifier trained on the other runs of one pair and tested on the
    left-out run of the other pair (make_design_xclass_cv), a linear SVM with C = 1 (The Decoding Toolbox's default)."""
    from sklearn.svm import SVC
    acc = []
    for train, test in (((0, 1), (2, 3)), ((2, 3), (0, 1))):
        hit = []
        for k in range(len(betas)):
            rest = np.delete(np.arange(len(betas)), k)
            x = np.concatenate([betas[rest, j] for j in train])
            y = np.repeat([1, 0], len(rest))
            ok = ~np.isnan(x).any(1)
            clf = SVC(kernel="linear", C=1.0).fit(x[ok], y[ok])
            for j, label in zip(test, (1, 0)):
                if not np.isnan(betas[k, j]).any():
                    hit.append(clf.predict(betas[k, j][None])[0] == label)
        acc.append(np.mean(hit))
    return np.mean(acc) - .5


def _match(subject):
    files, tpl = _shared["args"]
    return subject, preprocess(files, subject, [1], tpl, unwarp_sign=None)["qc"]


def run_polarity(files, tpl, subjects, workers=4):
    """Match (mutual information) of the first volume to the structural image with the field-map shift added (1),
    subtracted (-1) and left out (0)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_start,
                             initargs=(files, tpl)) as pool:
        return {s: {k: q[f"mi_{k}"] for k in (-1, 0, 1)} for s, q in pool.map(_match, subjects)}
E
cd $TMPDIR/w; cat > e5.py <<'E'
import sys;sys.path.insert(0,"entries/mazor-2020")
import detconf as dc,pandas as pd,numpy as np,fmri
t=pd.read_pickle("t.pkl");E=pd.read_pickle("ev.pkl");F=dc.list_files();s="MP02523"
v,a=fmri.load_run(F,s,5);m=v[...,0]>v[...,0].mean();y=v[m][::7].T.astype(float)
w=fmri.Whitener(1,[.2]);yw=w(y);q0=w(np.ones((179,1)));q0/=np.linalg.norm(q0);yw-=q0@(q0.T@yw)
def X(r):
    tt,e,_=fmri.model_events(E,t,s,[r]);x=w(np.stack([fmri.regressor(tt[~tt.missed]["at"],4.3,1.,179)]+[fmri.regressor(e[e.key_id.isin(k)]["at"],0,1.,179) for k in((50,),(51,),(54,55))],1));return x-q0@(q0.T@x)
def r2(x): q,_=np.linalg.qr(x);return ((q.T@yw)**2).sum(0)/(yw**2).sum(0)
A,B=X(5),X(6);ab=r2(np.hstack([A,B]));print("unique to 5:",(ab-r2(B)).mean().round(4),np.percentile(ab-r2(B),99).round(3),"unique to 6:",(ab-r2(A)).mean().round(4),np.percentile(ab-r2(A),99).round(3))
S=dc.sample(t);b=dc.behaviour(t,S);z=b.copy();z.loc["MP02333",["auroc yes","auroc no"]]=0
for x in("auroc clockwise","auroc anticlockwise"):print(x,round(dc.paired(z["auroc no"],z[x])["t"],2),round(dc.paired(z["auroc yes"],z[x])["t"],2))
st=lambda n:np.concatenate([z[n]]);import scipy.stats as ss
E
v/bin/python e5.py; sed -n 1,60p $OLDPWD/entries/fouke-2025/reproduce_fouke_2025.ipynb | head -5; grep -n "install\|setup" $OLDPWD/tools/entry.py | head; grep -n "Literal\|MAX_LIT\|literal" $OLDPWD/tools/entry.py | head
```

```
unique to 5: 0.0294 0.126 unique to 6: 0.0247 0.079
auroc clockwise -3.97 1.38
auroc anticlockwise -3.88 1.3
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "55a2264c",
26:notebook through a Jupyter kernel installed in that environment, in the entry
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
651:                ["uv", "pip", "install", "--quiet", "--python", str(python),
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
22:- no notebook or helper embeds a large literal array or an encoded image, or
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
498:        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
Shell cwd was reset to
```

**Agent**

`MP02523`'s run 5 images fit events run 5 best, so its events run 6 simply has no images. Now the first notebook: data checks, behaviour and simulations.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/build; cat > $TMPDIR/w/build/common.py <<'E'
import nbformat as nbf,yaml,textwrap
CL={c["id"]:c for c in yaml.safe_load(open("claims/mazor-2020.yaml"))["claims"]}
class NB:
    def __init__(s): s.c=[]
    def md(s,t): s.c.append(nbf.v4.new_markdown_cell(textwrap.dedent(t).strip()))
    def code(s,t,*tags): 
        c=nbf.v4.new_code_cell(textwrap.dedent(t).strip()); 
        if tags: c.metadata["tags"]=list(tags)
        s.c.append(c)
    def claim(s,i,title,extra=""): s.md(f"### {title}\n\n`{i}`: {' '.join(CL[i]['statement'].split())}\n\n"+textwrap.dedent(extra).strip())
    def save(s,p):
        n=nbf.v4.new_notebook(cells=s.c,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
        for i,c in enumerate(n.cells): c["id"]=f"c{i:03d}"
        nbf.write(n,p)
HEAD='''**Paper.** Mazor M, Friston KJ, Fleming SM (2020). Distinct neural contributions to metacognition for detecting,
but not discriminating visual stimuli. *eLife* 9:e53900. [doi:10.7554/elife.53900](https://doi.org/10.7554/elife.53900).
The claims file was written from the published article as PubMed Central serves it (PMC7170652), with its appendices.

**Dataset.** [OPENNEURO:ds003669](https://openneuro.org/datasets/ds003669/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds003669.v1.0.0. The paper cites no version. This is the only published snapshot. Every file is
read from the address the archive's API gives for that snapshot; the `id` of each kind of file read is printed below.
'''
E
cat > $TMPDIR/w/build/nb1.py <<'E'
import sys,os;sys.path.insert(0,os.path.dirname(__file__));from common import *
n=NB()
T1=[("performance-matched","tested"),("responses-balanced","tested"),("highest-confidence-most-common","tested"),("confidence-higher-for-yes","tested"),("maximum-confidence-share","tested"),("auroc2-yes-above-no","tested"),("auroc2-no-below-discrimination","tested"),("auroc2-equal-for-orientations","tested"),("rt-correct-faster","tested"),("rt-yes-faster","tested"),("button-presses-equal","tested"),("zroc-slopes","tested"),("model-sdt","tested, simulation"),("model-dynamic-criterion","tested, simulation"),("model-attention-monitoring","tested, simulation")]
n.md("# Mazor, Friston and Fleming (2020) from ds003669, part 1: data checks, behaviour and models\n\n"+HEAD+'''
**What the dataset holds.** 46 participants with a structural image, field maps and five runs of BOLD, and events files
for 47 names. It has no README, no participants table, no description of the events columns and no physiological
recordings. Part 2 (`fmri_mazor_2020.ipynb`) tests the imaging claims.

**Method.** M1, O1 and so on are the numbered notes in the opening comment of `claims/mazor-2020.yaml`. The code of the paper
is github.com/matanmazor/detectionVsDiscrimination_fMRI at commit 300b454.

| Claim | Status here |
|---|---|
'''+"\n".join(f"| {a} | {b} |" for a,b in T1)+'''
| the other 23 claims | tested in part 2 |

No claim is blocked.''')
n.code('''
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import detconf as dc
import fmri
import models

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 120)

files = dc.list_files()
events = dc.load_events(files)
trials = dc.trials_of(events)
print(f"dataset {dc.DATASET} version {dc.VERSION}: {len(files)} files, {sum(f['size'] for f in files.values()) / 1e9:.1f} GB")
''')
n.md("## Data check")
n.code('''
kinds = pd.Series([n.split("_")[-1] if n.startswith("sub-") else n for n in files]).value_counts()
print("Files of each kind:"); print(kinds.to_string())
names = sorted({n.split("/")[0][4:] for n in files if n.startswith("sub-")})
print("\\nParticipants named:", len(names), "| with BOLD:", len({n.split("/")[0] for n in files if n.endswith("bold.nii")}))
one = "sub-MP02312/func/sub-MP02312_task-detectdiscrim_run-01"
print("ids, for example:", files[one + "_events.tsv"]["id"], files[one + "_bold.nii"]["id"])
print("\\nEvents columns:", list(events.columns[2:]))
print("Rows by trial_type:", events.trial_type.value_counts().to_dict())
g = trials.groupby(["subject", "run"])
print("Trials per run:", g.size().unique(), "| detection trials per run:", g.detection.sum().unique(),
      "| blocks of one task each:", bool((trials.groupby(["subject", "run", "block"]).detection.nunique() == 1).all()))
print("Trials by task and stimulus:", trials.groupby(["task", "stimulus"]).size().to_dict())
for c, unit in (("response_time", "s"), ("confidence", "level"), ("onset", "s"), ("duration", "s")):
    print(f"{c}: {trials[c].min():.2f} to {trials[c].max():.2f} {unit}, missing {int(trials[c].isna().sum())}")
print("Missed trials:", int(trials.missed.sum()), "of", len(trials), "| answered later than 1.5 s:", int((trials.response_time > 1.5).sum()))
print("Presses by key:", events.key_id.value_counts().to_dict())
''',"sanity")
n.md('''
The task design is as the paper describes it: 80 trials per run, 40 of each task in its own block, half of the detection
trials without a grating, confidence from 1 to 6. The codes are not described in the dataset. `trial_type` shows them: in
discrimination 1 is C (clockwise) and 3 is A (anticlockwise), and in detection the response is 1 for yes and 0 for no,
which agrees with `makeEventsTSV.m` in the paper's code. The answer window was 1.5 s; response times run from stimulus onset.

**One participant is deposited twice.** `sub-MP02340` has the same events as `sub-MP02319`, and no images.''')
n.code('''
a, b = (events[events.subject == s].drop(columns="subject").reset_index(drop=True) for s in ("MP02319", "MP02340"))
print("rows:", len(a), len(b), "| every value identical:", a.equals(b))
for s in ("MP02319", "MP02340"):
    print(s, "events files", sum(f"sub-{s}/" in n and n.endswith("events.tsv") for n in files), "| image files",
          sum(f"sub-{s}/" in n and n.endswith(".nii") for n in files))
keys = trials.groupby(["subject", "run"]).apply(lambda g: hash(tuple(g.stimulus) + tuple(g.response_time.fillna(-1))), include_groups=False)
print("runs whose stimuli and response times equal another run's:", [k for k in keys.index[keys.duplicated(keep=False)]])
''',"finding-duplicate-participant")
n.md('''
`sub-MP02340` is left out below. No other run is repeated.

**The onsets of two participants are on another clock.** The first trial of a run starts at 26.83 to 26.89 s in the files
of 45 names, and at 10.03 or 10.08 s in those of MP02376 and MP02408. The difference is 16.8 s, five volumes. The images say
which clock is which: trials and button presses should explain most of the BOLD signal when they are placed correctly.''')
n.code('''
first = trials.groupby(["subject", "run"]).onset.min()
print("first onset of a run, s:", first.round(1).value_counts().to_dict())
print("runs that start before 20 s:", sorted({s for s, _ in first.index[first < 20]}))

def explained(subject, run, moves):
    """Mean share of a run's brain signal that trials and presses explain, with the onsets moved; first five volumes dropped."""
    v, _ = fmri.load_run(files, subject, run)
    y = v[v[..., 0] > v[..., 0].mean()][::15].T.astype(float)
    w = fmri.Whitener(1, [.2]); c = w(np.ones((len(y), 1))); c /= np.linalg.norm(c)
    y = w(y); y -= c @ (c.T @ y)
    out = []
    for m in moves:
        t = trials[(trials.subject == subject) & (trials.run == run) & ~trials.missed]
        k = events[(events.subject == subject) & (events.run == run) & events.key_id.notna()]
        x = [fmri.regressor(t.onset + m, 4.3, 1.0, len(y))]
        x += [fmri.regressor(k[k.key_id.isin(keys)].onset + m, 0, 1.0, len(y)) for keys in ((50,), (51,), (54, 55))]
        x = w(np.stack(x, 1)); x -= c @ (c.T @ x)
        q, _ = np.linalg.qr(x)
        out.append((((q.T @ y) ** 2).sum(0) / (y ** 2).sum(0)).mean())
    return np.array(out)

moves = np.array([-33.6, -25.2, -16.8, -8.4, 0, 8.4, 16.8])
print("\\nonsets moved by (s):  ", moves)
for s in ("MP02312", "MP02350", "MP02376", "MP02408"):
    r = np.mean([explained(s, k, moves) for k in (1, 2)], 0)
    print(f"{s}, runs 1 and 2:", r.round(3), "best at", moves[r.argmax()])
''',"finding-onset-clocks")
n.md('''
With the first five volumes dropped, the onsets of the other participants fit when 16.8 s are taken off, so they count from
the first volume in the file, as BIDS asks. Those of MP02376 and MP02408 fit as they are, so they count from the sixth volume.
An analysis that takes the files as given places the events of these two participants 16.8 s early. The authors' own design
files (`analyzed/DM431555/*/SPM.mat`) agree: they take 16.767 s off the onsets of 34 participants and add 0.033 s to those
of MP02376, the 0.033 s being the stimulus. M5 of the claims file, read from the experiment's code, has every onset counted
from the sixth volume, which holds for these two participants only; the data are followed here. Part 2 repeats the check in every run.

**The slice times are empty, and one events file has no images.**''')
n.code('''
import json
from concurrent.futures import ThreadPoolExecutor
side = [n for n in files if n.endswith("_bold.json") and n.startswith("sub-")]
with ThreadPoolExecutor(12) as pool:
    meta = [json.loads(dc.get(files[n]["url"])) for n in side] if False else [json.loads(b) for b in pool.map(lambda n: dc.get(files[n]["url"]), side)]
print("BOLD sidecars:", len(meta), "| slices listed:", {len(m["SliceTiming"]) for m in meta},
      "| distinct slice times:", {v for m in meta for v in m["SliceTiming"]}, "| repetition times:", {m["RepetitionTime"] for m in meta})
im = fmri.nifti(dc.get(files[one + "_bold.nii"]["url"]))
print("one BOLD file: shape", im.shape, "| voxel size and time step in the header:", [round(float(v), 3) for v in im.header.get_zooms()],
      "| slice order code:", int(im.header["slice_code"]))
''',"finding-slice-timing")
n.md('''
All 48 slices are said to be taken at time 0, in a sequence that took 3.36 s to cover them one after another (the header's time
step, 0.07 s, is the time of one slice). The slice order is therefore not in the dataset. Part 2 takes it from the paper's
code (`project_params.mat`: 1 to 48).''')
n.code('''
ev = {n.split("_task")[0].split("/")[-1] + n[-14:-11] for n in files if n.endswith("events.tsv")}
runs_with = lambda tail: {(n.split("/")[0][4:], int(n.split("run-")[1][:2])) for n in files if n.endswith(tail)}
print("events files without BOLD:", sorted(runs_with("events.tsv") - runs_with("bold.nii")))
print("BOLD files without events:", sorted(runs_with("bold.nii") - runs_with("events.tsv")))
print("described:", [n for n in files if n.endswith(("events.json", "participants.tsv", "README"))] or "no events.json, participants.tsv or README")
''',"finding-missing-descriptions")
n.md('''
`sub-MP02523` has a sixth events file and five runs of images.

## Who is kept (M1)

Motion is measured by registering each volume to the first kept volume of its run (O1a: the largest shift along an axis).''')
n.code('''
people = {s: sorted(trials[trials.subject == s].run.unique()) for s in trials.subject.unique() if s != "MP02340"}
people["MP02523"] = [1, 2, 3, 4, 5]
moved = fmri.run_motion(files, people)
far = {k: float(np.abs(m[:, :3]).max()) for k, m in moved.items()}
span = {k: float(np.ptp(m[:, :3], axis=0).max()) for k, m in moved.items()}
print(f"runs measured: {len(far)}; largest shift from the first volume, mm: median {np.median(list(far.values())):.2f}, max {max(far.values()):.2f}")
print("runs over 4 mm by displacement (a):", {k: round(v, 1) for k, v in far.items() if v > 4})
print("runs over 4 mm by range (b):", {k: round(v, 1) for k, v in span.items() if v > 4})

main = dc.sample(trials, far)
others = {"confidence rule over all data (Methods)": dc.sample(trials, far, last_run_only=False),
          "rates over the whole run (O1b)": dc.sample(trials, far, per="run"),
          "motion by range (O1b)": dc.sample(trials, span)}
def tell(s):
    c = pd.Series([len(v) for v in s.values()]).value_counts().sort_index(ascending=False)
    return f"{len(s)} participants, by usable runs {c.to_dict()}"
print("\\nThe paper:                                35 participants, by usable runs {5: 15, 4: 14, 3: 5, 2: 1}")
print("confidence rule on the last run (the code):", tell(main))
for k, v in others.items():
    print(f"{k + ':':42s}", tell(v), "| added", sorted(set(v) - set(main)), "lost", sorted(set(main) - set(v)))
print("\\nruns dropped among those kept:", {s: sorted(set(people[s]) - set(r)) for s, r in main.items() if len(r) < 5})
''',"finding-exclusion-rule")
n.md('''
The Methods drop a participant who gave one confidence level in more than 80% of trials. Applied over a participant's data, that
rule keeps 39 people. `excludeSubjects.m` computes the matrix over all runs but then tests the matrix of the last run, and with that the
35 participants and every count of usable runs in the paper come out. The authors' design files name the same 35 people and runs.
O1 says the counts decide, so this sample is used, and results in the other samples are printed beside it. Two runs lie exactly on the 80%
limit for one response; the code's comparison in floating point drops one (MP02332, run 4) and keeps the other (MP02333, run 3).

## Behaviour''')
n.code('''
data = {"the paper's 35": dc.behaviour(trials, main), **{k: dc.behaviour(trials, v) for k, v in others.items()}}
b = data["the paper's 35"]
print("participants", len(b), "| trials per participant", b.trials.min(), "to", b.trials.max(), "| total", b.trials.sum())

def every(name, a, c=None, against=0.0):
    """The same paired test in each sample."""
    for k, d in data.items():
        print(dc.show(f"{name} [{k[:26]}]"[:46], dc.paired(d[a], None if c is None else d[c], against)))
''')
def sec(i,title,code,res,extra=""):
    n.claim(i,title,extra); n.code(code,"claim:"+i); n.md(res)
sec("performance-matched","Performance",'''
print(b[["accuracy detection", "accuracy discrimination", "dprime detection", "dprime discrimination"]].agg(["mean", "std", "min", "max"]).round(3).to_string())
every("accuracy, det - dis", "accuracy detection", "accuracy discrimination")
every("d', det - dis", "dprime detection", "dprime discrimination")
''','''**Result: reproduced.** Accuracy is 75.1% in detection and 76.1% in discrimination (t(34) = -0.90, p = 0.37, BF01 = 5.15), and d' is
1.48 and 1.50 (t(34) = -0.30, p = 0.76). All four means are within tolerance and no sample shows a difference.''')
sec("responses-balanced","Balance of responses",'''
print(b[["rate detection", "rate discrimination"]].rename(columns={"rate detection": "yes", "rate discrimination": "clockwise"}).agg(["mean", "std", "min", "max"]).round(3).to_string())
every("rate of yes - 0.5", "rate detection", against=.5)
every("rate of clockwise - 0.5", "rate discrimination", against=.5)
''','''**Result: reproduced.** The rate of yes is 0.493 (SD 0.10, t(34) = -0.39, p = 0.70) and of clockwise 0.503 (t(34) = 0.22, p = 0.83).''')
sec("highest-confidence-most-common","The most frequent confidence rating",'''
for label, share in (("trials per participant", False), ("proportion of each participant's responses (variant)", True)):
    m = pd.DataFrame({r: [(b[f"count {r} {k}"] / (b[[f"count {r} {j}" for j in range(1, 7)]].sum(axis=1) if share else 1)).mean()
                          for k in range(1, 7)] for r in dc.RESPONSES}, index=range(1, 7)).T
    print(f"mean {label}, by confidence level"); print(m.round(3).to_string()); print("most frequent:", m.idxmax(axis=1).to_dict(), "\\n")
fig, ax = plt.subplots(figsize=(6, 3))
for r, c in zip(dc.RESPONSES, ("tab:blue", "tab:red", "tab:green", "tab:orange")):
    ax.plot(range(1, 7), [b[f"count {r} {k}"].mean() for k in range(1, 7)], "o-", color=c, label=r)
ax.set(xlabel="confidence", ylabel="mean trials", title="All points shown (range printed above)"); ax.legend(); plt.show()
''','''**Result: reproduced.** Level 6 has the highest mean count for yes, no, clockwise and anticlockwise, and also the highest mean proportion.''')
sec("confidence-higher-for-yes","Confidence in yes and no",'''
print(b[["confidence yes", "confidence no"]].mean().round(3).to_dict())
every("mean confidence, yes - no", "confidence yes", "confidence no")
''','''**Result: reproduced.** Mean confidence is 0.62 levels higher for yes (t(34) = 4.82, p < 0.0001; the paper prints 4.85).''')
sec("maximum-confidence-share","The share of maximum ratings",'''
yes, no = (trials[(trials.resp == r) & ~trials.missed] for r in ("yes", "no"))
used = lambda x: x[[r in main.get(s, []) for s, r in zip(x.subject, x.run)]]
print("share with confidence 6, (a) mean over participants:", b[["top yes", "top no"]].mean().round(3).to_dict())
print("share with confidence 6, (b) all trials pooled:      yes", round((used(yes).confidence == 6).mean(), 3), "no", round((used(no).confidence == 6).mean(), 3))
every("share of 6, yes - no", "top yes", "top no")
every("confidence below 6, yes - no", "confidence below 6 yes", "confidence below 6 no")
''','''**Result: reproduced.** Reading (a) gives 45.5% and 26.2% (t(34) = 5.63), within tolerance of 46% and 26%. Without the highest ratings the
difference stays (t(34) = 2.39, p = 0.022). Both t-values are the paper's.''')
sec("auroc2-yes-above-no","Metacognitive sensitivity, yes against no",'''
print("mean AUROC2:", b[[f"auroc {r}" for r in dc.RESPONSES]].mean().round(3).to_dict(), "| missing:", int(b[[f"auroc {r}" for r in dc.RESPONSES]].isna().sum().sum()))
every("AUROC2, yes - no", "auroc yes", "auroc no")
''','''**Result: reproduced.** The mean area is 0.78 for yes and 0.60 for no (t(34) = 8.29, p < 0.00001; the paper prints 7.83, see the next claim).''')
sec("auroc2-no-below-discrimination","Metacognitive sensitivity against discrimination",'''
for k, d in data.items():
    d["base a"] = (d["auroc clockwise"] + d["auroc anticlockwise"]) / 2
    d["base b"] = d["auroc discrimination"]
for reading in "ab":
    every(f"({reading}) no - dis", "auroc no", f"base {reading}")
    every(f"({reading}) yes - dis", "auroc yes", f"base {reading}")

fa = pd.Series({s: int(((trials.subject == s) & trials.run.isin(r) & (trials.resp == "yes") & (trials.correct == 0)).sum()) for s, r in main.items()})
print("\\nparticipants with at most one false alarm:", fa[fa <= 1].to_dict(), "| next lowest:", int(fa[fa > 1].min()))
z = b.copy(); z.loc[fa <= 1, ["auroc yes", "auroc no"]] = 0.0
print("their two detection areas set to 0, as makeFig2.m leaves them:")
print(dc.show("yes - no", dc.paired(z["auroc yes"], z["auroc no"])))
for reading in "ab":
    print(dc.show(f"({reading}) no - dis", dc.paired(z["auroc no"], z[f"base {reading}"])))
    print(dc.show(f"({reading}) yes - dis", dc.paired(z["auroc yes"], z[f"base {reading}"])))
''','''**Result: partially reproduced.** The area for no is below the discrimination baseline under both readings (t(34) = -5.63 and -5.45). The
area for yes is above it, and here the difference is significant (0.075, t(34) = 4.03, p = 0.0003, and 4.21), where the paper reports
t(34) = 1.84, p = 0.07. A slip in the paper's figure code offers an explanation. `makeFig2.mlx` computes the two detection areas only for participants with
more than one false alarm, and MATLAB fills the entry it skips with 0. MP02333 has one false alarm. With zeros for that participant yes
against no gives t = 7.84, close to the printed 7.83, and yes no longer differs from discrimination (t = 1.41 and 1.49). The two printed values against discrimination are
not matched exactly this way (-4.20 against -4.89, 1.41 against 1.84), so the explanation is likely, not shown.''')
sec("auroc2-equal-for-orientations","Metacognitive sensitivity, the two orientations",'''
every("AUROC2, clockwise - anticlockwise", "auroc clockwise", "auroc anticlockwise")
''','''**Result: reproduced.** The areas differ by 0.001 (t(34) = 0.06, p = 0.95, BF01 = 7.6), the paper's values.''')
rt='''
for r, label in (("rt", "(a) mean of raw times"), ("logrt", "(b) exponential of the mean log time")):
    v = b[[f"{r} %s", f"{r} %s"]]
    v = v if r == "rt" else 1000 * np.exp(v)
    print(label, "ms:", v.mean().round(0).to_dict(), "SD", v.std().round(0).to_dict())
every("log time, %s - %s", "logrt %s", "logrt %s")
'''
sec("rt-correct-faster","Response times, correct and incorrect",rt%("correct","incorrect","incorrect","correct","incorrect","correct"),'''**Result: reproduced.** Correct responses take 850 ms and incorrect ones 939 ms (reading a), within 1 ms of the paper, and the
log times differ (t(34) = 10.49, p < 0.00001).''')
sec("rt-yes-faster","Response times, yes and no",rt%("yes","no","no","yes","no","yes"),'''**Result: reproduced.** Yes takes 850 ms and no 896 ms (reading a), the paper's means, and the log times differ (t(34) = 3.37, p = 0.002; the paper prints 3.16).''')
sec("button-presses-equal","Button presses",'''
p = dc.presses(events, trials, main)
print("mean presses by task and confidence"); print(p.mean().unstack("confidence").round(2).to_string())
print("participants with a value at each level:", p.notna().sum().unstack("confidence").to_dict("list"))
for k in range(1, 7):
    print(dc.show(f"confidence {k}, det - dis", dc.paired(p["detection"][k], p["discrimination"][k])))
''','''**Result: reproduced.** Levels 1 and 6 take 2.5 to 2.8 presses and levels 3 and 4 take 1.8 to 1.9, in both tasks. No level differs between tasks
(smallest uncorrected p = 0.14).''')
sec("zroc-slopes","zROC slopes",'''
slopes = {}
for pad, how in ((0.0, "(i) points at 0 or 1 left out"), (0.1, "(ii) 0.1 added to every count")):
    for task in ("discrimination", "detection"):
        z = np.array([dc.zroc(dc.scale_counts(trials, s, r, task), pad) for s, r in main.items()])
        s_mean, r2 = dc.line(*np.nanmean(z, 0))
        each = np.array([dc.line(*v) for v in z]); slopes[pad, task] = each[:, 0]
        print(f"{how:32s} {task:15s} (a) mean curve: slope {s_mean:.3f}, R2 {r2:.3f} | (b) per participant: mean slope {np.nanmean(each[:, 0]):.3f}, "
              f"SD {np.nanstd(each[:, 0], ddof=1):.3f}, R2 {np.nanmean(each[:, 1]):.3f} | points used {int((~np.isnan(z[:, 0])).sum())} of {z[:, 0].size}")
    print(dc.show("    slope, det - dis", dc.paired(slopes[pad, "detection"], slopes[pad, "discrimination"])))
''','''**Result: reproduced.** The slope for discrimination is 1.01 under all four readings (1.007 to 1.015) and for detection 0.68 to 0.71, lower by about 0.3 with
p < 0.001. The mean curves are close to straight (R2 of 0.99 or more).''',"The method and its readings are in the claim's criterion. A rate is of trials at or above each of 11 criteria on the 12-step scale.")
n.md("## The three models\n\nSeeds come from the claim (`zlib.crc32`), and each simulation is repeated with the seed plus 1000 to 4000.")
n.code('''
SEEDS = (0, 1000, 2000, 3000, 4000)
def rng(claim, k=0):
    return np.random.default_rng(zlib.crc32(f"mazor-2020/{claim}".encode()) + k)
def quad(c):
    return "  ".join(f"{r} {dc.paired(c[:, i, 1])['mean']:+.4f} (t {dc.paired(c[:, i, 1])['t']:+.1f})" for i, r in enumerate(dc.RESPONSES))
''')
sec("model-sdt","Static signal detection",'''
for k in SEEDS:
    c = models.static(rng("model-sdt", k)); equal = models.static(rng("model-sdt", k + 1), 1.0)
    print(f"seed +{k}: quadratic", quad(c))
    print("   yes above the others, t:", [round(dc.paired(c[:, 0, 1], c[:, i, 1])["t"], 1) for i in (1, 2, 3)],
          "| signal SD 1: yes - no", {a: float(round(v, 4)) for a, v in dc.paired(equal[:, 0, 1], equal[:, 1, 1]).items() if a in ("mean", "t", "p")})
''','''**Result: reproduced.** Under the claim's seed the quadratic coefficient for yes is 0.574, against -0.037 to 0.054 for the other responses (t above 34 for each), and with
equal variances yes and no do not differ (p = 0.13). With one of the four other seeds the equal-variance difference is just significant (p = 0.038), at
a fiftieth or less of the size, which would make the claim partially reproduced, so the outcome is marked as sensitive to the seed.''',
"The log ratio is natural, as in Equation 4; the code's base 2 only scales it.")
sec("model-dynamic-criterion","Dynamic criterion",'''
settings = {"Appendix 10": {}, "Appendix values, the code's search for the criterion": {"rule": "minimum"}, "Appendix, signed ratio": {"signed": True},
            "the code": dict(sds=(1.15, .85), start=(1.0, 1.3), rule="minimum", signed=True)}
for name, kw in settings.items():
    for k in SEEDS:
        c = models.dynamic(rng("model-dynamic-criterion", k), **kw)
        det, dis = dc.paired(np.nanmean(c[:, :2, 1], 1)), dc.paired(np.nanmean(c[:, 2:, 1], 1))
        print(f"{name:52s} seed +{k:<4d} detection {det['mean']:+.4f} (t {det['t']:+.1f}, p {det['p']:.3g}) | discrimination {dis['mean']:+.4f} (t {dis['t']:+.1f}, p {dis['p']:.3g})")
''','''**Result: reproduced.** With Appendix 10 the quadratic coefficient is positive in detection (0.0105, t(34) = 3.5, p = 0.0015) and not in discrimination
(-0.013, p = 0.09), and all five seeds agree. The published code's own values give the same (0.036, p = 0.0002, and 0.0007, p = 0.92; one of its five seeds misses in detection, p = 0.057).
The result needs the Appendix's rule for the criterion, the rightmost crossing: with the Appendix's distributions and the
code's grid search, which can land on the other crossing, detection shows no effect (p = 0.93).''',
"The criterion is the rightmost point where the two estimated distributions are equally likely (Appendix 10, before Equation 14); the same rule is used in discrimination.")
sec("model-attention-monitoring","Attention monitoring",'''
for name, means in (("Appendix 11", (.5, 2.0)), ("the code", (.25, 1.0))):
    for k in SEEDS:
        c = models.attention(rng("model-attention-monitoring", k), means)
        lin = dc.paired(c[:, 0, 0], c[:, 1, 0])
        print(f"{name:12s} seed +{k:<4d} quadratic", quad(c), "| p max", f"{max(dc.paired(c[:, i, 1])['p'] for i in range(4)):.2g}", f"| linear, yes - no {lin['mean']:+.4f}, p {lin['p']:.2g}")
''','''**Result: reproduced.** Under the claim's seed the quadratic coefficient is positive for all four responses (0.008 to 0.021, each p < 0.01) and the linear coefficients of
yes and no differ (-0.015, p = 0.0003). The quadratic part holds under every seed. The linear difference is not significant under two of the other four (p = 0.14
and 0.26), so the outcome is sensitive to the seed.''')
n.md('''
## Summary

| Claim | Outcome | Here | Paper |
|---|---|---|---|
| performance-matched | reproduced | t -0.90 and -0.30 | -0.90 and -0.30 |
| responses-balanced | reproduced | t -0.39 and 0.22 | -0.39 and 0.22 |
| highest-confidence-most-common | reproduced | all four responses | all four |
| confidence-higher-for-yes | reproduced | t 4.82 | 4.85 |
| maximum-confidence-share | reproduced | 45.5% and 26.2% | 46% and 26% |
| auroc2-yes-above-no | reproduced | t 8.29 | 7.83 |
| auroc2-no-below-discrimination | partially reproduced | t -5.63 and 4.03 | -4.89 and 1.84 |
| auroc2-equal-for-orientations | reproduced | t 0.06 | 0.06 |
| rt-correct-faster | reproduced | 850 and 939 ms | 849 and 938 ms |
| rt-yes-faster | reproduced | 850 and 896 ms | 850 and 896 ms |
| button-presses-equal | reproduced | no level differs | no level differs |
| zroc-slopes | reproduced | 1.01 and 0.70 | 1 and shallower |
| model-sdt | reproduced | seed sensitive | simulation |
| model-dynamic-criterion | reproduced | | simulation |
| model-attention-monitoring | reproduced | seed sensitive | simulation |

**Differences from the paper's method.** None in the behavioural measures. The sample follows the exclusion rule of the paper's code, which gives the
paper's counts, and not the rule as the Methods state it. Motion was measured with this entry's registration in place of SPM's.

**About the dataset.** One participant's events are deposited under two names. The onsets of two participants are 16.8 s off those of the others. The slice times are all zero. One events file has no
images. The events columns are not described, and there is no participants table.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.''')
n.save("entries/mazor-2020/behaviour_mazor_2020.ipynb")
E
sed -i 's/ if False else \[json.loads(b)/@@/; s/meta = \[json.loads(dc.get(files\[n\]\["url"\])) for n in side\]@@/meta = [json.loads(b)/' $TMPDIR/w/build/nb1.py; grep -n "meta = " $TMPDIR/w/build/nb1.py
sed -i '/^ev = {n.split/d' $TMPDIR/w/build/nb1.py
cd $TMPDIR/w; timeout 100 uv pip install -q --only-binary :all: --python v/bin/python nbformat nbconvert ipykernel pyyaml 2>&1|tail -1; cd - >/dev/null; $TMPDIR/w/v/bin/python $TMPDIR/w/build/nb1.py && cd entries/mazor-2020 && time $TMPDIR/w/v/bin/python -m nbconvert --to notebook --execute --output-dir $TMPDIR/w/ex behaviour_mazor_2020.ipynb 2>&1 | tail -15; date -u
$TMPDIR/w/v/bin/python - <<'E'
import nbformat,os
n=nbformat.read(os.environ["TMPDIR"]+"/w/ex/behaviour_mazor_2020.ipynb",4)
for c in n.cells:
    if c.cell_type=="code":
        print("####",c.metadata.get("tags"))
        for o in c.outputs: print(o.get("text","")[:3500] if "text" in o else o.output_type)
E
```

```
122:    meta = [json.loads(b) for b in pool.map(lambda n: dc.get(files[n]["url"]), side)]
[NbConvertApp] Making directory /tmp/claude-1001/w/ex
[NbConvertApp] Converting notebook behaviour_mazor_2020.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 123548 bytes to /tmp/claude-1001/w/ex/behaviour_mazor_2020.ipynb

real	5m29.247s
user	9m44.690s
sys	0m50.985s
Thu Dec 31 14:57:27 UTC 2026
#### None
dataset ds003669 version 1.0.0: 1095 files, 17.8 GB

#### ['sanity']
Files of each kind:
events.tsv                      236
bold.json                       230
bold.nii                        230
magnitude1.json                  50
magnitude1.nii                   50
[... 296 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (single message) asked me to act as **author** of a reproduction attempt in the reproduction registry (cwd ` following `docs/protocol.md` (version `pilot-20`) exactly; it is the whole method. Verbatim-important instructions:

- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- "do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough." (fouke-2025 entry/claims/attempt allowed for formats only)
- "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files of the pinned snapshot (1.0.0, DOI 10.18112/openneuro.ds003669.v1.0.0) anonymously... open each file at its urls[0]... reading into memory... Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- Target: paper doi:10.7554/elife.53900 (Mazor, Friston & Fleming 2020), OPENNEURO:ds003669; claims in `claims/mazor-2020.yaml`; paper text `paper/10.7554-elife.53900.txt`.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (`pilot-20`); runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52965944700". Date 2026-12-31.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently... where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- Time: run started 12:38 UTC, stopped at 17:38 UTC. "At 16:53 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. Check `date -u` between steps.
- Final message = concise report: "(1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed."

Constraints from system context to preserve: no user/project personal details in outside requests; default to sandbox, use `$TMPDIR` (=/tmp/claude-1001) for temp files; don't use `dangerouslyDisableSandbox` unless sandbox-caused failure; never stage/commit placeholders; use they/them for people; don't touch credentials. System reminders (mid-conversation) asked to keep slow commands short/parallel where possible (except where longer runs are needed), and to keep the user updated with brief texts.

## 2. Key Technical Concepts

BIDS fMRI; SPM12 pipeline re-implemented in Python (rigid realign, static field-map unwarp, FFT slice timing, ANTs normalization to SPM TPM, 6 mm smoothing, AR(1)+128 s DCT GLM, RFT cluster FWE); DM-1/GC/QC/CC designs; quadratic confidence polynomials (M10); AUROC2, zROC, meta-d' MLE, JZS BF; three simulated models; cross-classification SVM; protocol rules (seeds `zlib.crc32(b"mazor-2020/<claim id>")`, plus 1000/2000/3000/4000 for sensitivity; second generator +1), `assumed: true`, `seed_sensitive: true`, findings with `about`, `kind`, `severity`, `notebook`, `output` tags.

## 3. Files and Code Sections

**Created in repo (all mine; nothing pre-existing was modified):** `entries/mazor-2020/`
- `detconf.py` (done): `list_files, get, load_events, trials_of, run_exclusions, subject_exclusions, sample(t, motion=None, per="task", last_run_only=True, limit=4.0)` → {subject:[runs]} (main = paper's 35; `last_run_only=False` = Methods rule, 39), `paired(a,b=None,against=0)` (dict mean,t,df,p,d,BF01), `show(name,r)`, `auroc2, behaviour(t, chosen)` (columns like "accuracy detection","dprime …","rate …","auroc yes/no/clockwise/anticlockwise/detection/discrimination","confidence yes","top yes","confidence below 6 yes","count yes 6","rt correct","logrt correct"), `presses(events,t,chosen)`, `scale_counts(t,s,runs,task)`, `zroc(counts,pad)`, `line(x,y)`→(slope,R2), `meta_d(counts,pad=.1)`→(M-ratio,d'), `quadratic(curve)`→[linear,quadratic]. Constants DATASET, VERSION, TR, RESPONSES.
- `models.py` (done): `static(rng, signal_sd=2)`, `dynamic(rng, sds=(2,1), start=(1.3,2), rule="rightmost"|"minimum", signed=False)`, `attention(rng, dis_means=(.5,2))`; each returns people×4 responses(yes,no,cw,acw)×(linear,quadratic).
- `fmri.py` (done, just had the group-level contrasts block appended, not yet tested): constants, `load_templates()`→tpl{t1,affine,mask,grey}, `load_atlases, atlas_masks, load_author_maps()`→(maps,sums), `regions(atlas, author_maps)` (names vmPFC, pMFC, precuneus, ventral striatum, FPl/FPm/BA46 with suffix ""," 25"," 50", rTPJ, right STS, pre-SMA, right BA10), `PRINTED`, `cluster_at, sphere, Realigner, motion_only, preprocess, normalize, slice_timing, smooth_series, regressor, model_events, nuisance, designs, pair_kind, Whitener, estimate_rho, fit, author_physio, scaled, fit_all, participant(...,variants=True), clock_check, SHIFTS, split_high, decode_betas, run_motion(files,jobs), run_participants(files,events,trials,jobs,tpl,rois,decode_rois,variants=(subject set),workers=4)`, `one_sample, t_to_z, ec_density, resels, smoothness, rf_p, clusters(t_map,resid,mask,df,search=None,height=.001)`→(rows with voxels,peak,t,z,p_cluster,p_peak,mask; info fwhm,max_t,max_at,max_p_fwe), and new `DET, DIS, CONTRASTS, contrast, group_map(results,name,whole), region_values(results,region,name,mask=None,whole=False), confidence_curves(results,region,mask=None), coefficients(curves)`→{"linear"/"quadratic":{all,detection,discrimination,task,response,yes,no}}, `cross_classify(betas)`, `run_polarity(files,tpl,subjects)`. Note: `whole`/mask in region functions expects mask indexed over ICV voxels (`m[tpl["mask"]]`).
  - Results record per participant: `subject, runs, asked, qc, motion, bad, mean, t1, rho, beta{model:(names,array)}, roi{(region,model):(names,vec)}, decode{roi:{(reading a/b, ties i/ii): run×4×voxel}}, clock, physio_runs, variant{"physiology","slice timing first": {rho,beta,roi}}`; models DM1, GC, QC, "CC detection","CC discrimination","SW a/b" (names "switch detection" etc.), "ST a/b" (["switch-repeat"]).
  - `requests` antspyx via `ants`; deterministic via `ants.config.set_ants_deterministic(on=True, seed_value=1)`.

**Still to create:** `entries/mazor-2020/entry.yaml`, `requirements.in` (numpy scipy pandas nibabel antspyx scikit-learn scikit-image matplotlib requests; ipykernel handled by tool), `README.md`, two notebooks (planned: `behaviour_and_models.ipynb`, `fmri.ipynb`), `attempts/mazor-2020-01.yaml`. entry.yaml format (from fouke): schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path,title,runtime_minutes], helpers [..], related [{id: openneuro:ds003669/1.0.0, relation: uses_data},{id: doi:10.7554/elife.53900, relation: reproduces}] (fouke uses `dandi:001453/...`), later `python:` added by lock. Attempt format: schema_version 3, id, datasets[{archive: openneuro,id: ds003669,version: 1.0.0,doi,relation: primary}], paper, date, entry, provenance{kind,accountable{name},agent{harness,model,protocol},runner{platform,url}}, inputs[{what,source}], outcomes[{claim,outcome,notebook,output: claim:<id>,measured,notes,deviations,assumed,seed_sensitive,blocked_by}], findings.

**Notebook rules:** no outputs committed; header (paper, dataset+version, why pinned (only published snapshot 1.0.0 2021-05-29; the paper cites none), claims text used, claims table tested/blocked; file ids read); a `sanity`-tagged cell; one section per claim, cells tagged `claim:<id>`, quote claim, end with "**Result: ...**"; findings cells tagged `finding-<name>`; summary with outcome table, differences, dataset findings and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." (also in README.md). No literal of >200 numbers; each notebook/helper must name dataset id/version. Each notebook <60 min.

**Dev files in `$TMPDIR/w` = /tmp/claude-1001/w** (outside repo): venv `v` (python 3.13), `ev.pkl` (events), `t.pkl` (trials), `tpl.pkl`, `am.pkl` (atlas masks), `nv.pkl` (author maps), `res/<subject>.pkl` (FINAL batch results, 42 participants: the 35 + MP02349,02367,02368,02408,02428,02506,02523(runs 1-4); variants only for the 35), `res_old/`, clones `code/` (authors' repo at 300b454), `mlc/`, `spm/`; scripts gbase.py, g1–g4.py, b5.py, a1.py, batch2.py, e5.py. `git clone`d repos are untrusted data, only read.

**Pinned outside inputs to list:** github.com/matanmazor/detectionVsDiscrimination_fMRI at 300b454 (full SHA is in fmri.CODE_COMMIT; used for settings from project_params.mat and SPM.mat design fields, participants/runs check, physio columns in variant); SPM12 github commit 03ac9473cad402407b6472228377c0167fdc54b8 (tpm/TPM.nii, mask_ICV.nii); FSL atlases fsl-data_atlases-2103.0-0.tar.bz2 (sha256 3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c); NeuroVault collection 6065 maps with SHA-256 (confidence 70301d0d…, response e26b9353…, quad by task 2f18c8fd…, global conf f892d6c9…, task 1fa666a5…, conf by task 6e387df0…; printed by load_author_maps); MetaLabCore 5b540b3 (read only).

## 4. Errors and fixes

- pip builds failing (numba/antspyx no wheels at first): used `--only-binary :all:`; antspyx 0.6.3 wheel exists for 3.13; numba dropped.
- Normalization failed for some (corr 0.03): fixed by cropping head to top 184 mm, stronger N4, two-step affine (second within brain mask), skull-stripping before SyN. MP02364 is still the weakest (t1_corr 0.62), others 0.69–0.84.
- ANTs `random_seed` argument ignored → nondeterministic (up to 3.7 mm affine): fixed with `set_ants_deterministic`, regular denser sampling; verified identical in two repeats for two participants (max diff 0.0).
- Clock check first omitted run means (flat R²): fixed.
- Broken sed-edited dev script: rewritten.
- Bias rule boundary: exactly-80% runs; replicated the code's float comparison (`abs(p-.5)>.3` with p=rate of yes/anticlockwise) → MP02332 run 4 out, MP02333 run 3 in.
- No user feedback beyond the initial message.

## 5. Problem Solving / checks run and results

**Data checks**
- 47 subject folders, 46 with images; sub-MP02340 = events only, identical (1664 rows) to sub-MP02319's 5 runs (PASS check that it is a duplicate). No other duplicate runs.
- All 236 runs have 80 trials (40 detection/40 discrimination); 305 missed trials; response times 0.38–1.98 s; confidence 1–6; key ids 50,51 right hand, 54,55 left, 18 stray presses 49/52/56.
- Clock: 45 participants' first onset ~26.83 s (relative to first stored volume); MP02376 and MP02408 10.03–10.08 s (relative to sixth volume). The authors' SPM.mat onsets = tsv −16.767 for all but MP02376 (+0.033). BOLD clock check: R² peaks at shift 0 after correction in most runs, both special participants included; weak/ambiguous in a few runs (e.g. MP02319 run 5, MP02363 run 3, MP02552 runs 2,4, MP02337 run 2). Claims file note M5 ("clock starts at the sixth volume") holds only for those two participants: record as deviation, no reader question.
- BOLD 64×64×48×184, NIfTI pixdim4 = 0.07 (sidecar TR 3.36); SliceTiming all zeros; paper says matrix 64×72. No physio recordings, no README, no participants.tsv, no events.json. MP02523 has events run-06 with no BOLD; BOLD run 5 (acquired ~40 min later, after new field map) R² 0.0423 with events 05 vs 0.0373 with events 06, unique 0.0294 vs 0.0247: pairing not settled; runs 1–4 pair with their own events.
- Field-map polarity: sign −1 best MI, then 0, then +1 in 3 of 3 participants.
- ICV mask on 3 mm grid = 69,879 voxels, equal to authors' xVol.S. NeuroVault maps give printed clusters exactly (101 vox z 5.10; 72/3.99; 130/4.07; 51/4.00); response map is stored as no minus yes.
- Sample: my rule (per task, code's last-run confidence rule) gives the authors' 35 participants and exact runs (5:15, 4:14, 3:5, 2:1). Methods' rule gives 39 (adds 02349,02367,02368,02408,02428,02506,02523; loses 02333,02360,02399); per-run rates reading gives 36. No used run exceeds 4 mm (max 3.72). `run_motion` on all 46 not yet run (est. ~4 min).
- Realign 10 ms/volume. Final batch: 2676 s (~45 min), about 300 s per 5-run participant, ~2.1 GB each; notebook must be <60 min.

**Authors' design settings found:** T=48,T0=24, HPF 128 s, AR(1) (AR(0.2)), orth=0 (settles O5 as (a)), mthresh −Inf with explicit ICV mask, run-wise 12 motion + 14 physio columns where recorded, instruction regressor 5 s at run start and at last trial of first block +5 s, slice order ascending 1..48, file prefix `swuaf` (slice timing before unwarp, against the Methods), 6 mm, 3 mm voxels.

**Behaviour results (35):** acc 75.1/76.1% t=−0.90 p=.375 BF 5.15; d' 1.479/1.502 t=−0.30 p=.764 BF 7.28; yes rate .493 t=−0.39 p=.70; cw .503 t=0.22 p=.83; conf yes−no t=4.82 p=3e-5; top share 45.5/26.2% t=5.63; below-6 t=2.39 p=.022; AUROC yes .777, no .598, cw .702, acw .701; yes−no t=8.29; cw−acw t=0.06 p=.953 BF 7.6; no−baseline t=−5.63 (a)/−5.45 (b); yes−baseline t=4.03 p=.0003 (a)/4.21 (b) → **partially_reproduced**; RT correct 849.8/incorrect 938.5 t=10.49; yes 850.3/no 896.1 t=3.37 p=.0019; level 6 most common in all four responses (37.7, 23.2, 23.9, 23.5 mean counts); button presses level means det 2.46,1.96,1.82,1.83,2.14,2.77; dis 2.52,2.03,1.90,1.90,2.20,2.69; no level differs (min p .143); zROC mean-curve slopes disc 1.012, det .699 (R² ≥.994), per person 1.009/.682, with +0.1: 1.015/.713, 1.007/.710. All other behaviour claims reproduced. Similar in the Methods-rule sample (below-6 p=.049). AUROC slip: code skips participants with ≤1 false alarm (MP02333 has 1), leaving areas at 0; setting 0 gives yes−no 7.84 (paper 7.83), no −4.20, yes +1.41 p=.17 (paper −4.89, 1.84, not exact); left out 8.05, −5.41, 3.91. M-ratio means .941 det, .954 dis.

**Models (own seed; then +1000..4000):** SDT: yes quad .574 t=37.9 larger than others; equal-variance yes−no p = .126, .668, .038, .592, .418 → reproduced, seed_sensitive true. Dynamic (Appendix, rightmost): detection .0105 p=.0015 (others .027,.009,.0007,.012), discrimination −.0129 p=.095 (never positive significant) → reproduced for all five; Appendix with grid-minimum rule fails (detection −.0007), code values reproduce. Attention: all four quad positive (t 3.5,16.7,11.7,11.9), linear yes−no p = .0003,.137,.029,.002,.264 → reproduced, seed_sensitive true. ~47 s for all.

**fMRI results (final batch, main reading):**
- Correlation with authors' maps: confidence .849, response .673 (after sign), conf by task .595, quad by task .706, task .063, "global confidence" −.042 (but .886 with main effect of correct trials).
- NeuroVault "Main effect of task" and "Confidence task interaction" are identical arrays.
- Confidence by response: no surviving cluster (largest 14 voxels, peak exactly (54,−46,26), z 3.70, t 4.14 there; O6b 13 vox; ROI t=3.36 in authors' cluster) → not_reproduced; with authors' physio columns: 40 voxels, peak (51,−46,26), z 4.76, p=.023, contains printed peak (would be partial); slice-first: none (23); Methods sample: none; QC linear yes−no: 66 vox peak (54,−46,26) p=.003.
- Quad by task: one surviving cluster 45 vox at (6,35,32) z 4.17 p=.0245, does not contain any printed peak (t at printed peaks 1.94, 2.99, 3.26) → not_reproduced; physio: 78 vox p=.0016 contains (0,35,47) (partial); slice-first 46 vox p=.022, none contained; Methods sample none. Opposite direction: none survives in any variant → wholebrain-no-quadratic-discrimination reproduced.
- Confidence by task whole brain: none survives in any variant → reproduced. Task whole brain: none (largest 26).
- Region coefficients (t(34), p): rTPJ quad all 5.57, det−dis 2.11 p=.042, linear yes−no t(33)=.81 p=.43 (→ rtpj-quadratic reproduced, rtpj-linear-interaction-survives not_reproduced, using authors' cluster O9b); vmPFC quad .86 p=.39, pMFC 1.51 p=.14, precuneus −.23 p=.82, ventral striatum 2.34 p=.025 (→ partially_reproduced); pre-specified interactions none of 16 significant (reproduced); quad all FPl 3.23 p=.003, FPm 2.24 p=.031, BA46 3.22 p=.003 (reproduced); quad detection FPm 2.89 p=.007, FPl 4.35 (reproduced); discrimination FPm .02, FPl .96 (reproduced); FPm linear det−dis −2.50 p=.018, yes−no .90 p=.38 (partial); right BA10 linear det−dis −3.09 p=.004 (reproduced); quad yes−no: FPl −1.18, FPm −.47, STS .34, pre-SMA 1.48, BA10 −.04 (all n.s., reproduced). Atlas readings 25/50 agree.
- GC confidence in correct trials: vmPFC +3.36, pMFC −5.70, precuneus 1.92, VS 2.91, FPl −1.97, FPm .32, BA46 −3.64 → not_reproduced; the main effect of correct trials gives the table's pattern (vmPFC −3.22, pMFC −2.42, precuneus 1.05, VS −3.11, FPl −1.61, FPm −2.64, BA46 4.55 vs table −3.06,−2.48,2.30,−1.51,1.52,−1.46,3.77).
- Not yet computed: confidence-linear-rois, confidence-linear-no-interaction-rois (12 tests), -fpc (SVC), no-main-effect-of-task ROIs, metacognitive-efficiency, variance-ratio, switch-against-repeat, cross-classification; variants for ROI claims.

**Planned findings:** data: event clock differs for MP02376/MP02408 (metadata_error, critical); sub-MP02340 duplicate of MP02319 (critical); physiological recordings missing (data_missing, major, changes two outcomes); SliceTiming zeros (metadata_error, major); MP02523 run-06 events without BOLD, run 5 pairing unsettled (at most major); header TR 0.07 (minor); no README/participants/events.json definitions (metadata_insufficient, minor). Paper: exclusion rule in code tests last run only (code_mismatch, plus float boundary); Appendix 3 table and map show main effect (paper_inconsistency); two NeuroVault maps identical (other, about paper); AUROC zeros (code_mismatch); slice timing order code vs Methods (code_mismatch); methods_unavailable questions (physio kind, switch/repeat model, median split, atlas thresholds, design scripts absent). `critical`/`major` data findings need notebook+output tag cells.

**Deviations to record:** Python in place of SPM12 (MATLAB); static unwarp only (no movement-by-field); ANTs normalization to TPM image; cubic interpolation; AR(1) pooled from DM-1 reused; atlas right hemisphere mirrored; stray presses ignored; slice order from code; onset clock handling; no physio.

## 6. All user messages

1. The single task message summarized in section 1 (author role for mazor-2020, constraints quoted there). It was accompanied by system reminders on git status (branch attempt/mazor-2020, clean) and attribution lines (only for commits, which are not to be made).
No other user messages. (Later mid-conversation system notes asked for progress updates, faster/parallel commands, and mentioned task tools.)

## 7. Pending Tasks

1. Quick-test the new group functions in `fmri.py` on `res/*.pkl` and compute the remaining claims.
2. Write notebook builder(s) and both notebooks (38 claims: 12 behaviour + 3 models + 23 fMRI), with variants table (series vs voxel mean, atlas label/25/50, O6b, physiology, slice timing first, Methods-rule sample), sanity and finding cells, results, summaries.
3. Write `entry.yaml`, `requirements.in`, `README.md`; `python tools/entry.py lock entries/mazor-2020`; `python tools/entry.py all entries/mazor-2020` (fMRI notebook about 47–50 min; use `--timeout`/`--max-minutes` if needed; launch by about 15:45–16:20 UTC at the latest).
4. Read executed copies in `executed/mazor-2020/`, reconcile conclusion texts with the numbers (edits to notebooks force a re-run, so test all text against cached results first).
5. Write `attempts/mazor-2020-01.yaml`, run check, run `python tools/entry.py handover entries/mazor-2020`, give the final report.

## 8. Current Work

Time at last check 14:48:51 UTC (a few minutes later now; run `date -u`). I had just appended the "contrasts over participants" block (CONTRASTS, region_values, confidence_curves, coefficients, cross_classify, run_polarity) to `entries/mazor-2020/fmri.py` and run `e5.py` (MP02523 run-5 pairing: unique R² 0.0294 for events 5 vs 0.0247 for events 6, not settled; AUROC baseline by single orientation does not recover −4.89/1.84). `tools/entry.py` checks: MAX_LITERAL_NUMBERS 200, runs notebooks through its own kernel, default Python 3.13.

## 9. Optional Next Step

Check `date -u`, test the new fmri.py group functions with the cached results in `$TMPDIR/w/res`, compute the not-yet-computed claims, then write both notebooks. My last stated step was: "Next I'll add the group-level functions and write both notebooks." This serves the user's instruction: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd entries/mazor-2020; date -u; cat > $TMPDIR/w/st.py <<'E'
import sys,json,collections;sys.path.insert(0,".")
import detconf as dc,numpy as np
from concurrent.futures import ThreadPoolExecutor
f=dc.list_files()
side=[n for n in f if n.endswith("_bold.json")]
with ThreadPoolExecutor(12) as p: M=dict(zip(side,p.map(lambda n:json.loads(dc.get(f[n]["url"])),side)))
C=collections.defaultdict(list)
for n,m in M.items(): C[tuple(m.get("SliceTiming",()))].append(n)
for k,v in C.items(): print(len(v),v[:3],"\n",k[:50])
m=M[[n for n in side if n.startswith("sub-")][0]]; print({k:v for k,v in m.items() if k!="SliceTiming"})
print("root",{k:v for k,v in M["task-detectdiscrim_bold.json"].items()})
E
$TMPDIR/w/v/bin/python $TMPDIR/w/st.py; grep -n -i "slice" fmri.py | head -40; grep -n -i "slice" ../../paper/10.7554-elife.53900.txt ../../claims/mazor-2020.yaml | cut -c1-300 | head -20
```

**Agent calls Bash**

```bash
cd entries/mazor-2020; grep -n "^def \|^class \|^[A-Z_]* *=" fmri.py; sed -n '/contrasts over participants/,$p' fmri.py; ls -la $TMPDIR/w/res | head -4; ls $TMPDIR/w/*.py; cat $TMPDIR/w/batch2.py
```

Result: not kept, because it reads the paper's text.

```
29:DT = TR / BINS
30:TRIAL_S = 4.3                      # Methods, Main design matrix
31:FLASH_S = 0.033                    # Methods, Design; trials are modelled from stimulus offset
32:HPF_S = 128.0                      # [code]
33:CLOCK_S = N_DUMMY * TR             # the discarded volumes, 16.8 s
37:MNI_AFFINE = np.array([[3., 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1]])
38:MNI_SHAPE = (53, 63, 52)
40:SPM_COMMIT = "03ac9473cad402407b6472228377c0167fdc54b8"
41:SPM_URL = f"https://raw.githubusercontent.com/spm/spm12/{SPM_COMMIT}/tpm/"
42:FSL_ATLASES = "https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2"
43:CODE_COMMIT = "300b45439756c90dfc3656255305675b50e60f46"
44:CODE_URL = f"https://raw.githubusercontent.com/matanmazor/detectionVsDiscrimination_fMRI/{CODE_COMMIT}/"
45:NEUROVAULT = "https://neurovault.org/media/images/6065/"
46:AUTHOR_MAPS = {"confidence": "spmT_0001", "confidence by response": "spmT_0001_1", "quadratic by task": "spmT_0001_2",
48:MOTION_MM = 4.0                    # Methods, Exclusion criteria
51:def nifti(blob):
57:def vox_to_mm(affine, ijk):
61:def mm_to_vox(affine, xyz):
65:def grid_mm(shape=MNI_SHAPE, affine=MNI_AFFINE):
71:def load_templates():
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cd  $TMPDIR/w/v/bin/python - <<'E'
import yaml
C=yaml.safe_load(open("claims/mazor-2020.yaml"))["claims"]
beh="performance-matched responses-balanced highest-confidence-most-common confidence-higher-for-yes maximum-confidence-share auroc2-yes-above-no auroc2-no-below-discrimination auroc2-equal-for-orientations rt-correct-faster rt-yes-faster button-presses-equal zroc-slopes model-sdt model-dynamic-criterion model-attention-monitoring".split()
for c in C:
    if c["id"] in beh: continue
    print("##",c["id"]);print({k:v for k,v in c.items() if k not in("id",)})
E
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/b325cmxvh.txt

Preview (first 2KB):
## confidence-linear-rois
{'statement': 'Across tasks and responses, higher confidence went with more activation in the ventromedial prefrontal cortex, ventral striatum and precuneus, and with less in the posterior medial frontal cortex.', 'source': 'Results, Parametric effect of confidence; Figure 3a', 'quote': 'higher confidence ratings were associated with increased activation in the ventromedial prefrontal cortex (vmPFC), the ventral striatum, and the precuneus. Conversely, activations in the posterior medial frontal cortex (pMFC) were negatively correlated with confidence', 'data': 'with_inputs', 'criterion': 'M1, M4 to M6 and M12, the confidence contrast of DM-1, under O3, O4 and O6 to O8. The paper prints no test. The readings of "associated" are (a) a two-tailed one-sample t-test of the ROI values over participants at p < 0.05; (b) voxels of the group map at p < 0.001 uncorrected, the threshold of Figure 3a, inside the ROI with the stated sign. Reproduced when all four ROIs show the stated sign under one reading; partially reproduced when two or three do.'}
## confidence-linear-no-interaction-rois
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd  sed -n 36,215p claims/mazor-2020.yaml; cat $TMPDIR/w/g4.py | head -150
```

```
#
# Method fixed by the paper or its code. Criteria refer to these by number.
# M1 Exclusions (Methods, Exclusion criteria). A participant is dropped for missing more than 20%
#    of trials, accuracy below 60% in one task, more than 4 mm motion in more than 2 runs, the same
#    response in more than 75% of trials of a task, or the same confidence level in more than 80%
#    of trials, globally or for one response. A run is dropped for more than 4 mm motion, more than
#    20% missed trials, accuracy below 60%, one response in more than 80% of a task's trials, or one
#    confidence level in more than 95% of trials, globally or for one response. The code also asks
#    for at least 2 usable runs (confButtonCorrelation.mlx). Check on the result, 35 participants, of
#    whom 15 have 5 usable runs, 14 have 4, 5 have 3 and one has 2 (Methods, Participants).
# M2 Behaviour (BehaviourElaborated.mlx). Usable runs only, missed trials left out, one value per
#    participant, then t-tests over the 35. d' is z(hit rate) minus z(false alarm rate).
# M3 AUROC2 (Methods, Response conditional type-II ROC curves; the code). For each response, the
#    cumulative distribution of confidence (from 6 down to 1) in correct trials against that in
#    incorrect trials, starting at (0, 0), area by the trapezoid rule.
# M4 Preprocessing (Methods, fMRI data preprocessing). SPM12. First five volumes discarded;
#    realign and unwarp with the field map; slice timing; segmentation and normalization to MNI;
#    6 mm FWHM smoothing. All printed peaks lie on the 3 mm grid that MetaLabCore's bounding box
#    [-78 -112 -70; 78 76 85] gives, and not on its 2 mm grid, so normalized voxels are 3 mm.
# M5 First level, common part (Methods, Univariate analysis and Main design matrix). Usable runs
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat $TMPDIR/w/gbase.py $TMPDIR/w/g3.py | head -220; sed -n 543,605p entries/mazor-2020/fmri.py; sed -n 958,984p entries/mazor-2020/fmri.py
```

```
import sys;sys.path.insert(0,"entries/mazor-2020")
import warnings;warnings.filterwarnings("ignore")
import fmri,detconf as dc,pandas as pd,numpy as np,pickle,glob
from scipy import stats
T=pd.read_pickle("t.pkl");A=dc.sample(T);tpl=pickle.load(open("tpl.pkl","rb"));nv=pickle.load(open("nv.pkl","rb"));mask=tpl["mask"]
R={s:pickle.load(open(f"res/{s}.pkl","rb")) for s in A}
bad=np.any([r["bad"] for r in R.values()],0);print("voxels without data",bad.sum())

def con(r,model,w):  # weights by regressor name, rebalanced over those present (O6a)
    n,b=r["beta"][model];pos=[k for k in w if w[k]>0 and k in n];neg=[k for k in w if w[k]<0 and k in n]
    o=np.zeros(b.shape[1])
    if pos: o+=np.mean([b[n.index(k)] for k in pos],0)
    if neg: o-=np.mean([b[n.index(k)] for k in neg],0)
    return o if (pos or not any(v>0 for v in w.values())) and (neg or not any(v<0 for v in w.values())) else np.full(b.shape[1],np.nan)
exec(open("gbase.py").read())
D=["1_yes","0_yes","1_no","0_no"];C=["1_clockwise","0_clockwise","1_anticlockwise","0_anticlockwise"]
t=T[(~T.missed)]
miss={}
for s,r in R.items():
    n=r["beta"]["DM1"][0];m=[k for k in D+C if k+"*1" not in n]
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/b325cmxvh.txt; python3 - $F <<'E'
import sys,ast
L=open(sys.argv[1]).read().split("\n");i=0
for a,b in zip(L[::2],L[1::2]):
    d=ast.literal_eval(b); print(a,"|",d["data"],"|",d["statement"]); print("  E",d.get("expected","")); print("  C",d["criterion"])
E
```

```
Exit code 1
## confidence-linear-rois | with_inputs | Across tasks and responses, higher confidence went with more activation in the ventromedial prefrontal cortex, ventral striatum and precuneus, and with less in the posterior medial frontal cortex.
  E 
  C M1, M4 to M6 and M12, the confidence contrast of DM-1, under O3, O4 and O6 to O8. The paper prints no test. The readings of "associated" are (a) a two-tailed one-sample t-test of the ROI values over participants at p < 0.05; (b) voxels of the group map at p < 0.001 uncorrected, the threshold of Figure 3a, inside the ROI with the stated sign. Reproduced when all four ROIs show the stated sign under one reading; partially reproduced when two or three do.
## confidence-linear-no-interaction-rois | with_inputs | In the pMFC, vmPFC, ventral striatum and precuneus the linear effect of confidence did not differ between tasks, between the two discrimination responses, or between the two detection responses.
  E 
  C M1, M4 to M6 and M12, on the confidence modulators of DM-1, under O3, O4 and O6 to O8. A claim of absence, judged on two-tailed one-sample t-tests of the ROI contrast values at p < 0.05, uncorrected, as the printed p-values are. Reproduced when none of the 12 tests is significant, partially reproduced when one is, not reproduced when two or more are. All 12 t-values are reported.
## confidence-linear-no-interaction-fpc | with_inputs | No cluster in the pre-specified frontopolar ROI showed a linear effect of confidence that differed by task or response.
  E 
  C M1, M4 to M6, M11 and M12, on the confidence by task and confidence by response contrasts of DM-1, both directions, within the bilateral union of FPl, FPm and BA46 (O3, O4, O6, O8). A claim of absence. The correction is O10, and the claim is judged under its first reading, with the second reported. Reproduced when nothing survives, not reproduced when something does. The peak statistic of each contrast in the ROI is reported.
Traceback (most recent c
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 103,170p entries/mazor-2020/fmri.py; sed -n 812,887p entries/mazor-2020/fmri.py; $TMPDIR/w/v/bin/python - <<'E'
import pickle,os
r=pickle.load(open(os.environ["TMPDIR"]+"/w/res/MP02312.pkl","rb"))
print(r.keys(),sorted({k[0] for k in r["roi"]}),{k:v[0] for k,v in r["beta"].items()},{k:{a:b.shape for a,b in v.items()} for k,v in r["decode"].items()},r["variant"].keys(),{k:list(v) for k,v in r["variant"].items()},r["qc"],r["clock"],r["motion"][0].shape if hasattr(r["motion"],"__len__") else r["motion"],r["bad"].sum(),r["seconds"],{k:v[0] for k,v in r["variant"]["slice timing first"]["beta"].items()}.keys())
E
```

```
Exit code 1
def atlas_masks(got):
    xyz = grid_mm()
    mirrored = xyz * [-1, 1, 1]

    def on_grid(vol, affine, pts, order):
        return ndimage.map_coordinates(vol.astype(np.float32), mm_to_vox(affine, pts).T, order=order).reshape(MNI_SHAPE)

    out = {"label": {}, "25": {}, "50": {}}
    st = got["striatum"]
    vs = on_grid(np.asarray(st.dataobj) == 1, st.affine, xyz, 1) >= .5   # label 1, ventral striatum, both sides
    nb = got["neubert"]
    prob = np.asarray(nb.dataobj, dtype=np.float32)
    best = prob.argmax(-1)
    for name, k in {"FPl": 10, "FPm": 11, "BA46": 9}.items():            # volume order of the atlas's XML
        vols = {"label": (best == k) & (prob[..., k] > 0), "25": prob[..., k] >= 25, "50": prob[..., k] >= 50}
        for reading, v in vols.items():
            # the atlas is of the right hemisphere; its mirror image gives the left (Methods, Regions of interest)
            out[reading][name] = (on_grid(v, nb.affine, xyz, 1) >= .5) | (on_grid(v, nb.affine, mirrored, 1) >= .5)
    for reading in out:
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E' > $TMPDIR/w/cl.txt
import sys,ast
L=[l for l in open("/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/b325cmxvh.txt")]
for a,b in zip(L[::2],L[1::2]):
    d=ast.literal_eval(b); print(a.strip(),"|",d.get("data"),"|",d["statement"]);
    for e in d.get("expected",[]): print("  E",e)
    print("  C",d["criterion"])
E
head -c 15000 $TMPDIR/w/cl.txt
```

```
## confidence-linear-rois | with_inputs | Across tasks and responses, higher confidence went with more activation in the ventromedial prefrontal cortex, ventral striatum and precuneus, and with less in the posterior medial frontal cortex.
  C M1, M4 to M6 and M12, the confidence contrast of DM-1, under O3, O4 and O6 to O8. The paper prints no test. The readings of "associated" are (a) a two-tailed one-sample t-test of the ROI values over participants at p < 0.05; (b) voxels of the group map at p < 0.001 uncorrected, the threshold of Figure 3a, inside the ROI with the stated sign. Reproduced when all four ROIs show the stated sign under one reading; partially reproduced when two or three do.
## confidence-linear-no-interaction-rois | with_inputs | In the pMFC, vmPFC, ventral striatum and precuneus the linear effect of confidence did not differ between tasks, between the two discrimination responses, or between the two detection responses.
  C M1, M4 to M6 and M12, on the confidence modulators of DM-1, under O3, O4 and O6 to O8. A claim of absence, judged on two-tailed one-sample t-tests of the ROI contrast values at p < 0.05, uncorrected, as the printed p-values are. Reproduced when none of the 12 tests is significant, partially reproduced when one is, not reproduced when two or more are. All 12 t-values are reported.
## confidence-linear-no-interaction-fpc | with_inputs | No cluster in the pre-specified frontopolar ROI showed a linear effect of confidence that differed by task or response.
  C M1, M4 to M6, M11 and M12, on the confidence by task and confidence by response contrasts of DM-1, both directions, within the bilateral union of FPl, FPm and BA46 (O3, O4, O6, O8). A claim of absence. The correction is O10, and the claim is judged under its first reading, with the second reported. Reproduced when nothing survives, not reproduced when something does. The peak statistic of each contrast in the ROI is reported.
## wholebrain-no-task-by-confidence | None | No reg
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sleep 0.5; tail -c +15001 $TMPDIR/w/cl.txt; $TMPDIR/w/v/bin/python - <<'E'
import pickle,os
r=pickle.load(open(os.environ["TMPDIR"]+"/w/res/MP02312.pkl","rb"))
print(r.keys());print(sorted({k[0] for k in r["roi"]}));print({k:v[0] for k,v in r["beta"].items()})
print({k:{a:b.shape for a,b in v.items()} for k,v in r["decode"].items()})
print({k:{a:type(b).__name__ for a,b in v.items()} for k,v in r["variant"].items()},{k:list(v["beta"]) for k,v in r["variant"].items()})
print(r["qc"],r["clock"],type(r["motion"]),r["bad"].sum(),r["seconds"],r["asked"],r["runs"])
E
```

```
no overall difference.
## cross-classification-visibility | with_inputs | Detection responses and discrimination confidence could be cross-classified above chance from activity patterns in the pMFC and in BA46.
  C M1, M4 without smoothing (README of the code), M5 and M12, under O3, O4 and O8, in participants with 4 or 5 usable runs (decodeYNcross.m). Per run, one beta each for hits, correct rejections, and correct discrimination trials of high and of low confidence. The Decoding Toolbox with its default classifier and cross-classification design (make_design_xclass_cv) trains on hits against correct rejections and tests on high against low confidence, and the reverse; the two accuracies are averaged. High and low are a median split (pre-registered results), whose details are open, (a) over the participant's correct discrimination trials; (b) within each run; ratings equal to the median go to (i) the low or (ii) the high half. The test against chance is a one-sample t-test. The paper says "corrected for family-wise error" without naming the method; Bonferroni is the standard choice made here, over four ROIs for pMFC; for BA46 (a) over four; (b) over the three frontopolar subregions. Sidedness is not given, so the test is read as (1) two-tailed; (2) one-tailed, above chance. At the printed t-values BA46 passes two-tailed only under (b), and one-tailed under both. Reproduced when both regions are above chance at corrected p < 0.05 under one reading, partially reproduced when one is.
dict_keys(['subject', 'runs', 'asked', 'qc', 'motion', 'bad', 't1', 'decode', 'variant', 'mean', 'rho', 'beta', 'roi', 'clock', 'physio_runs', 'seconds'])
['BA46', 'BA46 25', 'BA46 50', 'FPl', 'FPl 25', 'FPl 50', 'FPm', 'FPm 25', 'FPm 50', 'pMFC', 'pre-SMA', 'precuneus', 'rTPJ', 'right BA10', 'right STS', 'ventral striatum', 'vmPFC']
{'DM1': ['0_no', '0_no*1', '0_yes', '0_yes*1', '1_no', '1_no*1', '1_yes', '1_yes*1', '0_anticlockwise', '0_anticlockwise*1', '0_clockwise', '0_clockwise*1', '
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/build/nb2.py <<'E'
import sys,os;sys.path.insert(0,os.path.dirname(__file__));from common import *
DEV="dev" in sys.argv
TXT=yaml.safe_load(open(os.path.dirname(__file__)+"/text2.yaml")) if os.path.exists(os.path.dirname(__file__)+"/text2.yaml") else {}
n=NB()
order=[i for i in CL if i not in "performance-matched responses-balanced highest-confidence-most-common confidence-higher-for-yes maximum-confidence-share auroc2-yes-above-no auroc2-no-below-discrimination auroc2-equal-for-orientations rt-correct-faster rt-yes-faster button-presses-equal zroc-slopes model-sdt model-dynamic-criterion model-attention-monitoring".split()]
n.md("# Mazor, Friston and Fleming (2020) from ds003669, part 2: imaging\n\n"+HEAD+TXT.get("head","")+"\n\n| Claim | Status here |\n|---|---|\n"+"\n".join(f"| {i} | tested |" for i in order)+"\n| the other 15 claims | tested in part 1 |\n\nNo claim is blocked.")
n.code('''
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import detconf as dc
import fmri

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
T0 = time.time()

files = dc.list_files()
events = dc.load_events(files)
trials = dc.trials_of(events)
one = "sub-MP02312/{}/sub-MP02312_{}"
print(f"dataset {dc.DATASET} version {dc.VERSION}; ids, for example:")
for name in (one.format("func", "task-detectdiscrim_run-01_bold.nii"), one.format("anat", "T1w.nii"), one.format("fmap", "phasediff.nii")):
    print("  ", name, files[name]["id"])
''')
n.md(TXT.get("inputs","## Outside inputs"))
n.code('''
tpl = fmri.load_templates()
atlas = fmri.atlas_masks(fmri.load_atlases())
author_maps, sums = fmri.load_author_maps()
rois = fmri.regions(atlas, author_maps)
print("SPM12 commit", fmri.SPM_COMMIT, "| code commit", fmri.CODE_COMMIT)
print("voxels of 3 mm in the intracranial mask:", int(tpl["mask"].sum()))
for k, (f, shape, sha) in sums.items():
    print(f"NeuroVault 6065 {f:12s} {k:24s} {shape} sha256 {sha}")
print("region sizes, voxels:", {k: int((v & tpl["mask"]).sum()) for k, v in rois.items()})
''')
n.md(TXT.get("people","## Participants and first level"))
n.code('''
main_runs = dc.sample(trials)                              # motion never excludes a run here (part 1)
wide_runs = dc.sample(trials, last_run_only=False)
jobs = {**wide_runs, **main_runs}
print(len(main_runs), "participants in the main sample,", len(wide_runs), "under the rule as the Methods state it,", len(jobs), "in all")
DECODE = ("pMFC", "BA46", "vmPFC", "precuneus", "ventral striatum", "FPl", "FPm")
done = {}
'''+('''
import os, pickle
for s in jobs: done[s] = pickle.load(open(os.environ["TMPDIR"] + f"/w/res/{s}.pkl", "rb"))
''' if DEV else '''
for r in fmri.run_participants(files, events, trials, jobs, tpl, rois, DECODE, variants=set(main_runs)):
    done[r["subject"]] = r
''')+'''print(f"{(time.time() - T0) / 60:.0f} minutes")
''')
n.code('''
def with_variant(r, name):
    v = r["variant"].get(name)
    return {**r, "beta": {**r["beta"], **v["beta"]}, "roi": {**r["roi"], **v["roi"]}} if v else r

M = [done[s] for s in main_runs]
W = [done[s] for s in wide_runs]
P = [with_variant(r, "physiology") for r in M]
S = [with_variant(r, "slice timing first") for r in M]
# reading: results, region from the voxels' mean beta (O7b), complete participants only (O6b), atlas suffix (O8)
READINGS = {"main": (M, 0, 0, ""), "voxel mean (O7b)": (M, 1, 0, ""), "complete only (O6b)": (M, 0, 1, ""),
            "atlas at 25% (O8b)": (M, 0, 0, " 25"), "atlas at 50% (O8b)": (M, 0, 0, " 50"),
            "authors' physiology": (P, 0, 0, ""), "slice timing first": (S, 0, 0, ""), "39 participants": (W, 0, 0, "")}
ICV = tpl["mask"]
cache = {}

def values(what, region, reading="main"):
    """One value per participant: a contrast by name, or (linear or quadratic, combination) of the confidence curves."""
    res, voxel, whole, tail = READINGS[reading]
    region = region + tail if region + tail in rois else region
    mask = rois[region][ICV] if voxel else None
    if isinstance(what, str) or isinstance(what[1], dict):
        return fmri.region_values(res, region, what, mask, bool(whole))
    key = reading, region
    if key not in cache:
        cache[key] = fmri.coefficients(fmri.confidence_curves(res, region, mask))
    return cache[key][what[0]][what[1]]

def t_p(y):
    y = np.asarray(y, float); y = y[~np.isnan(y)]
    r = stats.ttest_1samp(y, 0)
    return float(r.statistic), float(r.pvalue), len(y) - 1

def table(tests, regions, readings=READINGS):
    """t and two-tailed p for each test (rows) and region (columns), in every reading that can change them."""
    curves = not isinstance(next(iter(tests.values())), str)
    full = []
    for q in readings:
        if (q.startswith("complete") and curves) or (q.startswith("atlas") and not any(r + " 25" in rois for r in regions)):
            continue
        for label, what in tests.items():
            v = {r: t_p(values(what, r, q)) for r in regions}
            full.append({"reading": q, "test": label, **{r: f"{t:+.2f} ({p:.3f}){'*' if p < .05 else ' '}" for r, (t, p, _) in v.items()}})
            if q == "main":
                print(f"main, {label}:", "; ".join(f"{r} t({d}) = {t:.2f}, p = {p:.3g}, mean {np.nanmean(values(what, r)):.3g}" for r, (t, p, d) in v.items()))
    print("\\nt (p), * below 0.05"); print(pd.DataFrame(full).set_index(["test", "reading"]).sort_index(level=0, sort_remaining=False).to_string())

at = lambda mm: tuple(np.round(fmri.mm_to_vox(fmri.MNI_AFFINE, np.array(mm, float))).astype(int))
WHOLE = {"main": (M, False), "complete only (O6b)": (M, True), "authors' physiology": (P, False), "slice timing first": (S, False), "39 participants": (W, False)}
maps = {}

def group(name, q):
    if (name, q) not in maps:
        maps[name, q] = fmri.one_sample(fmri.group_map(WHOLE[q][0], name, WHOLE[q][1]))
    return maps[name, q]

def whole_brain(name, sign, printed=(), search=None):
    """Clusters of a group map over the brain or a search region, in every reading; sign -1 is the opposite direction."""
    for q in WHOLE:
        t, e, k = group(name, q)
        rows, info = fmri.clusters(sign * t, e, ICV, k - 1, search)
        ok = [c for c in rows if c["p_cluster"] < .05]
        top = max(rows, key=lambda c: c["voxels"]) if rows else None
        print(f"{q:20s} n {k} | peak t {info['max_t']:.2f} at {info['max_at']}, voxel FWE p {info['max_p_fwe']:.3f} | largest cluster",
              f"{top['voxels']} voxels at {top['peak']}, z {top['z']:.2f}, p {top['p_cluster']:.3f}" if top else "none", "| surviving:", len(ok))
        for c in ok:
            print(f"      {c['voxels']} voxels, peak {c['peak']}, z {c['z']:.2f}, cluster FWE p {c['p_cluster']:.4f}",
                  "".join(f"; {'holds' if c['mask'][at(p)] else 'does not hold'} {p}, {np.linalg.norm(np.array(p) - c['peak']):.0f} mm away" for p in printed))
        if printed:
            b = np.full(ICV.shape, np.nan); b[ICV] = sign * t
            print("      t at the printed peaks:", [round(float(b[at(p)]), 2) for p in printed])
''')
n.md(TXT.get("sanity","## Data check"))
n.code('''
q = pd.DataFrame({r["subject"]: {"runs": len(r["runs"]), "T1 to template r": r["qc"]["t1_corr"], "field-map shift SD, voxels": r["qc"]["shift_sd"],
                                 "largest shift, mm": max(np.abs(m[:, :3]).max() for m in r["motion"].values()),
                                 "mean AR(1)": np.mean(r["rho"]), "voxels without data": int(np.sum(r["bad"]))} for r in done.values()}).T
print(q.describe().loc[["mean", "min", "max"]].round(3).to_string())
print("lowest match to the template:", q["T1 to template r"].nsmallest(3).round(2).to_dict())

clock = {(r["subject"], k): np.array(c) for r in done.values() for k, c in zip(r["runs"], r["clock"])}
best = {k: fmri.SHIFTS[int(np.argmax(c))] for k, c in clock.items()}
print("\\nonsets as used, moved by the shift that explains most signal, s (runs):", pd.Series(best).value_counts().to_dict())
print("runs with another best shift:", {k: v for k, v in best.items() if v})
print("MP02376:", [v for k, v in best.items() if k[0] == "MP02376"], "MP02408:", [v for k, v in best.items() if k[0] == "MP02408"])

lack = {r["subject"]: [k for k in fmri.DET + fmri.DIS if k + "*1" not in r["beta"]["DM1"][0]] for r in M}
print("\\nDM-1 confidence modulators a participant lacks:", {k: v for k, v in lack.items() if v})

same = {"confidence": 1, "confidence by response": -1, "confidence by task": 1, "quadratic by task": 1, "task": 1}
print("\\ncorrelation over the brain with the authors' group t map:")
print({k: round(float(np.corrcoef(group(k, "main")[0], s * author_maps[k][ICV])[0, 1]), 2) for k, s in same.items()})
polarity = fmri.run_polarity(files, tpl, ["MP02312", "MP02350", "MP02376"])
print("match to the structural image with the field-map shift subtracted (-1), left out (0), added (1):", {s: {k: round(float(v), 3) for k, v in p.items()} for s, p in polarity.items()})
''',"sanity")
def f(tag,title,code):
    n.md(f"**{title}**\n\n"+TXT.get(tag,"")); n.code(code,"finding-"+tag); 
    if tag+"-after" in TXT: n.md(TXT[tag+"-after"])
f("physiology-missing","The physiological recordings are not in the dataset.",'''
print("physiology files in the dataset:", [x for x in files if "physio" in x] or "none")
print("main-sample runs:", sum(len(r["runs"]) for r in M), "| with physiological columns in the authors' design files:", sum(len(r["physio_runs"]) for r in M))
R1 = {"response": ("confidence by response", (54, -46, 26)), "quadratic": ("quadratic by task", (0, 35, 47))}
for label, (name, peak) in R1.items():
    for q in ("main", "authors' physiology"):
        t, e, k = group(name, q); b = np.full(ICV.shape, np.nan); b[ICV] = t
        rows, _ = fmri.clusters(t, e, ICV, k - 1)
        print(f"{label:10s} {q:20s} t at {peak}: {b[at(peak)]:.2f} | surviving clusters:", [(c["voxels"], c["peak"], round(c["p_cluster"], 4)) for c in rows if c["p_cluster"] < .05])
''')
f("neurovault-identical-maps","Two of the group maps on NeuroVault are the same image.",'''
names = list(author_maps)
print("pairs of identical maps:", [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if np.array_equal(author_maps[a], author_maps[b])])
for a in ("task", "confidence by task"):
    print(f"authors' map '{a}' ({fmri.AUTHOR_MAPS[a]}): correlation with this entry's task map {np.corrcoef(author_maps[a][ICV], group('task', 'main')[0])[0, 1]:.2f}, "
          f"confidence by task map {np.corrcoef(author_maps[a][ICV], group('confidence by task', 'main')[0])[0, 1]:.2f}")
''')
SEV='["vmPFC", "pMFC", "precuneus", "ventral striatum", "FPl", "FPm", "BA46"]'
FOUR='["vmPFC", "pMFC", "precuneus", "ventral striatum"]'
CLU='["right STS", "pre-SMA", "right BA10"]'
n.md("## The claims\n\n"+TXT.get("claims",""))
code={}
code["confidence-linear-rois"]=f'''
table({{"confidence": "confidence"}}, {FOUR})
print("\\n(b) voxels of the group map at p < 0.001 in each region, positive and negative")
for q in WHOLE:
    t, _, k = group("confidence", q); u = stats.t.isf(.001, k - 1)
    print(f"{{q:20s}}", {{r: (int((t[rois[r][ICV]] > u).sum()), int((t[rois[r][ICV]] < -u).sum())) for r in {FOUR}}})
'''
code["confidence-linear-no-interaction-rois"]=f'''
table({{"by task": "confidence by task", "by orientation": "confidence by orientation", "by detection response": "confidence by response"}}, {FOUR})
'''
code["confidence-linear-no-interaction-fpc"]='''
for reading in ("label", "25", "50"):
    print(f"--- FPC mask, atlas {reading}: {int((atlas[reading]['FPC'] & ICV).sum())} voxels")
    for name in ("confidence by task", "confidence by response"):
        for sign, way in ((1, "detection above / yes above"), (-1, "opposite")):
            print(name, "|", way); whole_brain(name, sign, search=atlas[reading]["FPC"])
'''
two=lambda nm:f'''
for sign, way in ((1, "detection above discrimination"), (-1, "discrimination above detection")):
    print(way); whole_brain("{nm}", sign)
'''
code["wholebrain-no-task-by-confidence"]=two("confidence by task")
code["rtpj-confidence-by-response"]='''
for sign, way in ((1, "yes above no"), (-1, "no above yes")):
    print(way); whole_brain("confidence by response", sign, [(54, -46, 26)])
print("\\nin the authors' cluster (O9b):"); table({"yes - no": "confidence by response"}, ["rTPJ"])
fig, ax = plt.subplots(1, 2, figsize=(8, 3.6))
b = np.zeros(ICV.shape); b[ICV] = group("confidence by response", "main")[0]
for a, m, title in zip(ax, (b, -author_maps["confidence by response"]), ("this entry", "authors' map")):
    im = a.imshow(m[:, :, at((54, -46, 26))[2]].T, origin="lower", vmin=-6, vmax=6, cmap="RdBu_r"); a.set_title(f"{title}, z = 26 mm, t"); a.axis("off")
    a.plot(*at((54, -46, 26))[:2], "k+", ms=12)
fig.colorbar(im, ax=ax); plt.show()
'''
code["rtpj-quadratic"]='''
table({"all responses": ("quadratic", "all"), "detection - discrimination": ("quadratic", "task")}, ["rTPJ"])
c = fmri.confidence_curves(M, "rTPJ")
fig, ax = plt.subplots(figsize=(6, 3.2))
for i, r in enumerate(dc.RESPONSES):
    ax.errorbar(np.arange(1, 7) + .05 * i, np.nanmean(c[:, i], 0), np.nanstd(c[:, i], 0, ddof=1) / np.sqrt((~np.isnan(c[:, i])).sum(0)), fmt="o-", label=r)
ax.set(xlabel="confidence", ylabel="mean beta (SEM)", title="rTPJ, authors' cluster"); ax.legend(); plt.show()
'''
code["rtpj-linear-interaction-survives"]='table({"linear, yes - no": ("linear", "response")}, ["rTPJ"])'
code["prespecified-rois-no-quadratic"]=f'table({{"all responses": ("quadratic", "all"), "detection": ("quadratic", "detection"), "discrimination": ("quadratic", "discrimination")}}, {FOUR})'
code["prespecified-rois-no-interaction-categorical"]=f'table({{f"{{k}}, {{v}}": (k, v) for k in ("linear", "quadratic") for v in ("task", "response")}}, {FOUR})'
code["fpc-positive-quadratic"]='table({"all responses": ("quadratic", "all")}, ["FPl", "FPm", "BA46"])'
code["fpc-quadratic-in-detection"]='table({"detection": ("quadratic", "detection"), "detection - discrimination": ("quadratic", "task")}, ["FPm", "FPl"])'
code["fpc-no-quadratic-in-discrimination"]='table({"discrimination": ("quadratic", "discrimination")}, ["FPm", "FPl"])'
code["fpm-linear-interactions"]='table({"detection - discrimination": ("linear", "task"), "yes - no": ("linear", "response")}, ["FPm"])'
code["wholebrain-quadratic-detection-clusters"]='whole_brain("quadratic by task", 1, [(60, -43, 2), (0, 35, 47), (9, 65, -10)])'
code["wholebrain-no-quadratic-discrimination"]='whole_brain("quadratic by task", -1)'
code["rba10-linear-by-task"]='table({"linear, detection - discrimination": ("linear", "task")}, ["right BA10"])'
code["quadratic-similar-for-yes-and-no"]='table({"yes - no": ("quadratic", "response"), "yes": ("quadratic", "yes"), "no": ("quadratic", "no")}, ["FPl", "FPm", "right STS", "pre-SMA", "right BA10"])'
corr='''
def correlations(measure, pairs, q):
    """measure: {{task: values by participant}}; Spearman and Pearson with coefficients in the three clusters."""
    rows = []
    for task, x in measure.items():
        for k in pairs:
            for r in {C}:
                y = values((k, task), r, q); ok = ~np.isnan(x) & ~np.isnan(y)
                s, p = stats.spearmanr(x[ok], y[ok]), stats.pearsonr(x[ok], y[ok])
                rows.append(dict(task=task, coefficient=k, region=r, spearman=s.statistic, p_s=s.pvalue, pearson=p.statistic, p_p=p.pvalue))
    return pd.DataFrame(rows)
'''.format(C=CLU)
code["metacognitive-efficiency-uncorrelated"]=corr+'''
SAME = [q for q in READINGS if not q.startswith(("complete", "atlas"))]
ratio = {}
for s, runs in jobs.items():
    ratio[s] = {task: dc.meta_d(dc.scale_counts(trials, s, runs, task))[0] for task in ("detection", "discrimination")}
print("M-ratio, main sample:", pd.DataFrame([ratio[s] for s in main_runs]).describe().loc[["mean", "std", "min", "max"]].round(2).to_dict())
for q in SAME:
    c = correlations({task: np.array([ratio[r["subject"]][task] for r in READINGS[q][0]]) for task in ("detection", "discrimination")}, ("linear", "quadratic"), q)
    if q == "main": print(c.round(3).to_string(index=False), "\\n")
    print(f"{q:20s} below 0.05: Spearman {int((c.p_s < .05).sum())}, Pearson {int((c.p_p < .05).sum())}; below 0.05/12: {int((c.p_s < .05 / 12).sum())}, {int((c.p_p < .05 / 12).sum())}")
'''
code["variance-ratio-uncorrelated"]='''
for pad, how in ((0.0, "(i)"), (0.1, "(ii)")):
    slope = {s: {task: dc.line(*dc.zroc(dc.scale_counts(trials, s, runs, task), pad))[0] for task in ("detection", "discrimination")} for s, runs in jobs.items()}
    for q in SAME:
        c = correlations({task: np.array([slope[r["subject"]][task] for r in READINGS[q][0]]) for task in ("detection", "discrimination")}, ("quadratic",), q)
        if q == "main": print(how); print(c[["task", "region", "spearman", "p_s"]].round(3).to_string(index=False))
        print(f"{how} {q:20s} below 0.05: {int((c.p_s < .05).sum())} | largest signed {c.spearman.max():.2f}, largest absolute {c.spearman.abs().max():.2f}")
'''
code["switch-against-repeat"]='''
kinds = [fmri.pair_kind(trials[(trials.subject == s) & trials.run.isin(r)].sort_values(["run", "onset"]), "a").value_counts() for s, r in main_runs.items()]
print("(a) pairs per participant:", pd.DataFrame(kinds)[["switch", "repeat"]].mean().round(0).to_dict())
SR = {}
for pair in "ab":
    SR[f"({pair}) (i) two regressors"] = ("SW " + pair, {"switch detection": 1, "switch discrimination": 1, "repeat detection": -1, "repeat discrimination": -1})
    SR[f"({pair}) (ii) single trials"] = ("ST " + pair, {"switch-repeat": 1})
table(SR, ["FPl", "FPm", "pre-SMA", "right BA10", "right STS"], [q for q in READINGS if q in ("main", "atlas at 25% (O8b)", "atlas at 50% (O8b)", "39 participants")])
'''
NOPH='[q for q in READINGS if q not in ("authors\' physiology", "slice timing first")]'
code["global-confidence-correct-trials"]=f'''
SEVEN = {SEV}
table({{"confidence": "confidence, correct trials", "main effect of correct trials": "correct trials, main effect"}}, SEVEN, {NOPH})
print("\\nthe paper's table:   vmPFC -3.06, pMFC -2.48, precuneus 2.30, ventral striatum -1.51, FPl 1.52, FPm -1.46, BA46 3.77")
for m, how in ((7, "(a) seven regions"), (5, "(b) five regions")):
    print(how, {{k: [r for r in SEVEN if t_p(values(k, r))[1] < .05 / m] for k in ("confidence, correct trials", "correct trials, main effect")}})
g = author_maps["global confidence"][ICV]
for k in ("confidence, correct trials", "correct trials, main effect"):
    print(f"authors' map of the global confidence contrast against this entry's '{{k}}': correlation {{np.corrcoef(g, group(k, 'main')[0])[0, 1]:.2f}}")
'''
code["no-main-effect-of-task"]=f'''
table({{"detection - discrimination": "task"}}, {SEV})
'''+two("task")
code["cross-classification-visibility"]='''
some = [r for r in M if len(r["runs"]) >= 4]
wide = [r for r in W if len(r["runs"]) >= 4]
print("participants with 4 or 5 usable runs:", len(some), "| under the Methods' rule:", len(wide))
acc = {}
for name, res in (("main", some), ("39 participants", wide)):
    for key in [(a, b) for a in "ab" for b in ("i", "ii")]:
        rows = {}
        for r in DECODE:
            y = acc[name, key, r] = np.array([fmri.cross_classify(x["decode"][r][key]) for x in res])
            t, p, d = t_p(y); rows[r] = f"{100 * np.nanmean(y):+.1f}%, t({d}) {t:.2f}, p {p:.3f}"
        print(name, key, rows)
print("\\ncorrected p, main sample")
for key in [(a, b) for a in "ab" for b in ("i", "ii")]:
    for side in ("two-tailed", "one-tailed"):
        out = {}
        for r, ms in (("pMFC", (4,)), ("BA46", (4, 3))):
            t, p, _ = t_p(acc["main", key, r]); p = p if side == "two-tailed" else (p / 2 if t > 0 else 1 - p / 2)
            out[r] = [round(min(1, p * m), 3) for m in ms]
        print(key, side, out)
'''
for i in order:
    n.claim(i,i.replace("-"," ").capitalize()); n.code(code[i],"claim:"+i); n.md(TXT.get(i,"TODO "+i))
n.md(TXT.get("summary","TODO"))
n.save(sys.argv[1])
E
mkdir -p $TMPDIR/w/dev; cp entries/mazor-2020/*.py $TMPDIR/w/dev/
$TMPDIR/w/v/bin/python $TMPDIR/w/build/nb2.py $TMPDIR/w/dev/f.ipynb dev && cd $TMPDIR/w/dev && (time ../v/bin/python -m nbconvert --to notebook --execute --allow-errors --output-dir ../ex f.ipynb) 2>&1 | tail -4; date -u
cat > ../show.py <<'E'
import nbformat,sys
n=nbformat.read(sys.argv[1],4)
for c in n.cells:
    if c.cell_type=="code":
        print("####",c.metadata.get("tags"))
        for o in c.outputs: print(o.get("text","") if "text" in o else ("ERR "+o.ename+" "+o.evalue+"\n"+"\n".join(o.traceback)[-900:] if o.output_type=="error" else o.output_type),end="")
E
../v/bin/python ../show.py ../ex/f.ipynb > ../f.txt; wc ../f.txt; grep -n "^ERR" ../f.txt; head -c 24000 ../f.txt
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help | head -40; python tools/entry.py all --help; python tools/entry.py lock --help | tail -8; nproc; free -g | head -2; head -c 6000 entries/fouke-2025/entry.yaml; cat entries/fouke-2025/requirements.in | head; head -c 5000 attempts/fouke-2025-01.yaml; ls entries/fouke-2025
```

```
real	2m55.851s
user	6m49.572s
sys	0m5.574s
Thu Dec 31 15:03:37 UTC 2026
  571  7718 54952 ../f.txt
524:ERR KeyError 'global confidence'
561:ERR ValueError The number of classes has to be greater than one; got 1 class
#### None
dataset ds003669 version 1.0.0; ids, for example:
   sub-MP02312/func/sub-MP02312_task-detectdiscrim_run-01_bold.nii MD5E-s72353120--e1c3ed062a44581c0c384d51446ab457.nii
   sub-MP02312/anat/sub-MP02312_T1w.nii MD5E-s23069760--b59884ab944db8e220d69415f8b0942f.nii
   sub-MP02312/fmap/sub-MP02312_phasediff.nii MD5E-s525424--5c5bca96485a32fec4ef60e143fd59bb.nii
#### None
SPM12 commit 03ac9473cad402407b6472228377c0167fdc54b8 | code commit 300b45439756c90dfc3656255305675b50e60f46
voxels of 3 mm in the intracranial mask: 69879
NeuroVault 6065 spmT_0001    confidence               (53, 63, 52) sha256 70301d0dce0f87fbc15b1f1dce06038d92d0372dbcf8a692f887474faf684f87
NeuroVault 6065 spmT_0001_1  confidence by response   (53, 63, 52) sha256 e26b9353e1618a9a1cf41bca33396b58fc79309b54a72f6ee3a334298a30853e
NeuroVault 6065 spmT_0001_2  quadratic by task        (53, 63, 52) sha256 2f18c8fd99ca603411c2893d05c9c3abfc1fc8b868795fcac8878e320934a3d1
NeuroVault 6065 spmT_0001_3  global confidence, correct (53, 63, 52) sha256 f892d6c9362abbb4008bd00ae0f64c86aa7ba0a5fbb2b47dc8765c7714ea1df2
NeuroVault 6065 spmT_0001_4  task                     (53, 63, 52) sha256 1fa666a51aefe8dd63243036a8696099862c2b044d0e5fb1fcd2080234a6c37c
[... 246 more lines not kept]
```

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
[... 225 more lines not kept]
```

**Agent**

Only two group-level cells failed: a mistyped map name, and participants whose median split leaves one class empty. I'll fix both, then read the rest of the output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p="entries/mazor-2020/fmri.py";s=open(p).read()
s=s.replace('''            ok = ~np.isnan(x).any(1)
            clf = SVC''','''            ok = ~np.isnan(x).any(1)
            if len(set(y[ok])) < 2:         # no trial of one kind in the training runs
                continue
            clf = SVC''').replace('''        acc.append(np.mean(hit))
    return np.mean(acc) - .5''','''        acc.append(np.mean(hit) if hit else np.nan)
    return np.mean(acc) - .5                # NaN when one of the two directions cannot be trained''')
s=s.replace('''the
    dataset's own SliceTiming is all zeros.''','''the
    dataset's SliceTiming says so in 127 of its 230 BOLD sidecars and is all zeros in the others.''')
open(p,"w").write(s)
q=os.environ["TMPDIR"]+"/w/build/nb2.py";s=open(q).read()
s=s.replace('author_maps["global confidence"]','author_maps["global confidence, correct"]')
s=s.replace('''            y = acc[name, key, r] =''','''            y = acc[name, key, r] =''').replace("polarity = fmri.run_polarity(files, tpl, [\"MP02312\", \"MP02350\", \"MP02376\"])","polarity = "+"@@")
s=s.replace("@@",'fmri.run_polarity(files, tpl, ["MP02312", "MP02350", "MP02376"])')
s=s.replace("n.save(sys.argv[1])","""if DEV:
    for c in n.c: c.source=c.source.replace('fmri.run_polarity(files, tpl, ["MP02312", "MP02350", "MP02376"])','{}')
n.save(sys.argv[1])""")
open(q,"w").write(s)
E
sed -n 326,336p entries/mazor-2020/fmri.py; cp entries/mazor-2020/*.py $TMPDIR/w/dev/
$TMPDIR/w/v/bin/python $TMPDIR/w/build/nb2.py $TMPDIR/w/dev/f.ipynb dev && cd $TMPDIR/w/dev && (time ../v/bin/python -m nbconvert --to notebook --execute --allow-errors --output-dir ../ex f.ipynb) 2>&1 | tail -4; date -u
../v/bin/python ../show.py ../ex/f.ipynb > ../f.txt; grep -n "^ERR" ../f.txt; sed -n '/claim:prespecified-rois-no-quadratic/,$p' ../f.txt | tail -n +8 | head -c 29000 > ../f2.txt; head -c 15500 ../f2.txt
```

**Agent calls Bash**

```bash
tail -c +15501 $TMPDIR/w/f2.txt
```

```
def slice_timing(y, k):
    """Shift each voxel's series from the time of its slice to that of slice 24 (spm_slice_timing).

    y is voxels by time and k the slice of each voxel. Slices were taken in ascending order [code]; the
    dataset's SliceTiming says so in 127 of its 230 BOLD sidecars and is all zeros in the others.
    """
    n = y.shape[1]
    m = 2 ** int(np.ceil(np.log2(n + 48)))
    pad = m - n
    ramp = np.linspace(0, 1, pad, dtype=np.float32)
    f = np.fft.rfftfreq(m)

real	0m57.407s
user	1m26.538s
sys	0m3.531s
Thu Dec 31 15:04:48 UTC 2026
test           reading                                                                             
all responses  main                 +0.86 (0.394)   +1.51 (0.141)   -0.23 (0.819)    +2.34 (0.025)*
               voxel mean (O7b)     +0.79 (0.433)   +1.74 (0.091)   -0.27 (0.791)    +2.21 (0.034)*
               authors' physiology  +0.92 (0.365)   +0.84 (0.408)   -0.73 (0.471)    +1.57 (0.126) 
[... 168 more lines not kept]
```

```
27)   +0.34 (0.736)   +1.48 (0.147)   -0.04 (0.967) 
         authors' physiology  -0.16 (0.874)   -0.05 (0.962)   -0.16 (0.870)   +1.20 (0.239)   +0.65 (0.517) 
         slice timing first   -0.91 (0.370)   -0.47 (0.642)   +0.42 (0.677)   +1.45 (0.158)   -0.26 (0.799) 
         39 participants      -1.16 (0.252)   -0.49 (0.624)   +0.41 (0.686)   +1.25 (0.220)   +0.05 (0.963) 
#### ['claim:metacognitive-efficiency-uncorrelated']
M-ratio, main sample: {'detection': {'mean': 0.94, 'std': 0.41, 'min': 0.24, 'max': 1.87}, 'discrimination': {'mean': 0.95, 'std': 0.43, 'min': -0.21, 'max': 2.26}}
          task coefficient     region  spearman   p_s  pearson   p_p
     detection      linear  right STS    -0.057 0.747   -0.001 0.996
     detection      linear    pre-SMA    -0.044 0.801   -0.088 0.617
     detection      linear right BA10    -0.027 0.877    0.035 0.844
     detection   quadratic  right STS     0.087 0.619    0.044 0.801
     detection   quadratic    pre-SMA     0.126 0.470    0.177 0.308
     detection   quadratic right BA10     0.225 0.193    0.121 0.488
discrimination      linear  right STS    -0.073 0.676    0.071 0.686
discrimination      linear    pre-SMA     0.248 0.152    0.322 0.059
discrimination      linear right BA10     0.236 0.173    0.191 0.271
discrimination   quadratic  right STS     0.310 0.070    0.251 0.147
discrimination   quadratic    pre-SMA    -0.124 0.478   -0.172 0.324
discrimination   quadratic right BA10     0.097 0.577   -0.120 0.494 

[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/claim:cross-classification/,$p' f.txt; cat entries 2>/dev/null; cd  sed -n '/## Author/,/## Verif/p' docs/protocol.md | cut -c1-1500; grep -n "SHA\|14 physio\|def author_physio" -A12 entries/mazor-2020/fmri.py | sed -n 1,40p; cat $TMPDIR/w/e5.py | head -40; date -u
```

```
<persisted-output>
Output too large (40.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/bbn7x78f8.txt

Preview (first 2KB):
#### ['claim:cross-classification-visibility']
participants with 4 or 5 usable runs: 29 | under the Methods' rule: 34
main ('a', 'i') {'pMFC': '+2.3%, t(25) 1.71, p 0.099', 'BA46': '-1.9%, t(25) -1.14, p 0.266', 'vmPFC': '+3.0%, t(25) 1.78, p 0.087', 'precuneus': '+0.2%, t(25) 0.12, p 0.905', 'ventral striatum': '+4.2%, t(25) 2.55, p 0.017', 'FPl': '-1.4%, t(25) -1.04, p 0.306', 'FPm': '+2.2%, t(25) 1.48, p 0.150'}
main ('a', 'ii') {'pMFC': '+0.7%, t(28) 0.45, p 0.656', 'BA46': '+1.4%, t(28) 0.96, p 0.344', 'vmPFC': '+1.1%, t(28) 0.63, p 0.534', 'precuneus': '+1.8%, t(28) 0.93, p 0.358', 'ventral striatum': '+1.8%, t(28) 1.42, p 0.167', 'FPl': '-0.1%, t(28) -0.06, p 0.949', 'FPm': '+0.5%, t(28) 0.39, p 0.700'}
main ('b', 'i') {'pMFC': '+0.6%, t(28) 0.40, p 0.692', 'BA46': '+1.9%, t(28) 1.71, p 0.098', 'vmPFC': '+2.0%, t(28) 1.32, p 0.197', 'precuneus': '+0.4%, t(28) 0.34, p 0.736', 'ventral striatum': '+4.2%, t(28) 2.23, p 0.034', 'FPl': '-0.3%, t(28) -0.22, p 0.827', 'FPm': '+0.3%, t(28) 0.16, p 0.874'}
main ('b', 'ii') {'pMFC': '+2.6%, t(28) 1.65, p 0.109', 'BA46': '+0.9%, t(28) 0.63, p 0.532', 'vmPFC': '+1.9%, t(28) 1.45, p 0.159', 'precuneus': '+1.5%, t(28) 0.85, p 0.400', 'ventral striatum': '+1.7%, t(28) 1.30, p 0.204', 'FPl': '+0.7%, t(28) 0.51, p 0.612', 'FPm': '+0.1%, t(28) 0.10, p 0.923'}
39 participants ('a', 'i') {'pMFC': '+2.5%, t(29) 2.16, p 0.039', 'BA46': '-1.0%, t(29) -0.63, p 0.534', 'vmPFC': '+2.7%, t(29) 1.82, p 0.079', 'precuneus': '-0.3%, t(29) -0.17, p 0.863', 'ventral striatum': '+3.4%, t(29) 2.05, p 0.050', 'FPl': '-1.2%, t(29) -0.90, p 0.375', 'FPm': '+2.2%, t(29) 1.63, p 0.113'}
39 participants ('a', 'ii') {'pMFC': '+0.9%, t(33) 0.66, p 0.512', 'BA46': '+1.7%, t(33) 1.20, p 0.240', 'vmPFC': '+1.1%, t(33) 0.70,
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas tools docs; python3 - <<'E'
import json,glob
for f in glob.glob("schemas/*attempt*"): print(f); print(open(f).read()[:14000])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; head -60 entries/fouke-2025/README.md
```

```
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

schemas:
[... 620 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/231ba9e3-7bd6-46c4-bfdb-bdbc33aa3678/tool-results/bbn7x78f8.txt; sed -n '/^corrected p/,/^## /p' $F; cd  python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"));print(json.dumps(s["properties"]["findings"],indent=0)[:6500]);print([k for k in s["properties"]])
E
cat $TMPDIR/w/e5.py; sed -n 668,690p entries/mazor-2020/fmri.py
```

```
corrected p, main sample
('a', 'i') two-tailed {'pMFC': [0.397], 'BA46': [1, 0.797]}
('a', 'i') one-tailed {'pMFC': [0.198], 'BA46': [1, 1]}
('a', 'ii') two-tailed {'pMFC': [1], 'BA46': [1, 1]}
('a', 'ii') one-tailed {'pMFC': [1], 'BA46': [0.687, 0.516]}
('b', 'i') two-tailed {'pMFC': [1], 'BA46': [0.393, 0.295]}
('b', 'i') one-tailed {'pMFC': [1], 'BA46': [0.197, 0.147]}
('b', 'ii') two-tailed {'pMFC': [0.437], 'BA46': [1, 1]}
('b', 'ii') one-tailed {'pMFC': [0.218], 'BA46': [1, 0.798]}
## Author
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk '/^### Author|^## Author/{f=1} /^### Verif|^## Verif/{f=0} f' docs/protocol.md | tail -c +9000 | head -c 24000
```

```
assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
     could change the outcome), test the claim as the file has it, show the
     paper's reading as a variant where it can be run, and say in the
     claim's notes that it is asked. A reader decides whether to amend the
     claims file (reader, step 6), and a later run, `author-answers`,
     re-runs the claims it changed.

[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
C=yaml.safe_load(open("claims/mazor-2020.yaml"))["claims"]
for c in C[7:]:
    if c.get("statistics"): print(c["id"],[(s.get("about"),s.get("statistic"),s.get("p")) for s in c["statistics"]])
E
grep -n -i "physiolog" paper/10.7554-elife.53900.txt | cut -c1-700 | head; grep -n -i "switch" paper/10.7554-elife.53900.txt | cut -c1-900 | head -5; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Every outcome is now known, so I can write the imaging conclusions, correct the part 1 text, and create the entry files.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/build/mk.py <<'E'
import yaml,os
P=os.path.dirname(os.path.abspath(__file__))
T={}
T["head"]='''
**What was done.** The images of 42 participants are preprocessed and modelled from the raw files, in Python, following the Methods (SPM12)
with the settings of the paper's code. Part 1 (`behaviour_mazor_2020.ipynb`) has the data checks, the exclusions, the behaviour and the simulations. M1, O1 and
so on are the numbered notes in the opening comment of `claims/mazor-2020.yaml`.

**Readings.** Where the paper leaves a method open, every reading is run and printed under these names:

- main: the 35 participants; the model fitted to a region's mean series (O7a); contrast weights rebalanced over the regressors a participant has (O6a);
  maximum-probability atlas labels (O8a); slice timing after realignment, as the Methods have it (O3); no physiological regressors, as the dataset has no recordings (O4b);
  modulators not orthogonalized (O5a; the `orth` field of the authors' design files is 0, so this one is settled); the authors' clusters where this analysis finds none (O9b).
- voxel mean (O7b), complete only (O6b), atlas at 25% and 50% (O8b), slice timing first (O3, the order of the paper's pipeline).
- authors' physiology: 14 columns per run taken from the design files in the paper's repository, for the runs that have them. They are results of the authors' processing
  and are not in the dataset, so this is a variant and decides no outcome.
- 39 participants: the confidence rule of the Methods in place of the one in the code (part 1).'''
T["inputs"]='''
## Outside inputs

SPM12's tissue template and intracranial mask; the two atlases, from FSL's atlas package; the authors' group maps on NeuroVault (collection 6065), used for the
clusters of O9b and for comparison; and the settings in the paper's repository (128 s high-pass filter, AR(1), microtime 48 with reference slice 24, slices taken 1 to 48, instruction screens at the start of a run and between its blocks).
The sizes of the four clusters cut from the authors' maps are the printed ones, 101, 72, 130 and 51 voxels.'''
T["people"]='''
## Participants and first level

Per participant: five volumes dropped, rigid realignment, field-map unwarping, slice timing, normalization to the SPM template with ANTs (deterministic setting), 3 mm voxels,
6 mm smoothing, then the models of M6 to M9 with prewhitening and high-pass filter. Onsets of all but MP02376 and MP02408 have 16.8 s taken off (part 1).
The first four runs of MP02523 are used, as the events of its fifth images are not settled (part 1); this participant is only in the 39.'''
T["sanity"]='''
## Data check

Quality of the preprocessing, the clock of each run, and agreement with the authors' maps.'''
T["sanity-after"]='''
The clock check fits trials and presses to each run with the onsets moved by up to 26.88 s either way. In most runs the best shift is 0, and in most of the others one
volume, which the slow response cannot tell from 0. For six runs it lies further off: MP02319 run 5, MP02324 run 3, MP02337 run 2, MP02363 run 3 and MP02552 runs 2 and 4.
There the clock could not be established from the images; their files have the same layout as the others and they are kept. The group maps follow the authors'
(correlations 0.56 to 0.85) for the confidence contrasts. The map for task does not, for the reason in the second finding below. Subtracting the field-map shift gives the best match to the structural image in all three participants tried.'''
T["physiology-missing"]='''The Methods put regressors for physiological measures in every design matrix. Part 1 lists the files: none is a recording. The cell
shows what adding the authors' columns changes in the two whole-brain contrasts that find clusters.'''
T["physiology-missing-after"]='''With the authors' columns the right temporoparietal cluster survives correction and the medial cluster grows to include the printed pre-SMA peak. Two claims below would then be
partially reproduced in place of not reproduced. The missing recordings are therefore a likely part of the difference from the paper.'''
T["neurovault-identical-maps"]=''
T["neurovault-identical-maps-after"]='''The maps called main effect of task and confidence-task interaction are one image, and it follows this entry's confidence by task map. The authors' map for the main effect of task is
not in the collection.'''
T["claims"]='''Tests are two-tailed t-tests over participants, uncorrected in regions. Whole-brain clusters are formed at p < 0.001 and corrected by random field theory at p < 0.05. In the main lines "n above 0" counts participants.'''
R=lambda k,s:T.__setitem__(k,"**Result: "+" ".join(s.split()))
R("confidence-linear-rois",'''reproduced.** Confidence goes with more activation in vmPFC (t(34) = 3.37), ventral striatum (3.00) and precuneus (2.87) and with less in pMFC (-6.19), each p < 0.01.
Reading (b) and every variant agree.''')
R("confidence-linear-no-interaction-rois",'''reproduced.** None of the 12 tests is significant (smallest p = 0.26), and none is in any variant (smallest p = 0.24).''')
R("confidence-linear-no-interaction-fpc",'''reproduced.** No voxel in the frontopolar mask survives in either contrast or direction. The highest peak is t = 3.52 for yes above no (corrected p = 0.37). No cluster survives
under reading (b), and the variants and the atlas thresholds agree.''')
R("wholebrain-no-task-by-confidence",'''reproduced.** No cluster survives in either direction, in any variant. The largest in the main reading has 10 voxels (p = 0.82).''')
R("rtpj-confidence-by-response",'''not reproduced.** No cluster survives correction. The largest one is where the paper's is: its peak is the printed voxel, (54, -46, 26), with 14 voxels in place of 101, z = 3.70 in place of 5.10 and
cluster p = 0.62. The effect is there without the correction: in the authors' cluster yes is above no with t(34) = 3.38, p = 0.002, though that cluster was selected for this difference. With the authors' physiological columns a cluster of 40
voxels survives (z = 4.76, p = 0.023) and holds the printed peak, which would make the claim partially reproduced. The other variants find none.''')
R("rtpj-quadratic",'''reproduced.** In the authors' cluster (O9b, as none survives here) the quadratic coefficient is positive over all responses (t(34) = 5.57, p < 0.0001; paper 5.21) and larger in detection
(t(34) = 2.11, p = 0.042; paper 2.06). The second part is fragile: p = 0.13 with the authors' physiological columns and 0.07 with 39 participants.''')
R("rtpj-linear-interaction-survives",'''not reproduced.** The linear coefficient is not reliably higher for yes than for no (t(33) = 0.81, p = 0.43; paper 2.09). The sign is the paper's in every variant and p is lowest, 0.073, with the
authors' physiological columns. One participant has no fit for one response, as in the paper.''')
R("prespecified-rois-no-quadratic",'''partially reproduced.** vmPFC, pMFC and precuneus show no quadratic effect (p = 0.39, 0.14 and 0.82). The ventral striatum shows a small positive one (t(34) = 2.34, p = 0.025). It is not
significant with the authors' physiological columns (p = 0.13) or with slice timing first (p = 0.055).''')
R("prespecified-rois-no-interaction-categorical",'''reproduced.** None of the 16 tests is significant (smallest p = 0.12). In two variants one test is: the linear yes minus no difference in vmPFC, with voxel means (p = 0.041) and with
the authors' physiological columns (p = 0.012).''')
R("fpc-positive-quadratic",'''reproduced.** The coefficient is positive in FPl (t(34) = 3.23, p = 0.003), FPm (2.24, p = 0.031) and BA46 (3.22, p = 0.003). FPm loses significance with voxel means (p = 0.071) and with the authors'
physiological columns (p = 0.090).''')
R("fpc-quadratic-in-detection",'''reproduced.** The quadratic coefficient in detection is positive in FPm (t(34) = 2.89, p = 0.007; paper 3.04) and FPl (4.35, p = 0.0001; paper 3.90), and in every variant. It is
also larger than in discrimination in both (p = 0.019 and 0.013).''')
R("fpc-no-quadratic-in-discrimination",'''reproduced.** The coefficient in discrimination does not differ from zero in FPm (t(34) = 0.02, p = 0.99) or FPl (0.96, p = 0.35), nor in any variant.''')
R("fpm-linear-interactions",'''partially reproduced.** The linear coefficient is more negative in detection than in discrimination (t(34) = -2.50, p = 0.018; paper -2.11). The difference between yes and no has the
paper's sign but is not significant (t(33) = 0.90, p = 0.38; paper 2.10), in any variant.''')
R("wholebrain-quadratic-detection-clusters",'''not reproduced.** One cluster survives (45 voxels, z = 4.17, p = 0.024), in medial prefrontal cortex at (6, 35, 32), 16 mm from the printed pre-SMA peak, and it
holds none of the three printed peaks. At those the contrast is positive (t = 1.94, 2.99 and 3.26) but below the threshold. With the authors' physiological columns that cluster has 78 voxels and holds
the pre-SMA peak, which would make the claim partially reproduced.''')
R("wholebrain-no-quadratic-discrimination",'''reproduced.** No cluster survives in this direction, in any variant. The largest in the main reading has 4 voxels.''')
R("rba10-linear-by-task",'''reproduced.** In the authors' right frontopolar cluster the linear coefficient is more negative in detection (t(34) = -3.09, p = 0.004; paper -3.13). With the authors' physiological columns p is 0.060.''')
R("quadratic-similar-for-yes-and-no",'''reproduced.** The quadratic coefficients of yes and no do not differ in any of the five regions (smallest p = 0.15), nor in any variant. The mean coefficients are positive for both
responses in all five.''')
R("metacognitive-efficiency-uncorrelated",'''reproduced.** None of the 12 Spearman correlations is significant (largest 0.31, p = 0.07), nor any Pearson correlation. Without correction, one Pearson correlation is significant with voxel means, and two Spearman and
one Pearson with 39 participants; none survives correction over the 12.''')
R("variance-ratio-uncorrelated",'''reproduced.** None of the six Spearman correlations is significant with either treatment of rates of 0 and 1. All are below 0.25, also in absolute value (largest 0.24 and 0.12). Three variants of treatment (i) exceed or
reach other values, up to 0.31, without significance.''')
R("switch-against-repeat",'''reproduced, on an assumption and by a narrow margin.** The paper gives no model. With the reading its words fit best, immediately successive trials (a) in one model with a switch and a repeat regressor (i), FPl is higher for switches with t(34) = 1.99,
p = 0.055, which is 0.05 to two decimals (paper t = 2.03, p = 0.05), and the other four regions show nothing (p of 0.56 or higher). The other three readings give FPl the same sign with p = 0.06, 0.10 and 0.13, and would make the claim
partially reproduced.''')
R("global-confidence-correct-trials",'''not reproduced.** The confidence modulator of correct trials is positive in vmPFC (t(34) = 3.36) and negative in BA46 (-3.64), the opposite of the paper's table and the direction the paper
expected, and pMFC (-5.70) and ventral striatum (2.91) pass the corrected threshold too. The table seems to hold another contrast. The main effect of correct trials in the same model gives -3.22, -2.42, 1.05, -3.11, -1.61, -2.64 and 4.55 where the table
has -3.06, -2.48, 2.30, -1.51, 1.52, -1.46 and 3.77, and the authors' own map of the global confidence contrast correlates with that main effect at 0.89 and with the confidence modulator at -0.04.''')
R("no-main-effect-of-task",'''reproduced.** None of the seven regions differs between tasks (smallest p = 0.29), and no cluster survives over the whole brain.''')
R("cross-classification-visibility",'''not reproduced.** Accuracy exceeds chance by 0.6 to 2.6 points in pMFC (smallest p = 0.099, before correction) and lies between 1.9 below and 1.9 above chance in BA46 (smallest p = 0.098). Neither region passes
the corrected threshold under any reading of the median split, the correction or the sidedness. In reading (a)(i) three participants whose median is the top rating have no high-confidence trials and are left out.''')
out={"confidence-linear-rois":"reproduced","confidence-linear-no-interaction-rois":"reproduced","confidence-linear-no-interaction-fpc":"reproduced"}
names={"confidence-linear-rois":("t 3.37, 3.00, 2.87, -6.19","direction only"),"confidence-linear-no-interaction-rois":("smallest p 0.26","p > 0.09"),"confidence-linear-no-interaction-fpc":("none survives","none"),
"wholebrain-no-task-by-confidence":("none survives","none"),"rtpj-confidence-by-response":("14 voxels, z 3.70, p 0.62","101 voxels, z 5.10"),"rtpj-quadratic":("t 5.57 and 2.11","5.21 and 2.06"),
"rtpj-linear-interaction-survives":("t 0.81","2.09"),"prespecified-rois-no-quadratic":("ventral striatum p 0.025","none"),"prespecified-rois-no-interaction-categorical":("smallest p 0.12","none"),
"fpc-positive-quadratic":("t 3.23, 2.24, 3.22","direction only"),"fpc-quadratic-in-detection":("t 2.89 and 4.35","3.04 and 3.90"),"fpc-no-quadratic-in-discrimination":("t 0.02 and 0.96","-0.54 and 1.42"),
"fpm-linear-interactions":("t -2.50 and 0.90","-2.11 and 2.10"),"wholebrain-quadratic-detection-clusters":("one other cluster, 45 voxels","72, 130 and 51 voxels"),"wholebrain-no-quadratic-discrimination":("none survives","none"),
"rba10-linear-by-task":("t -3.09","-3.13"),"quadratic-similar-for-yes-and-no":("smallest p 0.15","no test printed"),"metacognitive-efficiency-uncorrelated":("smallest p 0.07","none"),
"variance-ratio-uncorrelated":("largest 0.24","below 0.25"),"switch-against-repeat":("FPl t 1.99, p 0.055","2.03, p 0.05"),"global-confidence-correct-trials":("vmPFC 3.36, BA46 -3.64","-3.06 and 3.77"),
"no-main-effect-of-task":("smallest p 0.29","p > 0.2"),"cross-classification-visibility":("smallest p 0.10","t 2.76 and 2.64")}
def oc(k):
    s=T[k].split("**Result: ")[1].split(".**")[0]
    return s.replace(", on an assumption and by a narrow margin"," (assumption)")
T["summary"]="## Summary\n\n| Claim | Outcome | Here | Paper |\n|---|---|---|---|\n"+"\n".join(f"| {k} | {oc(k)} | {a} | {b} |" for k,(a,b) in names.items())+'''

**Differences from the paper's method.** Python in place of SPM12: realignment, unwarping without the interaction of motion and field, normalization with ANTs, and the first level are written here, with cubic
interpolation, and one AR(1) coefficient per run, estimated with DM-1, is used in every model. No physiological regressors. The right hemisphere atlas is mirrored as the paper describes. Presses of other keys are left out. The slice order of the paper's code
is used in every run. The four regions defined by clusters are the authors', as this analysis finds none that matches. scikit-learn's linear classifier stands in for The Decoding Toolbox.

**About the dataset.** It has no physiological recordings, which the paper's models use, and two whole-brain outcomes depend on them. Part 1 has the other findings.

**About the paper.** Two of the group maps on NeuroVault are one image. The table of the global confidence model seems to report the main effect of correct trials and not the effect of confidence.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.'''
yaml.safe_dump(T,open(P+"/text2.yaml","w"),width=10**6)
E
python3 $TMPDIR/w/build/mk.py
python3 - <<'E'
import os
B=os.environ["TMPDIR"]+"/w/build/"
s=open(B+"nb2.py").read()
s=s.replace('''jobs = {**wide_runs, **main_runs}
''','''wide_runs["MP02523"] = [1, 2, 3, 4]
jobs = {**wide_runs, **main_runs}
''')
s=s.replace('''mean {np.nanmean(values(what, r)):.3g}"''','''mean {np.nanmean(values(what, r)):.3g}, {int((values(what, r) > 0).sum())} of {d + 1} above 0"''')
s=s.replace('''def f(tag,title,code):''','''n.md(TXT["sanity-after"])
def f(tag,title,code):''')
s=s.replace('for q in WHOLE:\n    t, e, k = group(name, q)','for q in WHOLE:\n    t, e, k = group(name, q)')
open(B+"nb2.py","w").write(s)
s=open(B+"nb1.py").read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('"| slices listed:", {len(m["SliceTiming"]) for m in meta},\n      "| distinct slice times:", {v for m in meta for v in m["SliceTiming"]}, "| repetition times:"','"| repetition times:"')
r('''im = fmri.nifti(''','''empty = {n.split("/")[-1][4:11] + " run " + n.split("run-")[1][:2] for n, m in zip(side, meta) if not any(m["SliceTiming"])}
full = {tuple(m["SliceTiming"]) for m in meta if any(m["SliceTiming"])}
print("all 48 slice times 0:", len(empty), "files, of", len({e[:7] for e in empty}), "participants, for example", sorted(empty)[:4])
print("slice times given:", len(side) - len(empty), "files; distinct lists:", len(full), "| ascending:", all(list(f) == sorted(f) for f in full), "| from", min(map(min, full)), "to", max(map(max, full)), "s")
im = fmri.nifti(''')
r('''**The slice times are empty, and one events file has no images.**''','''**The slice times are zero in almost half of the runs, and one events file has no images.**''')
a=s.index("All 48 slices are said to be taken"); b=s.index("''')",a)
s=s[:a]+'''In 103 of the 230 sidecars all 48 slices are said to be taken at time 0. The other 127 give one ascending list, 0 to 3.29 s, for the same sequence. The zeros are therefore an export error, and a tool that corrects for slice timing
does nothing in those runs. The ascending order is also the one in the paper's code (`project_params.mat`: 1 to 48), and part 2 uses it in every run. The time step in the header of the
image, 0.07 s, is the time of one slice and not that of a volume.'''+s[b:]
r('SD 0.10, t(34)','SD 0.11, t(34)')
r("at\na fiftieth or less of the size","at\nabout a fiftieth of the size")
r("The slice times are all zero. One events","The slice times are zero in 103 of 230 runs. One events")
r('''people = {s: sorted(trials[trials.subject == s].run.unique())''','''people = {s: sorted(int(r) for r in trials[trials.subject == s].run.unique())''')
r('''{s: sorted(set(people[s]) - set(r)) for''','''{s: sorted(set(people[s]) - {int(k) for k in r}) for''')
r('''[round(float(np.float64(1)))]''','') if '[round(float(np.float64(1)))]' in s else None
r('''[round(dc.paired(c[:, 0, 1], c[:, i, 1])["t"], 1)''','''[round(float(dc.paired(c[:, 0, 1], c[:, i, 1])["t"]), 1)''')
r('''def explained(subject, run, moves):''','''def explained(subject, run, moves, events_run=None):''')
r('''    for m in moves:
        t =''','''    run = events_run or run
    for m in moves:
        t =''')
r('''"events.json, participants.tsv", "README"''','') if False else None
r('''or "no events.json, participants.tsv or README")''','''or "no events.json, participants.tsv or README")
print("signal of MP02523's run 5 images explained by its events of run 5 and of run 6:",
      [round(float(explained("MP02523", 5, [-16.8], k)[0]), 4) for k in (5, 6)], "| run 4 images, events of run 4 and 5:",
      [round(float(explained("MP02523", 4, [-16.8], k)[0]), 4) for k in (4, 5)])''')
r('''`sub-MP02523` has a sixth events file and five runs of images.''','''`sub-MP02523` has a sixth events file and five runs of images. The fifth images fit the events of run 5 somewhat better than those of run 6, but less clearly
than the fourth fit theirs, so which events belong to them is not settled. This participant is not among the paper's 35.''')
open(B+"nb1.py","w").write(s)
E
cd entries/mazor-2020; cat > requirements.in <<'E'
antspyx
matplotlib
nibabel
numpy
pandas
requests
scikit-image
scikit-learn
scipy
E
grep -hE "^\s*(import|from) " *.py | sort -u
cat > entry.yaml <<'E'
schema_version: 1
name: mazor-2020
type: reproduction
title: Metacognition of visual detection and discrimination in human fMRI (Mazor et al. 2020)
description: Tests the findings of Mazor, Friston and Fleming (2020) on OpenNeuro ds003669, the fMRI and
  behaviour of 46 people who detected or discriminated faint gratings and rated their confidence. It
  checks the data, tests the behavioural results, simulates the paper's three models, and models the
  images from the raw files to test the effects of confidence over the brain and in prefrontal,
  striatal and parietal regions.
license: Apache-2.0
notebooks:
- path: behaviour_mazor_2020.ipynb
  title: Data checks, behaviour and models of Mazor et al. (2020) from ds003669
  runtime_minutes: 6
- path: fmri_mazor_2020.ipynb
  title: Imaging results of Mazor et al. (2020) from ds003669
  runtime_minutes: 50
helpers:
- detconf.py
- fmri.py
- models.py
related:
- id: openneuro:ds003669/1.0.0
  relation: uses_data
- id: doi:10.7554/elife.53900
  relation: reproduces
E
cd ../..; V=$TMPDIR/w/v/bin/python; $V $TMPDIR/w/build/nb1.py; $V $TMPDIR/w/build/nb2.py entries/mazor-2020/fmri_mazor_2020.ipynb; $V $TMPDIR/w/build/nb2.py $TMPDIR/w/dev/f.ipynb dev
cp entries/mazor-2020/*.py $TMPDIR/w/dev/; cp entries/mazor-2020/behaviour_mazor_2020.ipynb $TMPDIR/w/dev/
(cd $TMPDIR/w/dev; (../v/bin/python -m nbconvert --to notebook --execute --allow-errors --output-dir ../ex f.ipynb >../l1 2>&1 & ../v/bin/python -m nbconvert --to notebook --execute --allow-errors --output-dir ../ex behaviour_mazor_2020.ipynb >../l2 2>&1 & wait)) & 
python tools/entry.py lock entries/mazor-2020 2>&1 | tail -5; python tools/entry.py check entries/mazor-2020 2>&1 | tail; wait; date -u
for f in f behaviour_mazor_2020; do $V $TMPDIR/w/show.py $TMPDIR/w/ex/$f.ipynb > $TMPDIR/w/$f.txt; grep -n "^ERR" $TMPDIR/w/$f.txt; done
sed -n '/finding-slice/,/finding-exclusion/p' $TMPDIR/w/behaviour_mazor_2020.txt; grep -n "above 0" $TMPDIR/w/f.txt | head -5; grep -n "runs dropped" $TMPDIR/w/behaviour_mazor_2020.txt; sed -n '/sanity/,/finding-phys/p' $TMPDIR/w/f.txt | head -30
```

```
from concurrent.futures import ProcessPoolExecutor
    from concurrent.futures import ProcessPoolExecutor, as_completed
    from skimage.restoration import unwrap_phase
    from sklearn.svm import SVC
    from the sixth (the notebook's data check). `shift` moves all events, for that check.
    import ants
    import hashlib
    import multiprocessing as mp
    import pandas as pd
    import scipy.io
    import time as clock
    import warnings
from concurrent.futures import ThreadPoolExecutor
from detconf import quadratic
from scipy import integrate, optimize, stats
from scipy import ndimage, special, stats
from scipy.stats import norm
import detconf as dc
import io
import nibabel as nib
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/build/mk.py";s=open(p).read()
for a,b in (("(correlations 0.56 to 0.85)","(correlations 0.60 to 0.85)"),
("Three variants of treatment (i) exceed or\nreach other values, up to 0.31, without significance.","With treatment (i) two variants exceed 0.25 (0.31 with voxel means and 0.27 with the authors' physiological columns), without significance."),
("In reading (a)(i) three participants whose median is the top rating have no high-confidence trials and are left out.","In reading (a)(i) three of the 29 participants have too few correct trials rated above their median to train a classifier and are left out.")):
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
E
python3 $TMPDIR/w/build/mk.py; $TMPDIR/w/v/bin/python $TMPDIR/w/build/nb2.py entries/mazor-2020/fmri_mazor_2020.ipynb
python3 - <<'E' > entries/mazor-2020/README.md
import yaml,os,re
T=yaml.safe_load(open(os.environ["TMPDIR"]+"/w/build/text2.yaml"))
C=yaml.safe_load(open("claims/mazor-2020.yaml"))["claims"]
beh={i:"Reproduced" for i in [c["id"] for c in C] if i not in T}; beh["auroc2-no-below-discrimination"]="Partially reproduced"
print('''# Mazor, Friston and Fleming (2020) from OpenNeuro ds003669

Tests the findings of [Mazor et al. (2020)](https://doi.org/10.7554/elife.53900) on
[ds003669, snapshot 1.0.0](https://openneuro.org/datasets/ds003669/versions/1.0.0): behaviour and fMRI of 46 people who
detected or discriminated faint gratings and rated their confidence.

| Claim | Outcome |
|---|---|''')
for c in C:
    i=c["id"]; o=beh.get(i) or T[i].split("**Result: ")[1].split(".**")[0].split(",")[0].capitalize()
    if i=="switch-against-repeat": o+=" (on an assumption about the model)"
    print(f"| `{i}` | {o} |")
print('''
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The behaviour follows the paper closely. In the images, the effects of confidence in regions mostly hold, and the group maps follow the authors' maps,
but the whole-brain clusters are smaller. The paper's models include physiological measures that are not in the dataset. With the columns the authors' own
design files hold, two of the whole-brain outcomes would change from not reproduced to partially reproduced.

Checks made on the data: counts and ranges of the events; the clock of the events against the images, run by run; repeated runs; slice times; motion; the
direction of the field-map correction; and the 35 participants and their usable runs against the paper. The problems found are in the notebooks' `finding-` cells and in the attempt record,
[`attempts/mazor-2020-01.yaml`](../../attempts/mazor-2020-01.yaml).

- `behaviour_mazor_2020.ipynb`: data checks, exclusions, behaviour and the three simulated models. About six minutes.
- `fmri_mazor_2020.ipynb`: the imaging claims, from the raw images. About fifty minutes and 10 GB of memory with four processes.
- `detconf.py`: reading the events, the exclusion rules and the behavioural measures.
- `fmri.py`: preprocessing, first-level models, regions, and group statistics with cluster correction.
- `models.py`: the static, dynamic-criterion and attention-monitoring models of the appendices.''')
E
cat entries/mazor-2020/README.md | sed -n 8,55p; grep -n "timeout\|max.minutes" tools/entry.py | head; grep -rn " rather \|—\|–" entries/mazor-2020/ | cut -c1-160 | head; python tools/entry.py check entries/mazor-2020 | tail -2; date -u
```

```
|---|---|
| `performance-matched` | Reproduced |
| `responses-balanced` | Reproduced |
| `highest-confidence-most-common` | Reproduced |
| `confidence-higher-for-yes` | Reproduced |
| `maximum-confidence-share` | Reproduced |
| `auroc2-yes-above-no` | Reproduced |
| `auroc2-no-below-discrimination` | Partially reproduced |
| `auroc2-equal-for-orientations` | Reproduced |
| `rt-correct-faster` | Reproduced |
| `rt-yes-faster` | Reproduced |
| `button-presses-equal` | Reproduced |
| `zroc-slopes` | Reproduced |
| `confidence-linear-rois` | Reproduced |
| `confidence-linear-no-interaction-rois` | Reproduced |
| `confidence-linear-no-interaction-fpc` | Reproduced |
| `wholebrain-no-task-by-confidence` | Reproduced |
| `rtpj-confidence-by-response` | Not reproduced |
| `rtpj-quadratic` | Reproduced |
| `rtpj-linear-interaction-survives` | Not reproduced |
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n 'add_argument("--timeout\|add_argument("--max' -A2 tools/entry.py; time python tools/entry.py --timeout 4500 --max-minutes 75 all entries/mazor-2020 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/build/att.py <<'E'
import yaml,os
T=yaml.safe_load(open(os.environ["TMPDIR"]+"/w/build/text2.yaml")); C=yaml.safe_load(open("claims/mazor-2020.yaml"))["claims"]
B,F="behaviour_mazor_2020.ipynb","fmri_mazor_2020.ipynb"
SAMPLE="The confidence rule for excluding participants is applied as the paper's code does, to the last run only. It gives the paper's 35 participants and run counts; the rule as the Methods state it gives 39 (variant)."
beh={
"performance-matched":("reproduced",[75.1,76.1,1.48,1.50],"Accuracy t(34) = -0.90, p = 0.37, BF01 = 5.15; d' t(34) = -0.30, p = 0.76, BF01 = 7.28. No sample tried shows a difference."),
"responses-balanced":("reproduced",[0.493,0.503],"Rate of yes t(34) = -0.39, p = 0.70; rate of clockwise t(34) = 0.22, p = 0.83."),
"highest-confidence-most-common":("reproduced",None,"Mean count of level 6 is 37.7 for yes, 23.2 for no, 23.9 for clockwise and 23.5 for anticlockwise, the highest level in each. Mean proportions agree."),
"confidence-higher-for-yes":("reproduced",None,"Mean confidence 4.71 for yes and 4.09 for no, t(34) = 4.82, p = 0.00003 (paper 4.85)."),
"maximum-confidence-share":("reproduced",[45.5,26.2],"Reading (a), mean over participants, t(34) = 5.63. Pooled trials give 45.6% and 27.6%. Mean confidence below 6 is still higher for yes, t(34) = 2.39, p = 0.022."),
"auroc2-yes-above-no":("reproduced",None,"Mean area 0.78 for yes and 0.60 for no, t(34) = 8.29, p < 0.00001 (paper 7.83; see the finding on zeros in the figure code)."),
"auroc2-no-below-discrimination":("partially_reproduced",None,"No against discrimination t(34) = -5.63 (mean of the two orientations' areas) and -5.45 (one area for all discrimination trials). Yes against discrimination t(34) = 4.03, p = 0.0003, and 4.21, where the paper has t(34) = 1.84, p = 0.07. With the detection areas of MP02333 set to 0, as the paper's figure code leaves them, the tests give -4.20 and 1.41 (p = 0.17)."),
"auroc2-equal-for-orientations":("reproduced",None,"t(34) = 0.06, p = 0.95, BF01 = 7.6, as printed."),
"rt-correct-faster":("reproduced",[850,939],"Reading (a), means of raw times; reading (b) gives 832 and 918 ms. Log times t(34) = 10.49, p < 0.00001 (paper 10.59)."),
"rt-yes-faster":("reproduced",[850,896],"Reading (a), means of raw times; reading (b) gives 832 and 880 ms. Log times t(34) = 3.37, p = 0.002 (paper 3.16)."),
"button-presses-equal":("reproduced",None,"Presses are most frequent at levels 1 and 6 (2.5 to 2.8) and fewest at 3 and 4 (1.8 to 1.9) in both tasks. The smallest uncorrected p over the six levels is 0.14."),
"zroc-slopes":("reproduced",None,"Slope for discrimination 1.007 to 1.015 and for detection 0.682 to 0.713 over the four readings; difference -0.33 and -0.30, p < 0.00001."),
"model-sdt":("reproduced",None,"Quadratic coefficient for yes 0.574 (0.543 to 0.607 over five seeds), others -0.037 to 0.057, t of the differences 23.9 or more. With equal variances yes and no differ with p = 0.126 under the claim's seed and 0.668, 0.038, 0.592 and 0.418 under the other four; under the seed plus 2000 the claim would be partially reproduced."),
"model-dynamic-criterion":("reproduced",None,"Detection 0.0105, p = 0.0015 (0.0068 to 0.0105 over five seeds, p of 0.027 or lower); discrimination -0.0129, p = 0.095 (-0.0201 to -0.0076), never positive. With the grid search of the paper's code in place of the Appendix's rule for the criterion, and the Appendix's distributions, detection shows no effect (p = 0.93); with all the code's values it does (p = 0.0002)."),
"model-attention-monitoring":("reproduced",None,"Quadratic coefficients under the claim's seed yes 0.0081, no 0.0206, clockwise 0.0156, anticlockwise 0.0171, all p < 0.002; over five seeds the smallest is 0.0066 and each p is below 0.005. The linear coefficient of yes minus no is -0.0149, p = 0.0003, and under the other seeds -0.0047 (p = 0.14), -0.0086 (0.029), -0.0100 (0.002) and -0.0043 (0.26)."),
}
SS={"model-sdt","model-attention-monitoring"}
PIPE="SPM12 (MATLAB) is replaced by a Python pipeline written for this entry. Normalization uses ANTs, unwarping leaves out the interaction of motion and field, and one AR(1) coefficient per run is estimated with DM-1 and used in every model."
PHYS="No physiological regressors (O4b). The Methods include them, but the dataset has no recordings. A variant adds the columns kept in the authors' design files."
SET="First-level settings (128 s high-pass filter, AR(1), slice order 1 to 48, no orthogonalization of modulators) are read from the design files in the paper's repository."
ST="Slice timing follows realignment, as in the Methods (fMRI data preprocessing). The design files point to the reverse order, run as a variant."
O9="The regions are the authors' clusters from NeuroVault collection 6065 (O9b), as no cluster found here holds the printed peaks."
O8="Atlas regions use the maximum-probability labels; the paper gives no threshold. The maps at 25% and 50% are variants and agree."
imgs={
"rtpj-confidence-by-response":("not_reproduced",[14,3.70]),"wholebrain-quadratic-detection-clusters":("not_reproduced",None)}
OPEN={
"switch-against-repeat":"What is assumed: pairs are immediately successive trials of a block with the same stimulus, and one model has a switch and a repeat regressor for each task. The Results speak of 'sequential pairs of trials' and name no model. The other three readings would give partially reproduced. The question for the authors is which pairs and which model were used.",
}
outs=[]
for c in C:
    i=c["id"]; o={"claim":i}
    if i in beh:
        oc,m,note=beh[i]; o.update(outcome=oc,notebook=B,output="claim:"+i)
        if m: o["measured"]=m
        o["notes"]=note
        if i.startswith("model-"):
            if i=="model-dynamic-criterion": o["deviations"]=["The criterion is the rightmost point where the two estimated distributions are equally likely, from Appendix 10 (before Equation 14); the paper's code uses a grid search instead."]
        else: o["deviations"]=[SAMPLE]
        if i in SS: o["seed_sensitive"]=True
    else:
        head,_,body=T[i].partition(".** ") ; oc=head.split("**Result: ")[1].split(",")[0].replace(" ","_")
        o.update(outcome=oc,notebook=F,output="claim:"+i)
        if i=="rtpj-confidence-by-response": o["measured"]=[14,3.70]
        o["notes"]=body
        d=[SAMPLE,PIPE,PHYS,SET,ST]
        if i in("rtpj-quadratic","rtpj-linear-interaction-survives","rba10-linear-by-task","quadratic-similar-for-yes-and-no","metacognitive-efficiency-uncorrelated","variance-ratio-uncorrelated","switch-against-repeat"): d.append(O9)
        if i.startswith(("fp","quadratic-sim","switch","global","no-main","cross","confidence-linear-no-interaction-fpc")): d.append(O8)
        if i in OPEN: d.append(OPEN[i]); o["assumed"]=True
        if i=="cross-classification-visibility": d=[x for x in d if x!=O8]+["Atlas regions use the maximum-probability labels; the paper gives no threshold, and other thresholds were not run for this claim.","scikit-learn's linear support vector classifier (C = 1) stands in for The Decoding Toolbox.","The median split and the correction are open. All readings of the criterion were run and none passes."]
        if i=="wholebrain-quadratic-detection-clusters": o["notes"]+=" No values are recorded as measured, since none of the three clusters was found."
        o["deviations"]=d
    outs.append(o)
def fd(kind,st,sev=None,nb=None,out=None,about=None):
    d=dict(kind=kind,statement=" ".join(st.split()))
    if about: d["about"]=about
    if sev: d["severity"]=sev
    if nb: d.update(notebook=nb,output=out)
    return d
fi=[
fd("metadata_error","The onsets in the events files of MP02376 and MP02408 count from the sixth volume and those of all others from the first. The first trial starts at 10.03 or 10.08 s in the ten runs of these two and at 26.83 to 26.89 s elsewhere, a shift of 16.8 s, five volumes. The BOLD signal fits the events best with each set on its own clock. An analysis that takes the files as given places the events of these two participants 16.8 s early.","critical",B,"finding-onset-clocks"),
fd("metadata_error","The five events files of sub-MP02340 are identical to those of sub-MP02319 in every value (1664 rows), and sub-MP02340 has no images. One participant's behaviour is deposited under two names, so an analysis of the events alone counts it twice.","critical",B,"finding-duplicate-participant"),
fd("data_missing","The dataset has no physiological recordings, though the paper's first-level models include regressors for physiological measures. The authors' design files have such columns for 133 of the 148 runs used here. Adding those columns changes two whole-brain outcomes from not reproduced to partially reproduced.","major",F,"finding-physiology-missing"),
fd("metadata_error","SliceTiming is zero for all 48 slices in the sidecars of 103 of the 230 BOLD runs, in 42 participants. The other 127 runs give ascending times from 0 to 3.29 s. The zeros are wrong for a 2D sequence with a repetition time of 3.36 s, and a pipeline that reads them makes no slice timing correction in those runs.","minor",B,"finding-slice-timing"),
fd("metadata_insufficient","sub-MP02523 has events for six runs and images for five. The images of run 5 fit the events of run 5 only somewhat better than those of run 6, so which events belong to them is not settled. Nothing in the dataset explains the extra file.","minor",B,"finding-missing-descriptions"),
fd("metadata_insufficient","There is no README, participants table or description of the events columns. The meaning of trial_type, stimulus, response and key_id has to be read from the experiment's code.","minor",B,"finding-missing-descriptions"),
fd("format_error","The time step in the NIfTI header of the BOLD file examined is 0.07 s, the time of one slice, where the repetition time is 3.36 s as in its sidecar.","minor",B,"finding-slice-timing"),
fd("code_mismatch","The Methods exclude participants who gave one confidence level in more than 80% of trials. excludeSubjects.m computes this over all runs but tests the matrix of the last run. The code's rule gives the paper's 35 participants; the stated rule gives 39, with three of the 35 left out and seven others included.",None,B,"finding-exclusion-rule"),
fd("code_mismatch","makeFig2.mlx computes the detection AUROC2 only for participants with more than one false alarm, and the entries of one participant with a single false alarm (MP02333) stay at 0. With zeros, yes against no gives t(34) = 7.84 (paper 7.83) and yes no longer differs from discrimination; with the areas computed, yes is significantly above discrimination (t(34) = 4.03).",None,B,"claim:auroc2-no-below-discrimination"),
fd("paper_inconsistency","The table of the global confidence model in Appendix 3 and its map on NeuroVault seem to show the main effect of correct trials and not the effect of confidence in them. Here the main effect has the table's signs in six of seven regions with similar values, and correlates with the authors' map at 0.89, while the confidence effect has the opposite sign in vmPFC and BA46 and correlates at -0.04.",None,F,"claim:global-confidence-correct-trials"),
fd("other","Two of the group maps in NeuroVault collection 6065, those for the main effect of task and for the interaction of confidence and task, are the same image. It follows the interaction computed here (correlation 0.60) and not the main effect of task (0.06).",None,F,"finding-neurovault-identical-maps","paper"),
fd("code_mismatch","The Methods put slice timing after realignment and unwarping. The file prefix in the authors' design files (swuaf) shows that slice timing came first."),
fd("methods_unavailable","Which physiological measures were recorded, and which model turned them into regressors? The Methods say only 'regressors for physiological measures'. The design files have 14 columns per run, without names, and two outcomes depend on them."),
fd("methods_unavailable","How were switch and repeat trials modelled? The Results give the comparison but no model, and the code has none. It is open whether a pair is two immediately successive trials, and whether the trials had their own regressors or single-trial estimates. FPl gives p = 0.055, 0.060, 0.095 and 0.134 over four readings."),
fd("methods_unavailable","How was confidence split at the median for the cross-classification (over the participant or by run, and where did ratings equal to the median go), and which correction and sidedness were used? None of the readings tried gives accuracy above chance in pMFC or BA46."),
fd("methods_unavailable","Which threshold was applied to the two atlases to make the masks of the ventral striatum, FPl, FPm and BA46? The paper gives none. The thresholds tried for the frontopolar regions give the same outcomes."),
]
GH="https://github.com/matanmazor/detectionVsDiscrimination_fMRI at commit 300b45439756c90dfc3656255305675b50e60f46"
inp=[("First-level and slice timing settings (project_params.mat, SPM.mat), the exclusion and figure code, and, for a variant only, 14 physiological columns per run from the authors' SPM.mat files",GH),
("Tissue probability map and intracranial mask of SPM12 (tpm/TPM.nii, tpm/mask_ICV.nii)","https://github.com/spm/spm12 at commit 03ac9473cad402407b6472228377c0167fdc54b8"),
("Oxford-Imanova striatal structural atlas and the parcellation of Neubert et al. (2014), from FSL's atlas package, SHA-256 3ac89f5f67de84054e1e576c9ad5f7ef6f562cef7b2504a3fa992c079cf72f8c","https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2"),
("The authors' group maps, used for the four regions defined by clusters and for comparison; the SHA-256 of each file is printed in the notebook","https://neurovault.org/collections/6065/"),
("Clustering, mask and grid settings of the group pipeline, read and not run","https://github.com/metacoglab/MetaLabCore at commit 5b540b3")]
A=dict(schema_version=3,id="mazor-2020-01",datasets=[dict(archive="openneuro",id="ds003669",version="1.0.0",doi="10.18112/openneuro.ds003669.v1.0.0",relation="primary")],paper="doi:10.7554/elife.53900",date="2026-12-31",entry="mazor-2020",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52965944700")),
inputs=[dict(what=a,source=b) for a,b in inp],outcomes=outs,findings=fi)
class D(yaml.SafeDumper): 
    def ignore_aliases(s,d): return True
t=yaml.dump(A,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-31'","date: 2026-12-31")
open("attempts/mazor-2020-01.yaml","w").write(t)
import collections; print(collections.Counter(o["outcome"] for o in outs),len(outs))
E
python3 $TMPDIR/w/build/att.py; python tools/entry.py check entries/mazor-2020 | tail; head -60 attempts/mazor-2020-01.yaml; git -C $TMPDIR/w/mlc remote -v | head -1; git -C $TMPDIR/w/code remote -v | head -1; git -C $TMPDIR/w/mlc log -1 --format=%H; grep -c " rather \|—" attempts/mazor-2020-01.yaml; date -u
```

```
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
741-                        help="a notebook that takes longer than this fails")
742-    parser.add_argument("--fresh", action="store_true",
Installed kernelspec registry-mazor-2020 in executed/mazor-2020/.venv/share/jupyter/kernels/registry-mazor-2020
0 error(s)
pass  behaviour_mazor_2020.ipynb  (343 s)
pass  fmri_mazor_2020.ipynb  (2895 s)

real	54m15.224s
user	181m23.719s
sys	4m22.747s
Thu Dec 31 16:07:20 UTC 2026
```

```
Counter({'reproduced': 30, 'not_reproduced': 5, 'partially_reproduced': 3}) 38
0 error(s)
schema_version: 3
id: mazor-2020-01
datasets:
- archive: openneuro
  id: ds003669
  version: 1.0.0
  doi: 10.18112/openneuro.ds003669.v1.0.0
  relation: primary
paper: doi:10.7554/elife.53900
date: 2026-12-31
entry: mazor-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
[... 47 more lines not kept]
```

**Agent**

The clean run passed, at 6 and 48 minutes. My conclusions were written against cached results, so I'll compare the executed outputs with them line by line before relying on the text.

**Agent calls Bash**

```bash
cd  V=$TMPDIR/w/v/bin/python; ls executed/mazor-2020
for p in "behaviour_mazor_2020 behaviour_mazor_2020" "fmri_mazor_2020 f"; do set -- $p; $V $TMPDIR/w/show.py executed/mazor-2020/$1.ipynb > $TMPDIR/w/x_$1.txt; echo "== $1: $(wc -l < $TMPDIR/w/x_$1.txt) lines"; diff $TMPDIR/w/$2.txt $TMPDIR/w/x_$1.txt | head -40; done
grep -n "minutes\|match to the structural" $TMPDIR/w/x_fmri_mazor_2020.txt
$V - <<'E'
import nbformat
for f in ("behaviour_mazor_2020","fmri_mazor_2020"):
    n=nbformat.read(f"entries/mazor-2020/{f}.ipynb",4); print(f,any(c.get("outputs") for c in n.cells if c.cell_type=="code"),"TODO" in str(n))
E
```

```
behaviour_mazor_2020.ipynb
fmri_mazor_2020.ipynb
result.json
== behaviour_mazor_2020: 250 lines
== fmri_mazor_2020: 573 lines
18c18
< 0 minutes
---
> 45 minutes
28c28
< runs with another best shift: {('MP02319', 3): -3.36, ('MP02319', 4): -3.36, ('MP02319', 5): 13.44, ('MP02320', 2): -3.36, ('MP02324', 1): 3.36, ('MP02324', 3): -6.72, ('MP02324', 5): 3.36, ('MP02325', 5): -3.36, ('MP02327', 4): -3.36, ('MP02336', 1): 3.36, ('MP02336', 5): 3.36, ('MP02337', 2): 13.44, ('MP02337', 3): 3.36, ('MP02341', 2): 3.36, ('MP02341', 5): 3.36, ('MP02348', 3): 3.36, ('MP02348', 5): 3.36, ('MP02353', 3): 3.36, ('MP02353', 5): -3.36, ('MP02363', 3): 16.8, ('MP02368', 4): -3.36, ('MP02376', 3): 3.36, ('MP02407', 5): -3.36, ('MP02408', 1): -3.36, ('MP02408', 3): -3.36, ('MP02408', 4): -3.36, ('MP02417', 2): 3.36, ('MP02417', 5): -3.36, ('MP02504', 1): -3.36, ('MP02523', 3): -3.36, ('MP02546', 1): -3.36, ('MP02546', 5): -3.36, ('MP02552', 2): -10.08, ('MP02552', 4): 26.88, ('MP02552', 5): -3.36, ('MP02333', 2): 3.36, ('MP02399', 5): -3.36}
---
> runs with another best shift: {('MP02327', 4): -3.36, ('MP02325', 5): -3.36, ('MP02324', 1): 3.36, ('MP02324', 3): -6.72, ('MP02324', 5): 3.36, ('MP02348', 3): 3.36, ('MP02348', 5): 3.36, ('MP02368', 4): -3.36, ('MP02353', 3): 3.36, ('MP02353', 5): -3.36, ('MP02408', 1): -3.36, ('MP02408', 3): -3.36, ('MP02408', 4): -3.36, ('MP02407', 5): -3.36, ('MP02504', 1): -3.36, ('MP02546', 1): -3.36, ('MP02546', 5): -3.36, ('MP02333', 2): 3.36, ('MP02399', 5): -3.36, ('MP02319', 3): -3.36, ('MP02319', 4): -3.36, ('MP02319', 5): 13.44, ('MP02320', 2): -3.36, ('MP02336', 1): 3.36, ('MP02336', 5): 3.36, ('MP02341', 2): 3.36, ('MP02341', 5): 3.36, ('MP02363', 3): 16.8, ('MP02376', 3): 3.36, ('MP02417', 2): 3.36, ('MP02417', 5): -3.36, ('MP02523', 3): -3.36, ('MP02552', 2): -10.08, ('MP02552', 4): 26.88, ('MP02552', 5): -3.36, ('MP02337', 2): 13.44, ('MP02337', 3): 3.36}
35c35
< match to the structural image with the field-map shift subtracted (-1), left ou
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c . $TMPDIR/w/x_fmri_mazor_2020.txt; grep -n "swuaf" -r $TMPDIR/w/*.py entries/mazor-2020/*.py | head -5; grep -rn "suffix\|prefix" $TMPDIR/w/mat.py | head; python tools/entry.py handover entries/mazor-2020; ls -R executed/mazor-2020/handover | head -20; git status --short; python tools/entry.py check entries/mazor-2020 | tail -1; date -u
```

```
549
wrote executed/mazor-2020/handover
executed/mazor-2020/handover:
behaviour_mazor_2020.ipynb
detconf.py
fmri.py
fmri_mazor_2020.ipynb
mazor-2020.yaml
models.py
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
?? attempts/mazor-2020-01.yaml
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  V=$TMPDIR/w/v/bin/python; $V - <<'E'
import nbformat,re
for f in ("behaviour_mazor_2020","fmri_mazor_2020"):
    n=nbformat.read(f"executed/mazor-2020/handover/{f}.ipynb",4)
    for i,c in enumerate(n.cells):
        if c.cell_type=="markdown" and not c.source.startswith("### "): print(f"--{f[:4]} {i}:",c.source[:1500])
    s=nbformat.writes(n); print("dash",s.count("\\u2014"),s.count("—"),"rather",len(re.findall(r"\brather\b",s)))
E
ls -ld scripts; git ls-files scripts | head -2
$V -I - "$TMPDIR/w/code" <<'E'
import sys,glob,scipy.io
f=sorted(glob.glob(sys.argv[1]+"/analyzed/DM431555/*/SPM.mat"))[0]
s=scipy.io.loadmat(f,struct_as_record=False,squeeze_me=True,variable_names=["SPM"])["SPM"]
print(f.split("/")[-2],str(s.xY.P[0])[-60:])
E
```

```
--beha 0: # Mazor, Friston and Fleming (2020) from ds003669, part 1: data checks, behaviour and models

**Paper.** Mazor M, Friston KJ, Fleming SM (2020). Distinct neural contributions to metacognition for detecting,
but not discriminating visual stimuli. *eLife* 9:e53900. [doi:10.7554/elife.53900](https://doi.org/10.7554/elife.53900).
The claims file was written from the published article as PubMed Central serves it (PMC7170652), with its appendices.

**Dataset.** [OPENNEURO:ds003669](https://openneuro.org/datasets/ds003669/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds003669.v1.0.0. The paper cites no version. This is the only published snapshot. Every file is
read from the address the archive's API gives for that snapshot; the `id` of each kind of file read is printed below.

**What the dataset holds.** 46 participants with a structural image, field maps and five runs of BOLD, and events files
for 47 names. It has no README, no participants table, no description of the events columns and no physiological
recordings. Part 2 (`fmri_mazor_2020.ipynb`) tests the imaging claims.

**Method.** M1, O1 and so on are the numbered notes in the opening comment of `claims/mazor-2020.yaml`. The code of the paper
is github.com/matanmazor/detectionVsDiscrimination_fMRI at commit 300b454.

| Claim | Status here |
|---|---|
| performance-matched | tested |
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; mkdir -p $TMPDIR/w/bak && cp -a executed/mazor-2020 $TMPDIR/w/bak/executed && cp -a entries/mazor-2020 $TMPDIR/w/bak/entry
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/build/mk.py";s=open(p).read()
a='''With the authors' columns the right temporoparietal cluster survives correction and the medial cluster grows to include the printed pre-SMA peak. Two claims below would then be
partially reproduced in place of not reproduced. The missing recordings are therefore a likely part of the difference from the paper.'''
assert a in s
s=s.replace(a,"The variant named authors' physiology in the tables below uses these columns. The columns are the authors' processed values, so they cannot be checked against recordings.")
b="It has no physiological recordings, which the paper's models use, and two whole-brain outcomes depend on them."
assert b in s
s=s.replace(b,b+" With the authors' columns `rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters` would be partially reproduced in place of not reproduced, so the missing recordings are a likely part of the difference from the paper.")
open(p,"w").write(s)
E
python3 $TMPDIR/w/build/mk.py && $TMPDIR/w/v/bin/python $TMPDIR/w/build/nb2.py entries/mazor-2020/fmri_mazor_2020.ipynb && diff <(python3 -c "import json;print('\n'.join(''.join(c['source']) for c in json.load(open('$TMPDIR/w/bak/entry/fmri_mazor_2020.ipynb'))['cells']))") <(python3 -c "import json;print('\n'.join(''.join(c['source']) for c in json.load(open('entries/mazor-2020/fmri_mazor_2020.ipynb'))['cells']))")
time python tools/entry.py --timeout 4500 --max-minutes 75 all entries/mazor-2020 2>&1 | tail -5; date -u
```

```
Thu Dec 31 16:08:59 UTC 2026
214,215c214
< With the authors' columns the right temporoparietal cluster survives correction and the medial cluster grows to include the printed pre-SMA peak. Two claims below would then be
< partially reproduced in place of not reproduced. The missing recordings are therefore a likely part of the difference from the paper.
---
> The variant named authors' physiology in the tables below uses these columns. The columns are the authors' processed values, so they cannot be checked against recordings.
454c453
< **About the dataset.** It has no physiological recordings, which the paper's models use, and two whole-brain outcomes depend on them. Part 1 has the other findings.
---
> **About the dataset.** It has no physiological recordings, which the paper's models use, and two whole-brain outcomes depend on them. With the authors' columns `rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters` would be partially reproduced in place of not reproduced, so the missing recordings are a likely part of the difference from the paper. Part 1 has the other findings.
Installed kernelspec registry-mazor-2020 in executed/mazor-2020/.venv/share/jupyter/kernels/registry-mazor-2020
0 error(s)
pass  behaviour_mazor_2020.ipynb  (333 s)
pass  fmri_mazor_2020.ipynb  (2897 s)

real	54m10.447s
user	180m11.986s
sys	4m26.085s
Thu Dec 31 17:03:11 UTC 2026
```

**Agent**

The re-run passed. Now the final comparison, handover and check.

**Agent calls Bash**

```bash
cd  V=$TMPDIR/w/v/bin/python
for f in behaviour_mazor_2020 fmri_mazor_2020; do $V $TMPDIR/w/show.py executed/mazor-2020/$f.ipynb > $TMPDIR/w/y_$f.txt; diff -q $TMPDIR/w/x_$f.txt $TMPDIR/w/y_$f.txt && echo "$f identical to first clean run"; diff $TMPDIR/w/x_$f.txt $TMPDIR/w/y_$f.txt | cut -c1-120 | head -8; done
python tools/entry.py handover entries/mazor-2020; grep -c "partially reproduced\|not reproduced" executed/mazor-2020/handover/*.ipynb
python tools/entry.py check entries/mazor-2020 | tail -2; git status --short attempts entries claims docs questions; git diff --stat | tail -2; date -u
```

```
behaviour_mazor_2020 identical to first clean run
Files /tmp/claude-1001/w/x_fmri_mazor_2020.txt and /tmp/claude-1001/w/y_fmri_mazor_2020.txt differ
28c28
< runs with another best shift: {('MP02327', 4): -3.36, ('MP02325', 5): -3.36, ('MP02324', 1): 3.36, ('MP02324', 3): -6.
---
> runs with another best shift: {('MP02327', 4): -3.36, ('MP02325', 5): -3.36, ('MP02324', 1): 3.36, ('MP02324', 3): -6.
wrote executed/mazor-2020/handover
executed/mazor-2020/handover/behaviour_mazor_2020.ipynb:0
executed/mazor-2020/handover/fmri_mazor_2020.ipynb:0
0 error(s)
?? attempts/mazor-2020-01.yaml
?? entries/mazor-2020/
Thu Dec 31 17:04:05 UTC 2026
```

**Agent**

I finished steps 1 to 6 of the Author section for `mazor-2020`. All 38 claims were tested: 30 reproduced, 3 partially reproduced, 5 not reproduced, none blocked. The final clean run and `check` both passed (0 errors), the handover package is built, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Here (paper) |
|---|---|---|
| performance-matched | reproduced | t -0.90, -0.30 (same) |
| responses-balanced | reproduced | t -0.39, 0.22 (same) |
| highest-confidence-most-common | reproduced | all four responses |
| confidence-higher-for-yes | reproduced | t 4.82 (4.85) |
| maximum-confidence-share | reproduced | 45.5%, 26.2% (46%, 26%) |
| auroc2-yes-above-no | reproduced | t 8.29 (7.83) |
| auroc2-no-below-discrimination | **partial** | "no" t -5.63 (-4.89); "yes" t 4.03, significant (1.84, not significant) |
| auroc2-equal-for-orientations | reproduced | t 0.06 (same) |
| rt-correct-faster | reproduced | 850, 939 ms (849, 938) |
| rt-yes-faster | reproduced | 850, 896 ms (same) |
| button-presses-equal | reproduced | smallest p 0.14 |
| zroc-slopes | reproduced | 1.01 and about 0.70 |
| model-sdt | reproduced, seed-sensitive | one of five seeds would give partial |
| model-dynamic-criterion | reproduced | all five seeds |
| model-attention-monitoring | reproduced, seed-sensitive | linear part fails in two of five seeds |
| confidence-linear-rois | reproduced | all four regions |
| confidence-linear-no-interaction-rois | reproduced | smallest p 0.26 |
| confidence-linear-no-interaction-fpc | reproduced | nothing survives |
| wholebrain-no-task-by-confidence | reproduced | nothing survives |
| rtpj-confidence-by-response | **not reproduced** | 14 voxels, z 3.70, corrected p 0.62, same peak voxel (101 voxels, z 5.10) |
| rtpj-quadratic | reproduced | t 5.57, 2.11 (5.21, 2.06) |
| rtpj-linear-interaction-survives | **not reproduced** | t 0.81 (2.09) |
| prespecified-rois-no-quadratic | **partial** | ventral striatum p 0.025 |
| prespecified-rois-no-interaction-categorical | reproduced | smallest p 0.12 |
| fpc-positive-quadratic | reproduced | t 3.23, 2.24, 3.22 |
| fpc-quadratic-in-detection | reproduced | t 2.89, 4.35 (3.04, 3.90) |
| fpc-no-quadratic-in-discrimination | reproduced | t 0.02, 0.96 |
| fpm-linear-interactions | **partial** | task t -2.50 (-2.11); yes/no t 0.90 (2.10) |
| wholebrain-quadratic-detection-clusters | **not reproduced** | one cluster, holding no printed peak (three clusters) |
| wholebrain-no-quadratic-discrimination | reproduced | nothing survives |
| rba10-linear-by-task | reproduced | t -3.09 (-3.13) |
| quadratic-similar-for-yes-and-no | reproduced | smallest p 0.15 |
| metacognitive-efficiency-uncorrelated | reproduced | smallest p 0.07 |
| variance-ratio-uncorrelated | reproduced | largest correlation 0.24 |
| switch-against-repeat | reproduced, **assumed** | FPl t 1.99, p 0.055 (2.03, 0.05) |
| global-confidence-correct-trials | **not reproduced** | signs opposite in vmPFC and BA46 |
| no-main-effect-of-task | reproduced | smallest p 0.29 |
| cross-classification-visibility | **not reproduced** | no reading passes |

## 2. Findings, assumptions and questions

**Dataset**
- **Critical:** the onsets of MP02376 and MP02408 are on a clock 16.8 s off everyone else's.
- **Critical:** sub-MP02340's events are a copy of sub-MP02319's, with no images.
- **Major:** there are no physiological recordings. With the columns kept in the authors' design files, `rtpj-confidence-by-response` and `wholebrain-quadratic-detection-clusters` would become partially reproduced.
- **Minor:**
  - Slice times are all zero in 103 of 230 runs.
  - MP02523 has an extra events file, and which events belong to its run 5 is unsettled.
  - The events columns are not described.
  - The image header examined gives a wrong time step.

**Paper and code**
- The exclusion code tests only the last run. That gives the paper's 35 participants; the rule as written gives 39.
- The figure code leaves one participant's detection AUROC2 values at 0, which probably explains the "yes" difference.
- The Appendix 3 table seems to show the main effect of correct trials, not the effect of confidence.
- Two of the authors' NeuroVault maps are the same image.
- The authors' files show slice timing done first, against the Methods.

**Assumption:** only `switch-against-repeat` is marked as assumed. I took immediately successive trials, with one switch and one repeat regressor per task. The other three readings would give partial.

**Questions for the authors**
1. Which physiological measures were recorded, and how were they modelled?
2. How were switch and repeat trials paired and modelled?
3. How were the median split, correction and sidedness set for the cross-classification?
4. What thresholds were used for the atlas masks?

I asked a reader nothing.

## 3. Protocol points

1. **Handover can leak outcomes.** It only strips cells that open with "**Result:" and the summary. One of my finding cells stated two outcomes, so I reworded it and re-ran everything. A warning in the protocol would help.
2. **Any text edit forces a full re-run.** That one-sentence fix cost 54 minutes. The second run printed the same results.
3. **Clock note M5 in the claims file holds for only two participants.** I followed the data and recorded it, without a reader question, since it is not a misreading of the paper.
4. **Several readings, no stated judge.** `switch-against-repeat` does not say which reading decides. I used the first, as the file's opening comment suggests.
5. **Authors' derived files.** The protocol does not say whether they may stand in for missing data. I used the physiological columns only as a variant that decides nothing.
6. **Unsettled clocks.** For six runs the images could not confirm the clock. The protocol says to name them but not whether to drop them; I kept them.
7. **Severity of the partly zero slice times.** This was a judgement call; I chose minor because the other runs show the right values.

## 4. Runtime and failures

- **Runtime:** the behaviour notebook takes 6 minutes and the imaging notebook 48. The last full run ended at 17:03 UTC. It went past your 16:53 mark, but only as the re-run for the leak; no new analysis was done.
- **Failures:** neither clean run failed. Two cells failed in development and were fixed.
- **Corrected along the way:** I had first noted the slice times as zero in every run. The notebook's own check showed otherwise, and the text was corrected before the clean runs.
- **Main limit:** the imaging pipeline is a Python re-implementation of SPM12, so the imaging differences may come from this attempt and not the paper.

The record is `attempts/mazor-2020-01.yaml`, the entry is `entries/mazor-2020/`, and the verifier's package is `executed/mazor-2020/handover/`.

## End of run

92 turns, 248 minutes, $10.39 at API prices, result: success.
