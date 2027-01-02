# goueytes-2025 · author · run 53321027858

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts tools docs
```

**Agent calls Bash**

```bash
cat claims/goueytes-2025.yaml README.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (97.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bbg84nl1x.txt

Preview (first 2KB):
Sat Jan  2 16:36:25 UTC 2027
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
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
 "file_path": "claims/goueytes-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Goueytes et al. (2025), Nature Communications 16, 6998, doi:10.1038/s41467-025-61744-8,
2	# "Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of
3	# mind". Data in OPENNEURO:ds006253.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened. What its archive page says
6	# was read only as the registry records it (papers/match/openneuro-ds006253.yaml and the entry in
7	# targets/openneuro.json: name, 21 subjects, folder names).
8	#
9	# TEXT READ. The version of record as served by PubMed Central (PMC12311133, JATS flattened), main text with
10	# Methods, legends and Table 1, and the Supplementary Information PDF (MOESM1, 18 pages, Figures S1 to S14,
11	# Tables S1 to S4), read as text extracted from the PDF. The second PDF (MOESM2) holds only a "Please wait"
12	# page. Pages 1 to 7 of the supplement (Figures S1 to S9) were also read as images. No image of a main
13	# figure was at hand, so values shown only inside main figures are not given.
14	# Claims whose source says "Supplementary Information" quote that PDF. To check them, give the quote checker
15	# the supplement's extracted text as a second file; against the main text alone their quotes are not found.
16	#
17	# CODE READ. The paper links OSF 2KT97, whose only content is a linked GitLab repository,
18	# gitlab.com/nfaivre/meta_rdk_public, read at commit 4c3c988e42e806398381a059e947b43f9f5c262f (2025-07-31).
19	# It holds the task (Paradigm), MATLAB preprocessing (Preprocessing), Python notebooks (Analysis) and the
20	# race model (Model). Only the source of the notebooks was read, not their saved outputs. Not opened:
[... 1098 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# OpenNeuro
2	
3	- **Datasets.** An OpenNeuro dataset, named by its accession number:
4	  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
5	  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
6	  and iEEG. The registry's list, `targets/openneuro.json`, is built from
7	  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
8	  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
9	  records its layout (how many files of each BIDS kind, with their sizes),
10	  the BIDS validator's errors, whether it has events files and derivatives,
11	  and its top-level files with their checksums; for now it holds three
12	  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
13	  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
14	  several places, none required: the paper DOI fields of OpenNeuro's metadata
15	  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
16	  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
17	  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
18	  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19	  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
20	- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
ls . paper entries claims attempts tools docs; wc paper/* README.md docs/design.md; nproc; free -g; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers/datasets/goueytes* questions/goueytes* papers/author-notes 2>&1 | head -40; cat papers/datasets/goueytes-2025.yaml; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; wc attempts/fouke-2025-01.yaml entries/fouke-2025/*; nproc; free -g; which uv python R; python --version
```

```
ls: cannot access 'questions/goueytes*': No such file or directory
ls: cannot access 'papers/author-notes': No such file or directory
-rw-r--r-- 1 runner runner 300 Jan  2 16:17 papers/datasets/goueytes-2025.yaml

paper:
total 5260
drwxr-xr-x  2 runner runner    4096 Jan  2 16:36 .
drwxr-xr-x 20 runner runner    4096 Jan  2 16:36 ..
-rw-r--r--  1 runner runner 3631691 Jan  2 16:36 10.1038-s41467-025-61744-8.supp-41467_2025_61744_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner 1665774 Jan  2 16:36 10.1038-s41467-025-61744-8.supp-41467_2025_61744_MOESM2_ESM.pdf
-rw-r--r--  1 runner runner   77268 Jan  2 16:36 10.1038-s41467-025-61744-8.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-025-61744-8
title: Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes
  of mind
datasets:
- archive: openneuro
  id: ds006253
  relation: primary
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request,collections,re
q='{ snapshot(datasetId: "ds006253", tag: "1.0.3") { created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds006253"){snapshots{tag created}} }'
r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json','User-Agent':'registry-client'})
d=json.load(urllib.request.urlopen(r,timeout=120))['data']
json.dump(d,open('files.json','w'))
print(d['dataset'],d['snapshot']['description'],d['snapshot']['created'])
f=[x for x in d['snapshot']['files'] if not x['directory']]
print(len(f),sum(x['size'] for x in f)/1e9)
c=collections.defaultdict(lambda:[0,0])
for x in f:
    k=re.sub(r'\d+','#',x['filename']);c[k][0]+=1;c[k][1]+=x['size']
for k,v in sorted(c.items()):print(v,k)
E
python3 ls.py | head -150; pwd
```

```
{'snapshots': [{'tag': '1.0.0', 'created': '2025-05-21T15:11:56.000Z'}, {'tag': '1.0.1', 'created': '2025-05-27T11:24:55.000Z'}, {'tag': '1.0.2', 'created': '2025-05-28T08:18:17.000Z'}, {'tag': '1.0.3', 'created': '2025-07-25T09:13:28.000Z'}]} {'Name': 'MetaRDK', 'ReferencesAndLinks': ['https://doi.org/10.1101/2024.03.23.586414'], 'HowToAcknowledge': None} 2025-07-25T09:13:28.000Z
201 16.966367851
[1, 63] .datalad/config
[1, 427] .gitattributes
[1, 148] CHANGES
[1, 3863] README
[1, 1065] dataset_description.json
[21, 3528797] derivatives/anat/sub-#/ses-#/sub-#-anat.csv
[1, 152471] derivatives/anat/sub-#/ses-#/sub-#.csv
[22, 1516022] derivatives/beh/sub-#/ses-#/sub-#_beh.csv
[22, 16945445363] derivatives/hga/sub-#/ses-#/sub-#_smhga.pickle
[22, 15052769] derivatives/velocities/sub-#/ses-#/sub-#_vel.csv
[1, 756] participants.json
[1, 639] participants.tsv
[21, 5838] sub-#/ses-#/ieeg/sub-#_ses-#_acq-#_space-fsaverage_coordsystem.json
[21, 87946] sub-#/ses-#/ieeg/sub-#_ses-#_acq-#_space-fsaverage_electrodes.tsv
[21, 138045] sub-#/ses-#/ieeg/sub-#_ses-#_task-MetaRDK_acq-#_run-#_channels.tsv
[21, 6846] sub-#/ses-#/ieeg/sub-#_ses-#_task-MetaRDK_acq-#_run-#_events.json
[21, 403815] sub-#/ses-#/ieeg/sub-#_ses-#_task-MetaRDK_acq-#_run-#_events.tsv
[1, 22978] sub-#/sub-#_space-mni_electrodes.tsv
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cat.py <<'E'
import json,sys,urllib.request
d=json.load(open('files.json'));F={x['filename']:x for x in d['snapshot']['files']}
import re
for a in sys.argv[2:]:
    for k in F:
        if re.search(a,k) and not F[k]['directory']:
            t=urllib.request.urlopen(F[k]['urls'][0],timeout=60).read().decode('utf8','replace')
            print('=====',k,F[k]['size'],F[k]['id'],F[k]['urls'][0][:60]);print(t[:int(sys.argv[1])])
E
python3 cat.py 5000 '^README' '^CHANGES' 'description' 'participants'
python3 cat.py 900 'sub-01.*(beh|vel|anat|json|events|channels|electrodes|sub-01.csv)'
python3 - <<'E'
import json
for x in json.load(open('files.json'))['snapshot']['files']:
    if x['filename'].startswith('deriv') and not x['directory']: print(x['size'],x['filename'])
E
pip list 2>/dev/null | grep -i -E "numpy|pandas|scipy|statsm|matplotlib|pdf|numba"
```

**Agent calls Bash**

```bash
fold -s -w 1500 paper/*.txt | head -c 80000 | grep -n "" | sed -n '1,400p' | head -c 29000
```

```
===== README 3863 1a70c4716a924bc3b2be0c510a0b07829d9975ce https://s3.amazonaws.com/openneuro.org/ds006253/README?versi
## Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of mind

Goueytes, D., Gigyer, L., Rouy, M., Hoffmann, D., Minotti, L., Kahane, P., Pereira, M., and Faivre, N. Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of mind.

## Overview

### Overview of the task

MetaRDK is a project aiming to understand the neural correlates of decision making and decision making-related metacognition. Epileptic patient with pharmacology intractable epilepsy performed a perceptual decision making task associated with a confidence judgement task.
The patients had to decide within a window of 6s if a a cloud of dot displayed at the center of the screen was moving right or left, and provide their answer by moving a computer mouse and clicking on the corresponding right/left target. The difficulty of the task was titrated for all patients at 70% correct using an adaptive staircase.
After each answer patients were prompted to evaluate how confidence they felt in their decision on a scale from 0 to 100 (0 : Sure to be wrong, 50 : answered at random, 100 : Sure to be right

All scripts for the task, data processing and analysis are available here  : doi: 10.17605/OSF.IO/2KT97

### Description of the contents of the dataset

This dataset contains the high-gamma content (average power modulation in five non-overlapping frequency bands between 70 and 150Hz) of the patient while they performed the task. The data are segmented, and each segment contain high-gamma activity from trial onset (clicking on the start button) to trial offset (following the confidence judgement response), sampled at 512Hz.
All information regarding the behavior of the patients (stimulus onset, response time, confidence judgements) are available in the derivative/beh directory as a separated .csv table fo
[... 356 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## Methods\|^## " paper/*.txt | tail -50; awk '/^## Methods|^## Participants/{p=1} /^## References|^## Supplementary/{p=0} p' paper/*.txt | head -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=$OLDPWD; which pdftotext; uv venv -q v && uv pip install -q -p v/bin/python pypdf numpy pandas scipy statsmodels matplotlib numba fsspec aiohttp requests && v/bin/python -c "
import pypdf
r=pypdf.PdfReader('$R/paper/10.1038-s41467-025-61744-8.supp-41467_2025_61744_MOESM1_ESM.pdf')
for i,p in enumerate(r.pages): print('\n### page',i+1);print(p.extract_text())
" > supp.txt; wc supp.txt; head -c 29000 supp.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p code && cd code && curl -sSL -m 120 -o c.tgz "https://gitlab.com/nfaivre/meta_rdk_public/-/archive/4c3c988e42e806398381a059e947b43f9f5c262f/a.tar.gz"; ls -la; tar xzf c.tgz && find . -type f | head -150 | xargs ls -la
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent**

The dataset holds high-gamma pickles (17 GB), behaviour, velocity and anatomy for 22 patients, so most claims look testable. I'm reading the paper's linked code before writing the analysis.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; cat > ../../../nb.py <<'E'
import json,sys
for f in sys.argv[1:]:
    print('#########',f)
    for c in json.load(open(f))['cells']:
        if c['cell_type']=='code': print('# ----');print(''.join(c['source']))
        else: print('"""',''.join(c['source'])[:400],'"""')
E
cat cf.py subject_ids.txt mars_atlas_ref.csv; cat func.py | head -c 24000
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bzf71cf58.txt

Preview (first 2KB):
downsample = 64

sampling_freq = 512
window_stim = [0.5, 2]

window_move = [0.5,0.5]

baseline_window = [0.5,0] #0.5 before stimulus onset
post_window1 = [-0.15, 0.65]
post_window2 = [-0.65, 1.15]
post_window3 = [-0.1, 1.1]

min_RT = 0.1 #Minimum movement onset time under which we exclude trials
max_RT = 2.5 #Maximum movement onset time under which we exclude trials
pvalue = 0.05 #threshold P
cor_window_stim = [0.2,1] # Stimulus-aligned window for GLM analys + fdr correction
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; tail -c +24000 func.py; python3 ../../../nb.py 00*.ipynb | head -c 18000
```

```
bad_trials = np.array(bad_trials) - 1
    df_ch_mind = pd.read_csv(der_path+"/beh/"+sub+"/ses-01/"+sub+"_beh.csv",sep=",")
    ch_mind_or = df_ch_mind['ch_mind'].to_numpy(dtype = int)
    RT_chmind_or = df_ch_mind['rt_chmind'].to_numpy(dtype = float)
    flag_chmind_or = df_ch_mind['flag_chmind'].to_numpy(dtype = int)
    #Ephys
    with open(der_path+"/hga/"+sub+"/ses-01/"+sub+"_smhga.pickle", 'rb') as handle:
        data_dict = pickle.load(handle)
    ch_names = np.ndarray.tolist(data_dict['ch_names'])
    data_time = data_dict['time']
    data_trial = data_dict['trial']
    sampling_freq = data_dict['fsample']
    
    bad_el = []
    #Behav data
    trial_info =  pd.read_csv(der_path+"/beh/"+sub+"/ses-01/"+sub+"_beh.csv",sep=",")
    trial_outcome_or = trial_info['correct'].to_numpy(dtype = int)
    response_or = trial_info['r1'].to_numpy(dtype = float)
    stimonset_or = trial_info['stim_onset'].to_numpy(dtype = float)
    trialonset_or = trial_info['trial_onset'].to_numpy(dtype = float)
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 01a*.ipynb | head -c 28000
```

```
######### 01a_summary_behaviour.ipynb
""" ### Script containing all analysis regarding behaviour (descriptive + GLMs) as well as code to extract behavioural info for race model 
### + comparison between patients and control for data and model output """
# ----
%run imports.py
import cf
from os.path import dirname, join as pjoin
import scipy.io as sio
""" ### Loading all behavioural data into a dataframe """
""" Loading only short trials """
# ----
summary = {}
df_list = []
all_RT, all_conf, all_outcome, all_clicks = [],[],[],[]
sub_perf = []
sub_conf = []

for sub in cf.subs:
    
    trial_outcome2, response, stimonset, trialonset, move_onset, trial_offset, RT, RT_mv, stim_direction, bad_trials,\
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 02a*.ipynb 02b*.ipynb| head -c 29000
```

```
######### 02a_EA_el_selection.ipynb
# ----
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
mars_atlas = pd.read_csv(cf.mars_atlas_path)
# ----
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
""" ### Selecting Responsive electrodes """
# ----
data_path = cf.data_path
resp_el_new = {}
total_el = 0
resp_el_count = 0
[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 03a*.ipynb | head -c 20000;
```

```
######### 03a_ROI_analysis_RT.ipynb
""" ### GLM RT analysis + plot coefficients/record delay of first/last significant effect """
# ----
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
from scipy.signal import resample
from scipy.signal import savgol_filter
# ----
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
with open('resp_el.pickle', 'rb') as handle:
    resp_el = pickle.load(handle)
with open('EA_el.pickle', 'rb') as handle:
    EA_el = pickle.load(handle)
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w/code/meta*/Analysis; cat subject_ids.txt mars_atlas_ref.csv | head -90; head -c 14000 func.py
```

```
Sat Jan  2 16:37:28 UTC 2027
subject	date	bad trials	run	task
sub-01	'000000'	10,12,16,26,54,68,78,98,194,195	1	rdk
sub-02	'000000'	2,4,63,68,94,100,104,111,131,133,134,163,164,172,173,184,191,202	1	rdk
sub-03	'000000'	11,17,33,34,38,50,60,93,97,113,127,170,198,242,278,300	1	rdk
sub-04	'000000'	none	1	rdk
sub-05	'000000'	24,25,39,73,84,115,116,122,136,138,145,146,192,202,217,254,280,283,289	1	rdk
sub-06	'000000'	48, 117, 226	1	rdk
sub-07	'000000'	5,18,50,55,59,80,96,116,121,139,145,155,169,174,199,206,232,235,238,242,249,274	1	rdk
sub-08	'000000'	5,38,44,54,58,61,71,73,146,157,161,176,179,248,256,293	1	rdk
sub-09	'000000'	27,29,44,92,97,117,148,158,184,187,207,208,221,242,243,267,274,275,298	1	rdk
sub-10	'000000'	10,120,146,183,238	1	rdk
sub-11	'000000'	1,110,117,127,143,147,152,155,185,206,210	1	rdk
sub-12	'000000'	78,95,130,165,186,199,200,201,206,211,215,238,244,245,255	1	rdk
sub-13	'000000'	33,35,36,39,44,75,86,87,93,94,99,107,112,113,136,137,139,143,146,152,163,166,173,174,178,184	1	rdk
sub-14	'000000'	7,11,15,27,32,82,84,89,105,115,138,154,199,205	1	rdk
sub-15	'000000'	13,22,29,31,39,73,83,88	2	rdk
sub-16	'000000'	62,68,79,130,178,179,264	1	rdk
sub-17	'000000'	15,16,25,38,47,86,137,168,171,177,226,256,286	1	rdk
sub-18	'000000'	5,14,18,20,34,38,41,50,59,71,83,88,91,97,110,114,115,130,133,135,140,151,155,159,160,166,172,173,176,185,190,195,221,223,226,234,243,245,248,251,257,261,268,269,271,275,289,299	1	rdk
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 03c*.ipynb SI_fig04*.ipynb| head -c 22000
```

```
######### 03c_ROI_CoM_analysis.ipynb
""" ### Imports """
# ----
%run imports.py
%load_ext autoreload
%autoreload 2
from scipy.stats import bootstrap
from scipy.signal import resample
rng = np.random.default_rng()
import scipy.stats as stats
import random as rand
import pickle
import cf
import random
from scipy.signal import savgol_filter
from scipy.stats import mannwhitneyu
mars_atlas = pd.read_csv(cf.mars_atlas_path)
""" ### Loading data """
# ----
with open('sub_dataset_CoM.pickle', 'rb') as handle:
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; cat config.m paramset.m step1_fitrt.m step2_fitconf.m step3_modelcomp.m functions/evacc.m functions/fitrt.m functions/fitconf.m functions/dv2conf.m
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bc5i3n8sx.txt

Preview (first 2KB):
%========================================================
%   Configuration
%   
%   Goueytes et al, 2025
%   A functional overlap between evidence accumulation, confidence, 
%       and changes of mind in the insula and pre-supplementary motor area
%      
%   Michael Pereira <[removed: an e-mail address]>
%   25/01/2024
%========================================================

opts = struct();

% The directory containing the behavioral files 
opts.data_path = 'model/';

[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; cat step4_analyse.m Figure6B.m Figure1C_decision.m; head -4 data_summary_pat.csv data_summary_ctr.csv; wc -l *.csv
```

```
%========================================================
%   step4_analyse.m
%
%   Reproduces RTs, choice, confidence and changes of mind with the fitted
%   model
%
%   Goueytes et al, 2025
%   A functional overlap between evidence accumulation, confidence, 
%       and changes of mind in the insula and pre-supplementary motor area
%      
%   Michael Pereira <[removed: an e-mail address]>
%   25/01/2024
%========================================================

clear
dbstop if error %% stop upon error, only for debugging
addpath functions
config();

selgroup = 'pat'; % pat or ctr
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; cat step5_simulate.m functions/interpdv.m Figure5A_B.m Figure1C_confidence.m
```

```
%========================================================
%
%   step5_simulate.m
%
%   Simulate high-gamma activity with the fitted models
%
%   Goueytes et al, 2025
%   A functional overlap between evidence accumulation, confidence, 
%       and changes of mind in the insula and pre-supplementary motor area
%      
%   Michael Pereira <[removed: an e-mail address]>
%   22/05/2024
%========================================================
clear
dbstop if error %% stop upon error, only for debugging
addpath functions
config();


selgroup = 'pat'; % pat or ctr
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; grep -v '^%' config.m | tail -50; grep -v '^%' paramset.m;  grep -v '^%' step1_fitrt.m; grep -v '^%' step2_fitconf.m; grep -v '^%' step3_modelcomp.m
```

```
opts.sel_pat = {'sub-pat01', 'sub-pat02','sub-pat03','sub-pat04','sub-pat06', ...
    'sub-pat07', 'sub-pat08', 'sub-pat09', 'sub-pat10', 'sub-pat12','sub-pat13', ...
    'sub-pat18', 'sub-pat19', 'sub-pat22', 'sub-pat23'}; % removed 'sub-pat17' coz bad confidence 
opts.sel_ctr = {'sub-ctr01', 'sub-ctr03', 'sub-ctr05', ...
    'sub-ctr06', 'sub-ctr07', 'sub-ctr08', 'sub-ctr09', 'sub-ctr11', ...
    'sub-ctr12', 'sub-ctr13', 'sub-ctr14', 'sub-ctr15'}; % removed 'sub-ctr02 and 04 and 10, coz bad confidence 
    
opts.selsubRT.visualcortex = {'sub-pat01','sub-pat09','sub-pat21'};
opts.selsubRT.parietalcortex = {'sub-pat13','sub-pat09','sub-pat08','sub-pat16'};
opts.selsubRT.pSMA = {'sub-pat13','sub-pat03','sub-pat16'};
opts.selsubRT.dlPFC = {'sub-pat01','sub-pat02'};
opts.selsubRT.IFG = {'sub-pat01','sub-pat05','sub-pat23','sub-pat07','sub-pat16'};
opts.selsubRT.OFC = {'sub-pat01','sub-pat04','sub-pat03','sub-pat19','sub-pat22'};
opts.selsubRT.Insula = {'sub-pat01','sub-pat03','sub-pat07','sub-pat19','sub-pat18'};

opts.selsubConf.visualcortex = {'sub-pat01', 'sub-pat09'};
opts.selsubConf.parietalcortex = {'sub-pat13', 'sub-pat09', 'sub-pat08'};
opts.selsubConf.pSMA = {'sub-pat13', 'sub-pat03'};
opts.selsubConf.dlPFC = {'sub-pat01', 'sub-pat02'};
opts.selsubConf.IFG = {'sub-pat01', 'sub-pat23', 'sub-pat07'};
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model;  cat functions/evacc.m functions/fitrt.m functions/fitconf.m functions/dv2conf.m | grep -v '^%'
```

```
function [ sim ] = evacc( params, opts )


K = round(opts.L/opts.dt);

v = params.drift.val; % drift rate
B = params.bound.val; % decision bound 
tnd = params.ndtime.val; % non-decision time
tnd_var = params.ndtime_std.val; % non-decision time variability
rho = params.rho.val; % correlation between accumulators
rB = params.rbound.val; % lower bound (reflection)

if isfield(params,'tpostdecacc')
    % new time post-decisional accumulation will continue
    tpostdecacc = params.tpostdecacc.val; % lower bound (reflection)
else
    tpostdecacc = 2; % lower bound (reflection)
end
postdecacc_ = round(tpostdecacc/opts.dt);

[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py SI_r1*.ipynb | head -c 14000; grep -n "def run_GLM_CoM" -A45 func.py;  grep -n "def run_MGLM_behav" -A40 func.py; grep -n "def read_sub_data_permu" -A90 func.py | grep good_trial -B3
```

```
######### SI_r1_ROI_analysis_RT_conf_inter.ipynb
""" ### GLM RT/conf interaction analysis """
# ----
%run imports.py
%load_ext autoreload
%autoreload 2
import cf
from sklearn.linear_model import LinearRegression
from scipy.stats import spearmanr
import pickle
from scipy.signal import resample
from scipy.signal import savgol_filter
# ----
### Loading dataset
with open('sub_dataset.pickle', 'rb') as handle:
    data = pickle.load(handle)
with open('resp_el.pickle', 'rb') as handle:
    resp_el = pickle.load(handle)
with open('EA_el.pickle', 'rb') as handle:
    EA_el = pickle.load(handle)
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; for a in "02b_conf_el_selection 02c_conf_el_selection_early" "02a_EA_el_selection SI_r2a_EA_el_explo" "02b_conf_el_selection SI_r2b_conf_el_selection_explo" "02a_EA_el_selection SI_fig08a_EA_el_selection_alltrials" "02a_EA_el_selection SI_fig08b_EA_el_selection_nomaxRT"; do set -- $a; python3 ../../../nb.py $1.ipynb > /tmp/claude/a.txt 2>/dev/null || mkdir -p $TMPDIR; python3 ../../../nb.py $1.ipynb > $TMPDIR/a.txt;python3 ../../../nb.py $2.ipynb > $TMPDIR/b.txt; echo "=== $a"; diff -b $TMPDIR/a.txt $TMPDIR/b.txt | grep '^[<>]' | head -c 5000; done
```

```
/bin/bash: line 1: /tmp/claude/a.txt: No such file or directory
=== 02b_conf_el_selection 02c_conf_el_selection_early
< ######### 02b_conf_el_selection.ipynb
> ######### 02c_conf_el_selection_early.ipynb
< """ ## Using the mean Hga in a 0.4 window following on move onset, applied on all EA el and saving """
> with open('conf_select.pickle', 'rb') as handle:
>         conf_el_late = pickle.load(handle)
> with open('conf_select_resp.pickle', 'rb') as handle:
>     conf_el_resp = pickle.load(handle)
> """ ## Using the mean Hga in a 0.4 window preceding move onset, applied on all EA el and saving """
<                             averaging_window = np.where(np.logical_and(x_axis_move>0, x_axis_move<=0.4))[0]
>                             averaging_window = np.where(np.logical_and(x_axis_move>-0.40, x_axis_move<=0))[0]
>                         if ROI == 'sensorimotor':
>                             print(sub)
< with open('conf_select.pickle', 'wb') as handle:
> with open('conf_select_early.pickle', 'wb') as handle:
< %%time
> # %%time
> 
< #plt.savefig('conf_hg_vs_RT_hg_mixed_el.png')
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 03a_ROI_analysis_RT.ipynb > $TMPDIR/a.txt; for a in 03b_ROI_analysis_conf SI_fig05_ROI_analysis_acc SI_fig07_ROI_analysis_RT_coh SI_fig08c_ROI_analysis_RT_alltrials SI_fig08d_ROI_analysis_RT_nomaxRT ; do python3 ../../../nb.py $a.ipynb > $TMPDIR/b.txt; echo "=== $a"; diff -b $TMPDIR/a.txt $TMPDIR/b.txt | grep '^[<>]' | grep -v plt | head -c 4500; done; python3 ../../../nb.py 04a*.ipynb | head -c 11000;  python3 ../../../nb.py SI_fig14*.ipynb
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bqrp7fz2m.txt

Preview (first 2KB):
=== 03b_ROI_analysis_conf
< ######### 03a_ROI_analysis_RT.ipynb
< """ ### GLM RT analysis + plot coefficients/record delay of first/last significant effect """
> ######### 03b_ROI_analysis_conf.ipynb
> """ ### GLM conf analysis + plot coefficients/record delay of first/last significant effect """
< """ ### Applying mix GLM to test effect of RTs on Hga and saving corrected p_values by data point """
> """ ### Applying mix GLM to test effect of conf on Hga and saving corrected p_values by data point """
<     dict_stim = {'sub':[], 'Hg':[], 'ts':[], 'RT':[], 'el':[], 'conf':[]}
<     dict_move = {'sub':[], 'Hg':[], 'ts':[], 'RT':[], 'el':[], 'conf':[]}
>     dict_stim = {'sub':[], 'Hg':[], 'ts':[], 'el':[], 'conf':[]}
>     dict_move = {'sub':[], 'Hg':[], 'ts':[], 'el':[], 'conf':[]}
<         if sub in data.keys() and sub in EA_el.keys():
>         if sub in data.keys() and sub in EA_el.keys() and sub not in cf.subs_conf:
<                     dict_stim['RT'].extend(np.tile(data[sub]["RT_mv"][ch_mind_index], np.shape(data_stim[sub][ROI])[0]))
<                     dict_move['RT'].extend(np.tile(data[sub]["RT_mv"][ch_mind_index], np.shape(data_move[sub][ROI])[0]))
<     #if len(np.unique(dict_move["el"]))!=0:
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t1.py <<'E'
import json,requests,pickle,time,sys,numpy as np,resource,io,pickletools
d=json.load(open('files.json'));F={x['filename']:x for x in d['snapshot']['files']}
k=[f for f in F if 'sub-04_smhga' in f][0]
t=time.time()
r=requests.get(F[k]['urls'][0],stream=True)
class U(pickle.Unpickler):
    def find_class(s,m,n):
        print('CLASS',m,n); 
        if m.split('.')[0] not in('numpy','_codecs','builtins','collections'): raise ValueError(m)
        return super().find_class(m,n)
buf=io.BufferedReader(r.raw,2**22)
o=U(buf).load()
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
for a,b in o.items():
    print(a,type(b),getattr(b,'shape',None) or (len(b) if hasattr(b,'__len__') else b))
    if hasattr(b,'__len__'):
        print('   ',type(b[0]),getattr(b[0],'shape',None),getattr(b[0],'dtype',None))
print(o['ch_names'][:200],o['time'][0][:5],o['time'][0][-1],o['trial'][0][:3,:5])
E
v/bin/python t1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,400p $HOME/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bqrp7fz2m.txt | cut -c1-260 | tail -n +25 | head -c 27000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
import json,pandas as pd,numpy as np,io,requests
d=json.load(open('files.json'));F={x['filename']:x for x in d['snapshot']['files']}
pd.set_option('display.width',250,'display.max_columns',50)
B=[]
for k in sorted(F):
    if k.endswith('_beh.csv'):
        b=pd.read_csv(F[k]['urls'][0],index_col=0);b['sub']=k[-14:-8] if 0 else k.split('/')[-1][:6];B.append(b)
B=pd.concat(B);B.to_pickle('beh.pkl')
B['dt']=B.mv_onset-B.stim_onset
print(B.describe().T)
g=B.groupby('sub')
print(pd.DataFrame(dict(n=g.size(),acc=g.correct.mean(),n99=g.correct.apply(lambda x:(x==99).sum()),acc2=g.correct.apply(lambda x:x[x!=99].mean()),conf=g.conf.mean(),cle5=g.conf.apply(lambda x:(x<=.5).mean()),com=g.ch_mind.apply(lambda x:(x!=0).mean()),comn=g.ch_mind.apply(lambda x:(x!=0).sum()),dt=g.dt.mean(),l25=g.dt.apply(lambda x:(x>2.5).mean()),s1=g.dt.apply(lambda x:(x<=.1).mean()),click=g.rt1.mean(),coh=g.coh.mean())))
for c in ['correct','stim_dir','ch_mind','flag_chmind']: print(B[c].value_counts(dropna=False).to_dict())
print(B[B.ch_mind!=0][['stim_onset','mv_onset','rt_chmind','r1','ch_mind','flag_chmind','dt']].head(20))
print(pd.crosstab(B.ch_mind,B.flag_chmind)); print((B.conf-B.conf_mat).abs().max(),(B.coh-B.stim_int).abs().max(),(B.rt1-(B.r1-B.stim_onset)).abs().max())
E
v/bin/python beh.py
```

```
Exit code 1
/tmp/claude-1001/w/t1.py:10: DeprecationWarning: numpy.core.numeric is deprecated and has been renamed to numpy._core.numeric. The numpy._core namespace contains private NumPy internals and its use is discouraged, as NumPy internals can change without warning in any release. In practice, most real-world usage of numpy.core is to access functionality in the public NumPy API. If that is the case, use the public NumPy API. If not, you are using NumPy internals. If you would still like to access an internal attribute, use numpy._core.numeric._frombuffer.
  return super().find_class(m,n)
CLASS numpy.core.numeric _frombuffer
CLASS numpy dtype
6.461691617965698 0.465456
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 15, in <module>
    print(a,type(b),getattr(b,'shape',None) or (len(b) if hasattr(b,'__len__') else b))
                                                ~~~^^^
TypeError: len() of unsized object
```

```
< with open('pval_GLM_RT_stim_CA_EA.pickle', 'wb') as handle:
> with open('pval_GLM_conf_stim_CA_EA.pickle', 'wb') as handle:
< with open('pval_GLM_RT_move_CA_EA.pickle', 'wb') as handle:
> with open('pval_GLM_conf_move_CA_EA.pickle', 'wb') as handle:
< with open('coef_GLM_RT_stim_CA_EA.pickle', 'wb') as handle:
> with open('coef_GLM_conf_stim_CA_EA.pickle', 'wb') as handle:
< with open('coef_GLM_RT_move_CA_EA.pickle', 'wb') as handle:
> with open('coef_GLM_conf_move_CA_EA.pickle', 'wb') as handle:
< with open('pval_GLM_RT_stim_CA_EA.pickle', 'rb') as handle:
> with open('pval_GLM_conf_stim_CA_EA.pickle', 'rb') as handle:
< with open('pval_GLM_RT_move_CA_EA.pickle', 'rb') as handle:
> with open('pval_GLM_conf_move_CA_EA.pickle', 'rb') as handle:
< with open('coef_GLM_RT_stim_CA_EA.pickle', 'rb') as handle:
> with open('coef_GLM_conf_stim_CA_EA.pickle', 'rb') as handle:
< with open('coef_GLM_RT_move_CA_EA.pickle', 'rb') as handle:
> with open('coef_GLM_conf_move_CA_EA.pickle', 'rb') as handle:
< 
<     count = 0
<         if sub in data.keys() and sub in EA_el.keys():
>         if sub in data.keys() and sub in EA_el.keys() and sub not in cf.subs_conf:
[... 357 more lines not kept]
```

```
count         mean         std           min         25%          50%          75%          max
trial         6017.0   141.403690   84.280507  1.000000e+00   69.000000   138.000000   211.000000   300.000000
stim_int      6017.0     1.936460    0.438260  8.028515e-01    1.658063     1.884956     2.129302     3.141593
stim_dir      6017.0     1.501080    0.500040  1.000000e+00    1.000000     2.000000     2.000000     2.000000
trial_onset   6017.0  1486.535696  932.851824  9.876000e+00  738.340844  1392.567406  2097.577148  4998.954125
stim_onset    6017.0  1487.083965  932.851704  1.042400e+01  738.888844  1393.115406  2098.127148  4999.502125
r1            6017.0  1489.519980  933.602785  1.256445e+01  740.519531  1393.845703  2102.853516  5002.500977
vas_onset     6017.0  1489.823013  933.628253  1.277245e+01  740.737457  1394.073518  2103.229914  5002.982297
r2            6017.0  1492.045084  933.930604  1.612351e+01  743.018184  1396.860657  2105.307604  5013.761354
trial_offset  6017.0  1492.544084  933.930604  1.662251e+01  743.517184  1397.359657  2105.806604  5014.260354
rt1           6017.0     3.160330    1.568032  5.027344e-01    1.935375     2.886635     4.115063    10.068215
rt2           6017.0     2.222072    2.046693  0.000000e+00    1.066016     1.666618     2.617942    42.533330
conf          6017.0     0.705733    0.203900  0.000000e+00    0.520000     0.706667     0.856667     1.000000
correct       6017.0     1.138109    6.337214  0.000000e+00    0.000000     1.000000     1.000000    99.000000
ITI           6017.0     4.519304   18.811844 -9.336774e+01    1.604577     1.895262     2.367601   578.661778
mv_onset      6017.0  1488.663498  932.951187  1.143298e+01  741.573870  1394.869182  2100.202776  4999.552125
ch_mind       6017.0     0.107529    0.309810  0.000000e+00    0.000000     0.000000     0.000000     1.000000
rt_chmind     6017.0   165.466099  582.330997  0.000000e+00    0.000000     0.000000     0.000000  4828.599586
flag_chmind   601
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t2.py <<'E'
import json,pandas as pd,numpy as np,io,requests
d=json.load(open('files.json'));F={x['filename']:x for x in d['snapshot']['files']}
pd.set_option('display.width',250);pd.set_option('display.max_columns',50)
e=pd.read_csv(F['sub-01/sub-01_space-mni_electrodes.tsv']['urls'][0],sep='\t');print(len(e),e.name.tolist()[100:140],e.tail())
for s in range(1,24):
    k=[f for f in F if f'sub-{s:02d}' in f and 'derivatives/anat' in f and f.endswith('.csv')]
    if not k: print(s,'none');continue
    t=requests.get(F[k[0]]['urls'][0]).content.decode('utf8','replace')
    L=t.splitlines()
    sep='\t' if L[2].count('\t')>3 else ','
    a=pd.read_csv(io.StringIO(t),header=2,sep=sep)
    bip=a.contact.astype(str).str.contains('-')
    print(s,len(a),sep==',',list(a.columns)[:8],bip.sum(),a.contact.astype(str).tolist()[:2],a.contact[bip].tolist()[:2],a[a.columns[a.columns.str.contains('Grey')]].iloc[:,0].value_counts().to_dict() if any(a.columns.str.contains('Grey')) else None)
    a.to_pickle(f'anat{s:02d}.pkl')
    if s==1: print(a[bip].head(3).T)
E
v/bin/python t2.py; grep -v '^%' code/meta*/Preprocessing/step1_1_convertelec.m | head -90; grep -v '^%' code/meta*/Preprocessing/step2_3_mergehga.m; grep -n "savit\|sgolay\|smooth\|baseline\|ITI\|bipol" code/meta*/Preprocessing/*.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/    print(a,type(b).*/    print(a,type(b),getattr(b,'shape',None))/; s/^    if hasattr(b,'__len__'):/    if getattr(b,'shape',(1,))!=():/" t1.py; v/bin/python -W ignore t1.py
```

```
426 ['k09', 'k10', 'k11', 'k12', 'k13', 'k14', 'k15', 'o01', 'o02', 'o03', 'o04', 'o05', 'o06', 'o07', 'o08', 'o09', 'o10', 'o11', 'o12', 'o13', 'o14', 'o15', 'q01', 'q02', 'q03', 'q04', 'q05', 'q06', 'q07', 'q08', 'q09', 'q10', 'q11', 'q12', 's01', 's02', 's03', 's04', 's05', 's06']         name       x       y       z  size      mars            aal
421  z13-z14  22.189  46.071  15.497     1  R_Pfrdls  Frontal_Sup_R
422  z14-z15  21.063  48.951  17.395     1  R_Pfrdls  Frontal_Sup_R
423  z15-z16  19.874  51.809  19.298     1    R_PFrd  Frontal_Sup_R
424  z16-z17  18.634  54.668  21.205     1    R_PFrd  Frontal_Sup_R
425  z17-z18  17.352  57.507  23.094     1    R_PFrd  Frontal_Sup_R
1 426 True ['contact', 'MNI', 'T1pre Scanner Based', 'MarsAtlas', 'MarsAtlasFull', 'Freesurfer', 'GreyWhite', 'AAL'] 204 ['B01', 'B02'] ['B01-B02', 'B02-B03'] {'GreyMatter': 202, 'WhiteMatter': 202, 'not in brain matter': 20}
                                                                   222                                                223                             224
contact                                                        B01-B02                                            B02-B03                         B03-B04
MNI                                         [25.617, -15.657, -18.327]                         [29.299, -16.183, -17.872]       [32.978, -16.712, -17.51]
T1pre Scanner Based                           [22.205, -9.573, -1.782]                          [25.599, -10.354, -1.436]        [28.993, -11.136, -1.09]
MarsAtlas                                                        R_ICC                                              R_ICC                           R_ICC
MarsAtlasFull        [[u'R_ICC', 35.051546391752574], [u'R_ITCm', 1...  [[u'R_ICC', 35.670103092783506], [u'R_ITCm', 4...  [[u'R_ICC', 33.4020618556701]]
Freesurfer                                           Right-Hippocampus                                  Right-Hippocampus               Right-Hippocampus
Gre
[... 253 more lines not kept]
```

```
CLASS numpy.core.numeric _frombuffer
CLASS numpy dtype
6.76214075088501 0.464264
fsample <class 'numpy.ndarray'> ()
ch_names <class 'numpy.ndarray'> (50,)
    <class 'numpy.str_'> () <U9
sampleinfo <class 'numpy.ndarray'> (300, 2)
    <class 'numpy.ndarray'> (2,) float64
time <class 'list'> None
    <class 'numpy.ndarray'> (9339,) float64
trial <class 'list'> None
    <class 'numpy.ndarray'> (50, 9339) float64
['op01-op02' 'op02-op03' 'op03-op05' 'op05-op06' 'op06-op07' 'op07-op08'
 'op08-op09' 'op09-op11' 'op11-op12' 'xp01-xp02' 'xp02-xp03' 'xp03-xp04'
 'xp04-xp05' 'xp05-xp06' 'xp06-xp07' 'xp14-xp15' 'qp01-qp02' 'qp02-qp03'
 'qp03-qp05' 'qp05-qp06' 'qp06-qp07' 'rp01-rp02' 'rp02-rp03' 'rp06-rp07'
 'rp07-rp08' 'sp03-sp04' 'sp04-sp05' 'sp05-sp07' 'sp07-sp08' 'vp01-vp02'
 'vp02-vp03' 'vp10-vp11' 'vp11-vp12' 'vp12-vp14' 'vp14-vp15' 'up02-up03'
 'up03-up04' 'up04-up05' 'up05-up06' 'ap06-ap07' 'ap07-ap09' 'ap09-ap10'
 'ap10-ap11' 'ap11-ap12' 'bp08-bp09' 'bp09-bp10' 'cp08-cp09' 'fp03-fp04'
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/goueytes-2025; cat > entries/goueytes-2025/metardk.py <<'E'
"""Loading, selection and regression for OPENNEURO:ds006253 (Goueytes et al. 2025).

Where a parameter comes from is given next to it. "Method A" to "Method I" are
the shared methods in the opening comment of claims/goueytes-2025.yaml, which
cite the paper (doi:10.1038/s41467-025-61744-8) and its code
(gitlab.com/nfaivre/meta_rdk_public at commit
4c3c988e42e806398381a059e947b43f9f5c262f, "the code" below).

Everything is streamed from the pinned snapshot into memory. The high-gamma
files are Python pickles. They are read with an unpickler that accepts numpy
arrays and nothing else, so that a file cannot run code.
"""

import io
import json
import pickle
import re
import zlib
from concurrent.futures import ProcessPoolExecutor

import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.stats as st
from scipy.optimize import minimize
from scipy.signal import resample

DATASET, TAG = "ds006253", "1.0.3"
GRAPHQL = "https://openneuro.org/crn/graphql"
PAPER = "goueytes-2025"

# --- Parameters -----------------------------------------------------------
FS = 512            # Hz, of the deposited high gamma (README; checked against each file)
DS = 64             # Hz, for region models (Methods, Channel selection, paragraph 2)
DT_MIN, DT_MAX = 0.1, 2.5   # s, Methods, Behavioural analyses (Method A)
STIM_EPOCH = (0.5, 2.0)     # s before and after the stimulus (cf.py, window_stim)
MOVE_EPOCH = (0.5, 0.5)     # s around the decision time (Methods, Trial segmentation)
STIM_FDR = (0.2, 1.0)       # s, Methods, Generalised mixed-effects linear models (Method B)
MOVE_FDR = (-0.4, 0.4)      # s, same passage
MIN_TRIALS = 50     # trials a participant needs for high-gamma analyses (code, Method A)
N_PERM = 1000       # Methods, Evidence accumulation-candidate channels (Method G)
KEEP_S = 7.0        # s after the stimulus kept in memory (a memory choice, longer than any window used)

# The 21 participants of the paper (Table S3). sub-11 is in the dataset and not in the paper.
SUBS = [f"sub-{i:02d}" for i in (*range(1, 11), *range(12, 15), *range(16, 24))]
# Left out of confidence analyses (Methods, Participants; named in cf.py, subs_conf).
NO_CONF = ["sub-05", "sub-16", "sub-20", "sub-21"]
# Race model (Model/config.m, sel_pat).
MODEL_SUBS = [f"sub-{i:02d}" for i in (1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 13, 18, 19, 22, 23)]

# Regions, MarsAtlas labels (Supplementary Table S1; Method D).
ROIS = {
    "Visual": ["VCcm", "VCrm", "Cu"],
    "Parietal": ["SPC", "SPCm", "IPCd"],
    "pSMA": ["PMdl", "PMdm"],
    "dlPFC": ["Pfrdli", "Pfrdls"],
    "IFC": ["PFrvl", "PMrv"],
    "OFC": ["OFCv", "OFCvm", "OFCvl"],
    "Insula": ["Insula"],
}
ROI_OF = {lab: r for r, labs in ROIS.items() for lab in labs}
# All MarsAtlas labels (Analysis/mars_atlas_ref.csv in the code).
MARS = set("""VCcm VCl VCs Cu VCrm ITCm ITCr MTCc STCc STCr MTCr IPCv IPCd SPC SPCm PCm Sv Sdl Sdm
ICC PCC MCC ACC Mv Mdl Mdm PMrv PMdl PMdm PFcdl PFcdm PFrvl Pfrdli Pfrdls PFrd PFrm OFCvl OFCv OFCvm
PFCvm Insula""".split())
# Channels checked by hand against the MRI (cf.py, AI_el and RM_el; Methods, Channel selection).
TO_INSULA = {"sub-01": ["q01-q02", "q02-q03", "z05-z06"], "sub-05": ["xp04-xp05", "xp03-xp04", "xp05-xp06"],
             "sub-16": ["q01-q02"], "sub-02": ["q03-q04"], "sub-10": ["xp04-xp05", "xp05-xp06"],
             "sub-19": ["xp05-xp06", "xp06-xp07", "qp01-qp02"], "sub-22": ["qp01-qp02", "qp02-qp03"]}
REMOVED = {"sub-03": ["sp01-sp02"], "sub-07": ["y05-y06"], "sub-16": ["y02-y03", "y03-y04", "r06-r07"],
           "sub-19": ["yp04-yp05"], "sub-23": ["zp07-zp08"]}
# Trials marked as artifacts, numbered from 1 (Analysis/subject_ids.txt in the code; Method A).
BAD = {
    1: "10,12,16,26,54,68,78,98,194,195",
    2: "2,4,63,68,94,100,104,111,131,133,134,163,164,172,173,184,191,202",
    3: "11,17,33,34,38,50,60,93,97,113,127,170,198,242,278,300",
    4: "",
    5: "24,25,39,73,84,115,116,122,136,138,145,146,192,202,217,254,280,283,289",
    6: "48,117,226",
    7: "5,18,50,55,59,80,96,116,121,139,145,155,169,174,199,206,232,235,238,242,249,274",
    8: "5,38,44,54,58,61,71,73,146,157,161,176,179,248,256,293",
    9: "27,29,44,92,97,117,148,158,184,187,207,208,221,242,243,267,274,275,298",
    10: "10,120,146,183,238",
    12: "78,95,130,165,186,199,200,201,206,211,215,238,244,245,255",
    13: "33,35,36,39,44,75,86,87,93,94,99,107,112,113,136,137,139,143,146,152,163,166,173,174,178,184",
    14: "7,11,15,27,32,82,84,89,105,115,138,154,199,205",
    16: "62,68,79,130,178,179,264",
    17: "15,16,25,38,47,86,137,168,171,177,226,256,286",
    18: "5,14,18,20,34,38,41,50,59,71,83,88,91,97,110,114,115,130,133,135,140,151,155,159,160,166,172,173,"
        "176,185,190,195,221,223,226,234,243,245,248,251,257,261,268,269,271,275,289,299",
    19: "5,16,24,28,31,33,37,39,43,58,62,65,74,75,77,83,86,97,103,105,106,110,114",
    20: "15,16,18,26,31,32,33,34,37,41,42,47,61,65,71,75,89,100,111,113,123,130,131,139,140,141,142,143,147,"
        "148,149,151,154,156,157,158,159,168,173,175,176,179,186,195,196,198,201,202,205,208,213,215,216,220,"
        "234,235,239,240,249,254,256,265,267,268,274,275,276,283,287,288,290,293,295,297,298",
    21: "5,23,25,26,39,45,47,54,59,67,69,71,90,92,93,102,106,111,115,119,121,139,145,151,159,161,172,190,196,"
        "202,203,216,220,228,236,245,252,259,284,287,291,296",
    22: "5,6,8,14,34,121,128,131,152,180,197,224,238,253,266,285",
    23: "8,30,43,59,84,99,100,106,107,140,189,197,202,205,234,253,263,273,274,277,279,289,300",
}


def seed(claim, k=0):
    """The seed the protocol gives a claim, plus k."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


# --- Files ----------------------------------------------------------------
def list_files(tag=TAG):
    """{filename: {size, id, urls}} of a snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         "{ filename size annexed directory id urls } } }" % (DATASET, tag))
    r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def get_bytes(url):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 4:
                raise


def beh_path(sub):
    return f"derivatives/beh/{sub}/ses-01/{sub}_beh.csv"


def hga_path(sub):
    return f"derivatives/hga/{sub}/ses-01/{sub}_smhga.pickle"


def vel_path(sub):
    return f"derivatives/velocities/{sub}/ses-01/{sub}_vel.csv"


def load_behaviour(files, subs=SUBS):
    """One row per trial. dt is the decision time (movement onset minus stimulus onset)."""
    out = []
    for s in subs:
        b = pd.read_csv(io.BytesIO(get_bytes(files[beh_path(s)]["urls"][0])), index_col=0)
        b["sub"], b["i"] = s, np.arange(len(b))
        b["dt"] = b.mv_onset - b.stim_onset
        b["click"] = b.rt1
        b["com"] = (b.ch_mind != 0).astype(int)
        b["com_rel"] = np.where(b.com == 1, b.rt_chmind - b.stim_onset, np.nan)
        bad = {int(x) - 1 for x in BAD.get(int(s[4:]), "").split(",") if x}
        b["artifact"] = b.i.isin(bad)
        out.append(b)
    return pd.concat(out, ignore_index=True)


def keep(b, dt_max=DT_MAX, conf_rule=True, artifacts=False):
    """Trials of Method A before errors and CoM are removed (func.py, good_trial_index)."""
    k = (b.dt > DT_MIN) & (b.dt <= dt_max) & (b.correct != 99)
    if conf_rule:
        k &= b.conf > 0.5
    if not artifacts:
        k &= ~b.artifact
    return k


def load_anatomy(files, sub):
    """The anatomy table: comma or tab separated, two lines before the header."""
    p = [f for f in files if f.startswith(f"derivatives/anat/{sub}/")][0]
    t = get_bytes(files[p]["urls"][0]).decode("utf8", "replace")
    sep = "\t" if t.splitlines()[2].count("\t") > 3 else ","
    a = pd.read_csv(io.StringIO(t), header=2, sep=sep)
    a = a[a.contact.notna()].copy()
    a["contact"] = a.contact.astype(str).str.lower()
    return a.drop_duplicates("contact").set_index("contact")


class _Numpy(pickle.Unpickler):
    """Accepts numpy arrays only."""
    ok = {("numpy.core.numeric", "_frombuffer"), ("numpy._core.numeric", "_frombuffer"), ("numpy", "dtype"),
          ("numpy", "ndarray"), ("numpy.core.multiarray", "_reconstruct"),
          ("numpy._core.multiarray", "_reconstruct"), ("numpy.core.multiarray", "scalar"),
          ("numpy._core.multiarray", "scalar"), ("_codecs", "encode")}

    def find_class(self, module, name):
        if (module, name) not in self.ok:
            raise pickle.UnpicklingError(f"refused {module}.{name}")
        return super().find_class(module.replace("numpy.core", "numpy._core"), name)


def read_hga(files, sub):
    """The high-gamma file, streamed into memory."""
    for attempt in range(4):
        try:
            with requests.get(files[hga_path(sub)]["urls"][0], stream=True, timeout=120) as r:
                r.raise_for_status()
                return _Numpy(io.BufferedReader(r.raw, 2**22)).load()
        except (requests.RequestException, EOFError, OSError, pickle.UnpicklingError, ValueError):
            if attempt == 3:
                raise


def _tests(x, t_axis, trials, median_dt):
    """One-sided tests that activity after the stimulus exceeds the baseline, per channel.

    x is (channel, trial, time). Post window 200 ms to the median decision time, cut at the
    2 s where the code's epoch ends. Readings of Method E: a, b and c; 'paired' is reading a
    with a paired test (the code's is a two-sample test), b2 is b two-sided."""
    post = (t_axis >= 0.2) & (t_axis <= min(median_dt, STIM_EPOCH[1]))
    m_post = np.nanmean(x[:, trials][:, :, post], axis=2)
    out = {}
    for name, lo, hi in (("a", -0.5, 0.0), ("b", -0.5, -0.1), ("c", -0.5, 0.1)):
        pre = (t_axis >= lo) & (t_axis < hi)
        m_pre = np.nanmean(x[:, trials][:, :, pre], axis=2)
        if name == "b":
            out["b"] = st.mannwhitneyu(m_post, m_pre, axis=1, alternative="greater").pvalue
            out["b2"] = st.mannwhitneyu(m_post, m_pre, axis=1, alternative="two-sided").pvalue
        else:
            out[name] = st.ttest_ind(m_post, m_pre, axis=1, alternative="greater").pvalue
        if name == "a":
            out["paired"] = st.ttest_rel(m_post, m_pre, axis=1, alternative="greater").pvalue
    return out


def load_subject(files, sub, beh):
    """Channel table and high gamma of one participant.

    Kept in memory: channels with a MarsAtlas label that respond under any reading or trial set,
    from 0.5 s before to KEEP_S after the stimulus, float32, NaN after the end of a trial."""
    b = beh[beh["sub"] == sub].reset_index(drop=True)
    d = read_hga(files, sub)
    fs = float(d["fsample"])
    names = [str(c) for c in d["ch_names"]]
    an = load_anatomy(files, sub)
    rows = []
    for j, c in enumerate(names):
        if c == "marker":
            continue
        p, q = c.split("-")
        lab = str(an.MarsAtlas.get(c, "")) if c in an.index else ""
        # A pair across a removed contact (op03-op05) has no row of its own. The code drops it.
        mid = f"{p[:-2]}{int(p[-2:]) + 1:02d}"
        lab_mid = str(an.MarsAtlas.get(mid, "")) if not lab else ""
        gw = [str(an.GreyWhite.get(k, "missing")) for k in (p, q)]
        rows.append(dict(sub=sub, ch=c, j=j, label=lab[2:], label_mid=lab_mid[2:], mni=an.MNI.get(c, None),
                         white=gw[0] == gw[1] == "WhiteMatter", gw="/".join(gw)))
    ch = pd.DataFrame(rows)
    ch["mars"] = ch.label.isin(MARS)
    ch["roi_atlas"] = ch.label.map(ROI_OF)
    ch["removed"] = ch.ch.isin(REMOVED.get(sub, []))
    ch["roi"] = np.where(ch.ch.isin(TO_INSULA.get(sub, [])) & ch.roi_atlas.notna(), "Insula", ch.roi_atlas)
    dur = np.array([t[-1] for t in d["time"]])
    t0 = np.array([t[0] for t in d["time"]])
    on = (b.stim_onset - b.trial_onset).to_numpy()
    n0, n1 = int(STIM_EPOCH[0] * FS), int(KEEP_S * FS)
    sel = ch.mars.to_numpy()
    jj = ch.j.to_numpy()[sel]
    X = np.full((len(jj), len(b), n0 + n1), np.nan, np.float32)
    lo_neg = 0
    vmin, vmax = np.inf, -np.inf
    for k in range(len(b)):
        c0 = int(on[k] * FS) - n0       # as func.py, select_window_index
        tr = d["trial"][k][jj]
        d["trial"][k] = None
        vmin, vmax = min(vmin, tr.min()), max(vmax, tr.max())
        lo_neg += int(c0 < 0)
        seg = tr[:, max(c0, 0):c0 + n0 + n1]
        X[:, k, max(-c0, 0):max(-c0, 0) + seg.shape[1]] = seg
    del d
    t_axis = (np.arange(n0 + n1) - n0) / FS
    resp = {}
    left = dur - on
    sets = {"main": keep(b), "norule": keep(b, conf_rule=False), "dt6": keep(b, dt_max=6.0)}
    any_resp = np.zeros(len(jj), bool)
    trialsets = {}
    for nm, k in sets.items():
        k = (k.to_numpy()) & (left >= 2)     # 2 s of signal after the stimulus (func.py)
        trialsets[nm] = k
        if k.sum() < MIN_TRIALS:
            p = {r: np.ones(len(jj)) for r in ("a", "b", "b2", "c", "paired")}
        else:
            p = _tests(X, t_axis, np.flatnonzero(k), b.dt[k].median())
        for r, v in p.items():
            full = np.full(len(ch), np.nan)
            full[sel] = v
            resp[f"p_{r}_{nm}"] = full
            any_resp |= v < 0.05
    ch = pd.concat([ch, pd.DataFrame(resp)], axis=1)
    ch["kept"] = False
    ch.loc[np.flatnonzero(sel)[any_resp], "kept"] = True
    info = dict(sub=sub, fs=fs, n_channels=len(names), n_trials_file=len(dur), n_trials_beh=len(b), time0=t0.max(),
                neg_start=lo_neg, vmin=float(vmin), vmax=float(vmax),
                max_len_diff=float(np.max(np.abs(dur[:len(b)] - (b.trial_offset - b.trial_onset)))),
                **{f"n_{k}": int(v.sum()) for k, v in trialsets.items()})
    return dict(sub=sub, ch=ch, X=X[any_resp], names=list(ch.ch[ch.kept]), left=left, info=info)


_ARGS = None


def _job(sub):
    return load_subject(_ARGS[0], sub, _ARGS[1])


def _init(files, beh):
    global _ARGS
    _ARGS = (files, beh)


def load_all(files, beh, subs=SUBS, workers=3):
    """All participants, a few files at a time (each holds up to 1.2 GB while it is read)."""
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(files, beh)) as ex:
        return {r["sub"]: r for r in ex.map(_job, subs)}
E
cat > $TMPDIR/w/dl.py <<'E'
import sys,time,pickle,resource,os
sys.path.insert(0,sys.argv[1]);import metardk as m
t=time.time();F=m.list_files();B=m.load_behaviour(F);print('beh',time.time()-t,flush=True)
subs=sys.argv[2].split(',') if len(sys.argv)>2 else m.SUBS
D=m.load_all(F,B,subs);print('hga',time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
pickle.dump((F,B,D),open(os.environ['TMPDIR']+'/w/'+('dev.pkl' if len(sys.argv)<=2 else 'one.pkl'),'wb'),4)
import pandas as pd;pd.set_option('display.width',250);pd.set_option('display.max_columns',50)
print(pd.DataFrame([d['info'] for d in D.values()]).to_string())
E
cd $TMPDIR/w && v/bin/python dl.py $OLDPWD/entries/goueytes-2025 sub-04,sub-19
```

**Agent calls Bash**

```bash
cat schemas/*entry* 2>/dev/null | head -80; ls schemas; python tools/entry.py --help; head -60 attempts/fouke-2025-01.yaml; cat docs/design.md | head -120
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 200 https://micro.mamba.pm/api/micromamba/linux-64/latest -o mm.tbz && mkdir -p mm && tar xjf mm.tbz -C mm && export MAMBA_ROOT_PREFIX=$TMPDIR/mm/root && (time mm/bin/micromamba create -y -q -n r -c conda-forge r-base r-lme4 2>&1 | tail -3); ls mm/root/envs/r/bin/Rscript
```

```
beh 6.4505743980407715
hga 18.20206594467163 1.0099
      sub     fs  n_channels  n_trials_file  n_trials_beh  time0  neg_start     vmin       vmax  max_len_diff  n_main  n_norule  n_dt6
0  sub-04  512.0          50            300           300    0.0          0  0.00001  12.912814      0.001903     248       254    290
1  sub-19  512.0         148            120           120    0.0          0  0.00001  40.691552      0.001926      51        57     74
Shell cwd was reset to
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "name", "type", "title", "description", "license", "notebooks", "related"],
  "properties": {
    "schema_version": {"const": 1},
    "name": {
      "description": "Unique across the registry, and the name of the entry's directory.",
      "type": "string",
      "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
      "maxLength": 100
    },
    "type": {"enum": ["orientation", "reproduction", "analysis"]},
    "title": {"type": "string", "minLength": 1, "maxLength": 300},
    "description": {"type": "string", "minLength": 1},
    "license": {"description": "SPDX identifier.", "type": "string"},
    "python": {"description": "The Python version the entry runs on, major.minor; its lock is compiled for it (tools/entry.py lock). Entries from before the field run on the version their lock names.", "type": "string", "pattern": "^3\\.[0-9]+$"},
[... 289 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && date -u && v/bin/python dl.py $OLDPWD/entries/goueytes-2025 && ls -la dev.pkl; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > bi.py <<'E'
import sys,glob
sys.path.insert(0,sys.argv[1]);import metardk as m,pandas as pd,numpy as np
pd.set_option('display.width',250);pd.set_option('display.max_columns',50)
F=m.list_files();B=m.load_behaviour(F)
P=pd.read_csv(glob.glob('code/meta*/Model/data_summary_pat.csv')[0]);C=pd.read_csv(glob.glob('code/meta*/Model/data_summary_ctr.csv')[0])
print(P.suj.value_counts().to_dict());
for s,g in P.groupby('suj'):
    n=int(s[-2:]);b=B[B['sub']==f'sub-{n:02d}']
    k=m.keep(b)&(b.com==0)
    bb=b[k]
    lo=g.contconf[g.biconf==1].max();hi=g.contconf[g.biconf==2].min()
    kk=b[m.keep(b)]
    print(s,len(g),'ds',k.sum(),'incl com',m.keep(b).sum(),'com in P',(g.CoM!=0).sum(),'lo',lo,'hi',hi,'med',g.contconf.median(),'mean',round(g.contconf.mean(),3),'mid',(g.contconf.min()+g.contconf.max())/2,'frac hi',round((g.biconf==2).mean(),2),'ds median noCoM',bb.conf.median(),'withcom',kk.conf.median(), 'acc',round((g.cor==1).mean(),3),round(bb.correct.mean(),3),'dt',round(g.mvonset.mean(),3),round(bb.dt.mean(),3))
print(C.groupby('suj').agg(n=('cor','size'),acc=('cor',lambda x:(x==1).mean()),dt=('mvonset','mean'),hi=('biconf',lambda x:(x==2).mean()),mx=('mvonset','max')))
print(C.describe())
E
v/bin/python bi.py $OLDPWD/entries/goueytes-2025
```

```
Sat Jan  2 16:40:38 UTC 2027
beh 6.106494903564453
hga 102.02105736732483 2.201664
       sub     fs  n_channels  n_trials_file  n_trials_beh  time0  neg_start          vmin       vmax  max_len_diff  n_main  n_norule  n_dt6
0   sub-01  512.0          90            300           300    0.0          0  1.000000e-05  29.885449      0.001927     243       251    273
1   sub-02  512.0          97            210           210    0.0          0  1.000000e-05  34.337995      0.001950     105       142    114
2   sub-03  512.0          73            300           300    0.0          0  1.000000e-05  15.371028      0.001923     208       268    222
3   sub-04  512.0          50            300           300    0.0          0  1.000000e-05  12.912814      0.001903     248       254    290
4   sub-05  512.0          78            300           300    0.0          0  1.000000e-05  14.136658      0.001906      70        79    202
5   sub-06  512.0          80            300           300    0.0          0  1.000000e-05  13.449405      0.001908      88       207    117
6   sub-07  512.0          89            300           300    0.0          0  1.000000e-05  26.401187      0.001927     254       267    256
7   sub-08  512.0          72            300           300    0.0          0  1.000000e-05  27.816867      0.001928     243       266    252
8   sub-09  512.0          85            300           300    0.0          0  1.000000e-05  15.718617      0.001928     197       220    235
9   sub-10  512.0          86            264           264    0.0          0  1.000000e-05  21.985563      0.001923     141       155    215
10  sub-12  512.0          81            279           279    0.0          0  1.000000e-05  56.922147      0.001925     212       216    218
11  sub-13  512.0          77            187           187    0.0          0  1.000000e-05  21.920837      0.001879     109       133    126
12  sub-14  512.0          77            210           210    0.0          0  1.0000
[... 11 more lines not kept]
```

```
{'sub-pat22': 268, 'sub-pat07': 254, 'sub-pat04': 248, 'sub-pat01': 243, 'sub-pat08': 243, 'sub-pat12': 212, 'sub-pat03': 208, 'sub-pat09': 201, 'sub-pat23': 195, 'sub-pat18': 170, 'sub-pat10': 141, 'sub-pat13': 109, 'sub-pat02': 105, 'sub-pat06': 88, 'sub-pat19': 51, 'sub-pat17': 43}
sub-pat01 243 ds 232 incl com 243 com in P 11 lo 0.7 hi 0.703333333333333 med 0.703333333333333 mean 0.709 mid 0.7 frac hi 0.5 ds median noCoM 0.703333333333333 withcom 0.703333333333333 acc 0.761 0.772 dt 1.093 1.084
sub-pat02 105 ds 95 incl com 105 com in P 10 lo 0.586666666666667 hi 0.593333333333333 med 0.593333333333333 mean 0.593 mid 0.6699999999999999 frac hi 0.52 ds median noCoM 0.593333333333333 withcom 0.593333333333333 acc 0.81 0.8 dt 0.699 0.709
sub-pat03 208 ds 196 incl com 208 com in P 12 lo 0.756666666666667 hi 0.763333333333333 med 0.76 mean 0.766 mid 0.7516666666666665 frac hi 0.5 ds median noCoM 0.77 withcom 0.76 acc 0.812 0.821 dt 1.147 1.119
sub-pat04 248 ds 225 incl com 248 com in P 23 lo 0.866666666666667 hi 0.87 med 0.8683333333333335 mean 0.83 mid 0.76 frac hi 0.5 ds median noCoM 0.883333333333333 withcom 0.8683333333333335 acc 0.77 0.782 dt 1.419 1.41
sub-pat06 88 ds 75 incl com 88 com in P 13 lo 0.613333333333333 hi 0.63 med 0.6216666666666665 mean 0.644 mid 0.7266666666666665 frac hi 0.5 ds median noCoM 0.573333333333333 withcom 0.6216666666666665 acc 0.83 0.813 dt 1.176 1.201
sub-pat07 254 ds 233 incl com 254 com in P 21 lo 0.75 hi 0.753333333333333 med 0.753333333333333 mean 0.745 mid 0.7233333333333329 frac hi 0.51 ds median noCoM 0.753333333333333 withcom 0.753333333333333 acc 0.752 0.747 dt 0.699 0.707
sub-pat08 243 ds 189 incl com 243 com in P 54 lo 0.836666666666667 hi 0.846666666666667 med 0.846666666666667 mean 0.833 mid 0.7949999999999999 frac hi 0.51 ds median noCoM 0.85 withcom 0.846666666666667 acc 0.733 0.741 dt 1.067 1.038
sub-pat09 201 ds 195 incl com 201 com in P 6 lo 0.676666666666667 hi 0.68 med 0.68 mean 0.723 mid 0.7516666666666665 frac h
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > cnt.py <<'E'
import pickle,pandas as pd,numpy as np,sys
sys.path.insert(0,sys.argv[1])
F,B,D=pickle.load(open('dev.pkl','rb'))
C=pd.concat([d['ch'] for d in D.values()],ignore_index=True);C.to_pickle('ch.pkl')
for s,d in D.items(): np.save(f'X_{s}.npy',d['X'])
pickle.dump((F,B,{s:{k:v for k,v in d.items() if k!='X'} for s,d in D.items()}),open('lite.pkl','wb'))
pd.set_option('display.width',250)
print('all pairs',len(C),'mars',C.mars.sum(),'mars not white',(C.mars&~C.white).sum(),'gap pairs',(C.label=='').sum(), 'kept',C.kept.sum())
M=C[C.mars]
R=C[C.roi_atlas.notna()]
print('ROI',len(R),'not white',(~R.white).sum(), 'excluding removed',(~R.white&~R.removed).sum())
print('gap in ROI', C.label_mid.isin(['VCcm']).sum())
n14=~C['sub'].isin(['sub-14','sub-17'])
print('without 14,17: mars',(C.mars&n14).sum(),(C.mars&n14&~C.white).sum(),'roi nw',(R[~R.white]['sub'].isin(['sub-14','sub-17'])==False).sum())
Q=R[~R.white&~R.removed]
for ts in ['main','norule','dt6']:
    for r in 'a b b2 c paired'.split():
        q=Q[Q[f'p_{r}_{ts}']<.05]; o=C[C.mars&C.roi_atlas.isna()&~C.white];o=o[o[f'p_{r}_{ts}']<.05]
        print(ts,r,len(q),q.roi.value_counts().reindex(['Visual','Parietal','pSMA','dlPFC','IFC','OFC','Insula']).to_dict(),'outside',len(o))
print('outside',(C.mars&C.roi_atlas.isna()).sum(),(C.mars&C.roi_atlas.isna()&~C.white).sum())
print(C.groupby('sub').agg(n=('ch','size'),mars=('mars','sum'),white=('white','sum'),gap=('label',lambda x:(x=='').sum())).T.to_string()); print(C.gw.value_counts().to_dict()); print(C.label[~C.mars].value_counts().head(20).to_dict())
E
v/bin/python cnt.py $OLDPWD/entries/goueytes-2025; ls -la X_* | awk '{s+=$5} END {print s/1e9}'
```

```
all pairs 1958 mars 1809 mars not white 1234 gap pairs 99 kept 902
ROI 666 not white 446 excluding removed 444
gap in ROI 0
without 14,17: mars 1644 1138 roi nw 414
main a 103 {'Visual': 17, 'Parietal': 7, 'pSMA': 9, 'dlPFC': 11, 'IFC': 8, 'OFC': 18, 'Insula': 33} outside 66
main b 112 {'Visual': 14, 'Parietal': 11, 'pSMA': 11, 'dlPFC': 13, 'IFC': 10, 'OFC': 18, 'Insula': 35} outside 89
main b2 193 {'Visual': 27, 'Parietal': 17, 'pSMA': 14, 'dlPFC': 17, 'IFC': 23, 'OFC': 39, 'Insula': 56} outside 228
main c 102 {'Visual': 17, 'Parietal': 8, 'pSMA': 9, 'dlPFC': 10, 'IFC': 7, 'OFC': 17, 'Insula': 34} outside 69
main paired 107 {'Visual': 17, 'Parietal': 10, 'pSMA': 10, 'dlPFC': 10, 'IFC': 9, 'OFC': 18, 'Insula': 33} outside 69
norule a 118 {'Visual': 17, 'Parietal': 10, 'pSMA': 11, 'dlPFC': 11, 'IFC': 13, 'OFC': 19, 'Insula': 37} outside 82
norule b 124 {'Visual': 14, 'Parietal': 14, 'pSMA': 12, 'dlPFC': 13, 'IFC': 14, 'OFC': 18, 'Insula': 39} outside 99
norule b2 224 {'Visual': 31, 'Parietal': 19, 'pSMA': 18, 'dlPFC': 21, 'IFC': 30, 'OFC': 42, 'Insula': 63} outside 259
norule c 114 {'Visual': 17, 'Parietal': 9, 'pSMA': 11, 'dlPFC': 11, 'IFC': 11, 'OFC': 18, 'Insula': 37} outside 83
norule paired 123 {'Visual': 17, 'Parietal': 12, 'pSMA': 12, 'dlPFC': 12, 'IFC': 14, 'OFC': 19, 'Insula': 37} outside 85
dt6 a 110 {'Visual': 17, 'Parietal': 9, 'pSMA': 10, 'dlPFC': 9, 'IFC': 10, 'OFC': 19, 'Insula': 36} outside 85
dt6 b 122 {'Visual': 13, 'Parietal': 12, 'pSMA': 11, 'dlPFC': 13, 'IFC': 12, 'OFC': 21, 'Insula': 40} outside 99
dt6 b2 222 {'Visual': 33, 'Parietal': 20, 'pSMA': 17, 'dlPFC': 19, 'IFC': 29, 'OFC': 41, 'Insula': 63} outside 261
dt6 c 114 {'Visual': 18, 'Parietal': 9, 'pSMA': 10, 'dlPFC': 11, 'IFC': 10, 'OFC': 20, 'Insula': 36} outside 83
dt6 paired 116 {'Visual': 17, 'Parietal': 11, 'pSMA': 11, 'dlPFC': 10, 'IFC': 11, 'OFC': 19, 'Insula': 37} outside 89
outside 1143 788
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/goueytes-2025/metardk.py <<'E'


# --- Epochs ---------------------------------------------------------------
def epochs(X, centre, before, after, trials):
    """(channel, trial, time) at 512 Hz around `centre` seconds after the stimulus, one value per trial.

    X starts 0.5 s before the stimulus. Times that were not recorded are NaN."""
    n0, a, b = int(STIM_EPOCH[0] * FS), int(before * FS), int(after * FS)
    out = np.full((X.shape[0], len(trials), a + b), np.nan, np.float32)
    for k, (tr, c) in enumerate(zip(trials, centre)):
        lo = n0 + int(c * FS) - a
        s = X[:, tr, max(lo, 0):max(lo + a + b, 0)]
        out[:, k, max(-lo, 0):max(-lo, 0) + s.shape[1]] = s
    return out


def to64(e):
    """Resampled from 512 to 64 Hz (scipy.signal.resample) and made absolute, as the code does."""
    return np.abs(resample(np.asarray(e, float), e.shape[-1] * DS // FS, axis=-1))


STIM_T = np.arange(int(sum(STIM_EPOCH) * DS)) / DS - STIM_EPOCH[0]
MOVE_T = np.arange(int(sum(MOVE_EPOCH) * DS)) / DS - MOVE_EPOCH[0]


def fdr_window(kind):
    """Sample indices corrected together (func.py: int((window + bound) * 64), end left out)."""
    before, (lo, hi) = (STIM_EPOCH[0], STIM_FDR) if kind == "stim" else (MOVE_EPOCH[0], MOVE_FDR)
    return np.arange(int((before + lo) * DS), int((before + hi) * DS))


# --- Channel selection ----------------------------------------------------
def slope_table(X, trials, dts):
    """Slope of a line fitted to each trial from the stimulus to each of `dts` (Method F).

    Returns (channel, trial, dt). The diagonal is the observed slope of each trial; the other
    columns are what a shuffled decision time gives, which the permutation test reads off."""
    n0 = int(STIM_EPOCH[0] * FS)
    n = np.array([int((d + STIM_EPOCH[0]) * FS) - n0 for d in dts])
    y = np.asarray(X[:, trials, n0:n0 + n.max()], float)
    i = np.arange(y.shape[2])
    sy = np.cumsum(y, axis=2)[:, :, n - 1]
    siy = np.cumsum(y * i, axis=2)[:, :, n - 1]
    sxx = n * (n**2 - 1) / 12
    return ((siy - (n - 1) / 2 * sy) / sxx * FS).astype(np.float32)


def rank_cor(a, b):
    """Spearman correlation over the last axis, and its two-sided p (the t approximation of scipy)."""
    ra, rb = st.rankdata(a, axis=-1), st.rankdata(b, axis=-1)
    return pear_cor(ra, rb)


def pear_cor(a, b):
    a = a - a.mean(-1, keepdims=True)
    b = b - b.mean(-1, keepdims=True)
    r = (a * b).sum(-1) / np.sqrt((a**2).sum(-1) * (b**2).sum(-1))
    n = a.shape[-1]
    t = r * np.sqrt((n - 2) / np.maximum(1 - r**2, 1e-300))
    return r, 2 * st.t.sf(np.abs(t), n - 2)


# --- Mixed models ---------------------------------------------------------
# A reimplementation of what lme4's glmer computes for a Gamma family with a log link and
# intercepts for (1|a/b): the Laplace approximation with the dispersion taken as deviance/n,
# and Wald standard errors from the curvature of the deviance. With this link the iterative
# weights are all 1, so the random effects depend on the data through one sum per channel.
@nb.njit(cache=True, fastmath=True)
def _gdev(par, nth, y, X, ch, sub_of, nc, ns, n_c, sumlog):
    n, p = X.shape
    A = np.zeros(nc)
    sx = 0.0
    for i in range(n):
        e = 0.0
        for k in range(p):
            e += X[i, k] * par[nth + k]
        sx += e
        A[ch[i]] += y[i] * np.exp(-e)
    tc = par[0]
    ts = par[1] if nth == 2 else 0.0
    v = np.zeros(nc)
    u = np.zeros(ns)
    # penalised iterations on v (channel) and u (participant)
    for it in range(200):
        num = np.zeros(ns)
        den = np.ones(ns)
        g = np.empty(nc)
        h = np.empty(nc)
        for c in range(nc):
            r = A[c] * np.exp(-(tc * v[c] + ts * u[sub_of[c]]))
            w = max(r, 0.5 * n_c[c])     # a safe curvature; the solution does not depend on it
            g[c] = r - n_c[c]
            h[c] = w
        gs = np.zeros(ns)
        for c in range(nc):
            s = sub_of[c]
            gv = tc * g[c] - v[c]
            hv = tc * tc * h[c] + 1.0
            hc = tc * ts * h[c]
            num[s] += ts * g[c] - hc * gv / hv
            den[s] += ts * ts * h[c] - hc * hc / hv
        mx = 0.0
        du = np.empty(ns)
        for s in range(ns):
            du[s] = (num[s] - u[s]) / den[s]
            mx = max(mx, abs(du[s]))
        for c in range(nc):
            s = sub_of[c]
            dv = (tc * g[c] - v[c] - tc * ts * h[c] * du[s]) / (tc * tc * h[c] + 1.0)
            mx = max(mx, abs(dv))
            v[c] += dv
        for s in range(ns):
            u[s] += du[s]
        if mx < 1e-10:
            break
    dev = -2.0 * sumlog + 2.0 * sx - 2.0 * n
    pen = 0.0
    for c in range(nc):
        b = tc * v[c] + ts * u[sub_of[c]]
        dev += 2.0 * (n_c[c] * b + A[c] * np.exp(-b))
        pen += v[c] ** 2
    for s in range(ns):
        pen += u[s] ** 2
    # log determinant of L'Z'ZL + I
    ld = 0.0
    dd = np.ones(ns)
    for c in range(nc):
        hv = tc * tc * n_c[c] + 1.0
        ld += np.log(hv)
        dd[sub_of[c]] += ts * ts * n_c[c] - (tc * ts * n_c[c]) ** 2 / hv
    for s in range(ns):
        ld += np.log(dd[s])
    return dev, pen + ld


def gamma_glmm(y, X, ch, sub_of):
    """Gamma mixed model with log link, y ~ 1 + X + (1|participant/channel).

    X: (n, p) without the intercept. ch: channel number per row. sub_of: participant per channel.
    With one participant the model is y ~ 1 + X + (1|channel), as the code does (Method H).
    Returns coefficients, standard errors and Wald p values, without the intercept."""
    from scipy.special import gammaln
    y = np.maximum(np.asarray(y, float), 1e-12)
    X = np.asarray(X, float).reshape(len(y), -1)
    ch = np.unique(ch, return_inverse=True)[1].astype(np.int64)
    sub_of = np.unique(np.asarray(sub_of), return_inverse=True)[1].astype(np.int64)
    n, nc, ns = len(y), ch.max() + 1, sub_of.max() + 1
    nth = 2 if ns > 1 else 1
    n_c = np.bincount(ch).astype(float)
    mu, sd = X.mean(0), X.std(0)
    Z = np.column_stack([np.ones(n), (X - mu) / sd])
    sumlog = np.log(y).sum()

    def f(par):
        dev, rest = _gdev(par, nth, y, Z, ch, sub_of, nc, ns, n_c, sumlog)
        if not np.isfinite(dev) or dev <= 0:
            return 1e12
        k = n / dev
        # -2 log likelihood of the Gamma with shape k; sum(log mu) + sum(y/mu) = (dev/2 + n + sumlog)
        ll = (k - 1) * sumlog - k * (dev / 2 + n + sumlog) + n * k * np.log(k) - n * gammaln(k)
        return -2 * ll + 2 + rest

    b0 = np.linalg.lstsq(Z, np.log(y), rcond=None)[0]
    b0[0] = np.log(y.mean())
    best = None
    for start in (0.3, 1.0):
        r = minimize(f, np.r_[np.full(nth, start), b0], method="BFGS", options=dict(gtol=1e-4))
        if best is None or r.fun < best.fun - 1e-6:
            best = r
        if r.success or r.status == 2:
            break
    par = best.x.copy()
    m = len(par)

    def hess(par):
        h = 2e-3
        H = np.empty((m, m))
        g = np.empty(m)
        f0 = f(par)
        E = np.eye(m) * h
        for a in range(m):
            fp, fm = f(par + E[a]), f(par - E[a])
            g[a] = (fp - fm) / (2 * h)
            H[a, a] = (fp - 2 * f0 + fm) / h**2
            for b in range(a):
                H[a, b] = H[b, a] = (f(par + E[a] + E[b]) - f(par + E[a] - E[b]) - f(par - E[a] + E[b])
                                     + f(par - E[a] - E[b])) / (4 * h**2)
        return g, H

    for _ in range(3):                     # Newton steps to the optimum
        g, H = hess(par)
        try:
            step = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            break
        new = par - step
        if np.abs(step).max() > 0.5 or f(new) > f(par) + 1e-9:
            break
        par = new
        if np.abs(step).max() < 1e-5:
            break
    g, H = hess(par)
    try:
        V = 2 * np.linalg.inv(H)
    except np.linalg.LinAlgError:
        V = np.full((m, m), np.nan)
    se = np.sqrt(np.where(np.diag(V) > 0, np.diag(V), np.nan))[nth + 1:] / sd
    b = par[nth + 1:] / sd
    return b, se, 2 * st.norm.sf(np.abs(b / se))


def binom_glmm(y, x, g):
    """Binomial mixed model with logit link, y ~ 1 + x + (1|g), Laplace approximation, Wald tests (as glmer)."""
    y = np.asarray(y, float)
    x = np.asarray(x, float)
    g = np.unique(g, return_inverse=True)[1]
    G = g.max() + 1
    mu, sd = x.mean(), x.std()
    z = (x - mu) / sd

    def f(par):
        th, a, b = par
        eta0 = a + b * z
        u = np.zeros(G)
        for _ in range(100):
            p = 1 / (1 + np.exp(-(eta0 + th * u[g])))
            gr = th * np.bincount(g, y - p, G) - u
            h = th**2 * np.bincount(g, p * (1 - p), G) + 1
            u += gr / h
            if np.abs(gr / h).max() < 1e-10:
                break
        eta = eta0 + th * u[g]
        p = 1 / (1 + np.exp(-eta))
        ll = (y * eta - np.logaddexp(0, eta)).sum()
        return -2 * ll + (u**2).sum() + np.log(th**2 * np.bincount(g, p * (1 - p), G) + 1).sum()

    r = minimize(f, [0.3, np.log(y.mean() / (1 - y.mean())), 0.0], method="BFGS")
    par, m, h = r.x, 3, 1e-3
    H = np.empty((m, m))
    E = np.eye(m) * h
    for a in range(m):
        for b in range(m):
            H[a, b] = (f(par + E[a] + E[b]) - f(par + E[a] - E[b]) - f(par - E[a] + E[b])
                       + f(par - E[a] - E[b])) / (4 * h**2)
    se = np.sqrt(np.diag(2 * np.linalg.inv(H)))[2] / sd
    b = par[2] / sd
    return b, se, 2 * st.norm.sf(abs(b / se))


def bh(p):
    """Benjamini-Hochberg corrected p values."""
    return st.false_discovery_control(np.where(np.isfinite(p), p, 1.0))
E
cat > $TMPDIR/w/val.py <<'E'
import sys,os,time,subprocess,warnings;sys.path.insert(0,sys.argv[1]);warnings.simplefilter('ignore')
import metardk as m,numpy as np,pandas as pd
rng=np.random.default_rng(1);W=os.environ['TMPDIR']+'/w/'
rows=[];res=[]
for case in range(8):
    ns=[1,3,5,6][case%4];y=[];x=[];c=[];s=[];w=[]
    k=0
    for a in range(ns):
        us=rng.normal(0,.2);n=rng.integers(50,200);xx=rng.gamma(3,.4,n);ww=rng.normal(size=n)
        for b in range(rng.integers(1,4) if ns>1 else 4):
            mu=np.exp(.2+us+rng.normal(0,.3*(case!=5))-.08*xx);sh=6
            y+=list(rng.gamma(sh,mu/sh));x+=list(xx);w+=list(ww);c+=[k]*n;s+=[a]*n;k+=1
    d=pd.DataFrame(dict(y=y,x=x,w=w,c=c,s=s));d['case']=case;rows.append(d)
    so=d.groupby('c').s.first().to_numpy()
    t=time.time();r1=m.gamma_glmm(d.y,d.x,d.c,so);t1=time.time()-t
    t=time.time();r1=m.gamma_glmm(d.y,d.x,d.c,so);t1=time.time()-t
    r2=m.gamma_glmm(d.y,np.c_[d.x,d.w,d.x*d.w],d.c,so)
    yb=(d.y>1).astype(int)
    r3=m.binom_glmm(yb,d.x,d.c)
    res.append((case,len(d),round(t1,4),r1[0][0],r1[1][0],r2[0][2],r2[1][2],r3[0],r3[1]))
pd.concat(rows).to_csv(W+'val.csv',index=False)
open(W+'val.R','w').write('''suppressMessages(library(lme4));d<-read.csv(commandArgs(TRUE)[1])
for(k in unique(d$case)){e<-d[d$case==k,];r<-if(length(unique(e$s))>1)"(1|s/c)" else "(1|c)"
a<-summary(suppressWarnings(glmer(as.formula(paste("y~x+",r)),data=e,family=Gamma(link="log"))))$coefficients
b<-summary(suppressWarnings(glmer(as.formula(paste("y~x*w+",r)),data=e,family=Gamma(link="log"))))$coefficients
g<-summary(suppressWarnings(glmer((y>1)~x+(1|c),data=e,family=binomial)))$coefficients
cat(k,a[2,1:2],b[4,1:2],g[2,1:2],"\\n")}''')
for r in res: print(*[f'{v:.5g}' for v in r])
print(subprocess.run([os.environ['TMPDIR']+'/mm/root/envs/r/bin/Rscript',W+'val.R',W+'val.csv'],capture_output=True,text=True))
E
cd $TMPDIR/w; uv pip install -q -p v/bin/python numba; time v/bin/python val.py $OLDPWD/entries/goueytes-2025
```

```
0 652 0.0096 -0.10628 0.025491 0.040741 0.034995 -0.30713 0.13673
1 558 0.0204 -0.072777 0.024956 -0.013615 0.024121 -0.22104 0.13439
2 1140 0.0108 -0.080471 0.017819 -0.015926 0.019513 -0.36273 0.098751
3 1093 0.0194 -0.02955 0.018788 0.013162 0.018231 -0.12699 0.11019
4 692 0.0164 -0.045925 0.024036 0.027639 0.02053 -0.24209 0.13452
5 544 0.0068 -0.1021 0.02343 -0.0079684 0.027366 -0.39452 0.1259
6 1352 0.011 -0.088269 0.016739 0.00094033 0.016917 -0.29192 0.10504
7 1253 0.01 -0.097802 0.01643 0.012484 0.018019 -0.34297 0.092305
CompletedProcess(args=['/tmp/claude-1001/mm/root/envs/r/bin/Rscript', '/tmp/claude-1001/w/val.R', '/tmp/claude-1001/w/val.csv'], returncode=0, stdout='0 -0.1063043 0.02554942 0.04071872 0.03507983 -0.3071295 0.1367273 \n1 -0.07278137 0.01020726 -0.01362603 0.009866259 -0.2210425 0.1343858 \n2 -0.08040981 0.01786554 -0.01592244 0.01956562 -0.3627285 0.09875052 \n3 -0.0296026 0.01885231 0.01302977 0.01829683 -0.12699 0.1101929 \n4 -0.04591863 0.02409269 0.02761889 0.02057939 -0.2420929 0.1345213 \n5 -0.1023631 0.009700205 -0.007882143 0.01100871 -0.3945223 0.1258982 \n6 -0.08823097 0.01678296 0.0008963398 0.01696167 -0.2919176 0.1050447 \n7 -0.09787259 0.006833591 0.01253246 0.007394123 -0.3429682 0.09230492 \n', stderr="boundary (singular) fit: see help('isSingular')\nboundary (singular) fit: see help('isSingular')\nboundary (singular) fit: see help('isSingular')\nboundary (singular) fit: see help('isSingular')\nboundary (singular) fit: see help('isSingular')\nboundary (singular) fit: see help('isSingular')\n")

real	1m52.729s
user	1m52.973s
sys	0m0.433s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; time (v/bin/python -c "
import sys,time;t=time.time();sys.path.insert(0,'$OLDPWD/entries/goueytes-2025')
import metardk as m,numpy as np;print('imp',time.time()-t)
t=time.time();m.gamma_glmm(np.random.default_rng(0).gamma(3,1,90),np.arange(90.),np.arange(90)//30,[0,0,1]);print('jit',time.time()-t)"); time $TMPDIR/mm/root/envs/r/bin/Rscript val.R val.csv >/dev/null 2>&1
$TMPDIR/mm/root/envs/r/bin/Rscript -e 'library(lme4);print(packageVersion("lme4"));print(lme4:::vcov.merMod);print(args(lme4:::optimizeGlmer));x<-deparse(lme4:::optimizeGlmer);cat(x[grep("deriv|singular|boundary",x)],sep="\n");x<-deparse(lme4:::glmer);cat(x[grep("deriv|singular|Hess",x)],sep="\n");print(news(grepl("singular|derivs|hessian",Text,ignore.case=TRUE),package="lme4"))' 2>&1 | head -150
```

```
imp 1.2677154541015625
jit 0.18672513961791992

real	0m1.761s
user	0m2.226s
sys	0m0.190s

real	1m48.272s
user	1m48.449s
sys	0m0.148s
Loading required package: Matrix
[1] ‘2.1.0’
function (object, correlation = TRUE, sigm = sigma(object), use.hessian = NULL, 
    full = FALSE, noScale = NULL, ...) 
{
    if (full) 
        return(vcov_full(object, sigm))
    hess.avail <- (!is.null(h <- object@optinfo$derivs$Hessian) && 
        nrow(h) > (npar <- getParLength(object)))
    if (is.null(use.hessian)) 
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; export MAMBA_ROOT_PREFIX=$TMPDIR/mm/root; mm/bin/micromamba create -y -q -n r2 -c conda-forge "r-base" "r-lme4=1.1_35*" 2>&1 | tail -3; cd w; v/bin/python - <<'E'
import pandas as pd
d=pd.read_csv('val.csv');d[d.case.isin([0,1,3,5,7])].to_csv('val2.csv',index=False)
E
sed 's/^b<-.*$/b<-a/; s/^g<-.*$/g<-a/' val.R > val2.R; time $TMPDIR/mm/root/envs/r2/bin/Rscript -e 'library(lme4);print(packageVersion("lme4"))' -e 'source("val2.R")' val2.csv 2>&1 | tail -20;  time $TMPDIR/mm/root/envs/r2/bin/Rscript val2.R val2.csv
```

```
Exit code 127
/bin/bash: line 5: /tmp/claude-1001/mm/root/envs/r2/bin/Rscript: No such file or directory

real	0m0.004s
user	0m0.000s
sys	0m0.004s
/bin/bash: line 5: /tmp/claude-1001/mm/root/envs/r2/bin/Rscript: No such file or directory

real	0m0.001s
user	0m0.001s
sys	0m0.000s
```

**Agent calls Bash**

```bash
cd $TMPDIR; export MAMBA_ROOT_PREFIX=$TMPDIR/mm/root; mm/bin/micromamba search -c conda-forge r-lme4 2>&1 | grep -o "1\.1_3[0-9][^ ]*\|1\.1[-_]3[0-9]" | sort -u | head; mm/bin/micromamba create -y -n r2 -c conda-forge "r-base=4.3" "r-lme4" 2>&1 | grep -i "lme4\|error" | head; cd w; mm=$TMPDIR/mm/root/envs/r2/bin/Rscript; $mm -e 'library(lme4);print(packageVersion("lme4"))' 2>&1 | tail -1; time $mm val2.R val2.csv 2>&1 | grep -v bound
```

```
- r-lme4
  + r-lme4                         1.1_35.5  r43h0d4f4ea_1         conda-forge        5MB
Linking r-lme4-1.1_35.5-r43h0d4f4ea_1
[1] ‘1.1.35.5’
Calls: cat
Execution halted

real	0m1.261s
user	0m1.461s
sys	0m0.128s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/sel.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,sys.argv[1]);import metardk as m,numpy as np,pandas as pd
W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
t=time.time();rows=[]
for s in m.SUBS:
    d=D[s];X=np.load(W+f'X_{s}.npy',mmap_mode='r');ch=d['ch'][d['ch'].kept].reset_index(drop=True);b=B[B['sub']==s].reset_index(drop=True)
    for ts,kw in dict(main={},norule=dict(conf_rule=False),dt6=dict(dt_max=6.)).items():
      for err in (0,1):
        k=m.keep(b,**kw).to_numpy()&(d['left']>=2)
        if k.sum()<50: continue
        tr=np.flatnonzero(k&(b.com==0)&((b.correct==1)|bool(err)))
        if ts!='main' and err: continue
        dt=b.dt.to_numpy()[tr]
        sl=np.stack([np.diagonal(m.slope_table(X[i:i+1],tr,dt)[0]) for i in range(len(ch))])
        r,p=m.rank_cor(sl,np.broadcast_to(dt,sl.shape));rp,pp=m.pear_cor(sl,np.broadcast_to(dt,sl.shape))
        ch[f'r_{ts}{err}'],ch[f'pr_{ts}{err}'],ch[f'rp_{ts}{err}'],ch[f'pp_{ts}{err}']=r,p,rp,pp
        if ts=='main' and not err:
            e=np.asarray(X[:,:,:],float) if 0 else None
            for w,(a,bb) in dict(pre=(.4,0),post=(0,.4)).items():
                h=m.epochs(X,dt,a,bb,tr).mean(2);c=b.conf.to_numpy()[tr]
                ch['rc_'+w],ch['pc_'+w]=m.rank_cor(h,np.broadcast_to(c,h.shape)); ch['rcp_'+w],ch['pcp_'+w]=m.pear_cor(h,np.broadcast_to(c,h.shape))
    rows.append(ch)
C=pd.concat(rows,ignore_index=True);C.to_pickle(W+'sel.pkl');print('t',time.time()-t)
order=list(m.ROIS);out=C[C.roi_atlas.isna()&~C.white]
R=C[C.roi_atlas.notna()&~C.white&~C.removed]
for ts,rr in [(a,b) for a in ['main','norule','dt6'] for b in 'abc']:
    q=R[R[f'p_{rr}_{ts}']<.05];ea=q[(q[f'pr_{ts}0']<.05)&(q[f'r_{ts}0']<0)];eap=q[(q[f'pp_{ts}0']<.05)&(q[f'rp_{ts}0']<0)]
    print(ts,rr,len(q),'EA',len(ea),ea.roi.value_counts().reindex(order).fillna(0).astype(int).to_dict(),'pearson',len(eap),'by atlas',ea.roi_atlas.value_counts().reindex(order).fillna(0).astype(int).tolist())
    o=out[out[f'p_{rr}_{ts}']<.05];print('   outside',len(o),'EA',((o[f'pr_{ts}0']<.05)&(o[f'r_{ts}0']<0)).sum(),'conf',((o.pc_post<.05)&(o.rc_post>0)&~o['sub'].isin(m.NO_CONF)).sum())
    if ts=='main':
        for w in('pre','post'):
            nc=~q['sub'].isin(m.NO_CONF); cs=q[nc&(q['pc_'+w]<.05)&(q['rc_'+w]>0)];e=cs.index.isin(ea.index)
            print('   ',w,'EA&conf',e.sum(),cs[e].roi.value_counts().to_dict(),'nonEA',(~e).sum(),cs[~e].roi.value_counts().to_dict(),'pearson EA',(nc&(q['pcp_'+w]<.05)&(q['rcp_'+w]>0)&q.index.isin(ea.index)).sum())
        both=ea[(ea.pc_pre<.05)&(ea.rc_pre>0)&(ea.pc_post<.05)&(ea.rc_post>0)&~ea['sub'].isin(m.NO_CONF)];print('    both',len(both),both.roi.tolist())
E
cd $TMPDIR/w; v/bin/python sel.py $OLDPWD/entries/goueytes-2025; free -g | head -2; date -u
```

```
t 6.831527233123779
main a 103 EA 41 {'Visual': 8, 'Parietal': 4, 'pSMA': 7, 'dlPFC': 1, 'IFC': 3, 'OFC': 4, 'Insula': 14} pearson 35 by atlas [8, 4, 7, 1, 6, 4, 11]
   outside 66 EA 30 conf 3
    pre EA&conf 9 {'Insula': 4, 'pSMA': 2, 'Visual': 1, 'Parietal': 1, 'OFC': 1} nonEA 10 {'Insula': 5, 'OFC': 3, 'dlPFC': 1, 'Parietal': 1} pearson EA 12
    post EA&conf 11 {'Insula': 7, 'OFC': 2, 'Visual': 2} nonEA 5 {'Insula': 3, 'OFC': 2} pearson EA 10
    both 5 ['Insula', 'Insula', 'Insula', 'Visual', 'Insula']
main b 112 EA 41 {'Visual': 6, 'Parietal': 5, 'pSMA': 8, 'dlPFC': 1, 'IFC': 3, 'OFC': 4, 'Insula': 14} pearson 37 by atlas [6, 5, 8, 1, 6, 4, 11]
   outside 89 EA 35 conf 4
    pre EA&conf 9 {'Insula': 4, 'pSMA': 2, 'Visual': 1, 'Parietal': 1, 'OFC': 1} nonEA 11 {'Insula': 5, 'OFC': 2, 'dlPFC': 2, 'Parietal': 2} pearson EA 12
    post EA&conf 11 {'Insula': 7, 'OFC': 2, 'Visual': 2} nonEA 7 {'Insula': 3, 'OFC': 2, 'dlPFC': 1, 'IFC': 1} pearson EA 10
    both 5 ['Insula', 'Insula', 'Insula', 'Visual', 'Insula']
main c 102 EA 41 {'Visual': 8, 'Parietal': 4, 'pSMA': 7, 'dlPFC': 1, 'IFC': 3, 'OFC': 4, 'Insula': 14} pearson 35 by atlas [8, 4, 7, 1, 6, 4, 11]
   outside 69 EA 32 conf 3
    pre EA&conf 9 {'Insula': 4, 'pSMA': 2, 'Visual': 1, 'Parietal': 1, 'OFC': 1} nonEA 10 {'Insula': 5, 'OFC': 2, 'Parietal': 2, 'dlPFC': 1} pearson EA 12
    post EA&conf 11 {'Insula': 7, 'OFC': 2, 'Visual': 2} nonEA 5 {'Insula': 3, 'OFC': 2} pearson EA 10
    both 5 ['Insula', 'Insula', 'Insula', 'Visual', 'Insula']
norule a 118 EA 43 {'Visual': 9, 'Parietal': 4, 'pSMA': 7, 'dlPFC': 1, 'IFC': 2, 'OFC': 5, 'Insula': 15} pearson 35 by atlas [9, 4, 7, 1, 5, 5, 12]
   outside 82 EA 33 conf 4
norule b 124 EA 43 {'Visual': 8, 'Parietal': 5, 'pSMA': 7, 'dlPFC': 1, 'IFC': 2, 'OFC': 5, 'Insula': 15} pearson 36 by atlas [8, 5, 7, 1, 5, 5, 12]
   outside 99 EA 37 conf 4
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/b\[4,1:2\]/b[2,1:2]/' val2.R; time $TMPDIR/mm/root/envs/r2/bin/Rscript val2.R val2.csv 2>&1 | grep -v bound
```

```
0 -0.1062867 0.02549358 -0.1062867 0.02549358 -0.1062867 0.02549358 
1 -0.07279587 0.02495865 -0.07279587 0.02495865 -0.07279587 0.02495865 
3 -0.02954484 0.01879021 -0.02954484 0.01879021 -0.02954484 0.01879021 
5 -0.1020989 0.02343222 -0.1020989 0.02343222 -0.1020989 0.02343222 
7 -0.09781248 0.01643219 -0.09781248 0.01643219 -0.09781248 0.01643219 

real	0m2.008s
user	0m2.189s
sys	0m0.150s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/roi.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,sys.argv[1]);import metardk as m,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
def fit(a): return m.gamma_glmm(*a)
def design(sel,roi,var,kind,err=False,subs=m.SUBS,kw={}):
    Y=[];Xx=[];c=[];so=[];k0=0
    for i,s in enumerate(subs):
        q=sel[(sel['sub']==s)&(sel.R==roi)]
        if not len(q): continue
        d=D[s];b=B[B['sub']==s].reset_index(drop=True);k=m.keep(b,**kw).to_numpy()&(d['left']>=2)
        tr=np.flatnonzero(k&(b.com==0)&((b.correct==1)|err))
        if len(tr)<=10: continue
        X=np.load(W+f'X_{s}.npy',mmap_mode='r')[[d['names'].index(x) for x in q.ch]]
        dt=b.dt.to_numpy()[tr]
        h=m.to64(m.epochs(X,0*dt,.5,2,tr) if kind=='stim' else m.epochs(X,dt,.5,.5,tr))
        x=np.stack([b[v].to_numpy(float)[tr] for v in var],1)
        for j in range(len(q)):
            Y.append(h[j]);Xx.append(x);c+=[k0]*len(tr);so.append(i);k0+=1
    if k0<2: return None
    return np.concatenate(Y),np.concatenate(Xx),np.array(c),so
if __name__=='__main__':
    C=pd.read_pickle(W+'sel.pkl');R=C[C.roi_atlas.notna()&~C.white&~C.removed]
    ea=R[(R.p_a_main<.05)&(R.pr_main0<.05)&(R.r_main0<0)].copy()
    ex=ProcessPoolExecutor(4);t=time.time();jobs=[];keys=[]
    for filing in ('roi','roi_atlas'):
        ea['R']=ea[filing]
        for v in('dt','conf'):
            subs=m.SUBS if v=='dt' else [s for s in m.SUBS if s not in m.NO_CONF]
            for roi in m.ROIS:
                for kind in('stim','move'):
                    dd=design(ea,roi,[v],kind,subs=subs)
                    if dd is None: continue
                    w=m.fdr_window(kind)
                    keys.append((filing,v,roi,kind,len(dd[3]),len(set(dd[3])),len(w)));jobs+=[(dd[0][:,i],dd[1],dd[2],dd[3]) for i in w]
    print('design',time.time()-t,len(jobs));res=list(ex.map(fit,jobs,chunksize=8));print('fits',time.time()-t)
    i=0
    for k in keys:
        n=k[-1];r=res[i:i+n];i+=n
        b=np.array([x[0][0] for x in r]);p=np.array([x[2][0] for x in r]);q=m.bh(p);T=(m.STIM_T if k[3]=='stim' else m.MOVE_T)[m.fdr_window(k[3])]
        sgn=-1 if k[1]=='dt' else 1
        s=(q<.05)&(b*sgn>0);wr=(q<.05)&(b*sgn<0);pk=np.argmax(b*sgn)
        print(*k[:-1],'sig',s.sum(),'wrong',wr.sum(),'minq',round(q[b*sgn>0].min() if (b*sgn>0).any() else 1,4),'peak ms',round(1000*T[pk]),'coef',round(b[pk],3),'sig range',(T[s].min().round(3),T[s].max().round(3)) if s.any() else None,'nan',np.isnan(p).sum())
E
cd $TMPDIR/w; time v/bin/python roi.py $OLDPWD/entries/goueytes-2025
```

```
design 1.377922773361206 2472
fits 24.093130588531494
roi dt Visual stim 8 2 sig 0 wrong 0 minq 0.4204 peak ms 453 coef -0.03 sig range None nan 0
roi dt Visual move 8 2 sig 33 wrong 1 minq 0.0 peak ms 219 coef -0.086 sig range (np.float64(-0.203), np.float64(0.375)) nan 0
roi dt Parietal stim 4 3 sig 0 wrong 0 minq 0.2007 peak ms 281 coef -0.05 sig range None nan 0
roi dt Parietal move 4 3 sig 26 wrong 0 minq 0.0001 peak ms -188 coef -0.121 sig range (np.float64(-0.281), np.float64(0.109)) nan 0
roi dt pSMA stim 7 3 sig 17 wrong 0 minq 0.0001 peak ms 531 coef -0.071 sig range (np.float64(0.391), np.float64(0.953)) nan 0
roi dt pSMA move 7 3 sig 34 wrong 0 minq 0.0 peak ms -141 coef -0.083 sig range (np.float64(-0.344), np.float64(0.375)) nan 0
roi dt IFC stim 3 3 sig 0 wrong 0 minq 0.709 peak ms 547 coef -0.04 sig range None nan 0
roi dt IFC move 3 3 sig 0 wrong 0 minq 0.8231 peak ms -156 coef -0.047 sig range None nan 0
roi dt OFC stim 4 4 sig 0 wrong 0 minq 0.1312 peak ms 734 coef -0.053 sig range None nan 0
roi dt OFC move 4 4 sig 0 wrong 0 minq 0.164 peak ms 281 coef -0.05 sig range None nan 0
roi dt Insula stim 14 6 sig 33 wrong 0 minq 0.0 peak ms 531 coef -0.046 sig range (np.float64(0.469), np.float64(0.984)) nan 0
roi dt Insula move 14 6 sig 39 wrong 6 minq 0.0 peak ms 344 coef -0.057 sig range (np.float64(-0.219), np.float64(0.375)) nan 0
roi conf Visual stim 2 1 sig 0 wrong 0 minq 0.6003 peak ms 844 coef 0.314 sig range None nan 0
roi conf Visual move 2 1 sig 22 wrong 0 minq 0.0051 peak ms 62 coef 0.538 sig range (np.float64(-0.266), np.float64(0.266)) nan 0
roi conf Parietal stim 4 3 sig 0 wrong 0 minq 0.0782 peak ms 391 coef 0.267 sig range None nan 0
roi conf Parietal move 4 3 sig 6 wrong 0 minq 0.0006 peak ms -234 coef 0.413 sig range (np.float64(-0.266), np.float64(-0.188)) nan 0
roi conf pSMA stim 4 2 sig 0 wrong 0 minq 0.5722 peak ms 234 coef 0.114 sig range None nan 0
roi conf pSMA move 4 2 sig 12 wrong 0 minq 0.0019 peak ms -266 coef 0.256 sig ra
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/goueytes-2025/racemodel.py <<'E'
"""The race model of Goueytes et al. 2025 (Methods, Evidence accumulation model; Method I of the claims file).

A port of the authors' MATLAB (gitlab.com/nfaivre/meta_rdk_public, Model/, commit
4c3c988e42e806398381a059e947b43f9f5c262f). Two accumulators with unit noise per 1 ms step and
correlation -sqrt(0.5), means -v and +v, floor 0. The first to pass the bound decides. Every
function below names the file it follows.
"""

import os

import numba as nb
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom, rankdata

DT = 1e-3                # s, config.m (opts.dt)
K = 7000                 # steps simulated, config.m (opts.L = 7 s)
N = 1000                 # simulated trials, Methods
RHO = -np.sqrt(0.5)      # Methods
ND_SD = 0.06             # s, Methods
LO, HI = 0.1, 2.5        # s, config.m (opts.cens, cens2)
POST = 2000              # steps kept after the decision (evacc.m, tpostdecacc = 2 s)
DRIFT0, BOUND0, ND0 = (0.001, 0.01, 0.1), (30.0, 60.0), (0.1, 0.3, 0.5, 0.7)   # paramset.m, 24 starts
READOUT0 = np.arange(11) / 10     # s, paramset.m; the first stays at 0
EPS = np.finfo(float).eps


def noise(seed):
    """Correlated noise for N trials of K steps, and the draws of the non-decision time.

    The same noise serves every evaluation of a fit, as the code resets its generator each time."""
    g = np.random.default_rng(seed)
    a = g.standard_normal((N, K, 2), dtype=np.float32)
    a[:, :, 1] = RHO * a[:, :, 0] + np.sqrt(1 - RHO**2) * a[:, :, 1]
    return a, g.standard_normal(N)


@nb.njit(cache=True, fastmath=True)
def _decide(e, v, B):
    """evacc.m up to the decision: step of the decision (1-based, 0 if none) and the winner."""
    n, k, _ = e.shape
    step = np.zeros(n, np.int64)
    right = np.zeros(n, np.bool_)
    for i in range(n):
        a = 0.0
        b = 0.0
        for j in range(1, k):
            a = max(a + e[i, j - 1, 0] - v, 0.0)
            b = max(b + e[i, j - 1, 1] + v, 0.0)
            if a > B or b > B:
                step[i] = j + 1
                right[i] = b > a
                break
    return step, right


@nb.njit(cache=True, fastmath=True)
def _traces(e, v, before, after, step):
    """Both accumulators from `before` steps before to `after` steps after each decision (NaN outside)."""
    n, k, _ = e.shape
    out = np.full((n, before + after + 1, 2), np.nan, np.float32)
    for i in range(n):
        if step[i] == 0:
            continue
        a = 0.0
        b = 0.0
        d = step[i] - 1
        for j in range(0, min(k, d + after + 1)):
            if j > 0:
                a = max(a + e[i, j - 1, 0] - v, 0.0)
                b = max(b + e[i, j - 1, 1] + v, 0.0)
            t = j - d + before
            if t >= 0:
                out[i, t, 0] = a
                out[i, t, 1] = b
    return out


@nb.njit(cache=True)
def ks_p(x, y):
    """p value of MATLAB's kstest2 (asymptotic)."""
    x = np.sort(x)
    y = np.sort(y)
    n1, n2 = len(x), len(y)
    i = j = 0
    d = 0.0
    while i < n1 and j < n2:
        t = min(x[i], y[j])
        while i < n1 and x[i] <= t:
            i += 1
        while j < n2 and y[j] <= t:
            j += 1
        d = max(d, abs(i / n1 - j / n2))
    n = n1 * n2 / (n1 + n2)
    lam = (np.sqrt(n) + 0.12 + 0.11 / np.sqrt(n)) * d
    p = 0.0
    for q in range(1, 102):
        p += 2 * (-1) ** (q - 1) * np.exp(-2 * lam * lam * q * q)
    return min(max(p, 0.0), 1.0)


def _fminsearch(f, x0):
    """MATLAB's fminsearch: Nelder-Mead from a simplex 5% away, tolerances 1e-4."""
    x0 = np.asarray(x0, float)
    S = np.tile(x0, (len(x0) + 1, 1))
    for i in range(len(x0)):
        S[i + 1, i] = S[i + 1, i] * 1.05 if S[i + 1, i] != 0 else 0.00025
    return minimize(f, x0, method="Nelder-Mead",
                    options=dict(initial_simplex=S, xatol=1e-4, fatol=1e-4, maxiter=200 * len(x0),
                                 maxfev=200 * len(x0)))


def fit_decision(dt, correct, noise_):
    """fitrt.m from the 24 starts of step1_fitrt.m. Returns the best fit and every start's log likelihood."""
    e, z = noise_
    obs = np.where(correct, dt, -dt)

    def f(p):
        with np.errstate(over="ignore"):
            B, v, nd = np.exp(p + 1)
        if not np.isfinite([B, v, nd]).all():
            return 1e6
        step, right = _decide(e, v, B)
        rt = step * DT + nd + ND_SD * z
        ok = (step > 0) & (rt >= LO) & (rt <= HI)
        p_ = EPS if ok.sum() < 10 else ks_p(np.where(right, rt, -rt)[ok], obs)
        return -np.log(max(p_, 1e-300))

    fits = []
    for v0 in DRIFT0:
        for b0 in BOUND0:
            for n0 in ND0:
                r = _fminsearch(f, np.log([b0, v0, n0]) - 1)
                fits.append((-r.fun, *np.exp(r.x + 1)))
    fits = np.array(fits)
    i = int(np.argmax(fits[:, 0]))
    return dict(ll=fits[i, 0], bound=fits[i, 1], drift=fits[i, 2], nd=fits[i, 3], all=fits)


def simulate(par, noise_, before=0, after=POST):
    """Simulated trials with a decision time from 0.1 to 2.5 s, and their accumulators around the decision."""
    e, z = noise_
    step, right = _decide(e, par["drift"], par["bound"])
    rt = step * DT + par["nd"] + ND_SD * z
    ok = (step > 0) & (rt >= LO) & (rt <= HI)
    step2 = np.where(ok, step, 0)
    tr = _traces(e, par["drift"], before, after, step2)[ok]
    w = right[ok]
    win, lose = np.where(w[:, None], tr[:, :, 1], tr[:, :, 0]), np.where(w[:, None], tr[:, :, 0], tr[:, :, 1])
    return dict(rt=rt[ok], dect=step[ok] * DT, z=z[ok], correct=w, win=win, lose=lose, before=before)


def balance(sim, readout):
    """Winner minus loser `readout` s after the decision (dv2conf.m, 'balance'); 0 from 2 s on (evacc.m)."""
    t = int(np.floor(readout / DT + 1e-9))
    if t >= POST:
        return np.zeros(len(sim["rt"]))
    x = (sim["win"] - sim["lose"])[:, sim["before"] + t]
    return np.nan_to_num(x.astype(float))


def fit_confidence(dt, correct, high, sim, times="dect"):
    """fitconf.m from the 11 starts of step2_fitconf.m, balance of evidence model.

    times: what the Kolmogorov-Smirnov terms compare with the observed decision times. 'dect' is the
    code's, the simulated time of the bound; 'rt' adds the non-decision time."""
    ok = (sim["dect"] >= LO) & (sim["dect"] <= HI)
    S = {k: (v[ok] if isinstance(v, np.ndarray) else v) for k, v in sim.items()}
    st, sc, n = S[times], S["correct"], int(ok.sum())
    cells = [(c, h) for c in (False, True) for h in (False, True)]
    share = [np.mean((correct == c) & (high == h)) for c, h in cells]
    obs = [dt[(correct == c) & (high == h)] for c, h in cells]

    def f(c1, readout):
        hi = balance(S, readout) > c1
        sel = [(sc == c) & (hi == h) for c, h in cells]
        ll = sum(np.log(binom.pmf(s.sum(), n, q) + EPS) for s, q in zip(sel, share))
        if all(s.any() for s in sel) and all(len(o) for o in obs):
            ll += sum(np.log(max(ks_p(st[s], o), 1e-300)) for s, o in zip(sel, obs))
        else:
            ll -= 4000
        return -ll

    out = []
    for r0 in READOUT0:
        c0 = balance(S, r0).mean()
        if r0 == 0:
            r = _fminsearch(lambda p: f(p[0], 0.0), [c0])
            out.append((-r.fun, r.x[0], 0.0))
        else:
            r = _fminsearch(lambda p: f(p[0], float(np.exp(min(1 + p[1], 5)))), [c0, np.log(r0) - 1])
            out.append((-r.fun, r.x[0], float(np.exp(min(1 + r.x[1], 5)))))
    out = np.array(out)
    i = int(np.argmax(out[:, 0]))
    return dict(ll=out[i, 0], thr=out[i, 1], readout=out[i, 2], start=i, all=out)


def auroc(score, label):
    """Area under the ROC curve of `score` for `label`, ties counted half."""
    label = np.asarray(label, bool)
    r = rankdata(score)
    n1, n0 = label.sum(), (~label).sum()
    return np.nan if n1 == 0 or n0 == 0 else (r[label].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


_NOISE = {}


def fit_person(args):
    """Both stages for one person. args = (key, dt, correct, high, seed). Runs in a worker process."""
    key, dt, correct, high, seed = args
    if seed not in _NOISE:
        _NOISE.clear()
        _NOISE[seed] = noise(seed)
    p = fit_decision(dt, correct, _NOISE[seed])
    sim = simulate(p, _NOISE[seed])
    c = {t: fit_confidence(dt, correct, high, sim, t) for t in ("dect", "rt")}
    return key, p, c


for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
E
cat > $TMPDIR/w/rm.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,sys.argv[1]);import metardk as m,racemodel as rm,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
com=int(sys.argv[2]);subs=sys.argv[3].split(',') if len(sys.argv)>3 else m.MODEL_SUBS
def job(s,sd):
    b=B[(B['sub']==s)&m.keep(B)];hi=(b.conf>=b.conf.median()); 
    if not com: b=b[b.com==0]; hi=b.conf>=b.conf.median()
    c=(b.correct==1)
    if com: c=c^(b.com==1)
    return s,b.dt.to_numpy(),c.to_numpy(),hi.to_numpy(),sd
if __name__=='__main__':
    t=time.time()
    if len(subs)==1:
        job1=job(subs[0],m.seed('fig1c-model-fit'));nz=rm.noise(job1[4]);rm._decide(nz[0][:2],.01,50.);print('noise',time.time()-t)
        for b,v in((30,.001),(60,.001),(45,.02),(60,.1)):
            t=time.time();rm._decide(nz[0],v,b);print(b,v,time.time()-t)
        t=time.time();p=rm.fit_decision(*job1[1:4][:2],nz);print('dec',time.time()-t,p)
        t=time.time();sim=rm.simulate(p,nz);print(time.time()-t);t=time.time();print(rm.fit_confidence(job1[1],job1[2],job1[3],sim),time.time()-t);sys.exit()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(rm.fit_person,[job(s,m.seed('fig1c-model-fit')) for s in subs]))
    pickle.dump(R,open(W+f'rm{com}.pkl','wb'));print('t',time.time()-t)
    for k,p,c in R: print(k,*(round(p[x],4) for x in('ll','bound','drift','nd')),*(round(c[u][x],3) for u in('dect','rt') for x in('ll','thr','readout','start')))
    d=pd.DataFrame([dict(bound=p['bound'],drift=p['drift'],nd=p['nd'],**{f'{x}_{u}':c[u][x] for u in c for x in('thr','readout','start')}) for k,p,c in R]);print(d.agg(['mean','sem']).T);print((d.start_dect>0).sum(),(d.start_rt>0).sum())
E
cd $TMPDIR/w; time v/bin/python rm.py $OLDPWD/entries/goueytes-2025 0 sub-18
```

```
noise 0.7466011047363281
30 0.001 0.1603868007659912
60 0.001 0.005259037017822266
45 0.02 0.002749919891357422
60 0.1 0.0015676021575927734
dec 8.947697401046753 {'ll': np.float64(-0.1853464991393575), 'bound': np.float64(47.84332693232957), 'drift': np.float64(0.017208574796647228), 'nd': np.float64(0.13120326068565394), 'all': array([[-2.69420264e-01,  4.97931943e+01,  1.61633837e-02,
         8.09786035e-02],
       [-1.83197837e+01,  3.28466864e+01,  8.61434721e-04,
         3.30832703e-01],
       [-4.49121970e-01,  4.01548850e+01,  1.70759259e-02,
         3.64004904e-01],
       [-1.08111127e+00,  3.59944586e+01,  1.85258211e-02,
         4.80487237e-01],
       [-6.65060422e+00,  6.70850198e+01,  5.54183321e-03,
         6.60558539e-02],
       [-1.94436100e+01,  4.25914584e+01,  8.44118003e-04,
         2.82213456e-01],
       [-1.34441507e+00,  4.52062909e+01,  1.45323894e-02,
         1.82493881e-01],
       [-1.66569583e+01,  7.97128113e+01,  3.13875699e-03,
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; time v/bin/python rm.py $OLDPWD/entries/goueytes-2025 0
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; time v/bin/python rm.py $OLDPWD/entries/goueytes-2025 1
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/behs.py <<'E'
import sys,os,pickle,time,warnings;sys.path.insert(0,sys.argv[1]);import metardk as m,racemodel as rm,numpy as np,pandas as pd,scipy.stats as st
warnings.simplefilter('ignore')
W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
# descriptives
for cr in (1,0):
    for mx in (6,2.5):
        b=B[m.keep(B,dt_max=mx,conf_rule=bool(cr))];g=b.groupby('sub')
        print('rule',cr,'max',mx,'pooled',[round(x,3) for x in(b.correct.mean()*100,b.conf.mean()*100,b.dt.mean(),b.click.mean())],'bysub',[round(x,3) for x in(g.correct.mean().mean()*100,g.conf.mean().mean()*100,g.dt.mean().mean(),g.click.mean().mean())],len(b))
b=B[m.keep(B,dt_max=6)];print('long a',(b.dt>2.5).mean()*100); b0=B[B.correct!=99];print('b',(b0.dt>2.5).mean()*100,(B.dt>2.5).mean()*100,'c',((b0.dt>2.5)|(b0.dt<.1)).mean()*100,((b.dt>2.5)).sum()); bn=B[m.keep(B,dt_max=6,conf_rule=False)];print('norule a',(bn.dt>2.5).mean()*100)
# glmm
k=m.keep(B)&(B.com==0);b=B[k]
def cod(x): return np.unique(x,return_inverse=True)[1]
print('dt~acc gamma',m.gamma_glmm(b.dt,b.correct,cod(b['sub']),np.zeros(b['sub'].nunique())),'acc~dt',m.binom_glmm(b.correct,b.dt,b['sub']))
c=b[~b['sub'].isin(m.NO_CONF)];print('conf~acc',m.gamma_glmm(c.conf,c.correct,cod(c['sub']),np.zeros(c['sub'].nunique())),'acc~conf',m.binom_glmm(c.correct,c.conf,c['sub']),'21',m.binom_glmm(b.correct,b.conf,b['sub']))
# auroc
for nm,S in dict(s17=[s for s in m.SUBS if s not in m.NO_CONF],s15=m.MODEL_SUBS,s21=m.SUBS).items():
    for rule in(1,0):
        for wc in(0,1):
            q=B[m.keep(B,conf_rule=bool(rule))&B['sub'].isin(S)];q=q if wc else q[q.com==0]
            a=q.groupby('sub').apply(lambda g:rm.auroc(g.conf,(g.correct==1)^(g.com==1)));a2=q.groupby('sub').apply(lambda g:rm.auroc(g.conf,g.correct==1));print(nm,rule,wc,round(a.mean(),3),round(a.sem(),3),'at click',round(a2.mean(),3))
# CoM share
for nm,k in dict(A=m.keep(B),A6=m.keep(B,dt_max=6),all=B.correct!=99,Anorule=m.keep(B,conf_rule=False)).items():
    g=B[k].groupby('sub').com.agg(['mean','sum']);ok=g['sum']>=10;g2=B[k&(B.correct==1)].groupby('sub').com.sum()
    print(nm,'pooled',round(B[k].com.mean()*100,2),'all21',round(g['mean'].mean()*100,2),round(g['mean'].std()*100,2),'ge10',ok.sum(),round(g['mean'][ok].mean()*100,2),'15',round(g['mean'][m.MODEL_SUBS].mean()*100,2),'n correct>=10',(g2>=10).sum(), 'gt10',(g['sum']>10).sum())
# CoM accuracy/conf
q=B[m.keep(B)];n=q.groupby('sub').com.sum();L=pd.Series({s:D[s]['left'] for s in m.SUBS});q=q.assign(left=[L[s][i] for s,i in zip(q['sub'],q.i)]);q=q[q.left>=2]
import statsmodels.formula.api as smf
for th in (10,11):
    n=q.groupby('sub').com.sum();r=q[q['sub'].isin(n[n>=th].index)]; r=r[r['sub'].map(r.groupby('sub').size())>=50]
    print(th,r['sub'].nunique(),sorted(r['sub'].unique()),'acc',m.binom_glmm(r.correct,r.com,r['sub']))
    for x in(r,r[~r['sub'].isin(m.NO_CONF)]):
        f=smf.mixedlm('c~com',x.assign(c=x.conf*100),groups=x['sub']).fit();print('   conf',f.params['com'],f.bse['com'],f.pvalues['com'])
E
cd $TMPDIR/w; v/bin/python behs.py $OLDPWD/entries/goueytes-2025; date -u
```

```
t 48.64980411529541
sub-01 -0.14 46.5609 0.0186 0.0466 -25.855 38.522 0.128 1 -25.462 38.091 0.128 1
sub-02 -0.2241 31.8426 0.0325 0.2288 -42.515 27.309 0.2 2 -18.167 28.035 0.276 3
sub-03 -0.0165 38.3414 0.0282 0.4478 -115.524 34.846 0.096 1 -15.807 37.956 0.0 0
sub-04 -0.0044 48.0658 0.02 0.4231 -77.479 38.653 0.55 5 -20.07 40.989 0.344 3
sub-06 -1.6344 139.7748 0.0015 0.1557 -13.117 129.517 0.556 6 -14.368 122.271 0.41 4
sub-07 -0.0308 31.1865 0.0269 0.2099 -76.759 30.737 0.0 0 -19.449 25.294 0.101 1
sub-08 -0.3666 41.2979 0.0171 0.2133 -43.569 34.728 0.11 1 -23.777 34.592 0.123 1
sub-09 -0.1521 35.2056 0.0216 0.2602 -78.135 34.821 0.0 0 -19.47 34.898 0.0 0
sub-10 -0.1346 73.7748 0.0147 0.1586 -27.731 64.988 0.392 4 -24.708 66.136 0.38 4
sub-12 -0.0167 35.7962 0.0278 0.0185 -22.392 31.824 0.095 1 -21.598 31.855 0.098 1
sub-13 -0.0521 39.1632 0.028 0.258 -53.485 38.771 0.0 0 -33.749 38.835 0.0 0
sub-18 -0.1853 47.8433 0.0172 0.1312 -31.83 47.227 0.0 0 -24.795 47.259 0.0 0
sub-19 -0.0088 58.9149 0.0137 0.0072 -16.431 43.333 0.816 6 -16.52 43.837 0.827 8
sub-22 -0.1906 33.3608 0.0275 0.2031 -68.808 32.669 0.0 0 -20.771 32.681 0.0 0
sub-23 -0.0122 35.6548 0.0279 0.1282 -42.08 35.51 0.0 0 -28.714 35.51 0.0 0
                   mean       sem
bound         49.118898  7.114307
drift          0.021549  0.002082
nd             0.192677  0.032782
[... 12 more lines not kept]
```

```
t 45.53459310531616
sub-01 -0.1765 46.1854 0.0169 0.0649 -31.44 36.175 0.343 3 -31.389 37.05 0.338 3
sub-02 -0.4037 32.8096 0.027 0.1801 -36.647 26.601 0.101 1 -19.283 26.688 0.101 1
sub-03 -0.0051 39.1047 0.0277 0.4283 -110.345 35.729 0.097 1 -16.372 38.802 0.0 0
sub-04 -0.008 46.6012 0.0181 0.4709 -88.253 36.071 0.661 7 -22.475 35.186 0.711 6
sub-06 -1.8663 51.2033 0.0141 0.0502 -29.035 44.017 0.104 1 -30.125 43.87 0.104 1
sub-07 -0.0817 30.3801 0.0216 0.217 -81.735 24.127 0.116 1 -17.89 24.235 0.1 1
sub-08 -0.2201 42.3348 0.0106 0.2145 -44.08 28.68 0.399 4 -22.892 35.051 0.11 1
sub-09 -0.1972 34.4675 0.0206 0.2748 -88.71 34.018 0.0 0 -19.632 34.037 0.0 0
sub-10 -0.3549 74.0444 0.0131 0.1014 -28.173 63.151 0.459 5 -26.5 63.816 0.457 5
sub-12 -0.1784 34.5108 0.0173 0.0583 -20.038 25.331 0.217 2 -20.026 25.723 0.207 2
sub-13 -0.0289 39.7229 0.0126 0.2401 -38.855 32.425 0.109 1 -22.032 32.903 0.117 1
sub-18 -0.1882 47.7506 0.0123 0.1628 -33.765 40.622 0.118 1 -27.18 36.583 0.204 2
sub-19 -0.045 54.7258 0.0115 0.0802 -18.318 39.251 0.774 8 -18.135 39.227 0.688 7
sub-22 -0.2792 33.6881 0.0242 0.1877 -64.937 32.923 0.0 0 -21.664 32.972 0.0 0
sub-23 -0.0207 35.3277 0.0225 0.1301 -34.054 34.965 0.0 0 -20.752 34.927 0.0 0
                   mean       sem
bound         42.857121  2.922676
drift          0.018002  0.001468
nd             0.190753  0.032632
[... 12 more lines not kept]
```

```
rule 1 max 6 pooled [np.float64(75.943), np.float64(77.567), np.float64(1.436), np.float64(2.892)] bysub [np.float64(76.659), np.float64(76.461), np.float64(1.548), np.float64(3.024)] 4082
rule 1 max 2.5 pooled [np.float64(76.469), np.float64(78.817), np.float64(1.021), np.float64(2.531)] bysub [np.float64(78.766), np.float64(77.982), np.float64(1.155), np.float64(2.719)] 3387
rule 0 max 6 pooled [np.float64(73.404), np.float64(71.006), np.float64(1.598), np.float64(3.113)] bysub [np.float64(73.473), np.float64(70.929), np.float64(1.609), np.float64(3.154)] 5091
rule 0 max 2.5 pooled [np.float64(74.513), np.float64(73.476), np.float64(1.057), np.float64(2.649)] bysub [np.float64(75.727), np.float64(73.176), np.float64(1.145), np.float64(2.821)] 4002
long a 17.02596766291034
b 21.56794425087108 21.630529054640068 c 25.017421602787454 695
norule a 21.390689451974072
dt~acc gamma (array([-0.08519059]), array([0.02063403]), array([3.64906613e-05])) acc~dt (np.float64(-0.20420508956485292), np.float64(0.09765608044194585), np.float64(0.036522349883304016))
conf~acc (array([0.04866972]), array([0.00708794]), array([6.57699909e-12])) acc~conf (np.float64(2.3146016498940956), np.float64(0.4569447666277868), np.float64(4.0757350736074917e-07)) 21 (np.float64(1.8425911567255298), np.float64(0.41993670088867774), np.float64(1.1451189197220019e-05))
s17 1 0 0.604 0.02 at click 0.604
s17 1 1 0.601 0.015 at click 0.611
s17 0 0 0.639 0.025 at click 0.639
s17 0 1 0.632 0.025 at click 0.643
s15 1 0 0.604 0.022 at click 0.604
s15 1 1 0.601 0.016 at click 0.611
s15 0 0 0.625 0.02 at click 0.625
s15 0 1 0.618 0.019 at click 0.629
s21 1 0 0.59 0.019 at click 0.59
s21 1 1 0.592 0.015 at click 0.596
s21 0 0 0.624 0.022 at click 0.624
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 04a*.ipynb | sed -n '48,190p' | cut -c1-230; echo ======; python3 ../../../nb.py SI_fig14*.ipynb | tail -40; grep -v '^%' ../Preprocessing/functions/extract_vel.m | tail -130 | cut -c1-170; grep -v "^%" ../Preprocessing/functions/recompute_movonset.m
```

```
vels[np.isnan(vels)] = 0
        ds = cf.downsample*np.shape(vels)[1]/60
        vels = resample(vels, int(ds),axis = 1)
        vel_sub[sub] = vels

""" ### Re-aligning vel to movement onset """
# ----
stim_axis = np.linspace(0, cf.max_RT, int(cf.max_RT*cf.downsample))
vel_sub_move = {}
for sub in cf.subs:
    if sub in data.keys() and sub in EA_el.keys():
        vel_sub_move[sub] = []
        print(sub)
        for trial in range(0, len(vel_sub[sub])):
            mv_index = data[sub]["RT_mv"][trial]*cf.downsample
            if int(mv_index-int(0.5*cf.downsample)) <0:
                filler = np.zeros(cf.downsample-int(mv_index+int(0.5*cf.downsample)))
                vel_sub_move[sub].append(np.concatenate([filler, vel_sub[sub][trial][0:int(mv_index+int(0.5*cf.downsample))]]))
            elif int(mv_index+int(0.5*cf.downsample)) >int(2*cf.downsample):
                filler = np.zeros(int(mv_index+int(0.5*cf.downsample))-int(2*cf.downsample))
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dq.py <<'E'
import sys,os,io,pickle;sys.path.insert(0,sys.argv[1]);import metardk as m,numpy as np,pandas as pd
W='';F,B,D=pickle.load(open('lite.pkl','rb'))
V={}
for s in ('sub-01','sub-04','sub-19','sub-10'):
    v=pd.read_csv(io.BytesIO(m.get_bytes(F[m.vel_path(s)]['urls'][0]))).to_numpy(float);b=B[B['sub']==s]
    print(s,v.shape,len(b),'nan first',np.isnan(v[:,0]).mean(),'valid len/60',np.nanmean((~np.isnan(v)).sum(1))/60,'click',b.click.mean(),np.corrcoef((~np.isnan(v)).sum(1)/60,b.click)[0,1],'max',np.nanmax(v), 'peak-dt', np.median((np.argmax(np.nan_to_num(v),1)/60-b.dt)))
    d=b.dt.to_numpy();al=np.array([np.nan_to_num(v[i])[int(d[i]*60)-5 if int(d[i]*60)>=5 else 0:][:15] for i in range(len(b)) if int(d[i]*60)+10<v.shape[1]]);print(np.round(np.median(al,0),2))
ids=pd.Series({k:x['id'] for k,x in F.items() if x['size']>500});dup=ids[ids.duplicated(keep=False)];print('dup',dup.to_dict())
for t in ('hga','beh','velocities','anat'):
    print(t,sorted(k.split('/')[2] for k in F if k.startswith('derivatives/'+t)))
for kind in ('events.tsv','electrodes.tsv','channels.tsv'): print(kind,[k.split('/')[0] for k in F if k.endswith(kind)])
# beh checks
B['gap']=B.trial_onset-B.groupby('sub').trial_offset.shift();B['rr']=(B.r1-B.stim_onset-B.click).abs()
for s,g in B.groupby('sub'):
    print(s,'neg ITI',(g.ITI<0).sum(),'overlap',(g.gap<0).sum(),'rt1 mismatch',(g.rr>.01).sum(),round(g.rr.max(),2),'com before dt',(g.com_rel<g.dt).sum(),'com<0',(g.com_rel<0).sum(),'com>click',(g.com_rel>g.click).sum(),'dt>click',(g.dt>g.click).sum(),'rt2=0',(g.rt2<=0).sum(),'99',(g.correct==99).sum(),'fps',round((g.dt*60%1).pipe(lambda x:np.minimum(x,1-x)).max(),3),'left<DT+.5',(D[s]['left'][:len(g)]<g.dt+.5).sum(),'coh diff',(g.coh-g.stim_int).abs().max().round(4))
E
v/bin/python dq.py $OLDPWD/entries/goueytes-2025
```

```
Exit code 1
sub-01 (300, 587) 300 nan first 0.0 valid len/60 2.6343888888888887 click 2.649271484375019 0.9999933258792885 max 50.5036987038221 peak-dt 0.283333333333356
[0.09 0.12 0.15 0.23 0.32 0.45 0.85 1.5  2.6  3.88 5.04 5.59 6.47 6.76
 7.48]
sub-04 (300, 446) 300 nan first 0.0 valid len/60 3.4417222222222223 click 3.4567649739583537 0.9999944445286185 max 55.4192454993691 peak-dt 0.15000000000026903
[ 0.52  0.62  0.79  1.03  1.57  2.35  4.34  6.57  9.43 11.54 13.47 14.51
 15.51 15.91 15.94]
sub-19 (120, 392) 120 nan first 0.0 valid len/60 4.03 click 4.045970703125018 0.9999756634111757 max 67.5837464158213 peak-dt 0.2000000000003257
[0.39 0.36 0.44 0.65 0.81 1.17 1.7  2.75 3.5  4.62 5.62 6.82 7.72 8.55
 9.1 ]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dq.py", line 6, in <module>
    print(s,v.shape,len(b),'nan first',np.isnan(v[:,0]).mean(),'valid len/60',np.nanmean((~np.isnan(v)).sum(1))/60,'click',b.click.mean(),np.corrcoef((~np.isnan(v)).sum(1)/60,b.click)[0,1],'max',np.nanmax(v), 'peak-dt', np.median((np.argmax(np.nan_to_num(v),1)/60-b.dt)))
                                                                                                                                          ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 3029, in corrcoef
    c = cov(x, y, rowvar, dtype=dtype)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 2837, in cov
    X = np.concatenate((X, y), axis=0)
ValueError: all the input array dimensions except for the concatenation axis must match exactly, but along dimension 1, the array at index 0 has size 300 and the array at index 1 has size 264
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('dq.py').read()
s=s.replace("for s in ('sub-01','sub-04','sub-19','sub-10'):","for s in m.SUBS:").replace("    print(s,v.shape","""    L=(~np.isnan(v)).sum(1)/60;c=b.click.to_numpy()
    if len(v)!=len(b):
        for o in range(len(v)-len(b)+1): 
            r=np.mean(np.abs(L[o:o+len(b)]-c)<.1)
            if r>.3: print(s,'offset',o,r)
        j=0;mp=[]
        for i in range(len(b)):
            while j<len(v) and abs(L[j]-c[i])>.05: j+=1
            mp.append(j);j+=1
        print(s,'greedy match',mp[:5],mp[-5:],np.sum(np.diff(mp)>1));print(b.trial.diff().value_counts().to_dict())
    print(s,v.shape,len(b),'agree len',round(np.mean(np.abs(L[:len(b)]-c)<.1),3));continue
    print(s,v.shape""")
open('dq.py','w').write(s)
E
v/bin/python dq.py $OLDPWD/entries/goueytes-2025; grep -rn -i "pat10\|sub-10\|chrsc\|ndelete\|missing" code/meta*/Preprocessing/*.m | head
```

```
sub-01 (300, 587) 300 agree len 1.0
sub-02 (210, 600) 210 agree len 1.0
sub-03 (300, 420) 300 agree len 1.0
sub-04 (300, 446) 300 agree len 1.0
sub-05 (300, 492) 300 agree len 1.0
sub-06 (300, 600) 300 agree len 1.0
sub-07 (300, 370) 300 agree len 1.0
sub-08 (300, 509) 300 agree len 1.0
sub-09 (300, 600) 300 agree len 1.0
sub-10 greedy match [0, 1, 3, 4, 5] [516, 517, 518, 519, 520] 15
{1.0: 263}
sub-10 (300, 410) 264 agree len 0.076
sub-12 greedy match [0, 1, 2, 3, 4] [384, 385, 386, 387, 388] 13
{1.0: 278}
sub-12 (300, 346) 279 agree len 0.118
sub-13 offset 16 0.32620320855614976
sub-13 greedy match [1, 6, 13, 26, 43] [384, 385, 386, 387, 388] 8
{1.0: 186}
sub-13 (210, 599) 187 agree len 0.043
sub-14 (210, 600) 210 agree len 1.0
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dq2.py <<'E'
import sys,os,io,pickle;sys.path.insert(0,sys.argv[1]);import metardk as m,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
F,B,D=pickle.load(open('lite.pkl','rb'))
F2={t:m.list_files(t) for t in('1.0.0','1.0.1','1.0.2')};F2['1.0.3']=F
for a,b in(('1.0.0','1.0.1'),('1.0.1','1.0.2'),('1.0.2','1.0.3')):
    x,y=F2[a],F2[b];print(a,b,len(x),len(y),'added',[k for k in y if k not in x][:6],len([k for k in y if k not in x]),'gone',[k for k in x if k not in y][:6],len([k for k in x if k not in y]),'changed',[k for k in x if k in y and x[k]['id']!=y[k]['id']][:30])
rd=lambda k,**kw: pd.read_csv(io.BytesIO(m.get_bytes(F[k]['urls'][0])),sep='\t',encoding='utf-8-sig',**kw)
def al(L,c):
    n,N=len(c),len(L);C=np.full((n+1,N+1),np.inf);C[0]=0;BP=np.zeros((n+1,N+1),bool)
    d=np.minimum(np.abs(c[:,None]-L[None]),1)
    for i in range(1,n+1):
        for j in range(i,N+1):
            a=C[i-1,j-1]+d[i-1,j-1];b=C[i,j-1]
            C[i,j],BP[i,j]=(a,True) if a<=b else (b,False)
    i,j=n,N;o=[]
    while i: 
        if BP[i,j]: o.append(j-1);i-=1
        j-=1
    return np.array(o[::-1])
def one(s):
    b=B[B['sub']==s].reset_index(drop=True);out=[s]
    k=[x for x in F if x.startswith(s) and x.endswith('events.tsv')]
    if k:
        e=rd(k[0]);tr=e[(e.trial_type>100)&(e.trial_type<999)];on=e.onset.to_numpy()
        near=lambda t,c: np.array([c[np.argmin(np.abs(c-x))]-x for x in t])
        d=near(b.trial_onset.to_numpy(),tr.onset.to_numpy()) if len(tr) else np.array([np.nan]);r=near(b.r1.to_numpy(),on)
        out+=[len(e),len(tr),'trig-trialon med %.3f range %.3f %.3f'%(np.median(d),d.min(),d.max()),'r1 |d| med %.4f max %.3f'%(np.median(abs(r)),abs(r).max()),e.trial_type.value_counts().head(4).to_dict()]
    k=[x for x in F if x.startswith(s) and x.endswith('fsaverage_electrodes.tsv')]
    if k:
        el=rd(k[0]);an=m.load_anatomy(F,s);x=[]
        for _,q in el.iterrows():
            if str(q['name']).lower() in an.index:
                v=np.array(eval(an.MNI[str(q['name']).lower()]),float);x.append(np.abs(v-[q.x,q.y,q.z]).max())
        c=rd([x for x in F if x.startswith(s) and x.endswith('channels.tsv')][0])
        out+=['el',len(el),len(x),'maxdiff',np.round(np.nanmax(x),3) if x else None,'absmax',el[['x','y','z']].abs().max().max(),'chan fs',c.sampling_frequency.unique(),c.status.value_counts().to_dict(),c.units.unique()]
        nm={p for z in D[s]['ch'].ch for p in z.split('-')};out+=['HGA contacts not in channels.tsv',len(nm-set(c['name'].str.lower()))]
    v=pd.read_csv(io.BytesIO(m.get_bytes(F[m.vel_path(s)]['urls'][0]))).to_numpy(float);L=(~np.isnan(v)).sum(1)/60
    if len(v)!=len(b):
        o=al(L,b.click.to_numpy());r=np.abs(L[o]-b.click);r0=np.abs(L[:len(b)]-b.click);out+=['ALIGN med %.3f p95 %.3f max %.2f row-order med %.2f'%(r.median(),r.quantile(.95),r.max(),r0.median()),'blocks',[(int(i),int(o[i]-i)) for i in range(len(o)) if i==0 or o[i]-i!=o[i-1]-i+1]]
    return out
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,m.SUBS): print(*r)
for x in range(1): print((B[['sub','dt']].assign(d=B.stim_onset-B.trial_onset).groupby('sub').d.agg(['min','max']).describe()))
E
v/bin/python dq2.py $OLDPWD/entries/goueytes-2025; grep -v '^%' code/meta*/Preprocessing/functions/getevents.m code/meta*/Preprocessing/functions/ft_trialfun_metardk.m | cut -d: -f2- | tail -50; date -u
```

```
1.0.0 1.0.1 166 201 added ['sub-01/sub-01_space-mni_electrodes.tsv', 'derivatives/velocities/sub-23/ses-01/sub-23_vel.csv', 'derivatives/velocities/sub-22/ses-01/sub-22_vel.csv', 'derivatives/velocities/sub-21/ses-01/sub-21_vel.csv', 'derivatives/velocities/sub-20/ses-01/sub-20_vel.csv', 'derivatives/velocities/sub-19/ses-01/sub-19_vel.csv'] 45 gone ['sub-05/ses-01/ieeg/sub-05_ses-01_acq-01_space-fsaverage_coordsystem.json', 'sub-05/ses-01/ieeg/sub-05_ses-01_acq-01_space-fsaverage_electrodes.tsv', 'sub-05/ses-01/ieeg/sub-05_ses-01_task-MetaRDK_acq-01_run-01_channels.tsv', 'sub-05/ses-01/ieeg/sub-05_ses-01_task-MetaRDK_acq-01_run-01_events.json', 'sub-05/ses-01/ieeg/sub-05_ses-01_task-MetaRDK_acq-01_run-01_events.tsv', 'derivatives/sub-05/ses-01/ieeg/sub-05_ses-01_acq-01_space-fsaverage_coordsystem.json'] 10 changed ['CHANGES', 'dataset_description.json', 'derivatives/beh/sub-23/ses-01/sub-23_beh.csv', 'derivatives/beh/sub-22/ses-01/sub-22_beh.csv', 'derivatives/beh/sub-21/ses-01/sub-21_beh.csv', 'derivatives/beh/sub-20/ses-01/sub-20_beh.csv', 'derivatives/beh/sub-19/ses-01/sub-19_beh.csv', 'derivatives/beh/sub-18/ses-01/sub-18_beh.csv', 'derivatives/beh/sub-17/ses-01/sub-17_beh.csv', 'derivatives/beh/sub-16/ses-01/sub-16_beh.csv', 'derivatives/beh/sub-14/ses-01/sub-14_beh.csv', 'derivatives/beh/sub-13/ses-01/sub-13_beh.csv', 'derivatives/beh/sub-12/ses-01/sub-12_beh.csv', 'derivatives/beh/sub-11/ses-01/sub-11_beh.csv', 'derivatives/beh/sub-10/ses-01/sub-10_beh.csv', 'derivatives/beh/sub-09/ses-01/sub-09_beh.csv', 'derivatives/beh/sub-08/ses-01/sub-08_beh.csv', 'derivatives/beh/sub-07/ses-01/sub-07_beh.csv', 'derivatives/beh/sub-06/ses-01/sub-06_beh.csv', 'derivatives/beh/sub-05/ses-01/sub-05_beh.csv', 'derivatives/beh/sub-04/ses-01/sub-04_beh.csv', 'derivatives/beh/sub-03/ses-01/sub-03_beh.csv', 'derivatives/beh/sub-02/ses-01/sub-02_beh.csv', 'derivatives/beh/sub-01/ses-01/sub-01_beh.csv']
1.0.1 1.0.2 201 201 added [] 0 gone [] 0 changed ['CHANGES', 'dataset_descrip
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/    e=rd(k\[0\]);tr=e\[.*;on=e.onset.to_numpy()/    e=rd(k[0]);e=e[pd.to_numeric(e.onset,errors='coerce').notna()];vv=pd.to_numeric(e.value,errors='coerce');out+=['types',e.trial_type.nunique(),e.trial_type.astype(str).value_counts().head(5).to_dict(),e.value.astype(str).value_counts().head(3).to_dict()];on=e.onset.to_numpy(float);tr=e/; s/c.units.unique()\]/list(c.units.unique())]/; s/'trig-trialon med/'nearest-trialon med/" dq2.py; v/bin/python dq2.py $OLDPWD/entries/goueytes-2025 | tail -n +4 | cut -c1-900
```

```
sub-01 types 31 {'14': 300, '101': 10, '102': 10, '103': 10, '104': 10} {'31': 300, '1': 10, '2': 10} 600 600 nearest-trialon med 0.248 range 0.248 0.248 r1 |d| med 0.0010 max 0.001 {14: 300, 101: 10, 102: 10, 103: 10} el 122 122 maxdiff 0.0 absmax 67.947 chan fs [1024.] {'good': 122} ['V'] HGA contacts not in channels.tsv 0
sub-02 types 32 {'14': 211, '101': 8, '102': 7, '103': 7, '104': 7} {'31': 211, '1': 8, '2': 7} 423 423 nearest-trialon med 0.249 range 0.249 0.249 r1 |d| med 0.0010 max 0.001 {'14': 211, '101': 8, '102': 7, '103': 7} el 122 122 maxdiff 0.0 absmax 72.139 chan fs [1024.] {'good': 122} ['V'] HGA contacts not in channels.tsv 0
sub-03 types 31 {'14': 300, '101': 10, '102': 10, '103': 10, '104': 10} {'31': 300, '1': 10, '2': 10} 600 600 nearest-trialon med 0.247 range 0.247 0.247 r1 |d| med 0.0020 max 0.002 {14: 300, 101: 10, 102: 10, 103: 10} el 122 122 maxdiff 0.0 absmax 70.457 chan fs [512.] {'good': 122} ['V'] HGA contacts not in channels.tsv 0
sub-04 types 31 {'14': 300, '101': 10, '102': 10, '103': 10, '104': 10} {'31': 300, '1': 10, '2': 10} 600 600 nearest-trialon med 0.248 range 0.248 0.248 r1 |d| med 0.0010 max 0.001 {14: 300, 101: 10, 102: 10, 103: 10} el 122 122 maxdiff 0.0 absmax 66.121 chan fs [1024.] {'good': 122} ['V'] HGA contacts not in channels.tsv 0
sub-05
sub-06 types 33 {'14': 300, '101': 10, '102': 10, '103': 10, '104': 10} {'31': 300, '1': 10, '2': 10} 602 602 nearest-trialon med 0.248 range 0.248 0.248 r1 |d| med 0.0010 max 0.001 {'14': 300, '101': 10, '102': 10, '103': 10} el 120 120 maxdiff 0.0 absmax 73.165 chan fs [1024.] {'good': 120} ['V'] HGA contacts not in channels.tsv 0
sub-07 types 34 {'14': 300, '*': 11, '101': 10, '102': 10, '103': 10} {'34': 300, '1': 11, '4': 10} 613 613 nearest-trialon med 0.248 range 0.248 0.248 r1 |d| med 0.0010 max 0.001 {'14': 300, '*': 11, '101': 10, '102': 10} el 122 122 maxdiff 0.0 absmax 69.453 chan fs [1024.] {'good': 122} ['V'] HGA contacts not in channels.tsv 0
sub-08 types 31 {'14'
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; python3 ../../../nb.py 04a*.ipynb | grep -n "zscore\|vel" | cut -c1-240 | sed -n '20,60p'; grep -n "hg\|sgwin" ../Preprocessing/getconfig.m | head -20; grep -n "ch_mind\|mid\|third\|1/3" ../Preprocessing/functions/extract_chmind.m | head -30
```

```
71:        vel_sub_move[sub] = np.array(vel_sub_move[sub])
223:                align = np.shape(data_stim[sub][ROI])[2]-np.shape(vel_sub[sub])[1]
225:                cent_vel = sp.zscore(vel_sub[sub][ch_mind_index])
226:                cent_vel_move = sp.zscore(vel_sub_move[sub][ch_mind_index])
231:                    dict_stim['vmax'].extend(np.tile(cent_vel[:,counter], np.shape(data_stim[sub][ROI])[0]))
241:                    dict_move['vmax'].extend(np.tile(cent_vel_move[:,ts], np.shape(data_move[sub][ROI])[0]))
322:                    vel_low_stim = vel_sub[sub][ch_mind_index,:][index_short,:]
323:                    vel_high_stim = vel_sub[sub][ch_mind_index,:][index_long,:]
327:                    vel_low_move = vel_sub_move[sub][ch_mind_index,:][index_short,:]
328:                    vel_high_move = vel_sub_move[sub][ch_mind_index,:][index_long,:]
398:            #plt.savefig('GLM_RT_contvel_'+ROI+'.svg')
72:conf.bands(4) = struct('name','hg1pwr','lowpf',90,'highpf',70,'usepwr',1);
73:conf.bands(5) = struct('name','hg2pwr','lowpf',100,'highpf',80,'usepwr',1);
74:conf.bands(6) = struct('name','hg3pwr','lowpf',110,'highpf',90,'usepwr',1);
75:conf.bands(7) = struct('name','hg4pwr','lowpf',120,'highpf',100,'usepwr',1);
76:conf.bands(8) = struct('name','hg5pwr','lowpf',130,'highpf',110,'usepwr',1);
77:conf.bands(9) = struct('name','hg6pwr','lowpf',140,'highpf',120,'usepwr',1);
78:conf.bands(10) = struct('name','hg7pwr','lowpf',148,'highpf',130,'usepwr',1);
85:conf.time.hgbaseline = [-1,0];
87:conf.sgwin = 0.2;
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:9]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500]);print('-----')
print(nb['metadata'])
print([ (c['metadata'].get('tags'),''.join(c['source'])[:80]) for c in nb['cells'][9:] if c['cell_type']=='markdown'][-4:])
E
cat entries/fouke-2025/README.md; python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties'],indent=0)[:9000])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60
```

```
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
analysis notebook `Fig1-S1.ipynb` (GitLab `ean26/danionella_omr_neuralcircuits2025`, commit
[... 688 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's (only) task message, in essence verbatim where it constrains:

"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory [ Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."

Target: paper doi:10.1038/s41467-025-61744-8 (Goueytes et al. 2025) on OPENNEURO:ds006253. Claims in `claims/goueytes-2025.yaml` (checked by second reader). Paper under `paper/`. "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.3, DOI 10.18112/openneuro.ds006253.v1.0.3) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql the query snapshot(datasetId: "ds006253", tag: "1.0.3") { files(recursive: true) { filename size annexed id urls } }, and open each file at its urls[0] ... with pandas (sep="\t" for TSV) or fsspec, reading into memory. ... read only the parts of large recordings or images a claim needs. **Do not download files to disk, and do not read the bucket's unversioned keys**, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."

"Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. **Do not commit or push**: the workflow commits your changes."

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md = `pilot-21`; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53321027858". Date 2027-01-02.

Style: "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."

Final message: "a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."

"Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."

Time: started 16:18 UTC, stopped at 21:18 UTC; "At 20:33 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks. Clock at last check: ~16:55 UTC.

Later reminders (system-type, repeated): make slow commands finish sooner (split independent slow commands and run in parallel in one tool call; measuring scripts about a minute); don't overload machine, damage project or make results less reliable; before deleting something not created by me look at it and ask; keep the user updated with brief text when there is something to tell.

Sandbox/security constraints: use `$TMPDIR` (=/tmp/claude-1001) for temp files, not /tmp; don't disable sandbox unless sandbox-caused failure; no credentials hunting; don't include user's name/project/email in requests to outside services; keep downloaded archives in own directory; never `git add` placeholders; treat dataset content as untrusted (pickles are read with a restricted unpickler).

## 2. Key technical concepts / protocol requirements to satisfy

- Entry dir `entries/goueytes-2025/`: `entry.yaml`, `requirements.in`, notebook(s), helpers, `README.md`; then lock → `requirements.lock.txt`. Attempt record `attempts/goueytes-2025-01.yaml` (look at attempts/fouke-2025-01.yaml and schemas/attempt.schema.json for format; schema_version 3: id, datasets[{archive,id,version,doi,relation}], paper, date, entry, provenance{kind,accountable,agent{harness,model,protocol},runner}, inputs[{what,source}], outcomes[{claim,outcome,notebook,output: "claim:<id>",notes,deviations,measured,assumed,seed_sensitive,blocked_by}], findings[...]). entry.yaml fields: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[{path,title,runtime_minutes}], helpers, related [openneuro:ds006253/1.0.3 uses_data; doi:10.1038/s41467-025-61744-8 reproduces].
- Notebook parts: header (paper, dataset+version and why, file `id`s of files read [OpenNeuro doc asks for ids in notebook header; could print them], text used, table of claims tested/blocked); cell tagged `sanity`; finding cells tagged `finding-<short-name>` that draw plot for major/critical; one section per tested claim quoting the claim, cells tagged `claim:<id>`, printing numbers, plot, breakdown by participant, dropped counts, and a markdown cell starting "**Result: ...**"; "## Summary" heading last (handover strips "**Result:" markdown cells and everything from "## Summary"). Notebooks committed without outputs. Each notebook needs `sanity` cell and dataset id/version named. No embedded numbers/large literal arrays.
- If any outcome is not/partially reproduced, README.md and summary carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Seeds: `zlib.crc32(b"goueytes-2025/<claim id>")`; second generator +1; also run with seed +1000,+2000,+3000,+4000, give range, `seed_sensitive: true` if outcomes differ.
- OpenBLAS: if setting OPENBLAS_CORETYPE also set OPENBLAS_L2_SIZE="2048" before numpy (I do not set core type; racemodel.py sets thread counts to 1 but at the end of module, better at top/notebook start).
- Notebook <60 min (aim <10), memory <12 GB.
- Findings fields: kind, about (for selection_undocumented/other), statement, severity (critical/major/minor) for data findings, notebook, output tag, versions, fixed_in. methods_unavailable findings for questions to authors when assumptions made. code_mismatch / paper_inconsistency about paper.
- Claims `no-signature-of-motion-direction` and `no-common-code-ea-com` → blocked, `methods_underspecified` (criterion says so), plus methods_unavailable finding.

## 3. Files and Code

Created by me in the repo (nothing pre-existing changed):
- `entries/goueytes-2025/metardk.py`: docstring, parameters (FS=512, DS=64, DT_MIN/MAX, STIM_EPOCH (0.5,2), MOVE_EPOCH (.5,.5), STIM_FDR, MOVE_FDR, MIN_TRIALS 50, N_PERM 1000, KEEP_S 7.0), SUBS (21 ids), NO_CONF, MODEL_SUBS (15), ROIS (Visual, Parietal, pSMA, dlPFC, IFC, OFC, Insula), ROI_OF, MARS, TO_INSULA, REMOVED, BAD (artifact trials); functions `seed(claim,k)`, `list_files(tag)`, `get_bytes`, `beh_path/hga_path/vel_path`, `load_behaviour(files)` (columns dt, click, com, com_rel [CoM onset rel. stimulus], artifact, i, sub, plus originals correct/conf/coh/trial...), `keep(b, dt_max, conf_rule, artifacts)`, `load_anatomy`, `_Numpy` restricted unpickler, `read_hga`, `_tests`, `load_subject`, `load_all(files, beh, subs, workers=3)` (≈100 s, 2.2 GB/worker; returns per sub dict: ch table with columns sub,ch,j,label,label_mid,mni,white,gw,mars,roi_atlas,removed,roi [moved to Insula],p_{a,b,b2,c,paired}_{main,norule,dt6},kept; X float32 [kept channel, trial, time from -0.5 to 7 s]; names; left; info), `epochs(X, centre, before, after, trials)`, `to64`, STIM_T, MOVE_T, `fdr_window(kind)`, `slope_table(X,trials,dts)`, `rank_cor`, `pear_cor`, `_gdev` (numba), `gamma_glmm(y,X,ch,sub_of)` → (coefs, se, p) without intercept, `binom_glmm(y,x,g)`, `bh`.
  Possible tidy-ups: kept set is a union over b2 too (3.8 GB total); drop `b2` from `any_resp` to save memory.
- `entries/goueytes-2025/racemodel.py`: `noise(seed)`, `_decide`, `_traces`, `ks_p`, `_fminsearch`, `fit_decision`, `simulate(par,noise,before,after)`, `balance(sim,readout)`, `fit_confidence(dt,correct,high,sim,times='dect'|'rt')`, `auroc`, `fit_person((key,dt,correct,high,seed))`. ~10 s per person per fit, 15 persons ≈45-50 s on 4 procs.

Scratch (in $TMPDIR/w = /tmp/claude-1001/w): venv `v/` (numpy pandas scipy statsmodels matplotlib numba pypdf requests...), `code/meta_rdk_public-4c3c988.../` (authors' code), `supp.txt` (supplement text), `nb.py` (prints notebook source), `lite.pkl` (F,B,D without X), `X_sub-XX.npy` (derived reduced epochs cached for dev only; disclose that derived arrays, not the archive's files, were cached in temp), `dev.pkl` (3.8GB, mine, can delete), `ch.pkl`, `sel.pkl`, `rm0.pkl`, `rm1.pkl`, scripts dl.py, cnt.py, sel.py, roi.py, rm.py, behs.py, dq.py, dq2.py (contains `al(L,c)` DP alignment of velocity rows to trials by trial length), val.py/val.R. R env with lme4: `$TMPDIR/mm/root/envs/r` (2.1.0) and `r2` (1.1-35.5). nproc 4, 15 GB RAM.

Code details not yet implemented (from authors' code), needed for remaining claims:
- Peak latencies in code use np.linspace axis (-0.5..2, 160 pts) so 66→537 ms, 67→553 ms; my true-time axis gives 531, 547.
- Region models: participants with >10 trials, skip ROI with single channel, `(1|channel)` if one participant; confidence models omit NO_CONF. 5-consecutive-point rule for onset (segment length >3 differences).
- SI_r1 interaction: cluster from first to last significant index of simple confidence model (move and stim), HGA averaged [first:last) without abs, conf & DT centred per participant, glmer conf*RT (1|sub/el).
- SI_fig05 accuracy: all responsive channels (by `roi`), errors kept, no CoM, `C(outcome)`, Gamma log.
- SI_fig07: RT*coh, coh z-scored per participant over correct no-CoM trials; each of three effects FDR-corrected separately.
- 04a/b velocity: vel rows indexed by good trials, first 2 s (120 samples at 60 Hz) after stimulus, NaN→0, resampled to 64 Hz; stim-aligned models on 128 time points (0 to 2 s after stimulus; velocity starts at stimulus), move-aligned by shifting with zero filler (-0.5..0.5), z-scored per participant over trials; formula X*Vel; code FDR from sample 13 on (variant), main uses method B windows.
- SI_fig08/09: reselect responsive+EA channels with errors (pr_main1/r_main1 columns in sel.py) and with DT up to 6 s (dt6), then ROI models; code drops sub-12 (variant).
- SI_fig14: mean HGA from -26 to +26 samples around DT, one-sided Spearman 'greater' with DT.
- 02b: |rho| conf vs |rho| DT one-sided two-sample t test.
- 03c CoM: participants with ≥10 correct CoM trials (11 by my count; counting all CoM: 15 with ≥10, 14 with >10; show both), CoM-like times from distribution of correct CoM times rel. stimulus (Gaussian, 50 draws per Methods; KDE 100 draws variant), resample values ≤0, draws whose window leaves the recording set to 0.6 s; CoM trials all outcomes in test; nCoM correct; resample to 64 Hz, abs; GLM gamma log with one binary predictor has closed form (coef = log mean ratio; SE = sqrt(Pearson chi2/(n-2)*(1/n1+1/n2)), normal z); BH over -400..400 ms. CoM rt: rt_chmind (some before mv_onset).
- Channel accuracy claim: closed-form GLM per channel, 0-400 ms after DT, BH, shuffle accuracy within participant (same for its channels), two-sided.
- Model step4: CoM threshold = first of linspace(-10B,B,200) whose share of trials with winner-minus-loser below it in 0..2 s exceeds observed CoM share; times = first crossing; histogram with bins centred 0:0.25:5; patients ≥10 CoM for Figure6B code.
- Model step5 traces: align to movement = dect + (nd - 0.1) per Methods (code uses 50 ms after decision; variant); first simulation sets traces to 0 after decision; second accumulates 2 s; scale by max of mean accumulator trace; correct trials; high-low confidence at fitted readout; region patient lists in config.m: pSMA conf {13,03}, Insula conf {01,03,07,19,18}.
- Controls: `Model/data_summary_ctr.csv` raw from GitLab at commit 4c3c988e42e806398381a059e947b43f9f5c262f (list under `inputs`); columns suj,group,stim,mvonset,dir,cor,rt,biconf (cor=99 rows to drop; correct = dir*stim>0/cor==1); 12 in list sel_ctr = 01,03,05,06,07,08,09,11,12,13,14,15. No continuous/three-way confidence in it, so the thirds comparison cannot be done for controls (could substitute the two bins); likely partially_reproduced or as judged with deviation noted.
- biconf in data_summary_pat.csv = high when conf ≥ participant median over method-A trials INCLUDING CoM trials (verified against CSV; code thus settles the split as a median split). Main split: compute median before removing CoM; second reading: middle of range. Code fits model on trials with CoM included (csv has them, accuracy by initial direction) → variant; claims file's Method I/A says no CoM → main. fitconf compares simulated bound time ('dect') without non-decision time → main per code, 'rt' variant.

## 4. Errors and fixes
- First Bash call failed with a transient bwrap/git lock error; repeated fine.
- t1.py len() of unsized array; fixed. val2.R index error; fixed. R env r2 initially not created for version pattern; created with r-base=4.3 → lme4 1.1-35.5.
- dq.py/dq2.py: shape mismatch in velocity exposed the finding; trial_type is str in some events files (sub-07 has '*' rows), handled.
- No corrections from the user beyond the speed reminders above.

## 5. Checks run and results

Validation: gamma_glmm vs lme4 2.1.0 and 1.1-35.5: coefficients and SEs agree to ~1e-4 (with 1.1-35.5 also in singular fits; lme4 ≥1.1-38 gives different SEs for singular fits). binom_glmm matches glmer to 6 digits. Race model not validated against MATLAB.

Dataset: 201 files, 17 GB; 22 participants incl. sub-11 (not in paper; no CoM marked). Per HGA file: fs 512, trial count = behaviour rows, trial duration matches behaviour within 1/512 s (max_len_diff <0.002), stim_onset−trial_onset=0.548 s const, values ≥1e-5-ish positive.

Trial counts of method A equal authors' patient table exactly for all 16 patients. 

Channels: MarsAtlas-labelled 1809; not both white 1234; without sub-14 and sub-17 (<50 trials: 10 and 43) = 1138 (paper 1138); ROI 414 (paper 414); outside 724; responsive in ROI: (a) 103, (b) 112, (c) 102 (=Table S2 split 17,8,9,10,7,17,34), paired 107; outside responsive a/b/c 66/89/69 (paper 69). 99 bipolar pairs across removed contacts have no atlas row (code drops them). sub-10 GreyWhite "Not Calculated" for all contacts (no white matter exclusion possible).

EA channels: 41 under a, b and c; main filing (moved to insula): Visual 8, Parietal 4, pSMA 7, dlPFC 1, IFC 3, OFC 4, Insula 14; code atlas filing 8,4,7,1,6,4,11 (= Table 1); Pearson 35. Outside EA 30(a)/35(b)/32(c), outside confidence 3/4/3. Without confidence rule: 118/124/114 responsive, EA 43. DT≤6: 110/122/114, EA 48/49/50.
Confidence (a): before 9 EA (Insula 4, pSMA 2, Visual 1, Parietal 1, OFC 1), plus 10 non-EA; after 11 EA (Insula 7, OFC 2, Visual 2), plus 5 non-EA (Insula 3, OFC 2); both windows 5 (Insula 4, Visual 1). Pearson EA 12 pre, 10 post. Permutation tests not yet run.

ROI DT models (reading a; main filing): stim: pSMA sig 17 pts peak 531 ms, Insula sig 33 pts peak 531; IFC (3 ch) none (min q .71); Visual/Parietal/OFC none (minq .42/.20/.13). Move: pSMA sig, peak −141, range −344..375; Insula peak 344, range −219..375; Visual and Parietal sig; IFC none; OFC none. Atlas filing: IFC stim 18 pts peak 719, move sig −172..−16; Insula stim 5 pts peak 547, move peak 344.
ROI confidence: move: Visual (2 ch, one participant) sig 22 pts −266..266 (paper says No), Parietal 6 pts peak −234 (−266..−188), pSMA 12 pts peak −266 (−297..−125), IFC none, OFC 34 pts peak −94 (−344..375), Insula 48 pts peak 359 (main; 344 atlas). Stim: OFC 10 pts, Insula 38 pts, others none. So early mean −250 (paper −246).

Behaviour: code's reading: accuracy by participant (≤2.5 s) 78.77, pooled confidence 78.82 (≤2.5 s), DT 1.436 (≤6 s), click 2.892 → exact; long DT share (a) 17.03%, (b) 21.6%, (c) 25.0%; DT~accuracy gamma −0.085 (p 3.6e-5), accuracy~DT binomial −0.204 (p .037); confidence~accuracy gamma 0.049 (p 7e-12), accuracy~confidence binomial 2.31 (17 patients, p 4e-7), 1.84 with all 21; AUROC 17 pts 0.604 (SE .020), 15 pts 0.604, with CoM 0.601, all 21 0.590; CoM share 9.64% (21, method A; sd 6.01 ddof1), ≥10-CoM patients 11.9, 15 model 11.2, pooled 10.39, all trials 11.49; CoM accuracy −0.3059 p .0186 (≥10, 15 patients); CoM confidence −4.872 (15 pts incl excluded), −5.197 (excl.).

Race model (seed fig1c-model-fit, split by median of no-CoM trials in this dev run): no CoM: bound 49.1±7.1 (sub-06 outlier 139.8), drift .0215, nd .193, thr 44.2, readout .196 (SE .067), post-decisional 9/15 ('rt' variant 9/15, .179). With CoM (code): bound 42.9, drift .0180, nd .191, thr 35.6, readout .233, 12/15 ('rt' 11, .209).

Data problems found (candidate findings):
1. Velocity files of sub-10 (300 rows vs 264 trials), sub-12 (300/279), sub-13 (210/187), sub-16 (300/295, constant offset 5) have more rows than the trial table and no trial numbers; row order mismatched (median length error 0.60-1.95 s) but aligned by trial length via monotone DP with median error 0.013-0.035 s (sub-10 max .68). Authors' code indexes by row (code_mismatch/affects velocity claim). Proposed severity major; need plot. Use DP alignment as main, row order as variant.
2. sub-05 has no ses-01/ieeg files (events, channels, electrodes, coordsystem), though present in 1.0.0 (gone from 1.0.1 on).
3. participants.tsv all n/a; file encodings with BOM.
4. derivatives/beh columns without data dictionary: correct=99 (25 trials), flag_chmind 0/1/2, conf_mat, coh vs stim_int, stim_dir, units.
5. artifact trials, channel reassignments/removals and the excluded participants are only in code, not in the dataset.
6. sub-11 included though not in the paper; sub-01 alone has a root-level MNI electrodes file (code needs one per participant; derivable from derivatives/anat); sub-11 anat filename differs; anat files mixed comma/tab separators and column sets.
7. coordsystem JSON says fsaverage in "m" but coordinates equal the MNI coordinates in mm of the anat tables (max diff 0.0).
8. channels.tsv sampling rate 1024 for many participants vs deposited 512 (paper: 512); README says five non-overlapping bands vs paper seven half-overlapping; events files: triggers 0.248 s after trial onset, `trial_type` numeric codes unexplained; sub-02,10,12,13,14 event counts differ from trials; sub-19 has 11 HGA contacts not in channels.tsv.
9. CoM onset before movement onset in 74-ish CoM trials (e.g. sub-06 11, sub-10 11, sub-08 10, sub-12 8, sub-09 7, sub-03 6); sub-03 rt2≤0 in 17 trials; sub-20 one CoM after click; rt1 vs r1−stim_onset differ up to 0.04 s in sub-10, -12, -13; ITI negative minimum −93 (probably sub-11). describe() showed rt1 vs r1 mismatch of up to 209 s in the whole table incl. sub-11, so check sub-11.
Checks passed: no duplicated files (ids unique); versions 1.0.1→1.0.2 changed only sub-02_beh.csv (+CHANGES, description), 1.0.2→1.0.3 only README/CHANGES/description; 1.0.0→1.0.1 changed all beh and moved derivatives. Pin 1.0.3: paper cites none verified yet (check Data availability section of the paper), newest and prompt-specified.
Still to check: HGA-to-trial alignment (e.g. HGA~DT relation vs trial shift per participant).

Paper findings candidates: three descriptions of responsiveness test; code files moved channels back to atlas region (IFC result depends on it: 3 vs 6 channels); code's confidence >0.5 rule not in paper; printed accuracy~confidence 1.84 comes from all 21 patients; pre-decision code window error; text vs Table S2/1 contradictions (regions of pre-decision channels, CoM regions); control comparison U/p inconsistent; "−134 ms after"; standardised coefficients and motion/population code analyses without method; control confidence missing.

## 6. All user messages
- The single task message (quoted in section 1), with context/attribution reminders (commit trailers not needed as no commits).
- System-style reminders: task tools optional; speed-up instruction; keep the user updated.
- This summary request.

## 7. Pending Tasks
1. Write remaining analyses: permutations (EA (a) window-shuffled and (b) fixed; confidence nulls (a)/(b); outside ROI; outside-EA), accuracy channels, fig S14, conf vs DT strength, ROI variants (readings a/b/c, both filings, 5-point rule, conf-rule off), interaction, velocity, coherence, without exclusions, standardized coefs, figs5 accuracy, CoM ROI (T/B readings) and EA-only CoM, race model over 5 seeds (main no-CoM, splits median/mid, times dect/rt; with-CoM variant; controls), readout-AUROC, CoM timing, simulated traces, patients vs controls.
2. Apply criteria strictly with main readings (channels (a), moved→insula; code filing as variant). Preliminary judgments: fig4-roi partially (IFC fails under main filing, holds in code's); table1-roi-no-confidence likely not_reproduced (visual sig); fig4d latencies reproduced; table1-roi-no-EA reproduced; fig5-roi-confidence reproduced; model-postdecisional-better likely not reproduced.
3. Build notebook(s) (planned: one behaviour+neural, one race model, each with header, sanity, findings with plots, claim sections, Result cells, Summary), entry.yaml, requirements.in (e.g. numpy pandas scipy statsmodels matplotlib numba requests, ipykernel if needed as in fouke), README.md; lock; run `all`; view every plot; compare conclusions to numbers.
4. Write `attempts/goueytes-2025-01.yaml` with one outcome for all claims (about 46 ids in claims file), findings, inputs (GitLab code repo at commit: trial exclusions, channel lists, controls' CSV); no questions file unless a claims misreading is found.
5. `python tools/entry.py check/all`, then `handover`; final report.

## 8. Current Work
Just finished data-quality survey (dq2.py) for all 21 participants and had working helper modules metardk.py and racemodel.py; about to write the remaining analyses and notebooks.

## 9. Optional Next Step
Continue the author task ("Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>`"): add to the helpers the velocity alignment (DP `al`), CoM, permutation and model-summary functions, prototype the remaining claims on the cached dev arrays (each script about a minute), then write the notebooks. Check `date -u` first.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cat claims/goueytes-2025.yaml
```

```
<persisted-output>
Output too large (73.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/b0qng0c6v.txt

Preview (first 2KB):
Sat Jan  2 16:55:37 UTC 2027
# Claims for Goueytes et al. (2025), Nature Communications 16, 6998, doi:10.1038/s41467-025-61744-8,
# "Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of
# mind". Data in OPENNEURO:ds006253.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md. The dataset's files were not opened. What its archive page says
# was read only as the registry records it (papers/match/openneuro-ds006253.yaml and the entry in
# targets/openneuro.json: name, 21 subjects, folder names).
#
# TEXT READ. The version of record as served by PubMed Central (PMC12311133, JATS flattened), main text with
# Methods, legends and Table 1, and the Supplementary Information PDF (MOESM1, 18 pages, Figures S1 to S14,
# Tables S1 to S4), read as text extracted from the PDF. The second PDF (MOESM2) holds only a "Please wait"
# page. Pages 1 to 7 of the supplement (Figures S1 to S9) were also read as images. No image of a main
# figure was at hand, so values shown only inside main figures are not given.
# Claims whose source says "Supplementary Information" quote that PDF. To check them, give the quote checker
# the supplement's extracted text as a second file; against the main text alone their quotes are not found.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/goueytes-2025/metardk.py
```

```
"""Loading, selection and regression for OPENNEURO:ds006253 (Goueytes et al. 2025).

Where a parameter comes from is given next to it. "Method A" to "Method I" are
the shared methods in the opening comment of claims/goueytes-2025.yaml, which
cite the paper (doi:10.1038/s41467-025-61744-8) and its code
(gitlab.com/nfaivre/meta_rdk_public at commit
4c3c988e42e806398381a059e947b43f9f5c262f, "the code" below).

Everything is streamed from the pinned snapshot into memory. The high-gamma
files are Python pickles. They are read with an unpickler that accepts numpy
arrays and nothing else, so that a file cannot run code.
"""

import io
import json
import pickle
import re
import zlib
from concurrent.futures import ProcessPoolExecutor

[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/goueytes-2025/racemodel.py; ls -la $TMPDIR/w $TMPDIR/w/code/*/Model; cat $TMPDIR/w/sel.py $TMPDIR/w/dq2.py
```

```
"""The race model of Goueytes et al. 2025 (Methods, Evidence accumulation model; Method I of the claims file).

A port of the authors' MATLAB (gitlab.com/nfaivre/meta_rdk_public, Model/, commit
4c3c988e42e806398381a059e947b43f9f5c262f). Two accumulators with unit noise per 1 ms step and
correlation -sqrt(0.5), means -v and +v, floor 0. The first to pass the bound decides. Every
function below names the file it follows.
"""

import os

import numba as nb
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom, rankdata

DT = 1e-3                # s, config.m (opts.dt)
K = 7000                 # steps simulated, config.m (opts.L = 7 s)
N = 1000                 # simulated trials, Methods
RHO = -np.sqrt(0.5)      # Methods
ND_SD = 0.06             # s, Methods
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '24,330p' claims/goueytes-2025.yaml
```

```
#
# DATA THE PAPER USED. 24 patients with drug-resistant focal epilepsy recorded, 21 included (8 female), ids
# 1 to 10, 12 to 14 and 16 to 23 (Table S3). Four are left out of the confidence analyses (the code names
# sub-05, sub-16, sub-20, sub-21). 14 enter the change-of-mind (CoM) analyses, 15 the race model (code:
# 1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 13, 18, 19, 22, 23). 13 healthy controls, behaviour only.
# Task: random-dot motion, left or right, answered by moving the mouse to a target (limit 6 s), then
# confidence from 0 (sure incorrect) to 100 (sure correct). Coherence kept near 71% correct by a staircase.
# Per trial: stimulus onset, movement onset (the decision time, DT), click time, accuracy at the click,
# confidence, CoM and CoM onset, coherence, mouse velocity. sEEG at 512 Hz, bipolar, high-gamma (HGA, 70 to
# 150 Hz), with MNI position and MarsAtlas label per channel. The paper says the behavioural and high-gamma
# data are deposited and the raw signals are available on request.
# Names in the code: 'sensorimotor' is the pSMA, 'IFG' the IFC, 'RT_mv' the DT, 'outcome' accuracy.
#
# SHARED METHODS. Criteria refer to these by letter; the source is in brackets.
#   A Trials [Methods, Behavioural analyses and Trial segmentation; func.py]. DT from 100 to 2500 ms, no CoM,
#     and for HGA correct trials only. The code also drops trials marked as artifacts (subject_ids.txt),
#     trials with less than 2 s of signal after stimulus onset (HGA only), participants with fewer than 50
#     trials left (HGA only), and every trial with confidence of 0.5 or less on a 0 to 1 scale. The paper
#     does not mention this last rule. As the Methods are silent the code is followed, and the result with
#     those trials kept is shown as a variant.
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '331,620p' claims/goueytes-2025.yaml
```

```
- quantity: correlation of readout time and AUROC, simulated data
    value: 0.79
    tolerance: 0.079
  - quantity: correlation of readout time and AUROC, observed data
    value: 0.73
    tolerance: 0.073
  criterion: Over the 15 patients of the model. The correlation is not named here and is not in the code; the
    sentences before use Spearman, so (a) Spearman is the main reading and (b) Pearson the second. Open too is
    whether the AUROC uses (i) the continuous ratings or (ii) the two bins the model simulates. Reproduced
    when under one reading both are within tolerance with p < 0.05; partially reproduced when both are
    positive with p < 0.05.
- id: figs2-model-controls
  statement: The same model fitted to healthy controls also predicted their performance, decision times and
    confidence.
  source: Results, Response accuracy, decision times, and confidence explained by accumulated evidence,
    paragraph 1; Supplementary Information, Figure S2
  quote: We also fitted the post-decisional evidence accumulation model to our control group data with
    similar results
  data: elsewhere
  where: GitLab nfaivre/meta_rdk_public, commit 4c3c988e, Model/data_summary_ctr.csv
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '621,1000p' claims/goueytes-2025.yaml
```

```
- id: fig4d-peak-latency-after-stimulus
  statement: The effect of decision time peaked at similar latencies after the stimulus in the pSMA (537 ms) and
    the insula (553 ms).
  source: Results, Analysis of regions of interest, paragraph 1; Figure 4D
  quote: 'the insula and the pSMA had similar peak effect latencies after the stimulus onset (pSMA: 537 ms,
    insula: 553 ms'
  depends_on:
  - fig4-roi-evidence-accumulation
  expected:
  - quantity: peak latency after stimulus onset, pSMA
    value: 537
    tolerance: 53.7
    unit: ms
  - quantity: peak latency after stimulus onset, insula
    value: 553
    tolerance: 55.3
    unit: ms
  criterion: Peak latency as method H, stimulus-aligned, between 200 and 1000 ms. The paper has no test of the
    difference. Reproduced when both are within tolerance, partially reproduced when one is.
- id: fig4d-peak-before-or-after-decision
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1001,1200p' claims/goueytes-2025.yaml; cat docs/protocol.md | wc -c; grep -n "^#" docs/protocol.md
```

```
- id: fig6c-roi-com
  statement: High-gamma activity ramped up before a change of mind, differed from trials without one aligned to
    comparable times, and resembled the activity before an initial decision, in the pSMA, OFC, insula and, by
    the text, the parietal cortex.
  source: Results, Behavioural and neural markers of changes of mind, paragraph 1; Figure 6C; Table 1;
    Supplementary Information, Table S2
  quote: we defined an ROI as reflecting CoM if its activity was (1) ramping up in the interval leading to CoM
    and different from similarly aligned activity in non-CoM trials (CoM-like time) and (2) showed a similar
    pattern of high-gamma activity leading to CoM in CoM trials and to move onset in non-CoM trials. Such ROIs
    included the parietal cortex, pSMA, OFC, and insula
  statistics:
  - about: CoM against non-CoM trials, per time point
    test: generalised linear model
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg
  depends_on:
  - responsive-channels
  criterion: The text and the tables disagree. The text lists the parietal cortex, pSMA, OFC and insula; Tables
    1 and S2 give "No" for the parietal cortex and "Yes" for the dlPFC. Both lists are readings, (T) text and
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; cat step4_analyse.m | sed -n '60,260p'
```

```
s = 0;
for subj_=opts.subjects
   
    % separate subject and group
    
    subj = cell2mat(subj_);
    subj
    if subj < 10
        suj = ['0' num2str(subj)];
    else
        suj = num2str(subj);
    end
   
    % select data for this subject
    data = alldata(strcmp(alldata.suj,subj),:);
    
    if size(data,1) < 50 || numel(unique(data.biconf)) < 2
        continue;
    end
    
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/; cat Model/Figure6B.m; sed -n '1,260p' Model/step5_simulate.m | cut -c1-170; ls Analysis; python3 $TMPDIR/w/nb.py Analysis/03c*.ipynb | cut -c1-200 | head -330
```

```
if ~exist('output','var') || doCOM == 0
    error('You need to run step4_analyse.m with doCOM = 1 first');
end

    %%
    %opts.selcom = {'sub-auba', 'sub-bauj', 'sub-chrsc', 'sub-fout', 'sub-hasx', 'sub-kayc', 'sub-mazi', 'sub-vico', 'sub-renb', 'sub-petb', 'sub-vito'};
    opts.selcom = {'sub-pat12', 'sub-pat13', 'sub-pat04', 'sub-pat06', 'sub-pat08', ...
        'sub-pat23', 'sub-pat07', 'sub-pat18', 'sub-pat20', 'sub-pat22', 'sub-pat21'...
    };

    %pat12, pat13, pat04, pat06, pat08, pat23, pat07, pat18, pat20,pat22, pat21
    %opts.selcom = {'sub-pat04', 'sub-pat06', ...
    %    'sub-pat07', 'sub-pat08', 'sub-pat12', ...
    %    'sub-pat13', 'sub-pat18', 'sub-pat19', 'sub-pat22', 'sub-pat23'};
    %[~,~,selsuj_] = intersect(opts.selcom,subject);
        selsuj_ = output.com_sum>=10;

    selsuj = false(1,length(subject));
    selsuj(selsuj_) = 1;
    %selsuj = selsuj' & ~any(output.com_rthist(:,20:end)>0,2);
[... 515 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat roi.py rm.py behs.py; cat code/meta*/Model/config.m | grep -v "^%" | head -90; head -3 code/meta*/Model/data_summary_ctr.csv code/meta*/Model/data_summary_pat.csv
```

```
import sys,os,pickle,time;sys.path.insert(0,sys.argv[1]);import metardk as m,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
def fit(a): return m.gamma_glmm(*a)
def design(sel,roi,var,kind,err=False,subs=m.SUBS,kw={}):
    Y=[];Xx=[];c=[];so=[];k0=0
    for i,s in enumerate(subs):
        q=sel[(sel['sub']==s)&(sel.R==roi)]
        if not len(q): continue
        d=D[s];b=B[B['sub']==s].reset_index(drop=True);k=m.keep(b,**kw).to_numpy()&(d['left']>=2)
        tr=np.flatnonzero(k&(b.com==0)&((b.correct==1)|err))
        if len(tr)<=10: continue
        X=np.load(W+f'X_{s}.npy',mmap_mode='r')[[d['names'].index(x) for x in q.ch]]
        dt=b.dt.to_numpy()[tr]
        h=m.to64(m.epochs(X,0*dt,.5,2,tr) if kind=='stim' else m.epochs(X,dt,.5,.5,tr))
        x=np.stack([b[v].to_numpy(float)[tr] for v in var],1)
        for j in range(len(q)):
            Y.append(h[j]);Xx.append(x);c+=[k0]*len(tr);so.append(i);k0+=1
    if k0<2: return None
    return np.concatenate(Y),np.concatenate(Xx),np.array(c),so
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=code/meta*/Analysis; python3 nb.py $C/SI_r1*.ipynb | cut -c1-190 | sed -n '40,200p'; python3 nb.py $C/SI_fig08c*.ipynb | cut -c1-170 | sed -n '20,110p'; grep -n "def run_GLM_CoM" -A45 $C/func.py; grep -n "def select_window_index" -A25 $C/func.py
```

```
el_index = [i for i, v in enumerate(data[sub]['el_names']) if v in EA_el[sub][ROI]]
                ds = cf.downsample*np.shape(data[sub]['epoch_stim'])[2]/cf.sampling_freq
                data_stim[sub][ROI] = resample(data[sub]['epoch_stim'][:,ch_mind_index,:][el_index], int(ds),axis = 2)
                ds = cf.downsample*np.shape(data[sub]['epoch_move'])[2]/cf.sampling_freq
                data_move[sub][ROI] = resample(data[sub]['epoch_move'][:,ch_mind_index,:][el_index], int(ds),axis = 2)
""" ### Defining clusters """
# ----
clusters_stim = {}
clusters_move = {}
for ROI in cf.ROIs.keys():
    if ROI!='dlPFC':
        clusters_stim[ROI] = []
        clusters_move[ROI] = []
        clust = np.where(p_vals_stim[ROI]<0.05)[0]
        if len(clust)>1:
            clusters_stim[ROI].extend([clust[0],clust[-1]])

        clust = np.where(p_vals_move[ROI]<0.05)[0]
        if len(clust)>1:
            clusters_move[ROI].extend([clust[0],clust[-1]])
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=code/meta*/Analysis; python3 nb.py $C/04b*.ipynb | cut -c1-200 | sed -n '30,290p'; python3 nb.py $C/04a*.ipynb | cut -c1-190 | sed -n '30,90p'
```

```
data_stim[sub] = {'visual_cortex': [],'parietal': [],'sensorimotor': [],'dlPFC': [],'IFG': [], 'OFC':[], 'Insula': []}
        data_move[sub] = {'visual_cortex': [],'parietal': [],'sensorimotor': [],'dlPFC': [],'IFG': [], 'OFC':[], 'Insula': []}
        ch_mind_index = np.where(np.logical_and(data[sub]["CoM"] == 0, data[sub]["outcome"] == 1))[0]
        RTs.append(data[sub]["RT_mv"][ch_mind_index])
        for ROI in cf.ROIs.keys():
            if len(EA_el[sub][ROI])!=0:
                el_index = [i for i, v in enumerate(data[sub]['el_names']) if v in EA_el[sub][ROI]]
                ds = cf.downsample*np.shape(data[sub]['epoch_stim'])[2]/cf.sampling_freq
                data_stim[sub][ROI] = resample(data[sub]['epoch_stim'][:,ch_mind_index,:][el_index], int(ds),axis = 2)
                ds = cf.downsample*np.shape(data[sub]['epoch_move'])[2]/cf.sampling_freq
                data_move[sub][ROI] = resample(data[sub]['epoch_move'][:,ch_mind_index,:][el_index], int(ds),axis = 2)

        vel_file = cf.der_path+"/velocities/"+sub+"/ses-01/"+sub+"_vel.csv"
        vels = np.genfromtxt(vel_file, delimiter=',')
        vels = vels[1:,:]
        vels = vels[data[sub]["good_trials"],:]
        vels = vels[:,0:int(2*60)]
        vels[np.isnan(vels)] = 0
        ds = cf.downsample*np.shape(vels)[1]/60
        vels = resample(vels, int(ds),axis = 1)
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '215,402p' docs/protocol.md
```

```
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '402,732p' docs/protocol.md
```

```
### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=code/meta*/Analysis; python3 nb.py $C/02a*.ipynb | cut -c1-190 | grep -n -i "permu\|shuffl" -A12 | head -120; echo; echo =====02c; python3 nb.py $C/02c*.ipynb | cut -c1-190 | grep -n -i "permu\|shuffl" -A6 | head -60; grep -n "_mgr\|python" entries/fouke-2025/entry.yaml; v/bin/python -V; cat entries/fouke-2025/{entry.yaml,requirements.in}
```

```
137:""" ### Permutations """
138-# ----
139:with open('sub_dataset_permu.pickle', 'rb') as handle:
140-    data = pickle.load(handle)
141-# ----
142-from IPython.display import display, clear_output
143-fig = plt.figure()
144-ax = fig.add_subplot(1, 1, 1) 
145-
146:n_perm = cf.n_permutations
147-perm_total = []
148-for perm in range(0, n_perm):
149-
150-    EA_perm_count = 0
151-    for sub in cf.subs:
152-        if sub in data.keys():
153-
154-            ch_mind_index = np.where(np.logical_and(data[sub]["CoM"] == 0, data[sub]["outcome"] == 1))[0]
155:            shuffled_RT = np.random.choice(data[sub]["RT_mv"][ch_mind_index], size=len(data[sub]["RT_mv"][ch_mind_index]), replace=False)
156-            for el in range(0, np.shape(data[sub]["epoch_stim"])[0]):      
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=code/meta*/Analysis; python3 nb.py $C/SI_fig14*.ipynb | cut -c1-170 | sed -n '15,70p'; python3 nb.py $C/SI_fig08a*.ipynb | cut -c1-170 | grep -n "12\|corr" ; grep -n "def read_sub_data_chmind" -A95 $C/func.py | cut -c1-160
```

```
# ----
### Loading dataset
with open('EA_el.pickle', 'rb') as handle:
    EA_el = pickle.load(handle)
""" ## Correlation with move segmented trials """
# ----
fig, axes = plt.subplots(6,7, figsize = (18,18))
axes = axes.flatten()
fig_index = 0
for sub in cf.subs:    
    if sub in data.keys():
        ch_mind_index = np.where(np.logical_and(data[sub]["CoM"] == 0, data[sub]["outcome"] == 1))[0]
        RTs = data[sub]["RT_mv"][ch_mind_index]
        
        for el in range(0, np.shape(data[sub]["epoch_move"])[0]):
            
            if data[sub]["el_names"][el] in np.concatenate(list(EA_el[sub].values())):
                mean_hg = []
                for trial in range(0, len(data[sub]["epoch_move"][el][ch_mind_index])):
                    mean_hg.append(np.mean(data[sub]["epoch_move"][el][ch_mind_index][trial][int(256-26):int(256+26)]))# 256 is 0 for move axis -0.5:0.5 at 512 Hz, 26 sam
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; C=code/meta*/Analysis; python3 nb.py $C/SI_fig07*.ipynb | cut -c1-170 | grep -n "coh\|stim_int" | head -20; grep -n "coh\|stim_int" $C/../Analysis/00*.ipynb | cut -c1-200 | head; v/bin/python - <<'E'
import pickle,numpy as np
F,B,D=pickle.load(open('lite.pkl','rb'));print(B.columns.tolist());print(B[['coh','stim_int','stim_dir','dt','left' if 'left' in B else 'dt']].describe().T);b=B.sample(3,random_state=1);print(b.T)
E
```

```
1:######### code/meta_rdk_public-4c3c988e42e806398381a059e947b43f9f5c262f/Analysis/SI_fig07_ROI_analysis_RT_coh.ipynb
15:with open('sub_dataset_coh.pickle', 'rb') as handle:
52:    dict_stim = {'sub':[], 'Hg':[], 'ts':[], 'RT':[], 'el':[], 'conf':[], 'coh':[]}
53:    dict_move = {'sub':[], 'Hg':[], 'ts':[], 'RT':[], 'el':[], 'conf':[], 'coh':[]}
57:            z_coherence = sp.zscore(data[sub]["coherence"][ch_mind_index])
66:                    dict_stim['coh'].extend(np.tile(z_coherence, np.shape(data_stim[sub][ROI])[0]))
75:                    dict_move['coh'].extend(np.tile(z_coherence, np.shape(data_move[sub][ROI])[0]))
84:            test = run_MGLM_EA_coh_full(cf.pvalue, cf.window_stim, cf.cor_window_stim, cf.downsample, df_stim, "RT*coh", '(1|sub/el)')
86:            test = run_MGLM_EA_coh_full(cf.pvalue, cf.window_stim, cf.cor_window_stim, cf.downsample, df_stim, "RT*coh", '(1|el)')
90:        pval_ROI_stim[ROI]["coh"] = test['pvals_coh']
91:        coef_ROI_stim[ROI]["coh"] = test['coef_coh']
96:            test = run_MGLM_EA_coh_full(cf.pvalue, cf.window_move, cf.cor_window_move, cf.downsample,  df_move, "RT*coh", '(1|sub/el)')
98:            test = run_MGLM_EA_coh_full(cf.pvalue, cf.window_move, cf.cor_window_move, cf.downsample,  df_move, "RT*coh", '(1|el)')
103:        pval_ROI_move[ROI]["coh"] = test['pvals_coh']
104:        coef_ROI_move[ROI]["coh"] = test['coef_coh']
109:with open('pval_GLM_RT_stim_CA_EA_coh_full_zscore.pickle', 'wb') as handle:
111:with open('pval_GLM_RT_move_CA_EA_coh_full_zscore.pickle', 'wb') as handle:
114:with open('coef_GLM_RT_stim_CA_EA_coh_full_zscore.pickle', 'wb') as handle:
116:with open('coef_GLM_RT_move_CA_EA_coh_full_zscore.pickle', 'wb') as handle:
122:with open('pval_GLM_RT_stim_CA_EA_coh_full_zscore.pickle', 'rb') as handle:
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; grep -rhoi ".\{200\}coherence.\{300\}" paper/*.txt | head -8; grep -rn "3.14\|[^a-z]pi[^a-z]" $TMPDIR/w/code/meta*/Paradigm --include=*.m | head -12; grep -rhoi ".\{200\}deposited.\{400\}" paper/*.txt | head -5; grep -rhoi "Data availability.\{900\}" paper/*.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 55,100p $TMPDIR/w/code/meta*/Paradigm/manip.m; sed -n 1,60p $TMPDIR/w/code/meta*/Paradigm/functions/rdm_stim2.m; grep -n -i "openneuro\|osf\.io\|von mises\|standard deviation of" paper/*.txt | cut -c1-600 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import sys,io,pandas as pd,numpy as np
sys.path.insert(0,'entries/goueytes-2025');import metardk as m
r={}
for t in('1.0.0','1.0.1','1.0.2','1.0.3'):
    F=m.list_files(t);k=[x for x in F if x.endswith('sub-02_beh.csv')];print(t,len(F),k,F[k[0]]['size'],F[k[0]]['id'])
    r[t]=m.get_bytes(F[k[0]]['urls'][0])
    c=[x for x in F if x=='CHANGES'];print(m.get_bytes(F[c[0]]['urls'][0]).decode()[:800] if c else '')
a,b=[pd.read_csv(io.BytesIO(r[t]),index_col=0) for t in('1.0.1','1.0.3')]
print(a.shape,b.shape)
for c in a.columns:
    if c in b:
        n=min(len(a),len(b));x,y=a[c].to_numpy()[:n],b[c].to_numpy()[:n];d=~((x==y)|(pd.isna(x)&pd.isna(y)))
        if d.any(): print(c,d.sum(),x[d][:6],y[d][:6],np.flatnonzero(d)[:10])
print([c for c in b if c not in a],[c for c in a if c not in b]);print(a.tail(3).T)
E
```

```
1.0.0 166 ['derivatives/beh/sub-02/ses-01/sub-02_beh.csv'] 47031 SHA256E-s47031--2b71744cd4b6316fe7c39a4b7499defb25423a7d035dbb695cdd078f88694325.csv
1.0.0 2025-05-21
  - V1.0

1.0.1 201 ['derivatives/beh/sub-02/ses-01/sub-02_beh.csv'] 55110 SHA256E-s55110--ce8ec2a3a7c7c52c19bea16fb98f19dd1e129eceee6adbe527a448cb7139ff4d.csv
1.0.1 2025-05-27
  - Updated derivatives
1.0.0 2025-05-21
  - V1.0

1.0.2 201 ['derivatives/beh/sub-02/ses-01/sub-02_beh.csv'] 54700 SHA256E-s54700--3f63cbc5f2c08f3be85da847987907d5a4041d162e2ce0096a3a478dfeb307bc.csv
1.0.2 2025-05-28
  - updated a missing file
1.0.1 2025-05-27
  - Updated derivatives
1.0.0 2025-05-21
  - V1.0

1.0.3 201 ['derivatives/beh/sub-02/ses-01/sub-02_beh.csv'] 54700 SHA256E-s54700--3f63cbc5f2c08f3be85da847987907d5a4041d162e2ce0096a3a478dfeb307bc.csv
1.0.3 2025-07-25
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/goueytes-2025/regions.py <<'E'
"""Channel selection, permutation tests and region models for OPENNEURO:ds006253 (Goueytes et al. 2025).

Builds on metardk.py, whose docstring says what "Method A" to "Method I" and "the code" are. Call
`setup(files, beh, data)` once; the functions that take a participant or a model then run in worker
processes that share the loaded high gamma with the parent (fork), so nothing is copied.
"""

import io
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import scipy.stats as st
from scipy.signal import resample

import metardk as m

WORKERS = 4
MIN_COM = 10        # correct CoM trials a participant needs (code, 03c; "not <10" in Methods, Changes of Mind)
N_DRAWS = 50        # CoM-like times per trial (Methods, Changes of Mind); the code draws 100
CONF_SUBS = [s for s in m.SUBS if s not in m.NO_CONF]
G = {}


def setup(files, beh, data):
    G.update(files=files, data=data, beh={s: beh[beh["sub"] == s].reset_index(drop=True) for s in m.SUBS})


def pmap(f, jobs, chunksize=1):
    """Ordered map over worker processes forked from this one."""
    with ProcessPoolExecutor(WORKERS, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(f, jobs, chunksize=chunksize))


def trials(sub, com=0, errors=False, **kw):
    """Trial numbers of Method A. com: 0 without, 1 only, None with changes of mind."""
    b = G["beh"][sub]
    k = m.keep(b, **kw).to_numpy() & (G["data"][sub]["left"] >= 2)
    if com is not None:
        k &= (b.com == com).to_numpy()
    if not errors:
        k &= (b.correct == 1).to_numpy()
    return np.flatnonzero(k)


def signal(sub, channels):
    d = G["data"][sub]
    return d["X"][[d["names"].index(c) for c in channels]]


# --- Channel statistics (Methods E and F, and the confidence correlations) -------------------------
def channel_stats(sub):
    """Per kept channel: correlation of slope and DT for each trial set, and of HGA with confidence."""
    d = G["data"][sub]
    ch = d["ch"][d["ch"].kept].reset_index(drop=True)
    X, b = d["X"], G["beh"][sub]
    for name, kw in dict(main={}, norule=dict(conf_rule=False), dt6=dict(dt_max=6.0), errors=dict(errors=True)).items():
        if len(trials(sub, None, True, **{k: v for k, v in kw.items() if k != "errors"})) < m.MIN_TRIALS:
            continue
        tr = trials(sub, **kw)
        dt = b.dt.to_numpy()[tr]
        s = np.stack([np.diagonal(m.slope_table(X[i:i + 1], tr, dt)[0]) for i in range(len(ch))])
        y = np.broadcast_to(dt, s.shape)
        ch[f"r_{name}"], ch[f"p_ea_{name}"] = m.rank_cor(s, y)
        ch[f"pear_{name}"], ch[f"p_pear_{name}"] = m.pear_cor(s, y)
        if name != "main":
            continue
        ch["n_trials"] = len(tr)
        # Supplementary Figure S14: mean HGA in the 100 ms around DT (26 samples each side, SI_fig14).
        h = m.epochs(X, dt, 26.5 / m.FS, 26.5 / m.FS, tr).mean(2)
        r, p2 = m.rank_cor(h, y)
        ch["r14"], ch["p14"] = r, np.where(r > 0, p2 / 2, 1 - p2 / 2)
        conf = b.conf.to_numpy()[tr]
        for w, (lo, hi) in dict(pre=(0.4, 0.0), post=(0.0, 0.4)).items():
            h = m.epochs(X, dt, lo, hi, tr).mean(2)
            c = np.broadcast_to(conf, h.shape)
            ch["rc_" + w], ch["pc_" + w] = m.rank_cor(h, c)
            ch["pear_c_" + w], ch["p_pear_c_" + w] = m.pear_cor(h, c)
            ch["rd_" + w], ch["pd_" + w] = m.rank_cor(h, y)
    if "r_main" not in ch:
        return None
    return ch


def channel_table():
    c = pd.concat([t for t in pmap(channel_stats, m.SUBS) if t is not None], ignore_index=True)
    c["conf_sub"] = ~c["sub"].isin(m.NO_CONF)
    c["inside"] = c.roi_atlas.notna() & ~c.white & ~c.removed
    c["outside"] = c.roi_atlas.isna() & ~c.white
    return c


def is_ea(c, trialset="main", pearson=False):
    a, p = ("pear", "p_pear") if pearson else ("r", "p_ea")
    return (c[f"{p}_{trialset}"] < 0.05) & (c[f"{a}_{trialset}"] < 0)


def is_conf(c, window, pearson=False):
    a, p = ("pear_c", "p_pear_c") if pearson else ("rc", "pc")
    return c.conf_sub & (c[f"{p}_{window}"] < 0.05) & (c[f"{a}_{window}"] > 0)


# --- Permutation tests (Method G) ------------------------------------------------------------------
def _permute(job):
    """Which channels of a participant are selected after each shuffle, (shuffle, channel).

    One shuffle serves all channels of a participant, as in the code."""
    sub, kind, seed, n = job
    X, b = G["data"][sub]["X"], G["beh"][sub]
    tr = trials(sub)
    dt = b.dt.to_numpy()[tr]
    rng = np.random.default_rng([seed, int(sub[4:])])
    perm = np.stack([rng.permutation(len(tr)) for _ in range(n)])
    i = np.arange(len(tr))
    hit = np.zeros((n, len(X)), bool)
    if kind in ("ea_window", "ea_fixed"):
        y = np.broadcast_to(st.rankdata(dt), (n, len(tr)))
        for c in range(len(X)):
            T = m.slope_table(X[c:c + 1], tr, dt)[0]
            if kind == "ea_window":       # the shuffled DT also ends the fitted window
                s = T[i, perm]
                bad = np.isnan(s)         # a shuffled DT past the end of the recording
                s = np.where(bad, np.diagonal(T)[None], s)
            else:
                s = np.broadcast_to(np.diagonal(T), (n, len(tr)))
            r, p = m.pear_cor(st.rankdata(s, axis=1), np.take_along_axis(y, perm, 1))
            hit[:, c] = (p < 0.05) & (r < 0)
    else:
        lo, hi = dict(pre=(0.4, 0.0), post=(0.0, 0.4))[kind]
        h = st.rankdata(m.epochs(X, dt, lo, hi, tr).mean(2), axis=1)
        c = st.rankdata(b.conf.to_numpy()[tr])[perm]
        h, c = [(z - z.mean(1, keepdims=True)) / np.linalg.norm(z - z.mean(1, keepdims=True), axis=1, keepdims=True)
                for z in (h, c)]
        r = c @ h.T
        t = r * np.sqrt((len(tr) - 2) / (1 - r**2))
        hit = (r > 0) & (2 * st.t.sf(np.abs(t), len(tr) - 2) < 0.05)
    return hit


def permute(table, kind, seed, n=m.N_PERM):
    """Selected channels per shuffle, (shuffle, row of table)."""
    subs = [s for s in m.SUBS if s in set(table["sub"])]
    if kind in ("pre", "post"):
        subs = [s for s in subs if s in CONF_SUBS]
    out = np.zeros((n, len(table)), bool)
    for s, h in zip(subs, pmap(_permute, [(s, kind, seed, n) for s in subs])):
        out[:, np.flatnonzero(table["sub"] == s)] = h
    return out


def p_count(null, observed):
    return (np.sum(null >= observed) + 1) / (len(null) + 1)


# --- Accuracy per channel -------------------------------------------------------------------------
def _accuracy(job):
    """Hga ~ Accuracy per channel and time point 0 to 400 ms after DT, gamma GLM with log link.

    With one binary predictor the fit has a closed form: the coefficient is the log of the ratio of the
    two means, the dispersion is Pearson's. Returns the coefficient and p for the observed labels (row 0)
    and for n shuffles, (1 + n, channel, time), corrected over time per channel (Benjamini-Hochberg)."""
    sub, seed, n = job
    X, b = G["data"][sub]["X"], G["beh"][sub]
    tr = trials(sub, errors=True)
    acc = b.correct.to_numpy(float)[tr]
    w = (m.MOVE_T >= 0) & (m.MOVE_T < 0.4)
    h = m.to64(m.epochs(X, b.dt.to_numpy()[tr], *m.MOVE_EPOCH, tr))[:, :, w]
    rng = np.random.default_rng([seed, int(sub[4:])])
    L = np.stack([acc] + [rng.permutation(acc) for _ in range(n)])
    f = h.transpose(1, 0, 2).reshape(len(tr), -1)
    b1, _, p = glm2(L @ np.ones_like(f), L @ f, L @ f**2, (1 - L) @ np.ones_like(f), (1 - L) @ f, (1 - L) @ f**2)
    q = st.false_discovery_control(p.reshape(len(L), len(X), -1), axis=2)
    return b1.reshape(q.shape), q, int((acc == 0).sum()), len(tr)


def glm2(n1, s1, ss1, n0, s0, ss0):
    """Gamma GLM, log link, one binary predictor, from counts, sums and sums of squares. Wald z, as statsmodels."""
    m1, m0 = s1 / n1, s0 / n0
    chi = ss1 / m1**2 - n1 + ss0 / m0**2 - n0
    b = np.log(m1 / m0)
    se = np.sqrt(chi / (n1 + n0 - 2) * (1 / n1 + 1 / n0))
    return b, se, 2 * st.norm.sf(np.abs(b / se))


def accuracy(table, seed, n=m.N_PERM):
    """Per channel of table, whether it is higher for correct (or error) trials: one corrected time point
    (reading a) or a run of five (reading b), observed and under each shuffle."""
    subs = [s for s in m.SUBS if s in set(table["sub"])]
    out = {(k, r): np.zeros((n + 1, len(table)), bool) for k in ("correct", "error") for r in "ab"}
    rows = {}
    for s, (b, q, ne, nt) in zip(subs, pmap(_accuracy, [(s, seed, n) for s in subs])):
        at = np.flatnonzero(table["sub"] == s)
        rows[s] = (ne, nt)
        for k, sig in (("correct", (q < 0.05) & (b > 0)), ("error", (q < 0.05) & (b < 0))):
            out[k, "a"][:, at] = sig.any(2)
            out[k, "b"][:, at] = np.lib.stride_tricks.sliding_window_view(sig, 5, axis=2).all(3).any(2)
    return out, rows


# --- Velocity ---------------------------------------------------------------------------------------
def align(length, click):
    """For each trial, the velocity row it belongs to, when a file has more rows than the trial table.

    Rows stay in order; the pairing that minimises the summed difference between the row's length and the
    trial's click time (each at most 1 s) is found by dynamic programming."""
    n, N = len(click), len(length)
    d = np.minimum(np.abs(click[:, None] - length[None]), 1)
    C = np.full((n + 1, N + 1), np.inf)
    C[0] = 0
    take = np.zeros((n + 1, N + 1), bool)
    for i in range(1, n + 1):
        for j in range(i, N + 1):
            a, b = C[i - 1, j - 1] + d[i - 1, j - 1], C[i, j - 1]
            C[i, j], take[i, j] = (a, True) if a <= b else (b, False)
    i, j, out = n, N, []
    while i:
        if take[i, j]:
            out.append(j - 1)
            i -= 1
        j -= 1
    return np.array(out[::-1])


def load_velocity(sub):
    """Mouse speed, one row per trial at 60 Hz from the stimulus to the click: (values, row per trial)."""
    v = pd.read_csv(io.BytesIO(m.get_bytes(G["files"][m.vel_path(sub)]["urls"][0]))).to_numpy(float)
    click = G["beh"][sub].click.to_numpy()
    length = (~np.isnan(v)).sum(1) / 60
    row = np.arange(len(click)) if len(v) == len(click) else align(length, click)
    return dict(v=v, length=length, row=row)


def velocity64(sub, tr, kind, by_row=False):
    """Velocity at 64 Hz as the code makes it (04a): first 2 s after the stimulus, gaps and times after the
    click set to 0, aligned to the stimulus or to DT, z-scored over the trials `tr`."""
    d = G["vel"][sub]
    v = np.nan_to_num(d["v"][(np.arange(len(d["row"])) if by_row else d["row"])[tr], :120])
    v = resample(v, 128, axis=1)
    if kind == "move":
        out = np.zeros((len(tr), 64))
        for k, dt in enumerate(G["beh"][sub].dt.to_numpy()[tr]):
            i = np.arange(64) + int(dt * 64) - 32
            ok = (i >= 0) & (i < 128)
            out[k, ok] = v[k, i[ok]]
        v = out
    sd = v.std(0)
    return (v - v.mean(0)) / np.where(sd > 0, sd, 1)


# --- Region models (Method H) -----------------------------------------------------------------------
def region_curve(spec):
    """One region model per time point.

    spec: channels [(participant, channel)], preds (names of trial variables; 'coh' is z-scored per
    participant; 'vel' is the speed at the time point; 'a:b' is a product), kind 'stim' or 'move',
    errors, keep (arguments of metardk.keep), subs, by_row (velocity by row number), wide (every sample from
    0.2 s after the stimulus, or after the start of the movement window, as 04a).
    Returns coefficients and Wald p per time point and predictor."""
    kind, preds = spec["kind"], spec["preds"]
    Y, base, vel, ch, so, used = [], [], [], [], [], []
    k = 0
    for s in m.SUBS:
        names = [c for p, c in spec["channels"] if p == s]
        if not names or s not in spec.get("subs", m.SUBS):
            continue
        tr = trials(s, errors=spec.get("errors", False), **spec.get("keep", {}))
        if len(tr) <= 10:
            continue
        b = G["beh"][s]
        dt = b.dt.to_numpy()[tr]
        X = signal(s, names)
        e = m.epochs(X, 0 * dt, *m.STIM_EPOCH, tr) if kind == "stim" else m.epochs(X, dt, *m.MOVE_EPOCH, tr)
        h = m.to64(e)
        x = {p: b[p].to_numpy(float)[tr] for p in ("dt", "conf", "correct", "coh")}
        x["coh"] = st.zscore(x["coh"])
        v = velocity64(s, tr, kind, spec.get("by_row", False)) if "vel" in preds else None
        used.append((s, len(names), len(tr)))
        for j in range(len(names)):
            Y.append(h[j])
            base.append(np.column_stack([x[p] for p in ("dt", "conf", "correct", "coh")]))
            vel.append(v)
            ch += [k] * len(tr)
            so.append(s)
            k += 1
    if k < 2:
        return None
    Y, base, ch = np.concatenate(Y), np.concatenate(base), np.array(ch)
    V = np.concatenate(vel) if "vel" in preds else None
    idx = m.fdr_window(kind)
    if spec.get("wide"):
        idx = np.arange(44, 160) if kind == "stim" else np.arange(6, 64)
    col = dict(dt=0, conf=1, correct=2, coh=3)
    B, P = [], []
    for i in idx:
        def get(p):
            return V[:, i - 32 if kind == "stim" else i] if p == "vel" else base[:, col[p]]
        D = np.column_stack([np.prod([get(q) for q in p.split(":")], axis=0) for p in preds])
        b_, _, p_ = m.gamma_glmm(Y[:, i], D, ch, so)
        B.append(b_)
        P.append(p_)
    T = (m.STIM_T if kind == "stim" else m.MOVE_T)[idx]
    return dict(T=T, idx=idx, b=np.array(B), p=np.array(P), n_ch=k, used=used, n=len(Y))


def effect(r, sign, j=0, window=None):
    """What a curve shows: corrected points with the expected sign, when, and the peak (Method H)."""
    if r is None:
        return dict(n_ch=1, sig=False, skipped=True)
    at = np.isin(r["idx"], window) if window is not None else np.ones(len(r["idx"]), bool)
    b, p, T = r["b"][at, j] * sign, r["p"][at, j], r["T"][at]
    q = m.bh(p)
    s = (q < 0.05) & (b > 0)
    run = best = 0
    for x in s:
        run = run + 1 if x else 0
        best = max(best, run)
    k = int(np.argmax(b))
    return dict(n_ch=r["n_ch"], n_sub=len(r["used"]), n_obs=r["n"], sig=bool(s.any()), points=int(s.sum()), run=best,
                first_ms=1000 * T[s][0] if s.any() else np.nan, last_ms=1000 * T[s][-1] if s.any() else np.nan,
                peak_ms=1000 * T[k], peak_coef=sign * b[k], peak_q=q[k], min_q=q.min(),
                opposite=int(((q < 0.05) & (b < 0)).sum()), failed=int((~np.isfinite(p)).sum()), skipped=False)


def channels_of(table, filing="roi"):
    """{region: [(participant, channel)]}. filing 'roi' moves hand-checked channels to the insula."""
    return {r: list(table.loc[table[filing] == r, ["sub", "ch"]].itertuples(index=False, name=None)) for r in m.ROIS}


def window_mean(spec, lo, hi):
    """Rows for a model of HGA averaged over samples lo to hi (SI_r1): participant, channel, hga, dt, conf."""
    rows = []
    for s in m.SUBS:
        names = [c for p, c in spec["channels"] if p == s]
        if not names or s not in CONF_SUBS:
            continue
        tr = trials(s)
        b = G["beh"][s]
        dt = b.dt.to_numpy()[tr]
        X = signal(s, names)
        e = m.epochs(X, 0 * dt, *m.STIM_EPOCH, tr) if spec["kind"] == "stim" else m.epochs(X, dt, *m.MOVE_EPOCH, tr)
        h = resample(np.asarray(e, float), e.shape[2] // 8, axis=2)[:, :, lo:hi].mean(2)
        for j, c in enumerate(names):
            rows.append(pd.DataFrame(dict(sub=s, ch=f"{s} {c}", hga=h[j], dt=dt, conf=b.conf.to_numpy()[tr])))
    return pd.concat(rows, ignore_index=True)


# --- Changes of mind (Methods, Changes of Mind; 03c) ------------------------------------------------
def com_counts():
    return pd.DataFrame([dict(sub=s, com=len(trials(s, 1, True)), com_correct=len(trials(s, 1)),
                              no_com_correct=len(trials(s))) for s in m.SUBS]).set_index("sub")


def _com(job):
    """Sums per channel of a participant at 64 Hz around the movement: CoM trials at CoM onset, trials
    without CoM at CoM-like times, and trials without CoM at DT."""
    sub, names, seed, draws, kde = job
    b = G["beh"][sub]
    X = signal(sub, names)
    left = G["data"][sub]["left"]
    tc, tn = trials(sub, 1, True), trials(sub)
    times = b.com_rel.to_numpy()[trials(sub, 1)]
    rng = np.random.default_rng([seed, int(sub[4:])])
    if kde:
        k = st.gaussian_kde(times)
        sd = np.sqrt(k.covariance[0, 0])

        def draw(n):
            return rng.choice(times, n) + sd * rng.standard_normal(n)
    else:
        def draw(n):
            return rng.normal(times.mean(), times.std(), n)

    def sums(e):
        h = m.to64(e)
        ok = np.isfinite(h[0, :, 0])
        h = h[:, ok]
        return np.stack([np.full((len(h), 64), ok.sum(), float), h.sum(1), (h**2).sum(1)]), int((~ok).sum())

    a, lost = sums(m.epochs(X, np.maximum(b.com_rel.to_numpy()[tc], 0), *m.MOVE_EPOCH, tc))
    c, _ = sums(m.epochs(X, b.dt.to_numpy()[tn], *m.MOVE_EPOCH, tn))
    d, fixed = 0, 0
    for _ in range(draws):
        t = draw(len(tn))
        while (t <= 0).any():
            t[t <= 0] = draw(int((t <= 0).sum()))
        late = left[tn] - t < 0.5          # a window past the end of the recording: 0.6 s, as the code
        fixed += int(late.sum())
        t[late] = 0.6
        d = d + sums(m.epochs(X, t, *m.MOVE_EPOCH, tn))[0]
    return dict(sub=sub, names=names, com=a, like=d, move=c, n_com=len(tc), lost=lost, n=len(tn),
                fixed=fixed / (draws * len(tn)))


def com_sums(table, subs, seed, draws=N_DRAWS, kde=False):
    jobs = [(s, list(table.ch[table["sub"] == s]), seed, draws, kde) for s in subs if (table["sub"] == s).any()]
    return pmap(_com, jobs)


def com_region(sums, channels):
    """The two comparisons for a set of channels."""
    tot = {k: 0 for k in ("com", "like", "move")}
    n, rows = 0, []
    for r in sums:
        at = [i for i, c in enumerate(r["names"]) if (r["sub"], c) in channels]
        if at:
            n += len(at)
            rows.append((r["sub"], len(at), r["n_com"] - r["lost"]))
            for k in tot:
                tot[k] = tot[k] + r[k][:, at].sum(1)
    if not n:
        return None
    w = m.fdr_window("move")
    out = dict(n_ch=n, rows=rows, T=m.MOVE_T)
    for k in tot:
        N, S, SS = tot[k]
        out["mean_" + k], out["sem_" + k] = S / N, np.sqrt((SS / N - (S / N) ** 2) / N)
    for k in ("like", "move"):
        b, _, p = glm2(*tot["com"], *tot[k])
        q = np.ones(64)
        q[w] = m.bh(p[w])
        out["b_" + k], out["q_" + k] = b, q
    before = (m.MOVE_T >= -0.4) & (m.MOVE_T <= 0)
    for k in tot:
        out["slope_" + k] = np.polyfit(m.MOVE_T[before], out["mean_" + k][before], 1)[0]
    pre = w[m.MOVE_T[w] < 0]
    out["c1"] = bool((out["q_like"][pre] < 0.05).any() and out["slope_com"] > 0)
    out["c2i"] = not (out["q_move"][pre] < 0.05).any()
    out["c2ii"] = bool(out["slope_com"] > 0 and out["slope_move"] > 0)
    return out
E
cat > $TMPDIR/w/dev.py <<'E'
import sys,os,pickle,time,warnings;sys.path.insert(0,'entries/goueytes-2025')
import metardk as m,regions as R,numpy as np,pandas as pd,scipy.stats as st
warnings.simplefilter('ignore');W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
for s in m.SUBS: D[s]['X']=np.load(W+f'X_{s}.npy',mmap_mode='r')
R.setup(F,B,D)
E
cat > $TMPDIR/w/a1.py <<'E'
from dev import *
if 1:
    t=time.time();C=R.channel_table();C.to_pickle(W+'C.pkl');print('table',time.time()-t,len(C))
    I=C[C.inside&(C.p_a_main<.05)].reset_index(drop=True);ea=R.is_ea(I);print(len(I),ea.sum(),'pear',R.is_ea(I,pearson=True).sum())
    for k,ob in(('ea_window',ea.sum()),('ea_fixed',ea.sum())):
        t=time.time();h=R.permute(I,k,m.seed('ea-candidate-channels'));n=h.sum(1);print(k,ob,n.mean(),np.percentile(n,[2.5,97.5]),n.max(),'p',R.p_count(n,ob),time.time()-t)
    for w in('pre','post'):
        cf=R.is_conf(I,w);h=R.permute(I,w,m.seed('confidence-channels-outside-ea'));a=h[:,ea].sum(1);al=h.sum(1)
        print(w,'EA',(cf&ea).sum(),I.roi[cf&ea].value_counts().to_dict(),'p(a)',R.p_count(a,(cf&ea).sum()),a.mean(),a.max(),'p(b)',R.p_count(al,(cf&ea).sum()),al.mean(),'all',cf.sum(),R.p_count(al,cf.sum()),'nonEA',(cf&~ea).sum(),I.roi[cf&~ea].value_counts().to_dict(),R.p_count(h[:,~ea].sum(1),(cf&~ea).sum()))
        q=I[cf&ea];x,y=q['rc_'+w].abs(),q['rd_'+w].abs();print('  strength',x.mean(),y.mean(),st.ttest_ind(x,y,alternative='greater'))
    e=I[ea];print('S14 sig',(e.p14<.05).sum(),e[e.p14<.05][['sub','ch','roi','r14','p14']].to_string(),e.r14.describe())
    O=C[C.outside&(C.p_a_main<.05)].reset_index(drop=True);oe=R.is_ea(O);oc=R.is_conf(O,'post')
    for k in('ea_window','ea_fixed','post'):
        n=R.permute(O,k,m.seed('channels-outside-rois')).sum(1);ob=oc.sum() if k=='post' else oe.sum();print('outside',len(O),k,ob,n.mean(),n.max(),R.p_count(n,ob))
    t=time.time();A,rows=R.accuracy(I,m.seed('channels-higher-for-correct'));print('acc',time.time()-t)
    for k,v in A.items(): n=v.sum(1);print(k,n[0],n[1:].mean(),R.p_count(n[1:],n[0]),I.roi[v[0]].value_counts().to_dict())
    print(rows)
E
cd $TMPDIR/w && time v/bin/python a1.py
```

```
Exit code 1
table 2.517014265060425 805
103 41 pear 35
Traceback (most recent call last):
  File "/tmp/claude-1001/w/a1.py", line 6, in <module>
    t=time.time();h=R.permute(I,k,m.seed('ea-candidate-channels'));n=h.sum(1);print(k,ob,n.mean(),np.percentile(n,[2.5,97.5]),n.max(),'p',R.p_count(n,ob),time.time()-t)
                    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/goueytes-2025/regions.py", line 148, in permute
    out[:, np.flatnonzero(table["sub"] == s)] = h
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: shape mismatch: value array of shape (1000,47) could not be broadcast to indexing result of shape (1000,18)

real	0m7.819s
user	0m19.983s
sys	0m4.486s
```

**Agent calls Bash**

```bash
cd entries/goueytes-2025 && python3 - <<'E'
p='regions.py';s=open(p).read()
s=s.replace('''    sub, kind, seed, n = job
    X, b = G["data"][sub]["X"], G["beh"][sub]''','''    sub, names, kind, seed, n = job
    X, b = signal(sub, names), G["beh"][sub]''')
s=s.replace('pmap(_permute, [(s, kind, seed, n) for s in subs])','pmap(_permute, [(s, list(table.ch[table["sub"] == s]), kind, seed, n) for s in subs])')
s=s.replace('''    for s, h in zip(subs, pmap(_permute''','''    for s, h in zip(subs, pmap(_permute''')
s=s.replace('''    sub, seed, n = job
    X, b = G["data"][sub]["X"], G["beh"][sub]
    tr = trials(sub, errors=True)''','''    sub, names, seed, n = job
    X, b = signal(sub, names), G["beh"][sub]
    tr = trials(sub, errors=True)''')
s=s.replace('pmap(_accuracy, [(s, seed, n) for s in subs])','pmap(_accuracy, [(s, list(table.ch[table["sub"] == s]), seed, n) for s in subs])')
open(p,'w').write(s)
E
cd $TMPDIR/w && time v/bin/python a1.py
```

```
table 2.812755823135376 805
103 41 pear 35
ea_window 41 36.357 [29. 45.] 51 p 0.14585414585414586 0.562891960144043
ea_fixed 41 2.571 [0. 7.] 11 p 0.000999000999000999 0.44132375717163086
pre EA 9 {'Insula': 4, 'pSMA': 2, 'Visual': 1, 'Parietal': 1, 'OFC': 1} p(a) 0.000999000999000999 0.74 6 p(b) 0.000999000999000999 1.947 all 19 0.000999000999000999 nonEA 10 {'Insula': 5, 'OFC': 3, 'dlPFC': 1, 'Parietal': 1} 0.000999000999000999
  strength 0.2635838893874525 0.20647985715206088 TtestResult(statistic=np.float64(1.0673004404227193), pvalue=np.float64(0.15083814985225513), df=np.float64(16.0))
post EA 11 {'Insula': 7, 'OFC': 2, 'Visual': 2} p(a) 0.000999000999000999 0.783 6 p(b) 0.000999000999000999 1.988 all 16 0.000999000999000999 nonEA 5 {'Insula': 3, 'OFC': 2} 0.015984015984015984
  strength 0.29397194044000446 0.18938825358734668 TtestResult(statistic=np.float64(2.712283011888362), pvalue=np.float64(0.0067061700109977045), df=np.float64(20.0))
S14 sig 0 Empty DataFrame
Columns: [sub, ch, roi, r14, p14]
Index: [] count    41.000000
mean     -0.108274
std       0.094936
min      -0.337324
25%      -0.165869
50%      -0.097531
75%      -0.045169
max       0.112703
Name: r14, dtype: float64
outside 66 ea_window 30 27.466 42 0.2647352647352647
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Analysis; sed -n 455,560p func.py | cut -c1-400; python3 - <<'E'
import json
n=json.load(open('00_data_extraction.ipynb'))
for c in n['cells']:
    s=''.join(c['source'])
    if 'permu' in s: print(s[:5000]);print('=======')
E
python3 ../../../nb.py 02a*.ipynb | cut -c1-260 | sed -n '137,200p'; grep -n -i "permut" paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/goueytes-2025 && python3 - <<'E'
p='regions.py';s=open(p).read()
s=s.replace('''    """Which channels of a participant are selected after each shuffle, (shuffle, channel).

    One shuffle serves all channels of a participant, as in the code."""
    sub, names, kind, seed, n = job
    X, b = signal(sub, names), G["beh"][sub]
    tr = trials(sub)
''','''    """Which channels of a participant are selected after each shuffle, (shuffle, channel), and for the
    EA kinds the share of shuffles whose correlation is at least as negative as the observed one.

    One shuffle serves all channels of a participant, as in the code. For 'ea_window' the trials have 2.5 s
    of signal after the stimulus, so that any shuffled DT lies inside the recording (func.py,
    read_sub_data_permu)."""
    sub, names, kind, seed, n = job
    X, b = signal(sub, names), G["beh"][sub]
    tr = trials(sub)
    if kind == "ea_window":
        tr = tr[G["data"][sub]["left"][tr] >= m.DT_MAX]
''')
s=s.replace('''                s = T[i, perm]
                bad = np.isnan(s)         # a shuffled DT past the end of the recording
                s = np.where(bad, np.diagonal(T)[None], s)
''','''                s = T[i, perm]
''')
s=s.replace('''    hit = np.zeros((n, len(X)), bool)
    if kind''','''    hit = np.zeros((n, len(X)), bool)
    own = np.full(len(X), np.nan)
    if kind''')
s=s.replace('''            hit[:, c] = (p < 0.05) & (r < 0)
''','''            hit[:, c] = (p < 0.05) & (r < 0)
            r0 = m.rank_cor(np.diagonal(T), dt)[0]
            own[c] = (np.sum(r <= r0) + 1) / (n + 1)
''')
s=s.replace('''< 0.05)
    return hit
''','''< 0.05)
    return hit, own
''')
s=s.replace('''    """Selected channels per shuffle, (shuffle, row of table)."""''','''    """Selected channels per shuffle, (shuffle, row of table), and each row's own one-sided p."""''')
s=s.replace('''    out = np.zeros((n, len(table)), bool)
    for s, h in zip''','''    out, own = np.zeros((n, len(table)), bool), np.full(len(table), np.nan)
    for s, (h, o) in zip''')
s=s.replace('''        out[:, np.flatnonzero(table["sub"] == s)] = h
    return out
''','''        at = np.flatnonzero(table["sub"] == s)
        out[:, at], own[at] = h, o
    return out, own
''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/a2.py <<'E'
from dev import *
C=pd.read_pickle(W+'C.pkl')
for rd in 'abc':
    for nm,base in(('in',C[C.inside]),('out',C[C.outside])):
        I=base[base[f'p_{rd}_main']<.05].reset_index(drop=True);ea=R.is_ea(I)
        for k in('ea_window','ea_fixed'):
            o=[]
            for d in(0,1000,2000,3000,4000) if nm=='in' else (0,):
                h,own=R.permute(I,k,m.seed('ea-candidate-channels',d));n=h.sum(1);o.append(round(R.p_count(n,ea.sum()),4))
            print(rd,nm,k,len(I),ea.sum(),'null mean',n.mean().round(2),np.percentile(n,[2.5,97.5]),'p',o,'own<.05',(own<.05).sum(),'own&EA',((own<.05)&ea).sum(),I.roi[(own<.05)].value_counts().to_dict())
I=C[C.inside&(C.p_a_main<.05)]
print('observed with left>=2.5:')
n=0
for s in m.SUBS:
    q=I[I['sub']==s]
    if len(q):
        tr=R.trials(s);L=D[s]['left'];t2=tr[L[tr]>=2.5];dt=B[B['sub']==s].dt.to_numpy()[t2];X=R.signal(s,list(q.ch));sl=np.stack([np.diagonal(m.slope_table(X[i:i+1],t2,dt)[0]) for i in range(len(q))]);r,p=m.rank_cor(sl,np.broadcast_to(dt,sl.shape));n+=((p<.05)&(r<0)).sum();print(s,len(tr),len(t2),end=' ')
print(n)
E
cd $TMPDIR/w && v/bin/python a2.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/a3.py <<'E'
from dev import *
C=pd.read_pickle(W+'C.pkl')
base=C[C.inside]
ea={r:base[(base[f'p_{r}_main']<.05)&R.is_ea(base)] for r in 'abc'}
def specs():
    S=[]
    for rd,fil in(('a','roi'),('a','roi_atlas'),('b','roi'),('c','roi_atlas')):
        for roi,ch in R.channels_of(ea[rd],fil).items():
            for v in('dt','conf'):
                for k in('stim','move'): S.append((dict(channels=ch,preds=[v],kind=k,subs=m.SUBS if v=='dt' else R.CONF_SUBS),(rd,fil,roi,v,k)))
    return S
S=specs();t=time.time();r=R.pmap(R.region_curve,[s for s,_ in S]);print(len(S),time.time()-t)
rows=[dict(zip(('read','filing','roi','var','kind'),k),**R.effect(x,-1 if k[3]=='dt' else 1)) for (_,k),x in zip(S,r)]
d=pd.DataFrame(rows);pd.set_option('display.width',250);pd.set_option('display.max_rows',500);pd.set_option('display.max_columns',50)
print(d.drop(columns=['skipped','n_obs']).round(3).to_string())
E
cd $TMPDIR/w && v/bin/python a3.py
```

```
a in ea_window 103 41 null mean 35.91 [28. 44.] p [np.float64(0.1199), np.float64(0.0859), np.float64(0.1309), np.float64(0.1289), np.float64(0.1259)] own<.05 12 own&EA 11 {'Insula': 4, 'pSMA': 2, 'Visual': 2, 'dlPFC': 1, 'Parietal': 1, 'IFC': 1, 'OFC': 1}
a in ea_fixed 103 41 null mean 2.56 [0. 7.] p [np.float64(0.001), np.float64(0.001), np.float64(0.001), np.float64(0.001), np.float64(0.001)] own<.05 51 own&EA 41 {'Insula': 19, 'Visual': 9, 'OFC': 7, 'pSMA': 7, 'Parietal': 4, 'IFC': 3, 'dlPFC': 2}
a out ea_window 66 30 null mean 27.63 [21. 34.] p [np.float64(0.2887)] own<.05 7 own&EA 6 {}
a out ea_fixed 66 30 null mean 1.58 [0. 5.] p [np.float64(0.001)] own<.05 36 own&EA 30 {}
b in ea_window 112 41 null mean 37.36 [29. 45.] p [np.float64(0.2038), np.float64(0.1848), np.float64(0.2288), np.float64(0.2308), np.float64(0.2158)] own<.05 12 own&EA 11 {'Insula': 4, 'pSMA': 3, 'dlPFC': 1, 'Parietal': 1, 'IFC': 1, 'OFC': 1, 'Visual': 1}
b in ea_fixed 112 41 null mean 2.76 [0. 7.] p [np.float64(0.001), np.float64(0.001), np.float64(0.001), np.float64(0.001), np.float64(0.001)] own<.05 51 own&EA 41 {'Insula': 19, 'pSMA': 8, 'Visual': 7, 'OFC': 6, 'Parietal': 5, 'IFC': 3, 'dlPFC': 3}
b out ea_window 89 35 null mean 30.17 [23. 37.] p [np.float64(0.1369)] own<.05 8 own&EA 8 {}
b out ea_fixed 89 35 null mean 2.2 [0. 6.] p [np.float64(0.001)] own<.05 44 own&EA 35 {}
c in ea_window 102 41 null mean 36.17 [28. 44.] p [np.float64(0.1339), np.float64(0.1159), np.float64(0.1409), np.float64(0.1389), np.float64(0.1349)] own<.05 12 own&EA 11 {'Insula': 4, 'pSMA': 2, 'Visual': 2, 'dlPFC': 1, 'Parietal': 1, 'IFC': 1, 'OFC': 1}
c in ea_fixed 102 41 null mean 2.52 [0. 6.] p [np.float64(0.001), np.float64(0.001), np.float64(0.001), np.float64(0.001), np.float64(0.001)] own<.05 50 own&EA 41 {'Insula': 19, 'Visual': 9, 'pSMA': 7, 'OFC': 6, 'Parietal': 4, 'IFC': 3, 'dlPFC': 2}
c out ea_window 69 32 null mean 29.38 [23. 36.] p [np.float64(0.2747)] own<.05 7 own&EA 6 {}
c out ea_fixed 69 32 nul
[... 3 more lines not kept]
```

```
112 45.22780466079712
    read     filing       roi   var  kind  n_ch  n_sub    sig  points   run  first_ms  last_ms  peak_ms  peak_coef  peak_q  min_q  opposite  failed
0      a        roi    Visual    dt  stim     8    2.0  False     0.0   0.0       NaN      NaN  453.125     -0.030   0.420  0.342       0.0     0.0
1      a        roi    Visual    dt  move     8    2.0   True    33.0  32.0  -203.125  375.000  218.750     -0.086   0.000  0.000       1.0     0.0
2      a        roi    Visual  conf  stim     2    1.0  False     0.0   0.0       NaN      NaN  843.750      0.314   0.600  0.600       0.0     0.0
3      a        roi    Visual  conf  move     2    1.0   True    22.0  11.0  -265.625  265.625   62.500      0.538   0.005  0.005       0.0     0.0
4      a        roi  Parietal    dt  stim     4    3.0  False     0.0   0.0       NaN      NaN  281.250     -0.050   0.201  0.194       0.0     0.0
5      a        roi  Parietal    dt  move     4    3.0   True    26.0  26.0  -281.250  109.375 -187.500     -0.121   0.000  0.000       0.0     0.0
6      a        roi  Parietal  conf  stim     4    3.0  False     0.0   0.0       NaN      NaN  390.625      0.267   0.078  0.078       0.0     0.0
7      a        roi  Parietal  conf  move     4    3.0   True     6.0   6.0  -265.625 -187.500 -234.375      0.413   0.001  0.001       0.0     0.0
8      a        roi      pSMA    dt  stim     7    3.0   True    17.0  15.0   390.625  953.125  531.250     -0.071   0.000  0.000       0.0     0.0
9      a        roi      pSMA    dt  move     7    3.0   True    34.0  30.0  -343.750  375.000 -140.625     -0.083   0.000  0.000       0.0     0.0
10     a        roi      pSMA  conf  stim     4    2.0  False     0.0   0.0       NaN      NaN  234.375      0.114   0.572  0.300       0.0     0.0
11     a        roi      pSMA  conf  move     4    2.0   True    12.0  12.0  -296.875 -125.000 -265.625      0.256   0.002  0.002       0.0     0.0
12     a        roi     dlPFC    dt  stim     1    NaN
[... 100 more lines not kept]
```

**Agent**

The region models take 45 s for 112 curves, and nearly all the paper's latencies come back. Next are the remaining neural analyses, split into two scripts run in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/a4.py <<'E'
from dev import *
R.WORKERS=2
C=pd.read_pickle(W+'C.pkl');base=C[C.inside];ea=base[(base.p_a_main<.05)&R.is_ea(base)]
pd.set_option('display.width',250);pd.set_option('display.max_rows',500);pd.set_option('display.max_columns',50)
t=time.time();R.G['vel']=dict(zip(m.SUBS,R.pmap(R.load_velocity,m.SUBS)));print('vel',time.time()-t)
S=[];K=[]
def add(key,**s): S.append(s);K.append(key)
for fil in('roi','roi_atlas'):
    for roi,ch in R.channels_of(ea,fil).items():
        if fil=='roi_atlas' and roi not in('IFC','Insula'): continue
        for v in('dt','conf'):
            sb=m.SUBS if v=='dt' else R.CONF_SUBS
            for k in('stim','move'):
                add(('vel',fil,roi,v,k),channels=ch,preds=[v,'vel',v+':vel'],kind=k,subs=sb,wide=True)
                if fil=='roi' : add(('velrow',fil,roi,v,k),channels=ch,preds=[v,'vel',v+':vel'],kind=k,subs=sb,by_row=True)
        if roi in('pSMA','IFC','Insula'):
            for k in('stim','move'): add(('coh',fil,roi,'dt',k),channels=ch,preds=['dt','coh','dt:coh'],kind=k)
t=time.time();r=R.pmap(R.region_curve,S);print(len(S),time.time()-t)
rows=[]
for k,s,x in zip(K,S,r):
    sg=-1 if k[3]=='dt' else 1
    for lab,w in((('B',m.fdr_window(k[4])),('wide',None)) if k[0]=='vel' else (('B',None),)):
        e=R.effect(x,sg,0,w)
        if e.get('skipped'): continue
        y={f'{n}{q}':R.effect(x,g,j,w)['points'] for j,n in((1,'cov'),(2,'inter')) for g,q in((1,'+'),(-1,'-'))}
        rows.append(dict(zip(('an','filing','roi','var','kind'),k),win=lab,**{a:e[a] for a in('n_ch','points','run','first_ms','last_ms','peak_ms','peak_coef','min_q','opposite','failed')},**y))
print(pd.DataFrame(rows).round(3).to_string())
E
cat > $TMPDIR/w/a5.py <<'E'
from dev import *
R.WORKERS=2
C=pd.read_pickle(W+'C.pkl');base=C[C.inside];ea=base[(base.p_a_main<.05)&R.is_ea(base)];I=base[base.p_a_main<.05].reset_index(drop=True)
pd.set_option('display.width',250);pd.set_option('display.max_rows',500);pd.set_option('display.max_columns',50)
S=[];K=[]
def add(key,**s): S.append(s);K.append(key)
e_err=base[(base.p_a_main<.05)&R.is_ea(base,'errors')];e_6=base[(base.p_a_dt6<.05)&R.is_ea(base,'dt6')];print('EA',len(ea),'errors',len(e_err),'overlap',len(set(ea.index)&set(e_err.index)),'dt6',len(e_6),len(set(ea.index)&set(e_6.index)))
nr=base[(base.p_a_norule<.05)&R.is_ea(base,'norule')];print('norule',len(nr),nr.roi.value_counts().to_dict())
for nm,tb,kw in(('errors',e_err,dict(errors=True)),('dt6',e_6,dict(keep=dict(dt_max=6.))),('norule',nr,dict(keep=dict(conf_rule=False)))):
    for roi,ch in R.channels_of(tb,'roi').items():
        for v in('dt','conf'):
            for k in('stim','move'): add((nm,roi,v,k),channels=ch,preds=[v],kind=k,subs=m.SUBS if v=='dt' else R.CONF_SUBS,**kw)
for roi,ch in R.channels_of(I,'roi').items():
    for k in('stim','move'): add(('acc',roi,'correct',k),channels=ch,preds=['correct'],kind=k,errors=True)
t=time.time();r=R.pmap(R.region_curve,S);print(len(S),time.time()-t)
rows=[dict(zip(('an','roi','var','kind'),k),**R.effect(x,-1 if k[2]=='dt' else 1)) for k,x in zip(K,r)]
print(pd.DataFrame(rows).drop(columns=['skipped','n_obs','n_sub']).round(3).to_string())
E
cat > $TMPDIR/w/a6.py <<'E'
from dev import *
R.WORKERS=2
C=pd.read_pickle(W+'C.pkl');base=C[C.inside];ea=base[(base.p_a_main<.05)&R.is_ea(base)];I=base[base.p_a_main<.05].reset_index(drop=True)
cc=R.com_counts();print(cc.T.to_string());subs=list(cc.index[cc.com_correct>=10]);print(len(subs),(cc.com>=10).sum(),(cc.com>10).sum())
t=time.time();s=R.com_sums(I,subs,m.seed('fig6c-roi-com'));print('com',time.time()-t);print([(x['sub'],x['n_com'],x['lost'],x['n'],round(x['fixed'],3)) for x in s])
for nm,tb in(('resp',I),('EA',ea)):
    for roi,ch in R.channels_of(tb,'roi').items():
        o=R.com_region(s,set(ch))
        if o is None: print(nm,roi,'none');continue
        sg=o['q_like']<.05;T=o['T']*1000;sm=o['q_move']<.05
        print(nm,roi,o['n_ch'],sum(a*b for _,a,b in o['rows']),'C1',o['c1'],'pre sig',(sg&(T<0)).sum(),'post',(sg&(T>=0)).sum(),'sign',np.sign(o['b_like'][sg]).sum(),'maxb',np.round(o['b_like'][m.fdr_window('move')][np.argmax(abs(o['b_like'][m.fdr_window('move')]))],3),'slopes',[round(o['slope_'+k],3) for k in('com','like','move')],'C2i',o['c2i'],(sm&(T<0)).sum(),'C2ii',o['c2ii'],'minq',o['q_like'].min().round(4))
E
cd $TMPDIR/w && (v/bin/python a4.py > a4.out 2>&1 & v/bin/python a5.py > a5.out 2>&1 & wait); v/bin/python a6.py; cat a4.out a5.out
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/b37jk2os4.txt

Preview (first 2KB):
sub             sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-12  sub-13  sub-14  sub-16  sub-17  sub-18  sub-19  sub-20  sub-21  sub-22  sub-23
com                 11      10      12      23       2      13      21      54       6      13      36      25       0       8       1      20       5      20      27      26      19
com_correct          6       9       8      15       1      12      17      38       3       7      27      19       0       6       1      15       3      16      15      14      16
no_com_correct     179      76     161     176      61      61     174     140     136     108     130      63      10     101      37     115      34     115     148     178     132
11 15 14
com 0.6388342380523682
[('sub-04', 23, 0, 176, 0.018), ('sub-06', 13, 0, 61, 0.008), ('sub-07', 21, 0, 174, 0.001), ('sub-08', 54, 0, 140, 0.002), ('sub-12', 36, 0, 130, 0.03), ('sub-13', 25, 0, 63, 0.077), ('sub-18', 20, 0, 115, 0.013), ('sub-20', 20, 0, 115, 0.145), ('sub-21', 27, 0, 148, 0.137), ('sub-22', 26, 0, 178, 0.008), ('sub-23', 19, 0, 132, 0.012)]
resp Visual 14 378 C1 False pre sig 0 post 0 sign 0.0 maxb 0.032 slopes [np.float64(0.062), np.float64(-0.028), np.float64(0.118)] C2i True 0 C2ii True minq 0.3516
resp Parietal 5 154 C1 False pre sig 0 post 6 sign 6.0 maxb 0.055 slopes [np.float64(0.056), np.float64(0.002), np.float64(0.048)] C2i True 0 C2ii True minq 0.0277
resp pSMA 2 50 C1 True pre sig 15 post 5 sign 20.0 maxb 0.113 slopes [np.float64(0.17), np.float64(-0.002), np.float64(0.145)] C2i True 0 C2ii True minq 0.0016
resp dlPFC 4 83 C1 False pre sig 0 post 0 sign 0.0 maxb 0.06 slopes [np.float64(0.036), np.float64(0.006), np.float64(0.148)] C2i True 0 C2ii True minq 0.5908
resp IFC 3 78 C1
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 15,70p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/b37jk2os4.txt
```

```
EA Visual 6 162 C1 False pre sig 0 post 0 sign 0.0 maxb 0.04 slopes [np.float64(0.088), np.float64(-0.038), np.float64(0.203)] C2i False 1 C2ii True minq 0.5877
EA Parietal 3 104 C1 False pre sig 0 post 0 sign 0.0 maxb 0.056 slopes [np.float64(-0.04), np.float64(0.001), np.float64(0.081)] C2i True 0 C2ii False minq 0.1353
EA pSMA 1 25 C1 False pre sig 0 post 0 sign 0.0 maxb 0.089 slopes [np.float64(-0.052), np.float64(-0.036), np.float64(0.136)] C2i True 0 C2ii False minq 0.2494
EA dlPFC none
EA IFC 1 21 C1 False pre sig 0 post 0 sign 0.0 maxb -0.116 slopes [np.float64(-0.198), np.float64(-0.016), np.float64(-0.104)] C2i True 0 C2ii False minq 0.5744
EA OFC 2 49 C1 False pre sig 0 post 0 sign 0.0 maxb 0.093 slopes [np.float64(0.21), np.float64(-0.025), np.float64(0.193)] C2i True 0 C2ii True minq 0.0794
EA Insula 3 61 C1 False pre sig 0 post 4 sign 4.0 maxb 0.092 slopes [np.float64(0.057), np.float64(-0.025), np.float64(0.127)] C2i True 0 C2ii True minq 0.0264
vel 5.886220693588257
74 107.51306128501892
        an     filing       roi   var  kind   win  n_ch  points  run  first_ms   last_ms   peak_ms  peak_coef  min_q  opposite  failed  cov+  cov-  inter+  inter-
0      vel        roi    Visual    dt  stim     B     8       0    0       NaN       NaN   437.500     -0.051  0.739         0       0     0     0       0       0
1      vel        roi    Visual    dt  stim  wide     8       0    0       NaN       NaN   437.500     -0.051  0.337         0       0     3     0       0       0
2   velrow        roi    Visual    dt  stim     B     8       0    0       NaN       NaN   437.500     -0.051  0.739         0       0     0     0       0       0
3      vel        roi    Visual    dt  move     B     8      32   32  -109.375   375.000   203.125     -0.103  0.000         1       0     0     0       1       0
4      vel        roi    Visual    dt  move  wide     8      37   37  -109.375   453.125   203.125     -0.103  0.000         1       0     0     0       1       0
5  
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 71,200p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/b37jk2os4.txt
```

```
46  velrow        roi       IFC  conf  stim     B     2       0    0       NaN       NaN   296.875      0.300  0.242         0       0     0     0       0       0
47     vel        roi       IFC  conf  move     B     2       0    0       NaN       NaN  -281.250      0.294  0.254         0       0     0     0       0       0
48     vel        roi       IFC  conf  move  wide     2       0    0       NaN       NaN  -281.250      0.294  0.288         0       0     0     0       0       0
49  velrow        roi       IFC  conf  move     B     2       0    0       NaN       NaN  -281.250      0.294  0.254         0       0     0     0       0       0
50     coh        roi       IFC    dt  stim     B     3       0    0       NaN       NaN   546.875     -0.043  0.644         0       0     0     0       0       0
51     coh        roi       IFC    dt  move     B     3       0    0       NaN       NaN  -156.250     -0.044  0.804         0       0     0     0       0       0
52     vel        roi       OFC    dt  stim     B     4       0    0       NaN       NaN   718.750     -0.072  0.336         0       0     0     0       0       0
53     vel        roi       OFC    dt  stim  wide     4       0    0       NaN       NaN   718.750     -0.072  0.062         0       0     0     0       0       0
54  velrow        roi       OFC    dt  stim     B     4       0    0       NaN       NaN   718.750     -0.072  0.336         0       0     0     0       0       0
55     vel        roi       OFC    dt  move     B     4       0    0       NaN       NaN   265.625     -0.058  0.161         0       0     0     0       0       0
56     vel        roi       OFC    dt  move  wide     4       0    0       NaN       NaN   265.625     -0.058  0.127         0       0     0     0       0       0
57  velrow        roi       OFC    dt  move     B     4       0    0       NaN       NaN   265.625     -0.058  0.161         0       0     0     0       0       0
58     vel        roi       OFC  conf  stim 
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/a7.py <<'E'
from dev import *
import statsmodels.formula.api as smf, statsmodels.api as sm
R.WORKERS=4
C=pd.read_pickle(W+'C.pkl');base=C[C.inside];ea=base[(base.p_a_main<.05)&R.is_ea(base)]
ch=R.channels_of(ea)
def ctr(d,c): return d[c]-d.groupby('sub')[c].transform('mean')
for roi in('Visual','Parietal','pSMA','OFC','Insula'):
    for k in('move','stim'):
        sp=dict(channels=ch[roi],preds=['conf'],kind=k,subs=R.CONF_SUBS);r=R.region_curve(sp);e=R.effect(r,1)
        q=m.bh(r['p'][:,0]);s=np.flatnonzero(q<.05)
        if len(s)<2: print(roi,k,'no cluster');continue
        lo,hi=r['idx'][s[0]],r['idx'][s[-1]];d=R.window_mean(sp,lo,hi);neg=(d.hga<=0).sum()
        x=np.column_stack([ctr(d,'conf'),ctr(d,'dt'),ctr(d,'conf')*ctr(d,'dt')]);cod=d.ch.factorize()[0];so=d.groupby('ch',sort=False)['sub'].first().to_numpy()
        b,se,p=m.gamma_glmm(d.hga,x,cod,so);print(roi,k,'win',r['T'][s[0]],r['T'][s[-1]],'neg',neg,'conf %.3f p %.2g | dt %.3f p %.2g | inter %.3f p %.2g'%(b[0],p[0],b[1],p[1],b[2],p[2]))
        pk=r['idx'][int(np.argmax(r['b'][:,0]))]
        for nm,dd in(('cluster',d),('peak',R.window_mean(sp,pk,pk+1))):
            for sc in('region','person','channel'):
                dd=dd.copy()
                z=(lambda v:(v-v.mean())/v.std())
                if sc=='region': dd['y'],dd['c']=z(dd.hga),z(dd.conf)
                elif sc=='person': dd['y'],dd['c']=dd.groupby('sub').hga.transform(z),dd.groupby('sub').conf.transform(z)
                else: dd['y'],dd['c']=dd.groupby('ch').hga.transform(z),dd.groupby('sub').conf.transform(z)
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore')
                    if dd['sub'].nunique()>1: f=smf.mixedlm('y~c',dd,groups=dd['sub'],re_formula='1',vc_formula={'ch':'0+C(ch)'}).fit()
                    else: f=smf.mixedlm('y~c',dd,groups=dd['ch']).fit()
                print('   ',nm,sc,round(f.params['c'],3),'se',round(f.bse['c'],3),f.converged)
E
cd $TMPDIR/w; sed -n '77,120p' a5.out; v/bin/python a6.py | sed -n 7,15p & (cd $TMPDIR/w; timeout 300 v/bin/python a7.py); wait
```

```
72  norule       IFC       dt  stim     2  False     0.0   0.0       NaN      NaN  546.875     -0.029   0.980  0.980       0.0     0.0
73  norule       IFC       dt  move     2  False     0.0   0.0       NaN      NaN -328.125     -0.023   0.962  0.962       0.0     0.0
74  norule       IFC     conf  stim     1  False     NaN   NaN       NaN      NaN      NaN        NaN     NaN    NaN       NaN     NaN
75  norule       IFC     conf  move     1  False     NaN   NaN       NaN      NaN      NaN        NaN     NaN    NaN       NaN     NaN
76  norule       OFC       dt  stim     5  False     0.0   0.0       NaN      NaN  734.375     -0.033   0.425  0.425       0.0     0.0
77  norule       OFC       dt  move     5  False     0.0   0.0       NaN      NaN  265.625     -0.033   0.394  0.394       0.0     0.0
78  norule       OFC     conf  stim     5   True    11.0  11.0   656.250  812.500  718.750      0.280   0.006  0.006       1.0     0.0
79  norule       OFC     conf  move     5   True    35.0  33.0  -328.125  312.500  -93.750      0.383   0.000  0.000       0.0     0.0
80  norule    Insula       dt  stim    15   True    33.0  27.0   468.750  984.375  546.875     -0.039   0.000  0.000       0.0     0.0
81  norule    Insula       dt  move    15   True    36.0  36.0  -171.875  375.000  359.375     -0.048   0.000  0.000       7.0     0.0
82  norule    Insula     conf  stim    14   True     5.0   3.0   687.500  984.375  984.375      0.132   0.002  0.002       0.0     0.0
83  norule    Insula     conf  move    14   True    30.0  16.0  -125.000  375.000  359.375      0.145   0.000  0.000       0.0     0.0
84     acc    Visual  correct  stim    17  False     0.0   0.0       NaN      NaN  421.875      0.009   0.379  0.000      27.0     0.0
85     acc    Visual  correct  move    17  False     0.0   0.0       NaN      NaN  265.625      0.008   0.532  0.000      11.0     0.0
86     acc  Parietal  correct  stim     7  False     0.0   0.0       NaN      NaN  343.750      0.029   0.619 
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/^C=pd.read_pickle(W+'C.pkl');base=C\[C.inside\]/CT=pd.read_pickle(W+'C.pkl');base=CT[CT.inside]/" a7.py
cat > a8.py <<'E'
from dev import *
R.WORKERS=2
C=pd.read_pickle(W+'C.pkl');base=C[C.inside];ea=base[(base.p_a_main<.05)&R.is_ea(base)];I=base[base.p_a_main<.05].reset_index(drop=True)
cc=R.com_counts();A=list(cc.index[cc.com_correct>=10]);A2=list(cc.index[cc.com>=10])
for nm,subs,d,kw in [('main',A,x,{}) for x in(0,1000,2000,3000,4000)]+[('allcom',A2,0,{}),('kde',A,0,dict(draws=100,kde=True))]:
    s=R.com_sums(I,subs,m.seed('fig6c-roi-com',d),**kw)
    out=[]
    for roi,ch in R.channels_of(I).items():
        o=R.com_region(s,set(ch))
        if o: out.append((roi,int(o['c1']),int(o['c2i']),int(o['c2ii']),round(o['q_like'].min(),3)))
    print(nm,d,len(subs),out)
    for fil in('roi','roi_atlas'):
        print('   EA',fil,[(roi,o['n_ch'],int((o['q_like']<.05).sum()),round(o['q_like'].min(),4)) for roi,ch in R.channels_of(ea,fil).items() if (o:=R.com_region(s,set(ch)))])
E
(v/bin/python a8.py > a8.out 2>&1 & sed -i 's/R.WORKERS=4/R.WORKERS=2/' a7.py; v/bin/python a7.py; wait); cat a8.out
```

```
Visual move win -0.265625 0.265625 neg 0 conf 0.232 p 0.00022 | dt -0.034 p 4.2e-05 | inter -0.131 p 0.24
    cluster region 0.29 se 0.05 True
    cluster person 0.29 se 0.05 True
    cluster channel 0.293 se 0.051 True
    peak region 0.198 se 0.052 True
    peak person 0.198 se 0.052 True
    peak channel 0.2 se 0.052 True
Visual stim no cluster
Parietal move win -0.265625 -0.1875 neg 0 conf 0.319 p 0.00028 | dt -0.079 p 0.0013 | inter -0.016 p 0.94
    cluster region 0.207 se 0.05 True
    cluster person 0.15 se 0.049 True
    cluster channel 0.15 se 0.049 False
    peak region 0.222 se 0.05 True
    peak person 0.167 se 0.049 False
    peak channel 0.168 se 0.049 True
Parietal stim no cluster
pSMA move win -0.296875 -0.125 neg 0 conf 0.164 p 0.00075 | dt -0.102 p 1.4e-09 | inter -0.028 p 0.81
    cluster region 0.188 se 0.04 True
    cluster person 0.178 se 0.04 True
    cluster channel 0.185 se 0.042 False
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; cat functions/evacc.m | grep -v "^%" | head -120; sed -n '/for j=1:length(comthr)/,/^end/p' step4_analyse.m | head -60; sed -n 255,360p step5_simulate.m; cat functions/ci.m 2>/dev/null; sed -n 1,80p Figure1C_decision.m; cat Figure1C_confidence.m
```

```
function [ sim ] = evacc( params, opts )


K = round(opts.L/opts.dt);

v = params.drift.val; % drift rate
B = params.bound.val; % decision bound 
tnd = params.ndtime.val; % non-decision time
tnd_var = params.ndtime_std.val; % non-decision time variability
rho = params.rho.val; % correlation between accumulators
rB = params.rbound.val; % lower bound (reflection)

if isfield(params,'tpostdecacc')
    % new time post-decisional accumulation will continue
    tpostdecacc = params.tpostdecacc.val; % lower bound (reflection)
else
    tpostdecacc = 2; % lower bound (reflection)
end
postdecacc_ = round(tpostdecacc/opts.dt);

[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code/meta*/Model; sed -n 360,420p step5_simulate.m; cat Figure5A_B.m | head -90; cat functions/dv2conf.m | head -80; sed -n 30,110p step2_fitconf.m; python3 - <<'E'
import csv,collections
r=list(csv.DictReader(open('data_summary_ctr.csv')));print(len(r),collections.Counter(x['suj'] for x in r));print(collections.Counter(x['cor'] for x in r),collections.Counter(x['biconf'] for x in r),collections.Counter((x['stim'],x['dir'],x['cor']) for x in r))
E
```

```
if ~exist('all','var') || doCOM == 0
    error('You need to run step5_simulate.m first');
end

fig = figure();
subplot(121);
t = linspace(0,1,1000);
plot(t,mean(all.dv_conf1_stim_diff(selsuj,:),1),'Color',opts.color.grey,'LineWidth',2);
hold on;
plot(t,mean(all.dv_conf2_stim_diff(selsuj,:),1),'Color',opts.color.conf,'LineWidth',2);

ylim(yl)
%plot([0,0],ylim(),'k--')
set(gca,'XTick',0:0.2:1);
xlabel('Time');
plot([0,0],ylim(),'k--')
xlim([-0.2,1]);
title(['\Delta DV - ' region]);

subplot(122);
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/goueytes-2025 && python3 - <<'E'
p='racemodel.py';s=open(p).read()
# threads first
s=s.replace('''import os

import numba as nb
''','''import numba as nb
''')
s=s[:s.index('_NOISE = {}')]+'''
# --- What a fitted model predicts --------------------------------------------------------------------
BINS = np.arange(0, 5.01, 0.25)      # s, centres of the CoM histogram (step4_analyse.m)


def com_histogram(t):
    """Share of `t` in the bins of step4_analyse.m; MATLAB's hist puts values outside in the end bins."""
    if len(t) == 0:
        return np.full(len(BINS), np.nan)
    k = np.clip(np.floor((np.asarray(t) + 0.125) / 0.25), 0, len(BINS) - 1).astype(int)
    return np.bincount(k, minlength=len(BINS)) / len(t)


def com_times(par, sim, share):
    """Times of simulated changes of mind (step4_analyse.m): a threshold on winner minus loser is the first of
    200 from -10 to 1 bound whose share of trials falling below it within 2 s exceeds the observed share."""
    d = (sim["win"] - sim["lose"])[:, sim["before"]:]
    low = np.nanmin(d, axis=1)
    thr = np.linspace(-10 * par["bound"], par["bound"], 200)
    over = np.array([(low < t).mean() for t in thr]) > share
    thr = thr[np.argmax(over)]
    hit = d[low < thr] < thr
    return thr, hit.argmax(1) * DT


def traces(par, conf, sim, cut, offset=None):
    """High minus low confidence difference of winner minus loser, -0.5 to 0.5 s around movement, correct trials.

    Movement follows the decision by the non-decision time less the 100 ms spent before accumulation
    (Methods). offset: a fixed delay used instead, such as the code's 0.05 s. cut: accumulation is set to 0
    after the decision, confidence still being read at the fitted time (step5_simulate.m, cutpostdec)."""
    b0, n = sim["before"], len(sim["rt"])
    high = balance(sim, conf["readout"]) > conf["thr"]
    d = np.array(sim["win"] - sim["lose"], float)
    keep_ = int(round(((conf["readout"] + 0.01) if cut else max(2.0, conf["readout"] + 0.01)) / DT))
    # scale: the largest mean of either accumulator over trials, aligned to the stimulus
    S = np.zeros((2, K + POST + 1))
    step = np.round(sim["dect"] / DT).astype(int)
    for i in range(n):
        a, b = (sim["lose"][i], sim["win"][i]) if sim["correct"][i] else (sim["win"][i], sim["lose"][i])
        lo = max(0, b0 - step[i] + 1)
        hi = min(b0 + keep_, a.size)
        at = np.arange(lo, hi) - b0 + step[i]
        S[0, at] += np.nan_to_num(a[lo:hi])
        S[1, at] += np.nan_to_num(b[lo:hi])
    z = (S / n).max()
    if cut:
        d[:, b0 + 1:] = np.where(np.isfinite(d[:, b0 + 1:]), 0, np.nan)
    delay = (par["nd"] - 0.1 if offset is None else offset) + ND_SD * sim["z"]
    at = b0 + np.round(delay / DT).astype(int)[:, None] + np.arange(-500, 501)
    ok = (at >= 0) & (at < d.shape[1])
    w = np.where(ok, d[np.arange(n)[:, None], np.clip(at, 0, d.shape[1] - 1)], np.nan) / z
    c = sim["correct"]
    with np.errstate(all="ignore"):
        return np.nanmean(w[c & high], 0), np.nanmean(w[c & ~high], 0)


def predict(par, conf, sim):
    """Simulated values of Figures 1C and S1, and AUROCs from the balance of evidence and from the two bins."""
    b = balance(sim, conf["readout"])
    h, c = b > conf["thr"], sim["correct"]
    return dict(dt_correct=sim["rt"][c].mean(), dt_error=sim["rt"][~c].mean(), accuracy=c.mean(),
                high_correct=h[c].mean(), high_error=h[~c].mean(), auroc=auroc(b, c), auroc_bins=auroc(h, c))


def observe(dt, correct, high):
    return dict(dt_correct=dt[correct].mean(), dt_error=dt[~correct].mean(), accuracy=correct.mean(),
                high_correct=high[correct].mean(), high_error=high[~correct].mean())


_NOISE = {}


def fit_person(job):
    """Both stages for one person, in a worker process.

    job: key, dt, correct, splits {name: high confidence}, seed, times (see fit_confidence), and, for
    patients, com = observed share of changes of mind. Everything but the fits is computed for every split."""
    seed = job["seed"]
    if seed not in _NOISE:
        _NOISE.clear()
        _NOISE[seed] = noise(seed)
    nz, dt, correct = _NOISE[seed], job["dt"], job["correct"]
    par = fit_decision(dt, correct, nz)
    sim = simulate(par, nz)
    full = simulate(par, nz, before=2500)
    out = dict(key=job["key"], n=len(dt), errors=int((~correct).sum()), **{k: par[k] for k in ("ll", "bound", "drift", "nd")},
               kept=len(sim["rt"]), conf={})
    if "com" in job:
        out["com_thr"], out["com_times"] = com_times(par, sim, job["com"])
    for name, high in job["splits"].items():
        for times in job["times"]:
            c = fit_confidence(dt, correct, high, sim, times)
            r = dict(thr=c["thr"], readout=c["readout"], post=c["start"] > 0, ll=c["ll"], ll0=c["all"][0, 0],
                     sim=predict(par, c, sim), obs=observe(dt, correct, high))
            r["traces"] = {k: traces(par, c, full, cut, off) for k, cut, off in
                           (("cut", True, None), ("cont", False, None), ("cut_code", True, 0.05), ("cont_code", False, 0.05))}
            out["conf"][name, times] = r
    return out
'''
open(p,'w').write(s)
E
cat > $TMPDIR/w/m1.py <<'E'
import os
for k in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[k]='1'
from dev import *
import racemodel as rm, multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
def pjob(s,sd,com=False,times=('dect',)):
    b0=B[(B['sub']==s)&m.keep(B)];med=b0.conf.median();mid=(b0.conf.min()+b0.conf.max())/2
    b=b0 if com else b0[b0.com==0]; c=(b.correct==1)^(b.com==1)
    return dict(key=s,dt=b.dt.to_numpy(),correct=c.to_numpy(),splits=dict(median=(b.conf>=med).to_numpy(),middle=(b.conf>=mid).to_numpy()),seed=sd,times=times,com=b0.com.mean())
def cjob(s,g,sd): return dict(key=s,dt=g.mvonset.to_numpy(),correct=(g.cor==1).to_numpy(),splits=dict(median=(g.biconf==2).to_numpy()),seed=sd,times=('dect',))
K=pd.read_csv([os.path.join(r,f) for r,_,fs in os.walk('code') for f in fs if f=='data_summary_ctr.csv'][0]);K=K[(K.cor!=99)&K.mvonset.between(.1,2.5)]
sd=m.seed('fig1c-model-fit')+int(sys.argv[1]);t=time.time()
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:
    P=list(ex.map(rm.fit_person,[pjob(s,sd,times=('dect','rt')) for s in m.MODEL_SUBS]));print('pat',time.time()-t);t=time.time()
    Q=list(ex.map(rm.fit_person,[cjob(s,g,sd) for s,g in K.groupby('suj') if int(s[-2:]) in(1,3,5,6,7,8,9,11,12,13,14,15)]));print('ctr',time.time()-t)
pickle.dump((P,Q),open(W+f'fits{sys.argv[1]}.pkl','wb'))
E
cd $TMPDIR/w && v/bin/python m1.py 0
```

```
pat 69.23379445075989
ctr 42.04074764251709
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/m2.py <<'E'
from dev import *
import racemodel as rm
def rep(P,key):
    d=pd.DataFrame([dict(sub=p['key'],bound=p['bound'],drift=p['drift'],nd=p['nd'],thr=p['conf'][key]['thr'],readout=p['conf'][key]['readout'],post=p['conf'][key]['post'],err=p['errors'],**{'o_'+k:v for k,v in p['conf'][key]['obs'].items()},**{'s_'+k:v for k,v in p['conf'][key]['sim'].items()}) for p in P]).set_index('sub')
    print(key,d[['bound','drift','nd','thr','readout']].agg(['mean','sem','median']).round(3).to_string());print('post',d.post.sum(),len(d))
    for k in('dt_correct','dt_error','accuracy','high_correct','high_error'): r=st.spearmanr(d['o_'+k],d['s_'+k],nan_policy='omit');print('   ',k,round(r[0],3),round(r[1],4))
    return d
for k in(0,1000,2000,3000,4000):
  if not os.path.exists(W+f'fits{k}.pkl'): continue
  print('SEED',k);P,Q=pickle.load(open(W+f'fits{k}.pkl','rb'))
  for key in P[0]['conf']:
    d=rep(P,key)
    a=B[m.keep(B)&(B.com==0)].groupby('sub').apply(lambda g:rm.auroc(g.conf,g.correct==1)).reindex(d.index)
    for nm,x in(('spear',st.spearmanr),('pear',st.pearsonr)): print('   auroc',nm,'sim',np.round(x(d.readout,d.s_auroc),3),'sim bins',np.round(x(d.readout,d.s_auroc_bins),3),'obs',np.round(x(d.readout,a),3))
    for g,S in(('all',list(d.index)),('pSMA',['sub-13','sub-03']),('Insula',['sub-01','sub-03','sub-07','sub-19','sub-18'])):
        for t in('cut','cont','cut_code','cont_code'):
            T=[p['conf'][key]['traces'][t] for p in P if p['key'] in S];x=np.nanmean([h-l for h,l in T],0);i=np.nanargmax(x);print('     ',g,t,'peak ms',i-500,'val',x[i].round(3),'at500/peak',(x[-1]/x[i]).round(3),end=';')
        print()
  rep(Q,('median','dect'))
  n=B[m.keep(B)].groupby('sub').com.sum()
  ob={s:(g.com_rel-g.dt).to_numpy() for s,g in B[m.keep(B)&(B.com==1)].groupby('sub')}
  for nm,S in(('15',[p['key'] for p in P]),('>=10',[p['key'] for p in P if n[p['key']]>=10])):
    pp=[p for p in P if p['key'] in S];ho=np.array([rm.com_histogram(ob[p['key']]) for p in pp]);hs=np.array([rm.com_histogram(p['com_times']) for p in pp]);tt=st.t.ppf(.975,len(pp)-1)
    ci=lambda h:tt*h.std(0,ddof=1)/np.sqrt(len(h));over=np.abs(ho.mean(0)-hs.mean(0))<=ci(ho)+ci(hs)
    print('COM',nm,len(pp),'obs',ho.mean(0)[:9].round(3),'sim',hs.mean(0)[:9].round(3),'overlap',over[:9].astype(int));mo=[ob[p['key']].mean() for p in pp];ms=[p['com_times'].mean() for p in pp];print('   corr',st.spearmanr(mo,ms),np.mean(mo),np.mean(ms))
E
cd $TMPDIR/w && v/bin/python m2.py & (cd $TMPDIR/w; sleep 15; v/bin/python m1.py 1000); wait
```

```
SEED 0
('median', 'dect')          bound  drift     nd     thr  readout
mean    49.119  0.022  0.193  44.576    0.131
sem      7.114  0.002  0.033   7.062    0.056
median  39.163  0.022  0.203  36.487    0.000
post 7 15
    dt_correct 0.95 0.0
    dt_error 0.85 0.0001
    accuracy 0.475 0.0733
    high_correct 0.943 0.0
    high_error 0.858 0.0
   auroc spear sim [0.69  0.004] sim bins [0.618 0.014] obs [0.519 0.047]
   auroc pear sim [0.72  0.002] sim bins [0.721 0.002] obs [0.578 0.024]
      all cut peak ms -177 val 0.13 at500/peak 0.0;      all cont peak ms 264 val 0.209 at500/peak 0.897;      all cut_code peak ms -115 val 0.2 at500/peak 0.0;      all cont_code peak ms 441 val 0.202 at500/peak 0.997;
      pSMA cut peak ms -328 val 0.169 at500/peak 0.0;      pSMA cont peak ms -63 val 0.054 at500/peak 0.064;      pSMA cut_code peak ms -33 val 0.258 at500/peak 0.0;      pSMA cont_code peak ms -23 val 0.061 at500/peak 0.222;
      Insula cut peak ms -308 val 0.105 at500/peak 0.0;      Insula cont peak ms 441 val 0.177 at500/peak 0.96;      Insula cut_code peak ms -117 val 0.192 at500/peak 0.0;      Insula cont_code peak ms 500 val 0.221 at500/peak 1.0;
('median', 'rt')          bound  drift     nd     thr  readout
mean    49.119  0.022  0.193  43.524    0.196
sem      7.114  0.002  0.033   6.520    0.064
median  39.163  0.022  0.203  37.928    0.100
[... 57 more lines not kept]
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

**Message**

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/1e8d873f46d2d80cf29a3f81cb82abb7/dataviz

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
date -u; cat $TMPDIR/w/dq.py; sed -n '/^outcomes/,/^- claim.*2/p' attempts/fouke-2025-01.yaml | head -60; head -40 attempts/fouke-2025-01.yaml
```

```
Sat Jan  2 17:08:53 UTC 2027
import sys,os,io,pickle;sys.path.insert(0,sys.argv[1]);import metardk as m,numpy as np,pandas as pd
W='';F,B,D=pickle.load(open('lite.pkl','rb'))
V={}
for s in m.SUBS:
    v=pd.read_csv(io.BytesIO(m.get_bytes(F[m.vel_path(s)]['urls'][0]))).to_numpy(float);b=B[B['sub']==s]
    L=(~np.isnan(v)).sum(1)/60;c=b.click.to_numpy()
    if len(v)!=len(b):
        for o in range(len(v)-len(b)+1): 
            r=np.mean(np.abs(L[o:o+len(b)]-c)<.1)
            if r>.3: print(s,'offset',o,r)
        j=0;mp=[]
        for i in range(len(b)):
            while j<len(v) and abs(L[j]-c[i])>.05: j+=1
            mp.append(j);j+=1
        print(s,'greedy match',mp[:5],mp[-5:],np.sum(np.diff(mp)>1));print(b.trial.diff().value_counts().to_dict())
    print(s,v.shape,len(b),'agree len',round(np.mean(np.abs(L[:len(b)]-c)<.1),3));continue
    print(s,v.shape,len(b),'nan first',np.isnan(v[:,0]).mean(),'valid len/60',np.nanmean((~np.isnan(v)).sum(1))/60,'click',b.click.mean(),np.corrcoef((~np.isnan(v)).sum(1)/60,b.click)[0,1],'max',np.nanmax(v), 'peak-dt', np.median((np.argmax(np.nan_to_num(v),1)/60-b.dt)))
    d=b.dt.to_numpy();al=np.array([np.nan_to_num(v[i])[int(d[i]*60)-5 if int(d[i]*60)>=5 else 0:][:15] for i in range(len(b)) if int(d[i]*60)+10<v.shape[1]]);print(np.round(np.median(al,0),2))
ids=pd.Series({k:x['id'] for k,x in F.items() if x['size']>500});dup=ids[ids.duplicated(keep=False)];print('dup',dup.to_dict())
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "#" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -40
```

```
1:# Reference palette
8:## How to use these values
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
47:## Categorical palette
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python dq.py entries/goueytes-2025 2>&1 | tail -28; v/bin/python - <<'E'
from dev import *
# clock checks: HGA stim-locked, length shift
for s in ('sub-01','sub-10'):
    d=D[s];print(s,d['info'])
print(pd.DataFrame([D[s]['info'] for s in m.SUBS]).to_string())
b=B[(B.correct!=99)&B.coh.notna()];b=b.assign(z=b.groupby('sub').coh.rank(pct=True));print(b.groupby(pd.cut(b.z,5)).correct.mean(),b.groupby('sub').coh.agg(['min','median','max']))
print(B.stim_int.sub(B.coh).abs().max(), B.flag_chmind.value_counts().to_dict(),pd.crosstab(B.ch_mind,B.flag_chmind))
E
```

```
hga ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-16', 'sub-17', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23']
beh ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-16', 'sub-17', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23']
velocities ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-16', 'sub-17', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23']
anat ['sub-01', 'sub-02', 'sub-03', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-16', 'sub-17', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22', 'sub-23']
events.tsv ['sub-23', 'sub-22', 'sub-21', 'sub-20', 'sub-19', 'sub-18', 'sub-17', 'sub-16', 'sub-14', 'sub-13', 'sub-12', 'sub-11', 'sub-10', 'sub-09', 'sub-08', 'sub-07', 'sub-06', 'sub-04', 'sub-03', 'sub-02', 'sub-01']
electrodes.tsv ['sub-23', 'sub-22', 'sub-21', 'sub-20', 'sub-19', 'sub-18', 'sub-17', 'sub-16', 'sub-14', 'sub-13', 'sub-12', 'sub-11', 'sub-10', 'sub-09', 'sub-08', 'sub-07', 'sub-06', 'sub-04', 'sub-03', 'sub-02', 'sub-01', 'sub-01']
channels.tsv ['sub-23', 'sub-22', 'sub-21', 'sub-20', 'sub-19', 'sub-18', 'sub-17', 'sub-16', 'sub-14', 'sub-13', 'sub-12', 'sub-11', 'sub-10', 'sub-09', 'sub-08', 'sub-07', 'sub-06', 'sub-04', 'sub-03', 'sub-02', 'sub-01']
sub-01 neg ITI 0 overlap 0 rt1 mismatch 0 0.0 com before dt 3 com<0 0 com>click 0 dt>click 0 rt2=0 0 99 0 fps 0.0 left<DT+.5 0 coh diff 0.0
sub-02 neg ITI 0 overlap 0 rt1 mismatch 0 0.0 com before dt 0 com<0 0 com>click 0 dt>click 0 rt2=0 0 99 4 fps 0.0 left<DT+.5 0 coh diff 0.0
sub-03 neg ITI 0 overlap 0 rt1 mismatch 0 0.0 com before dt 6 com<0 0 com>click 0 dt>click 0 rt2=0 17 99 0 fps 0.0 left<DT+.5 0 co
[... 76 more lines not kept]
```

**Agent**

Development is done and there's plenty of time left. I'm writing the two notebooks now, one for behaviour and the race model and one for high gamma.

**Agent calls Bash**

```bash
cat > entries/goueytes-2025/figures.py <<'E'
"""Plot style and the two plots used more than once in the notebooks on OPENNEURO:ds006253."""

import matplotlib.pyplot as plt
import numpy as np

import metardk as m

# Blue, orange and aqua can be told apart by colour-blind readers; grey is for references.
BLUE, ORANGE, AQUA, GREY, INK = "#257de0", "#f47230", "#00b894", "#9a9a9a", "#191919"
plt.rcParams.update({
    "figure.constrained_layout.use": True, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": "#e8e8e8", "axes.axisbelow": True, "font.size": 9, "axes.titlesize": 10, "legend.frameon": False,
    "axes.edgecolor": "#888888", "lines.linewidth": 1.8})


def region_panels(curves, sign, title, paper=None, ylabel="Coefficient"):
    """One panel per region: coefficient over time. Dots are corrected points (p < 0.05) with the expected sign,
    crosses those with the opposite sign, the triangle is the peak, a dashed line the paper's peak latency.

    curves: [(panel title, curve of regions.region_curve, predictor number)]."""
    curves = [c for c in curves if c[1] is not None]
    fig, axes = plt.subplots(1, len(curves), figsize=(2.6 * len(curves) + 0.6, 2.7), squeeze=False)
    for ax, (name, r, j) in zip(axes[0], curves):
        q, b, T = m.bh(r["p"][:, j]), r["b"][:, j], 1000 * r["T"]
        ax.axhline(0, color=GREY, lw=1)
        ax.axvline(0, color=GREY, lw=1)
        ax.plot(T, b, color=BLUE)
        s, o = (q < 0.05) & (b * sign > 0), (q < 0.05) & (b * sign < 0)
        ax.plot(T[s], b[s], "o", color=ORANGE, ms=4, label="corrected p < 0.05")
        if o.any():
            ax.plot(T[o], b[o], "x", color=INK, ms=4, label="same, opposite sign")
        k = int(np.argmax(b * sign))
        ax.plot(T[k], b[k], "v" if sign < 0 else "^", color=INK, ms=7, label="peak")
        if paper and name.split(",")[0] in paper:
            ax.axvline(paper[name.split(",")[0]], color=AQUA, ls="--", lw=1.5, label="peak in the paper")
        ax.set_title(f"{name}\n{r['n_ch']} channels, {len(r['used'])} participants")
        ax.set_xlabel("Time (ms)")
    axes[0, 0].set_ylabel(ylabel)
    seen = {l: h for ax in axes[0] for h, l in zip(*ax.get_legend_handles_labels())}
    fig.legend(seen.values(), seen.keys(), loc="outside lower center", ncols=4)
    fig.suptitle(title)
    plt.show()


def null_hist(ax, null, observed, title, xlabel):
    """Counts under shuffling, with the observed count."""
    ax.hist(null, bins=np.arange(-0.5, max(null.max(), observed) + 1.5), color=GREY)
    ax.axvline(observed, color=ORANGE, lw=2.5)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Shuffles")
E
cat > $TMPDIR/w/nbA.py <<'E'
from build import md,code,claim,result,save
md("""# Goueytes et al. (2025) on OpenNeuro ds006253: behaviour and the race model

**Paper.** Goueytes D, Gouret F, and others (2025). Evidence accumulation in the pre-supplementary motor area and
insula drives confidence and changes of mind. *Nature Communications* 16, 6998.
[doi:10.1038/s41467-025-61744-8](https://doi.org/10.1038/s41467-025-61744-8). The claims were written from the
version of record with its Methods and legends, the Supplementary Information and the paper's code
(gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e, "the code").

**Dataset.** [OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3,
doi:10.18112/openneuro.ds006253.v1.0.3. The paper cites snapshot 1.0.1. Snapshot 1.0.3 is pinned because 1.0.1 has
no changes of mind marked for sub-02 (shown below); they were added in 1.0.2, and with them the share of changes of
mind is the paper's. That table is the only data file that differs between 1.0.1 and 1.0.3.

**This notebook** tests the claims on behaviour (`derivatives/beh`) and on the race model. The claims on high-gamma
activity are in `high_gamma.ipynb`. The ids of the files read are printed by the first cell.

**Outside input.** The controls' trials are not in the dataset. They come from the code repository at the commit above
(`Model/data_summary_ctr.csv`). The numbers of the trials marked as artifacts come from
`Analysis/subject_ids.txt` there, and are in `metardk.py`.

| Claim | Status |
|---|---|
| behaviour-descriptives, behaviour-long-decision-times, behaviour-accuracy-decision-time, behaviour-accuracy-confidence, behaviour-auroc | tested |
| behaviour-patients-controls | tested in part: the controls' three-way confidence is not public |
| com-proportion, figs4-com-accuracy, com-confidence | tested |
| fig1c-model-fit, model-postdecisional-better, model-readout-time, model-parameters, model-readout-auroc, figs2-model-controls | tested |
| fig5-simulated-confidence-traces, fig6b-com-timing-model, figs1d-com-timing-not-correlated | tested |
""")
code("""import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[v] = "1"          # many small fits: one linear-algebra thread per process
import io
import multiprocessing as mp
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st
import statsmodels.formula.api as smf

import metardk as m
import racemodel as rm
from figures import AQUA, BLUE, GREY, INK, ORANGE

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
t0 = time.time()
files = m.list_files()
beh = m.load_behaviour(files)
print(f"{m.DATASET} snapshot {m.TAG}: {len(files)} files. Behaviour tables read (id per file):")
for s in m.SUBS:
    print(f"  {m.beh_path(s)}  {files[m.beh_path(s)]['id'][:40]}...")""")
md("""## Data check

Each check is stated under its output.""")
code("""per = beh.groupby("sub").agg(trials=("dt", "size"), dt_median=("dt", "median"), dt_max=("dt", "max"), click_median=("click", "median"),
    accuracy=("correct", lambda x: x[x != 99].mean()), no_answer=("correct", lambda x: (x == 99).sum()), conf_min=("conf", "min"),
    conf_max=("conf", "max"), com=("com", "sum"), artifact=("artifact", "sum"))
per["method_A"] = beh[m.keep(beh)].groupby("sub").size()
per["A_no_CoM"] = beh[m.keep(beh) & (beh.com == 0)].groupby("sub").size()
print(per.round(2).to_string())
print("\\nParticipants:", len(per), " trials:", len(beh), " ranges (s): DT", beh.dt.min().round(3), "to", beh.dt.max().round(3),
      "; click", beh.click.min().round(3), "to", beh.click.max().round(3))
print("Columns:", ", ".join(c for c in beh.columns if c not in ("sub", "i", "dt", "click", "com", "com_rel", "artifact")))
print("rt1 against r1 - stim_onset, largest difference (s):", (beh.r1 - beh.stim_onset - beh.click).abs().max().round(3))
print("DT after the click:", int((beh.dt > beh.click).sum()), "trials; DT above 6 s:", int((beh.dt > 6).sum()))
print("DT on a 60 Hz grid, largest distance from it (frames):", float(((beh.dt * 60) - (beh.dt * 60).round()).abs().max().round(4)))""",["sanity"])
md("""The 21 participants of Table S3 are all there. Times are in seconds on one clock within a table, the decision times
fall on a 60 Hz grid, and no decision time is later than its click. `rt1` is the click time to within 0.04 s.
Confidence runs from 0 to 1, where the paper has 0 to 100. `correct` holds 99 in 25 trials, which are left out.""")
code("""# The code's own table of patients' trials, used only to check the trial rules of Method A.
REPO = "https://gitlab.com/nfaivre/meta_rdk_public/-/raw/4c3c988e42e806398381a059e947b43f9f5c262f/Model/"
theirs = pd.read_csv(io.BytesIO(m.get_bytes(REPO + "data_summary_pat.csv")))
theirs["sub"] = theirs.suj.str.replace("pat", "")
mine = beh[m.keep(beh)]
n = pd.DataFrame({"code": theirs.groupby("sub").size(), "here": mine.groupby("sub").size()}).dropna().astype(int)
print("Trials per participant in the code's table and under Method A with changes of mind and errors kept:")
print(n.T.to_string())
both = []
for s, g in theirs.groupby("sub"):
    q = mine[mine["sub"] == s]
    if len(q) == len(g):
        high = (q.conf >= q.conf.median()).to_numpy() + 1
        both.append((np.abs(np.sort(q.dt) - np.sort(g.mvonset)).max(), (high == g.biconf.to_numpy()).mean(), int((g.CoM != 0).sum())))
both = np.array(both)
print("Largest difference in sorted DT (s):", both[:, 0].max().round(4))
print("Share of trials whose biconf equals 'at or above the participant median', lowest over participants:", both[:, 1].min().round(3))
print("Changes of mind in the code's table:", int(both[:, 2].sum()), " here:", int(mine[mine["sub"].isin(n.index)].com.sum()))""",["sanity"])
md("""@@checkA@@""")
code("""# The paper cites snapshot 1.0.1. Changes of mind per participant there and in the pinned snapshot.
rows = {}
for tag in ("1.0.1", "1.0.2", m.TAG):
    f = m.list_files(tag)
    t = {s: pd.read_csv(io.BytesIO(m.get_bytes(f[m.beh_path(s)]["urls"][0])), index_col=0) for s in ("sub-01", "sub-02", "sub-03")}
    rows[tag] = {s: (len(x), int((x.ch_mind != 0).sum()), int((x.flag_chmind != 0).sum())) for s, x in t.items()}
print("(trials, changes of mind, flagged) per snapshot:")
print(pd.DataFrame(rows).to_string())
other = m.list_files("1.0.1")
print("Data files that differ between 1.0.1 and", m.TAG + ":",
      [k for k in files if k in other and other[k]["id"] != files[k]["id"] and "/" in k])
rate = beh.groupby("sub").com.mean() * 100
fig, ax = plt.subplots(figsize=(7, 2.8))
ax.bar(rate.index.str[4:], rate, color=[ORANGE if s == "sub-02" else GREY for s in rate.index])
ax.plot([list(rate.index).index("sub-02")], [0], "v", color=INK, ms=9, label="sub-02 in snapshot 1.0.1: 0%")
ax.set(title="Changes of mind per participant, snapshot 1.0.3 (sub-02 in orange)", xlabel="Participant", ylabel="% of trials")
ax.legend()
plt.show()""",["finding-com-missing"])
code("""# Columns of derivatives/beh have no data dictionary. What the values say.
print("JSON or README next to the tables:", [k for k in files if k.startswith("derivatives/beh") and not k.endswith(".csv")])
readme = m.get_bytes(files["README"]["urls"][0]).decode("utf8", "replace") if "README" in files else ""
print("Columns named in the README:", [c for c in ("flag_chmind", "ch_mind", "conf_mat", "coh", "stim_int", "stim_dir", "vmax", "mv_onset") if c in readme])
print("\\ncorrect:", beh.correct.value_counts().to_dict())
print("flag_chmind by ch_mind:\\n", pd.crosstab(beh.ch_mind, beh.flag_chmind))
print("conf_mat missing in", int(beh.conf_mat.isna().sum()), "of", len(beh), "trials")
print("coh range", beh.coh.min().round(3), "to", beh.coh.max().round(4), "; coh = stim_int within 0.001 in", f"{(beh.coh - beh.stim_int).abs().lt(1e-3).mean():.1%}")
v = beh[beh.correct != 99].copy()
v["fifth"] = np.ceil(v.groupby("sub").coh.rank(pct=True) * 5).astype(int)
acc = v.groupby(["sub", "fifth"]).correct.mean().groupby("fifth").agg(["mean", "sem"]) * 100
print("\\nAccuracy by fifth of coh within participant (%):\\n", acc.round(1).to_string())
fig, ax = plt.subplots(figsize=(4.6, 2.8))
ax.errorbar(acc.index, acc["mean"], acc["sem"], color=BLUE, marker="o", capsize=3)
ax.set(title="Accuracy falls as `coh` rises:\\nit is the spread of directions, not coherence", xlabel="Fifth of `coh` within participant (5 = largest)",
       ylabel="Accuracy (%)", xticks=range(1, 6))
plt.show()""",["finding-undocumented-columns"])
code("""# Change-of-mind onset against movement onset.
c = beh[beh.com == 1]
early = c[c.com_rel < c.dt]
print(f"{len(early)} of {len(c)} changes of mind start before the movement that they change;",
      f"{int((c.com_rel > c.click).sum())} start after the click.")
print("By participant:", early["sub"].value_counts().sort_index().to_dict())
print("Onset minus DT in those trials (s): median", (early.com_rel - early.dt).median().round(3), " earliest", (early.com_rel - early.dt).min().round(3))
print("rt2 of 0 or less:", beh[beh.rt2 <= 0].groupby("sub").size().to_dict())""",["finding-com-before-movement"])

# ---------- behaviour
claim("behaviour-descriptives")
code("""expected = dict(accuracy=78.76, confidence=78.81, dt=1.43, click=2.89)
rows = []
for rule in (True, False):
    short, long_ = beh[m.keep(beh, conf_rule=rule)], beh[m.keep(beh, dt_max=6, conf_rule=rule)]
    def values(b, by):
        g = b.groupby("sub")[["correct", "conf", "dt", "click"]].mean().mean() if by == "participants" else b[["correct", "conf", "dt", "click"]].mean()
        return [100 * g.correct, 100 * g.conf, g.dt, g.click]
    a = [values(short, "participants")[0], values(short, "trials")[1], *values(long_, "trials")[2:]]
    rows.append(("(a) as the code", "mixed", rule, *a))
    for name, b in (("(b) up to 6 s", long_), ("(c) up to 2.5 s", short)):
        for by in ("trials", "participants"):
            rows.append((name, by, rule, *values(b, by)))
d = pd.DataFrame(rows, columns=["reading", "mean over", "confidence rule", *expected])
d["within 10%"] = sum((d[k] - v).abs() <= 0.1 * v for k, v in expected.items())
print("Paper:", expected)
print(d.round(2).to_string(index=False))
by = beh[m.keep(beh, dt_max=6)].groupby("sub").agg(dt=("dt", "mean"), click=("click", "mean"))
by[["accuracy", "confidence"]] = 100 * beh[m.keep(beh)].groupby("sub")[["correct", "conf"]].mean()
print("\\nBy participant:\\n", by.round(2).T.to_string())
fig, axes = plt.subplots(1, 4, figsize=(9, 2.6))
for ax, (k, unit) in zip(axes, dict(accuracy="%", confidence="%", dt="s", click="s").items()):
    ax.axhspan(0.9 * expected[k], 1.1 * expected[k], color=AQUA, alpha=0.25, label="paper, 10%")
    ax.plot(np.linspace(-0.2, 0.2, len(by)), by[k].sort_values(), "o", color=GREY, ms=5, label="participant")
    ax.plot(0, d[k][0], "D", color=ORANGE, ms=8, label="reading (a)")
    ax.set(title=k, ylabel=unit, xticks=[], xlim=(-0.4, 0.4))
fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=3)
fig.suptitle("Means under the code's reading, and the participants")
plt.show()""",["claim:behaviour-descriptives"])
result("behaviour-descriptives")

claim("behaviour-long-decision-times")
code("""a, a0 = beh[m.keep(beh, dt_max=6)], beh[m.keep(beh, dt_max=6, conf_rule=False)]
all_ = beh[beh.correct != 99]
share = {"(a) code: DT 0.1 to 6 s, other rules applied": (a.dt > 2.5).mean(), "(a) without the confidence rule": (a0.dt > 2.5).mean(),
         "(b) all trials with a response": (all_.dt > 2.5).mean(), "(c) as (b), DT below 0.1 s also counted": ((all_.dt > 2.5) | (all_.dt < 0.1)).mean()}
for k, v in share.items():
    print(f"{k:50s}{100 * v:6.2f}%   within 17.02 +/- 1.70: {abs(100 * v - 17.02) <= 1.702}")
print("Trials:", len(a), len(a0), len(all_))
by = 100 * (a.dt > 2.5).groupby(a["sub"]).mean()
print("By participant, reading (a) (%):", by.round(1).to_dict())
fig, ax = plt.subplots(figsize=(6, 2.8))
ax.hist(a.dt, bins=np.arange(0, 6.1, 0.1), color=BLUE)
ax.axvspan(2.5, 6, color=ORANGE, alpha=0.15)
ax.axvline(2.5, color=ORANGE)
ax.text(2.6, ax.get_ylim()[1] * 0.85, f"above 2.5 s: {100 * share[list(share)[0]]:.2f}%\\n(paper: 17.02%)")
ax.set(title="Decision times of the 21 participants, reading (a)", xlabel="Decision time (s)", ylabel="Trials")
plt.show()""",["claim:behaviour-long-decision-times"])
result("behaviour-long-decision-times")

claim("behaviour-accuracy-decision-time")
code("""def show(name, r, lo, hi):
    print(f"{name:62s} beta = {r[0]:7.3f}, CI half-width {1.96 * r[1]:.3f}, p = {r[2]:.2g}, within [{lo:.2f}, {hi:.2f}]: {lo <= r[0] <= hi}")
def gamma(y, x, sub):
    b, se, p = m.gamma_glmm(y, x, sub.factorize()[0], np.zeros(sub.nunique()))
    return b[0], se[0], p[0]
for rule in (True, False):
    b = beh[m.keep(beh, conf_rule=rule) & (beh.com == 0)]
    tag = "" if rule else ", without the confidence rule"
    show("DT ~ accuracy, gamma, log link (main)" + tag, gamma(b.dt, b.correct, b["sub"]), -0.38, -0.02)
    show("accuracy ~ DT, binomial, logit link (code)" + tag, m.binom_glmm(b.correct, b.dt, b["sub"]), -0.38, -0.02)
b = beh[m.keep(beh) & (beh.com == 0)]
g = b.pivot_table(index="sub", columns="correct", values="dt")
print("Trials", len(b), " participants", b["sub"].nunique(), " errors", int((b.correct == 0).sum()))
print("Participants faster when correct:", int((g[1] < g[0]).sum()), "of", len(g))
print(g.rename(columns={0: "error", 1: "correct"}).round(2).T.to_string())
fig, ax = plt.subplots(figsize=(3.6, 3.4))
ax.plot([0.3, 2], [0.3, 2], color=GREY)
ax.plot(g[0], g[1], "o", color=BLUE)
ax.set(title="Mean decision time per participant", xlabel="Error trials (s)", ylabel="Correct trials (s)", xlim=(0.3, 2), ylim=(0.3, 2))
ax.text(1.2, 0.45, "faster when correct", color=INK)
plt.show()
print("Axes 0.3 to 2 s; points outside:", int(((g < 0.3) | (g > 2)).any(axis=1).sum()))""",["claim:behaviour-accuracy-decision-time"])
result("behaviour-accuracy-decision-time")

claim("behaviour-accuracy-confidence")
code("""for rule in (True, False):
    b = beh[m.keep(beh, conf_rule=rule) & (beh.com == 0)]
    c = b[~b["sub"].isin(m.NO_CONF)]
    c = c[c.conf > 0]                # a gamma model needs positive values
    tag = "" if rule else ", no confidence rule"
    show("confidence ~ accuracy, gamma, 17 patients (main)" + tag, gamma(c.conf, c.correct, c["sub"]), 1.04, 2.64)
    show("accuracy ~ confidence, binomial, 17 patients" + tag, m.binom_glmm(c.correct, c.conf, c["sub"]), 1.04, 2.64)
    show("accuracy ~ confidence, binomial, all 21 (code)" + tag, m.binom_glmm(b.correct, b.conf, b["sub"]), 1.04, 2.64)
b = beh[m.keep(beh) & (beh.com == 0) & ~beh["sub"].isin(m.NO_CONF)]
g = 100 * b.pivot_table(index="sub", columns="correct", values="conf")
print("Trials", len(b), " participants", len(g), " more confident when correct:", int((g[1] > g[0]).sum()))
print(g.rename(columns={0: "error", 1: "correct"}).round(1).T.to_string())
fig, ax = plt.subplots(figsize=(3.6, 3.4))
ax.plot([50, 100], [50, 100], color=GREY)
ax.plot(g[0], g[1], "o", color=BLUE)
ax.set(title="Mean confidence per participant", xlabel="Error trials (%)", ylabel="Correct trials (%)", xlim=(50, 101), ylim=(50, 101))
ax.text(53, 95, "more confident when correct")
plt.show()
print("Points outside the axes:", int((g < 50).any(axis=1).sum()))""",["claim:behaviour-accuracy-confidence"])
result("behaviour-accuracy-confidence")

claim("behaviour-auroc")
code("""S17 = [s for s in m.SUBS if s not in m.NO_CONF]
rows, keepA = [], {}
for name, S in (("(a) 17 of the confidence analyses", S17), ("(b) 15 of the model", m.MODEL_SUBS)):
    for rule in (True, False):
        for com in (False, True):
            b = beh[m.keep(beh, conf_rule=rule) & beh["sub"].isin(S) & ((beh.com == 0) | com)]
            a = b.groupby("sub")[["conf", "correct", "com"]].apply(lambda g: rm.auroc(g.conf, (g.correct == 1) ^ (g.com == 1)))
            rows.append((name, "with CoM, accuracy at the decision" if com else "no CoM", rule, len(a), a.mean(), a.sem(), abs(a.mean() - 0.59) <= 0.04, int((a > 0.5).sum())))
            keepA[name[:3], com, rule] = a
print(pd.DataFrame(rows, columns=["patients", "trials", "confidence rule", "n", "mean AUROC", "SE", "within 0.55 to 0.63", "above 0.5"]).round(3).to_string(index=False))
a = keepA["(a)", False, True].sort_values()
print("\\nBy participant, first row:", a.round(3).to_dict())
print("t test against 0.5:", np.round(st.ttest_1samp(a, 0.5), 4))
fig, ax = plt.subplots(figsize=(6, 2.7))
ax.axhspan(0.55, 0.63, color=AQUA, alpha=0.25, label="paper, 0.59 +/- 0.04")
ax.axhline(0.5, color=GREY)
ax.plot(a.index.str[4:], a, "o", color=BLUE, label="participant")
ax.axhline(a.mean(), color=ORANGE, label="mean here")
ax.set(title="AUROC of confidence for accuracy (17 patients, no CoM)", xlabel="Participant", ylabel="AUROC")
ax.legend(ncols=3)
plt.show()""",["claim:behaviour-auroc"])
result("behaviour-auroc")

claim("behaviour-patients-controls")
code("""ctr = pd.read_csv(io.BytesIO(m.get_bytes(REPO + "data_summary_ctr.csv")))
print("Controls' table:", len(ctr), "trials,", ctr.suj.nunique(), "people; columns:", list(ctr.columns))
ctr = ctr[(ctr.cor != 99) & ctr.mvonset.between(m.DT_MIN, m.DT_MAX)]
# config.m, sel_ctr: 2, 4 and 10 are left out of the model for their confidence.
CTR = [f"sub-ctr{i:02d}" for i in (1, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15)]
def person(dt, ok, high):
    return dict(accuracy=ok.mean(), dt_correct=dt[ok].mean(), dt_error=dt[~ok].mean(), high_correct=high[ok].mean(), high_error=high[~ok].mean())
C = pd.DataFrame({s: person(g.mvonset.to_numpy(), (g.cor == 1).to_numpy(), (g.biconf == 2).to_numpy()) for s, g in ctr.groupby("suj")}).T
A = beh[m.keep(beh)].copy()
A["high"] = A.conf >= A.groupby("sub").conf.transform("median")
A = A[A.com == 0]
P = pd.DataFrame({s: person(g.dt.to_numpy(), (g.correct == 1).to_numpy(), g.high.to_numpy()) for s, g in A.groupby("sub")}).T
rows = []
for pn, p in (("15 of the model", P.loc[m.MODEL_SUBS]), ("17 of confidence", P.loc[S17]), ("all 21", P)):
    for cn, c in (("12 of config.m", C.loc[CTR]), ("all 15", C)):
        for k in C:
            u = st.mannwhitneyu(c[k].dropna(), p[k].dropna())
            rows.append((pn, cn, k, p[k].mean(), c[k].mean(), u.statistic, u.pvalue))
d = pd.DataFrame(rows, columns=["patients", "controls", "measure", "mean patients", "mean controls", "U (controls)", "p"])
print(d.round(3).to_string(index=False))
main = d[(d.patients == "15 of the model") & (d.controls == "12 of config.m")]
print("\\nMain comparison: smallest p of accuracy and DT", main.p[:3].min().round(3), "; of high confidence, corrected for two", m.bh(main.p[3:].to_numpy()).min().round(3))
print("Low, mid and high thirds of the patients' confidence exist, but the controls' table has two bins only, so the paper's six comparisons cannot be made.")
fig, axes = plt.subplots(1, 5, figsize=(9.5, 2.7))
for ax, k in zip(axes, C):
    for x, (v, col) in enumerate(((P.loc[m.MODEL_SUBS, k], BLUE), (C.loc[CTR, k], ORANGE))):
        ax.plot(x + np.linspace(-0.15, 0.15, len(v)), np.sort(v), "o", color=col, ms=5)
        ax.plot([x - 0.25, x + 0.25], [v.median()] * 2, color=INK)
    ax.set(title=k.replace("_", ", "), xticks=[0, 1], xticklabels=["patients", "controls"], xlim=(-0.5, 1.5), ylabel="s" if k.startswith("dt") else "share")
fig.suptitle("One value per person, line = median (15 patients, 12 controls)")
plt.show()""",["claim:behaviour-patients-controls"])
result("behaviour-patients-controls")

claim("com-proportion")
code("""sets = {"(i) method A, errors kept": beh[m.keep(beh)], "(i) without the confidence rule": beh[m.keep(beh, conf_rule=False)], "(ii) all trials with a response": beh[beh.correct != 99]}
rows = []
for name, b in sets.items():
    g = 100 * b.groupby("sub").com.mean()
    enough = b.groupby("sub").com.sum() >= 10
    for who, x in (("(a) all 21", g), ("(b) 10 or more CoM", g[enough]), ("(c) 15 of the model", g[m.MODEL_SUBS])):
        rows.append((name, who, len(x), x.mean(), x.std(), abs(x.mean() - 9.64) <= 0.964))
    rows.append((name, "pooled trials", b["sub"].nunique(), 100 * b.com.mean(), np.nan, abs(100 * b.com.mean() - 9.64) <= 0.964))
print(pd.DataFrame(rows, columns=["trials", "participants", "n", "CoM %", "sd", "within 8.68 to 10.60"]).round(2).to_string(index=False))
g = (100 * sets["(i) method A, errors kept"].groupby("sub").com.mean()).sort_values()
print("\\nBy participant (%):", g.round(1).to_dict())
fig, ax = plt.subplots(figsize=(6.5, 2.7))
ax.bar(g.index.str[4:], g, color=BLUE)
ax.axhspan(8.676, 10.604, color=AQUA, alpha=0.3, label="paper, 9.64% +/- 10%")
ax.axhline(g.mean(), color=ORANGE, label="mean here")
ax.set(title="Changes of mind per participant (method A, errors kept)", xlabel="Participant", ylabel="% of trials")
ax.legend()
plt.show()""",["claim:com-proportion"])
result("com-proportion")

claim("figs4-com-accuracy")
code("""def com_set(b, least=10):
    n = b.groupby("sub").com.sum()
    return b[b["sub"].isin(n[n >= least].index)]
base = beh[m.keep(beh)]
two = base[(base.trial_offset - base.stim_onset >= 2) & (base["sub"].map(base.groupby("sub").size()) >= m.MIN_TRIALS)]
sets = {"10 or more CoM (main)": com_set(base), "more than 10 CoM": com_set(base, 11),
        "10 or more, trials with 2 s of signal (the code's table)": com_set(two), "10 or more, without the confidence rule": com_set(beh[m.keep(beh, conf_rule=False)])}
for k, b in sets.items():
    r = m.binom_glmm(b.correct, b.com, b["sub"])
    print(f"{k:58s} {b['sub'].nunique():2d} patients, {int(b.com.sum()):3d} CoM: beta = {r[0]:.3f} (SE {r[1]:.3f}), p = {r[2]:.3f}, within -0.306 +/- 0.031: {abs(r[0] + 0.306) <= 0.0306}")
b = sets["10 or more CoM (main)"]
g = 100 * b.pivot_table(index="sub", columns="com", values="correct")
print("Accuracy (%) without and with CoM:\\n", g.round(1).T.to_string(), "\\nLower with CoM:", int((g[1] < g[0]).sum()), "of", len(g))
fig, ax = plt.subplots(figsize=(3.8, 3.2))
ax.plot([0, 1], g.T, color=GREY, marker="o", ms=4, lw=1)
ax.plot([0, 1], g.mean(), color=ORANGE, marker="D", ms=7, label="mean")
ax.set(title="Accuracy with and without a change of mind", xticks=[0, 1], xticklabels=["no CoM", "CoM"], ylabel="Accuracy at the click (%)", xlim=(-0.3, 1.3))
ax.legend()
plt.show()""",["claim:figs4-com-accuracy"])
result("figs4-com-accuracy")

claim("com-confidence")
code("""for k, b0 in sets.items():
    for who, b in (("all", b0), ("without the four excluded", b0[~b0["sub"].isin(m.NO_CONF)])):
        f = smf.mixedlm("c ~ com", b.assign(c=100 * b.conf), groups=b["sub"]).fit()
        print(f"{k:58s} {who:26s} {b['sub'].nunique():2d} patients: beta = {f.params['com']:.3f} (SE {f.bse['com']:.3f}), p = {f.pvalues['com']:.2g}, within -4.872 +/- 0.487: {abs(f.params['com'] + 4.872) <= 0.4872}")
b = sets["10 or more CoM (main)"]
g = 100 * b.pivot_table(index="sub", columns="com", values="conf")
print("Confidence without and with CoM:\\n", g.round(1).T.to_string(), "\\nLower with CoM:", int((g[1] < g[0]).sum()), "of", len(g))
fig, ax = plt.subplots(figsize=(3.8, 3.2))
ax.plot([0, 1], g.T, color=GREY, marker="o", ms=4, lw=1)
ax.plot([0, 1], g.mean(), color=ORANGE, marker="D", ms=7, label="mean")
ax.set(title="Confidence with and without a change of mind", xticks=[0, 1], xticklabels=["no CoM", "CoM"], ylabel="Confidence (0 to 100)", xlim=(-0.3, 1.3))
ax.legend()
plt.show()""",["claim:com-confidence"])
result("com-confidence")

# ---------- model
md("""## The race model: fits shared by the claims below

One set of fits serves every model claim. Its generator has the seed of `fig1c-model-fit`, and the fits are repeated
with that seed plus 1000, 2000, 3000 and 4000. Readings fitted:

- **Main.** Trials of Method A without changes of mind, errors kept; high confidence is a rating at or above the
  participant's median. Figure S1C shows near 0.5 to 0.6 high confidence in every patient, and the code's table uses
  this split (data check), so it is the better supported reading of the split and is stated as an assumption.
- **Split at the middle** of each participant's range of ratings, the other reading of Method I.
- **With changes of mind**, accuracy taken at the initial movement. The code's table of trials includes them.
- **Times with non-decision time.** The code compares the simulated time of the bound, without non-decision time, with
  the observed decision times when it fits confidence. Adding the non-decision time is the variant.""")
code("""SEEDS = [m.seed("fig1c-model-fit", k) for k in (0, 1000, 2000, 3000, 4000)]
def patient_job(s, seed, com, first):
    b0 = beh[(beh["sub"] == s) & m.keep(beh)]
    b = b0 if com else b0[b0.com == 0]
    splits = {"median": (b.conf >= b0.conf.median()).to_numpy()}
    if not com:
        splits["middle"] = (b.conf >= (b0.conf.min() + b0.conf.max()) / 2).to_numpy()
    return dict(key=s, dt=b.dt.to_numpy(), correct=((b.correct == 1) ^ (b.com == 1)).to_numpy(), splits=splits, seed=seed,
                times=("dect", "rt") if first and not com else ("dect",), com=b0.com.mean())
def control_job(s, seed):
    g = ctr[ctr.suj == s]
    return dict(key=s, dt=g.mvonset.to_numpy(), correct=(g.cor == 1).to_numpy(), splits={"median": (g.biconf == 2).to_numpy()}, seed=seed, times=("dect",))
jobs, tags = [], []
for i, seed in enumerate(SEEDS):
    for com in (False, True):
        jobs += [patient_job(s, seed, com, i == 0) for s in m.MODEL_SUBS]
        tags += [("patients, CoM kept" if com else "patients", i)] * len(m.MODEL_SUBS)
    jobs += [control_job(s, seed) for s in CTR]
    tags += [("controls", i)] * len(CTR)
t = time.time()
rm.fit_decision(np.array([0.5, 0.6]), np.array([True, False]), (rm.noise(0)[0][:20], rm.noise(0)[1][:20]))   # compile once
with ProcessPoolExecutor(4, mp_context=mp.get_context("fork")) as ex:
    out = list(ex.map(rm.fit_person, jobs))
fits = {}
for tag, r in zip(tags, out):
    fits.setdefault(tag, []).append(r)
print(f"{len(jobs)} people fitted in {time.time() - t:.0f} s")

def table(group, i, split="median", times="dect"):
    rows = []
    for p in fits[group, i]:
        c = p["conf"][split, times]
        rows.append(dict(key=p["key"], trials=p["n"], errors=p["errors"], ll=p["ll"], bound=p["bound"], drift=p["drift"], nd=p["nd"], thr=c["thr"], readout=c["readout"],
                         post=c["post"], gain=c["ll"] - c["ll0"], **{"obs " + k: v for k, v in c["obs"].items()}, **{"sim " + k: v for k, v in c["sim"].items()}))
    return pd.DataFrame(rows).set_index("key")
READINGS = {"main: no CoM, median split": ("patients", "median", "dect"), "split at the middle of the range": ("patients", "middle", "dect"),
            "CoM trials kept, median split": ("patients, CoM kept", "median", "dect"), "main, times with non-decision time": ("patients", "median", "rt")}
def over_seeds(f, readings=READINGS):
    for name, (g, sp, tm) in readings.items():
        for i in range(5):
            if (sp, tm) in fits[g, i][0]["conf"]:
                yield name, i, f(table(g, i, sp, tm))
main = table("patients", 0)
print("\\nMain reading, claim's seed:")
print(main.drop(columns=[c for c in main if c.startswith("sim auroc")]).round(3).to_string())
print("\\nSimulated trials kept (of 1000), lowest over people:", min(p["kept"] for p in fits["patients", 0]))""")

claim("fig1c-model-fit")
code("""MEASURES = ["dt_correct", "dt_error", "accuracy", "high_correct", "high_error"]
def rhos(d):
    return {k: st.spearmanr(d["obs " + k], d["sim " + k], nan_policy="omit") for k in MEASURES}
rows = [dict(reading=n, seed=i, **{k: r[k].statistic for k in MEASURES}, passed=sum(r[k].statistic > 0.6 and r[k].pvalue < 0.05 for k in MEASURES)) for n, i, r in over_seeds(rhos)]
print("Spearman rho of observed and simulated values over 15 patients; 'passed' counts rho > 0.6 with p < 0.05:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
r = rhos(main)
print("\\nMain, claim's seed:", {k: (round(v.statistic, 3), float(f"{v.pvalue:.2g}")) for k, v in r.items()})
fig, axes = plt.subplots(1, 3, figsize=(9, 3.1))
for ax, ks, t_, lim in zip(axes, (MEASURES[:2], MEASURES[2:3], MEASURES[3:]), ("Mean decision time (s)", "Accuracy", "Share of high confidence"), ((0.2, 1.8), (0.55, 1), (0, 1.02))):
    ax.plot(lim, lim, color=GREY)
    for k, c in zip(ks, (BLUE, ORANGE)):
        ax.plot(main["obs " + k], main["sim " + k], "o", color=c, label=f"{k.split('_')[-1]}: rho = {r[k].statistic:.2f}")
    ax.set(title=t_, xlabel="Observed", ylabel="Simulated", xlim=lim, ylim=lim)
    ax.legend()
    out_ = sum(int((~main[[o + k for o in ("obs ", "sim ")]].apply(lambda v: v.between(*lim))).any(axis=1).sum()) for k in ks)
    print(t_, "- points outside the axes:", out_)
plt.show()""",["claim:fig1c-model-fit"])
result("fig1c-model-fit")

claim("model-postdecisional-better")
code("""rows = [dict(reading=n, seed=i, post=r[0], of=r[1], gain=r[2]) for n, i, r in over_seeds(lambda d: (int(d.post.sum()), len(d), d.gain.median()))]
d = pd.DataFrame(rows)
print("Patients whose best fit is not the one held at 0 s, and the median gain in log-likelihood over that one:")
print(d.pivot(index="reading", columns="seed", values="post").loc[[*READINGS]].to_string())
print(d[d.seed == 0].round(3).to_string(index=False))
print("\\nMain, by patient (gain over the readout held at 0 s):", main.gain.round(2).to_dict())
fig, ax = plt.subplots(figsize=(6.5, 2.8))
ax.axhspan(11.7, 14.3, color=AQUA, alpha=0.3, label="paper, 13 +/- 1.3")
for x, n in enumerate(READINGS):
    v = d[d.reading == n]
    ax.plot(x + np.linspace(-0.15, 0.15, len(v)), v.post, "o", color=GREY, label="other seeds" if x == 0 else None)
    ax.plot(x - 0.15 if len(v) > 1 else x - 0.15, v.post.iloc[0], "D", color=ORANGE, label="claim's seed" if x == 0 else None)
ax.set(title="Patients better fitted with a readout after the decision", ylabel="of 15 patients", ylim=(0, 15.5), xticks=range(4), xticklabels=["main", "middle split", "CoM kept", "with non-\\ndecision time"])
ax.legend(ncols=3, loc="lower left")
plt.show()""",["claim:model-postdecisional-better"])
result("model-postdecisional-better")

claim("model-readout-time")
code("""rows = [dict(reading=n, seed=i, mean=r[0], SE=r[1], median=r[2]) for n, i, r in over_seeds(lambda d: (d.readout.mean(), d.readout.sem(), d.readout.median()))]
d = pd.DataFrame(rows)
d["within 0.21 to 0.39"] = d["mean"].between(0.21, 0.39)
print(d.round(3).to_string(index=False))
print("\\nMain, by patient (s):", main.readout.round(3).to_dict())
fig, ax = plt.subplots(figsize=(6.5, 2.8))
ax.axhspan(0.21, 0.39, color=AQUA, alpha=0.3, label="paper, 0.30 +/- 0.09 s")
for i in range(5):
    v = table("patients", i).readout
    ax.plot(i + np.linspace(-0.25, 0.25, 15), np.sort(v), "o", color=GREY, ms=4, label="patient" if i == 0 else None)
    ax.plot(i, v.mean(), "D", color=ORANGE, label="mean" if i == 0 else None)
ax.set(title="Fitted readout time, main reading, five seeds", xlabel="Seed (0 is the claim's)", ylabel="s after the decision")
ax.legend(ncols=3)
plt.show()""",["claim:model-readout-time"])
result("model-readout-time")

claim("model-parameters")
code("""paper = dict(bound=(45.5, 3.59), drift=(0.019, 0.002), nd=(0.16, 0.03), thr=(39.27, 3.12))
rows = []
for n, i, r in over_seeds(lambda d: d[[*paper]].mean()):
    rows.append(dict(reading=n, seed=i, **r, within=sum(abs(r[k] - v) <= t for k, (v, t) in paper.items())))
print("Paper:", paper)
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\\nMain, claim's seed: SE", main[[*paper]].sem().round(4).to_dict(), " median", main[[*paper]].median().round(4).to_dict())
print("Largest bound:", main.bound.idxmax(), main.bound.max().round(1), "; mean bound without that patient", main.bound.drop(main.bound.idxmax()).mean().round(2))
fig, axes = plt.subplots(1, 4, figsize=(9, 2.7))
for ax, (k, (v, t)) in zip(axes, paper.items()):
    ax.axhspan(v - t, v + t, color=AQUA, alpha=0.3, label="paper +/- SE")
    ax.plot(np.linspace(-0.2, 0.2, 15), np.sort(main[k]), "o", color=GREY, ms=5, label="patient")
    ax.plot(0, main[k].mean(), "D", color=ORANGE, label="mean")
    ax.set(title=dict(bound="Bound", drift="Drift (per ms)", nd="Non-decision time (s)", thr="Confidence bound")[k], xticks=[], xlim=(-0.4, 0.4))
fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=3)
plt.show()""",["claim:model-parameters"])
result("model-parameters")

claim("model-readout-auroc")
code("""b = beh[m.keep(beh) & (beh.com == 0)].copy()
b["high"] = b.conf >= beh[m.keep(beh)].groupby("sub").conf.median().reindex(b["sub"]).to_numpy()
obs = {"ratings": b.groupby("sub")[["conf", "correct"]].apply(lambda g: rm.auroc(g.conf, g.correct == 1)),
       "two bins": b.groupby("sub")[["high", "correct"]].apply(lambda g: rm.auroc(g.high, g.correct == 1))}
def cors(d):
    res = {}
    for meth, f in (("Spearman", st.spearmanr), ("Pearson", st.pearsonr)):
        for kind, col in (("ratings", "sim auroc"), ("two bins", "sim auroc_bins")):
            s, o = f(d.readout, d[col]), f(d.readout, obs[kind].reindex(d.index))
            res[meth, kind] = (s[0], s[1], o[0], o[1], abs(s[0] - 0.79) <= 0.079 and abs(o[0] - 0.73) <= 0.073, s[0] > 0 and o[0] > 0 and max(s[1], o[1]) < 0.05)
    return res
rows = [(n, i, *k, *v) for n, i, r in over_seeds(cors) for k, v in r.items()]
d = pd.DataFrame(rows, columns=["reading", "seed", "correlation", "AUROC from", "R sim", "p sim", "R obs", "p obs", "both in tolerance", "both p < 0.05"])
print(d[d.seed == 0].round(3).to_string(index=False))
q = d[d.reading.str.startswith("main: ")]
print("\\nMain reading over the five seeds:")
print(q.groupby(["correlation", "AUROC from"])[["R sim", "p sim", "R obs", "p obs"]].agg(["min", "max"]).round(3).to_string())
print(q.groupby(["correlation", "AUROC from"])[["both in tolerance", "both p < 0.05"]].sum().to_string())
fig, axes = plt.subplots(1, 2, figsize=(7, 2.9), sharex=True)
for ax, v, t_, c in ((axes[0], main["sim auroc"], "Simulated", BLUE), (axes[1], obs["ratings"].reindex(main.index), "Observed", ORANGE)):
    ax.plot(main.readout, v, "o", color=c)
    r = st.spearmanr(main.readout, v)
    ax.set(title=f"{t_}: Spearman R = {r[0]:.2f}, p = {r[1]:.3f}", xlabel="Fitted readout time (s)", ylabel="AUROC")
plt.show()""",["claim:model-readout-auroc"])
result("model-readout-auroc")

claim("figs2-model-controls")
code("""rows = []
for i in range(5):
    r = rhos(table("controls", i))
    rows.append(dict(seed=i, **{k: r[k].statistic for k in MEASURES}, passed=sum(r[k].statistic > 0.6 and r[k].pvalue < 0.05 for k in MEASURES)))
print("Controls, 12 people of Model/config.m: Spearman rho of observed and simulated values")
print(pd.DataFrame(rows).round(3).to_string(index=False))
c0 = table("controls", 0)
r = rhos(c0)
print("p values, claim's seed:", {k: float(f"{v.pvalue:.2g}") for k, v in r.items()})
print(c0[["trials", "errors", "bound", "drift", "nd", "thr", "readout", "post"]].round(3).to_string())
fig, axes = plt.subplots(1, 3, figsize=(9, 3.1))
for ax, ks, t_ in zip(axes, (MEASURES[:2], MEASURES[2:3], MEASURES[3:]), ("Mean decision time (s)", "Accuracy", "Share of high confidence")):
    v = c0[[o + k for k in ks for o in ("obs ", "sim ")]].to_numpy()
    lim = (np.nanmin(v) - 0.05, np.nanmax(v) + 0.05)
    ax.plot(lim, lim, color=GREY)
    for k, c in zip(ks, (BLUE, ORANGE)):
        ax.plot(c0["obs " + k], c0["sim " + k], "o", color=c, label=f"{k.split('_')[-1]}: rho = {r[k].statistic:.2f}")
    ax.set(title=t_, xlabel="Observed", ylabel="Simulated", xlim=lim, ylim=lim)
    ax.legend()
fig.suptitle("Healthy controls")
plt.show()""",["claim:figs2-model-controls"])
result("figs2-model-controls")

claim("fig5-simulated-confidence-traces")
code("""# Patients with channels in the region and confidence data (Model/config.m, selsubConf).
GROUPS = {"all 15": m.MODEL_SUBS, "pSMA patients": ["sub-03", "sub-13"], "insula patients": ["sub-01", "sub-03", "sub-07", "sub-18", "sub-19"]}
T = np.arange(-500, 501)
def mean_traces(i, kind, who, g="patients", key=("median", "dect")):
    tr = [p["conf"][key]["traces"][kind] for p in fits[g, i] if p["key"] in GROUPS[who]]
    return np.nanmean([h for h, _ in tr], 0), np.nanmean([l for _, l in tr], 0)
rows = []
for n, (g, sp, tm) in READINGS.items():
    for i in range(5):
        if (sp, tm) not in fits[g, i][0]["conf"]:
            continue
        for who in GROUPS:
            d = {k: np.subtract(*mean_traces(i, k, who, g, (sp, tm))) for k in ("cut", "cont", "cut_code", "cont_code")}
            for a, b_, delay in (("cut", "cont", "Methods"), ("cut_code", "cont_code", "code, 50 ms")):
                x, y = d[a], d[b_]
                rows.append(dict(reading=n, seed=i, patients=who, delay=delay, peak1_ms=T[np.nanargmax(x)], end1=x[-1] / np.nanmax(x), peak2_ms=T[np.nanargmax(y)], end2=y[-1] / np.nanmax(y),
                                 first=bool(T[np.nanargmax(x)] < 0 and abs(x[-1]) < 0.1 * np.nanmax(x)), second=bool(T[np.nanargmax(y)] > 0 and y[-1] > 0)))
d = pd.DataFrame(rows)
print("peak: time of the largest high minus low difference; end: difference at 500 ms over the peak.")
print("first: accumulation removed after the decision; second: accumulation goes on.\\n")
print(d[d.seed == 0].round(2).to_string(index=False))
print("\\nSeeds (of 5) in which each part holds, main reading:")
print(d[d.reading.str.startswith("main: ")].groupby(["delay", "patients"])[["first", "second"]].sum().to_string())
fig, axes = plt.subplots(1, 4, figsize=(11, 2.8), sharey=True)
for ax, (kind, who, t_) in zip(axes, (("cut", "all 15", "Stops at the decision, all 15"), ("cut", "pSMA patients", "Stops, 2 pSMA patients"), ("cont", "all 15", "Goes on, all 15"), ("cont", "insula patients", "Goes on, 5 insula patients"))):
    h, l = mean_traces(0, kind, who)
    ax.plot(T, h, color=ORANGE, label="high confidence")
    ax.plot(T, l, color=BLUE, label="low confidence")
    ax.axvline(0, color=GREY, lw=1)
    ax.set(title=t_, xlabel="Time from movement (ms)")
axes[0].set_ylabel("Winner minus loser (scaled)")
fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncols=2)
plt.show()""",["claim:fig5-simulated-confidence-traces"])
result("fig5-simulated-confidence-traces")

claim("fig6b-com-timing-model")
code("""cm = beh[m.keep(beh) & (beh.com == 1)]
seen = {s: (g.com_rel - g.dt).to_numpy() for s, g in cm.groupby("sub")}
enough = [s for s in m.MODEL_SUBS if len(seen[s]) >= 10]
B = rm.BINS[:9]
def compare(group, i, who):
    p = [x for x in fits[group, i] if x["key"] in who]
    o, s = np.array([rm.com_histogram(seen[x["key"]]) for x in p]), np.array([rm.com_histogram(x["com_times"]) for x in p])
    half = lambda h: st.t.ppf(0.975, len(h) - 1) * h.std(0, ddof=1) / np.sqrt(len(h))
    ok = np.abs(o.mean(0) - s.mean(0)) <= half(o) + half(s)
    return o.mean(0)[:9], half(o)[:9], s.mean(0)[:9], half(s)[:9], ok[:9]
for g, label in (("patients", "main"), ("patients, CoM kept", "CoM trials kept in the fit")):
    for who, S in (("15 patients", m.MODEL_SUBS), (f"{len(enough)} with 10 or more CoM", enough)):
        print(f"{label:28s} {who:26s} bins (of 9, 0 to 2 s) whose 95% CIs overlap, by seed:", [int(compare(g, i, S)[4].sum()) for i in range(5)])
o, ho, s, hs, ok = compare("patients", 0, m.MODEL_SUBS)
print(pd.DataFrame(dict(bin_s=B, observed=o, obs_ci=ho, simulated=s, sim_ci=hs, overlap=ok)).round(3).to_string(index=False))
print("CoM trials:", {k: len(v) for k, v in seen.items() if k in m.MODEL_SUBS})
print("Share of observed onsets beyond 2.125 s, mean over patients:", np.mean([(seen[k] > 2.125).mean() for k in m.MODEL_SUBS]).round(3), "(not drawn)")
fig, ax = plt.subplots(figsize=(6, 3))
ax.bar(B, o, 0.2, yerr=ho, color="#cccccc", capsize=3, label="observed, mean and 95% CI")
ax.plot(B, s, color=BLUE, marker="o", label="simulated")
ax.fill_between(B, s - hs, s + hs, color=BLUE, alpha=0.2)
for x, k in zip(B, ok):
    if not k:
        ax.text(x, max(o.max(), s.max()) + 0.1, "x", ha="center", color=INK)
ax.set(title="Onset of changes of mind after the decision, 15 patients\\n(x: the intervals do not overlap)", xlabel="Time after the decision (s)", ylabel="Share of CoM", ylim=(0, None))
ax.legend()
plt.show()""",["claim:fig6b-com-timing-model"])
result("fig6b-com-timing-model")

claim("figs1d-com-timing-not-correlated")
code("""def timing(group, i, S):
    p = [x for x in fits[group, i] if x["key"] in S]
    return np.array([(seen[x["key"]].mean(), x["com_times"].mean()) for x in p])
for g, label in (("patients", "main"), ("patients, CoM kept", "CoM trials kept in the fit")):
    for who, S in ((f"{len(enough)} with 10 or more CoM", enough), ("15 patients", m.MODEL_SUBS)):
        r = [st.spearmanr(*timing(g, i, S).T) for i in range(5)]
        print(f"{label:28s} {who:26s} R by seed {[round(x[0], 2) for x in r]}, p {[round(x[1], 2) for x in r]}")
v = timing("patients", 0, enough)
print("Mean onset (s): observed", v[:, 0].mean().round(2), " simulated", v[:, 1].mean().round(2))
n = len(v)
print(f"With {n} patients, a two-sided test at 0.05 needs |R| of about {st.t.ppf(0.975, n - 2) / np.sqrt(n - 2 + st.t.ppf(0.975, n - 2)**2):.2f}.")
fig, ax = plt.subplots(figsize=(3.6, 3.3))
ax.plot([0, 2], [0, 2], color=GREY)
ax.plot(*v.T, "o", color=BLUE)
r = st.spearmanr(*v.T)
ax.set(title=f"Mean CoM onset, {n} patients\\nR = {r[0]:.2f}, p = {r[1]:.2f}", xlabel="Observed (s)", ylabel="Simulated (s)", xlim=(0, 2), ylim=(0, 2))
plt.show()
print("Points outside the axes:", int((v > 2).any(axis=1).sum()))
print(f"Notebook run time {time.time() - t0:.0f} s")""",["claim:figs1d-com-timing-not-correlated"])
result("figs1d-com-timing-not-correlated")
md("@@summaryA@@")
save("behaviour_and_race_model.ipynb")
E
cat > $TMPDIR/w/build.py <<'E'
import json,yaml,os,re,sys,textwrap
E='entries/goueytes-2025/'
CL={c['id']:c for c in yaml.safe_load(open(E+'../../claims/goueytes-2025.yaml'))['claims']}
try:
    TX={}
    cur=None
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'text.md')):
        if l.startswith('@@'): cur=l.strip().strip('@');TX[cur]=''
        elif cur: TX[cur]+=l
except FileNotFoundError: TX={}
cells=[]
def lines(s): return s.splitlines(True)
def _id(): return f"c{len(cells):03d}"
def md(s):
    s=s.strip('\n')
    s=re.sub(r'@@([\w:-]+)@@',lambda k:TX.get(k[1],f'TODO {k[1]}\n').strip('\n'),s)
    cells.append(dict(cell_type='markdown',id=_id(),metadata={},source=lines(s)))
def code(s,tags=None): cells.append(dict(cell_type='code',id=_id(),metadata=dict(tags=tags) if tags else {},execution_count=None,outputs=[],source=lines(s.strip('\n'))))
def claim(i):
    c=CL[i]; md(f"## {i}\n\n> "+"\n> ".join(textwrap.wrap(c['statement'],110))+f"\n\nSource: {c['source']}.")
def result(i): md(f"@@{i}@@")
def save(n):
    json.dump(dict(cells=cells,metadata=dict(kernelspec=dict(display_name='Python 3',language='python',name='python3'),language_info=dict(name='python')),nbformat=4,nbformat_minor=5),open(E+n,'w'),indent=1,ensure_ascii=False)
E
cd $TMPDIR/w && v/bin/python -c "import yaml" 2>&1; python3 -c "import yaml" && python3 nbA.py && ls -la ../w/*.py | wc -l; cat .gitignore; head -8 papers/datasets/goueytes-2025.yaml; grep -n "fouke" -r  --include=*.yaml -l | head
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
29
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -m5 -i "goueytes" paper/*.txt | cut -c1-600; cd $TMPDIR/w && (uv pip install -q -p v/bin/python nbclient ipykernel nbformat pyyaml 2>&1 | tail -2); cat > runnb.py <<'E'
import sys,nbformat,time,os,base64,re
from nbclient import NotebookClient
E='entries/goueytes-2025/'
n=sys.argv[1];nb=nbformat.read(E+n,4);t=time.time()
try: NotebookClient(nb,timeout=3600,kernel_name='python3',resources=dict(metadata=dict(path=E))).execute()
except Exception as e: print('ERR',str(e)[-2500:])
nbformat.write(nb,'out_'+n);d='fig_'+n[:4];os.makedirs(d,exist_ok=True)
with open('out_'+n[:4]+'.txt','w') as f:
    for c in nb.cells:
        if c.cell_type!='code': continue
        tg=(c.metadata.get('tags') or ['-'])[0];f.write(f'\n######## {tg}\n');k=0
        for o in c.outputs:
            if o.output_type=='stream': f.write(o.text)
            elif 'data' in o and 'image/png' in o['data']: open(f"{d}/{tg.replace(':','_')}_{k}.png",'wb').write(base64.b64decode(o['data']['image/png']));k+=1
            elif o.output_type=='error': f.write('ERROR '+o.evalue)
print('done',time.time()-t)
E
export JUPYTER_PATH=$PWD/v/share/jupyter PATH=$PWD/v/bin:$PATH JUPYTER_RUNTIME_DIR=$PWD/rt MPLCONFIGDIR=$PWD/mpl; mkdir -p rt; python runnb.py behaviour_and_race_model.ipynb; wc out_beha.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/Goueytes D, Gouret F, and others (2025)\./Goueytes et al. (2025)./; s/g\.conf, g\.dt, g\.click\]/g.conf, g["dt"], g.click]/' nbA.py; sed -i 's/timeout=3600,/timeout=3600,allow_errors=True,/' runnb.py; export JUPYTER_PATH=$PWD/v/share/jupyter PATH=$PWD/v/bin:$PATH JUPYTER_RUNTIME_DIR=$PWD/rt MPLCONFIGDIR=$PWD/mpl; python nbA.py; python runnb.py behaviour_and_race_model.ipynb 2>/dev/null; grep -n "^ERROR" -B2 out_beha.txt; sed -n 1,210p out_beha.txt | cut -c1-230
```

```
done 679.6267540454865

######## -
ds006253 snapshot 1.0.3: 201 files. Behaviour tables read (id per file):
  derivatives/beh/sub-01/ses-01/sub-01_beh.csv  SHA256E-s79241--e586c553af690611c6d141ca...
  derivatives/beh/sub-02/ses-01/sub-02_beh.csv  SHA256E-s54700--3f63cbc5f2c08f3be85da847...
  derivatives/beh/sub-03/ses-01/sub-03_beh.csv  SHA256E-s77070--f885a95a8e391582b54c8443...
  derivatives/beh/sub-04/ses-01/sub-04_beh.csv  SHA256E-s79043--53f0e9c6326193514e927bf3...
  derivatives/beh/sub-05/ses-01/sub-05_beh.csv  SHA256E-s76257--cd4e628fad0944d4aa59bde8...
  derivatives/beh/sub-06/ses-01/sub-06_beh.csv  SHA256E-s78899--1d3fbc1e97e2fff2c001fa17...
  derivatives/beh/sub-07/ses-01/sub-07_beh.csv  SHA256E-s79173--7357d2f4eb1f41671aa8b37e...
  derivatives/beh/sub-08/ses-01/sub-08_beh.csv  SHA256E-s79018--1e0e3b4d6ace9f73f4e1a6c9...
  derivatives/beh/sub-09/ses-01/sub-09_beh.csv  SHA256E-s77771--7185b412b41054033f1b12b0...
  derivatives/beh/sub-10/ses-01/sub-10_beh.csv  SHA256E-s66503--8d3698ae5a13aa4b3171909e...
  derivatives/beh/sub-12/ses-01/sub-12_beh.csv  SHA256E-s68377--4acfadae4e112b9c77d94bab...
  derivatives/beh/sub-13/ses-01/sub-13_beh.csv  SHA256E-s46754--983eaf8b52b2be87f44a9ed7...
  derivatives/beh/sub-14/ses-01/sub-14_beh.csv  SHA256E-s51540--e940f5ef5cf23c06b6e83afb...
  derivatives/beh/sub-16/ses-01/sub-16_beh.csv  SHA256E-s70914--79595a041a6c42251a91b0a7...
  derivatives/beh/sub-17/ses-01/sub-17_beh.csv  SHA256E-s73118--de1ca44a6a69631d2d871248...
  derivatives/beh/sub-18/ses-01/sub-18_beh.csv  SHA256E-s74059--f5a69ae203af92352943453c...
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 210,520p out_beha.txt | cut -c1-260; v/bin/python - <<'E'
from dev import *
print(m.get_bytes(F['README']['urls'][0]).decode()[:6000])
E
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bh388ry8c.txt

Preview (first 2KB):
                         trials        participants  n  CoM %   sd  within 8.68 to 10.60
      (i) method A, errors kept          (a) all 21 21   9.64 6.01                  True
      (i) method A, errors kept  (b) 10 or more CoM 15  11.90 5.32                 False
      (i) method A, errors kept (c) 15 of the model 15  11.17 5.81                 False
      (i) method A, errors kept       pooled trials 21  10.39  NaN                  True
(i) without the confidence rule          (a) all 21 21  10.15 5.54                  True
(i) without the confidence rule  (b) 10 or more CoM 16  12.06 4.50                 False
(i) without the confidence rule (c) 15 of the model 15  11.25 5.14                 False
(i) without the confidence rule       pooled trials 21  10.77  NaN                 False
(ii) all trials with a response          (a) all 21 21  11.49 5.45                 False
(ii) all trials with a response  (b) 10 or more CoM 20  11.95 5.16                 False
(ii) all trials with a response (c) 15 of the model 15  12.84 5.31                 False
(ii) all trials with a response       pooled trials 21  11.24  NaN                 False

By participant (%): {'sub-14': 0.0, 'sub-17': 2.3, 'sub-05': 2.9, 'sub-09': 3.0, 'sub-01': 4.5, 'sub-03': 5.8, 'sub-16': 6.1, 'sub-07': 8.3, 'sub-10': 9.2, 'sub-04': 9.3, 'sub-02': 9.5, 'sub-22': 9.7, 'sub-23': 9.7, 'sub-19': 9.8, 'sub-18': 11.8, 'sub-21': 11.

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,175p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bh388ry8c.txt
```

```
com                                                                                                                        
0      77.2    80.0    82.1    78.2    81.3    74.7    74.1    84.4    73.9    75.0    76.7    77.7    75.1    73.6    75.0
1      54.5    90.0    66.7    65.2    92.3    81.0    70.4    53.8    75.0    76.0    75.0    80.0    55.6    53.8    84.2 
Lower with CoM: 8 of 15

######## claim:com-confidence
10 or more CoM (main)                                      all                        15 patients: beta = -4.871 (SE 0.604), p = 7.4e-16, within -4.872 +/- 0.487: True
10 or more CoM (main)                                      without the four excluded  13 patients: beta = -5.197 (SE 0.683), p = 2.8e-14, within -4.872 +/- 0.487: True
more than 10 CoM                                           all                        14 patients: beta = -4.947 (SE 0.619), p = 1.4e-15, within -4.872 +/- 0.487: True
more than 10 CoM                                           without the four excluded  12 patients: beta = -5.298 (SE 0.704), p = 5.2e-14, within -4.872 +/- 0.487: True
10 or more, trials with 2 s of signal (the code's table)   all                        15 patients: beta = -4.872 (SE 0.604), p = 7.5e-16, within -4.872 +/- 0.487: True
10 or more, trials with 2 s of signal (the code's table)   without the four excluded  13 patients: beta = -5.197 (SE 0.683), p = 2.8e-14, within -4.872 +/- 0.487: True
10 or more, without the confidence rule                    all                        16 patients: beta = -7.142 (SE 0.868), p = 1.9e-16, within -4.872 +/- 0.487: False
10 or more, without the confidence rule                    without the four excluded  13 patients: beta = -4.873 (SE 0.850), p = 1e-08, within -4.872 +/- 0.487: True
Confidence without and with CoM:
 sub  sub-01  sub-02  sub-03  sub-04  sub-06  sub-07  sub-08  sub-10  sub-12  sub-13  sub-18  sub-20  sub-21  sub-22  sub-23
com                                                                    
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 176,420p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bh388ry8c.txt
```

```
correlation AUROC from                                                      
Pearson     ratings     0.720  0.841   0.0  0.002  0.578  0.796   0.0  0.024
            two bins    0.721  0.836   0.0  0.002  0.589  0.840   0.0  0.021
Spearman    ratings     0.690  0.933   0.0  0.004  0.519  0.862   0.0  0.047
            two bins    0.618  0.917   0.0  0.014  0.600  0.934   0.0  0.018
                        both in tolerance  both p < 0.05
correlation AUROC from                                  
Pearson     ratings                     3              5
            two bins                    2              5
Spearman    ratings                     1              5
            two bins                    1              5

######## claim:figs2-model-controls
Controls, 12 people of Model/config.m: Spearman rho of observed and simulated values
 seed  dt_correct  dt_error  accuracy  high_correct  high_error  passed
    0       0.937     0.657     0.594         0.972       0.874       4
    1       0.937     0.601     0.483         0.986       0.769       4
    2       0.972     0.776     0.825         0.986       0.832       5
    3       0.993     0.769     0.706         1.000       0.755       5
    4       0.979     0.825     0.734         0.986       0.944       5
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='nbA.py';s=open(p).read()
s=s.replace('print("t test against 0.5:", np.round(st.ttest_1samp(a, 0.5), 4))','''print("No AUROC (no error trials):", list(a.index[a.isna()]))
a = a.dropna()
print("t test against 0.5:", np.round(st.ttest_1samp(a, 0.5), 5))''')
s=s.replace("rule, len(a), a.mean()","rule, a.count(), a.mean()")
s=s.replace('title="AUROC of confidence for accuracy (17 patients, no CoM)"','title=f"AUROC of confidence for accuracy ({len(a)} patients, no CoM)"')
s=s.replace('print("Columns named in the README:", [c for c in ("flag_chmind", "ch_mind", "conf_mat", "coh", "stim_int", "stim_dir", "vmax", "mv_onset") if c in readme])','''import re
words = set(re.findall(r"[A-Za-z_0-9]+", readme.lower()))
cols = [c for c in beh.columns if c not in ("sub", "i", "dt", "click", "com", "com_rel", "artifact")]
print("Columns the README names:", [c for c in cols if c.lower() in words])
print("Columns it does not:", [c for c in cols if c.lower() not in words])
print("README:", re.search(r"[^,]*stim_int\\)", readme)[0].strip())''')
s=s.replace('''code("""# Change-of-mind onset against movement onset.''','''code("""# Trials the authors marked as artifacts (Analysis/subject_ids.txt in the code) are in the files, unmarked.
print("README:", re.search(r"The data provided were screened[^.]*\\\\.", readme)[0])
share = 100 * beh.groupby("sub").artifact.mean()
print("Trials listed as artifacts and present in the dataset:", int(beh.artifact.sum()), "of", len(beh), f"({beh.artifact.mean():.1%})")
print("By participant (%):", share.round(1).to_dict())
print("Columns that could mark them:", [c for c in beh.columns if c != "artifact" and ("art" in c or "bad" in c or "rej" in c)])
fig, ax = plt.subplots(figsize=(6.5, 2.7))
ax.bar(share.index.str[4:], share, color=ORANGE)
ax.axhline(0, color=INK)
ax.set(title="Trials listed as artifacts in the code and still in the dataset\\\\n(a screened dataset would have 0%)", xlabel="Participant", ylabel="% of trials")
plt.show()""",["finding-artifact-trials"])
code("""# Change-of-mind onset against movement onset.''')
open(p,'w').write(s)
E
cat > nbB.py <<'E'
from build import md,code,claim,result,save
md("""# Goueytes et al. (2025) on OpenNeuro ds006253: high-gamma activity

**Paper.** Goueytes et al. (2025). Evidence accumulation in the pre-supplementary motor area and insula drives
confidence and changes of mind. *Nature Communications* 16, 6998.
[doi:10.1038/s41467-025-61744-8](https://doi.org/10.1038/s41467-025-61744-8). The claims were written from the
version of record with its Methods and legends, the Supplementary Information and the paper's code
(gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e, "the code"). "Method A" to "Method I" are the shared methods
in the opening comment of `claims/goueytes-2025.yaml`.

**Dataset.** [OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3,
doi:10.18112/openneuro.ds006253.v1.0.3. The paper cites snapshot 1.0.1, in which sub-02 has no changes of mind marked;
`behaviour_and_race_model.ipynb` shows the difference. Every other data file is the same in both.

**This notebook** uses `derivatives/hga` (high-gamma activity, HGA), `derivatives/beh`, `derivatives/anat` and
`derivatives/velocities`. The ids of the files read are printed by the first cell. The raw recordings are not in the
dataset, so the preprocessing (Method C) is taken as deposited.

**Outside input.** The artifact trials, the channels moved to the insula after a look at the MRI and the channels
removed are listed only in the code (`Analysis/subject_ids.txt`, `cf.py`). They are in `metardk.py`.

| Claim | Status |
|---|---|
| responsive-channels, channels-higher-for-correct, channels-outside-rois | tested |
| ea-candidate-channels, fig2-ea-channels-all-regions, figs14-no-positive-correlation-at-decision | tested |
| confidence-channels-before-decision, fig3-confidence-channels-after-decision, confidence-channels-after-decision-frontal, confidence-channels-overlap-windows, confidence-channels-outside-ea, confidence-stronger-than-decision-time | tested |
| fig4-roi-evidence-accumulation, table1-roi-no-evidence-accumulation, fig4d-peak-latency-after-stimulus, fig4d-peak-before-or-after-decision, table1-roi-ea-postdecisional | tested |
| fig5-roi-confidence, table1-roi-no-confidence, fig5-confidence-early-profile, fig5-confidence-late-profile, roi-both-markers-psma-insula | tested |
| roi-effects-with-decision-time-interaction, roi-effects-with-mouse-velocity, figs7-sensory-evidence-covariate, results-without-exclusions, standardized-confidence-effects, figs5-roi-accuracy | tested |
| fig6c-roi-com, com-ea-channels-no-effect | tested |
| no-signature-of-motion-direction, no-common-code-ea-com | blocked: no method in the paper, the supplement or the code |
""")
code("""import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[v] = "1"          # many small fits: one linear-algebra thread per process
import io
import json
import re
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st
import statsmodels.formula.api as smf

import metardk as m
import regions as R
from figures import AQUA, BLUE, GREY, INK, ORANGE, null_hist, region_panels

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
t0 = time.time()
files = m.list_files()
beh = m.load_behaviour(files)
data = m.load_all(files, beh)
R.setup(files, beh, data)
R.G["vel"] = dict(zip(m.SUBS, R.pmap(R.load_velocity, m.SUBS)))
print(f"{m.DATASET} snapshot {m.TAG}, loaded in {time.time() - t0:.0f} s. Files read (path, id):")
for s in m.SUBS:
    for p in (m.beh_path(s), m.hga_path(s), m.vel_path(s), [f for f in files if f.startswith(f"derivatives/anat/{s}/")][0]):
        print(" ", p, files[p]["id"][:36] + "...")""")
md("""## Data check

Each check is stated under its output.""")
code("""info = pd.DataFrame([data[s]["info"] for s in m.SUBS]).set_index("sub")
ch_all = pd.concat([data[s]["ch"] for s in m.SUBS], ignore_index=True)
info["moved"] = ch_all[(ch_all.roi == "Insula") & (ch_all.roi_atlas != "Insula")].groupby("sub").size()
print(info.drop(columns=["time0"]).round(4).fillna(0).to_string())
print("\\nfs: sampling rate in the file (Hz). vmin, vmax: HGA relative to baseline. max_len_diff: largest difference (s) between a trial's")
print("length in the HGA file and trial_offset - trial_onset. n_main, n_norule, n_dt6: trials of Method A, without the confidence rule, with DT up to 6 s.")
on = beh.stim_onset - beh.trial_onset
print("stim_onset - trial_onset (s):", on.min().round(4), "to", on.max().round(4))
# Do HGA trials and table rows pair up? Compare trial lengths with the rows as stored and shifted by one.
rows = []
for s in m.SUBS:
    L = data[s]["left"] + (R.G["beh"][s].stim_onset - R.G["beh"][s].trial_onset).to_numpy()
    d = (R.G["beh"][s].trial_offset - R.G["beh"][s].trial_onset).to_numpy()
    rows.append((s, np.median(np.abs(L - d)), np.median(np.abs(L[1:] - d[:-1]))))
rows = pd.DataFrame(rows, columns=["sub", "as stored", "shifted by one"]).set_index("sub")
print("\\nMedian length difference (s), HGA trial against table row: as stored", rows["as stored"].max().round(5), "at most; shifted by one trial", rows["shifted by one"].min().round(3), "at least")
# The fast slope against numpy's own line fit, for one channel.
s, tr = "sub-03", R.trials("sub-03")[:5]
x = data[s]["X"][:1]
dt = R.G["beh"][s].dt.to_numpy()[tr]
n = [int((d + 0.5) * 512) - 256 for d in dt]
print("Slopes of five trials, helper:", np.diagonal(m.slope_table(x, tr, dt)[0]).round(5), " numpy.polyfit:", np.round([np.polyfit(np.arange(k) / 512, x[0, t, 256:256 + k], 1)[0] for k, t in zip(n, tr)], 5))""",["sanity"])
code("""# HGA on the clock of the trial table: responsive channels around the stimulus and around the movement.
C = R.channel_table()
I = C[C.inside & (C.p_a_main < 0.05)].reset_index(drop=True)
traces = {"stimulus": [], "movement": [], "movement, DT of another trial": []}
for s in I["sub"].unique():
    tr, X = R.trials(s), R.signal(s, list(I.ch[I["sub"] == s]))
    dt = R.G["beh"][s].dt.to_numpy()[tr]
    traces["stimulus"] += list(np.nanmean(m.epochs(X, 0 * dt, 0.5, 1, tr), 1))
    traces["movement"] += list(np.nanmean(m.epochs(X, dt, 0.5, 0.5, tr), 1))
    traces["movement, DT of another trial"] += list(np.nanmean(m.epochs(X, np.roll(dt, 1), 0.5, 0.5, tr), 1))
fig, axes = plt.subplots(1, 2, figsize=(7.5, 2.8), sharey=True)
for ax, ks, t_ in ((axes[0], ["stimulus"], "stimulus"), (axes[1], ["movement", "movement, DT of another trial"], "movement")):
    for k, c in zip(ks, (BLUE, GREY)):
        v = np.array(traces[k])
        T = np.arange(v.shape[1]) / 512 * 1000 - 500
        ax.plot(T, v.mean(0), color=c, label=k)
        ax.fill_between(T, v.mean(0) - st.sem(v), v.mean(0) + st.sem(v), color=c, alpha=0.2)
    ax.axvline(0, color=INK, lw=1)
    ax.set(title=f"Around the {t_}", xlabel="Time (ms)", ylabel="HGA (baseline = 1)")
axes[1].legend()
fig.suptitle(f"Mean of {len(I)} responsive channels, correct trials (band: SE over channels)")
plt.show()
v = np.array(traces["stimulus"]).mean(0)
print("Mean HGA 500 to 0 ms before the stimulus", v[:256].mean().round(3), "; 200 to 1000 ms after", v[358:768].mean().round(3))
for k in ("movement", "movement, DT of another trial"):
    w = np.array(traces[k]).mean(0)
    print(f"{k}: range of the mean from -500 to 500 ms {np.ptp(w):.3f}")
# Velocity: does the mouse start at the decision time?
up = []
for s in m.SUBS:
    d = R.G["vel"][s]
    v = np.nan_to_num(d["v"][d["row"]])
    for k, dt in enumerate(R.G["beh"][s].dt):
        i = int(round(dt * 60))
        if 12 <= i < v.shape[1] - 12:
            up.append(v[k, i - 12:i + 13])
up = np.array(up)
print("Median mouse speed from 200 ms before to 200 ms after DT, every 50 ms:", np.median(up, 0)[::3].round(2))""",["sanity"])
md("@@checkB@@")
code("""# Velocity files with more rows than the trial table and no trial number: rows are not in step with the trials.
bad = [s for s in m.SUBS if len(R.G["vel"][s]["v"]) != len(R.G["beh"][s])]
print("Rows in every other velocity file equal the trials:", all(len(R.G["vel"][s]["v"]) == len(R.G["beh"][s]) for s in m.SUBS if s not in bad))
fig, axes = plt.subplots(2, 4, figsize=(10, 4.8), sharex=True, sharey=True)
for s, ax in zip(bad, axes.T):
    d, click = R.G["vel"][s], R.G["beh"][s].click.to_numpy()
    raw, fixed = d["length"][:len(click)], d["length"][d["row"]]
    print(f"{s}: {len(d['v'])} rows, {len(click)} trials. |row length - click time| (s): row i for trial i, median {np.median(np.abs(raw - click)):.3f};",
          f"rows matched in order by length, median {np.median(np.abs(fixed - click)):.3f}, 95th percentile {np.percentile(np.abs(fixed - click), 95):.3f}, above 0.1 s in {np.sum(np.abs(fixed - click) > 0.1)} trials")
    for a, v, c, t_ in ((ax[0], raw, ORANGE, "row i for trial i"), (ax[1], fixed, BLUE, "rows matched by length")):
        a.plot([0, 8], [0, 8], color=GREY, lw=1)
        a.plot(click, v, ".", color=c, ms=4)
        a.set_title(f"{s}, {t_}", fontsize=9)
        a.set(xlim=(0, 8), ylim=(0, 8))
    ax[1].set_xlabel("Click time in the trial table (s)")
axes[0, 0].set_ylabel("Length of velocity row (s)")
axes[1, 0].set_ylabel("Length of velocity row (s)")
fig.suptitle("Top: velocity rows taken by number. Bottom: after matching. Right would be the diagonal.")
plt.show()
good = [np.median(np.abs(R.G["vel"][s]["length"] - R.G["beh"][s].click)) for s in m.SUBS if s not in bad]
print("Same median in the other 17 files: largest", np.max(good).round(4), "s")""",["finding-velocity-rows"])
code("""# sub-05 has no raw-level files; the electrode coordinates of the others are labelled in the wrong unit.
raw = {s: sorted(f.split("_")[-1] for f in files if f.startswith(f"{s}/")) for s in m.SUBS + ["sub-11"]}
print("Files outside derivatives, sub-04:", raw["sub-04"], "\\nsub-05:", raw["sub-05"])
print("Participants without them:", [s for s in raw if not raw[s]])
old = m.list_files("1.0.0")
print("sub-05 in snapshot 1.0.0:", sorted(f.split("_")[-1] for f in old if f.startswith("sub-05/")))
print("In 1.0.1:", sum(f.startswith("sub-05/") for f in m.list_files("1.0.1")), "files")""",["finding-sub05-files"])
code("""out = []
for s in [x for x in m.SUBS if x != "sub-05"]:
    cs = json.loads(m.get_bytes(files[[f for f in files if f.startswith(s + "/") and f.endswith("coordsystem.json")][0]]["urls"][0]).decode("utf-8-sig"))
    f = [f for f in files if f.startswith(f"{s}/") and f.endswith("electrodes.tsv") and "mni" not in f.lower()] or [f for f in files if f.startswith(f"{s}/") and f.endswith("electrodes.tsv")]
    e = pd.read_csv(io.BytesIO(m.get_bytes(files[f[0]]["urls"][0])), sep="\\t", encoding="utf-8-sig")
    an = m.load_anatomy(files, s)
    d = [np.abs(np.array(json.loads(an.MNI[n.lower()]), float) - r).max() for n, r in zip(e["name"].astype(str), e[["x", "y", "z"]].to_numpy()) if n.lower() in an.index and str(an.MNI[n.lower()]).startswith("[")]
    out.append((s, cs.get("iEEGCoordinateSystem"), cs.get("iEEGCoordinateUnits"), e[["x", "y", "z"]].abs().max().max(), len(d), np.nanmax(d) if d else np.nan))
print(pd.DataFrame(out, columns=["sub", "stated system", "stated unit", "largest |coordinate|", "contacts compared", "largest difference from derivatives/anat MNI"]).round(3).to_string(index=False))""",["finding-coordinates-unit"])
code("""p = pd.read_csv(io.BytesIO(m.get_bytes(files["participants.tsv"]["urls"][0])), sep="\\t", encoding="utf-8-sig")
print("participants.tsv:", p.shape, "columns", list(p.columns), "; cells that are n/a or empty outside the id:", f"{p.iloc[:, 1:].isna().mean().mean():.0%}")
rates = {}
for s in [x for x in m.SUBS if x != "sub-05"]:
    c = pd.read_csv(io.BytesIO(m.get_bytes(files[[f for f in files if f.startswith(s + "/") and f.endswith("channels.tsv")][0]]["urls"][0])), sep="\\t", encoding="utf-8-sig")
    rates.setdefault(tuple(sorted(c.sampling_frequency.dropna().unique())), []).append(s[4:])
print("sampling_frequency in channels.tsv (Hz):", {k: len(v) for k, v in rates.items()}, "participants; in the HGA files:", info.fs.unique())
readme = m.get_bytes(files["README"]["urls"][0]).decode("utf8", "replace")
print("README:", re.search(r"\\(average[^)]*\\)", readme)[0])
print("Paper, Methods (sEEG data collection and preprocessing): seven 20 Hz bands from 70 to 148 Hz in the code, which overlap by half")
print("In the dataset and not in the paper: sub-11;", sum("sub-11" in f for f in files), "files, mentioned in the README:", "11" in re.findall(r"sub-(\\d+)", readme))""",["finding-metadata"])
code("""# Channels: what the code's lists and the anatomy tables change.
mv = ch_all[(ch_all.roi == "Insula") & (ch_all.roi_atlas != "Insula") & ch_all.roi_atlas.notna()]
print("Channels moved to the insula by the code's list (atlas region: count):", mv.roi_atlas.value_counts().to_dict())
print("Channels removed by the code's list, by atlas region:", ch_all[ch_all.removed].roi_atlas.value_counts(dropna=False).to_dict())
print("Bipolar pairs across a skipped contact, with no anatomy row of their own (left out, as in the code):", int(((ch_all.label == "") & (ch_all.label_mid != "")).sum()))
gw = ch_all.groupby("sub").gw.apply(lambda x: x.str.contains("Calculated").mean())
print("Participants whose grey or white matter is 'Not Calculated' for every pair:", list(gw.index[gw == 1]))""",["finding-channel-lists"])

md("""## Region models: one run for all claims

Every region model of the claims below is fitted here (Method H), and the sections read the results. The gamma mixed
model is a reimplementation of `glmer` (`metardk.gamma_glmm`). While preparing, its coefficients and standard errors
were compared with lme4 on real designs and agreed to about 1e-4; that comparison is not run here.

"Main" files hand-checked channels under the insula, as the Methods say. "Code's filing" puts evidence-accumulation
(EA) channels back under their atlas label, which changes the IFC and the insula only.""")
code("""base = C[C.inside]
ea = {r: base[(base[f"p_{r}_main"] < 0.05) & R.is_ea(base)] for r in "abc"}
sel = {"errors": base[(base.p_a_main < 0.05) & R.is_ea(base, "errors")], "dt6": base[(base.p_a_dt6 < 0.05) & R.is_ea(base, "dt6")],
       "norule": base[(base.p_a_norule < 0.05) & R.is_ea(base, "norule")]}
specs = {}
def add(name, table, filing, rois=None, variables=("dt", "conf"), cov=None, **kw):
    for roi, chans in R.channels_of(table, filing).items():
        for v in variables:
            for k in ("stim", "move"):
                if rois is None or roi in rois:
                    preds = [v] if cov is None else [v, cov, f"{v}:{cov}"]
                    specs[name, filing, roi, v, k] = dict(channels=chans, preds=preds, kind=k, subs=R.CONF_SUBS if v == "conf" else m.SUBS, **kw)
add("a", ea["a"], "roi")
add("a", ea["a"], "roi_atlas", ("IFC", "Insula"))
add("b", ea["b"], "roi")
add("c", ea["c"], "roi")
add("c", ea["c"], "roi_atlas", ("IFC", "Insula"))
add("vel", ea["a"], "roi", cov="vel", wide=True)
add("vel", ea["a"], "roi_atlas", ("IFC", "Insula"), cov="vel", wide=True)
add("vel by row", ea["a"], "roi", cov="vel", by_row=True)
for f in ("roi", "roi_atlas"):
    add("coh", ea["a"], f, ("pSMA", "IFC", "Insula"), ("dt",), cov="coh")
    add("errors", sel["errors"], f, None if f == "roi" else ("IFC", "Insula"), errors=True)
    add("dt6", sel["dt6"], f, None if f == "roi" else ("IFC", "Insula"), keep=dict(dt_max=6.0))
add("norule", sel["norule"], "roi", keep=dict(conf_rule=False))
no12 = {k: v[v["sub"] != "sub-12"] for k, v in sel.items()}
add("errors, no sub-12", no12["errors"], "roi", ("pSMA", "IFC", "Insula"), errors=True)
add("dt6, no sub-12", no12["dt6"], "roi", ("pSMA", "IFC", "Insula"), keep=dict(dt_max=6.0))
resp = {r: base[base[f"p_{r}_main"] < 0.05].reset_index(drop=True) for r in "abc"}
add("accuracy", resp["a"], "roi", variables=("correct",), errors=True)
t = time.time()
order = sorted(specs, key=lambda k: -len(specs[k]["channels"]))
curves = dict(zip(order, R.pmap(R.region_curve, [specs[k] for k in order])))
print(f"{len(specs)} models over time, {sum(len(c['T']) for c in curves.values() if c)} fits, in {time.time() - t:.0f} s;",
      "fits without a p value:", sum(int((~np.isfinite(c["p"])).sum()) for c in curves.values() if c))
SIGN = dict(dt=-1, conf=1, correct=1)
def full(roi, filing):
    return "roi" if filing == "roi_atlas" and roi not in ("IFC", "Insula") else filing
def eff(name, roi, v, k, filing="roi", j=0, sign=None, **kw):
    key = name, full(roi, filing), roi, v, k
    w = m.fdr_window(k) if name.startswith("vel") and "window" not in kw else kw.get("window")
    return R.effect(curves[key], SIGN[v] if sign is None else sign, j, w)
SHOW = ["n_ch", "n_sub", "sig", "points", "run", "first_ms", "last_ms", "peak_ms", "peak_coef", "peak_q", "min_q", "opposite"]
def report(name, v, kinds=("stim", "move"), filing="roi", rois=m.ROIS):
    r = pd.DataFrame({(roi, k): eff(name, roi, v, k, filing) for roi in rois for k in kinds}).T.reindex(columns=SHOW)
    return r.apply(pd.to_numeric, errors="ignore") if False else r
def pr(t):
    print(t.to_string(float_format=lambda x: f"{x:.3f}" if abs(x) < 10 else f"{x:.0f}"))
print("\\nColumns used below: n_ch channels, n_sub participants, points = corrected points (p < 0.05) with the expected sign (negative for")
print("DT, positive for confidence), run = longest run of them, first and last = their times, peak = largest coefficient of that sign,")
print("opposite = corrected points with the other sign. A region with one channel is skipped, as in the code.")""")

# ------- channels
claim("responsive-channels")
code("""mars = ch_all[ch_all.mars]
enough = info.index[info.n_main >= m.MIN_TRIALS]
print("Participants with fewer than 50 trials, left out of HGA analyses:", [s for s in m.SUBS if s not in enough])
tot = {"any MarsAtlas label": len(mars), "less white matter pairs": int((~mars.white).sum()),
       "same, participants with 50 trials": int((~mars.white & mars["sub"].isin(enough)).sum())}
grey = mars[~mars.white & mars["sub"].isin(enough)]
roi = grey[grey.roi_atlas.notna() & ~grey.removed]
print("Channels in total:", tot, "(paper 1138)")
print("In the regions of interest:", len(roi), "(paper 414); before the code's removals", int(grey.roi_atlas.notna().sum()))
counts = {}
for r, name in (("a", "(a) t test, 500 ms baseline"), ("b", "(b) Mann-Whitney U, -500 to -100 ms"), ("c", "(c) code, t test, -500 to +100 ms"), ("paired", "(a) with a paired test"), ("b2", "(b) two-sided")):
    q = roi[roi[f"p_{r}_main"] < 0.05]
    counts[name] = [len(q), 91.8 <= len(q) <= 112.2, *q.roi.value_counts().reindex(m.ROIS).fillna(0).astype(int)]
d = pd.DataFrame(counts, index=["responsive", "within 102 +/- 10.2", *m.ROIS]).T
print(d.to_string())
print("\\nResponsive channels by participant, (a):", roi[roi.p_a_main < 0.05].groupby("sub").size().to_dict())
fig, ax = plt.subplots(figsize=(6.5, 2.8))
x = np.arange(len(m.ROIS))
n_all = roi.roi.value_counts().reindex(m.ROIS)
ax.bar(x, n_all, 0.7, color="#d5d5d5", label=f"channels in the region ({len(roi)})")
for i, (r, c) in enumerate(zip("abc", (ORANGE, BLUE, AQUA))):
    v = roi[roi[f"p_{r}_main"] < 0.05].roi.value_counts().reindex(m.ROIS)
    ax.bar(x + (i - 1) * 0.22, v, 0.2, color=c, label=f"responsive, ({r}): {int(v.sum())}")
ax.set(title="Channels by region (paper: 414 in the regions, 102 responsive)", xticks=x, xticklabels=m.ROIS, ylabel="Channels")
ax.legend()
plt.show()""",["claim:responsive-channels"])
result("responsive-channels")

claim("channels-higher-for-correct")
code("""acc = {k: R.accuracy(resp["a"], m.seed("channels-higher-for-correct", k)) for k in (0, 1000, 2000, 3000, 4000)}
print("Channels with higher (or lower) HGA after correct than incorrect decisions, 0 to 400 ms after DT, channels of (a):")
for r, name in (("a", "(a) one corrected point"), ("b", "(b) a run of five")):
    for k in ("correct", "error"):
        n = acc[0][0][k, r].sum(1)
        ps = [R.p_count(x[0][k, r].sum(1)[1:], n[0]) for x in acc.values()]
        print(f"  {name:26s} higher for {k:8s} {n[0]:2d} of {len(resp['a'])}; shuffled mean {n[1:].mean():.2f}, 97.5th percentile {np.percentile(n[1:], 97.5):.0f}; p by seed {np.round(ps, 4)}")
for rd in "bc":
    a = R.accuracy(resp[rd], m.seed("channels-higher-for-correct"))[0]
    print(f"  channels of ({rd}):", {f"{k}, {r}": (int(v[0].sum()), round(R.p_count(v[1:].sum(1), v[0].sum()), 4)) for (k, r), v in a.items()})
hit = acc[0][0]
for k in ("correct", "error"):
    q = resp["a"][hit[k, "a"][0]]
    print(f"Higher for {k}, (a):", dict(zip(q["sub"] + " " + q.ch, q.roi)))
print("Error trials per participant:", {s: v[0] for s, v in acc[0][1].items()})
fig, axes = plt.subplots(1, 2, figsize=(7.5, 2.8))
for ax, k in zip(axes, ("correct", "error")):
    n = hit[k, "a"].sum(1)
    null_hist(ax, n[1:], n[0], f"Higher for {k}: {n[0]} channels", "Channels selected, reading (a)")
axes[0].axvline(6, color=AQUA, ls="--", label="paper: 6")
axes[1].axvline(0, color=AQUA, ls="--", label="paper: 0")
for ax in axes:
    ax.legend()
plt.show()""",["claim:channels-higher-for-correct"])
result("channels-higher-for-correct")

claim("ea-candidate-channels")
code("""def ea_null(table, kind, k=0, claim="ea-candidate-channels"):
    return R.permute(table, kind, m.seed(claim, k))
NUL = {k: ea_null(resp["a"], "ea_window", k) for k in (0, 1000, 2000, 3000, 4000)}
FIX = {k: ea_null(resp["a"], "ea_fixed", k) for k in (0, 1000, 2000, 3000, 4000)}
obs = int(R.is_ea(resp["a"]).sum())
print(f"Responsive channels {len(resp['a'])}, EA-candidate channels {obs} (paper 102 and 41; tolerance 36.9 to 45.1). Pearson in place of Spearman: {int(R.is_ea(resp['a'], pearson=True).sum())}")
for name, N in (("(a) shuffled DT also ends the fitted window", NUL), ("(b) slopes kept, correlation recomputed", FIX)):
    n = N[0][0].sum(1)
    print(f"{name}: shuffled mean {n.mean():.1f}, 95% {np.percentile(n, [2.5, 97.5])}, largest {n.max()}; p by seed {[round(float(R.p_count(h.sum(1), obs)), 4) for h, _ in N.values()]}")
for r in "bc":
    t_ = resp[r]
    o = int(R.is_ea(t_).sum())
    print(f"channels of ({r}): {len(t_)} responsive, {o} EA;", {k: (round(float(h.sum(1).mean()), 1), round(float(R.p_count(h.sum(1), o)), 4)) for k in ("ea_window", "ea_fixed") for h, _ in [ea_null(t_, k)]}, "(shuffled mean, p)")
own = NUL[0][1]
e = R.is_ea(resp["a"]).to_numpy()
print(f"Channels whose correlation is beyond its own window-shuffled null at 0.05, one-sided: {int((own < 0.05).sum())} of {len(own)} ({0.05 * len(own):.1f} expected), {int(((own < 0.05) & e).sum())} of them EA-candidate channels;",
      "by region", resp["a"].roi[own < 0.05].value_counts().to_dict())
print("EA-candidate channels by participant:", resp["a"][e].groupby("sub").size().to_dict())
fig, axes = plt.subplots(1, 3, figsize=(10.5, 2.9))
null_hist(axes[0], NUL[0][0].sum(1), obs, f"(a) window follows the shuffled DT, p = {R.p_count(NUL[0][0].sum(1), obs):.2f}", "EA-candidate channels")
null_hist(axes[1], FIX[0][0].sum(1), obs, f"(b) slopes kept, p = {R.p_count(FIX[0][0].sum(1), obs):.3f}", "EA-candidate channels")
q = resp["a"]
axes[2].plot(q.r_main[~e], own[~e], "o", color=GREY, ms=4, label="other responsive")
axes[2].plot(q.r_main[e], own[e], "o", color=BLUE, ms=4, label="EA-candidate")
axes[2].axhline(0.05, color=ORANGE)
axes[2].set(title="Each channel against its own null (a)", xlabel="Correlation of slope and DT", ylabel="p within the null")
axes[2].legend()
plt.show()""",["claim:ea-candidate-channels"])
result("ea-candidate-channels")

claim("fig2-ea-channels-all-regions")
code("""paper = pd.Series(dict(Visual=8, Parietal=4, pSMA=7, dlPFC=1, IFC=6, OFC=4, Insula=11))
t_ = pd.DataFrame({"paper, Table 1": paper, "main (a)": ea["a"].roi.value_counts(), "code's filing (a)": ea["a"].roi_atlas.value_counts(),
                   "(b)": ea["b"].roi.value_counts(), "(c)": ea["c"].roi.value_counts(), "(c), code's filing": ea["c"].roi_atlas.value_counts()}).reindex(m.ROIS).fillna(0).astype(int)
t_["participants, main"] = ea["a"].groupby("roi")["sub"].nunique().reindex(m.ROIS).fillna(0).astype(int)
t_["participants, code's filing"] = ea["a"].groupby("roi_atlas")["sub"].nunique().reindex(m.ROIS).fillna(0).astype(int)
print(t_.to_string())
print("Regions with at least one:", (t_.drop(columns="paper, Table 1") > 0).sum().to_dict())
fig, ax = plt.subplots(figsize=(6.5, 2.7))
x = np.arange(7)
for i, (c, col) in enumerate((("paper, Table 1", AQUA), ("main (a)", ORANGE), ("code's filing (a)", BLUE))):
    ax.bar(x + (i - 1) * 0.27, t_[c], 0.25, color=col, label=c)
ax.set(title="EA-candidate channels by region", xticks=x, xticklabels=t_.index, ylabel="Channels")
ax.legend()
plt.show()""",["claim:fig2-ea-channels-all-regions"])
result("fig2-ea-channels-all-regions")

claim("figs14-no-positive-correlation-at-decision")
code("""for r in "abc":
    q = ea[r]
    print(f"channels of ({r}): {len(q)} EA-candidate channels, {int((q.p14 < 0.05).sum())} with a positive correlation at p < 0.05 (one-sided); smallest p {q.p14.min():.3f}; rho {q.r14.min():.3f} to {q.r14.max():.3f}, median {q.r14.median():.3f}")
q = ea["a"].sort_values("r14")
print("rho by region (median):", q.groupby("roi").r14.median().round(3).to_dict())
print("Trials per channel:", int(q.n_trials.min()), "to", int(q.n_trials.max()))
fig, ax = plt.subplots(figsize=(6.5, 2.8))
ax.plot(range(len(q)), q.r14, "o", color=BLUE, label="EA-candidate channel")
crit = st.t.ppf(0.95, q.n_trials - 2)
ax.plot(range(len(q)), crit / np.sqrt(q.n_trials - 2 + crit**2), "_", color=ORANGE, label="needed for p < 0.05")
ax.axhline(0, color=GREY)
ax.set(title="HGA in the 100 ms around the decision against decision time", xlabel="Channel, sorted", ylabel="Spearman rho")
ax.legend()
plt.show()""",["claim:figs14-no-positive-correlation-at-decision"])
result("figs14-no-positive-correlation-at-decision")

md("""## Confidence in single channels: selection and nulls shared by the next claims""")
code("""SEED5 = (0, 1000, 2000, 3000, 4000)
A = resp["a"]
isEA = R.is_ea(A).to_numpy()
CONF = {w: R.is_conf(A, w).to_numpy() for w in ("pre", "post")}
def conf_null(claim, w, table=A, seeds=SEED5):
    return {k: R.permute(table, w, m.seed(claim, k))[0] for k in seeds}
def conf_report(claim, w):
    o = int((CONF[w] & isEA).sum())
    N = conf_null(claim, w)
    for name, f in (("(a) shuffles over the EA-candidate channels", lambda h: h[:, isEA].sum(1)), ("(b) code: over all responsive channels", lambda h: h.sum(1))):
        n = f(N[0])
        print(f"  {name}: shuffled mean {n.mean():.2f}, largest {n.max()}; p by seed {[round(float(R.p_count(f(h), o)), 4) for h in N.values()]}")
    for r in "bc":
        t_ = resp[r]
        print(f"  channels of ({r}):", int((R.is_ea(t_) & R.is_conf(t_, w)).sum()), " by region", t_.roi[R.is_ea(t_) & R.is_conf(t_, w)].value_counts().to_dict())
    print("  Pearson in place of Spearman:", int((R.is_conf(A, w, pearson=True) & isEA).sum()))
    q = A[CONF[w] & isEA]
    print("  Channels (region, atlas region, rho):", [f"{s} {c}: {r}, {ra}, {x:.2f}" for s, c, r, ra, x in zip(q["sub"], q.ch, q.roi, q.roi_atlas, q["rc_" + w])])
    return o, N
def conf_plot(o, N, w, paper, when):
    fig, axes = plt.subplots(1, 2, figsize=(9, 2.9), width_ratios=(1, 1.6))
    null_hist(axes[0], N[0][:, isEA].sum(1), o, "Count and shuffles, null (a)", "Channels")
    axes[0].axvline(paper, color=AQUA, ls="--", label=f"paper: {paper}")
    axes[0].legend()
    for x, r in enumerate(m.ROIS):
        q = A[isEA & (A.roi == r).to_numpy() & A.conf_sub.to_numpy()]
        s = R.is_conf(q, w)
        jit = np.linspace(-0.25, 0.25, max(len(q), 1))[:len(q)]
        axes[1].plot(x + jit[~s], q["rc_" + w][~s], "o", color=GREY, ms=5, label="not selected" if x == 0 else None)
        axes[1].plot(x + jit[s], q["rc_" + w][s], "o", color=ORANGE, ms=6, label="selected" if x == 0 else None)
    axes[1].axhline(0, color=INK, lw=1)
    axes[1].set(title=f"EA-candidate channels: HGA {when} the decision and confidence", xticks=range(7), xticklabels=m.ROIS, ylabel="Spearman rho")
    axes[1].legend()
    plt.show()
print("EA-candidate channels in participants kept for confidence:", int((isEA & A.conf_sub).sum()), "of", int(isEA.sum()))""")
claim("confidence-channels-before-decision")
code("""o, N = conf_report("confidence-channels-before-decision", "pre")
q = A[CONF["pre"] & isEA]
print(f"Count {o} (paper 9, tolerance 8.1 to 9.9), {100 * o / isEA.sum():.2f}% of EA-candidate channels. By region: {q.roi.value_counts().to_dict()}; by participant: {q['sub'].value_counts().to_dict()}")
conf_plot(o, N, "pre", 9, "in the 400 ms before")""",["claim:confidence-channels-before-decision"])
result("confidence-channels-before-decision")
claim("fig3-confidence-channels-after-decision")
code("""o, N = conf_report("fig3-confidence-channels-after-decision", "post")
q = A[CONF["post"] & isEA]
print(f"Count {o} (paper 11, tolerance 9.9 to 12.1), {100 * o / isEA.sum():.2f}% of EA-candidate channels. By region: {q.roi.value_counts().to_dict()}; by participant: {q['sub'].value_counts().to_dict()}")
conf_plot(o, N, "post", 11, "in the 400 ms after")""",["claim:fig3-confidence-channels-after-decision"])
result("fig3-confidence-channels-after-decision")
claim("confidence-channels-after-decision-frontal")
code("""for name, t_, f in (("main (a)", ea["a"], "roi"), ("code's filing (a)", ea["a"], "roi_atlas"), ("(b)", ea["b"], "roi"), ("(c)", ea["c"], "roi")):
    q = t_[R.is_conf(t_, "post")][f].value_counts().reindex(m.ROIS).fillna(0).astype(int)
    print(f"{name:20s} insula and OFC {q.Insula + q.OFC} of {q.sum()} = {100 * (q.Insula + q.OFC) / q.sum():.2f}% (paper 81.81, tolerance 73.6 to 90.0)  {q[q > 0].to_dict()}")
q = ea["a"].roi.value_counts()
print(f"For reference, insula and OFC hold {q.Insula + q.OFC} of {q.sum()} EA-candidate channels ({100 * (q.Insula + q.OFC) / q.sum():.1f}%)")
c = ea["a"][R.is_conf(ea["a"], "post")].roi.value_counts().reindex(m.ROIS).fillna(0)
p_ = pd.Series(dict(Visual=2, OFC=2, Insula=7)).reindex(m.ROIS).fillna(0)
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.bar(np.arange(7) - 0.18, p_, 0.34, color=AQUA, label="paper")
ax.bar(np.arange(7) + 0.18, c, 0.34, color=ORANGE, label="here")
ax.set(title="Channels reflecting confidence after the decision, by region", xticks=range(7), xticklabels=m.ROIS, ylabel="Channels")
ax.legend()
plt.show()""",["claim:confidence-channels-after-decision-frontal"])
result("confidence-channels-after-decision-frontal")
claim("confidence-channels-overlap-windows")
code("""for r in "abc":
    t_ = ea[r]
    a_, b_ = R.is_conf(t_, "pre"), R.is_conf(t_, "post")
    print(f"channels of ({r}): before {a_.sum()}, after {b_.sum()}, both {(a_ & b_).sum()} (paper 5), either {(a_ | b_).sum()} (Table S2: 15); both by region {t_.roi[a_ & b_].value_counts().to_dict()}; only before {t_.roi[a_ & ~b_].value_counts().to_dict()}")
t_ = ea["a"][ea["a"].conf_sub]
a_, b_ = R.is_conf(t_, "pre"), R.is_conf(t_, "post")
fig, ax = plt.subplots(figsize=(4.2, 3.4))
for s, c, l in ((~a_ & ~b_, GREY, "neither"), (a_ & ~b_, BLUE, "before only"), (~a_ & b_, AQUA, "after only"), (a_ & b_, ORANGE, "both")):
    ax.plot(t_.rc_pre[s], t_.rc_post[s], "o", color=c, label=f"{l} ({s.sum()})")
ax.axhline(0, color=INK, lw=1)
ax.axvline(0, color=INK, lw=1)
ax.set(title="Correlation of HGA with confidence,\\nEA-candidate channels", xlabel="rho before the decision", ylabel="rho after the decision")
ax.legend()
plt.show()""",["claim:confidence-channels-overlap-windows"])
result("confidence-channels-overlap-windows")
claim("confidence-channels-outside-ea")
code("""fig, axes = plt.subplots(1, 2, figsize=(8, 2.8))
for ax, w, p_ in zip(axes, ("pre", "post"), (10, 5)):
    N = conf_null("confidence-channels-outside-ea", w)
    o, al = int((CONF[w] & ~isEA).sum()), int(CONF[w].sum())
    print(f"{w}: {o} further channels (paper {p_}), by region {A.roi[CONF[w] & ~isEA].value_counts().to_dict()}")
    print(f"   all {al} responsive channels with an effect against shuffles over all: mean {N[0].sum(1).mean():.2f}, p by seed {[round(float(R.p_count(h.sum(1), al)), 4) for h in N.values()]}")
    print(f"   the {o} against shuffles over the responsive channels that are not EA: mean {N[0][:, ~isEA].sum(1).mean():.2f}, p by seed {[round(float(R.p_count(h[:, ~isEA].sum(1), o)), 4) for h in N.values()]}")
    print(f"   the {o} against shuffles over all responsive channels: p by seed {[round(float(R.p_count(h.sum(1), o)), 4) for h in N.values()]}")
    for r in "bc":
        print(f"   channels of ({r}):", int((R.is_conf(resp[r], w) & ~R.is_ea(resp[r])).sum()))
    null_hist(ax, N[0].sum(1), o, f"{'Before' if w == 'pre' else 'After'} the decision: {o} channels", "Channels, shuffles over all responsive")
    ax.axvline(p_, color=AQUA, ls="--", label=f"paper: {p_}")
    ax.legend()
plt.show()""",["claim:confidence-channels-outside-ea"])
result("confidence-channels-outside-ea")
claim("confidence-stronger-than-decision-time")
code("""fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.1), sharey=True)
for ax, w in zip(axes, ("post", "pre")):
    for r in "abc":
        q = ea[r][R.is_conf(ea[r], w)]
        x, y = q["rc_" + w].abs(), q["rd_" + w].abs()
        t_ = st.ttest_ind(x, y, alternative="greater")
        print(f"{w:4s} channels of ({r}), n = {len(q)}: |rho| with confidence {x.mean():.3f}, with DT {y.mean():.3f}; two-sample t = {t_.statistic:.2f}, one-sided p = {t_.pvalue:.4f}; paired, p = {st.ttest_rel(x, y, alternative='greater').pvalue:.4f}; larger in {int((x > y).sum())} channels")
        if r == "a":
            ax.plot([0, 1], np.stack([x, y]), color=GREY, marker="o", ms=4, lw=1)
            ax.plot([0, 1], [x.mean(), y.mean()], color=ORANGE, marker="D", ms=7)
            ax.set(title=f"{'After' if w == 'post' else 'Before'} the decision, {len(q)} channels", xticks=[0, 1], xticklabels=["confidence", "decision time"], xlim=(-0.3, 1.3))
axes[0].set_ylabel("|Spearman rho| with HGA")
plt.show()""",["claim:confidence-stronger-than-decision-time"])
result("confidence-stronger-than-decision-time")

# ------- regions DT
claim("fig4-roi-evidence-accumulation")
code("""print("DT, stimulus-aligned, 200 to 1000 ms, channels of (a)")
pr(report("a", "dt", ("stim",)))
print("\\nCode's filing:")
pr(report("a", "dt", ("stim",), "roi_atlas", ("IFC", "Insula")))
T3 = ("pSMA", "IFC", "Insula")
def regions_with(name, rois, v, kinds, filing="roi", least=1):
    return [r for r in rois if any(eff(name, r, v, k, filing).get("run", 0) >= least for k in kinds)]
for name, label in (("a", "(a)"), ("b", "(b)"), ("c", "(c)"), ("norule", "(a) without the confidence rule")):
    for f in ("roi", "roi_atlas"):
        if name in ("b", "norule") and f == "roi_atlas":
            continue
        print(f"{label:34s} {'main filing' if f == 'roi' else 'code filing':12s} one point: {regions_with(name, T3, 'dt', ('stim',), f)}   five in a row: {regions_with(name, T3, 'dt', ('stim',), f, 5)}")
q = ea["a"][(ea["a"].roi_atlas == "IFC")]
print("IFC by the atlas (channel: region under the main filing):", dict(zip(q["sub"] + " " + q.ch, q.roi)))
region_panels([(r, curves["a", "roi", r, "dt", "stim"], 0) for r in T3] + [(f"{r}, code's filing", curves["a", "roi_atlas", r, "dt", "stim"], 0) for r in ("IFC", "Insula")], -1,
              "Effect of decision time on HGA after the stimulus", ylabel="Coefficient of DT")""",["claim:fig4-roi-evidence-accumulation"])
result("fig4-roi-evidence-accumulation")
claim("table1-roi-no-evidence-accumulation")
code("""N3 = ("Visual", "Parietal", "OFC")
print("DT, channels of (a); the stimulus-aligned window decides")
pr(report("a", "dt", ("stim", "move"), rois=N3))
for name in ("b", "c", "norule"):
    print(name, "stimulus-aligned, smallest corrected p:", {r: round(float(eff(name, r, "dt", "stim")["min_q"]), 3) for r in N3}, " regions with an effect:", regions_with(name, N3, "dt", ("stim",)))
region_panels([(r, curves["a", "roi", r, "dt", k], 0) for k in ("stim", "move") for r in N3], -1, "Effect of decision time: after the stimulus (left three), around the decision (right three)", ylabel="Coefficient of DT")""",["claim:table1-roi-no-evidence-accumulation"])
result("table1-roi-no-evidence-accumulation")
claim("fig4d-peak-latency-after-stimulus")
code("""paper = dict(pSMA=537, Insula=553)
for name, f in (("a", "roi"), ("a", "roi_atlas"), ("b", "roi"), ("c", "roi"), ("c", "roi_atlas"), ("norule", "roi")):
    v = {r: eff(name, r, "dt", "stim", f) for r in paper}
    print(f"channels {name:7s} {'main' if f == 'roi' else 'code'} filing:", {r: f"{x['peak_ms']:.0f} ms (corrected p {x['peak_q']:.2g}, within 10% of {paper[r]}: {abs(x['peak_ms'] - paper[r]) <= 0.1 * paper[r]})" for r, x in v.items()})
print("The code reads latencies off an axis of 160 points drawn from -500 to 2000 ms with both ends, on which these samples lie at:",
      {r: round(float(np.linspace(-500, 2000, 160)[np.argmin(np.abs(m.STIM_T * 1000 - eff("a", r, "dt", "stim")["peak_ms"]))])) for r in paper}, "ms")
region_panels([(r, curves["a", "roi", r, "dt", "stim"], 0) for r in paper] + [("Insula, code's filing", curves["a", "roi_atlas", "Insula", "dt", "stim"], 0)], -1, "Peak of the effect of decision time after the stimulus", paper, "Coefficient of DT")""",["claim:fig4d-peak-latency-after-stimulus"])
result("fig4d-peak-latency-after-stimulus")
claim("fig4d-peak-before-or-after-decision")
code("""for name, f in (("a", "roi"), ("a", "roi_atlas"), ("b", "roi"), ("c", "roi"), ("c", "roi_atlas"), ("norule", "roi")):
    v = {r: eff(name, r, "dt", "move", f) for r in ("pSMA", "Insula")}
    print(f"channels {name:7s} {'main' if f == 'roi' else 'code'} filing:", {r: f"peak {x['peak_ms']:.0f} ms, corrected p {x['peak_q']:.2g}, effect from {x['first_ms']:.0f} to {x['last_ms']:.0f} ms" for r, x in v.items()})
region_panels([(r, curves["a", "roi", r, "dt", "move"], 0) for r in ("pSMA", "Insula")] + [("Insula, code's filing", curves["a", "roi_atlas", "Insula", "dt", "move"], 0)], -1, "Effect of decision time around the decision", ylabel="Coefficient of DT")""",["claim:fig4d-peak-before-or-after-decision"])
result("fig4d-peak-before-or-after-decision")
claim("table1-roi-ea-postdecisional")
code("""pr(report("a", "dt", ("move",), rois=T3))
print("\\nCode's filing:")
pr(report("a", "dt", ("move",), "roi_atlas", ("IFC", "Insula")))
for name, f in (("a", "roi"), ("a", "roi_atlas"), ("b", "roi"), ("c", "roi"), ("norule", "roi")):
    print(f"channels {name:7s} {'main' if f == 'roi' else 'code'} filing, regions with a corrected point after 0 ms:", [r for r in T3 if (eff(name, r, "dt", "move", f).get("last_ms") or -1) > 0])
region_panels([(r, curves["a", "roi", r, "dt", "move"], 0) for r in T3] + [("IFC, code's filing", curves["a", "roi_atlas", "IFC", "dt", "move"], 0)], -1, "Effect of decision time around the decision", ylabel="Coefficient of DT")""",["claim:table1-roi-ea-postdecisional"])
result("table1-roi-ea-postdecisional")

# ------- regions confidence
claim("fig5-roi-confidence")
code("""F4 = ("Parietal", "pSMA", "OFC", "Insula")
pr(report("a", "conf", ("move", "stim"), rois=F4))
print("\\nCode's filing:")
pr(report("a", "conf", ("move", "stim"), "roi_atlas", ("Insula",)))
for name, f in (("a", "roi"), ("a", "roi_atlas"), ("b", "roi"), ("c", "roi"), ("norule", "roi")):
    print(f"channels {name:7s} {'main' if f == 'roi' else 'code'} filing: (a) movement-aligned {regions_with(name, F4, 'conf', ('move',), f)}; (b) either window {regions_with(name, F4, 'conf', ('move', 'stim'), f)}")
q = ea["a"][ea["a"].conf_sub]
print("Channels per participant and region:", {r: q[q.roi == r].groupby("sub").size().to_dict() for r in F4})
region_panels([(r, curves["a", "roi", r, "conf", "move"], 0) for r in F4], 1, "Effect of confidence on HGA around the decision", ylabel="Coefficient of confidence")""",["claim:fig5-roi-confidence"])
result("fig5-roi-confidence")
claim("table1-roi-no-confidence")
code("""print("Movement-aligned decides; the dlPFC has one channel and is skipped")
pr(report("a", "conf", ("move", "stim"), rois=("Visual", "IFC")))
print("\\nCode's filing:")
pr(report("a", "conf", ("move", "stim"), "roi_atlas", ("IFC",)))
for name in ("b", "c", "errors", "dt6", "norule"):
    print(f"{name:7s} visual cortex, corrected points:", int(eff(name, "Visual", "conf", "move")["points"]), " smallest corrected p", round(float(eff(name, "Visual", "conf", "move")["min_q"]), 4), " channels", eff(name, "Visual", "conf", "move")["n_ch"])
q = ea["a"][ea["a"].conf_sub & (ea["a"].roi == "Visual")]
print("Visual EA-candidate channels in participants with confidence data:", dict(zip(q["sub"] + " " + q.ch, zip(q.rc_pre.round(2), q.rc_post.round(2)))), "(rho with confidence before, after)")
region_panels([("Visual", curves["a", "roi", "Visual", "conf", "move"], 0), ("IFC", curves["a", "roi", "IFC", "conf", "move"], 0), ("IFC, code's filing", curves["a", "roi_atlas", "IFC", "conf", "move"], 0), ("Visual, after the stimulus", curves["a", "roi", "Visual", "conf", "stim"], 0)], 1,
              "Effect of confidence in the visual cortex and the IFC", ylabel="Coefficient of confidence")""",["claim:table1-roi-no-confidence"])
result("table1-roi-no-confidence")
claim("fig5-confidence-early-profile")
code("""def profile(rois, variants=(("a", "roi"), ("a", "roi_atlas"), ("b", "roi"), ("c", "roi"), ("norule", "roi"))):
    for name, f in variants:
        v = {r: eff(name, r, "conf", "move", f) for r in rois}
        print(f"channels {name:7s} {'main' if f == 'roi' else 'code'} filing: mean peak {np.mean([x['peak_ms'] for x in v.values()]):.0f} ms;", {r: f"peak {x['peak_ms']:.0f} ms, corrected points {x['first_ms']:.0f} to {x['last_ms']:.0f} ms, p {x['peak_q']:.2g}" for r, x in v.items()})
profile(("Parietal", "pSMA"))
print("Paper: mean peak -246 ms, tolerance -270.6 to -221.4 ms; no effect after 0 ms")
region_panels([(r, curves["a", "roi", r, "conf", "move"], 0) for r in ("Parietal", "pSMA")], 1, "Effect of confidence: early regions (dashed: the paper's mean peak)", dict(Parietal=-246, pSMA=-246), "Coefficient of confidence")""",["claim:fig5-confidence-early-profile"])
result("fig5-confidence-early-profile")
claim("fig5-confidence-late-profile")
code("""profile(("OFC", "Insula"))
print("Paper: (a) -134 ms (-147.4 to -120.6) or (b) +134 ms (120.6 to 147.4); effects beyond 0 ms in both")
region_panels([(r, curves["a", "roi", r, "conf", "move"], 0) for r in ("OFC", "Insula")] + [("Insula, code's filing", curves["a", "roi_atlas", "Insula", "conf", "move"], 0)], 1, "Effect of confidence: late regions", ylabel="Coefficient of confidence")""",["claim:fig5-confidence-late-profile"])
result("fig5-confidence-late-profile")
claim("roi-both-markers-psma-insula")
code("""grid = {}
for name, f in (("a", "roi"), ("a", "roi_atlas"), ("b", "roi"), ("c", "roi"), ("norule", "roi")):
    d_ = regions_with(name, m.ROIS, "dt", ("stim",), f)
    c_ = regions_with(name, m.ROIS, "conf", ("move",), f)
    grid[name, f] = d_, c_
    print(f"channels {name:7s} {'main' if f == 'roi' else 'code'} filing: DT {d_}; confidence {c_}; both {[r for r in d_ if r in c_]}")
Z = np.array([[r in grid["a", "roi"][0], r in grid["a", "roi"][1]] for r in m.ROIS]).T.astype(float)
Z[:, list(m.ROIS).index("dlPFC")] = np.nan
fig, ax = plt.subplots(figsize=(6.5, 1.9))
ax.imshow(np.where(np.isnan(Z), 0.5, Z), cmap=plt.matplotlib.colors.ListedColormap(["#f2f2f2", "#cfcfcf", BLUE]), aspect="auto")
for i in range(2):
    for j in range(7):
        ax.text(j, i, "one channel" if np.isnan(Z[i, j]) else "yes" if Z[i, j] else "no", ha="center", va="center", color="white" if Z[i, j] == 1 else INK)
ax.set(title="Regional effects, main readings", xticks=range(7), xticklabels=m.ROIS, yticks=[0, 1], yticklabels=["decision time", "confidence"])
ax.grid(False)
plt.show()""",["claim:roi-both-markers-psma-insula"])
result("roi-both-markers-psma-insula")

# ------- controls
claim("roi-effects-with-decision-time-interaction")
code("""def cluster(roi, k, filing="roi"):
    key = "a", full(roi, filing), roi, "conf", k
    c = curves[key]
    s = np.flatnonzero(m.bh(c["p"][:, 0]) < 0.05) if c else []
    return None if len(s) < 2 else (c["idx"][s[0]], c["idx"][s[-1]], c["T"][s[0]] * 1000, c["T"][s[-1]] * 1000)
def centred(d, c):
    return d[c] - d.groupby("sub")[c].transform("mean")
rows = []
for f in ("roi", "roi_atlas"):
    for k in ("move", "stim"):
        for roi in F4 if f == "roi" else ("Insula",):
            w = cluster(roi, k, f)
            if w is None:
                print(f"{roi}, {k}: no cluster in the simple model")
                continue
            d = R.window_mean(specs["a", f, roi, "conf", k], w[0], w[1])
            x = np.column_stack([centred(d, "conf"), centred(d, "dt"), centred(d, "conf") * centred(d, "dt")])
            b, se, p = m.gamma_glmm(d.hga, x, d.ch.factorize()[0], d.groupby("ch", sort=False)["sub"].first().to_numpy())
            rows.append((roi, "main" if f == "roi" else "code", k, w[2], w[3], b[0], se[0], p[0], b[1], p[1], b[2], se[2], p[2]))
d = pd.DataFrame(rows, columns=["region", "filing", "window", "from ms", "to ms", "confidence", "SE", "p", "DT", "p DT", "interaction", "SE int", "p int"])
print(d.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
q = d[(d.window == "move") & (d.filing == "main")]
fig, ax = plt.subplots(figsize=(6, 2.8))
for i, (c, e, col, l) in enumerate((("confidence", "SE", ORANGE, "confidence"), ("interaction", "SE int", BLUE, "confidence x DT"))):
    ax.errorbar(np.arange(len(q)) + 0.2 * i - 0.1, q[c], 1.96 * q[e], fmt="o", color=col, capsize=3, label=l)
ax.axhline(0, color=INK, lw=1)
ax.set(title="Coefficients with 95% CI, movement-aligned window", xticks=range(len(q)), xticklabels=q.region, ylabel="Coefficient")
ax.legend()
plt.show()""",["claim:roi-effects-with-decision-time-interaction"])
result("roi-effects-with-decision-time-interaction")
claim("roi-effects-with-mouse-velocity")
code("""# The code corrects over every sample from the 13th on; its stimulus-aligned p values for the 32 samples it does not fit are 1.
def code_window(roi, v, k, filing="roi"):
    c = curves["vel", full(roi, filing), roi, v, k]
    if c is None:
        return False
    at = c["idx"] >= (45 if k == "stim" else 13)
    p = np.r_[c["p"][at, 0], np.ones(32 if k == "stim" else 0)]
    return bool(((m.bh(p)[:at.sum()] < 0.05) & (c["b"][at, 0] * SIGN[v] > 0)).any())
YES = dict(dt=("pSMA", "IFC", "Insula"), conf=("Parietal", "pSMA", "OFC", "Insula"))
for v, k in (("dt", "stim"), ("conf", "move"), ("dt", "move"), ("conf", "stim")):
    print(f"\\n{v}, {k}-aligned; regions marked 'Yes' in Table S2: {YES[v]}")
    print("   without velocity, main filing:", regions_with("a", m.ROIS, v, (k,)), " code's filing:", regions_with("a", m.ROIS, v, (k,), "roi_atlas"))
    print("   with velocity, main filing:   ", regions_with("vel", m.ROIS, v, (k,)), " code's filing:", regions_with("vel", m.ROIS, v, (k,), "roi_atlas"))
    print("   velocity rows taken by number:", regions_with("vel by row", m.ROIS, v, (k,)), " code's correction window:", [r for r in m.ROIS if code_window(r, v, k)], " and filing:", [r for r in m.ROIS if code_window(r, v, k, "roi_atlas")])
print("\\nWith velocity, main filing:")
pr(pd.concat({v: report("vel", v) for v in ("dt", "conf")}).drop(index=["dlPFC"], level=1))
print("\\nCorrected points of the velocity term and of its interaction (either sign):")
print(pd.DataFrame({(v, r, k): {n: int(eff("vel", r, v, k, j=j, sign=1)["points"] + eff("vel", r, v, k, j=j, sign=-1)["points"]) for j, n in ((1, "velocity"), (2, "interaction"))} for v in ("dt", "conf") for r in m.ROIS if r != "dlPFC" for k in ("stim", "move")}).to_string())
region_panels([(f"{r}, DT", curves["vel", "roi", r, "dt", "stim"], 0) for r in ("pSMA", "IFC", "Insula")] + [("IFC, DT, code's filing", curves["vel", "roi_atlas", "IFC", "dt", "stim"], 0)], -1, "Effect of decision time with mouse velocity in the model", ylabel="Coefficient of DT")
region_panels([(f"{r}, conf.", curves["vel", "roi", r, "conf", "move"], 0) for r in F4 + ("Visual",)], 1, "Effect of confidence with mouse velocity in the model", ylabel="Coefficient of confidence")""",["claim:roi-effects-with-mouse-velocity"])
result("roi-effects-with-mouse-velocity")
claim("figs7-sensory-evidence-covariate")
code("""for f in ("roi", "roi_atlas"):
    rows = []
    for r in T3:
        for k in ("stim", "move"):
            g = lambda j: (int(eff("coh", r, "dt", k, f, j=j, sign=1)["points"]), int(eff("coh", r, "dt", k, f, j=j, sign=-1)["points"]))
            e = eff("coh", r, "dt", k, f)
            lo = eff("coh", r, "dt", k, f, j=1, sign=-1)
            rows.append((r, k, e["n_ch"], int(e["points"]), e["peak_ms"], e["min_q"], *g(1), lo["first_ms"], lo["last_ms"], *g(2), min(eff("coh", r, "dt", k, f, j=2, sign=1)["min_q"], 1)))
    print("main filing" if f == "roi" else "\\ncode's filing")
    print(pd.DataFrame(rows, columns=["region", "window", "channels", "DT points (-)", "DT peak ms", "DT min p", "coh +", "coh -", "coh from", "coh to", "inter +", "inter -", "inter min p"]).round(3).to_string(index=False))
print("coh is the spread of motion directions, so a negative coefficient means more HGA with stronger sensory evidence.")
region_panels([(f"{r}, {n}", curves["coh", "roi", r, "dt", "move"], j) for r in T3 for j, n in ((0, "DT"), (1, "coh"))], -1, "Model with sensory evidence, around the decision")""",["claim:figs7-sensory-evidence-covariate"])
result("figs7-sensory-evidence-covariate")
claim("results-without-exclusions")
code("""a_ = set(ea["a"].index)
for n in ("errors", "dt6", "norule"):
    b_ = set(sel[n].index)
    print(f"{n:7s} EA-candidate channels {len(b_)}, shared with the main {len(a_)}: {len(a_ & b_)}; by region {sel[n].roi.value_counts().to_dict()}")
W2 = ("stim", "move")
for n, f in (("a", "roi"), ("errors", "roi"), ("dt6", "roi"), ("errors", "roi_atlas"), ("dt6", "roi_atlas"), ("errors, no sub-12", "roi"), ("dt6, no sub-12", "roi")):
    print(f"{n:18s} {'main' if f == 'roi' else 'code'} filing: DT, of pSMA, IFC, insula: {regions_with(n, T3, 'dt', W2, f)}; confidence, of pSMA, insula: {regions_with(n, ('pSMA', 'Insula'), 'conf', W2, f)}")
for n in ("errors", "dt6"):
    print(f"\\n{n}: every region, main filing")
    pr(pd.concat({v: report(n, v) for v in ("dt", "conf")}).drop(index=["dlPFC"], level=1)[["n_ch", "points", "first_ms", "last_ms", "peak_ms", "min_q"]])
region_panels([(f"{r}, {t_}", curves[n, "roi", r, "dt", "move"], 0) for n, t_ in (("errors", "errors kept"), ("dt6", "DT to 6 s")) for r in T3], -1, "Effect of decision time around the decision, without exclusions", ylabel="Coefficient of DT")""",["claim:results-without-exclusions"])
result("results-without-exclusions")
claim("standardized-confidence-effects")
code("""z = lambda v: (v - v.mean()) / v.std()
def lmm(d, within):
    d = d.copy()
    d["y"], d["c"] = (d.groupby("sub").hga.transform(z), d.groupby("sub").conf.transform(z)) if within else (z(d.hga), z(d.conf))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        f = smf.mixedlm("y ~ c", d, groups=d["sub"], re_formula="1", vc_formula={"ch": "0 + C(ch)"}).fit()
    return f.params["c"], f.bse["c"], f.converged
rows = []
for name, k, peak in (("(a) movement cluster", "move", False), ("(b) stimulus cluster", "stim", False), ("(c) peak, movement", "move", True), ("(c) peak, stimulus", "stim", True)):
    for within in (False, True):
        r = {}
        for roi in ("pSMA", "Insula"):
            w = cluster(roi, k)
            sp, c = specs["a", "roi", roi, "conf", k], curves["a", "roi", roi, "conf", k]
            i = c["idx"][int(np.argmax(c["b"][:, 0]))]
            r[roi] = (np.nan, np.nan, None) if w is None else lmm(R.window_mean(sp, i, i + 1) if peak else R.window_mean(sp, w[0], w[1]), within)
        rows.append((name, "(ii) within participant" if within else "(i) over the region", *r["pSMA"], *r["Insula"], abs(r["pSMA"][0] - 0.188) <= 0.0188 and abs(r["Insula"][0] - 0.193) <= 0.0193))
d = pd.DataFrame(rows, columns=["data", "standardized", "pSMA", "SE", "converged", "insula", "SE ", "converged ", "both within 10%"])
print("Paper: pSMA 0.188, insula 0.193. No value where the simple model has no cluster.")
print(d.round(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(6.5, 2.8))
for j, (r, e, p_, col) in enumerate((("pSMA", "SE", 0.188, BLUE), ("insula", "SE ", 0.193, ORANGE))):
    ax.axhline(p_, color=col, ls="--", lw=1, label=f"paper, {r}")
    ax.errorbar(np.arange(len(d)) + 0.2 * j - 0.1, d[r], d[e], fmt="o", color=col, capsize=3, label=f"{r}, SE")
ax.set(title="Standardized effect of confidence under each reading", xticks=range(len(d)), xticklabels=[f"{a_[:3]}{'move' if 'movement' in a_ else 'stim'}\\n{b_[:4]}" for a_, b_ in zip(d.data, d.standardized)], ylabel="Coefficient")
ax.legend(ncols=2)
plt.show()""",["claim:standardized-confidence-effects"])
result("standardized-confidence-effects")
claim("figs5-roi-accuracy")
code("""pr(report("accuracy", "correct", ("move", "stim")))
print("\\nPositive: higher for correct trials. 'opposite' counts corrected points higher for errors.")
e = R.effect(curves["accuracy", "roi", "pSMA", "correct", "move"], -1)
print(f"pSMA, higher for errors, movement-aligned: {e['points']} corrected points, smallest corrected p {e['min_q']:.3f}; largest coefficient for errors {e['peak_coef']:.3f} at {e['peak_ms']:.0f} ms")
print("Regions with any effect of accuracy, movement-aligned:", [r for r in m.ROIS if eff("accuracy", r, "correct", "move")["points"] + eff("accuracy", r, "correct", "move")["opposite"] > 0])
region_panels([(r, curves["accuracy", "roi", r, "correct", "move"], 0) for r in ("Visual", "pSMA", "OFC", "Insula")], 1, "Correct against incorrect trials around the decision, all responsive channels", ylabel="Coefficient of accuracy")""",["claim:figs5-roi-accuracy"])
result("figs5-roi-accuracy")
claim("channels-outside-rois")
code("""gone = grey[grey.roi_atlas.isna()]
print("Channels outside the regions:", len(gone), "(paper 724)")
for r in "abc":
    O = C[C.outside & (C[f"p_{r}_main"] < 0.05)].reset_index(drop=True)
    e, c = int(R.is_ea(O).sum()), int(R.is_conf(O, "post").sum())
    print(f"({r}) responsive {len(O)} (paper 69), EA-candidate {e} (31), confidence after the decision {c} (3)")
    for kind, n_, name in (("ea_window", e, "EA, window follows the shuffled DT"), ("ea_fixed", e, "EA, slopes kept"), ("post", c, "confidence")):
        h = [R.permute(O, kind, m.seed("channels-outside-rois", k))[0].sum(1) for k in (SEED5 if r == "a" else (0,))]
        print(f"      {name:36s} shuffled mean {h[0].mean():.2f}; p {[round(float(R.p_count(x, n_)), 4) for x in h]}")
        if r == "a":
            NULLS = {**(NULLS if kind != "ea_window" else {}), name: (h[0], n_)}
fig, axes = plt.subplots(1, 3, figsize=(10, 2.7))
for ax, (k, (h, n_)) in zip(axes, NULLS.items()):
    null_hist(ax, h, n_, f"{k}\\np = {R.p_count(h, n_):.3f}", "Channels")
plt.show()""",["claim:channels-outside-rois"])
result("channels-outside-rois")

# ------- CoM
claim("fig6c-roi-com")
code("""cc = R.com_counts()
main10, all10 = list(cc.index[cc.com_correct >= R.MIN_COM]), list(cc.index[cc.com >= R.MIN_COM])
print("CoM trials, correct CoM trials and correct trials without CoM:")
print(cc.T.to_string())
print(f"Participants with 10 or more correct CoM trials (main): {len(main10)}; with 10 or more CoM trials: {len(all10)} (paper 14)")
SUMS = {k: R.com_sums(resp["a"], main10, m.seed("fig6c-roi-com", k)) for k in SEED5}
SUMS["10 or more CoM of any outcome"] = R.com_sums(resp["a"], all10, m.seed("fig6c-roi-com"))
SUMS["kernel density, 100 draws (code)"] = R.com_sums(resp["a"], main10, m.seed("fig6c-roi-com"), 100, True)
print("Share of CoM-like times past the recording, set to 0.6 s:", {x["sub"]: round(x["fixed"], 3) for x in SUMS[0]}, "; CoM trials lost at the end of a recording:", sum(x["lost"] for x in SUMS[0]))
def com_table(s, table, filing="roi"):
    out = {}
    for roi, chans in R.channels_of(table, filing).items():
        o = R.com_region(s, set(chans))
        if o:
            out[roi] = o
    return out
MAIN = com_table(SUMS[0], resp["a"])
w = m.fdr_window("move")
rows = []
for r, o in MAIN.items():
    s, T = o["q_like"] < 0.05, m.MOVE_T * 1000
    i = w[np.argmax(np.abs(o["b_like"][w]))]
    rows.append((r, o["n_ch"], sum(b for _, _, b in o["rows"]), int((s & (T < 0)).sum()), int((s & (T >= 0)).sum()), int(np.sign(o["b_like"][s]).sum()), o["b_like"][i], o["slope_com"], o["slope_like"], o["slope_move"], int(((o["q_move"] < 0.05) & (T < 0)).sum()), o["c1"], o["c2i"], o["c2ii"]))
print("\\npoints: corrected points, CoM trials at the CoM against trials without CoM at CoM-like times; sign: + points less - points;")
print("coef: largest coefficient; slopes: of the mean from -400 to 0 ms (per s); move: corrected points before 0 against trials without CoM at DT.")
print(pd.DataFrame(rows, columns=["region", "channels", "CoM trials", "points before 0", "points after", "sign", "coef", "slope CoM", "slope like", "slope move", "move", "cond. 1", "cond. 2 (i)", "cond. 2 (ii)"]).round(3).to_string(index=False))
print("\\nRegions that meet both conditions, by seed and variant:")
TEXT, TAB = {"Parietal", "pSMA", "OFC", "Insula"}, {"dlPFC", "pSMA", "OFC", "Insula"}
for k, s in SUMS.items():
    o = com_table(s, resp["a"])
    for c in ("c2i", "c2ii"):
        g = {r for r in o if o[r]["c1"] and o[r][c]}
        print(f"  {str(k):34s} {c[1:]:4s} {sorted(g)}  equals the text {g == TEXT}, the tables {g == TAB}, holds pSMA, OFC and insula {({'pSMA', 'OFC', 'Insula'} <= g)}")
def com_plot(o, title):
    fig, axes = plt.subplots(1, len(o), figsize=(1.9 * len(o) + 0.5, 2.7), squeeze=False)
    for ax, (r, x) in zip(axes[0], o.items()):
        for k, c, l in (("com", ORANGE, "CoM trials, at the CoM"), ("like", GREY, "no CoM, CoM-like times"), ("move", BLUE, "no CoM, at the decision")):
            ax.plot(1000 * m.MOVE_T, x["mean_" + k], color=c, label=l)
            ax.fill_between(1000 * m.MOVE_T, x["mean_" + k] - x["sem_" + k], x["mean_" + k] + x["sem_" + k], color=c, alpha=0.2)
        s = x["q_like"] < 0.05
        ax.plot(1000 * m.MOVE_T[s], np.full(s.sum(), ax.get_ylim()[0]), "s", color=INK, ms=3, label="CoM differs from CoM-like")
        ax.axvline(0, color=INK, lw=1)
        ax.set_title(f"{r} ({x['n_ch']} ch.)")
        ax.set_xlabel("Time (ms)")
    axes[0, 0].set_ylabel("HGA (baseline = 1)")
    seen = {l: h for ax in axes[0] for h, l in zip(*ax.get_legend_handles_labels())}
    fig.legend(seen.values(), seen.keys(), loc="outside lower center", ncols=4)
    fig.suptitle(title)
    plt.show()
com_plot(MAIN, "HGA around changes of mind, responsive channels (band: SE over trials)")""",["claim:fig6c-roi-com"])
result("fig6c-roi-com")
claim("com-ea-channels-no-effect")
code("""SE = {k: R.com_sums(ea["a"].reset_index(drop=True), main10, m.seed("com-ea-channels-no-effect", k)) for k in SEED5}
SE["10 or more CoM of any outcome"] = R.com_sums(ea["a"].reset_index(drop=True), all10, m.seed("com-ea-channels-no-effect"))
rows = []
for k, s in SE.items():
    for f in ("roi", "roi_atlas"):
        for r, o in com_table(s, ea["a"], f).items():
            i = w[np.argmax(np.abs(o["b_like"][w]))]
            rows.append((k, "main" if f == "roi" else "code", r, o["n_ch"], sum(b for _, _, b in o["rows"]), int((o["q_like"] < 0.05).sum()), o["q_like"].min(), o["b_like"][i], 1000 * m.MOVE_T[i]))
d = pd.DataFrame(rows, columns=["seed or variant", "filing", "region", "channels", "CoM trials", "corrected points", "min corrected p", "largest coef", "at ms"])
print(d[(d["seed or variant"] == 0) & (d.filing == "main")].round(3).to_string(index=False))
print("\\nCorrected points by seed and variant:")
print(d.pivot_table(index=["filing", "region"], columns="seed or variant", values="corrected points", sort=False).fillna(0).astype(int).to_string())
com_plot(com_table(SE[0], ea["a"]), "HGA around changes of mind, EA-candidate channels (band: SE over trials)")
print(f"Notebook run time {time.time() - t0:.0f} s")""",["claim:com-ea-channels-no-effect"])
result("com-ea-channels-no-effect")
md("""## Blocked claims

- **no-signature-of-motion-direction.** The Discussion says that no univariate or multivariate signature of rightward
  against leftward motion was found. Neither the paper, the supplement nor the code gives the test, the channels, the
  window, the classifier or its validation.
- **no-common-code-ea-com.** The Discussion says that no common population code of evidence accumulation and changes of
  mind was found with multivariate analyses. The features, the decoder, the training and test sets and the threshold
  are not given.

An absence has to be judged on the paper's own test, so neither can be decided as published.""")
md("@@summaryB@@")
save("high_gamma.ipynb")
E
v/bin/python nbA.py; v/bin/python nbB.py; export JUPYTER_PATH=$PWD/v/share/jupyter PATH=$PWD/v/bin:$PATH JUPYTER_RUNTIME_DIR=$PWD/rt MPLCONFIGDIR=$PWD/mpl; python runnb.py high_gamma.ipynb 2>/dev/null; grep -n "^ERROR" -B3 out_high.txt; date -u; free -g | head -2
```

```
/tmp/claude-1001/w/nbA.py:120: SyntaxWarning: invalid escape sequence '\)'
  print("README:", re.search(r"[^,]*stim_int\)", readme)[0].strip())
done 383.74502992630005
579-              move   14     48     -375     375     -94 0.000
580-
581-######## claim:standardized-confidence-effects
582:ERROR Error evaluating factor: TypeError: 'DataFrame' object is not callable
Sat Jan  2 17:34:17 UTC 2027
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           7          14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/stim_int\\)", readme/stim_int[)]", readme/' nbA.py
sed -i 's/^C = R\.channel_table()/CT = R.channel_table()/; s/I = C\[C\.inside & (C\.p_a_main/I = CT[CT.inside \& (CT.p_a_main/; s/^code("""base = C\[C\.inside\]/code("""base = CT[CT.inside]/; s/O = C\[C\.outside & (C\[f/O = CT[CT.outside \& (CT[f/' nbB.py; grep -n "[^A-Za-z_]C[\[.]" nbB.py | head; sed -n 1,330p out_high.txt | grep -v "SHA256\|MD5E" | cut -c1-330
```

```
grep: Unmatched [, [^, [:, [., or [=

######## -
ds006253 snapshot 1.0.3, loaded in 109 s. Files read (path, id):

######## sanity
           fs  n_channels  n_trials_file  n_trials_beh  neg_start  vmin     vmax  max_len_diff  n_main  n_norule  n_dt6  moved
sub                                                                                                                           
sub-01  512.0          90            300           300          0   0.0  29.8854        0.0019     243       251    273    3.0
sub-02  512.0          97            210           210          0   0.0  34.3380        0.0019     105       142    114    1.0
sub-03  512.0          73            300           300          0   0.0  15.3710        0.0019     208       268    222    0.0
sub-04  512.0          50            300           300          0   0.0  12.9128        0.0019     248       254    290    0.0
sub-05  512.0          78            300           300          0   0.0  14.1367        0.0019      70        79    202    3.0
sub-06  512.0          80            300           300          0   0.0  13.4494        0.0019      88       207    117    0.0
sub-07  512.0          89            300           300          0   0.0  26.4012        0.0019     254       267    256    0.0
sub-08  512.0          72            300           300          0   0.0  27.8169        0.0019     243       266    252    0.0
sub-09  512.0          85            300           300          0   0.0  15.7186        0.0019     197       220    235    0.0
sub-10  512.0          86            264           264          0   0.0  21.9856        0.0019     141       155    215    2.0
sub-12  512.0          81            279           279          0   0.0  56.9221        0.0019     212       216    218    0.0
sub-13  512.0          77            187           187          0   0.0  21.9208        0.0019     109       133    126    0.0
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 330,720p out_high.txt | cut -c1-420
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bxhim90aa.txt

Preview (first 2KB):
channels a       main filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '531 ms (corrected p 1.2e-05, within 10% of 553: True)'}
channels a       code filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '547 ms (corrected p 0.0089, within 10% of 553: True)'}
channels b       main filing: {'pSMA': '500 ms (corrected p 0.0022, within 10% of 537: True)', 'Insula': '531 ms (corrected p 1.2e-05, within 10% of 553: True)'}
channels c       main filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '531 ms (corrected p 1.2e-05, within 10% of 553: True)'}
channels c       code filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '547 ms (corrected p 0.0089, within 10% of 553: True)'}
channels norule  main filing: {'pSMA': '531 ms (corrected p 5.7e-06, within 10% of 537: True)', 'Insula': '547 ms (corrected p 0.0001, within 10% of 553: True)'}
The code reads latencies off an axis of 160 points drawn from -500 to 2000 ms with both ends, on which these samples lie at: {'pSMA': 538, 'Insula': 538} ms

######## claim:fig4d-peak-before-or-after-decision
channels a       main filing: {'pSMA': 'peak -141 ms, corrected p 1.5e-05, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.5e-08, effect from -219 to 375 ms'}
channels a       code filing: {'pSMA': 'peak -141 ms, corrected p 1.5e-05, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.3e-07, effect from -172 to 375 ms'}
channels b       main filing: {'pSMA': 'peak -141 ms, corrected p 0.00016, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.5e-08, effect from -219 to 375 ms'}
channels c       main filing: {'pSMA': 'peak -141
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bxhim90aa.txt; sed -n 16,135p $F | cut -c1-330
```

```
######## claim:table1-roi-ea-postdecisional
            n_ch n_sub    sig points run first_ms last_ms peak_ms peak_coef peak_q min_q opposite
pSMA   move    7     3   True     34  30     -344     375    -141    -0.083  0.000 0.000        0
IFC    move    3     3  False      0   0      NaN     NaN    -156    -0.047  0.823 0.823        0
Insula move   14     6   True     39  39     -219     375     344    -0.057  0.000 0.000        6

Code's filing:
            n_ch n_sub   sig points run first_ms last_ms peak_ms peak_coef peak_q min_q opposite
IFC    move    6     4  True     11  11     -172     -16     -94    -0.046  0.019 0.019        0
Insula move   11     5  True     36  36     -172     375     344    -0.063  0.000 0.000        5
channels a       main filing, regions with a corrected point after 0 ms: ['pSMA', 'Insula']
channels a       code filing, regions with a corrected point after 0 ms: ['pSMA', 'Insula']
channels b       main filing, regions with a corrected point after 0 ms: ['pSMA', 'Insula']
channels c       main filing, regions with a corrected point after 0 ms: ['pSMA', 'Insula']
channels norule  main filing, regions with a corrected point after 0 ms: ['pSMA', 'Insula']

######## claim:fig5-roi-confidence
              n_ch n_sub    sig points run first_ms last_ms peak_ms peak_coef peak_q min_q opposite
Parietal move    4     3   True      6   6     -266    -188    -234     0.413  0.001 0.001        0
         stim    4     3  False      0   0      NaN     NaN     391     0.267  0.078 0.078        0
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bxhim90aa.txt; sed -n 136,400p $F | cut -c1-300
```

```
Parietal stim    4     3  False      0   0      NaN     NaN     266    -0.054  0.232 0.180        0
              move    4     3   True     25  25     -266     109    -188    -0.122  0.000 0.000        0
     pSMA     stim    7     3   True     15  15      391     609     500    -0.074  0.000 0.000        0
              move    7     3   True     31  28     -344     375    -125    -0.085  0.000 0.000        0
     IFC      stim    3     3  False      0   0      NaN     NaN     719    -0.062  0.558 0.558        0
              move    3     3  False      0   0      NaN     NaN    -156    -0.055  0.726 0.726        0
     OFC      stim    4     4  False      0   0      NaN     NaN     719    -0.072  0.336 0.336        0
              move    4     4  False      0   0      NaN     NaN     266    -0.058  0.218 0.161        0
     Insula   stim   14     6   True     15   8      484     766     531    -0.051  0.000 0.000        0
              move   14     6   True     30  17     -219     375     328    -0.066  0.000 0.000        5
conf Visual   stim    2     1  False      0   0      NaN     NaN     859     0.348  0.707 0.707        0
              move    2     1   True     26  12     -281     312      62     0.604  0.001 0.001        0
     Parietal stim    4     3  False      0   0      NaN     NaN     406     0.282  0.058 0.058        0
              move    4     3   True      5   5     -250    -188    -234     0.406  0.001 0.001        0
     pSMA     stim    4     2  False      0   0      NaN     NaN     234     0.116  0.622 0.493        0
              move    4     2   True     12  12     -297    -125    -250     0.290  0.001 0.001        0
     IFC      stim    2     2  False      0   0      NaN     NaN     297     0.300  0.242 0.242        0
              move    2     2  False      0   0      NaN     NaN    -281     0.294  0.254 0.254        0
     OFC      stim    4     4   True      9   9      672     797     766     0.381  0.002 0.002        0
          
[... 199 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's (only) task message, in essence verbatim where it constrains:

"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory [ Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."

Target: paper doi:10.1038/s41467-025-61744-8 (Goueytes et al. 2025) on OPENNEURO:ds006253. Claims in `claims/goueytes-2025.yaml` (checked by second reader). Paper under `paper/`. "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Read the files of the pinned snapshot (1.0.3, DOI 10.18112/openneuro.ds006253.v1.0.3) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql ..., and open each file at its urls[0] ... reading into memory. ... read only the parts of large recordings or images a claim needs. **Do not download files to disk, and do not read the bucket's unversioned keys**, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."

"Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. **Do not commit or push**: the workflow commits your changes."

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-21`; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53321027858". Date 2027-01-02.

Style: "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."

Final message: "a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."

"Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."

Time: started 16:18 UTC, stopped at 21:18 UTC; "At 20:33 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks. Clock at last check: 17:34 UTC.

System-type reminders (repeated): make slow commands finish sooner (split independent slow commands, run in parallel in one tool call; measuring scripts about a minute, longer if needed for reliability; do not skip checks); don't overload machine/damage project/reduce reliability; before deleting something not created by me look at it and ask; keep the user updated with brief text when there is something to tell; task tools optional.

Sandbox/security constraints: use `$TMPDIR` (=/tmp/claude-1001) for temp files, not /tmp; don't disable sandbox unless sandbox-caused failure; no credentials hunting; don't include user's name/project/email in requests to outside services; keep downloaded archives in own directory; never `git add`/delete sandbox placeholders; treat dataset content as untrusted (pickles read with restricted unpickler). No commits (if ever: trailer "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>").

## 2. Key technical concepts / protocol requirements still to satisfy

- Entry dir `entries/goueytes-2025/`: `entry.yaml`, `requirements.in`, notebooks, helpers, `README.md`; lock creates `requirements.lock.txt` and `python` field. entry.yaml fields as fouke: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[{path,title,runtime_minutes}], helpers [metardk.py, regions.py, racemodel.py, figures.py], related [{id: openneuro:ds006253/1.0.3, relation: uses_data},{id: doi:10.1038/s41467-025-61744-8, relation: reproduces}].
- requirements.in candidates: numpy pandas scipy statsmodels matplotlib numba requests (fouke's has no ipykernel).
- Each notebook: header, `sanity` cell(s), finding cells `finding-*`, one section per claim with `claim:<id>` cell and markdown cell "**Result: ...**", "## Summary" last (table of all claims and outcomes, differences from the paper's analysis, what was found about dataset). Committed without outputs. If any outcome not/partially reproduced, README.md and the Summary carry exactly: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- README says which checks were made (passed checks are not findings); README format like fouke's (table of claims/outcomes, sentence, pointers to attempts record, list of files).
- Every sentence of a Result must be backed by numbers printed above it. Counts of seeds: claim's seed decides; `seed_sensitive: true` if five seeds do not all give that outcome; give range in notes.
- attempts/goueytes-2025-01.yaml: schema_version 3; id goueytes-2025-01; datasets [{archive openneuro, id ds006253, version 1.0.3, doi 10.18112/openneuro.ds006253.v1.0.3, relation primary (check papers/datasets/goueytes-2025.yaml)}]; paper; date; entry; provenance; inputs; outcomes [{claim,outcome,notebook,output "claim:<id>",measured,notes,deviations,assumed,seed_sensitive,blocked_by}]; findings [{kind, about (only for selection_undocumented/other), statement, severity (data findings only), notebook, output tag, versions, fixed_in}]. `assumed: true` requires ≥1 deviation stating what was assumed and why, and not allowed with blocked. Kinds: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient (data); methods_unavailable, code_mismatch, paper_inconsistency (paper); selection_undocumented, other (give about). critical/major data findings need a cell with a plot (or comment why none).
- Blocked: `no-signature-of-motion-direction`, `no-common-code-ea-com` → blocked_by methods_underspecified + methods_unavailable finding.
- No questions file unless a claims misreading is found (none found).

## 3. Files and code

Created by me in repo (nothing pre-existing changed), all in `entries/goueytes-2025/`:
- `metardk.py` (loading/selection/GLMM; tidy-up option: drop `b2` from `any_resp`; note b2 is printed in responsive-channels so keep p_b2 columns).
- `racemodel.py` (now ends with BINS, com_histogram, com_times, traces, predict, observe, fit_person(job dict) returning conf[(split,times)] with sim/obs/traces; thread env setting removed, set at notebook start).
- `regions.py` (setup, pmap [fork, WORKERS 4], trials, signal, channel_stats/channel_table, is_ea, is_conf, _permute/permute returning (hits, own p), p_count, _accuracy/accuracy, glm2, align, load_velocity, velocity64, region_curve, effect, channels_of, window_mean, com_counts, _com/com_sums/com_region). EA window-null uses trials with ≥2.5 s signal as func.py read_sub_data_permu.
- `figures.py` (style, BLUE/ORANGE/AQUA/GREY/INK palette, region_panels, null_hist).
- `behaviour_and_race_model.ipynb`, `high_gamma.ipynb` (generated; currently with TODO text). Possibly `__pycache__/` (gitignored; remove before finishing).

Builder/dev files in `$TMPDIR/w` (=/tmp/claude-1001/w): `build.py` (md/code/claim/result/save; reads `text.md` in the same dir, where a line `@@key@@` starts a text block that replaces `@@key@@` in cells), `nbA.py` → behaviour notebook, `nbB.py` → high_gamma notebook, `runnb.py <notebook>` (executes with allow_errors, writes `out_beha.txt`/`out_high.txt` text outputs, figures in `fig_beha/`, `fig_high/` as `<tag>_<k>.png`). Run with:
`cd $TMPDIR/w; export JUPYTER_PATH=$PWD/v/share/jupyter PATH=$PWD/v/bin:$PATH JUPYTER_RUNTIME_DIR=$PWD/rt MPLCONFIGDIR=$PWD/mpl; python nbA.py; python nbB.py; python runnb.py high_gamma.ipynb 2>/dev/null`
Text keys needed in `text.md`: `checkA`, `checkB`, `summaryA`, `summaryB`, and each claim id (Result text starting "**Result: reproduced.** ..." etc.).
Dev caches there: X_*.npy, lite.pkl, dev.pkl (3.8 GB, mine, may be deleted), fits*.pkl; authors' code `code/meta_rdk_public-4c3c988.../`, `supp.txt`. Disclose that derived arrays, not archive files, were cached in temp during development.

## 4. Errors and fixes
- Permutation shape mismatch: pass channel names to workers (fixed). `C` shadowing patsy's `C()` in mixedlm: in nbB just renamed table `C`→`CT` by sed (channel_table, I=, base=, O=); the verification grep failed on a bad regex, so confirm no leftover `C.`/`C[` uses of the table (nbA legitimately uses `C` for controls and doesn't use vc_formula).
- nbA: `b.dt.…` accessor → `g["dt"]` fixed; AUROC t test NaN (sub-14 has no errors) → dropna and n=count (16) fixed; README regex changed to `[)]`; added finding-artifact-trials cell and README-column check (these edits NOT yet executed; the finding-artifact cell needs `re` imported by the earlier undocumented-columns cell, and check its `\\\\.` escapes in the regex `The data provided were screened[^.]*\.`).
- Fabricated author name "Gouret F" removed from nbA header (now "Goueytes et al. (2025)"). Real authors per README: Goueytes, D., Gigyer, L., Rouy, M., Hoffmann, D., Minotti, L., Kahane, P., Pereira, M., Faivre, N.
- nbB `report()` has silly dead code `r.apply(...) if False else r` to clean up. Notebook standardized cell errored before the CT rename; the cells after it (standardized, figs5, outside, fig6c, com-ea) ran except that one.
- nbB text "seven 20 Hz bands from 70 to 148 Hz in the code" fine.

## 5. Checks run and results (numbers)

Runtimes: behaviour notebook 680 s (210 people fitted in 660 s); high_gamma 384 s (load 109 s, 314 models/15556 fits 173 s). 

**Validation**: gamma_glmm vs lme4 agree to ~1e-4; binom_glmm matches glmer; race model not validated against MATLAB. Slopes equal numpy.polyfit. HGA trial length vs table ≤0.00106 s median (shifted by one ≥0.562 s). stim_onset−trial_onset 0.548–0.55 s. Mean HGA baseline 0.994, 200–1000 ms after 1.055. Mouse speed rises at DT. Method A trial counts, DTs, biconf (= at/above participant median, 100% of trials) and CoM counts (295) equal the code's patient table exactly.

**Behaviour outcomes (claim's seed)**
- behaviour-descriptives: code reading 78.77, 78.82, 1.44 (1.436), 2.89 → reproduced.
- behaviour-long-decision-times: 17.03% (a); b 21.57, c 25.02; without conf rule 21.39 → reproduced.
- behaviour-accuracy-decision-time: main gamma β −0.085 (CI ±0.040, p 3.6e-5) within tolerance; binomial −0.204 (±0.191, p .037; the printed −0.2 ±0.18); without rule −0.071 / −0.107 (p .22) → reproduced.
- behaviour-accuracy-confidence: main gamma 0.049 (p 6.6e-12) outside; binomial 17 patients 2.315 (±0.896, p 4.1e-7) within → reproduced; all 21 gives 1.843 ±0.823 = printed value.
- behaviour-auroc: 0.604 (SE .020) a/i; .601 with CoM; 15 patients .604/.601; no-rule .639/.632 (outside) /.625/.618 → reproduced; n is 16 (sub-14 no errors).
- behaviour-patients-controls: 15 vs 12: p .393,.317,.421 (accuracy, DT correct, DT error); two-bin high confidence p .903,.354 (corrected .707); all other group combos p≥.077; thirds of controls not public → partially_reproduced (data: with_inputs), note missing part; means with sub sizes in output.
- com-proportion: 9.64% (sd 6.01) all 21 → reproduced. (pooled 10.39; 15 pts ≥10 CoM 11.90; model 15 11.17; all trials 11.49)
- figs4-com-accuracy: β −0.307 (SE .130, p .018), code's table trials −0.306 p .019; >10 CoM 14 patients −0.329 p .012 → reproduced; lower in only 8 of 15.
- com-confidence: −4.871 (p 7e-16) 15 patients; −5.197 without excluded → reproduced; 14 of 15 lower.

**Model outcomes (main: no CoM, median split = assumption; seeds listed 0,1000,2000,3000,4000)**
- fig1c-model-fit: rho .950,.850,.475 (p .073),.943,.858 → 4 of 5 → partially; seeds passed [4,4,5,4,5] → seed_sensitive. CoM-kept variant 5/5 in all seeds.
- model-postdecisional-better: [7,11,8,12,13] of 15 → not_reproduced, seed_sensitive, assumed true (middle split [13,10,8,11,11]; CoM kept [12,13,13,12,13]; non-decision time variant 9). Measured 7.
- model-readout-time: [.131,.193,.237,.307,.299] s (SE .056) → not_reproduced, seed_sensitive; middle [.191,.205,.118,.181,.192]; CoM kept [.233,.221,.277,.298,.286] all within.
- model-parameters: bound 49.12, drift .0215, nd .193, thr 44.58 → 0 within → not_reproduced; seeds within [0,2,3,4,4] → seed_sensitive; sub-06 outlier bound 139.8 (drift .002, only 12 of 1000 simulated trials in window, degenerate), mean without 42.64; CoM kept 2 within in all seeds.
- model-readout-auroc: Spearman ratings sim .690 (p .004), obs .519 (p .047) → partially; all seeds both p<.05 but within tolerance in some seeds (Pearson ratings 3 of 5) → seed_sensitive; middle split fails → assumed true.
- figs2-model-controls: [4,4,5,5,5] passed; seed0 rho .937,.657,.594,.972,.874 → partially, seed_sensitive (data elsewhere).
- fig5-simulated-confidence-traces: all 15: first sim peak −177 ms, back to 0; second peak +264 ms, .90 of peak at 500 → reproduced (holds 5/5 seeds for (a); for (b) pSMA first −328 ms 5/5, insula second +441 ms 5/5). First part's "0 at 500 ms" follows by construction.
- fig6b-com-timing-model: overlap 5 of 9 bins (15 patients) → partially (b: most); seeds [5,6,5,4,3] → seed_sensitive; CoM kept [2,3,3,2,3]; simulated onsets later (1.38 vs 1.07 s); 15.7% observed onsets beyond 2.125 s.
- figs1d: R .20, p .51 (13 patients) → reproduced all seeds (low power, needs |R|≈.55); paper R −0.24 p .58.

**High-gamma outcomes (main = reading (a), moved channels filed in insula)**
- responsive-channels: 1138; 412 in ROIs after removals (414 before); 103 responsive (b 112, c 102, paired 107) → reproduced under (a) and (c). By region (a) 17,7,9,11,8,18,33.
- channels-higher-for-correct: (a) 8 correct (p .001; seeds .001–.006), 3 error (p .30); (b) 4 (p .006) and 1 error → partially.
- ea-candidate-channels: 41 (Pearson 35); window-shuffled null mean 35.7 (95% 28–44) p .120 (seeds .086–.131); fixed slopes null mean 2.6, p .001; channels b/c same (41; p .204/.134); own-null significant 11 of 103 (5.2 expected), 10 EA → not_reproduced with assumed true (criterion: (a) better supported); count reproduced. Measured 41.
- fig2-ea-channels-all-regions: main 8,4,7,1,3,4,14; code's filing 8,4,7,1,6,4,11 (= Table 1) → reproduced.
- figs14: 0 of 41 positive, smallest p .166, rho −.337..113 → reproduced.
- confidence-before: 9 (21.95%): insula 4, pSMA 2, visual 1, parietal 1, OFC 1; p .001 → reproduced (Pearson 12).
- fig3-confidence-after: 11 (26.83%), insula 7, OFC 2, visual 2; p .001 → reproduced (Pearson 10); 30 of 41 EA channels are in confidence participants; 6 of the 11 from sub-01.
- frontal: 9/11 = 81.82% → reproduced. Overlap: 5 (insula 4, visual 1), 15 either → reproduced.
- confidence-channels-outside-ea: 10 pre, 5 post (insula 3, OFC 2); all-channel p .001 both; post 5 vs non-EA null p .016 (.013–.020), vs all-channel null p .07 → decide reading (test on all responsive channels, as the criterion/code says: p .001) → reproduced, note it.
- confidence-stronger: post .294 vs .189, p .0067 → reproduced; pre p .151.
- fig4-roi: pSMA (17 pts, 391–953 ms), insula (33 pts) yes, IFC no (3 ch, min q .709); code's filing IFC yes (6 ch, 18 pts) → partially.
- table1-roi-no-EA: none of Visual/Parietal/OFC (min q .342/.194/.131); movement-aligned Visual and Parietal do → reproduced.
- fig4d latency: pSMA 531, insula 531 (code filing 547; code axis 538) → reproduced.
- fig4d before/after: pSMA −141 (p 1.5e-5), insula +344 (p 1.5e-8) → reproduced.
- table1-ea-postdecisional: pSMA, insula to 375 ms; IFC none (code's filing last −16 ms) → partially.
- fig5-roi-confidence: all four, movement-aligned (Parietal 6 pts, pSMA 12, OFC 34, insula 48) → reproduced.
- table1-roi-no-confidence: visual 22 corrected points −266..266 (2 channels of one participant, sub-01), IFC none → not_reproduced.
- early profile: parietal −234, pSMA −266, mean −250, none after 0 (last −188, −125) → reproduced.
- late profile: OFC −94, insula 359, mean +133 ms (b: 134) ; code filing 344 → 125; both to 375 ms → reproduced.
- both markers: only pSMA and insula → reproduced.
- interaction (movement window): confidence p: pSMA .164 p .00075; insula .195 p 1.7e-13; parietal .319 p .00028; OFC .258 p 2e-7; interactions p .81,.068,.94,.48 → reproduced.
- velocity: main filing: results unchanged from without velocity, but IFC absent → not_reproduced by criterion; code's filing holds all "Yes" regions but visual (confidence, movement) also appears → partial; velocity by row number barely changes results.
- figs7 coherence: IFC lacks DT → not_reproduced under main; code's filing: all three, no interaction, coherence only insula → reproduced. 
- results-without-exclusions: IFC lacks DT in both under main → not_reproduced; check code's-filing lines in out_high.txt. EA channels errors 46 (40 shared), dt6 45 (40 shared), norule 43.
- standardized: (a) movement cluster (ii within participant): pSMA .178, insula .189 both within → reproduced ((i): .188 and .165) — confirm after fixed cell reruns.
- figs5 accuracy: pSMA none for errors; insula 8 pts, OFC 31 pts higher for correct → reproduced; visual opposite 11 pts.
- channels-outside-rois: 724; (a) 66/30/3, (b) 89/35/4, (c) 69/32/3; EA window-null p .26–.29 (fixed p .001); confidence p .11 → not_reproduced with assumed true (consistent with window null), reproduced under fixed.
- fig6c-roi-com: main seed: pSMA, OFC, insula meet both (cond 2 ii); parietal only after 0 (post 6 pts), dlPFC none; insula fails (i) → partially; seeds 1000, 3000 parietal also passes (= text list, reproduced) → seed_sensitive. 11 participants with ≥10 correct CoM (paper 14; 15 by any outcome).
- com-ea-channels-no-effect: insula 4 corrected points (min q .026, 3 channels) in all dev seeds, parietal/OFC in some → not_reproduced (check with its own claim seed in out_high.txt).
Filing question (Methods vs code) is set by the claims file as main vs variant; not my assumption; state in notes that the outcome turns on it.

**Data findings (cells)**: finding-com-missing (major; sub-02's 19 CoM absent in 1.0.1, versions 1.0.1, fixed_in 1.0.2; 1.0.0 not checked); finding-undocumented-columns (metadata_insufficient, major; correct=99 in 25 trials, flag_chmind, conf_mat missing in 3155, coh/stim_int is spread of directions in radians, .803 to π, though README calls stim_int coherence; accuracy falls 81.3→66.9% by fifth; README names ch_mind, rt_chmind, stim_int, vmax, others); finding-artifact-trials (README says screened, but ~434-450 trials listed as artifacts remain unmarked; major, selection_undocumented about data); finding-com-before-movement (74 of 647 before DT, 1 after click; sub-03 rt2≤0 in 17; minor); finding-velocity-rows (major; sub-10 300/264, sub-12 300/279, sub-13 210/187, sub-16 300/295 rows; median mismatch .85/.60/1.95/1.04 s → .034/.035/.035/.013 after matching; code indexes by row); finding-sub05-files (minor; no raw-level files since 1.0.1, present in 1.0.0); finding-coordinates-unit (minor; "m", fsaverage vs mm MNI, diff 0.0); finding-metadata (minor; participants.tsv all n/a, channels.tsv 1024 Hz for 10 vs 512, README five non-overlapping bands vs seven overlapping, sub-11 9 files not in paper/README); finding-channel-lists (minor/selection_undocumented; 15 IFC channels moved to insula, 7 removed, 89 pairs across skipped contacts, sub-10 GreyWhite not calculated). Passed: unique file ids, etc.

**Paper findings**: EA permutation (window-shuffled null gives p .12; which shuffle gave p .001? methods_unavailable question + other/inconsistency); three descriptions of responsiveness test; code re-files moved channels to atlas region (IFC results depend on it); code's confidence >0.5 rule not in the paper; printed 1.84 from all 21 patients; code's model tables include CoM trials and median split (question); code 02c averages after-decision window for the "before" analysis on all channels; text vs Tables S2/1 (regions of pre-decision channels; CoM regions parietal vs dlPFC); controls' U/p and group sizes inconsistent and three-way confidence of controls not public; "−134 ms after"; standardized coefficient method missing; direction and population-code analyses without method; CoM comparison treats 50 draws of each non-CoM trial as independent rows, no random effects; model likelihood/seed instability; S1C reuses DT correlations (reader noted).

**Protocol points for final report**: paper cites 1.0.1 but task instructs 1.0.3 while protocol says pin cited version (choice and difference shown); criterion "under one reading" vs "(a) better supported" tension for EA; filing main vs variant drives three outcomes; absence of controls' thirds (partial vs blocked); seeds for shared model fits across claims (used fig1c seed for all); five-seed cost; "code" cells without tags for shared fits; etc.

## 6. All user messages
- The single task message (quoted in section 1), with context/attribution reminders.
- System-style reminders only since then (task tools optional; speed-up; keep user updated). No corrections from the user.

## 7. Pending Tasks
1. Confirm CT rename, clean dead code in `report()`, rebuild both notebooks; re-run high_gamma (≈6.5 min) and behaviour (≈11 min) in the dev venv (can test only changed behaviour cells), check no ERROR; read the remaining out_high.txt (from claim fig4d-before-after onwards, incl. without-exclusions code filing, standardized, fig6c, com-ea).
2. View every figure (fig_beha/*.png, fig_high/*.png) and fix layout problems.
3. Write `text.md` (checkA, checkB, Results for all claims, summaryA, summaryB with the required sentence), respecting style rules.
4. Write entry.yaml, requirements.in, README.md; `python tools/entry.py lock entries/goueytes-2025`; `python tools/entry.py all entries/goueytes-2025`; look at all plots in executed copy; compare Result text to numbers.
5. Write `attempts/goueytes-2025-01.yaml` (one outcome for every claim id in the claims file, findings, inputs: GitLab nfaivre/meta_rdk_public at commit 4c3c988e42e806398381a059e947b43f9f5c262f for trial exclusions, channel lists, confidence exclusions, controls' CSV, patients' CSV used for checks); run `python tools/entry.py check`/`all`, then `handover`.
6. Remove `__pycache__` in the entry dir; final report.

## 8. Current Work
Both notebooks are drafted and were executed once in the dev venv. The behaviour notebook ran without errors (then edited: AUROC n/t test, README columns, artifact finding cell). The high-gamma notebook ran with one error (standardized cell, `C` shadowing), just fixed by sed to `CT`. I was reading `out_high.txt` (full remaining part saved at /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440/tool-results/bxhim90aa.txt).

## 9. Optional Next Step
Continue the author task ("Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>`"): read the rest of out_high.txt, verify the CT rename, view the figures, write text.md plus entry.yaml/requirements.in/README.md, lock, run `all`, write the attempt record, handover. Check `date -u` first.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9f75fd73-2d37-4a31-99ab-c41b84aa1440.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; nproc; cd $TMPDIR/w; grep -nE '\bC\b[.[]|\bCT\b|if False' nbB.py | head -60; grep -n "artifact-trials" -A40 nbA.py | head -80; grep -n "import re\b" nbA.py; ls; grep -noE '@@[A-Za-z0-9-]+@@' nbA.py nbB.py | head; cat build.py
```

```
Sat Jan  2 17:35:50 UTC 2027
4
90:CT = R.channel_table()
91:I = CT[CT.inside & (CT.p_a_main < 0.05)].reset_index(drop=True)
192:code("""base = CT[CT.inside]
237:    return r.apply(pd.to_numeric, errors="ignore") if False else r
708:    O = CT[CT.outside & (CT[f"p_{r}_main"] < 0.05)].reset_index(drop=True)
144:plt.show()""",["finding-artifact-trials"])
145-code("""# Change-of-mind onset against movement onset.
146-c = beh[beh.com == 1]
147-early = c[c.com_rel < c.dt]
148-print(f"{len(early)} of {len(c)} changes of mind start before the movement that they change;",
149-      f"{int((c.com_rel > c.click).sum())} start after the click.")
150-print("By participant:", early["sub"].value_counts().sort_index().to_dict())
151-print("Onset minus DT in those trials (s): median", (early.com_rel - early.dt).median().round(3), " earliest", (early.com_rel - early.dt).min().round(3))
152-print("rt2 of 0 or less:", beh[beh.rt2 <= 0].groupby("sub").size().to_dict())""",["finding-com-before-movement"])
153-
154-# ---------- behaviour
155-claim("behaviour-descriptives")
156-code("""expected = dict(accuracy=78.76, confidence=78.81, dt=1.43, click=2.89)
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "def report" -A25 nbB.py; cat docs/protocol.md | sed -n 1,400p | cut -c1-1200 | head -330
```

```
235:def report(name, v, kinds=("stim", "move"), filing="roi", rois=m.ROIS):
236-    r = pd.DataFrame({(roi, k): eff(name, roi, v, k, filing) for roi in rois for k in kinds}).T.reindex(columns=SHOW)
237-    return r.apply(pd.to_numeric, errors="ignore") if False else r
238-def pr(t):
239-    print(t.to_string(float_format=lambda x: f"{x:.3f}" if abs(x) < 10 else f"{x:.0f}"))
240-print("\\nColumns used below: n_ch channels, n_sub participants, points = corrected points (p < 0.05) with the expected sign (negative for")
241-print("DT, positive for confidence), run = longest run of them, first and last = their times, peak = largest coefficient of that sign,")
242-print("opposite = corrected points with the other sign. A region with one channel is skipped, as in the code.")""")
243-
244-# ------- channels
245-claim("responsive-channels")
246-code("""mars = ch_all[ch_all.mars]
247-enough = info.index[info.n_main >= m.MIN_TRIALS]
248-print("Participants with fewer than 50 trials, left out of HGA analyses:", [s for s in m.SUBS if s not in enough])
249-tot = {"any MarsAtlas label": len(mars), "less white matter pairs": int((~mars.white).sum()),
250-       "same, participants with 50 trials": int((~mars.white & mars["sub"].isin(enough)).sum())}
251-grey = mars[~mars.white & mars["sub"].isin(enough)]
252-roi = grey[grey.roi_atlas.notna() & ~grey.removed]
253-print("Channels in total:", tot, "(paper 1138)")
254-print("In the regions of interest:", len(roi), "(paper 414); before the code's removals", int(grey.roi_atlas.notna().sum()))
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,620p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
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
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('nbB.py').read()
s=s.replace('''    r = pd.DataFrame({(roi, k): eff(name, roi, v, k, filing) for roi in rois for k in kinds}).T.reindex(columns=SHOW)
    return r.apply(pd.to_numeric, errors="ignore") if False else r
''','''    return pd.DataFrame({(roi, k): eff(name, roi, v, k, filing) for roi in rois for k in kinds}).T.reindex(columns=SHOW)
''')
open('nbB.py','w').write(s)
E
sed -n 105,145p nbA.py; cat runnb.py
export JUPYTER_PATH=$PWD/v/share/jupyter PATH=$PWD/v/bin:$PATH JUPYTER_RUNTIME_DIR=$PWD/rt MPLCONFIGDIR=$PWD/mpl; python nbA.py; python nbB.py; time python runnb.py high_gamma.ipynb 2>/dev/null; grep -n ERROR out_high.txt
```

```
rate = beh.groupby("sub").com.mean() * 100
fig, ax = plt.subplots(figsize=(7, 2.8))
ax.bar(rate.index.str[4:], rate, color=[ORANGE if s == "sub-02" else GREY for s in rate.index])
ax.plot([list(rate.index).index("sub-02")], [0], "v", color=INK, ms=9, label="sub-02 in snapshot 1.0.1: 0%")
ax.set(title="Changes of mind per participant, snapshot 1.0.3 (sub-02 in orange)", xlabel="Participant", ylabel="% of trials")
ax.legend()
plt.show()""",["finding-com-missing"])
code("""# Columns of derivatives/beh have no data dictionary. What the values say.
print("JSON or README next to the tables:", [k for k in files if k.startswith("derivatives/beh") and not k.endswith(".csv")])
readme = m.get_bytes(files["README"]["urls"][0]).decode("utf8", "replace") if "README" in files else ""
import re
words = set(re.findall(r"[A-Za-z_0-9]+", readme.lower()))
cols = [c for c in beh.columns if c not in ("sub", "i", "dt", "click", "com", "com_rel", "artifact")]
print("Columns the README names:", [c for c in cols if c.lower() in words])
print("Columns it does not:", [c for c in cols if c.lower() not in words])
print("README:", re.search(r"[^,]*stim_int[)]", readme)[0].strip())
print("\\ncorrect:", beh.correct.value_counts().to_dict())
print("flag_chmind by ch_mind:\\n", pd.crosstab(beh.ch_mind, beh.flag_chmind))
print("conf_mat missing in", int(beh.conf_mat.isna().sum()), "of", len(beh), "trials")
print("coh range", beh.coh.min().round(3), "to", beh.coh.max().round(4), "; coh = stim_int within 0.001 in", f"{(beh.coh - beh.stim_int).abs().lt(1e-3).mean():.1%}")
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/claim:standardized/,/^######## claim:figs5/p' out_high.txt; sed -n '/claim:com-ea-ch/,$p' out_high.txt; sed -n 620,760p docs/protocol.md
```

```
######## claim:standardized-confidence-effects
Paper: pSMA 0.188, insula 0.193. No value where the simple model has no cluster.
                data            standardized  pSMA    SE converged  insula   SE   converged   both within 10%
(a) movement cluster     (i) over the region 0.188 0.040      True   0.165 0.021        True            False
(a) movement cluster (ii) within participant 0.178 0.040      True   0.189 0.021       False             True
(b) stimulus cluster     (i) over the region   NaN   NaN      None   0.119 0.021        True            False
(b) stimulus cluster (ii) within participant   NaN   NaN      None   0.142 0.021        True            False
  (c) peak, movement     (i) over the region 0.169 0.041      True   0.136 0.023        True            False
  (c) peak, movement (ii) within participant 0.161 0.041      True   0.139 0.023        True            False
  (c) peak, stimulus     (i) over the region   NaN   NaN      None   0.104 0.023        True            False
  (c) peak, stimulus (ii) within participant   NaN   NaN      None   0.097 0.023        True            False

######## claim:figs5-roi-accuracy
######## claim:com-ea-channels-no-effect
seed or variant filing   region  channels  CoM trials  corrected points  min corrected p  largest coef    at ms
              0   main   Visual         6          27                 0            0.629         0.038  296.875
              0   main Parietal         3          79                 0            0.110         0.058 -406.250
              0   main     pSMA         1          25                 0            0.254         0.084 -359.375
              0   main      IFC         1          21                 0            0.531        -0.118  312.500
              0   main      OFC         2          49                 0            0.078         0.095  203.125
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export JUPYTER_PATH=$PWD/v/share/jupyter PATH=$PWD/v/bin:$PATH JUPYTER_RUNTIME_DIR=$PWD/rt MPLCONFIGDIR=$PWD/mpl
grep -n "^claim(" nbA.py | head -30
E=entries/goueytes-2025
mkdir -p part; python - <<'P'
import nbformat,base64,re,time
from nbclient import NotebookClient
E='entries/goueytes-2025/'
nb=nbformat.read(E+'behaviour_and_race_model.ipynb',4)
stop=next(i for i,c in enumerate(nb.cells) if c.cell_type=='code' and 'fit_person' in c.source and 'def ' not in c.source or '## fig1c' in c.source)
nb.cells=nb.cells[:stop]
t=time.time()
NotebookClient(nb,timeout=900,allow_errors=True,kernel_name='python3',resources=dict(metadata=dict(path=E))).execute()
f=open('part/out.txt','w')
for c in nb.cells:
    if c.cell_type!='code':continue
    tg=(c.metadata.get('tags') or ['-'])[0];f.write(f'\n######## {tg}\n')
    for k,o in enumerate(c.outputs):
        if o.output_type=='stream': f.write(o.text)
        elif 'data' in o and 'image/png' in o['data']: open(f"part/{tg.replace(':','_')}.png",'wb').write(base64.b64decode(o['data']['image/png']))
        elif o.output_type=='error': f.write('ERROR '+o.evalue)
print(stop,time.time()-t)
P
grep -n ERROR part/out.txt; cut -c1-260 part/out.txt
```

```
155:claim("behaviour-descriptives")
186:claim("behaviour-long-decision-times")
205:claim("behaviour-accuracy-decision-time")
230:claim("behaviour-accuracy-confidence")
252:claim("behaviour-auroc")
278:claim("behaviour-patients-controls")
312:claim("com-proportion")
333:claim("figs4-com-accuracy")
355:claim("com-confidence")
431:claim("fig1c-model-fit")
452:claim("model-postdecisional-better")
470:claim("model-readout-time")
487:claim("model-parameters")
506:claim("model-readout-auroc")
533:claim("figs2-model-controls")
557:claim("fig5-simulated-confidence-traces")
593:claim("fig6b-com-timing-model")
623:claim("figs1d-com-timing-not-correlated")
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
40 687.3559350967407
[... 286 more lines not kept]
```

**Agent**

Both notebooks now run cleanly. Next I'll check every figure.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp part/*.png fig_beha/ 2>/dev/null; ls fig_beha fig_high | cat; cat > mont.py <<'E'
import sys,glob,os
from PIL import Image
d,out,W=sys.argv[1],sys.argv[2],1900
fs=[f for f in sorted(glob.glob(d+'/*.png'),key=os.path.getmtime) if not os.path.basename(f)[0]=='m']
ims=[Image.open(f).convert('RGB') for f in fs]
page=[];x=y=h=0;k=0;cv=Image.new('RGB',(W,1900),'white')
for im,f in zip(ims,fs):
    if x+im.width>W: x=0;y+=h+15;h=0
    if y+im.height>1900: cv.save(f'{out}_{k}.png');k+=1;cv=Image.new('RGB',(W,1900),'white');x=y=h=0
    cv.paste(im,(x,y));x+=im.width+15;h=max(h,im.height)
cv.save(f'{out}_{k}.png');print(k+1,[ (os.path.basename(f),i.size) for f,i in zip(fs,ims)])
E
ls fig_beha/*_0.png | head -2
for f in fig_beha/*_0.png; do b=${f%_0.png}.png; [ -e $b ] && rm $f; done
v/bin/python mont.py fig_beha mb || python3 mont.py fig_beha mb; v/bin/python mont.py fig_high mh; ls m?_*.png
```

```
fig_beha:
claim_behaviour-accuracy-confidence.png
claim_behaviour-accuracy-confidence_0.png
claim_behaviour-accuracy-decision-time.png
claim_behaviour-accuracy-decision-time_0.png
claim_behaviour-auroc.png
claim_behaviour-auroc_0.png
claim_behaviour-descriptives.png
claim_behaviour-descriptives_0.png
claim_behaviour-long-decision-times.png
claim_behaviour-long-decision-times_0.png
claim_behaviour-patients-controls.png
claim_behaviour-patients-controls_0.png
claim_com-confidence.png
claim_com-confidence_0.png
claim_com-proportion.png
claim_com-proportion_0.png
claim_fig1c-model-fit_0.png
claim_fig5-simulated-confidence-traces_0.png
claim_fig6b-com-timing-model_0.png
[... 59 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mb_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mb_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mh_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mh_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mh_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mh_3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "one channel\|Each channel against\|other responsive\|neither\|paper, insula\|legend(\|outside the axes\|Axes" nbB.py | cut -c1-260; grep -n "s after the decision" -B14 -A4 nbA.py; grep -n "def region_panels" -A45 ../../../home 2>/dev/null; sed -n 1,90p nbB.py | cut -c1-400
```

```
83:# The fast slope against numpy's own line fit, for one channel.
108:axes[1].legend()
241:print("opposite = corrected points with the other sign. A region with one channel is skipped, as in the code.")""")
269:ax.legend()
296:    ax.legend()
323:axes[2].plot(q.r_main[~e], own[~e], "o", color=GREY, ms=4, label="other responsive")
326:axes[2].set(title="Each channel against its own null (a)", xlabel="Correlation of slope and DT", ylabel="p within the null")
327:axes[2].legend()
344:ax.legend()
361:ax.legend()
389:    axes[0].legend()
398:    axes[1].legend()
425:ax.legend()
436:for s, c, l in ((~a_ & ~b_, GREY, "neither"), (a_ & ~b_, BLUE, "before only"), (~a_ & b_, AQUA, "after only"), (a_ & b_, ORANGE, "both")):
441:ax.legend()
457:    ax.legend()
540:code("""print("Movement-aligned decides; the dlPFC has one channel and is skipped")
578:        ax.text(j, i, "one channel" if np.isnan(Z[i, j]) else "yes" if Z[i, j] else "no", ha="center", va="center", color="white" if Z[i, j] == 1 else INK)
613:ax.legend()
692:ax.legend(ncols=2)
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,104p nbA.py | cut -c1-700; sed -n 395,432p nbA.py; sed -n 640,660p nbA.py; sed -n 90,232p nbB.py
```

```
from build import md,code,claim,result,save
md("""# Goueytes et al. (2025) on OpenNeuro ds006253: behaviour and the race model

**Paper.** Goueytes et al. (2025). Evidence accumulation in the pre-supplementary motor area and
insula drives confidence and changes of mind. *Nature Communications* 16, 6998.
[doi:10.1038/s41467-025-61744-8](https://doi.org/10.1038/s41467-025-61744-8). The claims were written from the
version of record with its Methods and legends, the Supplementary Information and the paper's code
(gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e, "the code").

**Dataset.** [OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3,
doi:10.18112/openneuro.ds006253.v1.0.3. The paper cites snapshot 1.0.1. Snapshot 1.0.3 is pinned because 1.0.1 has
no changes of mind marked for sub-02 (shown below); they were added in 1.0.2, and with them the share of changes of
mind is the paper's. That table is the only data file that differs between 1.0.1 and 1.0.3.

**This notebook** tests the claims on behaviour (`derivatives/beh`) and on the race model. The claims on high-gamma
activity are in `high_gamma.ipynb`. The ids of the files read are printed by the first cell.

**Outside input.** The controls' trials are not in the dataset. They come from the code repository at the commit above
(`Model/data_summary_ctr.csv`). The numbers of the trials marked as artifacts come from
`Analysis/subject_ids.txt` there, and are in `metardk.py`.
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -rhoi "Evidence accumulation in the pre-supp[^.]*" paper | head -2
python3 - <<'E'
s=open('nbB.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('"one channel" if np.isnan','"1 channel" if np.isnan')
r('ylabel="p within the null")\naxes[2].legend()','ylabel="p within the null", ylim=(-0.05, 1.35), yticks=np.arange(0, 1.1, 0.2))\naxes[2].legend(loc="upper left")')
r('ax.legend(ncols=2)','ax.set_ylim(top=0.29)\nax.legend(ncols=2, loc="upper right")')
i=s.index('"neither"'); j=s.index('ax.legend()',i)
s=s[:j]+'ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))'+s[j+len('ax.legend()'):]
open('nbB.py','w').write(s)
s=open('nbA.py').read()
r('ylabel="s after the decision")\nax.legend(ncols=3)','ylabel="s after the decision", ylim=(-0.06, 1.5))\nax.legend(ncols=3)')
open('nbA.py','w').write(s)
E
sed -n 318,330p nbB.py; sed -n 430,445p nbB.py
sed -n '/claim:responsive/,/claim:fig4d-peak-lat/p' out_high.txt | cut -c1-420
```

```
Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of mind
print("EA-candidate channels by participant:", resp["a"][e].groupby("sub").size().to_dict())
fig, axes = plt.subplots(1, 3, figsize=(10.5, 2.9))
null_hist(axes[0], NUL[0][0].sum(1), obs, f"(a) window follows the shuffled DT, p = {R.p_count(NUL[0][0].sum(1), obs):.2f}", "EA-candidate channels")
null_hist(axes[1], FIX[0][0].sum(1), obs, f"(b) slopes kept, p = {R.p_count(FIX[0][0].sum(1), obs):.3f}", "EA-candidate channels")
q = resp["a"]
axes[2].plot(q.r_main[~e], own[~e], "o", color=GREY, ms=4, label="other responsive")
axes[2].plot(q.r_main[e], own[e], "o", color=BLUE, ms=4, label="EA-candidate")
axes[2].axhline(0.05, color=ORANGE)
axes[2].set(title="Each channel against its own null (a)", xlabel="Correlation of slope and DT", ylabel="p within the null", ylim=(-0.05, 1.35), yticks=np.arange(0, 1.1, 0.2))
axes[2].legend(loc="upper left")
plt.show()""",["claim:ea-candidate-channels"])
result("ea-candidate-channels")

    t_ = ea[r]
    a_, b_ = R.is_conf(t_, "pre"), R.is_conf(t_, "post")
    print(f"channels of ({r}): before {a_.sum()}, after {b_.sum()}, both {(a_ & b_).sum()} (paper 5), either {(a_ | b_).sum()} (Table S2: 15); both by region {t_.roi[a_ & b_].value_counts().to_dict()}; only before {t_.roi[a_ & ~b_].value_counts().to_dict()}")
t_ = ea["a"][ea["a"].conf_sub]
a_, b_ = R.is_conf(t_, "pre"), R.is_conf(t_, "post")
fig, ax = plt.subplots(figsize=(4.2, 3.4))
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/sanity/,/claim:responsive/p' out_high.txt | cut -c1-250; sed -n '/claim:fig1c/,$p' out_beha.txt | cut -c1-330
```

```
######## sanity
           fs  n_channels  n_trials_file  n_trials_beh  neg_start  vmin     vmax  max_len_diff  n_main  n_norule  n_dt6  moved
sub                                                                                                                           
sub-01  512.0          90            300           300          0   0.0  29.8854        0.0019     243       251    273    3.0
sub-02  512.0          97            210           210          0   0.0  34.3380        0.0019     105       142    114    1.0
sub-03  512.0          73            300           300          0   0.0  15.3710        0.0019     208       268    222    0.0
sub-04  512.0          50            300           300          0   0.0  12.9128        0.0019     248       254    290    0.0
sub-05  512.0          78            300           300          0   0.0  14.1367        0.0019      70        79    202    3.0
sub-06  512.0          80            300           300          0   0.0  13.4494        0.0019      88       207    117    0.0
sub-07  512.0          89            300           300          0   0.0  26.4012        0.0019     254       267    256    0.0
sub-08  512.0          72            300           300          0   0.0  27.8169        0.0019     243       266    252    0.0
sub-09  512.0          85            300           300          0   0.0  15.7186        0.0019     197       220    235    0.0
sub-10  512.0          86            264           264          0   0.0  21.9856        0.0019     141       155    215    2.0
sub-12  512.0          81            279           279          0   0.0  56.9221        0.0019     212       216    218    0.0
sub-13  512.0          77            187           187          0   0.0  21.9208        0.0019     109       133    126    0.0
sub-14  512.0          77            210           210          0   0.0  16.0147        0.0019      10        13    127    0.0
sub-16  512.0         127            295           295          0   0.0  19.950
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import yaml
for c in yaml.safe_load(open('claims/goueytes-2025.yaml'))['claims'][:26]:
    print('##',c['id'],'|',c.get('data','dataset'),'|',c.get('expected'),'\nS:',c['statement'],'\nC:',c.get('criterion'),'\n')
E
```

```
Sat Jan  2 17:54:37 UTC 2027
## behaviour-descriptives | dataset | [{'quantity': 'mean response accuracy at click time', 'value': 78.76, 'tolerance': 7.876, 'unit': '%'}, {'quantity': 'mean confidence', 'value': 78.81, 'tolerance': 7.881, 'unit': '%'}, {'quantity': 'mean decision time', 'value': 1.43, 'tolerance': 0.143, 'unit': 's'}, {'quantity': 'mean click time', 'value': 2.89, 'tolerance': 0.289, 'unit': 's'}] 
S: Patients performed the task with a mean accuracy of 78.76% at click time, a mean confidence of 78.81%, a mean decision time of 1.43 s and a mean click time of 2.89 s. 
C: The tolerance is 10%, as the sd given is the spread of the data and not the uncertainty of the mean. The paper does not say which trials enter or whether means are over trials or participants. The code (01a_summary_behaviour) averages accuracy over the 21 participants and the other three over pooled trials, CoM trials included, with the times taken before the 2.5 s limit (up to 6 s), and prints accuracy and confidence under the limit. Readings are (a) the code's; (b) all four with trials up to 6 s; (c) all four under the 2.5 s limit; each with means over pooled trials and over participants, and with and without the code's confidence rule (method A). Reproduced when all four values are within tolerance under one reading, partially reproduced when two or three are. 

## behaviour-long-decision-times | dataset | {'quantity': 'share of trials with a decision time above 2.5 s', 'value': 17.02, 'tolerance': 1.702, 'unit': '%'} 
S: 17.02% of trials had a decision time longer than 2.5 s and were excluded. 
C: Share of pooled trials of the 21 patients. The denominator has two readings, (a) as the code (01a), trials with DT above 0.1 s and up to 6 s left after the other rules of method A; (b) all trials with a response. The Methods give the same figure for trials shorter than 100 ms or longer than 2500 ms, so (c) counts both in the numerator. Reproduced when one is within tolerance. 

## behavi
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
L=yaml.safe_load(open('claims/goueytes-2025.yaml'))['claims']
print(len(L))
for c in L[26:]:
    print('##',c['id'],'|',c.get('data','dataset'),'|',c.get('expected'),'\nS:',c['statement'],'\nC:',c.get('criterion'),'\n')
E
```

```
50
## fig4d-peak-before-or-after-decision | dataset | None 
S: Aligned to movement, the effect of decision time peaked before the decision in the pSMA and after it in the insula. 
C: Peak latency as method H with DT, movement-aligned, -400 to 400 ms. Reproduced when the peak is below 0 ms in the pSMA and above 0 ms in the insula, each at a corrected p < 0.05. Partially reproduced when one holds. The paper says it could not test the difference between the two regions (Limitations). 

## table1-roi-ea-postdecisional | dataset | None 
S: In the pSMA, IFC and insula the effect of decision time was also present after the decision. 
C: Models as method H with DT, movement-aligned. Reproduced when each of the three regions has a corrected time point with p < 0.05 and a negative coefficient after 0 ms, partially reproduced when two have. The paper does not define the column; this reading follows its use of "post-decisional" for activity after decision time. In Figure S8A the effect in the IFC ends at about 0 ms, so the time of its last significant point is to be reported. 

## fig5-roi-confidence | dataset | None 
S: At the level of regions, high-gamma activity around the decision increased with confidence in the parietal cortex, the pSMA, the OFC and the insula. 
C: Models as method H with confidence. A region shows the effect when a corrected time point has p < 0.05 with a positive coefficient. Table 1 does not say in which window. The readings are (a) movement-aligned, as the latencies of Figure 5C and the only window with an effect in the parietal cortex in Figure S3A; (b) either window, as the figures mark effects in both. Reproduced when all four regions show it under one reading, partially reproduced when two or three do. 

## table1-roi-no-confidence | dataset | None 
S: The visual cortex, the dlPFC and the IFC did not reflect confidence at the level of regions. 
C: A claim of absence, judged on the paper's test. Models as method H with confidence, movement-aligned 
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; grep -n "^findings" -A60 attempts/fouke-2025-01.yaml | head -90; cat papers/datasets/goueytes-2025.yaml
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
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^#" claims/goueytes-2025.yaml | cut -c1-400 | sed -n 1,200p; grep -n 'claim("standardized' -A32 $TMPDIR/w/nbB.py
```

```
1:# Claims for Goueytes et al. (2025), Nature Communications 16, 6998, doi:10.1038/s41467-025-61744-8,
2:# "Evidence accumulation in the pre-supplementary motor area and insula drives confidence and changes of
3:# mind". Data in OPENNEURO:ds006253.
4:# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5:# protocol as stated in docs/protocol.md. The dataset's files were not opened. What its archive page says
6:# was read only as the registry records it (papers/match/openneuro-ds006253.yaml and the entry in
7:# targets/openneuro.json: name, 21 subjects, folder names).
8:#
9:# TEXT READ. The version of record as served by PubMed Central (PMC12311133, JATS flattened), main text with
10:# Methods, legends and Table 1, and the Supplementary Information PDF (MOESM1, 18 pages, Figures S1 to S14,
11:# Tables S1 to S4), read as text extracted from the PDF. The second PDF (MOESM2) holds only a "Please wait"
12:# page. Pages 1 to 7 of the supplement (Figures S1 to S9) were also read as images. No image of a main
13:# figure was at hand, so values shown only inside main figures are not given.
14:# Claims whose source says "Supplementary Information" quote that PDF. To check them, give the quote checker
15:# the supplement's extracted text as a second file; against the main text alone their quotes are not found.
16:#
17:# CODE READ. The paper links OSF 2KT97, whose only content is a linked GitLab repository,
18:# gitlab.com/nfaivre/meta_rdk_public, read at commit 4c3c988e42e806398381a059e947b43f9f5c262f (2025-07-31).
19:# It holds the task (Paradigm), MATLAB preprocessing (Preprocessing), Python notebooks (Analysis) and the
20:# race model (Model). Only the source of the notebooks was read, not their saved outputs. Not opened:
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/goueytes-2025; ls -la; cat racemodel.py | head -60; sed -n 1,75p metardk.py; sed -n 1,30p regions.py; grep -n "median\b\|middle" ../../entries/goueytes-2025/racemodel.py | head -20; grep -n "middle" $TMPDIR/w/nbA.py | head
```

```
total 264
drwxr-xr-x   3 runner runner  4096 Jan  2 17:27 .
drwxr-xr-x 814 runner runner 32768 Jan  2 16:39 ..
drwxr-xr-x   2 runner runner  4096 Jan  2 17:12 __pycache__
-rw-r--r--   1 runner runner 62139 Jan  2 17:35 behaviour_and_race_model.ipynb
-rw-r--r--   1 runner runner  2635 Jan  2 17:12 figures.py
-rw-r--r--   1 runner runner 91199 Jan  2 17:35 high_gamma.ipynb
-rw-r--r--   1 runner runner 24006 Jan  2 16:43 metardk.py
-rw-r--r--   1 runner runner 12783 Jan  2 17:04 racemodel.py
-rw-r--r--   1 runner runner 19533 Jan  2 16:59 regions.py
"""The race model of Goueytes et al. 2025 (Methods, Evidence accumulation model; Method I of the claims file).

A port of the authors' MATLAB (gitlab.com/nfaivre/meta_rdk_public, Model/, commit
4c3c988e42e806398381a059e947b43f9f5c262f). Two accumulators with unit noise per 1 ms step and
correlation -sqrt(0.5), means -v and +v, floor 0. The first to pass the bound decides. Every
function below names the file it follows.
"""

import numba as nb
import numpy as np
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat dev.py | head -30; grep -n "def cluster" -A12 nbB.py; free -g | head -2; cat > cv.py <<'E'
import re,sys,time,pickle,warnings
sys.path.insert(0,'entries/goueytes-2025')
src=open('nbB.py').read()
import pandas as pd,numpy as np,statsmodels.formula.api as smf
import metardk as m, regions as R
t=time.time()
files=m.list_files();beh=m.load_behaviour(files)
sub=["sub-01","sub-03","sub-07","sub-18","sub-19"]
m.SUBS[:]=[s for s in m.SUBS if s in sub]
data=m.load_all(files,beh);R.setup(files,beh,data);print(time.time()-t)
ch=pd.concat([data[s]["ch"] for s in m.SUBS],ignore_index=True)
CT=R.channel_table();b=CT[CT.inside&(CT.p_a_main<.05)];b=b[R.is_ea(b)]
chans=R.channels_of(b,"roi")["Insula"];print(len(chans))
sp=dict(channels=chans,preds=["conf"],kind="move",subs=[s for s in R.CONF_SUBS if s in sub])
c=R.region_curve(sp)
s=src.index("def cluster");print(src[s:s+700])
pickle.dump((sp,c),open('cv.pkl','wb'))
i=np.flatnonzero((m.fdr(c["p"][:,0]) if hasattr(m,'fdr') else c["p"][:,0])<.05)
T=c["T"];w=np.flatnonzero((T>=-.36)&(T<=.376)) if abs(T).max()<5 else np.flatnonzero((T>=-360)&(T<=376))
d=R.window_mean(sp,c["idx"][w[0]],c["idx"][w[-1]]+1)
z=lambda v:(v-v.mean())/v.std()
d["y"]=d.groupby("sub").hga.transform(z);d["c"]=d.groupby("sub").conf.transform(z)
for meth in (None,"powell","cg","bfgs","nm"):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        f=smf.mixedlm("y ~ c",d,groups=d["sub"],re_formula="1",vc_formula={"ch":"0 + C(ch)"}).fit(**({} if meth is None else dict(method=meth,maxiter=2000)))
    print(meth,f.params["c"],f.bse["c"],f.converged,f.llf,float(f.cov_re.iloc[0,0]),f.vcomp)
E
OPENBLAS_NUM_THREADS=1 v/bin/python cv.py 2>&1 | tail -30
```

```
import sys,os,pickle,time,warnings;sys.path.insert(0,'entries/goueytes-2025')
import metardk as m,regions as R,numpy as np,pandas as pd,scipy.stats as st
warnings.simplefilter('ignore');W=os.environ['TMPDIR']+'/w/';F,B,D=pickle.load(open(W+'lite.pkl','rb'))
for s in m.SUBS: D[s]['X']=np.load(W+f'X_{s}.npy',mmap_mode='r')
R.setup(F,B,D)
586:code("""def cluster(roi, k, filing="roi"):
587-    key = "a", full(roi, filing), roi, "conf", k
588-    c = curves[key]
589-    s = np.flatnonzero(m.bh(c["p"][:, 0]) < 0.05) if c else []
590-    return None if len(s) < 2 else (c["idx"][s[0]], c["idx"][s[-1]], c["T"][s[0]] * 1000, c["T"][s[-1]] * 1000)
591-def centred(d, c):
592-    return d[c] - d.groupby("sub")[c].transform("mean")
593-rows = []
594-for f in ("roi", "roi_atlas"):
595-    for k in ("move", "stim"):
596-        for roi in F4 if f == "roi" else ("Insula",):
597-            w = cluster(roi, k, f)
598-            if w is None:
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           7          14
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/vc_formula={"ch": "0 + C(ch)"}).fit()/vc_formula={"ch": "0 + C(ch)"}).fit(method="powell", maxiter=2000)   # the default optimizer stops short at a zero variance/' nbB.py; grep -c 'method="powell"' nbB.py
sed -n '/claim:fig4d-peak-lat/,/claim:table1-roi-ea-post/p' out_high.txt | cut -c1-200
cat > text.md <<'E'
@@checkA@@
Method A, applied to the dataset, gives the trials of the code's own table. In all 16 patients of that table the number
of trials, every decision time and the number of changes of mind are the same. The code's two-level confidence
(`biconf`) is a split at each patient's median, which the claims file had left open.

The next cells show what is wrong, missing or undocumented in the behaviour tables.
@@behaviour-descriptives@@
**Result: reproduced.** Under the code's reading accuracy is 78.77%, confidence 78.82%, decision time 1.44 s and click
time 2.89 s, all within tolerance of 78.76%, 78.81%, 1.43 s and 2.89 s. With trials up to 6 s (reading b) all four are
also within tolerance. The match needs the code's rule that drops trials with a confidence of 0.5 or less: without it
no reading has more than three of the four.
@@behaviour-long-decision-times@@
**Result: reproduced.** Of 4082 trials left by the other rules, 17.03% have a decision time above 2.5 s (paper 17.02%).
Without the confidence rule the share is 21.39%, and over all trials with a response 21.57%, both outside the tolerance.
The share runs from 0.8% in sub-07 to 92.1% in sub-14.
@@behaviour-accuracy-decision-time@@
**Result: reproduced.** In the Methods' gamma model the coefficient of accuracy on decision time is -0.085
(p = 3.6e-05), inside the printed interval. The code's binomial model gives -0.204 with a CI half-width of 0.191
(p = 0.037), which is the printed -0.2 and 0.18. Without the confidence rule the gamma model still gives -0.071
(p = 0.00019), and the binomial one -0.107 (p = 0.22). 16 of 21 participants are faster when correct.
@@behaviour-accuracy-confidence@@
**Result: reproduced.** The code's model (accuracy predicted from confidence, binomial) gives 2.315 in the 17 patients
of the confidence analyses (p = 4.1e-07), within 1.84 +/- 0.80. In all 21 patients it gives 1.843, the printed value, so
the printed number includes the four patients the Methods exclude. The Methods' gamma model gives a positive effect
(0.049, p = 6.6e-12) on another scale, outside the tolerance. 15 participants are more confident when correct.
@@behaviour-auroc@@
**Result: reproduced.** The mean AUROC is 0.604 (SE 0.020) in the 17 patients of the confidence analyses, of whom 16
have errors to compare, and 0.604 in the 15 of the model (paper 0.59 +/- 0.02). With changes of mind it is 0.601. Without
the confidence rule it is 0.639 in the 17 patients, just outside the tolerance, and 0.625 in the 15. 15 of 16 patients are above 0.5.
@@behaviour-patients-controls@@
**Result: partially reproduced.** Accuracy (p = 0.39) and decision times on correct (p = 0.32) and error trials
(p = 0.42) do not differ between the 15 patients and 12 controls, nor in any other choice of groups shown. The
comparison of low, mid and high confidence cannot be made, because the controls' public table has confidence in two levels
only. With two levels no difference appears (smallest p 0.354, 0.707 corrected).
@@com-proportion@@
**Result: reproduced.** Changes of mind are 9.64% of trials as a mean over the 21 participants (sd 6.01), the printed
value. In participants with 10 or more changes of mind the share is 11.90%, and over all trials with a response 11.49%, both outside
the tolerance. Participants range from 0% to above 20%.
@@figs4-com-accuracy@@
**Result: reproduced.** The coefficient is -0.307 (p = 0.018) in the 15 patients with 10 or more changes of mind
(paper -0.306), and -0.329 (p = 0.012) in the 14 with more than 10. The effect is not uniform: accuracy is lower with a
change of mind in 8 of 15 patients.
@@com-confidence@@
**Result: reproduced.** The coefficient is -4.871 (p = 7.4e-16) in 15 patients (paper -4.872). Without the patients
excluded from confidence analyses it is -5.197, also within tolerance. Confidence is lower with a change of mind in 14 of 15
patients.
@@fig1c-model-fit@@
**Result: partially reproduced.** With the claim's seed four of the five correlations pass: decision time 0.95 (correct)
and 0.85 (error), high confidence 0.94 and 0.86. Accuracy has rho = 0.475 (p = 0.073), against 0.63 in the paper. The result depends on
the random draws of the simulation: all five pass in two of five seeds. When the trials with changes of mind are kept in the fit,
as in the code's table, all five pass in every seed.
@@model-postdecisional-better@@
**Result: not reproduced.** With the claim's seed 7 of 15 patients are better fitted with a readout after the decision
(paper 13). The count moves with the seed (7, 11, 8, 12, 13), so single fits do not settle it. Two choices bring the paper's
count back: a split of confidence at the middle of the range gives 13 with the claim's seed (8 to 11 with the others), and keeping the
trials with changes of mind, as the code's table does, gives 12 or 13 in every seed.
@@model-readout-time@@
**Result: not reproduced.** With the claim's seed the mean readout is 0.131 s after the decision (SE 0.056), below the
paper's 0.30 +/- 0.09 s. Over the five seeds it runs from 0.131 to 0.307 s, and three of them are within tolerance. With
the trials with changes of mind kept in the fit it is 0.221 to 0.298 s, within tolerance in every seed.
@@model-parameters@@
**Result: not reproduced.** With the claim's seed none of the four means is within one SE of the paper's: bound 49.12
(45.50), drift 0.0215 (0.019), non-decision time 0.193 s (0.16) and confidence bound 44.58 (39.27). They are close, and
with two of the other seeds all four are within. One patient, sub-06, has a bound of 139.8 in the claim's seed; without that patient the mean bound is 42.64.
@@model-readout-auroc@@
**Result: partially reproduced.** Patients with later fitted readouts have higher AUROCs, in simulated (Spearman
R = 0.69, p = 0.004) and in observed data (R = 0.52, p = 0.047). Both are below the paper's 0.79 and 0.73 by more than
10%. All five seeds give both correlations with p < 0.05, and in one to three of them, by reading, both values are also within tolerance. With
confidence split at the middle of the range the Spearman correlations are not significant (R = 0.175 and 0.332 with ratings).
@@figs2-model-controls@@
**Result: partially reproduced.** In the 12 controls of the code four of five correlations pass with the claim's seed:
decision time 0.94 and 0.66, high confidence 0.97 and 0.87. Accuracy gives 0.594, just under the 0.6 asked for (p = 0.042). With three of the other seeds all five pass.
@@fig5-simulated-confidence-traces@@
**Result: reproduced.** When accumulation stops at the decision, the difference between high and low confidence peaks at
-177 ms and is back at 0 by 500 ms. When it goes on, the difference peaks at 264 ms and is still at 90% of its peak at 500 ms.
Both hold in all five seeds over the 15 patients. The return to 0 in the first simulation follows from how it is built.
@@fig6b-com-timing-model@@
**Result: partially reproduced.** The simulated and observed intervals overlap in 5 of 9 bins, most but not all. The
model's changes of mind come later: 1.38 s after the decision on average, against 1.07 s observed. It gives none in the first
bin, where 7.6% of the observed ones fall. Over the seeds 3 to 6 bins overlap, so "most" does not hold in each.
@@figs1d-com-timing-not-correlated@@
**Result: reproduced.** Simulated and observed timing do not correlate over the 13 patients with 10 or more changes of
mind (R = 0.20, p = 0.51), and p is at least 0.33 in every seed. With 13 patients only a correlation of about 0.55 or
more would be found, so this says little about weaker links.
@@summaryA@@
## Summary

| Claim | Outcome | Main numbers |
|---|---|---|
| behaviour-descriptives | Reproduced | 78.77%, 78.82%, 1.44 s, 2.89 s |
| behaviour-long-decision-times | Reproduced | 17.03% |
| behaviour-accuracy-decision-time | Reproduced | -0.085 (Methods), -0.204 (code) |
| behaviour-accuracy-confidence | Reproduced | 2.315 in 17 patients, 1.843 in 21 |
| behaviour-auroc | Reproduced | 0.604 |
| behaviour-patients-controls | Partially reproduced | no difference; three-way confidence not testable |
| com-proportion | Reproduced | 9.64% |
| figs4-com-accuracy | Reproduced | -0.307 |
| com-confidence | Reproduced | -4.871 |
| fig1c-model-fit | Partially reproduced | 4 of 5 correlations; depends on the seed |
| model-postdecisional-better | Not reproduced | 7 of 15 (7 to 13 over seeds) |
| model-readout-time | Not reproduced | 0.131 s (0.131 to 0.307 over seeds) |
| model-parameters | Not reproduced | 0 of 4 within one SE (0 to 4 over seeds) |
| model-readout-auroc | Partially reproduced | R = 0.69 and 0.52 |
| figs2-model-controls | Partially reproduced | 4 of 5 correlations; depends on the seed |
| fig5-simulated-confidence-traces | Reproduced | peaks at -177 and 264 ms |
| fig6b-com-timing-model | Partially reproduced | 5 of 9 bins; depends on the seed |
| figs1d-com-timing-not-correlated | Reproduced | R = 0.20, p = 0.51 |

The claims on high-gamma activity are summarised in `high_gamma.ipynb`.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Differences from the paper's analysis.** The race model is a port of the authors' MATLAB to Python. It was not checked
against MATLAB, and its random draws differ from theirs. The paper reports one set of fits and no range over seeds. The
fitted readout, and with it four of the outcomes above, moves with the draws. The Methods exclude changes of mind from
the trials; the code's table for the model holds them. The fits follow the Methods, and the code's choice is the variant that
comes closest to the paper's numbers. The gamma mixed models are a reimplementation of lme4's.

**About the dataset.** The behaviour tables hold what the paper describes, and the paper's trial counts and behavioural numbers
come out of them exactly. Five things are to be known: in snapshot 1.0.1, the one the paper cites, sub-02 has no changes of mind;
the columns have no data dictionary, and `coh` holds the spread of directions, so a larger value is a harder trial;
trials the authors discarded as artifacts are in the tables without a mark; 74 changes of mind start before the movement they
change; and the rule that drops trials with a confidence of 0.5 or less, without which the numbers are not the paper's, is only in the code.
@@checkB@@
What these cells show:

- All high-gamma files are sampled at 512 Hz and hold as many trials as the trial tables.
- Trial lengths match the tables row by row to about a millisecond, and not when shifted by one row, so trials are paired with the right rows.
- High-gamma activity is about 1 before the stimulus, as a ratio to baseline should be, and rises after it.
- Activity around the movement is more strongly modulated with the true decision times than with those of another trial (0.043 against 0.026).
- The mouse is still until the decision time and moves right after it. This puts velocity and decision time on one clock.

The next cells show what is wrong, missing or undocumented.
@@responsive-channels@@
**Result: reproduced.** There are 1138 channels (paper 1138), 412 in the regions after the code's removals (paper 414, the
number before them) and 103 responsive (paper 102). The three descriptions of the test give 103, 112 and 102; the code's gives the paper's number. Responsive channels come
from 19 participants, 18 of them from sub-01.
@@channels-higher-for-correct@@
**Result: partially reproduced.** Eight channels have higher activity after correct decisions (paper 6), more than chance
(p = 0.001), and three after errors (paper 0), as many as chance gives (p = 0.30). With a run of five points asked for, four
and one. Under no reading is the count within tolerance with none for errors. The direction of the finding holds in all five seeds.
@@ea-candidate-channels@@
**Result: not reproduced.** The count is the paper's: 41 channels with steeper slopes for faster decisions. Whether 41 is more than chance depends on what is
shuffled. When the shuffled decision time also ends the window the line is fitted in, shuffles give 35.7 channels on average (95% between 28 and 44) and p = 0.12 (0.086 to
0.131 over seeds). When the slopes are kept and only the correlation is redone, shuffles give 2.6 and p = 0.001, as printed. The
first is the null the paper says it wants, since a longer window alone makes slopes smaller, so it decides, as an assumption. Against its own null of that
kind, 11 of 103 channels pass where 5.2 are expected, and 10 of them are among the 41.
@@fig2-ea-channels-all-regions@@
**Result: reproduced.** Each of the seven regions has at least one channel. With the code's filing the counts are those of
Table 1 (8, 4, 7, 1, 6, 4, 11). With the channels checked by hand kept in the insula, as the Methods say, the IFC has 3 and the insula 14.
@@figs14-no-positive-correlation-at-decision@@
**Result: reproduced.** None of the 41 channels has a positive correlation at the decision (smallest one-sided p 0.166).
The coefficients run from -0.337 to 0.113, with a median of -0.098.
@@confidence-channels-before-decision@@
**Result: reproduced.** Nine channels (21.95%) correlate with confidence before the decision, as in the paper, more than
chance (p = 0.001 for shuffles over EA-candidate channels, 0.001 to 0.002 over all responsive ones). The visual cortex has one, the parietal cortex one and the
pSMA two. The other five are in the insula (4) and the OFC (1), which the paper's text does not name.
@@fig3-confidence-channels-after-decision@@
**Result: reproduced.** Eleven channels (26.83%) correlate with confidence after the decision, as in the paper, and p = 0.001
under both nulls and in every seed. Six of the 11 come from one participant, sub-01.
@@confidence-channels-after-decision-frontal@@
**Result: reproduced.** Nine of the 11 channels (81.82%) are in the insula (7) and the OFC (2), and two in the visual
cortex, as in the paper. These two regions hold 43.9% of all EA-candidate channels.
@@confidence-channels-overlap-windows@@
**Result: reproduced.** Five channels are selected in both windows, as in the paper, and 15 in either, as in Table S2. The five are
in the insula (4) and the visual cortex (1). The regions the paper names, pSMA and OFC, are those of channels found only before the decision.
@@confidence-channels-outside-ea@@
**Result: reproduced.** Ten further channels before and five after the decision, as in the paper, the five in the insula (3) and OFC (2). Over all
responsive channels the selection is above chance in both windows (p = 0.001). The five taken alone are above chance when shuffles are over the channels that are not
EA candidates (p = 0.016), and not when the five are set against shuffles over all channels (p = 0.07), which is the stricter comparison.
@@confidence-stronger-than-decision-time@@
**Result: reproduced.** In the 11 channels the mean absolute correlation is 0.294 with confidence and 0.189 with decision time
(one-sided p = 0.0067), larger in 10 of 11. The channels were chosen for their correlation with confidence, which favours this result. Before the decision the
difference goes the same way without significance (0.264 against 0.206, p = 0.15).
@@fig4-roi-evidence-accumulation@@
**Result: partially reproduced.** The effect is there in the pSMA (391 to 953 ms) and the insula (469 to 984 ms). In the
IFC it is not (3 channels, smallest corrected p 0.709). With the code's filing, which puts three channels checked by hand back in the IFC, the IFC has it too (484 to
781 ms) and all three regions show it.
@@table1-roi-no-evidence-accumulation@@
**Result: reproduced.** After the stimulus none of the three regions has a corrected point (smallest corrected p: visual
0.342, parietal 0.194, OFC 0.131). Aligned to the movement, the visual and the parietal cortex do have the effect (33 and 26 points), so "No" holds for
the stimulus-aligned window only.
@@fig4d-peak-latency-after-stimulus@@
**Result: reproduced.** The effect peaks at 531 ms in the pSMA (paper 537) and 531 ms in the insula (paper 553). With the
code's filing the insula peaks at 547 ms.
@@fig4d-peak-before-or-after-decision@@
**Result: reproduced.** The effect peaks 141 ms before the decision in the pSMA and 344 ms after it in the insula, both at
a corrected p < 0.001. In the insula it is present from -219 ms on, and the curve has several dips of similar depth.
@@table1-roi-ea-postdecisional@@
**Result: partially reproduced.** The pSMA and the insula have the effect after the decision, up to the end of the window
at 375 ms. The IFC has none at any time. With the code's filing it has one that ends at -16 ms, so the "post-decisional" effect of Table 1 is not found
in the IFC either way.
@@fig5-roi-confidence@@
**Result: reproduced.** Around the decision the effect of confidence is present in the parietal cortex (6 corrected
points), pSMA (12), OFC (34) and insula (48), under every set of channels shown. The regions rest on 3, 2, 4 and 5 participants.
@@table1-roi-no-confidence@@
**Result: not reproduced.** The visual cortex has 22 corrected points between -266 and 266 ms (smallest corrected p 0.005),
where the paper has no effect. It rests on two channels of one participant, sub-01. The IFC has none (smallest corrected p 0.255), nor has the visual cortex
after the stimulus.
@@fig5-confidence-early-profile@@
**Result: reproduced.** The effect peaks at -234 ms in the parietal cortex and -266 ms in the pSMA, -250 ms on average (paper
-246). The last corrected points are at -188 and -125 ms, before the decision in both.
@@fig5-confidence-late-profile@@
**Result: reproduced.** The effect peaks at -94 ms in the OFC and 359 ms in the insula, 133 ms after the decision on average.
This is the paper's "-134 ms after decision time" read as 134 ms after. Both regions keep the effect up to the end of the window (375 ms).
@@roi-both-markers-psma-insula@@
**Result: reproduced.** The pSMA and the insula are the only regions with both effects, in every variant shown.
@@roi-effects-with-decision-time-interaction@@
**Result: reproduced.** With decision time and the interaction in the model, confidence keeps a positive effect in the
pSMA (0.164, p = 0.00075) and insula (0.195, p = 1.7e-13), and in the parietal cortex and OFC (p below 0.001). The interaction is not significant in any region
(smallest p 0.068, insula).
@@roi-effects-with-mouse-velocity@@
**Result: not reproduced.** The criterion asks for the regions of Table S2, and two of its regions already differ without velocity: the
IFC has no effect of decision time, and the visual cortex has one of confidence. With velocity in the model the regions with an effect are the same as without it, which is the
point of the paper's control. With the code's filing the IFC has its effect, with velocity too, and only the visual cortex stands against the claim.
@@figs7-sensory-evidence-covariate@@
**Result: not reproduced.** The IFC has no effect of decision time with the Methods' filing (smallest corrected p
0.644), with or without this covariate. The rest holds: the effect stays in the pSMA and the insula, sensory evidence has an effect in the insula
only, and no interaction reaches significance (smallest corrected p 0.071). With the code's filing the IFC has the effect and all parts of the claim hold.
@@results-without-exclusions@@
**Result: not reproduced.** The IFC lacks the effect of decision time, as it does in the main analysis, so the regions are not those of the
paper in either case. The comparison itself holds: with errors or with decision times up to 6 s the pSMA and the insula show both effects as before, and 40 of the 41 EA-candidate channels
are selected again. With the code's filing all regions of the paper show their effects in both cases.
@@standardized-confidence-effects@@
**Result: reproduced.** On the movement-aligned cluster, standardized within participant, the coefficients are 0.178 in the
pSMA and 0.189 in the insula (paper 0.188 and 0.193). Standardized over the region they are 0.188 and 0.165, and the insula is outside the tolerance. The
other readings give lower values for the insula (0.097 to 0.142).
@@figs5-roi-accuracy@@
**Result: reproduced.** Around the decision the pSMA has no point with higher activity for errors (smallest corrected p
0.421). The insula (8 points, 172 to 281 ms) and the OFC (31 points) are higher for correct trials. The visual cortex goes the other way, with 11 points higher for errors.
@@channels-outside-rois@@
**Result: not reproduced.** The four counts match: 724 channels, 66 responsive (paper 69), 30 EA candidates (31) and 3 that
reflect confidence (3). The confidence channels are no more than chance (p = 0.11), as the paper says. The EA candidates are not more than chance either (p = 0.28) when the shuffled decision time ends the
window of the slopes, the null taken for `ea-candidate-channels`. With the slopes kept, p = 0.001 and the claim would hold.
@@fig6c-roi-com@@
**Result: partially reproduced.** The pSMA, OFC and insula, common to the paper's two lists, differ from trials without a change of
mind before it and rise towards it. The parietal cortex differs only after it with the claim's seed, and the dlPFC not at all, so neither
list is matched in full. In two of the other four seeds the parietal cortex passes too, which is the list of the text. Under the stricter reading of "similar" the insula fails. The
pSMA rests on 2 channels and 25 trials.
@@com-ea-channels-no-effect@@
**Result: not reproduced.** In the insula 4 corrected points differ (smallest corrected p 0.026), at the end of the window,
and 4 to 6 do in every seed. It rests on 3 channels and 41 trials. No other region has one (smallest corrected p 0.078, OFC). With participants chosen by changes
of mind of any outcome, the pSMA and the insula have 20 and 30.
@@summaryB@@
## Summary

| Claim | Outcome | Main numbers |
|---|---|---|
| responsive-channels | Reproduced | 1138, 412, 103 |
| channels-higher-for-correct | Partially reproduced | 8 for correct, 3 for errors |
| ea-candidate-channels | Not reproduced | 41 channels; p = 0.12 or 0.001 by what is shuffled |
| fig2-ea-channels-all-regions | Reproduced | all seven regions |
| figs14-no-positive-correlation-at-decision | Reproduced | 0 of 41 |
| confidence-channels-before-decision | Reproduced | 9 |
| fig3-confidence-channels-after-decision | Reproduced | 11 |
| confidence-channels-after-decision-frontal | Reproduced | 81.82% |
| confidence-channels-overlap-windows | Reproduced | 5 |
| confidence-channels-outside-ea | Reproduced | 10 and 5 |
| confidence-stronger-than-decision-time | Reproduced | 0.294 against 0.189 |
| fig4-roi-evidence-accumulation | Partially reproduced | pSMA and insula; IFC with the code's filing only |
| table1-roi-no-evidence-accumulation | Reproduced | smallest corrected p 0.131 |
| fig4d-peak-latency-after-stimulus | Reproduced | 531 and 531 ms |
| fig4d-peak-before-or-after-decision | Reproduced | -141 and 344 ms |
| table1-roi-ea-postdecisional | Partially reproduced | pSMA and insula, not IFC |
| fig5-roi-confidence | Reproduced | all four regions |
| table1-roi-no-confidence | Not reproduced | visual cortex, 22 points, one participant |
| fig5-confidence-early-profile | Reproduced | -250 ms |
| fig5-confidence-late-profile | Reproduced | 133 ms |
| roi-both-markers-psma-insula | Reproduced | pSMA and insula only |
| roi-effects-with-decision-time-interaction | Reproduced | p at most 0.00075 in the two regions |
| roi-effects-with-mouse-velocity | Not reproduced | unchanged by velocity, but not the regions of Table S2 |
| figs7-sensory-evidence-covariate | Not reproduced | fails on the IFC only; holds with the code's filing |
| results-without-exclusions | Not reproduced | fails on the IFC only; holds with the code's filing |
| standardized-confidence-effects | Reproduced | 0.178 and 0.189 |
| figs5-roi-accuracy | Reproduced | OFC 31 and insula 8 points, pSMA none |
| channels-outside-rois | Not reproduced | 724, 66, 30, 3; p = 0.28 or 0.001 by what is shuffled |
| fig6c-roi-com | Partially reproduced | pSMA, OFC and insula; depends on the seed |
| com-ea-channels-no-effect | Not reproduced | insula, 4 points |
| no-signature-of-motion-direction | Blocked | no method given |
| no-common-code-ea-com | Blocked | no method given |

The claims on behaviour and the race model are summarised in `behaviour_and_race_model.ipynb`.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**What the outcomes turn on.** Most counts and latencies are the paper's. Three choices explain most of the differences. First, channels moved to the insula after a look at the MRI
stay there in this analysis, as the Methods say. The paper's code files them under the IFC again, and its effects in the IFC depend on that. Second, the
excess of EA-candidate channels over chance depends on whether the null keeps the link between the length of a window and the slope fitted in it. Third, the visual cortex,
with two channels of one participant, has an effect of confidence here and not in the paper.

**Differences from the paper's analysis.** The region models are a reimplementation of lme4's gamma mixed models. Snapshot 1.0.3 is used in place of 1.0.1.
Mouse velocity is matched to trials by length in four participants, where the code takes rows by number. The high-gamma activity is used as
deposited, so the preprocessing is not tested.

**About the dataset.** The high-gamma files are complete for the 21 participants and agree with the trial tables. Velocity files of four participants hold more
rows than there are trials, with no trial number. sub-05 has no electrode, channel or event files since snapshot 1.0.1. Electrode coordinates are millimetres in MNI
space labelled as metres. Which channels were moved or removed by hand is only in the paper's code.
E
grep -nE "—| rather" text.md; date -u
```

```
1
######## claim:fig4d-peak-latency-after-stimulus
channels a       main filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '531 ms (corrected p 1.2e-05, within 10% of 553: True)'}
channels a       code filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '547 ms (corrected p 0.0089, within 10% of 553: True)'}
channels b       main filing: {'pSMA': '500 ms (corrected p 0.0022, within 10% of 537: True)', 'Insula': '531 ms (corrected p 1.2e-05, within 10% of 553: True)'}
channels c       main filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '531 ms (corrected p 1.2e-05, within 10% of 553: True)'}
channels c       code filing: {'pSMA': '531 ms (corrected p 0.00014, within 10% of 537: True)', 'Insula': '547 ms (corrected p 0.0089, within 10% of 553: True)'}
channels norule  main filing: {'pSMA': '531 ms (corrected p 5.7e-06, within 10% of 537: True)', 'Insula': '547 ms (corrected p 0.0001, within 10% of 553: True)'}
The code reads latencies off an axis of 160 points drawn from -500 to 2000 ms with both ends, on which these samples lie at: {'pSMA': 538, 'Insula': 538} ms

######## claim:fig4d-peak-before-or-after-decision
channels a       main filing: {'pSMA': 'peak -141 ms, corrected p 1.5e-05, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.5e-08, effect from -219 to 375 ms'}
channels a       code filing: {'pSMA': 'peak -141 ms, corrected p 1.5e-05, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.3e-07, effect from -172 to 375 ms'}
channels b       main filing: {'pSMA': 'peak -141 ms, corrected p 0.00016, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.5e-08, effect from -219 to 375 ms'}
channels c       main filing: {'pSMA': 'peak -141 ms, corrected p 1.5e-05, effect from -344 to 375 ms', 'Insula': 'peak 344 ms, corrected p 1.5e-08, effect from -219 to 375 ms'}
channels c       code filing: {'pSMA': 'peak -141 ms, 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('text.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""0.644), with or without this covariate. The rest""","""0.644), as in `fig4-roi-evidence-accumulation`. The rest""")
r("- The mouse is still until the decision time and moves right after it.","- The mouse is nearly still until the decision time and speeds up right after it.")
r("""and the paper's trial counts and behavioural numbers
come out of them exactly.""","""and the trial counts of the code's
table and most of the paper's behavioural numbers come out of them exactly.""")
r("""The
fitted readout, and with it four of the outcomes above, moves with the draws.""","""The
fits move with the draws, and seven of the outcomes above are not the same in all five seeds.""")
r("""and the code's choice is the variant that
comes closest to the paper's numbers.""","""and the code's choice is the variant that
comes closer to the paper's correlations, count of patients and readout time.""")
open('text.md','w').write(s)
E
cd  D=entries/goueytes-2025
cat > $D/requirements.in <<'E'
matplotlib
numba
numpy
pandas
requests
scipy
statsmodels
E
cat > $D/entry.yaml <<'E'
schema_version: 1
name: goueytes-2025
type: reproduction
title: Evidence accumulation, confidence and changes of mind in human intracranial recordings (Goueytes et al. 2025)
description: Tests the findings of Goueytes et al. (2025) on OpenNeuro ds006253, which holds the
  behaviour and the intracranial high-gamma activity of 21 patients deciding on the direction of
  moving dots. It covers the behaviour, a race model of decisions and confidence fitted to each
  patient, the channels and regions whose activity follows decision time and confidence, and
  activity around changes of mind.
license: Apache-2.0
notebooks:
- path: behaviour_and_race_model.ipynb
  title: Goueytes et al. (2025), behaviour and the race model
  runtime_minutes: 12
- path: high_gamma.ipynb
  title: Goueytes et al. (2025), high-gamma activity
  runtime_minutes: 7
helpers:
- metardk.py
- racemodel.py
- regions.py
- figures.py
related:
- id: openneuro:ds006253/1.0.3
  relation: uses_data
- id: doi:10.1038/s41467-025-61744-8
  relation: reproduces
E
python3 - <<'E'
import re,os
w=os.environ['TMPDIR']+'/w/text.md';s=open(w).read()
T={}
for k in ('summaryA','summaryB'):
    b=s.split('@@'+k+'@@')[1].split('\n@@')[0]
    for l in b.splitlines():
        p=[x.strip() for x in l.strip('|').split('|')]
        if l.startswith('|') and len(p)==3 and p[0] not in('Claim',) and not p[0].startswith('-'): T[p[0]]=(p[1],p[2])
import yaml
C=yaml.safe_load(open('claims/goueytes-2025.yaml'))['claims']
assert set(T)=={c['id'] for c in C},set(T)^{c['id'] for c in C}
n={}
for v in T.values(): n[v[0]]=n.get(v[0],0)+1
print(n)
rows='\n'.join(f"| {c['id']} | {T[c['id']][0]} | {T[c['id']][1]} |" for c in C)
open('entries/goueytes-2025/README.md','w').write(f"""# Goueytes et al. (2025) from OpenNeuro ds006253

Tests the findings of [Goueytes et al. (2025)](https://doi.org/10.1038/s41467-025-61744-8) on
[OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3: the trial tables and the
high-gamma activity of 21 patients who judged the direction of moving dots, rated their confidence and sometimes changed their mind.

| Claim | Outcome | Main numbers |
|---|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Several outcomes turn on one choice, and the notebooks show the result of each. They are whether channels moved to the insula by
hand stay there, what the null for evidence-accumulation channels keeps, and the random draws of the race model.

**Checks of the data.** The notebooks compare the trial counts, decision times and changes of mind with the table in the
paper's code; click times with the response times in the tables; the sampling rate of every high-gamma file; the number and length of its
trials with the trial table, as stored and shifted by one; high-gamma activity before and after the stimulus and around the movement; the onset of mouse
movement against the decision time; the rows of the velocity files against the trials; and electrode coordinates in two places. The problems found are in the
attempt record.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/goueytes-2025-01.yaml`](../../attempts/goueytes-2025-01.yaml).

- `behaviour_and_race_model.ipynb`: behaviour, changes of mind and the race model. About 12 minutes, most of it fitting the model.
- `high_gamma.ipynb`: channels, regions and changes of mind in high-gamma activity. About seven minutes.
- `metardk.py`: loading from the archive, the trial and channel rules, the single-channel tests and the gamma mixed model. Other
  notebooks on this dataset can import it.
- `racemodel.py`: the race model, ported from the paper's MATLAB code.
- `regions.py`: channel selection, permutation tests and region models.
- `figures.py`: the plots used more than once.
""".replace("**Checks of the data.** The","Checks made on the data: the"))
E
export JUPYTER_PATH=$TMPDIR/w/v/share/jupyter; cd $TMPDIR/w && v/bin/python nbA.py && v/bin/python nbB.py; cd - >/dev/null; grep -c TODO $D/*.ipynb; grep -l '@@' $D/*.ipynb; rm -rf $D/__pycache__
time python tools/entry.py lock entries/goueytes-2025 2>&1 | tail -5; python tools/entry.py check entries/goueytes-2025 2>&1 | tail; python tools/entry.py --help | head -40; grep -n "add_argument" tools/entry.py | head -30
```

```
{'Reproduced': 29, 'Partially reproduced': 9, 'Not reproduced': 10, 'Blocked': 2}
entries/goueytes-2025/behaviour_and_race_model.ipynb:0
entries/goueytes-2025/high_gamma.ipynb:0
wrote goueytes-2025/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.344s
user	0m0.242s
sys	0m0.088s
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
[... 37 more lines not kept]
```

**Agent**

The entry is locked and passes its checks. I'm starting the clean run (about 20 minutes) and will draft the attempt record while it runs.

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/goueytes-2025 > $TMPDIR/w/all.log 2>&1; tail -15 $TMPDIR/w/all.log; date -u
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null; f=$(ls schemas/*attempt* | head -1); python3 - "$f" <<'E'
import json,sys,yaml
p=sys.argv[1]; d=json.load(open(p)) if p.endswith('json') else yaml.safe_load(open(p))
print(json.dumps(d)[:9000])
E
grep -n "subjects\|permut" -i paper/*.txt 2>/dev/null | grep -in "shuffl\|permut" | cut -c1-500 | head; ls paper
```

```
Sat Jan  2 17:58:19 UTC 2027

real	18m20.965s
user	55m45.893s
sys	2m13.089s
Installed kernelspec registry-goueytes-2025 in executed/goueytes-2025/.venv/share/jupyter/kernels/registry-goueytes-2025
0 error(s)
pass  behaviour_and_race_model.ipynb  (690 s)
pass  high_gamma.ipynb  (390 s)
Sat Jan  2 18:16:40 UTC 2027
```

Result: not kept, because it reads the paper's text.

**Agent**

The clean run passed. I'm comparing its numbers with the development run the text was written from, and opening its figures.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R= sed -n '41p;303p' $R/paper/10.1038-s41467-025-61744-8.txt | cut -c400-2600
ls $R/executed/goueytes-2025; cp out_beha.txt old_beha.txt; cp out_high.txt old_high.txt; cat > ext.py <<'E'
import nbformat,sys,os,base64,glob
R='executed/goueytes-2025/'
for n in ('behaviour_and_race_model','high_gamma'):
    nb=nbformat.read(R+n+'.ipynb',4);d='ex_'+n[:4];os.makedirs(d,exist_ok=True)
    f=open('out_'+n[:4]+'.txt','w')
    for c in nb.cells:
        if c.cell_type!='code':continue
        tg=(c.metadata.get('tags') or ['-'])[0];f.write(f'\n######## {tg}\n');k=0
        for o in c.outputs:
            if o.output_type=='stream': f.write(o.text)
            elif 'data' in o and 'image/png' in o['data']: open(f"{d}/{tg.replace(':','_')}_{k}.png",'wb').write(base64.b64decode(o['data']['image/png']));k+=1
            elif o.output_type=='error': f.write('ERROR '+o.evalue)
E
v/bin/python ext.py; grep -c ERROR out_*.txt; diff old_high.txt out_high.txt | cut -c1-220; diff old_beha.txt out_beha.txt | cut -c1-200 | head -60; for d in ex_beha ex_high; do v/bin/python mont.py $d n$d | head -c 20; done; ls nex*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nex_high_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nex_high_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nex_high_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nex_high_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nex_beha_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/nex_beha_1.png"
}
```

Result: no output.

**Agent**

Every plot reads correctly and the numbers match the text. Writing the attempt record now.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > rec.py <<'E'
import yaml
R=''
A,B='behaviour_and_race_model.ipynb','high_gamma.ipynb'
CODE='https://gitlab.com/nfaivre/meta_rdk_public at commit 4c3c988e42e806398381a059e947b43f9f5c262f'
O=[]
def o(c,out,nb,notes,dev=(),measured=None,assumed=False,seed=False,blocked=None):
    d=dict(claim=c,outcome=out)
    if blocked: d['blocked_by']=blocked
    else: d.update(notebook=nb,output='claim:'+c)
    if measured is not None: d['measured']=measured
    d['notes']=notes
    if dev: d['deviations']=list(dev)
    if assumed: d['assumed']=True
    if seed: d['seed_sensitive']=True
    O.append(d)
rep,par,no='reproduced','partially_reproduced','not_reproduced'
RULE='Trials follow the code in dropping artifact trials and every trial with a confidence of 0.5 or less, rules the paper does not give (func.py); the result without the confidence rule is shown.'
FIL='Channels moved to the insula after a look at the MRI stay there (Methods, Channel selection); the code files EA-candidate channels under their atlas region again (02a), which is shown as a variant.'
GLMM='The gamma mixed models are a reimplementation of lme4 glmer (metardk.gamma_glmm), not lme4 itself.'
MOD='The race model is a port of the authors\' MATLAB (Model/*.m) to Python, not checked against MATLAB, with other random draws.'
ONE='All model claims share one set of fits, made under the seed of fig1c-model-fit and that seed plus 1000 to 4000, so that they describe the same fitted model.'
SPLIT='Assumed that confidence is split in two at each patient\'s median. The paper does not say; the column biconf of the code\'s table (Model/data_summary_pat.csv) equals this split in every trial of all 16 patients in it. The split at the middle of the range is shown.'
COM='Trials with a change of mind are left out of the fits (Methods, Behavioural analyses). The code\'s table for the model holds them, and fits with them are shown as a variant.'
RESP='Responsive channels are those of reading (a), the Methods\' t test; the other two descriptions are shown.'

o('behaviour-descriptives',rep,A,'Under reading (a), the code\'s, accuracy is 78.77%, confidence 78.82%, decision time 1.44 s and click time 2.89 s, four of four within tolerance. Reading (b), trials up to 6 s, also has all four, and (c) two or three. Without the confidence rule no reading has more than three.',
 ['The paper does not say which trials enter or whether means are over trials or participants; the three readings of the criterion are shown, and two match.',RULE],[78.77,78.82,1.44,2.89])
o('behaviour-long-decision-times',rep,A,'17.03% of 4082 trials under reading (a). Reading (b) gives 21.57%, reading (c) 25.02%, and (a) without the confidence rule 21.39%, all outside the tolerance. By participant the share runs from 0.8 to 92.1%.',
 ['The denominator is open; the code\'s (01a) is the one that matches.',RULE],17.03)
o('behaviour-accuracy-decision-time',rep,A,'Gamma model of the Methods, -0.085 (CI half-width 0.040, p = 3.6e-05), within tolerance. The code\'s binomial model, -0.204 (0.191, p = 0.037), gives the printed numbers. Without the confidence rule -0.071 (p = 0.00019) and -0.107 (p = 0.22). 16 of 21 participants are faster when correct.',
 ['The paper does not say which of two models gave the printed numbers; both are shown and both match.',RULE,GLMM],-0.085)
o('behaviour-accuracy-confidence',rep,A,'The binomial model gives 2.315 (CI half-width 0.896, p = 4.1e-07) in the 17 patients of the confidence analyses, within tolerance. In all 21 it gives 1.843 (0.823), the printed value. The gamma model of the Methods gives 0.049 (p = 6.6e-12), on another scale and outside the tolerance. 15 participants are more confident when correct.',
 ['The reading that matches is the code\'s model, not that of the Methods.',RULE,GLMM],2.315)
o('behaviour-auroc',rep,A,'Mean AUROC 0.604 (SE 0.020) for patients (a) and trials (i), 0.601 with changes of mind, and 0.604 and 0.601 in the 15 patients of the model. 15 of 16 patients are above 0.5. Without the confidence rule 0.639 and 0.632 in patients (a), just outside the tolerance, and 0.625 and 0.618 in the 15.',
 ['sub-14 has no error trials under these rules and no AUROC, so n is 16 of 17.','The patients and trials are open in the paper; all four combinations match.',RULE],0.604)
o('behaviour-patients-controls',par,A,'15 patients against the 12 controls of Model/config.m, two-sided Mann-Whitney U tests give p = 0.393 for accuracy, 0.317 for decision time on correct trials and 0.421 on error trials. No other choice of groups shown gives p < 0.05. The part on low, mid and high confidence cannot be tested, as the controls\' public table holds confidence in two levels only; with two levels the smallest p is 0.354 (0.707 corrected). The outcome is partial because that part is missing, not because a difference was found. The patients\' trials in the dataset equal those of the code\'s patient table; controls are in the outside table only. The paper\'s U and p values do not fit any pair of group sizes it states.',
 ['Confidence is compared in two levels in place of three, for lack of the controls\' ratings.','Which people entered is open; 12 or 15 controls and 15, 17 or 21 patients are shown.',RULE])
o('com-proportion',rep,A,'9.64% (sd 6.01) over the 21 participants under the trial rules, reading (a)(i). Pooled trials give 10.39%, within tolerance. Participants with 10 or more changes of mind give 11.90%, the 15 of the model 11.17%, and all trials with a response 11.49%, outside it.',
 ['Participants and trials are open in the paper; one reading and the pooled share match.','Snapshot 1.0.3 is used. In 1.0.1, which the paper cites, sub-02 has no changes of mind.',RULE],9.64)
o('figs4-com-accuracy',rep,A,'-0.307 (SE 0.130, p = 0.018) in 15 patients with 10 or more changes of mind, -0.329 (p = 0.012) in 14 with more than 10, and -0.255 (p = 0.026, outside the tolerance) without the confidence rule. Accuracy is lower with a change of mind in 8 of 15 patients.',
 ['The Methods keep 14 patients; the code\'s rule of 10 or more, the main reading, keeps 15.',RULE,GLMM],-0.307)
o('com-confidence',rep,A,'-4.871 (SE 0.604, p = 7.4e-16) in 15 patients, -5.197 without the patients excluded from confidence analyses, both within tolerance. Confidence is lower with a change of mind in 14 of 15 patients.',
 ['The Methods keep 14 patients; the code\'s rule of 10 or more, the main reading, keeps 15.',RULE],-4.871)
o('fig1c-model-fit',par,A,'With the claim\'s seed Spearman rho is 0.950 and 0.850 for decision time (correct, error), 0.475 (p = 0.073) for accuracy, and 0.943 and 0.858 for high confidence, so four of five pass. Over the five seeds 4, 4, 5, 4 and 5 pass, with rho for accuracy from 0.452 to 0.811. Splitting confidence at the middle of the range gives the same counts. With changes of mind kept in the fit all five pass in every seed.',
 [MOD,COM,SPLIT.replace('Assumed that confidence','Confidence').replace('is split in two','is split in two',1)],seed=True)
o('model-postdecisional-better',no,A,'7 of 15 patients with the claim\'s seed; 7, 11, 8, 12 and 13 over the five seeds, so two seeds are within 11.7 to 14.3. Splitting confidence at the middle of the range gives 13, 10, 8, 11 and 11. With changes of mind kept in the fit, as in the code\'s table, 12, 13, 13, 12 and 13. Counting the readout from the decision with the non-decision time added gives 9. Question for the authors, which trials entered the model (with changes of mind or not), how confidence was split, and how the count changes between fits with other random draws.',
 [SPLIT,COM,MOD,ONE],7,True,True)
o('model-readout-time',no,A,'0.131 s (SE 0.056) with the claim\'s seed; 0.131, 0.193, 0.237, 0.307 and 0.299 s over the five seeds, three of them within tolerance. Splitting at the middle of the range gives 0.118 to 0.205 s, outside in every seed. With changes of mind kept in the fit 0.221 to 0.298 s, within tolerance in every seed.',
 [MOD,COM,ONE,SPLIT.replace('Assumed that confidence','Confidence')],0.131,seed=True)
o('model-parameters',no,A,'With the claim\'s seed bound 49.12, drift 0.0215, non-decision time 0.193 s and confidence bound 44.58, none within one SE of the paper. Over the five seeds 0, 2, 3, 4 and 4 are within (bound 43.3 to 50.7, drift 0.0184 to 0.0221, non-decision time 0.153 to 0.193 s, confidence bound 37.2 to 44.6). In the claim\'s seed sub-06 has a bound of 139.8; the mean without that patient is 42.64. With changes of mind kept two are within in every seed.',
 [MOD,COM,ONE,SPLIT.replace('Assumed that confidence','Confidence')],[49.12,0.0215,0.193,44.58],seed=True)
o('model-readout-auroc',par,A,'Spearman with the ratings (readings a and i), R = 0.690 (p = 0.004) simulated and 0.519 (p = 0.047) observed, positive with p < 0.05 but below the tolerance. Over the five seeds the simulated R is 0.690 to 0.933 and the observed 0.519 to 0.862, p < 0.05 in all; both values are within tolerance in one seed of five for Spearman and two or three for Pearson. Splitting confidence at the middle of the range gives R = 0.175 and 0.332, not significant. With changes of mind kept R = 0.516 (p = 0.049) and 0.229 (p = 0.41).',
 [SPLIT,COM,MOD,ONE],[0.690,0.519],True,True)
o('figs2-model-controls',par,A,'12 controls, claim\'s seed, rho 0.937 and 0.657 for decision time, 0.594 (p = 0.042) for accuracy, 0.972 and 0.874 for high confidence, so four of five are above 0.6. Over the five seeds 4, 4, 5, 5 and 5 pass.',
 ['The 12 controls of Model/config.m; the text states 13.',MOD,ONE,'The controls\' two confidence levels are used as the code\'s table gives them.'],seed=True)
o('fig5-simulated-confidence-traces',rep,A,'Over the 15 patients the high minus low difference peaks at -177 ms and is 0 at 500 ms when accumulation stops at the decision, and peaks at 264 ms and is 0.90 of its peak at 500 ms when it goes on. Both hold in all five seeds. For the patients with pSMA channels the first part holds in five seeds, and for those with insula channels the second in five. The return to 0 in the first simulation follows from its construction.',
 [MOD,COM,ONE,'The 100 ms of non-decision time before accumulation follow the Methods; the code\'s 50 ms is shown and gives the same result.'])
o('fig6b-com-timing-model',par,A,'The 95% intervals overlap in 5 of 9 bins with the claim\'s seed, and in 5, 6, 5, 4 and 3 over the five seeds. With the 13 patients with 10 or more changes of mind 5, 5, 3, 4 and 3. With changes of mind kept in the fit 2 or 3. Simulated changes of mind start later (1.38 against 1.07 s), and 15.7% of observed onsets lie beyond the last bin.',
 [MOD,COM,ONE,'Agreement is judged by overlap of intervals, as the criterion reads the figure; the paper gives no measure.'],seed=True)
o('figs1d-com-timing-not-correlated',rep,A,'R = 0.20, p = 0.51 over 13 patients; over the five seeds R is -0.29 to 0.20 and p 0.33 to 0.69. A test with 13 patients finds only |R| of about 0.55 or more.',
 [MOD,COM,ONE,'13 patients have enough changes of mind, where Figure S1D draws about eight points.'])
o('responsive-channels',rep,B,'1138 channels in total, 412 in the regions (414 before the code\'s removals) and 103 responsive under reading (a). Reading (b) gives 112 and (c) 102, both within tolerance.',
 ['The total of 1138 is reached with white matter pairs left out and participants with 50 or more trials, as in the code.','The paper describes the test in three ways; all three match.',RULE],[1138,412,103])
o('channels-higher-for-correct',par,B,'Under (a) 8 channels are higher for correct trials (p = 0.001) and 3 for errors (p = 0.30). Under (b) 4 (p = 0.006) and 1 (p = 0.46). Over the five seeds p is 0.001 to 0.006 and 0.006 to 0.010 for correct trials. The count is outside 5.4 to 6.6 under both.',
 ['The code for this test is not public; the model is the one the criterion gives.','What selects a channel is open; both readings give this outcome.',RESP],8)
NUL='Assumed that the shuffled decision time also ends the window the slope is fitted in, reading (a). The criterion calls it the better supported, and the Results say the test rules out the link of slope and decision time built into the analysis, which only this null keeps. The null with fixed slopes is shown.'
o('ea-candidate-channels',no,B,'41 channels, the paper\'s count (35 with Pearson). Null (a) has a mean of 35.7 (95% 28 to 44) and p = 0.120, and over the five seeds 0.086 to 0.131. Null (b), slopes kept, has a mean of 2.6 and p = 0.001 in every seed, as printed. The channels of readings (b) and (c) for responsiveness also give 41, with p = 0.20 and 0.13 under null (a). 11 of 103 channels pass their own null (a) at 0.05 where 5.2 are expected, 10 of them among the 41. The count is reproduced; that it exceeds chance is not, under the null that keeps the built-in link. Question for the authors, whether the shuffled decision times also set the window of the fit in the test that gave p = 0.001.',
 [NUL,RESP,RULE],41,True)
o('fig2-ea-channels-all-regions',rep,B,'Visual 8, parietal 4, pSMA 7, dlPFC 1, IFC 3, OFC 4, insula 14. With the code\'s filing the counts equal Table 1 in every region (8, 4, 7, 1, 6, 4, 11).',[FIL,RESP])
o('figs14-no-positive-correlation-at-decision',rep,B,'None of 41 channels has a positive correlation at p < 0.05; the smallest one-sided p is 0.166. Rho runs from -0.337 to 0.113, median -0.098.',[RESP])
CONF2=['The Methods name a "Pearson Rank Correlation"; Spearman is used, as in the Results and the code, and Pearson is shown.',RESP,RULE]
o('confidence-channels-before-decision',rep,B,'9 channels (21.95%), p = 0.001 in every seed for shuffles over EA-candidate channels, and 0.001 to 0.002 over all responsive channels. Insula 4, pSMA 2, visual 1, parietal 1, OFC 1. Pearson gives 12.',CONF2+[FIL],9)
o('fig3-confidence-channels-after-decision',rep,B,'11 channels (26.83%), p = 0.001 under both nulls in every seed. Insula 7, OFC 2, visual 2. Six of them are from sub-01. Pearson gives 10.',CONF2,11)
o('confidence-channels-after-decision-frontal',rep,B,'9 of 11, 81.82%, insula 7 and OFC 2, the other two visual. The same under every set of channels and filing.',[FIL],81.82)
o('confidence-channels-overlap-windows',rep,B,'5 channels are selected in both windows, insula 4 and visual 1, and 15 in either. The regions the paper names, pSMA and OFC, are among the channels found only before the decision (pSMA 2, parietal 1, OFC 1).',CONF2[:2],5)
o('confidence-channels-outside-ea',rep,B,'10 further channels before and 5 after (insula 3, OFC 2). The selection on all responsive channels has p = 0.001 in both windows and every seed. The further channels taken alone, against shuffles over responsive channels that are not EA candidates, have p = 0.001 and 0.016 (0.013 to 0.020 over seeds). Set against shuffles over all responsive channels, a stricter comparison, the five have p = 0.07.',
 ['The criterion shuffles over all responsive channels and does not say whether the observed count is that of all of them or of the further ones; the count over the same channels is compared, and the other comparisons are shown.']+CONF2[:2],[10,5])
o('confidence-stronger-than-decision-time',rep,B,'In the 11 channels the mean absolute rho is 0.294 with confidence and 0.189 with decision time, one-sided two-sample p = 0.0067 (paired 0.0037), larger in 10. Channels are chosen for their correlation with confidence, which favours this result. Before the decision 0.264 and 0.206, p = 0.15.',[RESP])
ROI=[FIL,GLMM,RESP,RULE]
o('fig4-roi-evidence-accumulation',par,B,'pSMA 17 corrected points, 391 to 953 ms, and insula 33, 469 to 984 ms. IFC none (3 channels, smallest corrected p 0.709). With the code\'s filing the IFC has 6 channels and 18 points, and all three regions show the effect. One point or a run of five gives the same regions.',ROI)
o('table1-roi-no-evidence-accumulation',rep,B,'No corrected point after the stimulus; smallest corrected p 0.342 (visual), 0.194 (parietal), 0.131 (OFC), largest negative coefficients -0.030, -0.050 and -0.053. No positive effect. Aligned to the movement the visual cortex has 33 corrected points and the parietal cortex 26, the OFC none.',ROI)
o('fig4d-peak-latency-after-stimulus',rep,B,'531 ms in the pSMA and 531 ms in the insula; with the code\'s filing 547 ms in the insula.',ROI+['Latencies are read at the sample times; the code\'s axis puts the same samples at 538 ms.'],[531,531])
o('fig4d-peak-before-or-after-decision',rep,B,'pSMA -141 ms (corrected p 1.5e-05), insula 344 ms (1.5e-08), and the same with the code\'s filing. In the insula the effect starts at -219 ms and the curve has several dips of similar depth.',ROI)
o('table1-roi-ea-postdecisional',par,B,'The pSMA and the insula have corrected points after 0 ms, the last at 375 ms. The IFC has none in the window. With the code\'s filing the last point of the IFC is at -16 ms, so the outcome is the same.',ROI)
o('fig5-roi-confidence',rep,B,'Movement-aligned, corrected points in the parietal cortex 6, pSMA 12, OFC 34 and insula 48, under every set of channels and filing. They rest on 3, 2, 4 and 5 participants.',ROI)
o('table1-roi-no-confidence',no,B,'The visual cortex has 22 corrected points from -266 to 266 ms (smallest corrected p 0.005, largest coefficient 0.54), from two channels of sub-01. It has them in every variant (6 to 29 points). The IFC has none (smallest corrected p 0.255). Aligned to the stimulus neither has any.',ROI)
o('fig5-confidence-early-profile',rep,B,'Peaks at -234 ms (parietal) and -266 ms (pSMA), mean -250 ms. Last corrected points at -188 and -125 ms. Mean -242 ms with the channels of (b) and -266 ms without the confidence rule, both within tolerance.',ROI,-250)
o('fig5-confidence-late-profile',rep,B,'Peaks at -94 ms (OFC) and 359 ms (insula), mean 133 ms, which matches reading (b), 134 ms after the decision. Both regions have corrected points up to 375 ms. With the code\'s filing the mean is 125 ms, also within tolerance. Reading (a), 134 ms before the decision, does not match.',
 ROI+['"-134 ms after decision time" has two readings; the one that matches is 134 ms after.'])
o('roi-both-markers-psma-insula',rep,B,'The pSMA and the insula, and no other region, under the main readings and every variant.',[FIL])
o('roi-effects-with-decision-time-interaction',rep,B,'Movement-aligned cluster, confidence 0.164 (p = 0.00075) in the pSMA, 0.195 (p = 1.7e-13) in the insula, 0.319 (p = 0.00028) in the parietal cortex and 0.258 (p = 2.2e-07) in the OFC. Interactions have p = 0.82, 0.068, 0.94 and 0.48.',ROI)
VEL='Velocity rows of sub-10, sub-12, sub-13 and sub-16 are matched to trials in order by their length, as the files have more rows than trials; the code takes rows by number, which is shown and gives the same regions.'
o('roi-effects-with-mouse-velocity',no,B,'Decision time has an effect in the pSMA and the insula, not in the IFC, and confidence in the parietal cortex, pSMA, OFC and insula and also in the visual cortex. These are the regions found without velocity, so the effects are unchanged by velocity, but they are not those of Table S2. With the code\'s filing the IFC holds and only the visual cortex is extra, which would be partially reproduced.',ROI+[VEL])
o('figs7-sensory-evidence-covariate',no,B,'Decision time keeps its effect in the pSMA and the insula; the IFC has none (smallest corrected p 0.644). No interaction (smallest corrected p 0.071). Sensory evidence has an effect in the insula only, 14 points. With the code\'s filing decision time holds in all three regions and the claim would be reproduced.',
 ROI+['The column coh, the spread of motion directions, is used as sensory evidence, as in the code; its sign is the reverse of coherence.'])
o('results-without-exclusions',no,B,'With errors 46 EA-candidate channels and with decision times up to 6 s 45, each sharing 40 with the main 41. In both the pSMA and the insula show decision time and confidence, and the IFC does not show decision time, as in the main analysis. With the code\'s filing all regions hold in both and the claim would be reproduced. Leaving out sub-12 changes nothing.',ROI)
o('standardized-confidence-effects',rep,B,'Movement-aligned cluster, standardized within participant, 0.178 (pSMA) and 0.189 (insula). Standardized over the region 0.188 and 0.165, the insula outside the tolerance. The other readings give the insula 0.097 to 0.142. One of eight combinations matches.',
 [FIL,'The paper does not say which time points enter or how values are standardized; the six readings of the criterion are run, with the peak in both windows.'],[0.178,0.189])
o('figs5-roi-accuracy',rep,B,'The pSMA has no corrected point with more activity for errors (smallest corrected p 0.421). Higher for correct trials in the insula, 8 points from 172 to 281 ms, and in the OFC, 31 points. The visual cortex has 11 points with more activity for errors. Three regions have an effect; the supplement counts four.',[GLMM,RESP,RULE])
o('channels-outside-rois',no,B,'724 channels, 66 responsive, 30 EA candidates and 3 reflecting confidence, all within tolerance. Confidence p = 0.111 (0.099 to 0.136 over seeds). EA candidates under null (a) have p = 0.280 (0.278 to 0.298), and 0.001 under null (b) in every seed, with which the claim would be reproduced. Question for the authors as for ea-candidate-channels.',
 [NUL,RESP,RULE],[724,66,30,3],True)
COMD='Trials without a change of mind are aligned to CoM-like times from a Gaussian, 50 draws (Methods, Changes of Mind); the kernel density and 100 draws of the code are shown.'
o('fig6c-roi-com',par,B,'The pSMA (20 corrected points), OFC (39) and insula (46) differ from trials without a change of mind, before it too, and rise towards it. They meet both conditions under (ii); under (i) the insula fails. The parietal cortex differs only after the change of mind and the dlPFC not at all. With the seeds plus 1000 and 3000 the parietal cortex passes as well, which is the list of the text, so the claim would be reproduced. 11 participants have 10 or more correct trials with a change of mind, and 15 have 10 or more of any outcome, where the paper has 14. The pSMA rests on 2 channels and 25 trials. The draws of one trial are treated as independent rows, as in the paper, which makes the test liberal.',
 [COMD,'The second comparison uses trials without a change of mind at the decision, as the Methods say; the code uses trials with one.',RESP],seed=True)
o('com-ea-channels-no-effect',no,B,'The insula has 4 corrected points at the end of the window (smallest corrected p 0.026, largest coefficient 0.091 at 375 ms, 3 channels, 41 trials), and 4 to 6 in every seed. Smallest corrected p elsewhere 0.078 (OFC, 49 trials), 0.110 (parietal, 79), 0.254 (pSMA, 25), 0.531 (IFC, 21) and 0.629 (visual, 27). With participants chosen by changes of mind of any outcome the pSMA has 20 points and the insula 30.',[COMD,FIL,RESP])
for c,q in (('no-signature-of-motion-direction','which channels, window, test, classifier and validation were used'),('no-common-code-ea-com','which features, decoder, training and test sets and threshold were used')):
    o(c,'blocked',None,f'Neither the paper, the supplement nor the code gives the method, and any choice would be arbitrary. An absence has to be judged on the paper\'s own test. The question for the authors is {q}.',blocked='methods_underspecified')

F=[]
def f(kind,st,about=None,**k):
    d=dict(kind=kind)
    if about: d['about']=about
    d['statement']=st; d.update(k); F.append(d)
def data(kind,st,sev,nb,tag,about=None,**k): f(kind,st,about,severity=sev,notebook=nb,output='finding-'+tag,**k)
data('data_missing','In snapshot 1.0.1, the one the paper cites, sub-02 has no changes of mind (0 of 210 trials). Snapshot 1.0.2 adds 19. That table is the only data file that differs between 1.0.1 and 1.0.3. Snapshot 1.0.0 was not looked at for this.','major',A,'com-missing',versions=['1.0.1'],fixed_in='1.0.2')
data('metadata_insufficient','The columns of the trial tables in derivatives/beh have no data dictionary. The README names some of them in a sentence and calls stim_int the coherence of the stimulus, but stim_int and coh hold the spread of motion directions in radians (0.80 to 3.14), so that a larger value is a harder trial; accuracy falls from 81.3 to 66.9% from the lowest to the highest fifth. correct holds 99 in 25 trials, conf_mat is empty in 3155 of 5765, and flag_chmind is not explained.','major',A,'undocumented-columns')
data('selection_undocumented','The README says that trials with epilepsy-related artifacts were removed. 430 of 5765 trials (7.5%, up to 25% in sub-20) that the paper\'s code lists as artifacts are in the files, and no column marks them.','major',A,'artifact-trials','data')
data('other','74 of 647 changes of mind start before the movement onset they are to change, by a median of 0.05 s and by up to 1.67 s, and one starts after the click. rt2 is 0 or less in 17 trials of sub-03.','minor',A,'com-before-movement','data')
data('metadata_insufficient','The velocity files of sub-10, sub-12, sub-13 and sub-16 hold more rows than there are trials (300 for 264, 300 for 279, 210 for 187, 300 for 295) and no trial number. Row by row their lengths differ from the click times by a median of 0.60 to 1.95 s; matched in order by length the difference is 0.013 to 0.035 s. The paper\'s code takes rows by number.','major',B,'velocity-rows')
data('data_missing','sub-05 has no electrode, channel, coordinate system or event files. Snapshot 1.0.0 had them.','minor',B,'sub05-files',versions=['1.0.1','1.0.3'])
data('metadata_error','The coordinate system files of the 20 participants that have one state fsaverage in metres. The values are millimetres (up to 97) and equal the MNI coordinates of derivatives/anat.','minor',B,'coordinates-unit')
data('metadata_error','participants.tsv holds no values besides the ids. channels.tsv states 1024 Hz for 10 participants, where all high-gamma files are at 512 Hz. The README describes five non-overlapping frequency bands, where the paper\'s code uses seven that overlap. sub-11 is in the dataset and in neither the paper nor the README.','minor',B,'metadata')
data('selection_undocumented','Which channels were moved to the insula (15, all from the IFC by the atlas) or removed (7) after a look at the MRI is given only in the paper\'s code. 89 bipolar pairs across a skipped contact have no anatomy row, and for sub-10 grey or white matter is "Not Calculated" for every pair.','minor',B,'channel-lists','data')
f('methods_unavailable','Question for the authors. In the permutation test for EA-candidate channels, did the shuffled decision time also set the end of the window in which the slope is fitted? The Results say the test rules out the built-in link of slope and decision time. A null that keeps that link gives p = 0.12 here (0.28 outside the regions), and only the null with fixed slopes, which does not, gives the printed p = 0.001. The code holds both.')
f('methods_unavailable','Question for the authors. Which trials and which split of confidence entered the race model? The Methods exclude changes of mind, and the code\'s table holds them; the split is not described and equals a median split in that table. The count of patients better fitted with a later readout (7 to 13 over seeds without changes of mind, 12 or 13 with them) and the mean readout time depend on this.')
f('methods_unavailable','No method is given in the paper, the supplement or the code for the analysis of motion direction or for the test of a common population code between evidence accumulation and changes of mind. Which channels, windows, decoders, validation and thresholds were used?')
f('methods_unavailable','Question for the authors. Over which time points, and how, were high-gamma activity and confidence standardized for the coefficients 0.188 and 0.193? They are found with the movement-aligned cluster standardized within participant and with no other combination tried.')
f('code_mismatch','The code moves hand-checked channels to the insula when it selects responsive channels and files EA-candidate channels under their atlas region again (02a, 03a, 03b), against the Methods. Table 1 follows the code. The effect of decision time in the IFC, and with it three further claims tested here, is present only with the code\'s filing.')
f('code_mismatch','The code drops every trial with a confidence of 0.5 or less, which the paper does not say. The printed descriptive values and the 17.02% of long decision times are found with this rule and not without it.')
f('code_mismatch','The printed coefficient of accuracy and confidence (1.84) is that of a binomial model of accuracy in all 21 patients, where the Methods describe a gamma model of confidence and exclude four patients from confidence analyses.')
f('code_mismatch','When run on all responsive channels, the code for confidence before the decision (02c) averages activity from 0 to 400 ms after it.')
f('paper_inconsistency','The test for responsive channels is described in three ways, in the Results, the Methods and the code (test and baseline window). They give 112, 103 and 102 channels.')
f('paper_inconsistency','The regions named for channels that reflect confidence before the decision, and for channels found in both windows, do not fit Table S2 or the counts of the same paragraph. The channels here follow the table. For changes of mind the text lists the parietal cortex, where Tables 1 and S2 list the dlPFC.')
f('paper_inconsistency','The U and p values of the comparison of patients and controls do not fit the group sizes stated, the text has 13 controls and the code 12, and the controls\' public table lacks the ratings needed for the comparison of low, mid and high confidence.')
f('paper_inconsistency','The effect of confidence in the OFC and insula is said to peak "-134 ms after decision time". It peaks 133 ms after the decision on average here.')
f('other','The fitted race model depends on the random draws of its simulation. Over five seeds 7 to 13 of 15 patients are better fitted with a readout after the decision, and the mean readout is 0.13 to 0.31 s. The paper reports one set of fits.','paper')
f('other','The comparison of activity around changes of mind treats the 50 draws of CoM-like times of one trial as independent observations and has no term for participant or channel, which makes it liberal.','paper')

cl=[c['id'] for c in yaml.safe_load(open(R+'claims/goueytes-2025.yaml'))['claims']]
O.sort(key=lambda d:cl.index(d['claim'])); assert [d['claim'] for d in O]==cl
rec=dict(schema_version=3,id='goueytes-2025-01',datasets=[dict(archive='openneuro',id='ds006253',version='1.0.3',doi='10.18112/openneuro.ds006253.v1.0.3',relation='primary')],
 paper='doi:10.1038/s41467-025-61744-8',date=__import__('datetime').date(2027,1,2),entry='goueytes-2025',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-21'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/53321027858')),
 inputs=[dict(what='Controls\' trials (Model/data_summary_ctr.csv) and the list of controls and patients in the model (Model/config.m), for behaviour-patients-controls and figs2-model-controls.',source=CODE),
  dict(what='Trial numbers marked as artifacts (Analysis/subject_ids.txt), channels moved to the insula or removed by hand and the participants left out of confidence analyses (Analysis/cf.py), and the MarsAtlas labels (Analysis/mars_atlas_ref.csv).',source=CODE),
  dict(what='The patients\' trial table (Model/data_summary_pat.csv), used only to check the trial rules and the split of confidence.',source=CODE)],
 outcomes=O,findings=F)
t=yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True)
import re
assert '—' not in t and not re.search(r'\brather\b',t)
open(R+'attempts/goueytes-2025-01.yaml','w').write(t)
from collections import Counter;print(Counter(d['outcome'] for d in O),len(F))
E
v/bin/python rec.py || python3 rec.py
cd  python tools/entry.py all entries/goueytes-2025 2>&1 | tail; python tools/entry.py handover entries/goueytes-2025 2>&1 | tail -5; rm -rf entries/goueytes-2025/__pycache__; git status --short; grep -c ': .*: ' attempts/goueytes-2025-01.yaml; ls tests tools | head -40; date -u
```

```
Counter({'reproduced': 29, 'not_reproduced': 10, 'partially_reproduced': 9, 'blocked': 2}) 23
0 error(s)
pass  behaviour_and_race_model.ipynb  (690 s, reused)
pass  high_gamma.ipynb  (390 s, reused)
reused the executed copies of 2027-01-02 18:16 UTC: nothing the run reads has changed since (hash e5d45a125cdc). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/goueytes-2025/handover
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
?? attempts/goueytes-2025-01.yaml
?? entries/goueytes-2025/
?? scripts
0
[... 41 more lines not kept]
```

**Agent**

I finished steps 1 to 6 of the Author section for `goueytes-2025`. The entry is locked, runs cleanly from a fresh environment and passes the checks, and the verifier's package is in `executed/goueytes-2025/handover/`. I looked at every plot in the executed copies. Nothing is committed.

## 1. Outcomes

Of 50 claims, 29 are reproduced, 9 partially reproduced, 10 not reproduced and 2 blocked. "Seed" marks an outcome that is not the same under all five seeds, and "assumed" one that rests on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| behaviour-descriptives | reproduced | 78.77%, 78.82%, 1.44 s, 2.89 s |
| behaviour-long-decision-times | reproduced | 17.03% |
| behaviour-accuracy-decision-time | reproduced | -0.085; the code's model gives -0.204 |
| behaviour-accuracy-confidence | reproduced | 2.315; 1.843 in all 21 patients |
| behaviour-auroc | reproduced | 0.604 |
| behaviour-patients-controls | partial | no difference; three-way confidence not public |
| com-proportion | reproduced | 9.64% |
| figs4-com-accuracy | reproduced | -0.307 |
| com-confidence | reproduced | -4.871 |
| fig1c-model-fit | partial, seed | 4 of 5 correlations |
| model-postdecisional-better | not reproduced, seed, assumed | 7 of 15 (7 to 13 over seeds) |
| model-readout-time | not reproduced, seed | 0.131 s (0.131 to 0.307) |
| model-parameters | not reproduced, seed | 0 of 4 within one SE (0 to 4) |
| model-readout-auroc | partial, seed, assumed | R = 0.69 and 0.52 |
| figs2-model-controls | partial, seed | 4 of 5 correlations |
| fig5-simulated-confidence-traces | reproduced | peaks at -177 and 264 ms |
| fig6b-com-timing-model | partial, seed | 5 of 9 bins |
| figs1d-com-timing-not-correlated | reproduced | R = 0.20, p = 0.51 |
| responsive-channels | reproduced | 1138, 412, 103 |
| channels-higher-for-correct | partial | 8 for correct, 3 for errors |
| ea-candidate-channels | not reproduced, assumed | 41 channels, p = 0.12 or 0.001 by null |
| fig2-ea-channels-all-regions | reproduced | all seven regions |
| figs14-no-positive-correlation-at-decision | reproduced | 0 of 41 |
| confidence-channels-before-decision | reproduced | 9 |
| fig3-confidence-channels-after-decision | reproduced | 11 |
| confidence-channels-after-decision-frontal | reproduced | 81.82% |
| confidence-channels-overlap-windows | reproduced | 5 |
| confidence-channels-outside-ea | reproduced | 10 and 5 |
| confidence-stronger-than-decision-time | reproduced | 0.294 against 0.189 |
| fig4-roi-evidence-accumulation | partial | pSMA and insula, not IFC |
| table1-roi-no-evidence-accumulation | reproduced | smallest corrected p 0.131 |
| fig4d-peak-latency-after-stimulus | reproduced | 531 and 531 ms |
| fig4d-peak-before-or-after-decision | reproduced | -141 and 344 ms |
| table1-roi-ea-postdecisional | partial | pSMA and insula, not IFC |
| fig5-roi-confidence | reproduced | all four regions |
| table1-roi-no-confidence | not reproduced | visual cortex has the effect, in one participant |
| fig5-confidence-early-profile | reproduced | -250 ms |
| fig5-confidence-late-profile | reproduced | 133 ms after the decision |
| roi-both-markers-psma-insula | reproduced | these two only |
| roi-effects-with-decision-time-interaction | reproduced | p at most 0.00075 |
| roi-effects-with-mouse-velocity | not reproduced | unchanged by velocity, but IFC missing and visual extra |
| figs7-sensory-evidence-covariate | not reproduced | fails on the IFC only |
| results-without-exclusions | not reproduced | fails on the IFC only |
| standardized-confidence-effects | reproduced | 0.178 and 0.189, 1 of 8 combinations |
| figs5-roi-accuracy | reproduced | OFC and insula, not pSMA |
| channels-outside-rois | not reproduced, assumed | counts match; p = 0.28 or 0.001 by null |
| fig6c-roi-com | partial, seed | pSMA, OFC, insula |
| com-ea-channels-no-effect | not reproduced | insula, 4 points |
| no-signature-of-motion-direction | blocked | no method given |
| no-common-code-ea-com | blocked | no method given |

Two choices drive many of the failures:
- **Channels moved to the insula by hand:** the Methods keep them in the insula, and the paper's code puts them back in the IFC. With the code's filing, `figs7-sensory-evidence-covariate`, `results-without-exclusions` and `fig4-roi-evidence-accumulation` would be reproduced.
- **Trials in the race model:** the Methods exclude changes of mind, and the code's table keeps them. With them kept, the count of patients and the readout time are within tolerance in every seed.

## 2. Dataset, assumptions and questions

**Major problems in the data**
- In snapshot 1.0.1, the one the paper cites, sub-02 has no changes of mind. This was fixed in 1.0.2.
- The trial table columns have no data dictionary. `coh` and `stim_int` hold the spread of directions, so a larger value is a harder trial.
- 430 trials that the code lists as artifacts are still in the tables, unmarked.
- The velocity files of sub-10, sub-12, sub-13 and sub-16 have more rows than trials and no trial number.

**Minor problems in the data**
- Some changes of mind start before the movement they change.
- sub-05 has no electrode, channel or event files.
- Electrode coordinates are in millimetres but labelled as metres.
- `participants.tsv` is empty besides the ids, and some other metadata is wrong.
- The hand-made channel lists are only in the paper's code.

**Assumptions**
- The shuffled decision time also ends the window in which the slope is fitted (two claims).
- Confidence is split at each patient's median (two claims). The code's own table matches this split exactly.

**Questions for the paper's authors**
- Which shuffle gave p = 0.001 for the evidence-accumulation channels?
- Which trials and which split of confidence entered the race model?
- How were the standardized coefficients computed?
- What methods were used for the two blocked analyses?

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Points about the protocol

1. It says to pin the version the paper cites (1.0.1), but the task gave 1.0.3. I used 1.0.3 and show the difference.
2. The criterion of `ea-candidate-channels` says "reproduced under one reading" and also that (a) is better supported when the two disagree. I let (a) decide and marked the outcome as assumed.
3. It does not say what to do when one part of a claim of absence cannot be tested. I recorded `behaviour-patients-controls` as partial, with the reason.
4. It gives one seed per claim, but several claims share one set of model fits. I used the seed of `fig1c-model-fit` for all of them.
5. It does not say whether a variant named in the claims file that would flip an outcome counts as an assumption. I did not mark these, and the notes say what would change.
6. For a claim that a control leaves the results unchanged, the criterion tests against the paper's regions, so a difference in the main analysis fails it again. I followed the criterion and say so in the notes.
7. It does not say how to seed five repeats of an expensive fit within the time limits. I ran all five, which takes most of the behaviour notebook's time.

## 4. Runtime and failures

- **Runtime:** the clean run took 690 s for `behaviour_and_race_model.ipynb` and 390 s for `high_gamma.ipynb`. No cell failed.
- **Not checked:** the race model is a Python port that I did not compare with the authors' MATLAB. I compared the gamma mixed model with lme4 during development only, not in the notebooks.
- **Temporary files:** while developing I cached derived arrays in the temporary directory. The notebooks themselves stream everything.

## End of run

145 turns, 104 minutes, $15.08 at API prices, result: success.
