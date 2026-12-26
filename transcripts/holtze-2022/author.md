# holtze-2022 · author · run 51941425975

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper entries claims attempts docs docs/archives
```

```
<persisted-output>
Output too large (80.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/bdenj1oou.txt

Preview (first 2KB):
Sat Dec 26 11:47:17 UTC 2026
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
cat claims/holtze-2022.yaml README.md docs/design.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (64.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/b8am3xag0.txt

Preview (first 2KB):
# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
# images). No PDF and no images of the main figures were available to this run.
#
# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
# correction, or the correlation of envelope tracking with entropy within participants. Files are
# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
# mTRFpartition.m), which the Methods name.
[... 10 more lines not kept]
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
 "file_path": "claims/holtze-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
2	# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
7	# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
8	# images). No PDF and no images of the main figures were available to this run.
9	#
10	# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
11	# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
12	# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
13	# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
14	# correction, or the correlation of envelope tracking with entropy within participants. Files are
15	# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
16	# mTRFpartition.m), which the Methods name.
17	# The dataset's files were not looked at. Its title and the description quoted in
18	# papers/match/openneuro-ds004015.yaml were.
19	#
20	# Data the paper used, as it reports them. 36 participants (mean age 23.6 years, 25 females), native
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la paper entries claims attempts docs docs/archives questions targets papers; ls -la entries/fouke-2025; cat claims/fouke-2025.yaml attempts/fouke-2025-01.yaml | head -c 28000; nproc; free -g
```

```
<persisted-output>
Output too large (173.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/bex1uyfbm.txt

Preview (first 2KB):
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
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -c 12000; head -c 16000 docs/design.md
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
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,200p docs/archives/openneuro.md; ls -la paper; ls entries claims attempts questions| head -80; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/holtze-2022.yaml papers/datasets/fouke-2025.yaml; nproc; free -g; ls papers/author-notes | head
```

````
`snapshot_size_gb` does not).
- **Reading.** Everything is public, with no account. List a snapshot's files
  by POSTing a query to `https://openneuro.org/crn/graphql`:

  ```graphql
  { snapshot(datasetId: "ds002778", tag: "1.0.5") {
      description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
  (`pandas.read_csv(url, sep="\t")`, `json.load`); open large files with
  `fsspec.open(url, block_size=2**20)`, which reads ranges of the S3 object
  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
[... 203 more lines not kept]
````

**Agent calls Bash**

```bash
head -c 24000 attempts/fouke-2025-01.yaml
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
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open([__import__('glob').glob('entries/fouke-2025/*.ipynb')][0][0]))
for c in nb['cells'][:14]+nb['cells'][-3:]:
    print('=====',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
print(nb['metadata'])
E
```

```
===== markdown {} 55a2264c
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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds004015",tag:"1.0.2"){files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r)); fs=d['data']['snapshot']['files']
json.dump(fs,open(__import__('os').environ['TMPDIR']+'/files.json','w'))
print(len(fs))
for f in fs:
    print(f['size'],f['filename']) if ('sub-' not in f['filename'] or 'sub-001' in f['filename'] or 'sub-01' in f['filename']) else None
def get(n):
    f=[x for x in fs if x['filename']==n][0]; return urllib.request.urlopen(f['urls'][0]).read()
for n in ['README','dataset_description.json','participants.tsv','participants.json','CHANGES']:
    try: print('#####',n); print(get(n).decode()[:6000])
    except Exception as e: print(e)
E
python3 $TMPDIR/q.py
```

```
308
261 CHANGES
1201 README
408 dataset_description.json
284 .gitattributes
2045 participants.json
1499 participants.tsv
288 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_channels.tsv
99 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_coordsystem.json
161487720 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_eeg.fdt
691 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_eeg.json
9073568 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_eeg.set
391 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_electrodes.tsv
690 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_events.json
3535 sub-019/eeg/sub-019_task-AttendedSpeakerParadigmcEEGridAttention_events.tsv
288 sub-018/eeg/sub-018_task-AttendedSpeakerParadigmcEEGridAttention_channels.tsv
99 sub-018/eeg/sub-018_task-AttendedSpeakerParadigmcEEGridAttention_coordsystem.json
159978744 sub-018/eeg/sub-018_task-AttendedSpeakerParadigmcEEGridAttention_eeg.fdt
692 sub-018/eeg/sub-018_task-AttendedSpeakerParadigmcEEGridAttention_eeg.json
8989144 sub-018/eeg/sub-018_task-AttendedSpeakerParadigmcEEGridAttention_eeg.set
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q2.py <<'E'
import json,urllib.request,os,io
import scipy.io as sio
T=os.environ['TMPDIR']
fs=json.load(open(T+'/files.json'))
def get(n):
    f=[x for x in fs if x['filename']==n][0]; return urllib.request.urlopen(f['urls'][0]).read()
for n in ['stimuli/Mirkovic2016_1_1.mat','stimuli/Mirkovic2016_1_2.mat','stimuli/Mirkovic2016_2_5.mat','stimuli/beep_time.mat','stimuli/name_time.mat','sourcedata/subj_info.mat']:
    m=sio.loadmat(io.BytesIO(get(n)),squeeze_me=True)
    print(n,m.get('__header__'))
    for k,v in m.items():
        if k[0]!='_': print(k,getattr(v,'shape',None),getattr(v,'dtype',None),str(v)[:1500])
p='sub-001/eeg/sub-001_task-AttendedSpeakerParadigmcEEGridAttention_'
for s in ['channels.tsv','coordsystem.json','eeg.json','electrodes.tsv','events.json','events.tsv']: print('##',s); print(get(p+s).decode()[:3600])
p='sub-020/eeg/sub-020_task-AttendedSpeakerParadigmcEEGridAttention_'
for s in ['eeg.json','events.tsv']: print('##',s); print(get(p+s).decode()[:4600])
print(set(f['filename'].split('_')[-1] for f in fs if 'sub-' in f['filename']))
for tag in ['1.0.0','1.0.1']:
    q='{snapshot(datasetId:"ds004015",tag:"%s"){files(recursive:true){filename size id urls}}}'%tag
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r)); g=d['data']['snapshot']['files']
    json.dump(g,open(T+f'/files_{tag}.json','w'))
    a={f['filename']:f['id'] for f in fs}; b={f['filename']:f['id'] for f in g}; sz={f['filename']:f['size'] for f in g}
    print(tag,'only old',[(k,sz[k]) for k in b if k not in a]); print('only new',[k for k in a if k not in b]); print('changed',[k for k in a if k in b and a[k]!=b[k]][:20])
E
python3 -c "import scipy" 2>/dev/null || (uv venv -q $TMPDIR/venv --python 3.12; uv pip install -q --python $TMPDIR/venv/bin/python numpy scipy pandas matplotlib fsspec aiohttp requests nbformat)
ls $TMPDIR; python3 --version; [ -d $TMPDIR/venv ] && $TMPDIR/venv/bin/python $TMPDIR/q2.py || python3 $TMPDIR/q2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures code && cd code && git checkout -q 95debb08b6d5f10bfefcde0386f19cc1997e9394; find . -type f -not -path './.git/*' | xargs wc -l; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.3389-fnins.2022.869426.txt').read()
import re
i=t.find('Materials and Methods'); print(i,len(t)); 
j=t.find('\nReferences'); print(j)
print(t[max(i-200,0):i+42000])
E
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
files.json
plugin-tool-staging
q.py
q2.py
venv
Python 3.13.18
stimuli/Mirkovic2016_1_1.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Thu Nov 18 12:39:48 2021'
env_resampled (38433,) float64 [0.59684451 1.86700251 2.40060871 ... 0.02999418 0.02947238 0.0298319 ]
stimuli/Mirkovic2016_1_2.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Thu Nov 18 12:39:53 2021'
env_resampled (39139,) float64 [-0.04904386 -0.02533758  0.25495429 ...  0.00358504  0.00359867
  0.00346362]
stimuli/Mirkovic2016_2_5.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Thu Nov 18 12:40:32 2021'
env_resampled (39080,) float64 [-0.02863157  0.03554196  0.30833608 ...  0.00425443  0.0045272
  0.00545325]
stimuli/beep_time.mat b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Mon Jul 01 09:09:20 2019'
beep_time (20,) float64 [ 1.00045833  3.057625    4.643       6.54327083  7.78516667  9.3069375
 11.32266667 13.214875   15.274375   17.030125   18.16583333 20.11495833
[... 276 more lines not kept]
```

```
226 ./bjh_01_AAD_07_plot_AAD_figure.m
    15 ./README.txt
    52 ./bjh_03_SpE_05_plot_entropy_supp_figure.m
    59 ./bjh_01_AAD_05_select_envelopes.m
   118 ./bjh_01_AAD_06_backward_mTRF_val_test_mix.m
    74 ./bjh_02_ISC_05_plot_ISC_supp_fig.m
    58 ./bjh_03_SpE_02_clean_rawdata.m
    47 ./bjh_01_AAD_03_filter_normalize_downsample.m
   135 ./bjh_02_ISC_04_same_other.m
    69 ./bjh_03_SpE_01_select_and_reref.m
    40 ./bjh_03_SpE_03_filt.m
    71 ./bjh_01_AAD_04_extract_envelope_mirkovic2016.m
    64 ./bjh_02_ISC_01_select_and_reref.m
   164 ./check_classifier.m
    19 ./significant_stars.m
    50 ./bjh_04_BTW_01_plot_AAD_ISC_figure.m
    42 ./bjh_02_ISC_03_filt_downsample.m
    50 ./bjh_02_ISC_02_clean_rawdata.m
   459 ./bjh_00_0_main_cEEGrid.m
    70 ./bjh_04_BTW_01_plot_AAD_ISC_SpE_supp_figure.m
[... 13 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.3389-fnins.2022.869426.txt').read()
i=t.find('## Task and Stimuli'); print(t[i:i+24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.3389-fnins.2022.869426.txt').read()
i=t.find('## Task and Stimuli'); 
j=t.find('## Discussion'); print(i,j); print(t[i+24000:j+9000])
k=t.lower().find('data availability'); print(t[k:k+900])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in bjh_00_0_main_cEEGrid.m bjh_01_AAD_01*.m bjh_01_AAD_02_*.m; do echo "=== $f"; grep -v '^ *%' $f | grep -v '^\s*$'; done
```

```
=== bjh_00_0_main_cEEGrid.m
MAINPATH = [pwd,filesep,'..',filesep];
BIDS_folder_name = 'bjh_cEEGrid_attention';
CONFIGPATH = [MAINPATH,BIDS_folder_name,filesep,'sourcedata',filesep];
addpath(fullfile([MAINPATH,'software',filesep,'eeglab2020_0',filesep]));
addpath(fullfile([MAINPATH,'software',filesep,'eeglab2020_0',filesep,'plugins',filesep,...
    'ceegridplugin-master',filesep,'ceegridplugin-master',filesep]));
eeglab; close 'EEGLAB v2020.0';
addpath(genpath([MAINPATH,'software',filesep,'mTRF-Toolbox-2.1',filesep,...
    'mickcrosse-mTRF-Toolbox-a2806ca',filesep]));
config.AAD_select_and_reref = 1;
config.AAD_clean = 1;
config.AAD_psd_raw_vs_clean = 1;
config.AAD_prep = 1;
config.AAD_envelope  = 1;
config.AAD_select_envelope = 1;
config.AAD_val_test_sep = 1;
config.AAD_val_test_mix = 1;
config.AAD_plot_figure = 1;
config.ISC_select_and_reref = 1;
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in bjh_01_AAD_03*.m bjh_01_AAD_04*.m bjh_01_AAD_05*.m bjh_01_AAD_06*.m bjh_02_ISC_01*.m bjh_02_ISC_02*.m; do echo "=== $f"; grep -v '^\s*$' $f; done
```

```
=== bjh_01_AAD_03_filter_normalize_downsample.m
function [ALLEEG_prep] = bjh_01_AAD_03_filter_normalize_downsample(ALLEEG_in,params)
%% filters, normalizes and downsamples the cEEGrid EEG 
% 
% input:    ALLEEG_in:  structure array containing EEG structures from each
%                       partcipant (similar to ALLEEG in eeglab)
%           file_out:   filename (without file extension including full 
%                       path where ALLEEG_prep will be stored
%           params:     structure containing highpass and lowpass filter
%                       edges as well as new sampling rate as subfields
% 
% output:   ALLEEG_prep: structure array containing filetered, normalized, 
%                        and downsampled EEG structures from all subjects
%
% date: 16.04.2021
for s = 1:size(ALLEEG_in,2)
    disp(['Processing subject ',num2str(s),' ...']);
    % lowpass filter data
    EEG = pop_firws(ALLEEG_in(s),'fcutoff',params.lp_filter,'ftype','lowpass',...
        'wtype','hann','forder',100);
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in bjh_02_ISC_03*.m bjh_02_ISC_04*.m bjh_02_ISC_05_plot_ISC_figure.m; do echo "=== $f"; grep -v '^\s*$' $f; done
```

```
=== bjh_02_ISC_03_filt_downsample.m
function [ALLEEG_ISC_filt] = bjh_02_ISC_03_filt_downsample(ALLEEG_ISC_clean,params)
%% filters, normalizes and downsamples the cEEGrid EEG 
% input:    ALLEEG_ISC_clean:  structure array containing EEG structures from each
%                       partcipant (similar to ALLEEG in eeglab), cleaned with ASR
%           params:     structure containing highpass and lowpass filter
%                       edges as well as new sampling rate as subfields
% 
% output:   [ALLEEG_ISC_filt: structure array containing filtered, normalized, 
%                        and downsampled EEG structures from all subjects
%
% date: 14.01.2022
for s = 1:size(ALLEEG_ISC_clean,2)
    disp(['Processing subject ',num2str(s),' ...']);
    % lowpass filter data
    EEG = pop_firws(ALLEEG_ISC_clean(s),'fcutoff',params.lp_filter,'ftype','lowpass',...
        'wtype','hann','forder',100);
    % resample
    EEG = pop_resample(EEG,params.fs_new);
    % highpass filter data
[... 585 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in bjh_03*.m bjh_04*.m check_classifier.m significant_stars.m README.txt bjh_01_AAD_07*; do echo "=== $f"; grep -v '^\s*$' $f; done
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/bed1wij5i.txt

Preview (first 2KB):
=== bjh_03_SpE_01_select_and_reref.m
function [ALLEEG_SpE_select_and_reref] = bjh_03_SpE_01_select_and_reref(MAINPATH,CONFIGPATH)
%% selects relevant blocks, and references to linked mastoids
% epochs according to 10 minute blocks ([-10, 610]), removes DC
% offset (first 500 ms of each epoch), keeps only the previously selected 
% 10 minute blocks (3 blocks per participants) and converts epochs data
% back to continuous data. Lastly, the data is rereferenced to linked 
% mastoid and channel L04A is removed to have same number of channels
% on the left and right side.
% 
% input:    MAINPATH:   [string] path where .set files are stored
%           CONFIGPATH: [string] path where subj_info.mat is stored
% 
% output:   ALLEEG_imp: structure array containing EEG structures as 
%                       subfields
%
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in bjh_03_SpE_02*.m bjh_03_SpE_03*.m bjh_03_SpE_04*.m bjh_04*.m; do echo "=== $f"; grep -a -v '^\s*$' $f | grep -a -v '^ *%'; done
```

```
=== bjh_03_SpE_02_clean_rawdata.m
function [ALLEEG_SpE_clean] = bjh_03_SpE_02_clean_rawdata(ALLEEG_SpE_select_and_reref,params)
for s = 1:size(ALLEEG_SpE_select_and_reref,2)
    EEG_filt = clean_drifts(ALLEEG_SpE_select_and_reref(s),params.highpass);
    [~, bad_chans] = clean_channels(EEG_filt,params.chancrit,100);
    EEG_clean = clean_rawdata(ALLEEG_SpE_select_and_reref(s),params.flatline,params.highpass,'off',...
        params.linenoise,params.burstcrit,params.wincrit);
    EEG_clean.bad_chans = {EEG_clean.chanlocs(bad_chans).labels};
    if params.visualize
        vis_artifacts(EEG_filt,EEG_clean);
        pause(1);
        while 1
            i = input('Enter "1" to continue: ');
            if i == 1
                break;
            end
        end
    end
    EEG_clean.params = params;
    ALLEEG_SpE_clean(s) = EEG_clean;
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for f in bjh_03_SpE_05*.m check_classifier.m significant_stars.m bjh_01_AAD_07*; do echo "=== $f"; grep -a -v '^\s*$' $f| grep -av 'saveas\|FontSize\|Position'; done | head -c 28000
```

```
=== bjh_03_SpE_05_plot_entropy_figure.m
function bjh_03_SpE_05_plot_entropy_figure(fileout_SpE_plot_figure,SpE_results,params)
%% plots spectra and their entropy over time for different EEG channels
% 
% input:    SpE_results.freq_vec:       frequency vector of computed spectrum 
%           SpE_results.psd_norm:       normed power spectral density
%                                       (subj x seg x freq x chan)
%           SpE_results.entropy_norm:   normed spectral entropy 
%                                       (subj x seg x chan)
% author: Bj�rn Holtze
% date: 14.01.22
%% define figure parameters
    figure('units','centimeters','outerposition',[10 2 8.5 20])
    pure_blue = [0,0.4470,0.7410]; 
%% grand average time-frequency plot
    nb_seg = size(SpE_results.entropy_norm,2);
    trial_no = 1:nb_seg;
    % plot spectrum
    sp1 = subplot(3,1,1);
    xline(nb_seg/3);
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; git clone -q https://github.com/sccn/clean_rawdata crd; cd crd; git tag | head -30; git log --format='%h %ad %s' --date=short | sed -n 1,400p | grep -n '2020\|2\.[2-6]' | head -60; cd ..; git clone -q https://github.com/mickcrosse/mTRF-Toolbox mtrf; cd mtrf; git tag; ls; git clone -q https://github.com/widmann/firfilt ../firfilt; ls ../firfilt; date -u
```

```
v2
v2.12
v2.13
78:9fd8c03 2022-02-04 version 2.6
94:9873320 2021-10-01 issue version 2.5
96:71e85c6 2021-07-22 issuing version 2.3
103:c016cea 2021-01-07 version 2.3 with maxmem added to asr_calibrate
104:0a9045a 2020-12-01 fix issue if JVM not available
105:591ed75 2020-11-05 manopt changes
106:0167d90 2020-07-08 fix issue with history for pop_clean_rawdata
107:cce4275 2020-06-22 Change author order to reflect actual contribution
108:9693cc7 2020-04-22 fixing merge conflicts
109:d79d2c8 2020-04-22 add removed channel output
110:03bf0eb 2020-04-22 history compatibilty with processing multiple datasets
111:da45926 2020-02-25 Merge pull request #8 from rgougelet/patch-1
112:919089f 2020-01-27 Update clean_channels_nolocs.m
113:ef046dc 2020-01-24 Update vis_artifacts.m
114:b156807 2020-01-24 Update vis_artifacts.m
`v2.5.1
v2.0
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/crd; git log --format='%h %ad %s' --date=short 9873320~4..9873320; git log --format='%h %ad %s' --date=short -S"2.4" -- eegplugin_clean_rawdata.m Contents.m | cat; git checkout -q 9873320~1; grep -n vers eegplugin_clean_rawdata.m; for f in clean_rawdata.m clean_asr.m clean_windows.m clean_drifts.m; do echo "=== $f"; find . -name $f | head -1 | xargs grep -a -v '^\s*%' | grep -av '^\s*$'; done; ls . private manopt 2>/dev/null | head -80
```

```
9873320 2021-10-01 issue version 2.5
718fa3c 2021-10-01 move asr_calibrate out of the private folder
71e85c6 2021-07-22 issuing version 2.3
781b427 2021-06-21 Merge branch 'master' of https://github.com/sccn/clean_rawdata
1a1186b 2021-03-17 removed error I did
896adf7 2021-03-17 removed changes because of error with GUI
18c9f6c 2021-03-17 Added rejected channels in output (from clean_artifacts)
a2c17ca 2021-01-15 Update README.md
9873320 2021-10-01 issue version 2.5
71e85c6 2021-07-22 issuing version 2.3
11:% 11/20/2013 ver 0.20 by Christian. Updated signal processing routines to current versions.
18:% the Free Software Foundation; either version 2 of the License, or
19:% (at your option) any later version.
30:function vers = eegplugin_clean_rawdata(fig,try_strings,catch_strings)
32:vers = '2.4';
42:addpath(fullfile(p, 'manopt', 'manopt','solvers', 'trustregions'));
=== clean_rawdata.m
function cleanEEG = clean_rawdata(EEG, arg_flatline, arg_highpass, arg_channel, arg_noisy, arg_burst, arg_window)
disp('The function clean_rawdata has been deprecated and is only kept for backward');
disp('compatibility. Use the clean_artifacts function instead.');
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/crd; ls private; for f in private/asr_calibrate.m private/asr_process.m private/block_geometric_median.m private/geometric_median.m private/fit_eeg_distribution.m clean_channels.m clean_channels_nolocs.m private/design_kaiser.m private/design_fir.m private/filtfilt_fast.m; do echo "=== $f"; [ -f $f ] && grep -a -v '^\s*%' $f | grep -av '^\s*$'; done
```

```
block_geometric_median.m
design_fir.m
design_kaiser.m
filter_fast.m
filtfilt_fast.m
findjobj.m
fit_eeg_distribution.m
geometric_median.m
hlp_handleerror.m
hlp_microcache.m
hlp_split.m
hlp_varargin2struct.m
sphericalSplineInterpolate.m
window_func.m
=== private/asr_calibrate.m
=== private/asr_process.m
=== private/block_geometric_median.m
function y = block_geometric_median(X,blocksize,varargin)
if nargin < 2 || isempty(blocksize)
    blocksize = 1; end
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -a -v '^\s*$' mtrf/mtrf/mTRFattncrossval.m | sed -n 60,420p; cd mtrf; git log --format='%h %ad %s' --date=short v2.1 -1 | cat
```

```
%                                   for multivariate input features
%                       'Tikhonov'  Tikhonov regularization: dampens fast
%                                   oscillatory components of the solution
%                                   but may cause cross-channel leakage for
%                                   multivariate input features
%                       'ols'       ordinary least squares: equivalent to
%                                   setting LAMBDA=0 (no regularization)
%       'type'      A string specifying the type of model to fit:
%                       'multi'     use all lags simultaneously to fit a
%                                   multi-lag model (default)
%                       'single'    use each lag individually to fit
%                                   separate single-lag models
%       'corr'      A string specifying the correlation metric to use:
%                       'Pearson'   Pearson's linear correlation
%                                   coefficient (default): suitable for
%                                   data with a linear relationship
%                       'Spearman'  Spearman's rank correlation
%                                   coefficient: suitable for data with a
%                                   non-linear relationship
%       'error'     A string specifying the error metric to use:
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/mtrf; for f in mTRFtrain mTRFpredict lagGen mTRFpartition mTRFevaluate olscovmat regmat ; do for d in mtrf mtrf/private private; do p=$d/$f.m; if git cat-file -e v2.1:$p 2>/dev/null; then echo "=== $p"; git show v2.1:$p | grep -av '^\s*%' | grep -av '^\s*$'; fi; done; done; git ls-tree -r --name-only v2.1 | head -50; git show v2.1:mtrf/mTRFattncrossval.m | grep -av '^\s*%' | grep -av '^\s*$' | head -330
```

```
=== mtrf/mTRFtrain.m
function model = mTRFtrain(stim,resp,fs,Dir,tmin,tmax,lambda,varargin)
arg = parsevarargin(varargin);
validateparamin(fs,Dir,tmin,tmax,lambda)
if Dir == 1
    x = stim; y = resp;
elseif Dir == -1
    x = resp; y = stim;
    [tmin,tmax] = deal(tmax,tmin);
end
[x,xobs,xvar] = formatcells(x,arg.dim,arg.split);
[y,yobs,yvar] = formatcells(y,arg.dim,arg.split);
if ~isequal(xobs,yobs)
    error(['STIM and RESP arguments must have the same number of '...
        'observations.'])
end
if arg.verbose
    v = verbosemode(1,sum(xobs));
end
tmin = floor(tmin/1e3*fs*Dir);
[... 746 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/crd; for f in clean_artifacts.m asr_calibrate.m asr_process.m private/filter_fast.m private/sphericalSplineInterpolate.m private/window_func.m; do echo "=== $f"; grep -a -v '^\s*%' $f | grep -av '^\s*$'; done | grep -av "disp("; git log --oneline 9693cc7..HEAD -- private/asr_calibrate.m private/asr_process.m clean_asr.m clean_windows.m | cat
```

```
=== clean_artifacts.m
function [EEG,HP,BUR,removed_channels] = clean_artifacts(EEG,varargin)
hlp_varargin2struct(varargin,...
    {'chancorr_crit','ChannelCorrelationCriterion','ChannelCriterion'}, 0.8, ...
    {'line_crit','LineNoiseCriterion'}, 4, ...
    {'burst_crit','BurstCriterion'}, 5, ...
    {'window_crit','WindowCriterion'}, 0.25, ...
    {'highpass_band','Highpass'}, [0.25 0.75], ...
    {'channel_crit_maxbad_time','ChannelCriterionMaxBadTime'}, 0.5, ...
    {'burst_crit_refmaxbadchns','BurstCriterionRefMaxBadChns'}, 0.075, ...
    {'burst_crit_reftolerances','BurstCriterionRefTolerances'}, [-inf 5.5], ...
    {'distance2','Distance'}, 'euclidian', ...
    {'window_crit_tolerances','WindowCriterionTolerances'},[-inf 7], ...
    {'burst_rejection','BurstRejection'},'off', ...
    {'nolocs_channel_crit','NoLocsChannelCriterion'}, 0.45, ...
    {'nolocs_channel_crit_excluded','NoLocsChannelCriterionExcluded'}, 0.1, ...
    {'max_mem','MaxMem'}, 64, ...
    {'flatline_crit','FlatlineCriterion'}, 5);
if ~strcmp(flatline_crit,'off')
    EEG = clean_flatlines(EEG,flatline_crit); 
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/firfilt; for f in pop_firws.m firfilt.m firws.m fir_filterdcpadded.m windows.m; do echo "=== $f"; grep -a -v '^\s*%' $f | grep -av '^\s*$'; done | sed -n '/tmpcom\|=== pop_firws/,$p' | grep -v uilist | tail -230
```

```
Args.ftype = ftypes{get(findobj(gcbf, 'Tag', 'ftypepop'), 'Value')};
    Args.wtype = wtypes{get(findobj(gcbf, 'Tag', 'wtypepop'), 'Value')};
    Args.warg = str2num(get(findobj(gcbf, 'Tag', 'wargedit'), 'String'));
    Args.forder = str2double(get(findobj(gcbf, 'Tag', 'forderedit'), 'String'));
    Args.minphase = get(findobj(gcbf, 'Tag', 'minphase'), 'Value');
    c = parseargs(Args, srate);
    b = firws(c{:});
    if Args.minphase
        b = minphaserceps(b);
        dir = 'onepass-minphase';
    else
        dir = 'onepass-zerophase';
    end
    H = findobj('Tag', 'plotfiltresp', 'type', 'figure');
    if ~isempty(H)
        figure(H);
    else
        H = figure;
        set(H, 'color', [.93 .96 1], 'Tag', 'plotfiltresp');
    end
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in pop_resample pop_epoch eeg_epoch2continuous pop_rmbase eeg_regepochs pop_reref; do curl -s https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions/popfunc/$f.m -o $f.m; wc -l $f.m; done; head -3 pop_resample.m; grep -a -v '^\s*%' pop_resample.m | grep -av '^\s*$' | tail -190
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; which octave conda micromamba; curl -sI https://conda.anaconda.org/conda-forge/linux-64/repodata.json.zst | head -3; curl -s https://raw.githubusercontent.com/widmann/firfilt/master/pop_firwsord.m | grep -av '^\s*%' | tail -50 | head -80; grep -av '^\s*%' eeg_epoch2continuous.m; grep -n -i -A12 'boundar' pop_epoch.m | sed -n 1,90p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > survey.py <<'E'
import json,urllib.request,os,io,sys
import numpy as np, pandas as pd, scipy.io as sio
from concurrent.futures import ThreadPoolExecutor
T=os.environ['TMPDIR']
fs={f['filename']:f for f in json.load(open(T+'/files.json'))}
def get(n): return urllib.request.urlopen(fs[n]['urls'][0]).read()
part=pd.read_csv(io.BytesIO(get('participants.tsv')),sep='\t')
base='{0}/eeg/{0}_task-AttendedSpeakerParadigmcEEGridAttention_'
m=sio.loadmat(io.BytesIO(get(base.format('sub-001')+'eeg.set')),squeeze_me=True,struct_as_record=False)
print(m.keys())
E=m.get('EEG',None)
if E is not None:
    for k in E._fieldnames:
        v=getattr(E,k); print(k, getattr(v,'shape',''), str(v)[:300].replace('\n',' '))
else:
    for k,v in m.items(): print(k,getattr(v,'shape',''),str(v)[:300].replace('\n',' '))
def ev(s):
    e=pd.read_csv(io.BytesIO(get(base.format(s)+'events.tsv')),sep='\t'); j=json.loads(get(base.format(s)+'eeg.json')); return s,e,j
with ThreadPoolExecutor(8) as ex: R=list(ex.map(ev,part.participant_id))
for (s,e,j),(_,p) in zip(R,part.iterrows()):
    st=e.onset[e.value=='StartTrigger'].values; b=e.onset[e.value=='boundary'].values
    n=fs[base.format(s)+'eeg.fdt']['size']/72/500
    inside=[(i+1,round(x-t,1)) for i,t in enumerate(st) for x in b if -5<=x-t<=605]
    beeps=e.onset[e.value=='beep'].values
    print(s,p.orig_study,'nstart',len(st),'sel',p.first_bl,p.second_bl,p.third_bl,'dur',j['RecordingDuration'],round(n,2),'end-last',round(n-st[-1],1),'boundary in epoch',inside,'nbeep',len(beeps),e.value.value_counts().drop(['beep','StartTrigger'],errors='ignore').to_dict(), 'mod',np.round((st*500)%1,3).max())
E
venv/bin/python survey.py
```

```
dict_keys(['__header__', '__version__', '__globals__', 'EEG'])
setname  maj_s07
filename  sub-001_task-AttendedSpeakerParadigmcEEGridAttention_eeg.set
filepath  C:\Users\bjh\Desktop\bjh_cEEGrid_AAD\BIDS\export2BIDS\..\..\BIDS\bjh_cEEGrid_attention\sub-001\eeg
subject (0,) []
group (0,) []
condition (0,) []
session (0,) []
comments (0,) []
nbchan  18
trials  1
pnts  2692960
srate  500
xmin  0
xmax  5385.918
times (2692960,) [      0       2       4 ... 5385914 5385916 5385918]
data  sub-001_task-AttendedSpeakerParadigmcEEGridAttention_eeg.fdt
icaact (0,) []
icawinv (0,) []
icasphere (0,) []
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s2.py <<'E'
exec(open('survey.py').read().split("m=sio.loadmat")[0])
def show(o,ind=0):
    for k in o._fieldnames:
        v=getattr(o,k)
        if hasattr(v,'_fieldnames'): print(' '*ind+k); show(v,ind+2)
        else: print(' '*ind+k, getattr(v,'shape',''), str(v)[:600])
for s in ['sub-001','sub-005','sub-020']:
    E=sio.loadmat(io.BytesIO(get(base.format(s)+'eeg.set')),squeeze_me=True,struct_as_record=False)['EEG']
    print('=====',s); print(E.history[:5000]); show(E.etc); print(E.event[0]._fieldnames)
    ch=E.chanlocs; print([(c.labels,c.X,c.Y,c.Z) for c in ch]) if s=='sub-001' else None
    for e in E.event:
        if e.type in('StartTrigger','boundary','Beep'): print(e.type,e.latency,e.duration,E.pnts)
E
venv/bin/python s2.py
```

```
===== sub-001

EEG.etc.eeglabvers = '2020.0'; % this tracks which version of EEGLAB is being used, you may ignore it
EEG = eeg_checkset( EEG );
desc
  manufacturer  mBrainTrain
  cap
    name  EasyCap
    size  54
    labelscheme  10-20
    filetype  sfp
  channels
    type  EEG
    channel (18,) [<scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b64c80>
 <scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b64b60>
 <scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b64b30>
 <scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b649e0>
 <scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b64890>
 <scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b64740>
 <scipy.io.matlab._mio5_params.mat_struct object at 0x7f46b5b645f0>
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > beep.py <<'E'
exec(open('survey.py').read().split("m=sio.loadmat")[0])
import scipy.signal as ss
ch=[l.split('\t')[0] for l in get(base.format('sub-001')+'channels.tsv').decode().split('\n')[1:19]]
bt=sio.loadmat(io.BytesIO(get('stimuli/beep_time.mat')),squeeze_me=True)['beep_time']
def rng(n,a,b):
    r=urllib.request.Request(fs[n]['urls'][0],headers={'Range':f'bytes={a*72}-{b*72-1}'}); return np.frombuffer(urllib.request.urlopen(r).read(),'<f4').reshape(-1,18)
def one(s):
    e=pd.read_csv(io.BytesIO(get(base.format(s)+'events.tsv')),sep='\t')
    be=np.round(e.onset[e.value=='beep'].values*500).astype(int); B=e.onset[e.value=='Beep'].values[0]
    a=be[0]-1500; X=rng(base.format(s)+'eeg.fdt',a,be[-1]+1500).astype(float)
    X=X-X[:,[ch.index('L04b')]]*.5
    sos=ss.butter(3,[1,20],'band',fs=500,output='sos'); X=ss.sosfiltfilt(sos,X,axis=0)
    ep=np.array([X[b-a-100:b-a+250] for b in be]); ep-=ep[:,50:100].mean(1,keepdims=True)
    ok=np.abs(ep).max((1,2))<100
    dev=(be/500-B-bt)
    return ep[ok].mean(0) if ok.sum()>5 else np.full((350,18),np.nan), ok.sum(), dev.min(),dev.max()
with ThreadPoolExecutor(8) as ex: R=list(ex.map(one,part.participant_id))
print([(r[1],round(r[2]*1e3),round(r[3]*1e3)) for r in R])
Z=np.array([r[0] for r in R]); t=(np.arange(350)-100)*2
for st in ['jaeger2020','holtze2021']:
    G=np.nanmean(Z[part.orig_study==st],0)
    keep=[i for i,c in enumerate(ch) if c not in('L04a','L04b')]
    gfp=G[:,keep].std(1); pk=ss.find_peaks(gfp)[0]; print(st,'GFP peaks ms',[(t[p],round(gfp[p],2)) for p in pk])
    for c in ['L02','L01','R02','R01','L07','R07','L05','L04','R04']:
        x=G[:,ch.index(c)]; w=(t>20)&(t<350); print(c,'min',t[w][x[w].argmin()],round(x[w].min(),2),'max',t[w][x[w].argmax()],round(x[w].max(),2))
E
venv/bin/python beep.py
```

```
[(np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(0), -1, 1), (np.int64(20), -1, 1), (np.int64(0), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1), (np.int64(20), -1, 1)]
jaeger2020 GFP peaks ms [(np.int64(-172), np.float64(0.3)), (np.int64(-126), np.float64(0.23)), (np.int64(-46), np.float64(0.16)), (np.int64(-12), np.float64(0.2)), (np.int64(14), np.float64(0.34)), (np.int64(46), np.float64(0.28)), (np.int64(104), np.float64(1.13)), (np.int64(186), np.float64(0.22)), (np.int64(240), np.float64(0.36)), (np.int64(270), np.float64(0.42)), (np.int64(354), np.float64(0.28)), (np.int64(436), np.float64(0.33)), (np.int64(486), np.float64(0.26))]
L02 min 108 -2.4 max 170 0.33
L01 min 108 -1.5 max 264 0.46
R02 min 106 -2.68 max 22 0.53
R01 min 106 -2.09 max 22 0.26
L07 min 200 -0.58 max 94 0.36
R07 min 44 -0.39 max 266 0.37
L05 min 40 -0.4 max 234 0.29
L04 min 110 -0.97 max 348 0.3
R04 min 106 -1.24 max 22 0.38
holtze2021 GFP peaks ms [(np.int64(-116), np.float64(0.23)), (np.int64(-30), np.float64(0.11)), (np.int64(48), np.float64(0.51)), (np.int64(102), np.float64(0.79)), (np.int64(166), np.float64(0.58)), (np.int64(298), np.float64(0.5)), (np.int64(394), np.float64(0.27)), (np.int64(466), np.float64(0.26))]
L02 min 100 -1.6 max 170 1.01
L01 min 40 -0.98 max 172 0.53
R02 min 108 -1.75 max 166 1.03
R01 min 114 -1.21 max 170 0.31

[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; mkdir -p mm && curl -sL https://micro.mamba.pm/api/micromamba/linux-64/latest | tar xj -C mm bin/micromamba; export MAMBA_ROOT_PREFIX=$TMPDIR/mm/root; ./mm/bin/micromamba create -y -q -n oct -c conda-forge octave 2>&1 | tail -5; ls mm/root/envs/oct/bin | grep octave; date -u
```

**Agent calls Bash**

```bash
sed -n 1,140p tools/entry.py; grep -n "python\b\|PYTHON\|def check\|embed\|error(" tools/entry.py | head -120; ls schemas tools; cat protocol.lock
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -c 16000; ls transcripts | head -3; cat questions/* 2>/dev/null | head -30
```

Result: the fetched text is not kept.

```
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
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 287 more lines not kept]
```

```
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
    "schema_version": {
      "const": 3
    },
    "id": {
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/holtze-2022; cat $TMPDIR/firfilt/firwsord.m | grep -av '^\s*%' | tail -30
cat > entries/holtze-2022/ceegrid.py <<'E'
"""Loading and measures for OPENNEURO:ds004015, the cEEGrid data of Holtze et al. (2022).

The names PREP, ASR, DECODE, ISC and ENTROPY are those of claims/holtze-2022.yaml, whose header gives each
method and the passage of the paper or its code it comes from. "Code" below is the paper's MATLAB code,
https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures at commit 95debb0 (files cited without their
prefix bjh_). The code calls three toolboxes, whose algorithms are written again here in Python from their
sources:

- clean_rawdata 2.4 (https://github.com/sccn/clean_rawdata at commit 718fa3c, the last whose plugin file says
  2.4): clean_drifts, clean_windows, asr_calibrate, asr_process, clean_channels, with the defaults of
  clean_artifacts (reference windows: at most 7.5% of channels above 5.5 SD, no lower limit; 64 MB of memory,
  which sets the block sizes).
- firfilt and pop_resample of EEGLAB 2020.0: windowed sinc filters, applied once and centred, with each block
  padded with its first and last sample. eeg_epoch2continuous puts a boundary between blocks, so filters and
  resampling run within blocks; clean_rawdata ignores boundaries and runs over the concatenated blocks.
- mTRF-Toolbox 2.1 (https://github.com/mickcrosse/mTRF-Toolbox at tag v2.1): mTRFattncrossval, mTRFtrain,
  mTRFpredict. Correlations and errors are computed from covariance matrices, which gives the same numbers.

pmtm is MATLAB's multitaper spectrum with adaptive weights (Thomson 1982; Percival and Walden 1993, 7.4).
"""
import io
import json
import os
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import numba
import numpy as np
import pandas as pd
import scipy.io
from scipy import fft as sfft
from scipy import linalg, signal, special, stats
from scipy.interpolate import PchipInterpolator

DATASET = "ds004015"
VERSION = "1.0.2"          # doi:10.18112/openneuro.ds004015.v1.0.2
PAPER = "holtze-2022"
FS = 500                   # Hz
N_REC = 18                 # channels in the files, float32, interleaved
PRE, POST = 5, 605         # s around the block onset (01_AAD_01)
BLOCK = (PRE + POST) * FS  # samples per block
DELAY_MS = {"jaeger2020": 54, "holtze2021": 70}  # Methods, Preprocessing; used only for reading (b) of D1
STUDIES = {"jaeger2020": "Jaeger", "holtze2021": "Holtze"}


def seed(claim, offset=0):
    """The claim's seed (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + offset


# ---------------------------------------------------------------- reading the snapshot

def _open(url, headers=None, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=120) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise


def list_files(version=VERSION):
    """Every file of a snapshot, by name."""
    query = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
             % (DATASET, version))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as r:
        files = json.load(r)["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def eeg_name(sub, suffix):
    return f"{sub}/eeg/{sub}_task-AttendedSpeakerParadigmcEEGridAttention_{suffix}"


def read(files, name):
    return _open(files[name]["urls"][0])


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read(files, name)), sep="\t")


def read_mat(files, name):
    return scipy.io.loadmat(io.BytesIO(read(files, name)), squeeze_me=True)


def read_samples(files, sub, start, stop):
    """Samples start to stop (0-based) of a recording, as samples by channels, in microvolts."""
    url = files[eeg_name(sub, "eeg.fdt")]["urls"][0]
    raw = _open(url, {"Range": f"bytes={start * N_REC * 4}-{stop * N_REC * 4 - 1}"})
    x = np.frombuffer(raw, "<f4").reshape(-1, N_REC)
    if len(x) != stop - start:
        raise ValueError(f"{sub}: asked for {stop - start} samples, got {len(x)}")
    return x


def load_metadata(files):
    """participants.tsv, the events and channel names of every recording, and the envelopes."""
    people = read_tsv(files, "participants.tsv").set_index("participant_id")
    with ThreadPoolExecutor(8) as pool:
        events = dict(zip(people.index, pool.map(lambda s: read_tsv(files, eeg_name(s, "events.tsv")), people.index)))
        channels = dict(zip(people.index, pool.map(
            lambda s: read_tsv(files, eeg_name(s, "channels.tsv")).name.tolist(), people.index)))
        names = [(a, b) for a in (1, 2) for b in range(1, 6)]
        env = dict(zip(names, pool.map(
            lambda k: read_mat(files, "stimuli/Mirkovic2016_%d_%d.mat" % k)["env_resampled"], names)))
    return people, events, channels, env


def load_blocks(files, sub, onsets, channels):
    """PREP: 16 channels by blocks by samples, linked-mastoid reference (01_AAD_01_select_and_reref)."""
    with ThreadPoolExecutor(3) as pool:
        raw = list(pool.map(lambda o: read_samples(files, sub, o - PRE * FS, o + POST * FS), onsets))
    x = np.stack(raw).astype(float)
    x -= x[:, :FS // 2 + 1].mean(1, keepdims=True)       # -5000 to -4500 ms
    x -= 0.5 * x[:, :, [channels.index("L04b")]]
    keep = [i for i, c in enumerate(channels) if c not in ("L04b", "L04a")]
    return x[:, :, keep].transpose(2, 0, 1), [channels[i] for i in keep]


# ---------------------------------------------------------------- ASR (clean_rawdata 2.4)

def _design_fir(n, f, a, nfft, w):
    grid = PchipInterpolator(np.round(np.asarray(f) * nfft), a)(np.arange(nfft + 1))
    spec = grid * np.exp(-0.5j * n * np.pi * np.arange(nfft + 1) / nfft)
    b = np.fft.ifft(np.concatenate([spec, np.conj(spec[-2:0:-1])])).real
    return b[:n + 1] * w


def _filtfilt_fast(b, x):
    """Zero-phase FIR filter along the last axis, with the ends reflected about their value."""
    w = len(b)
    y = np.concatenate([2 * x[..., :1] - x[..., w:0:-1], x, 2 * x[..., -1:] - x[..., -2:-w - 2:-1]], -1)
    n = y.shape[-1]
    nfft = sfft.next_fast_len(n + w - 1, real=True)
    spec = sfft.rfft(b, nfft)
    for _ in range(2):
        y = sfft.irfft(sfft.rfft(y, nfft) * spec, nfft)[..., :n][..., ::-1]
    return y[..., w:-w]


def clean_drifts(x, band=(0.25, 0.75), atten=80):
    lo, hi = 2 * band[0] / FS, 2 * band[1] / FS
    n = int(np.floor((atten - 7.95) / (2 * np.pi * 2.285 * (hi - lo)) + 0.5)) + 1
    n += 1 - n % 2
    w = np.kaiser(n, 0.1102 * (atten - 8.7))
    nfft = max(512, 2 ** int(np.ceil(np.log2(n - 1))))
    return _filtfilt_fast(_design_fir(n - 1, [0, lo, hi, 1], [0, 0, 1, 1], nfft, w), x)


_BETAS = 1.7 + 0.15 * np.arange(13)


def _round(v):
    return np.floor(np.asarray(v) + 0.5).astype(int)


def fit_eeg_distribution(x, min_clean=0.25, max_dropout=0.1, quants=(0.022, 0.6), step=0.01):
    """Mean and SD of the clean part of a distribution of window amplitudes (truncated generalized Gaussian)."""
    x = np.sort(x)
    n = len(x)
    q = np.array(quants)
    bounds, scale = [], []
    for b in _BETAS:
        bounds.append(np.sign(q - 0.5) * special.gammaincinv(1 / b, np.sign(q - 0.5) * (2 * q - 1)) ** (1 / b))
        scale.append(b / (2 * special.gamma(1 / b)))
    width = q[1] - q[0]
    starts = _round(n * (q[0] + step * np.arange(int(round(max_dropout / step)) + 1)))
    grid = x[np.arange(_round(n * width))[:, None] + starts]
    first = grid[0]
    grid = grid - first
    best = np.inf
    n_width = int(np.floor((width - min_clean * width) / step + 1e-9)) + 1
    for m in _round(n * (width - step * np.arange(n_width))):
        nbins = int(_round(3 * np.log2(1 + m / 2)))
        h = grid[:m] * (nbins / grid[m - 1])
        counts = np.empty((nbins, h.shape[1]))
        for c in range(h.shape[1]):
            edge = np.searchsorted(h[:, c], np.arange(nbins), side="left")
            counts[:, c] = np.diff(np.append(edge, m))
        logq = np.log(counts + 0.01)
        for b, bd, sc in zip(_BETAS, bounds, scale):
            p = np.exp(-np.abs(bd[0] + (np.arange(nbins) + 0.5) / nbins * (bd[1] - bd[0])) ** b) * sc
            p /= p.sum()
            kl = (p[:, None] * (np.log(p)[:, None] - logq)).sum(0) + np.log(m)
            i = int(kl.argmin())
            if kl[i] < best:
                best, beta, bd_opt = kl[i], b, bd
                lo, hi = first[i], first[i] + grid[m - 1, i]
    alpha = (hi - lo) / (bd_opt[1] - bd_opt[0])
    return lo - bd_opt[0] * alpha, np.sqrt(alpha ** 2 * special.gamma(3 / beta) / special.gamma(1 / beta))


def _window_rms(x, n, step):
    offsets = _round(np.arange(1, x.shape[-1] - n + 1e-9, step)) - 1
    total = np.concatenate([np.zeros((len(x), 1)), np.cumsum(x ** 2, 1)], 1)
    return np.sqrt((total[:, offsets + n] - total[:, offsets]) / n), offsets


def clean_window_mask(x, max_bad=0.075, limit=5.5):
    """Samples of the windows used to calibrate ASR (clean_windows)."""
    n = FS
    rms, offsets = _window_rms(x, n, n * (1 - 0.66))
    z = []
    for r in rms:
        mu, sd = fit_eeg_distribution(r)
        z.append((r - mu) / sd)
    z = np.sort(np.array(z), 0)
    mask = np.ones(x.shape[1], bool)
    for o in offsets[z[len(x) - 1 - int(_round(len(x) * max_bad))] > limit]:
        mask[o:o + n] = False
    return mask


# The Yule-Walker spectral weighting for 500 Hz stored in asr_calibrate.m
_YW_B = np.array([2.3133520086975823, -11.9471223009159130, 29.1067166493384340, -43.7550171007238190,
                  44.3385767452216370, -30.9965523846388000, 14.6209883020737190, -4.2743412400311449,
                  0.5982553583777899])
_YW_A = np.array([1.0000000000000000, -4.6893329084452580, 10.5989986701080210, -14.9691518101365230,
                  14.3320358399731820, -9.4924317069169977, 4.2425899618982656, -1.1715600975178280,
                  0.1538048427717476])
_MAXMEM = 64


def _geometric_median(x, tol=1e-5, max_iter=500):
    y = np.median(x, 0)
    for _ in range(max_iter):
        w = 1 / np.sqrt(((x - y) ** 2).sum(1))
        old, y = y, (x * w[:, None]).sum(0) / w.sum()
        if np.linalg.norm(y - old) / np.linalg.norm(y) < tol:
            break
    return y


def asr(x, cutoff=10):
    """Artifact subspace reconstruction of high-pass filtered data (channels by samples).

    Returns the data and the share of samples used for calibration."""
    c, s = x.shape
    mask = clean_window_mask(x)
    ref = x[:, mask]
    # calibration (asr_calibrate)
    sr = ref.shape[1]
    size = max(10, int(np.ceil(c * c * sr * 8 * 3 * 2 / (_MAXMEM * 2 ** 21))))
    y, zi = signal.lfilter(_YW_B, _YW_A, ref, axis=1, zi=np.zeros((c, len(_YW_A) - 1)))
    n_u = len(range(0, sr, size))
    padded = np.concatenate([y, np.repeat(y[:, -1:], n_u * size - sr, 1)], 1).reshape(c, n_u, size)
    u = np.einsum("ink,jnk->nij", padded, padded, optimize=True).reshape(n_u, -1) / size
    m = linalg.sqrtm(_geometric_median(u).reshape(c, c)).real
    _, v = np.linalg.eigh((m + m.T) / 2)
    n = FS // 2
    rms, _ = _window_rms(v.T @ y, n, n * (1 - 0.66))
    limits = np.array([(lambda f: f[0] + cutoff * f[1])(fit_eeg_distribution(r)) for r in rms])
    t = limits[:, None] * v.T
    # processing (asr_process), window 0.5 s, step 0.25 s, at most 66% of dimensions
    p, step = n // 2, int(np.floor(FS * 0.5 / 2))
    max_dims = int(_round(c * 0.66))
    data = np.concatenate([x, 2 * x[:, -1:] - x[:, -2:-p - 2:-1]], 1)
    s = data.shape[1]
    data = np.concatenate([2 * data[:, :1] - data[:, p:0:-1], data], 1)
    splits = int(np.ceil((c * c * s * 64 + c * c * 8 * s / step + c * s * 16 + s * 40)
                         / (_MAXMEM * 1024 * 1024 - c * c * p * 24)))
    f, _ = signal.lfilter(_YW_B, _YW_A, data[:, p:], axis=1, zi=zi)
    f = np.concatenate([np.zeros((c, n)), f], 1)
    keep_low = np.arange(1, c + 1) < c - max_dims
    last_r, last_trivial, first = np.eye(c), True, True
    for i in range(splits):
        a, b = (i * s) // splits, min(s, ((i + 1) * s) // splits)
        length = b - a
        updates = np.minimum(np.arange(step, length + step, step), length)
        if first:
            updates, first = np.concatenate([[1], updates]), False
        covs = np.stack([(lambda w: w @ w.T / n)(f[:, a + k:a + k + n]) for k in updates])
        d_all, v_all = np.linalg.eigh(covs)
        ok = (d_all < ((t @ v_all) ** 2).sum(1)) | keep_low
        last_n = 0
        for j, k in enumerate(updates):
            trivial = ok[j].all()
            r = np.eye(c) if trivial else (m @ np.linalg.pinv(ok[j][:, None] * (v_all[j].T @ m)) @ v_all[j].T)
            if (not trivial or not last_trivial) and k > last_n:
                blend = (1 - np.cos(np.pi * np.arange(1, k - last_n + 1) / (k - last_n))) / 2
                seg = data[:, a + last_n:a + k]
                data[:, a + last_n:a + k] = blend * (r @ seg) + (1 - blend) * (last_r @ seg)
            last_n, last_r, last_trivial = k, r, trivial
    return data[:, p:p + x.shape[1]], mask.mean()


def _spline_weights(src, dest, lam=1e-5, order=4, n_max=500):
    """Spherical spline interpolation from src to dest (3 by points)."""
    src, dest = src / np.linalg.norm(src, axis=0), dest / np.linalg.norm(dest, axis=0)
    n = np.arange(1, n_max + 1)
    coef = np.concatenate([[0], (2 * n + 1) / (n * n + n) ** order / (4 * np.pi)])

    def g(cosines):
        return np.polynomial.legendre.legval(cosines, coef)
    k = src.shape[1]
    system = np.ones((k + 1, k + 1))
    system[:k, :k] = g(src.T @ src) + lam * np.eye(k)
    system[k, k] = 0
    return np.hstack([g(dest.T @ src), np.ones((dest.shape[1], 1))]) @ np.linalg.pinv(system)[:, :k]


def bad_channels(x, positions, rng, min_corr=0.6, noise_limit=100, window=5, max_broken=0.4, samples=50, subset=0.25):
    """clean_channels on high-pass filtered data. Returns the flags and the share of windows below min_corr."""
    c, s = x.shape
    b = _design_fir(100, [0, 90 / FS, 100 / FS, 1], [1, 1, 0, 0], 512,
                    0.54 - 0.46 * np.cos(2 * np.pi * np.arange(101) / 100))
    y = _filtfilt_fast(b, x)

    def mad(v):
        return np.median(np.abs(v - np.median(v, 1, keepdims=True)), 1)
    noise = mad(x - y) / mad(y)
    z = (noise - np.median(noise)) / (np.median(np.abs(noise - np.median(noise))) * 1.4826)
    size = int(_round(subset * c))
    weights = np.zeros((samples, c, c))
    for k in range(samples):
        pick = rng.permutation(c)[:size]
        weights[k][:, pick] = _spline_weights(positions[:, pick], positions)
    n = window * FS
    starts = np.arange(0, s - n, n)
    corr = np.empty((c, len(starts)))
    for i, o in enumerate(starts):
        xx = y[:, o:o + n]
        yy = np.partition(np.tensordot(weights, xx, (2, 0)), samples // 2 - 1, 0)[samples // 2 - 1]
        corr[:, i] = (xx * yy).sum(1) / np.sqrt((xx ** 2).sum(1) * (yy ** 2).sum(1))
    low = (corr < min_corr).sum(1)
    return (low * n > s * max_broken) | (z > noise_limit), low / len(starts)


# ---------------------------------------------------------------- filters and resampling (EEGLAB)

def _sinc(order, cutoff, window, high=False):
    k = np.arange(-order // 2, order // 2 + 1)
    b = np.sinc(cutoff * k) * window
    b /= b.sum()
    if high:
        b = -b
        b[order // 2] += 1
    return b


def firws(x, cutoff, order, high=False, fs=FS):
    """Hann-windowed sinc filter (pop_firws), applied once and centred, along the last axis."""
    b = _sinc(order, cutoff / (fs / 2), np.hanning(order + 1), high)
    pad = [(0, 0)] * (x.ndim - 1) + [(order // 2, order // 2)]
    return signal.oaconvolve(np.pad(x, pad, mode="edge"), b.reshape((1,) * (x.ndim - 1) + (-1,)), "valid", axes=-1)


def resample(x, up, down):
    """pop_resample from 500 Hz: Kaiser anti-aliasing filter, cutoff 0.9 and transition 0.2 of the new Nyquist."""
    nyq = 1 / max(up, down)
    m = int(np.ceil((1 + (-20 * np.log10(0.002) - 8) / (2.285 * 2 * np.pi * (0.2 * nyq / 2))) / 2)) * 2
    b = _sinc(m, 0.9 * nyq, np.kaiser(m + 1, 5))
    n_pad = int(np.ceil(m / 2 / down)) * down
    y = signal.resample_poly(np.pad(x, [(0, 0)] * (x.ndim - 1) + [(n_pad, n_pad)], mode="edge"), up, down, axis=-1,
                             window=b)
    k = n_pad * up // down
    return y[..., k:-k]


# ---------------------------------------------------------------- speech envelope tracking (mTRF-Toolbox 2.1)

FS_AAD = 64
SEG = 60 * FS_AAD
TLAG_MIN = np.arange(-115, 576, 15)
TLAG_MAX = TLAG_MIN + 45
LAMBDAS = 10.0 ** np.arange(-5, 6)
WINDOWS = [(int(np.floor(b / 1e3 * FS_AAD * -1)), int(np.ceil(a / 1e3 * FS_AAD * -1)))
           for a, b in zip(TLAG_MIN, TLAG_MAX)]
LAG0, LAG1 = min(w[0] for w in WINDOWS), max(w[1] for w in WINDOWS)


def aad_filter(x, band=(2, 8)):
    return firws(firws(x, band[1], 100), band[0], 500, high=True)


def aad_prepare(x, delay_ms=0):
    """01_AAD_03: 2 to 8 Hz, one standard deviation, 64 Hz, 0 to 600 s of each block. x: channels, blocks, samples.

    delay_ms moves the block onset later, for reading (b) of D1."""
    y = aad_filter(x)
    y /= y.std(ddof=1)
    k = int(round(delay_ms / 1e3 * FS))
    if k:   # the resampled grid starts at the shifted onset
        y = np.concatenate([y[..., k:], np.repeat(y[..., -1:], k, -1)], -1)
    y = resample(y, 16, 125)
    a = PRE * FS_AAD
    return y[..., a:a + 600 * FS_AAD].reshape(len(x), -1, SEG).astype(np.float32)   # channels, segments, samples


def select_envelopes(env, attended, blocks):
    """Attended and ignored envelopes as segments by samples. Stream 1 is the left one (01_AAD_05)."""
    att, ign = (1, 2) if attended == "left" else (2, 1)
    return tuple(np.concatenate([env[k, b][:600 * FS_AAD] for b in blocks]).reshape(-1, SEG) for k in (att, ign))


def _regmat(n):
    m = np.eye(n) - 0.5 * (np.eye(n, k=1) + np.eye(n, k=-1))
    m[1, 1] = m[-1, -1] = 0.5
    m[0, 0] = m[0, 1] = m[1, 0] = 0
    return m * FS_AAD


def segment_covariances(x, att, ign):
    """Per time lag window: covariances of the lagged data with itself and with both envelopes, per segment.

    x: channels, segments, samples. The second set leaves out the zero-padded rows (mTRFpredict, zeropad 0)."""
    c, n_seg, n = x.shape
    n_lag = LAG1 - LAG0 + 1
    full = np.zeros((n_seg, 1 + c * n_lag, 1 + c * n_lag))
    fxy = np.zeros((2, n_seg, 1 + c * n_lag))
    lagged = np.zeros((n_seg, n, 1 + c * n_lag))
    for s in range(n_seg):
        m = lagged[s]
        m[:, 0] = 1
        for i, lag in enumerate(range(LAG0, LAG1 + 1)):
            cols = slice(1 + c * i, 1 + c * (i + 1))
            if lag < 0:
                m[:lag, cols] = x[:, s, -lag:].T
            elif lag > 0:
                m[lag:, cols] = x[:, s, :-lag].T
            else:
                m[:, cols] = x[:, s].T
        full[s] = m.T @ m
        fxy[0, s], fxy[1, s] = m.T @ att[s], m.T @ ign[s]
    out = []
    for lo, hi in WINDOWS:
        idx = np.concatenate([[0], np.arange(1 + c * (lo - LAG0), 1 + c * (hi + 1 - LAG0))])
        cxx, cxy = full[:, idx[:, None], idx], fxy[:, :, idx]
        a, b = max(0, hi), n + min(0, lo)
        drop = np.r_[0:a, b:n]
        md = lagged[:, drop][:, :, idx]
        env = np.stack([att, ign])
        ctxx = cxx - np.einsum("sti,stj->sij", md, md)
        ctxy = cxy - np.einsum("sti,est->esi", md, env[:, :, drop])
        part = env[:, :, a:b]
        out.append(dict(cxx=cxx, cxy=cxy, n=n, sy=env.sum(2), syy=(env ** 2).sum(2),
                        t_cxx=ctxx, t_cxy=ctxy, t_n=b - a, t_sy=part.sum(2), t_syy=(part ** 2).sum(2)))
    return out


@numba.njit(cache=False, fastmath=False)
def _solve(a, b, reg, lams):
    """(a + lam * reg) w = b for every lam, by Cholesky, the lams side by side. Returns lams by n, and success."""
    n, k = len(b), len(lams)
    f = np.empty((n, n, k))
    w = np.empty((n, k))
    for i in range(n):
        for j in range(i + 1):
            for q in range(k):
                f[i, j, q] = a[i, j] + lams[q] * reg[i, j]
    ok = True
    for j in range(n):
        for q in range(k):
            d = f[j, j, q]
            if not d > 0:
                ok = False
                d = np.nan
            f[j, j, q] = 1 / np.sqrt(d)
        for i in range(j + 1, n):
            for q in range(k):
                f[i, j, q] *= f[j, j, q]
        for i in range(j + 1, n):
            for m in range(j + 1, i + 1):
                for q in range(k):
                    f[i, m, q] -= f[i, j, q] * f[m, j, q]
    for i in range(n):
        for q in range(k):
            w[i, q] = b[i]
        for j in range(i):
            for q in range(k):
                w[i, q] -= f[i, j, q] * w[j, q]
        for q in range(k):
            w[i, q] *= f[i, i, q]
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            for q in range(k):
                w[i, q] -= f[j, i, q] * w[j, q]
        for q in range(k):
            w[i, q] *= f[i, i, q]
    return w, ok


@numba.njit(cache=False)
def _score(w, cxx, cxy, n, sy, syy):
    """Correlation of the prediction with both envelopes, and the error against the attended one, per lam."""
    p, k = w.shape
    cw = np.zeros((p, k))
    for i in range(p):
        for j in range(p):
            for q in range(k):
                cw[i, q] += cxx[i, j] * w[j, q]
    r = np.empty((2, k))
    err = np.empty(k)
    for q in range(k):
        pp = 0.0
        for i in range(p):
            pp += w[i, q] * cw[i, q]
        for e in range(2):
            py = 0.0
            for i in range(p):
                py += w[i, q] * cxy[e, i]
            r[e, q] = (py - cw[0, q] * sy[e] / n) / np.sqrt((pp - cw[0, q] ** 2 / n) * (syy[e] - sy[e] ** 2 / n))
            if e == 0:
                err[q] = (syy[0] - 2 * py + pp) / n
    return r, err


@numba.njit(cache=False)
def _crossval(train, cxx, cxy, n, sy, syy, reg, lams):
    """Leave one out over the segments in train. Returns correlations and errors, segments by lams."""
    p, k, m = cxx.shape[1], len(lams), len(train)
    tot, toty = np.zeros((p, p)), np.zeros(p)
    for s in train:
        tot += cxx[s]
        toty += cxy[0, s]
    r, err = np.empty((2, m, k)), np.empty((m, k))
    good = True
    for i in range(m):
        s = train[i]
        w, ok = _solve(tot - cxx[s], toty - cxy[0, s], reg, lams)
        good &= ok
        r[:, i], err[i] = _score(w, cxx[s], cxy[:, s], n, sy[:, s], syy[:, s])
    w, ok = _solve(tot, toty, reg, lams)
    return r, err, w, good and ok


def crossval(covs):
    """DECODE with standard cross-validation: correlations (2, windows, lambdas, segments) and errors."""
    n_seg = len(covs[0]["cxx"])
    r = np.empty((2, len(WINDOWS), len(LAMBDAS), n_seg))
    err = np.empty(r.shape[1:])
    for t, v in enumerate(covs):
        rr, ee, _, ok = _crossval(np.arange(n_seg), np.ascontiguousarray(v["cxx"]), np.ascontiguousarray(v["cxy"]),
                                  v["n"], v["sy"], v["syy"], _regmat(v["cxx"].shape[1]), LAMBDAS)
        if not ok:
            raise ValueError("a training covariance was not positive definite")
        r[:, t], err[t] = rr.transpose(0, 2, 1), ee.T
    return r, err


@numba.njit(cache=False)
def _nested_window(draws, cxx, cxy, n, sy, syy, txx, txy, tn, tsy, tsyy, reg, lams):
    n_rep, n_seg, k = len(draws), len(cxx), len(lams)
    n_test = draws.shape[1]
    hits = np.zeros((n_rep, k), np.int64)
    test_hits = np.zeros((n_rep, k), np.int64)
    errs = np.empty((n_rep, n_seg - n_test, k))
    good = True
    for d in range(n_rep):
        held = np.zeros(n_seg, np.bool_)
        for s in draws[d]:
            held[s] = True
        train = np.flatnonzero(~held)
        r, err, w, ok = _crossval(train, cxx, cxy, n, sy, syy, reg, lams)
        good &= ok
        errs[d] = err
        for q in range(k):
            for i in range(len(train)):
                hits[d, q] += r[0, i, q] > r[1, i, q]
        for s in draws[d]:
            rt, _ = _score(w, txx[s], txy[:, s], tn, tsy[:, s], tsyy[:, s])
            for q in range(k):
                test_hits[d, q] += rt[0, q] > rt[1, q]
    return hits, test_hits, errs, good


def nested(covs, draws):
    """01_AAD_06_backward_mTRF_val_test_sep for one participant. draws: repeats by held-out segments.

    Returns, repeats by windows by lambdas: segments right in the inner cross-validation, held-out segments right
    after training on all others, the mean inner error, and the error of the segment the code's index takes."""
    n_rep = len(draws)
    shape = (n_rep, len(WINDOWS), len(LAMBDAS))
    hits, test, err, first = np.zeros(shape, int), np.zeros(shape, int), np.zeros(shape), np.zeros(shape)
    for t, v in enumerate(covs):
        h, th, e, ok = _nested_window(draws, np.ascontiguousarray(v["cxx"]), np.ascontiguousarray(v["cxy"]), v["n"],
                                      v["sy"], v["syy"], np.ascontiguousarray(v["t_cxx"]),
                                      np.ascontiguousarray(v["t_cxy"]), v["t_n"], v["t_sy"], v["t_syy"],
                                      _regmat(v["cxx"].shape[1]), LAMBDAS)
        if not ok:
            raise ValueError("a training covariance was not positive definite")
        hits[:, t], test[:, t], err[:, t] = h, th, e.mean(1)
        n_in = e.shape[1]        # err.att(s,t,l,n) with a missing index: segment n of repeat 1, then of repeat 2 ...
        first[:, t] = np.stack([e[d // n_in, d % n_in] for d in range(n_rep)])
    return hits, test, err, first


def group_choice(hits):
    """Window and lambda with the most segments right over participants; ties: smallest lambda, earliest window."""
    total = hits.sum(0) if hits.ndim == 3 else hits
    lam, win = np.unravel_index(total.T.argmax(), total.T.shape)
    return int(win), int(lam)


def individual_choice(hits, err):
    """The participant's window and lambda with the most segments right; ties: lowest prediction error."""
    masked = np.where(hits == hits.max(), err, np.inf)
    lam, win = np.unravel_index(masked.T.argmin(), masked.T.shape)
    return int(win), int(lam)


def adjusted_wald(n, alpha=0.05):
    """The chance level check_classifier.m draws in Figure 2."""
    p = (n / 2 + 2) / (n + 4)
    return p + stats.norm.ppf(1 - alpha) * np.sqrt(p * (1 - p) / (n + 4))


def signed_rank(a, b):
    """Wilcoxon signed rank test of b against a, normal approximation with tie correction (MATLAB signrank).

    Zero differences are left out. MATLAB corrects for continuity; z is positive when b is larger."""
    d = np.round(np.asarray(b, float) - np.asarray(a, float), 9)
    d = d[d != 0]
    n = len(d)
    ranks = stats.rankdata(np.abs(d))
    w = ranks[d > 0].sum()
    _, counts = np.unique(np.abs(d), return_counts=True)
    sd = np.sqrt((n * (n + 1) * (2 * n + 1) - ((counts ** 3 - counts).sum() / 2)) / 24)
    diff = w - n * (n + 1) / 4
    z = (diff - 0.5 * np.sign(diff)) / sd
    return z, 2 * stats.norm.sf(abs(z)), n


# ---------------------------------------------------------------- effect of ASR on power (Supplementary Figure 1)

def power_change(raw, clean, bands=((2, 8), (8, 12))):
    """dB change of FFT power per 1 s segment, 0 to 600 s of each block (01_AAD_02_comp_raw_and_clean).

    The code cuts 0 to 600 s first and then filters, 2 to 8 Hz. For the 8 to 12 Hz variant the filter edges move
    with the band."""
    out = {}
    for lo, hi in bands:
        power = []
        for x in (raw, clean):
            y = aad_filter(x[..., PRE * FS:(PRE + 600) * FS], (lo, hi))
            y = y.reshape(*y.shape[:2], 600, FS)
            spec = np.abs(np.fft.rfft(y, axis=-1)[..., lo:hi + 1]) ** 2
            power.append(spec.mean(0).sum(-1).ravel())
        out[f"{lo}-{hi} Hz"] = 10 * np.log10(power[1] / power[0])
    return out


# ---------------------------------------------------------------- intersubject correlation

FS_ISC = 250
GAMMA = 0.4      # 00_0_main_cEEGrid


def isc_prepare(x, methods_order=True):
    """1 to 40 Hz at 250 Hz, 0 to 600 s. Methods: low-pass, high-pass, down-sample; code: high-pass last."""
    y = firws(x, 40, 100)
    if methods_order:
        y = resample(firws(y, 1, 500, high=True), 1, 2)
    else:
        y = firws(resample(y, 1, 2), 1, 500, high=True, fs=FS_ISC)
    return y[:, PRE * FS_ISC:(PRE + 600) * FS_ISC].astype(np.float32)


def isc_covariance(data, shifts=None):
    """Covariance between all channels of all participants, as participants, channels, participants, channels.

    data: participants, channels, samples. shifts: circular shift of each participant, in samples."""
    n, c, s = data.shape
    x = np.empty((n * c, s), np.float32)
    for i in range(n):
        k = 0 if shifts is None else int(shifts[i]) % s
        block = x[i * c:(i + 1) * c]
        block[:, k:], block[:, :k] = data[i][:, :s - k], data[i][:, s - k:]
    x -= x.mean(1, keepdims=True)
    return (x @ x.T).astype(float).reshape(n, c, n, c) / (s - 1)


def _within_between(r, who):
    sub = r[np.ix_(who, range(r.shape[1]), who, range(r.shape[1]))]
    n = len(who)
    rw = np.einsum("iaib->ab", sub) / n
    rb = (sub.sum((0, 2)) - n * rw) / (n * (n - 1))
    return rw, rb


def projection(r, who):
    """Correlated components of the participants in who, strongest first, and their unshrunk Rw."""
    rw, rb = _within_between(r, np.asarray(who))
    shrunk = (1 - GAMMA) * rw + GAMMA * np.trace(rw) / len(rw) * np.eye(len(rw))
    _, w = linalg.eigh((rb + rb.T) / 2, shrunk)
    return w[:, ::-1], rw


def isc_scores(r, subj, refs, w):
    """ISC of one participant with those in refs, per component."""
    refs = [j for j in refs if j != subj]
    rw = sum(r[subj, :, subj] + r[j, :, j] for j in refs)
    rb = sum(r[subj, :, j] + r[j, :, subj] for j in refs)
    return np.einsum("ik,ij,jk->k", w, rb, w) / np.einsum("ik,ij,jk->k", w, rw, w)


def isc_same_other(r, side):
    """ISC with participants attending to the same and to the other story: 2, participants, components."""
    n = len(side)
    out = np.empty((2, n, r.shape[1]))
    for s in range(n):
        w, _ = projection(r, [j for j in range(n) if j != s])
        out[0, s] = isc_scores(r, s, np.flatnonzero(side == side[s]), w)
        out[1, s] = isc_scores(r, s, np.flatnonzero(side != side[s]), w)
    return out


def isc_by_story(r, side, story):
    """ISC of every participant with those attending to one story, projection from those participants."""
    group = np.flatnonzero(side == story)
    return np.array([isc_scores(r, s, group, projection(r, [j for j in group if j != s])[0]) for s in range(len(side))])


def patterns(r, who):
    """Spatial patterns A = Rw W (W' Rw W)^-1 (02_ISC_04_fmodel)."""
    w, rw = projection(r, who)
    return rw @ w @ np.linalg.inv(w.T @ rw @ w)


def auc(scores, positive):
    ranks = stats.rankdata(scores)
    n1, n0 = positive.sum(), (~positive).sum()
    return (ranks[positive].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


# ---------------------------------------------------------------- spectral entropy

_NFFT = 2 * FS
_N = 60 * FS
_TAPERS, _RATIOS = signal.windows.dpss(_N, 4, 7, return_ratios=True)


def pmtm(x):
    """MATLAB pmtm(x, 4, 1000, 500): 7 tapers, adaptive weights, at 0.5 Hz steps. x: channels by 60 s of samples."""
    spec = np.empty((7, len(x), _NFFT))
    for k, taper in enumerate(_TAPERS):      # a transform shorter than the data: every 30th bin of the full one
        half = np.abs(sfft.rfft(x * taper, axis=1)[:, ::_N // _NFFT]) ** 2
        spec[k] = np.concatenate([half, half[:, -2:0:-1]], 1)
    out = np.empty((len(x), _NFFT))
    v = _RATIOS[:, None]
    for c in range(len(x)):
        sk = spec[:, c]
        power = (x[c] ** 2).sum() / _N
        s, s1 = (sk[0] + sk[1]) / 2, np.zeros(_NFFT)
        while np.abs(s - s1).sum() / _NFFT > 0.0005 * power / _NFFT:
            wk = (s / (s * v + power * (1 - v))) ** 2 * v
            s1, s = s, (wk * sk).sum(0) / wk.sum(0)
        out[c] = s
    return out[:, :_NFFT // 2 + 1]


def entropy_prepare(x):
    """03_SpE_03: 1 to 40 Hz, 0 to 600 s of each block, as channels, segments of 60 s, samples."""
    y = firws(firws(x, 40, 100), 1, 776, high=True)
    return y[..., PRE * FS:(PRE + 600) * FS].reshape(len(x), -1, _N)


def spectral_entropy(x):
    """Normalized spectrum, 8 to 32 Hz in 0.5 Hz steps (channels, segments, 49), and its entropy."""
    spec = np.stack([pmtm(x[:, s])[:, 16:65] for s in range(x.shape[1])], 1)
    p = spec / spec.sum(-1, keepdims=True)
    return p, (p * np.log(1 / p)).sum(-1) / np.log(p.shape[-1])


def cap_threads():
    """One linear-algebra thread per process, for the parallel parts (set before numpy starts)."""
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
E
date -u
```

```
winTypeArray = {'rectangular', 'hann', 'hamming', 'blackman', 'kaiser'};
winDfArray = [0.9 3.1 3.3 5.5];
winDevArray = [0.089 0.0063 0.0022 0.0002];

if nargin < 3 || isempty(fs) || isempty(df) || isempty(wintype)
    error('Not enough input arguments.')
end

wintype = find(strcmp(wintype, winTypeArray));
if isempty(wintype)
    error('Unknown window type.')
end

df = df / fs; % Normalize transition band width

if wintype == 5 % Kaiser window
    if nargin < 4 || isempty(dev)
        error('Not enough input arguments.')
    end
    devdb = -20 * log10(dev);
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q --python 3.13 v13 && uv pip install -q --python v13/bin/python numpy scipy pandas matplotlib numba nbformat threadpoolctl ipykernel nbconvert pyyaml jsonschema; v13/bin/python -c "import numpy,scipy,numba;print(numpy.__version__,scipy.__version__,numba.__version__)"
```

```
2.5.5 1.18.1 0.68.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/holtze-2022 && python3 - <<'E'
s=open('ceegrid.py').read()
s=s.replace('''    Zero differences are left out. MATLAB corrects for continuity; z is positive when b is larger."""''','''    Zero differences are left out, and there is no continuity correction. z is positive when b is larger."""''')
s=s.replace('''    diff = w - n * (n + 1) / 4
    z = (diff - 0.5 * np.sign(diff)) / sd
''','''    z = (w - n * (n + 1) / 4) / sd
''')
s=s.replace('''    The code cuts 0 to 600 s first and then filters, 2 to 8 Hz.''','''    The code cuts 0 to 600 s, joins the blocks and removes the boundaries, and then filters 2 to 8 Hz.''')
s=s.replace('''            y = aad_filter(x[..., PRE * FS:(PRE + 600) * FS], (lo, hi))
            y = y.reshape(*y.shape[:2], 600, FS)''','''            y = aad_filter(x[..., PRE * FS:(PRE + 600) * FS].reshape(len(x), -1), (lo, hi)).reshape(len(x), -1, FS)''')
open('ceegrid.py','w').write(s)
E
cd $TMPDIR; cat > t1.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import ceegrid as c, numpy as np, scipy.io as sio
T=os.environ['TMPDIR']
t=time.time(); files=c.list_files(); people,events,channels,env=c.load_metadata(files); print('meta',time.time()-t)
sub='sub-020'; e=events[sub]; on=np.round(e.onset[e.value=='StartTrigger'].values*c.FS).astype(int)
t=time.time(); x,ch=c.load_blocks(files,sub,on[:1],channels[sub]); print('load1',time.time()-t,x.shape,ch)
x=x[:,0]
el=c.read_tsv(files,c.eeg_name(sub,'electrodes.tsv')).set_index('name').loc[ch]
t=time.time(); d=c.clean_drifts(x); print('drifts',time.time()-t)
m=c.clean_window_mask(d); y,frac=c.asr(d,10); print('asr',time.time()-t,frac)
bad,low=c.bad_channels(d,el[['x','y','z']].values.T,np.random.default_rng(0)); print('bad',time.time()-t,bad.sum(),low.round(2))
sio.savemat(T+'/in.mat',dict(x=x,d=d,m=m,y=y,pos=el[['x','y','z']].values.T))
print(np.abs(y-d).max(), (np.abs(y-d).max(0)>1e-6).mean())
E
cat > t1.m <<'E'
T=getenv('TMPDIR'); addpath([T '/crd']); addpath([T '/crd/private']); load([T '/in.mat']);
s.data=x; s.srate=500; s.nbchan=16; s.pnts=size(x,2); s.xmin=0; s.etc=struct(); s.chanlocs=struct('X',num2cell(pos(1,:)),'Y',num2cell(pos(2,:)),'Z',num2cell(pos(3,:)));
s.event=[];s.urevent=[];s.epoch=[];s.icaact=[];s.reject=[];s.stats=[];s.specdata=[];s.specicaact=[];
tic; dd=clean_drifts(s,[0.25 0.75]); toc
printf('drift maxdiff %g of sd %g\n', max(abs(dd.data(:)-d(:))), std(d(:)));
[w,mask]=clean_windows(dd,0.075,[-inf 5.5],1); printf('mask diff %d keep %g\n', nnz(mask(:)~=(m(:)>0)), mean(mask));
tic; yy=clean_asr(dd,10,[],[],[],0.075,[-inf 5.5],[],[],false,64); toc
printf('asr maxdiff %g; changed-by max %g; rel rms %g; corr of change %g\n', max(abs(yy.data(:)-y(:))), max(abs(y(:)-d(:))), norm(yy.data(:)-y(:))/norm(y(:)-d(:)), corr(yy.data(:)-dd.data(:),y(:)-d(:)));
E
cp -r crd crd_oct 2>/dev/null; date -u; v13/bin/python t1.py $OLDPWD/entries/holtze-2022 2>&1 | tail -20 || true; pwd
```

```
Sat Dec 26 11:53:00 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 2, in <module>
    import ceegrid as c, numpy as np, scipy.io as sio
ModuleNotFoundError: No module named 'ceegrid'
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Bash**

```bash
export R=$PWD; cd $TMPDIR; export PYTHONDONTWRITEBYTECODE=1; time v13/bin/python t1.py $R/entries/holtze-2022 2>&1 | tail -20 && timeout 240 mm/root/envs/oct/bin/octave-cli --no-gui -q t1.m 2>&1 | tail -25
```

```
meta 3.5123260021209717
load1 1.2121937274932861 (16, 1, 305000) ['R08', 'R07', 'R06', 'R05', 'R04', 'R03', 'R02', 'R01', 'L08', 'L07', 'L06', 'L05', 'L04', 'L03', 'L02', 'L01']
drifts 0.18422508239746094
asr 1.1406595706939697 0.4355737704918033
bad 2.807692289352417 0 [0.   0.   0.04 0.02 0.   0.   0.01 0.   0.   0.02 0.04 0.35 0.   0.
 0.   0.01]
93519.88074288193 0.3328295081967213

real	0m10.601s
user	0m10.368s
sys	0m0.481s
error: XDG_RUNTIME_DIR is invalid or not set in the environment.
error: 'interp1' undefined near line 47, column 5
error: called from
    design_fir at line 47 column 1
    clean_drifts at line 46 column 1
    t1 at line 4 column 6
error: ignoring const execution_exception& while preparing to exit
error: ignoring const execution_exception& while preparing to exit
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; export MAMBA_ROOT_PREFIX=$TMPDIR/mm/root XDG_RUNTIME_DIR=$TMPDIR; timeout 300 mm/bin/micromamba run -n oct octave-cli --no-gui -q t1.m 2>&1 | grep -v "^Apparently\|XDG" | tail -25
```

```
octave: disabling GUI features
Elapsed time is 0.84177 seconds.
drift maxdiff 1.01863e-10 of sd 42.9108
Determining time window rejection thresholds...done.
Keeping 43.6% (266 seconds) of the data.
warning: Falling back to a basic substitute and dropping signal meta-data.
warning: called from
    clean_windows at line 146 column 5
    t1 at line 6 column 2

mask diff 0 keep 0.435574
Finding a clean section of the data...
Determining time window rejection thresholds...done.
Keeping 43.6% (266 seconds) of the data.
warning: Falling back to a basic substitute and dropping signal meta-data.
warning: called from
    clean_windows at line 146 column 5
    clean_asr at line 146 column 9
    t1 at line 7 column 6

[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $R/entries/holtze-2022 && python3 - <<'E'
s=open('ceegrid.py').read()
i=s.index("def cap_threads()")
s=s[:i]+'''# ---------------------------------------------------------------- one participant, for a pool of processes

def block_onsets(events):
    """Sample (0-based) of each StartTrigger."""
    return np.round(events.onset[events.value == "StartTrigger"].values * FS).astype(int)


def process(job):
    """Everything that needs a participant's recording, from one pass over the three selected blocks."""
    files, sub, person, events, channels, seeds = job
    with threadpool_limits(1):
        blocks = [int(person.first_bl), int(person.second_bl), int(person.third_bl)]
        raw, names = load_blocks(files, sub, block_onsets(events)[np.array(blocks) - 1], channels)
        out = {"sub": sub, "blocks": blocks, "channels": names, "sd_raw": raw.std((1, 2)),
               "max_abs": np.abs(raw).max((1, 2)), "flat": (np.diff(raw, axis=-1) == 0).mean((1, 2))}
        shift = DELAY_MS[person.orig_study]
        out["aad_raw"] = {0: aad_prepare(raw), 1: aad_prepare(raw, shift)}
        drift = clean_drifts(raw.reshape(16, -1))
        clean, out["calibration"] = asr(drift)
        out["changed"] = (np.abs(clean - drift).max(0) > 1e-6).mean()
        clean = clean.reshape(raw.shape)
        out["aad_asr"] = {0: aad_prepare(clean), 1: aad_prepare(clean, shift)}
        out["power"] = power_change(raw, clean)
        out["p"], out["entropy"] = spectral_entropy(entropy_prepare(clean))
        xyz = read_tsv(files, eeg_name(sub, "electrodes.tsv")).set_index("name").loc[names, ["x", "y", "z"]].values.T
        found = [bad_channels(drift, xyz, np.random.default_rng(s)) for s in seeds]
        out["bad"], out["low"] = np.array([f[0] for f in found]), np.array([f[1] for f in found])
        first, out["calibration_first"] = asr(clean_drifts(raw[:, 0]))
        out["isc"], out["isc_code"] = isc_prepare(first), isc_prepare(first, methods_order=False)
    return out


def decode(job):
    """Decoding for one participant. data: channels, segments, samples. draws: sets of held-out segments, or None."""
    data, att, ign, draws = job
    with threadpool_limits(1):
        covs = segment_covariances(data.astype(float), att, ign)
        r, err = crossval(covs)
        out = {"r": r, "err": err, "hits": (r[0] > r[1]).sum(-1), "mse": err.mean(-1)}
        if draws is not None:
            out["nested"] = [nested(covs, d) for d in draws]
    return out


def run_pool(func, jobs, workers=4):
    """Map over processes, in order."""
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(func, jobs))
'''
s=s.replace("import os\nimport urllib","import multiprocessing\nimport urllib").replace("import ThreadPoolExecutor\n","import ProcessPoolExecutor, ThreadPoolExecutor\n",1).replace("from scipy.interpolate import PchipInterpolator\n","from scipy.interpolate import PchipInterpolator\nfrom threadpoolctl import threadpool_limits\n")
open('ceegrid.py','w').write(s)
E
cd $TMPDIR; cat > run1.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np, resource
T=os.environ['TMPDIR']
files=c.list_files(); people,events,channels,env=c.load_metadata(files)
seeds=[c.seed('fig4b-entropy-decreases',k) for k in (0,1000,2000,3000,4000)]
sel=sys.argv[1:] or list(people.index)
jobs=[(files,s,people.loc[s],events[s],channels[s],seeds) for s in sel]
t=time.time()
out=c.run_pool(c.process,jobs) if len(sel)>1 else [c.process(jobs[0])]
print('time',time.time()-t,'maxrss',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump((people,env,out),open(T+('/proc.pkl' if len(sel)>1 else '/one.pkl'),'wb'))
for o in out: print(o['sub'],'calib %.2f %.2f changed %.2f'%(o['calibration'],o['calibration_first'],o['changed']),'sd %.0f-%.0f max %.0f flat %.3f'%(o['sd_raw'].min(),o['sd_raw'].max(),o['max_abs'].max(),o['flat'].max()),'bad',[ [o['channels'][i] for i in np.flatnonzero(b)] for b in o['bad']],'low max',o['low'].max(1).round(2),'sec low',np.sort(o['low'].mean(0))[-2].round(2))
E
date -u; v13/bin/python run1.py sub-020; date -u
```

```
/bin/bash: line 1: cd: /entries/holtze-2022: No such file or directory
Sat Dec 26 11:53:48 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/run1.py", line 1, in <module>
    import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
                                                 ~~~~~~~~~~^^^^^
  File "<frozen os>", line 717, in __getitem__
KeyError: 'R'
Sat Dec 26 11:53:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/holtze-2022/ceegrid.py'
s=open(p).read()
i=s.index("def cap_threads()")
s=s[:i]+'''# ---------------------------------------------------------------- one participant, for a pool of processes

def block_onsets(events):
    """Sample (0-based) of each StartTrigger."""
    return np.round(events.onset[events.value == "StartTrigger"].values * FS).astype(int)


def process(job):
    """Everything that needs a participant's recording, from one pass over the three selected blocks."""
    files, sub, person, events, channels, seeds = job
    with threadpool_limits(1):
        blocks = [int(person.first_bl), int(person.second_bl), int(person.third_bl)]
        raw, names = load_blocks(files, sub, block_onsets(events)[np.array(blocks) - 1], channels)
        out = {"sub": sub, "blocks": blocks, "channels": names, "sd_raw": raw.std((1, 2)),
               "max_abs": np.abs(raw).max((1, 2)), "flat": (np.diff(raw, axis=-1) == 0).mean((1, 2))}
        shift = DELAY_MS[person.orig_study]
        out["aad_raw"] = {0: aad_prepare(raw), 1: aad_prepare(raw, shift)}
        drift = clean_drifts(raw.reshape(16, -1))
        clean, out["calibration"] = asr(drift)
        out["changed"] = (np.abs(clean - drift).max(0) > 1e-6).mean()
        clean = clean.reshape(raw.shape)
        out["aad_asr"] = {0: aad_prepare(clean), 1: aad_prepare(clean, shift)}
        out["power"] = power_change(raw, clean)
        out["p"], out["entropy"] = spectral_entropy(entropy_prepare(clean))
        xyz = read_tsv(files, eeg_name(sub, "electrodes.tsv")).set_index("name").loc[names, ["x", "y", "z"]].values.T
        found = [bad_channels(drift, xyz, np.random.default_rng(s)) for s in seeds]
        out["bad"], out["low"] = np.array([f[0] for f in found]), np.array([f[1] for f in found])
        first, out["calibration_first"] = asr(clean_drifts(raw[:, 0]))
        out["isc"], out["isc_code"] = isc_prepare(first), isc_prepare(first, methods_order=False)
    return out


def decode(job):
    """Decoding for one participant. data: channels, segments, samples. draws: sets of held-out segments, or None."""
    data, att, ign, draws = job
    with threadpool_limits(1):
        covs = segment_covariances(data.astype(float), att, ign)
        r, err = crossval(covs)
        out = {"r": r, "err": err, "hits": (r[0] > r[1]).sum(-1), "mse": err.mean(-1)}
        if draws is not None:
            out["nested"] = [nested(covs, d) for d in draws]
    return out


def run_pool(func, jobs, workers=4):
    """Map over processes, in order."""
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(func, jobs))
'''
s=s.replace("import os\nimport urllib","import multiprocessing\nimport urllib").replace("import ThreadPoolExecutor\n","import ProcessPoolExecutor, ThreadPoolExecutor\n",1).replace("from scipy.interpolate import PchipInterpolator\n","from scipy.interpolate import PchipInterpolator\nfrom threadpoolctl import threadpool_limits\n")
open(p,'w').write(s)
E
cat > $TMPDIR/env.sh <<E
export R=$PWD PYTHONDONTWRITEBYTECODE=1 MAMBA_ROOT_PREFIX=$TMPDIR/mm/root XDG_RUNTIME_DIR=$TMPDIR
E
. $TMPDIR/env.sh; date -u; time $TMPDIR/v13/bin/python $TMPDIR/run1.py sub-020; date -u
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cd $TMPDIR; ls crd/private/hlp_varargin2struct.m; cat > mt.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np, scipy.io as sio
T=os.environ['TMPDIR']; people,env,out=pickle.load(open(T+'/one.pkl','rb')); o=out[0]
p=people.loc[o['sub']]; att,ign=c.select_envelopes(env,p.attended_ch,o['blocks'])
rng=np.random.default_rng(1); draws=np.array([rng.permutation(30)[:10] for _ in range(50)])
t=time.time(); covs=c.segment_covariances(o['aad_asr'][0].astype(float),att,ign); print('covs',time.time()-t)
r,err=c.crossval(covs); print('cv+compile',time.time()-t); t=time.time(); r,err=c.crossval(covs); print('cv',time.time()-t)
t=time.time(); h,te,e,f=c.nested(covs,draws[:2]); print('nested compile',time.time()-t); t=time.time(); h,te,e,f=c.nested(covs,draws[:10]); print('nested 10',time.time()-t)
hits=(r[0]>r[1]).sum(-1); print(hits.max(), c.individual_choice(hits,err.mean(-1)), hits[14]); print('err range',err.min(),err.max(),'env var',att.var())
sio.savemat(T+'/m.mat',dict(X=o['aad_asr'][0].astype(float).reshape(16,-1).T,a=att.reshape(-1,1),g=ign.reshape(-1,1),r=r[:,[3,14,30]],err=err[[3,14,30]],tm=c.TLAG_MIN[[3,14,30]],draw=draws[0]+1,te=te[0][[3,14,30]],h=h[0][[3,14,30]]))
E
v13/bin/python mt.py
cat > mt.m <<'E'
T=getenv('TMPDIR'); addpath([T '/mt21']); load([T '/m.mat']); L=10.^(-5:5);
[sa,re]=mTRFpartition(a,X,30); [sg,~]=mTRFpartition(g,X,30);
for t=1:3
 [~,ca,ci]=mTRFattncrossval(sa,sg,re,64,-1,double(tm(t)),double(tm(t))+45,L,'method','Tikhonov','type','multi','corr','Pearson','error','mse','zeropad',1,'fast',1,'verbose',0);
 printf('win %d r att maxdiff %g ign %g err %g\n',tm(t),max(max(abs(ca.r'-squeeze(r(1,t,:,:))))),max(max(abs(ci.r'-squeeze(r(2,t,:,:))))),max(max(abs(ca.err'-squeeze(err(t,:,:))))));
 tr=setdiff(1:30,draw);
 for l=[4 8]
  m=mTRFtrain(sa(tr),re(tr),64,-1,double(tm(t)),double(tm(t))+45,L(l),'method','Tikhonov','type','multi','zeropad',1,'verbose',0);
  [~,p1]=mTRFpredict(sa(draw),re(draw),m,'zeropad',0,'verbose',0);[~,p2]=mTRFpredict(sg(draw),re(draw),m,'zeropad',0,'verbose',0);
  printf(' test hits %d %d\n',sum(p1.r>p2.r),te(t,l));
 end
end
E
mkdir -p mt21; for f in $(cd mtrf; git ls-tree -r --name-only v2.1 mtrf); do (cd mtrf; git show v2.1:$f) > mt21/$(basename $f); done
timeout 300 mm/bin/micromamba run -n oct octave-cli --no-gui -q mt.m 2>&1 | tail -20; date -u
```

```
Sat Dec 26 11:53:59 UTC 2026
time 34.946470499038696 maxrss 0.0 1.495136
sub-020 calib 0.27 0.44 changed 0.34 sd 207-746 max 93812 flat 0.001 bad [['L05'], [], [], ['L05'], ['L05']] low max [0.69 0.4  0.25 0.4  0.63] sec low 0.08

real	0m40.967s
user	0m33.827s
sys	0m4.506s
Sat Dec 26 11:54:40 UTC 2026
```

```
crd/private/hlp_varargin2struct.m
covs 1.013087272644043
cv+compile 5.979475021362305
cv 0.7027723789215088
nested compile 2.5278029441833496
nested 10 4.785532474517822
28 (14, 5) [28 28 28 28 28 28 28 27 25 23 20]
err range 0.41724386409042585 0.6084882805418016 env var 0.5215054710312421
octave: disabling GUI features
warning: Invalid UTF-8 byte sequences have been replaced.
warning: called from
    mTRFattncrossval at line 356 column 2
    mt at line 4 column 3

warning: Invalid UTF-8 byte sequences have been replaced.
warning: called from
    mTRFattncrossval at line 356 column 2
    mt at line 4 column 3

win -70 r att maxdiff 1.65468e-12 ign 1.35478e-12 err 1.43219e-14
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; lscpu | grep -i "model name\|avx512f" | cut -c1-80; lscpu | grep -o avx512f | head -1; cat > $TMPDIR/ch.py <<'E'
import numpy as np, numba, time
rng=np.random.default_rng(0)
@numba.njit(fastmath={'contract','nsz'})
def solve12(a,b,reg,lams):
    n=len(b); f=np.empty((n,n,12)); w=np.empty((n,12)); ok=True
    for i in range(n):
        for j in range(i+1):
            for q in range(12): f[i,j,q]=a[i,j]+lams[q]*reg[i,j]
    for j in range(n):
        for q in range(12):
            d=f[j,j,q]
            if not d>0: ok=False
            f[j,j,q]=1/np.sqrt(d)
        for i in range(j+1,n):
            for q in range(12): f[i,j,q]*=f[j,j,q]
        for i in range(j+1,n):
            for m in range(j+1,i+1):
                for q in range(12): f[i,m,q]-=f[i,j,q]*f[m,j,q]
    for i in range(n):
        for q in range(12): w[i,q]=b[i]
        for j in range(i):
            for q in range(12): w[i,q]-=f[i,j,q]*w[j,q]
        for q in range(12): w[i,q]*=f[i,i,q]
    for i in range(n-1,-1,-1):
        for j in range(i+1,n):
            for q in range(12): w[i,q]-=f[j,i,q]*w[j,q]
        for q in range(12): w[i,q]*=f[i,i,q]
    return w,ok
@numba.njit(fastmath={'contract','nsz'})
def solveL(a,b,reg,lams):   # left-looking, scalars in registers, 4 lams at a time
    n=len(b); w=np.empty((n,12)); ok=True
    f=np.empty((n,n,4)); y=np.empty((n,4))
    for g in range(0,12,4):
        for i in range(n):
            for m in range(i+1):
                s0=a[i,m]+lams[g]*reg[i,m]; s1=a[i,m]+lams[g+1]*reg[i,m]; s2=a[i,m]+lams[g+2]*reg[i,m]; s3=a[i,m]+lams[g+3]*reg[i,m]
                for j in range(m):
                    s0-=f[i,j,0]*f[m,j,0]; s1-=f[i,j,1]*f[m,j,1]; s2-=f[i,j,2]*f[m,j,2]; s3-=f[i,j,3]*f[m,j,3]
                if i==m:
                    if not (s0>0 and s1>0 and s2>0 and s3>0): ok=False
                    f[i,i,0]=1/np.sqrt(s0); f[i,i,1]=1/np.sqrt(s1); f[i,i,2]=1/np.sqrt(s2); f[i,i,3]=1/np.sqrt(s3)
                else:
                    f[i,m,0]=s0*f[m,m,0]; f[i,m,1]=s1*f[m,m,1]; f[i,m,2]=s2*f[m,m,2]; f[i,m,3]=s3*f[m,m,3]
        for i in range(n):
            for q in range(4):
                s=b[i]
                for j in range(i): s-=f[i,j,q]*y[j,q]
                y[i,q]=s*f[i,i,q]
        for i in range(n-1,-1,-1):
            for q in range(4): y[i,q]*=f[i,i,q]
            for j in range(i):
                for q in range(4): y[j,q]-=f[i,j,q]*y[i,q]
        w[:,g:g+4]=y
    return w,ok
for n in (65,81):
    X=rng.normal(size=(2000,n)); a=X.T@X; b=rng.normal(size=n); reg=np.eye(n); lams=np.append(10.**np.arange(-5,6),1e5)
    ref=np.array([np.linalg.solve(a+l*reg,b) for l in lams]).T
    for fn in (solve12,solveL):
        fn(a,b,reg,lams); t=time.time()
        for _ in range(100): w,ok=fn(a,b,reg,lams)
        print(n,fn.__name__,(time.time()-t)/1100*1e6,'us/solve',np.abs(w-ref).max(),ok)
E
$TMPDIR/v13/bin/python $TMPDIR/ch.py
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; sed -i 's/workers=4)/workers=4)/' $TMPDIR/run1.py; echo "started $(date -u)"; free -g | head -2; ls -la $TMPDIR/one.pkl
```

```
Model name:                              Intel(R) Xeon(R) 6975P-C
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic
avx512f
65 solve12 22.535107352516867 us/solve 1.0842021724855044e-18 True
65 solveL 14.609206806529652 us/solve 1.0842021724855044e-18 True
81 solve12 42.12357781150124 us/solve 1.5178830414797062e-18 True
81 solveL 28.80551598288796 us/solve 1.5178830414797062e-18 True
```

```
started Sat Dec 26 11:55:27 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           5           0           8          14
-rw-r--r-- 1 runner runner 52046432 Dec 26 11:54 /tmp/claude-1001/one.pkl
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; python3 - <<'E'
p='entries/holtze-2022/ceegrid.py'
s=open(p).read()
a=s.index("@numba.njit(cache=False, fastmath=False)\ndef _solve"); b=s.index("@numba.njit(cache=False)\ndef _score")
s=s[:a]+'''@numba.njit(fastmath={"contract", "nsz"})
def _solve(a, b, reg, lams):
    """(a + lam * reg) w = b for every lam, by Cholesky, four lams side by side. Returns n by lams, and success."""
    n, k = len(b), len(lams)
    w = np.empty((n, k))
    f, y = np.empty((n, n, 4)), np.empty((n, 4))
    ok = True
    for g in range(0, k, 4):
        l0, l1, l2, l3 = lams[g], lams[min(g + 1, k - 1)], lams[min(g + 2, k - 1)], lams[min(g + 3, k - 1)]
        for i in range(n):
            for m in range(i + 1):
                s0, s1 = a[i, m] + l0 * reg[i, m], a[i, m] + l1 * reg[i, m]
                s2, s3 = a[i, m] + l2 * reg[i, m], a[i, m] + l3 * reg[i, m]
                for j in range(m):
                    s0 -= f[i, j, 0] * f[m, j, 0]
                    s1 -= f[i, j, 1] * f[m, j, 1]
                    s2 -= f[i, j, 2] * f[m, j, 2]
                    s3 -= f[i, j, 3] * f[m, j, 3]
                if i == m:
                    if not (s0 > 0 and s1 > 0 and s2 > 0 and s3 > 0):
                        ok = False
                    f[i, i, 0], f[i, i, 1] = 1 / np.sqrt(s0), 1 / np.sqrt(s1)
                    f[i, i, 2], f[i, i, 3] = 1 / np.sqrt(s2), 1 / np.sqrt(s3)
                else:
                    f[i, m, 0], f[i, m, 1] = s0 * f[m, m, 0], s1 * f[m, m, 1]
                    f[i, m, 2], f[i, m, 3] = s2 * f[m, m, 2], s3 * f[m, m, 3]
        for i in range(n):
            for q in range(4):
                v = b[i]
                for j in range(i):
                    v -= f[i, j, q] * y[j, q]
                y[i, q] = v * f[i, i, q]
        for i in range(n - 1, -1, -1):
            for q in range(4):
                y[i, q] *= f[i, i, q]
            for j in range(i):
                for q in range(4):
                    y[j, q] -= f[i, j, q] * y[i, q]
        for q in range(min(4, k - g)):
            w[:, g + q] = y[:, q]
    return w, ok


'''+s[b:]
s=s.replace("@numba.njit(cache=False)","@numba.njit")
s=s.replace('''    weights = np.zeros((samples, c, c))
    for k in range(samples):
        pick = rng.permutation(c)[:size]
        weights[k][:, pick] = _spline_weights(positions[:, pick], positions)
''','''    weights = np.zeros((c, c, samples), np.float32)      # from channel, to channel, subset
    for k in range(samples):
        pick = rng.permutation(c)[:size]
        weights[pick, :, k] = _spline_weights(positions[:, pick], positions).T
    weights = weights.reshape(c, -1)
''').replace('''        xx = y[:, o:o + n]
        yy = np.partition(np.tensordot(weights, xx, (2, 0)), samples // 2 - 1, 0)[samples // 2 - 1]
''','''        xx = y[:, o:o + n]
        guess = (xx.T.astype(np.float32) @ weights).reshape(n, c, samples)
        yy = np.partition(guess, samples // 2 - 1, -1)[..., samples // 2 - 1].T.astype(float)
''')
open(p,'w').write(s)
E
cp $TMPDIR/one.pkl $TMPDIR/one0.pkl
(time $TMPDIR/v13/bin/python $TMPDIR/run1.py sub-020) 2>&1 | grep -v "^$\|sys"; $TMPDIR/v13/bin/python $TMPDIR/mt.py; date -u
```

```
time 28.12649631500244 maxrss 0.0 1.496212
sub-020 calib 0.27 0.44 changed 0.34 sd 207-746 max 93812 flat 0.001 bad [['L05'], [], [], ['L05'], ['L05']] low max [0.69 0.4  0.25 0.4  0.63] sec low 0.08
real	0m34.195s
user	0m27.143s
covs 0.9887621402740479
cv+compile 6.753758430480957
cv 0.47853899002075195
nested compile 2.1138901710510254
nested 10 3.2740330696105957
28 (14, 5) [28 28 28 28 28 28 28 27 25 23 20]
err range 0.41724386409042585 0.608488280541803 env var 0.5215054710312421
Sat Dec 26 11:56:34 UTC 2026
```

**Agent**

The decoder also matches the original mTRF toolbox to 1e-12. Now I'm running the single full preprocessing pass over all 36 participants, about 5 minutes on 4 cores.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; python3 - <<'E'
p='entries/holtze-2022/ceegrid.py'
s=open(p).read()
s=s.replace('''    cw = np.zeros((p, k))
    for i in range(p):
        for j in range(p):
            for q in range(k):
                cw[i, q] += cxx[i, j] * w[j, q]
''','''    cw = np.dot(cxx, w)
''')
open(p,'w').write(s)
E
(time $TMPDIR/v13/bin/python $TMPDIR/run1.py) 2>&1 | cut -c1-330; date -u
```

```
time 384.4717700481415 maxrss 1.535544 2.001696
sub-001 calib 0.80 0.90 changed 0.29 sd 58-427 max 1759 flat 0.001 bad [[], [], [], [], []] low max [0.06 0.05 0.05 0.05 0.11] sec low 0.04
sub-002 calib 0.69 0.78 changed 0.15 sd 88-851 max 3160 flat 0.001 bad [[], [], [], [], []] low max [0.07 0.11 0.11 0.15 0.12] sec low 0.05
sub-003 calib 0.58 0.49 changed 0.19 sd 355-697 max 2044 flat 0.001 bad [[], [], [], [], []] low max [0.06 0.04 0.08 0.15 0.1 ] sec low 0.06
sub-004 calib 0.82 0.89 changed 0.07 sd 44-470 max 1767 flat 0.001 bad [[], [], [], [], []] low max [0.06 0.05 0.06 0.11 0.08] sec low 0.05
sub-005 calib 0.80 0.87 changed 0.11 sd 125-740 max 2991 flat 0.001 bad [[], [], [], [], []] low max [0.12 0.07 0.09 0.04 0.12] sec low 0.04
sub-006 calib 0.32 0.94 changed 0.52 sd 127-637 max 2430 flat 0.001 bad [['L05'], ['L05'], ['L05'], ['L05'], ['L05']] low max [0.62 0.58 0.57 0.58 0.7 ] sec low 0.08
sub-007 calib 0.66 0.77 changed 0.27 sd 69-573 max 1509 flat 0.001 bad [[], [], [], [], []] low max [0.15 0.04 0.32 0.04 0.11] sec low 0.05
sub-008 calib 0.26 0.75 changed 0.59 sd 60-474 max 1937 flat 0.001 bad [['L07'], [], ['L06'], ['R07', 'L07'], ['L07', 'L05']] low max [0.8  0.26 0.53 0.98 0.82] sec low 0.24
sub-009 calib 0.81 0.77 changed 0.01 sd 47-1158 max 3142 flat 0.001 bad [[], [], [], [], []] low max [0.01 0.04 0.04 0.13 0.06] sec low 0.01
sub-010 calib 0.37 0.26 changed 0.47 sd 158-1573 max 13373 flat 0.001 bad [[], [], [], [], []] low max [0.04 0.05 0.04 0.08 0.1 ] sec low 0.04
sub-011 calib 0.92 0.84 changed 0.08 sd 32-367 max 1436 flat 0.001 bad [[], [], [], [], []] low max [0.02 0.02 0.01 0.01 0.02] sec low 0.01
sub-012 calib 0.64 0.85 changed 0.15 sd 169-423 max 1507 flat 0.001 bad [[], [], [], [], []] low max [0.02 0.04 0.03 0.02 0.03] sec low 0.02
sub-013 calib 0.39 0.60 changed 0.36 sd 810-1114 max 4025 flat 0.001 bad [[], [], [], [], []] low max [0.07 0.06 0.06 0.07 0.09] sec low 0.04
sub-014 calib 0.80 0.71 changed 0.10 sd 212-618 max 2348 flat 0
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/dec.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np
from scipy import stats
T=os.environ['TMPDIR']; people,env,out=pickle.load(open(T+'/proc.pkl','rb'))
E=[c.select_envelopes(env,people.loc[o['sub']].attended_ch,o['blocks']) for o in out]
c.decode((out[0]['aad_asr'][0],*E[0],None))
t=time.time(); D={}
for v,k in (('asr',0),('raw',0),('asr',1),('raw',1)):
    R=c.run_pool(c.decode,[(o['aad_'+v][k],*e,None) for o,e in zip(out,E)])
    D[v,k]=dict(hits=np.stack([r['hits'] for r in R]),mse=np.stack([r['mse'] for r in R]),r=np.stack([r['r'] for r in R]).astype(np.float32))
    h=D[v,k]['hits']; g=c.group_choice(h); acc=h[:,g[0],g[1]]/.3
    ind=[c.individual_choice(a,b) for a,b in zip(h,D[v,k]['mse'])]; iacc=h.max((1,2))/.3
    print(v,k,'group',c.TLAG_MIN[g[0]],c.TLAG_MAX[g[0]],c.LAMBDAS[g[1]],'acc %.2f'%acc.mean(),'above',(acc>64.1).sum(),'paper pair %.2f'%(h[:,14,3].mean()/.3),'ind %.2f'%iacc.mean(),c.signed_rank(acc,iacc),'maxmse',D[v,k]['mse'].max())
    m=h.mean(0)/.3; print('  best by lam',[(int(c.TLAG_MIN[i]),round(m[i,j],2)) for j,i in enumerate(m.argmax(0))]); print('  row win95',m[14].round(2),' win80',m[13].round(2),'win110',m[15].round(2))
    D[v,k]['acc']=acc
print('asr effect',c.signed_rank(D['raw',0]['acc'],D['asr',0]['acc']),'shift',c.signed_rank(D['raw',1]['acc'],D['asr',1]['acc']),'fixed pair',c.signed_rank(D['raw',0]['hits'][:,14,3],D['asr',0]['hits'][:,14,3]))
pw=np.concatenate([o['power']['2-8 Hz'] for o in out]); pa=np.concatenate([o['power']['8-12 Hz'] for o in out])
for n,x in(('2-8',pw),('8-12',pa)): print(n,'<.1: %.2f  >3: %.2f'%((abs(x)<.1).mean()*100,(abs(x)>3).mean()*100),len(x))
pickle.dump(D,open(T+'/dec.pkl','wb')); print(time.time()-t)
# entropy
ent=np.stack([o['entropy'] for o in out]).transpose(0,2,1); P=np.stack([o['p'] for o in out]) # subj ch seg f
seg=np.arange(1,31)
for q in list(range(5))+[None]:
    good=np.ones((36,16),bool) if q is None else np.stack([~o['bad'][q] for o in out])
    e=np.array([ent[s][:,good[s]].mean(1) for s in range(36)]); a=np.array([P[s][good[s]][:,:,:9].mean((0,2)) for s in range(36)])
    rs=[stats.spearmanr(seg,x) for x in e]; dec=sum(r.pvalue<=.05 and r.statistic<0 for r in rs); inc=sum(r.pvalue<=.05 and r.statistic>0 for r in rs)
    print('seed',q,'nbad',(~good).sum(),'ent rho %.3f p %.2g'%stats.spearmanr(seg,e.mean(0)),'alpha rho %.3f p %.2g'%stats.spearmanr(seg,a.mean(0)),'dec',dec,'inc',inc,'ns',36-dec-inc, 'ent range',e.min().round(3),e.max().round(3))
E
cat > $TMPDIR/isc.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np
from scipy import stats
T=os.environ['TMPDIR']; people,env,out=pickle.load(open(T+'/proc.pkl','rb'))
side=people.attended_ch.values
for k in ('isc','isc_code'):
    X=np.stack([o[k] for o in out]); t=time.time(); r=c.isc_covariance(X); print('cov',time.time()-t)
    so=c.isc_same_other(r,side); s=so[...,:3].sum(-1); print(k,'sum',s.mean(1),stats.ttest_rel(*s),'n higher',(s[0]>s[1]).sum())
    for q in range(3): print(' comp',q+1,so[:,:,q].mean(1),stats.ttest_rel(so[0,:,q],so[1,:,q])[:])
    for st in('left','right'): print(st,c.auc(c.isc_by_story(r,side,st)[:,:3].sum(1),side==st))
    A={n:c.patterns(r,np.flatnonzero(w))[:,:3] for n,w in dict(all=side!='',left=side=='left',right=side=='right').items()}
    for a,b in(('all','left'),('all','right'),('left','right')): print(a,b,np.corrcoef(A[a].T,A[b].T)[:3,3:].round(2).tolist())
    if k=='isc':
        rng=np.random.default_rng(c.seed('fig3c-components-above-chance')); t=time.time(); ch=[]
        for i in range(12): ch.append(c.isc_same_other(c.isc_covariance(X,rng.integers(1,X.shape[2]+1,36)),side))
        ch=np.array(ch); print('chance',np.percentile(ch[...,:3],95,axis=(0,2)),np.percentile(ch[...,:3].sum(-1),95,axis=(0,2)),(time.time()-t)/12,'s each')
    np.save(T+f'/{k}.npy',so)
E
(time $TMPDIR/v13/bin/python $TMPDIR/dec.py) 2>&1 | grep -v sys; date -u; (time $TMPDIR/v13/bin/python $TMPDIR/isc.py) 2>&1 | grep -v sys; date -u
```

```
asr 0 group 95 140 0.001 acc 72.41 above 27 paper pair 72.31 ind 82.87 (np.float64(5.119901809894793), np.float64(3.056947793570509e-07), 34) maxmse 0.7996209613854564
  best by lam [(95, np.float64(72.31)), (95, np.float64(72.31)), (95, np.float64(72.41)), (95, np.float64(72.31)), (95, np.float64(71.76)), (95, np.float64(71.85)), (95, np.float64(72.04)), (110, np.float64(71.67)), (140, np.float64(71.2)), (140, np.float64(68.89)), (170, np.float64(67.69))]
  row win95 [72.31 72.31 72.41 72.31 71.76 71.85 72.04 71.02 69.91 67.87 66.57]  win80 [70.74 70.74 70.74 70.56 70.74 70.83 70.19 70.28 69.44 66.39 66.02] win110 [70.74 70.74 70.93 70.83 70.74 70.74 71.02 71.67 70.09 67.59 66.02]
raw 0 group 95 140 1.0 acc 71.20 above 26 paper pair 71.02 ind 82.96 (np.float64(5.029923721289142), np.float64(4.906750029998967e-07), 33) maxmse 0.7997114075188161
  best by lam [(95, np.float64(71.11)), (95, np.float64(71.11)), (95, np.float64(71.02)), (95, np.float64(71.02)), (110, np.float64(71.11)), (95, np.float64(71.2)), (95, np.float64(71.11)), (80, np.float64(70.74)), (125, np.float64(70.83)), (125, np.float64(68.61)), (170, np.float64(65.46))]
  row win95 [71.11 71.11 71.02 71.02 70.93 71.2  71.11 70.19 69.63 65.83 63.43]  win80 [70.28 70.28 70.19 70.   69.91 70.37 69.91 70.74 68.7  65.93 62.04] win110 [70.65 70.65 70.74 70.93 71.11 70.37 70.65 70.56 70.   68.24 63.89]
asr 1 group 20 65 10.0 acc 71.94 above 27 paper pair 68.33 ind 83.52 (np.float64(5.1088491006291346), np.float64(3.2412708162873236e-07), 34) maxmse 0.7997879724096627
  best by lam [(20, np.float64(71.39)), (20, np.float64(71.48)), (20, np.float64(71.57)), (20, np.float64(71.76)), (20, np.float64(71.76)), (20, np.float64(71.67)), (20, np.float64(71.94)), (20, np.float64(71.39)), (80, np.float64(71.02)), (50, np.float64(68.33)), (65, np.float64(67.69))]
  row win95 [68.15 68.15 68.15 68.33 68.15 67.96 68.06 69.54 68.98 67.96 66.94]  win80 [69.63 69.63 69.63 69.81 70.09 70.46 70.37 71.11 71.02 68.15 67.59] win110 
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/btw.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np
from scipy import stats
T=os.environ['TMPDIR']; people,env,out=pickle.load(open(T+'/proc.pkl','rb')); D=pickle.load(open(T+'/dec.pkl','rb'))
ent=np.stack([o['entropy'] for o in out]); good=np.stack([~o['bad'][0] for o in out])
e=np.array([ent[s][good[s]].mean(0) for s in range(36)]); e16=ent.mean(1)
isc={k:(lambda s:s[0]-s[1])(np.load(T+f'/{k}.npy')[...,:3].sum(-1)) for k in('isc','isc_code')}
for k in (0,1):
    d=D['asr',k]; pick=[c.individual_choice(a,b) for a,b in zip(d['hits'],d['mse'])]
    g=np.array([d['r'][s,0][p]-d['r'][s,1][p] for s,p in enumerate(pick)])
    for n,v in isc.items(): print(k,'gain~',n,'rho %.3f'%stats.spearmanr(g.mean(1),v).statistic,'one-sided',stats.spearmanr(g.mean(1),v,alternative='greater').pvalue.round(4),'two',stats.spearmanr(g.mean(1),v).pvalue.round(4))
    for n,x in(('good',e),('16',e16)):
        print(k,'gain~ent',n,stats.spearmanr(g.mean(1),x.mean(1))[:]); w=[stats.spearmanr(a,b) for a,b in zip(g,x)]; print('  within sig',[(people.index[i],round(r.statistic,2),round(r.pvalue,4)) for i,r in enumerate(w) if r.pvalue<.05])
for n,v in isc.items(): print(n,'~ent',stats.spearmanr(v,e.mean(1))[:],stats.spearmanr(v,e16.mean(1))[:])
E
$TMPDIR/v13/bin/python $TMPDIR/btw.py
cat > $TMPDIR/ros.py <<'E'
import urllib.request,json,re
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'python'}),timeout=60).read().decode()
j=json.loads(g('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.3389/fnins.2021.685774&format=json&resultType=lite')); print([(r.get('title'),r.get('pmcid'),r.get('doi')) for r in j['resultList']['result']])
p=j['resultList']['result'][0]['pmcid']; x=g(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{p}/fullTextXML'); t=re.sub(r'<[^>]+>',' ',x); t=re.sub(r'\s+',' ',t)
import os; open(os.environ['TMPDIR']+'/ros.txt','w').write(t)
for k in ['chance','vailab']:
    for m in re.finditer(k,t): print('..',t[max(0,m.start()-220):m.start()+260]); print()
E
$TMPDIR/v13/bin/python $TMPDIR/ros.py; date -u
```

```
0 gain~ isc rho 0.077 one-sided 0.3283 two 0.6566
0 gain~ isc_code rho 0.144 one-sided 0.2008 two 0.4016
0 gain~ent good (np.float64(-0.3052767052767053), np.float64(0.0702163982127274))
  within sig []
0 gain~ent 16 (np.float64(-0.2906048906048906), np.float64(0.08553754285131421))
  within sig []
1 gain~ isc rho 0.152 one-sided 0.1887 two 0.3774
1 gain~ isc_code rho 0.260 one-sided 0.0627 two 0.1253
1 gain~ent good (np.float64(-0.30939510939510945), np.float64(0.06632776913449948))
  within sig [('sub-014', np.float64(-0.4), np.float64(0.0273))]
1 gain~ent 16 (np.float64(-0.2903474903474904), np.float64(0.08582765586201825))
  within sig [('sub-014', np.float64(-0.4), np.float64(0.0273)), ('sub-031', np.float64(0.47), np.float64(0.008))]
isc ~ent (np.float64(0.051480051480051484), np.float64(0.7655679786158988)) (np.float64(0.06924066924066924), np.float64(0.688225420687642))
isc_code ~ent (np.float64(0.018275418275418277), np.float64(0.9157478804762549)) (np.float64(0.03397683397683398), np.float64(0.8440442897273172))
[('EEG-Based Intersubject Correlations Reflect Selective Attention in a Competing Speaker Scenario.', 'PMC8236636', '10.3389/fnins.2021.685774')]
Traceback (most recent call last):
  File "/tmp/claude-1001/ros.py", line 4, in <module>
    p=j['resultList']['result'][0]['pmcid']; x=g(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{p}/fullTextXML'); t=re.sub(r'<[^>]+>',' ',x); t=re.sub(r'\s+',' ',t)
                                               ~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/ros.py", line 2, in <lambda>
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/nest.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np
T=os.environ['TMPDIR']; people,env,out=pickle.load(open(T+'/proc.pkl','rb')); D=pickle.load(open(T+'/dec.pkl','rb'))
E=[c.select_envelopes(env,people.loc[o['sub']].attended_ch,o['blocks']) for o in out]
rng=np.random.default_rng(c.seed('fig2d-nested-cv-group-better')); dr=np.array([[rng.permutation(30)[:10] for _ in range(50)] for _ in range(36)])
c.decode((out[0]['aad_asr'][0],*E[0],[dr[0][:1]])); t=time.time()
R=c.run_pool(c.decode,[(o['aad_asr'][0],*e,[d]) for o,e,d in zip(out,E,dr)]); print(time.time()-t)
N=[r['nested'][0] for r in R]; hits,test,err,first=[np.stack([n[i] for n in N]) for i in range(4)]
ga=np.zeros((36,50)); ia=ga.copy(); ic=ga.copy(); G=[]
for d in range(50):
    g=c.group_choice(hits[:,d]); G.append((int(c.TLAG_MIN[g[0]]),float(c.LAMBDAS[g[1]]))); ga[:,d]=test[:,d][:,g[0],g[1]]
    for s in range(36):
        ia[s,d]=test[s,d][c.individual_choice(hits[s,d],err[s,d])]; ic[s,d]=test[s,d][c.individual_choice(hits[s,d],first[s,d])]
a,b,b2=ga.mean(1)*10,ia.mean(1)*10,ic.mean(1)*10
print('group %.2f ind %.2f ind(code tie) %.2f'%(a.mean(),b.mean(),b2.mean()),c.signed_rank(a,b),c.signed_rank(a,b2)); import collections; print(collections.Counter(G).most_common(6))
E
time $TMPDIR/v13/bin/python $TMPDIR/nest.py; date -u
```

```
268.48198795318604
group 69.14 ind 66.09 ind(code tie) 65.75 (np.float64(-2.801256205503505), np.float64(0.005090408732209199), 35) (np.float64(-3.1951653245415645), np.float64(0.0013975076164216098), 35)
[((95, 100.0), 6), ((110, 100.0), 5), ((95, 10.0), 5), ((140, 1000.0), 4), ((95, 1.0), 4), ((125, 1000.0), 4)]

real	4m40.937s
user	17m27.786s
sys	0m7.190s
Sat Dec 26 12:10:58 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/ch2.py <<'E'
import numpy as np, numba, time, ctypes, sys, multiprocessing as mp
from numba.extending import get_cython_function_address as adr
from threadpoolctl import threadpool_limits
sys.path.insert(0,__import__('os').environ['R']+'/entries/holtze-2022'); import ceegrid as c
P=ctypes.POINTER; I=P(ctypes.c_int); F=P(ctypes.c_double)
dposv=ctypes.CFUNCTYPE(None,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p)(adr("scipy.linalg.cython_lapack","dposv"))
@numba.njit
def lap(a,b,reg,lams):
    n=len(b); w=np.empty((n,len(lams))); f=np.empty((n,n)); x=np.empty(n); ok=True
    up=np.array([85],np.uint8); N=np.array([n],np.int32); one=np.array([1],np.int32); info=np.zeros(1,np.int32)
    for q in range(len(lams)):
        l=lams[q]
        for i in range(n):
            x[i]=b[i]
            for j in range(n): f[i,j]=a[i,j]+l*reg[i,j]
        dposv(up.ctypes,N.ctypes,one.ctypes,f.ctypes,N.ctypes,x.ctypes,N.ctypes,info.ctypes)
        ok&=info[0]==0; w[:,q]=x
    return w,ok
rng=np.random.default_rng(0); lams=c.LAMBDAS
def bench(_):
    out=[]
    with threadpool_limits(1):
        for n in (65,81):
            X=rng.normal(size=(2000,n)); a=X.T@X; b=rng.normal(size=n); reg=np.eye(n)
            for fn in (c._solve,lap):
                w,ok=fn(a,b,reg,lams); t=time.time()
                for _ in range(300): w,ok=fn(a,b,reg,lams)
                out.append((n,fn.__name__,round((time.time()-t)/3300*1e6,1),float(np.abs(w-np.linalg.solve(a+lams[3]*reg,b)[:,None])[:,3].max()),ok))
    return out
print(bench(0)); 
with mp.get_context('fork').Pool(4) as p: [print(r) for r in p.map(bench,range(4))]
E
timeout 100 $TMPDIR/v13/bin/python $TMPDIR/ch2.py
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/ros2.py <<'E'
import urllib.request,re,os
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (python)'}),timeout=40).read().decode('utf8','replace')
for u in ['https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8236636/fullTextXML','https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8236636','https://www.frontiersin.org/articles/10.3389/fnins.2021.685774/full']:
    try:
        t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',g(u))); print(u,len(t))
        if len(t)>30000: break
    except Exception as e: print(u,e)
open(os.environ['TMPDIR']+'/ros.txt','w').write(t)
for k in ['chance level','vailab','openneuro','OpenNeuro','osf.io','zenodo','above chance']:
    for m in re.finditer(k,t): print(k,'..',t[max(0,m.start()-200):m.start()+250]); print()
E
timeout 60 $TMPDIR/v13/bin/python $TMPDIR/ros2.py
```

```
[(65, '_solve', 14.8, 6.505213034913027e-19, True), (65, 'lap', 16.8, 8.673617379884035e-19, True), (81, '_solve', 29.2, 9.75781955236954e-19, True), (81, 'lap', 25.9, 6.505213034913027e-19, True)]
[(65, '_solve', 52.7, 7.589415207398531e-19, True), (65, 'lap', 30.4, 8.673617379884035e-19, True), (81, '_solve', 50.3, 1.0842021724855044e-18, True), (81, 'lap', 47.0, 6.505213034913027e-19, True)]
[(65, '_solve', 43.5, 7.589415207398531e-19, True), (65, 'lap', 30.5, 8.673617379884035e-19, True), (81, '_solve', 50.4, 1.0842021724855044e-18, True), (81, 'lap', 46.1, 6.505213034913027e-19, True)]
[(65, '_solve', 54.4, 7.589415207398531e-19, True), (65, 'lap', 30.4, 8.673617379884035e-19, True), (81, '_solve', 50.4, 1.0842021724855044e-18, True), (81, 'lap', 49.3, 6.505213034913027e-19, True)]
[(65, '_solve', 37.3, 7.589415207398531e-19, True), (65, 'lap', 30.6, 8.673617379884035e-19, True), (81, '_solve', 50.3, 1.0842021724855044e-18, True), (81, 'lap', 46.6, 6.505213034913027e-19, True)]
```

```
https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8236636/fullTextXML 61016
chance level .. inal data, thus within- and between-subject covariance matrices were calculated to receive eigenvectors that capture the largest correlations. The eigenvectors were subsequently used to calculate the chance level of ISC same and ISC other as the sum over the three most correlating components. For each participant, calculating ISC on circular time shifted data was done over 100 iterations with different time shifts to generate a random distributio

chance level .. audiovisual narratives synchronize sensory and supramodal neural responses. eNeuro 3 : ENEURO.0203-16.2016 . 10.1523/ENEURO.0203-16.2016 27844062 PMC5103161 Combrisson E. Jerbi K. ( 2015 ). Exceeding chance level by chance: the caveat of theoretical chance levels in brain signal classification and statistical assessment of decoding accuracy. J. Neurosci. Methods. 250 126 – 136 . 10.1016/j.jneumeth.2015.01.010 25596422 Crosse M. J. Di Liberto G. M

chance level .. ramodal neural responses. eNeuro 3 : ENEURO.0203-16.2016 . 10.1523/ENEURO.0203-16.2016 27844062 PMC5103161 Combrisson E. Jerbi K. ( 2015 ). Exceeding chance level by chance: the caveat of theoretical chance levels in brain signal classification and statistical assessment of decoding accuracy. J. Neurosci. Methods. 250 126 – 136 . 10.1016/j.jneumeth.2015.01.010 25596422 Crosse M. J. Di Liberto G. M. Bednar A. Lalor E. C. ( 2016 ). The multivariate

vailab .. ension 1 . Lastly the preprocessed data were low-pass filtered at 15 Hz (FIR filter, filter order: 100, window type: Hann). Intersubject Correlation ISCs were computed in MATLAB by adapting publicly available code 2 that was written for the study conducted by Cohen and Parra (2016) . ISC values were calculated using Correlated Component Analysis which finds components with maximal correlations between datasets ( Dmochowski et al., 2012 ). For a d

vailab .. sponses between participants are informative a
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; date -u; grep -o "On the individual level.\{0,900\}\|[^.]*87\.8%[^.]*\.[^.]*\.[^.]*\." $TMPDIR/ros.txt | head; grep -o ".\{700\}individual ISC other scores were within the 95th.\{1200\}" $TMPDIR/ros.txt; grep -n "latency" $TMPDIR/firfilt/findboundaries.m
cat > $TMPDIR/var.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np
from scipy import stats
from threadpoolctl import threadpool_limits
T=os.environ['TMPDIR']; files=c.list_files(); people,events,channels,env=c.load_metadata(files); D=pickle.load(open(T+'/dec.pkl','rb'))
def one(s):
    with threadpool_limits(1):
        x,_=c.load_blocks(files,s,c.block_onsets(events[s])[:1],channels[s]); d=c.clean_drifts(x[:,0]); o={}
        for mem in (64,512,100000):
            c._MAXMEM=mem; y,_=c.asr(d); o[f'mem{mem}']=c.isc_prepare(y,False)
            if mem==64: o['methods']=c.isc_prepare(y)
        o['noasr']=c.isc_prepare(d,False)
        return o
t=time.time(); O=c.run_pool(one,list(people.index)); print(time.time()-t)
side=people.attended_ch.values; d=D['asr',0]; pick=[c.individual_choice(a,b) for a,b in zip(d['hits'],d['mse'])]
g=np.array([(d['r'][s,0][p]-d['r'][s,1][p]).mean() for s,p in enumerate(pick)]); gg=(d['r'][:,0,14,3]-d['r'][:,1,14,3]).mean(1)
for k in O[0]:
    r=c.isc_covariance(np.stack([o[k] for o in O])); so=c.isc_same_other(r,side); s=so[...,:3].sum(-1)
    print(k,'t sum %.2f'%stats.ttest_rel(*s).statistic,[round(stats.ttest_rel(so[0,:,q],so[1,:,q]).statistic,2) for q in range(3)],(s[0]>s[1]).sum(),[round(100*c.auc(c.isc_by_story(r,side,x)[:,:3].sum(1),side==x),2) for x in('left','right')],'fig5 rho %.3f p1 %.3f'%stats.spearmanr(g,s[0]-s[1],alternative='greater'),'group pair rho %.3f'%stats.spearmanr(gg,s[0]-s[1]).statistic)
E
timeout 400 $TMPDIR/v13/bin/python $TMPDIR/var.py; date -u
```

```
Sat Dec 26 12:12:33 UTC 2026
 Therefore, it can be concluded that all ISC same and 87.8% of the ISC other scores represent correlations above chance. We also explored whether the effect of attention could be confirmed on individual ISC component values (see Figure 3B ). Components are per definition independent from each other ( Parra et al.
 indicates significance at p &lt; 0.001. (C) Forward model of the three most correlating components. The rows represent each component starting from the strongest in descending order. The first column contains data from all participants combined. The second and third column exclusively contain data from participants that attended to the left or right story, respectively. Channel weights which indicate channels that contribute most to the correlations between participants are indicated by color. To test whether ISC scores are not merely chance-level correlations, ISC scores were compared against the chance-level distribution. As depicted in Figure 3A none of the ISC same scores and only five individual ISC other scores were within the 95th percentile range of the random distribution. Therefore, it can be concluded that all ISC same and 87.8% of the ISC other scores represent correlations above chance. We also explored whether the effect of attention could be confirmed on individual ISC component values (see Figure 3B ). Components are per definition independent from each other ( Parra et al., 2019 ) and previous work has emphasized that the three components which contribute to ISC scores may reflect distinct neural processes ( Dmochowski et al., 2012 ; Cohen and Parra, 2016 ; Ki et al., 2016 ). We found that correlations of the same and other condition were significantly different from each other on the first (V = 858, p &lt; 0.001, r = 0.865), second [ t (40) = 8.077, p &lt; 0.001, Cohen’s d = 1.75], and third [ t (40) = 6.79, p &lt; 0.001, Cohen’s d = 1.34] component, even after correcting for multiple comparison (α = 0.05/3). 
[... 9 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/aa17a7254d2b9e51a05ea289c7ee8f4f/dataviz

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
. $TMPDIR/env.sh; python3 - <<'E'
p='entries/holtze-2022/ceegrid.py'
s=open(p).read()
a=s.index('@numba.njit(fastmath={"contract", "nsz"})\ndef _solve'); b=s.index("@numba.njit\ndef _score")
s=s[:a]+'''_dposv = ctypes.CFUNCTYPE(None, *[ctypes.c_void_p] * 8)(get_cython_function_address("scipy.linalg.cython_lapack",
                                                                                    "dposv"))


@numba.njit
def _solve(a, b, reg, lams):
    """(a + lam * reg) w = b for every lam, by Cholesky (LAPACK dposv). Returns n by lams, and success."""
    n = len(b)
    w, f, x = np.empty((n, len(lams))), np.empty((n, n)), np.empty(n)
    up, size, one = np.array([85], np.uint8), np.array([n], np.int32), np.array([1], np.int32)
    info, ok = np.zeros(1, np.int32), True
    for q in range(len(lams)):
        for i in range(n):
            x[i] = b[i]
            for j in range(n):
                f[i, j] = a[i, j] + lams[q] * reg[i, j]
        _dposv(up.ctypes, size.ctypes, one.ctypes, f.ctypes, size.ctypes, x.ctypes, size.ctypes, info.ctypes)
        ok &= info[0] == 0
        w[:, q] = x
    return w, ok


'''+s[b:]
s=s.replace("import io\nimport json\n","import ctypes\nimport io\nimport json\n",1).replace("import zlib\nfrom con","import zlib\nfrom con").replace("import numba\n","import numba\n",1).replace("from scipy import fft as sfft","from numba.extending import get_cython_function_address\nfrom scipy import fft as sfft",1)
s=s.replace("_MAXMEM = 64\n","").replace("def asr(x, cutoff=10):","def asr(x, cutoff=10, memory=64):").replace("_MAXMEM","memory")
s=s.replace('''    Returns the data and the share of samples used for calibration."""''','''    memory (MB) sets the block lengths of calibration and processing: 64 in version 2.4; earlier versions took the
    computer's free memory. Returns the data and the share of samples used for calibration."""''')
s=s.replace('''        out["isc"], out["isc_code"] = isc_prepare(first), isc_prepare(first, methods_order=False)
''','''        out["isc"], out["isc_code"] = isc_prepare(first), isc_prepare(first, methods_order=False)
        for memory in MEMORY_VARIANTS:
            other, _ = asr(clean_drifts(raw[:, 0]), memory=memory)
            out[f"isc_{memory}"], out[f"isc_code_{memory}"] = isc_prepare(other), isc_prepare(other, False)
''')
s=s.replace('''def block_onsets(events):''','''MEMORY_VARIANTS = (512, 100000)      # MB, for asr; the second leaves the data in one piece


def block_onsets(events):''')
s=s.replace('''def run_pool(func''','''def gain(job):
    """Attended and ignored correlations per segment for one window and lambda, Pearson and Spearman, from the
    reconstructions themselves. data: channels, segments, samples."""
    data, att, ign, (window, lam) = job
    x, (lo, hi) = data.astype(float), WINDOWS[window]
    c, n_seg, n = x.shape
    lagged = np.zeros((n_seg, n, 1 + c * (hi - lo + 1)))
    lagged[:, :, 0] = 1
    for i, lag in enumerate(range(lo, hi + 1)):
        rows, src = slice(max(lag, 0), n + min(lag, 0)), slice(max(-lag, 0), n - max(lag, 0))
        lagged[:, rows, 1 + c * i:1 + c * (i + 1)] = x[:, :, src].transpose(1, 2, 0)
    with threadpool_limits(1):
        cxx, cxy = np.einsum("sti,stj->sij", lagged, lagged, optimize=True), np.einsum("sti,st->si", lagged, att)
        reg = LAMBDAS[lam] * _regmat(lagged.shape[2])
        out = np.empty((2, 2, n_seg))        # Pearson or Spearman; attended or ignored; segment
        for s in range(n_seg):
            pred = lagged[s] @ np.linalg.solve(cxx.sum(0) - cxx[s] + reg, cxy.sum(0) - cxy[s])
            for e, env in enumerate((att[s], ign[s])):
                out[:, e, s] = np.corrcoef(pred, env)[0, 1], stats.spearmanr(pred, env).statistic
    return out


def beep_response(job):
    """Mean response to the beeps before the experiment, 1 to 20 Hz, linked mastoids, -200 to 500 ms at 500 Hz.

    Beeps with any channel above 100 uV are left out. Returns the mean (samples, channels) and the number kept."""
    files, sub, events, channels = job
    onsets = np.round(events.onset[events.value == "beep"].values * FS).astype(int)
    first = onsets[0] - 3 * FS
    x = read_samples(files, sub, first, onsets[-1] + 3 * FS).astype(float)
    x -= 0.5 * x[:, [channels.index("L04b")]]
    x = signal.sosfiltfilt(signal.butter(3, [1, 20], "band", fs=FS, output="sos"), x, axis=0)
    epochs = np.stack([x[o - first - 100:o - first + 250] for o in onsets])
    epochs -= epochs[:, 50:100].mean(1, keepdims=True)
    good = np.abs(epochs).max((1, 2)) < 100
    return epochs[good].mean(0) if good.sum() >= 5 else np.full(epochs.shape[1:], np.nan), int(good.sum())


def audio_envelope(files, name):
    """01_AAD_04: the envelope of one audio file of an earlier snapshot, at 64 Hz."""
    rate, wav = scipy.io.wavfile.read(io.BytesIO(read(files, name)))
    wav = wav.astype(float)
    env = np.abs(signal.hilbert(wav / wav.std(ddof=1), sfft.next_fast_len(len(wav)))[:len(wav)])
    return signal.resample_poly(signal.filtfilt(*signal.butter(3, 8 / (rate / 2)), env), 1, rate // FS_AAD), rate


def run_pool(func''').replace("import scipy.io\n","import scipy.io\nimport scipy.io.wavfile\n")
open(p,'w').write(s)
E
sed -n 1,75p entries/holtze-2022/ceegrid.py | grep -n import; date -u
cat > $TMPDIR/ck.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.environ['R']+'/entries/holtze-2022')
import ceegrid as c, numpy as np
T=os.environ['TMPDIR']; people,env,out=pickle.load(open(T+'/one0.pkl','rb')); o=out[0]; D=pickle.load(open(T+'/dec.pkl','rb'))
att,ign=c.select_envelopes(env,people.loc[o['sub']].attended_ch,o['blocks'])
r=c.gain((o['aad_asr'][0],att,ign,(14,3))); i=list(people.index).index(o['sub'])
print('gain vs crossval',np.abs(r[0]-D['asr',0]['r'][i][:,14,3]).max()); d=c.decode((o['aad_asr'][0],att,ign,None)); print(np.abs(d['r']-D['asr',0]['r'][i]).max())
t=time.time(); f=c.list_files('1.0.1'); fs2=c.list_files()
for k in ('1_1','2_3'):
    e,rate=c.audio_envelope(f,f'stimuli/Stream_{k}_fs32k.wav'); s=env[int(k[0]),int(k[2])]; n=min(len(e),len(s)); print(k,rate,len(e),len(s),np.abs(e[:n]-s[:n]).max(),np.corrcoef(e[:n],s[:n])[0,1])
print(time.time()-t); _,events,channels,_=c.load_metadata(fs2); x,n=c.beep_response((fs2,'sub-001',events['sub-001'],channels['sub-001'])); print(x.shape,n)
E
timeout 170 $TMPDIR/v13/bin/python $TMPDIR/ck.py
```

```
21:import ctypes
22:import io
23:import json
24:import multiprocessing
25:import urllib.request
26:import zlib
27:from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
29:import numba
30:import numpy as np
31:import pandas as pd
32:import scipy.io
33:import scipy.io.wavfile
34:from numba.extending import get_cython_function_address
35:from scipy import fft as sfft
36:from scipy import linalg, signal, special, stats
37:from scipy.interpolate import PchipInterpolator
38:from threadpoolctl import threadpool_limits
Sat Dec 26 12:14:58 UTC 2026
gain vs crossval 3.320321240174451e-09
7.446122191057114e-09
[... 4 more lines not kept]
```

**Agent**

Everything still agrees after the solver swap, and the stored envelopes match envelopes recomputed from the version 1.0.1 audio. Now building the notebook.

**Agent calls Bash**

```bash
grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/aa17a7254d2b9e51a05ea289c7ee8f4f/dataviz/references/palette.md | head -45; date -u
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
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/build.py <<'PYEOF'
import nbformat as nbf, os, sys
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n'))
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
exec(open(os.environ['TMPDIR']+'/nb/cells.py').read())
nb=nbf.v4.new_notebook(cells=cells)
nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,'entries/holtze-2022/reproduce_holtze_2022.ipynb')
PYEOF
cat > $TMPDIR/nb/cells.py <<'PYEOF'
md(r'''
# Reproducing Holtze et al. (2022) from OPENNEURO:ds004015
@@HEADER@@
''')
code(r'''
import collections
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import ceegrid as cg

BLUE, AQUA, INK, MUTED = "#2a78d6", "#1baf7a", "#0b0b0b", "#898781"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED, "font.size": 9,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.labelcolor": INK, "legend.frameon": False})
OFFSETS = (0, 1000, 2000, 3000, 4000)
t_start = time.time()

files = cg.list_files()
people, events, channels, env = cg.load_metadata(files)
subs = list(people.index)
n_sub = len(subs)
side = people.attended_ch.values
study = people.orig_study.values
blocks = people[["first_bl", "second_bl", "third_bl"]].values
seeds = [cg.seed("fig4b-entropy-decreases", k) for k in OFFSETS]
print(f"OpenNeuro {cg.DATASET}, snapshot {cg.VERSION}: {len(files)} files, {n_sub} participants")
''')
code(r'''
t0 = time.time()
done = cg.run_pool(cg.process, [(files, s, people.loc[s], events[s], channels[s], seeds) for s in subs])
print(f"three blocks of {len(done)} participants read and preprocessed in {(time.time() - t0) / 60:.1f} min")
''')
md(r'''
## Data check

Each check of the metadata against the values is stated under its output.
''')
code(r'''
print("Participants by study and attended side:")
print(pd.crosstab(people.orig_study, people.attended_ch, margins=True).to_string())
print(f"Women: {(people.gender == 'f').sum()}; mean age {people.age.mean():.1f} years (paper: 36, 25 females, 23.6 years)")

rows = []
for i, (s, d) in enumerate(zip(subs, done)):
    e = events[s]
    starts = cg.block_onsets(e)
    n = files[cg.eeg_name(s, "eeg.fdt")]["size"] // (4 * cg.N_REC)
    chosen = starts[blocks[i] - 1]
    gaps = e.onset[e.value == "boundary"].values * cg.FS
    names = e[e.value.isin(["omni", "beam"])]
    kinds = {names.value[(names.onset * cg.FS > a) & (names.onset * cg.FS < a + 600 * cg.FS)].iloc[0]
             for a in chosen[1:]} if len(names) else set()
    rows.append(dict(sub=s, study=study[i], side=side[i], blocks=d["blocks"], markers=len(starts), minutes=n / 500 / 60,
                     fits=bool((chosen + 605 * cg.FS <= n).all()),
                     gap_inside=any(a - 2500 <= g <= a + 605 * cg.FS for a in chosen for g in gaps),
                     later_blocks="/".join(kinds) or "-", sd_uV_max=d["sd_raw"].max(), abs_uV_max=d["max_abs"].max(),
                     asr_changed=d["changed"], asr_calibration=d["calibration"]))
checks = pd.DataFrame(rows)
print("\nPer participant (sd and maximum over 16 channels, before any filter; asr_changed is the share of samples ASR altered):")
print(checks.round(2).to_string(index=False))
info = cg.read_mat(files, "sourcedata/subj_info.mat")["subj_info"]
same = all(list(r["selected_bl"]) == list(b) and (r["attended_ch"] == 1) == (a == "left") for r, b, a in zip(info, blocks, side))
print("\nparticipants.tsv agrees with sourcedata/subj_info.mat on blocks and side (1 = left):", same)
print("Channel names and order the same in all recordings:", len({tuple(c) for c in channels.values()}) == 1)
print("Blocks 2 to 5 used, Jaeger study:", dict(sorted(collections.Counter(blocks[study == "jaeger2020"][:, 1:].ravel().tolist()).items())))
print("Envelope lengths at 64 Hz (s):", {k: round(len(v) / 64, 1) for k, v in env.items()})

x = np.stack([d["isc"][:, ::25].ravel() for d in done])
c = np.corrcoef(x)[np.triu_indices(n_sub, 1)]
print(f"Largest correlation between two participants' first blocks: {np.abs(c).max():.3f}; "
      f"distinct recording sizes: {len({files[cg.eeg_name(s, 'eeg.fdt')]['size'] for s in subs})} of {n_sub}")
''', 'sanity')
md(r'''
All 36 participants, their attended side and the selected blocks are there, and the counts by sex and the mean
age are the paper's. Every selected block fits inside its recording with no break in it, and the later blocks of
the Holtze study are all in the omnidirectional (equally loud) condition. No recording is deposited twice. The
channel files say microvolts; standard deviations of 30 to 2300 before any filter fit that, given drifts.
''')
code(r'''
print("StartTrigger markers at the last sample of the recording (not real block onsets):")
for s in subs:
    e = events[s]
    n = files[cg.eeg_name(s, "eeg.fdt")]["size"] // (4 * cg.N_REC)
    starts = cg.block_onsets(e)
    late = starts >= n - cg.FS
    if late.any():
        print(f"  {s}: {late.sum()} of {len(starts)} markers at {starts[late][0] / cg.FS:.3f} s; recording lasts {n / cg.FS:.3f} s")
''', 'finding-clamped-markers')
code(r'''
t0 = time.time()
beeps = cg.run_pool(cg.beep_response, [(files, s, events[s], channels[s]) for s in subs])
t = (np.arange(350) - 100) * 2
names = channels[subs[0]]
used = [i for i, n in enumerate(names) if n not in ("L04a", "L04b")]
window = (t >= 60) & (t <= 250)
print("Mean response to the 20 beeps, relative to the archived beep markers (window 60 to 250 ms):")
for st in cg.STUDIES:
    mean = np.nanmean([b[0] for b, k in zip(beeps, study) if k == st], 0)
    peak = {n: int(t[window][mean[window, names.index(n)].argmin()]) for n in ("L01", "L02", "L04", "R01", "R02", "R04")}
    spread = mean[:, used].std(1)
    print(f"  {st}: N1 trough (ms) {peak}, median {np.median(list(peak.values())):.0f}; largest spread over channels at "
          f"{t[window][spread[window].argmax()]} ms; participants with 5 or more clean beeps: "
          f"{sum(b[1] >= 5 for b, k in zip(beeps, study) if k == st)}")
print("Delays the Methods give: Jaeger 54 ms, Holtze 70 ms")
print("README or sidecars mention a delay or shift:",
      any(w in (cg.read(files, "README") + cg.read(files, cg.eeg_name(subs[0], "events.json"))
                + cg.read(files, cg.eeg_name(subs[0], "eeg.json"))).decode().lower() for w in ("delay", "shift", "latency")))
''', 'finding-delay-undocumented')
md(r'''
**Open detail D1, the delay.** The Methods shift the EEG by 54 ms (Jaeger) and 70 ms (Holtze) so that the N1 to
the beeps falls at the latency seen in the cap EEG ("Preprocessing": "shifted the cEEGrid data to align the N1
latency of the cEEGrid data to the N1 latency observed in the cap-EEG"). The code applies no shift and the
dataset does not mention one. In the archived files the N1 follows the beep markers by about 105 ms in both
studies. Uncorrected markers would put it at about 160 and 175 ms, 16 ms apart. The data therefore support
reading (a), that the archived markers are already corrected. Reading (b), a further shift, is run beside it.
''')
code(r'''
old, new = cg.list_files("1.0.1"), files
audio = sorted(f for f in old if f.endswith(".wav"))
print(f"Audio files in 1.0.1: {len(audio)}; in {cg.VERSION}: {sum(f.endswith('.wav') for f in new)}")
print("Other files that differ between 1.0.1 and 1.0.2:",
      sorted(f for f in set(old) | set(new) if not f.endswith(".wav") and (old.get(f) or {}).get("id") != (new.get(f) or {}).get("id")))
print("README mentions the envelope files:", "envelope" in cg.read(files, "README").decode().lower())
for a, b in ((1, 1), (2, 3)):
    made, rate = cg.audio_envelope(old, f"stimuli/Stream_{a}_{b}_fs32k.wav")
    kept = env[a, b]
    n = min(len(made), len(kept))
    print(f"  stream {a} block {b}: envelope from the 1.0.1 audio ({rate} Hz) against the stored one, "
          f"r = {np.corrcoef(made[:n], kept[:n])[0, 1]:.6f}, largest difference {np.abs(made[:n] - kept[:n]).max():.4f}")
''', 'finding-audio-removed')
md(r'''
The files `stimuli/Mirkovic2016_<stream>_<block>.mat` hold the 64 Hz envelopes that the paper's code computes
from the audio (01_AAD_04), checked here on two of the ten against the audio that version 1.0.1 still held. The
analysis below uses the stored envelopes, so it does not depend on the removed files.
''')
code(r'''
def bad_label(cols):
    return ", ".join(cols) if cols else "-"


sfx = {k: cg.eeg_name(subs[0], k) for k in ("events.json", "channels.tsv")}
levels = cg.json.loads(cg.read(files, sfx["events.json"]))["value"]["Levels"]
seen = sorted({v for e in events.values() for v in e.value.unique()})
print("Event values without a description:", [v for v in seen if v not in levels])
print("Durations in events.tsv:", sorted({float(v) for e in events.values() for v in e.duration.dropna().unique()}),
      "; unit in events.json:", cg.json.loads(cg.read(files, sfx["events.json"]))["duration"]["Units"])
print("BIDSVersion:", cg.json.loads(cg.read(files, "dataset_description.json"))["BIDSVersion"])
print("trial_type, response_time and stim_file are all n/a:",
      all(e[["trial_type", "response_time", "stim_file"]].isna().all(None) for e in events.values()))
''', 'finding-event-metadata')
md(r'''
## Speech envelope tracking

The decoder is that of the paper's code: mTRF-Toolbox 2.1, 47 time lag windows by 11 values of lambda. While this
entry was prepared, the decoder and the artifact correction of `ceegrid.py` were compared with the original
MATLAB sources of mTRF-Toolbox 2.1 and clean_rawdata 2.4, run in GNU Octave on one participant; the largest
differences were of the order of 1e-11 in the correlations and 1e-8 uV in the cleaned data. Those comparisons are
not run here.
''')
code(r'''
t0 = time.time()
envs = [cg.select_envelopes(env, side[i], d["blocks"]) for i, d in enumerate(done)]
cg.decode((done[0]["aad_asr"][0], *envs[0], None))      # compile before the processes start

decoded = {}
for data in ("asr", "raw"):
    for delay in (0, 1):
        got = cg.run_pool(cg.decode, [(d["aad_" + data][delay], *e, None) for d, e in zip(done, envs)])
        decoded[data, delay] = {k: np.stack([g[k] for g in got]) for k in ("hits", "mse", "r")}


def group(d):
    w, l = cg.group_choice(d["hits"])
    return w, l, d["hits"][:, w, l] / 30 * 100


def individual(d):
    pick = [cg.individual_choice(h, m) for h, m in zip(d["hits"], d["mse"])]
    return pick, np.array([h[p] for h, p in zip(d["hits"], pick)]) / 30 * 100


READING = {0: "(a) markers already corrected", 1: "(b) shifted by 54 and 70 ms"}
print(f"decoding took {(time.time() - t0) / 60:.1f} min")
''')
code(r'''
# Clock and labels: the attended envelope of the right minute against that of a minute seven segments later.
w, l, acc = group(decoded["asr", 0])
control = cg.run_pool(cg.decode, [(d["aad_asr"][0], e[0], np.roll(e[0], 7, 0), None) for d, e in zip(done, envs)])
right_minute = np.array([k["hits"][w, l] for k in control])
print("Segments (of 30) whose reconstruction fits its own minute better than another minute of the attended story:")
print(f"  mean {right_minute.mean():.1f}, range {right_minute.min()} to {right_minute.max()}; "
      f"participants with fewer than 20 (exact binomial threshold): {[s for s, k in zip(subs, right_minute) if k < 20]}")
per_block = np.array([(k["r"][0, w, l] > k["r"][1, w, l]).reshape(3, 10).sum(1) for k in control])
print("  by selected block (mean of 10 segments):", per_block.mean(0).round(1))
print(f"Attended against ignored story: participants with fewer than 15 of 30 right: {[s for s, k in zip(subs, acc) if k < 50]}")
''', 'sanity')
md(r'''
@@CLOCK@@
''')
md(r'''
### fig2a-decoding-above-chance

> Removing artifacts with ASR resulted in a grand average decoding accuracy of 72.13%
''')
code(r'''
wald, exact = 100 * cg.adjusted_wald(30), 100 * (stats.binom.ppf(0.95, 30, 0.5) + 1) / 30
print(f"Chance: {wald:.1f}% (adjusted Wald, as in the code), {exact:.1f}% (exact binomial, 20 of 30)")
for delay in (0, 1):
    w, l, acc = group(decoded["asr", delay])
    print(f"\nD1 {READING[delay]}: window {cg.TLAG_MIN[w]} to {cg.TLAG_MAX[w]} ms, lambda {cg.LAMBDAS[l]:g}")
    print(f"  accuracy {acc.mean():.2f}% (paper 72.13), range {acc.min():.1f} to {acc.max():.1f}, sd {acc.std(ddof=1):.1f}")
    print(f"  participants above {wald:.1f}%: {(acc > wald).sum()}; at or above {exact:.1f}%: {(acc >= exact - 1e-9).sum()} of {n_sub}")
    print("  by study:", {k: round(acc[study == k].mean(), 2) for k in cg.STUDIES})

pick, _ = individual(decoded["asr", 0])
w, l, acc = group(decoded["asr", 0])
rho = cg.run_pool(cg.gain, [(d["aad_asr"][0], *e, (w, l)) for d, e in zip(done, envs)])
print(f"\nVariant, Spearman in place of Pearson at the same pair: {np.mean([(g[1, 0] > g[1, 1]).mean() for g in rho]) * 100:.2f}%")
''', 'claim:fig2a-decoding-above-chance')
md("@@R:fig2a-decoding-above-chance@@")
md(r'''
### fig2a-asr-no-effect

> When performing speech envelope tracking without artifact correction, the grand average decoding accuracies
> reached 71.3% ... Removing artifacts with ASR resulted in a grand average decoding accuracy of 72.13%, which
> was, however, not significantly higher
''')
code(r'''
for delay in (0, 1):
    out = {}
    for data in ("raw", "asr"):
        w, l, out[data] = group(decoded[data, delay])
        print(f"D1 {READING[delay]}, {'with' if data == 'asr' else 'without'} ASR: {out[data].mean():.2f}% "
              f"(window {cg.TLAG_MIN[w]} to {cg.TLAG_MAX[w]} ms, lambda {cg.LAMBDAS[l]:g})")
    z, p, n = cg.signed_rank(out["raw"], out["asr"])
    print(f"  with minus without: {(out['asr'] - out['raw']).mean():+.2f} points; Z = {z:.2f}, p = {p:.2f}, {n} non-zero differences "
          "(paper Z = 0.84, p = 0.4)")
w, l = list(cg.TLAG_MIN).index(95), list(cg.LAMBDAS).index(0.01)
fixed = {k: decoded[k, 0]["hits"][:, w, l] / 30 * 100 for k in ("raw", "asr")}
z, p, n = cg.signed_rank(fixed["raw"], fixed["asr"])
print(f"Variant, 95 to 140 ms and 0.01 for both: {fixed['raw'].mean():.2f}% without, {fixed['asr'].mean():.2f}% with, Z = {z:.2f}, p = {p:.2f}")
''', 'claim:fig2a-asr-no-effect')
md("@@R:fig2a-asr-no-effect@@")
md(r'''
### fig2b-group-hyperparameters

> the group-level chosen time lag window from 95 to 140 ms and a regularization parameter of 10^-2 were used
''')
code(r'''
for delay in (0, 1):
    mean = decoded["asr", delay]["hits"].sum(0)
    w, l = cg.group_choice(decoded["asr", delay]["hits"])
    a, b = list(cg.TLAG_MIN).index(95), list(cg.LAMBDAS).index(0.01)
    print(f"D1 {READING[delay]}: best {cg.TLAG_MIN[w]} to {cg.TLAG_MAX[w]} ms, lambda {cg.LAMBDAS[l]:g}, "
          f"{mean[w, l]} of 1080 segments ({mean[w, l] / 10.8:.2f}%)")
    print(f"  reported pair: {mean[a, b]} segments ({mean[a, b] / 10.8:.2f}%), {mean[w, l] - mean[a, b]} below the best; "
          f"pairs above it: {(mean > mean[a, b]).sum()} of {mean.size}")
    table = pd.DataFrame(mean[a - 3:a + 4] / 10.8, index=[f"{m} to {m + 45}" for m in cg.TLAG_MIN[a - 3:a + 4]],
                         columns=[f"{v:g}" for v in cg.LAMBDAS])
    print(table.round(2).to_string())

grid = decoded["asr", 0]["hits"].mean(0) / 30 * 100
fig, ax = plt.subplots(figsize=(8, 3))
im = ax.pcolormesh((cg.TLAG_MIN + cg.TLAG_MAX) / 2, np.arange(-5, 6), grid.T, cmap="Blues", shading="nearest")
ax.plot(117.5, -2, "s", mfc="none", mec=INK, ms=9, label="paper's pair")
w, l = cg.group_choice(decoded["asr", 0]["hits"])
ax.plot((cg.TLAG_MIN[w] + cg.TLAG_MAX[w]) / 2, l - 5, "o", mfc="none", mec=INK, ms=6, label="best here")
ax.set(xlabel="centre of the time lag window (ms)", ylabel="log10 lambda", title="Grand average decoding accuracy, reading (a)")
ax.legend(loc="upper left", bbox_to_anchor=(1.15, 1))
fig.colorbar(im, label="%")
plt.show()
print(f"Range of the map: {grid.min():.1f} to {grid.max():.1f}%")
''', 'claim:fig2b-group-hyperparameters')
md("@@R:fig2b-group-hyperparameters@@")
md(r'''
### figs1-asr-power-change

> the change in spectral power (8-12 Hz) due to ASR was less than ±0.1 dB in 73.41% of all 1-s segments. In only
> 6.12% of all 1-s segments, the spectral power was changed more than ±3 dB
''')
code(r'''
for band in ("2-8 Hz", "8-12 Hz"):
    per = np.stack([d["power"][band] for d in done])
    v = per.ravel()
    print(f"{band}: {len(v)} segments; below 0.1 dB {100 * (np.abs(v) < 0.1).mean():.2f}% (paper 73.41); "
          f"above 3 dB {100 * (np.abs(v) > 3).mean():.2f}% (paper 6.12); range {v.min():.1f} to {v.max():.1f} dB")
    print(f"  per participant, below 0.1 dB: {100 * (np.abs(per) < 0.1).mean(1).min():.0f} to {100 * (np.abs(per) < 0.1).mean(1).max():.0f}%")
''', 'claim:figs1-asr-power-change')
md("@@R:figs1-asr-power-change@@")
md(r'''
### fig2c-individual-hyperparameters-better

> Using individually chosen hyperparameters instead of group level chosen ones significantly increased the
> decoding accuracies to 82.59%
''')
code(r'''
for delay in (0, 1):
    _, _, acc = group(decoded["asr", delay])
    pick, ind = individual(decoded["asr", delay])
    z, p, n = cg.signed_rank(acc, ind)
    print(f"D1 {READING[delay]}: individual {ind.mean():.2f}% (paper 82.59), group {acc.mean():.2f}%, Z = {z:.2f}, p = {p:.1e}, "
          f"{n} non-zero differences (paper Z = 5.04)")
    print(f"  participants lower with individual hyperparameters: {(ind < acc - 1e-9).sum()}; by study:",
          {k: round(ind[study == k].mean(), 2) for k in cg.STUDIES})
    lo = np.array([cg.TLAG_MIN[q[0]] for q in pick])
    print(f"  chosen window starts: quartiles {np.percentile(lo, [25, 50, 75])} ms, range {lo.min()} to {lo.max()}")
''', 'claim:fig2c-individual-hyperparameters-better')
md("@@R:fig2c-individual-hyperparameters-better@@")
md(r'''
### fig2d-nested-cv-group-better

> when further controlling for overfitting with nested cross-validation the decoding accuracies dropped
> substantially and the group-level chosen hyperparameters outperformed those of individually chosen
> hyperparameters

Held-out segments are drawn per participant (Methods) under the claim's seed and four more. The code's single
draw for all participants uses a second generator (seed plus 1).
''')
code(r'''
t0 = time.time()
CLAIM = "fig2d-nested-cv-group-better"


def draw(seed, per_participant=True):
    rng = np.random.default_rng(seed)
    if per_participant:
        return np.array([[rng.permutation(30)[:10] for _ in range(50)] for _ in range(n_sub)])
    return np.repeat(np.array([rng.permutation(30)[:10] for _ in range(50)])[None], n_sub, 0)


draws = [draw(cg.seed(CLAIM, k)) for k in OFFSETS] + [draw(cg.seed(CLAIM, 1), False)]
got = cg.run_pool(cg.decode, [(d["aad_asr"][0], *e, [q[i] for q in draws]) for i, (d, e) in enumerate(zip(done, envs))])
got_b = cg.run_pool(cg.decode, [(d["aad_asr"][1], *e, [draws[0][i]]) for i, (d, e) in enumerate(zip(done, envs))])


def nested_accuracy(results):
    hits, test, err, first = (np.stack([r[k] for r in results]) for k in range(4))
    out, pairs = np.zeros((3, n_sub, 50)), []
    for d in range(50):
        w, l = cg.group_choice(hits[:, d])
        pairs.append((int(cg.TLAG_MIN[w]), float(cg.LAMBDAS[l])))
        out[0, :, d] = test[:, d, w, l]
        for s in range(n_sub):
            out[1, s, d] = test[(s, d) + cg.individual_choice(hits[s, d], err[s, d])]
            out[2, s, d] = test[(s, d) + cg.individual_choice(hits[s, d], first[s, d])]
    return out.mean(2) * 10, pairs


_, _, standard = group(decoded["asr", 0])
_, standard_ind = individual(decoded["asr", 0])
labels = [f"per participant, seed + {k}" for k in OFFSETS] + ["same for all (code)", "reading (b) of D1, seed + 0"]
for name, results in zip(labels, [[g["nested"][k] for g in got] for k in range(6)] + [[g["nested"][0] for g in got_b]]):
    acc, pairs = nested_accuracy(results)
    z, p, _ = cg.signed_rank(acc[0], acc[1])
    z2, p2, _ = cg.signed_rank(acc[0], acc[2])
    print(f"{name}: group {acc[0].mean():.2f}%, individual {acc[1].mean():.2f}%, Z = {z:.2f}, p = {p:.2g}; "
          f"group higher in {(acc[0] > acc[1]).sum()} of {n_sub}; with the code's tie-break {acc[2].mean():.2f}%, Z = {z2:.2f}, p = {p2:.2g}")
    if name == labels[0]:
        first_acc = acc
        print("  group pairs chosen most often (window start in ms, lambda):", collections.Counter(pairs).most_common(4))
        print("  by study, group and individual:", {k: acc[:2, study == k].mean(1).round(2).tolist() for k in cg.STUDIES})
print(f"\nStandard cross-validation: group {standard.mean():.2f}%, individual {standard_ind.mean():.2f}% (paper's nested test: Z = -3.88, p < 0.001)")

fig, axes = plt.subplots(1, 3, figsize=(9, 3), sharey=True)
_, _, raw_acc = group(decoded["raw", 0])
panels = [("Artifact correction", ("without", "with"), raw_acc, standard, 30),
          ("Standard cross-validation", ("group", "individual"), standard, standard_ind, 30),
          ("Nested cross-validation", ("group", "individual"), first_acc[0], first_acc[1], 10)]
for ax, (title, names, a, b, n) in zip(axes, panels):
    ax.plot([0, 1], [a, b], color=MUTED, lw=0.5, alpha=0.6)
    ax.plot([0] * n_sub, a, "o", color=BLUE, ms=4)
    ax.plot([1] * n_sub, b, "o", color=AQUA, ms=4)
    ax.plot([-0.15, 0.15], [a.mean()] * 2, color=INK, lw=2)
    ax.plot([0.85, 1.15], [b.mean()] * 2, color=INK, lw=2)
    ax.axhline(100 * cg.adjusted_wald(n), color=MUTED, lw=1, ls="--")
    ax.set(title=title, xticks=[0, 1], xticklabels=names, xlim=(-0.4, 1.4), ylim=(30, 105))
axes[0].set_ylabel("decoding accuracy (%)")
plt.tight_layout()
plt.show()
low = min(v.min() for p in panels for v in p[2:4])
print(f"Black bars: means; dashed: chance as in the code. Plotted values range from {low:.1f} to {standard_ind.max():.1f}%.")
print(f"nested cross-validation took {(time.time() - t0) / 60:.1f} min")
''', 'claim:fig2d-nested-cv-group-better')
md("@@R:fig2d-nested-cv-group-better@@")
md(r'''
## Intersubject correlation

The Methods filter from 1 to 40 Hz and then down-sample; this order is the main result. The code down-samples
before the high-pass filter, which is the variant. ASR works through the data in blocks whose length follows from
a memory setting. Version 2.4 of clean_rawdata, the one the paper names, uses 64 MB; earlier versions took the
free memory of the computer. The settings of 512 MB and of one single block are shown as variants.
''')
code(r'''
VARIANTS = {"isc": "Methods' filter order", "isc_code": "code's filter order",
            "isc_512": "Methods' order, ASR memory 512 MB", "isc_code_512": "code's order, ASR memory 512 MB",
            "isc_100000": "Methods' order, ASR in one block", "isc_code_100000": "code's order, ASR in one block"}
first_block = {k: np.stack([d[k] for d in done]) for k in VARIANTS}
cov = {k: cg.isc_covariance(v) for k, v in first_block.items()}
isc = {k: cg.isc_same_other(v, side) for k, v in cov.items()}            # same or other, participant, component
total = {k: v[..., :3].sum(-1) for k, v in isc.items()}


def t_line(a, b):
    r = stats.ttest_rel(a, b)
    return f"same {a.mean():.5f}, other {b.mean():.5f}, t = {r.statistic:.2f}, p = {r.pvalue:.2g}"
''')
md(r'''
### fig3a-isc-same-higher

> ISC scores were significantly higher for participants attending to the same audio book than for those attending
> to different audio books ( Figures 3A,C ). This was the case for the ISC sum scores
''')
code(r'''
for k, name in VARIANTS.items():
    print(f"{name}: {t_line(*total[k])}")
print("(paper t = 8.24, p < 0.001)")
for st in cg.STUDIES:
    print(f"  {st}, Methods' order: {t_line(*total['isc'][:, study == st])}")
''', 'claim:fig3a-isc-same-higher')
md("@@R:fig3a-isc-same-higher@@")
md(r'''
### fig3a-isc-same-higher-33-of-36

> the ISC sum scores were higher in the same than in the other condition for 33 out of 36 participants
''')
code(r'''
for k, name in VARIANTS.items():
    d = total[k][0] - total[k][1]
    print(f"{name}: higher in {(d > 0).sum()} of {n_sub}; not higher: {[subs[i] for i in np.flatnonzero(d <= 0)]}")
''', 'claim:fig3a-isc-same-higher-33-of-36')
md("@@R:fig3a-isc-same-higher-33-of-36@@")
md(r'''
### fig3c-components-1-2-higher

> as well as for the ISC scores of the first two components
''')
code(r'''
for k, name in VARIANTS.items():
    for c in (0, 1):
        print(f"{name}, component {c + 1}: {t_line(*isc[k][:, :, c])}")
print("(paper t = 7.93 and 6.2, p < 0.001)")
''', 'claim:fig3c-components-1-2-higher')
md("@@R:fig3c-components-1-2-higher@@")
md(r'''
### fig3c-component-3-no-difference

> For the third component there was no evidence for a difference in ISC scores between the same and other conditions
''')
code(r'''
for k, name in VARIANTS.items():
    print(f"{name}, component 3: {t_line(*isc[k][:, :, 2])}")
print("(paper t = 1.5, p = 0.14)")
''', 'claim:fig3c-component-3-no-difference')
md("@@R:fig3c-component-3-no-difference@@")
md(r'''
### fig3c-components-above-chance

> Only the ISC score of the first and second component revealed above chance level effects
''')
code(r'''
t0 = time.time()
means = isc["isc"][..., :3].mean(1)
print("Mean ISC score, components 1 to 3: same", means[0].round(5), "other", means[1].round(5))
chance_levels = {}
for k in OFFSETS:
    rng = np.random.default_rng(cg.seed("fig3c-components-above-chance", k))
    sham = np.stack([cg.isc_same_other(cg.isc_covariance(first_block["isc"], rng.integers(1, 150001, n_sub)), side)[..., :3]
                     for _ in range(100)])
    level = np.percentile(sham, 95, axis=(0, 2))
    chance_levels[k] = dict(components=level, total=np.percentile(sham.sum(-1), 95, axis=(0, 2)))
    above = means > level
    both, either = above.all(0), above.any(0)
    fits = {n: v.tolist() == [True, True, False] for n, v in (("(a) same", above[0]), ("(b) both", both), ("(c) either", either))}
    print(f"seed + {k}: chance same {level[0].round(5)}, other {level[1].round(5)}; above: same {above[0].tolist()}, "
          f"other {above[1].tolist()}; fits the claim under {[n for n, v in fits.items() if v]}")
print(f"({(time.time() - t0) / 60:.1f} min)")

fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), gridspec_kw={"width_ratios": [1, 1.6]})
a, b = total["isc"] * 1e3
axes[0].plot([0, 1], [a, b], color=MUTED, lw=0.5, alpha=0.6)
axes[0].plot([0] * n_sub, a, "o", color=BLUE, ms=4)
axes[0].plot([1] * n_sub, b, "o", color=AQUA, ms=4)
for x, v in enumerate(chance_levels[0]["total"] * 1e3):
    axes[0].plot([x - 0.25, x + 0.25], [v, v], color=INK, lw=1.5)
axes[0].set(xticks=[0, 1], xticklabels=["same", "other"], xlim=(-0.4, 1.4), ylabel="ISC sum score (1e-3)", title="Sum of three components")
for c, (color, name) in enumerate(((BLUE, "same story"), (AQUA, "other story"))):
    x = np.arange(3) + (c - 0.5) * 0.36
    axes[1].bar(x, means[c] * 1e3, 0.33, color=color, label=name)
    axes[1].hlines(chance_levels[0]["components"][c] * 1e3, x - 0.165, x + 0.165, color=INK, lw=1.5, label="chance" if c else None)
axes[1].set(xticks=range(3), xticklabels=["component 1", "component 2", "component 3"], ylabel="mean ISC score (1e-3)", title="Components")
axes[1].legend()
plt.tight_layout()
plt.show()
print(f"Sum scores range from {total['isc'].min():.4f} to {total['isc'].max():.4f}; all points shown. Black lines: chance.")
''', 'claim:fig3c-components-above-chance')
md("@@R:fig3c-components-above-chance@@")
md(r'''
### fig3b-classify-left

> Classifying whether participants attended to the left story, using their ISC sum score with participants who
> attended to the left story, yielded an accuracy of 97.83% ... Both classification accuracies were clearly above
> chance level, which was at 65.94%
''')
code(r'''
by_story = {(k, s): cg.isc_by_story(cov[k], side, s)[:, :3].sum(1) for k in VARIANTS for s in ("left", "right")}
print("Participants attending left and right:", (side == "left").sum(), (side == "right").sum())


def auc_chance(claim, offset, k="isc"):
    rng = np.random.default_rng(cg.seed(claim, offset))
    sham = []
    for _ in range(1000):
        p = rng.permutation(side)
        sham += [cg.auc(by_story[k, s], p == s) for s in ("left", "right")]
    return 100 * np.percentile(sham, 95)


def classify(story, paper):
    for k, name in VARIANTS.items():
        print(f"{name}: {100 * cg.auc(by_story[k, story], side == story):.2f}% (paper {paper})")
    print("Chance level under five seeds:", [round(auc_chance(f"fig3b-classify-{story}", q), 2) for q in OFFSETS], "(paper 65.94)")
    for st in cg.STUDIES:
        m = study == st
        print(f"  {st} participants alone: {100 * cg.auc(by_story['isc', story][m], side[m] == story):.1f}%")


classify("left", 97.83)
''', 'claim:fig3b-classify-left')
md("@@R:fig3b-classify-left@@")
md(r'''
### fig3b-classify-right

> Classifying whether participants attended to the right story, using their ISC sum score with participants who
> attended to the right story, yielded an accuracy of 80.05%.
''')
code('classify("right", 80.05)', 'claim:fig3b-classify-right')
md("@@R:fig3b-classify-right@@")
md(r'''
### figs2-patterns-similar

> Keeping in mind sign ambiguities, the spatial patterns of the left and right condition did not differ strongly
> from each other, nor from the condition-independent patterns
''')
code(r'''
xyz = cg.read_tsv(files, cg.eeg_name(subs[0], "electrodes.tsv")).set_index("name").loc[done[0]["channels"]]
sets = {"all": side != "", "left": side == "left", "right": side == "right"}


def best_order(ref, a):
    """Order and signs of a's three patterns that agree best with ref's."""
    r = np.corrcoef(ref.T, a.T)[:3, 3:]
    rows, cols = cg.linalg.LinAlgError and __import__("scipy.optimize", fromlist=["x"]).linear_sum_assignment(-np.abs(r))
    return cols, r


for k in ("isc", "isc_code"):
    maps = {n: cg.patterns(cov[k], np.flatnonzero(m))[:, :3] for n, m in sets.items()}
    maps["all"] = maps["all"] * np.sign(maps["all"][np.abs(maps["all"]).argmax(0), range(3)])
    print(f"{VARIANTS[k]}: correlation of patterns over 16 channels (rows and columns: components 1 to 3; sign is arbitrary)")
    for a, b in (("all", "left"), ("all", "right"), ("left", "right")):
        order, r = best_order(maps[a], maps[b])
        print(f"  {a} and {b}: {r.round(2).tolist()}; best match of components 1 to 3: {[int(o) + 1 for o in order]}, "
              f"|r| {[round(abs(r[i, o]), 2) for i, o in enumerate(order)]}")
    fig, axes = plt.subplots(3, 3, figsize=(9, 5.4))
    for i, n in enumerate(sets):
        for c in range(3):
            v = maps[n][:, c]
            v = v * np.sign(np.corrcoef(v, maps["all"][:, c])[0, 1])
            lim = np.abs(v).max()
            ax = axes[i, c]
            x = np.where(xyz.y > 0, -1.2 - xyz.x / 0.4, 1.2 + xyz.x / 0.4)      # left ear left, front of both inwards
            s = ax.scatter(np.where(xyz.y > 0, -1.2 + xyz.x / 0.4, 1.2 - xyz.x / 0.4), xyz.z, c=v, cmap="RdBu_r", vmin=-lim, vmax=lim, s=120,
                           edgecolors=MUTED, linewidths=0.6)
            ax.set(xticks=[], yticks=[], xlim=(-2.4, 2.4), ylim=(-0.8, 0.12))
            if i == 0:
                ax.set_title(f"component {c + 1}")
            if c == 0:
                ax.set_ylabel(f"{n} ({sets[n].sum()})")
    fig.suptitle(f"Spatial patterns, {VARIANTS[k]}: left ear on the left, front inwards; each map scaled to its own maximum")
    plt.tight_layout()
    plt.show()
''', 'claim:figs2-patterns-similar')
md("@@R:figs2-patterns-similar@@")
md(r'''
### disc-isc-less-above-chance-than-cap

> When comparing the ISC sum scores of cap-EEG with those of cEEGrid data, it becomes apparent that the cEEGrid
> based ISC sum scores are less often above chance. This is also the case for the ISC scores of the individual
> components

The cap EEG results are those printed by Rosenkranz et al. (2021), doi:10.3389/fnins.2021.685774, for 41
participants. Results: "none of the ISC same scores and only five individual ISC other scores were within the 95th
percentile range of the random distribution". Discussion: "for ISC other only the first component was clearly
above chance" and "ISC other values were found to be close to chance for the second and third component while ISC
same values are clearly above chance". The cap EEG recordings themselves are available from its authors on
request only.
''')
code(r'''
cap = {"same": dict(people=41, of=41, components=3), "other": dict(people=36, of=41, components=1)}
for k in OFFSETS:
    level = chance_levels[k]
    ours = {}
    for i, cond in enumerate(("same", "other")):
        ours[cond] = (int((total["isc"][i] > level["total"][i]).sum()), int((means[i] > level["components"][i]).sum()))
    ours["both"] = tuple(np.add(ours["same"], ours["other"]))
    print(f"chance seed + {k}: cEEGrid sum scores above chance: same {ours['same'][0]}, other {ours['other'][0]} of {n_sub}; "
          f"components above chance: same {ours['same'][1]}, other {ours['other'][1]} of 3")
    if k == 0:
        for name, c, n in (("(a) same", cap["same"], 1), ("(b) other", cap["other"], 1), ("(c) both", None, 2)):
            key = name.split()[1]
            got = ours[key]
            ref = (c["people"], c["of"], c["components"]) if c else (77, 82, 4)
            print(f"  {name}: cEEGrid {got[0]}/{n_sub * n} = {got[0] / (n_sub * n):.0%} against cap {ref[0]}/{ref[1]} = {ref[0] / ref[1]:.0%}; "
                  f"components {got[1]} against {ref[2]}; both lower: {got[0] / (n_sub * n) < ref[0] / ref[1] and got[1] < ref[2]}")
''', 'claim:disc-isc-less-above-chance-than-cap')
md("@@R:disc-isc-less-above-chance-than-cap@@")
md(r'''
## Spectral entropy

Artifactual channels are those that clean_channels flags: below 0.6 correlation with their robust estimate for
more than 40% of 5 s windows. The estimate interpolates each channel from 50 random subsets of four channels, so
the flags depend on the draw. They are drawn once, under the seed of fig4b-entropy-decreases, and used by every
claim of this section and the next; each claim also gives its result for the four further draws and for all 16
channels.
''')
code(r'''
entropy = np.stack([d["entropy"] for d in done])                 # participant, channel, minute
spectrum = np.stack([d["p"] for d in done])                      # participant, channel, minute, 8 to 32 Hz
names16 = done[0]["channels"]
keep = {k: np.stack([~d["bad"][i] for d in done]) for i, k in enumerate(OFFSETS)}
keep["all 16"] = np.ones((n_sub, 16), bool)
for k in OFFSETS:
    print(f"draw {k}: artifactual channels", {s: [names16[c] for c in np.flatnonzero(~g)] for s, g in zip(subs, keep[k]) if not g.all()})
minute = np.arange(1, 31)
curve = {k: np.stack([e[g].mean(0) for e, g in zip(entropy, v)]) for k, v in keep.items()}
alpha = {k: np.stack([p[g][:, :, :9].mean((0, 2)) for p, g in zip(spectrum, v)]) for k, v in keep.items()}
print(f"Entropy ranges from {entropy.min():.3f} to {entropy.max():.3f} over channels and minutes")
''', 'finding-artifactual-channels')
md(r'''
### fig4b-entropy-decreases

> The grand average spectral entropy decreased over time
''')
code(r'''
for k, v in curve.items():
    r = stats.spearmanr(minute, v.mean(0))
    print(f"{'draw ' + str(k) if k != 'all 16' else k}: rho = {r.statistic:.3f}, p = {r.pvalue:.1e} (paper -0.81)")
g = curve[0].mean(0)
print("Grand average by block, minutes 1 to 10, 11 to 20, 21 to 30:", g.reshape(3, 10).mean(1).round(4))
for st in cg.STUDIES:
    r = stats.spearmanr(minute, curve[0][study == st].mean(0))
    print(f"  {st} alone: rho = {r.statistic:.2f}, p = {r.pvalue:.2g}")
fig, axes = plt.subplots(1, 2, figsize=(9, 3))
for ax, v, label in ((axes[0], curve[0], "spectral entropy"), (axes[1], alpha[0], "normalized alpha power")):
    ax.errorbar(minute, v.mean(0), v.std(0, ddof=1) / 6, fmt="o", color=BLUE, ms=4, lw=1)
    for x in (10.5, 20.5):
        ax.axvline(x, color=MUTED, lw=0.8)
    ax.set(xlabel="minute", ylabel=label)
plt.tight_layout()
plt.show()
print(f"Bars: standard error over participants. Entropy means {g.min():.4f} to {g.max():.4f}; "
      f"alpha means {alpha[0].mean(0).min():.4f} to {alpha[0].mean(0).max():.4f}")
''', 'claim:fig4b-entropy-decreases')
md("@@R:fig4b-entropy-decreases@@")
md(r'''
### figs3-entropy-individual

> On an individual level the spectral entropy significantly decreased over time for 12 participants while it
> significantly increased for 5 participants. For the remaining 19 participants there was no significant change
> over time
''')
code(r'''
for k, v in curve.items():
    r = [stats.spearmanr(minute, x) for x in v]
    down = [s for s, q in zip(subs, r) if q.pvalue <= 0.05 and q.statistic < 0]
    up = [s for s, q in zip(subs, r) if q.pvalue <= 0.05 and q.statistic > 0]
    n = (len(down), len(up), n_sub - len(down) - len(up))
    print(f"{'draw ' + str(k) if k != 'all 16' else k}: {n[0]} decrease, {n[1]} increase, {n[2]} no significant change")
    if k in (0, "all 16"):
        print("   increases, rho:", {s: round(r[subs.index(s)].statistic, 2) for s in up})
        near = sorted((abs(q.pvalue - 0.05), s, round(q.pvalue, 3), round(q.statistic, 2)) for s, q in zip(subs, r))[:3]
        print("   closest to p = 0.05:", [x[1:] for x in near])
        for name, ref in (("(a) Results", (12, 5, 19)), ("(b) figure", (12, 3, 21))):
            print(f"   {name} {ref}: within 10%", [bool(abs(a - b) <= 0.1 * b + 1e-9) for a, b in zip(n, ref)])
''', 'claim:figs3-entropy-individual')
md("@@R:figs3-entropy-individual@@")
md(r'''
### fig4c-alpha-increases

> the grand average alpha power significantly increased over time
''')
code(r'''
for k, v in alpha.items():
    r = stats.spearmanr(minute, v.mean(0))
    print(f"{'draw ' + str(k) if k != 'all 16' else k}: rho = {r.statistic:.3f}, p = {r.pvalue:.1e} (paper 0.82)")
for st in cg.STUDIES:
    r = stats.spearmanr(minute, alpha[0][study == st].mean(0))
    print(f"  {st} alone: rho = {r.statistic:.2f}, p = {r.pvalue:.2g}")
''', 'claim:fig4c-alpha-increases')
md("@@R:fig4c-alpha-increases@@")
md(r'''
## Relations between the measures

### fig5-gain-isc-correlate

> The attentional gain observed in speech envelope tracking (Corr att -Corr ign ) correlated positively with the
> attentional effect observed in the ISC sum scores
''')
code(r'''
gains = {}
for delay in (0, 1):
    pick, _ = individual(decoded["asr", delay])
    gains[delay] = np.array([r[0][q] - r[1][q] for r, q in zip(decoded["asr", delay]["r"], pick)])      # participant, segment
pick, _ = individual(decoded["asr", 0])
g = np.stack(cg.run_pool(cg.gain, [(d["aad_asr"][0], *e, q) for d, e, q in zip(done, envs, pick)]))
gains["spearman"] = g[:, 1, 0] - g[:, 1, 1]
w, l, _ = group(decoded["asr", 0])
gains["group pair"] = decoded["asr", 0]["r"][:, 0, w, l] - decoded["asr", 0]["r"][:, 1, w, l]
effect = {k: v[0] - v[1] for k, v in total.items()}


def relation(x, y):
    a, b = stats.spearmanr(x, y, alternative="greater"), stats.spearmanr(x, y)
    return f"rho = {a.statistic:.3f}, one-sided p = {a.pvalue:.3f}, two-sided p = {b.pvalue:.3f}"


for key, label in ((0, "main, D1 (a)"), (1, "D1 (b)"), ("spearman", "Spearman in the decoder (figure legends)"),
                   ("group pair", "group-level hyperparameters")):
    for k, name in VARIANTS.items():
        if key in (0, 1) or k in ("isc", "isc_code"):
            print(f"{label}; {name}: {relation(gains[key].mean(1), effect[k])}")
print("(paper rho = 0.3, p = 0.04)")
x, y = gains[0].mean(1), effect["isc"]
for st in cg.STUDIES:
    print(f"  {st} alone: {relation(x[study == st], y[study == st])}")
z = np.arctanh(0.3), 1.03 / np.sqrt(n_sub - 3)
print(f"95% interval of a rank correlation of 0.3 with 36 participants (Fisher z): {np.tanh(z[0] - 1.96 * z[1]):.2f} to {np.tanh(z[0] + 1.96 * z[1]):.2f}")
fig, ax = plt.subplots(figsize=(4, 3.2))
ax.plot(x, y * 1e3, "o", color=BLUE, ms=5)
ax.set(xlabel="attentional gain (attended minus ignored r)", ylabel="ISC same minus other (1e-3)")
plt.tight_layout()
plt.show()
print(f"Gain {x.min():.3f} to {x.max():.3f}; ISC effect {y.min():.4f} to {y.max():.4f}; all points shown")
''', 'claim:fig5-gain-isc-correlate')
md("@@R:fig5-gain-isc-correlate@@")
md(r'''
### figs4a-gain-entropy-none

> There was no evidence for a relation between the attentional gain observed in speech envelope tracking and the
> spectral entropy, neither for any individual participant nor for the time aggregated analysis
''')
code(r'''
for delay in (0, 1):
    for k, v in curve.items():
        r = stats.spearmanr(gains[delay].mean(1), v.mean(1))
        print(f"D1 {READING[delay]}, {'draw ' + str(k) if k != 'all 16' else k}: rho = {r.statistic:.3f}, p = {r.pvalue:.3f} (paper -0.22, p = 0.19)")
''', 'claim:figs4a-gain-entropy-none')
md("@@R:figs4a-gain-entropy-none@@")
md(r'''
### results-gain-entropy-none-within

> There was no evidence for a relation between the attentional gain observed in speech envelope tracking and the
> spectral entropy, neither for any individual participant
''')
code(r'''
for delay in (0, 1):
    for k, v in curve.items():
        r = [stats.spearmanr(a, b) for a, b in zip(gains[delay], v)]
        hit = [(s, round(q.statistic, 2), round(q.pvalue, 3)) for s, q in zip(subs, r) if q.pvalue < 0.05]
        print(f"D1 {READING[delay]}, {'draw ' + str(k) if k != 'all 16' else k}: {len(hit)} of {n_sub} with p < 0.05 {hit}; "
              f"smallest p {min(q.pvalue for q in r):.3f}; rho {min(q.statistic for q in r):.2f} to {max(q.statistic for q in r):.2f}")
print(f"Expected by chance at 0.05 with no relation: {0.05 * n_sub:.1f}")
''', 'claim:results-gain-entropy-none-within')
md("@@R:results-gain-entropy-none-within@@")
md(r'''
### figs4b-isc-entropy-none

> There was no evidence for a relation between the attentional effect observed in ISC sum scores and the spectral
> entropy values averaged over time
''')
code(r'''
for q, name in VARIANTS.items():
    for k in ((0, 1000, 2000, 3000, 4000, "all 16") if q == "isc" else (0, "all 16")):
        r = stats.spearmanr(effect[q], curve[k].mean(1))
        print(f"{name}, {'draw ' + str(k) if k != 'all 16' else k}: rho = {r.statistic:.3f}, p = {r.pvalue:.2f} (paper 0.06, p = 0.73)")
print(f"\nWhole notebook: {(time.time() - t_start) / 60:.1f} min")
''', 'claim:figs4b-isc-entropy-none')
md("@@R:figs4b-isc-entropy-none@@")
md("@@SUMMARY@@")
PYEOF
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/cells.py'; s=open(p).read()
s=s.replace('''    rows, cols = cg.linalg.LinAlgError and __import__("scipy.optimize", fromlist=["x"]).linear_sum_assignment(-np.abs(r))
    return cols, r''','''    return linear_sum_assignment(-np.abs(r))[1], r''').replace('''from scipy import stats

import ceegrid''','''from scipy import stats
from scipy.optimize import linear_sum_assignment

import ceegrid''').replace('''            x = np.where(xyz.y > 0, -1.2 - xyz.x / 0.4, 1.2 + xyz.x / 0.4)      # left ear left, front of both inwards
            s = ax.scatter(np.where(xyz.y > 0, -1.2 + xyz.x / 0.4, 1.2 - xyz.x / 0.4), xyz.z,''','''            ax.scatter(np.where(xyz.y > 0, -1.2 + xyz.x / 0.4, 1.2 - xyz.x / 0.4), xyz.z,''').replace('''def bad_label(cols):
    return ", ".join(cols) if cols else "-"


''','')
open(p,'w').write(s)
E
cat > entries/holtze-2022/entry.yaml <<'E'
schema_version: 1
name: holtze-2022
type: reproduction
title: Auditory attention measured with ear-EEG (Holtze et al. 2022)
description: Tests the findings of Holtze, Rosenkranz, Jaeger, Debener and Mirkovic (2022) on OpenNeuro
  ds004015, the cEEGrid recordings of 36 people attending to one of two audio books. It decodes the
  attended speaker from the speech envelope, with and without artifact correction and with group and
  individual hyperparameters, computes intersubject correlations and spectral entropy, and relates the
  three measures.
license: Apache-2.0
notebooks:
- path: reproduce_holtze_2022.ipynb
  title: Reproducing Holtze et al. (2022) from OpenNeuro ds004015
  runtime_minutes: 40
helpers:
- ceegrid.py
related:
- id: openneuro:ds004015/1.0.2
  relation: uses_data
- id: doi:10.3389/fnins.2022.869426
  relation: reproduces
E
printf 'matplotlib\nnumba\nnumpy\npandas\nscipy\nthreadpoolctl\n' > entries/holtze-2022/requirements.in
python3 -c "import nbformat" 2>/dev/null || true
$TMPDIR/v13/bin/python $TMPDIR/nb/build.py && (python3 tools/entry.py lock entries/holtze-2022 || $TMPDIR/v13/bin/python tools/entry.py lock entries/holtze-2022); $TMPDIR/v13/bin/python tools/entry.py check entries/holtze-2022; date -u
```

```
wrote holtze-2022/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Sat Dec 26 12:17:47 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; sed -i 's/BLUE, AQUA, INK, MUTED = "#2a78d6", "#1baf7a", "#0b0b0b", "#898781"/BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#191919", "#666666"/; s/\bAQUA\b/ORANGE/g' $TMPDIR/nb/cells.py
$TMPDIR/v13/bin/python $TMPDIR/nb/build.py
cat > $TMPDIR/dry.py <<'E'
import os,sys,pickle,time,nbformat,re,traceback
sys.path.insert(0,os.environ['R']+'/entries/holtze-2022'); T=os.environ['TMPDIR']
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import ceegrid as cg
people,env,out=pickle.load(open(T+'/proc.pkl','rb'))
for o in out:
    for k in cg.MEMORY_VARIANTS: o[f'isc_{k}']=o['isc']; o[f'isc_code_{k}']=o['isc_code']
real=cg.run_pool; memo={}
def rp(f,jobs,workers=4):
    if f is cg.process: return out
    return real(f,jobs,workers)
cg.run_pool=rp
n=[0]
def show():
    n[0]+=1; plt.savefig(f'{T}/fig{n[0]}.png',dpi=70); plt.close('all')
plt.show=show
G={}; nb=nbformat.read(os.environ['R']+'/entries/holtze-2022/reproduce_holtze_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type!='code': continue
    s=c.source.replace('range(50)','range(2)').replace('n_sub, 50)','n_sub, 2)').replace('for _ in range(100)','for _ in range(3)').replace('range(1000)','range(50)')
    t=time.time(); print('#####',c.metadata.get('tags'),flush=True)
    try: exec(s,G)
    except Exception: traceback.print_exc(limit=-3,file=sys.stdout)
    print(f'[{time.time()-t:.0f}s]',flush=True)
E
timeout 900 $TMPDIR/v13/bin/python -W ignore $TMPDIR/dry.py > $TMPDIR/dry.txt 2>&1; date -u; cat $TMPDIR/dry.txt
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/ba8lru5al.txt

Preview (first 2KB):
Sat Dec 26 12:23:21 UTC 2026
##### None
OpenNeuro ds004015, snapshot 1.0.2: 308 files, 36 participants
[4s]
##### None
three blocks of 36 participants read and preprocessed in 0.0 min
[0s]
##### ['sanity']
Participants by study and attended side:
attended_ch  left  right  All
orig_study                   
holtze2021     12      9   21
jaeger2020      7      8   15
All            19     17   36
Women: 25; mean age 23.6 years (paper: 36, 25 females, 23.6 years)

[... 14 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the Encore registry (cwd ` branch `attempt/holtze-2022`). User's instructions (condensed but complete):
- Follow `docs/protocol.md` exactly (version `pilot-20`; read in full already), with README.md and docs/design.md for context; formats from the newest entry (entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml). **Do not read docs/pilot-notes.md or other attempts.**
- Target: doi:10.3389/fnins.2022.869426 "Ear-EEG Measures of Auditory Attention to Continuous Speech" on OPENNEURO:ds004015, snapshot 1.0.2, DOI 10.18112/openneuro.ds004015.v1.0.2. Claims file `claims/holtze-2022.yaml` is binding: do not change statement, expected values or criterion. Method details missing from it are taken from the paper (`paper/`), citing the passage (step 1.6).
- Read files anonymously by GraphQL listing and `urls[0]`, into memory; **do not download files to disk, do not read the bucket's unversioned keys**. Record in the notebook header why the version was chosen.
- Do Author steps 1 to 5, then `python tools/entry.py handover entries/holtze-2022` (step 6). **Do not verify my own work.** Lock, check, run with `python tools/entry.py lock|all entries/<name>`. **Do not commit or push** (the workflow does).
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51941425975". Date 2026-12-26.
- Prose plain: no em dashes, never the word "rather", no bold except "**Result: ...**" openers. YAML plain scalars must not contain ": ". Ambiguities: make a reasonable choice and record it; never choose a method silently; open methods → run every reading, adopt best-supported as stated assumption (`assumed: true` plus a deviation) or block, and record question for the paper's authors (`methods_unavailable` finding + notes). Ask a reader (questions/holtze-2022.yaml) only if the claims file misreads the paper (none found so far).
- Final message: concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for paper's authors, questions to a reader; (3) every numbered point where the protocol was unclear/wrong/missing something, with what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait; nothing left running at the end. Time subsets before long commands.
- Time: run started 11:31 UTC, stopped 16:31 UTC. At **15:46 UTC stop analysing and finish**: record untested claims as blocked (`too_large` etc.), write record, run checks. Check clock with `date -u`. Last clock seen: 12:17:47 UTC.
- Organization writing style: no em dashes, never "rather", no "it's not X, it's Y", avoid "genuinely", "delve", "actually", "worth noting", "That said"; no emoji; drafts honest and plain; full URLs for PRs/issues; no invented data. Use they/them for people.
- System/hook reminder (repeated several times): "One of your commands was slow. From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands, such as test suites, into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would, and keep working if the user asked you to."
- Keep the user updated briefly when there is a finding or change of plan.

Security/sandbox constraints: default to sandboxed commands; no `dangerouslyDisableSandbox` unless a sandbox failure is evident; temp files only in `$TMPDIR` (/tmp/claude-1001), never `/tmp` directly; run python that reads downloaded files from separate dirs; never stage/commit/delete sandbox placeholders (`.mcp.json`, `.bashrc`, etc.); do not put user/project identity in requests to outside services (generic User-Agent); don't access credentials.

## 2. Key Technical Concepts
Names PREP, ASR, DECODE, ISC, ENTROPY from the claims file; D1 = delay (54/70 ms) readings (a) markers already corrected, (b) apply shift. Seeds `zlib.crc32(b"holtze-2022/<claim>")` plus offsets 0,1000..4000. Python ports of clean_rawdata 2.4 (commit 718fa3c), firfilt/pop_resample (EEGLAB 2020.0), mTRF-Toolbox 2.1, MATLAB pmtm. Paper code: BjoernHoltze/EarEEGAuditoryAttentionMeasures commit 95debb0. Notebook runs 4 processes (4 vCPU, 15 GB RAM).

## 3. Files and Code Sections
All created by me; nothing pre-existing was modified.
- `entries/holtze-2022/ceegrid.py` (helper; complete). Functions: seed, list_files(version), eeg_name, read*, load_metadata, load_blocks, clean_drifts, fit_eeg_distribution, clean_window_mask, asr(x, cutoff=10, memory=64), bad_channels, firws, resample, aad_prepare, select_envelopes, segment_covariances, _solve (LAPACK dposv through numba/ctypes), _score, _crossval, crossval, nested, group_choice, individual_choice, adjusted_wald, signed_rank, power_change, isc_prepare, isc_covariance, projection, isc_scores, isc_same_other, isc_by_story, patterns, auc, pmtm, entropy_prepare, spectral_entropy, MEMORY_VARIANTS=(512,100000), block_onsets, process, decode, gain, beep_response, audio_envelope, run_pool. (Old docstring helper `cap_threads` was removed; `memory` variants give keys isc_512, isc_code_512, isc_100000, isc_code_100000.)
- `entries/holtze-2022/entry.yaml` (runtime_minutes 40 placeholder, update after run; `python: "3.13"` added by lock), `requirements.in` (matplotlib numba numpy pandas scipy threadpoolctl), `requirements.lock.txt`.
- `entries/holtze-2022/reproduce_holtze_2022.ipynb`: generated by `$TMPDIR/v13/bin/python $TMPDIR/nb/build.py` from `$TMPDIR/nb/cells.py` (run from repo root). It still contains **placeholders to replace**: `@@HEADER@@`, `@@CLOCK@@`, `@@R:<claim-id>@@` for each of the 23 claims, `@@SUMMARY@@`. Cell tags: `sanity`, `finding-clamped-markers`, `finding-delay-undocumented`, `finding-audio-removed`, `finding-event-metadata`, `finding-artifactual-channels`, `claim:<id>` for each claim. Colours in the notebook are my own BLUE #2a78d6 / AQUA #1baf7a; the dataviz palette's validated slots are blue #257de0, orange #f47230, aqua #00b894, so switch to those (ink #191919, muted #666666/#9c9c9c).
- Still to create: `entries/holtze-2022/README.md`, `attempts/holtze-2022-01.yaml` (schema_version 3, format as fouke-2025-01; check schemas/attempt.schema.json for findings fields: kind, about, statement, severity, notebook, output, versions, fixed_in).
- Dev files in `$TMPDIR`: env.sh (source it: sets R, PYTHONDONTWRITEBYTECODE etc.), v13 venv (python 3.13 with all deps + pyyaml/jsonschema/nbformat; use it to run tools/entry.py), proc.pkl, dec.pkl, one0.pkl, isc.npy, isc_code.npy, ros.txt (Rosenkranz 2021 text), code/ (paper code), crd, mtrf, mt21, Octave env in mm/. Shell state does not persist between calls and cwd resets to the repo.

## 4. Errors and fixes
- Env var R not persisting → env.sh. Octave `interp1` undefined → run through `micromamba run`. Europe PMC 503 once → retried successfully.
- signed_rank: removed continuity correction (MATLAB signrank has none). power_change: join blocks before filtering, as code does.
- Speed: bad_channels vectorised in float32; solver switched to dposv (~30 to 47 us per solve under 4 processes).

## 5. Problem Solving: checks run and results (dev runs)
**Verification of ports:** ASR vs original in Octave (sub-020, block 1): clean_drifts diff 1e-10, calibration mask diff 0, asr max diff 1.2e-8 uV (rel 2e-12), pass. mTRFattncrossval vs Octave: r diff ~1e-12, held-out test hits identical, pass. After dposv swap: decode agrees with earlier to 7e-9; `gain` vs crossval 3e-9, pass. Envelopes recomputed from 1.0.1 audio vs stored .mat: r>0.99999999, max diff 0.0006, pass. pmtm not checked against MATLAB/Octave (not available). `entry.py lock` OK; `entry.py check` 0 errors (12:17 UTC, before attempt record). **The notebook has not yet been run.**

**Data checks:** 36 participants (15 Jaeger, 21 Holtze), 308 files, blocks fit recordings, no boundary in any selected epoch; beep markers equal beep_time to ±1 ms; subj_info.mat matches. sub-002, -005, -006, -013 have StartTriggers clamped at the last sample (sub-005: 3). N1 to beeps at ~106 ms (Jaeger) and ~104 ms (Holtze) after markers → D1 (a) supported. Audio files removed in 1.0.2 (in 1.0.0/1.0.1); only CHANGES/README/dataset_description otherwise changed (.datalad/config added). events.json lacks Calib_End, durations in samples (1.0), BIDSVersion "v5.2". Huge raw values up to 125,644 uV (sub-029), 93,812 (020), 94,198 (033).

**Results so far (reading (a), Methods order unless noted):**
- fig2a: 72.41% (27/36 above 64.1%); (b) 71.94 → reproduced
- fig2a-asr: 71.20 vs 72.41, Z=0.79, p=0.43; (b) p=0.61; fixed pair p=0.28 → reproduced
- fig2b: 95 to 140 ms, lambda 1e-3 (72.41) vs reported pair 72.31 (1 segment lower); (b) gives 20 to 65 ms, lambda 10 → partially_reproduced, assumed (D1)
- figs1: 73.03% / 5.67% (8-12 Hz: 74.75 / 5.14) → reproduced
- fig2c: 82.87, Z=5.12, p=3e-7; (b) 83.52 → reproduced
- fig2d: group 69.14 vs individual 66.09, Z=-2.80, p=0.005; code tie-break 65.75, p=0.0014 → reproduced (other seeds, shared draw, (b) come from the notebook)
- fig3a: t=7.70 (code order 8.33) → reproduced; 32/36 (code 33) → reproduced
- comps 1,2: t=7.78, 5.22 (code 7.35, 6.21) → reproduced; comp 3: t=1.87, p=0.070 (code 1.29, p=0.20) → reproduced (absence)
- above chance (12 shifts only): same comps 1,2 above (~0.0022-0.0023), comp 3 below → reproduced under (a),(c), not (b); needs 100 shifts x5 seeds from notebook
- left AUC 92.26 (code 97.83 exactly); right 78.64 (code 79.26) → reproduced
- figs2: same-rank |r| 0.70 to 0.92 (Methods); judge by eye from executed figures → likely reproduced, assumed: true
- disc-isc vs cap: Rosenkranz et al. 2021 text: all 41 ISC same and 36/41 (87.8%) ISC other above chance; same all 3 comps clearly above, other only first; cap data on request only. Outcome from notebook (likely reproduced under (a)); data with_inputs, list doi:10.3389/fnins.2021.685774 under `inputs`
- fig4b rho=-0.826 → reproduced; figs3 13/3/20 matches reading (b) figure counts → reproduced (16 channels: 12/3/21); fig4c rho=0.818 → reproduced
- fig5: rho=0.077, one-sided p=0.33 (code order 0.144, p=0.20; ASR memory 512 MB code order 0.265, p=0.059; one block 0.160; (b) 0.152) → not_reproduced
- figs4a: rho=-0.305, p=0.070 (paper -0.22) → reproduced (absence)
- within: 0 of 36 p<0.05 under (a); (b) gives sub-014 p=0.027 → reproduced, assumed (D1)
- figs4b: rho=0.051, p=0.77 → reproduced
- Artifactual channels under fig4b seed: 006 L05, 008 L07, 015 R06, 017 L05, 020 L05, 031 L03 (6 participants; paper 3); draw dependent.

**Planned findings:** data: delay correction undocumented (metadata_insufficient, major, `finding-delay-undocumented`); audio removed and envelopes undocumented (data_missing, minor, version 1.0.2); clamped markers (metadata_error, minor); event metadata/BIDSVersion (minor). Paper: 8-12 vs 2-8 Hz and 5 vs 3 increases (paper_inconsistency), Spearman legend vs Pearson; code_mismatch: no delay shift, down-sampling before high-pass, entropy averaged over all 16 channels, nested tie-break indexing; methods_unavailable questions: D1, ASR memory/version setting and Fig 5, ISC pattern similarity measure, clean_channels random draw/which channels.
Deviations to record: Python ports; YuleWalk coefficients stored in asr_calibrate; block boundaries placed exactly at block ends; draws/seeds.

## 6. All user messages
- The initial task message (all instructions condensed in section 1).
- Repeated hook/system-style reminders about slow commands (quoted verbatim in section 1).
- Loaded dataviz skill text; the request for this summary.

## 7. Pending Tasks
1. (Optional) switch figure colours to validated palette, rebuild the notebook.
2. Run the notebook fully (estimated ~40 min; necessary run; limit 60 min).
3. Read executed outputs and view figures; write header (version rationale: the version pinned, newest, named by task; paper cites none; ids of files read), clock paragraph, Result conclusions, Summary (with the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."), rebuild.
4. Write README.md (same sentence) and attempts/holtze-2022-01.yaml.
5. `entry.py all entries/holtze-2022`, confirm conclusions match, `entry.py handover entries/holtze-2022`.
6. Final report.

## 8. Current Work
Just built the notebook with placeholders, locked the environment and passed `entry.py check` with 0 errors at 12:17:47 UTC. No notebook execution has happened yet.

## 9. Optional Next Step
Rebuild with palette colours if desired, then execute the notebook, e.g. `. $TMPDIR/env.sh; $TMPDIR/v13/bin/python tools/entry.py run entries/holtze-2022` in the foreground (timeout up to 7200000 ms), and use `executed/holtze-2022/` outputs to fill the placeholders. The task: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)... Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`". Any later markdown edit makes `entry.py all` execute again (another ~40 min), so allow for two full runs before 15:46 UTC.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
grep -n -E "Traceback|Error|^#####|^\[" $TMPDIR/dry.txt | paste -sd' ' | cut -c1-5000; sed -n 25,400p $TMPDIR/dry.txt | cut -c1-230 | head -c 27000
```

```
1:##### None 3:[4s] 4:##### None 6:[0s] 7:##### ['sanity'] 60:[0s] 61:##### ['finding-clamped-markers'] 67:[0s] 68:##### ['finding-delay-undocumented'] 74:[9s] 75:##### ['finding-audio-removed'] 81:[7s] 82:##### ['finding-event-metadata'] 87:[1s] 88:##### None 90:[126s] 91:##### ['sanity'] 96:[30s] 97:##### ['claim:fig2a-decoding-above-chance'] 111:[2s] 112:##### ['claim:fig2a-asr-no-effect'] 120:[0s] 121:##### ['claim:fig2b-group-hyperparameters'] 143:[0s] 144:##### ['claim:figs1-asr-power-change'] 149:[0s] 150:##### ['claim:fig2c-individual-hyperparameters-better'] 157:[0s] 158:##### ['claim:fig2d-nested-cv-group-better'] 172:[130s] 173:##### None 174:[3s] 175:##### ['claim:fig3a-isc-same-higher'] 185:[0s] 186:##### ['claim:fig3a-isc-same-higher-33-of-36'] 193:[0s] 194:##### ['claim:fig3c-components-1-2-higher'] 208:[0s] 209:##### ['claim:fig3c-component-3-no-difference'] 217:[0s] 218:##### ['claim:fig3c-components-above-chance'] 227:[6s] 228:##### ['claim:fig3b-classify-left'] 239:[0s] 240:##### ['claim:fig3b-classify-right'] 250:[0s] 251:##### ['claim:figs2-patterns-similar'] 260:[0s] 261:##### ['claim:disc-isc-less-above-chance-than-cap'] 270:[0s] 271:##### ['finding-artifactual-channels'] 278:[0s] 279:##### ['claim:fig4b-entropy-decreases'] 290:[0s] 291:##### ['claim:figs3-entropy-individual'] 306:[0s] 307:##### ['claim:fig4c-alpha-increases'] 316:[0s] 317:##### ['claim:fig5-gain-isc-correlate'] 339:[2s] 340:##### ['claim:figs4a-gain-entropy-none'] 353:[0s] 354:##### ['claim:results-gain-entropy-none-within'] 368:[0s] 369:##### ['claim:figs4b-isc-entropy-none'] 388:[0s]
sub-008 jaeger2020  left [1, 3, 5]        6    94.28  True       False            -     473.75     1937.17         0.59             0.26
sub-009 jaeger2020 right [1, 2, 4]        6    86.44  True       False            -    1157.81     3141.73         0.01             0.81
sub-010 jaeger2020  left [1, 2, 4]        6   103.16  True       False            -    1572.83    13372.78         0.47    
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la $TMPDIR/fig*.png; date -u
```

```
-rw-r--r-- 1 runner runner 15639 Dec 26 12:20 /tmp/claude-1001/fig1.png
-rw-r--r-- 1 runner runner 46360 Dec 26 12:23 /tmp/claude-1001/fig2.png
-rw-r--r-- 1 runner runner 42401 Dec 26 12:23 /tmp/claude-1001/fig3.png
-rw-r--r-- 1 runner runner 56295 Dec 26 12:23 /tmp/claude-1001/fig4.png
-rw-r--r-- 1 runner runner 56291 Dec 26 12:23 /tmp/claude-1001/fig5.png
-rw-r--r-- 1 runner runner 16561 Dec 26 12:23 /tmp/claude-1001/fig6.png
-rw-r--r-- 1 runner runner  9358 Dec 26 12:23 /tmp/claude-1001/fig7.png
Sat Dec 26 12:24:07 UTC 2026
```

**Agent**

The dry run passes in every cell. Before the full run I'll check the figures and the cost of the nested cross-validation cell.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; grep -n -i -E "minute|hour|runtime" docs/protocol.md | cut -c1-300; grep -n -E "range\(50\)|n_sub, 50|range\(100\)|1000\)" $TMPDIR/nb/cells.py; grep -n -A45 "claim:fig2d-nested" $TMPDIR/nb/cells.py | head -90; grep -n -A45 "^def nested\|^def group_choice\|^def individual_choice" entries/holtze-2022/ceegrid.py | head -150
```

```
207:**Time.** An author run is stopped five hours after it starts, and whatever
430:  Aim for under ten minutes, and keep every notebook under sixty in your own
328:        return np.array([[rng.permutation(30)[:10] for _ in range(50)] for _ in range(n_sub)])
329:    return np.repeat(np.array([rng.permutation(30)[:10] for _ in range(50)])[None], n_sub, 0)
339:    out, pairs = np.zeros((3, n_sub, 50)), []
340:    for d in range(50):
469:                     for _ in range(100)])
513:    for _ in range(1000):
384:''', 'claim:fig2d-nested-cv-group-better')
385-md("@@R:fig2d-nested-cv-group-better@@")
386-md(r'''
387-## Intersubject correlation
388-
389-The Methods filter from 1 to 40 Hz and then down-sample; this order is the main result. The code down-samples
390-before the high-pass filter, which is the variant. ASR works through the data in blocks whose length follows from
391-a memory setting. Version 2.4 of clean_rawdata, the one the paper names, uses 64 MB; earlier versions took the
392-free memory of the computer. The settings of 512 MB and of one single block are shown as variants.
393-''')
394-code(r'''
395-VARIANTS = {"isc": "Methods' filter order", "isc_code": "code's filter order",
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; $TMPDIR/v13/bin/python -c "
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as p, matplotlib.image as m
f,a=p.subplots(3,3,figsize=(22,15)); a=a.ravel()
[x.axis('off') for x in a]
for i in range(7): a[i].imshow(m.imread(f'fig{i+1}.png')); a[i].set_title(i+1)
f.tight_layout(); f.savefig('all.png',dpi=80)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 312,384p $TMPDIR/nb/cells.py; sed -n 1,60p $TMPDIR/nb/cells.py; grep -n "@@" $TMPDIR/nb/cells.py $TMPDIR/nb/build.py; grep -n -B2 -A40 "def _nested_window" entries/holtze-2022/ceegrid.py; sed -n 425,435p docs/protocol.md
```

```
> when further controlling for overfitting with nested cross-validation the decoding accuracies dropped
> substantially and the group-level chosen hyperparameters outperformed those of individually chosen
> hyperparameters

Held-out segments are drawn per participant (Methods) under the claim's seed and four more. The code's single
draw for all participants uses a second generator (seed plus 1).
''')
code(r'''
t0 = time.time()
CLAIM = "fig2d-nested-cv-group-better"


def draw(seed, per_participant=True):
    rng = np.random.default_rng(seed)
    if per_participant:
        return np.array([[rng.permutation(30)[:10] for _ in range(50)] for _ in range(n_sub)])
    return np.repeat(np.array([rng.permutation(30)[:10] for _ in range(50)])[None], n_sub, 0)


draws = [draw(cg.seed(CLAIM, k)) for k in OFFSETS] + [draw(cg.seed(CLAIM, 1), False)]
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; date -u; time $TMPDIR/v13/bin/python tools/entry.py run entries/holtze-2022 2>&1 | tail -30; date -u; ls -la executed executed/* | head -30
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md; cat schemas/attempt.schema.json | head -c 14000
```

**Agent calls Bash**

```bash
sed -n 60,425p docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/holtze-2022.yaml"
}
```

```
Sat Dec 26 12:24:27 UTC 2026
Installed kernelspec registry-holtze-2022 in executed/holtze-2022/.venv/share/jupyter/kernels/registry-holtze-2022
pass  reproduce_holtze_2022.ipynb  (2496 s)

real	41m37.990s
user	150m30.453s
sys	4m30.256s
Sat Dec 26 13:06:05 UTC 2026
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 26 12:24 .
drwxr-xr-x 21 runner runner 4096 Dec 26 12:24 ..
drwxr-xr-x  3 runner runner 4096 Dec 26 13:06 holtze-2022

executed/holtze-2022:
total 628
drwxr-xr-x 3 runner runner   4096 Dec 26 13:06 .
drwxr-xr-x 3 runner runner   4096 Dec 26 12:24 ..
-rw-r--r-- 1 runner runner    317 Dec 26 13:06 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 12:24 .venv
[... 2 more lines not kept]
```

```
1	# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
2	# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
7	# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
8	# images). No PDF and no images of the main figures were available to this run.
9	#
10	# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
11	# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
12	# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
13	# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
14	# correction, or the correlation of envelope tracking with entropy within participants. Files are
15	# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
16	# mTRFpartition.m), which the Methods name.
17	# The dataset's files were not looked at. Its title and the description quoted in
18	# papers/match/openneuro-ds004015.yaml were.
19	#
20	# Data the paper used, as it reports them. 36 participants (mean age 23.6 years, 25 females), native
[... 562 more lines not kept]
```

```
Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
[... 345 more lines not kept]
```

```
<persisted-output>
Output too large (51.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/blcw8sa2q.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent**

The full run passed in 41.6 minutes. Next I'll read its outputs, plus the rest of the protocol sections I still need.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/out.py <<'E'
import nbformat,sys,re,base64,os
nb=nbformat.read('executed/holtze-2022/reproduce_holtze_2022.ipynb',4); n=0
f=open(os.environ['TMPDIR']+'/full.txt','w')
for c in nb.cells:
    if c.cell_type!='code': continue
    print('#####',c.metadata.get('tags'),file=f)
    for o in c.outputs:
        if 'text' in o: print(o.text,file=f)
        elif 'data' in o and 'image/png' in o.data:
            n+=1; open(f"{os.environ['TMPDIR']}/run{n}.png",'wb').write(base64.b64decode(o.data['image/png']))
        elif o.output_type=='error': print(o.ename,file=f)
E
$TMPDIR/v13/bin/python $TMPDIR/out.py; diff <(grep -v '^\[[0-9]*s\]' $TMPDIR/dry.txt) $TMPDIR/full.txt | grep '^>' | cut -c1-400
```

**Agent calls Bash**

```bash
sed -n 435,760p docs/protocol.md
```

```
> 
> three blocks of 36 participants read and preprocessed in 7.5 min
> 
> 
> 
> 
> 
> 
> 
> 
> 
> 
> 
> 
> /tmp/claude-1001/ipykernel_33/1447057775.py:9: Pandas4Warning: Starting with pandas version 4.0 all arguments of all will be keyword-only.
>   all(e[["trial_type", "response_time", "stim_file"]].isna().all(None) for e in events.values()))
> /tmp/claude-1001/ipykernel_33/1447057775.py:9: Pandas4Warning: Starting with pandas version 4.0 all arguments of all will be keyword-only.
>   all(e[["trial_type", "response_time", "stim_file"]].isna().all(None) for e in events.values()))
> /tmp/claude-1001/ipykernel_33/1447057775.py:9: Pandas4Warning: Starting with pandas version 4.0 all arguments of all will be keyword-only.
>   all(e[["trial_type", "response_time", "stim_file"]].isna().all(None) for e in events.values()))
[... 179 more lines not kept]
```

```
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p attempts/fouke-2025-01.yaml | cut -c1-180 | head -330; ls docs
```

```
no identifier links the dandiset's subjects to the code's folders. The static window is the
    code's (first 35 s of the code-20 block, measured from 3 s), and no fish median is exactly 0,
    so the code's exclusion of zero medians changes nothing. On codes 9 and 11 the ZF medians
    are 0.02 and 1.59 deg/s. Over 3 to 35 s DC turn more to the right for code 11 than for code 9
    (median difference 5.82 deg/s, 10 of 12 fish, Wilcoxon p = 0.0093), and ZF go the same way
    without significance (1.66 deg/s, 16 of 25 fish, p = 0.141). If fish turn with lateral motion
    as they do with medial motion, code 11 is lateral right, as the protocol file has it; the
    data do not show that they do, so the assignment is not settled.
  deviations:
  - The code's filter on a `vel` column is not applied to DC trials, as the DC files have no such
    series; this is the remaining difference that may explain the one DC static value outside
    10%.
  - The timing of the DC stimulus labels could not be confirmed from the turning response (the
    contrast is 4.6 deg/s with true labels and 0.1 with shifted ones); the DC labels are taken as
    they are.
- claim: fig1d-dc-faster-all-codes
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1d-dc-faster-all-codes
  notes: Over all 21 codes, the median over fish and code values is 94.0 pixels/s for DC and 55.2
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:16000])
E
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
[... 738 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; date -u; grep -n -A60 "claim:figs4a" $TMPDIR/full.txt | cut -c1-260; sed -n 60,100p $TMPDIR/full.txt | grep -v Pandas | cut -c1-900; sed -n 180,222p $TMPDIR/nb/cells.py; sed -n 583,616p $TMPDIR/nb/cells.py; cat $TMPDIR/nb/build.py; cat entries/holtze-2022/entry.yaml
```

```
Sat Dec 26 13:06:28 UTC 2026
433:##### ['claim:figs4a-gain-entropy-none']
434-D1 (a) markers already corrected, draw 0: rho = -0.305, p = 0.070 (paper -0.22, p = 0.19)
435-D1 (a) markers already corrected, draw 1000: rho = -0.304, p = 0.072 (paper -0.22, p = 0.19)
436-D1 (a) markers already corrected, draw 2000: rho = -0.298, p = 0.078 (paper -0.22, p = 0.19)
437-D1 (a) markers already corrected, draw 3000: rho = -0.298, p = 0.077 (paper -0.22, p = 0.19)
438-D1 (a) markers already corrected, draw 4000: rho = -0.293, p = 0.083 (paper -0.22, p = 0.19)
439-D1 (a) markers already corrected, all 16: rho = -0.291, p = 0.086 (paper -0.22, p = 0.19)
440-D1 (b) shifted by 54 and 70 ms, draw 0: rho = -0.309, p = 0.066 (paper -0.22, p = 0.19)
441-D1 (b) shifted by 54 and 70 ms, draw 1000: rho = -0.308, p = 0.068 (paper -0.22, p = 0.19)
442-D1 (b) shifted by 54 and 70 ms, draw 2000: rho = -0.302, p = 0.074 (paper -0.22, p = 0.19)
443-D1 (b) shifted by 54 and 70 ms, draw 3000: rho = -0.301, p = 0.075 (paper -0.22, p = 0.19)
444-D1 (b) shifted by 54 and 70 ms, draw 4000: rho = -0.304, p = 0.071 (paper -0.22, p = 0.19)
445-D1 (b) shifted by 54 and 70 ms, all 16: rho = -0.290, p = 0.086 (paper -0.22, p = 0.19)
446-
447-##### ['claim:results-gain-entropy-none-within']
448-D1 (a) markers already corrected, draw 0: 0 of 36 with p < 0.05 []; smallest p 0.155; rho -0.24 to 0.27
449-D1 (a) markers already corrected, draw 1000: 0 of 36 with p < 0.05 []; smallest p 0.155; rho -0.25 to 0.27
450-D1 (a) markers already corrected, draw 2000: 0 of 36 with p < 0.05 []; smallest p 0.155; rho -0.25 to 0.27
451-D1 (a) markers already corrected, draw 3000: 0 of 36 with p < 0.05 []; smallest p 0.155; rho -0.24 to 0.27
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; $TMPDIR/v13/bin/python - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
m=[c.source for c in nb.cells if c.cell_type=='markdown']
print(m[0][:5000]); print('=======');
for x in m[1:8]: print(x[:900],'\n--')
print('=======',m[-1])
E
grep -n -i "delay\|54\b\|70 ms" $TMPDIR/ros.txt | head; ls paper | head -20; grep -rn -i "54 ms\|70 ms" paper/* | cut -c1-900 | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; grep -n "^md\|^###\|^## " $TMPDIR/nb/cells.py | head -90; grep -n -i "memory" entries/holtze-2022/ceegrid.py | head -20; sed -n 1,75p entries/holtze-2022/ceegrid.py; grep -rn "def list_files" -A25 entries/holtze-2022/ceegrid.py
```

```
1:md(r'''
38:md(r'''
39:## Data check
78:md(r'''
114:md(r'''
136:md(r'''
152:md(r'''
153:## Speech envelope tracking
198:md(r'''
201:md(r'''
202:### fig2a-decoding-above-chance
221:md("@@R:fig2a-decoding-above-chance@@")
222:md(r'''
223:### fig2a-asr-no-effect
244:md("@@R:fig2a-asr-no-effect@@")
245:md(r'''
246:### fig2b-group-hyperparameters
275:md("@@R:fig2b-group-hyperparameters@@")
276:md(r'''
277:### figs1-asr-power-change
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R paper | head -30; F=$(grep -rlE "54 ?ms" paper | head -1); echo $F; $TMPDIR/v13/bin/python - "$F" <<'E'
import sys,re
t=re.sub(r'<[^>]+>',' ',open(sys.argv[1],errors='ignore').read()); t=re.sub(r'\s+',' ',t)
for k in ['54 ?ms','clean_rawdata|clean_raw','artifactual','OpenNeuro|openneuro','pseudo-random','shrink','Spearman','tapers','circular','not differ strongly','one channel']:
    for m in list(re.finditer(k,t))[:3]: print('['+k+']',t[max(0,m.start()-260):m.end()+260],'\n')
E
```

```
paper:
10.3389-fnins.2022.869426.supp-Data_Sheet_1.docx
10.3389-fnins.2022.869426.txt
paper/10.3389-fnins.2022.869426.txt
[54 ?ms] lated potential (ERP) in response to these beep tones and shifted the cEEGrid data to align the N1 latency of the cEEGrid data to the N1 latency observed in the cap-EEG, which in turn had been corrected based on a timing test. This resulted in a time delay of 54 ms for the Jaeger study and 70 ms for the Holtze study. The difference can be explained by the different audio presentation setups as described above (for details see Jaeger et al., 2020 and Holtze et al., 2021 ). Then, the cEEGrid data were re-referenced to alg 

[clean_rawdata|clean_raw]  L4a was removed, leaving 16 cEEGrid channels per participant ( Figure 1B ) ( Debener et al., 2015 ). ## Artifact Correction Artifact correction was performed using artifact subspace reconstruction (ASR; Mullen et al., 2015 ), implemented in the EEGLAB plugin clean_rawdata (version 2.4). ASR identifies and reconstructs segments containing artifacts based on the statistics of artifact-free calibration data. In the current study, no explicit calibration data was provided, instead the plugin function automatically selected artifac 

[clean_rawdata|clean_raw] s containing artifacts based on the statistics of artifact-free calibration data. In the current study, no explicit calibration data was provided, instead the plugin function automatically selected artifact-free calibration data from the entire recording. The clean_rawdata wrapper function consists of multiple sub-functions. The sub-functions clean_flatlines and clean_channels were not used, to keep the number of channels constant for all participants, and because the interpolation of removed cEEGrid channels may not produce re 

[clean_rawdata|clean_raw] annels constant for all participants, and because the interpolation of removed cEEGrid channels may not produce reliable results (cf. Kang et al., 2015 ). As ASR requires high-pass filtered d
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; sed -n 1,12p $TMPDIR/full.txt; sed -n 78,152p $TMPDIR/nb/cells.py; sed -n 616,640p $TMPDIR/nb/cells.py; sed -n 700,712p $TMPDIR/nb/cells.py; cd $TMPDIR; $TMPDIR/v13/bin/python -c "
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as p, matplotlib.image as m
f,a=p.subplots(2,2,figsize=(20,13)); a=a.ravel()
[x.axis('off') for x in a]
for i,k in enumerate((1,2,3,4)): a[i].imshow(m.imread(f'run{k}.png'))
f.tight_layout(); f.savefig('all.png',dpi=75)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
##### None
OpenNeuro ds004015, snapshot 1.0.2: 308 files, 36 participants

##### None
three blocks of 36 participants read and preprocessed in 7.5 min

##### ['sanity']
Participants by study and attended side:
attended_ch  left  right  All
orig_study                   
holtze2021     12      9   21
jaeger2020      7      8   15
md(r'''
All 36 participants, their attended side and the selected blocks are there, and the counts by sex and the mean
age are the paper's. Every selected block fits inside its recording with no break in it, and the later blocks of
the Holtze study are all in the omnidirectional (equally loud) condition. No recording is deposited twice. The
channel files say microvolts; standard deviations of 30 to 2300 before any filter fit that, given drifts.
''')
code(r'''
print("StartTrigger markers at the last sample of the recording (not real block onsets):")
[... 106 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; date -u; grep -n -A8 "Segments (of 30)" $TMPDIR/full.txt; grep -n "sum scores\|0.95\|Black lines" $TMPDIR/full.txt | cut -c1-250; $TMPDIR/v13/bin/python - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
m=[c.source for c in nb.cells if c.cell_type=='markdown']
print(m[-1][:6000])
E
grep -n -i "bold\|\*\*" tools/entry.py | head; grep -n "np.float64\|isna().all(None)\|30 to 2300\|\*\*Open" $TMPDIR/nb/cells.py
```

```
Sat Dec 26 13:06:59 UTC 2026
171:Segments (of 30) whose reconstruction fits its own minute better than another minute of the attended story:
172-  mean 20.5, range 12 to 28; participants with fewer than 20 (exact binomial threshold): ['sub-005', 'sub-007', 'sub-009', 'sub-010', 'sub-013', 'sub-014', 'sub-017', 'sub-019', 'sub-021', 'sub-022', 'sub-024', 'sub-031', 'sub-034', 'sub-035']
173-  by selected block (mean of 10 segments): [6.6 6.6 7.3]
174-Attended against ignored story: participants with fewer than 15 of 30 right: ['sub-010', 'sub-034']
175-
176-##### ['claim:fig2a-decoding-above-chance']
177-Chance: 64.1% (adjusted Wald, as in the code), 66.7% (exact binomial, 20 of 30)
178-
179-D1 (a) markers already corrected: window 95 to 140 ms, lambda 0.001
291:Methods' filter order, component 3: same 0.00095, other 0.00046, t = 1.87, p = 0.07
300:Mean ISC score, components 1 to 3: same [0.0033  0.00367 0.00095] other [0.00027 0.00158 0.00046]
313:Sum scores range from -0.0041 to 0.0140; all points shown. Black lines: chance.
352:chance seed + 0: cEEGrid sum scores above chance: same 32, other 10 of 36; components above chance: same 2, other 0 of 3
356:chance seed + 1000: cEEGrid sum scores above chance: same 32, other 10 of 36; components above chance: same 2, other 0 of 3
357:chance seed + 2000: cEEGrid sum scores above chance: same 32, other 10 of 36; components above chance: same 2, other 0 of 3
358:chance seed + 3000: cEEGrid sum scores above chance: same 32, other 10 of 36; components above chance: same 2, other 0 of 3
359:chance seed + 4000: cEEGrid sum scores above chance: same 32, other 10 of 36; components above chance: same 2, other 0 of 3
## Summary

[... 60 more lines not kept]
```

**Agent**

Everything I need is printed. Next come the final text for the notebook, README and attempt record, so that one more run covers every edit.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; $TMPDIR/v13/bin/python - <<'E'
import os
p=os.environ['TMPDIR']+'/nb/cells.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('.isna().all(None) for','.isna().all(axis=None) for')
r('channel files say microvolts; standard deviations of 30 to 2300 before any filter fit that, given drifts.',
  'channel files say microvolts; the largest standard deviation of a channel, 283 to 2281 per participant before\nany filter, fits that, given slow drifts. Single excursions reach 125,644 in sub-029, which ASR has to deal with.')
r('**Open detail D1, the delay.**','Open detail D1, the delay.')
r('OFFSETS = (0, 1000, 2000, 3000, 4000)\n','np.set_printoptions(legacy="1.25")      # print numpy numbers as plain numbers\nOFFSETS = (0, 1000, 2000, 3000, 4000)\n')
open(p,'w').write(s)
b=os.environ['TMPDIR']+'/nb/build.py'; t=open(b).read()
if 'texts.py' not in t:
    t=t.replace("exec(open(os.environ['TMPDIR']+'/nb/cells.py').read())","""exec(open(os.environ['TMPDIR']+'/nb/cells.py').read())
exec(open(os.environ['TMPDIR']+'/nb/texts.py').read())
for c in cells:
    for k,v in TEXT.items(): c['source']=c['source'].replace('@@'+k+'@@',v.strip('\\n'))
    assert '@@' not in c['source'],c['source'][:80]""")
    open(b,'w').write(t)
E
cat > $TMPDIR/nb/texts.py <<'E'
TEXT = {}
TEXT["HEADER"] = r'''
Paper. Holtze B, Rosenkranz M, Jaeger M, Debener S, Mirkovic B (2022). Ear-EEG Measures of Auditory Attention to
Continuous Speech. Frontiers in Neuroscience.
[doi:10.3389/fnins.2022.869426](https://doi.org/10.3389/fnins.2022.869426). The claims file
`claims/holtze-2022.yaml` was written from the published full text (PMC9111016) with its supplement, and from the
paper's MATLAB code (github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, commit 95debb0).

Dataset. [OPENNEURO:ds004015](https://openneuro.org/datasets/ds004015/versions/1.0.2), snapshot 1.0.2,
[doi:10.18112/openneuro.ds004015.v1.0.2](https://doi.org/10.18112/openneuro.ds004015.v1.0.2). The paper links the
dataset and cites no version, so the most recent published snapshot is used. The versions differ in one thing
that bears on the analysis. Snapshot 1.0.1 held the audio of both books and 1.0.2 does not; the envelopes that the
paper's code computes from the audio are in both. The audio of 1.0.1 is read only to check two of these envelopes.
Files are listed for the snapshot and read by their versioned addresses.

What the dataset holds. Recordings of two cEEGrids (18 channels, 500 Hz) from all 36 participants, 15 of Jaeger et
al. (2020) and 21 of Holtze et al. (2021), who attended to one of two simultaneous audio books; the block and beep
markers; the attended side; the paper's selection of three blocks per participant; and the envelopes.

Outside input. One claim compares with the cap EEG results printed by Rosenkranz et al. (2021),
[doi:10.3389/fnins.2021.685774](https://doi.org/10.3389/fnins.2021.685774).

Method. The paper's pipeline is MATLAB code on EEGLAB, clean_rawdata 2.4 and the mTRF-Toolbox 2.1. It is written
again in Python in `ceegrid.py`, which says where each parameter comes from. The names PREP, ASR, DECODE, ISC,
ENTROPY, GROUP and INDIVIDUAL are those of the claims file. Where the Methods and the code disagree, the Methods
give the main result and the code's choice is a variant. Random draws use the claim's seed and four more.

| Claim | Data | Status |
|---|---|---|
| fig2a-decoding-above-chance | dataset | tested |
| fig2a-asr-no-effect | dataset | tested |
| fig2b-group-hyperparameters | dataset | tested |
| figs1-asr-power-change | dataset | tested |
| fig2c-individual-hyperparameters-better | dataset | tested |
| fig2d-nested-cv-group-better | dataset | tested |
| fig3a-isc-same-higher | dataset | tested |
| fig3a-isc-same-higher-33-of-36 | dataset | tested |
| fig3c-components-1-2-higher | dataset | tested |
| fig3c-component-3-no-difference | dataset | tested |
| fig3c-components-above-chance | dataset | tested |
| fig3b-classify-left | dataset | tested |
| fig3b-classify-right | dataset | tested |
| figs2-patterns-similar | dataset | tested |
| disc-isc-less-above-chance-than-cap | with inputs | tested |
| fig4b-entropy-decreases | dataset | tested |
| figs3-entropy-individual | dataset | tested |
| fig4c-alpha-increases | dataset | tested |
| fig5-gain-isc-correlate | dataset | tested |
| figs4a-gain-entropy-none | dataset | tested |
| results-gain-entropy-none-within | dataset | tested |
| figs4b-isc-entropy-none | dataset | tested |
'''
TEXT["CLOCK"] = r'''
The reconstruction fits the envelope of its own minute better than that of another minute in 20.5 of 30 segments
on average (15 expected without a relation), and as well in the later blocks as in the first. So the block markers,
the recordings, the envelopes and the attended side belong together for the group. For the 14 participants listed
with fewer than 20 segments this check does not establish it one by one. Two participants, sub-010 and sub-034,
decode the attended story below half of the time. They are kept, as the paper excludes nobody.
'''
C = {}
C["fig2a-decoding-above-chance"] = r'''
**Result: reproduced.** The grand average accuracy is 72.41% (paper 72.13%), above the 64.1% chance level of the
code, and 27 of 36 participants are above it. The exact binomial threshold of 66.7% is passed too. With the extra
shift of reading (b) the accuracy is 71.94%, and with Spearman correlations 72.87%.
'''
C["fig2a-asr-no-effect"] = r'''
**Result: reproduced.** Accuracy is 71.20% without and 72.41% with ASR (paper 71.3 and 72.13), 1.20 points higher
with ASR and not significant (Z = 0.79, p = 0.43; paper Z = 0.84, p = 0.4). Reading (b) gives p = 0.61, and the
paper's pair applied to both versions p = 0.28.
'''
C["fig2b-group-hyperparameters"] = r'''
**Result: partially reproduced.** Under reading (a) the best window is the paper's, 95 to 140 ms, with lambda 10^-3
where the paper has 10^-2. The paper's pair is one segment of 1080 below the best (72.31 against 72.41%), and only
that one pair of 517 is above it, so the difference in lambda is within what small numerical differences can change.
Under reading (b) the best window is 20 to 65 ms and the paper's pair is 39 segments below the best. The outcome
rests on the assumption that the archived markers are already corrected, which the N1 latencies above support.
'''
C["figs1-asr-power-change"] = r'''
**Result: reproduced.** Between 2 and 8 Hz, 73.03% of 64,800 segments change by less than 0.1 dB (paper 73.41) and
5.67% by more than 3 dB (paper 6.12), both within tolerance. For 8 to 12 Hz, the band the Results sentence names,
the shares are 74.75 and 5.14%, and the second is outside the tolerance. The share of nearly unchanged segments
ranges from 22 to 99% over participants.
'''
C["fig2c-individual-hyperparameters-better"] = r'''
**Result: reproduced.** Individual hyperparameters give 82.87% (paper 82.59) against 72.41% for the group's
(Z = 5.12, p = 3.1e-07; paper Z = 5.04). Reading (b) gives 83.52%. No participant is lower with individual
hyperparameters, and none can be, since the individual accuracy is the maximum over a grid that contains the group
pair. The nested cross-validation below removes this advantage.
'''
C["fig2d-nested-cv-group-better"] = r'''
**Result: reproduced.** With nested cross-validation the group pair gives 69.14% and the individual pairs 66.09%
(Z = -2.80, p = 0.0051; paper Z = -3.88, p < 0.001), below 72.41 and 82.87% with standard cross-validation. The drop
is large for individual hyperparameters (16.8 points) and small for the group's (3.3). Over the five seeds Z is
-2.80 to -3.52, always with p < 0.05. One draw for all participants, as in the code, gives Z = -3.51, and
reading (b) Z = -3.24. The code's tie-break changes the individual accuracy by 0.3 points or less.
'''
C["fig3a-isc-same-higher"] = r'''
**Result: reproduced.** ISC sum scores are higher with those attending to the same story, 0.0079 against 0.0023
(t = 7.70, p = 4.9e-09; paper t = 8.24). The code's filter order gives t = 8.33, other ASR block lengths 7.62 to
8.68, and the effect is there in both studies (t = 4.51 and 6.42).
'''
C["fig3a-isc-same-higher-33-of-36"] = r'''
**Result: reproduced.** The score is higher in the same condition for 32 of 36 participants (paper 33). The code's
filter order gives 33, and the other ASR block lengths 33 or 34.
'''
C["fig3c-components-1-2-higher"] = r'''
**Result: reproduced.** The same score is higher for component 1 (t = 7.78, p = 3.8e-09; paper t = 7.93) and
component 2 (t = 5.22, p = 8.2e-06; paper t = 6.2). Every variant gives p below 1e-04 for both.
'''
C["fig3c-component-3-no-difference"] = r'''
**Result: reproduced.** The third component does not differ significantly (0.00095 against 0.00046, t = 1.87,
p = 0.070; paper t = 1.5, p = 0.14). The code's filter order gives p = 0.20. The absence is fragile: with ASR block
lengths that follow from 512 MB of memory the Methods' filter order gives t = 2.41, p = 0.021. The paper's version
of clean_rawdata uses 64 MB, as the main result does.
'''
C["fig3c-components-above-chance"] = r'''
**Result: reproduced.** In the same condition components 1 and 2 (0.0033 and 0.0037) are above chance (0.0026 and
0.0025) and component 3 (0.0010) is not (0.0026). This fits readings (a) and (c). No component is above chance in
the other condition, so reading (b) does not hold. All five seeds agree.
'''
C["fig3b-classify-left"] = r'''
**Result: reproduced.** The area under the curve is 92.26% (paper 97.83), within tolerance and above the chance
level of 65.63% (paper 65.94; 65.63 to 65.96 over five seeds). The code's filter order gives 97.83%, the paper's
number.
'''
C["fig3b-classify-right"] = r'''
**Result: reproduced.** The area under the curve is 78.64% (paper 80.05), within tolerance and above the chance
level of 65.34% (65.34 to 66.25 over five seeds). The code's filter order gives 79.26%. The Jaeger participants
alone give 92.9% and the Holtze participants 66.7%.
'''
C["figs2-patterns-similar"] = r'''
**Result: reproduced, resting on a judgement by eye.** With signs aligned, each component resembles the component
of the same rank in the other two sets, reading (a). Component 1 is positive at the front of both ears, component 2
sets the left ear against the front of the right ear, and component 3 sets one ear against the other. Correlations over the
16 channels between components of the same rank are 0.70 to 0.92 in size, and each component's best match has its
own rank. The clearest difference is in component 2, whose left ear part is stronger in left-attending participants.
The paper gives no measure, so the outcome is marked as resting on an assumption.
'''
C["disc-isc-less-above-chance-than-cap"] = r'''
**Result: reproduced.** In the same condition 32 of 36 cEEGrid sum scores (89%) and 2 of 3 components are above
chance, against 41 of 41 and 3 of 3 for cap EEG in Rosenkranz et al. (2021). In the other condition it is 10 of 36
(28%) and none, against 36 of 41 (88%) and one. Both counts are lower under every reading and every seed. The cap
counts are read from that paper's text, for 41 participants where 36 are analysed here, so shares are compared.
'''
C["fig4b-entropy-decreases"] = r'''
**Result: reproduced.** Grand average entropy falls over the 30 minutes (rho = -0.826, p = 1.8e-08; paper -0.81).
All 16 channels give -0.818, and the four other draws -0.826 to -0.827. The studies alone give -0.54 (Jaeger) and
-0.77 (Holtze).
'''
C["figs3-entropy-individual"] = r'''
**Result: reproduced.** Entropy falls significantly in 13 participants, rises in 3 and does not change
significantly in 20. This matches the counts drawn in Supplementary Figure 3 (12, 3, 21), reading (b), within
10%, and not the Results sentence (12, 5, 19), reading (a), whose 5 increases are not found. All 16 channels, as in
the code, give the figure's counts exactly. All five draws agree.
'''
C["fig4c-alpha-increases"] = r'''
**Result: reproduced.** Normalized alpha power rises over the 30 minutes (rho = 0.818, p = 3.4e-08; paper 0.82).
The other draws give 0.815 to 0.818 and all 16 channels 0.822. The rise is clear in the Holtze study alone (0.78)
and not significant in the Jaeger study alone (0.29, p = 0.12).
'''
C["fig5-gain-isc-correlate"] = r'''
**Result: not reproduced.** The correlation is 0.077 with one-sided p = 0.33 (two-sided 0.66), where the paper has
0.3 and p = 0.04. It is positive and not significant in 15 of the 16 variants with a positive value. The exception
combines three departures from the main analysis, the further shift of reading (b), the code's filter order and
ASR block lengths from 512 MB, and gives 0.327 with one-sided p = 0.026, two-sided 0.051. With group-level
hyperparameters and the Methods' filter order the correlation is -0.013. The two studies alone point opposite ways
(-0.35 and 0.32). A rank correlation of 0.3 with 36 participants has a 95% interval of -0.04 to 0.58, which contains
the value found here, so the result says that the correlation depends on small processing choices. It does not show
that there is none.
'''
C["figs4a-gain-entropy-none"] = r'''
**Result: reproduced.** The correlation is -0.305 with p = 0.070 (paper -0.22, p = 0.19), so the paper's test does
not find a relation. Every draw, all 16 channels, and reading (b) give -0.290 to -0.309 with p from 0.066 to 0.086.
'''
C["results-gain-entropy-none-within"] = r'''
**Result: reproduced, under an assumption.** With the archived markers taken as already corrected, reading (a), no
participant of 36 has p < 0.05 (smallest 0.155, rho -0.24 to 0.27), and the same holds for every draw and for all 16
channels. With the further shift of reading (b) one participant, sub-014, has p = 0.027, which would make the claim
not reproduced. About 1.8 of 36 tests are expected below 0.05 by chance, so the claim is hard to meet as written.
'''
C["figs4b-isc-entropy-none"] = r'''
**Result: reproduced.** The correlation is 0.051 with p = 0.77 (paper 0.06, p = 0.73). All 16 channels give 0.069,
and every variant has p of 0.56 or more.
'''
for k, v in C.items():
    TEXT["R:" + k] = v
TEXT["SUMMARY"] = r'''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| fig2a-decoding-above-chance | dataset | reproduced |
| fig2a-asr-no-effect | dataset | reproduced |
| fig2b-group-hyperparameters | dataset | partially reproduced (assumption) |
| figs1-asr-power-change | dataset | reproduced |
| fig2c-individual-hyperparameters-better | dataset | reproduced |
| fig2d-nested-cv-group-better | dataset | reproduced |
| fig3a-isc-same-higher | dataset | reproduced |
| fig3a-isc-same-higher-33-of-36 | dataset | reproduced |
| fig3c-components-1-2-higher | dataset | reproduced |
| fig3c-component-3-no-difference | dataset | reproduced |
| fig3c-components-above-chance | dataset | reproduced |
| fig3b-classify-left | dataset | reproduced |
| fig3b-classify-right | dataset | reproduced |
| figs2-patterns-similar | dataset | reproduced (assumption) |
| disc-isc-less-above-chance-than-cap | with inputs | reproduced |
| fig4b-entropy-decreases | dataset | reproduced |
| figs3-entropy-individual | dataset | reproduced |
| fig4c-alpha-increases | dataset | reproduced |
| fig5-gain-isc-correlate | dataset | not reproduced |
| figs4a-gain-entropy-none | dataset | reproduced |
| results-gain-entropy-none-within | dataset | reproduced (assumption) |
| figs4b-isc-entropy-none | dataset | reproduced |

How the analysis differs from the paper's.

- EEGLAB, clean_rawdata and the mTRF-Toolbox are written again in Python. While preparing, the ASR and mTRF ports
  were compared with the original MATLAB code run in Octave on one participant's data and agreed to rounding error;
  that comparison is not run here. MATLAB's pmtm could not be compared.
- The archived markers are taken as already corrected for the delay in the Methods, and a further shift is shown
  beside it.
- Where the Methods and the code disagree (order of filtering and down-sampling, channels averaged for the entropy,
  held-out segments per participant), the Methods are followed.
- The envelopes are the stored ones. The audio is no longer in the dataset.
- Random draws cannot match the paper's, which gives no seeds. clean_channels flags one channel in each of six
  participants here (three in the paper) under the claim's seed, and other channels under other seeds.

What was found about the dataset.

- It does not say whether the recordings or markers are already corrected for the 54 and 70 ms delays the Methods
  describe. The N1 to the beeps, at about 105 ms in both studies, suggests they are.
- The audio files were removed in snapshot 1.0.2. The envelope files that remain are not described.
- In four recordings the StartTrigger markers of blocks that were not recorded sit on the last sample.
- The event value Calib_End has no description, durations are in samples, and BIDSVersion is "v5.2".
'''
E
$TMPDIR/v13/bin/python $TMPDIR/nb/build.py && sed -i 's/runtime_minutes: 40/runtime_minutes: 42/' entries/holtze-2022/entry.yaml
grep -c "rho = " $TMPDIR/full.txt; grep "one-sided p" $TMPDIR/full.txt; grep numpy== entries/holtze-2022/requirements.lock.txt
grep -n "MATLAB\|not in\|Four\|BIDS" $TMPDIR/ros.txt | head -3
```

```
<persisted-output>
Output too large (61.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/447c6cdc-6d35-4be4-81cf-23c21fc4298f/tool-results/bxlpfoi30.txt

Preview (first 2KB):
63
main, D1 (a); Methods' filter order: rho = 0.077, one-sided p = 0.328, two-sided p = 0.657
main, D1 (a); code's filter order: rho = 0.144, one-sided p = 0.201, two-sided p = 0.402
main, D1 (a); Methods' order, ASR memory 512 MB: rho = 0.167, one-sided p = 0.165, two-sided p = 0.330
main, D1 (a); code's order, ASR memory 512 MB: rho = 0.265, one-sided p = 0.059, two-sided p = 0.118
main, D1 (a); Methods' order, ASR in one block: rho = 0.098, one-sided p = 0.284, two-sided p = 0.568
main, D1 (a); code's order, ASR in one block: rho = 0.160, one-sided p = 0.176, two-sided p = 0.352
D1 (b); Methods' filter order: rho = 0.152, one-sided p = 0.189, two-sided p = 0.377
D1 (b); code's filter order: rho = 0.260, one-sided p = 0.063, two-sided p = 0.125
D1 (b); Methods' order, ASR memory 512 MB: rho = 0.236, one-sided p = 0.083, two-sided p = 0.166
D1 (b); code's order, ASR memory 512 MB: rho = 0.327, one-sided p = 0.026, two-sided p = 0.051
D1 (b); Methods' order, ASR in one block: rho = 0.168, one-sided p = 0.164, two-sided p = 0.327
D1 (b); code's order, ASR in one block: rho = 0.238, one-sided p = 0.081, two-sided p = 0.162
Spearman in the decoder (figure legends); Methods' filter order: rho = 0.071, one-sided p = 0.340, two-sided p = 0.679
Spearman in the decoder (figure legends); code's filter order: rho = 0.141, one-sided p = 0.206, two-sided p = 0.412
group-level hyperparameters; Methods' filter order: rho = -0.013, one-sided p = 0.531, two-sided p = 0.938
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cat > $TMPDIR/fix.py <<'E'
import os
p=os.environ['TMPDIR']+'/nb/texts.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""0.3 and p = 0.04. It is positive and not significant in 15 of the 16 variants with a positive value. The exception
combines three departures from the main analysis, the further shift of reading (b), the code's filter order and
ASR block lengths from 512 MB, and gives 0.327 with one-sided p = 0.026, two-sided 0.051.""",
"""0.3 and p = 0.04. Of the 16 versions of the analysis above, 15 give a positive correlation and one of these is
significant. That one combines three departures from the main analysis, the further shift of reading (b), the code's
filter order and ASR block lengths from 512 MB, and gives 0.327 with one-sided p = 0.026, two-sided 0.051.""")
r("changes the individual accuracy by 0.3 points or less","lowers the individual accuracy by less than 0.4 points")
open(p,'w').write(s)
E
$TMPDIR/v13/bin/python $TMPDIR/fix.py
grep "code's tie-break\|with the code" $TMPDIR/full.txt | grep -o "individual [0-9.]*%\|tie-break [0-9.]*%" | paste - -
$TMPDIR/v13/bin/python $TMPDIR/nb/build.py
cat > entries/holtze-2022/README.md <<'E'
# Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022) from OpenNeuro ds004015

Tests the findings of [Holtze et al. (2022)](https://doi.org/10.3389/fnins.2022.869426) on
[OPENNEURO:ds004015](https://openneuro.org/datasets/ds004015/versions/1.0.2), snapshot 1.0.2. The dataset
holds the ear-EEG (cEEGrid) recordings of the paper's 36 participants, who listened to one of two
simultaneous audio books.

| Claim | Outcome |
|---|---|
| The attended speaker is decoded above chance (72.13%) | Reproduced |
| Artifact correction does not significantly raise the accuracy | Reproduced |
| Best group hyperparameters are 95 to 140 ms and 10^-2 | Partially reproduced, on an assumption |
| Artifact correction leaves most 1 s segments nearly unchanged | Reproduced |
| Individual hyperparameters give a higher accuracy (82.59%) | Reproduced |
| With nested cross-validation the group's hyperparameters do better | Reproduced |
| Intersubject correlation (ISC) is higher with the same story | Reproduced |
| It is higher in 33 of 36 participants | Reproduced |
| The effect is there in components 1 and 2 | Reproduced |
| There is no evidence of it in component 3 | Reproduced |
| Only components 1 and 2 are above chance | Reproduced |
| Left-attending participants are classified from ISC (97.83%) | Reproduced |
| Right-attending participants are classified from ISC (80.05%) | Reproduced |
| Spatial patterns are similar for left, right and all | Reproduced, on an assumption |
| ISC is less often above chance than for cap EEG | Reproduced, with inputs |
| Spectral entropy falls over 30 minutes | Reproduced |
| Entropy falls in 12, rises in 5 and does not change in 19 participants | Reproduced, as drawn in the figure |
| Alpha power rises over 30 minutes | Reproduced |
| Attentional gain in envelope tracking correlates with the ISC effect | Not reproduced |
| Attentional gain is not related to entropy across participants | Reproduced |
| Nor over time within any participant | Reproduced, on an assumption |
| The ISC effect is not related to entropy | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The Methods correct the recordings for delays of 54 and 70 ms, and neither the dataset nor the code says whether
the archived markers are already corrected. The notebook takes them as corrected, which the response to the beeps
supports, and shows the other reading. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/holtze-2022-01.yaml`](../../attempts/holtze-2022-01.yaml).

Checks made on the data: the counts of participants, sexes, ages, attended sides and selected blocks; that every
selected block fits inside its recording without a break; that no recording is deposited twice; that beep markers
and block markers line up with the EEG response and the envelopes; and that two stored envelopes equal those
computed from the audio of snapshot 1.0.1.

- `reproduce_holtze_2022.ipynb`: the analysis. It takes about 42 minutes on four CPUs, 28 of them the nested
  cross-validation.
- `ceegrid.py`: reading the recordings, and Python versions of the parts of clean_rawdata 2.4 (artifact subspace
  reconstruction), EEGLAB's filters, the mTRF-Toolbox 2.1 and MATLAB's pmtm that the paper uses, with
  correlated component analysis. Other notebooks on this dataset can import it.
E
cat > $TMPDIR/att.py <<'E'
import yaml,sys,os
NB='reproduce_holtze_2022.ipynb'
D1='Assumed that the archived markers are already corrected for the delay that the Methods describe (Preprocessing, "This resulted in a time delay of 54 ms for the Jaeger study and 70 ms for the Holtze study"), so no shift is applied (open detail D1, reading a). The code applies none, and the N1 to the beeps follows the archived markers by about 105 ms in both studies. The result with the shift applied (reading b) is shown beside it.'
D1n='Open detail D1. No delay is applied, as in the code; the result with a shift of 54 and 70 ms (Methods, Preprocessing) is a variant and gives the same outcome.'
PORT='ASR of clean_rawdata 2.4 and mTRFattncrossval of the mTRF-Toolbox 2.1 are rewritten in Python from their sources.'
ASRP='ASR of clean_rawdata 2.4 is rewritten in Python from its source.'
ENV='The envelopes stored in the dataset are used, since snapshot 1.0.2 no longer holds the audio.'
ISCD="The Methods' order, filtering before down-sampling, is the main result; the code's order is a variant."
SHR='The within-participant covariance is shrunk (gamma 0.4), as in the code (02_ISC_04_same_other); the Methods do not mention it.'
MEM="ASR block lengths follow the 64 MB default of clean_rawdata 2.4, the version the Methods name; 512 MB and one single block are shown as variants."
CH='clean_channels draws random subsets of channels and the paper gives no seed. Under the claims\' seed it flags one channel in each of six participants, where the Methods say one in each of three.'
CH2='The channels left out are drawn once, under the seed of fig4b-entropy-decreases, for all entropy claims.'
FILT='The filter from 1 to 40 Hz before the spectrum is taken from the code (03_SpE_01); the Methods do not mention it.'
PM="MATLAB's pmtm with adaptive weights is rewritten in Python and could not be compared with MATLAB."
O=[]
def o(claim,outcome,notes,dev,measured=None,assumed=False):
    d=dict(claim=claim,outcome=outcome,notebook=NB,output='claim:'+claim)
    if measured is not None: d['measured']=measured
    if assumed: d['assumed']=True
    d['notes']=notes; d['deviations']=dev; O.append(d)
o('fig2a-decoding-above-chance','reproduced',
 "Accuracy 72.41% over 36 participants (range 40.0 to 96.7), above the code's chance level of 64.1% and the exact binomial 66.7%. 27 participants are above chance under either level. Reading (b) of D1 gives 71.94%, Spearman correlations 72.87%. Jaeger participants 69.78%, Holtze participants 74.29%.",
 [PORT,ENV,D1n],72.41)
o('fig2a-asr-no-effect','reproduced',
 'Without ASR 71.20%, with ASR 72.41%, a difference of 1.20 points with Z = 0.79, p = 0.43 (28 non-zero differences). Reading (b) of D1 gives 71.57 and 71.94%, p = 0.61. The pair of 95 to 140 ms and 0.01 for both gives 71.02 and 72.31%, p = 0.28.',
 [PORT,ENV,D1n],[71.20,72.41])
o('fig2b-group-hyperparameters','partially_reproduced',
 "Under reading (a) of D1 the best pair is 95 to 140 ms with lambda 0.001 (782 of 1080 segments, 72.41%). The paper's pair is one segment lower (781, 72.31%) and is second of 517. Under reading (b) the best pair is 20 to 65 ms with lambda 10 (71.94%), and the paper's pair is 39 segments below, which would not reproduce the claim. The choice of lambda rests on one segment, which small numerical differences can change. Question for the paper's authors. The Methods shift the EEG by 54 and 70 ms, the code does not, and the dataset does not say; are the archived recordings or markers already corrected. Reading (a) was assumed.",
 [D1,PORT,ENV],[95,140,0.001],True)
o('figs1-asr-power-change','reproduced',
 'Of 64,800 segments 73.03% change by less than 0.1 dB and 5.67% by more than 3 dB (2 to 8 Hz). For 8 to 12 Hz the shares are 74.75 and 5.14%, the second outside the tolerance. Over participants the share below 0.1 dB is 22 to 99%.',
 [ASRP,'The band is 2 to 8 Hz, as in the Methods, the legend and the code; the 8 to 12 Hz of the Results sentence is a variant.'],[73.03,5.67])
o('fig2c-individual-hyperparameters-better','reproduced',
 'Individual 82.87% against group 72.41%, Z = 5.12, p = 3.1e-07. Reading (b) of D1 gives 83.52 against 71.94%, Z = 5.11. The individual accuracy is the maximum over a grid that contains the group pair, so it cannot be lower for any participant, and the test has little meaning without the nested cross-validation.',
 [PORT,ENV,D1n],82.87)
o('fig2d-nested-cv-group-better','reproduced',
 "Nested accuracies are 69.14% for the group pair and 66.09% for the individual pairs, Z = -2.80, p = 0.0051, group higher in 25 of 36. Both are below the standard values (72.41 and 82.87%); the drop is 3.3 and 16.8 points. Over the five seeds the group gives 68.12 to 69.17%, the individual pairs 65.06 to 66.09%, Z = -2.80 to -3.52 and p at most 0.0051. The same draw for all participants gives Z = -3.51, the code's tie-break Z = -3.20, reading (b) of D1 Z = -3.24. The effect is weaker than the paper's Z = -3.88 in every version.",
 [PORT,ENV,D1n,"Held-out segments are drawn per participant (Methods); the code's single draw for all is a variant. The paper gives no seed."])
o('fig3a-isc-same-higher','reproduced',
 "Mean ISC sum score 0.00791 (same) against 0.00232 (other), t = 7.70, p = 4.9e-09. The code's filter order gives t = 8.33, and other ASR block lengths t = 7.62 to 8.68. Jaeger participants t = 4.51, Holtze participants t = 6.42.",
 [ASRP,ISCD,SHR,MEM])
o('fig3a-isc-same-higher-33-of-36','reproduced',
 "32 of 36; not higher in sub-007, sub-008, sub-031 and sub-036. The code's filter order gives 33, other ASR block lengths 33 or 34.",
 [ASRP,ISCD,SHR,MEM],32)
o('fig3c-components-1-2-higher','reproduced',
 "Component 1 t = 7.78, p = 3.8e-09; component 2 t = 5.22, p = 8.2e-06. The code's filter order gives t = 7.35 and 6.21. All variants have p below 1e-04 for both.",
 [ASRP,ISCD,SHR,MEM])
o('fig3c-component-3-no-difference','reproduced',
 "Same 0.00095 against other 0.00046, t = 1.87, p = 0.070. The code's filter order gives t = 1.29, p = 0.20. The absence is fragile. With ASR block lengths from 512 MB of memory the Methods' filter order gives t = 2.41, p = 0.021, and the code's order p = 0.085; with one single block p = 0.066 and 0.12.",
 [ASRP,ISCD,SHR,MEM])
o('fig3c-components-above-chance','reproduced',
 'Same condition, components 1 to 3 are 0.00330, 0.00367 and 0.00095 against chance levels of 0.00262, 0.00253 and 0.00260. Other condition, 0.00027, 0.00158 and 0.00046, all below chance. The claim holds under readings (a), the same condition, and (c), at least one condition, and not under (b), both conditions. Over the five seeds the chance levels in the same condition are 0.00252 to 0.00270 for component 1, 0.00251 to 0.00260 for component 2 and 0.00243 to 0.00260 for component 3, with the same result.',
 [ASRP,ISCD,SHR,'The paper does not say in which condition a component must exceed chance; three readings are shown and two match.'])
o('fig3b-classify-left','reproduced',
 "Area under the curve 92.26%, chance 65.63% (65.63 to 65.96 over the five seeds). The code's filter order gives 97.83%, the paper's value, and other ASR block lengths 94.12 to 98.45%.",
 [ASRP,ISCD,SHR,MEM],[92.26,65.63])
o('fig3b-classify-right','reproduced',
 "Area under the curve 78.64%, chance 65.34% (65.34 to 66.25 over the five seeds). The code's filter order gives 79.26%, other ASR block lengths 81.42 to 84.83%. Jaeger participants alone 92.9%, Holtze participants alone 66.7%.",
 [ASRP,ISCD,SHR,MEM],[78.64,65.34])
o('figs2-patterns-similar','reproduced',
 "Judged by eye under reading (a), components of the same rank. Correlations over the 16 channels between components of the same rank are 0.70 to 0.92 in absolute value, and each component's best match in another set has its own rank; with the code's filter order 0.69 to 0.97. Component 2 differs most, with a stronger left ear part in left-attending participants. Question for the paper's authors. By which measure, if any, were the patterns judged not to differ strongly.",
 ['Assumed that agreement by eye of sign-aligned maps is what the paper means, since it gives no measure or threshold.',ASRP,ISCD],None,True)
o('disc-isc-less-above-chance-than-cap','reproduced',
 'Same condition, 32 of 36 sum scores (89%) and 2 of 3 components above chance, against 41 of 41 and 3 of 3 for cap EEG. Other condition, 10 of 36 (28%) and 0, against 36 of 41 (88%) and 1. Together 42 of 72 (58%) against 77 of 82 (94%). Both counts are lower under all three readings and all five seeds. The cap counts come from the text of Rosenkranz et al. (2021); the cap recordings are available from its authors on request only, so whether a difference comes from the sensors or from the participants and processing cannot be separated here.',
 ['Shares of participants are compared, since the cap results cover 41 participants and the cEEGrid results 36.',
  'The cap component counts are read from sentences of the Results and Discussion of Rosenkranz et al. (2021), such as "for ISC other only the first component was clearly above chance".',ASRP,ISCD])
o('fig4b-entropy-decreases','reproduced',
 'rho = -0.826, p = 1.8e-08. The other four draws of clean_channels give -0.826 to -0.827 and all 16 channels -0.818. Jaeger participants alone -0.54 (p = 0.0021), Holtze participants alone -0.77.',
 [ASRP,PM,FILT,CH],-0.826)
o('figs3-entropy-individual','reproduced',
 "13 decreases, 3 increases and 20 without a significant change, the same under all five draws. Reading (b), the counts drawn in Supplementary Figure 3 (12, 3, 21), matches within 10%. Reading (a), the counts of the Results (12, 5, 19), does not, for its 5 increases. All 16 channels, as in the code, give 12, 3 and 21, the figure's counts.",
 [ASRP,PM,FILT,CH,CH2,'The Results and Supplementary Figure 3 give different counts; both are kept as readings and the figure matches.'],[13,3,20])
o('fig4c-alpha-increases','reproduced',
 'rho = 0.818, p = 3.4e-08. The other four draws give 0.815 to 0.818 and all 16 channels 0.822. Holtze participants alone 0.78, Jaeger participants alone 0.29 (p = 0.12).',
 [ASRP,PM,FILT,CH,CH2],0.818)
o('fig5-gain-isc-correlate','not_reproduced',
 "rho = 0.077, one-sided p = 0.33, two-sided p = 0.66. Of 16 versions of the analysis 15 are positive and one is significant. That one combines reading (b) of D1, the code's filter order and ASR block lengths from 512 MB (rho = 0.327, one-sided p = 0.026, two-sided 0.051). The code's filter order alone gives 0.144, with 512 MB 0.265 (p = 0.059), reading (b) alone 0.152, group-level hyperparameters -0.013. Jaeger participants alone -0.35, Holtze participants alone 0.32. A rank correlation of 0.3 with 36 participants has a 95% interval of -0.04 to 0.58, which contains the value found, so this result shows that the correlation depends on small processing choices and is not evidence that there is none. Question for the paper's authors. Which memory setting or version of clean_rawdata produced the archived results, and was a delay applied.",
 [PORT,ENV,D1n,ISCD,SHR,MEM,'The one-sided test is taken from the code (04_BTW_01); the paper does not say that its test is one-sided.'],0.077)
o('figs4a-gain-entropy-none','reproduced',
 'rho = -0.305, p = 0.070. The other draws, all 16 channels and reading (b) of D1 give -0.290 to -0.309 with p from 0.066 to 0.086.',
 [PORT,ENV,D1n,PM,FILT,CH,CH2])
o('results-gain-entropy-none-within','reproduced',
 "Under reading (a) of D1, 0 of 36 participants have p < 0.05 (smallest p 0.155, rho -0.24 to 0.27), and the same count holds under all five draws and with all 16 channels (smallest p 0.078). Under reading (b) sub-014 has rho = -0.40, p = 0.027, which would not reproduce the claim, and with all 16 channels sub-031 too. By chance 1.8 of 36 tests are expected below 0.05. Question for the paper's authors. Are the archived markers already corrected for the delay (see fig2b-group-hyperparameters). Reading (a) was assumed.",
 [D1,PORT,ENV,PM,FILT,CH,CH2,'The paper does not describe a test for this analysis or a correction for 36 tests; an uncorrected two-sided Spearman test is used, as the criterion says.'],None,True)
o('figs4b-isc-entropy-none','reproduced',
 "rho = 0.051, p = 0.77. The other draws give 0.050 to 0.059, all 16 channels 0.069. With the code's filter order and other ASR block lengths rho is -0.023 to 0.101 and p at least 0.56.",
 [ASRP,ISCD,SHR,MEM,PM,FILT,CH,CH2])
F=[]
def f(kind,st,**k): F.append(dict(kind=kind,statement=st,**k))
f('metadata_insufficient','The Methods shift the EEG by 54 ms (Jaeger study) and 70 ms (Holtze study) to correct a delay. Neither the README nor the sidecars say whether the archived recordings or markers already include this correction. The N1 to the beeps follows the beep markers by about 105 ms in both studies, which suggests that they do. A user who applies the shift again moves the best decoding window from 95 to 140 ms to 20 to 65 ms.',severity='major',notebook=NB,output='finding-delay-undocumented')
f('data_missing','The ten audio files of the two audio books, which the paper\'s code reads, are in snapshot 1.0.1 and were removed in 1.0.2. The 64 Hz envelopes computed from them remain in the stimuli folder, but the README does not mention them. Two of the ten were checked against the audio of 1.0.1 and agree.',severity='minor',versions=['1.0.2'],notebook=NB,output='finding-audio-removed')
f('metadata_error','In sub-002, sub-005, sub-006 and sub-013 one to three StartTrigger markers, of blocks that were not recorded, sit on the last sample of the recording. They read as block onsets with no data after them. None of the three blocks the paper selects is affected.',severity='minor',notebook=NB,output='finding-clamped-markers')
f('metadata_error','The event value Calib_End is used and not described in events.json. Event durations are given in samples (1.0), where BIDS uses seconds. BIDSVersion is "v5.2", which is not a BIDS version.',severity='minor',notebook=NB,output='finding-event-metadata')
f('paper_inconsistency','The Results give the power change due to artifact correction for 8 to 12 Hz. The Methods, Supplementary Figure 1 and the code use 2 to 8 Hz. The printed percentages match 2 to 8 Hz here (73.03 and 5.67%) better than 8 to 12 Hz (74.75 and 5.14%).')
f('paper_inconsistency','The Results count 5 participants with a significant increase in entropy and 19 without a change. Supplementary Figure 3 marks 3 and 21. The data give 3 and 21 with the code\'s average over all channels, as in the figure.')
f('paper_inconsistency','The legends of Figure 5 and Supplementary Figure 4 call the correlations of reconstructed and presented envelopes Spearman correlations. The Methods and the code use Pearson correlations.')
f('code_mismatch','The Methods shift the EEG by 54 and 70 ms before the analysis. The published code applies no shift.')
f('code_mismatch','For the intersubject correlations the Methods filter from 1 to 40 Hz and then down-sample. The code down-samples between the low-pass and the high-pass filter, which changes the high-pass filter. The code\'s order gives the paper\'s 97.83% for classifying the left story and its 33 of 36 participants; the Methods\' order gives 92.26% and 32.')
f('code_mismatch','The Methods average entropy over the channels that are not artifactual. The code averages it over all 16 channels for Figure 4B and Supplementary Figures 3 and 4.')
f('code_mismatch','In the nested cross-validation the Methods draw the held-out segments for each participant and break ties by the lowest prediction error. The code draws them once for all participants, and its index takes the error of a single segment, from the second repeat on one of an earlier repeat. The outcome does not depend on either.')
f('other','The correlation of Figure 5 is printed as rho = 0.3, p = 0.04 without saying that the test is one-sided, as it is in the code. A two-sided test of rho = 0.3 with 36 participants gives p of about 0.075.',about='paper')
f('methods_unavailable','Question for the authors. Are the archived recordings or markers already corrected for the 54 and 70 ms delays. This attempt assumed that they are. If they are not, the group-level window does not match the paper and one participant shows a relation of gain and entropy over time.')
f('methods_unavailable','Question for the authors. Which build and memory setting of clean_rawdata was used for the results. The setting fixes the block lengths of the artifact correction, and the correlation of Figure 5 ranges from 0.08 to 0.27 and the p-value of the third component from 0.02 to 0.20 with it and the filter order. This attempt used the 64 MB default of version 2.4.')
f('methods_unavailable','Question for the authors. By which measure, if any, were the spatial patterns of Supplementary Figure 2 judged not to differ strongly. This attempt compared them by eye.')
f('methods_unavailable','Question for the authors. Which three participants and channels were flagged as artifactual. The function draws random subsets, no seed is given, and the draws here flag between five and nine participants.')
A=dict(schema_version=3,id='holtze-2022-01',datasets=[dict(archive='openneuro',id='ds004015',version='1.0.2',doi='10.18112/openneuro.ds004015.v1.0.2',relation='primary')],
 paper='doi:10.3389/fnins.2022.869426',date=__import__('datetime').date(2026,12,26),entry='holtze-2022',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51941425975')),
 inputs=[dict(what='Counts of cap EEG intersubject correlation scores above chance (sum scores of 41 of 41 participants in the same condition and 36 of 41 in the other; components 3 of 3 and 1 of 3), read from the text of Rosenkranz et al. (2021). Used only for disc-isc-less-above-chance-than-cap.',source='doi:10.3389/fnins.2021.685774')],
 outcomes=O,findings=F)
for x in O:
    for t in [x['notes']]+x['deviations']: assert ': ' not in t and '—' not in t and 'rather' not in t,t
for x in F: assert ': ' not in x['statement'],x
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
open('attempts/holtze-2022-01.yaml','w').write(yaml.dump(A,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
E
$TMPDIR/v13/bin/python $TMPDIR/att.py && $TMPDIR/v13/bin/python tools/entry.py check entries/holtze-2022 2>&1 | tail -20
grep "^draw" $TMPDIR/full.txt | head -5; cat papers/datasets/holtze-2022.yaml; ls tools; grep -rn "relation" papers/datasets/holtze-2022.yaml; git status --short
```

```
individual 66.09%	tie-break 65.75%
individual 66.03%	tie-break 65.73%
individual 65.37%	tie-break 65.31%
individual 65.08%	tie-break 65.28%
individual 65.06%	tie-break 65.00%
individual 65.09%	tie-break 65.12%
individual 65.68%	tie-break 65.59%
0 error(s)
draw 0: artifactual channels {'sub-006': ['L05'], 'sub-008': ['L07'], 'sub-015': ['R06'], 'sub-017': ['L05'], 'sub-020': ['L05'], 'sub-031': ['L03']}
draw 1000: artifactual channels {'sub-006': ['L05'], 'sub-015': ['R06'], 'sub-017': ['L05'], 'sub-025': ['R06', 'L06'], 'sub-031': ['L03']}
draw 2000: artifactual channels {'sub-006': ['L05'], 'sub-008': ['L06'], 'sub-014': ['R05'], 'sub-015': ['R06'], 'sub-022': ['R05'], 'sub-025': ['R06', 'L06'], 'sub-031': ['L03']}
draw 3000: artifactual channels {'sub-006': ['L05'], 'sub-008': ['R07', 'L07'], 'sub-015': ['R06'], 'sub-020': ['L05'], 'sub-025': ['R06'], 'sub-031': ['L03']}
draw 4000: artifactual channels {'sub-006': ['L05'], 'sub-008': ['L07', 'L05'], 'sub-015': ['R06'], 'sub-017': ['L05'], 'sub-020': ['L05'], 'sub-024': ['L05'], 'sub-025': ['R06', 'L05'], 'sub-028': ['L05'], 'sub-031': ['L03']}
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnins.2022.869426
title: Ear-EEG Measures of Auditory Attention to Continuous Speech
datasets:
- archive: openneuro
  id: ds004015
[... 69 more lines not kept]
```

**Agent**

`check` passes with 0 errors. I have two wording fixes to make. I'll also test the two code edits in isolation before committing to the final 42-minute run.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; sed -i "s/lowers the individual accuracy by less than 0.4 points/changes the individual accuracy by less than 0.4 points/" $TMPDIR/nb/texts.py
sed -i "s/is one segment lower (781, 72.31%) and is second of 517\./is one segment lower (781, 72.31%), and one of the 517 pairs is above it./" $TMPDIR/att.py
grep -c "changes the individual accuracy" $TMPDIR/nb/texts.py; grep -c "one of the 517 pairs" $TMPDIR/att.py
$TMPDIR/v13/bin/python -W error -c "
import numpy as np,pandas as pd
np.set_printoptions(legacy='1.25'); print([np.float64(.5)],{'a':np.float64(1.25)},np.array([1.,2.5]).round(1))
print(pd.DataFrame({'a':[None,None]}).isna().all(axis=None))"
$TMPDIR/v13/bin/python $TMPDIR/nb/build.py && $TMPDIR/v13/bin/python $TMPDIR/att.py
date -u; $TMPDIR/v13/bin/python tools/entry.py all entries/holtze-2022 2>&1 | tail -15; date -u
```

```
1
1
[0.5] {'a': 1.25} [1.  2.5]
True
Sat Dec 26 13:09:31 UTC 2026
Installed kernelspec registry-holtze-2022 in executed/holtze-2022/.venv/share/jupyter/kernels/registry-holtze-2022
0 error(s)
pass  reproduce_holtze_2022.ipynb  (2502 s)
Sat Dec 26 13:51:23 UTC 2026
```

**Agent**

Passed. Next, confirm the numbers match the conclusions by comparing this run with the previous one, and build the handover.

**Agent calls Bash**

```bash
. $TMPDIR/env.sh; cp $TMPDIR/full.txt $TMPDIR/prev.txt; $TMPDIR/v13/bin/python $TMPDIR/out.py
sed -E 's/np\.float64\(([^)]*)\)/\1/g' $TMPDIR/prev.txt | grep -v "Pandas4\|isna().all" > $TMPDIR/a.txt; diff $TMPDIR/a.txt $TMPDIR/full.txt; echo "diff done"
$TMPDIR/v13/bin/python tools/entry.py handover entries/holtze-2022; ls -la executed/holtze-2022/handover; $TMPDIR/v13/bin/python tools/entry.py check entries/holtze-2022
grep -c "Result:\|## Summary" executed/holtze-2022/handover/*.ipynb; grep -n "Warning\|Error" $TMPDIR/full.txt
grep -nP "—|\brather\b|genuinely|worth noting" -r entries/holtze-2022 attempts/holtze-2022-01.yaml | cut -c1-150
sed -n 1,60p attempts/holtze-2022-01.yaml; git status --short; ps aux | grep -c "[i]pykernel"; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; $TMPDIR/v13/bin/python -c "
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as p, matplotlib.image as m,glob
g=sorted(glob.glob('run*.png')); print(g)
f,a=p.subplots(1,3,figsize=(20,6)); a=a.ravel()
[x.axis('off') for x in a]
for i,k in enumerate((5,6,7)): a[i].imshow(m.imread(f'run{k}.png'))
f.tight_layout(); f.savefig('all.png',dpi=75)"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
5c5
< three blocks of 36 participants read and preprocessed in 7.5 min
---
> three blocks of 36 participants read and preprocessed in 7.4 min
79a80
> 
94d94
< 
181c181
< nested cross-validation took 28.0 min
---
> nested cross-validation took 28.2 min
295d294
< 
408c407
< Whole notebook: 41.5 min
---
> Whole notebook: 41.6 min
diff done
wrote executed/holtze-2022/handover
[... 83 more lines not kept]
```

```
['run1.png', 'run2.png', 'run3.png', 'run4.png', 'run5.png', 'run6.png', 'run7.png']
Shell cwd was reset to
```

Result: no output.

**Agent**

I tested all 22 claims in Holtze et al. (2022): 20 reproduced, 1 partially reproduced, 1 not reproduced, none blocked. The final clean run passed in 41.7 minutes with the same results as the run before it. `entry.py check` gives 0 errors and the handover is built. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig2a-decoding-above-chance | reproduced | 72.41% (72.13), chance 64.1% |
| fig2a-asr-no-effect | reproduced | 71.20 and 72.41%, p = 0.43 (71.3 and 72.13, p = 0.4) |
| fig2b-group-hyperparameters | partially reproduced, assumed | 95 to 140 ms, lambda 10^-3 (10^-2) |
| figs1-asr-power-change | reproduced | 73.03 and 5.67% (73.41 and 6.12) |
| fig2c-individual-hyperparameters-better | reproduced | 82.87% (82.59) |
| fig2d-nested-cv-group-better | reproduced | 69.14 against 66.09%, Z = -2.80 (-3.88) |
| fig3a-isc-same-higher | reproduced | t = 7.70 (8.24) |
| fig3a-isc-same-higher-33-of-36 | reproduced | 32 (33) |
| fig3c-components-1-2-higher | reproduced | t = 7.78 and 5.22 (7.93 and 6.2) |
| fig3c-component-3-no-difference | reproduced | p = 0.070 (0.14) |
| fig3c-components-above-chance | reproduced | components 1 and 2 only |
| fig3b-classify-left | reproduced | 92.26% (97.83) |
| fig3b-classify-right | reproduced | 78.64% (80.05) |
| figs2-patterns-similar | reproduced, assumed | judged by eye |
| disc-isc-less-above-chance-than-cap | reproduced, with inputs | 89% of participants against 100% for cap EEG |
| fig4b-entropy-decreases | reproduced | rho = -0.826 (-0.81) |
| figs3-entropy-individual | reproduced | 13 down, 3 up, 20 unchanged (figure 12, 3, 21; text 12, 5, 19) |
| fig4c-alpha-increases | reproduced | rho = 0.818 (0.82) |
| fig5-gain-isc-correlate | **not reproduced** | rho = 0.077, one-sided p = 0.33 (0.3, p = 0.04) |
| figs4a-gain-entropy-none | reproduced | rho = -0.305, p = 0.070 (-0.22, p = 0.19) |
| results-gain-entropy-none-within | reproduced, assumed | 0 of 36 participants |
| figs4b-isc-entropy-none | reproduced | rho = 0.051 (0.06) |

- **Lambda (fig2b):** the paper's pair is one segment of 1080 below the best pair here.
- **Figure 5:** the correlation depends on small processing choices. One of the 16 versions I ran is significant (0.327, one-sided p = 0.026). With 36 participants, a true 0.3 is compatible with the value found here.
- **Component 3:** the absence is fragile. A 512 MB memory setting for the artifact correction (ASR) gives p = 0.021.
- **Random seeds:** no outcome changes over the five seeds.

## 2. Dataset, assumptions and questions

**Dataset**
- It does not say whether the 54 and 70 ms delays in the Methods are already corrected (rated major).
- The audio files were removed in snapshot 1.0.2, and the envelope files that remain are not described (minor).
- Four recordings have block markers sitting on their last sample. No selected block is affected (minor).
- `Calib_End` has no description, event durations are in samples, and BIDSVersion is "v5.2" (minor).

**Assumptions**
- The archived markers are already corrected for the delay. The brain response to the beeps comes about 105 ms after them in both studies, which supports this. Without it, fig2b and results-gain-entropy-none-within would not reproduce.
- "Did not differ strongly" for the spatial patterns means agreement by eye.

**Questions for the paper's authors**
1. Are the archived recordings or markers already corrected for the delay?
2. Which build and memory setting of clean_rawdata produced the results?
3. How were the spatial patterns compared?
4. Which three participants and channels were flagged as artifactual? My draws flag five to nine participants.

The record also lists three inconsistencies within the paper, four mismatches between its Methods and its code, and the one-sided test in Figure 5 that the text does not mention.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Rewritten software:** it does not say how to show that a rewritten toolbox is faithful. I compared the ASR and mTRF ports with the original code in Octave on one participant's data. They agreed to rounding error. The notebook says this comparison is not run there. MATLAB's `pmtm` could not be compared.
2. **Software settings as open details:** it does not say whether a tool's default, such as ASR memory, counts as a reading that can decide an outcome. I used the default of the version the paper names and showed the others as variants.
3. **Absence claims with open methods:** absence is "judged on the paper's test alone", but step 1.6 asks for every reading. For the within-participant claim the readings disagree, so I marked it `assumed`.
4. **Random draws shared by several claims:** seeds are per claim, but the entropy claims share one set of flagged channels. I used the seed of fig4b-entropy-decreases for all of them.
5. **Counts from different sample sizes:** the cap EEG claim compares counts from 41 and 36 participants. I compared shares.
6. **Bold text:** the example entry uses bold labels, which your instructions exclude. I kept bold for the Result openers only.
7. **Text edits force a full re-run:** any markdown change re-executes the notebook, so conclusions written after the first run cost another 42 minutes.

## 4. Runtime and failures

- The notebook takes about 42 minutes on four CPUs, 28 of them for the nested cross-validation. That is within the 60-minute limit but well over the ten-minute aim.
- I ran it in full twice, and both runs passed. All work finished at 13:52 UTC and nothing is left running.
- One Europe PMC request failed with a 503 during preparation and worked on retry.

The files are `entries/holtze-2022/`, `attempts/holtze-2022-01.yaml` and `executed/holtze-2022/handover/`.

## End of run

89 turns, 125 minutes, $8.33 at API prices, result: success.
