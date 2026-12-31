# jacobsen-2022-mobile · claims · run 52636615215

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; awk '/^##+ .*Reader/{p=1} /^## .*Author/{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 14,
 "limit": 185
}
```

```
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
21	- The **verifier** checks the author's work and must not be the author.
22	
23	So every claim, the values it must match and how it is judged are fixed from
24	the paper before anyone analyses the data, and every method the analysis uses
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims/jacobsen*; ls tools | head -50; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 27000 paper/*.txt | tail -c +1200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/*.txt | head -c 32000 | grep -v '^$' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -8 claims/jacobsen-2022.yaml | cut -c1-300; grep -n paper: claims/jacobsen-2022.yaml; cat papers/datasets/jacobsen-2022*.yaml; which pdftotext; pdftotext -layout paper/*.pdf - | head -300; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A40 'Data availability statement' paper/*.txt | cut -c1-900; grep -no 'https\?://[^ ]*' paper/*.txt; python -c "import pypdf" ; python -c "import fitz"; which gh curl git
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fspor.2022.945341.supp-Data_Sheet_1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all here. Next I'll read the code the paper links to.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/NadineJac/gaitEEG_task_terrain.git tt; git clone -q https://github.com/NadineJac/gaitEEGfootprint.git fp; git clone -q https://github.com/NadineJac/gaitEEG_postICAopt.git opt; for d in tt fp opt; do echo "== $d"; (cd $d; git tag; [ $d = tt ] && git checkout -q v1.0.1; [ $d = fp ] && git checkout -q v1.2; git log -1 --format='%H %cd'; git ls-files | head -80; ); done; wc -l tt/*.m tt/*/*.m
```

```
== tt
v1.0
v1.0.1
ac695c5209b860cf4a18e80c5fd476fe7cf8b168 Tue Aug 23 14:30:00 2022 +0200
BS_kernel.mat
LICENSE
README.md
behavioral_analysis_JASP/naj_surface_difficulty.jasp
behavioral_analysis_JASP/participants.jasp
behavioral_analysis_JASP/sub-all_strideTime.jasp
behavioral_analysis_JASP/sub-all_strideTimeVar.jasp
cfg_BSsensorTF.mat
cfg_BSsourceTF.mat
cfg_depT_interaction.mat
cfg_depT_surface.mat
cfg_depT_task.mat
chanSubplotID_LA64.mat
codebase/ASR.m
codebase/add_bst_timefreq.m
codebase/baselineF.m
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tt && cat README.md naj_neurCorGait_config.m naj_neurCorGait_info.m naj_neurCorGait_gait_perf.m gaitDetection/naj_gait_stepDetec.m codebase/validStrides.m codebase/gait_ersp.m codebase/baselineF.m codebase/threshContinous.m codebase/ASR.m
```

```
# gaitEEG_task_terrain
Analysis scripts for: Jacobsen N.S.J, Blum, S., Scanlon, J.E.M.,Witt,K. &amp; Debener S., 
Mobile EEG captures differences of walking over even and uneven terrain but not of single and dual-task gait 
(submitted)[Preprint link follows]
Please start by opening the master script naj_neurCorGait_master.m and download the required data and toolboxes mentioned in the header.
Then you can run the analysis from the master script. 

The spectral cleaning employed by specPCAdenoising.m (called by task_sPCA_sensor.m) is based on scrips by Martin Seeber. 
It performs a PCA of the gait ERSP and removes the first first principal component to attenuate muscle artifacts as describend in:
Seeber M, Scherer R, Wagner J, Solis-Escalante T, Müller-Putz GR. 
High and low gamma EEG oscillations in central sensorimotor areas are conversely modulated during the human gait cycle. 
Neuroimage. 2015 May 15;112:318–26. 
Available from: https://linkinghub.elsevier.com/retrieve/pii/S105381191500227X
function cfg = naj_neurCorGait_config(file_out)%% Config file
% Configuration parameters for the study.
% These are all the relevant parameters for the analysis organized
% according to the script they are used in
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-11-2022
[... 590 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tt && cat naj_neurCorGait_master.m task_prep_ICA.m task_ICA_decomp.m task_ICA_rej.m | grep -v '^ *$'
```

```
%% naj_neurCorGait_master
% This is the master script calling all other scripts for the publication
% [final title and link here]
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-11-2022

%% Preperation

% data
% download data from doi:10.18112/openneuro.ds003039.v1.0.2
% - EEG from 19 young pb performing a gait task
%   - terrain: lawn + paved
%   - task: only walk (ST) walk + perform self-paced button -presses (DT)
% (additional data not analyzed: gait initiation with both legs, self-paced
% button pressing while standing)

% required toolboxes (used version in parenthesis, not tested for other
% versions)
% - EEGLAB (version 2020.0)
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tt && cat task_rawERSP_sensor.m task_sPCA_sensor.m codebase/specPCAdenoising.m task_ERSP_stats.m task_clusterEffectSize.m task_GA_ERSP.m| grep -v '^ *$'
```

```
function task_rawERSP_sensor(sii, PATH, cfg)
% - sii: vector of subject IDs to be processed
% - PATH:   structure with all paths leading to diff processing steps
% generated in naj_neurCorGait_paths
% - cfg:    structure with all processing variables generated in naj_neurCorGait_config

% directories
PATHIN = PATH.rawdata;
PATHOUT = PATH.sPCAsensor;

% load processing info
load(cfg.info_file);

for si = sii % loop through all subjects
    
    % sub ID
    ID = sprintf('sub-%03d',si);
    
    PATHOUTsi = fullfile(PATHOUT, ID);
    if ~exist(PATHOUTsi), mkdir(PATHOUTsi);end
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/ && cat tt/task_footprint.m tt/plot_ERSP_stats.m| grep -v '^ *$'; cat fp/gaitEEGfootprint_lite/*.m; cat tt/naj_neurCorGait_paths.m; python3 -c "
import scipy.io as s,glob
for f in ['cfg_depT_interaction','cfg_depT_surface','cfg_depT_task']:
    m=s.loadmat('tt/'+f+'.mat',simplify_cells=True)
    print(f,{k:v for k,v in m.items() if not k.startswith('__')})
"
```

```
Exit code 1
function task_footprint(sii, PATH, cfg)
% Calculate gait-related artifact footprint with and without artifact
% attenuation. Footprint calculated with
% https://github.com/NadineJac/gaitEEGfootprint/tree/master/gaitEEGfootprint_lite
% and described in: Jacobsen NSJ, Blum S, Witt K, Debener S.
% A walk in the park? Characterizing gait-related artifacts in mobile EEG recordings.
% Eur J Neurosci. 2020;
%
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
% - do for data with and without artifact attenuation
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tt/behavioral_analysis_JASP && for f in *.jasp; do echo "== $f"; unzip -l $f; done
```

```
== naj_surface_difficulty.jasp
Archive:  naj_surface_difficulty.jasp
  Length      Date    Time    Name
---------  ---------- -----   ----
       98  1970-01-01 00:00   META-INF/MANIFEST.MF
     2582  1970-01-01 00:00   metadata.json
     2542  1970-01-01 00:00   xdata.json
      912  1970-01-01 00:00   data.bin
    63144  1970-01-01 00:00   index.html
    21114  1970-01-01 00:00   analyses.json
     9583  1970-01-01 00:00   resources/2/jaspResults.json
       73  1970-01-01 00:00   resources/2/jaspResultsFinishedWriting.txt
      139  1970-01-01 00:00   resources/2/state
    26324  1970-01-01 00:00   resources/1/jaspResults.json
       73  1970-01-01 00:00   resources/1/jaspResultsFinishedWriting.txt
  1273707  1970-01-01 00:00   resources/1/state
    58548  1970-01-01 00:00   resources/1/_1_t673914931.png
---------                     -------
  1458839                     13 files
== participants.jasp
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat fp/gaitEEGfootprint_lite/B_Rfreq.m fp/gaitEEGfootprint_lite/C*.m fp/gaitEEGfootprint_lite/D*.m | grep -v '^ *$'; sed -n 105,148p tt/task_footprint.m; grep -v '^ *$' tt/plot_ERSP_stats.m | sed -n 20,139p; python3 -m venv v >/dev/null && v/bin/pip -q install scipy 2>&1 | tail -2
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tt/behavioral_analysis_JASP && cat > ../../../j.py <<'E'
import zipfile,sys,re,html
for f in sys.argv[1:]:
    z=zipfile.ZipFile(f); t=z.read('index.html').decode('utf8','replace')
    t=re.sub(r'(?s)<(script|style)\b.*?</\1>','',t)
    t=re.sub(r'data:image[^"\')]*','',t)
    t=re.sub(r'</t[dh]>','|',t); t=re.sub(r'</tr>|</h\d>|</p>|<br ?/?>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'(\| *)+','| ',t); t=re.sub(r'\n\s*\n+','\n',t)
    print('=====',f); print(t[:9000])
E
python3 -I $TMPDIR/j.py *.jasp
```

```
function R = B_Rfreq(TFdata)
%% RgfpHeadAcc - calculate variance of head acceleration that is explained by global field potential of gaitERP
% variance of any frequency time-course explained by other frequnency time
% courses
%
% Syntax:  [R, standBL] = Rfreq(TFdata, TFbaseline)
%
% Inputs:
%   TFdata          - time-frequency transformed and baseline corrected EEG 
%                   (averaged and time-normalized to the gait cycle), chan x freq x pnts
%   
%
% Outputs:
%   R               - squared correlation
%
% Other m-files required: none
% Subfunctions: none
% MAT-files required: none

% Author: Nadine Jacobsen, [removed: an e-mail address]
[... 279 more lines not kept]
```

```
===== naj_surface_difficulty.jasp

 JASP 
Results
Descriptive Statistics
 Descriptive Statistics
 | 
 | 
 difficulty_easy
 | 
 difficulty_difficult
 | 
 Valid
 | 
 | 
 19
 | 
 | 
 19
 | 
[... 1412 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat > ../m.py <<'E'
import scipy.io as s,sys
for f in ['cfg_depT_surface','cfg_depT_task','cfg_depT_interaction']:
    m=s.loadmat('tt/'+f+'.mat',simplify_cells=True)
    print(f,{k:v for k,v in m.items() if not k.startswith('__')})
m=s.loadmat('tt/chanSubplotID_LA64.mat',simplify_cells=True); print(str(m)[:500])
m=s.loadmat('tt/naj_neurCorGait_cfg.mat',simplify_cells=True); print({k:(v if not hasattr(v,'shape') or v.size<40 else v.shape) for k,v in m.items() if k[:3] in('ICA','V_t','f_a','FWH','gai','con','ASR','pnt','lat','nec','COI','fre','zap')})
try:
  m=s.loadmat('fp/chanlocs.mat',simplify_cells=True); c=m['chanlocs']; print([ (i+1,x['labels']) for i,x in enumerate(c)])
except Exception as e: print(e)
E
v/bin/python -I ../m.py; cat tt/codebase/plot_gaitERSP.m | tail -20; grep -n 'mean\|20\|abs\|beta' tt/plot_artifact_attenuation_lineplot.m; ls ../../ >/dev/null; curl -s https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions/studyfunc/std_stat.m | sed -n 1,130p
```

**Agent calls Bash**

```bash
python - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d)[:7000])
E
sed -n 60,200p tools/claims_check.py
```

Result: the fetched text is not kept.

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "Claims proposed for one target (a dataset and one of its papers)", "description": "Draft. To be revised after the pilot.", "type": "object", "additionalProperties": false, "required": ["schema_version", "paper", "claims"], "properties": {"schema_version": {"const": 2}, "dataset": {"description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.", "type": "object", "additionalProperties": false, "required": ["archive", "id"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "doi": {"description": "The dataset's DOI, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"properties": {"id": {"pattern": "^[0-9]{6}$"}}}}, "paper": {"type": "string", "pattern": "^doi:10\\.[0-9]{4,9}/.+$"}, "claims": {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["id", "statement", "source"], "properties": {"id": {"description": "Stable within the file, e.g. fig2b.", "type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "statement": {"description": "The finding in one or two sentences, in words. Not a copy of the figure.", "type": "string", "minLength": 1}, "source": {"description": "Where the paper shows it, precise enough to find without searching: a figure panel, e.g. 'Figure 2B', or a section and paragraph, e.g. 'Results, Place fields, paragraph 3'.", "type": "string"}, "kind": {"description": "A finding the paper reports (`finding`, the default)
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/sccn/eeglab/2020.0/functions; curl -s $B/studyfunc/std_stat.m | sed -n 130,330p; curl -s $B/statistics/statcondfieldtrip.m | sed -n 25,75p;  curl -s $B/statistics/statcondfieldtrip.m | sed -n 95,420p
```

```
data{ind} = abs(data{ind});
    end
end
nc = size(data,1);
ng = size(data,2);

% compute significance mask
% -------------------------
pcond  = {};
pgroup = {};
pinter = {};
statscond  = {};
statsgroup = {};
statsinter = {};
if strcmpi(opt.mode, 'eeglab')
    % EEGLAB statistics
    % -----------------
    if strcmpi(opt.condstats, 'on') && nc > 1
        for g = 1:ng
            [F, df, pval] = statcond(data(:,g), 'method', opt.eeglab.method, 'naccu', opt.eeglab.naccu, 'paired', opt.paired{1});
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -s https://raw.githubusercontent.com/brainstorm-tools/brainstorm3/master/toolbox/timefreq/morlet_transform.m | sed -n 1,140p; for f in clean_data_with_zapline_plus_eeglab_wrapper; do curl -s https://raw.githubusercontent.com/MariusKlug/zapline-plus/main/$f.m | grep -v '^%' | head -60; done
```

Result: the fetched text is not kept.

**Agent**

The code settles several details the Methods leave open, and it departs from the Methods in a few places. I have two last scripts to read, then I'll write the file.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -v '^ *$' tt/task_prepKernel_BS.m | sed -n 20,127p; grep -v '^ *$' tt/task_GA_ERSP_projectSources.m | sed -n 15,80p; cat opt/README.txt; grep -v '^ *%\|^ *$' opt/naj_postICAopt_config.m | head -90; grep -v '^ *%\|^ *$' opt/task_GA_footprint.m | head -70; grep -v '^ *%\|^ *$' opt/task_clean_d.m | head -90
```

```
% directories
PATHIN = PATH.code; % dummy data
PATHOUT = PATH.source;

run(fullfile(PATH.brainstorm, 'brainstorm.m')) %start brainstorm

% check whether protocol exists
ProtocolName = cfg.BSprotocolName;
iProtocol = bst_get('Protocol', ProtocolName);
if isempty(iProtocol)
    error(['Unknown protocol: ' ProtocolName]);
    % create cfg.BSprotocolName
    % settings here: default anatomy, one channel file per subj
end

% Select the current procotol
gui_brainstorm('SetCurrentProtocol', iProtocol);

% sub ID
ID = 'sub-all'; si=1;
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/jacobsen-2022-mobile.yaml <<'E'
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
#   the five pipelines of the supplement.
# - EEGLAB 2020.0, std_stat.m and statcondfieldtrip.m, for the defaults the cluster tests use.
#
# Data the paper used: 26 healthy right-handed volunteers recorded, 19 analysed (13 female, 6
# male; age 25 +/- 4 years in the Results, 24 in the Abstract). 64-channel EEG (two LiveAmps,
# 500 Hz, online reference FCz), a 3D accelerometer on the head and one on each shoe. Outdoors,
# a standing baseline, button pressing while standing (4 min), then four walking conditions in a
# randomized order, 3 to 4 min each: terrain (even, a paved footpath; uneven, a lawn) by task
# (ST, walking only; DT, walking with self-paced button presses). A gait-initiation task indoors
# was not analysed. Perceived walking difficulty of each terrain was rated from 1 to 5. In the
# analysis code the conditions are bounded by the events start_/end_ standing, easy, easy_button,
# difficult and difficult_button (easy = even, difficult = uneven, _button = DT), and the gait
# events RightHS, LeftTO, LeftHS and RightTO are read from the event list of the raw recordings.
#
# Two pieces of method are used by many claims and are written out once: the choice of strides in
# the criterion of stride-time-terrain, and the EEG processing in the criterion of
# gpm-cz-pattern-all-conditions. Other criteria name them by claim id.
schema_version: 2
paper: doi:10.3389/fspor.2022.945341
claims:
- id: terrain-difficulty-rating
  statement: Participants rated the uneven terrain (lawn) as more difficult to walk on than the
    even terrain (paved), with medians of 2 and 1 on a 5-point scale.
  source: Results, Behavioral, Terrain
  quote: Participants reported that the uneven terrain (lawn) was more difficult to walk on (median,
    Mdn = 2) than the even terrain (paved, Mdn = 1, T = 171, p < 0.001, R = 1)
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: T = 171, R = 1
    p: 0.001
    p_relation: "<"
    n: 19 participants
  expected:
  - quantity: median difficulty rating, uneven terrain
    value: 2
    tolerance: 0.2
    unit: points on a 1 to 5 scale
  - quantity: median difficulty rating, even terrain
    value: 1
    tolerance: 0.1
    unit: points on a 1 to 5 scale
  - quantity: Wilcoxon signed-rank statistic (sum of positive ranks, uneven minus even)
    value: 171
    tolerance: 17.1
  criterion: Each participant's two ratings (Methods, Procedure) are compared with a paired
    t-test, or with a Wilcoxon signed-rank test when the differences deviate from normality
    (Shapiro-Wilk p < 0.05), at alpha 0.05 (Methods, Statistical analysis and Behavioral
    analysis). The paper reports the Wilcoxon test, so it is the one judged. T is the sum of the
    ranks of the positive differences (uneven minus even) with zero differences dropped, and R
    the matched rank-biserial correlation, as printed in the authors' JASP output
    (naj_surface_difficulty.jasp). Reproduced when p < 0.05 with uneven rated higher and the
    three values are within tolerance; partially reproduced when the test holds and a value does
    not match.
- id: stride-time-terrain
  statement: Stride times are longer on uneven than on even terrain (main effect of terrain in a
    2 x 2 repeated measures ANOVA, partial eta squared 0.85, d = -2.32 for even minus uneven).
  source: Results, Gait performance, Stride time; Figure 3A
  quote: identified main effects of terrain ( F (1.18) = 102.15.21, p < 0.001, η p 2 = 0.85) ...
    Participants walked slower on uneven than even terrain ( d = −2.32)
  statistics:
  - about: main effect of terrain on stride time
    test: 2 x 2 repeated measures ANOVA
    statistic: F(1.18) = 102.15.21 as printed, partial eta squared = 0.85
    p: 0.001
    p_relation: "<"
    n: 19 participants
  expected:
  - quantity: partial eta squared, main effect of terrain on stride time
    value: 0.85
    tolerance: 0.085
  - quantity: Cohen's d, stride time, even minus uneven
    value: -2.32
    tolerance: 0.232
  criterion: >-
    STRIDES. A stride runs from one right heel strike (RHS) to the next within a walking
    condition. It is kept when its events are in the order RHS, left toe-off, left heel strike,
    right toe-off, RHS and the next RHS comes 0.5 to 1.5 s after the last (Methods, Gait
    analysis). The gait events are those stored with the recordings, which the analysis code
    reads (naj_neurCorGait_gait_perf.m); if they are absent they are detected from the shoe
    accelerometers as Methods, Gait analysis, says, with the thresholds given there. The analysis
    code applies the time limits but not the order, because its check compares the list of
    expected events with itself; keeping strides on the time limits alone is shown as a variant.
    TEST. Stride time is the mean over a participant's kept strides of the time from RHS to RHS,
    per condition. These values enter a 2 x 2 repeated measures ANOVA with factors terrain and
    task (Methods, Behavioral analysis), type III sums of squares as in the authors' JASP file.
    Cohen's d is computed on each participant's difference between the two levels, averaged over
    the other factor, as the mean divided by the standard deviation; the paper does not say this,
    but it is how the t of -10.107 in the JASP output gives -2.319. The Methods announce a
    Bonferroni-Holm correction without saying over which tests; in the JASP output the ANOVA
    p-values are uncorrected, and that is followed. The F in the text is garbled (102.15.21) and
    the JASP output prints 102.145. Reproduced when the main effect of terrain has p < 0.05 with
    longer strides on uneven terrain and both values are within tolerance; partially reproduced
    when the effect holds and a value does not match. The condition means are reported beside
    those the JASP output prints.
- id: stride-time-task
  statement: Stride times are longer during dual-task than single-task walking (main effect of
    task, partial eta squared 0.60, d = -1.19 for ST minus DT).
  source: Results, Gait performance, Stride time; Figure 3A
  quote: and task ( F (1.18) = 27.10, p < 0.001, η p 2 = 0.60) ... and during double compared to
    single-tasking ( d = −1.19)
  statistics:
  - about: main effect of task on stride time
    test: 2 x 2 repeated measures ANOVA
    statistic: F(1.18) = 27.10, partial eta squared = 0.60
    p: 0.001
    p_relation: "<"
    n: 19 participants
  expected:
  - quantity: partial eta squared, main effect of task on stride time
    value: 0.60
    tolerance: 0.06
  - quantity: Cohen's d, stride time, ST minus DT
    value: -1.19
    tolerance: 0.119
  criterion: The strides, the ANOVA and Cohen's d are those of stride-time-terrain. Reproduced when
    the main effect of task has p < 0.05 with longer strides in the dual-task conditions and both
    values are within tolerance; partially reproduced when the effect holds and a value does not
    match.
- id: stride-time-no-interaction
  statement: Terrain and task do not interact in their effect on stride time.
  source: Results, Gait performance, Stride time; Figure 3A
  quote: but no interaction between terrain and task [ F (1.18) = 2.48, p = 0.133, η p 2 = 0.12, see
    Figure 3A ] for the dependent variable stride time
  statistics:
  - about: interaction of terrain and task on stride time
    test: 2 x 2 repeated measures ANOVA
    statistic: F(1.18) = 2.48, partial eta squared = 0.12
    p: 0.133
    n: 19 participants
  criterion: A claim of absence, judged on the paper's test, the interaction term of the 2 x 2
    repeated measures ANOVA of stride-time-terrain at alpha 0.05 (Methods, Statistical analysis).
    Reproduced when p >= 0.05 and not reproduced when p < 0.05. F, p and partial eta squared are
    reported either way.
- id: stride-variability-terrain
  statement: Stride time variability is larger on uneven than on even terrain (main effect of
    terrain, partial eta squared 0.47, d = -0.95 for even minus uneven).
  source: Results, Gait performance, Stride time variability; Figure 3B
  quote: exposed a main effect of terrain ( F (1.18) = 4.68, p < 0.001, η p 2 = 0.47) ...
    Participants' stride time variability was smaller on even than on uneven terrain ( d = −0.95)
  statistics:
  - about: main effect of terrain on stride time variability
    test: 2 x 2 repeated measures ANOVA
    statistic: F(1.18) = 4.68, partial eta squared = 0.47
    p: 0.001
    p_relation: "<"
    n: 19 participants
  expected:
  - quantity: partial eta squared, main effect of terrain on stride time variability
    value: 0.47
    tolerance: 0.047
  - quantity: Cohen's d, stride time variability, even minus uneven
    value: -0.95
    tolerance: 0.095
  criterion: The strides are those of stride-time-terrain. Variability is the coefficient of
    variation of a participant's stride times in a condition, the standard deviation divided by
    the mean times 100 (Methods, Gait analysis), with the n - 1 standard deviation that the
    analysis code's std gives. The values enter the same 2 x 2 repeated measures ANOVA, and
    Cohen's d is computed as in stride-time-terrain. The printed F of 4.68 does not fit its own p
    and partial eta squared (0.47 with 1 and 18 degrees of freedom needs an F near 16); the
    authors' JASP output prints F = 16.205, p < 0.001, partial eta squared 0.474 and d = -0.924.
    F is therefore reported and not judged. Reproduced when the main effect of terrain has
    p < 0.05 with larger variability on uneven terrain and both expected values are within
    tolerance; partially reproduced when the effect holds and a value does not match.
- id: stride-variability-no-task-effect
  statement: Stride time variability does not differ between single-task and dual-task walking.
  source: Results, Gait performance, Stride time variability; Figure 3B
  quote: but no effect of task ( F (1.18) = 3.62, p = 0.073, η p 2 = 0.17)
  statistics:
  - about: main effect of task on stride time variability
    test: 2 x 2 repeated measures ANOVA
    statistic: F(1.18) = 3.62, partial eta squared = 0.17
    p: 0.073
    n: 19 participants
  criterion: A claim of absence, judged on the paper's test, the main effect of task in the 2 x 2
    repeated measures ANOVA of stride-variability-terrain at alpha 0.05. Reproduced when p >= 0.05
    and not reproduced when p < 0.05. F, p, partial eta squared and the direction of the
    difference are reported either way.
- id: stride-variability-no-interaction
  statement: Terrain and task do not interact in their effect on stride time variability.
  source: Results, Gait performance, Stride time variability; Figure 3B
  quote: no interaction between terrain and task were found ( F (1.18) = 1.31, p = 0.160, η p 2 =
    0.11, see Figure 3B ) with the dependent variable stride time variability
  statistics:
  - about: interaction of terrain and task on stride time variability
    test: 2 x 2 repeated measures ANOVA
    statistic: F(1.18) = 1.31, partial eta squared = 0.11
    p: 0.16
    n: 19 participants
  criterion: A claim of absence, judged on the paper's test, the interaction term of the 2 x 2
    repeated measures ANOVA of stride-variability-terrain at alpha 0.05. Reproduced when p >= 0.05
    and not reproduced when p < 0.05. F, p and partial eta squared are reported either way. The
    printed F of 1.31 does not fit the printed p; the authors' JASP output gives F = 2.152 with
    p = 0.160 and shows 1.308 as the sum of squares.
- id: gait-detection-accuracy
  statement: The accelerometer-based detection of gait events agrees with a motion capture system
    with an average temporal error of around 2 ms.
  source: Materials and methods, Gait analysis, paragraph 2
  quote: This gait detection approach was validated with a motion capture system (Vicon, Oxford, UK).
    An average temporal error of around 2 ms was observed and considered acceptable
  expected:
    quantity: average temporal error of gait events against motion capture
    value: 2
    tolerance: 0.2
    unit: ms
  criterion: Needs simultaneous motion capture and shoe accelerometer recordings, which the paper
    does not describe further (participants, number of steps, which events, signed or absolute
    error) and does not say are shared. The readings of the error are (a) the mean signed
    difference and (b) the mean absolute difference between the two systems' event times.
    Reproduced when either is within tolerance.
- id: gait-cycles-detected
  statement: On average 209 gait cycles were detected per participant and condition (ST even 227,
    DT even 235, ST uneven 189, DT uneven 188).
  source: Results, EEG preprocessing
  quote: "On average 209 gait cycles were detected per participant and condition (ST even: mean, M =
    227, range: 202 to 281, DT even: M = 235, range: 206 to 285, ST uneven: M = 189, range: 160 to
    291, DT uneven: M = 188, range: 160 to 234)"
  expected:
  - quantity: mean number of gait cycles detected, all conditions
    value: 209
    tolerance: 20.9
    unit: gait cycles
  - quantity: mean number of gait cycles detected, ST even
    value: 227
    tolerance: 22.7
    unit: gait cycles
  - quantity: mean number of gait cycles detected, DT even
    value: 235
    tolerance: 23.5
    unit: gait cycles
  - quantity: mean number of gait cycles detected, ST uneven
    value: 189
    tolerance: 18.9
    unit: gait cycles
  - quantity: mean number of gait cycles detected, DT uneven
    value: 188
    tolerance: 18.8
    unit: gait cycles
  criterion: The paper does not say whether "detected" counts every cycle or only plausible ones.
    The readings are (a) every interval between two successive right heel strikes within a
    condition, which is the numStrides the analysis code stores (gait_ersp.m), and (b) the
    plausible cycles that pass the order and time limits of stride-time-terrain. Reproduced when
    all five means are within tolerance under one reading. The ranges are reported beside the
    paper's.
- id: eeg-preprocessing-yield
  statement: Preprocessing removed two channels and kept 58 independent components per participant
    on average, and left 193 artifact-free gait cycles per participant and condition (ST even 211,
    DT even 225, ST uneven 171, DT uneven 166).
  source: Results, EEG preprocessing
  quote: "On average two channels (range: 0 to 5) were removed and 58 independent components (range:
    54 to 61) were kept per participant ... After excluding artifactual gait cycles, on average 193
    gait cycles remained per participant and condition (ST even: M = 211, range: 70 to 282, DT even:
    M = 225, range: 92 to 286, ST uneven: M = 171, range: 52 to 247, DT uneven: M = 166, range: 23
    to 235)"
  expected:
  - quantity: mean number of channels removed per participant
    value: 2
    tolerance: 0.5
    unit: channels
  - quantity: mean number of independent components kept per participant
    value: 58
    tolerance: 5.8
    unit: components
  - quantity: mean number of gait cycles kept, all conditions
    value: 193
    tolerance: 19.3
    unit: gait cycles
  - quantity: mean number of gait cycles kept, ST even
    value: 211
    tolerance: 21.1
    unit: gait cycles
  - quantity: mean number of gait cycles kept, DT even
    value: 225
    tolerance: 22.5
    unit: gait cycles
  - quantity: mean number of gait cycles kept, ST uneven
    value: 171
    tolerance: 17.1
    unit: gait cycles
  - quantity: mean number of gait cycles kept, DT uneven
    value: 166
    tolerance: 16.6
    unit: gait cycles
  criterion: The EEG processing is that of gpm-cz-pattern-all-conditions. A gait cycle is kept when
    it is plausible (stride-time-terrain) and no sample exceeds the amplitude threshold, with both
    readings of the threshold given there run. The tolerance on the channels is 0.5 because the
    paper gives that mean as a whole number. The analysis code's own count of kept cycles starts
    at one, so it is one too high. Reproduced when all means are within tolerance under one
    reading of the threshold; partially reproduced when four to six of the seven are.
- id: gpm-cz-pattern-all-conditions
  statement: In all four conditions, gait-phase related power modulations (GPMs) at Cz alternate
    over the gait cycle, with theta (6 to 8 Hz) and alpha/mu (10 to 16 Hz) power increasing during
    double support and decreasing during single support, and beta (20 to 40 Hz) power doing the
    opposite.
  source: Results, Gait-phase related power modulations; Figure 6
  quote: GPMs at Cz showed patterns of alternating power modulations from 6 to 40 Hz across different
    frequency bands in all conditions. Theta (6 to 8 Hz) and alpha/mu (10 to 16 Hz) GPMs increased
    approximately during double support (0 to 16% and 50 to 66%) and decreased during single support
    ... Beta (20 to 40 Hz) GPMs decreased during double support and increased during single support
  criterion: >-
    EEG PROCESSING (Methods, EEG pre-processing to Spectral principal component analysis; details
    in brackets are from the analysis code where the Methods are silent). Downsample the 64
    channels to 250 Hz. Filter 0.2 to 60 Hz (passband edges, zero-phase FIR, orders 4126 and 56).
    Reject channels with clean_rawdata (flat for 5 s, correlation below 0.8, line noise above 4).
    Correct artifacts with artifact subspace reconstruction, cut-off SD = 20, calibrated on the
    standing baseline. Remove 50 Hz line noise with zapline plus. Interpolate the rejected
    channels (spherical) and use the full-rank common average. For the ICA, high-pass a copy at
    1 Hz, cut 1-s epochs, reject those above 350 microvolts or with a joint probability beyond 3
    SD, run AMICA (one model, 2000 iterations) [number of components is 64 less the rejected
    channels less one], apply the weights to the unfiltered copy, and remove components that
    IClabel gives over 90% probability of eye. Morlet wavelets at 2 to 60 Hz in 2 Hz steps
    [Brainstorm's morlet_transform, central frequency 1 Hz, time resolution FWHM log2(f) s at
    that central frequency; the magnitude, not its square, is averaged]. Gait cycles that are
    plausible (stride-time-terrain) and hold no sample above threshold are resampled to 100
    points and averaged. The gait ERSP is the dB change [20 log10 of the ratio of mean
    magnitudes] to the mean over the standing baseline. Spectral PCA per participant on the ERSP
    of all conditions together [eigenvectors of the frequency by frequency covariance, over
    channels, of the time-averaged ERSP]; the component with the largest eigenvalue is set to
    zero, and the same eigenvectors clean each condition's ERSP. The GPM is the cleaned ERSP less
    its mean over the gait cycle, per frequency and channel.
    DETAILS THE SOURCES GIVE TWICE. (1) Amplitude threshold for gait cycles, 350 microvolts in the
    Methods; the code uses 300 and also drops 1 s on each side. The Methods' value is the main
    result and the code's a variant. (2) The standing baseline lasts 2 min in Methods, Procedure,
    and 4 min in Methods, Time-frequency decomposition; the code takes everything between
    start_standing and end_standing, which is followed. (3) The high-pass for the ICA has its
    passband edge at 1 Hz in the Methods and at 2 Hz (cut-off 1 Hz) in the code; the reported
    order of 415 fits the code's filter, which is shown as a variant. (4) The code calls zapline
    plus without storing its output, so its data may still hold the line noise; leaving that step
    out is a variant.
    JUDGEMENT. The paper describes the group average and gives no test. The group mean GPM at Cz
    is averaged over each band and over double support (0 to 16% and 50 to 66%) and single support
    (16 to 50% and 66 to 100%, the supplement's section 2.6). Reproduced when, in each of the four
    conditions, theta and alpha/mu are positive in double and negative in single support and beta
    is negative in double and positive in single support; partially reproduced when this holds for
    alpha/mu and beta in all conditions but not for theta, or in two or three conditions for all
    bands. That the theta modulation is "slightly later" has no measure in the paper and is
    reported only.
- id: gpm-terrain-effect
  statement: GPMs at Cz (6 to 40 Hz, whole gait cycle) differ significantly between even and uneven
    terrain in a cluster-based permutation test.
  source: Results, Gait-phase related power modulations; Figure 6
  quote: Cluster-based non-parametric permutation tests revealed an effect of terrain but neither of
    the task nor an interaction. GPMs of walking over an even compared to an uneven terrain were
    significantly different
  criterion: The GPMs come from the EEG processing of gpm-cz-pattern-all-conditions. Each
    participant's mean map of ST even and DT even is compared with the mean of ST uneven and DT
    uneven, at Cz, from 6 to 40 Hz over the whole gait cycle, with a nonparametric cluster-based
    dependent samples permutation test at alpha 0.05 (Methods, Gait-phase related power
    modulations, and Statistical analysis). The Methods do not give the cluster statistic, the
    cluster-forming threshold, the tail or the number of permutations. The analysis code sets the
    summed t value (maxsum) as cluster statistic and FieldTrip's Monte Carlo method, and leaves
    the rest to EEGLAB 2020.0 and FieldTrip, whose defaults are a dependent samples t with a
    two-sided test at 0.05 overall, 4000 permutations, and a cluster-forming threshold of 0.05.
    These are followed. Reproduced when at least one cluster is significant and not reproduced
    otherwise. The paper prints no p-value for this test. The code enters the maps of the two
    tasks as separate units (38 pairs from 19 participants) where the Methods average them; the
    Methods' test with 19 pairs is the main result and the code's a variant.
- id: gpm-terrain-cluster
  statement: The beta power decrease after the right heel strike is larger on uneven than on even
    terrain, in a cluster from 18 to 34 Hz at 2 to 15% of the gait cycle with an average effect of
    d = 1.22.
  source: Results, Gait-phase related power modulations; Figure 6
  quote: Descriptively, a greater power decrease over uneven than even terrain was observed in a
    cluster ranging from 18 to 34 Hz at 2 to 15% of the gait cycle. The average cluster effect was d
    = 1.22
  depends_on:
  - gpm-terrain-effect
  expected:
    quantity: Cohen's d of the mean terrain difference within the cluster, even minus uneven
    value: 1.22
    tolerance: 0.122
  criterion: The significant cluster is the one found in gpm-terrain-effect; if there are several,
    the one that shares most time-frequency points with 18 to 34 Hz at 2 to 15%. The condition
    difference is averaged over the cluster's points for each participant, and d is the mean over
    participants divided by the standard deviation (Methods, Gait-phase related power modulations;
    task_clusterEffectSize.m, which takes even minus uneven, so a positive d means lower power on
    uneven terrain). Reproduced when the cluster's mean frequency and mean time lie inside 18 to
    34 Hz and 2 to 15%, the group mean GPM in it is negative on both terrains and lower on uneven,
    and d is within tolerance; partially reproduced when all but d hold. The cluster's extent is
    reported beside the paper's. The paper itself warns that the test does not locate the effect.
- id: gpm-no-task-effect
  statement: GPMs at Cz do not differ between single-task and dual-task walking.
  source: Results, Gait-phase related power modulations; Discussion, Gait-phase related power
    modulations, paragraph 4
  quote: No effect of the secondary task on GPMs was discovered, although an effect of the task on
    stride time was observed
  criterion: A claim of absence, judged on the paper's test, the cluster-based permutation test of
    gpm-terrain-effect applied to each participant's mean of ST even and ST uneven against the
    mean of DT even and DT uneven, at Cz, 6 to 40 Hz, whole gait cycle, alpha 0.05. Reproduced when
    no cluster is significant and not reproduced when one is. The smallest cluster p-value and its
    extent are reported either way, and the code's version with 38 pairs is shown as a variant.
- id: gpm-no-interaction
  statement: Terrain and task do not interact in their effect on GPMs at Cz.
  source: Results, Gait-phase related power modulations; Abstract
  quote: Cluster-based non-parametric permutation tests revealed an effect of terrain but neither of
    the task nor an interaction
  criterion: A claim of absence, judged on the paper's test as written. "The paired differences of
    the main effects task and terrain were submitted to a non-parametric cluster-based, dependent
    samples permutation test" (Methods, Gait-phase related power modulations), which the analysis
    code carries out by testing each participant's terrain difference (even minus uneven, averaged
    over task) against the task difference (ST minus DT, averaged over terrain), with the settings
    of gpm-terrain-effect (task_ERSP_stats.m). Reproduced when no cluster is significant at alpha
    0.05 and not reproduced when one is. This contrast reduces to DT even minus ST uneven, so it
    is not the interaction of a 2 x 2 design. The usual interaction, the terrain difference in ST
    against the terrain difference in DT, is shown as a variant with the same settings. The
    code's plotting script looks for this result in a field (pinter) that EEGLAB leaves empty for
    this contrast, so the figure could not have shown a significant cluster.
- id: gpm-modulation-greater-uneven
  statement: Power modulations over the gait cycle at Cz are greater on uneven than on even terrain,
    especially in the alpha/mu and beta bands.
  source: Results, Gait-phase related power modulations; Discussion, Gait-phase related power
    modulations, paragraph 2
  quote: Descriptively, modulation depth at Cz was greater for uneven terrain than even ones. This is
    especially pronounced in the alpha/mu and beta bands
  criterion: The GPMs come from the EEG processing of gpm-cz-pattern-all-conditions, averaged over
    task as in gpm-terrain-effect. The paper gives no test and does not define modulation depth. The
    readings are (a) the mean absolute GPM over the gait cycle, the measure of modulation in Figure
    5H, and (b) the difference between the highest and lowest GPM over the gait cycle; each is taken
    per frequency on the group average, then averaged over 10 to 16 Hz (alpha/mu) and 20 to 40 Hz
    (beta), the bands of the Results. Reproduced when, under one reading, both bands are larger on
    uneven terrain; partially reproduced when one band is. The theta band (6 to 8 Hz) and the
    participant-level differences are reported.
- id: terrain-cluster-topography
  statement: The terrain effect in the beta cluster is greatest around the vertex.
  source: Results, Gait-phase related power modulations; Figure 6, right side
  quote: The topography of the cluster showed the greatest effect of terrain around the vertex
  depends_on:
  - gpm-terrain-cluster
  criterion: For every channel, the even minus uneven GPM difference is averaged over participants
    and over the time-frequency points of the cluster found at Cz (plot_ERSP_stats.m). The paper
    does not say which electrodes count as around the vertex. The readings are (a) Cz and the
    neighbours the Discussion lists (C1, C2, FC1, FC2, Fz) and (b) these with the posterior
    neighbours CPz, CP1 and CP2. Reproduced when the channel with the largest absolute difference
    is in the set under one reading. If no cluster is significant, the window 18 to 34 Hz at 2 to
    15% is used and shown as a variant only.
- id: terrain-cluster-sources
  statement: Source modeling of the terrain effect shows activity in central sensorimotor areas, but
    the greatest activity is estimated in the lingual gyrus and isthmus.
  source: Results, Gait-phase related power modulations; Figure 6, right side
  quote: Source modeling also indicated activity at central sensorimotor areas below these electrode
    locations. Yet, the greatest activity was estimated to originate from the lingual gyrus and
    isthmus (not visualized)
  depends_on:
  - gpm-terrain-cluster
  criterion: The group mean difference map of terrain-cluster-topography is projected with
    Brainstorm's default anatomy, electrodes projected on the scalp, a three-layer boundary element
    model in openMEEG, and dynamical statistical parametric mapping with a minimum norm estimator,
    constrained orientations and an identity noise matrix (Methods, Source modeling; further
    settings in task_prepKernel_BS.m). The paper names no atlas; the names it uses are regions of
    the Desikan-Killiany atlas, which is taken as a standard choice. Reproduced when the largest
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
    values only; left neck PO9, PO7, O1, I1 and right neck PO10, PO8, O2, I2. E, summed power in
    double support (points 1 to 18 and 50 to 68) over the sum in the rest of the cycle. F, the
    mean over channels, frequencies and time. WITH attenuation is the cleaned ERSP of
    gpm-cz-pattern-all-conditions. WITHOUT is the ERSP of data that were only filtered,
    downsampled, channel-rejected, interpolated and re-referenced. For the data without
    attenuation the code raises the amplitude threshold to 600 microvolts, on which the Methods
    are silent; the readings are 350 (the only value the Methods give) and 600.
    JUDGEMENT. Reproduced when the mean over participants of each of the five features is lower
    with than without attenuation; partially reproduced for three or four features. The paper
    prints no values for this figure.
- id: footprint-distance
  statement: The distance between each participant's footprint with and without artifact attenuation
    is greater than zero, with a median of 2.94.
  source: Results, EEG data quality, paragraph 1; Figure 4B
  quote: Distances of the footprint feature vectors were greater than zero (Mdn = 2.94, T = 190.00, p
    < 0.001, R = 1, see Figure 4 )
  statistics:
  - test: one-sample Wilcoxon signed-rank test
    statistic: T = 190.00, R = 1
    p: 0.001
    p_relation: "<"
    n: 19 participants
  expected:
    quantity: median Euclidean distance between footprint vectors with and without attenuation
    value: 2.94
    tolerance: 0.294
  criterion: The five features of footprint-features-decrease form one vector per participant and
    data version, and the Euclidean distance between the two is taken (Methods, EEG data quality).
    The Methods say the normalization of the features was adapted; the code applies none, which is
    followed. The distances are tested against zero with a one-sample t-test, or a Wilcoxon
    signed-rank test when they deviate from normality (Shapiro-Wilk p < 0.05); the paper reports
    the Wilcoxon test. A distance cannot be negative, so with 19 participants T = 190 and
    p < 0.001 follow whatever the data are, and the claim rests on the median. Reproduced when the
    test has p < 0.05 and the median is within tolerance under one reading of the threshold in
    footprint-features-decrease; partially reproduced when only the test holds.
- id: ersp-cz-power-decreases
  statement: Gait ERSPs at Cz show decreased power relative to standing at about 8 to 12 Hz, 18 to
    32 Hz and around 50 Hz, both with and without artifact attenuation.
  source: Results, EEG data quality, paragraph 2; Figure 5A to 5C
  quote: Qualitatively, gait ERSPs and spectra looked similar with and without artifact attenuation.
    Both gait ERSPs showed decreased power from ~8 to 12 Hz, 18 to 32 Hz, and around 50 Hz
  criterion: The group mean ERSPs at Cz of all conditions together, with and without attenuation as
    defined in footprint-features-decrease, are averaged over the gait cycle (Figure 5C) and over
    each band. The paper gives no test. Around 50 Hz can be read as (a) the 50 Hz bin or (b) 48 to
    52 Hz. Reproduced when all three bands are below 0 dB in both versions under one reading;
    partially reproduced when at least four of the six values are. The paper gives no measure of
    looked similar; the correlation of the two spectra over 2 to 60 Hz is reported. The variant
    without the zapline step (gpm-cz-pattern-all-conditions) bears on the 50 Hz band, which the
    paper attributes to line noise left in the standing baseline.
- id: ersp-double-support-broadband-reduced
  statement: Artifact attenuation reduces the broadband power at Cz during double support.
  source: Results, EEG data quality, paragraph 2; Figure 5A and 5B
  quote: Broadband activity during double support (~0 to 15% and 50 to 65%) was reduced by artifact
    attenuation
  criterion: The two group mean ERSPs of ersp-cz-power-decreases are averaged over 2 to 60 Hz in
    double support (0 to 15% and 50 to 65%). The paper gives no test and does not say what the
    activity is compared with. The readings are (a) the mean dB change to standing and (b) that
    mean less the mean over the rest of the gait cycle. Reproduced when the value is lower with
    than without attenuation under one reading. The participant-level differences are reported.
- id: ersp-beta-topography
  statement: Without artifact attenuation, beta power (20 to 30 Hz) during gait is increased at
    lateral electrodes, most over the neck; with attenuation this disappears and a power decrease
    at parietal electrodes is uncovered.
  source: Results, EEG data quality, paragraph 2; Figure 5D and 5E
  quote: Gait ERSP topographies revealed increased power at lateral electrode sites, most pronounced
    over the neck (see Figure 5D ), which disappeared with artifact attenuation uncovering a power
    decrease at parietal electrode sites
  criterion: The group mean ERSPs of all conditions, with and without attenuation as in
    footprint-features-decrease, are averaged over 20 to 30 Hz and the whole gait cycle (legend of
    Figure 5) for each channel. Lateral and neck channels are the lists in
    footprint-features-decrease. Four parts are checked. Without attenuation (1) the lateral mean
    is above 0 dB and (2) the neck mean is above the mean of the other lateral channels; with
    attenuation (3) the lateral mean is no longer above 0 dB and (4) the channel with the lowest
    power is parietal. The paper does not list the parietal sites; the readings are (a) the P
    channels (Pz, P3 to P6) and (b) these with CP1 to CP6, CPz, PO3 and PO4. Reproduced when all
    four hold under one reading; partially reproduced when (1) and (3) hold and one of the others
    fails.
- id: ersp-beta-sources
  statement: Source activity of gait beta power at temporal and occipital regions is reduced by
    artifact attenuation, while a much smaller activation in the parietal cortex persists.
  source: Results, EEG data quality, paragraph 2; Figure 5D and 5E
  quote: This was also reflected by the source modeling showing activations at temporal and occipital
    regions that were reduced with artifact attenuation while a much smaller activation in the
    parietal cortex persisted
  criterion: The channel maps of ersp-beta-topography are projected with the source model of
    terrain-cluster-sources, and absolute activity is averaged over the temporal, occipital and
    parietal lobes of the same atlas (the lobe grouping is a standard choice, as the paper names
    none). Reproduced when temporal and occipital activity are lower with attenuation, and with
    attenuation the parietal lobe has the highest mean of all lobes while staying below the
    temporal and occipital values found without it; partially reproduced when only the reduction
    holds. The paper shows this for illustration and gives no measure, so the rule for the
    parietal part is an assumption.
- id: gpm-cz-artifact-attenuation-pattern
  statement: Without attenuation, GPMs at Cz show broadband increases in double support and decreases
    in single support; after attenuation this is replaced by increases at about 4 to 16 Hz and 42 to
    60 Hz and a decrease at 18 to 40 Hz in double support, reversed in single support.
  source: Results, EEG data quality, paragraph 3; Figure 5F and 5G
  quote: GPMs at Cz showed broadband power increases during double supports (approx. 0 to 15% and 50 to
    65%) and power decreases during single support ... After artifact attenuation, this broadband
    activity was replaced by alternating patterns of power changes ... during double support, power
    increased from approximately 4 to 16 Hz and 42 to 60 Hz and decreased from 18 to 40 Hz ... This
    pattern was reversed during single support
  criterion: Group mean GPMs at Cz of all conditions together, each the ERSP with or without
    attenuation (footprint-features-decrease) less its mean over the gait cycle, are averaged over 4
    to 16, 18 to 40 and 42 to 60 Hz and over double support (0 to 15% and 50 to 65%) and single
    support (the rest of the cycle). The paper gives no test. Reproduced when, without attenuation,
    all three bands are positive in double and negative in single support, and with attenuation the
    lowest and highest bands keep these signs and 18 to 40 Hz has the opposite ones. Partially
    reproduced when the sign of 18 to 40 Hz changes with attenuation but another band does not
    match.
- id: gpm-cz-spectra-high-frequency-reduction
  statement: Artifact attenuation reduces the size of GPMs at Cz above 30 Hz but hardly changes it
    below 30 Hz.
  source: Results, EEG data quality, paragraph 3; Figure 5H
  quote: The spectra showed power reductions over 30 Hz by artifact attenuation, while the power
    reduction below 30 Hz was negligible
  criterion: The measure is the absolute GPM at Cz averaged over the gait cycle and participants, per
    frequency (legend of Figure 5H; plot_artifact_attenuation_lineplot.m), with and without
    attenuation as in gpm-cz-artifact-attenuation-pattern. The paper does not say when a reduction
    is negligible. The readings are that the mean reduction over 2 to 28 Hz is under 10% of the mean
    reduction over 32 to 60 Hz, or under 10% of the value without attenuation, both in dB.
    Reproduced when power is lower with attenuation over 32 to 60 Hz and one of these holds;
    partially reproduced when the reduction is larger above than below 30 Hz but neither holds. The
    10% is an assumption.
- id: gpm-beta-topography
  statement: Artifact attenuation reduces but does not abolish beta GPMs over the neck, and with it
    beta modulation emerges slightly anterior to the vertex, so that apart from the neck the
    greatest modulations at 20 to 30 Hz are at frontocentral electrodes around Cz.
  source: Results, EEG data quality, paragraph 3; Discussion, Gait-phase related power modulations,
    paragraph 5; Figure 5I and 5J
  quote: Topographies revealed that power at electrodes located over the neck was reduced but not fully
    diminished by artifact attenuation ... With artifact attenuation, activity slightly anterior to
    the vertex emerged in the topography ... apart from electrodes located over the subjects' neck,
    likely capturing remaining neck EMG, the greatest gait-related power modulations between 20 and
    30 Hz were captured at frontocentral electrodes (around Cz and neighboring electrodes including
    C1, C2, FC1, FC2, Fz) in all conditions
  criterion: The measure is the absolute GPM averaged over 20 to 30 Hz, the gait cycle and
    participants, per channel (legend of Figure 5), all conditions together, with and without
    attenuation as in gpm-cz-artifact-attenuation-pattern. Neck channels are those of
    footprint-features-decrease. Reproduced when (1) the neck mean is lower with attenuation, (2) it
    still exceeds the median of all channels, a reading of not fully diminished that the paper does
    not spell out, and (3) with attenuation the channel with the highest value outside the neck is
    one of Cz, C1, C2, FC1, FC2 and Fz. Partially reproduced when (1) holds with one of the other
    two. Part (3) is also shown for each condition.
- id: gpm-beta-sources
  statement: Source activity of beta GPMs is spread over the cortex, most over occipital areas, and is
    reduced by artifact attenuation.
  source: Results, EEG data quality, paragraph 3; Figure 5I and 5J
  quote: The source reconstruction revealed activity all over the cortex, especially over occipital
    areas, which were reduced by artifact attenuation
  criterion: The group mean GPMs with and without attenuation are projected with the source model of
    terrain-cluster-sources (the analysis code projects the group average for every time point and
    frequency), and the absolute source values are averaged over 20 to 30 Hz and the gait cycle
    (legend of Figure 5). Reproduced when, without attenuation, the occipital lobe has the highest
    mean of all lobes of the atlas named there, and with attenuation the occipital mean is lower.
    Partially reproduced when only the reduction holds.
- id: supp-pipeline-comparison
  statement: Of five ways to attenuate artifacts after the ICA, rejecting eye components and applying
    spectral PCA (pipeline E) reduces the gait artifact footprint the most.
  source: Discussion, Implications; Supplementary Material, section 2.6, Supplementary Table 2 and
    Supplementary Figure 3
  quote: For this dataset, a previously proposed method for reducing muscle artifacts ( 57 )
    outperformed other preprocessing strategies
  expected:
  - quantity: footprint feature B, group average, without attenuation
    value: 0.97
    tolerance: 0.097
  - quantity: footprint feature C, group average, without attenuation
    value: 1.96
    tolerance: 0.196
  - quantity: footprint feature D, group average, without attenuation
    value: 1.60
    tolerance: 0.16
  - quantity: footprint feature E, group average, without attenuation
    value: 1.01
    tolerance: 0.101
  - quantity: footprint feature F, group average, without attenuation
    value: 1.82
    tolerance: 0.182
  - quantity: footprint feature B, group average, pipeline E
    value: 0.00
    tolerance: 0.097
  - quantity: footprint feature C, group average, pipeline E
    value: 0.82
    tolerance: 0.082
  - quantity: footprint feature D, group average, pipeline E
    value: 1.24
    tolerance: 0.124
  - quantity: footprint feature E, group average, pipeline E
    value: 0.84
    tolerance: 0.084
  - quantity: footprint feature F, group average, pipeline E
    value: 0.16
    tolerance: 0.016
  criterion: The five pipelines start from the same ICA and are, per the supplement's sections 1.1 to
    1.5, (A) keep components with at least 70% brain probability, (B) reject eye and muscle
    components with at least 90%, (C) repetitive clustering of all components, (D) the same for
    dipolar components with residual variance below 15%, and (E) the main analysis. The features of
    footprint-features-decrease are computed on the group mean ERSP (Supplementary Table 2;
    task_GA_footprint.m). The supplement does not say how the features combine into the footprint's
    decrease. The readings are (a) the Euclidean distance from the features without attenuation, the
    measure of the main text, and (b) the sum of the five features. Reproduced when pipeline E has
    the largest decrease of the five under one reading and at least eight of the ten expected values
    are within tolerance; partially reproduced when the order holds and fewer values match. The
    tolerance for feature B in pipeline E is 10% of its value without attenuation, as 10% of zero is
    zero. If C and D cannot be run, E is compared with A and B and the claim is at most partially
    reproduced.
- id: supp-dipolar-clustering-similar
  statement: Repetitive clustering of dipolar independent components (pipeline D) gives results very
    similar to those of spectral PCA, with small beta power increases during single support in the
    cluster's GPM.
  source: Discussion, EEG data quality, paragraph 3; Supplementary Material, sections 2.4 and 3, and
    Supplementary Figure 2H
  quote: we decided to use an sPCA, although repetitive clustering of dipolar sources yielded very
    similar results
  criterion: Pipeline D is run as in the supplement's sections 1.3 and 1.4 (components with residual
    variance below 15% and a dipole inside the head; weights of 1 for ERP, topography and spectrum and
    3 for dipole location; 3 to 25 Hz; 1000 repetitions of k-means with 50 clusters; outliers beyond 3
    SD; region of interest at Talairach -1, -26, 62; the quality weights listed there). The paper
    gives no measure of similar. The one shared feature the supplement names is the cluster GPM's
    small beta increase in single support, from about 24 to 32 Hz at 25 to 50% and 75 to 95% of the
    gait cycle, and it adds that this is not visible at channel Cz. Reproduced when the group mean
    GPM of the best fitting cluster, averaged over that band, is positive in both windows; partially
    reproduced when it is in one. The best cluster's size (14 components from 12 participants in the
    supplement) is reported.
E
python tools/claims_check.py claims/jacobsen-2022-mobile.yaml paper/10.3389-fspor.2022.945341.txt
grep -niw rather claims/jacobsen-2022-mobile.yaml; grep -n '—\|–' claims/jacobsen-2022-mobile.yaml
python - <<'E'
import yaml;d=yaml.safe_load(open('claims/jacobsen-2022-mobile.yaml'))['claims']
print(len(d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d))
ids={c['id'] for c in d}
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short; curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/ft_statistics_montecarlo.m | grep -n "clusteralpha\|clustertail\|clusterthreshold" | head
```

Result: the fetched text is not kept.

**Agent**

I read the full text and wrote `claims/jacobsen-2022-mobile.yaml` with 30 claims. The quote checker reports 0 problems. I did not commit anything or look at the dataset.

**Text read**
- I read the version of record from PubMed Central (PMC9582531), including the Methods, and the 10-page supplement PDF.
- I read the paper's three code repositories: the analysis, footprint and pipeline-comparison code.
- The analysis repository includes the authors' JASP statistics files. I read their printed group tables, not the participant data inside them.

**Counts**

| | Claims |
|---|---|
| Total | 30 |
| With a quote | 30 |
| With statistics | 8 |
| With expected values | 10 |
| With a criterion | 30 |

**Details left open, with the readings named**
- **Detected gait cycles:** either all intervals between right heel strikes, or only the plausible ones.
- **Amplitude threshold:** the Methods say 350 µV, while the code uses 300 with 1 s margins. For data without artifact attenuation, the readings are 350 or 600.
- **Cluster test settings:** the Methods omit them, so the criterion follows the code and the toolbox defaults.
- **Descriptive terms:** two readings each are named for:
  - modulation depth
  - "around the vertex"
  - parietal sites
  - "around 50 Hz"
  - the broadband reduction
  - a "negligible" reduction
  - the overall footprint decrease
  - motion-capture error
- **Assumptions of mine:** the paper gives no rule for these, and each is marked in its criterion:
  - the 10% limit for "negligible"
  - the brain atlas and lobe grouping
  - the source-activity comparisons
  - the scalp-median check for remaining neck power

**Where the paper and code disagree**
- **GPM interaction test:** the contrast in the code reduces to dual-task even against single-task uneven, which is not a true interaction. The claim is judged on the test as written, with the true interaction as a variant.
- **Terrain and task GPM tests:** the code uses 38 pairs, where the Methods imply 19. The Methods' version is the main result.
- **Stride order and line noise:** the code never enforces the order of gait events, and it does not store the line-noise-corrected data. Both are variants.
- **Misprinted F values:** 102.15.21, 4.68 and 1.31 are garbled or do not fit their own p-values. The JASP tables give 102.145, 16.205 and 2.152.

**Missing from the paper**
- There are no p-values for the GPM cluster tests, so those claims have no statistics entry.
- The main figures were not supplied, so no claim relies on a value shown only in a figure.
- The motion-capture validation is not described beyond its 2 ms error, and the paper does not say those data are shared.
- The supplement is only a PDF, so its two claims quote the main text.

## End of run

25 turns, 5 minutes, $2.38 at API prices, result: success.
