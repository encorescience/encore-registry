# jacobsen-2022-mobile · claims-check · run 52640597379

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs tools; cat docs/protocol.md; for f in paper/*.txt; do wc $f; python tools/claims_check.py claims/jacobsen-2022-mobile.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/jacobsen-2022-mobile.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
2	# captures differences of walking over even and uneven terrain but not of single and dual-task
3	# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-29, protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
9	# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
10	# article's figures were not at hand; their legends were. No claim rests on a value that only a
11	# figure shows. The dataset's data and files were not looked at.
12	#
13	# Code read:
14	# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
15	#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
16	#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
17	#   tables were read (group statistics), not the data stored in them.
18	# - github.com/NadineJac/gaitEEGfootprint, tag v1.2 (commit 8788f1a), "the footprint code":
19	#   the folder gaitEEGfootprint_lite is the one the analysis code uses.
20	# - github.com/NadineJac/gaitEEG_postICAopt (commit b05a668), "the pipeline comparison code":
[... 694 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R paper; ls docs tools; wc paper/*.txt; python tools/claims_check.py claims/jacobsen-2022-mobile.yaml paper/*.txt | tail -40
```

**Agent calls Bash**

```bash
cat docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 426 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fspor.2022.945341.txt",
 "limit": 110,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf $TMPDIR/s.txt || python -c "import fitz,os;d=fitz.open([f'paper/'+x for x in os.listdir('paper') if x.endswith('pdf')][0]);open(os.environ['TMPDIR']+'/s.txt','w').write('\n'.join(p.get_text() for p in d))"; wc $TMPDIR/s.txt; echo $TMPDIR; tail -60 claims/abramson-2023.yaml; for r in gaitEEG_task_terrain gaitEEGfootprint gaitEEG_postICAopt; do git clone -q https://github.com/NadineJac/$r $TMPDIR/$r; git -C $TMPDIR/$r log --oneline | head -3; git -C $TMPDIR/$r tag; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fspor.2022.945341.txt",
 "offset": 107,
 "limit": 72,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fspor.2022.945341.supp-Data_Sheet_1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; for r in gaitEEG_task_terrain gaitEEGfootprint gaitEEG_postICAopt; do echo "== $r"; git -C $r ls-files | head -120; done; python -c "import pypdf" ; python -c "import pdfplumber"
```

```
Exit code 1
== gaitEEG_task_terrain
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
codebase/createFolders.m
codebase/gait_ersp.m
[... 111 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fspor.2022.945341.txt",
 "offset": 178,
 "limit": 30,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/gaitEEG_task_terrain; cat naj_neurCorGait_config.m naj_neurCorGait_gait_perf.m codebase/validStrides.m codebase/threshContinous.m codebase/gait_ersp.m codebase/specPCAdenoising.m codebase/baselineF.m
```

```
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

% sampling rate: downsample EEG data
sampling_rate = 250;

[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gaitEEG_task_terrain; cat task_prep_ICA.m task_ICA_decomp.m task_ICA_rej.m task_rawERSP_sensor.m task_sPCA_sensor.m
```

```
function task_prep_ICA(sii, PATH, cfg) % also call w/paths?
% prepare data for running ICA on it
% load file_in from PATHIN and store file_out in PATHOUT. Reports saved as
% reportNames
% 
% overview of performed tasks:
% - prune data
% - downsample
% - filter
% - reject channels
% - ASR w/ custom BL
% - clean line noise
% - interpolate channels
% - CAR
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-11-2022

% directories
PATHIN = PATH.rawdata;
[... 629 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gaitEEG_task_terrain; cat task_ERSP_stats.m task_clusterEffectSize.m plot_ERSP_stats.m plot_artifact_attenuation_lineplot.m task_footprint.m; cat ../gaitEEGfootprint/gaitEEGfootprint_lite/*.m
```

```
function task_ERSP_stats(sii, PATH, cfg)
% compare GPMs from 6 to 40 Hz at Cz with a 2 (terrain: even, uneven) x 
% 2(task: ST, DT) rmANOVA and follow up with post-hoc dependent samples
% t-tests
% load file_in from PATHIN and store file_out in PATHOUT. Reports saved as
% reportNames
% 
% INPUT
% - PATH:   structure with all paths leading to diff processing steps
% generated in naj_neurCorGait_paths
% - cfg:    structure with all processing variables generated in naj_neurCorGait_config
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-12-2022
% v1.1 last changed Aug-23-2022: deleted ANOVA, included dep T-test for
% interaction

% directories
PATHIN = PATH.sPCAsensor;
PATHOUT = PATH.plotConds;
[... 718 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gaitEEG_task_terrain; cat task_prepKernel_BS.m task_GA_ERSP.m task_GA_ERSP_projectSources.m ../gaitEEG_postICAopt/task_GA_footprint.m; for f in behavioral_analysis_JASP/*.jasp; do echo "=== $f"; python - "$f" <<'E'
import zipfile,sys,re
z=zipfile.ZipFile(sys.argv[1]); print(z.namelist())
t=z.read('index.html').decode('utf8','ignore'); t=re.sub(r'<style.*?</style>|<script.*?</script>','',t,flags=re.S); print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))[:5000])
E
done
```

```
function task_prepKernel_BS(PATH, cfg)
% obtain inverse kernel to project data onto cortex
% load file_in from PATHIN and store file_out in PATHOUT. Reports saved as
% reportNames
%
% INPUT
% - PATH:   structure with all paths leading to diff processing steps
% generated in naj_neurCorGait_paths
% - cfg:    structure with all processing variables generated in naj_neurCorGait_config
%
% overview of performed tasks:
% - load dummy data
% - project electrode locations onto scalp
% - calculate head model
% - get identity noise modelling
% - compute inversion kernel
%
% Nadine Jacobsen, University of Oldenburg, May 2022
% v1.0 last changed May-12-2022

[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '207,246p' $OLDPWD/paper/*.txt | cut -c1-2500; python - <<'E'
try:
    import scipy.io as s
except Exception as e:
    print(e); raise SystemExit
import glob
def show(o,p=''):
    if hasattr(o,'_fieldnames'):
        for f in o._fieldnames: show(getattr(o,f),p+'.'+f)
    else: print(p,repr(o)[:200])
for f in sorted(glob.glob('gaitEEG_task_terrain/cfg_depT*.mat')):
    print('==',f); m=s.loadmat(f,struct_as_record=False,squeeze_me=True)
    for k in m:
        if k[0]!='_': show(m[k],k)
m=s.loadmat('gaitEEG_task_terrain/dummy_data_BS_headmodel.set',struct_as_record=False,squeeze_me=True)
E=m.get('EEG'); cl=(E.chanlocs if E is not None else m['chanlocs'])
n=[c.labels for c in cl]; print(len(n),list(enumerate(n,1)))
L=[1,4,5,6,9,10,15,16,17,18,20,21,26,27,30,31,32,33,35,37,41,44,45,46,48,49,51,52,53,57,61,64]
print([n[i-1] for i in L]); print('R',[n[i-1] for i in [49,52,18,51]],'L',[n[i-1] for i in [45,48,46,16]],'COI',n[23])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/gaitEEG_postICAopt; cat naj_postICAopt_config.m codebase/gait_ersp.m | grep -v '^ *%' ; cat task_clean_e.m task_gaitERSP_raw.m task_gaitERSP_clean.m | grep -nE 'tsh|thresh|cond|ERSP\(|SPCA|spec'
```

```
function cfg = naj_postICAopt_config(file_out)%% Config file

subjects = 1:19;
tmp = dir(file_out);
info_file = fullfile(tmp.folder, 'naj_postICAopt_info.mat');
if isfile(info_file)
    load(info_file);
else
    procInfo = [];
    for si = subjects
        procInfo(si).ID  = sprintf('sub-%03d', si);
    end
    save(info_file, 'procInfo');
end

startExperiment = {'start_restEEG'};

sampling_rate = 250;

idx_EEG_chan = 1:64;
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in functions/studyfunc/std_stat.m functions/statistics/statcondfieldtrip.m; do curl -sSfL https://raw.githubusercontent.com/sccn/eeglab/2020.0/$u -o $(basename $u) && wc $(basename $u); done; cat std_stat.m; grep -vE '^%' statcondfieldtrip.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -m venv v >/dev/null && v/bin/pip install -q scipy 2>&1 | tail -2; cat > show.py <<'E'
import scipy.io as s,glob
def show(o,p=''):
    if hasattr(o,'_fieldnames'):
        for f in o._fieldnames: show(getattr(o,f),p+'.'+f)
    else: print(p,repr(o)[:160])
for f in sorted(glob.glob('gaitEEG_task_terrain/cfg_depT*.mat')):
    print('==',f); m=s.loadmat(f,struct_as_record=False,squeeze_me=True)
    for k in m:
        if k[0]!='_': show(m[k],k)
m=s.loadmat('gaitEEG_task_terrain/dummy_data_BS_headmodel.set',struct_as_record=False,squeeze_me=True)
E=m.get('EEG'); cl=(E.chanlocs if E is not None else m['chanlocs'])
n=[c.labels for c in cl]; print(len(n),n)
L=[1,4,5,6,9,10,15,16,17,18,20,21,26,27,30,31,32,33,35,37,41,44,45,46,48,49,51,52,53,57,61,64]
print([n[i-1] for i in L]); print('R',[n[i-1] for i in [49,52,18,51]],'L',[n[i-1] for i in [45,48,46,16]],'COI',n[23])
E
v/bin/python show.py
grep -rn "numStrides\|IC_kept\|rmChanNum" gaitEEG_task_terrain/*.m | head; grep -vE '^ *%' gaitEEG_task_terrain/gaitDetection/naj_gait_stepDetec.m | head -150
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat gaitEEG_postICAopt/task_sPCA_sensor_condTogether.m | sed -n '30,120p'; diff gaitEEG_postICAopt/codebase/threshContinous.m gaitEEG_task_terrain/codebase/threshContinous.m && echo same; sed -n 140,215p gaitEEG_postICAopt/task_gaitERSP_raw.m; ls -la v/lib/python*/site-packages | head -5; cd $OLDPWD; git status --short; python - <<'E'
import re
t=open('claims/jacobsen-2022-mobile.yaml').read()
print(re.findall('.*—.*|.*\\brather\\b.*',t))
E
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python -m pip install --upgrade pip
== gaitEEG_task_terrain/cfg_depT_interaction.mat
stats.effect 'main'
stats.groupstats 'on'
stats.condstats 'off'
stats.singletrials 'off'
stats.mode 'fieldtrip'
stats.eeglab.naccu array([], dtype=uint8)
stats.eeglab.alpha nan
stats.eeglab.method 'perm'
stats.eeglab.mcorrect 'fdr'
stats.fieldtrip.naccu array([], dtype=uint8)
stats.fieldtrip.method 'montecarlo'
stats.fieldtrip.alpha nan
stats.fieldtrip.mcorrect 'cluster'
stats.fieldtrip.clusterparam "'clusterstatistic','maxsum'"
stats.fieldtrip.channelneighbor array([], dtype=object)
stats.fieldtrip.channelneighborparam "'method','triangulation'"
stats.paired array(['on', 'on'], dtype=object)
[... 157 more lines not kept]
```

```
reportNames = {'_standBL_power.png',...
        '_allChan_ERSP.png',...
        '_allChan_GPM.png'};
    
    % check whether output file exists, if so, only run script if it has
    % been modified in the meantime
    runScript = naj_scriptModified([mfilename('fullpath'),'.m'], file_out);
    if runScript
        EEG = pop_loadset(file_in);
        
        %% standing BL TF
        EEG_stand = pop_select(EEG, 'point', [EEG.event(ismember({EEG.event.type}, cfg.cond_stand)).latency]);
        
        EEG_stand = threshContinous(EEG_stand, cfg.V_tsh);
        procInfo(si).standBL_valid = sum(EEG_stand.etc.valid_eeg)/ EEG_stand.pnts;
        EEG_stand.data = EEG_stand.data(:,EEG_stand.etc.valid_eeg); % only keep "good data", chop rest out
        
        [F_Rest, Noise_cov] = baselineF(EEG_stand, cfg.f_axis, cfg.FWHM); %chanxfreq
        print(fullfile(PATHOUTsi, [ID, reportNames{1}]),'-dpng');close;
        
[... 56 more lines not kept]
```

**Agent**

The test settings, channel lists and JASP numbers all check out against the file. I'm now applying the corrections I can show from the paper or its code.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/jacobsen-2022-mobile.yaml'
t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
r("""# events RightHS, LeftTO, LeftHS and RightTO are read from the event list of the raw recordings.
""","""# events RightHS, LeftTO, LeftHS and RightTO are read from the event list of the raw recordings.
# The Data availability statement cites version 1.0.2 of ds003039, and gives OSF
# (doi:10.17605/OSF.IO/A8QCM) for the experimental files.
""")
r("""    that central frequency; the magnitude, not its square, is averaged]. Gait cycles that are
""","""    that central frequency; the magnitude, not its square, is averaged; the channel mean is
    subtracted once more before the wavelets, and standing samples over the amplitude threshold
    are dropped]. Gait cycles that are
""")
r("""    plus without storing its output, so its data may still hold the line noise; leaving that step
    out is a variant.
""","""    plus without storing its output, so its data may still hold the line noise; leaving that step
    out is a variant. (5) The Methods average the kept gait cycles. The code (gait_ersp.m) sets up
    one row of zeros per detected cycle, fills only the kept ones and averages all rows, so its mean
    magnitude is too low by the share of cycles kept. In dB this is one offset per participant and
    condition, the same at every channel, frequency and time point. It leaves the GPMs as they are,
    but lowers the ERSPs before the spectral PCA and so bears on the ERSP and footprint claims. The
    Methods' average is the main result and the code's a variant for those claims. (6) In the same
    script the lower time limit (0.5 s) is compared with a number of samples, so it excludes
    nothing, and the order check asks only that all four kinds of event occur. The Methods' limits
    and order are the main result and the code's a variant.
""")
r("""    reported beside the paper's. The paper itself warns that the test does not locate the effect.
""","""    reported beside the paper's. The cluster and d under the code's test with 38 pairs
    (gpm-terrain-effect) are shown as a variant, since task_clusterEffectSize.m takes its cluster
    from that test and then computes d over the 19 participants. The paper itself warns that the
    test does not locate the effect.
""")
r("""    readings are (a) the mean absolute GPM over the gait cycle, the measure of modulation in Figure
    5H, and (b) the difference between the highest and lowest GPM over the gait cycle; each is taken
    per frequency on the group average, then averaged over 10 to 16 Hz (alpha/mu) and 20 to 40 Hz
    (beta), the bands of the Results.""","""    readings are (a) the mean absolute GPM over the gait cycle, taken per participant and then
    averaged over participants, the measure of Figure 5H (plot_artifact_attenuation_lineplot.m), and
    (b) the difference between the highest and lowest GPM over the gait cycle on the group average,
    the maps that Figure 6 shows. Each is taken per frequency, then averaged over 10 to 16 Hz
    (alpha/mu) and 20 to 40 Hz (beta), the bands of the Results.""")
r("""    greatest modulations at 20 to 30 Hz are at frontocentral electrodes around Cz.
""","""    greatest modulations at 20 to 30 Hz are at frontocentral electrodes around Cz in all conditions.
""")
r("""Partially reproduced when (1) holds with one of the other
    two. Part (3) is also shown for each condition.
""","""Partially reproduced when (1) holds with one of the other
    two. "In all conditions" can mean (a) all conditions together, as in Figure 5, or (b) each of the
    four conditions; part (3) holds when it does under one reading, and both are shown.
""")
r("""    decrease. The readings are (a) the Euclidean""","""    decrease. The readings are (a) the Euclidean""")
r("""    task_GA_footprint.m). The supplement does not say""","""    task_GA_footprint.m). Supplementary Figure 1 gives the wavelets as 6 to 60 Hz, while the main
    Methods and the pipeline comparison code have 2 to 60 Hz; 2 to 60 Hz is the main result and 6 to
    60 Hz a variant. The data without attenuation use the two amplitude thresholds of
    footprint-features-decrease, and either may give the match. The supplement does not say""")
t=t.rstrip('\n')+"""
checks:
- date: 2026-12-29
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added the dataset version the paper cites (1.0.2, Data availability statement) and the OSF record, which the author needs to choose the version to pin.
  - gpm-cz-pattern-all-conditions, criterion. Added detail (5). gait_ersp.m averages rejected gait cycles as rows of zeros, where the Methods average the kept cycles. This shifts each ERSP by a constant and leaves the GPMs unchanged. The Methods are followed and the code is a variant for the ERSP and footprint claims.
  - gpm-cz-pattern-all-conditions, criterion. Added detail (6). In gait_ersp.m the 0.5 s limit is compared with samples and has no effect, and the order check tests only that the events are present. The Methods are followed and the code is a variant.
  - gpm-cz-pattern-all-conditions, criterion. Added two steps of the code on which the Methods are silent, the second subtraction of the channel mean and the removal of standing samples over the threshold (baselineF.m, gait_ersp.m, task_sPCA_sensor.m).
  - gpm-terrain-cluster, criterion. Added the cluster and d of the code's test with 38 pairs as a variant, because the code computes d in the cluster found by that test.
  - gpm-modulation-greater-uneven, criterion. Reading (a) was called the measure of Figure 5H but was taken on the group average. The code of that figure takes absolute values per participant and then averages, and the reading now does so.
  - gpm-beta-topography, statement and criterion. The Discussion says "in all conditions", which the statement left out. It was added, and its two readings (together or each) are named.
  - supp-pipeline-comparison, criterion. Added that Supplementary Figure 1 gives 6 to 60 Hz where the Methods and the code have 2 to 60 Hz, and that both amplitude thresholds apply to the data without attenuation.
  - Not settled, stride-time-terrain and stride-variability-terrain. The printed F values (102.15.21 and 4.68) are misprints. The authors' JASP output gives 102.145 and 16.205. The statistics keep what is printed and F is not judged.
  - Not settled, stride-variability-terrain. The paper prints d = -0.95 and the JASP output -0.924. The paper's value stays, and the JASP value is within its tolerance.
  - Not settled, gpm-terrain-effect and gpm-terrain-cluster. The Methods describe a test on 19 participant means and the released code runs it on 38 pairs. The paper does not say which gave the printed cluster.
  - Not settled, footprint-distance and supp-pipeline-comparison. The printed values may come from the code's average with zeros and its thresholds of 300 and 600 microvolts, so a mismatch under the Methods should be read beside the variants.
  - Not settled, gpm-cz-spectra-high-frequency-reduction, terrain-cluster-sources, ersp-beta-sources and gpm-beta-topography. The paper gives no measure for negligible, for activity at sensorimotor areas, for persisting parietal activity or for not fully diminished. The rules in the criteria are the registry's assumptions and are marked so.
  - Not settled, gait-detection-accuracy. The paper gives no data or details for the motion capture validation, so the claim can probably not be tested.
"""
open(p,'w').write(t)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/jacobsen-2022-mobile.yaml paper/*.txt; grep -nP '—|\brather\b' claims/jacobsen-2022-mobile.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/jacobsen-2022-mobile.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),len(d['claims']))"; git diff --stat; git diff | grep '^[-+]' | awk 'length>104' | grep -v '^+  - ' ; sed -n '/id: ersp-beta-sources/,/id: gpm-cz-art/p;/id: gpm-beta-topography/,/id: gpm-beta-sources/p' claims/jacobsen-2022-mobile.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
p='claims/jacobsen-2022-mobile.yaml'
import yaml,textwrap
t=open(p).read(); old=yaml.safe_load(t)
L=t.split('\n')
for key in ('the bands of the Results. Reproduced when, under one','does not say how the features combine into the footprint'):
    i=next(k for k,l in enumerate(L) if key in l); j=i
    while L[j].startswith('    '): j+=1
    L[i:j]=textwrap.wrap(' '.join(x.strip() for x in L[i:j]),100,initial_indent='    ',subsequent_indent='    ',break_on_hyphens=False,break_long_words=False)
t='\n'.join(L); assert yaml.safe_load(t)==old
open(p,'w').write(t)
E
python $TMPDIR/w.py && python tools/claims_check.py claims/jacobsen-2022-mobile.yaml paper/*.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `jacobsen-2022-mobile` is ready for an attempt (`ready: true`). I made corrections and logged them under `checks`.

**Checker:** `claims/jacobsen-2022-mobile.yaml: 30 claims, 30 quotes, 8 statistical values, 0 problems`, both before and after my edits.

I checked every claim against the main text and the supplement. I also checked the criteria against the three linked code repositories, the printed JASP results and the EEGLAB 2020.0 statistics functions. Quotes, sources, p-values and expected values are the paper's. Each main finding has a claim, and none comes from another source. No claim ids changed.

**Changes, by claim**
- **Header:** added the dataset version the paper cites (1.0.2) and its OSF record.
- **`gpm-cz-pattern-all-conditions`** (its processing is shared by the other EEG claims):
  - The code averages rejected gait cycles in as zeros, which shifts the ERSPs but not the GPMs.
  - The code's 0.5 s lower limit has no effect, and its order check only tests that the events are present.
  - For both, the Methods stay the main result and the code is a variant.
  - Two code steps the Methods don't mention are now listed.
- **`gpm-terrain-cluster`:** added the cluster and d from the code's 38-pair test as a variant.
- **`gpm-modulation-greater-uneven`:** reading (a) now matches Figure 5H, with absolute values taken per participant before averaging.
- **`gpm-beta-topography`:** restored "in all conditions" to the statement and named its two readings.
- **`supp-pipeline-comparison`:** noted that Supplementary Figure 1 gives 6 to 60 Hz where the Methods and code use 2 to 60 Hz. Both amplitude thresholds now apply to the data without attenuation.

**Still open**
- **Misprinted F values:** the paper prints 102.15.21 and 4.68, where JASP gives 102.145 and 16.205. F is not judged.
- **Stride variability effect size:** d is -0.95 in the paper and -0.924 in JASP, which is within tolerance.
- **Terrain cluster:** the paper doesn't say whether the printed cluster came from 19 participant means (Methods) or 38 pairs (code).
- **Footprint values:** the median distance and the supplement's table may reflect the code's zero-averaging and its 300 and 600 microvolt thresholds. Read any mismatch beside the variants.
- **Descriptive wording:** the paper gives no measure for terms such as "negligible" or "not fully diminished", so those rules are marked as assumptions.
- **`gait-detection-accuracy`:** probably can't be tested, because the paper gives no motion capture data or details.

## End of run

22 turns, 3 minutes, $1.86 at API prices, result: success.
