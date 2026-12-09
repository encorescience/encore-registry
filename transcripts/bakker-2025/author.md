# bakker-2025 · author · run 48344955775

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (70.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6590d9d0-6959-4879-9fd7-c455324fb9f1/tool-results/bbxqod67u.txt

Preview (first 2KB):
Wed Dec  9 16:12:07 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6590d9d0-6959-4879-9fd7-c455324fb9f1/tool-results/bbxqod67u.txt"
}
```

```
1	Wed Dec  9 16:12:07 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 983 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/bakker-2025.yaml; cat papers/datasets/bakker-2025.yaml; ls entries/fouke-2025; cat docs/archives/dandi.md
```

```
<persisted-output>
Output too large (47.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6590d9d0-6959-4879-9fd7-c455324fb9f1/tool-results/b6dxxbqum.txt

Preview (first 2KB):
10.1117-1.nph.12.s1.s14606.txt
# Claims for Bakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,
# doi:10.1117/1.nph.12.s1.s14606, on DANDI:001210.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC11792086, JATS
# flattened to paper/10.1117-1.nph.12.s1.s14606.txt). Main text, Methods, Results, Discussion,
# figure legends and Appendices A to K, which hold the paper's supplementary figures and tables
# (Table 1 A and B, Table 2, the Table 3 and 4 legends). No PDF was supplied. The p- and q-values
# of Tables 3 and 4 are flattened into a long list in the text and were not used cell by cell;
# their legends and the Results state the outcome. Figures were not seen; the claims that rest
# on a figure quote its legend or the Results sentence that cites it.
#
# Code read: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1
# (2024-11-11), the MATLAB code the Methods link. It holds the preprocessing (MarkMovedFrames,
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6590d9d0-6959-4879-9fd7-c455324fb9f1/tool-results/b6dxxbqum.txt"
}
```

```
1	10.1117-1.nph.12.s1.s14606.txt
2	# Claims for Bakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,
3	# doi:10.1117/1.nph.12.s1.s14606, on DANDI:001210.
4	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, open access, as served by Europe PMC (PMC11792086, JATS
8	# flattened to paper/10.1117-1.nph.12.s1.s14606.txt). Main text, Methods, Results, Discussion,
9	# figure legends and Appendices A to K, which hold the paper's supplementary figures and tables
10	# (Table 1 A and B, Table 2, the Table 3 and 4 legends). No PDF was supplied. The p- and q-values
11	# of Tables 3 and 4 are flattened into a long list in the text and were not used cell by cell;
12	# their legends and the Results state the outcome. Figures were not seen; the claims that rest
13	# on a figure quote its legend or the Results sentence that cites it.
14	#
15	# Code read: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1
16	# (2024-11-11), the MATLAB code the Methods link. It holds the preprocessing (MarkMovedFrames,
17	# MakeOutlierMask, Coregistration, ClusterRois), seeds and timecourses (GetSeeds, GetTimecourses,
18	# CorrMatricesAllAcq), event detection and NVC parameters (GeneralFunctions/GetAverageCurves.m,
19	# GetSpecs inside it; NumberOfActivations.m), the statistics (NVC_in_RS_sham/StatsNVCinRS.m,
20	# Pipeline_CaCl_GCaMP/StatsNVCinCaClvsSham.m, CorrMatricesStats.m, CorrMatricesStatsA1A2A3.m,
[... 764 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 3000 omr.py; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:12]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:800]);print('----')
"; cd ../..; cat attempts/fouke-2025-01.yaml | head -150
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
[... 393 more lines not kept]
```

**Agent**

Read the protocol and claims file (26 claims). Now surveying DANDI:001210.

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001210/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001210/versions/" | python -m json.tool
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
V=0.241111.1757; curl -s "https://api.dandiarchive.org/api/dandisets/001210/versions/$V/assets/?page_size=100" | python -c "
import json,sys;d=json.load(sys.stdin)
for a in d['results']: print(a['asset_id'],a['path'],a['size'])"; curl -s "https://api.dandiarchive.org/api/dandisets/001210/versions/$V/" | python -c "
import json,sys;d=json.load(sys.stdin)
for k in ['name','description','citation','relatedResource','assetsSummary','doi','studyTarget','wasGeneratedBy','keywords']: print(k, json.dumps(d.get(k),indent=1)[:2500])"
```

Result: the fetched text is not kept.

**Agent**

Two mice (M32, M34), 6 files of ~9.4 GB each. Opening one to list its contents.

**Agent calls Bash**

```bash
python -c "import pynwb,remfile,h5py,dandi;print(pynwb.__version__)" 2>&1; which uv; python --version; nproc; free -g
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pynwb,remfile,h5py,dandi;print(pynwb.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pynwb'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          12           0           2          14
Swap:              2           0           2
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pynwb remfile h5py dandi numpy scipy pandas matplotlib statsmodels pingouin scikit-image 2>&1 | tail -3; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cat > $TMPDIR/survey.py <<'EOF'
import h5py, remfile, sys, time
from dandi.dandiapi import DandiAPIClient
c=DandiAPIClient(); ds=c.get_dandiset("001210","0.241111.1757")
for a in ds.get_assets():
    url=a.get_content_url(follow_redirects=1,strip_query=True)
    t=time.time()
    f=h5py.File(remfile.File(url),'r')
    print("=====",a.path,url)
    def vis(name,obj):
        if isinstance(obj,h5py.Dataset):
            print(name,obj.shape,obj.dtype,obj.chunks,obj.compression, dict((k,(v if not hasattr(v,'shape') or v.size<5 else v.shape)) for k,v in obj.attrs.items() if k not in('namespace','object_id')))
        else:
            at={k:v for k,v in obj.attrs.items() if k not in('namespace','object_id')}
            print(name+'/',at)
    f.visititems(vis)
    for k in ['session_description','session_start_time','identifier','experiment_description']:
        if k in f: print(k,f[k][()])
    print('t',time.time()-t)
    if len(sys.argv)>1: break
EOF
python $TMPDIR/survey.py 2>&1 | head -150
```

```
===== sub-M32/sub-M32_obj-92ofwt_ophys.nwb https://dandiarchive.s3.amazonaws.com/blobs/125/fc3/125fc343-dbc9-4a2e-a31c-e03a2e91f40f
acquisition/ {}
acquisition/1pInternal/ {'binning': np.uint64(2), 'comments': 'no comments', 'description': 'red', 'exposure_time': np.float64(1.0), 'neurodata_type': 'OnePhotonSeries'}
acquisition/1pInternal/data (512, 512, 9007) float32 None None {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': '-'}
acquisition/1pInternal/starting_time () float64 None None {'rate': np.float64(15.0), 'unit': 'seconds'}
analysis/ {}
file_create_date (1,) object (1,) None {}
general/ {}
general/devices/ {}
general/devices/Device/ {'description': 'Camera Model: CS2100M on LightTrackOiS200 system', 'manufacturer': 'Labeo Technologies', 'neurodata_type': 'Device'}
general/experimenter (1,) object None None {}
general/extracellular_ephys/ {}
general/institution () object None None {}
general/intracellular_ephys/ {}
general/optogenetics/ {}
general/optophysiology/ {}
general/optophysiology/imaging_plane/ {'neurodata_type': 'ImagingPlane'}
general/optophysiology/imaging_plane/description () object None None {}
general/optophysiology/imaging_plane/excitation_lambda () float64 None None {}
general/optophysiology/imaging_plane/imaging_rate () float64 None None {}
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cat > $TMPDIR/survey2.py <<'EOF'
import h5py, remfile
from dandi.dandiapi import DandiAPIClient
c=DandiAPIClient(); ds=c.get_dandiset("001210","0.241111.1757")
for a in ds.get_assets():
    url=a.get_content_url(follow_redirects=1,strip_query=True)
    f=h5py.File(remfile.File(url),'r')
    print("=====",a.path)
    def vis(name,obj):
        if isinstance(obj,h5py.Dataset) and obj.size<50 and not name.startswith('specifications'):
            print('  ',name,obj[()])
    f.visititems(vis)
    d=f['acquisition/1pInternal/data']; print('  shape',d.shape, d.id.get_offset(), 'desc',f['acquisition/1pInternal'].attrs['description'])
    if 'processing/behavior' in f:
        m=f['processing/behavior/Position/SpatialSeries/data'][:]
        import numpy as np; print('  mov unique',np.unique(m,return_counts=True) if len(np.unique(m))<10 else (m.min(),m.max(),np.median(m)))
EOF
python $TMPDIR/survey2.py 2>&1 | grep -v "^ *general/devices\|file_create"
```

```
===== sub-M32/sub-M32_obj-92ofwt_ophys.nwb
   acquisition/1pInternal/starting_time 0.0
   general/experimenter [b'Bakker, Marleen']
   general/institution b'Institut Cardiologie Montreal'
   general/optophysiology/imaging_plane/description b'whole brain'
   general/optophysiology/imaging_plane/excitation_lambda 620.0
   general/optophysiology/imaging_plane/imaging_rate 15.0
   general/optophysiology/imaging_plane/indicator [b'Red']
   general/optophysiology/imaging_plane/location b'cortex'
   general/optophysiology/imaging_plane/optical_channel/description [b'Red']
   general/optophysiology/imaging_plane/optical_channel/emission_lambda 620.0
   general/subject/age b'P14W/P19W'
   general/subject/description b'Sham'
   general/subject/sex b'M'
   general/subject/species b'Mus musculus'
   general/subject/subject_id b'M32'
   identifier b'M32-A1-R2-Red'
   session_description b'combined GCaMP IOI data'
   session_start_time [b'2023-03-16T15:26:15.000000-04:00']
   timestamps_reference_time [b'2023-03-16T15:26:15.000000-04:00']
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; grep -n -i "beer\|hemodynamic correction\|filter\|pathlength\|extinction\|mask\|binn\|ΔF/F\|dF/F\|delta F\|normaliz\|umIT\|downsampl\|256" paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1117-1.nph.12.s1.s14606.txt",
 "offset": 60,
 "limit": 75
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Paper Methods read. HbO/HbR and the corrected GCaMP have to be computed from the raw channels. Next, I'm checking the streaming speed and whether the paper's code repository can be reached.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cat > $TMPDIR/bw.py <<'EOF'
import h5py, remfile, time, numpy as np
from concurrent.futures import ThreadPoolExecutor
url="https://dandiarchive.s3.amazonaws.com/blobs/702/857/702857a5-eb5f-49ee-8fa0-292c2cfbe8f9"
f=h5py.File(remfile.File(url),'r'); d=f['acquisition/1pInternal/data']
t=time.time(); x=d[200:204]; print('4 rows h5py remfile',x.nbytes/1e6,'MB',time.time()-t)
# direct ranged reads
import requests
off=d.id.get_offset(); rowb=512*d.shape[2]*4
def get(i):
    r=requests.get(url,headers={'Range':f'bytes={off+i*rowb}-{off+(i+1)*rowb-1}'}); return len(r.content)
t=time.time()
with ThreadPoolExecutor(8) as ex: n=sum(ex.map(get,range(100,132)))
print('32 rows threaded',n/1e6,'MB',time.time()-t, n/1e6/(time.time()-t),'MB/s')
EOF
python $TMPDIR/bw.py; curl -sI https://github.com/marl1bakker/CaCl_P2 | head -1; curl -sI https://github.com/LabeoTech/Umit | head -1
```

Result: the fetched text is not kept.

**Agent**

Streaming at ~176 MB/s with threaded range reads, so all 56 GB takes ~6 min. Fetching the paper's code and umIT.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/marl1bakker/CaCl_P2 && cd CaCl_P2 && git checkout -q ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1 && git log -1 --format=%H%n%ad && find . -name "*.m" | head -100; cd $TMPDIR && git clone -q https://github.com/LabeoTech/Umit umit && cd umit && git log -1 --format="%H %ad" && git log --format="%H %ad" | wc -l
```

```
ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1
Mon Nov 11 13:04:50 2024 -0500
./USGui/mmread/mmread.m
./USGui/mmread/processFrame.m
./USGui/Marleen/BugPatchMultiplyMouse.m
./USGui/Marleen/PlotUSResultsScatter.m
./USGui/Marleen/PlotUSResultsBoxplot.m
./USGui/Marleen/US_analysis_by_hand.m
./USGui/Marleen/US_Analysis_Pipeline.m
./MarleenP2/Umit_Pipeline_CaCl_GCaMP.m
./MarleenP2/Example_data_pipeline.m
./MarleenP2/cld.m
./MarleenP2/DANDI_NWB_conversion.m
./MarleenP2/HbOResponse2FluoMaps.m
./MarleenP2/Umit_Pipeline_CaCl_GCaMP/Make_HemoCorr_Matfile.m
./MarleenP2/Preprocessing_Pipeline_CaCl_GCaMP/ClusterRois.m
./MarleenP2/Preprocessing_Pipeline_CaCl_GCaMP/Coregistration.m
./MarleenP2/Preprocessing_Pipeline_CaCl_GCaMP/MakeOutlierMask.m
./MarleenP2/Preprocessing_Pipeline_CaCl_GCaMP/CompareMovementRecordings.m
./MarleenP2/Preprocessing_Pipeline_CaCl_GCaMP/MarkMovedFrames.m
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2; cat Example_data_pipeline.m DANDI_NWB_conversion.m Umit_Pipeline_CaCl_GCaMP.m | head -400
```

```
%% Example Data
% This will be the pipeline for a single imaging session. To see the
% pipeline for all imaging sessions, see
% "Preprocessing_Pipeline_CaCl_GCaMP", then "Umit_Pipeline_CaCl_GCaMP", and
% lastly, for figures "Pipeline_CaCl_GCaMP" 

% Warning: the data is pretty huge. Make sure that you have enough space
% and computing power on your computer. 

% Don't forget that besides the current files from github, you will also
% need the Labeo package Umit-master for this pipeline to work:
% github.com/LabeoTech/Umit
% and the matnwb-master package to transform the .nwb files to .dat files

% Provided example data is of mouse M32, A1, R2 (a sham mouse), and M34, A1, 
% R2 (a CaCl treated mouse). 
% Change path for rawdatafolder to match where you saved the data. Same for 
% SaveFolder, but make sure you keep the structure of M../A.-R./CtxImg and 
% that your SaveFolder contains 'GCaMP' somewhere. You can change the
% datafolder below to the path to your raw data and keep the savefolder as
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2; grep -n "NormalisationFiltering\|HemoCompute\|HemoCorrection" -r . | grep -v "^.*%" | head; sed -n 1,200p DANDI_NWB_conversion.m | grep -v "^\s*$" | head -120
```

```
./Umit_Pipeline_CaCl_GCaMP.m:105:    Umit_functions = {'HemoCorrection', 'NoFilt', 'Normalization', 'HbOHbR', ...
./Umit_Pipeline_CaCl_GCaMP.m:126:    varlist = who(anaReg,'HemoCorrection');
./Umit_Pipeline_CaCl_GCaMP.m:129:            datetime(getfield(anaReg.HemoCorrection, 'ended')) < datetime(getfield(anaReg.ImagesClassification, 'ended'))) 
./Umit_Pipeline_CaCl_GCaMP.m:131:        anaReg.HemoCorrection = [];
./Umit_Pipeline_CaCl_GCaMP.m:138:            hemoCorr_fluo = HemoCorrection(SaveFolder, dat, metadata, {'Red','Green'});
./Umit_Pipeline_CaCl_GCaMP.m:153:            anaReg.HemoCorrection = hemcorr;
./Umit_Pipeline_CaCl_GCaMP.m:157:        anaReg.HemoCorrection = hemcorr;
./Umit_Pipeline_CaCl_GCaMP.m:213:            hemoCorr_fluo = NormalisationFiltering(SaveFolder, 'hemoCorr_fluo', 0.3, 3, 1, 0);
./Umit_Pipeline_CaCl_GCaMP.m:244:            [~, ~] = HemoCompute(SaveFolder, SaveFolder, 'gcamp', {'red', 'green'}, 1);
./Umit_Pipeline_CaCl_GCaMP.m:292:            datetime(getfield(anaReg.TimecoursesFluo, 'ended')) < datetime(getfield(anaReg.HemoCorrection, 'ended'))) 
%% Upload to DANDI - NWB
% Get data here: https://doi.org/10.48324/dandi.001210/0.241111.1757
% to transform .dat files to .nwb files and vice versa
% direction can be nwb-dat or dat-nwb or bin-nwb (calls
% ImagesClassification)
% MouseTable only necessary for dat/bin-nwb, not the other way around
% load('[removed: a home directory path]/P2_scripts/MarleenP2/MiceCodes.mat')
% best would be to do it from .bin files directly like:
% DANDI_NWB_conversion('[removed: a home directory path]/P2_scripts/MarleenP2/ExampleData/M32-A1-R2', 'bin-nwb', '[removed: a home directory path]/P2_scripts/MarleenP2/ExampleData/M32-A1-R2/bin-nwb', Mice)
% DANDI_NWB_conversion('[removed: a home directory path]/P2_scripts/MarleenP2/ExampleData/M32-A1-R2', 'dat-nwb', '[removed: a home directory path]/P2_scripts/MarleenP2/ExampleData/M32-A1-R2/dat-nwb')
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2; sed -n 200,400p DANDI_NWB_conversion.m | grep -v "^\s*$"; sed -n 195,260p Umit_Pipeline_CaCl_GCaMP.m
```

```
% disp('No movmask in this file.')
            end
            % Get data
            dat = readnwb.acquisition.get('1pInternal').data.load;
            dat = permute(dat, [2, 3, 1]); % turn back into time last
            % save as dat
            fid = fopen([SaveFolder savedatname '.dat'],'w');
            fwrite(fid,dat,'single');
            fclose(fid);
            % make corresponding .mat file
            Datatype = 'single';
            FirstDim = 'y'; %hardcoded
            Freq = readnwb.general_optophysiology.get('imaging_plane').imaging_rate;
            datFile = [savedatname '.dat'];
            datLength = length(dat);
            datName = 'data'; %hardcoded
            datSize = [size(dat,1), size(dat,2)];
            dim_names = {'Y','X','T'}; %hardcoded
            tExposure = readnwb.acquisition.get('1pInternal').exposure_time;
            save([SaveFolder savedatname '.mat'], 'Datatype','FirstDim', 'Freq', ...
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/umit; C=$(git rev-list -1 --before=2024-11-11 HEAD); echo $C; git checkout -q $C; for f in NormalisationFiltering HemoCorrection HemoCompute ioi_epsilon_pathlength; do find . -name "$f.m"; done
```

```
a63c336daacd5a92959aee65c5f837f025cc2d5d
./IOIAnalysis/NormalisationFiltering.m
./IOIAnalysis/HemoCorrection.m
./IOIAnalysis/HemoCompute.m
./IOIAnalysis/SubScripts/ioi_epsilon_pathlength.m
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/umit/IOIAnalysis; cat NormalisationFiltering.m HemoCorrection.m | grep -v "^\s*$"
```

```
function OutData = NormalisationFiltering(FolderData, FileData, lowFreq,...
    highFreq, bDivide, bExpfit, varargin)
%%%%% Data Normalisation by low-pass filtering %%%%%
% 
% General Infos:
%
% This function can be used to normalise channels (delta F/F or delta R/R),
% or to do a low-pass filtering.
%
% Inputs:
%
% Option A: data to be normalised will be opened within this function
%
%   1- FolderData:  Folder containing the data to be oppened
%   2- FileData:    Channel to open('red', 'green', 'fluo_475', etc.)
%   3- lowFreq:     low frequency cut-off, set to 0 to ignore
%   4- highFreq:    high frequency cut-off, set to 0 to ignore
%   5- bDivide:     if 1, the data returned (below highFreq) is normalised
%                   by the low freq signal (below lowFreq)
%                   if 0, the low freq signal (below lowFreq) is
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/umit/IOIAnalysis; cat HemoCompute.m SubScripts/ioi_epsilon_pathlength.m | grep -v "^\s*$"
```

```
function [HbO, HbR] = HemoCompute(DataFolder, SaveFolder, FilterSet, Illumination, b_normalize)
% HEMOCOMPUTE approximates concentration variation of oxygenated (HbO) and
% de-oxygenated (HbR) hemoglobin from two or three illumination wavelengths 
% of intrinsic signals. 
% Inputs:
%   DataFolder (char): path to folder where the input files "red",
%   "green","yellow" are stored.
%   SaveFolder (char): path where to save the HbO and HbR files. If empty,
%   the data will not be saved to a .dat file.
%   FilterSet (char): type of excitation/emission set of filters used. It is one
%    of the folowing:
%           - gCaMP 
%           - jrGECO
%           - none
%   Illumination (cell): names of illumination colors used ("red", "green",
%    "yellow"). A minimal of two must be provided. 
%   b_normalize (bool): Set to TRUE, to normalize the data (when the input
%   data is not normalized already).
% Outputs:
%   HbO (numerical array): data with the same dimensions of the reflectance
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2; grep -v "^\s*%" Preprocessing_Pipeline_CaCl_GCaMP/CorrectDichroic.m | grep -v "^\s*$" | head -80; grep -v "^\s*%" Preprocessing_Pipeline_CaCl_GCaMP/MakeOutlierMask.m | grep -v "^\s*$"
```

```
function CorrectDichroic(DataFolder)
if( ~strcmp(DataFolder(end), filesep) )
    DataFolder = [DataFolder filesep];
end
Info = matfile([DataFolder 'AcqInfos.mat']);
AcqInfo = Info.AcqInfoStream;
clear Info;
if( AcqInfo.MultiCam )
    NbIllum = sum(cellfun(@(X) contains(X, 'Illumination'), fieldnames(AcqInfo)));
    Cam1List = {};
    Cam2List = {};
    for ind = 1:NbIllum
        idx = AcqInfo.("Illumination" + int2str(ind)).CamIdx;
        chan = lower(AcqInfo.("Illumination" + int2str(ind)).Color);
        if( contains(chan, 'fluo') )
            chan = ['fluo_' chan(9:11)];    
        end
        if( contains(chan, 'amber') )
            chan = 'yellow';
        end
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2/GeneralFunctions; wc -l GetAverageCurves.m NumberOfActivations.m; grep -v "^\s*%" GetAverageCurves.m | grep -v "^\s*$" | head -330
```

```
455 GetAverageCurves.m
  366 NumberOfActivations.m
  821 total
function GetAverageCurves(DataFolder, datanamefluocurves, NVCname, datanameactivations, datanamehbo, datanamehbr, incl_random)
if( ~strcmp(DataFolder(end), filesep) )
    DataFolder = [DataFolder filesep];
end
if ~exist('datanameactivations', 'var')
    datanameactivations = 'hemoCorr_fluo';
end
if ~exist('datanamefluocurves', 'var')
    datanamefluocurves = 'hemoCorr_fluo';
end
if ~exist('NVCname', 'var') && matches(datanamefluocurves, 'hemoCorr_fluo')
    NVCname = 'NVC_ROI';
elseif ~exist('NVCname', 'var')
    NVCname = ['NVC_ROI_' datanamefluocurves];
end
if ~exist('datanamehbo', 'var')
    datanamehbo = 'HbO';
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2; grep -v "^\s*%" GeneralFunctions/NumberOfActivations.m | grep -v "^\s*$" | head -250
```

```
function NumberOfActivations(type, Overwrite)
if~exist('type','var')
    type = 'normal';
end
if ~exist('Overwrite', 'var')
    Overwrite = 0;
end
load('[removed: a home directory path]/P2_scripts/MarleenP2/RecordingOverview.mat', 'RecordingOverview');
Recordings = [RecordingOverview.A1; RecordingOverview.A2; RecordingOverview.A3];
Mice = [RecordingOverview.Mouse; RecordingOverview.Mouse; RecordingOverview.Mouse];
SaveDirs = [RecordingOverview.SaveDirectory; RecordingOverview.SaveDirectory;RecordingOverview.SaveDirectory;];
if matches(type,'normal') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations.mat', 'file') 
    load('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations.mat', 'ActsTable')
    ActsTable.Acq = cellstr(ActsTable.Acq);
elseif matches(type,'random') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations_random.mat', 'file') 
    load('/media/mbakker/GDrive/P2/GCaMP/NVC/NrOfActivations_random.mat', 'ActsTable')
    ActsTable.Acq = cellstr(ActsTable.Acq);
end
if matches(type, 'normal') && exist('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches.mat', 'file')
    load('/media/mbakker/GDrive/P2/GCaMP/NVC/PercentageMatches.mat', 'PercTable')
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/umit; date -u; find . -name "ioi_path_length_factor.m" -o -name "ioi_get_extinctions.m" -o -name "SysSpect.mat" | xargs ls -la; f=$(find . -name ioi_path_length_factor.m); grep -v "^\s*%" $f | grep -v "^\s*$" | head -60; f=$(find . -name ioi_get_extinctions.m); grep -v "^\s*%" $f | grep -v "^\s*$" | head -30; wc -l $f
```

```
Wed Dec  9 16:15:55 UTC 2026
-rw-r--r-- 1 runner runner  7028 Dec  9 16:14 ./IOIAnalysis/SubScripts/ioi_get_extinctions.m
-rw-r--r-- 1 runner runner 15497 Dec  9 16:14 ./IOIAnalysis/SubScripts/ioi_path_length_factor.m
-rw-r--r-- 1 runner runner 27610 Dec  9 16:14 ./IOIAnalysis/SystemOpticalParams/SysSpect.mat
function pathlength = ioi_path_length_factor(L1, L2, N, cHBT, whichCurve)
Ext.Kohl=   ...
   [350	0.2     0.2 % longueur d'onde, sat=50% , sat=70%
    400	0.2     0.2
    410	0.2     0.2
    420	0.2     0.2
    430	0.2     0.2
    440	0.2     0.2
    450	0.2     0.2
    460	0.2     0.2
    470	0.2     0.2
    480	0.2     0.2
    490	0.2     0.2
    500	0.2     0.2
    510	0.176	0.176
    520	0.161	0.161
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/umit/IOIAnalysis/SubScripts; grep -n "Hillman\|switch\|case\|interp\|pathlength\|end\|Ext\.\|=" ioi_path_length_factor.m | grep -v "^\s*[0-9]*:\s*[0-9.]*\s*[0-9.]*;" | grep -v "^[0-9]*:\s*[0-9]" | head -40; tail -c 1500 ioi_get_extinctions.m | strings; python3 -c "
import scipy.io as s; m=s.loadmat('../SystemOpticalParams/SysSpect.mat'); print({k:getattr(v,'shape',v) for k,v in m.items()})" 2>&1 || true
```

```
1:function pathlength = ioi_path_length_factor(L1, L2, N, cHBT, whichCurve)
2:% Compute the pathlength factor in OD x mm
8:%   figure 8a) S=50%, Tot hb 0.02
23:Ext.Kohl=   ...
24:   [350	0.2     0.2 % longueur d'onde, sat=50% , sat=70%
68:Ext.Dunn=[ 450 0.52     %extrapol� Simon
81:Ext.Silico=[  400.0000    0.0899;  401.0000    0.0919;  402.0000    0.0865;
183:Ext.Hillman = [400, 0.0221480000000000;    402,0.0195900000000000;    404,0.0167390000000000;...
220:    E=Ext.Kohl;
221:    E(:,2:end)=E(:,2:end)/10; % In centimeters
223:    E=Ext.Dunn;
224:    E(:,2:end)=E(:,2:end)/10; % In centimeters
226:    E = Ext.Silico;
227:    E(:,2) = E(:,2)/10;  %In CM
228:elseif strcmp(whichCurve, 'Hillman')
229:    E = Ext.Hillman;
230:    E(:,2) = E(:,2)/10;  %In CM
232:    [eHbO, eHbR] = ioi_get_extinctions(L1, L2, N);
233:    bCHbO = 60e-6;
234:    bCHbR = 40e-6;
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd $TMPDIR/umit/IOIAnalysis; python -c "
import scipy.io as s; m=s.loadmat('SystemOpticalParams/SysSpect.mat'); print({k:getattr(v,'shape',v) for k,v in m.items()})"; sed -n 180,232p SubScripts/ioi_path_length_factor.m | cut -c1-200 | head -60
```

```
{'__header__': b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Mon Feb  3 15:23:16 2020', '__version__': '1.0', '__globals__': [], 'PF1024': (1, 301), 'PF1312': (1, 301), 'ThorQLux': (1, 301), 'FF01496LP': (1, 301), 'FF02472SP': (1, 301), 'Blue': (1, 301), 'GFP_em': (1, 301), 'GFP_ex': (1, 301), 'RFP_em': (1, 301), 'RFP_ex': (1, 301), 'Lime': (1, 301), 'FF01512630': (1, 301), 'FF0151444': (1, 301), 'FF0154080': (1, 301), 'FF0155423': (1, 301), 'FF0156524': (1, 301), 'FF0161850': (1, 301), 'FF0247230': (1, 301), 'Green': (1, 301), 'Red': (1, 301), 'Yellow': (1, 301), 'FF01441511717': (1, 301)}
              697.0000    2.3239;  698.0000    2.3485;  699.0000    2.3541;
              700.0000    2.3827];

Ext.Hillman = [400, 0.0221480000000000;    402,0.0195900000000000;    404,0.0167390000000000;...
    406,0.0130910000000000;    408,0.00954400000000000;    410,0.00786200000000000;...
    412,0.00682400000000000;    414,0.00613000000000000;    416,0.00603400000000000;...
    418,0.00601600000000000;    420,0.00661500000000000;    422,0.00766100000000000;...
    424,0.00910300000000000;    426,0.0108690000000000;    428,0.0127580000000000;...
    430,0.0145140000000000;    432,0.0163240000000000;    434,0.0210950000000000;...
    436,0.0256880000000000;    438,0.0307310000000000;    440,0.0421630000000000;...
    442,0.0516560000000000;    444,0.0717010000000000;    446,0.0872010000000000;...
    448,0.121648000000000;    450,0.173374000000000;    452,0.225728000000000;...
    454,0.288434000000000;    456,0.322998000000000;    458,0.347592000000000;    460,0.377372000000000;...
    462,0.412918000000000;    464,0.433427000000000;    466,0.467785000000000;    468,0.499849000000000;...
    470,0.526691000000000;    472,0.554803000000000;    474,0.580816000000000;    476,0.604492000000000;...
    478,0.626572000000000;    480,0.648980000000000;    482,0.666149000000000;...
    484,0.675080000000000;    486,0.683987000000000;    488,0.692555000000000;    490,0.69784
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/CaCl_P2/MarleenP2; grep -v "^\s*%" Preprocessing_Pipeline_CaCl_GCaMP/CorrectDichroic.m | grep -v "^\s*$" | sed -n 80,160p
```

```
end
iC2_1 = (iC2_1 - min(iC2_1(:)))./(max(iC2_1(:))-min(iC2_1(:)));
iC2 = adapthisteq(iC2_1);
clear iC2_* fid 
InitialT = affine2d([1 0 0; 0 1 0; 0 0 1]);
[opt, met] = imregconfig("multimodal");
opt.GrowthFactor = 1.05;
opt.Epsilon = 1.5e-6;
opt.InitialRadius = 1e-3; % NEW, good!
opt.MaximumIterations = 200;
figure(1); 
imshowpair(imwarp(iC2, InitialT, 'OutputView', imref2d(size(iC2))), iC1);
tform = imregtform(imwarp(iC2, InitialT, 'OutputView', imref2d(size(iC2))), iC1, 'similarity', opt, met);
tform.T = InitialT.T*tform.T;
figure(2);
imshowpair(imwarp(iC2,tform,'OutputView', imref2d(size(iC1))), iC1);
input('show video')
figure(3)
title(DataFolder)
for ind = 1:30
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/CaCl_P2/MarleenP2"; grep -v "^\s*%" "Single Subject Plots/HemoCompute_nofilt.m" | grep -v "^\s*$" | grep -n "filt\|log\|lpass\|Red =\|Green =\|normal" | head -30; grep -v "^\s*%" "Single Subject Plots/ExampleData_NoFilt.m" | grep -v "^\s*$" | head -60
```

```
1:function [HbO, HbR] = HemoCompute_nofilt(DataFolder, SaveFolder, FilterSet, Illumination, b_normalize)
34:            iRed = matfile([DataFolder 'red.mat']);
40:            iGreen = matfile([DataFolder 'green.mat']);
82:if indxNorm == -1 && ~b_normalize    
83:    error('Operation aborted! The channels must be normalized or set "b_normalize" input to TRUE.')
88:if b_normalize && (indxNorm == 1 || indxNorm == 0)
89:    b_normalize = false;
90:    warning('The input data is already normalized. Normalization will be skipped!')
109:lpass_high = design(f,'butter');
111:lpass_low = design(f,'butter');
133:        Red = fread(fidR,Size,Precision,Skip);        
134:        if b_normalize
135:            Red = Red./mean(Red,2);
138:            Red = Red + 1;
140:        Red = -log(Red);
144:        Green = fread(fidG,Size,Precision,Skip);
145:        if b_normalize
146:            Green = Green./mean(Green,2);
149:            Green = Green + 1;
151:        Green = -log(Green);
[... 68 more lines not kept]
```

**Agent**

Writing the helper's loader and the first pass (mean images, camera offset) now.

**Agent calls Bash**

```bash
mkdir -p entries/bakker-2025; date -u
```

```
Wed Dec  9 16:18:13 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/bakker-2025/nvc.py",
 "content": "\"\"\"Loading and measures for the widefield GCaMP and intrinsic optical imaging of dandiset 001210.\n\nBakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,\ndoi:10.1117/1.nph.12.s1.s14606.\n\nThe dandiset holds, for two mice (M32, Sham; M34, CaCl) and the first acquisition (A1) only,\nthree NWB files each: the raw GCaMP fluorescence (`fluo_567`), the green (535 nm) and the red\n(620 nm) reflectance, 512 x 512 pixels at 15 Hz, stored as one contiguous float32 array of shape\n(512, 512, frames) with time last. The GCaMP file also holds the treadmill movement mask (1 = no\nmovement). Nothing processed is deposited (no HbO, HbR, corrected GCaMP, brain mask, atlas or\noutlier masks), so every step from the raw frames is computed here. Files are streamed from the\narchive at the pinned version with HTTP range requests on the contiguous array (one image row of\nall frames, about 18 MB, per request); nothing is written to disk.\n\nArray layout. The paper's code (DANDI_NWB_conversion.m, `permute(dat, [2, 3, 1])` after matnwb's\nreversed read) gives MATLAB image(y, x, t) = file[x, y, t]. So axis 0 of the file is MATLAB's\nsecond dimension (image columns) and axis 1 is MATLAB's first (image rows). \"Strips\" here are\nblocks of axis 0.\n\nWhere the parameters come from (paper = the version of record; code = github.com/marl1bakker/\nCaCl_P2 at commit ebeb6fe, the code the Methods link; umIT = github.com/LabeoTech/Umit at commit\na63c336, the package the code calls, the last commit before the paper's code commit):\n\n- Hemodynamic correction (paper, Methods, \"Hemodynamic correction\": linear regression of the\n  reflectance as in Valley et al.): umIT HemoCorrection.m as called in Umit_Pipeline_CaCl_GCaMP.m\n  with {'Red','Green'} and no temporal filter: green and red smoothed per frame with a Gaussian\n  of sigma 1 pixel (symmetric padding), each channel as (x - mean) / mean over time, and per pixel\n  the regression of the fluorescence on [1, linear trend, red, green]; the residual is scaled\n  back by the fluorescence mean.\n- GCaMP normalisation and filtering (paper, Methods, \"Normalization and filtering\": low pass at\n  3 Hz, normalised by its own low pass at 0.08 Hz). The code calls NormalisationFiltering with\n  0.3 Hz in place of 0.08 Hz (Umit_Pipeline_CaCl_GCaMP.m, line 213). The Methods are followed for\n  the main result (`LOW_METHODS`) and the code's value is a variant (`LOW_CODE_GCAMP`).\n  Butterworth order 4, zero phase, as in umIT.\n- HbO and HbR (paper, Methods, \"Hemodynamic calculations\": low pass 1 Hz, normalised by a low\n  pass at 0.08 Hz, modified Beer-Lambert, baselines HbO 60 and HbR 40 uM): umIT HemoCompute.m and\n  ioi_epsilon_pathlength.m ('Hillman' pathlength, HbT 100 uM, GCaMP filter set, camera CS2100M as\n  the file's device says). HemoCompute normalises by a 1/120 Hz low pass in place of 0.08 Hz; the\n  Methods are followed and the code's value is a variant (`LOW_CODE_HEMO`). The LED, filter and\n  camera spectra (SysSpect.mat), the extinction coefficients and the pathlength table are read\n  from umIT at the pinned commit when the module is used.\n- Unfiltered signals (Figure 10; code fluo_nofilt in Umit_Pipeline_CaCl_GCaMP.m and\n  HemoCompute_nofilt.m): corrected fluorescence over its time mean; reflectance over its time\n  mean, then Beer-Lambert as above.\n- Camera coregistration (paper, Methods, \"Imaging\": automatic coregistration of the first frames\n  of the two cameras, checked by hand; code CorrectDichroic.m, a similarity transform of camera 2\n  (red) onto camera 1 (green plus fluorescence), nearest-neighbour). Here: an integer translation\n  from phase correlation of the means of the first 10 frames, as in CorrectDichroic.m. Taking a\n  translation only is an assumption (the transform and the manual check are not deposited); the\n  notebook prints the residual misfit.\n- Brain mask. The code uses a mask drawn by hand in ROImanager (ROImasks_data.mat), which is not\n  deposited. Assumption: the time-mean GCaMP fluorescence image thresholded at Otsu's level,\n  largest connected component, holes filled (`brain_mask`). The notebook shows an eroded mask as a\n  variant.\n- Outlier frames (paper, Methods, \"Movement and outlier removal\"; code MakeOutlierMask.m): the\n  brain-mean of GCaMP, HbO and HbR per frame more than 3 SD from its mean, in any of the three.\n- Outlier pixels (same passage; MakeOutlierMask.m): per frame (moved and outlier frames left out),\n  `isoutlier(dat, 'median')` along each image dimension (more than 3 scaled MAD from the median\n  of that image row or column); a pixel is dropped for a signal if flagged on 1000 frames or more,\n  and from the curves unless it passes for all three. Along file axis 1 this is computed exactly;\n  along file axis 0 the median and MAD per (axis-1 position, frame) are estimated from every 8th\n  axis-0 line of the brain (`SUBSAMPLE_STEP`), since the frames cannot be held whole in memory.\n  The code variant uses the main reading's outlier pixels.\n- Spontaneous activations (paper, Methods, \"Neurovascular coupling\"; code GetAverageCurves.m and\n  NumberOfActivations.m): per pixel z-score over time (outlier frames, outlier pixels and pixels\n  outside the brain set missing), z >= 1.95; each frame's binary map closed then opened with a\n  3 x 3 neighbourhood (bwmorph 'close' then 'open'); onsets are frames above threshold and not in\n  the previous frame; onsets in moved or outlier frames are dropped.\n- Event-locked curves (GetAverageCurves.m): per pixel, the mean over its onsets of each signal from\n  75 frames before to 150 after the onset (226 frames), onsets within 75 frames of the start or\n  150 of the end left out; then the mean over pixels. The GCaMP curve of GCaMP-locked events uses\n  the GCaMP with outlier frames missing (mean omitting them); other curves use the signals as they\n  are. HbT = HbO + HbR.\n- NVC parameters (GetSpecs in GetAverageCurves.m) on the whole-brain curves: `get_specs`.\n- Matches (NumberOfActivations.m): per pixel with both kinds of onset, the fraction of GCaMP onsets\n  with an HbO onset in the same or the next 30 frames (onsets with fewer than 30 frames left are\n  skipped), and of HbO onsets with a GCaMP onset in the 30 frames before or the same frame\n  (onsets in the first 30 frames skipped); the mean over pixels. Random onsets: per pixel the same\n  number of frames drawn as round(rand * (N - 1)) + 1, duplicates collapsing, matched against the\n  real onsets of the other signal.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport io\nimport re\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport remfile\nimport requests\nimport scipy.fft\nimport scipy.io\nfrom dandi.dandiapi import DandiAPIClient\nfrom scipy import ndimage, signal\nfrom skimage.filters import threshold_otsu\nfrom skimage.registration import phase_cross_correlation\n\nDANDISET_ID = \"001210\"\nDANDISET_VERSION = \"0.241111.1757\"\nCODE_URL = \"https://github.com/marl1bakker/CaCl_P2\"\nCODE_COMMIT = \"ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1\"\nUMIT_URL = \"https://raw.githubusercontent.com/LabeoTech/Umit\"\nUMIT_COMMIT = \"a63c336daacd5a92959aee65c5f837f025cc2d5d\"\n\nFS = 15.0                 # paper, Methods, \"Imaging\": 15 Hz per colour\nHIGH_GCAMP = 3.0          # paper, \"Normalization and filtering\"\nHIGH_HEMO = 1.0           # paper, \"Hemodynamic calculations\"\nLOW_METHODS = 0.08        # paper, both passages\nLOW_CODE_GCAMP = 0.3      # code, Umit_Pipeline_CaCl_GCaMP.m line 213 (variant)\nLOW_CODE_HEMO = 1 / 120   # umIT HemoCompute.m (variant)\nBASE_HBT, BASE_HBO, BASE_HBR = 100, 60, 40   # uM; paper and HemoCompute.m\nZ_THRESHOLD = 1.95        # paper, \"Neurovascular coupling\"\nOUTLIER_SD = 3            # MakeOutlierMask.m, isoutlier \"mean\" (3 SD)\nPIXEL_OUTLIER_FRAMES = 1000   # paper and MakeOutlierMask.m\nBEFORE, AFTER = 75, 150   # GetAverageCurves.m: 5 s before, 10 s after, at 15 Hz\nWINDOW = BEFORE + AFTER + 1\nMATCH_FRAMES = 30         # NumberOfActivations.m: imfreq * 2\nSUBSAMPLE_STEP = 8        # estimate of the axis-0 median for pixel outliers (see docstring)\nSTRIP = 24                # rows of axis 0 per block; a standard choice for memory\nHALO = 4                  # rows added on each side for the spatial steps\n\nSETTINGS = {\n    \"methods\": dict(low_gcamp=LOW_METHODS, low_hemo=LOW_METHODS),\n    \"code\": dict(low_gcamp=LOW_CODE_GCAMP, low_hemo=LOW_CODE_HEMO),\n}\n\n\n# ----------------------------------------------------------------------------- loading\n\ndef assets():\n    \"\"\"Per mouse: group, the three channels' URLs and array offsets, and the movement mask.\"\"\"\n    client = DandiAPIClient()\n    ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)\n    mice = {}\n    for a in sorted(ds.get_assets(), key=lambda a: a.path):\n        url = a.get_content_url(follow_redirects=1, strip_query=True)\n        with h5py.File(remfile.File(url), \"r\") as f:\n            d = f[\"acquisition/1pInternal/data\"]\n            channel = f[\"general/optophysiology/imaging_plane/indicator\"][0].decode()\n            mouse = f[\"general/subject/subject_id\"][()].decode()\n            m = mice.setdefault(mouse, {\"group\": f[\"general/subject/description\"][()].decode(),\n                                        \"sex\": f[\"general/subject/sex\"][()].decode(),\n                                        \"session_start\": f[\"session_start_time\"][0].decode()})\n            m[channel] = {\"url\": url, \"path\": a.path, \"offset\": d.id.get_offset(), \"shape\": d.shape,\n                          \"dtype\": d.dtype.str, \"chunks\": d.chunks, \"compression\": d.compression,\n                          \"identifier\": f[\"identifier\"][()].decode(),\n                          \"description\": f[\"acquisition/1pInternal\"].attrs[\"description\"],\n                          \"rate\": float(f[\"acquisition/1pInternal/starting_time\"].attrs[\"rate\"]),\n                          \"unit\": f[\"acquisition/1pInternal/data\"].attrs[\"unit\"]}\n            if \"processing/behavior\" in f:\n                m[\"movmask\"] = f[\"processing/behavior/Position/SpatialSeries/data\"][:]\n                m[\"movmask_unit\"] = f[\"processing/behavior/Position/SpatialSeries/data\"].attrs[\"unit\"]\n                m[\"movmask_description\"] = f[\"processing/behavior\"].attrs[\"description\"]\n    return mice\n\n\n_session = requests.Session()\n_session.mount(\"https://\", requests.adapters.HTTPAdapter(pool_connections=16, pool_maxsize=16))\n\n\ndef read_rows(info, r0, r1, threads=12):\n    \"\"\"Rows r0..r1-1 of axis 0 of a contiguous (512, 512, T) float32 array, by range requests.\"\"\"\n    nx, ny, nt = info[\"shape\"]\n    row_bytes = ny * nt * 4\n    out = np.empty((r1 - r0, ny, nt), dtype=np.float32)\n\n    def get(i):\n        start = info[\"offset\"] + (r0 + i) * row_bytes\n        for attempt in range(5):\n            try:\n                r = _session.get(info[\"url\"], headers={\"Range\": f\"bytes={start}-{start + row_bytes - 1}\"},\n                                 timeout=120)\n                r.raise_for_status()\n                if len(r.content) == row_bytes:\n                    out[i] = np.frombuffer(r.content, dtype=info[\"dtype\"]).reshape(ny, nt)\n                    return\n            except requests.RequestException:\n                if attempt == 4:\n                    raise\n        raise IOError(f\"short read at row {r0 + i}\")\n\n    with ThreadPoolExecutor(threads) as ex:\n        list(ex.map(get, range(r1 - r0)))\n    return out\n\n\ndef strips(n, step=STRIP, halo=HALO):\n    \"\"\"(core start, core end, read start, read end) blocks of axis 0.\"\"\"\n    for s in range(0, n, step):\n        e = min(n, s + step)\n        yield s, e, max(0, s - halo), min(n, e + halo)\n\n\n# ----------------------------------------------------------------------------- pass 1: images\n\ndef mean_images(mouse):\n    \"\"\"Time-mean and first-10-frame mean images of each channel (file layout, axis 0 first).\"\"\"\n    out = {}\n    for ch in (\"GCaMP\", \"Green\", \"Red\"):\n        info = mouse[ch]\n        nx, ny, nt = info[\"shape\"]\n        full, first = np.empty((nx, ny)), np.empty((nx, ny))\n        for s, e, _, _ in strips(nx, step=32, halo=0):\n            block = read_rows(info, s, e)\n            full[s:e] = block.mean(axis=2, dtype=np.float64)\n            first[s:e] = block[:, :, :10].mean(axis=2)\n            del block\n        out[ch] = {\"mean\": full, \"first10\": first}\n    return out\n\n\ndef camera_shift(images):\n    \"\"\"Integer translation of camera 2 (red) onto camera 1 (green + GCaMP), CorrectDichroic.m style.\n\n    Returns (shift, error): red_registered[x, y] = red[x - shift[0], y - shift[1]].\n    \"\"\"\n    def norm(a):\n        a = a / a.mean()\n        return (a - a.min()) / (a.max() - a.min())\n    cam1 = images[\"Green\"][\"first10\"] / images[\"Green\"][\"first10\"].mean() + \\\n        images[\"GCaMP\"][\"first10\"] / images[\"GCaMP\"][\"first10\"].mean()\n    cam2 = images[\"Red\"][\"first10\"]\n    shift, error, _ = phase_cross_correlation(norm(cam1), norm(cam2), upsample_factor=10)\n    return shift, error\n\n\ndef brain_mask(mean_gcamp, valid):\n    \"\"\"Assumed brain mask: Otsu threshold of the time-mean GCaMP image, largest component, filled.\"\"\"\n    img = mean_gcamp.copy()\n    t = threshold_otsu(img[valid])\n    m = (img > t) & valid\n    lab, n = ndimage.label(m)\n    sizes = ndimage.sum(m, lab, range(1, n + 1))\n    m = lab == (1 + int(np.argmax(sizes)))\n    return ndimage.binary_fill_holes(m) & valid\n\n\ndef shift_valid(shape, shift):\n    \"\"\"Pixels whose shifted red source lies inside the image.\"\"\"\n    nx, ny = shape\n    dx, dy = int(shift[0]), int(shift[1])\n    v = np.zeros(shape, bool)\n    v[max(0, dx):nx + min(0, dx), max(0, dy):ny + min(0, dy)] = True\n    return v\n\n\ndef read_red(info, s, e, shift):\n    \"\"\"Rows s..e-1 of the red channel after the integer camera shift (edges repeat).\"\"\"\n    nx = info[\"shape\"][0]\n    dx, dy = int(shift[0]), int(shift[1])\n    src = np.clip(np.arange(s, e) - dx, 0, nx - 1)\n    lo, hi = src.min(), src.max() + 1\n    block = read_rows(info, lo, hi)[src - lo]\n    if dy:\n        block = np.roll(block, dy, axis=1)\n        if dy > 0:\n            block[:, :dy] = block[:, dy:dy + 1]\n        else:\n            block[:, dy:] = block[:, dy - 1:dy]\n    return block\n\n\n# ----------------------------------------------------------------------------- optics (umIT)\n\ndef _umit_file(path):\n    r = requests.get(f\"{UMIT_URL}/{UMIT_COMMIT}/{path}\", timeout=60)\n    r.raise_for_status()\n    return r.content\n\n\ndef _matlab_table(text, start_pattern, ncol):\n    block = text[re.search(start_pattern, text).end():]\n    block = block[:block.index(\"]\")]\n    block = re.sub(r\"%[^\\n]*\", \"\", block).replace(\"...\", \" \")\n    nums = np.array([float(v) for v in re.findall(r\"[-+]?\\d*\\.?\\d+(?:[eE][-+]?\\d+)?\", block)])\n    return nums.reshape(-1, ncol)\n\n\ndef epsilon_pathlength():\n    \"\"\"umIT ioi_epsilon_pathlength('Hillman', 100, 60, 40, GCaMP filters, camera CS2100M).\n\n    Rows red, green (yellow unused); columns HbO, HbR; in 1/M (epsilon times pathlength).\n    \"\"\"\n    spect = scipy.io.loadmat(io.BytesIO(_umit_file(\"IOIAnalysis/SystemOpticalParams/SysSpect.mat\")))\n    ext_text = _umit_file(\"IOIAnalysis/SubScripts/ioi_get_extinctions.m\").decode(\"latin-1\")\n    path_text = _umit_file(\"IOIAnalysis/SubScripts/ioi_path_length_factor.m\").decode(\"latin-1\")\n    lam = np.linspace(400, 700, 301)\n    ext = _matlab_table(ext_text, r\"\\nE\\s*=\\s*\\[\", 3)\n    ext_hbo = np.interp(lam, ext[:, 0], ext[:, 1] * 2.303)\n    ext_hbr = np.interp(lam, ext[:, 0], ext[:, 2] * 2.303)\n    hill = _matlab_table(path_text, r\"Ext\\.Hillman\\s*=\\s*\\[\", 2)\n    pathlength = np.interp(lam, hill[:, 0], hill[:, 1] / 10)\n    lp = spect[\"FF01496LP\"].ravel()\n    camera = spect[\"ThorQLux\"].ravel()\n    c_tot = BASE_HBT * 1e-6\n    chbo = BASE_HBO / BASE_HBT * c_tot * np.arange(0.85, 1.151, 0.1)\n    chbr = BASE_HBR / BASE_HBT * c_tot * np.arange(0.85, 1.151, 0.1)\n    A = np.zeros((2, 2))\n    for i, led in enumerate((\"Red\", \"Green\")):\n        c_led = spect[led].ravel() * lp * lp   # excitation and emission both 'GCaMP' in umIT\n        ihbo = np.array([np.sum(camera * c_led * np.exp(-pathlength * c * ext_hbo)) for c in chbo])\n        ihbr = np.array([np.sum(camera * c_led * np.exp(-pathlength * c * ext_hbr)) for c in chbr])\n        A[i, 0] = np.polyfit(chbo, -np.log(ihbo / np.median(ihbo)), 1)[0]\n        A[i, 1] = np.polyfit(chbr, -np.log(ihbr / np.median(ihbr)), 1)[0]\n    return A\n\n\n# ----------------------------------------------------------------------------- processing\n\ndef _sos(cut):\n    return signal.butter(4, cut, btype=\"low\", fs=FS, output=\"sos\")\n\n\ndef lowpass(x, cut):\n    return signal.sosfiltfilt(_sos(cut), x, axis=-1).astype(np.float32)\n\n\ndef hemo_correct(F, G, R):\n    \"\"\"umIT HemoCorrection with red and green, no temporal filter. Arrays (rows, 512, T).\"\"\"\n    def prep(x):\n        x = ndimage.gaussian_filter(x, sigma=(1, 1, 0), mode=\"reflect\", truncate=2.0)\n        m = x.mean(axis=2, keepdims=True)\n        return (x - m) / m\n    g, r = prep(G), prep(R)\n    mF = F.mean(axis=2, keepdims=True)\n    f = (F - mF) / mF\n    nt = F.shape[2]\n    trend = np.linspace(0, 1, nt, dtype=np.float32)\n    shp = F.shape\n    f2, g2, r2 = f.reshape(-1, nt), g.reshape(-1, nt), r.reshape(-1, nt)\n    out = np.empty_like(f2)\n    for a in range(0, f2.shape[0], 4096):\n        b = slice(a, a + 4096)\n        n = f2[b].shape[0]\n        X = np.stack([np.ones((n, nt), np.float32), np.broadcast_to(trend, (n, nt)), r2[b], g2[b]], axis=1)\n        XtX = np.einsum(\"pkt,plt->pkl\", X, X, dtype=np.float64)\n        Xty = np.einsum(\"pkt,pt->pk\", X, f2[b], dtype=np.float64)\n        beta = np.linalg.solve(XtX + 1e-12 * np.eye(4), Xty[..., None])[..., 0]\n        out[b] = f2[b] - np.einsum(\"pk,pkt->pt\", beta.astype(np.float32), X)\n    return (out.reshape(shp) * mF + mF).astype(np.float32)\n\n\ndef normalise(x, high, low):\n    \"\"\"umIT NormalisationFiltering, divide mode: low pass at `high` over low pass at `low`.\"\"\"\n    return (lowpass(x, high) / lowpass(x, low)).astype(np.float32)\n\n\ndef hemo_compute(G, R, A, low, filtered=True):\n    \"\"\"umIT HemoCompute (filtered) or HemoCompute_nofilt; returns HbO, HbR in uM.\"\"\"\n    def od(x):\n        if filtered:\n            x = lowpass(x, HIGH_HEMO)\n            tmp = lowpass(x, low)\n            tmp = np.maximum(tmp, x.min())\n            x = x / tmp\n        else:\n            x = x / x.mean(axis=2, keepdims=True)\n        return -np.log(x)\n    Ainv = np.linalg.pinv(A)\n    r, g = od(R), od(G)\n    hbo = (Ainv[0, 0] * r + Ainv[0, 1] * g) * 1e6\n    hbr = (Ainv[1, 0] * r + Ainv[1, 1] * g) * 1e6\n    return hbo.astype(np.float32), hbr.astype(np.float32)\n\n\ndef process_block(mouse, s, e, shift, A, settings=(\"methods\",), nofilt=False):\n    \"\"\"Signals for rows s..e-1 (with whatever halo the caller chose).\"\"\"\n    F = read_rows(mouse[\"GCaMP\"], s, e)\n    G = read_rows(mouse[\"Green\"], s, e)\n    R = read_red(mouse[\"Red\"], s, e, shift)\n    Fc = hemo_correct(F, G, R)\n    del F\n    out = {}\n    for name in settings:\n        p = SETTINGS[name]\n        out[name] = {\"gcamp\": normalise(Fc, HIGH_GCAMP, p[\"low_gcamp\"])}\n        out[name][\"hbo\"], out[name][\"hbr\"] = hemo_compute(G, R, A, p[\"low_hemo\"])\n    if nofilt:\n        out[\"nofilt\"] = {\"gcamp\": (Fc / Fc.mean(axis=2, keepdims=True)).astype(np.float32)}\n        out[\"nofilt\"][\"hbo\"], out[\"nofilt\"][\"hbr\"] = hemo_compute(G, R, A, None, filtered=False)\n    return out\n\n\n# ----------------------------------------------------------------------------- outliers\n\ndef isoutlier_mean(x, nsd=OUTLIER_SD):\n    return np.abs(x - np.nanmean(x)) > nsd * np.nanstd(x, ddof=1)\n\n\ndef median_mad(x, axis):\n    \"\"\"Median and scaled MAD (MATLAB isoutlier 'median'), ignoring NaN.\"\"\"\n    med = np.nanmedian(x, axis=axis, keepdims=True)\n    mad = 1.4826 * np.nanmedian(np.abs(x - med), axis=axis, keepdims=True)\n    return med, mad\n\n\n# ----------------------------------------------------------------------------- events\n\nSTRUCT = np.ones((3, 3, 1), bool)   # 3 x 3 in each frame\n\n\ndef detect_onsets(x, valid_pixels, outlier_frames):\n    \"\"\"Onset frames of z >= 1.95 per pixel (GetAverageCurves.m), before the movement mask.\n\n    `x` (rows, 512, T); `valid_pixels` (rows, 512) brain and not an outlier pixel for this signal;\n    `outlier_frames` (T,) True for outlier frames (set missing before the z-score).\n    \"\"\"\n    d = x.copy()\n    d[:, :, outlier_frames] = np.nan\n    d[~valid_pixels] = np.nan\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        mu = np.nanmean(d, axis=2, keepdims=True)\n        sd = np.nanstd(d, axis=2, ddof=1, keepdims=True)\n        above = (d - mu) / sd >= Z_THRESHOLD\n    del d\n    above = ndimage.binary_closing(above, structure=STRUCT)\n    above = ndimage.binary_opening(above, structure=STRUCT)\n    onset = np.zeros_like(above)\n    onset[:, :, 1:] = above[:, :, 1:] & ~above[:, :, :-1]\n    return onset\n\n\ndef locked_curves(onsets, sig, nfft):\n    \"\"\"Per pixel mean of `sig` (pixels, T) from -75 to +150 frames around each onset (omit NaN).\n\n    Onsets (pixels, T) within 75 frames of the start or 150 of the end are left out first.\n    Returns (pixels, 226) with NaN for pixels without onsets.\n    \"\"\"\n    nt = onsets.shape[1]\n    E = onsets.copy()\n    E[:, :BEFORE] = False\n    E[:, nt - AFTER - 1:] = False\n    keep = E.any(axis=1)\n    out = np.full((onsets.shape[0], WINDOW), np.nan, np.float32)\n    if not keep.any():\n        return out\n    idx = np.flatnonzero(keep)\n    for a in range(0, len(idx), 2048):\n        rows = idx[a:a + 2048]\n        e = E[rows].astype(np.float32)\n        s = sig[rows]\n        v = np.isfinite(s).astype(np.float32)\n        s = np.where(np.isfinite(s), s, 0).astype(np.float32)\n        fe = np.conj(scipy.fft.rfft(e, nfft, axis=1))\n        num = scipy.fft.irfft(fe * scipy.fft.rfft(s, nfft, axis=1), nfft, axis=1)\n        cnt = scipy.fft.irfft(fe * scipy.fft.rfft(v, nfft, axis=1), nfft, axis=1)\n        lags = np.r_[np.arange(nfft - BEFORE, nfft), np.arange(0, AFTER + 1)]\n        num, cnt = num[:, lags], np.rint(cnt[:, lags])\n        with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n            out[rows] = np.where(cnt > 0, num / cnt, np.nan)\n    return out\n\n\ndef match_fractions(g_on, h_on, g_used=None, h_used=None):\n    \"\"\"NumberOfActivations.m matches per pixel. Returns (fraction of GCaMP onsets followed by an\n    HbO onset, fraction of HbO onsets preceded by a GCaMP onset), NaN where not defined.\n    `g_used`/`h_used` replace the onsets being tested (random times); the other signal's real\n    onsets are matched against.\"\"\"\n    g_used = g_on if g_used is None else g_used\n    h_used = h_on if h_used is None else h_used\n    nt = g_on.shape[1]\n    both = g_on.any(axis=1) & h_on.any(axis=1)\n    ch = np.concatenate([np.zeros((g_on.shape[0], 1), np.int32), np.cumsum(h_on, axis=1, dtype=np.int32)], axis=1)\n    cg = np.concatenate([np.zeros((g_on.shape[0], 1), np.int32), np.cumsum(g_on, axis=1, dtype=np.int32)], axis=1)\n    t = np.arange(nt)\n    # GCaMP onset at 0-based t is tested when t + 1 + 30 <= nt; HbO onsets in t..t+30.\n    ok_g = (t + 1 + MATCH_FRAMES) <= nt\n    hi = np.minimum(t + MATCH_FRAMES + 1, nt)\n    in_h = (ch[:, hi] - ch[:, t]) > 0\n    gm = (g_used & ok_g & in_h).sum(axis=1)\n    gn = (g_used & ok_g).sum(axis=1)\n    # HbO onset at 0-based t is tested when t + 1 - 30 >= 1; GCaMP onsets in t-30..t.\n    ok_h = (t - MATCH_FRAMES) >= 0\n    lo = np.maximum(t - MATCH_FRAMES, 0)\n    in_g = (cg[:, t + 1] - cg[:, lo]) > 0\n    hm = (h_used & ok_h & in_g).sum(axis=1)\n    hn = (h_used & ok_h).sum(axis=1)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        fg = np.where(both & (gm > 0), gm / gn, np.where(both & (gn > 0), 0.0, np.nan))\n        fh = np.where(both & (hm > 0), hm / hn, np.where(both & (hn > 0), 0.0, np.nan))\n    return fg, fh\n\n\ndef random_onsets(onsets, rng):\n    \"\"\"NumberOfActivations.m type 'random': per pixel, as many frames as onsets, drawn uniformly.\"\"\"\n    n = onsets.sum(axis=1)\n    out = np.zeros_like(onsets)\n    nt = onsets.shape[1]\n    rows = np.repeat(np.arange(onsets.shape[0]), n)\n    cols = np.rint(rng.random(rows.size) * (nt - 1)).astype(int)\n    out[rows, cols] = True\n    return out\n\n\n# ----------------------------------------------------------------------------- parameters\n\ndef _first_peak(x, start):\n    \"\"\"findpeaks(x(start:end)) first peak index (0-based in x), as MATLAB findpeaks.\"\"\"\n    p, _ = signal.find_peaks(x[start:])\n    return start + p[0] if len(p) else None\n\n\ndef _islocalmin(x):\n    m = np.zeros(len(x), bool)\n    m[1:-1] = (x[1:-1] < x[:-2]) & (x[1:-1] <= x[2:]) | (x[1:-1] <= x[:-2]) & (x[1:-1] < x[2:])\n    return m\n\n\ndef get_specs(fluo, hbo, hbr, hbo_locked=False):\n    \"\"\"GetSpecs of GetAverageCurves.m on 226-frame curves (0-based; detection frame at 75).\n\n    MATLAB's `timebefore` (75, 1-based) is index 74 here.\n    \"\"\"\n    tb = BEFORE - 1\n    if hbo_locked:\n        ih = _first_peak(hbo, tb)\n        pf, _ = signal.find_peaks(fluo[:ih + 1])\n        iF = pf[-1]\n    else:\n        iF = _first_peak(fluo, tb)\n        ih = _first_peak(hbo, iF)\n    out = {\"gcamp_peak_frame\": iF, \"hbo_peak_frame\": ih,\n           \"gcamp_peak\": fluo[iF], \"hbo_peak\": hbo[ih]}\n\n    def dips(x, ipk):\n        d = _islocalmin(x)\n        before = np.flatnonzero(d[:ipk + 1])\n        ib = before[-1] if len(before) else 0\n        after = np.flatnonzero(d[ib + 1:])\n        ia = ib + 1 + after[0] if len(after) else len(x) - 1\n        return ib, ia\n    ib, ia = dips(fluo, iF)\n    out.update(gcamp_dip_before=fluo[ib], gcamp_dip_after=fluo[ia], gcamp_dip_before_frame=ib,\n               gcamp_dip_after_frame=ia)\n    ib, ia = dips(hbo, ih)\n    out.update(hbo_dip_before=hbo[ib], hbo_dip_after=hbo[ia])\n    ir = _first_peak(hbr, iF)\n    ib, ia = dips(hbr, ir)\n    out.update(hbr_peak=hbr[ir], hbr_peak_frame=ir, hbr_dip_before=hbr[ib], hbr_dip_after=hbr[ia])\n    out[\"delay_s\"] = (ih - iF) / FS\n    out[\"response_strength\"] = hbo[ih] / ((fluo[iF] - 1) * 100)\n    out[\"gcamp_increase\"] = fluo[iF] - out[\"gcamp_dip_before\"]\n    out[\"hbo_increase\"] = hbo[ih] - out[\"hbo_dip_before\"]\n    out[\"hbr_decrease\"] = out[\"hbr_peak\"] - out[\"hbr_dip_after\"]\n    out[\"strength_increase\"] = out[\"hbo_increase\"] / out[\"gcamp_increase\"]\n    return out\n"
}
```

```
File created successfully at: entries/bakker-2025/nvc.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd entries/bakker-2025; cat > $TMPDIR/p1.py <<'EOF'
import time, numpy as np, nvc, pickle, resource
t=time.time(); mice=nvc.assets(); print('assets',time.time()-t)
for k,m in mice.items(): print(k,m['group'],{c:(m[c]['shape'],m[c]['dtype'],m[c]['identifier']) for c in ('GCaMP','Green','Red')}, m['movmask'].shape, m['movmask_unit'])
A=nvc.epsilon_pathlength(); print('A',A)
m=mice['M32']; t=time.time(); im=nvc.mean_images(m); print('pass1 M32',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
sh,err=nvc.camera_shift(im); print('shift',sh,err)
pickle.dump((mice,im,A),open('/tmp/claude/p1.pkl' if False else __import__('os').environ['TMPDIR']+'/p1.pkl','wb'))
EOF
python $TMPDIR/p1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/p1.py", line 1, in <module>
    import time, numpy as np, nvc, pickle, resource
ModuleNotFoundError: No module named 'nvc'
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd entries/bakker-2025 && PYTHONPATH=. python $TMPDIR/p1.py
```

```
assets 3.8859176635742188
M32 Sham {'GCaMP': ((512, 512, 9007), '<f4', 'M32-A1-R2-GCaMP'), 'Green': ((512, 512, 9007), '<f4', 'M32-A1-R2-Green'), 'Red': ((512, 512, 9007), '<f4', 'M32-A1-R2-Red')} (9007,) meters
M34 CaCl {'GCaMP': ((512, 512, 9010), '<f4', 'M34-A1-R2-GCaMP'), 'Green': ((512, 512, 9010), '<f4', 'M34-A1-R2-Green'), 'Red': ((512, 512, 9010), '<f4', 'M34-A1-R2-Red')} (9010,) meters
A [[ 607.69157953 4684.04107139]
 [3294.76632508 3822.32522719]]
pass1 M32 139.8622531890869 0.910848 GB
shift [ -2.  -35.2] 0.9999999999979735
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd $TMPDIR; python -c "
import pickle,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
mice,im,A=pickle.load(open('p1.pkl','rb'))
fig,ax=plt.subplots(2,3,figsize=(15,10))
for i,c in enumerate(('GCaMP','Green','Red')):
  for j,k in enumerate(('mean','first10')):
    a=im[c][k].T; ax[j,i].imshow(a,cmap='gray',vmin=np.percentile(a,1),vmax=np.percentile(a,99)); ax[j,i].set_title(c+' '+k+' %.0f-%.0f'%(a.min(),a.max()))
plt.savefig('imgs.png',dpi=60)
"
```

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/imgs.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd $TMPDIR; python -c "
import pickle,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from scipy import ndimage
from skimage.registration import phase_cross_correlation
from skimage.filters import threshold_otsu
mice,im,A=pickle.load(open('p1.pkl','rb'))
def hp(a,s=8):
  a=np.log(a); return a-ndimage.gaussian_filter(a,s)
c1=hp(im['Green']['first10']); c2=hp(im['Red']['first10']); cf=hp(im['GCaMP']['first10'])
for s in (4,8,16):
  print(s, phase_cross_correlation(hp(im['Green']['first10'],s)[64:448,64:448],hp(im['Red']['first10'],s)[64:448,64:448],upsample_factor=10)[:2],
   phase_cross_correlation(hp(im['Green']['first10'],s)[64:448,64:448],hp(im['GCaMP']['first10'],s)[64:448,64:448],upsample_factor=10)[:2])
# brute-force correlation of shifts
best=[]
for dx in range(-8,9):
  for dy in range(-8,9):
    a=c1[100:400,100:400]; b=np.roll(np.roll(c2,dx,0),dy,1)[100:400,100:400]
    best.append((np.corrcoef(a.ravel(),b.ravel())[0,1],dx,dy))
best.sort(); print(best[-3:], [b for b in best if b[1]==0 and b[2]==0])
g=im['GCaMP']['mean']; t=threshold_otsu(g); print('otsu',t, (g>t).mean())
"
```

```
4 (array([ -4.9, -43.2]), np.float64(0.9999999520778966)) (array([0., 0.]), np.float64(0.9999994775012614))
8 (array([ -4.9, -43.2]), np.float64(0.9999999966491201)) (array([0., 0.]), np.float64(0.9999999438488878))
16 (array([ -4.9, -43.2]), np.float64(0.9999999998086531)) (array([0., 0.]), np.float64(0.999999994409695))
[(np.float64(-0.0730782319811699), -8, 3), (np.float64(-0.0725957923187224), -8, 1), (np.float64(-0.07218936606300767), -8, 2)] [(np.float64(-0.10295601170550533), 0, 0)]
otsu 9565.550423889057 0.32159423828125
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd $TMPDIR; python -c "
import pickle,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from scipy import ndimage
mice,im,A=pickle.load(open('p1.pkl','rb'))
def hp(a,s=8):
  a=np.log(a); return a-ndimage.gaussian_filter(a,s)
c1=hp(im['Green']['first10']); c2=hp(im['Red']['first10'])
res=np.zeros((41,121))
for i,dx in enumerate(range(-20,21)):
  for j,dy in enumerate(range(-60,61)):
    a=c1[120:390,120:390]; b=c2[120-dx:390-dx,120-dy:390-dy]
    res[i,j]=np.corrcoef(a.ravel(),b.ravel())[0,1]
k=np.unravel_index(res.argmax(),res.shape); print('max',res.max(),k[0]-20,k[1]-60); 
k=np.unravel_index(res.argmin(),res.shape); print('min',res.min(),k[0]-20,k[1]-60)
fig,ax=plt.subplots(1,3,figsize=(18,6)); ax[0].imshow(c1.T,cmap='gray',vmin=-.1,vmax=.1); ax[1].imshow(c2.T,cmap='gray',vmin=-.05,vmax=.05); ax[2].imshow(res,aspect='auto'); plt.savefig('hp.png',dpi=50)
"
```

```
max 0.6715991899893502 -6 -43
min -0.14894601957084674 20 15
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/hp.png"
}
```

Result: no output.

**Agent**

The red camera is offset by about (-6, -43) pixels from the green one (correlation 0.67 on vessel images), so the deposited frames are not coregistered. Checking the brain mask next.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate; cd $TMPDIR; python -c "
import pickle,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from scipy import ndimage
from skimage.filters import threshold_otsu
mice,im,A=pickle.load(open('p1.pkl','rb'))
g=im['GCaMP']['mean']
fig,ax=plt.subplots(1,3,figsize=(18,6))
for i,(nm,img) in enumerate((('lin',g),('log',np.log(g)),('green',np.log(im['Green']['mean'])))):
  t=threshold_otsu(img); m=img>t
  lab,n=ndimage.label(m); s=ndimage.sum(m,lab,range(1,n+1)); m=ndimage.binary_fill_holes(lab==1+np.argmax(s))
  print(nm,m.mean())
  ax[i].imshow(g.T,cmap='gray'); ax[i].contour(m.T,[0.5],colors='r')
plt.savefig('mask.png',dpi=50)
"; date -u
```

```
lin 0.3155784606933594
log 0.7069854736328125
green 0.6667213439941406
Wed Dec  9 16:23:04 UTC 2026
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/mask.png"
}
```

Result: no output.

**Agent**

Mask choice: the hand-drawn mask is not deposited; I'll use a conservative Otsu mask as the main reading and an expanded mask as a variant. Writing passes 2 and 3 now.

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
p='nvc.py'; s=open(p).read()
old=s[s.index('def camera_shift(images):'):s.index('def shift_valid(shape, shift):')]
new='''def _highpass_log(a, sigma=8):
    a = np.log(a)
    return a - ndimage.gaussian_filter(a, sigma)


def camera_shift(images, search=64):
    """Integer translation of camera 2 (red) onto camera 1 (green), from the means of the first 10
    frames (CorrectDichroic.m registers these), on log images high-passed with a Gaussian of 8
    pixels so that the vessels, not the illumination profiles, are matched. The translation with
    the highest correlation over the central 256 x 256 pixels, within +-`search` pixels.

    Returns (shift, correlation at the shift, correlation without a shift):
    red_registered[x, y] = red[x - shift[0], y - shift[1]].
    """
    c1 = _highpass_log(images["Green"]["first10"])
    c2 = _highpass_log(images["Red"]["first10"])
    lo, hi = 128, 384
    a = c1[lo:hi, lo:hi].ravel()
    a = (a - a.mean()) / a.std()
    best = (-np.inf, 0, 0)
    for dx in range(-search, search + 1):
        for dy in range(-search, search + 1):
            b = c2[lo - dx:hi - dx, lo - dy:hi - dy].ravel()
            r = float(np.dot(a, b - b.mean()) / (b.std() * a.size))
            if r > best[0]:
                best = (r, dx, dy)
    b = c2[lo:hi, lo:hi].ravel()
    r0 = float(np.dot(a, b - b.mean()) / (b.std() * a.size))
    return (best[1], best[2]), best[0], r0


def brain_mask(mean_gcamp, valid):
    """Assumed brain mask (main reading): Otsu threshold of the time-mean GCaMP image, largest
    connected component, holes filled. It keeps the bright centre of the window."""
    img = mean_gcamp
    m = (img > threshold_otsu(img[valid])) & valid
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = lab == (1 + int(np.argmax(sizes)))
    return ndimage.binary_fill_holes(m) & valid


def brain_mask_expanded(mean_gcamp, valid, grow=20):
    """Variant: the main mask grown by `grow` pixels, within the Otsu threshold of the log image."""
    core = brain_mask(mean_gcamp, valid)
    img = np.log(mean_gcamp)
    wide = img > threshold_otsu(img[valid])
    return ndimage.binary_dilation(core, iterations=grow) & wide & valid


'''
s=s.replace(old,new)
# remove old brain_mask
i=s.index('def brain_mask(mean_gcamp, valid):\n    """Assumed brain mask: Otsu')
j=s.index('def shift_valid')
s=s[:i]+s[j:]
open(p,'w').write(s)
EOF
grep -n "^def " nvc.py
```

```
Traceback (most recent call last):
  File "<stdin>", line 56, in <module>
ValueError: substring not found
132:def assets():
163:def read_rows(info, r0, r1, threads=12):
189:def strips(n, step=STRIP, halo=HALO):
198:def mean_images(mouse):
214:def camera_shift(images):
229:def brain_mask(mean_gcamp, valid):
240:def shift_valid(shape, shift):
249:def read_red(info, s, e, shift):
267:def _umit_file(path):
273:def _matlab_table(text, start_pattern, ncol):
281:def epsilon_pathlength():
312:def _sos(cut):
316:def lowpass(x, cut):
320:def hemo_correct(F, G, R):
345:def normalise(x, high, low):
350:def hemo_compute(G, R, A, low, filtered=True):
368:def process_block(mouse, s, e, shift, A, settings=("methods",), nofilt=False):
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
p='nvc.py'; s=open(p).read()
old=s[s.index('def camera_shift(images):'):s.index('def shift_valid(shape, shift):')]
new=open('/dev/stdin').read() if False else None
EOF
sed -n 214,240p nvc.py | head -3
```

```
def camera_shift(images):
    """Integer translation of camera 2 (red) onto camera 1 (green + GCaMP), CorrectDichroic.m style.
```

**Agent**

I'll replace the block with the Edit tool instead.

**Agent calls Read**

```json
{
 "file_path": "entries/bakker-2025/nvc.py",
 "offset": 212,
 "limit": 30
}
```

```
212	
213	
214	def camera_shift(images):
215	    """Integer translation of camera 2 (red) onto camera 1 (green + GCaMP), CorrectDichroic.m style.
216	
217	    Returns (shift, error): red_registered[x, y] = red[x - shift[0], y - shift[1]].
218	    """
219	    def norm(a):
220	        a = a / a.mean()
221	        return (a - a.min()) / (a.max() - a.min())
222	    cam1 = images["Green"]["first10"] / images["Green"]["first10"].mean() + \
223	        images["GCaMP"]["first10"] / images["GCaMP"]["first10"].mean()
224	    cam2 = images["Red"]["first10"]
225	    shift, error, _ = phase_cross_correlation(norm(cam1), norm(cam2), upsample_factor=10)
226	    return shift, error
227	
228	
229	def brain_mask(mean_gcamp, valid):
230	    """Assumed brain mask: Otsu threshold of the time-mean GCaMP image, largest component, filled."""
231	    img = mean_gcamp.copy()
[... 10 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bakker-2025/nvc.py",
 "old_string": "def camera_shift(images):\n    \"\"\"Integer translation of camera 2 (red) onto camera 1 (green + GCaMP), CorrectDichroic.m style.\n\n    Returns (shift, error): red_registered[x, y] = red[x - shift[0], y - shift[1]].\n    \"\"\"\n    def norm(a):\n        a = a / a.mean()\n        return (a - a.min()) / (a.max() - a.min())\n    cam1 = images[\"Green\"][\"first10\"] / images[\"Green\"][\"first10\"].mean() + \\\n        images[\"GCaMP\"][\"first10\"] / images[\"GCaMP\"][\"first10\"].mean()\n    cam2 = images[\"Red\"][\"first10\"]\n    shift, error, _ = phase_cross_correlation(norm(cam1), norm(cam2), upsample_factor=10)\n    return shift, error\n\n\ndef brain_mask(mean_gcamp, valid):\n    \"\"\"Assumed brain mask: Otsu threshold of the time-mean GCaMP image, largest component, filled.\"\"\"\n    img = mean_gcamp.copy()\n    t = threshold_otsu(img[valid])\n    m = (img > t) & valid\n    lab, n = ndimage.label(m)\n    sizes = ndimage.sum(m, lab, range(1, n + 1))\n    m = lab == (1 + int(np.argmax(sizes)))\n    return ndimage.binary_fill_holes(m) & valid",
 "new_string": "def _highpass_log(a, sigma=8):\n    a = np.log(a)\n    return a - ndimage.gaussian_filter(a, sigma)\n\n\ndef camera_shift(images, search=64):\n    \"\"\"Integer translation of camera 2 (red) onto camera 1 (green), from the means of the first 10\n    frames (CorrectDichroic.m registers these), on log images high-passed with a Gaussian of 8\n    pixels so that the vessels, not the illumination profiles, are matched: the translation with\n    the highest correlation over the central 256 x 256 pixels, within +-`search` pixels.\n\n    Returns (shift, correlation at the shift, correlation without a shift), with\n    red_registered[x, y] = red[x - shift[0], y - shift[1]].\n    \"\"\"\n    c1 = _highpass_log(images[\"Green\"][\"first10\"])\n    c2 = _highpass_log(images[\"Red\"][\"first10\"])\n    lo, hi = 128, 384\n    a = c1[lo:hi, lo:hi].ravel()\n    a = (a - a.mean()) / a.std()\n\n    def corr(dx, dy):\n        b = c2[lo - dx:hi - dx, lo - dy:hi - dy].ravel()\n        return float(np.dot(a, b - b.mean()) / (b.std() * a.size))\n    best = max((corr(dx, dy), dx, dy) for dx in range(-search, search + 1)\n               for dy in range(-search, search + 1))\n    return (best[1], best[2]), best[0], corr(0, 0)\n\n\ndef brain_mask(mean_gcamp, valid):\n    \"\"\"Assumed brain mask (main reading): Otsu threshold of the time-mean GCaMP image, largest\n    connected component, holes filled. It keeps the bright centre of the window.\"\"\"\n    m = (mean_gcamp > threshold_otsu(mean_gcamp[valid])) & valid\n    lab, n = ndimage.label(m)\n    sizes = ndimage.sum(m, lab, range(1, n + 1))\n    m = lab == (1 + int(np.argmax(sizes)))\n    return ndimage.binary_fill_holes(m) & valid\n\n\ndef brain_mask_expanded(mean_gcamp, valid, grow=20):\n    \"\"\"Variant: the main mask grown by `grow` pixels, within the Otsu threshold of the log image.\"\"\"\n    img = np.log(mean_gcamp)\n    wide = img > threshold_otsu(img[valid])\n    return ndimage.binary_dilation(brain_mask(mean_gcamp, valid), iterations=grow) & wide & valid"
}
```

```
The file entries/bakker-2025/nvc.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; sed -i 's/^from skimage.registration import phase_cross_correlation\n//' nvc.py; python - <<'EOF'
s=open('nvc.py').read(); s=s.replace("from skimage.registration import phase_cross_correlation\n",""); open('nvc.py','w').write(s)
EOF
. $TMPDIR/dev/bin/activate; PYTHONPATH=. python -c "
import pickle,nvc,time,os
mice,im,A=pickle.load(open(os.environ['TMPDIR']+'/p1.pkl','rb'))
t=time.time(); print(nvc.camera_shift(im), time.time()-t)"
```

```
((-6, -42), 0.6369182732298028, -0.004585354366906729) 4.695776700973511
```

**Agent**

Camera shift (-6, -42), r = 0.64, against r = 0.00 unshifted. Now writing the two processing passes.

**Agent calls Bash**

```bash
cd entries/bakker-2025; cat >> nvc.py <<'EOF'


# ----------------------------------------------------------------------------- the passes

def prepare(mouse):
    """Pass 1: mean images, camera shift, masks. Adds them to `mouse`."""
    images = mean_images(mouse)
    shift, r_shift, r_none = camera_shift(images)
    nx, ny, _ = mouse["GCaMP"]["shape"]
    valid = shift_valid((nx, ny), shift)
    mouse.update(images=images, shift=shift, shift_r=r_shift, shift_r_none=r_none, valid=valid,
                 mask=brain_mask(images["GCaMP"]["mean"], valid),
                 mask_wide=brain_mask_expanded(images["GCaMP"]["mean"], valid))
    return mouse


def frame_pass(mouse, A, strip_rows=None):
    """Pass 2: per frame brain means of GCaMP, HbO and HbR under both settings (outlier frames),
    and every SUBSAMPLE_STEP-th axis-0 line of the methods-setting signals inside the wide mask
    (for the axis-0 median of the pixel-outlier rule). `strip_rows` limits the pass to a subset."""
    nx, ny, nt = mouse["GCaMP"]["shape"]
    mask, wide = mouse["mask"], mouse["mask_wide"]
    sums = {(s, k): np.zeros(nt) for s in SETTINGS for k in ("gcamp", "hbo", "hbr")}
    lines = np.arange(0, nx, SUBSAMPLE_STEP)
    sub = {k: np.full((len(lines), ny, nt), np.nan, np.float16) for k in ("gcamp", "hbo", "hbr")}
    blocks = list(strips(nx, halo=2))
    if strip_rows is not None:
        blocks = [b for b in blocks if b[0] in strip_rows]
    for s, e, rs, re_ in blocks:
        if not wide[s:e].any():
            continue
        out = process_block(mouse, rs, re_, mouse["shift"], A, settings=tuple(SETTINGS))
        core = slice(s - rs, e - rs)
        for name in SETTINGS:
            for k in ("gcamp", "hbo", "hbr"):
                x = out[name][k][core]
                sums[(name, k)] += x[mask[s:e]].sum(axis=0, dtype=np.float64)
                if name == "methods":
                    for i, li in enumerate(lines):
                        if s <= li < e:
                            v = x[li - s].copy()
                            v[~wide[li]] = np.nan
                            sub[k][i] = v
        del out
    n = mask.sum()
    means = {key: v / n for key, v in sums.items()}
    outlier = {name: isoutlier_mean(means[(name, "gcamp")]) | isoutlier_mean(means[(name, "hbo")])
               | isoutlier_mean(means[(name, "hbr")]) for name in SETTINGS}
    med0 = {}
    for k in ("gcamp", "hbo", "hbr"):
        x = sub[k].astype(np.float32)
        med, mad = median_mad(x, axis=0)
        med0[k] = (med[0], mad[0])
        del x
    return {"brain_means": means, "outlier_frames": outlier, "axis0_median": med0}


def event_pass(mouse, A, frames, seeds, n_random=10, strip_rows=None):
    """Pass 3: outlier pixels, onsets, event-locked curves, counts and matches.

    `frames` is the result of `frame_pass`; `seeds` the random seeds for the random matches.
    Returns sums over the pixels of each mask, so that whole-brain means can be formed.
    """
    nx, ny, nt = mouse["GCaMP"]["shape"]
    mask, wide = mouse["mask"], mouse["mask_wide"]
    moving = mouse["movmask"][:nt] == 0
    nfft = scipy.fft.next_fast_len(nt + WINDOW)
    rngs = {sd: np.random.default_rng(sd) for sd in seeds}
    res = {"pixel_outlier_count": {k: np.zeros((nx, ny), np.int32) for k in ("gcamp", "hbo", "hbr")},
           "onset_count": {}, "curves": {}, "match": {}, "random_match": {}}
    blocks = list(strips(nx))
    if strip_rows is not None:
        blocks = [b for b in blocks if b[0] in strip_rows]
    for s, e, rs, re_ in blocks:
        if not wide[s:e].any():
            continue
        out = process_block(mouse, rs, re_, mouse["shift"], A, settings=tuple(SETTINGS), nofilt=True)
        w = wide[rs:re_]
        # outlier pixels, methods setting (MakeOutlierMask.m)
        ok = {}
        drop = moving | frames["outlier_frames"]["methods"]
        for k in ("gcamp", "hbo", "hbr"):
            x = out["methods"][k].copy()
            x[~w] = np.nan
            x[:, :, drop] = np.nan
            med1, mad1 = median_mad(x, axis=1)
            flag = np.abs(x - med1) > 3 * mad1
            med0, mad0 = frames["axis0_median"][k]
            flag += np.abs(x - med0[None]) > 3 * mad0[None]
            cnt = flag.sum(axis=2, dtype=np.int32)
            del x, flag
            res["pixel_outlier_count"][k][s:e] = cnt[s - rs:e - rs]
            ok[k] = cnt < PIXEL_OUTLIER_FRAMES
        all_ok = ok["gcamp"] & ok["hbo"] & ok["hbr"]
        core = slice(s - rs, e - rs)
        pix = {"mask": (mask[s:e] & all_ok[core]).ravel(), "wide": (wide[s:e] & all_ok[core]).ravel()}
        sel = pix["wide"]
        onsets = {}
        for name in SETTINGS:
            of = frames["outlier_frames"][name]
            keep = ~(moving | of)
            for k in ("gcamp", "hbo"):
                on = detect_onsets(out[name][k], w & ok[k], of)[core]
                on = on.reshape(-1, nt)[sel] & keep
                onsets[(name, k)] = on
                for m in ("mask", "wide"):
                    res["onset_count"].setdefault((name, k, m), []).append(on[pix[m][sel]].sum(axis=1))
        # curves
        def sig(name, k, masked_frames=None):
            x = out[name][k][core].reshape(-1, nt)[sel]
            if masked_frames is not None:
                x = x.copy()
                x[:, masked_frames] = np.nan
            return x
        sets = {
            "gcamp_locked": ("methods", onsets[("methods", "gcamp")],
                             {"gcamp": sig("methods", "gcamp", frames["outlier_frames"]["methods"]),
                              "hbo": sig("methods", "hbo"), "hbr": sig("methods", "hbr")}),
            "code_gcamp_locked": ("code", onsets[("code", "gcamp")],
                                  {"gcamp": sig("code", "gcamp", frames["outlier_frames"]["code"]),
                                   "hbo": sig("code", "hbo"), "hbr": sig("code", "hbr")}),
            "nofilt_gcamp_locked": ("nofilt", onsets[("methods", "gcamp")],
                                    {"gcamp": sig("nofilt", "gcamp"), "hbo": sig("nofilt", "hbo"),
                                     "hbr": sig("nofilt", "hbr")}),
            "hbo_locked": ("methods", onsets[("methods", "hbo")],
                           {"gcamp": sig("methods", "gcamp"), "hbo": sig("methods", "hbo"),
                            "hbr": sig("methods", "hbr")}),
        }
        for set_name, (_, on, sigs) in sets.items():
            for k, x in sigs.items():
                c = locked_curves(on, x, nfft)
                for m in ("mask", "wide"):
                    cm = c[pix[m][sel]]
                    acc = res["curves"].setdefault((set_name, k, m), [np.zeros(WINDOW), np.zeros(WINDOW)])
                    acc[0] += np.nansum(cm, axis=0)
                    acc[1] += np.isfinite(cm).sum(axis=0)
        del out, sets
        # matches, real and random
        for name in SETTINGS:
            g, h = onsets[(name, "gcamp")], onsets[(name, "hbo")]
            fg, fh = match_fractions(g, h)
            for m in ("mask", "wide"):
                for lab_, f in (("gcamp_followed", fg), ("hbo_preceded", fh)):
                    fm = f[pix[m][sel]]
                    acc = res["match"].setdefault((name, lab_, m), [0.0, 0])
                    acc[0] += np.nansum(fm)
                    acc[1] += int(np.isfinite(fm).sum())
            if name != "methods":
                continue
            for sd in seeds:
                for draw in range(n_random):
                    rg = random_onsets(g, rngs[sd])
                    rh = random_onsets(h, rngs[sd])
                    fg, _ = match_fractions(g, h, g_used=rg)
                    _, fh = match_fractions(g, h, h_used=rh)
                    for m in ("mask", "wide"):
                        for lab_, f in (("gcamp_followed", fg), ("hbo_preceded", fh)):
                            fm = f[pix[m][sel]]
                            acc = res["random_match"].setdefault((sd, draw, lab_, m), [0.0, 0])
                            acc[0] += np.nansum(fm)
                            acc[1] += int(np.isfinite(fm).sum())
        del onsets
    res["onset_count"] = {k: np.concatenate(v) for k, v in res["onset_count"].items()}
    res["curves"] = {k: v[0] / v[1] for k, v in res["curves"].items()}
    res["match"] = {k: v[0] / v[1] for k, v in res["match"].items()}
    res["random_match"] = {k: v[0] / v[1] for k, v in res["random_match"].items()}
    return res
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
i=s.index('def match_fractions('); j=s.index('# ----------------------------------------------------------------------------- parameters')
new='''def _cumsum0(on):
    c = np.zeros((on.shape[0], on.shape[1] + 1), np.int32)
    np.cumsum(on, axis=1, dtype=np.int32, out=c[:, 1:])
    return c


def _fractions(rows, cols, nt, other_cum, follow, n_pix, both):
    """Fraction per pixel of tested onsets (rows, cols; 0-based frames) that have an onset of the
    other signal in the 30 frames after (follow=True) or before (follow=False), the onset frame
    included. Onsets without a full 2 s window are not tested (NumberOfActivations.m)."""
    if follow:
        ok = cols + 1 + MATCH_FRAMES <= nt
        hit = other_cum[rows, np.minimum(cols + MATCH_FRAMES + 1, nt)] - other_cum[rows, cols] > 0
    else:
        ok = cols - MATCH_FRAMES >= 0
        hit = other_cum[rows, cols + 1] - other_cum[rows, np.maximum(cols - MATCH_FRAMES, 0)] > 0
    n = np.bincount(rows[ok], minlength=n_pix)
    m = np.bincount(rows[ok & hit], minlength=n_pix)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(both & (n > 0), m / n, np.nan)


def match_fractions(g_on, h_on):
    """NumberOfActivations.m: per pixel with both kinds of onset, the fraction of GCaMP onsets
    followed by an HbO onset, and of HbO onsets preceded by a GCaMP onset (NaN where undefined)."""
    nt = g_on.shape[1]
    both = g_on.any(axis=1) & h_on.any(axis=1)
    rg, cg_ = np.nonzero(g_on)
    rh, chh = np.nonzero(h_on)
    fg = _fractions(rg, cg_, nt, _cumsum0(h_on), True, g_on.shape[0], both)
    fh = _fractions(rh, chh, nt, _cumsum0(g_on), False, g_on.shape[0], both)
    return fg, fh


def random_times(on, rng):
    """NumberOfActivations.m type 'random': per pixel as many frames as it has onsets, drawn as
    round(rand * (N - 1)) + 1 (1-based), duplicates collapsing. Returns (rows, 0-based frames)."""
    nt = on.shape[1]
    rows = np.repeat(np.arange(on.shape[0]), on.sum(axis=1))
    cols = np.rint(rng.random(rows.size) * (nt - 1)).astype(np.int64)
    key = np.unique(rows.astype(np.int64) * nt + cols)
    return key // nt, key % nt


'''
s=s[:i]+new+s[j:]
old=s[s.index('            for sd in seeds:'):s.index('        del onsets')]
new2='''            both = g.any(axis=1) & h.any(axis=1)
            ch_, cg_ = _cumsum0(h), _cumsum0(g)
            for sd in seeds:
                for draw in range(n_random):
                    r_, c_ = random_times(g, rngs[sd])
                    fg = _fractions(r_, c_, nt, ch_, True, g.shape[0], both)
                    r_, c_ = random_times(h, rngs[sd])
                    fh = _fractions(r_, c_, nt, cg_, False, g.shape[0], both)
                    for m in ("mask", "wide"):
                        for lab_, f in (("gcamp_followed", fg), ("hbo_preceded", fh)):
                            fm = f[pix[m][sel]]
                            acc = res["random_match"].setdefault((sd, draw, lab_, m), [0.0, 0])
                            acc[0] += np.nansum(fm)
                            acc[1] += int(np.isfinite(fm).sum())
            del ch_, cg_
'''
s=s.replace(old,new2)
open('nvc.py','w').write(s)
EOF
grep -n "random_onsets" nvc.py
```

```
(Bash completed with no output)
```

**Agent**

Quick synthetic checks of the curve and match functions against direct loops:

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; PYTHONPATH=. python -c "
import numpy as np, nvc, scipy.fft
rng=np.random.default_rng(0); nt=1000; P=5
on=rng.random((P,nt))<0.02; sig=rng.normal(size=(P,nt)).astype(np.float32); sig[:,100:110]=np.nan
c=nvc.locked_curves(on,sig,scipy.fft.next_fast_len(nt+226))
for p in range(P):
  idx=[t for t in np.flatnonzero(on[p]) if t>=75 and t< nt-151]
  ref=np.nanmean(np.array([sig[p,t-75:t+151] for t in idx]),axis=0)
  assert np.allclose(ref,c[p],atol=1e-4,equal_nan=True), p
h=rng.random((P,nt))<0.01
fg,fh=nvc.match_fractions(on,h)
for p in range(P):
  m=n=0
  for t in np.flatnonzero(on[p]):
    if t+1+30>nt: continue
    n+=1; m+= h[p,t:t+31].any()
  m2=n2=0
  for t in np.flatnonzero(h[p]):
    if t+1-30<1: continue
    n2+=1; m2+= on[p,t-30:t+1].any()
  assert np.isclose(fg[p],m/n) and np.isclose(fh[p],m2/n2)
print('ok', fg, fh)
x=np.array([0,1,2,1,0,3,5,4,4,6,2.]); print(nvc._islocalmin(x))
"
```

```
ok [0.45833333 0.25       0.38888889 0.23529412 0.21052632] [0.66666667 0.54545455 0.46666667 0.58333333 0.5       ]
[False False False False  True False False  True  True False False]
```

**Agent**

Helpers agree with direct loops. Now timing one block of each pass on M32.

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; cat > $TMPDIR/t2.py <<'EOF'
import numpy as np, nvc, pickle, os, time, resource
mice,im,A=pickle.load(open(os.environ['TMPDIR']+'/p1.pkl','rb'))
m=mice['M32']; m['images']=im
sh,r,r0=nvc.camera_shift(im); nx,ny,nt=m['GCaMP']['shape']
valid=nvc.shift_valid((nx,ny),sh)
m.update(shift=sh,valid=valid,mask=nvc.brain_mask(im['GCaMP']['mean'],valid),mask_wide=nvc.brain_mask_expanded(im['GCaMP']['mean'],valid))
print('mask',m['mask'].sum(),m['mask_wide'].sum())
t=time.time(); fr=nvc.frame_pass(m,A,strip_rows=[240]); print('pass2 strip',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
t=time.time(); res=nvc.event_pass(m,A,fr,seeds=[1,2,3,4,5],strip_rows=[240]); print('pass3 strip',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:v.sum() for k,v in res['onset_count'].items()})
print(res['match']); print(list(res['random_match'].items())[:4])
pickle.dump((m,fr,res),open(os.environ['TMPDIR']+'/t2.pkl','wb'))
EOF
PYTHONPATH=. python $TMPDIR/t2.py
```

```
entries/bakker-2025/nvc.py:412: RuntimeWarning: All-NaN slice encountered
  med = np.nanmedian(x, axis=axis, keepdims=True)
entries/bakker-2025/nvc.py:413: RuntimeWarning: All-NaN slice encountered
  mad = 1.4826 * np.nanmedian(np.abs(x - med), axis=axis, keepdims=True)
entries/bakker-2025/nvc.py:432: RuntimeWarning: Mean of empty slice
  mu = np.nanmean(d, axis=2, keepdims=True)
/tmp/claude-1001/dev/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1998: RuntimeWarning: Degrees of freedom <= 0 for slice.
  var = nanvar(a, axis=axis, dtype=dtype, out=out, ddof=ddof,
entries/bakker-2025/nvc.py:736: RuntimeWarning: invalid value encountered in divide
  res["curves"] = {k: v[0] / v[1] for k, v in res["curves"].items()}
entries/bakker-2025/nvc.py:737: RuntimeWarning: invalid value encountered in scalar divide
  res["match"] = {k: v[0] / v[1] for k, v in res["match"].items()}
entries/bakker-2025/nvc.py:738: RuntimeWarning: invalid value encountered in scalar divide
  res["random_match"] = {k: v[0] / v[1] for k, v in res["random_match"].items()}
mask 82194 110091
pass2 strip 95.68331003189087 9.807836
pass3 strip 99.81300044059753 10.708476
{('methods', 'gcamp', 'mask'): np.int64(0), ('methods', 'gcamp', 'wide'): np.int64(0), ('methods', 'hbo', 'mask'): np.int64(0), ('methods', 'hbo', 'wide'): np.int64(0), ('code', 'gcamp', 'mask'): np.int64(0), ('code', 'gcamp', 'wide'): np.int64(0), ('code', 'hbo', 'mask'): np.int64(0), ('code', 'hbo', 'wide'): np.int64(0)}
{('methods', 'gcamp_followed', 'mask'): np.float64(nan), ('methods', 'hbo_preceded', 'mask'): np.float64(nan), ('methods', 'gcamp_followed', 'wide'): np.float64(nan), ('methods', 'hbo_preceded', 'wide'): np.float64(nan), ('code', 'gcamp_followed', 'mask'): np.float64(nan), ('code', 'hbo_preceded', 'mask'): np.float64(nan), ('code', 'gcamp_followed', 'wide'): np.float64(nan), ('code', 'hbo_preceded', 'wide'): np.float64(nan)}
[((1, 0, 'gcamp_followed', 'mask'), np.float64(nan)), ((1, 0, 'hbo_preceded', 'mas
[... 1 more lines not kept]
```

**Agent**

One block takes ~96 s in each pass and peaks at 10.7 GB, and it found zero onsets. Profiling and debugging before going further.

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; cat > $TMPDIR/t3.py <<'EOF'
import numpy as np, nvc, pickle, os, time, cProfile, pstats, warnings
warnings.filterwarnings('ignore')
m,fr,res=pickle.load(open(os.environ['TMPDIR']+'/t2.pkl','rb'))
A=nvc.epsilon_pathlength()
print({k:v.sum() for k,v in fr['outlier_frames'].items()}, {k:np.isnan(v).sum() for k,v in fr['brain_means'].items()})
s,e,rs,re_=240,264,236,268
t=time.time(); out=nvc.process_block(m,rs,re_,m['shift'],A,settings=('methods',)); print('process',time.time()-t)
x=out['methods']['gcamp']; print('gcamp',np.nanmin(x),np.nanmax(x),np.isnan(x).sum(), x[10,250,:5])
w=m['mask_wide'][rs:re_]; print('wide px',w.sum())
of=fr['outlier_frames']['methods']
on=nvc.detect_onsets(x,w,of); print('onsets',on.sum())
cProfile.run("nvc.process_block(m,rs,re_,m['shift'],A,settings=tuple(nvc.SETTINGS),nofilt=True)",os.environ['TMPDIR']+'/prof')
pstats.Stats(os.environ['TMPDIR']+'/prof').sort_stats('cumtime').print_stats(12)
EOF
PYTHONPATH=. python $TMPDIR/t3.py 2>&1 | tail -45
```

```
{'methods': np.int64(301), 'code': np.int64(449)} {('methods', 'gcamp'): np.int64(0), ('methods', 'hbo'): np.int64(0), ('methods', 'hbr'): np.int64(0), ('code', 'gcamp'): np.int64(0), ('code', 'hbo'): np.int64(0), ('code', 'hbr'): np.int64(0)}
process 31.313050985336304
gcamp 0.82210046 1.2043228 0 [0.996188   0.99536824 0.99966353 1.0077542  1.0140103 ]
wide px 9302
onsets 1027915
Wed Dec  9 16:30:28 2026    /tmp/claude-1001/prof

         9431543 function calls (7218239 primitive calls) in 54.773 seconds

   Ordered by: cumulative time
   List reduced from 703 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000   54.775   54.775 {built-in method builtins.exec}
        1    0.031    0.031   54.774   54.774 <string>:1(<module>)
        1    0.122    0.122   54.744   54.744 entries/bakker-2025/nvc.py:386(process_block)
       36    0.000    0.000   36.557    1.015 /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py:1059(join)
       36    0.001    0.000   36.557    1.015 {method 'join' of '_thread._ThreadHandle' objects}
       12    0.140    0.012   28.395    2.366 entries/bakker-2025/nvc.py:334(lowpass)
       12    0.013    0.001   27.033    2.253 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/signal/_signaltools.py:5091(sosfiltfilt)
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; cat > $TMPDIR/t4.py <<'EOF'
import numpy as np, nvc, pickle, os, warnings
warnings.filterwarnings('ignore')
m,fr,res=pickle.load(open(os.environ['TMPDIR']+'/t2.pkl','rb'))
print({k:(np.percentile(v,[0,50,90,99,100]), (v>0).sum()) for k,v in res['pixel_outlier_count'].items()})
med0,mad0=fr['axis0_median']['gcamp']; print(med0.shape, np.isnan(med0).mean(), np.nanmedian(mad0))
EOF
PYTHONPATH=. python $TMPDIR/t4.py
```

```
{'gcamp': (array([   0.,    0.,    0., 2402., 8297.]), np.int64(7002)), 'hbo': (array([   0.,    0.,    0., 2405., 8297.]), np.int64(7002)), 'hbr': (array([   0.,    0.,    0., 2521., 8297.]), np.int64(7002))}
(512, 9007) 0.400390625 0.002895703
```

**Agent calls Read**

```json
{
 "file_path": "entries/bakker-2025/nvc.py",
 "offset": 325,
 "limit": 100
}
```

```
325	    return A
326	
327	
328	# ----------------------------------------------------------------------------- processing
329	
330	def _sos(cut):
331	    return signal.butter(4, cut, btype="low", fs=FS, output="sos")
332	
333	
334	def lowpass(x, cut):
335	    return signal.sosfiltfilt(_sos(cut), x, axis=-1).astype(np.float32)
336	
337	
338	def hemo_correct(F, G, R):
339	    """umIT HemoCorrection with red and green, no temporal filter. Arrays (rows, 512, T)."""
340	    def prep(x):
341	        x = ndimage.gaussian_filter(x, sigma=(1, 1, 0), mode="reflect", truncate=2.0)
342	        m = x.mean(axis=2, keepdims=True)
343	        return (x - m) / m
344	    g, r = prep(G), prep(R)
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
i=s.index('# ----------------------------------------------------------------------------- processing')
j=s.index('# ----------------------------------------------------------------------------- events')
new='''# ----------------------------------------------------------------------------- processing

THREADS = 4   # the runner's CPUs; filtering and the regression release the GIL


def _sos(cut):
    return signal.butter(4, cut, btype="low", fs=FS, output="sos")


def _chunked(fn, x, chunk=1024):
    """Apply `fn` to (pixels, T) chunks of x (..., T) in threads; float32 output of x's shape."""
    x2 = x.reshape(-1, x.shape[-1])
    out = np.empty(x2.shape, np.float32)

    def run(a):
        out[a:a + chunk] = fn(x2[a:a + chunk])
    with ThreadPoolExecutor(THREADS) as ex:
        list(ex.map(run, range(0, x2.shape[0], chunk)))
    return out.reshape(x.shape)


def lowpass(x, cut):
    """Zero-phase Butterworth low pass of order 4 (umIT: fdesign.lowpass('N,F3dB', 4, ...) and
    filtfilt), along time."""
    sos = _sos(cut)
    return _chunked(lambda c: signal.sosfiltfilt(sos, c, axis=-1), x)


def hemo_correct(F, G, R):
    """umIT HemoCorrection with red and green, no temporal filter. Arrays (rows, 512, T)."""
    def prep(x):
        x = ndimage.gaussian_filter(x, sigma=(1, 1, 0), mode="reflect", truncate=2.0)
        m = x.mean(axis=2, keepdims=True)
        x -= m
        x /= m
        return x
    g, r = prep(G), prep(R)
    mF = F.mean(axis=2, keepdims=True)
    nt = F.shape[2]
    trend = np.linspace(0, 1, nt, dtype=np.float32)
    f2 = ((F - mF) / mF).reshape(-1, nt)
    g2, r2 = g.reshape(-1, nt), r.reshape(-1, nt)
    out = np.empty_like(f2)

    def run(a):
        b = slice(a, a + 512)
        n = f2[b].shape[0]
        X = np.stack([np.ones((n, nt), np.float32), np.broadcast_to(trend, (n, nt)), r2[b], g2[b]], axis=1)
        XtX = np.matmul(X, X.transpose(0, 2, 1)).astype(np.float64)
        Xty = np.matmul(X, f2[b][..., None]).astype(np.float64)
        beta = np.linalg.solve(XtX, Xty).astype(np.float32)
        out[b] = f2[b] - np.matmul(beta.transpose(0, 2, 1), X)[:, 0]
    with ThreadPoolExecutor(THREADS) as ex:
        list(ex.map(run, range(0, f2.shape[0], 512)))
    return (out.reshape(F.shape) * mF + mF).astype(np.float32)


def beer_lambert(od_red, od_green, A):
    """HbO, HbR (uM) from the optical densities, pinv of epsilon-pathlength (HemoCompute.m)."""
    Ainv = np.linalg.pinv(A)
    hbo = (Ainv[0, 0] * od_red + Ainv[0, 1] * od_green) * 1e6
    hbr = (Ainv[1, 0] * od_red + Ainv[1, 1] * od_green) * 1e6
    return hbo.astype(np.float32), hbr.astype(np.float32)


class Block:
    """The raw channels of a block of rows and the signals derived from them.

    `base()` gives the corrected fluorescence and the 3 Hz (GCaMP) and 1 Hz (green, red) low
    passes, shared by both settings; `setting(name)` the GCaMP dF/F, HbO and HbR of a setting;
    `nofilt()` the unfiltered ones.
    """

    def __init__(self, F, G, R):
        self.Fc = hemo_correct(F, G, R)
        del F
        self.G, self.R = G, R
        self.lpF = lowpass(self.Fc, HIGH_GCAMP)
        self.lpG = lowpass(G, HIGH_HEMO)
        self.lpR = lowpass(R, HIGH_HEMO)

    def setting(self, name):
        p = SETTINGS[name]
        gcamp = self.lpF / lowpass(self.Fc, p["low_gcamp"])

        def od(x):
            tmp = lowpass(x, p["low_hemo"])
            np.maximum(tmp, x.min(), out=tmp)   # HemoCompute.m: tmp(tmp < min(Red(:))) = min(Red(:))
            return -np.log(x / tmp)
        hbo, hbr = beer_lambert(od(self.lpR), od(self.lpG), A=self.A)
        return {"gcamp": gcamp.astype(np.float32), "hbo": hbo, "hbr": hbr}

    def nofilt(self):
        gcamp = self.Fc / self.Fc.mean(axis=2, keepdims=True)
        od_r = -np.log(self.R / self.R.mean(axis=2, keepdims=True))
        od_g = -np.log(self.G / self.G.mean(axis=2, keepdims=True))
        hbo, hbr = beer_lambert(od_r, od_g, A=self.A)
        return {"gcamp": gcamp.astype(np.float32), "hbo": hbo, "hbr": hbr}


def read_block(mouse, s, e):
    F = read_rows(mouse["GCaMP"], s, e)
    G = read_rows(mouse["Green"], s, e)
    R = read_red(mouse["Red"], s, e, mouse["shift"])
    return F, G, R


def prefetched(mouse, blocks):
    """Yield (block, raw channels), reading the next block while the current one is processed."""
    with ThreadPoolExecutor(1) as ex:
        fut = None
        for k, b in enumerate(blocks):
            raw = fut.result() if fut is not None else read_block(mouse, b[2], b[3])
            fut = ex.submit(read_block, mouse, blocks[k + 1][2], blocks[k + 1][3]) if k + 1 < len(blocks) else None
            yield b, raw
            del raw


# ----------------------------------------------------------------------------- outliers

def isoutlier_mean(x, nsd=OUTLIER_SD):
    return np.abs(x - np.nanmean(x)) > nsd * np.nanstd(x, ddof=1)


def median_mad(x, axis):
    """Median and scaled MAD (MATLAB isoutlier 'median'), ignoring NaN."""
    med = bn.nanmedian(x, axis=axis)
    med = np.expand_dims(med, axis)
    mad = 1.4826 * np.expand_dims(bn.nanmedian(np.abs(x - med), axis=axis), axis)
    return med, mad


'''
s=s[:i]+new+s[j:]
s=s.replace("import h5py\n","import bottleneck as bn\nimport h5py\n")
open('nvc.py','w').write(s)
EOF
grep -n "process_block\|hemo_compute\|normalise" nvc.py
```

```
31:  3 Hz, normalised by its own low pass at 0.08 Hz). The code calls NormalisationFiltering with
35:- HbO and HbR (paper, Methods, "Hemodynamic calculations": low pass 1 Hz, normalised by a low
38:  the file's device says). HemoCompute normalises by a 1/120 Hz low pass in place of 0.08 Hz; the
645:        out = process_block(mouse, rs, re_, mouse["shift"], A, settings=tuple(SETTINGS))
690:        out = process_block(mouse, rs, re_, mouse["shift"], A, settings=tuple(SETTINGS), nofilt=True)
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
s=s.replace('''    def __init__(self, F, G, R):
        self.Fc = hemo_correct(F, G, R)''','''    def __init__(self, F, G, R, A):
        self.A = A
        self.Fc = hemo_correct(F, G, R)''')
i=s.index('def frame_pass(')
new='''def frame_pass(mouse, A, lines=None):
    """Pass 2, on every SUBSAMPLE_STEP-th axis-0 line inside the wide mask (each read with 2 rows
    on either side for the spatial smoothing): per frame the mean over those lines' brain pixels
    of GCaMP, HbO and HbR under both settings (for the outlier frames), and the methods-setting
    signals of the lines (for the axis-0 median of the pixel-outlier rule)."""
    nx, ny, nt = mouse["GCaMP"]["shape"]
    mask, wide = mouse["mask"], mouse["mask_wide"]
    if lines is None:
        lines = [l for l in range(SUBSAMPLE_STEP // 2, nx, SUBSAMPLE_STEP) if wide[l].any()]
    sums = {(s, k): np.zeros(nt) for s in SETTINGS for k in ("gcamp", "hbo", "hbr")}
    count = 0
    sub = {k: np.full((len(lines), ny, nt), np.nan, np.float32) for k in ("gcamp", "hbo", "hbr")}
    blocks = [(l, l + 1, max(0, l - 2), min(nx, l + 3)) for l in lines]
    for i, ((l, _, rs, re_), raw) in enumerate(prefetched(mouse, blocks)):
        blk = Block(*raw, A)
        del raw
        count += mask[l].sum()
        for name in SETTINGS:
            sig = blk.setting(name)
            for k in ("gcamp", "hbo", "hbr"):
                x = sig[k][l - rs]
                sums[(name, k)] += x[mask[l]].sum(axis=0, dtype=np.float64)
                if name == "methods":
                    v = x.copy()
                    v[~wide[l]] = np.nan
                    sub[k][i] = v
        del blk, sig
    means = {key: v / count for key, v in sums.items()}
    outlier = {name: isoutlier_mean(means[(name, "gcamp")]) | isoutlier_mean(means[(name, "hbo")])
               | isoutlier_mean(means[(name, "hbr")]) for name in SETTINGS}
    return {"lines": lines, "pixels": int(count), "brain_means": means, "outlier_frames": outlier,
            "line_signals": sub}


def axis0_median(frames, moving):
    """Median and scaled MAD over the sampled lines, per axis-1 position and frame, with moved
    and outlier frames left out (they are not counted)."""
    out = {}
    for k, x in frames["line_signals"].items():
        out[k] = median_mad(x, axis=0)
        out[k] = (out[k][0][0], out[k][1][0])
    return out


def event_pass(mouse, A, frames, seeds, n_random=10, strip_rows=None):
    """Pass 3: outlier pixels, onsets, event-locked curves, counts and matches.

    `frames` is the result of `frame_pass`; `seeds` the random seeds for the random matches.
    Returns sums over the pixels of each mask, so that whole-brain means can be formed, and the
    per-pixel maps of outlier counts and onsets.
    """
    nx, ny, nt = mouse["GCaMP"]["shape"]
    mask, wide = mouse["mask"], mouse["mask_wide"]
    moving = mouse["movmask"][:nt] == 0
    med0 = axis0_median(frames, moving)
    nfft = scipy.fft.next_fast_len(nt + WINDOW)
    rngs = {sd: np.random.default_rng(sd) for sd in seeds}
    res = {"pixel_outlier_count": {k: np.zeros((nx, ny), np.int32) for k in ("gcamp", "hbo", "hbr")},
           "onset_map": {}, "curves": {}, "match": {}, "random_match": {}, "pixels_kept": {}}
    for name in SETTINGS:
        for k in ("gcamp", "hbo"):
            res["onset_map"][(name, k)] = np.zeros((nx, ny), np.int32)
    blocks = [b for b in strips(nx) if wide[b[0]:b[1]].any()]
    if strip_rows is not None:
        blocks = [b for b in blocks if b[0] in strip_rows]

    def add_curves(set_name, on, sigs, pix, sel):
        for k, x in sigs.items():
            c = locked_curves(on, x, nfft)
            for m in ("mask", "wide"):
                cm = c[pix[m][sel]]
                acc = res["curves"].setdefault((set_name, k, m), [np.zeros(WINDOW), np.zeros(WINDOW)])
                acc[0] += np.nansum(cm, axis=0)
                acc[1] += np.isfinite(cm).sum(axis=0)

    def add_match(key, f, pix, sel, store):
        for m in ("mask", "wide"):
            fm = f[pix[m][sel]]
            acc = store.setdefault(key + (m,), [0.0, 0])
            acc[0] += np.nansum(fm)
            acc[1] += int(np.isfinite(fm).sum())

    for (s, e, rs, re_), raw in prefetched(mouse, blocks):
        blk = Block(*raw, A)
        del raw
        w = wide[rs:re_]
        core = slice(s - rs, e - rs)
        flat = lambda x: x[core].reshape(-1, nt)[sel]
        onsets = {}
        for name in ("methods", "code", "nofilt"):
            sig = blk.nofilt() if name == "nofilt" else blk.setting(name)
            if name == "methods":
                # outlier pixels (MakeOutlierMask.m), with moved and outlier frames left out
                drop = moving | frames["outlier_frames"]["methods"]
                ok = {}
                for k in ("gcamp", "hbo", "hbr"):
                    x = sig[k].copy()
                    x[~w] = np.nan
                    x[:, :, drop] = np.nan
                    m1, d1 = median_mad(x, axis=1)
                    flag = np.abs(x - m1) > 3 * d1
                    m0, d0 = med0[k]
                    flag |= np.abs(x - m0[None]) > 3 * d0[None]
                    cnt = flag.sum(axis=2, dtype=np.int32)
                    del x, flag, m1, d1
                    res["pixel_outlier_count"][k][s:e] = cnt[core]
                    ok[k] = cnt < PIXEL_OUTLIER_FRAMES
                all_ok = ok["gcamp"] & ok["hbo"] & ok["hbr"]
                pix = {"mask": (mask[s:e] & all_ok[core]).ravel(), "wide": (wide[s:e] & all_ok[core]).ravel()}
                sel = pix["wide"]
                for m in ("mask", "wide"):
                    res["pixels_kept"][m] = res["pixels_kept"].get(m, 0) + int(pix[m].sum())
            if name in SETTINGS:
                of = frames["outlier_frames"][name]
                keep = ~(moving | of)
                for k in ("gcamp", "hbo"):
                    on = detect_onsets(sig[k], w & ok[k], of)[core]
                    on = on.reshape(-1, nt)[sel] & keep
                    onsets[(name, k)] = on
                    tmp = np.zeros(pix["wide"].size, np.int32)
                    tmp[sel] = on.sum(axis=1)
                    res["onset_map"][(name, k)][s:e] = tmp.reshape(e - s, ny)
            if name == "methods":
                add_curves("gcamp_locked", onsets[("methods", "gcamp")],
                           {"gcamp": _nan_frames(flat(sig["gcamp"]), frames["outlier_frames"]["methods"]),
                            "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
                add_curves("hbo_locked", onsets[("methods", "hbo")],
                           {"gcamp": flat(sig["gcamp"]), "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
            elif name == "code":
                add_curves("code_gcamp_locked", onsets[("code", "gcamp")],
                           {"gcamp": _nan_frames(flat(sig["gcamp"]), frames["outlier_frames"]["code"]),
                            "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
            else:
                add_curves("nofilt_gcamp_locked", onsets[("methods", "gcamp")],
                           {"gcamp": flat(sig["gcamp"]), "hbo": flat(sig["hbo"]), "hbr": flat(sig["hbr"])}, pix, sel)
            del sig
        del blk
        # matches, real and random (NumberOfActivations.m)
        for name in SETTINGS:
            g, h = onsets[(name, "gcamp")], onsets[(name, "hbo")]
            fg, fh = match_fractions(g, h)
            add_match((name, "gcamp_followed"), fg, pix, sel, res["match"])
            add_match((name, "hbo_preceded"), fh, pix, sel, res["match"])
            if name != "methods":
                continue
            both = g.any(axis=1) & h.any(axis=1)
            ch_, cg_ = _cumsum0(h), _cumsum0(g)
            for sd in seeds:
                for draw in range(n_random):
                    r_, c_ = random_times(g, rngs[sd])
                    fg = _fractions(r_, c_, nt, ch_, True, g.shape[0], both)
                    r_, c_ = random_times(h, rngs[sd])
                    fh = _fractions(r_, c_, nt, cg_, False, g.shape[0], both)
                    add_match((sd, draw, "gcamp_followed"), fg, pix, sel, res["random_match"])
                    add_match((sd, draw, "hbo_preceded"), fh, pix, sel, res["random_match"])
            del ch_, cg_
        del onsets
    res["curves"] = {k: v[0] / v[1] for k, v in res["curves"].items()}
    res["match"] = {k: v[0] / v[1] for k, v in res["match"].items()}
    res["random_match"] = {k: v[0] / v[1] for k, v in res["random_match"].items()}
    return res


def _nan_frames(x, frames_mask):
    x = x.copy()
    x[:, frames_mask] = np.nan
    return x
'''
s=s[:i]+new
open('nvc.py','w').write(s)
EOF
grep -n "SUBSAMPLE_STEP = \|STRIP = \|^def prepare" nvc.py
```

```
120:SUBSAMPLE_STEP = 8        # estimate of the axis-0 median for pixel outliers (see docstring)
121:STRIP = 24                # rows of axis 0 per block; a standard choice for memory
619:def prepare(mouse):
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; sed -i 's/^SUBSAMPLE_STEP = 8 .*/SUBSAMPLE_STEP = 16       # lines for the outlier frames and the axis-0 median (see docstring)/' nvc.py; . $TMPDIR/dev/bin/activate; uv pip install -q bottleneck; cat > $TMPDIR/t5.py <<'EOF'
import numpy as np, nvc, pickle, os, time, resource, warnings
warnings.filterwarnings('ignore')
mice,im,A=pickle.load(open(os.environ['TMPDIR']+'/p1.pkl','rb'))
m=mice['M32']; m['images']=im
sh,r,r0=nvc.camera_shift(im); nx,ny,nt=m['GCaMP']['shape']
valid=nvc.shift_valid((nx,ny),sh)
m.update(shift=sh,valid=valid,mask=nvc.brain_mask(im['GCaMP']['mean'],valid),mask_wide=nvc.brain_mask_expanded(im['GCaMP']['mean'],valid))
t=time.time(); fr=nvc.frame_pass(m,A); print('pass2',len(fr['lines']),time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:v.sum() for k,v in fr['outlier_frames'].items()})
t=time.time(); res=nvc.event_pass(m,A,fr,seeds=[1,2,3,4,5],strip_rows=[240,264]); print('pass3 2 strips',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:v.sum() for k,v in res['onset_map'].items()}, res['pixels_kept'])
print(res['match']); print(list(res['random_match'].items())[:4])
pickle.dump((m,fr,res),open(os.environ['TMPDIR']+'/t5.pkl','wb'))
EOF
PYTHONPATH=. python $TMPDIR/t5.py
```

```
pass2 27 83.83453464508057 3.832272
{'methods': np.int64(144), 'code': np.int64(338)}
pass3 2 strips 157.6586949825287 13.089872
{('methods', 'gcamp'): np.int64(1176963), ('methods', 'hbo'): np.int64(321322), ('code', 'gcamp'): np.int64(1521940), ('code', 'hbo'): np.int64(174447)} {'mask': 9849, 'wide': 12203}
{('methods', 'gcamp_followed', 'mask'): np.float64(0.17687901164168732), ('methods', 'gcamp_followed', 'wide'): np.float64(0.1611434524953588), ('methods', 'hbo_preceded', 'mask'): np.float64(0.5067544563891944), ('methods', 'hbo_preceded', 'wide'): np.float64(0.48128067372212074), ('code', 'gcamp_followed', 'mask'): np.float64(0.09018008184440365), ('code', 'gcamp_followed', 'wide'): np.float64(0.08040554143170199), ('code', 'hbo_preceded', 'mask'): np.float64(0.6050915361169482), ('code', 'hbo_preceded', 'wide'): np.float64(0.5736403007327083)}
[((1, 0, 'gcamp_followed', 'mask'), np.float64(0.08478096472471844)), ((1, 0, 'gcamp_followed', 'wide'), np.float64(0.08087951918570228)), ((1, 0, 'hbo_preceded', 'mask'), np.float64(0.2817216919499858)), ((1, 0, 'hbo_preceded', 'wide'), np.float64(0.2790293460379011))]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; cat > $TMPDIR/t6.py <<'EOF'
import numpy as np, nvc, pickle, os, time, cProfile, pstats, warnings
warnings.filterwarnings('ignore')
m,fr,res=pickle.load(open(os.environ['TMPDIR']+'/t5.pkl','rb'))
A=nvc.epsilon_pathlength()
cProfile.run("nvc.event_pass(m,A,fr,seeds=[1,2,3,4,5],strip_rows=[288])",os.environ['TMPDIR']+'/prof2')
pstats.Stats(os.environ['TMPDIR']+'/prof2').sort_stats('tottime').print_stats(22)
EOF
PYTHONPATH=. python $TMPDIR/t6.py 2>&1 | grep -A40 "tottime" | cut -c1-150; date -u
```

```
ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       16   18.708    1.169   18.708    1.169 {built-in method scipy.ndimage._nd_image.binary_erosion}
       12    9.921    0.827    9.921    0.827 {built-in method bottleneck.reduce.nanmedian}
      100    5.986    0.060    5.986    0.060 {built-in method numpy._core._multiarray_umath._unique_hash}
   288/31    4.286    0.015    3.505    0.113 /tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/signal/_signaltools.py:4970(sosfilt)
251567/556    3.978    0.000   12.904    0.023 {method 'read' of '_ssl._SSLSocket' objects}
      108    3.857    0.036    3.858    0.036 {built-in method scipy.fft._duccfft.pyduccfft.r2c}
     2607    3.023    0.001    3.023    0.001 {method 'reduce' of 'numpy.ufunc' objects}
       72    2.590    0.036    2.590    0.036 {built-in method scipy.fft._duccfft.pyduccfft.c2r}
        4    2.551    0.638    2.551    0.638 {built-in method scipy.ndimage._nd_image.correlate1d}
        3    2.380    0.793    2.906    0.969 entries/bakker-2025/nvc.py:386(beer_lambert)
       12    2.099    0.175   10.318    0.860 entries/bakker-2025/nvc.py:488(locked_curves)
      104    1.833    0.018    1.835    0.018 entries/bakker-2025/nvc.py:525(_fractions)
        4    1.804    0.451    4.999    1.250 entries/bakker-2025/nvc.py:415(od)
3548/2033    1.624    0.000    2.069    0.001 {built-in method numpy.array}
     1320    1.569    0.001    1.569    0.001 {method 'astype' of 'numpy.ndarray' objects}
        1    1.307    1.307   86.728   86.728 entries/bakker-2025/nvc.py:675(event_pass)
172992/679    1.214    0.000   12.927    0.019 {method 'read' of '_io.BufferedReader' objects}
173088/682    0.916    0.000   30.494    0.045 /tmp/claude-1001/dev/lib/python3.13/site-packages/urllib3/response.py:1031(_raw_read)
        4    0.907    0.227   22.828    5.707 entries/bakker-2025/nvc.py:467(detect_onsets)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
# morphology
old=s[s.index('STRUCT = np.ones((3, 3, 1), bool)'):s.index('def detect_onsets(')]
new='''def _shift_or(a, axis, fill):
    """3-wide OR (dilation) or AND (erosion, fill=True) along `axis`, by shifted copies."""
    out = a.copy()
    op = np.logical_and if fill else np.logical_or
    lo = [slice(None)] * a.ndim
    hi = [slice(None)] * a.ndim
    lo[axis], hi[axis] = slice(0, -1), slice(1, None)
    op(out[tuple(lo)], a[tuple(hi)], out=out[tuple(lo)])
    op(out[tuple(hi)], a[tuple(lo)], out=out[tuple(hi)])
    if fill:   # MATLAB pads erosion with 1: the edge keeps its own value against the outside
        pass
    return out


def dilate3(a):
    return _shift_or(_shift_or(a, 0, False), 1, False)


def erode3(a):
    return _shift_or(_shift_or(a, 0, True), 1, True)


def close_open(a):
    """bwmorph(bwmorph(a, 'close', inf), 'open', inf) on each frame of (rows, cols, T): closing
    and opening are idempotent, so one 3 x 3 closing and one 3 x 3 opening."""
    a = erode3(dilate3(a))
    return dilate3(erode3(a))


'''
s=s.replace(old,new)
s=s.replace('''    above = ndimage.binary_closing(above, structure=STRUCT)
    above = ndimage.binary_opening(above, structure=STRUCT)
''','''    above = close_open(above)
''')
# threaded median
old=s[s.index('def median_mad(x, axis):'):s.index('# ----------------------------------------------------------------------------- events')]
new='''def median_mad(x, axis):
    """Median and scaled MAD (MATLAB isoutlier 'median'), ignoring NaN; keeps the reduced axis."""
    def one(a):
        med = np.expand_dims(bn.nanmedian(a, axis=axis - 1 if axis > 0 else 0), axis - 1 if axis > 0 else 0)
        mad = 1.4826 * np.expand_dims(bn.nanmedian(np.abs(a - med), axis=axis - 1 if axis > 0 else 0),
                                      axis - 1 if axis > 0 else 0)
        return med, mad
    if axis == 0:
        med = np.expand_dims(bn.nanmedian(x, axis=0), 0)
        return med, 1.4826 * np.expand_dims(bn.nanmedian(np.abs(x - med), axis=0), 0)
    with ThreadPoolExecutor(THREADS) as ex:
        parts = list(ex.map(one, list(x)))
    return np.stack([p[0] for p in parts]), np.stack([p[1] for p in parts])


'''
s=s.replace(old,new)
# random dedupe
s=s.replace('''    key = np.unique(rows.astype(np.int64) * nt + cols)
    return key // nt, key % nt''','''    hit = np.zeros(on.shape[0] * nt, bool)
    hit[rows.astype(np.int64) * nt + cols] = True
    key = np.flatnonzero(hit)
    return key // nt, key % nt''')
s=s.replace("STRIP = 24                # rows","STRIP = 16                # rows")
open('nvc.py','w').write(s)
EOF
grep -n "_shift_or\|if fill" nvc.py | head
```

```
471:def _shift_or(a, axis, fill):
474:    op = np.logical_and if fill else np.logical_or
480:    if fill:   # MATLAB pads erosion with 1: the edge keeps its own value against the outside
486:    return _shift_or(_shift_or(a, 0, False), 1, False)
490:    return _shift_or(_shift_or(a, 0, True), 1, True)
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
s=s.replace('''    if fill:   # MATLAB pads erosion with 1: the edge keeps its own value against the outside
        pass
    return out''','''    return out   # at the array edge each pixel keeps its own value (MATLAB pads erosion with 1)''')
s=s.replace('''def median_mad(x, axis):
    """Median and scaled MAD (MATLAB isoutlier 'median'), ignoring NaN; keeps the reduced axis."""
    def one(a):
        med = np.expand_dims(bn.nanmedian(a, axis=axis - 1 if axis > 0 else 0), axis - 1 if axis > 0 else 0)
        mad = 1.4826 * np.expand_dims(bn.nanmedian(np.abs(a - med), axis=axis - 1 if axis > 0 else 0),
                                      axis - 1 if axis > 0 else 0)
        return med, mad
    if axis == 0:
        med = np.expand_dims(bn.nanmedian(x, axis=0), 0)
        return med, 1.4826 * np.expand_dims(bn.nanmedian(np.abs(x - med), axis=0), 0)
    with ThreadPoolExecutor(THREADS) as ex:
        parts = list(ex.map(one, list(x)))
    return np.stack([p[0] for p in parts]), np.stack([p[1] for p in parts])''','''def _median_mad0(a):
    med = bn.nanmedian(a, axis=0)[None]
    return med, 1.4826 * bn.nanmedian(np.abs(a - med), axis=0)[None]


def median_mad(x, axis):
    """Median and scaled MAD (MATLAB isoutlier 'median') along axis 0 or 1 of (rows, cols, T),
    ignoring NaN; the reduced axis is kept with length 1."""
    if axis == 0:
        return _median_mad0(x)
    with ThreadPoolExecutor(THREADS) as ex:
        parts = list(ex.map(_median_mad0, list(x)))
    return np.stack([p[0] for p in parts]), np.stack([p[1] for p in parts])''')
# column crop
s=s.replace('''def read_block(mouse, s, e):
    F = read_rows(mouse["GCaMP"], s, e)
    G = read_rows(mouse["Green"], s, e)
    R = read_red(mouse["Red"], s, e, mouse["shift"])
    return F, G, R''','''def read_block(mouse, s, e):
    """Rows s..e-1 of the three channels, red shifted, cropped to the brain's columns."""
    c = slice(*mouse["cols"])
    F = np.ascontiguousarray(read_rows(mouse["GCaMP"], s, e)[:, c])
    G = np.ascontiguousarray(read_rows(mouse["Green"], s, e)[:, c])
    R = np.ascontiguousarray(read_red(mouse["Red"], s, e, mouse["shift"])[:, c])
    return F, G, R''')
s=s.replace('''    mouse.update(images=images, shift=shift, shift_r=r_shift, shift_r_none=r_none, valid=valid,
                 mask=brain_mask(images["GCaMP"]["mean"], valid),
                 mask_wide=brain_mask_expanded(images["GCaMP"]["mean"], valid))
    return mouse''','''    mouse.update(images=images, shift=shift, shift_r=r_shift, shift_r_none=r_none, valid=valid,
                 mask=brain_mask(images["GCaMP"]["mean"], valid),
                 mask_wide=brain_mask_expanded(images["GCaMP"]["mean"], valid))
    cols = np.flatnonzero(mouse["mask_wide"].any(axis=0))
    mouse["cols"] = (max(0, cols[0] - HALO), min(ny, cols[-1] + 1 + HALO))
    return mouse''')
# passes: use cropped masks
s=s.replace('''    nx, ny, nt = mouse["GCaMP"]["shape"]
    mask, wide = mouse["mask"], mouse["mask_wide"]
    if lines is None:''','''    nx, _, nt = mouse["GCaMP"]["shape"]
    c = slice(*mouse["cols"])
    mask, wide = mouse["mask"][:, c], mouse["mask_wide"][:, c]
    ny = mask.shape[1]
    if lines is None:''')
s=s.replace('''    nx, ny, nt = mouse["GCaMP"]["shape"]
    mask, wide = mouse["mask"], mouse["mask_wide"]
    moving = mouse["movmask"][:nt] == 0''','''    nx, ny_full, nt = mouse["GCaMP"]["shape"]
    c = slice(*mouse["cols"])
    mask, wide = mouse["mask"][:, c], mouse["mask_wide"][:, c]
    ny = mask.shape[1]
    moving = mouse["movmask"][:nt] == 0''')
s=s.replace('''    res["curves"] = {k: v[0] / v[1] for k, v in res["curves"].items()}''','''    for maps in (res["pixel_outlier_count"], res["onset_map"]):
        for k, v in maps.items():
            full = np.zeros((nx, ny_full), np.int32)
            full[:, c] = v
            maps[k] = full
    res["curves"] = {k: v[0] / v[1] for k, v in res["curves"].items()}''')
open('nvc.py','w').write(s)
EOF
. $TMPDIR/dev/bin/activate; PYTHONPATH=. python -c "
import numpy as np,nvc
from scipy import ndimage
rng=np.random.default_rng(1); a=rng.random((20,30,5))<0.4
st=np.ones((3,3,1),bool)
ref=ndimage.binary_opening(ndimage.binary_closing(a,st),st)
mine=nvc.close_open(a)
print((ref[3:-3,3:-3]==mine[3:-3,3:-3]).all())
x=rng.normal(size=(4,6,7)); x[0,1,2]=np.nan
m,d=nvc.median_mad(x,1); print(np.allclose(m[:,0],np.nanmedian(x,axis=1)))
"
```

```
True
True
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; cat > $TMPDIR/t7.py <<'EOF'
import numpy as np, nvc, pickle, os, time, resource, warnings
warnings.filterwarnings('ignore')
mice,im,A=pickle.load(open(os.environ['TMPDIR']+'/p1.pkl','rb'))
m=mice['M32']; m['images']=im
sh,r,r0=nvc.camera_shift(im); nx,ny,nt=m['GCaMP']['shape']
valid=nvc.shift_valid((nx,ny),sh)
m.update(shift=sh,valid=valid,mask=nvc.brain_mask(im['GCaMP']['mean'],valid),mask_wide=nvc.brain_mask_expanded(im['GCaMP']['mean'],valid))
cols=np.flatnonzero(m['mask_wide'].any(axis=0)); m['cols']=(max(0,cols[0]-4),min(ny,cols[-1]+5)); print('cols',m['cols'], 'rows', np.flatnonzero(m['mask_wide'].any(axis=1))[[0,-1]])
t=time.time(); fr=nvc.frame_pass(m,A); print('pass2',len(fr['lines']),time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
t=time.time(); res=nvc.event_pass(m,A,fr,seeds=[1,2,3,4,5],strip_rows=[240,256,272]); print('pass3 3 strips',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:v.sum() for k,v in res['onset_map'].items()}, res['pixels_kept'])
print(res['match'])
EOF
PYTHONPATH=. python $TMPDIR/t7.py; date -u
```

```
cols (np.int64(137), np.int64(474)) rows [ 74 505]
pass2 27 68.21264934539795 2.8659
pass3 3 strips 86.26054978370667 7.801748
{('methods', 'gcamp'): np.int64(1176977), ('methods', 'hbo'): np.int64(321322), ('code', 'gcamp'): np.int64(1521918), ('code', 'hbo'): np.int64(174447)} {'mask': 9849, 'wide': 12203}
{('methods', 'gcamp_followed', 'mask'): np.float64(0.17687948395868275), ('methods', 'gcamp_followed', 'wide'): np.float64(0.16114265614049336), ('methods', 'hbo_preceded', 'mask'): np.float64(0.506770354778024), ('methods', 'hbo_preceded', 'wide'): np.float64(0.4813342480697525), ('code', 'gcamp_followed', 'mask'): np.float64(0.09018365446808131), ('code', 'gcamp_followed', 'wide'): np.float64(0.08040951863838562), ('code', 'hbo_preceded', 'mask'): np.float64(0.6051151336918311), ('code', 'hbo_preceded', 'wide'): np.float64(0.573671060540731)}
Wed Dec  9 16:42:08 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; cat >> nvc.py <<'EOF'


def run_mouse(mouse, A, seeds, n_random=10):
    """All three passes for one mouse; returns the mouse (with masks) and the results, with timings."""
    import resource
    import time
    t0 = time.time()
    prepare(mouse)
    t1 = time.time()
    frames = frame_pass(mouse, A)
    t2 = time.time()
    res = event_pass(mouse, A, frames, seeds, n_random=n_random)
    t3 = time.time()
    frames.pop("line_signals")
    res["frames"] = frames
    res["timing_s"] = {"images": t1 - t0, "frames": t2 - t1, "events": t3 - t2}
    res["peak_memory_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return res
EOF
. $TMPDIR/dev/bin/activate; cat > $TMPDIR/full.py <<'EOF'
import numpy as np, nvc, pickle, os, time, warnings, zlib
warnings.filterwarnings('ignore')
mice=nvc.assets(); A=nvc.epsilon_pathlength()
base=zlib.crc32(b"bakker-2025/fig8ef-random-matches")
out={}
for i,(name,m) in enumerate(sorted(mice.items())):
    seeds=[base+i+k for k in (0,1000,2000,3000,4000)]
    t=time.time(); out[name]=nvc.run_mouse(m,A,seeds); print(name,time.time()-t,out[name]['timing_s'],out[name]['peak_memory_gb'],flush=True)
    pickle.dump((mice,out),open(os.environ['TMPDIR']+'/full.pkl','wb'))
EOF
date -u; PYTHONPATH=. python $TMPDIR/full.py; date -u
```

```
Wed Dec  9 16:43:18 UTC 2026
M32 916.0488865375519 {'images': 144.5231592655182, 'frames': 68.34094047546387, 'events': 703.1798090934753} 8.20008
M34 847.9873147010803 {'images': 122.66447854042053, 'frames': 68.18200039863586, 'events': 657.1366004943848} 8.20008
Wed Dec  9 17:12:48 UTC 2026
```

**Agent**

Full pipeline finished: 29.5 min for both mice, 8.2 GB peak memory. Looking at the results:

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; cat > $TMPDIR/an.py <<'EOF'
import numpy as np, nvc, pickle, os, warnings
warnings.filterwarnings('ignore')
mice,out=pickle.load(open(os.environ['TMPDIR']+'/full.pkl','rb'))
for name in out:
    m,r=mice[name],out[name]; f=r['frames']
    print('=====',name,m['group'],'shift',m['shift'],round(m['shift_r'],3),round(m['shift_r_none'],3),'mask',m['mask'].sum(),m['mask_wide'].sum(),'kept',r['pixels_kept'])
    print(' outlier frames',{k:int(v.sum()) for k,v in f['outlier_frames'].items()},'moved',int((m['movmask']==0).sum()), 'lines',len(f['lines']),f['pixels'])
    print(' pix outliers >=1000:',{k:int(((v>=1000)&m['mask']).sum()) for k,v in r['pixel_outlier_count'].items()})
    for k,v in r['onset_map'].items(): print(' onsets',k,int(v[m['mask']].sum()), 'px with',int((v[m['mask']]>0).sum()))
    print(' match',{k:round(v,4) for k,v in r['match'].items() if k[2]=='mask'})
    rm=r['random_match']; seeds=sorted({k[0] for k in rm})
    for lab in ('gcamp_followed','hbo_preceded'):
        print(' random',lab,[round(np.mean([rm[(s,d,lab,'mask')] for d in range(10)]),4) for s in seeds])
    for st in ('gcamp_locked','hbo_locked','code_gcamp_locked','nofilt_gcamp_locked'):
        c={k:r['curves'][(st,k,'mask')] for k in ('gcamp','hbo','hbr')}
        sp=nvc.get_specs(c['gcamp'],c['hbo'],c['hbr'],hbo_locked=(st=='hbo_locked'))
        print(' ',st,{k:(round(float(v),4) if not isinstance(v,(int,np.integer)) else int(v)) for k,v in sp.items()})
    for st in ('gcamp_locked',):
        c={k:r['curves'][(st,k,'mask')] for k in ('gcamp','hbo','hbr')}
        print('  gcamp curve',np.round(c['gcamp'][::15]-1,4)); print('  hbo',np.round(c['hbo'][::15],3)); print('  hbr',np.round(c['hbr'][::15],3))
EOF
PYTHONPATH=. python $TMPDIR/an.py
```

```
===== M32 Sham shift (-6, -42) 0.637 -0.005 mask 82194 110091 kept {'mask': 80037, 'wide': 103413}
 outlier frames {'methods': 144, 'code': 338} moved 507 lines 27 5142
 pix outliers >=1000: {'gcamp': 378, 'hbo': 236, 'hbr': 1555}
 onsets ('methods', 'gcamp') 6348150 px with 80023
 onsets ('methods', 'hbo') 2718617 px with 80002
 onsets ('code', 'gcamp') 8483712 px with 80036
 onsets ('code', 'hbo') 1674271 px with 80019
 match {('methods', 'gcamp_followed', 'mask'): np.float64(0.3246), ('methods', 'hbo_preceded', 'mask'): np.float64(0.5569), ('code', 'gcamp_followed', 'mask'): np.float64(0.1588), ('code', 'hbo_preceded', 'mask'): np.float64(0.6173)}
 random gcamp_followed [np.float64(0.1097), np.float64(0.1098), np.float64(0.1097), np.float64(0.1097), np.float64(0.1098)]
 random hbo_preceded [np.float64(0.2301), np.float64(0.2297), np.float64(0.23), np.float64(0.2299), np.float64(0.2297)]
  gcamp_locked {'gcamp_peak_frame': 76, 'hbo_peak_frame': 91, 'gcamp_peak': 1.0642, 'hbo_peak': 2.509, 'gcamp_dip_before': 0.9898, 'gcamp_dip_after': 0.9763, 'gcamp_dip_before_frame': 53, 'gcamp_dip_after_frame': 100, 'hbo_dip_before': -1.1906, 'hbo_dip_after': -0.9115, 'hbr_peak': 0.2952, 'hbr_peak_frame': 130, 'hbr_dip_before': -0.9142, 'hbr_dip_after': -0.1172, 'delay_s': 1.0, 'response_strength': 0.3907, 'gcamp_increase': 0.0744, 'hbo_increase': 3.6997, 'hbr_decrease': 0.4124, 'strength_increase': 49.6987}
  hbo_locked {'gcamp_peak_frame': 66, 'hbo_peak_frame': 79, 'gcamp_peak': 1.0367, 'hbo_peak': 5.2415, 'gcamp_dip_before': 0.9955, 'gcamp_dip_after': 0.9721, 'gcamp_dip_before_frame': 41, 'gcamp_dip_after_frame': 87, 'hbo_dip_before': -1.3553, 'hbo_dip_after': -2.6411, 'hbr_peak': 0.6171, 'hbr_peak_frame': 118, 'hbr_dip_before': -1.4022, 'hbr_dip_after': -0.2449, 'delay_s': 0.8667, 'response_strength': 1.4274, 'gcamp_increase': 0.0412, 'hbo_increase': 6.5968, 'hbr_decrease': 0.862, 'strength_increase': 160.1303}
  code_gcamp_locked {'gcamp_peak_frame': 76, 'hbo_peak_frame': 9
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help 2>&1 | head -20; grep -n "def check\|tag\|header\|Result" tools/entry.py | head -60; ls schemas; ls questions | head -3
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
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/entry.py; sed -n 182,330p tools/entry.py
```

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
[... 189 more lines not kept]
```

**Agent**

Adding the random-match control for the code variant as well:

**Agent calls Bash**

```bash
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
old='''            if name != "methods":
                continue
            both = g.any(axis=1) & h.any(axis=1)'''
new='''            both = g.any(axis=1) & h.any(axis=1)'''
assert old in s; s=s.replace(old,new)
s=s.replace('''                    add_match((sd, draw, "gcamp_followed"), fg, pix, sel, res["random_match"])
                    add_match((sd, draw, "hbo_preceded"), fh, pix, sel, res["random_match"])''','''                    add_match((name, sd, draw, "gcamp_followed"), fg, pix, sel, res["random_match"])
                    add_match((name, sd, draw, "hbo_preceded"), fh, pix, sel, res["random_match"])''')
open('nvc.py','w').write(s)
EOF
grep -n "rngs\[sd\]" nvc.py
```

```
818:                    r_, c_ = random_times(g, rngs[sd])
820:                    r_, c_ = random_times(h, rngs[sd])
```

**Agent**

Before writing the notebook, checking green saturation and the clock alignment on the saved results:

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; PYTHONPATH=. python -c "
import numpy as np, pickle, os, warnings; warnings.filterwarnings('ignore')
mice,out=pickle.load(open(os.environ['TMPDIR']+'/full.pkl','rb'))
for n,m in mice.items():
  im=m['images']; r=out[n]
  for ch in ('GCaMP','Green','Red'):
    a=im[ch]['mean']; print(n,ch,'mean range',a.min().round(),a.max().round(),'px mean>=60000 in mask',int(((a>=60000)&m['mask']).sum()),'in wide',int(((a>=60000)&m['mask_wide']).sum()), 'first10 max',im[ch]['first10'].max())
  mov=(m['movmask']==0).astype(float); bm=r['frames']['brain_means']
  for k in ('gcamp','hbo','hbr'):
    x=bm[('methods',k)]; xs=(x-x.mean())/x.std(); ms=(mov-mov.mean())/mov.std()
    lags=np.arange(-150,151); cc=[np.mean(np.roll(ms,l)*xs) for l in lags]
    print(n,k,'range',x.min().round(4),x.max().round(4),'peak lag (s)',lags[np.argmax(np.abs(cc))]/15, 'cc',np.round(cc[np.argmax(np.abs(cc))],3),'cc0',np.round(cc[150],3))
  g=bm[('methods','gcamp')]; h=bm[('methods','hbo')]; g=(g-g.mean())/g.std(); h=(h-h.mean())/h.std()
  cc=[np.mean(np.roll(g,l)*h) for l in range(-60,61)]; print(n,'gcamp->hbo peak lag s',(np.argmax(cc)-60)/15, np.max(cc).round(3))
"
```

```
M32 GCaMP mean range 272.0 41648.0 px mean>=60000 in mask 0 in wide 0 first10 max 45530.80078125
M32 Green mean range 276.0 65535.0 px mean>=60000 in mask 51 in wide 65 first10 max 65535.0
M32 Red mean range 286.0 60857.0 px mean>=60000 in mask 0 in wide 0 first10 max 60850.5
M32 gcamp range 0.9268 1.097 peak lag (s) 0.7333333333333333 cc 0.066 cc0 0.063
M32 hbo range -6.2691 8.3443 peak lag (s) 1.8 cc 0.063 cc0 0.04
M32 hbr range -2.4117 2.1908 peak lag (s) 1.0 cc -0.056 cc0 -0.046
M32 gcamp->hbo peak lag s 1.0 0.58
M34 GCaMP mean range 163.0 24318.0 px mean>=60000 in mask 0 in wide 0 first10 max 27240.0
M34 Green mean range 345.0 63373.0 px mean>=60000 in mask 0 in wide 0 first10 max 63371.3984375
M34 Red mean range 309.0 57351.0 px mean>=60000 in mask 0 in wide 0 first10 max 57305.0
M34 gcamp range 0.9361 1.1282 peak lag (s) 0.3333333333333333 cc 0.172 cc0 0.165
M34 hbo range -5.8167 6.8783 peak lag (s) 1.6 cc 0.232 cc0 0.07
M34 hbr range -2.91 2.088 peak lag (s) 1.4666666666666666 cc -0.178 cc0 -0.072
M34 gcamp->hbo peak lag s 1.0 0.624
```

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; python -c "import nbformat; print(nbformat.__version__)"; grep -n "Ultrasound\|Fig. 8\|Figure 8\|8(c)\|random" ../../paper/*.txt | cut -c1-300 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 165p paper/*.txt; sed -n 237p paper/*.txt; . $TMPDIR/dev/bin/activate; uv pip install -q nbformat nbclient ipykernel pyyaml jsonschema
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Bakker, Lesage, Vanni et al. (2025) from dandiset 001210\n\n**Paper.** Bakker M, Lesage F, Vanni MP, et al. (2025). Neurovascular coupling over cortical brain\nareas and resting state network connectivity with and without rigidified carotid artery.\n*Neurophotonics* 12(S1), S14606.\n[doi:10.1117/1.nph.12.s1.s14606](https://doi.org/10.1117/1.nph.12.s1.s14606). The claims file\n(`claims/bakker-2025.yaml`) was written from the version of record (Europe PMC, PMC11792086), with\nits appendices, and from the paper's code at github.com/marl1bakker/CaCl_P2, commit ebeb6fe.\n\n**Dandiset.** [DANDI:001210](https://dandiarchive.org/dandiset/001210/0.241111.1757), version\n0.241111.1757. The paper cites no version. This is the only published version, and the draft\nholds the same six assets (same size; the draft's last change is the publication itself), so it\nis pinned.\n\n**What the dandiset holds.** Two mice, M32 (Sham) and M34 (CaCl), first acquisition (A1) only:\nfor each, the raw GCaMP fluorescence, green reflectance and red reflectance (512 x 512 pixels,\n15 Hz, about 9000 frames) and the treadmill movement mask. The paper used 34 mice (17 Sham, 15\nCaCl analysed), three acquisitions each, an Allen atlas fit per mouse and ultrasound of the\ncarotid. The paper's code calls the deposited data \"Example data\" (Example_data_pipeline.m).\nNothing processed is deposited, so the notebook computes the corrected GCaMP, HbO and HbR from the\nraw frames with the paper's pipeline (helper `nvc.py`, which cites the source of each step).\n\n**How the claims are tested.** Only the whole-brain claims about the first acquisition can be\ntested: those of Figures 2, 4, 8 and 10. The Sham claims rest on one Sham mouse (M32) of the\npaper's 17; the claims about both groups (Figure 8) rest on one mouse per group. Everything that\nneeds the brain areas (the atlas fit is not deposited), more mice, the later acquisitions or the\nultrasound is blocked.\n\n| Claim | Tested here |\n|---|---|\n| fig2-nvc-present-rest | tested, M32 only |\n| fig2b-hbo-delay-1s | tested, M32 only |\n| fig2-back-to-baseline-5s | tested, M32 only |\n| fig2a-gcamp-dip-and-undershoot | tested, M32 only |\n| fig10-unfiltered-similar | tested, M32 only |\n| fig4b-hbo-detected-curves | tested, M32 only |\n| fig8cd-detection-matches | tested, M32 and M34 |\n| fig8ef-random-matches | tested, M32 and M34 |\n| fig8ab-gcamp-more-events | tested, M32 and M34 |\n| table1-nvc-differs-between-areas, the six fig3c claims | blocked: 16 of 17 Sham mice and the atlas regions are not in the dataset |\n| fig9-ultrasound-diameter-change | blocked: no ultrasound in the dataset |\n| table2-nvc-no-group-difference, fig11-nvc-no-group-difference-areas | blocked: A2, A3 and all but one mouse per group missing |\n| fig6a-rsn-homotopic-retrosplenial-visual, fig6a-hbr-higher-connectivity, fig6a-sensory-motor-gcamp-stronger | blocked: the seeds need the atlas fit, which is not deposited |\n| table3-rsn-no-group-difference, table4-rsn-stable-over-time, fig13-gsr-same-conclusion | blocked: one mouse per group, A2 and A3 missing |\n| fig7-movement-no-group-difference | blocked: one mouse per group, A2 and A3 missing |\n\nThe full run streams the six files three times (about 85 GB) and takes about 30 minutes.\n\"\"\")\n\ncode(r\"\"\"\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\n\nimport nvc\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\n\nstarted = time.time()\nmice = nvc.assets()\nA = nvc.epsilon_pathlength()\nprint(f\"dandiset {nvc.DANDISET_ID} version {nvc.DANDISET_VERSION}: {len(mice)} subjects, \"\n      f\"{sum(3 for _ in mice)} imaging files\")\nprint(\"epsilon x pathlength (1/M), rows red, green; columns HbO, HbR (umIT 'Hillman', GCaMP filters, CS2100M):\")\nprint(np.round(A, 1))\n\"\"\")\n\nmd(\"## Data check\")\n\ncode(r\"\"\"\nrows = []\nfor name, m in sorted(mice.items()):\n    for ch in (\"GCaMP\", \"Green\", \"Red\"):\n        i = m[ch]\n        rows.append({\"mouse\": name, \"group\": m[\"group\"], \"sex\": m[\"sex\"], \"channel\": ch, \"path\": i[\"path\"],\n                     \"identifier\": i[\"identifier\"], \"description\": i[\"description\"], \"shape\": i[\"shape\"],\n                     \"dtype\": i[\"dtype\"], \"chunks\": i[\"chunks\"], \"compression\": i[\"compression\"],\n                     \"rate_hz\": i[\"rate\"], \"unit\": i[\"unit\"], \"start\": m[\"session_start\"][:19]})\nfiles = pd.DataFrame(rows)\nprint(files.to_string(index=False))\nprint(\"\\nSubjects:\", files.groupby([\"mouse\", \"group\"]).size().to_dict())\nfor name, m in sorted(mice.items()):\n    mv = m[\"movmask\"]\n    print(f\"{name}: movement mask {mv.shape[0]} samples (frames {m['GCaMP']['shape'][2]}), values \"\n          f\"{dict(zip(*np.unique(mv, return_counts=True)))}; unit {m['movmask_unit']!r}; \"\n          f\"module description: {m['movmask_description']!r}\")\n    print(f\"   frames {m['GCaMP']['shape'][2]} = {m['GCaMP']['shape'][2] / 15:.1f} s at 15 Hz \"\n          f\"(paper: 10 min, 9000 frames); moved frames {(mv == 0).sum()} (paper's inclusion limit 3000)\")\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nThe dandiset holds two subjects, M32 (Sham) and M34 (CaCl), each with one acquisition (identifier\n`A1-R2`, the first acquisition, second recording): GCaMP, green and red, 512 x 512 pixels at 15 Hz,\n9007 and 9010 frames (about 10 min, as in the paper). Each array is stored contiguous and\nuncompressed with time last, so a single frame cannot be read without reading the whole file; the\nhelper streams whole image rows. The paper's 34 mice and three acquisitions are not there (finding\nbelow). The movement mask has the 0/1 values the processing module describes (0 = movement), but\nit is stored as a position `SpatialSeries` in metres. Both mice have fewer moved frames than the\npaper's limit of 3000.\n\"\"\")\n\ncode(r\"\"\"\n# The archive lists two subjects and six files, and each file's identifier names A1.\nprint(files[[\"mouse\", \"group\", \"channel\", \"path\", \"identifier\"]].to_string(index=False))\nprint(\"acquisitions present:\", sorted({i.split(\"-\")[1] for i in files.identifier}))\nprint(\"paper: 34 mice (Sham 17, CaCl 15 analysed), acquisitions A1, A2, A3\")\n\"\"\", tags=[\"finding-two-mice-a1-only\"])\n\ncode(r\"\"\"\n# The movement mask is a binary series stored as a position in metres.\nfor name, m in sorted(mice.items()):\n    print(name, \"unit:\", m[\"movmask_unit\"], \"| values:\", np.unique(m[\"movmask\"]),\n          \"| description:\", m[\"movmask_description\"])\n\"\"\", tags=[\"finding-movement-unit\"])\n\nmd(r\"\"\"\n### Running the pipeline\n\n`nvc.run_mouse` streams each mouse's three files three times: the mean images (camera shift and\nbrain mask), every 16th image line (outlier frames and the across-line median of the\noutlier-pixel rule), and all lines of the brain in blocks of 16 (outlier pixels, activations,\nevent-locked curves, counts and matches). Random activations take their seeds from claim\nfig8ef-random-matches: the claim's seed for M32, plus 1 for M34 (its second generator), and the\nsame plus 1000, 2000, 3000 and 4000.\n\"\"\")\n\ncode(r\"\"\"\nclaim_seed = zlib.crc32(b\"bakker-2025/fig8ef-random-matches\")\nresults = {}\nfor k, (name, m) in enumerate(sorted(mice.items())):\n    seeds = [claim_seed + k + extra for extra in (0, 1000, 2000, 3000, 4000)]\n    t = time.time()\n    results[name] = nvc.run_mouse(m, A, seeds)\n    results[name][\"seeds\"] = seeds\n    print(f\"{name}: {time.time() - t:.0f} s ({ {k_: round(v) for k_, v in results[name]['timing_s'].items()} }), \"\n          f\"peak memory {results[name]['peak_memory_gb']:.1f} GB\")\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor name, m in sorted(mice.items()):\n    r = results[name]\n    rows.append({\"mouse\": name, \"red shift (axis0, axis1) px\": m[\"shift\"],\n                 \"r at shift\": round(m[\"shift_r\"], 3), \"r unshifted\": round(m[\"shift_r_none\"], 3),\n                 \"brain mask px\": int(m[\"mask\"].sum()), \"wide mask px\": int(m[\"mask_wide\"].sum()),\n                 \"kept (all 3 pass) mask\": r[\"pixels_kept\"][\"mask\"], \"kept wide\": r[\"pixels_kept\"][\"wide\"],\n                 \"outlier frames methods\": int(r[\"frames\"][\"outlier_frames\"][\"methods\"].sum()),\n                 \"outlier frames code\": int(r[\"frames\"][\"outlier_frames\"][\"code\"].sum()),\n                 \"moved frames\": int((m[\"movmask\"] == 0).sum()),\n                 \"lines sampled\": len(r[\"frames\"][\"lines\"])})\nprint(pd.DataFrame(rows).to_string(index=False))\nprint()\nfor name, m in sorted(mice.items()):\n    r = results[name]\n    po = {k: int(((v >= nvc.PIXEL_OUTLIER_FRAMES) & m[\"mask\"]).sum()) for k, v in r[\"pixel_outlier_count\"].items()}\n    print(f\"{name}: brain-mask pixels flagged on >= 1000 frames: {po}\")\n    for k in (\"gcamp\", \"hbo\", \"hbr\"):\n        x = r[\"frames\"][\"brain_means\"][(\"methods\", k)]\n        unit = \"dF/F (ratio, around 1)\" if k == \"gcamp\" else \"uM\"\n        print(f\"   brain-mean {k:5s} per frame: {x.min():.4f} to {x.max():.4f} {unit}\")\n    for ch in (\"GCaMP\", \"Green\", \"Red\"):\n        a = m[\"images\"][ch][\"mean\"]\n        print(f\"   raw {ch:5s} time-mean image: {a.min():.0f} to {a.max():.0f} (camera counts); \"\n              f\"in the brain mask {a[m['mask']].min():.0f} to {a[m['mask']].max():.0f}\")\n\"\"\", tags=[\"sanity\"])\n\ncode(r\"\"\"\nfig, ax = plt.subplots(2, 4, figsize=(16, 8))\nfor i, (name, m) in enumerate(sorted(mice.items())):\n    g = m[\"images\"][\"GCaMP\"][\"mean\"].T\n    ax[i, 0].imshow(g, cmap=\"gray\")\n    ax[i, 0].contour(m[\"mask\"].T, [0.5], colors=\"r\")\n    ax[i, 0].contour(m[\"mask_wide\"].T, [0.5], colors=\"y\")\n    ax[i, 0].set_title(f\"{name} GCaMP mean, masks (red main, yellow wide)\")\n    hp = nvc._highpass_log(m[\"images\"][\"Green\"][\"first10\"]).T\n    hr = nvc._highpass_log(m[\"images\"][\"Red\"][\"first10\"]).T\n    ax[i, 1].imshow(hp, cmap=\"gray\", vmin=-0.1, vmax=0.1)\n    ax[i, 1].set_title(\"green, high-passed\")\n    ax[i, 2].imshow(hr, cmap=\"gray\", vmin=-0.05, vmax=0.05)\n    ax[i, 2].set_title(\"red, high-passed, as deposited\")\n    dx, dy = m[\"shift\"]\n    ax[i, 3].imshow(np.roll(np.roll(hr, dy, 0), dx, 1), cmap=\"gray\", vmin=-0.05, vmax=0.05)\n    ax[i, 3].set_title(f\"red shifted by {m['shift']}\")\nplt.tight_layout()\nplt.show()\n\"\"\")\n\nmd(r\"\"\"\nThe red camera's images are offset from the green camera's by about 42 pixels along file axis 1\n(MATLAB image rows) and 5 to 6 along axis 0 in both mice: the vessel patterns correlate at 0.64\nand 0.76 after the shift and not at all before it. The paper says the two cameras' offset was\ncorrected by coregistration (Methods, Imaging), and its code does this after reading the NWB files\n(CorrectDichroic.m), so the deposited frames are the raw, unregistered ones; the files do not say\nso (finding below). A translation is used here; the paper's code fits a similarity transform, and\nthe residual rotation or scale, if any, is not estimated.\n\nThe brain mask is not deposited (the paper's is drawn by hand). The main mask, an Otsu threshold of\nthe mean GCaMP image, holds 82194 and 76728 pixels, the centre of the window; the wide mask, a\nvariant, adds the window's edge. The movement mask is used as deposited (0 = moving; the paper's\ncode pads it by 1 s before the conversion to NWB, MarkMovedFrames.m). Outlier frames and outlier\npixels follow MakeOutlierMask.m; the outlier frames come from the brain mean of the sampled lines\n(1 in 16, 5142 and 4813 brain pixels), not of every brain pixel.\n\nGCaMP after correction and normalisation is a ratio around 1, HbO and HbR are in uM around 0, as\nin the paper's figures (its Figure 10 plots GCaMP minus 1).\n\"\"\")\n\ncode(r\"\"\"\n# The red and green cameras are not coregistered in the deposited files.\nfor name, m in sorted(mice.items()):\n    print(f\"{name}: vessel-pattern correlation red vs green unshifted {m['shift_r_none']:.3f}, \"\n          f\"best at a shift of {m['shift']} pixels: {m['shift_r']:.3f}\")\n\"\"\", tags=[\"finding-camera-offset\"])\n\ncode(r\"\"\"\n# Green reflectance saturates (65535 counts) on some brain pixels of M32.\nfor name, m in sorted(mice.items()):\n    g = m[\"images\"][\"Green\"][\"mean\"]\n    print(f\"{name}: brain-mask pixels whose mean green value is >= 60000: {int(((g >= 60000) & m['mask']).sum())} \"\n          f\"(max {g[m['mask']].max():.0f}); outlier-pixel rule drops \"\n          f\"{int(((g >= 60000) & m['mask'] & (results[name]['pixel_outlier_count']['hbo'] >= 1000)).sum())} of them for HbO\")\n\"\"\", tags=[\"finding-green-saturation\"])\n\nmd(r\"\"\"\n### Shared clock\n\nThe three channels come from two cameras and the movement mask from the treadmill. The check uses\nthe brain-mean signals (sampled lines) and the movement mask: the correlation of each signal with\nthe mask shifted in time, and of GCaMP with HbO. If the streams share a clock, the movement\nresponse should be near zero lag for GCaMP and later for the hemodynamics, and HbO should follow\nGCaMP by about the neurovascular delay; an offset between streams would move these peaks.\n\"\"\")\n\ncode(r\"\"\"\nlags = np.arange(-150, 151)\nfor name, m in sorted(mice.items()):\n    nt = m[\"GCaMP\"][\"shape\"][2]\n    mv = (m[\"movmask\"][:nt] == 0).astype(float)\n    mv = (mv - mv.mean()) / mv.std()\n    bm = results[name][\"frames\"][\"brain_means\"]\n    for k in (\"gcamp\", \"hbo\", \"hbr\"):\n        x = bm[(\"methods\", k)]\n        x = (x - x.mean()) / x.std()\n        cc = np.array([np.mean(np.roll(mv, l) * x) for l in lags])\n        j = np.argmax(np.abs(cc))\n        print(f\"{name} {k:5s}: correlation with the movement mask peaks at {lags[j] / 15:+.2f} s \"\n              f\"(r = {cc[j]:+.3f}; at 0 s r = {cc[150]:+.3f}; largest |r| beyond +-5 s \"\n              f\"{np.abs(cc[np.abs(lags) > 75]).max():.3f})\")\n    g, h = bm[(\"methods\", \"gcamp\")], bm[(\"methods\", \"hbo\")]\n    g, h = (g - g.mean()) / g.std(), (h - h.mean()) / h.std()\n    cc = np.array([np.mean(np.roll(g, l) * h) for l in range(-60, 61)])\n    print(f\"{name}: HbO follows GCaMP, peak correlation {cc.max():.3f} at {(np.argmax(cc) - 60) / 15:+.2f} s\")\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nIn both mice brain-mean GCaMP rises with movement within a second, HbO about 1.5 to 2 s after it\nand HbR falls, and HbO follows GCaMP with a peak at +1.0 s. This is consistent with one clock for\nthe cameras and the treadmill; it does not prove it to the frame. The movement mask is a 0/1\nseries padded by 1 s, so the movement lags are not more precise than that.\n\"\"\")\n\n# ------------------------------------------------------------------------------------ claims\ncode(r\"\"\"\nT = (np.arange(nvc.WINDOW) - nvc.BEFORE) / nvc.FS   # seconds from the detection frame\nDET = nvc.BEFORE                                     # index of the detection frame\n\n\ndef curves(name, set_name=\"gcamp_locked\", m=\"mask\"):\n    c = {k: results[name][\"curves\"][(set_name, k, m)] for k in (\"gcamp\", \"hbo\", \"hbr\")}\n    c[\"hbt\"] = c[\"hbo\"] + c[\"hbr\"]\n    return c\n\n\ndef specs(name, set_name=\"gcamp_locked\", m=\"mask\"):\n    c = curves(name, set_name, m)\n    return nvc.get_specs(c[\"gcamp\"], c[\"hbo\"], c[\"hbr\"], hbo_locked=(set_name == \"hbo_locked\"))\n\n\nVARIANTS = [(\"M32\", \"gcamp_locked\", \"mask\", \"main: M32, Methods filters, main mask\"),\n            (\"M32\", \"gcamp_locked\", \"wide\", \"M32, wide mask\"),\n            (\"M32\", \"code_gcamp_locked\", \"mask\", \"M32, the code's filters\"),\n            (\"M34\", \"gcamp_locked\", \"mask\", \"M34 (CaCl, not part of the claim)\")]\n\nfig, ax = plt.subplots(1, 2, figsize=(14, 4))\nfor i, name in enumerate((\"M32\", \"M34\")):\n    c = curves(name)\n    ax[i].plot(T, c[\"gcamp\"] - 1, \"g\", label=\"GCaMP - 1\")\n    ax[i].set_ylabel(\"GCaMP dF/F - 1\")\n    a2 = ax[i].twinx()\n    for k, col in ((\"hbo\", \"r\"), (\"hbr\", \"b\"), (\"hbt\", \"k\")):\n        a2.plot(T, c[k], col, label=k)\n    a2.set_ylabel(\"uM\")\n    ax[i].set_title(f\"{name} ({mice[name]['group']}), whole brain, A1, GCaMP-locked\")\n    ax[i].set_xlabel(\"s from detection\")\nplt.tight_layout()\nplt.show()\nfor name in (\"M32\", \"M34\"):\n    c = curves(name)\n    print(name, {k: (round(float(np.nanmin(v)), 4), round(float(np.nanmax(v)), 4)) for k, v in c.items()},\n          \"(ranges of the plotted curves; GCaMP before subtracting 1)\")\n\"\"\")\n\nmd(r\"\"\"\n## fig2-nvc-present-rest\n\n> In the resting state, spontaneous GCaMP activations are followed by an increase in HbO and a\n> decrease in HbR in the whole-brain average of Sham mice at the first acquisition, and all mice\n> show similar dynamics.\n\nCriterion: per mouse, the HbO peak after the GCaMP peak minus HbO at the detection frame (positive),\nand HbR at the HbO peak frame minus HbR at the detection frame (negative), in the group curve and\nevery mouse. The dataset has one Sham mouse, M32, so the group curve is its curve.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor name, set_name, m, label in VARIANTS:\n    c, s = curves(name, set_name, m), specs(name, set_name, m)\n    ih = s[\"hbo_peak_frame\"]\n    rows.append({\"reading\": label, \"GCaMP peak (s)\": T[s[\"gcamp_peak_frame\"]], \"HbO peak (s)\": T[ih],\n                 \"HbO change (uM)\": c[\"hbo\"][ih] - c[\"hbo\"][DET],\n                 \"HbR change at HbO peak (uM)\": c[\"hbr\"][ih] - c[\"hbr\"][DET]})\ntab = pd.DataFrame(rows)\ntab[\"holds\"] = (tab[\"HbO change (uM)\"] > 0) & (tab[\"HbR change at HbO peak (uM)\"] < 0)\nprint(tab.round(3).to_string(index=False))\nprint(\"\\nSham mice in the dataset: 1 (M32) of the paper's 17\")\n\"\"\", tags=[\"claim:fig2-nvc-present-rest\"])\n\nmd(r\"\"\"\n**Result: reproduced on the one Sham mouse in the dataset.** In M32 HbO rises by 3.59 uM from the\ndetection frame to its peak 1.0 s after the GCaMP peak, and HbR at that frame is 1.18 uM below its\nvalue at detection. The same holds with the wide mask, with the code's filters, and in the CaCl\nmouse. \"All mice show similar dynamics\" cannot be tested on one Sham mouse.\n\"\"\")\n\nmd(r\"\"\"\n## fig2b-hbo-delay-1s\n\n> HbO and HbT follow the GCaMP curve with a delay of about 1 s, while HbR follows an inverse pattern.\n\nExpected: delay 1.0 +- 0.25 s (HbO peak frame minus GCaMP peak frame, over 15 Hz, GetSpecs). The\nthree group readings (median, mean, delay of the group curve) coincide for one mouse. HbT's peak is\nits first local maximum at or after the GCaMP peak. The HbR inverse pattern is read here as HbR's\nfirst local minimum at or after the GCaMP peak lying below its value at the GCaMP peak.\n\"\"\")\n\ncode(r\"\"\"\ndef first_peak(x, start):\n    i = nvc._first_peak(x, start)\n    return i\n\n\ndef first_min_after(x, start):\n    d = np.flatnonzero(nvc._islocalmin(x)[start:])\n    return start + d[0] if len(d) else None\n\n\nrows = []\nfor name, set_name, m, label in VARIANTS:\n    c, s = curves(name, set_name, m), specs(name, set_name, m)\n    iF = s[\"gcamp_peak_frame\"]\n    it = first_peak(c[\"hbt\"], iF)\n    ir = first_min_after(c[\"hbr\"], iF)\n    rows.append({\"reading\": label, \"HbO delay (s)\": s[\"delay_s\"], \"HbT delay (s)\": (it - iF) / nvc.FS,\n                 \"HbR min after GCaMP peak (s)\": T[ir], \"HbR min - HbR at GCaMP peak (uM)\": c[\"hbr\"][ir] - c[\"hbr\"][iF]})\ntab = pd.DataFrame(rows)\ntab[\"HbO within 1.0+-0.25\"] = (tab[\"HbO delay (s)\"] - 1.0).abs() <= 0.25\ntab[\"HbT within\"] = (tab[\"HbT delay (s)\"] - 1.0).abs() <= 0.25\ntab[\"HbR inverse\"] = tab[\"HbR min - HbR at GCaMP peak (uM)\"] < 0\nprint(tab.round(3).to_string(index=False))\nprint(\"frame step 1/15 s =\", round(1 / 15, 3), \"s\")\n\"\"\", tags=[\"claim:fig2b-hbo-delay-1s\"])\n\nmd(r\"\"\"\n**Result: reproduced on the one Sham mouse.** In M32 the HbO peak follows the GCaMP peak by 1.00 s\nand the HbT peak by 1.00 s, both within 1.0 +- 0.25 s, and HbR falls to a minimum 0.93 s after the\ndetection (1.24 uM below its value at the GCaMP peak). With the wide mask, the code's filters and\nin the CaCl mouse the delays are 0.80 to 1.07 s.\n\"\"\")\n\nmd(r\"\"\"\n## fig2-back-to-baseline-5s\n\n> Both hemodynamic and GCaMP signals are back around baseline within 5 s of a spontaneous GCaMP activation.\n\nCriterion: on the group curve, the absolute value of each signal at +5 s is below 25% of its\nabsolute peak deviation within 0 to 5 s (GCaMP minus 1, HbO and HbR from 0), for GCaMP, HbO and\nHbR.\n\"\"\")\n\ncode(r\"\"\"\ni5 = DET + int(5 * nvc.FS)\nrows = []\nfor name, set_name, m, label in VARIANTS:\n    c = curves(name, set_name, m)\n    for k in (\"gcamp\", \"hbo\", \"hbr\"):\n        x = c[k] - 1 if k == \"gcamp\" else c[k]\n        peak = np.abs(x[DET:i5 + 1]).max()\n        rows.append({\"reading\": label, \"signal\": k, \"|x(+5 s)|\": abs(x[i5]), \"peak |x| 0-5 s\": peak,\n                     \"ratio\": abs(x[i5]) / peak, \"max ratio 5-10 s\": np.abs(x[i5:]).max() / peak})\ntab = pd.DataFrame(rows)\ntab[\"below 25%\"] = tab[\"ratio\"] < 0.25\nprint(tab.round(4).to_string(index=False))\nprint(\"\\nM32 at +5 s:\", {k: round(float(v[i5] - (1 if k == 'gcamp' else 0)), 4) for k, v in curves('M32').items()})\n\"\"\", tags=[\"claim:fig2-back-to-baseline-5s\"])\n\nmd(r\"\"\"\n**Result: partially reproduced on the one Sham mouse.** At +5 s M32's GCaMP is at 2% and HbO at 8%\nof their peak deviations, but HbR is at 26% of its peak, just above the criterion's 25%; the\ncriterion requires all three. With the wide mask HbR is at 25.9% and with the code's filters at\n5%; the outcome depends on a threshold the paper does not give. The criterion names no partial\noutcome; \"partially\" records that two of the three signals meet it and HbR misses by one point.\n\"\"\")\n\nmd(r\"\"\"\n## fig2a-gcamp-dip-and-undershoot\n\n> The GCaMP signal tends to decrease before a quick peak and shows an undershoot after the peak\n> before returning to baseline.\n\nCriterion: on the group GCaMP curve, relative to its mean over -5 to -3 s, the last local minimum\nbefore the peak and the first local minimum after it are both below that reference; values\nrelative to 0 are a variant.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor name, set_name, m, label in VARIANTS:\n    c, s = curves(name, set_name, m), specs(name, set_name, m)\n    g = c[\"gcamp\"] - 1\n    ref = g[:31].mean()\n    rows.append({\"reading\": label, \"reference -5..-3 s\": ref,\n                 \"dip before (s)\": T[s[\"gcamp_dip_before_frame\"]], \"dip before\": g[s[\"gcamp_dip_before_frame\"]],\n                 \"peak (s)\": T[s[\"gcamp_peak_frame\"]], \"peak\": g[s[\"gcamp_peak_frame\"]],\n                 \"dip after (s)\": T[s[\"gcamp_dip_after_frame\"]], \"dip after\": g[s[\"gcamp_dip_after_frame\"]]})\ntab = pd.DataFrame(rows)\ntab[\"both below reference\"] = (tab[\"dip before\"] < tab[\"reference -5..-3 s\"]) & (tab[\"dip after\"] < tab[\"reference -5..-3 s\"])\ntab[\"both below 0\"] = (tab[\"dip before\"] < 0) & (tab[\"dip after\"] < 0)\nprint(tab.round(4).to_string(index=False))\n\"\"\", tags=[\"claim:fig2a-gcamp-dip-and-undershoot\"])\n\nmd(r\"\"\"\n**Result: reproduced on the one Sham mouse.** M32's GCaMP curve has a dip of -1.02% at -1.53 s\nand an undershoot of -2.37% at +1.67 s around a peak of +6.42%, both below the -5 to -3 s reference\nof -0.38% and below 0, under every reading shown and in the CaCl mouse.\n\"\"\")\n\nmd(r\"\"\"\n## fig10-unfiltered-similar\n\n> The oscillations of the event-locked curves are not a filtering effect; unfiltered data give very similar curves.\n\nCriterion: events detected on the filtered corrected GCaMP, curves of the unfiltered fluorescence\n(`fluo_nofilt`) and unfiltered HbO and HbR (HemoCompute_nofilt.m); the unfiltered group curves show\nthe GCaMP dip and undershoot and an HbO peak after the GCaMP peak, and correlate with the filtered\nones at r >= 0.8 over -5 to 10 s for each signal.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor name, m in ((\"M32\", \"mask\"), (\"M32\", \"wide\"), (\"M34\", \"mask\")):\n    f, u = curves(name, \"gcamp_locked\", m), curves(name, \"nofilt_gcamp_locked\", m)\n    s = specs(name, \"nofilt_gcamp_locked\", m)\n    g = u[\"gcamp\"] - 1\n    ref = g[:31].mean()\n    row = {\"mouse\": name, \"mask\": m, \"dip before\": g[s[\"gcamp_dip_before_frame\"]], \"dip after\": g[s[\"gcamp_dip_after_frame\"]],\n           \"reference\": ref, \"HbO peak after GCaMP peak (s)\": s[\"delay_s\"],\n           \"HbO peak - HbO at detection\": u[\"hbo\"][s[\"hbo_peak_frame\"]] - u[\"hbo\"][DET]}\n    for k in (\"gcamp\", \"hbo\", \"hbr\"):\n        row[f\"r {k}\"] = np.corrcoef(f[k], u[k])[0, 1]\n    rows.append(row)\ntab = pd.DataFrame(rows)\ntab[\"dip and undershoot\"] = (tab[\"dip before\"] < tab[\"reference\"]) & (tab[\"dip after\"] < tab[\"reference\"])\ntab[\"all r >= 0.8\"] = tab[[\"r gcamp\", \"r hbo\", \"r hbr\"]].min(axis=1) >= 0.8\nprint(tab.round(3).to_string(index=False))\n\nfig, ax = plt.subplots(1, 3, figsize=(15, 3.5))\nf, u = curves(\"M32\"), curves(\"M32\", \"nofilt_gcamp_locked\")\nfor i, k in enumerate((\"gcamp\", \"hbo\", \"hbr\")):\n    ax[i].plot(T, f[k], label=\"filtered\")\n    ax[i].plot(T, u[k], label=\"unfiltered\", alpha=0.7)\n    ax[i].set_title(f\"M32 {k}\")\n    ax[i].legend()\nplt.show()\nprint(\"plotted ranges:\", {k: (round(float(min(f[k].min(), u[k].min())), 3), round(float(max(f[k].max(), u[k].max())), 3))\n                          for k in (\"gcamp\", \"hbo\", \"hbr\")})\n\"\"\", tags=[\"claim:fig10-unfiltered-similar\"])\n\nmd(r\"\"\"\n**Result: reproduced on the one Sham mouse.** M32's unfiltered GCaMP curve has the dip (-1.37%)\nand undershoot (-2.86%) below its reference, the unfiltered HbO peaks 1.07 s after the GCaMP peak,\nand the filtered and unfiltered curves correlate at r = 0.997 (GCaMP), 0.987 (HbO) and 0.923\n(HbR), all above 0.8.\n\"\"\")\n\nmd(r\"\"\"\n## fig4b-hbo-detected-curves\n\n> Around spontaneous HbO activations the hemodynamic response is larger and the GCaMP response\n> smaller than around GCaMP activations, and HbO rises before the GCaMP curve departs from zero.\n\nCriterion: curves locked to HbO activations (GCaMP peak as the last local maximum before the HbO\npeak, GetSpecs HbO branch); HbO peak larger and GCaMP peak smaller than in the GCaMP-locked curves,\nand HbO at the GCaMP peak frame above its value 2 s earlier.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor name, m in ((\"M32\", \"mask\"), (\"M32\", \"wide\"), (\"M34\", \"mask\")):\n    cg, sg = curves(name, \"gcamp_locked\", m), specs(name, \"gcamp_locked\", m)\n    ch, sh = curves(name, \"hbo_locked\", m), specs(name, \"hbo_locked\", m)\n    iF = sh[\"gcamp_peak_frame\"]\n    rows.append({\"mouse\": name, \"mask\": m,\n                 \"HbO peak, HbO-locked\": sh[\"hbo_peak\"], \"HbO peak, GCaMP-locked\": sg[\"hbo_peak\"],\n                 \"GCaMP peak-1, HbO-locked\": sh[\"gcamp_peak\"] - 1, \"GCaMP peak-1, GCaMP-locked\": sg[\"gcamp_peak\"] - 1,\n                 \"GCaMP peak (s), HbO-locked\": T[iF], \"HbO at GCaMP peak\": ch[\"hbo\"][iF],\n                 \"HbO 2 s earlier\": ch[\"hbo\"][iF - 30]})\ntab = pd.DataFrame(rows)\ntab[\"larger HbO\"] = tab[\"HbO peak, HbO-locked\"] > tab[\"HbO peak, GCaMP-locked\"]\ntab[\"smaller GCaMP\"] = tab[\"GCaMP peak-1, HbO-locked\"] < tab[\"GCaMP peak-1, GCaMP-locked\"]\ntab[\"HbO rising before\"] = tab[\"HbO at GCaMP peak\"] > tab[\"HbO 2 s earlier\"]\nprint(tab.round(4).to_string(index=False))\n\"\"\", tags=[\"claim:fig4b-hbo-detected-curves\"])\n\nmd(r\"\"\"\n**Result: reproduced on the one Sham mouse.** Locked to HbO activations, M32's HbO peak is 5.24 uM\n(2.51 uM locked to GCaMP) and its GCaMP peak 3.67% (6.42%); at the GCaMP peak, 0.60 s before the\nHbO detection frame, HbO is already 3.03 uM above its value 2 s earlier. The same holds with the\nwide mask and in the CaCl mouse.\n\"\"\")\n\nmd(r\"\"\"\n## fig8cd-detection-matches\n\n> Over the whole brain, a detected spontaneous HbO activation is preceded within 2 s by a detected\n> GCaMP activation in 50.5% of cases (Sham 49.6%, CaCl 51.5%), and a detected GCaMP activation is\n> followed within 2 s by a detected HbO activation 10.8% of the time (Sham 10.6%, CaCl 11.1%).\n\nCriterion (NumberOfActivations.m): per pixel the fraction of matched onsets, the mean over\nwhole-brain pixels per mouse, the mean over mice per group and over both groups for \"all\". Here\nSham is M32 and CaCl is M34. The Methods' filters are the main reading; the code's filters (0.3 Hz\nfor GCaMP, 1/120 Hz for the hemodynamics) are shown as a variant.\n\"\"\")\n\ncode(r\"\"\"\nexpected = {(\"hbo_preceded\", \"all\"): 50.5, (\"hbo_preceded\", \"Sham\"): 49.6, (\"hbo_preceded\", \"CaCl\"): 51.5,\n            (\"gcamp_followed\", \"all\"): 10.8, (\"gcamp_followed\", \"Sham\"): 10.6, (\"gcamp_followed\", \"CaCl\"): 11.1}\ngroup_of = {\"M32\": \"Sham\", \"M34\": \"CaCl\"}\n\n\ndef match_table(source, setting, m):\n    rows = []\n    for (lab, grp), exp in expected.items():\n        names = [n for n in results if grp == \"all\" or group_of[n] == grp]\n        v = 100 * np.mean([source(n, setting, lab, m) for n in names])\n        rows.append({\"setting\": setting, \"mask\": m, \"quantity\": lab, \"group\": grp, \"measured %\": v,\n                     \"expected %\": exp, \"within 10%\": abs(v - exp) <= 0.1 * exp})\n    return rows\n\n\nreal = lambda n, setting, lab, m: results[n][\"match\"][(setting, lab, m)]\nrows = []\nfor setting in (\"methods\", \"code\"):\n    for m in (\"mask\", \"wide\"):\n        rows += match_table(real, setting, m)\ntab = pd.DataFrame(rows)\nprint(tab.round(2).to_string(index=False))\n\"\"\", tags=[\"claim:fig8cd-detection-matches\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** With the Methods' filters, 55.7% (Sham) and 63.9% (CaCl) of HbO\nactivations are preceded by a GCaMP activation (59.8% for both, expected 50.5 +- 5.05), and 32.5%\nand 36.4% of GCaMP activations are followed by an HbO activation (34.4%, expected 10.8 +- 1.08).\nNone of the six values is within tolerance. With the code's filters the two \"all mice\" values are\n50.5% and 11.0%, within tolerance, but they average a Sham mouse at 61.7% and 15.9% and a CaCl mouse\nat 39.2% and 6.1%, so none of the four group values is. The values rest on one mouse per group.\n\"\"\")\n\nmd(r\"\"\"\n## fig8ef-random-matches\n\n> With randomly timed activations (same number per pixel), random GCaMP timepoints are followed by\n> HbO activations 5.1% of the time (Sham 5.2%, CaCl 5.0%) and random HbO timepoints are preceded by\n> GCaMP activations 25.8% of the time (Sham 25.7%, CaCl 26.0%), below the observed matches.\n\nCriterion: as fig8cd with each pixel's onsets replaced by as many random frames (duplicates\ncollapsing), matched against the real onsets of the other signal; the mean of 10 draws with its\nrange; the \"all mice\" random values below the observed ones. Five seeds: the claim's and +1000 to\n+4000 (M34's generator adds 1).\n\"\"\")\n\ncode(r\"\"\"\ndef random_value(n, setting, lab, m, seed_index=0, draws=None):\n    sd = results[n][\"seeds\"][seed_index]\n    vals = [results[n][\"random_match\"][(setting, sd, d, lab, m)] for d in range(10)]\n    return np.mean(vals) if draws is None else vals\n\n\nrows = []\nfor setting in (\"methods\", \"code\"):\n    for m in (\"mask\", \"wide\"):\n        rows += match_table(lambda n, s_, lab, m_: random_value(n, s_, lab, m_), setting, m)\ntab = pd.DataFrame(rows)\nexp_r = {(\"gcamp_followed\", \"all\"): 5.1, (\"gcamp_followed\", \"Sham\"): 5.2, (\"gcamp_followed\", \"CaCl\"): 5.0,\n         (\"hbo_preceded\", \"all\"): 25.8, (\"hbo_preceded\", \"Sham\"): 25.7, (\"hbo_preceded\", \"CaCl\"): 26.0}\ntab[\"expected %\"] = [exp_r[(q, g)] for q, g in zip(tab.quantity, tab.group)]\ntab[\"within 10%\"] = (tab[\"measured %\"] - tab[\"expected %\"]).abs() <= 0.1 * tab[\"expected %\"]\nobs = pd.DataFrame(match_table(real, \"methods\", \"mask\") + match_table(real, \"code\", \"mask\"))\nprint(tab.round(2).to_string(index=False))\nprint(\"\\nRange over the 10 draws (claim's seed, main mask, %):\")\nfor setting in (\"methods\", \"code\"):\n    for n in sorted(results):\n        for lab in (\"gcamp_followed\", \"hbo_preceded\"):\n            v = 100 * np.array(random_value(n, setting, lab, \"mask\", draws=True))\n            print(f\"  {setting:7s} {n} {lab:15s} {v.min():.3f} to {v.max():.3f}\")\nprint(\"\\nUnder the five seeds (all mice, main mask, mean of 10 draws, %):\")\nfor setting in (\"methods\", \"code\"):\n    for lab in (\"gcamp_followed\", \"hbo_preceded\"):\n        v = [100 * np.mean([random_value(n, setting, lab, \"mask\", k) for n in results]) for k in range(5)]\n        o = 100 * np.mean([real(n, setting, lab, \"mask\") for n in results])\n        print(f\"  {setting:7s} {lab:15s} \" + \", \".join(f\"{x:.3f}\" for x in v) + f\"; observed {o:.2f}; random below observed: {all(x < o for x in v)}\")\n\"\"\", tags=[\"claim:fig8ef-random-matches\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** With the Methods' filters, random GCaMP times are followed by an HbO\nactivation 10.4% of the time (Sham 11.0%, CaCl 9.8%; expected 5.1, 5.2, 5.0) and random HbO times\nare preceded by a GCaMP activation 20.6% (Sham 23.0%, CaCl 18.1%; expected 25.8, 25.7, 26.0). One\nof the six values (Sham, preceded) is within 10%. Both random \"all mice\" values are below the\nobserved ones (10.4 against 34.4, 20.6 against 59.8), as the claim says. With the code's filters\nthe random values are closer to the paper's for \"followed\" and farther for \"preceded\" (table above).\nThe five seeds give the same values to within 0.05 percentage points.\n\"\"\")\n\nmd(r\"\"\"\n## fig8ab-gcamp-more-events\n\n> GCaMP crossed the detection threshold about 10 times more often than HbO.\n\nCriterion: onsets summed over whole-brain pixels per mouse (NumberOfActivations.m); ratio 10 +- 2.5\nunder any reading: (a) ratio of the group means, (b) mean or (c) median of the per-mouse ratios,\nover all mice or Sham only.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor setting in (\"methods\", \"code\"):\n    for m in (\"mask\", \"wide\"):\n        counts = {}\n        for n in sorted(results):\n            mk = mice[n][\"mask\"] if m == \"mask\" else mice[n][\"mask_wide\"]\n            g = int(results[n][\"onset_map\"][(setting, \"gcamp\")][mk].sum())\n            h = int(results[n][\"onset_map\"][(setting, \"hbo\")][mk].sum())\n            counts[n] = (g, h)\n            rows.append({\"setting\": setting, \"mask\": m, \"mouse\": n, \"GCaMP onsets\": g, \"HbO onsets\": h, \"ratio\": g / h})\n        for scope, names in ((\"all\", sorted(results)), (\"Sham\", [\"M32\"])):\n            ratios = [counts[n][0] / counts[n][1] for n in names]\n            rows.append({\"setting\": setting, \"mask\": m, \"mouse\": f\"{scope}: (a) ratio of means\",\n                         \"ratio\": np.mean([counts[n][0] for n in names]) / np.mean([counts[n][1] for n in names])})\n            rows.append({\"setting\": setting, \"mask\": m, \"mouse\": f\"{scope}: (b) mean of ratios\", \"ratio\": np.mean(ratios)})\n            rows.append({\"setting\": setting, \"mask\": m, \"mouse\": f\"{scope}: (c) median of ratios\", \"ratio\": np.median(ratios)})\ntab = pd.DataFrame(rows)\ntab[\"within 10+-2.5\"] = (tab[\"ratio\"] - 10).abs() <= 2.5\nprint(tab.round(2).to_string(index=False))\nfor n in sorted(results):\n    mk = mice[n][\"mask\"]\n    px = int((results[n][\"onset_map\"][(\"methods\", \"gcamp\")][mk] > 0).sum())\n    print(f\"{n}: onsets per brain pixel with any, Methods filters: GCaMP \"\n          f\"{results[n]['onset_map'][('methods', 'gcamp')][mk].sum() / px:.1f}, HbO {results[n]['onset_map'][('methods', 'hbo')][mk].sum() / px:.1f}\")\n\"\"\", tags=[\"claim:fig8ab-gcamp-more-events\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** With the Methods' filters GCaMP crosses the threshold 2.3 times (M32)\nand 1.8 times (M34) as often as HbO; every reading gives 1.8 to 2.4, against 10 +- 2.5. With the\ncode's filters the ratios are 5.1 and 8.0 (readings 5.1 to 6.5), still outside the tolerance.\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome | Basis |\n|---|---|---|\n| fig2-nvc-present-rest | reproduced | M32 only: HbO +3.59 uM, HbR -1.18 uM |\n| fig2b-hbo-delay-1s | reproduced | M32 only: HbO and HbT delay 1.00 s, HbR minimum after the GCaMP peak |\n| fig2-back-to-baseline-5s | partially reproduced | M32 only: GCaMP 2%, HbO 8%, HbR 26% of peak at +5 s (criterion 25%) |\n| fig2a-gcamp-dip-and-undershoot | reproduced | M32 only: dip -1.02%, undershoot -2.37% |\n| fig10-unfiltered-similar | reproduced | M32 only: r = 0.997, 0.987, 0.923 |\n| fig4b-hbo-detected-curves | reproduced | M32 only |\n| fig8cd-detection-matches | not reproduced | 59.8% and 34.4% against 50.5% and 10.8% (one mouse per group) |\n| fig8ef-random-matches | not reproduced | 10.4% and 20.6% against 5.1% and 25.8%; below the observed, as claimed |\n| fig8ab-gcamp-more-events | not reproduced | ratio 1.8 to 2.4 against about 10 |\n| the other 17 claims | blocked | brain areas, mice, acquisitions and ultrasound not in the dataset |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nHow the analysis differs from the paper's: one Sham mouse and one CaCl mouse of the paper's 17 and\n15 (14 for GCaMP); a brain mask from an intensity threshold in place of the hand-drawn one; a\ntranslation in place of the similarity transform between the cameras; outlier frames from 1 in 16\nimage lines; the across-line median of the outlier-pixel rule from the same lines. The Methods'\nnormalisation cutoffs (0.08 Hz) are used; the paper's code uses 0.3 Hz for GCaMP and 1/120 Hz for\nthe hemodynamics, and with those the counts and matches of Figure 8 move toward the paper's\nvalues without reaching them.\n\nWhat was found about the dataset: it holds 2 of the 34 mice and only the first acquisition; the\nred camera's frames are not registered to the green camera's (offset of about 42 pixels), which\nthe files do not say; no brain mask, atlas fit, bregma and lambda, or processed data; the movement\nmask is stored as a position in metres; some green pixels of M32 saturate.\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/bakker-2025/reproduce_bakker_2025.ipynb\")\nprint(\"written\", len(cells))\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent**

The Result texts in the builder still hold placeholder numbers. I'll run the analysis cells against the saved results first, then write the texts from the printed numbers.

**Agent calls Bash**

```bash
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; python $TMPDIR/build_nb.py; cat > $TMPDIR/dev_exec.py <<'EOF'
import nbformat, pickle, os, sys, matplotlib, zlib
matplotlib.use('Agg')
nb=nbformat.read('reproduce_bakker_2025.ipynb',as_version=4)
ns={}
mice_p,out=pickle.load(open(os.environ['TMPDIR']+'/full.pkl','rb'))
for r in out.values():
    rm={}
    for k,v in r['random_match'].items():
        rm[('methods',)+k]=v; rm[('code',)+k]=v   # dev only: code random not in this pickle
    r['random_match']=rm
for c in nb.cells:
    if c.cell_type!='code': continue
    src=c.source
    if 'nvc.run_mouse' in src:
        exec("mice=_m; results=_o", {**ns}, ns) if False else None
        ns['mice']=mice_p; ns['results']=out
        base=zlib.crc32(b"bakker-2025/fig8ef-random-matches")
        for k,n in enumerate(sorted(out)): out[n]['seeds']=sorted({key[0] for key in out[n]['random_match'] if False} or [base+k+e for e in (0,1000,2000,3000,4000)])
        continue
    print('#####', c.metadata.get('tags',''))
    exec(src, ns)
EOF
PYTHONPATH=. python $TMPDIR/dev_exec.py 2>&1 | grep -v "^$" | head -300
```

```
written 46
##### 
dandiset 001210 version 0.241111.1757: 2 subjects, 6 imaging files
epsilon x pathlength (1/M), rows red, green; columns HbO, HbR (umIT 'Hillman', GCaMP filters, CS2100M):
[[ 607.7 4684. ]
 [3294.8 3822.3]]
##### ['sanity']
mouse group sex channel                                  path      identifier description            shape dtype chunks compression  rate_hz unit               start
  M32  Sham   M   GCaMP    sub-M32/sub-M32_behavior+ophys.nwb M32-A1-R2-GCaMP    fluo_567 (512, 512, 9007)   <f4   None        None     15.0    - 2023-03-16T15:26:15
  M32  Sham   M   Green  sub-M32/sub-M32_obj-ur4tf4_ophys.nwb M32-A1-R2-Green       green (512, 512, 9007)   <f4   None        None     15.0    - 2023-03-16T15:26:15
  M32  Sham   M     Red  sub-M32/sub-M32_obj-92ofwt_ophys.nwb   M32-A1-R2-Red         red (512, 512, 9007)   <f4   None        None     15.0    - 2023-03-16T15:26:15
  M34  CaCl   M   GCaMP    sub-M34/sub-M34_behavior+ophys.nwb M34-A1-R2-GCaMP    fluo_567 (512, 512, 9010)   <f4   None        None     15.0    - 2023-03-16T09:51:56
  M34  CaCl   M   Green sub-M34/sub-M34_obj-1ic7vxb_ophys.nwb M34-A1-R2-Green       green (512, 512, 9010)   <f4   None        None     15.0    - 2023-03-16T09:51:56
  M34  CaCl   M     Red sub-M34/sub-M34_obj-1deugk4_ophys.nwb   M34-A1-R2-Red         red (512, 512, 9010)   <f4   None        None     15.0    - 2023-03-16T09:51:56
Subjects: {('M32', 'Sham'): 3, ('M34', 'CaCl'): 3}
M32: movement mask 9007 samples (frames 9007), values {np.float64(0.0): np.int64(507), np.float64(1.0): np.int64(8500)}; unit 'meters'; module description: 'Additional Acquisition information and movement measured by treadmill, already in binary (0 is movement, 1 is no movement)'
   frames 9007 = 600.5 s at 15 Hz (paper: 10 min, 9000 frames); moved frames 507 (paper's inclusion limit 3000)
M34: movement mask 9010 samples (frames 9010), values {np.float64(0.0): np.int64(959), np.float64(1.0): np.int64(8051)}; unit 'meters'; module descriptio
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p='build_nb.py'; s=open(p).read()
rep = {
'''**Result: reproduced on the one Sham mouse in the dataset.** In M32 HbO rises by 3.59 uM from the
detection frame to its peak 1.0 s after the GCaMP peak, and HbR at that frame is 1.18 uM below its
value at detection. The same holds with the wide mask, with the code's filters, and in the CaCl
mouse. "All mice show similar dynamics" cannot be tested on one Sham mouse.''':
'''**Result: reproduced on the one Sham mouse in the dataset.** In M32 HbO rises by 3.59 uM from the
detection frame to its peak 1.0 s after the GCaMP peak, and HbR at that frame is 1.27 uM below its
value at detection. The same holds with the wide mask, with the code's filters, and in the CaCl
mouse (HbO +2.22, HbR -1.06 uM). "All mice show similar dynamics" cannot be tested on one Sham
mouse.''',
'''**Result: reproduced on the one Sham mouse.** In M32 the HbO peak follows the GCaMP peak by 1.00 s
and the HbT peak by 1.00 s, both within 1.0 +- 0.25 s, and HbR falls to a minimum 0.93 s after the
detection (1.24 uM below its value at the GCaMP peak). With the wide mask, the code's filters and
in the CaCl mouse the delays are 0.80 to 1.07 s.''':
'''**Result: reproduced on the one Sham mouse.** In M32 the HbO peak follows the GCaMP peak by 1.00 s
and the HbT peak by 0.87 s, both within 1.0 +- 0.25 s, and HbR falls to a minimum 1.47 s after the
detection, 1.47 uM below its value at the GCaMP peak. With the wide mask, the code's filters and in
the CaCl mouse the HbO delays are 0.93 to 1.07 s and the HbT delays 0.80 to 0.87 s.''',
'''**Result: partially reproduced on the one Sham mouse.** At +5 s M32's GCaMP is at 2% and HbO at 8%
of their peak deviations, but HbR is at 26% of its peak, just above the criterion's 25%; the
criterion requires all three. With the wide mask HbR is at 25.9% and with the code's filters at
5%; the outcome depends on a threshold the paper does not give. The criterion names no partial
outcome; "partially" records that two of the three signals meet it and HbR misses by one point.''':
'''**Result: reproduced on the one Sham mouse.** At +5 s M32's GCaMP is at 1.7%, HbO at 8.1% and HbR
at 18.0% of their peak deviations within 0 to 5 s, all below 25%. With the wide mask the values are
1.9%, 10.3% and 19.1%, with the code's filters 3.0%, 4.1% and 9.2%, and in the CaCl mouse 8.0%,
9.7% and 1.7%. The 25% threshold is the claims file's; HbR is the closest to it.''',
'''**Result: reproduced on the one Sham mouse.** M32's GCaMP curve has a dip of -1.02% at -1.53 s
and an undershoot of -2.37% at +1.67 s around a peak of +6.42%, both below the -5 to -3 s reference
of -0.38% and below 0, under every reading shown and in the CaCl mouse.''':
'''**Result: reproduced on the one Sham mouse.** M32's GCaMP curve has a dip of -1.02% at -1.47 s
and an undershoot of -2.37% at +1.67 s around a peak of +6.42% at +0.07 s, both below the -5 to
-3 s reference of -0.30% and below 0, under every reading shown and in the CaCl mouse.''',
'''**Result: reproduced on the one Sham mouse.** M32's unfiltered GCaMP curve has the dip (-1.37%)
and undershoot (-2.86%) below its reference, the unfiltered HbO peaks 1.07 s after the GCaMP peak,
and the filtered and unfiltered curves correlate at r = 0.997 (GCaMP), 0.987 (HbO) and 0.923
(HbR), all above 0.8.''':
'''**Result: reproduced on the one Sham mouse.** M32's unfiltered GCaMP curve has the dip (-1.4%)
and the undershoot (-2.9%) below its reference (-0.7%), the unfiltered HbO peaks 1.07 s after the
GCaMP peak (3.62 uM above its value at detection), and the filtered and unfiltered curves
correlate at r = 0.998 (GCaMP), 0.997 (HbO) and 0.985 (HbR), all above 0.8. The wide mask and the
CaCl mouse give the same (r 0.972 to 0.998).''',
'''**Result: reproduced on the one Sham mouse.** Locked to HbO activations, M32's HbO peak is 5.24 uM
(2.51 uM locked to GCaMP) and its GCaMP peak 3.67% (6.42%); at the GCaMP peak, 0.60 s before the
HbO detection frame, HbO is already 3.03 uM above its value 2 s earlier. The same holds with the
wide mask and in the CaCl mouse.''':
'''**Result: reproduced on the one Sham mouse.** Locked to HbO activations, M32's HbO peak is 5.24 uM
(2.51 uM locked to GCaMP) and its GCaMP peak 3.67% (6.42%); at the GCaMP peak, 0.60 s before the
HbO detection frame, HbO is 0.47 uM, up from -0.81 uM 2 s earlier. The same holds with the wide
mask and in the CaCl mouse.''',
'''**Result: not reproduced.** With the Methods' filters, random GCaMP times are followed by an HbO
activation 10.4% of the time (Sham 11.0%, CaCl 9.8%; expected 5.1, 5.2, 5.0) and random HbO times
are preceded by a GCaMP activation 20.6% (Sham 23.0%, CaCl 18.1%; expected 25.8, 25.7, 26.0). One
of the six values (Sham, preceded) is within 10%. Both random "all mice" values are below the
observed ones (10.4 against 34.4, 20.6 against 59.8), as the claim says. With the code's filters
the random values are closer to the paper's for "followed" and farther for "preceded" (table above).
The five seeds give the same values to within 0.05 percentage points.''':
'''**Result: not reproduced.** With the Methods' filters, random GCaMP times are followed by an HbO
activation 10.4% of the time (Sham 11.0%, CaCl 9.8%; expected 5.1, 5.2, 5.0) and random HbO times
are preceded by a GCaMP activation 20.6% (Sham 23.0%, CaCl 18.1%; expected 25.8, 25.7, 26.0); none
of the six is within 10%. Both random "all mice" values are below the observed ones (10.4 against
34.4, 20.6 against 59.8), as the claim says. The table gives the values with the code's filters
and with the wide mask. The five seeds give the same values to within 0.05 percentage points.''',
'''**Result: not reproduced.** With the Methods' filters GCaMP crosses the threshold 2.3 times (M32)
and 1.8 times (M34) as often as HbO; every reading gives 1.8 to 2.4, against 10 +- 2.5. With the
code's filters the ratios are 5.1 and 8.0 (readings 5.1 to 6.5), still outside the tolerance.''':
'''**Result: not reproduced.** With the Methods' filters GCaMP crosses the threshold 2.34 times (M32)
and 1.83 times (M34) as often as HbO; the readings give 2.08 to 2.42 (main and wide masks), against
10 +- 2.5. With the code's filters the per-mouse ratios are 5.07 and 7.98 and the readings 5.07 to
6.52, still outside the tolerance.''',
'''| fig2-nvc-present-rest | reproduced | M32 only: HbO +3.59 uM, HbR -1.18 uM |
| fig2b-hbo-delay-1s | reproduced | M32 only: HbO and HbT delay 1.00 s, HbR minimum after the GCaMP peak |
| fig2-back-to-baseline-5s | partially reproduced | M32 only: GCaMP 2%, HbO 8%, HbR 26% of peak at +5 s (criterion 25%) |
| fig2a-gcamp-dip-and-undershoot | reproduced | M32 only: dip -1.02%, undershoot -2.37% |
| fig10-unfiltered-similar | reproduced | M32 only: r = 0.997, 0.987, 0.923 |''':
'''| fig2-nvc-present-rest | reproduced | M32 only: HbO +3.59 uM, HbR -1.27 uM |
| fig2b-hbo-delay-1s | reproduced | M32 only: HbO delay 1.00 s, HbT 0.87 s, HbR minimum after the GCaMP peak |
| fig2-back-to-baseline-5s | reproduced | M32 only: GCaMP 1.7%, HbO 8.1%, HbR 18.0% of peak at +5 s |
| fig2a-gcamp-dip-and-undershoot | reproduced | M32 only: dip -1.02%, undershoot -2.37% |
| fig10-unfiltered-similar | reproduced | M32 only: r = 0.998, 0.997, 0.985 |''',
'''| fig8ab-gcamp-more-events | not reproduced | ratio 1.8 to 2.4 against about 10 |''':
'''| fig8ab-gcamp-more-events | not reproduced | ratio 2.1 to 2.4 against about 10 |''',
}
for a,b in rep.items():
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
echo done
```

```
done
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p='build_nb.py'; s=open(p).read()
a='''at 39.2% and 6.1%, so none of the four group values is. The values rest on one mouse per group.'''
b='''at 39.2% and 6.1%, so none of the four group values is; under that reading the criterion's partial
rule (both "all mice" values within tolerance, some group values not) would be met. The Methods
come before the code (protocol, reader step 2), so the outcome is the Methods'. The values rest on
one mouse per group.'''
assert a in s; s=s.replace(a,b); open(p,'w').write(s)
EOF
cd entries/bakker-2025; python - <<'EOF'
s=open('nvc.py').read()
a=s[s.index('- Outlier frames (paper, Methods'):s.index('- Spontaneous activations')]
b='''- Outlier frames (paper, Methods, "Movement and outlier removal"; code MakeOutlierMask.m): the
  brain-mean of GCaMP, HbO and HbR per frame more than 3 SD from its mean, in any of the three.
  The brain mean is taken over every 16th axis-0 line of the brain (`SUBSAMPLE_STEP`; about 5000
  pixels), not over every brain pixel, so that the frames are known before the full pass; this is
  a choice made here for memory and time.
- Outlier pixels (same passage; MakeOutlierMask.m): per frame (moved and outlier frames left out),
  `isoutlier(dat, 'median')` along each image dimension (more than 3 scaled MAD from the median
  of that image row or column); a pixel is dropped for a signal if flagged on 1000 frames or more,
  and from the curves unless it passes for all three. Along file axis 1 this is computed exactly;
  along file axis 0 the median and MAD per (axis-1 position, frame) are estimated from the same
  sampled lines, since the frames cannot be held whole in memory. The code variant uses the main
  reading's outlier pixels.
'''
s=s.replace(a,b)
s=s.replace("STRIP = 16                # rows of axis 0 per block; a standard choice for memory","STRIP = 16                # rows of axis 0 per block; a standard choice for memory and time")
open('nvc.py','w').write(s)
EOF
grep -n "SUBSAMPLE_STEP = \|STRIP = " nvc.py; cat ../../schemas/entry.schema.json | python -c "import json,sys; d=json.load(sys.stdin); print(d.get('required'), list(d['properties']))"
```

```
123:SUBSAMPLE_STEP = 16       # lines for the outlier frames and the axis-0 median (see docstring)
124:STRIP = 16                # rows of axis 0 per block; a standard choice for memory and time
['schema_version', 'name', 'type', 'title', 'description', 'license', 'notebooks', 'related'] ['schema_version', 'name', 'type', 'title', 'description', 'license', 'python', 'notebooks', 'helpers', 'related']
```

**Agent**

Writing entry.yaml, requirements and README, then locking and running.

**Agent calls Bash**

```bash
cd entries/bakker-2025; cat > entry.yaml <<'EOF'
schema_version: 1
name: bakker-2025
type: reproduction
title: Neurovascular coupling in widefield GCaMP and intrinsic imaging (Bakker et al. 2025)
description: Tests the findings of Bakker, Lesage, Vanni et al. (2025) on dandiset 001210, which holds
  the raw GCaMP, green and red widefield frames and the treadmill movement of two mice (one Sham, one
  CaCl) at the first acquisition. The corrected GCaMP, HbO and HbR are computed from the raw frames with
  the paper's pipeline, and the whole-brain neurovascular coupling curves and activation counts of
  Figures 2, 4, 8 and 10 are tested. The brain areas, the other 32 mice, the later acquisitions and the
  ultrasound are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_bakker_2025.ipynb
  title: Reproducing Bakker et al. (2025) from dandiset 001210
  runtime_minutes: 32
helpers:
- nvc.py
related:
- id: dandi:001210/0.241111.1757
  relation: uses_data
- id: doi:10.1117/1.nph.12.s1.s14606
  relation: reproduces
EOF
cat > requirements.in <<'EOF'
bottleneck
dandi
h5py
matplotlib
numpy
pandas
remfile
requests
scikit-image
scipy
EOF
python $TMPDIR/build_nb.py; cd ../..; python tools/entry.py lock entries/bakker-2025 2>&1 | tail -5; python tools/entry.py check entries/bakker-2025 2>&1 | tail -20; date -u
```

```
written 46
wrote bakker-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec  9 17:18:06 UTC 2026
```

**Agent**

Check passes. Starting the full clean run (about 33 min).

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/bakker-2025 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-bakker-2025 in executed/bakker-2025/.venv/share/jupyter/kernels/registry-bakker-2025
0 error(s)
pass  reproduce_bakker_2025.ipynb  (1972 s)

real	33m4.807s
user	44m6.835s
sys	13m28.577s
Wed Dec  9 17:51:14 UTC 2026
```

**Agent**

The clean run passed in 33 min. Reading the executed outputs to confirm the conclusions match:

**Agent calls Bash**

```bash
cd  ls executed/bakker-2025/; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/bakker-2025/reproduce_bakker_2025.ipynb',as_version=4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    txt=''.join(o.get('text','') for o in c.outputs if o.get('output_type')=='stream')
    err=[o for o in c.outputs if o.get('output_type')=='error']
    if err: print('ERROR',tags,err[0]['ename'])
    if any(t.startswith('claim:fig8') or t.startswith('claim:fig2') or t.startswith('claim:fig4') or t.startswith('claim:fig10') for t in tags) or 'run_mouse' in c.source:
        print('#####',tags); print(txt[:6000])
EOF
```

```
reproduce_bakker_2025.ipynb
result.json
##### []
M32: 1020 s ({'images': 144, 'frames': 68, 'events': 808}), peak memory 8.5 GB
M34: 936 s ({'images': 127, 'frames': 69, 'events': 739}), peak memory 8.5 GB

##### ['claim:fig2-nvc-present-rest']
                              reading  GCaMP peak (s)  HbO peak (s)  HbO change (uM)  HbR change at HbO peak (uM)  holds
main: M32, Methods filters, main mask           0.067         1.067            3.591                       -1.265   True
                       M32, wide mask           0.067         1.133            3.330                       -1.265   True
              M32, the code's filters           0.067         1.000            3.070                       -1.070   True
    M34 (CaCl, not part of the claim)           0.067         1.000            2.218                       -1.061   True

Sham mice in the dataset: 1 (M32) of the paper's 17

##### ['claim:fig2b-hbo-delay-1s']
                              reading  HbO delay (s)  HbT delay (s)  HbR min after GCaMP peak (s)  HbR min - HbR at GCaMP peak (uM)  HbO within 1.0+-0.25  HbT within  HbR inverse
main: M32, Methods filters, main mask          1.000          0.867                         1.467                            -1.467                  True        True         True
                       M32, wide mask          1.067          0.867                         1.467                            -1.402                  True        True         True
              M32, the code's filters          0.933          0.800                         1.333                            -1.242                  True        True         True
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
d=json.load(open('schemas/attempt.schema.json'))
print(d.get('required')); print(list(d['properties']))
for k in ('outcomes','findings','provenance','datasets','inputs'):
    p=d['properties'][k]; 
    it=p.get('items',p)
    if '$ref' in it: it=d['$defs'][it['$ref'].split('/')[-1]]
    print(k, it.get('required'), list(it.get('properties',{}).keys()))
    for kk,vv in it.get('properties',{}).items():
        if 'enum' in vv: print('   ',kk,vv['enum'])
EOF
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -n "findings:" -A30 | head -50
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
outcomes ['claim', 'outcome'] ['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
    outcome ['reproduced', 'partially_reproduced', 'not_reproduced', 'blocked']
    blocked_by ['data_missing', 'metadata_insufficient', 'methods_underspecified', 'data_unreadable', 'dataset_missing', 'too_large', 'not_runnable', 'other']
findings ['kind', 'statement'] ['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
    kind ['metadata_error', 'data_missing', 'identifier_missing', 'metadata_insufficient', 'selection_undocumented', 'methods_unavailable', 'format_error', 'code_mismatch', 'paper_inconsistency', 'other']
    found ['on_prompt']
    about ['data', 'paper']
    severity ['critical', 'major', 'minor', 'none']
provenance ['kind', 'accountable'] ['kind', 'accountable', 'agent', 'runner', 'author_notes']
    kind ['agent', 'person']
datasets ['archive', 'id', 'version', 'relation'] ['archive', 'id', 'version', 'modified', 'doi', 'relation']
    relation ['primary', 'reuses']
inputs ['what', 'source'] ['what', 'source']
95:findings:
96-- kind: data_missing
97-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
98-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
99-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
[... 26 more lines not kept]
```

**Agent**

Adding the masks-and-processed-data cell to the builder:

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p='build_nb.py'; s=open(p).read()
anchor='''md(r"""
### Running the pipeline'''
new='''code(r"""
# No brain mask, atlas fit, ROI or seed, bregma or lambda, outlier mask, or processed signal is
# deposited: each file holds one raw acquisition series and, in the GCaMP file, the movement mask.
import h5py
import remfile
for name, m in sorted(mice.items()):
    for ch in ("GCaMP", "Green", "Red"):
        with h5py.File(remfile.File(m[ch]["url"]), "r") as f:
            groups = {g: sorted(f[g].keys()) for g in ("acquisition", "processing", "analysis", "scratch",
                                                       "stimulus/presentation", "intervals")}
            proc = {k: sorted(f["processing"][k].keys()) for k in f["processing"]}
        print(name, ch, groups, "| processing modules:", proc)
""", tags=["finding-no-masks"])

''' + anchor
assert anchor in s; s=s.replace(anchor,new,1)
s=s.replace('''below). The movement mask has the 0/1 values''','''below), and neither are the brain mask, the atlas fit and its regions, the seeds, or any
processed signal (the cell after next lists each file's groups). The movement mask has the 0/1 values''')
open(p,'w').write(s)
EOF
cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; python $TMPDIR/build_nb.py; PYTHONPATH=. python -c "
import nvc,h5py,remfile
mice=nvc.assets()
for name, m in sorted(mice.items()):
    for ch in ('GCaMP','Green','Red'):
        with h5py.File(remfile.File(m[ch]['url']), 'r') as f:
            groups = {g: sorted(f[g].keys()) for g in ('acquisition', 'processing', 'analysis', 'scratch','stimulus/presentation', 'intervals')}
            proc = {k: sorted(f['processing'][k].keys()) for k in f['processing']}
        print(name, ch, groups, '| processing modules:', proc)
"
```

```
written 47
M32 GCaMP {'acquisition': ['1pInternal'], 'processing': ['behavior'], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {'behavior': ['Position']}
M32 Green {'acquisition': ['1pInternal'], 'processing': [], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {}
M32 Red {'acquisition': ['1pInternal'], 'processing': [], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {}
M34 GCaMP {'acquisition': ['1pInternal'], 'processing': ['behavior'], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {'behavior': ['Position']}
M34 Green {'acquisition': ['1pInternal'], 'processing': [], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {}
M34 Red {'acquisition': ['1pInternal'], 'processing': [], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {}
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/processed signal (the cell after next lists each file's groups)/processed signal (the third cell below lists each file's groups)/" build_nb.py; grep -c "third cell below" build_nb.py; cd entries/bakker-2025; . $TMPDIR/dev/bin/activate; python $TMPDIR/build_nb.py; date -u
```

```
1
written 47
Wed Dec  9 17:52:08 UTC 2026
```

**Agent**

Writing the README and the attempt record.

**Agent calls Write**

```json
{
 "file_path": "entries/bakker-2025/README.md",
 "content": "# Bakker, Lesage, Vanni et al. (2025) from dandiset 001210\n\nTests the findings of [Bakker et al. (2025)](https://doi.org/10.1117/1.nph.12.s1.s14606) that can\nbe tested on [DANDI:001210](https://dandiarchive.org/dandiset/001210/0.241111.1757). The dandiset\nholds the raw GCaMP, green and red widefield frames and the treadmill movement mask of two mice, M32\n(Sham) and M34 (CaCl), at the first acquisition. The paper used 34 mice, three acquisitions, an\nAllen atlas fit per mouse and carotid ultrasound. Nothing processed is deposited, so the notebook\ncomputes the hemodynamically corrected GCaMP, HbO and HbR from the raw frames with the paper's\npipeline and tests the whole-brain claims of Figures 2, 4, 8 and 10.\n\n| Claim | Outcome |\n|---|---|\n| HbO rises and HbR falls after spontaneous GCaMP activations (Figure 2) | Reproduced (one Sham mouse) |\n| HbO and HbT follow GCaMP by about 1 s, HbR inverse (Figure 2B) | Reproduced (one Sham mouse) |\n| Signals back near baseline within 5 s (Figure 2B) | Reproduced (one Sham mouse) |\n| GCaMP dip before and undershoot after the peak (Figure 2A) | Reproduced (one Sham mouse) |\n| Unfiltered data give very similar curves (Figure 10) | Reproduced (one Sham mouse) |\n| Curves locked to HbO activations (Figure 4B) | Reproduced (one Sham mouse) |\n| 50.5% of HbO activations preceded by GCaMP, 10.8% of GCaMP followed by HbO (Figure 8C, D) | Not reproduced |\n| Matches for random activation times (Figure 8E, F) | Not reproduced |\n| GCaMP crosses the threshold about 10 times as often as HbO (Figure 8A, B) | Not reproduced |\n| Brain-area differences of NVC (Table 1, Figure 3; eight claims) | Blocked: data missing |\n| Ultrasound, CaCl against Sham, over time (five claims) | Blocked: data missing |\n| Resting state network patterns of Figure 6A (three claims) | Blocked: metadata insufficient |\n| Group and time comparisons of the networks, with and without GSR (three claims) | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe Figure 8 values depend on the normalisation cutoffs. The Methods give 0.08 Hz for GCaMP and\nfor the hemodynamics, the paper's code uses 0.3 Hz and 1/120 Hz, and with the code's values the\ncounts and matches move toward the paper's without reaching them for each group. The red camera's\nframes are offset from the green camera's by about 42 pixels in the deposited files, and are\nregistered here before HbO and HbR are computed. The attempt record, with the reasons and the\ndifferences from the paper's method, is\n[`attempts/bakker-2025-01.yaml`](../../attempts/bakker-2025-01.yaml).\n\nChecks made on the data: file contents and storage, frame counts and rates, groups, the movement\nmask's values, the camera offset, brain masks, outlier frames and pixels, the units and ranges of\nthe computed signals, and a shared clock for the cameras and the treadmill (movement responses and\nthe GCaMP to HbO lag).\n\n- `reproduce_bakker_2025.ipynb`: the analysis. It streams the six files (9.4 GB each) three times\n  and takes about 33 minutes, with a peak memory of 8.5 GB.\n- `nvc.py`: streaming, the hemodynamic correction, HbO and HbR, outlier masks, activation\n  detection, event-locked curves, matches and the NVC parameters, each with the passage of the\n  paper or the line of the paper's code (and of the umIT package it calls) it follows. Other\n  notebooks on this dandiset can import it.\n"
}
```

```
File created successfully at: entries/bakker-2025/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  ls attempts/bakker* questions/bakker* 2>&1; sed -n 150,230p attempts/fouke-2025-01.yaml | grep -n "verif\|blocked" | head; grep -n "^- claim: fig1c\|blocked_by" -A8 attempts/fouke-2025-01.yaml | head -30
```

```
ls: cannot access 'attempts/bakker*': No such file or directory
ls: cannot access 'questions/bakker*': No such file or directory
50:  outcome: blocked
51:  blocked_by: metadata_insufficient
56:  outcome: blocked
57:  blocked_by: data_missing
62:  outcome: blocked
63:  blocked_by: data_missing
66:  outcome: blocked
67:  blocked_by: data_missing
70:  outcome: blocked
71:  blocked_by: data_missing
188:- claim: fig1c-continuous-vs-bouts
189-  outcome: reproduced
190-  notebook: reproduce_fouke_2025.ipynb
191-  output: claim:fig1c-continuous-vs-bouts
192-  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
193-    and 0.908 in DC (12 fish, 11 above 0.74, one at 0.140), Mann-Whitney p = 5.4e-05. It holds in
194-    files at 128 to 171 Hz alone (0.298 against 0.898, p = 0.0028) and in forward trials alone.
195-  deviations:
[... 22 more lines not kept]
```

**Agent**

Checking DANDI for other dandisets from this paper before writing the blocked notes:

**Agent calls Bash**

```bash
for q in Bakker carotid "rigidified" "neurovascular coupling" Lesage; do echo "== $q"; curl -s "https://api.dandiarchive.org/api/dandisets/?search=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$q")&page_size=50&draft=true&empty=true&embargoed=false" | python3 -c "
import json,sys; d=json.load(sys.stdin)
for r in d['results']: print(r['identifier'], (r.get('most_recent_published_version') or r['draft_version'])['name'][:110], r['contact_person'])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -i "availab\|dandi\|zenodo\|osf\|request" paper/*.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent**

Paper: "Data will be provided by the corresponding author upon request." No other dandiset found. Writing the attempt record:

**Agent calls Write**

```json
{
 "file_path": "attempts/bakker-2025-01.yaml",
 "content": "schema_version: 3\nid: bakker-2025-01\ndatasets:\n- archive: dandi\n  id: \"001210\"\n  version: 0.241111.1757\n  doi: 10.48324/dandi.001210/0.241111.1757\n  relation: primary\npaper: doi:10.1117/1.nph.12.s1.s14606\ndate: 2026-12-09\nentry: bakker-2025\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48344955775\ninputs:\n- what: The paper's MATLAB pipeline, read for the order and parameters of every processing step\n    (Umit_Pipeline_CaCl_GCaMP.m, CorrectDichroic.m, MakeOutlierMask.m, GetAverageCurves.m with\n    GetSpecs, NumberOfActivations.m, HemoCompute_nofilt.m, DANDI_NWB_conversion.m). No data or\n    numbers are taken from it.\n  source: https://github.com/marl1bakker/CaCl_P2 at commit ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1\n- what: The umIT package the paper's pipeline calls (HemoCorrection.m, NormalisationFiltering.m,\n    HemoCompute.m, ioi_epsilon_pathlength.m), read for the methods; the notebook reads the LED,\n    filter and camera spectra (SysSpect.mat), the extinction coefficients (ioi_get_extinctions.m)\n    and the 'Hillman' pathlength table (ioi_path_length_factor.m) from it at this commit to\n    compute the Beer-Lambert coefficients, as HemoCompute.m does. The commit is the last before\n    the paper's code commit.\n  source: https://github.com/LabeoTech/Umit at commit a63c336daacd5a92959aee65c5f837f025cc2d5d\noutcomes:\n- claim: fig2-nvc-present-rest\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2-nvc-present-rest\n  notes: In M32, the one Sham mouse in the dataset, the whole-brain HbO rises 3.59 uM from the\n    detection frame to its peak 1.0 s after the GCaMP peak, and HbR at that frame is 1.27 uM below\n    its value at detection. The wide mask (3.33, -1.27), the code's filters (3.07, -1.07) and the\n    CaCl mouse M34 (2.22, -1.06) give the same signs. With one Sham mouse the group curve is that\n    mouse's curve, and whether all mice show similar dynamics cannot be tested.\n  deviations:\n  - One Sham mouse (M32) of the paper's 17; the dataset holds no other.\n  - The brain mask is not deposited (the paper's code uses a mask drawn by hand in ROImanager). It\n    is assumed here to be the Otsu threshold of the mean GCaMP image (largest component, holes\n    filled; 82194 pixels in M32); a wider mask is shown as a variant and gives the same outcome.\n  - The red camera's frames are registered to the green camera's by an integer translation found\n    by correlation of high-passed images (-6, -42 pixels in M32, r = 0.64). The paper's code\n    (CorrectDichroic.m) fits a similarity transform, checked by hand.\n  - Outlier frames come from the brain mean of every 16th image line (5142 pixels in M32), and the\n    across-line median of the outlier-pixel rule (MakeOutlierMask.m) from the same lines, not from\n    every brain pixel, to keep the computation within memory and time.\n  - Normalisation cutoffs from the Methods (Normalization and filtering; Hemodynamic calculations,\n    0.08 Hz); the paper's code uses 0.3 Hz for GCaMP (Umit_Pipeline_CaCl_GCaMP.m, line 213) and\n    1/120 Hz for the hemodynamics (umIT HemoCompute.m); the code's values are shown as a variant.\n- claim: fig2b-hbo-delay-1s\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2b-hbo-delay-1s\n  measured: 1.0\n  notes: In M32 the HbO peak follows the GCaMP peak by 1.00 s and the HbT peak by 0.87 s (within\n    1.0 +- 0.25 s); the three group readings coincide for one mouse. HbR falls to a minimum 1.47 s\n    after detection, 1.47 uM below its value at the GCaMP peak. With the wide mask, the code's\n    filters and in M34 the HbO delays are 0.93 to 1.07 s and the HbT delays 0.80 to 0.87 s.\n  deviations:\n  - One Sham mouse (M32) of 17; brain mask assumed, camera registration, outlier frames and\n    cutoffs as in fig2-nvc-present-rest.\n  - The criterion's \"HbR reaches a minimum after the GCaMP peak\" is read here as HbR's first local\n    minimum at or after the GCaMP peak lying below its value at the GCaMP peak.\n- claim: fig2-back-to-baseline-5s\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2-back-to-baseline-5s\n  notes: At +5 s M32's GCaMP is at 1.7%, HbO at 8.1% and HbR at 18.0% of their absolute peak\n    deviations within 0 to 5 s, all below the criterion's 25%. Wide mask 1.9%, 10.3%, 19.1%; the\n    code's filters 3.0%, 4.1%, 9.2%; M34 8.0%, 9.7%, 1.7%.\n  deviations:\n  - One Sham mouse (M32) of 17; brain mask assumed, camera registration, outlier frames and\n    cutoffs as in fig2-nvc-present-rest.\n- claim: fig2a-gcamp-dip-and-undershoot\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig2a-gcamp-dip-and-undershoot\n  notes: M32's whole-brain GCaMP curve has a dip of -1.02% at -1.47 s and an undershoot of -2.37%\n    at +1.67 s around a peak of +6.42% at +0.07 s, both below the -5 to -3 s reference (-0.30%)\n    and below 0. The same holds with the wide mask, the code's filters and in M34. Mice showing\n    each feature, 1 of 1 Sham.\n  deviations:\n  - One Sham mouse (M32) of 17; brain mask assumed, camera registration, outlier frames and\n    cutoffs as in fig2-nvc-present-rest.\n- claim: fig10-unfiltered-similar\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig10-unfiltered-similar\n  notes: In M32 the unfiltered curves (fluo_nofilt and HemoCompute_nofilt.m) show the GCaMP dip\n    (-1.4%) and undershoot (-2.9%) below the reference (-0.7%), and an HbO peak 1.07 s after the\n    GCaMP peak, 3.62 uM above detection. Filtered and unfiltered curves correlate at r = 0.998\n    (GCaMP), 0.997 (HbO) and 0.985 (HbR). Wide mask and M34, r 0.972 to 0.998.\n  deviations:\n  - One Sham mouse (M32) of 17; brain mask assumed, camera registration, outlier frames and\n    cutoffs as in fig2-nvc-present-rest.\n- claim: fig4b-hbo-detected-curves\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig4b-hbo-detected-curves\n  notes: Locked to HbO activations, M32's whole-brain HbO peak is 5.24 uM (2.51 uM locked to GCaMP)\n    and its GCaMP peak 3.67% (6.42%). At the GCaMP peak, 0.60 s before the HbO detection frame, HbO\n    is 0.47 uM, up from -0.81 uM 2 s earlier. The same holds with the wide mask and in M34.\n  deviations:\n  - One Sham mouse (M32) of 17; brain mask assumed, camera registration, outlier frames and\n    cutoffs as in fig2-nvc-present-rest.\n- claim: fig8cd-detection-matches\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig8cd-detection-matches\n  measured:\n  - 59.81\n  - 55.69\n  - 63.93\n  - 34.42\n  - 32.46\n  - 36.38\n  notes: With the Methods' cutoffs, 59.8% of HbO activations are preceded by a GCaMP activation\n    (Sham M32 55.7%, CaCl M34 63.9%; expected 50.5, 49.6, 51.5) and 34.4% of GCaMP activations are\n    followed by an HbO activation (32.5%, 36.4%; expected 10.8, 10.6, 11.1); none of the six is\n    within tolerance. With the wide mask only Sham preceded is within (54.4%). With the code's\n    cutoffs (0.3 Hz, 1/120 Hz) the \"all mice\" values are 50.5% and 11.0%, within tolerance, while\n    the groups are 61.7% and 15.9% (Sham) and 39.2% and 6.1% (CaCl); under that reading the\n    criterion's partial rule would be met. The Methods come before the code, so the outcome is the\n    Methods'. Each group value rests on one mouse.\n  deviations:\n  - One mouse per group (M32 Sham, M34 CaCl) of the paper's 17 and 14; \"all mice\" is their mean.\n  - Brain mask assumed, camera registration, outlier frames and cutoffs as in fig2-nvc-present-rest.\n- claim: fig8ef-random-matches\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig8ef-random-matches\n  measured:\n  - 10.39\n  - 10.97\n  - 9.80\n  - 20.56\n  - 23.00\n  - 18.13\n  notes: With the Methods' cutoffs, random GCaMP times are followed by an HbO activation 10.4% of\n    the time (Sham 11.0%, CaCl 9.8%; expected 5.1, 5.2, 5.0) and random HbO times are preceded by a\n    GCaMP activation 20.6% (23.0%, 18.1%; expected 25.8, 25.7, 26.0); none of the six is within\n    10%. Both random \"all mice\" values are below the observed ones (10.4 against 34.4, 20.6 against\n    59.8), as the claim states. With the code's cutoffs the values are 4.9% (within) and 29.3%,\n    with groups 6.8% and 3.0%, 31.7% and 26.9%. Over 10 draws the values range by at most 0.25\n    percentage points; under the five seeds the all-mice means are 10.386 to 10.392% and 20.542 to\n    20.563%.\n  deviations:\n  - One mouse per group; brain mask assumed, camera registration, outlier frames and cutoffs as in\n    fig8cd-detection-matches.\n- claim: fig8ab-gcamp-more-events\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_bakker_2025.ipynb\n  output: claim:fig8ab-gcamp-more-events\n  measured: 2.09\n  notes: With the Methods' cutoffs GCaMP crosses the threshold 2.34 times (M32, 6348150 against\n    2718617 onsets) and 1.83 times (M34) as often as HbO. Reading (a) over all mice gives 2.09,\n    (b) and (c) 2.08, Sham only 2.34; the wide mask 2.15 to 2.42. With the code's cutoffs the ratios\n    are 5.07 (M32) and 7.98 (M34), readings 5.07 to 6.52, also outside 10 +- 2.5.\n  deviations:\n  - One mouse per group; brain mask assumed, camera registration, outlier frames and cutoffs as in\n    fig8cd-detection-matches.\n- claim: table1-nvc-differs-between-areas\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The test compares eight brain areas over 17 Sham mice. The dataset holds one Sham mouse,\n    and no atlas fit, region masks, or bregma and lambda positions to place the regions (the\n    paper's code reads ROImasks_data.mat and BigROI.mat, which are not deposited). The paper says\n    data are available from the corresponding author on request; no other dandiset of this paper\n    was found on the archive.\n- claim: fig3c-gcamp-right-higher-than-left\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; needs the eight regions and the 17 Sham mice.\n- claim: fig3c-motor-lowest-gcamp-peak\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; needs the eight regions and the 17 Sham mice.\n- claim: fig3c-hbo-sensory-visual-higher\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; needs the eight regions and the 17 Sham mice.\n- claim: fig3c-hbr-retrosplenial-highest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; needs the eight regions and the 17 Sham mice.\n- claim: fig3c-no-hemisphere-difference-hemodynamics\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The post hoc test compares homotopic regions over 17 Sham mice; the dataset holds one Sham\n    mouse and no region masks or atlas fit.\n- claim: fig3c-delay-retrosplenial-longest\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; needs the eight regions and the 17 Sham mice.\n- claim: fig3c-strength-homotopic-differences\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table1-nvc-differs-between-areas; needs the eight regions and the 17 Sham mice.\n- claim: fig9-ultrasound-diameter-change\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No ultrasound recording is in the dataset (six NWB files of widefield imaging), and none\n    was found elsewhere on the archive.\n- claim: table2-nvc-no-group-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The test compares 14 CaCl and 17 Sham mice over three acquisitions. The dataset holds one\n    mouse per group at the first acquisition only, and no hemisphere masks (the code's \"Right\" mask\n    comes from the atlas fit, not deposited).\n- claim: fig11-nvc-no-group-difference-areas\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table2-nvc-no-group-difference; also needs the region masks.\n- claim: fig6a-rsn-homotopic-retrosplenial-visual\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The seeds are 3 x 3 pixels at the centroids of the eight atlas regions (GetSeeds.m), and\n    neither the atlas fit, the region masks, nor bregma and lambda are deposited, so the seeds\n    cannot be placed; any placement would be a choice of this attempt. The dataset also holds one\n    mouse per group of the paper's 17 and 15.\n- claim: fig6a-hbr-higher-connectivity\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As fig6a-rsn-homotopic-retrosplenial-visual; the seeds cannot be placed without the atlas fit.\n- claim: fig6a-sensory-motor-gcamp-stronger\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As fig6a-rsn-homotopic-retrosplenial-visual; the seeds cannot be placed without the atlas fit.\n- claim: table4-rsn-stable-over-time\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The Friedman test runs over the three acquisitions; the dataset holds only A1, and the\n    seeds cannot be placed (fig6a-rsn-homotopic-retrosplenial-visual).\n- claim: table3-rsn-no-group-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The Mann-Whitney tests compare the CaCl and Sham groups per acquisition; the dataset holds\n    one mouse per group at A1, which cannot be tested, and the seeds cannot be placed.\n- claim: fig13-gsr-same-conclusion\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on table3-rsn-no-group-difference and table4-rsn-stable-over-time.\n- claim: fig7-movement-no-group-difference\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The Kruskal-Wallis tests compare the groups at each of three acquisitions; the dataset\n    holds one mouse per group at A1. Their moved frames (movement mask, padded by 1 s) are 507\n    (M32, Sham) and 959 (M34, CaCl), printed in the notebook's data check.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-two-mice-a1-only\n  statement: The dandiset, described as the dataset corresponding to the article, holds two of the\n    paper's 34 mice (M32 Sham, M34 CaCl) at the first acquisition only. The other mice, the second\n    and third acquisitions and the carotid ultrasound are not in it; 17 of the paper's 26 findings\n    cannot be tested, and the 9 that can rest on one mouse per group. The paper's code calls these\n    files example data, and the paper says data are available on request.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-camera-offset\n  statement: The red reflectance frames (camera 2) are offset from the green and GCaMP frames\n    (camera 1) by about 42 pixels along file axis 1 and 5 to 6 along axis 0 in both mice (vessel\n    patterns correlate at 0.64 and 0.76 after the shift and at -0.01 and -0.17 before it). The\n    files are the raw frames before the paper's coregistration (CorrectDichroic.m) and do not say\n    so; HbO and HbR computed from them without registration combine different places of the brain.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-no-masks\n  statement: No brain mask, atlas fit, region masks, seed positions, or bregma and lambda positions\n    are deposited (each file holds one raw series, and the GCaMP file the movement mask). The\n    paper's region, hemisphere and resting state analyses need them, so even the two deposited mice\n    cannot be analysed by brain area.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-movement-unit\n  statement: The treadmill movement mask, a 0/1 series (0 = movement, padded by 1 s), is stored as\n    a Position SpatialSeries with unit \"meters\". The processing module's description says what it\n    holds.\n- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_bakker_2025.ipynb\n  output: finding-green-saturation\n  statement: In M32, 51 pixels inside the brain mask have a mean green reflectance at or above 60000\n    counts, reaching the camera's 65535, so their green signal is clipped; the outlier-pixel rule\n    drops 11 of them for HbO.\n- kind: code_mismatch\n  statement: The Methods normalise GCaMP and the green and red reflectance by a low pass at 0.08 Hz\n    (Normalization and filtering; Hemodynamic calculations). The paper's code uses 0.3 Hz for GCaMP\n    (Umit_Pipeline_CaCl_GCaMP.m, NormalisationFiltering with 0.3, 3) and 1/120 Hz for the\n    hemodynamics (umIT HemoCompute.m, fixed in the function). On this dataset the choice changes\n    the number of HbO activations by a factor of 1.6 to 2.9 and the Figure 8 matches (for M32,\n    32.5% against 15.9% of GCaMP activations followed by HbO), and the code's values come closer\n    to the paper's Figure 8 numbers.\n- kind: methods_unavailable\n  statement: The whole-brain average uses a brain mask drawn by hand (ROImanager, saved in\n    ROImasks_data.mat), which is neither described in the paper nor deposited. Which part of the\n    window did it cover? This attempt assumed an intensity threshold of the mean GCaMP image (the\n    bright centre of the window, about 80000 pixels) and showed a wider mask; the whole-brain\n    outcomes are the same under both.\n"
}
```

```
File created successfully at: attempts/bakker-2025-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Validating, then the final clean run:

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py check entries/bakker-2025 2>&1 | tail -15
```

```
Wed Dec  9 17:53:35 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/bakker-2025 2>&1 | tail -6; date -u
```

```
Installed kernelspec registry-bakker-2025 in executed/bakker-2025/.venv/share/jupyter/kernels/registry-bakker-2025
0 error(s)
pass  reproduce_bakker_2025.ipynb  (1968 s)

real	33m0.766s
user	44m22.133s
sys	13m36.234s
Wed Dec  9 18:26:46 UTC 2026
```

**Agent**

Passed (1968 s). Confirming the executed outputs are unchanged and the new finding cell ran, then building the handover:

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
nb=nbformat.read('executed/bakker-2025/reproduce_bakker_2025.ipynb',as_version=4)
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    err=[o for o in c.outputs if o.get('output_type')=='error']
    if err: print('ERROR',tags)
    txt=''.join(o.get('text','') for o in c.outputs if o.get('output_type')=='stream')
    if 'finding-no-masks' in tags or 'run_mouse' in c.source: print(tags, txt[:600])
    if 'claim:fig8ef-random-matches' in tags: print(txt[-700:])
    if 'claim:fig8cd-detection-matches' in tags: print(txt[:500])
EOF
python tools/entry.py handover entries/bakker-2025 2>&1 | tail -5; ls executed/bakker-2025/handover
```

```
['finding-no-masks'] M32 GCaMP {'acquisition': ['1pInternal'], 'processing': ['behavior'], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {'behavior': ['Position']}
M32 Green {'acquisition': ['1pInternal'], 'processing': [], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {}
M32 Red {'acquisition': ['1pInternal'], 'processing': [], 'analysis': [], 'scratch': [], 'stimulus/presentation': [], 'intervals': []} | processing modules: {}
M34 GCaMP {'acquisition': ['1pInternal'], 'processing': ['behavior'], 'analysis': 
[] M32: 1012 s ({'images': 146, 'frames': 67, 'events': 799}), peak memory 8.4 GB
M34: 939 s ({'images': 128, 'frames': 69, 'events': 741}), peak memory 8.4 GB

setting mask       quantity group  measured %  expected %  within 10%
methods mask   hbo_preceded   all       59.81        50.5       False
methods mask   hbo_preceded  Sham       55.69        49.6       False
methods mask   hbo_preceded  CaCl       63.93        51.5       False
methods mask gcamp_followed   all       34.42        10.8       False
methods mask gcamp_followed  Sham       32.46        10.6       False
methods mask gcamp_followed  CaCl       36.38        11.1       False
methods wi
.098 to 18.159
  code    M32 gcamp_followed  6.743 to 6.770
  code    M32 hbo_preceded    31.608 to 31.707
  code    M34 gcamp_followed  2.985 to 3.016
  code    M34 hbo_preceded    26.829 to 27.073
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git status --short; date -u
```

```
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
?? attempts/bakker-2025-01.yaml
?? entries/bakker-2025/
?? scripts
Wed Dec  9 18:27:22 UTC 2026
```

**Agent**

Of the 26 claims, 9 were tested: 6 reproduced and 3 not reproduced. The other 17 are blocked because the dandiset holds only 2 of the paper's 34 mice. The clean run passed in 33 min, the checks pass with 0 errors, and the handover is built in `executed/bakker-2025/handover/`. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2-nvc-present-rest | reproduced, M32 only (HbO +3.59 µM, HbR −1.27 µM) |
| fig2b-hbo-delay-1s | reproduced, M32 only (HbO delay 1.00 s, HbT 0.87 s) |
| fig2-back-to-baseline-5s | reproduced, M32 only (at +5 s: GCaMP 1.7%, HbO 8.1%, HbR 18.0% of peak; limit 25%) |
| fig2a-gcamp-dip-and-undershoot | reproduced, M32 only |
| fig10-unfiltered-similar | reproduced, M32 only (r = 0.998, 0.997, 0.985) |
| fig4b-hbo-detected-curves | reproduced, M32 only |
| fig8cd-detection-matches | not reproduced (59.8% and 34.4%, expected 50.5% and 10.8%) |
| fig8ef-random-matches | not reproduced (10.4% and 20.6%, expected 5.1% and 25.8%; they are below the observed values, as the paper says) |
| fig8ab-gcamp-more-events | not reproduced (GCaMP/HbO ratio 2.1–2.4, expected about 10) |
| table1 and the 7 fig3c claims; fig9; table2; fig11; table3; table4; fig13; fig7 | blocked, data_missing |
| the 3 fig6a claims | blocked, metadata_insufficient (the seeds need the atlas fit, which is not deposited) |

M32 is the dataset's only Sham mouse, against the paper's 17. All 9 tested outcomes are marked `assumed: true` because of the brain mask (see section 2).

### 2. The dataset, assumptions and questions

**What is in it.** Version 0.241111.1757, the only published version (the paper cites none). It holds M32 (Sham) and M34 (CaCl), first acquisition only, as raw GCaMP, green and red frames plus a treadmill movement mask. There is nothing processed. Each file is a contiguous, uncompressed 9.4 GB array, so the notebook computes the corrected GCaMP, HbO and HbR itself, following the paper's code (github.com/marl1bakker/CaCl_P2 at ebeb6fe) and the umIT package it calls (pinned at a63c336).

**Findings about the data:**
- Major: only 2 of 34 mice and only the first acquisition; no ultrasound. The paper says data are available on request, and no other dandiset of this paper is on the archive.
- Major: the red camera's frames are about 42 px off the green camera's (vessel-pattern correlation 0.64–0.76 after shifting, about 0 before). The files are unregistered and do not say so.
- Major: no brain mask, atlas fit, region masks, seeds, or bregma/lambda positions.
- Minor: the movement mask is stored as a position series in metres.
- Minor: 51 brain pixels in M32 are saturated in the green channel.

**Findings about the paper:**
- Code mismatch: the Methods normalise with a 0.08 Hz cutoff; the code uses 0.3 Hz for GCaMP and 1/120 Hz for HbO/HbR. The outcomes follow the Methods. With the code's values, the Figure 8 match values averaged over both mice fall within tolerance (50.5% and 11.0%), but the per-group values do not. The GCaMP/HbO ratio becomes 5–8.
- Question for the authors (methods_unavailable): which area did the hand-drawn brain mask cover? I assumed an Otsu threshold of the mean GCaMP image, and a wider mask gives the same outcomes.

**Other deviations:** the camera shift is a translation only (the code fits a similarity transform). Outlier frames, and the across-line part of the outlier-pixel rule, are estimated from every 16th image line to keep within memory and time.

**Questions to a reader:** none.

### 3. Where the protocol was unclear

1. **Methods and code disagree on a cutoff, and the code fits the paper's numbers better.** The protocol says to follow the Methods, but under the code's values one claim would come out partially reproduced. I followed the Methods, showed the code's values as a variant, and said in the notes what the code's reading gives.
2. **What counts as "the group" when the dataset has one mouse per group.** Nothing covers claims about 17 mice tested on 1. I tested them with n = 1, recorded that as a deviation, and blocked only the claims that need a statistical test across mice.
3. **Finding cells must "load only what they need", but some problems only show in values the pipeline computes.** The camera offset and saturation cells print values from the run's first pass.
4. **Saving processed data to disk.** The 10-minute aim cannot be met without caching processed data, and the ban on writing files to disk seems to cover that too. I streamed the files three times instead, so the notebook takes 33 min, under the 60-minute limit.
5. **A Result sentence about the variant's random values.** That sentence was written before the final run produced those values, so it points to the table rather than quoting numbers. The numbers are in the attempt record.

### 4. Runtime and failures

- One full development run (30 min) and two clean `entry.py all` runs (33 min each). Peak memory 8.5 GB.
- Development problems, all fixed: the plain phase correlation gave a wrong camera shift; the first per-block design was about 4 times too slow and used 13 GB; my first draft Result texts had guessed numbers. All texts were corrected from the printed outputs, and the final executed outputs match them.
- `runtime_minutes` in entry.yaml is 32; the clean runs took about 33 min.
- Untracked dotfiles and a `scripts/` folder at the repository root are not mine and I left them untouched.

Files are in `entries/bakker-2025/`:
- `reproduce_bakker_2025.ipynb`
- `nvc.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is at `attempts/bakker-2025-01.yaml`.

## End of run

87 turns, 136 minutes, $9.09 at API prices, result: success.
