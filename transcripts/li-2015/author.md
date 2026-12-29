# li-2015 · author · run 52333176997

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries attempts claims docs docs/archives tools; wc docs/protocol.md README.md docs/design.md claims/li-2015.yaml paper/*; nproc; free -g|head -2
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
3	Version: `pilot-14`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](pilot-notes.md)); the reasons for the rules are there.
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
[... 628 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/li-2015.yaml",
 "allow_large": true
}
```

```
1	# Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), "A motor cortex circuit for motor planning and
2	# movement", Nature 519, 51-56, doi:10.1038/nature14178, across its three datasets, DANDI 000010,
3	# CRCNS alm-1 and CRCNS alm-2.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as text extracted from the PDF under paper/ (main text, Methods,
8	# legends of Figures 1 to 5 and of Extended Data Figures 1 to 7). The paper has no other supplement.
9	# The figures were read from the PDF, except Extended Data Fig. 4 (images of ChR2 expression). Values said to be "measured" are bar heights and curves of the PDF's
10	# drawings, scaled by their axes. The extraction prints "=" as "5", both "<" and "~" as ",", ">" as ".",
11	# "+/-" as "6" and a minus sign as "2"; quotes keep these glyphs. The r and P values of
12	# ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c and were read from the
13	# PDF, so tools/claims_check.py reports P = 0.004 as not found in the text.
14	#
15	# Code. The paper links none. The descriptions of alm-1 and alm-2 mention MATLAB scripts that
16	# reproduce the figures. They are files of the datasets, so they were not opened and no method below
17	# comes from them; an author may use them to settle a detail named as open.
18	#
19	# Earlier claims files. The three files under claims/li-2015/ were read, and ids are reused where a
20	# finding is the same. Where one of them joined findings that are separate here, the ids are
[... 1117 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/alm-1.data-description.txt paper/alm-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/crcns.md docs/archives/dandi.md; cat papers/datasets/li-2015.yaml; ls questions | head; ls claims/li-2015
```

```
# CRCNS

- **Datasets.** A CRCNS data set, identified by its short name (`ret-1`,
  `hc-3`), with a DOI of its own (`10.6080/...`). The registry's list is
  `targets/crcns.json`, written by hand; for now it holds one data set, to test
  the pipeline beyond DANDI.
- **Versions.** CRCNS data sets are not versioned. Record the version as
  `unversioned`, with the data set's DOI under `dataset: doi`, and give in the
  notebook header the MD5 sums from the data set's `checksums.md5` for the
  files read, so a later change is detectable.
- **Reading.** The files are in the public S3 bucket `crcnsarchive` (region
  us-west-2), under `<id>/`, readable without an account at
  `https://crcnsarchive.s3-us-west-2.amazonaws.com/<id>/<file>`; list a data
  set with `?list-type=2&prefix=<id>/` on the bucket's address. The site
  crcns.org asks for a login to download; the bucket does not. Most data sets
  are zip files of MATLAB or other files: open the zip in place with
  `fsspec.open(url, block_size=2**20).open()` and Python's `zipfile`, which
  read only the parts needed over range requests (`remfile` lacks what
  `zipfile` needs to read a member), and load members in memory
  (`scipy.io.loadmat`, or `h5py` for MATLAB 7.3 files). Do not download whole
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -80; ls -R entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml; ls entries/li-2015
```

```
Exit code 2
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>, and the `encore` command that runs the same check on your own data ([docs/encore.md](docs/encore.md)). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Dashboard:** <https://encorescience.org/>

## Reading the outcomes

[... 151 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/alm-1.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/alm-2.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -150 attempts/fouke-2025-01.yaml; ls -la entries/li-2015 2>&1
```

```
Exit code 2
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
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
B=https://crcnsarchive.s3-us-west-2.amazonaws.com; for i in alm-1 alm-2; do curl -s "$B/?list-type=2&prefix=$i/" | python3 -c "
import sys,re
t=sys.stdin.read()
for k,s in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',t): print(k,s)
print('trunc' , 'IsTruncated>true' in t)"; done; curl -s https://api.dandiarchive.org/api/dandisets/000010/versions/; echo; curl -s https://api.dandiarchive.org/api/dandisets/000010/versions/draft/ | head -c 5000; ls ~/.cache/uv 2>/dev/null | head; python3 --version; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/m; cd $TMPDIR/m; B=https://crcnsarchive.s3-us-west-2.amazonaws.com
for f in analysis_ALM_IT_PT_selectivity analysis_ALM_error_trial_selectivity analysis_ALM_population_selectivity analysis_compile_all_data func_getPSTH func_getPSTHsmallBin analysis_ALM_population_ex_vs_in; do curl -s -O $B/alm-1/live/matlab_scripts/analyses_scripts/$f.m; done
curl -s -O $B/alm-1/live/matlab_scripts/demos/Demo_get_performance.m
for f in Demo_example_fovs Demo_figure_example_ROIs Demo_figure_summary functions/fcn_align_trace functions/fcn_analyzeROI functions/fcn_get_trial_aligned_dff functions/fcn_plot_sort_contra_ipsi functions/prop_test functions/rawf2df_f functions/get_frame_rise_half; do curl -s -O $B/alm-2/live/analysis_scripts/$f.m; done
curl -s $B/alm-1/live/checksums.md5 | grep -v voltage | tail -30; curl -s $B/alm-2/live/checksums.md5
wc *.m; cat analysis_compile_all_data.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/m; cat analysis_ALM_population_selectivity.m func_getPSTH.m func_getPSTHsmallBin.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/m; cat analysis_ALM_IT_PT_selectivity.m analysis_ALM_error_trial_selectivity.m Demo_get_performance.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/m; cat Demo_figure_summary.m Demo_example_fovs.m Demo_figure_example_ROIs.m fcn_*.m prop_test.m rawf2df_f.m get_frame*.m
```

```
cc7121ae707e08fded3ebc1d533438c3  datafiles/nwb_files/data_structure_ANM221977_20140116.nwb
168944fde6baf634c7dad8c8af6b6329  datafiles/nwb_files/data_structure_ANM221977_20140118.nwb
8f2ffccf822cb4e67dac369f5b0dd8e7  docs/crcns_alm-1_data_description.docx
e60ef6e8f4d70d2af747587a0b193818  docs/crcns_alm-1_data_description.docx
712d621e99c85acedc5d94974337588e  docs/crcns_alm-1_data_description.pdf
a5913fb1696cf6bea7dda8d1ba599e7e  docs/Svoboda_lab_data_format_general.docx
a0964ba61ce7865f02d46e9827986717  docs/Svoboda_lab_data_format_general.pdf
224c36adc0c26356231b2b5f30d4ea7c  filelist.txt
d3fe512606443085d4c698b64d2e0dc7  matlab_scripts/analyses_scripts/ALM_compiled_all_data.mat
39047811912ce1fbec6eff4a5e8d3f09  matlab_scripts/analyses_scripts/analysis_ALM_error_trial_selectivity.m
be2e3ccbb0cf16e2b52cceebed924ad9  matlab_scripts/analyses_scripts/analysis_ALM_IT_PT_selectivity.m
b395b6b8bba70a513693f2a7ba1edf79  matlab_scripts/analyses_scripts/analysis_ALM_population_ex_vs_in.m
a93c82c2fd5b4c74c028fc092dd0b4ff  matlab_scripts/analyses_scripts/analysis_ALM_population_selectivity.m
03c85c5f4f9de77722188c85b8253187  matlab_scripts/analyses_scripts/analysis_compile_all_data.m
f30c0d98bf255b3d7d92fedf28b72357  matlab_scripts/analyses_scripts/func_getPSTH.m
0bbedde887733696b2760c2118856aa7  matlab_scripts/analyses_scripts/func_getPSTHsmallBin.m
76d8e0608160fe9b72e25d9ea40b3965  matlab_scripts/analyses_scripts/func_plot_mean_and_sem.m
4a70eb60033dbd4c0ed7c1bdde137872  matlab_scripts/demos/Demo_get_performance.m
717e87873bc8169ca35518ec974e1c63  matlab_scripts/demos/Demo_get_trial_aligned_raster_PSTH.m
6009bfcfb97ee45edab1cac4f71bb6a7  old/ANM219037_20131117/data_structure_NL_example20140905_ANM219037_20131117.mat
[... 562 more lines not kept]
```

```
%% figure 2,  supplemental figure 1, supplemental figure 2


clear all
close all

% check to see if the data has been compiled
if ~exist('ALM_compiled_all_data.mat')
    
    % if not, compile all data first
    analysis_compile_all_data
    
end


load ALM_compiled_all_data

sig_selective(isnan(sig_selective))=0;


[... 491 more lines not kept]
```

```
%% figure 3


clear all
close all

% check to see if the data has been compiled
if ~exist('ALM_compiled_all_data.mat')
    
    % if not, compile all data first
    analysis_compile_all_data
    
end


load ALM_compiled_all_data

sig_selective(isnan(sig_selective))=0;


[... 440 more lines not kept]
```

```
% This file contains analysis codes to reproduce figure 4 g,h of 
% Li, Chen et. al. 2015 (Nature) paper, showning calcium signals 
% of contra and ipsi selective neurons among PT and IT subpopulation in ALM
%
%
% Prepared on 2015.02.04 by Tsai-Wen Chen

%%
%  Read data files and analyze ROI signal using Demo_analyzeROI
addpath('functions');

files=dir('..\datafiles\*data*.mat');

roi_info=[];
for i=1:length(files)
    load(['..\datafiles\',files(i).name],'obj');
    nROI=length(obj.timeSeriesArrayHash.value{1}.ids);    
    for j=1:nROI
        info = fcn_analyzeROI(obj,j);        
        roi_info=[roi_info;info];
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000010/versions/0.220126.1905/assets/?page_size=1000" | python3 -c "
import json,sys
d=json.load(sys.stdin)
for a in d['results']: print(a['path'],a['size'])"; which uv; uv venv v >/dev/null 2>&1; uv pip install -p v numpy scipy pandas h5py remfile fsspec aiohttp requests matplotlib statsmodels pynwb nbformat nbclient ipykernel 2>&1 | tail -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > insp.py <<'E'
import remfile,h5py,sys,time
url=sys.argv[1]; t=time.time()
f=h5py.File(remfile.File(url),'r')
seen={}
def show(n,o):
    import re
    k=re.sub(r'\d+','#',n)
    if seen.get(k,0)>=1: return
    seen[k]=1
    if isinstance(o,h5py.Dataset):
        v=''
        try:
            if o.size<=8: v=repr(o[()])[:300]
        except Exception as e: v=str(e)
        print(n,o.shape,o.dtype,o.compression,v,dict((a,(str(b)[:200])) for a,b in o.attrs.items() if a in('description','unit','conversion','resolution')))
    else: print(n+'/',{a:str(b)[:200] for a,b in o.attrs.items() if a in('neurodata_type','description','comments')})
f.visititems(show); print(time.time()-t)
E
python3 - <<'E'
import json,urllib.request
d=json.load(urllib.request.urlopen("https://api.dandiarchive.org/api/dandisets/000010/versions/0.220126.1905/assets/?page_size=1000"))
for a in d['results']:
    if a['path'].endswith(('219037_ses-20131117_behavior+ecephys+ogen.nwb','sub-217951_ses-20131009_behavior+ophys.nwb')): print(a['path'],a['asset_id'])
E
B=https://crcnsarchive.s3-us-west-2.amazonaws.com
v/bin/python insp.py $B/alm-1/live/datafiles/nwb_files/data_structure_ANM219037_20131117.nwb
```

```
sub-217951/sub-217951_ses-20131009_behavior+ophys.nwb 2f3e7369-5f41-40fe-89f5-0aad713fa106
sub-219037/sub-219037_ses-20131117_behavior+ecephys+ogen.nwb 78847d2e-eb2a-4d07-a33f-e4829677c427
acquisition/ {}
acquisition/images/ {}
acquisition/timeseries/ {}
acquisition/timeseries/extracellular_traces/ {'description': "b'File containing the raw voltage data for this session'", 'neurodata_type': "b'Custom'"}
acquisition/timeseries/extracellular_traces/ephys_raw_data () |S40 None np.bytes_(b'voltage_filenamee_ANM219037_20131117.mat') {}
acquisition/timeseries/lick_trace/ {'comments': "b'EphusVars: Acqusition channels from Ephus software, recording tounge movements of mice and photostimulation waveforms'", 'description': "b'licking movement from photodiode'", 'neurodata_type': "b'TimeSeries'"}
acquisition/timeseries/lick_trace/data (17800000,) float32 gzip  {'conversion': '1.0', 'resolution': 'nan', 'unit': "b'unknown'"}
acquisition/timeseries/lick_trace/num_samples () int32 None np.int32(17800000) {}
acquisition/timeseries/lick_trace/timestamps (17800000,) float64 gzip  {'unit': "b'Seconds'"}
analysis/ {}
analysis/description () |S396 None np.bytes_(b'Trial_type_string has six values, with three response possibilities and two correct responses.  The format is {response type}{correct response}, with response type taking the value Hit, Err, or NoLick, indicating that the animal got the trial right, wrong, or did nothing, respectively.   {}
analysis/trial_start_times (357,) float32 gzip  {}
analysis/trial_type_mat (8, 357) uint8 gzip  {}
analysis/trial_type_string (8,) |S10 gzip array([b'HitR', b'HitL', b'ErrR', b'ErrL', b'NoLickR', b'NoLickL',
       b'LickEarly', b'StimTrials'], dtype='|S10') {}
epochs/ {}
epochs/trial_001/ {'neurodata_type': "b'Epoch'"}
epochs/trial_001/start_time () float64 None np.float64(2.253241) {}
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for a in 78847d2e-eb2a-4d07-a33f-e4829677c427 2f3e7369-5f41-40fe-89f5-0aad713fa106; do v/bin/python insp.py "$(curl -s -o /dev/null -w '%{redirect_url}' https://api.dandiarchive.org/api/assets/$a/download/)" | grep -v specifications/ ; done
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tarls.py <<'E'
import fsspec,tarfile,sys,time,io
import scipy.io as sio
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/"
t=time.time()
f=fsspec.open(B+"alm-2/live/datafiles.tar.gz",block_size=2**23).open()
tf=tarfile.open(fileobj=f,mode='r|gz'); n=0
for m in tf:
    print(m.name,m.size)
    if 'data_an' in m.name and n<1:
        n+=1
        b=tf.extractfile(m).read(); print(b[:20])
        open('one2.mat','wb').write(b)
print(time.time()-t)
E
v/bin/python tarls.py
```

Result: the fetched text is not kept.

```
datafiles 0
datafiles/data_an019_2013_08_15_510.mat 7577657
b'MATLAB 5.0 MAT-file,'
datafiles/data_an019_2013_08_16_280.mat 11725311
datafiles/data_an019_2013_08_16_340.mat 15139687
datafiles/data_an019_2013_08_19_440.mat 7684798
datafiles/data_an019_2013_08_19_500.mat 9065487
datafiles/data_an019_2013_08_20_245.mat 6380837
datafiles/data_an019_2013_08_20_305_fv2.mat 10092083
datafiles/data_an019_2013_08_21_240.mat 6710982
datafiles/data_an019_2013_08_15_480.mat 8166156
datafiles/data_an019_2013_08_21_600.mat 6757976
datafiles/data_an019_2013_08_15_570.mat 8042985
datafiles/data_an022_2013_08_22_550.mat 17035155
datafiles/data_an019_2013_08_16_310.mat 12447834
datafiles/data_an019_2013_08_16_370.mat 10181308
datafiles/data_an022_2013_08_23_580.mat 14787621
datafiles/data_an019_2013_08_19_410.mat 10766029
datafiles/data_an019_2013_08_19_470.mat 11476934
datafiles/data_an022_2013_08_23_640.mat 12977389
[... 102 more lines not kept]
```

**Agent**

DANDI lists 19 units for one session where the CRCNS copy has 17, so I'm comparing the two copies in detail.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c1.py <<'E'
import remfile,h5py,numpy as np,collections
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/"
f=h5py.File(remfile.File(B+"alm-1/live/datafiles/nwb_files/data_structure_ANM219037_20131117.nwb"),'r')
print(f['analysis/description'][()].decode())
tm=f['analysis/trial_type_mat'][()]; print(tm.sum(1))
ts=f['analysis/trial_start_times'][()]; print(ts[:5],ts[-3:])
for k in ('pole_in','pole_out','auditory_cue'):
    d=f['stimulus/presentation/'+k]; print(k,d['data'][:6],d['timestamps'][:6],(d['timestamps'][()][:len(ts)]-ts)[:20],np.isnan(d['timestamps'][()]).sum())
tags=[tuple(f['epochs/%s/tags'%e][()]) for e in f['epochs']]; print(collections.Counter(tags))
e=f['epochs/trial_100']; print({k:e[k][()] if isinstance(e[k],h5py.Dataset) else list(e[k]) for k in e})
u=f['processing/extracellular_units']; print(u['UnitTimes/cell_types'][()])
for n in ('unit_01','unit_02'):
    t=u['UnitTimes'][n]['times'][()];tr=u['UnitTimes'][n]['trial_ids'][()];print(n,t[:5],tr[:5],tr[-3:],np.all(np.diff(t)>=0), (t-ts[tr-1]).min(),(t-ts[tr-1]).max(), u['EventWaveform'][n]['electrode_idx'][()], u['EventWaveform'][n]['data'][()].mean(0).round(5))
print(list(f['stimulus/presentation']))
E
cat > c2.py <<'E'
import remfile,h5py,numpy as np,collections
f=h5py.File(remfile.File("https://api.dandiarchive.org/api/assets/78847d2e-eb2a-4d07-a33f-e4829677c427/download/"),'r')
t=f['intervals/trials']; s=lambda x:[i.decode() for i in x[()]]
print(collections.Counter(zip(s(t['outcome']),s(t['trial_instruction']),s(t['early_lick']),s(t['task']))),collections.Counter(t['task_protocol'][()]))
print(t['start_time'][:5],t['stop_time'][:5])
b=f['acquisition/BehavioralEvents']
for k in b: print(k,b[k]['timestamps'][:5],b[k]['data'][:5],collections.Counter(b[k]['data'][()].tolist()).most_common(3))
print(b['photostim_start_time/control'][()][:60])
u=f['units']; idx=u['spike_times_index'][()]; print(np.diff(np.r_[0,idx])); print(u['cell_type'][()],u['quality'][()],u['electrodes'][()])
st=u['spike_times'][:idx[0]]; print(st[:5],np.all(np.diff(st)>=0)); print(u['posx'][()],u['posy'][()]);print(u['waveform_mean'][0].round(3)); oi=u['obs_intervals'][()]; print(oi[:3],np.diff(np.r_[0,u['obs_intervals_index'][()]]))
E
cat > c3.py <<'E'
import scipy.io as sio,numpy as np
o=sio.loadmat('one2.mat',squeeze_me=True,struct_as_record=False)['obj']
def sh(x,p,d=0):
    if hasattr(x,'_fieldnames'):
        for k in x._fieldnames: sh(getattr(x,k),p+'.'+k,d+1)
    elif isinstance(x,np.ndarray):
        print(p,x.shape,x.dtype,str(x.ravel()[:4])[:150])
        if x.dtype==object:
            for i,y in enumerate(x.ravel()[:4]):
                if hasattr(y,'_fieldnames') or (isinstance(y,np.ndarray)): sh(y,p+'[%d]'%i,d+1)
    else: print(p,repr(x)[:150])
sh(o,'obj')
E
cat > c4.py <<'E'
import remfile,h5py,numpy as np,collections
f=h5py.File(remfile.File("https://api.dandiarchive.org/api/assets/2f3e7369-5f41-40fe-89f5-0aad713fa106/download/"),'r')
t=f['intervals/trials']; s=lambda x:[i.decode() for i in x[()]]
print(collections.Counter(zip(s(t['outcome']),s(t['trial_instruction']),t['early_lick'][()])))
b=f['processing/behavior/BehavioralEvents']
for k in b: print(k,b[k]['timestamps'][:5])
print(t['start_time'][:5],t['stop_time'][:5]); p=f['processing/ophys/ImageSegmentation/PlaneSegmentation']
print(collections.Counter(p['cell_type'][()]),p['included'][()].sum(),{k:p[k].chunks for k in p if isinstance(p[k],h5py.Dataset)})
r=f['processing/ophys/Fluorescence/RoiResponseSeries']; print(dict(r['starting_time'].attrs),list(f['general/optophysiology/ImagingPlane'].keys()), [ (k,f['general/optophysiology/ImagingPlane'][k][()]) for k in f['general/optophysiology/ImagingPlane'] if isinstance(f['general/optophysiology/ImagingPlane'][k],h5py.Dataset)])
E
for i in 1 2 3 4; do timeout 100 v/bin/python c$i.py > o$i.txt 2>&1 & done; wait; cat o1.txt o2.txt o3.txt o4.txt
```

```
Trial_type_string has six values, with three response possibilities and two correct responses.  The format is {response type}{correct response}, with response type taking the value Hit, Err, or NoLick, indicating that the animal got the trial right, wrong, or did nothing, respectively.  Corret response is either L or R, indicating that the animal should have licked left or right, respectively.
[146 147  33  23   0   0  19  92]
[  2.253241  91.415726 100.118355 114.09396  122.77177 ] [3535.269  3544.023  3558.1418]
pole_in [1 1 1 1 1 1] [       nan        nan 100.691018 114.666462 123.343761 137.186706] [       nan        nan 0.5726632  0.57249838 0.57199434 0.57232612
 0.57232529 0.57200453 0.57250271 0.57249884 0.57232712 0.5724995
 0.5723283  0.57216283 0.57265897 0.5723245  0.57298564 0.57216013
 0.57199819 0.57266167] 8
pole_out [1 1 1 1 1 1] [       nan        nan 101.991347 115.966791 124.64409  138.487034] [       nan        nan 1.8729922  1.87282738 1.87232334 1.87265412
 1.87265429 1.87233353 1.87283171 1.87282684 1.87265512 1.8728285
 1.8726573  1.87249183 1.87298697 1.8726525  1.87331464 1.87248913
 1.87232719 1.87299067] 8
auditory_cue [ 1 -1  1 -1  1 -1] [       nan        nan 103.291841 117.267119 125.944584 139.787362] [       nan        nan 3.1734862  3.17315538 3.17281734 3.17298212
 3.17314829 5.40398553 3.17332571 3.17332984 3.17315012 4.0243195
 3.1729853  3.17298583 3.17331497 3.1729805  3.17380864 3.17298313
 3.17282119 3.17331767] 8
Counter({(np.bytes_(b'Good trial'), np.bytes_(b'HitR'), np.bytes_(b'non-stimulation trial')): 107, (np.bytes_(b'Good trial'), np.bytes_(b'HitL'), np.bytes_(b'non-stimulation trial')): 105, (np.bytes_(b'Good trial'), np.bytes_(b'HitL'), np.bytes_(b'StimTrials'), np.bytes_(b'PT axonal stimulation')): 34, (np.bytes_(b'Good trial'), np.bytes_(b'HitR'), np.bytes_(b'StimTrials'), np.bytes_(b'PT axonal stimulation')): 33, (np.bytes_(b'Good trial'), np.bytes_(b'ErrR'), np.bytes_(b'non-stimulation trial')): 21, (np.bytes_(b
[... 125 more lines not kept]
```

**Agent**

The DANDI copy repeats units: the same spike train appears once per electrode. Next I'm checking the stimulus and lick traces, because they decide the tagging and reaction-time claims.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > d1.py <<'E'
import remfile,h5py,numpy as np,time
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/"
f=h5py.File(remfile.File(B+"alm-1/live/datafiles/nwb_files/data_structure_ANM219037_20131117.nwb"),'r')
ts=f['analysis/trial_start_times'][()]
tm=f['analysis/trial_type_mat'][()]
for p in ('acquisition/timeseries/lick_trace','stimulus/presentation/photostimulus_1'):
    d=f[p]; print(p,d['data'].chunks,d['timestamps'].chunks,d['data'].id.get_storage_size()/1e6,d['timestamps'].id.get_storage_size()/1e6)
    t0=time.time(); x=d['timestamps'][:300000]; print(x[:3],np.unique(np.round(np.diff(x[:300000]),6),return_counts=True),time.time()-t0)
    i=49999; print(x[[0,49999,50000,99999,100000]],ts[:4])
t0=time.time(); P=f['stimulus/presentation/photostimulus_1/data'][()].reshape(-1,50000); print(time.time()-t0)
st=np.where(tm[7])[0]; print(st[:10],P.max(1)[:12],P.shape)
for i in st[:3]:
    on=np.where(np.diff((P[i]>P[i].max()*.3).astype(int))==1)[0]; off=np.where(np.diff((P[i]>P[i].max()*.3).astype(int))==-1)[0]; print(i,on/1e4,(off-on)[:4],P[i].max())
L=f['acquisition/timeseries/lick_trace/data'][()].reshape(-1,50000).astype(float); np.save('L.npy',L[:120].astype('f4'));
cue=f['stimulus/presentation/auditory_cue/timestamps'][()]-ts
for i in range(5,9): print(cue[i],L[i][::1000].round(2))
f.close()
E
cat > d2.py <<'E'
import remfile,h5py,numpy as np
f=h5py.File(remfile.File("https://api.dandiarchive.org/api/assets/78847d2e-eb2a-4d07-a33f-e4829677c427/download/"),'r')
for n in ('aom_input_trace','laser_power'):
    d=f['stimulus/presentation/left PONS_'+n]; t=d['timestamps'][:100000]; x=d['data'][:100000]
    on=np.where(np.diff((x>x.max()*.3).astype(int))==1)[0]; print(n,t[:2],t[49999:50002],x.max(),t[on][:24])
print(f['acquisition/BehavioralEvents/photostim_start_time/timestamps'][:3])
E
v/bin/python d1.py & v/bin/python d2.py > d2.txt & wait; cat d2.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > d3.py <<'E'
import sys,json,urllib.request,remfile,h5py,numpy as np,collections
from concurrent.futures import ThreadPoolExecutor
d=json.load(urllib.request.urlopen("https://api.dandiarchive.org/api/dandisets/000010/versions/0.220126.1905/assets/?page_size=1000"))
json.dump([(a['path'],a['asset_id'],a['size']) for a in d['results']],open('assets.json','w'))
A=json.load(open('assets.json')); O=[a for a in A if 'ophys' in a[0]]
def one(a):
    f=h5py.File(remfile.File("https://api.dandiarchive.org/api/assets/%s/download/"%a[1]),'r')
    t=f['intervals/trials']; o=collections.Counter(t['outcome'][()]); p=f['processing/ophys/ImageSegmentation/PlaneSegmentation']
    r=f['processing/ophys/Fluorescence/RoiResponseSeries']
    extra=[k for k in f['general'] if k not in('devices','subject','optophysiology')]
    dep=[k for k in f['general/optophysiology/ImagingPlane'] ]
    desc=f['general/optophysiology/ImagingPlane/description'][()]
    return (a[0].split('/')[1][:48],r['data'].shape,dict(collections.Counter(p['cell_type'][()])),int(p['included'][()].sum()),dict(o),f['identifier'][()],desc,int(t['early_lick'][()].astype(int).sum()) , f['processing/ophys/Fluorescence/RoiResponseSeries/data'][0,:2].tolist())
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,O): print(*r)
E
timeout 200 v/bin/python d3.py
```

```
acquisition/timeseries/lick_trace (17383,) (8692,) 13.080981 45.64769
[91.415722 91.415822 91.415922] (array([1.000000e-04, 3.677898e+00, 3.702732e+00, 8.842712e+00,
       8.843552e+00, 8.975711e+00]), array([299994,      1,      1,      1,      1,      1])) 0.09868502616882324
[ 91.415722  96.415622 100.118354 105.118254 114.093965] [  2.253241  91.415726 100.118355 114.09396 ]
stimulus/presentation/photostimulus_1 (17383,) (8692,) 19.666795 45.64769
[91.415722 91.415822 91.415922] (array([1.000000e-04, 3.677898e+00, 3.702732e+00, 8.842712e+00,
       8.843552e+00, 8.975711e+00]), array([299994,      1,      1,      1,      1,      1])) 0.09841251373291016
[ 91.415722  96.415622 100.118354 105.118254 114.093965] [  2.253241  91.415726 100.118355 114.09396 ]
0.9796915054321289
[ 3  4  5  6  7  8  9 10 11 12] [5.5032829e-03 5.2481773e-03 8.2000000e+01 8.2000000e+01 8.2000000e+01
 8.2000000e+01 8.2000000e+01 8.2000000e+01 8.2000000e+01 8.2000000e+01
 8.2000000e+01 8.2000000e+01] (356, 50000)
3 [0.3001 0.3111 0.8001 0.8111 1.3002 1.3112 1.8002 1.8112 2.3002 2.3112
 2.8002 2.8112 3.3003 3.3113 3.8003 3.8113 4.3003 4.3113 4.8003 4.8113] [10 10 10 10] 82.0
4 [0.3001 0.3111 0.8001 0.8111 1.3002 1.3112 1.8002 1.8112 2.3002 2.3112
 2.8002 2.8112 3.3003 3.3113 3.8003 3.8113 4.3003 4.3113 4.8003 4.8113] [10 10 10 10] 82.0
5 [0.3001 0.3111 0.8001 0.8111 1.3002 1.3112 1.8002 1.8112 2.3002 2.3112
 2.8002 2.8112 3.3003 3.3113 3.8003 3.8113 4.3003 4.3113 4.8003 4.8113] [10 10 10 10] 82.0
3.1729821171875017 [0.1  0.09 0.09 0.09 0.09 0.09 0.09 0.09 0.13 0.14 0.14 0.14 0.14 0.14
 0.14 0.14 0.14 0.14 0.14 0.1  0.09 0.09 0.09 0.09 0.09 0.1  0.09 0.09
[... 22 more lines not kept]
```

```
sub-216219_ses-20130815_obj-12g09i6_behavior+oph (11189, 69) {b'IT': 20, b'unknown': 49} 62 {b'non-performing': 10, b'miss': 23, b'hit': 48} b'216219_2013-08-15_5' b'Imaging session for PT and IT neurons during audio delay task' 0 [95.06287384033203, 151.8781280517578]
sub-216219_ses-20130815_obj-1eyeli4_behavior+oph (11479, 59) {b'unknown': 44, b'IT': 15} 52 {b'hit': 55, b'non-performing': 8, b'miss': 22} b'216219_2013-08-15_18' b'Imaging session for PT and IT neurons during audio delay task' 0 [162.9663543701172, 43.3383674621582]
sub-216219_ses-20130815_obj-1u51sit_behavior+oph (11287, 67) {b'unknown': 40, b'IT': 26, b'interneuron': 1} 53 {b'hit': 52, b'non-performing': 11, b'miss': 21} b'216219_2013-08-15_12' b'Imaging session for PT and IT neurons during audio delay task' 0 [33.09714126586914, 44.8505744934082]
sub-216219_ses-20130816_obj-1ajdqvr_behavior+oph (11603, 145) {b'unknown': 114, b'IT': 31} 128 {b'miss': 18, b'non-performing': 8, b'hit': 58} b'216219_2013-08-16_2' b'Imaging session for PT and IT neurons during audio delay task' 0 [129.5904541015625, 632.9312744140625]
sub-216219_ses-20130816_obj-1do4dq2_behavior+oph (7588, 135) {b'unknown': 98, b'IT': 37} 124 {b'miss': 5, b'non-performing': 3, b'hit': 50} b'216219_2013-08-16_21' b'Imaging session for PT and IT neurons during audio delay task' 0 [118.33441925048828, 155.73243713378906]
sub-216219_ses-20130816_obj-1hn4ta1_behavior+oph (13069, 91) {b'unknown': 58, b'IT': 33} 72 {b'miss': 26, b'non-performing': 3, b'hit': 65} b'216219_2013-08-16_6' b'Imaging session for PT and IT neurons during audio delay task' 0 [285.10540771484375, 144.0465087890625]
sub-216219_ses-20130819_obj-17f2orf_behavior+oph (11448, 87) {b'IT': 23, b'unknown': 64} 79 {b'hit': 66, b'miss': 17, b'non-performing': 4, b'ignore': 1} b'216219_2013-08-19_20' b'Imaging session for PT and IT neurons during audio delay task' 0 [57.79545593261719, 71.73248291015625]
sub-216219_ses-20130816_obj-n71k1t_behavior+ophy (10716, 121) {b'unknown':
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/li-2015; cat > entries/li-2015/alm.py <<'E'
"""Loading the recordings of Li, Chen, Guo, Gerfen & Svoboda (2015) from its three deposits.

- DANDI:000010, version 0.220126.1905: electrophysiology and imaging, NWB 2.
- CRCNS:alm-1: electrophysiology, the NWB 1.0 files under alm-1/live/datafiles/nwb_files.
- CRCNS:alm-2: imaging, the MATLAB files in alm-2/live/datafiles.tar.gz.

Everything is streamed and reduced while it loads; nothing is written to disk.

Where parameters come from
--------------------------
"the authors' script" is the MATLAB code that ships inside alm-1 (live/matlab_scripts/analyses_scripts)
and alm-2 (live/analysis_scripts). The claims file allows an author to use it to settle a detail the
paper leaves open. Each function names the script it follows.
"""
import collections
import io
import json
import re
import tarfile
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import fsspec
import h5py
import numpy as np
import remfile
import scipy.io as sio

DANDISET, VERSION = "000010", "0.220126.1905"
API = "https://api.dandiarchive.org/api"
BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
NWB1 = "alm-1/live/datafiles/nwb_files/"
FS = 10000.0  # Hz, sampling of the lick and laser traces (checked in _trace_starts)


def retry(fn, *a, n=4):
    """Call fn again after a dropped connection."""
    for i in range(n):
        try:
            return fn(*a)
        except Exception:
            if i == n - 1:
                raise
            time.sleep(3 * (i + 1))


# ---------------------------------------------------------------- listings
def dandi_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    res = json.load(urllib.request.urlopen(url))["results"]
    return sorted((a["path"], a["asset_id"]) for a in res)


def crcns_keys(prefix):
    xml = urllib.request.urlopen(f"{BUCKET}?list-type=2&prefix={prefix}").read().decode()
    return sorted(k for k in re.findall(r"<Key>(.*?)</Key>", xml) if not k.endswith("/"))


def crcns_md5(dataset):
    txt = urllib.request.urlopen(f"{BUCKET}{dataset}/live/checksums.md5").read().decode()
    return dict(reversed(line.split(None, 1)) for line in txt.splitlines() if line.strip())


def open_nwb(url):
    return h5py.File(remfile.File(url), "r")


def dandi_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


# ---------------------------------------------------------------- electrophysiology
# A session is a dict:
#   name, mouse
#   right  instructed lick right (pole posterior), left, hit, err, nolick, early, good   bool, per trial
#   stim   0 no light, 1 light on PT axons, 2 light on IT axons, 9 other light (not to be analysed)
#   start, pole_in, pole_out, cue   s, session time, per trial
#   units  list of dict(t spike times in s, trial index of each spike, types, wave mean waveform, chan)

def _pulses(row):
    """Onsets (s from trace start), widths (s) and peak of the light pulses in one trial's power trace."""
    peak = float(row.max())
    if peak < 1.0:  # mW; the traces of trials without light stay below 0.1
        return np.zeros(0), np.zeros(0), peak
    d = np.diff((row > 0.3 * peak).astype(np.int8), prepend=0, append=0)
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    return on / FS, (off - on) / FS, peak


def load_crcns_ephys(key, traces=True):
    f = open_nwb(BUCKET + key)
    name = key.split("data_structure_")[1][:-4]
    s = dict(name=name, mouse=name[3:9])
    rows = [r.decode() for r in f["analysis/trial_type_string"][()]]
    mat = dict(zip(rows, f["analysis/trial_type_mat"][()].astype(bool)))
    start = f["analysis/trial_start_times"][()].astype(float)
    n = len(start)
    s["right"] = mat["HitR"] | mat["ErrR"] | mat["NoLickR"]
    s["left"] = mat["HitL"] | mat["ErrL"] | mat["NoLickL"]
    s["hit"], s["err"] = mat["HitR"] | mat["HitL"], mat["ErrR"] | mat["ErrL"]
    s["nolick"], s["early"] = mat["NoLickR"] | mat["NoLickL"], mat["LickEarly"]
    s["stimrow"] = mat["StimTrials"]
    s["start"] = start
    for k, p in (("pole_in", "pole_in"), ("pole_out", "pole_out"), ("cue", "auditory_cue")):
        s[k] = f[f"stimulus/presentation/{p}/timestamps"][()]
    tags, t0 = [], np.full(n, np.nan)
    for i in range(n):
        e = f[f"epochs/trial_{i + 1:03d}"]
        tags.append([x.decode() for x in e["tags"][()]])
        t0[i] = e["start_time"][()]
    s["start"] = t0
    s["good"] = np.array(["Good trial" in t for t in tags])
    code = {"non-stimulation trial": 0, "PT axonal stimulation": 1, "IT axonal stimulation": 2}
    s["stim"] = np.array([next((code[x] for x in t if x in code), 9) for t in tags])
    s["tags"] = collections.Counter(x for t in tags for x in t)
    s["genotype"] = f["general/subject/genotype"][()].decode()
    s["notes"] = f["general/notes"][()].decode()
    s["site"] = {k: f["general/optogenetics"][k]["location"][()].decode()
                 for k in f["general/optogenetics"]} if "general/optogenetics" in f else {}
    u = f["processing/extracellular_units"]
    types = {}
    for x in u["UnitTimes/cell_types"][()]:
        a, b = x.decode().split(" - ", 1) if " - " in x.decode() else (x.decode(), "")
        types[a.strip()] = [y.strip() for y in b.split(" and ")]
    s["units"] = []
    for k in sorted(x for x in u["UnitTimes"] if re.fullmatch(r"unit_\d+", x)):
        g, w = u["UnitTimes"][k], u["EventWaveform"][k]
        s["units"].append(dict(
            t=g["times"][()], trial=g["trial_ids"][()].astype(int) - 1, types=types.get(k, []),
            wave=w["data"][()].mean(0), chan=float(np.median(w["electrode_idx"][()]))))
    if traces:
        _add_traces(f, s)
    f.close()
    return s


def _trace_starts(f, path, n_guess=50000):
    """First time stamp of each trial's trace, and its length in samples."""
    d = f[path + "/timestamps"]
    head = d[:4 * n_guess]
    gaps = np.flatnonzero(np.abs(np.diff(head) - 1 / FS) > 5e-6)
    m = int(gaps[0]) + 1
    assert len(d) % m == 0, (len(d), m)
    t = d[()].reshape(-1, m)
    assert np.allclose(t[:, -1] - t[:, 0], (m - 1) / FS, atol=1e-3)
    return t[:, 0].copy(), m


def _add_traces(f, s, window=(-1.0, 1.0)):
    """Light pulses of every trial, and the lick (photodiode) trace at 1 kHz around the go cue."""
    p = "acquisition/timeseries/lick_trace"
    n = len(s["start"])
    s["lick"] = np.full((n, int(round((window[1] - window[0]) * 1000))), np.nan, "f4")
    s["pulse_on"], s["pulse_width"] = [np.zeros(0)] * n, [np.zeros(0)] * n
    s["power"] = np.full(n, np.nan)
    if p not in f:
        return
    t0, m = _trace_starts(f, p)
    idx = np.abs(s["start"][None] - t0[:, None]).argmin(1)
    ok = np.abs(s["start"][idx] - t0) < 0.05
    s["trace_unmatched"], s["trace_len"], s["n_traces"] = int((~ok).sum()), m / FS, len(t0)
    x = f[p + "/data"][()].reshape(-1, m)
    for j, i in enumerate(idx):
        if ok[j] and np.isfinite(s["cue"][i]):
            a = int(round((s["cue"][i] - t0[j] + window[0]) * FS))
            b = a + s["lick"].shape[1] * 10
            if a >= 0 and b <= m:
                s["lick"][i] = x[j, a:b].reshape(-1, 10).mean(1)
    del x
    q = [k for k in f["stimulus/presentation"] if k.startswith("photostimulus")]
    s["n_photostimulus"] = len(q)
    for k in q:
        d = f[f"stimulus/presentation/{k}/data"]
        if d.shape[0] != len(t0) * m:
            s["photostimulus_mismatch"] = d.shape
            continue
        x = d[()].reshape(-1, m)
        for j, i in enumerate(idx):
            if ok[j]:
                on, w, pk = _pulses(x[j])
                if not np.isfinite(s["power"][i]) or pk > s["power"][i]:
                    s["pulse_on"][i], s["pulse_width"][i], s["power"][i] = on + t0[j], w, pk
        del x


def load_dandi_ephys(asset, traces=False):
    path, aid = asset
    f = open_nwb(dandi_url(aid))
    txt = lambda d: np.array([x.decode() if isinstance(x, bytes) else str(x) for x in d[()]])
    t = f["intervals/trials"]
    s = dict(name=path.split("/")[1].split("_behavior")[0], mouse=path[4:10],
             identifier=f["identifier"][()].decode())
    ins, out = txt(t["trial_instruction"]), txt(t["outcome"])
    s["right"], s["left"] = ins == "right", ins == "left"
    s["hit"], s["err"], s["nolick"] = out == "hit", out == "miss", out == "ignore"
    s["good"] = out != "non-performing"
    s["early"] = txt(t["early_lick"]) == "early"
    s["start"], s["stop"] = t["start_time"][()], t["stop_time"][()]
    n = len(ins)
    ev = f["acquisition/BehavioralEvents"]
    for k, e in (("pole_in", "sample"), ("pole_out", "delay"), ("cue", "go")):
        s[k] = np.full(n, np.nan)
        x = ev[e]["timestamps"][()]
        i = np.searchsorted(s["start"], x, side="right") - 1
        s[k][i] = x
    s["stim"] = np.zeros(n, int)
    s["light_on"], s["light_off"] = np.full(n, np.nan), np.full(n, np.nan)
    s["light_sites"] = {}
    if "photostim_start_time" in ev:
        g = ev["photostim_start_time"]
        i = np.searchsorted(s["start"], g["timestamps"][()], side="right") - 1
        s["stim"][i] = 1
        s["light_on"][i] = g["timestamps"][()]
        s["light_off"][i] = ev["photostim_stop_time/timestamps"][()]
        s["light_sites"] = dict(collections.Counter(g["control"][()].tolist()))
    s["stim_series"] = list(f["stimulus/presentation"])
    s["ogen_sites"] = list(f["general/optogenetics"]) if "general/optogenetics" in f else []
    s["genotype"] = f["general/subject/genotype"][()].decode()
    u = f["units"]
    end = u["spike_times_index"][()]
    st = u["spike_times"][()]
    wave, ct, ql = u["waveform_mean"][()], txt(u["cell_type"]), txt(u["quality"])
    el = u["electrodes"][()]
    oi, oe = u["obs_intervals"][()], u["obs_intervals_index"][()]
    s["units"] = []
    for k in range(len(end)):
        a = st[end[k - 1] if k else 0:end[k]]
        i = np.searchsorted(s["start"], a, side="right") - 1
        o = oi[oe[k - 1] if k else 0:oe[k]]
        s["units"].append(dict(t=a, trial=i, types=[ct[k]], wave=wave[k], chan=float(el[k]),
                               quality=ql[k], obs=(o[0, 0], o[-1, 1], len(o)) if len(o) else None))
    f.close()
    return s


def _job(a):
    fn, x, kw = a
    return retry(lambda: fn(x, **kw))


def load_many(fn, items, workers=4, **kw):
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_job, [(fn, x, kw) for x in items]))
E
cat > $TMPDIR/t1.py <<'E'
import sys,os,time,resource; sys.path.insert(0,'entries/li-2015')
import alm,numpy as np
t=time.time(); s=alm.load_crcns_ephys(alm.NWB1+sys.argv[1]); print(s['name'],time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(s['tags'],s['site'],s['notes'],s['genotype'][:60],len(s['units']),s.get('trace_unmatched'),s.get('trace_len'),s.get('n_traces'),len(s['start']),s['n_photostimulus'])
i=[k for k in range(len(s['start'])) if len(s['pulse_on'][k])][:3]
for k in i: print(s['stim'][k],(s['pulse_on'][k]-s['start'][k]).round(3),s['pulse_width'][k][:3],s['power'][k])
E
cd $TMPDIR; for x in ANM219037_20131117 ANM218453_20131014 ANM221977_20140118; do v/bin/python t1.py data_structure_$x.nwb & done; wait
```

```
ANM221977_20140118 4.751233816146851 0.213092
Counter({'Good trial': 163, 'non-stimulation trial': 119, 'HitL': 58, 'HitR': 57, 'StimTrials': 57, 'IT axonal stimulation': 50, 'ErrR': 37, 'LickEarly': 18, 'Non-performing': 15, 'ErrL': 14, 'discard': 9, 'NoLickR': 3, 'NoLickL': 2}) {'site_2': '[2.5, 1.5, 0.0] in mm\natlas location: ALM'} behavior,extracellular,photostim animalGeneCopy: 1
animalGeneModification: tlx-cre
animalGene 15 0 5.0 175 178 1
9 [0.694 0.794 0.894 0.994 1.094 1.194 1.294 1.394 1.494 1.594 1.694 1.794
 1.894 1.994 2.051 2.094 2.194 2.194 2.294 2.394 2.494 2.594] [0.0574 0.0574 0.0575] 47.099998474121094
9 [0.694 0.794 0.894 0.994 1.094 1.194 1.294 1.394 1.494 1.594 1.694 1.794
 1.894 1.994 2.094 2.194 2.294 2.394 2.494 2.551 2.594] [0.0575 0.0574 0.0574] 47.099998474121094
9 [0.699 0.699 0.799 0.799 0.899 0.899 0.946 0.999 1.099 1.099 1.146 1.199
 1.246 1.299 1.399 1.499 1.599 1.699 1.799 1.799 1.899 1.946 1.999 1.999
 2.099 2.199 2.199 2.299 2.399 2.499 2.499 2.599 2.646] [0.0004 0.0467 0.0002] 6.252837181091309
ANM219037_20131117 5.995299339294434 0.315728
Counter({'Good trial': 349, 'non-stimulation trial': 264, 'HitL': 147, 'HitR': 146, 'PT axonal stimulation': 93, 'StimTrials': 92, 'ErrR': 33, 'ErrL': 23, 'LickEarly': 19, 'Non-performing': 8}) {'site_1': '[-5, -1, 5] in mm\natlas location: PONS'} behavior,extracellular,photostim animalGeneCopy: 1
animalGeneModification: sim1-cre
animalGen 17 0 5.0 356 357 1
1 [0.3   0.311 0.8   0.811 1.3   1.311 1.8   1.811 2.3   2.311 2.8   2.811
 3.3   3.311 3.8   3.811 4.3   4.311 4.8   4.811] [0.001 0.001 0.001] 82.0
1 [0.3   0.311 0.8   0.811 1.3   1.311 1.8   1.811 2.3   2.311 2.8   2.811
 3.3   3.311 3.8   3.811 4.3   4.311 4.8   4.811] [0.001 0.001 0.001] 82.0
1 [0.3   0.311 0.8   0.811 1.3   1.311 1.8   1.811 2.3   2.311 2.8   2.811
[... 5 more lines not kept]
```

**Agent**

Loading takes about 6 s per session, so I'm running all 99 sessions from both archives at once, with the imaging survey alongside.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > all.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/li-2015')
import alm
if __name__=='__main__':
    t=time.time()
    if sys.argv[1]=='c':
        K=alm.crcns_keys(alm.NWB1); S=alm.load_many(alm.load_crcns_ephys,K,workers=3); pickle.dump(S,open('crcns.pkl','wb'))
    else:
        A=[a for a in alm.dandi_assets() if 'ecephys' in a[0]]; S=alm.load_many(alm.load_dandi_ephys,A,workers=2); pickle.dump(S,open('dandi.pkl','wb'))
    print(sys.argv[1],len(S),sum(len(s['units']) for s in S),time.time()-t)
E
v/bin/python all.py c & v/bin/python all.py d & wait; free -g | head -2
```

```
d 99 1441 159.9560205936432
c 99 1408 193.93954277038574
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           4          14
Shell cwd was reset to
```

**Agent**

Both copies load: CRCNS holds 1,408 units over 99 sessions, DANDI 1,441 rows. Now the survey: trial types, light conditions, cell types and how the copies match.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s1.py <<'E'
import pickle,numpy as np,collections
C=pickle.load(open('crcns.pkl','rb')); 
print(sum((s['tags'] for s in C),collections.Counter()))
geno=collections.OrderedDict()
for s in C:
    st=collections.Counter(s['stim'][s['good']].tolist())
    sig=collections.Counter()
    for i in np.where(s['stim']==9)[0]:
        on=s['pulse_on'][i]
        sig[(len(on),round(float(s['power'][i]),0) if np.isfinite(s['power'][i]) else None)]+=1
    print(s['name'],s['genotype'].split('\n')[1][-22:],'n',len(s['start']),'u',len(s['units']),'stim',dict(st),'site',[v[:16] for v in s['site'].values()],'nph',s.get('n_photostimulus'),'len',s.get('trace_len'),s.get('trace_unmatched'),'mm',s.get('photostimulus_mismatch'),'9:',sig.most_common(3))
print(collections.Counter(tuple(u['types']) for s in C for u in s['units']))
E
v/bin/python s1.py
cat > s2.py <<'E'
import pickle,numpy as np,collections
D=pickle.load(open('dandi.pkl','rb')); C=pickle.load(open('crcns.pkl','rb'))
print(collections.Counter(u['types'][0] for s in D for u in s['units']),collections.Counter(u['quality'] for s in D for u in s['units']))
print(collections.Counter(str(s['ogen_sites'])+str(s['stim_series'])+str(s['light_sites'].keys()) for s in D))
# match sessions by n trials+mouse+start
tot=collections.Counter(); bad=[]
for d in D:
    c=[c for c in C if c['mouse']==d['mouse'] and c['name'][10:18]==d['name'].split('ses-')[1][:8] and len(c['start'])==len(d['start']) and np.nanmax(abs(c['start']-d['start']))<.01]
    if len(c)!=1: print('nomatch',d['name'],len(c),[(x['name'],len(x['start']),len(d['start'])) for x in C if x['mouse']==d['mouse'] and x['name'][10:18]==d['name'].split('ses-')[1][:8]]); continue
    c=c[0]; tot['sess']+=1
    for k in('right','left','hit','err','nolick','early','good'):
        g=c['good']&d['good']; tot[k+'_diff']+=int((c[k][g]!=d[k][g]).sum()); 
    tot['good_diff']+=int((c['good']!=d['good']).sum()); 
    if (c['good']!=d['good']).sum(): bad.append((c['name'],int(c['good'].sum()),int(d['good'].sum())))
    for k in('pole_in','pole_out','cue'):
        x=abs(c[k]-d[k]); tot[k+'_max']=max(tot[k+'_max'],round(float(np.nanmax(x)),5)); tot[k+'_nan']+=int((np.isnan(c[k])!=np.isnan(d[k])).sum())
    m=(c['stim'],d['stim']); 
    for a,b in zip(*m): tot['stim',int(a),int(b)]+=1
    used=collections.Counter()
    for j,u in enumerate(d['units']):
        e=[i for i,v in enumerate(c['units']) if len(v['t'])==len(u['t']) and np.allclose(v['t'],u['t'],atol=1e-3)]
        if not e:
            e=[i for i,v in enumerate(c['units']) if len(u['t']) and len(v['t'])>=1 and np.isin(np.round(u['t'],3),np.round(v['t'],3)).mean()>.8]; tot['approx']+=len(e)
        if len(e)!=1: tot['unit_unmatched',len(e)]+=1; continue
        used[e[0]]+=1; tot['type',tuple(c['units'][e[0]]['types']),u['types'][0]]+=1
        tot['trialdiff']+= int(len(c['units'][e[0]]['trial'])==len(u['trial']) and (c['units'][e[0]]['trial']!=u['trial']).mean()>.0)
        w=c['units'][e[0]]['wave']; 
    tot['matched']+=len(used); tot['rows']+=len(d['units']); tot['cunits']+=len(c['units']); tot['dups']+=sum(v-1 for v in used.values())
for k,v in tot.items(): print(k,v)
print(bad[:20])
u=D[0]['units'][0]; print(u['wave'],C[0]['units'][0]['wave'],u['obs'],D[0]['stop'][:3]-D[0]['start'][:3])
E
v/bin/python s2.py
```

```
Counter({'Good trial': 28465, 'non-stimulation trial': 19492, 'HitR': 12137, 'StimTrials': 10951, 'HitL': 10729, 'discard': 4756, 'PT axonal stimulation': 4029, 'LickEarly': 3676, 'ErrL': 3431, 'IT axonal stimulation': 3162, 'ErrR': 3031, 'Non-performing': 2974, 'NoLickR': 233, 'NoLickL': 224})
ANM210861_20130701 Modification: sim1-cre n 423 u 30 stim {0: 313, 9: 94} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 95)]
ANM210861_20130702 Modification: sim1-cre n 384 u 16 stim {0: 285, 9: 77} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 79)]
ANM210861_20130703 Modification: sim1-cre n 483 u 12 stim {0: 362, 9: 108} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 109)]
ANM210862_20130626 Modification: sim1-cre n 292 u 25 stim {0: 205, 9: 57} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 58)]
ANM210862_20130627 Modification: sim1-cre n 299 u 21 stim {0: 197, 9: 56} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 60)]
ANM210862_20130628 Modification: sim1-cre n 380 u 7 stim {0: 264, 9: 91} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 97)]
ANM210863_20130626 Modification: sim1-cre n 350 u 27 stim {0: 238, 9: 68} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 70)]
ANM210863_20130627 Modification: sim1-cre n 319 u 29 stim {0: 227, 9: 63} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 66)]
ANM210863_20130628 Modification: sim1-cre n 362 u 34 stim {0: 271, 9: 79} site ['[-5, -1, 5] in m'] nph 0 len 5.0 0 mm None 9: [((0, None), 80)]
ANM214427_20130805 Modification: rbp4-cre n 320 u 12 stim {0: 243, 1: 39, 2: 32} site ['[2.5, 1.5, 0.0] ', '[-5, -1, 5] in m'] nph 2 len 5.0 0 mm None 9: []
ANM214427_20130806 Modification: rbp4-cre n 243 u 3 stim {0: 156, 2: 28, 1: 27} site ['[2.5, 1.5, 0.0] ', '[-5, -1, 5] in m'] nph 2 len 5.0 0 mm None 9: [((0, None), 4), ((41, 47.0), 2), ((45, 47.0), 2)]
ANM214427_20130807 Modification: rbp4
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s3.py <<'E'
import pickle,numpy as np,collections
D=pickle.load(open('dandi.pkl','rb')); C=pickle.load(open('crcns.pkl','rb'))
P=[]
for d in D:
    c=[c for c in C if c['mouse']==d['mouse'] and len(c['start'])==len(d['start']) and np.nanmax(abs(c['start']-d['start']))<.01][0]; P.append((c,d))
tot=collections.Counter()
for c,d in P:
    x=abs(c['cue']-d['cue']); b=np.where(x>.01)[0]; miss=np.isfinite(c['cue'])&~np.isfinite(d['cue']); add=~np.isfinite(c['cue'])&np.isfinite(d['cue'])
    g=c['good']!=d['good']
    # stage events raw count
    if len(b) or miss.sum() or add.sum() or g.sum(): print(c['name'],'cue>10ms',len(b),b[:3],(d['cue'][b]-c['cue'][b])[:3].round(2),'miss',miss.sum(),'add',add.sum(),'gooddiff',g.sum(),'c good only',(c['good']&~d['good']).sum(),'tags stim9 among',(c['stim'][g]==9).sum(), 'start diffs sorted',np.all(np.diff(d['start'])>0))
n=0
for c,d in P[:99]:
    for u in d['units']:
        best=max(c['units'],key=lambda v:np.isin(np.round(u['t'],4),np.round(v['t'],4)).mean()); 
        extra=~np.isin(np.round(best['t'],3),np.round(u['t'],3)); tot['c_only']+=extra.sum(); tot['n']+=len(best['t'])
        tr=best['trial'][extra]; tot['c_only_ongood']+=c['good'][tr].sum(); tot['c_only_dgood']+=d['good'][tr].sum(); tot['c_only_stim0good']+=(c['good'][tr]&(c['stim'][tr]==0)&(c['hit'][tr]|c['err'][tr])).sum()
        rel=best['t'][extra]-c['start'][tr]
        tot['d_only']+=(~np.isin(np.round(u['t'],3),np.round(best['t'],3))).sum()
    
        if n<8: n+=1; print(c['name'],len(best['t']),len(u['t']),extra.sum(),np.percentile(rel,[0,50,100]) if extra.any() else '',collections.Counter(tr.tolist()).most_common(3))
print(tot)
# within a trial how long
c,d=P[0]; u=c['units'][0]; print(np.percentile(u['t']-c['start'][u['trial']],[0,1,50,99,100]))
E
v/bin/python s3.py &
cat > m1.py <<'E'
import fsspec,tarfile,scipy.io as sio,io,h5py,sys,numpy as np,collections
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/alm-1/live/datafiles/"
def run():
    out=[]
    f=fsspec.open(B+"meta_data_files.tar.gz").open(); tf=tarfile.open(fileobj=f,mode='r|gz')
    def dump(x,p):
        if hasattr(x,'_fieldnames'):
            for k in x._fieldnames: dump(getattr(x,k),p+'.'+k)
        else: print(p,repr(x)[:300].replace('\n',' '))
    for m in tf:
        if any(k in m.name for k in('ANM218693_20131203','ANM210861_20130701','ANM219033_20131116')): 
            r=sio.loadmat(io.BytesIO(tf.extractfile(m).read()),squeeze_me=True,struct_as_record=False); print(m.name); dump(r['meta_data'],'')
run()
E
v/bin/python m1.py > m1.txt &
cat > m2.py <<'E'
import fsspec,tarfile,scipy.io as sio,io,h5py,sys,numpy as np,collections
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/alm-1/live/datafiles/data_structure_files/data_structure_%s.tar.gz"%sys.argv[1]
f=fsspec.open(B,block_size=2**23).open(); tf=tarfile.open(fileobj=f,mode='r|gz')
for m in tf:
    if not m.isfile(): continue
    b=tf.extractfile(m).read(); print(m.name,m.size,b[:20])
    o=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)['obj']
    h=o.trialPropertiesHash; print(list(h.keyNames),h.descr); 
    print(collections.Counter(np.asarray(h.value[4],float).tolist()),collections.Counter(np.asarray(h.value[3],float).tolist()))
    a=o.timeSeriesArrayHash; v=np.atleast_1d(a.value)[0]; print(a.keyNames,a.descr,v.id,v.idStr,getattr(v,'idStrDetailed',None),v.valueMatrix.shape)
    M=v.valueMatrix; 
    if M.ndim==2 and M.shape[1]>1:
        tr=v.trial; st=np.where(np.isnan(np.asarray(h.value[4],float)))[0]+1
        for c in range(1,M.shape[1]):
            for t in st[10:14]:
                r=M[tr==t,c]; k=np.diff((r>r.max()*.3).astype(int)); print(c,t,r.max(),(np.where(k==1)[0]/1e4)[:40].round(3))
    d=o.descrHash if hasattr(o,'descrHash') else None
    if d is not None: print(d._fieldnames,str(d.value)[:300])
    break
E
v/bin/python m2.py ANM218693 > m2a.txt 2>&1 & v/bin/python m2.py ANM210861 >m2b.txt 2>&1 & wait; cat m1.txt m2a.txt m2b.txt
```

```
ANM214427_20130805 cue>10ms 0 [] [] miss 0 add 0 gooddiff 1 c good only 1 tags stim9 among 0 start diffs sorted True
ANM214427_20130806 cue>10ms 0 [] [] miss 0 add 0 gooddiff 27 c good only 1 tags stim9 among 26 start diffs sorted True
ANM214427_20130807 cue>10ms 0 [] [] miss 0 add 0 gooddiff 87 c good only 0 tags stim9 among 87 start diffs sorted True
ANM214427_20130808 cue>10ms 0 [] [] miss 0 add 0 gooddiff 94 c good only 0 tags stim9 among 94 start diffs sorted True
ANM214429_20130805 cue>10ms 0 [] [] miss 0 add 0 gooddiff 1 c good only 1 tags stim9 among 0 start diffs sorted True
ANM214429_20130806 cue>10ms 0 [] [] miss 220 add 38 gooddiff 85 c good only 0 tags stim9 among 85 start diffs sorted False
ANM214429_20130807 cue>10ms 0 [] [] miss 0 add 0 gooddiff 84 c good only 0 tags stim9 among 84 start diffs sorted True
ANM214429_20130808 cue>10ms 0 [] [] miss 0 add 0 gooddiff 117 c good only 1 tags stim9 among 116 start diffs sorted True
ANM214430_20130820 cue>10ms 0 [] [] miss 0 add 0 gooddiff 36 c good only 0 tags stim9 among 36 start diffs sorted True
ANM214430_20130821 cue>10ms 0 [] [] miss 0 add 0 gooddiff 42 c good only 0 tags stim9 among 42 start diffs sorted True
ANM214430_20130822 cue>10ms 0 [] [] miss 0 add 0 gooddiff 39 c good only 0 tags stim9 among 39 start diffs sorted True
ANM214430_20130823 cue>10ms 0 [] [] miss 0 add 0 gooddiff 15 c good only 0 tags stim9 among 15 start diffs sorted True
ANM218453_20131014 cue>10ms 0 [] [] miss 0 add 0 gooddiff 1 c good only 1 tags stim9 among 0 start diffs sorted True
ANM218453_20131015 cue>10ms 0 [] [] miss 0 add 0 gooddiff 1 c good only 1 tags stim9 among 0 start diffs sorted True
ANM218453_20131016 cue>10ms 0 [] [] miss 0 add 0 gooddiff 1 c good only 1 tags stim9 among 0 start diffs sorted True
ANM218453_20131017 cue>10ms 0 [] [] miss 0 add 0 gooddiff 1 c good only 1 tags stim9 among 0 start diffs sorted True
ANM218453_20131018 cue>10ms 0 [] [] miss 0 add 0 gooddiff 2 c good only 2 tags stim9 among 0 start dif
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > m3.py <<'E'
import fsspec,tarfile,scipy.io as sio,io,sys,numpy as np,pickle,time,gc
t0=time.time()
def pulses(r,th):
    d=np.diff((r>th).astype(np.int8),prepend=0,append=0); return np.where(d==1)[0]/1e4,np.where(d==-1)[0]/1e4
an=sys.argv[1]
f=fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/alm-1/live/datafiles/data_structure_files/data_structure_%s.tar.gz"%an,block_size=2**24).open(); tf=tarfile.open(fileobj=f,mode='r|gz'); R={}
for m in tf:
    if not m.isfile(): continue
    b=io.BytesIO(tf.extractfile(m).read()); o=sio.loadmat(b,squeeze_me=True,struct_as_record=False)['obj']; del b
    v=np.atleast_1d(o.timeSeriesArrayHash.value)[0]; M=v.valueMatrix; tr=np.asarray(v.trial); ch=np.flatnonzero(np.diff(tr))+1; seg=np.r_[0,ch,len(tr)]
    ids=np.asarray(o.trialIds); st=np.asarray(o.trialStartTimes,float); h=o.trialPropertiesHash.value; out={}
    for a,e in zip(seg[:-1],seg[1:]):
        k=int(tr[a]); aom=M[a:e,1]; pw=M[a:e,2]
        on,off=pulses(aom,max(.1,aom.max()*.3)); out[k]=dict(t0=float(v.time[a]),aom=aom.max(),on=on,w=off-on,pw=pw.max())
    R[m.name.split('data_structure_')[-1][:-4]]=dict(tr=out,photo=np.asarray(h[4],float),good=np.asarray(h[3],float),pin=np.asarray(h[0],float),pout=np.asarray(h[1],float),cue=np.asarray(h[2],float),start=st,ids=ids,ucell=[u.cellType for u in np.atleast_1d(o.eventSeriesHash.value)])
    del o,M,v; gc.collect()
pickle.dump(R,open(an+'.pkl','wb')); print(an,list(R),time.time()-t0)
E
for g in "ANM218693 ANM210861" "ANM210862 ANM218453" "ANM210863 ANM218457"; do (for a in $g; do v/bin/python m3.py $a; done) & done
cat > s4.py <<'E'
import pickle,numpy as np
C=pickle.load(open('crcns.pkl','rb')); D=pickle.load(open('dandi.pkl','rb'))
for n in('ANM214429_20130806','ANM219031_20131024'):
    c=[c for c in C if c['name']==n][0]; d=[d for d in D if d['mouse']==c['mouse'] and len(d['start'])==len(c['start']) and abs(d['start']-c['start']).max()<.01][0]
    i=np.where(np.diff(c['start'])<0)[0]; print(n,i,c['start'][i],c['start'][i+1],c['start'][[0,-1]],d['name'],len(c['start']))
    for u in c['units'][:4]:
        r=u['t']-c['start'][u['trial']]; print(len(u['t']),r.min(),r.max(),np.all(np.diff(u['t'])>=0),u['trial'].min(),u['trial'].max())
    s=np.sort(c['start']); print('min gap sorted',np.diff(s).min())
print([ (s['name'],i,u['trial'].max(),len(s['start'])) for s in C for i,u in enumerate(s['units']) if u['trial'].max()>=len(s['start'])])
import collections
r=np.concatenate([np.array([ (u['t']-s['start'][np.minimum(u['trial'],len(s['start'])-1)]).min(),(u['t']-s['start'][np.minimum(u['trial'],len(s['start'])-1)]).max()]) for s in C for u in s['units']]); print('rel range',np.percentile(r,[0,1,50,99,100]))
print('len epochs',np.nanpercentile(np.concatenate([s['pole_out']-s['pole_in'] for s in C]),[0,1,50,99,100]),np.nanpercentile(np.concatenate([s['cue']-s['pole_out'] for s in C]),[0,1,50,99,100]),np.nanpercentile(np.concatenate([(s['cue']-s['start']) for s in C]),[0,1,50,99,100]))
E
v/bin/python s4.py; wait
```

```
ANM214429_20130806 [267] [3317.152814] [2.683177] [2.70873800e+00 3.36749738e+03] sub-214429_ses-20130806 575
4911 0.007350767031311989 5.470635414123535 False 4 265
778 0.011127498000860214 5.43848991394043 False 96 527
9951 0.004098156932741404 5.481627464294434 True 396 540
70267 0.003216641955077648 5.4858174324035645 False 147 572
min gap sorted 0.005604999999945903
ANM219031_20131024 [62] [1574.243896] [2.206547] [   2.206685 1122.728564] sub-219031_ses-20131024 145
5671 0.003232026705518365 5.435691833496094 True 4 62
653 0.011987709440290928 5.43886137008667 True 18 62
102 0.040230680257081985 5.458481311798096 True 4 62
1486 0.006996729411184788 5.452951431274414 True 4 62
min gap sorted 0.00013799999999974943
[('ANM210863_20130628', 1, np.int64(362), 362), ('ANM210863_20130628', 5, np.int64(362), 362), ('ANM210863_20130628', 8, np.int64(362), 362), ('ANM210863_20130628', 14, np.int64(362), 362), ('ANM210863_20130628', 22, np.int64(362), 362), ('ANM210863_20130628', 23, np.int64(362), 362), ('ANM210863_20130628', 25, np.int64(362), 362), ('ANM210863_20130628', 29, np.int64(362), 362), ('ANM210863_20130628', 33, np.int64(362), 362), ('ANM218693_20131203', 0, np.int64(367), 366), ('ANM218693_20131203', 1, np.int64(366), 366), ('ANM218693_20131203', 2, np.int64(367), 366), ('ANM218693_20131203', 3, np.int64(366), 366), ('ANM218693_20131203', 4, np.int64(367), 366), ('ANM218693_20131203', 5, np.int64(366), 366), ('ANM218693_20131203', 6, np.int64(367), 366), ('ANM218693_20131203', 7, np.int64(367), 366), ('ANM218693_20131203', 8, np.int64(367), 366), ('ANM218693_20131203', 9, np.int64(366), 366), ('ANM218693_20131203', 10, np.int64(367), 366), ('ANM218693_20131203', 11, np.int64(366), 366), ('ANM218693_20131203', 12, np.int64(367), 366), ('ANM218693_20131203', 13, np.int64(367), 366), ('ANM219031_20131025', 2, np.int64(312), 312), ('ANM219031_20131025', 3, np.int64(312), 312), ('ANM219031_20131025', 4, np.int64(312), 312), ('ANM219031_20131025', 5, np.int64(312
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s5.py <<'E'
import pickle,numpy as np,collections
for an in ('ANM210861','ANM210862','ANM210863','ANM218453','ANM218457','ANM218693'):
    R=pickle.load(open(an+'.pkl','rb'))
    for n,r in R.items():
        pat=collections.Counter()
        for k,t in r['tr'].items():
            i=np.where(r['ids']==k)[0]; i=i[0] if len(i) else None
            if i is None: continue
            on=t['on']; lab=('g' if r['good'][i]==1 else 'n')+str(r['photo'][i])
            if t['aom']<.2: pat[lab,'none']+=1; continue
            iv=np.diff(on); med=round(float(np.median(iv)),3) if len(iv) else 0
            rel=round(float(on[0]-(r['pin'][i])),1) if np.isfinite(r['pin'][i]) else None; dur=round(float(on[-1]-on[0]),1)
            pat[lab,'aom%.1f'%t['aom'],'mW%.1f'%t['pw'],'n%d'%len(on),'iv%.3f'%med,'w%.4f'%np.median(t['w']),'fromsample',rel,'dur',dur]+=1
        print(n,len(r['tr']),'cells',collections.Counter(str(c) for c in r['ucell']).most_common(5)); 
        for k,v in pat.most_common(9): print('   ',v,k)
E
v/bin/python s5.py
```

```
ANM210861_20130701 422 cells [('pyramidal', 23), ('FS', 4), ('[]', 3)]
    313 ('g0.0', 'none')
    14 ('n0.0', 'none')
    8 ('gnan', 'aom4.0', 'mW47.1', 'n13', 'iv0.100', 'w0.0632', 'fromsample', 1.3, 'dur', 1.2)
    6 ('gnan', 'aom4.0', 'mW47.1', 'n13', 'iv0.100', 'w0.0632', 'fromsample', 2.6, 'dur', 1.2)
    5 ('gnan', 'none')
    4 ('gnan', 'aom4.0', 'mW47.1', 'n13', 'iv0.100', 'w0.0632', 'fromsample', 1.5, 'dur', 1.2)
    3 ('gnan', 'aom4.0', 'mW47.1', 'n15', 'iv0.100', 'w0.0631', 'fromsample', 1.3, 'dur', 1.2)
    2 ('gnan', 'aom4.0', 'mW47.1', 'n13', 'iv0.100', 'w0.0632', 'fromsample', 2.4, 'dur', 1.2)
    2 ('gnan', 'aom4.0', 'mW47.1', 'n16', 'iv0.100', 'w0.0631', 'fromsample', 2.6, 'dur', 1.2)
ANM210861_20130702 383 cells [('pyramidal', 14), ('[]', 1), ('FS', 1)]
    285 ('g0.0', 'none')
    19 ('n0.0', 'none')
    6 ('gnan', 'aom4.0', 'mW47.1', 'n13', 'iv0.100', 'w0.0632', 'fromsample', 1.3, 'dur', 1.2)
    3 ('gnan', 'aom4.0', 'mW47.1', 'n14', 'iv0.100', 'w0.0632', 'fromsample', 3.2, 'dur', 1.2)
    3 ('gnan', 'aom4.0', 'mW47.1', 'n15', 'iv0.100', 'w0.0631', 'fromsample', 1.3, 'dur', 1.2)
    3 ('gnan', 'none')
    2 ('gnan', 'aom4.0', 'mW47.1', 'n13', 'iv0.100', 'w0.0632', 'fromsample', 2.5, 'dur', 1.2)
    2 ('gnan', 'aom4.0', 'mW47.1', 'n10', 'iv0.100', 'w0.0632', 'fromsample', 3.5, 'dur', 0.8)
    2 ('gnan', 'aom4.0', 'mW47.1', 'n14', 'iv0.100', 'w0.0632', 'fromsample', 2.8, 'dur', 1.2)
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ep1.py <<'E'
# main counts with authors' choices and variants, CRCNS
import pickle,numpy as np,collections,itertools
from scipy import stats
C=pickle.load(open('crcns.pkl','rb'))
def width(w):
    x=np.linspace(0,28,2801); y=np.interp(x,np.arange(29),w); i=y.argmin(); j=i+y[i:].argmax(); return (x[j]-x[i])/19531.25*1e3
rows=[]
for s in C:
    N=len(s['start'])
    for u in s['units']:
        ok=u['trial']<N; t=u['t'][ok]; tr=u['trial'][ok]; rec=dict(s=s['name'],m=s['mouse'],types=u['types'],w=width(u['wave']),w0=(u['wave'].argmin()+u['wave'][u['wave'].argmin():].argmax()-u['wave'].argmin()-u['wave'].argmin())/19.53125)
        cnt=lambda a,b:np.bincount(tr[(t>a[tr])&(t<b[tr])],minlength=N).astype(float)
        E=dict(s=cnt(s['pole_in'],s['pole_out']),d=cnt(s['pole_out'],s['cue']),r1=cnt(s['cue'],s['cue']+1.3),r2=cnt(s['cue'],s['cue']+1.5))
        dur=dict(s=s['pole_out']-s['pole_in'],d=s['cue']-s['pole_out'],r1=1.3,r2=1.5)
        for k in E: E[k]=E[k]/dur[k]
        lo,hi=u['trial'].min(),min(u['trial'].max(),N-1); st=np.zeros(N,bool); st[lo:hi+1]=1
        for e,tt,stb in itertools.product((0,1),(0,1),(0,1)):
            g=s['good']&np.isfinite(s['cue'])
            if e==0: g=g&~s['early']
            g=g&((s['stim']==0) if tt==0 else np.isin(s['stim'],[0,1,2]))
            if stb==0: g=g&st
            R=g&s['hit']&s['right']; L=g&s['hit']&s['left']; 
            rec['n',e,tt,stb]=(R.sum(),L.sum())
            with np.errstate(all='ignore'):
                rec['p',e,tt,stb]=[stats.ttest_ind(E[k][R],E[k][L]).pvalue if R.sum()>1 and L.sum()>1 else np.nan for k in('s','d','r1','r2')]
                rec['mR',e,tt,stb]=[E[k][R].mean() for k in E]; rec['mL',e,tt,stb]=[E[k][L].mean() for k in E]
        rows.append(rec)
pickle.dump(rows,open('rows.pkl','wb'))
w=np.array([r['w'] for r in rows]); lab=np.array([0 if r['types']==['[]'] else (2 if 'FS' in r['types'] else 1) for r in rows])
w1=np.array([ (lambda w:(w[w.argmin():].argmax())/19.53125)(np.zeros(29)) if 0 else r['w'] for r in rows])
for l in(0,1,2): print(l,(lab==l).sum(),np.percentile(w[lab==l],[0,5,50,95,100]).round(3))
print('width counts',(w<.35).sum(),(w>.45).sum(),((w>=.35)&(w<=.45)).sum())
for key in itertools.product((0,1),(0,1),(0,1)):
    for r in(2,3):
        P=np.array([x[('p',)+key] for x in rows])[lab==1]; P=np.nan_to_num(P,nan=1); a=(P[:,0]<.05)|(P[:,1]<.05); b=P[:,r]<.05; sel=a|b
        mR=np.array([x[('mR',)+key] for x in rows])[lab==1]; mL=np.array([x[('mL',)+key] for x in rows])[lab==1]
        T=[1.3,1.3,1.3 if r==2 else 1.5]; d=np.nansum((mR-mL)[:,[0,1,r]]*T,1)
        pt=np.array(['PT' in x['types'] for x in rows])[lab==1]; it=np.array(['IT' in x['types'] for x in rows])[lab==1]
        f=lambda m:((a&~b&m).sum(),(a&b&m).sum(),(~a&b&m).sum(),(sel&m&(d>0)).sum(),(sel&m&(d<0)).sum())
        print('early kept' if key[0] else 'early out','stim kept' if key[1] else 'stim out','allT' if key[2] else 'stable','r%d'%(r-1),sel.sum(),round(sel.mean(),3),'ALL prep/both/peri contra/ipsi',f(sel|True),'PT',f(pt),'IT',f(it))
E
v/bin/python ep1.py
```

```
/tmp/claude-1001/ep1.py:26: RuntimeWarning: Mean of empty slice
  rec['mR',e,tt,stb]=[E[k][R].mean() for k in E]; rec['mL',e,tt,stb]=[E[k][L].mean() for k in E]
/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:601: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, **kwds)
0 39 [0.307 0.307 0.307 0.41  0.41 ]
1 1245 [0.461 0.563 0.666 0.666 0.666]
2 124 [0.154 0.154 0.256 0.256 0.256]
width counts 158 1245 5
early out stim out stable r1 912 0.733 ALL prep/both/peri contra/ipsi (np.int64(219), np.int64(389), np.int64(304), np.int64(427), np.int64(485)) PT (np.int64(7), np.int64(16), np.int64(15), np.int64(24), np.int64(14)) IT (np.int64(5), np.int64(13), np.int64(5), np.int64(10), np.int64(13))
early out stim out stable r2 910 0.731 ALL prep/both/peri contra/ipsi (np.int64(221), np.int64(387), np.int64(302), np.int64(431), np.int64(479)) PT (np.int64(7), np.int64(16), np.int64(16), np.int64(24), np.int64(15)) IT (np.int64(6), np.int64(12), np.int64(5), np.int64(10), np.int64(13))
early out stim out allT r1 852 0.684 ALL prep/both/peri contra/ipsi (np.int64(224), np.int64(334), np.int64(294), np.int64(392), np.int64(460)) PT (np.int64(7), np.int64(10), np.int64(15), np.int64(17), np.int64(15)) IT (np.int64(4), np.int64(8), np.int64(5), np.int64(6), np.int64(11))
early out stim out allT r2 847 0.68 ALL prep/both/peri contra/ipsi (np.int64(225), np.int64(333), np.int64(289), np.int64(393), np.int64(454)) PT (np.int64(7), np.int64(10), np.int64(15), np.int64(17), np.int64(15)) IT (np.int64(4), np.int64(8), np.int64(5), np.int64(6), np.int64(11))
early out stim kept stable r1 944 0.758 ALL prep/both/peri contra/ipsi (np.int64(225), np.int64(428), np.int64(291), np.int64(436), np.int64(508)) PT (np.int64(7), np.int64(14), np.int64(17), np.int64(25), np.int64(13)) IT (np.int64(6), np.int64(1
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s6.py <<'E'
import pickle,numpy as np,collections
C=pickle.load(open('crcns.pkl','rb')); by={s['name']:s for s in C}
def off(lab0,lit,has):
    out={}
    for k in range(-3,4):
        a=np.roll(lab0,k); out[k]=int(((a!=lit)&has).sum())
    return out
print('sessions where no-light label and trace disagree >3 trials')
tw=collections.Counter()
for s in C:
    n=len(s['start'])
    if np.isfinite(s['power']).any(): lit=np.array([len(p)>0 for p in s['pulse_on']]); has=np.isfinite(s['power']); lab=s['stim']!=0
    else:
        import os
        an='ANM'+s['mouse']; R=pickle.load(open(an+'.pkl','rb'))[s['name']]; lit=np.zeros(n,bool); has=np.zeros(n,bool)
        for k,t in R['tr'].items():
            i=np.where(R['ids']==k)[0]
            if len(i): has[i[0]]=1; lit[i[0]]=t['aom']>.2
        lab=~(R['photo']==0)
    g=has&s['good']; a=int((lit&~lab&g).sum()); b=int((~lit&lab&g).sum()); tw['lit but labelled 0']+=a; tw['labelled light, none']+=b
    if a+b>3: print(s['name'],a,b,off(lab,lit,g))
print(tw)
print('--- 20 Hz trains')
for an in ('ANM218693','ANM218457','ANM218453'):
    for n,r in pickle.load(open(an+'.pkl','rb')).items():
        c=collections.Counter()
        for k,t in r['tr'].items():
            i=np.where(r['ids']==k)[0]
            if len(i)and len(t['on'])>10 and t['pw']<21: c[(round(float(t['pw']),1),round(float(t['on'][0]-r['pin'][i[0]]),1) if np.isfinite(r['pin'][i[0]]) else None)]+=1
        print(n,dict(c))
E
cat > s7.py <<'E'
import pickle,numpy as np,collections,itertools
C=pickle.load(open('crcns.pkl','rb'))
for tt in(0,1):
  for x in(0,1):
    per=collections.defaultdict(lambda:np.zeros(2)); ear=collections.defaultdict(lambda:np.zeros(2)); ss=[];es=[]
    for s in C:
        g=s['good']&(s['right']|s['left'])
        if tt==0: g=g&(s['stim']==0)
        rep=s['hit']|s['err'] if x else (s['hit']|s['err']|s['nolick'])
        a=np.array([(s['hit']&g&~s['early']).sum(),(rep&g&~s['early']).sum()]); e=np.array([(s['early']&g).sum(),g.sum()])
        per[s['mouse']]+=a; ear[s['mouse']]+=e; ss.append(a[0]/a[1]); es.append(e[0]/e[1])
    P=np.array(list(per.values()));E=np.array(list(ear.values()))
    print('all' if tt else 'nostim','nolick out' if x else 'nolick in','mouse %.1f sess %.1f pool %.1f | early mouse %.1f sess %.1f pool %.1f'%(100*(P[:,0]/P[:,1]).mean(),100*np.mean(ss),100*P[:,0].sum()/P[:,1].sum(),100*(E[:,0]/E[:,1]).mean(),100*np.mean(es),100*E[:,0].sum()/E[:,1].sum()))
from scipy.interpolate import CubicSpline
def spl(w,ref=None):
    x=np.linspace(0,28,2801); y=CubicSpline(np.arange(29),w)(x); i=y.argmin(); j=i+y[i:].argmax(); return (x[j]-x[i])/19.53125
W=[(spl(u['wave']),'FS' if 'FS' in u['types'] else ('0' if u['types']==['[]'] else 'P')) for s in C for u in s['units']]
w=np.array([a for a,_ in W]); l=np.array([b for _,b in W])
for k in('FS','0','P'): print(k,np.percentile(w[l==k],[0,5,25,50,75,95,100]).round(3))
print((w<.35).sum(),((w>=.35)&(w<=.45)).sum(),(w>.45).sum())
u=[u for s in C for u in s['units'] if u['types']==['[]']]
print(np.round(u[0]['wave']*1e5,1),np.round(u[5]['wave']*1e5,1))
E
v/bin/python s6.py; v/bin/python s7.py
```

```
sessions where no-light label and trace disagree >3 trials
ANM210861_20130701 0 5 {-3: 136, -2: 182, -1: 183, 0: 5, 1: 182, 2: 182, 3: 134}
ANM210861_20130703 0 8 {-3: 143, -2: 207, -1: 208, 0: 8, 1: 207, 2: 207, 3: 147}
ANM210862_20130626 0 5 {-3: 85, -2: 108, -1: 109, 0: 5, 1: 109, 2: 108, 3: 82}
ANM210862_20130627 41 40 {-3: 90, -2: 87, -1: 92, 0: 81, 1: 97, 2: 82, 3: 85}
ANM210862_20130628 0 4 {-3: 114, -2: 151, -1: 151, 0: 4, 1: 151, 2: 152, 3: 117}
ANM214427_20130805 0 70 {-3: 72, -2: 71, -1: 71, 0: 70, 1: 70, 2: 69, 3: 69}
ANM214429_20130805 0 102 {-3: 103, -2: 103, -1: 102, 0: 102, 1: 100, 2: 100, 3: 100}
Counter({'labelled light, none': 239, 'lit but labelled 0': 41})
--- 20 Hz trains
ANM218693_20131203 {}
ANM218693_20131204 {}
ANM218693_20131205 {}
ANM218457_20131003 {(1.5, 1.3): 19, (1.5, 1.5): 1, (1.5, 0.5): 19, (1.5, 1.8): 10, (1.5, 1.6): 1, (1.5, 2.1): 1, (1.6, 0.5): 1, (1.5, 1.9): 1, (1.5, None): 1}
ANM218457_20131004 {(1.5, 1.3): 14, (1.5, 1.8): 16, (1.6, 1.8): 1, (1.5, 0.5): 12, (1.5, 2.0): 1, (1.6, 1.3): 2, (1.5, 2.4): 1, (1.6, 0.5): 1}
ANM218457_20131005 {(1.5, 0.5): 24, (1.5, 1.8): 29, (1.5, 1.3): 22, (1.6, 1.3): 1, (1.6, 1.8): 1, (1.5, None): 4}
ANM218457_20131006 {(1.5, 0.5): 36, (1.5, 1.3): 25, (1.5, 1.8): 22, (1.5, 1.9): 1, (1.5, 2.8): 1, (1.5, 1.4): 1, (1.5, 4.0): 1}
ANM218457_20131007 {(1.5, 1.8): 27, (1.5, 1.3): 19, (1.5, 0.5): 30, (1.6, 1.3): 5, (1.6, 1.8): 6, (1.6, 1.7): 1, (1.6, 0.5): 4, (1.5, 1.5): 1}
ANM218457_20131008 {}
ANM218453_20131014 {}
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rt.py <<'E'
import pickle,numpy as np,collections
C=pickle.load(open('crcns.pkl','rb'))
# signal: baseline and events
for s in C[::12]:
    g=s['good']&s['hit']&~s['early']&(s['stim']==0); L=s['lick'][g]; b=L[:,500:1000]; r=L[:,1000:1500]
    print(s['name'],g.sum(),'nan',np.isnan(L).any(1).sum(),'base med %.3f sd(within) %.4f max(med over trials) %.3f'%(np.nanmedian(b),np.nanmedian(b.std(1)),np.nanmedian(b.max(1))),'resp max med %.3f'%np.nanmedian(r.max(1)),'min %.3f'%np.nanmedian(r.min(1)))
def rt(s,g,kind,p):
    L=s['lick'][g]; L=L[np.isfinite(L).all(1)]; 
    if not len(L): return np.array([])
    m=L[:,500:1000].mean(1,keepdims=True); sd=L[:,500:1000].std(1,keepdims=True)
    if kind=='sd': c=np.abs(L[:,1000:]-m)>p*np.maximum(sd,1e-4)
    elif kind=='frac': # fraction of session amplitude above median
        lo=np.median(L[:,500:1000]); hi=np.percentile(L[:,1000:],99); c=(L[:,1000:]-lo)>p*(hi-lo)
    else: c=L[:,1000:]>p
    f=np.where(c.any(1),c.argmax(1),np.nan); return f
for kind,ps in(('sd',(3,5,10,20)),('frac',(.05,.1,.2,.5)),('lev',(.12,.15,.2))):
    for p in ps:
        M=collections.defaultdict(list)
        for s in C:
            g=s['good']&~s['early']&(s['hit'])&(s['stim']==0); M[s['mouse']].append(rt(s,g,kind,p))
        X=[np.concatenate(v) for v in M.values()]; mn=[np.nanmean(x) for x in X]; md=[np.nanmedian(x) for x in X]
        print(kind,p,'mean of means %.1f sd %.1f; of medians %.1f sd %.1f'%(np.nanmean(mn),np.nanstd(mn,ddof=1),np.nanmean(md),np.nanstd(md,ddof=1)),'found %.2f'%np.mean([np.isfinite(x).mean() for x in X]),np.round(md).astype(int).tolist())
E
v/bin/python rt.py
```

```
/tmp/claude-1001/rt.py:21: RuntimeWarning: Mean of empty slice
  X=[np.concatenate(v) for v in M.values()]; mn=[np.nanmean(x) for x in X]; md=[np.nanmedian(x) for x in X]
/tmp/claude-1001/rt.py:21: RuntimeWarning: All-NaN slice encountered
  X=[np.concatenate(v) for v in M.values()]; mn=[np.nanmean(x) for x in X]; md=[np.nanmedian(x) for x in X]
/tmp/claude-1001/rt.py:22: RuntimeWarning: invalid value encountered in cast
  print(kind,p,'mean of means %.1f sd %.1f; of medians %.1f sd %.1f'%(np.nanmean(mn),np.nanstd(mn,ddof=1),np.nanmean(md),np.nanstd(md,ddof=1)),'found %.2f'%np.mean([np.isfinite(x).mean() for x in X]),np.round(md).astype(int).tolist())
ANM210861_20130701 38 nan 0 base med 0.121 sd(within) 0.0011 max(med over trials) 0.125 resp max med 0.187 min 0.118
ANM214427_20130808 137 nan 0 base med 0.108 sd(within) 0.0013 max(med over trials) 0.111 resp max med 4.739 min 0.103
ANM218453_20131017 76 nan 0 base med 0.095 sd(within) 0.0067 max(med over trials) 0.111 resp max med 1.599 min 0.088
ANM219030_20130830 105 nan 0 base med 0.905 sd(within) 0.0028 max(med over trials) 0.913 resp max med 0.915 min 0.850
ANM219033_20131119 192 nan 0 base med 0.075 sd(within) 0.0003 max(med over trials) 0.076 resp max med 0.127 min 0.074
ANM219037_20131117 212 nan 0 base med 0.094 sd(within) 0.0029 max(med over trials) 0.102 resp max med 0.212 min 0.089
ANM219038_20131027 126 nan 0 base med 0.083 sd(within) 0.0010 max(med over trials) 0.086 resp max med 0.184 min 0.082
ANM219248_20130924 176 nan 0 base med 0.178 sd(within) 0.0017 max(med over trials) 0.186 resp max med 0.234 min 0.126
ANM221977_20140115 124 nan 0 base med 0.219 sd(within) 0.0095 max(med over trials) 0.249 resp max med 1.585 min 0.161
sd 3 mean of means 56.0 sd 24.3; of medians 51.1 sd 20.0 found 0.98 [0, 52, 61, 37, 41, 101, 51, 44, 54, 82, 64, 53, 47, 58, 45, 44, 56, 33, 47]
sd 5 mean of means 74.2 sd 27.4; of medians 65.5 sd 18.0 found 0.95 [41, 67, 68, 46, 57, 111, 63, 50, 66, 98, 80, 64, 73, 67, 54, 51, 7
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tag.py <<'E'
import pickle,numpy as np,collections,os
C=pickle.load(open('crcns.pkl','rb'))
for n in('ANM214427_20130805','ANM214429_20130805'):
    s=[s for s in C if s['name']==n][0]; print(n,np.unique(np.round(s['power'],2),return_counts=True),[u['types'] for u in s['units'] if len(u['types'])>1])
cells=[]
for s in C:
    pt=[u for u in s['units'] if 'PT' in u['types'] or 'IT' in u['types']]
    if not pt: continue
    po,stim=s['pulse_on'],s['stim'].copy(); src='nwb'
    if s['mouse'] in('218453','218457','218693','210861','210862','210863'):
        R=pickle.load(open('ANM'+s['mouse']+'.pkl','rb'))[s['name']]; po=[np.zeros(0)]*len(stim); src='mat'
        wid=[np.zeros(0)]*len(stim)
        for k,t in R['tr'].items():
            i=np.where(R['ids']==k)[0]
            if len(i): po[i[0]]=t['on']+t['t0']; wid[i[0]]=t['w']
        ph=np.nan_to_num(R['photo'],nan=9).astype(int); stim=np.where(np.isin(ph,[2,3,4,5]),2,stim)
    for u in pt:
        k='PT' if 'PT' in u['types'] else 'IT'; code=1 if k=='PT' else 2
        T=[i for i in np.flatnonzero(stim==code) if len(po[i])]
        first=[];second=[]
        for i in T:
            o=po[i]; f=np.r_[True,np.diff(o)>.05]; first+=list(o[f]); second+=list(o[~f])
        first=np.array(first);second=np.array(second); t=np.sort(u['t'])
        def rel(p,w=.020):
            r=[]; 
            for q in p:
                a=t[np.searchsorted(t,q-w):np.searchsorted(t,q+w)]-q; r.append(a*1e3)
            return r
        cells.append(dict(s=s['name'],k=k,first=rel(first),second=rel(second),src=src,n=len(first)))
pickle.dump(cells,open('tag.pkl','wb'))
print(collections.Counter((c['k'],c['src']) for c in cells),'no pulses',[(c['s'],c['k']) for c in cells if c['n']==0])
for c in cells:
    a=np.concatenate(c['first']) if c['n'] else np.array([]); b=np.concatenate(c['second']) if len(c['second']) else np.array([])
    h=np.histogram(a,np.arange(0,20.01,.25))[0]; hb=np.histogram(b,np.arange(0,10.01,.25))[0]
    if c['n']: 
        m=h.argmax()*.25; mb=hb.argmax()*.25; f=a[(a>m-1)&(a<m+1.25)]; g=b[(b>mb-1)&(b<mb+1.25)]
        print(c['s'],c['k'],c['n'],len(c['second']),'peak %.2f n%d lat %.2f sd %.2f frac %.2f |2nd peak %.2f lat %.2f sd %.2f frac %.2f'%(m,h.max(),f.mean(),f.std(),len(f)/c['n'],mb,g.mean() if len(g) else np.nan,g.std() if len(g) else np.nan,len(g)/max(1,len(c['second']))),'base/10ms %.2f'%(len(a[a<0])/c['n']/2))
E
v/bin/python tag.py
```

```
ANM214427_20130805 (array([0.  , 0.01,  nan]), array([316,   2,   2])) []
ANM214429_20130805 (array([0.  , 0.01,  nan]), array([108, 356,   3])) []
Counter({('PT', 'nwb'): 45, ('IT', 'nwb'): 19, ('IT', 'mat'): 8}) no pulses []
ANM214427_20130806 IT 340 340 peak 3.25 n48 lat 3.28 sd 0.20 frac 0.23 |2nd peak 3.00 lat 3.11 sd 0.17 frac 0.10 base/10ms 0.04
ANM214427_20130806 PT 270 270 peak 14.00 n129 lat 14.07 sd 0.10 frac 0.66 |2nd peak 3.00 lat 3.07 sd 0.10 frac 0.66 base/10ms 0.03
ANM214427_20130808 IT 730 730 peak 14.75 n30 lat 14.88 sd 0.21 frac 0.10 |2nd peak 3.75 lat 3.88 sd 0.21 frac 0.10 base/10ms 0.01
ANM214427_20130808 IT 730 730 peak 13.75 n47 lat 13.98 sd 0.23 frac 0.14 |2nd peak 2.75 lat 2.98 sd 0.23 frac 0.14 base/10ms 0.16
ANM214429_20130806 PT 570 570 peak 13.75 n108 lat 13.87 sd 0.13 frac 0.22 |2nd peak 2.75 lat 2.87 sd 0.12 frac 0.22 base/10ms 0.03
ANM214429_20130806 PT 570 570 peak 2.50 n142 lat 2.71 sd 0.06 frac 0.33 |2nd peak 2.75 lat 2.77 sd 0.08 frac 0.36 base/10ms 0.01
ANM214429_20130807 PT 670 670 peak 3.50 n274 lat 3.66 sd 0.20 frac 0.81 |2nd peak 3.75 lat 3.88 sd 0.27 frac 0.75 base/10ms 0.01
ANM214429_20130808 PT 769 769 peak 14.00 n308 lat 14.11 sd 0.13 frac 0.60 |2nd peak 3.00 lat 3.11 sd 0.13 frac 0.60 base/10ms 0.03
ANM218453_20131014 IT 264 264 peak 4.50 n22 lat 4.52 sd 0.23 frac 0.20 |2nd peak 0.50 lat 0.69 sd 0.00 frac 0.00 base/10ms 0.05
ANM218453_20131014 IT 264 264 peak 2.50 n27 lat 2.57 sd 0.06 frac 0.12 |2nd peak 2.25 lat 2.41 sd 0.06 frac 0.08 base/10ms 0.02
ANM218453_20131015 IT 324 324 peak 3.75 n65 lat 4.00 sd 0.17 frac 0.40 |2nd peak 3.75 lat 3.86 sd 0.23 frac 0.35 base/10ms 0.02
ANM218453_20131017 IT 274 274 peak 2.50 n27 lat 2.67 sd 0.07 frac 0.11 |2nd peak 2.25 lat 2.48 sd 0.02 frac 0.03 base/10ms 0.00
ANM218453_20131018 IT 308 308 peak 4.00 n10 lat 4.26 sd 0.11 frac 0.07 |2nd peak 0.00 lat nan sd nan frac 0.00 base/10ms 0.00
ANM218457_20131006 IT 476 476 peak 2.50 n106 lat 2.63 sd 0.06 frac 0.23 |2nd peak 2.25 lat 2.37 
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > im.py <<'E'
import sys,time,io,tarfile,pickle,fsspec,numpy as np,scipy.io as sio
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/"
f=fsspec.open(B+"alm-2/live/datafiles.tar.gz",block_size=2**24).open(); tf=tarfile.open(fileobj=f,mode='r|gz'); R=[]; meta={}
t=time.time()
for m in tf:
    if '/data_' in m.name or '/meta_' in m.name:
        x=sio.loadmat(io.BytesIO(tf.extractfile(m).read()),squeeze_me=True,struct_as_record=False)
        if '/meta_' in m.name: meta[m.name]=x; continue
        o=x['obj']; v=o.timeSeriesArrayHash.value; h=o.trialPropertiesHash.value
        ct=[''.join(np.atleast_1d(c)) if isinstance(c,(str,np.ndarray)) and np.size(c) else '' for c in v[0].cellType]
        cen=np.array([[(p-1)%512,(p-1)//512] for p in [0]]) 
        cx=np.array([[((np.atleast_1d(p)-1)%512).mean(),((np.atleast_1d(p)-1)//512).mean()] for p in v[0].pixel_list])
        R.append(dict(name=m.name.split('data_')[-1][:-4],F=v[0].valueMatrix,N=v[1].valueMatrix,t=v[0].time,depth=float(v[0].depth),ct=ct,xy=cx,tts=list(o.trialTypeStr),M=np.asarray(o.trialTypeMat),start=np.asarray(o.trialStartTimes,float),pin=np.asarray(h[0],float),pout=np.asarray(h[1],float),cue=np.asarray(h[2],float),keys=[k for k in o._fieldnames],ntrace=len(v[0].time),ntr=len(v[0].trial)))
pickle.dump(R,open('im.pkl','wb'),protocol=4); print(len(R),sum(len(r['ct']) for r in R),time.time()-t)
import collections
print(collections.Counter(c for r in R for c in r['ct'])); print(collections.Counter(tuple(r['tts']) for r in R)); print(collections.Counter(r['depth'] for r in R))
print('typ',sum(r['M'].sum(1) for r in R)); 
q=np.concatenate([r['cue']-r['pin'] for r in R]); print('cue-pin',np.percentile(q,[0,1,50,99,100])); q=np.concatenate([r['pout']-r['pin'] for r in R]); print(np.percentile(q,[0,1,50,99,100])); q=np.concatenate([r['pin'] for r in R]); print(np.percentile(q,[0,1,50,99,100])); q=np.concatenate([np.diff(r['start']) for r in R]); print(np.percentile(q,[0,1,50,99,100])); print(set(np.round(1/np.median(np.diff(r['t'])),2) for r in R))
mm=list(meta.values())[0]; 
def dump(x,p):
    if hasattr(x,'_fieldnames'):
        for k in x._fieldnames: dump(getattr(x,k),p+'.'+k)
    else: print(p,repr(x)[:200].replace('\n',' '))
[dump(v,k) for k,v in mm.items() if not k.startswith('__')]
E
v/bin/python im.py
```

```
59 5215 20.712395906448364
Counter({'': 3513, 'i': 1110, 'p': 560, 'pn': 23, 'in': 9})
Counter({('HitL', 'HitR', 'ErrL', 'ErrR', 'NoLickL', 'NoLickR'): 59})
Counter({210.0: 4, 530.0: 3, 535.0: 3, 560.0: 3, 500.0: 2, 305.0: 2, 240.0: 2, 480.0: 2, 550.0: 2, 580.0: 2, 470.0: 2, 270.0: 2, 505.0: 2, 510.0: 1, 280.0: 1, 340.0: 1, 440.0: 1, 245.0: 1, 600.0: 1, 570.0: 1, 310.0: 1, 370.0: 1, 410.0: 1, 640.0: 1, 620.0: 1, 275.0: 1, 680.0: 1, 630.0: 1, 610.0: 1, 650.0: 1, 710.0: 1, 740.0: 1, 300.0: 1, 330.0: 1, 360.0: 1, 150.0: 1, 180.0: 1, 545.0: 1, 575.0: 1, 485.0: 1, 515.0: 1})
typ [1659 1574  223  417   44   12]
cue-pin [2.6 2.6 2.6 2.6 2.6]
[1.2 1.2 1.2 1.2 1.2]
[ 0.578821    0.582487    0.582988    2.67758206 16.863089  ]
[ 0.          7.61455526  8.89487871 14.42048518 26.14555256]
{np.float64(14.84)}
meta_data.species 'Mus musculus'
meta_data.animalStrain 'Ai9'
meta_data.animalGeneModification 'Rosa-lsl-tdtomato'
meta_data.animalSource 'Jackson lab'
meta_data.animalGeneCopy 1
meta_data.animalGeneticBackground 'unidentified'
meta_data.animalID 'anm216219'
meta_data.sex 'm'
meta_data.dateOfBirth '20130516'
meta_data.dateOfExperiment '20130815'
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2015; python3 - <<'E'
s=open('alm.py').read()
old=s[s.index('    for k, e in (("pole_in", "sample"), ("pole_out", "delay"), ("cue", "go")):'):s.index('    s["stim_series"]')]
new='''    order = np.argsort(s["start"], kind="stable")  # two sessions restart their clock half way

    def trial_of(x):
        return order[np.searchsorted(s["start"][order], x, side="right") - 1]

    s["clock_restarts"] = int((np.diff(s["start"]) < 0).sum())
    for k, e in (("pole_in", "sample"), ("pole_out", "delay"), ("cue", "go")):
        s[k] = np.full(n, np.nan)
        x = ev[e]["timestamps"][()]
        s[k][trial_of(x)] = x
    s["stim"] = np.zeros(n, int)
    s["light_on"], s["light_off"] = np.full(n, np.nan), np.full(n, np.nan)
    if "photostim_start_time" in ev:
        g = ev["photostim_start_time"]
        i = trial_of(g["timestamps"][()])
        s["stim"][i] = 1
        s["light_on"][i] = g["timestamps"][()]
        s["light_off"][i] = ev["photostim_stop_time/timestamps"][()]
'''
s=s.replace(old,new)
s=s.replace('''        i = np.searchsorted(s["start"], a, side="right") - 1
        o = oi''','''        i = trial_of(a)
        o = oi''')
s+='''

MAT = "alm-1/live/datafiles/data_structure_files/data_structure_{}.tar.gz"
NO_LASER_TRACE = ("ANM218453", "ANM218457", "ANM218693", "ANM210861", "ANM210862", "ANM210863")


def load_mat_light(animal):
    """Light pulses and photostimulation codes from the MATLAB files of one mouse.

    For the six mice above the alm-1 NWB files have no light trace, and codes 3 to 5 of
    PhotostimulationType read "discard". The MATLAB files have both."""
    f = fsspec.open(BUCKET + MAT.format(animal), block_size=2 ** 24).open()
    out = {}
    with tarfile.open(fileobj=f, mode="r|gz") as tf:
        for m in tf:
            if not m.isfile():
                continue
            b = io.BytesIO(tf.extractfile(m).read())
            o = sio.loadmat(b, squeeze_me=True, struct_as_record=False)["obj"]
            del b
            v = np.atleast_1d(o.timeSeriesArrayHash.value)[0]
            h = [np.asarray(x, float) for x in o.trialPropertiesHash.value]
            tr, ids = np.asarray(v.trial).astype(int), np.asarray(o.trialIds).astype(int)
            seg = np.r_[0, np.flatnonzero(np.diff(tr)) + 1, len(tr)]
            n = len(ids)
            on, width = [np.zeros(0)] * n, [np.zeros(0)] * n
            volts, power, has = np.full(n, np.nan), np.full(n, np.nan), np.zeros(n, bool)
            pos = {k: i for i, k in enumerate(ids)}
            for a, e in zip(seg[:-1], seg[1:]):
                i = pos.get(int(tr[a]))
                if i is None:
                    continue
                x = v.valueMatrix[a:e, 1]  # aom_input_trace, volts; below 0.05 without light
                has[i], volts[i] = True, x.max()
                power[i] = v.valueMatrix[a:e, 2].max()
                if x.max() > 0.2:
                    d = np.diff((x > 0.3 * x.max()).astype(np.int8), prepend=0, append=0)
                    p, q = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
                    on[i], width[i] = p / FS + float(v.time[a]), (q - p) / FS
            out[m.name.split("data_structure_")[-1][:-4]] = dict(
                pulse_on=on, pulse_width=width, volts=volts, power=power, has=has,
                code=h[4], good=h[3] == 1, pole_in=h[0], cue=h[2],
                start=np.asarray(o.trialStartTimes, float))
            del o, v
    return out


# ---------------------------------------------------------------- imaging
# A field of view is a dict:
#   name, mouse, depth (um, NaN when the copy does not give it), ct cell label, xy ROI centre in pixels
#   A       cells x trials x frames, F - 0.7 neuropil, frames LEAD before to TAIL after the cue frame
#   f0_start  cells x trials, the same signal averaged over the 0.5 s before the trial start
#   mf, mn  mean fluorescence of the ROI and of its neuropil over the session
#   right, left, hit, err, nolick, performing  per trial; start, pole_in, pole_out, cue in s
LEAD, TAIL = 60, 46
R_NEUROPIL = 0.7  # Methods, Calcium imaging data analyses, "with r = 0.7"


def _align(o):
    f = o.pop("F").astype("f8") - R_NEUROPIL * o["N"].astype("f8")
    o["mf"], o["mn"] = o.pop("Fmean"), o.pop("N").mean(1)
    t, T = o["t"], f.shape[1]
    frame = np.array([np.abs(t - c).argmin() for c in o["cue"]])
    idx = np.clip(frame[:, None] + np.arange(-LEAD, TAIL + 1)[None], 0, T - 1)
    o["A"] = f[:, idx].astype("f4")
    o["f0_start"] = np.array([f[:, max(0, i - 7):max(i, 1)].mean(1) for i in
                              np.searchsorted(t, o["start"])]).T  # 7 frames = 0.47 s at 14.84 Hz
    o["rate"] = 1 / np.median(np.diff(t))
    return o


def load_crcns_ophys(_=None):
    """All fields of view of alm-2, from one pass over datafiles.tar.gz."""
    f = fsspec.open(BUCKET + "alm-2/live/datafiles.tar.gz", block_size=2 ** 24).open()
    out, meta = [], {}
    with tarfile.open(fileobj=f, mode="r|gz") as tf:
        for m in tf:
            if not re.search(r"/(data|meta)_an", m.name):
                continue
            x = sio.loadmat(io.BytesIO(tf.extractfile(m).read()), squeeze_me=True, struct_as_record=False)
            key = re.search(r"/(?:data|meta)_(.*)\\.mat", m.name).group(1)
            if "/meta_" in m.name:
                y = x["meta_data"]
                meta[key] = dict(animal=y.animalID, strain=str(y.animalStrain), gene=str(y.animalGeneModification))
                continue
            o = x["obj"]
            roi, neu = o.timeSeriesArrayHash.value
            pin, pout, cue = [np.asarray(v, float) for v in o.trialPropertiesHash.value]
            st = np.asarray(o.trialStartTimes, float)
            mat = {k: np.asarray(o.trialTypeMat)[i].astype(bool) for i, k in enumerate(o.trialTypeStr)}
            px = [np.atleast_1d(p).astype(int) - 1 for p in roi.pixel_list]
            d = dict(name=key, mouse=key[:5], depth=float(roi.depth),
                     ct=np.array([c if isinstance(c, str) else "" for c in roi.cellType]),
                     xy=np.array([[(p // 512).mean(), (p % 512).mean()] for p in px]),
                     F=roi.valueMatrix, N=neu.valueMatrix, Fmean=roi.valueMatrix.mean(1), t=roi.time,
                     start=st, pole_in=st + pin, pole_out=st + pout, cue=st + cue,
                     right=mat["HitR"] | mat["ErrR"] | mat["NoLickR"],
                     left=mat["HitL"] | mat["ErrL"] | mat["NoLickL"],
                     hit=mat["HitR"] | mat["HitL"], err=mat["ErrR"] | mat["ErrL"],
                     nolick=mat["NoLickR"] | mat["NoLickL"], first=roi.valueMatrix[:, 0].copy())
            out.append(_align(d))
    for d in out:
        d["meta"] = meta.get(d["name"])
    return sorted(out, key=lambda d: d["name"])


def load_dandi_ophys(asset):
    path, aid = asset
    f = open_nwb(dandi_url(aid))
    txt = lambda d: np.array([x.decode() if isinstance(x, bytes) else str(x) for x in d[()]])
    t = f["intervals/trials"]
    ins, out = txt(t["trial_instruction"]), txt(t["outcome"])
    ev = f["processing/behavior/BehavioralEvents"]
    fl = f["processing/ophys/Fluorescence"]
    ps = f["processing/ophys/ImageSegmentation/PlaneSegmentation"]
    F, N = fl["RoiResponseSeries/data"][()].T, fl["NeuropilResponseSeries/data"][()].T
    s0 = fl["RoiResponseSeries/starting_time"]
    xy = []
    for k in range(F.shape[0]):
        a, b = np.nonzero(ps["image_mask"][k])
        xy.append([a.mean(), b.mean()])
    d = dict(name=path.split("/")[1].split("_behavior")[0], mouse=path[4:10], depth=np.nan,
             ct=txt(ps["cell_type"]), xy=np.array(xy), F=F, N=N, Fmean=F.mean(1),
             t=s0[()] + np.arange(F.shape[1]) / s0.attrs["rate"], included=ps["included"][()],
             start=t["start_time"][()], pole_in=ev["sample/timestamps"][()],
             pole_out=ev["delay/timestamps"][()], cue=ev["go/timestamps"][()],
             right=ins == "right", left=ins == "left", hit=out == "hit", err=out == "miss",
             nolick=out == "ignore", first=F[:, 0].copy())
    f.close()
    return _align(d)
'''
open('alm.py','w').write(s)
E
cat > $TMPDIR/im2.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/li-2015')
import alm
if __name__=='__main__':
    t=time.time()
    if sys.argv[1]=='c': pickle.dump(alm.load_crcns_ophys(),open('oc.pkl','wb'),4)
    elif sys.argv[1]=='d': pickle.dump(alm.load_many(alm.load_dandi_ophys,[a for a in alm.dandi_assets() if 'ophys' in a[0]],workers=3),open('od.pkl','wb'),4)
    else: pickle.dump(alm.load_many(alm.load_dandi_ephys,[a for a in alm.dandi_assets() if '214429_ses-20130806' in a[0] or '219031_ses-20131024' in a[0]]),open('dfix.pkl','wb'))
    print(sys.argv[1],time.time()-t)
E
cd $TMPDIR; v/bin/python im2.py c & v/bin/python im2.py d & v/bin/python im2.py e & wait
cat > ci.py <<'E'
import pickle,numpy as np,collections
O=pickle.load(open('oc.pkl','rb'));D=pickle.load(open('od.pkl','rb')); tot=collections.Counter()
print(len(O),len(D))
for d in D:
    m=[o for o in O if len(o['first'])==len(d['first']) and np.allclose(o['first'],d['first'])]
    if len(m)!=1: print('no',d['name'],len(m)); continue
    o=m[0]; tot['f']+=1
    n=min(len(o['cue']),len(d['cue'])); tot['ntr differ']+=len(o['cue'])!=len(d['cue'])
    tot['cue>1ms']+=(abs(o['cue'][:n]-d['cue'][:n])>1e-3).sum(); tot['start>1ms']+=(abs(o['start'][:n]-d['start'][:n])>1e-3).sum()
    for k in('right','left','hit','err','nolick','pole_in','pole_out'): tot[k]+=int((abs(o[k][:n].astype(float)-d[k][:n].astype(float))>1e-3).sum())
    tot['xy>1px']+=(np.abs(o['xy']-d['xy']).max(1)>1).sum(); tot['A']+=int(not np.allclose(o['A'][:,:n],d['A'][:,:n],rtol=1e-3,atol=.05))
    inc=o['mf']/o['mn']>1.05; tot['inc c']+=inc.sum(); tot['inc d']+=d['included'].sum(); tot['inc diff']+=(inc!=d['included']).sum(); tot['cells']+=len(inc)
    for a,b in zip(o['ct'],d['ct']): tot['ct',str(a),str(b)]+=1
    if o['depth'] in(480,): print(o['name'],d['name'],o['start'][:4],d['start'][:4],o['cue'][:4],d['cue'][:4],o['meta'])
print(tot); print({(o['mouse'],o['meta']['animal'],o['meta']['strain'],o['meta']['gene']) for o in O})
E
v/bin/python ci.py
```

```
e 4.060951232910156
d 89.81898140907288
c 137.64996933937073
59 59
an019_2013_08_15_480 sub-216219_ses-20130815_obj-12g09i6 [ 0.          9.50134771 20.35040431 30.05390836] [ 0.      9.5013 20.3504 30.0539] [ 3.545816   12.68400171 23.53372531 33.23756236] [ 3.5458 12.684  23.5337 33.2376] {'animal': 'anm216219', 'strain': 'Ai9', 'gene': 'Rosa-lsl-tdtomato'}
an023_2013_10_10_480 sub-217951_ses-20131010_obj-ddzzxp [ 0.          9.43396226 20.21563342 29.44743935] [ 0.      9.434  20.2156 29.4474] [ 3.183653   12.61728326 23.87295242 33.64608935] [ 3.1837 12.6173 23.8729 33.6461] {'animal': 'anm217951', 'strain': 'C57BL/6J', 'gene': '[]'}
Counter({'cells': 5215, 'xy>1px': np.int64(5197), 'inc c': np.int64(4706), 'inc d': np.int64(4706), ('ct', '', 'unknown'): 3513, ('ct', 'i', 'IT'): 1110, ('ct', 'p', 'PT'): 560, 'f': 59, ('ct', 'pn', 'Pyr'): 23, ('ct', 'in', 'interneuron'): 9, 'ntr differ': 0, 'cue>1ms': np.int64(0), 'start>1ms': np.int64(0), 'right': 0, 'left': 0, 'hit': 0, 'err': 0, 'nolick': 0, 'pole_in': 0, 'pole_out': 0, 'A': 0, 'inc diff': np.int64(0)})
{('an022', 'anm221541', 'C57BL/6J', '[]'), ('an023', 'anm217951', 'C57BL/6J', '[]'), ('an026', 'anm226244', 'C57BL/6J', '[]'), ('an019', 'anm216219', 'Ai9', 'Rosa-lsl-tdtomato')}
Shell cwd was reset to
```

**Agent**

Both copies give exactly 4,706 included cells with identical traces. Now I'm running the full set of imaging readings.

**Agent calls Bash**

```bash
cd entries/li-2015; cat >> alm.py <<'E'


# ---------------------------------------------------------------- imaging measures
RATE = 14.84  # Hz, checked in the notebook ("15 Hz" in the Methods)
SAMPLE_ON = -2.6  # s from the go cue


def frames(a, b):
    """Columns of A whose time from the cue frame is in [a, b) seconds."""
    k = np.arange(-LEAD, TAIL + 1)
    return np.flatnonzero((k / RATE >= a - 1e-9) & (k / RATE < b - 1e-9))


def kruskal_p(X):
    """Kruskal-Wallis p over the last axis (groups); X is cells x repeats x groups. Ties corrected."""
    from scipy.stats import chi2, rankdata
    c, r, g = X.shape
    N = r * g
    R = rankdata(X.reshape(c, N), axis=1)
    H = 12 / (N * (N + 1)) * (R.reshape(c, r, g).sum(1) ** 2 / r).sum(1) - 3 * (N + 1)
    S = np.sort(R, axis=1)
    ties = np.zeros(c)
    for i in np.flatnonzero((np.diff(S, axis=1) == 0).any(1)):
        n = np.unique(S[i], return_counts=True)[1].astype(float)
        ties[i] = (n ** 3 - n).sum()
    return chi2.sf(H / (1 - ties / (N ** 3 - N)), g - 1)


def ranksum_p(X, Y):
    """Wilcoxon rank sum p along axis 1. Exact for small samples by MATLAB's rule, as the authors'
    script calls MATLAB's ranksum; normal approximation with continuity correction otherwise."""
    from scipy.stats import mannwhitneyu
    small = min(X.shape[1], Y.shape[1]) < 10 and X.shape[1] + Y.shape[1] < 20
    return mannwhitneyu(X, Y, axis=1, method="exact" if small else "asymptotic").pvalue


# Response epoch, start of the task bins, F0. "script" is the authors' fcn_analyzeROI.m: frames
# -45 to 45 around the cue frame, F0 the first six of them, Kruskal-Wallis over 18 bins of the first
# 90 frames, response the mean of frames 7 to 90.
RESPONSE = {"r1": 1.3, "r2": 1.5, "r3": 3.0}
TRIAL_START = -3.18  # s from the cue, the usual start of the trial record (0.58 s before the sample)


def imaging_cells(fov, trials="correct", resp="r3", bins="i", f0="s2", script=False):
    """Per cell of one field of view: task p (right, left), selectivity p, contra minus ipsi dF/F.

    Returns a dict of arrays: task (min p of the two trial types), sel_a, d_a (reading a, the three
    epochs together), sel_b (smallest p of the three epochs), d_b (difference in the epoch where it is largest)."""
    ok = fov["hit"] if trials == "correct" else (fov["hit"] | fov["err"])
    A = fov["A"].astype("f8")
    if script:
        z = LEAD - 45
        F0, task_cols = A[:, :, z:z + 6].mean(2), np.arange(z, z + 90)
        epochs = [np.arange(z + 6, z + 90)]
    else:
        end = RESPONSE[resp]
        F0 = fov["f0_start"] if f0 == "s1" else A[:, :, frames(SAMPLE_ON - 0.5, SAMPLE_ON)].mean(2)
        a = SAMPLE_ON if bins == "i" else TRIAL_START
        c = frames(a, end)
        task_cols = c[:len(c) // 5 * 5]
        d = np.nanmedian(fov["pole_out"] - fov["cue"])
        epochs = [frames(SAMPLE_ON, end), frames(SAMPLE_ON, d), frames(d, 0), frames(0, end)]
    P, M = [], []
    for side in ("right", "left"):
        g = ok & fov[side]
        x = A[:, g]
        P.append(kruskal_p(x[:, :, task_cols].reshape(len(x), g.sum(), -1, 5).mean(3)))
        # The script tests fluorescence, not dF/F; the ranking across bins is taken on F as it does.
        M.append([(x[:, :, e].mean(2) - F0[:, g]) / F0[:, g] for e in epochs])
    out = dict(task=np.minimum(*P))
    diff = np.array([a.mean(1) - b.mean(1) for a, b in zip(*M)])
    p = np.array([ranksum_p(a, b) for a, b in zip(*M)])
    out["sel_a"], out["d_a"] = p[0], diff[0]
    if not script:
        out["sel_b"] = p[1:].min(0)
        k = np.abs(diff[1:]).argmax(0)
        out["d_b"] = np.take_along_axis(diff[1:], k[None], 0)[0]
    return out


def neighbour_stats(xy, typ, cand):
    """typ: +1 contra, -1 ipsi, 0 other. cand: the cells among which the nearest neighbour is sought.
    Returns, for the typed cells, the index of the nearest candidate and the distance matrix."""
    t = np.flatnonzero(typ)
    D = np.hypot(*(xy[t][:, None] - xy[None]).transpose(2, 0, 1))
    D[np.arange(len(t)), t] = np.inf
    D[:, ~cand] = np.inf
    return t, D
E
cat > $TMPDIR/im3.py <<'E'
import sys,time,pickle,itertools,numpy as np; sys.path.insert(0,'entries/li-2015')
import os; os.environ['OMP_NUM_THREADS']='1'
import alm
from concurrent.futures import ProcessPoolExecutor
def job(f):
    R={}
    R['script']=alm.imaging_cells(f,script=True)
    for k in itertools.product(('correct','all'),('r1','r2','r3'),('i','ii'),('s1','s2')): R[k]=alm.imaging_cells(f,*k)
    return R
if __name__=='__main__':
    O=pickle.load(open('oc.pkl','rb')); t=time.time(); out=[]
    with ProcessPoolExecutor(4) as ex: X=list(ex.map(job,O))
    print(time.time()-t)
    inc=np.concatenate([o['mf']/o['mn']>1.05 for o in O]); ct=np.concatenate([o['ct'] for o in O]); dep=np.concatenate([np.full(len(o['ct']),o['depth']) for o in O]); fv=np.concatenate([np.full(len(o['ct']),i) for i,o in enumerate(O)])
    S={k:{m:np.concatenate([x[k][m] for x in X]) for m in X[0][k]} for k in X[0]}
    pickle.dump(dict(S=S,inc=inc,ct=ct,dep=dep,fv=fv,xy=np.concatenate([o['xy'] for o in O])),open('ims.pkl','wb'))
    print('L5 PT',((ct=='p')&inc&(dep>=450)&(dep<=700)).sum(),'IT',((ct=='i')&inc&(dep>=450)&(dep<=700)).sum(),'>450',((ct=='p')&inc&(dep>450)).sum(),((ct=='i')&inc&(dep>450)).sum(),'all depth',((ct=='p')&inc).sum(),((ct=='i')&inc).sum(), 'no inc',((ct=='p')&(dep>450)).sum(),((ct=='i')&(dep>450)).sum())
    L=inc&(dep>450)
    for k in S:
        s=S[k]; task=(s['task']<.01)&inc
        for a in ('a','b'):
            if 'sel_'+a not in s: continue
            for b in ('a','b'):
                if 'd_'+b not in s: continue
                sel=task&(s['sel_'+a]<.05); c=sel&(s['d_'+b]>0)
                miss=sum(1 for i in range(len(O)) if (c&(fv==i)).sum()==0 or (sel&~c&(fv==i)).sum()==0)
                print(k,a,b,'task',task.sum(),'%.3f'%(task.sum()/inc.sum()),'sel',sel.sum(),'%.3f'%(sel.sum()/task.sum()),'contra',c.sum(),'%.3f'%(c.sum()/sel.sum()),'miss',miss,'PT',(sel&L&(ct=='p')).sum(),(c&L&(ct=='p')).sum(),'IT',(sel&L&(ct=='i')).sum(),(c&L&(ct=='i')).sum())
E
cd $TMPDIR; v/bin/python im3.py; date -u
```

```
entries/li-2015/alm.py:446: RuntimeWarning: invalid value encountered in divide
  M.append([(x[:, :, e].mean(2) - F0[:, g]) / F0[:, g] for e in epochs])
entries/li-2015/alm.py:446: RuntimeWarning: divide by zero encountered in divide
  M.append([(x[:, :, e].mean(2) - F0[:, g]) / F0[:, g] for e in epochs])
entries/li-2015/alm.py:446: RuntimeWarning: invalid value encountered in divide
  M.append([(x[:, :, e].mean(2) - F0[:, g]) / F0[:, g] for e in epochs])
entries/li-2015/alm.py:446: RuntimeWarning: divide by zero encountered in divide
  M.append([(x[:, :, e].mean(2) - F0[:, g]) / F0[:, g] for e in epochs])
7.582276821136475
L5 PT 509 IT 518 >450 530 526 all depth 530 843 no inc 560 680
script a a task 2741 0.582 sel 1574 0.574 contra 970 0.616 miss 0 PT 182 122 IT 174 83
('correct', 'r1', 'i', 's1') a a task 1844 0.392 sel 1047 0.568 contra 682 0.651 miss 4 PT 136 90 IT 121 66
('correct', 'r1', 'i', 's1') a b task 1844 0.392 sel 1047 0.568 contra 680 0.649 miss 4 PT 136 91 IT 121 66
('correct', 'r1', 'i', 's1') b a task 1844 0.392 sel 1386 0.752 contra 876 0.632 miss 1 PT 175 115 IT 157 85
('correct', 'r1', 'i', 's1') b b task 1844 0.392 sel 1386 0.752 contra 877 0.633 miss 1 PT 175 118 IT 157 85
('correct', 'r1', 'i', 's2') a a task 1844 0.392 sel 1130 0.613 contra 723 0.640 miss 2 PT 146 99 IT 121 62
('correct', 'r1', 'i', 's2') a b task 1844 0.392 sel 1130 0.613 contra 724 0.641 miss 2 PT 146 99 IT 121 62
('correct', 'r1', 'i', 's2') b a task 1844 0.392 sel 1438 0.780 contra 892 0.620 miss 1 PT 187 120 IT 162 85
('correct', 'r1', 'i', 's2') b b task 1844 0.392 sel 1438 0.780 contra 893 0.621 miss 1 PT 187 122 IT 162 84
('correct', 'r1', 'ii', 's1') a a task 2022 0.430 sel 1122 0.555 contra 723 0.644 miss 4 PT 141 93 IT 132 70
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2015; cat >> alm.py <<'E'


def shuffle_same_type(fields, rng, across=False, n=10000):
    """fields: list of (typ, xy, include) per field of view. Two statistics of the Methods, "Calcium
    imaging data analyses", paragraph 3, with their values under n shuffles of the type labels.

    prob_a, prob_b: probability that the nearest neighbour of a typed cell has its type, the
    neighbour sought among typed cells (a) or among all included cells (b, an untyped one does not
    match). mean, median: distance (pixels) from a typed cell to the nearest cell of its own type."""
    lab, near_a, near_b, orders, dists, size = [], [], [], [], [], []
    base = 0
    for typ, xy, inc in fields:
        t, D = neighbour_stats(xy, typ, inc)
        if len(t) < 2:
            continue
        pos = np.full(len(typ), -1)
        pos[t] = np.arange(len(t))
        Dt = D[:, t]
        near_a.append(base + Dt.argmin(1))
        b = pos[D.argmin(1)]
        near_b.append(np.where(b >= 0, base + b, -1))
        o = Dt.argsort(1)[:, :-1]  # the last is the cell itself, at infinity
        orders.append(o)
        dists.append(np.take_along_axis(Dt, o, 1))
        lab.append(typ[t])
        size.append(len(t))
        base += len(t)
    lab = np.concatenate(lab)
    na, nb = np.concatenate(near_a), np.concatenate(near_b)
    cut = np.r_[0, np.cumsum(size)]

    def stats(L):  # L: labels, repeats x cells
        pa = (L[:, na] == L).mean(1)
        pb = ((L[:, nb] == L) & (nb >= 0)).mean(1)
        dist = np.empty(L.shape, "f4")
        for i, (o, d) in enumerate(zip(orders, dists)):
            l = L[:, cut[i]:cut[i + 1]]
            same = l[:, o] == l[:, :, None]
            k = same.argmax(2)
            v = d[np.arange(len(o))[None], k]
            dist[:, cut[i]:cut[i + 1]] = np.where(same.any(2), v, np.nan)
        return np.array([pa, pb, np.nanmean(dist, 1), np.nanmedian(dist, 1)])

    obs = stats(lab[None])[:, 0]
    null = []
    for _ in range(n // 500):
        if across:
            L = np.array([rng.permutation(lab) for _ in range(500)])
        else:
            L = np.concatenate([np.array([rng.permutation(lab[cut[i]:cut[i + 1]]) for _ in range(500)])
                                for i in range(len(size))], 1)
        null.append(stats(L))
    null = np.concatenate(null, 1)
    p = np.r_[(null[:2] > obs[:2, None]).mean(1), (null[2:] < obs[2:, None]).mean(1)]
    return dict(zip(("prob_a", "prob_b", "mean", "median"), zip(obs, null.mean(1), p)))


# ---------------------------------------------------------------- electrophysiology measures
BIN = 0.01  # s
T0, T1 = -3.4, 1.9  # s from the go cue, the span of the binned spike counts
MIN_TRIALS = 15  # the authors' script keeps units with more than 15 correct trials of each type for
#                  time courses (analysis_ALM_population_selectivity.m)


def spike_width(w, fine=100):
    """Trough-to-peak interval (ms) of a mean waveform sampled at 19531.25 Hz, on a cubic spline."""
    from scipy.interpolate import CubicSpline
    n = len(w)
    x = np.linspace(0, n - 1, (n - 1) * fine + 1)
    y = CubicSpline(np.arange(n), w)(x)
    i = y.argmin()
    return (x[i + y[i:].argmax()] - x[i]) / 19.53125


def trial_masks(s, lo, hi, early="e1", light="t2", stable=True):
    """Correct and error trials of one unit whose spikes span trials lo to hi.

    Correct trials only, Methods, Electrophysiology data analyses. early e1 leaves lick early trials
    out, e2 keeps them; light t1 keeps trials with light on the axons, t2 leaves them out. The
    authors' script (analysis_compile_all_data.m) uses e1 and t2, trials marked GoodTrials, and only
    the trials between the unit's first and last spike (stable=True)."""
    n = len(s["start"])
    g = s["good"] & np.isfinite(s["cue"]) & np.isfinite(s["pole_in"])
    if early == "e1":
        g = g & ~s["early"]
    g = g & ((s["stim"] == 0) if light == "t2" else (s["stim"] != 9))
    if stable:
        k = np.zeros(n, bool)
        k[lo:min(hi, n - 1) + 1] = True
        g = g & k
    return dict(R=g & s["hit"] & s["right"], L=g & s["hit"] & s["left"],
                eR=g & s["err"] & s["right"], eL=g & s["err"] & s["left"])


def epoch_rates(s, t, tr, resp=1.3):
    """Rates (Hz) of one unit per trial: sample, delay, response, the three together, 0.5 s before
    the sample, 0.4 s before it, all recorded time before it, and the counts 570 ms before the cue."""
    n = len(s["start"])

    def rate(a, b):
        with np.errstate(all="ignore"):
            return np.bincount(tr[(t > a[tr]) & (t < b[tr])], minlength=n) / (b - a)

    pi, po, c = s["pole_in"], s["pole_out"], s["cue"]
    return np.array([rate(pi, po), rate(po, c), rate(c, c + resp), rate(pi, c + resp),
                     rate(pi - 0.5, pi), rate(pi - 0.4, pi), rate(s["start"], pi),
                     rate(c - 0.57, c), rate(c - 0.57, c + resp)])


COLS = dict(sample=0, delay=1, response=2, all=3, base05=4, base04=5, baseall=6, pre570=7, pre570resp=8)


def ttest(a, b, equal=True):
    from scipy.stats import t as tdist
    if len(a) < 1 or len(b) < 1 or len(a) + len(b) < 3:
        return np.nan
    va, vb = (a.var(ddof=1) if len(a) > 1 else 0), (b.var(ddof=1) if len(b) > 1 else 0)
    na, nb = len(a), len(b)
    if equal:
        df = na + nb - 2
        se2 = ((na - 1) * va + (nb - 1) * vb) / df * (1 / na + 1 / nb)
    else:
        se2 = va / na + vb / nb
        df = se2 ** 2 / ((va / na) ** 2 / max(na - 1, 1) + (vb / nb) ** 2 / max(nb - 1, 1)) if se2 > 0 else 1
    if se2 <= 0:
        return np.nan
    return 2 * tdist.sf(abs(a.mean() - b.mean()) / np.sqrt(se2), df)


def unit_table(s, resp=1.3, early="e1", light="t2", stable=True, welch=False):
    """One row per unit: trial counts, mean rates per epoch and trial type, p of the three epochs."""
    rows = []
    n = len(s["start"])
    for u in s["units"]:
        k = u["trial"] < n
        t, tr = u["t"][k], u["trial"][k]
        lo, hi = (u["trial"].min(), u["trial"].max()) if len(u["trial"]) else (0, 0)
        m = trial_masks(s, lo, hi, early, light, stable)
        X = epoch_rates(s, t, tr, resp)
        row = dict(session=s["name"], mouse=s["mouse"], types="+".join(x for x in u["types"] if x != "[]"))
        for g in m:
            row["n" + g] = int(m[g].sum())
            row["r" + g] = X[:, m[g]].mean(1) if m[g].any() else np.full(len(X), np.nan)
        row["p"] = np.array([ttest(X[i, m["R"]], X[i, m["L"]], not welch) for i in range(3)])
        rows.append(row)
    return rows


def binned(s, u, which="RL", **kw):
    """Spike counts of a unit in 10 ms bins from T0 to T1 around the cue, per correct trial of each type."""
    n = len(s["start"])
    k = u["trial"] < n
    t, tr = u["t"][k], u["trial"][k]
    m = trial_masks(s, u["trial"].min(), u["trial"].max(), **kw)
    nb = int(round((T1 - T0) / BIN))
    with np.errstate(invalid="ignore"):
        b = np.floor((t - s["cue"][tr] - T0) / BIN)
    ok = (b >= 0) & (b < nb)
    H = np.zeros((n, nb), "u1")
    np.add.at(H, (tr[ok], b[ok].astype(int)), 1)
    return [H[m[g]] for g in which]


def smooth(X, w=20):
    """Sum over a sliding window of w bins, last axis; entry i covers bins i to i + w - 1."""
    c = np.cumsum(np.concatenate([np.zeros(X.shape[:-1] + (1,)), X], -1), -1)
    return c[..., w:] - c[..., :-w]


def psth_table(s, rng_seed, repeats=10, **kw):
    """Per unit with enough trials: counts per 200 ms window every 10 ms for each trial type (mean
    rate), the p of a t-test between types every 100 ms, and the selectivity after a random screen of
    10 trials of each type (A, the authors' script) or of 10 trials in all (B)."""
    from scipy.stats import t as tdist
    out = []
    for j, u in enumerate(s["units"]):
        R, L = binned(s, u, **kw)
        d = dict(unit=j, nR=len(R), nL=len(L))
        if len(R) and len(L):
            d["psth"] = np.array([smooth(R.mean(0)), smooth(L.mean(0))]) / 0.2
        if len(R) > MIN_TRIALS and len(L) > MIN_TRIALS:
            a, b = smooth(R)[:, ::10], smooth(L)[:, ::10]
            df = len(a) + len(b) - 2
            se = np.sqrt(((len(a) - 1) * a.var(0, ddof=1) + (len(b) - 1) * b.var(0, ddof=1)) / df
                         * (1 / len(a) + 1 / len(b)))
            with np.errstate(all="ignore"):
                d["pt"] = np.nan_to_num(2 * tdist.sf(np.abs(a.mean(0) - b.mean(0)) / se, df), nan=1.0)
            z = slice(int(round((-2.6 - T0) / BIN)), int(round((1.3 - T0) / BIN)))
            cR, cL = R[:, z].sum(1).astype(float), L[:, z].sum(1).astype(float)
            rng = np.random.default_rng([rng_seed, zlib.crc32(s["name"].encode()), j])
            for key in "AB":
                acc = []
                for _ in range(repeats):
                    if key == "A":
                        i, k = rng.permutation(len(R)), rng.permutation(len(L))
                        nr = nl = 10
                    else:
                        nr = 0
                        while not 0 < nr < 10:  # both types are needed to compare them
                            nr = int((rng.permutation(len(R) + len(L))[:10] < len(R)).sum())
                        nl = 10 - nr
                        i, k = rng.permutation(len(R)), rng.permutation(len(L))
                    sg = 1 if cR[i[:nr]].mean() > cL[k[:nl]].mean() else -1
                    acc.append(sg * (smooth(R[i[nr:]].mean(0)) - smooth(L[k[nl:]].mean(0))) / 0.2)
                d["sel" + key] = np.array(acc, "f4")
        out.append(d)
    return out


def light_response(t, onsets, horizon):
    """First spike after each pulse within horizon (s), its latency in s (NaN when none)."""
    t = np.sort(t)
    i = np.searchsorted(t, onsets, side="right")
    lat = np.where(i < len(t), t[np.minimum(i, len(t) - 1)] - onsets, np.nan)
    return np.where(lat <= horizon, lat, np.nan)


def last_before(t, onsets):
    """Time from the last spike before each pulse to the pulse (s)."""
    t = np.sort(t)
    i = np.searchsorted(t, onsets, side="right") - 1
    return np.where(i >= 0, onsets - t[np.maximum(i, 0)], np.inf)


def evoked_peak(t, onsets, horizon=0.010, step=0.00025, half=0.001):
    """The evoked peak of a unit's latency histogram: its highest bin, widened by 1 ms each way.
    A standard choice; the notebook shows other widths."""
    r = np.concatenate([t[np.searchsorted(t, q):np.searchsorted(t, q + horizon)] - q for q in onsets])
    h, e = np.histogram(r, np.arange(0, horizon + step / 2, step))
    c = e[h.argmax()] + step / 2
    return c - half, c + half, h.max()


def boot_p(contra, ipsi, rng, n=10000):
    """Methods: neurons resampled with replacement; P is the fraction of resamples with more
    ipsi-preferring than contra-preferring neurons, one-tailed."""
    k = contra + ipsi
    b = rng.binomial(k, contra / k, n)
    return (k - b > b).mean()
E
sed -i 's/^import urllib.request$/import urllib.request\nimport zlib/' alm.py
cat > $TMPDIR/p1.py <<'E'
import sys,os,time,pickle,itertools,numpy as np; os.environ['OMP_NUM_THREADS']='1'; sys.path.insert(0,'entries/li-2015')
import alm; from concurrent.futures import ProcessPoolExecutor
def nb(a): return alm.shuffle_same_type(a[0],np.random.default_rng(3),across=a[1],n=10000)
if __name__=='__main__':
    d=pickle.load(open('ims.pkl','rb')); S=d['S']; inc,fv=d['inc'],d['fv']; J=[];N=[]
    for k in ('script',('correct','r3','i','s2')):
        s=S[k]; sel=(s['task']<.01)&inc&(s['sel_a']<.05); typ=np.where(sel,np.sign(s['d_a']),0).astype(int)
        for ac in(False,True): J.append(([(typ[fv==i],d['xy'][fv==i],inc[fv==i]) for i in range(59)],ac)); N.append((k,'across' if ac else 'within'))
    t=time.time()
    with ProcessPoolExecutor(4) as ex:
        for n,r in zip(N,ex.map(nb,J)): print(n,{a:tuple(np.round(b,4)) for a,b in r.items()})
    print(time.time()-t)
    s=S['script']; sel=(s['task']<.01)&inc&(s['sel_a']<.05); c=sel&(s['d_a']>0); from scipy.stats import binomtest,chi2_contingency
    for nm,L in(('>450',d['dep']>450),('450-700',(d['dep']>=450)&(d['dep']<=700)),('all',d['dep']>0)):
        q=[]
        for t_ in 'pi':
            m=inc&L&(d['ct']==t_); q.append((m.sum(),(m&sel).sum(),(m&c).sum())); print(nm,t_,q[-1],binomtest(int(q[-1][2]),int(q[-1][1])).pvalue)
        T=[[a[2],a[1]-a[2]] for a in q]; print('chi2',chi2_contingency(T,correction=False)[1],chi2_contingency(T)[1])
E
cat > $TMPDIR/p2.py <<'E'
import sys,os,time,pickle; os.environ['OMP_NUM_THREADS']='1'; sys.path.insert(0,'entries/li-2015')
import alm,functools; from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    C=pickle.load(open('crcns.pkl','rb')); t=time.time()
    with ProcessPoolExecutor(3) as ex:
        T=[r for x in ex.map(alm.unit_table,C) for r in x]; print(time.time()-t)
        P=list(ex.map(functools.partial(alm.psth_table,rng_seed=1),C)); print(time.time()-t)
    pickle.dump((T,[r for x in P for r in x]),open('ep.pkl','wb'),4)
E
cd $TMPDIR; v/bin/python p1.py & v/bin/python p2.py & wait
```

```
3.9234988689422607
6.872787237167358
('script', 'within') {'prob_a': (np.float64(0.5584), np.float64(0.5317), np.float64(0.0342)), 'prob_b': (np.float64(0.2351), np.float64(0.2182), np.float64(0.041)), 'mean': (np.float64(64.9385), np.float64(66.2388), np.float64(0.0444)), 'median': (np.float64(53.8521), np.float64(55.5217), np.float64(0.0397))}
('script', 'across') {'prob_a': (np.float64(0.5584), np.float64(0.5268), np.float64(0.0187)), 'prob_b': (np.float64(0.2351), np.float64(0.2148), np.float64(0.0191)), 'mean': (np.float64(64.9385), np.float64(66.612), np.float64(0.0168)), 'median': (np.float64(53.8521), np.float64(55.7063), np.float64(0.0246))}
(('correct', 'r3', 'i', 's2'), 'within') {'prob_a': (np.float64(0.5569), np.float64(0.5341), np.float64(0.0611)), 'prob_b': (np.float64(0.2303), np.float64(0.2157), np.float64(0.0645)), 'mean': (np.float64(66.3753), np.float64(67.3384), np.float64(0.1226)), 'median': (np.float64(54.9151), np.float64(56.2244), np.float64(0.0862))}
(('correct', 'r3', 'i', 's2'), 'across') {'prob_a': (np.float64(0.5569), np.float64(0.5302), np.float64(0.0382)), 'prob_b': (np.float64(0.2303), np.float64(0.2127), np.float64(0.0387)), 'mean': (np.float64(66.3753), np.float64(67.4213), np.float64(0.1069)), 'median': (np.float64(54.9151), np.float64(56.3972), np.float64(0.0626))}
7.8045666217803955
>450 p (np.int64(530), np.int64(182), np.int64(122)) 5.02808218497859e-06
>450 i (np.int64(526), np.int64(174), np.int64(83)) 0.5957764574073556
chi2 0.0002248822123409731 0.0003409469183117997
450-700 p (np.int64(509), np.int64(178), np.int64(120)) 3.899405811479287e-06
450-700 i (np.int64(518), np.int64(173), np.int64(82)) 0.5431598394773467
chi2 0.0001486734107100217 0.00022845705317287157
all p (np.int64(530), np.int64(182), np.int64(122)) 5.02808218497859e-06
all i (np.int64(843), np.int64(278), np.int64(149)) 0.25443428256836287
chi2 0.004182111209028926 0.00565424092158609
Shell cwd was reset to
```

**Agent**

The exact selection also shows a slight clustering, with P of 0.02 to 0.04 where the paper reports 0.34 and 0.61. That needs every reading shown in the notebook. Now the electrophysiology measures.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p3.py <<'E'
import sys,os,pickle,itertools,numpy as np; sys.path.insert(0,'entries/li-2015')
import alm; from scipy import stats
T,P=pickle.load(open('ep.pkl','rb')); pyr=np.array(['pyramidal' in r['types'] for r in T]); fs=np.array(['FS' in r['types'] for r in T]); pt=np.array(['PT' in r['types'] for r in T]); it=np.array(['+IT' in r['types'] for r in T])
p=np.nan_to_num(np.array([r['p'] for r in T]),nan=1); sel=(p<.05).any(1); R={k:np.array([r['r'+k] for r in T]) for k in('R','L','eR','eL')}; n={k:np.array([r['n'+k] for r in T]) for k in('R','L','eR','eL')}
S=sel&pyr; d=R['R']-R['L']; print('sel',S.sum(),(d[S,3]>0).sum(),(d[S,3]<0).sum())
# ed2c
e=R['eR']-R['eL']
for nm,m in (('>=1',(n['eR']>=1)&(n['eL']>=1)),('>=5',(n['eR']>=5)&(n['eL']>=5)),('>=10',(n['eR']>=10)&(n['eL']>=10)),('script',(n['R']>10)&(n['L']>10)&(n['eR']>5)&(n['eL']>5))):
    m=m&S
    for cl in(None,15):
        f=(lambda x:x) if cl is None else (lambda x:np.clip(x,-15,15)); print(nm,cl,m.sum(),[('%.3f'%stats.pearsonr(f(d[m,i]),f(e[m,i]))[0],'%.1e'%stats.pearsonr(f(d[m,i]),f(e[m,i]))[1],'opp %.2f'%(d[m,i]*e[m,i]<0).mean()) for i in range(3)])
# ed1 bias
for nm,m in(('sel',S),('pyr',pyr)):
    for w,c,Tm in(('all',3,1),('570',7,1),('570resp',8,1)):
        x=d[m,c]; x=x[np.isfinite(x)]; print(nm,w,len(x),'mean %.3f'%x.mean(),stats.ttest_1samp(x,0).pvalue)
tot=(R['R'][:,3]+R['L'][:,3])/2
x=d[S,3]
for q in(.25,.1):
    th=np.quantile(abs(x),1-q); L=abs(x)>=th; print('large',q,L.sum(),(x[L]>0).sum(),(x[L]>0).mean())
B=(4,5,6)
for b in B:
    # baseline pooled across trial types vs matched type
    base=(R['R'][:,b]*n['R']+R['L'][:,b]*n['L'])/(n['R']+n['L'])
    c=S&(d[:,3]>0); i=S&(d[:,3]<0)
    print('supp base',b,'ipsi on contra',(R['R'][i,3]<base[i]).mean(),'contra on ipsi',(R['L'][c,3]<base[c]).mean(),'matched',(R['R'][i,3]<R['R'][i,b]).mean(),(R['L'][c,3]<R['L'][c,b]).mean())
for b in(5,6,4):
    base=(R['R'][:,b]*n['R']+R['L'][:,b]*n['L'])/(n['R']+n['L']); a,c=base[fs],base[pyr]; a=a[np.isfinite(a)];c=c[np.isfinite(c)]
    print('base',b,'FS',a.mean(),np.median(a),'P',c.mean(),np.median(c),stats.mannwhitneyu(a,c).pvalue)
i1=abs(d[:,3])/(R['R'][:,3]+R['L'][:,3]); i2=abs(d[:,3])
for nm,x in(('idx',i1),('diff',i2)):
    a=x[fs];c=x[pyr];a=a[np.isfinite(a)];c=c[np.isfinite(c)]; print(nm,'FS',a.mean(),np.median(a),len(a),'P',c.mean(),np.median(c),len(c),stats.mannwhitneyu(a,c).pvalue)
print('FS selective',(sel&fs).sum(),fs.sum(),(d[sel&fs,3]>0).sum())
rng=np.random.default_rng(0)
for nm,m in(('PT',pt),('IT',it)):
    a=(p[:,:2]<.05).any(1);b=p[:,2]<.05
    for q in(m&sel,m): print(nm,q.sum(),(d[q,3]>0).sum(),(d[q,3]<0).sum(),alm.boot_p((d[q,3]>0).sum(),(d[q,3]<0).sum(),rng))
    print((a&~b&m).sum(),(a&b&m).sum(),(~a&b&m).sum())
print('S boot',alm.boot_p(427,485,rng),stats.binomtest(427,912).pvalue)
# fig3f
ps=np.array([q['psth'] if 'psth' in q else np.full((2,511),np.nan) for q in P]); st=alm.T0+np.arange(ps.shape[2])*.01
D=ps[:,0]-ps[:,1]; base=slice(np.searchsorted(st,-3.3),np.searchsorted(st,-2.8))
for nm,m in(('PTsel',pt&sel),('PTall',pt),('ITsel',it&sel),('ITall',it),('ALLsel',S),('ALLsel15',S&(n['R']>15)&(n['L']>15))):
    for w,c,(a,b) in(('i',7,(-.57,0)),('ii',8,(-.57,1.3))):
        x=d[m,c]; pr=stats.ttest_1samp(x,0).pvalue; mean=(R['R'][m,c]+R['L'][m,c]).mean()/2
        trial=(ps[m].mean(1)).mean(0); tr=trial[(st>=-3.3)&(st<=1.6)].mean(); bs=(R['R'][m,4]+R['L'][m,4]).mean()/2; al=(R['R'][m,3]+R['L'][m,3]).mean()/2
        print(nm,w,m.sum(),'d %.2f p %.3f'%(x.mean(),pr),'mod x %.1f y %.1f z %.1f'%(100*x.mean()/mean,100*x.mean()/tr,100*x.mean()/bs),'y2 %.1f'%(100*x.mean()/al))
for nm,m in(('PTsel',pt&sel),('PTall',pt)):
    X=D[m]; pv=stats.ttest_1samp(X,0,axis=0).pvalue; sg=(pv<.05)&(X.mean(0)>0)
    for lab,o in(('start',0),('centre',.1),('end',.2)):
        t=st+o; k=np.searchsorted(t,0+1e-9)-1; j=k
        while j>=0 and sg[j]: j-=1
        print(nm,lab,'onset',t[j+1].round(3) if j<k else None)
    k=(st>-1)&(st<.2); print(''.join('x' if v else '.' for v in sg[k]))
pickle.dump((ps,S,sel,pyr),open('ps.pkl','wb'))
E
v/bin/python p3.py
```

```
sel 912 427 485
>=1 None 843 [('-0.085', '1.4e-02', 'opp 0.50'), ('-0.435', '3.8e-40', 'opp 0.56'), ('-0.502', '5.1e-55', 'opp 0.62')]
>=1 15 843 [('-0.091', '8.1e-03', 'opp 0.50'), ('-0.403', '2.8e-34', 'opp 0.56'), ('-0.423', '6.4e-38', 'opp 0.62')]
>=5 None 592 [('-0.098', '1.7e-02', 'opp 0.52'), ('-0.480', '2.2e-35', 'opp 0.58'), ('-0.443', '8.1e-30', 'opp 0.64')]
>=5 15 592 [('-0.111', '7.0e-03', 'opp 0.52'), ('-0.454', '1.8e-31', 'opp 0.58'), ('-0.422', '5.5e-27', 'opp 0.64')]
>=10 None 266 [('-0.300', '6.3e-07', 'opp 0.55'), ('-0.609', '2.1e-28', 'opp 0.64'), ('-0.421', '7.5e-13', 'opp 0.66')]
>=10 15 266 [('-0.317', '1.2e-07', 'opp 0.55'), ('-0.589', '3.2e-26', 'opp 0.64'), ('-0.431', '1.8e-13', 'opp 0.66')]
script None 496 [('-0.123', '6.2e-03', 'opp 0.52'), ('-0.459', '2.8e-27', 'opp 0.60'), ('-0.441', '5.1e-25', 'opp 0.65')]
script 15 496 [('-0.129', '4.1e-03', 'opp 0.52'), ('-0.465', '5.4e-28', 'opp 0.60'), ('-0.427', '2.3e-23', 'opp 0.65')]
sel all 912 mean 0.090 0.43702848282084683
sel 570 912 mean 0.464 0.023981716924464984
sel 570resp 912 mean 0.009 0.9578397043058859
pyr all 1243 mean 0.061 0.475999254540193
pyr 570 1243 mean 0.364 0.016209228688088047
pyr 570resp 1243 mean 0.016 0.9011847089242324
large 0.25 228 122 0.5350877192982456
large 0.1 92 48 0.5217391304347826
supp base 4 ipsi on contra 0.7402061855670103 contra on ipsi 0.6229508196721312 matched 0.7154639175257732 0.5667447306791569
supp base 5 ipsi on contra 0.7381443298969073 contra on ipsi 0.6018735362997658 matched 0.688659793814433 0.5737704918032787
supp base 6 ipsi on contra 0.7422680412371134 contra on ipsi 0.6229508196721312 matched 0.7154639175257732 0.5573770491803278
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p4.py <<'E'
import sys,os,pickle,itertools,numpy as np,collections; sys.path.insert(0,'entries/li-2015')
import alm; from scipy import stats
T,P=pickle.load(open('ep.pkl','rb')); pyr=np.array(['pyramidal' in r['types'] for r in T]); p=np.nan_to_num(np.array([r['p'] for r in T]),nan=1); S=(p<.05).any(1)&pyr
st=alm.T0+np.arange(511)*.01; at=lambda x:int(round((x-alm.T0)/.01))
ok=[i for i in range(len(T)) if pyr[i] and 'pt' in P[i]]; c=(np.array([P[i]['pt'] for i in ok])<.05).sum(0); t10=st[::10]
f=lambda x:c[int(round((x-alm.T0)/.1))]
print('N units',len(ok)); print('pre',f(-2.8),'end sample',f(-1.5),'early delay',f(-1.3),'late delay',f(-.2),'max',c.max(),t10[c.argmax()]+.1); print(list(zip((t10+.1).round(1),c)))
s2=[i for i in range(len(T)) if S[i] and 'selA' in P[i]]; print(len(s2))
for k in 'AB':
    X=np.array([P[i]['sel'+k] for i in s2]); m=X.mean(0)
    for r in range(3): print(k,r,'pre %.2f sample %.2f d0 %.2f d1 %.2f max %.2f at %.2f'%(m[r,at(-2.8)],m[r,at(-1.5)],m[r,at(-1.3)],m[r,at(-.2)],m[r].max(),st[m[r].argmax()]+.1),'min over end sample..cue %.2f'%m[r,at(-1.5):at(-.2)+1].min())
    q=[(m[r,at(-1.5)]>m[r,at(-2.8)])&(m[r,at(-.2)]>m[r,at(-1.3)])&(0<=st[m[r].argmax()]+.1<=.5) for r in range(m.shape[0])]; print(k,'holds in',sum(q),len(q))
ps=np.array([q['psth'] if 'psth' in q else np.full((2,511),np.nan) for q in P])
for (nn,mask),vec,nrm,al in itertools.product((('sel',S),('pyr',pyr)),('join','diff'),('var','sd'),('p','q','r')):
    X=ps[mask]; X=X[np.isfinite(X).all((1,2))]; X=X[:,:,at(-3.3):at(1.6)+1]
    if vec=='diff': X=X[:,:1]-X[:,1:]
    X=X-X.mean(2,keepdims=True); v=X.var(2,keepdims=True); g=(v[:,:,0]>1e-9); X=X/np.where(v>1e-9,v if nrm=='var' else np.sqrt(v),1)
    Y=X.reshape(-1,X.shape[2]); Y=Y[g.reshape(-1)]; o={'p':0,'q':.1,'r':.2}[al]; t=st[at(-3.3):at(1.6)+1]+o; ref=Y[:,np.abs(t).argmin()]
    r=np.array([np.corrcoef(Y[:,i],ref)[0,1] for i in range(Y.shape[1])]); mm=lambda a,b:r[(t>=a)&(t<b)].mean()
    a,b,cc=mm(-2.6,-1.3),mm(-1.3,-.65),mm(-.65,0); print(nn,vec,nrm,al,len(Y),'%.2f %.2f %.2f'%(a,b,cc),'OK' if a<.5 and b<.5 and cc>a and cc>b else 'no')
E
v/bin/python p4.py
cat > p5.py <<'E'
import sys,pickle,itertools,numpy as np; sys.path.insert(0,'entries/li-2015')
import alm
C=pickle.load(open('crcns.pkl','rb')); L={}
for a in('ANM218453','ANM218457'): L.update(pickle.load(open(a+'.pkl','rb')))
U=[]
for s in C:
    for u in s['units']:
        k='PT' if 'PT' in u['types'] else 'IT' if 'IT' in u['types'] else None
        if k is None: continue
        if s['name'] in L:
            r=L[s['name']]; o=[t['on']+t['t0'] for q,t in r['tr'].items() if (r['ids']==q).any() and r['photo'][np.where(r['ids']==q)[0][0]] in(2,3,4,5)]
        else: o=[s['pulse_on'][i] for i in np.flatnonzero(s['stim']==(1 if k=='PT' else 2))]
        o=[x for x in o if len(x)]; f=np.concatenate([x[np.r_[True,np.diff(x)>.05]] for x in o]); g=np.concatenate([x[~np.r_[True,np.diff(x)>.05]] for x in o]); U.append((s['name'],k,np.sort(u['t']),f,g))
def run(pul,spk,col):
    out={'PT':[], 'IT':[]}
    for n,k,t,f,g in U:
        def lat(o,h=.01):
            pk=alm.evoked_peak(t,o); 
            if spk=='iii': x=alm.light_response(t,o+pk[0],pk[1]-pk[0])+pk[0]
            else: x=alm.light_response(t,o,.01 if spk=='i' else .02)
            c=(pk[0]+pk[1])/2
            if col: x=np.where(alm.last_before(t,o)<c,np.nan,x)
            return x
        x=lat(f) if pul=='a' else np.r_[lat(f),lat(g)]; x=x[np.isfinite(x)]*1e3; out[k].append((x.mean(),x.std(ddof=1) if len(x)>1 else np.nan,len(x)))
    return out
for pul,spk,col in itertools.product('ab',('i','ii','iii'),(1,0)):
    if pul=='b' and spk=='ii': continue
    o=run(pul,spk,col); print(pul,spk,'coll out' if col else 'kept',{k:tuple(np.nanmean(np.array(v),0).round(2)[:2])+(np.nanmedian(np.array(v),0).round(2)[:2].tolist(),) for k,v in o.items()})
from scipy.stats import wilcoxon
for spk in('i','iii'):
    a=[];b=[]
    for n,k,t,f,g in U:
        if k!='IT': continue
        r=[]
        for o in(f,g):
            pk=alm.evoked_peak(t,o); x=alm.light_response(t,o,.01) if spk=='i' else alm.light_response(t,o+pk[0],pk[1]-pk[0])+pk[0]; x=np.where(alm.last_before(t,o)<(pk[0]+pk[1])/2,np.nan,x); x=x[np.isfinite(x)]*1e3; r.append((x.std(ddof=1) if len(x)>1 else np.nan,len(x)))
        a.append(r[0]);b.append(r[1])
    a=np.array(a);b=np.array(b)
    for mn in(2,10,20):
        g=(a[:,1]>=mn)&(b[:,1]>=mn); print(spk,mn,g.sum(),'mean %.2f %.2f'%(a[g,0].mean(),b[g,0].mean()),'dec',(b[g,0]<a[g,0]).sum(),wilcoxon(a[g,0],b[g,0]).pvalue)
E
v/bin/python p5.py
```

```
N units 1133
pre 55 end sample 229 early delay 282 late delay 359 max 517 0.2000000000000001
[(np.float64(-3.3), np.int64(0)), (np.float64(-3.2), np.int64(55)), (np.float64(-3.1), np.int64(43)), (np.float64(-3.0), np.int64(61)), (np.float64(-2.9), np.int64(65)), (np.float64(-2.8), np.int64(45)), (np.float64(-2.7), np.int64(55)), (np.float64(-2.6), np.int64(63)), (np.float64(-2.5), np.int64(92)), (np.float64(-2.4), np.int64(166)), (np.float64(-2.3), np.int64(232)), (np.float64(-2.2), np.int64(224)), (np.float64(-2.1), np.int64(209)), (np.float64(-2.0), np.int64(190)), (np.float64(-1.9), np.int64(192)), (np.float64(-1.8), np.int64(200)), (np.float64(-1.7), np.int64(198)), (np.float64(-1.6), np.int64(204)), (np.float64(-1.5), np.int64(205)), (np.float64(-1.4), np.int64(229)), (np.float64(-1.3), np.int64(253)), (np.float64(-1.2), np.int64(282)), (np.float64(-1.1), np.int64(267)), (np.float64(-1.0), np.int64(277)), (np.float64(-0.9), np.int64(256)), (np.float64(-0.8), np.int64(292)), (np.float64(-0.7), np.int64(308)), (np.float64(-0.6), np.int64(322)), (np.float64(-0.5), np.int64(317)), (np.float64(-0.4), np.int64(300)), (np.float64(-0.3), np.int64(328)), (np.float64(-0.2), np.int64(351)), (np.float64(-0.1), np.int64(359)), (np.float64(0.0), np.int64(394)), (np.float64(0.1), np.int64(448)), (np.float64(0.2), np.int64(517)), (np.float64(0.3), np.int64(501)), (np.float64(0.4), np.int64(493)), (np.float64(0.5), np.int64(487)), (np.float64(0.6), np.int64(454)), (np.float64(0.7), np.int64(469)), (np.float64(0.8), np.int64(465)), (np.float64(0.9), np.int64(465)), (np.float64(1.0), np.int64(477)), (np.float64(1.1), np.int64(460)), (np.float64(1.2), np.int64(445)), (np.float64(1.3), np.int64(438)), (np.float64(1.4), np.int64(413)), (np.float64(1.5), np.int64(403)), (np.float64(1.6), np.int64(417)), (np.float64(1.7), np.int64(408)), (np.float64(1.8), np.int64(399))]
848
A 0 pre 0.21 sample 1.23 d0 1.39 d1 2.26 max 3.35 at 0.20 min over end sample..cue 1.23
A 1 pre 0.06 sample 1.1
[... 47 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a **blind repeat reproduction attempt** (record `attempts/li-2015-03.yaml`, entry `entries/li-2015`) in the reproduction registry, repo root ` Follow `docs/protocol.md` exactly (version **`pilot-14`**), Author steps 1 to 5, then run `python tools/entry.py handover entries/li-2015` (step 6). Paper: Li, Chen, Guo, Gerfen & Svoboda 2015, doi:10.1038/nature14178, on DANDI:000010, CRCNS:alm-1, CRCNS:alm-2. `claims/li-2015.yaml` binds (do not change statements, expected values, criteria). The full original instructions are quoted in section 6.

**Time limits:** run started 16:09 UTC, stopped 21:09 UTC. **At 20:24 UTC stop analysing and finish** (unfinished claims recorded blocked, `too_large` where computation stopped it). Check `date -u`. Last clock reading: 16:44 UTC (a few minutes have passed since).

## 2. Key Technical Concepts
- Protocol outcomes: reproduced / partially_reproduced / not_reproduced / blocked (`data_missing`, `metadata_insufficient`, `methods_underspecified`, ...). `assumed: true` + a deviation when resting on an assumption; a `methods_unavailable` finding asks the paper's authors. `measured` = one value per expected value in order. Notebook parts: header (paper, datasets+versions and why, text, claims table tested/blocked), `sanity`-tagged cell, one section per tested claim with cells tagged `claim:<id>`, each ending "**Result: ...**", then summary. Every seed fixed, own generator per claim; per-animal breakdown; sensitivity to thresholds; report drops; nulls. Notebook committed without outputs; aim <10 min; no embedded numbers/local paths; streams only. If any outcome is not/partially reproduced, README and notebook summary carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Authors' MATLAB scripts ship inside alm-1 (`live/matlab_scripts/analyses_scripts`) and alm-2 (`live/analysis_scripts`); the claims file explicitly allows an author to use them to settle open details. They were read (copies in `$TMPDIR/m`).
- Script settings, ephys (`analysis_compile_all_data.m`): GoodTrials==1, PhotostimType==0, LickEarly==0, trials between unit's first and last spike ("stable"), epochs pole_in–pole_out, pole_out–cue, cue–cue+1.3 s, ttest2, preference from total rate pole_in..cue+1.3; PSTH 200 ms boxcar, 1 ms bins, -3.5..2 trimmed to -3.3..1.8; time courses need >15 correct trials of each type, 10 screening trials of EACH type; population selectivity/correlation also need rate >0.1 Hz both types over all epochs; correlation = both trial types' PSTHs joined, mean-subtracted, divided by var, Pearson with t=0 (centred window); binned selectivity count centres -3:0.1:1.8 ±0.1 s, t-test. Error-trial script: >10 correct and >5 error trials of each type, values clipped to ±15. IT/PT script: black curve = selective pyramidal with >15 trials; PT/IT curves = all PT/IT cells.
- Script settings, imaging (`fcn_analyzeROI.m`, `Demo_figure_summary.m`): correct trials (Hit), frames -45..45 around cue frame, F0 = first 6 frames, Kruskal-Wallis on F over 18 bins of 5 frames of first 90 frames, p<0.01 either type; ranksum on mean dF/F frames 7:90 p<0.05; inc = meanF/meanNeuropil>1.05; L5 = depth>450; labels exactly 'p','i'; chi2 without correction.

## 3. Files and Code Sections
**Repo files created by me (only this so far): `entries/li-2015/alm.py`** (helper; directory created by me). Functions: `retry, dandi_assets, crcns_keys, crcns_md5, open_nwb, dandi_url, _pulses, load_crcns_ephys(key, traces=True), _trace_starts, _add_traces, load_dandi_ephys(asset)`, `load_many(fn, items, workers=4, **kw)`, `load_mat_light(animal)` (tar.gz MAT light pulses/codes; `NO_LASER_TRACE` six mice), `load_crcns_ophys()`, `load_dandi_ophys(asset)`, `_align`, imaging measures `frames, kruskal_p, ranksum_p, imaging_cells(fov, trials, resp, bins, f0, script)`, `neighbour_stats, shuffle_same_type(fields, rng, across, n)`, ephys measures `spike_width, trial_masks, epoch_rates, COLS, ttest, unit_table, binned, smooth, psth_table, light_response, last_before, evoked_peak, boot_p`. Constants `DANDISET="000010", VERSION="0.220126.1905", BUCKET, NWB1="alm-1/live/datafiles/nwb_files/", FS=10000, LEAD=60, TAIL=46, RATE=14.84, BIN=0.01, T0=-3.4, T1=1.9, MIN_TRIALS=15`. `load_mat_light` has been written into the helper but not yet run from there (its prototype `$TMPDIR/m3.py` worked). DANDI cue mapping was fixed with argsort of trial starts and rerun for the two clock-restart sessions (`dfix.pkl`, not yet inspected); `dandi.pkl` still has the old mapping for those two. Nothing in the repo that I did not create has been changed. (`cd` in commands resets to the repo root.)

**Dev scratch in `$TMPDIR` (/tmp/claude-1001; venv `$TMPDIR/v/bin/python` with numpy scipy pandas h5py remfile fsspec aiohttp matplotlib statsmodels pynwb nbformat nbclient ipykernel):** `crcns.pkl` (99 session dicts from load_crcns_ephys), `dandi.pkl`, `dfix.pkl`, `ANM2*.pkl` (six mice's MAT light), `oc.pkl`/`od.pkl` (CRCNS/DANDI fields of view), `ims.pkl` (dict S[reading], inc, ct, dep, fv, xy), `ep.pkl` = (unit_table rows T with early e1/light t2/stable/1.3 s, psth_table rows), `tag.pkl`, `assets.json`, scripts `p1.py, p2.py, rt.py, tag.py, im3.py, s7.py` etc.

**Format references:** `entries/fouke-2025/{entry.yaml,README.md,requirements.in,omr.py,reproduce_fouke_2025.ipynb}`, `attempts/fouke-2025-01.yaml`. entry.yaml: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path,title,runtime_minutes), helpers, related (`dandi:000010/0.220126.1905` relation uses_data, `crcns:alm-1/unversioned`, `crcns:alm-2/unversioned`, `doi:10.1038/nature14178` relation reproduces). Attempt: schema_version 3, id, datasets (archive,id,version,doi,relation primary), paper, date, entry, provenance (kind, accountable name, agent harness/model/protocol, runner platform/url), inputs, outcomes (claim,outcome,notebook,output `claim:<id>`,measured,notes,deviations,assumed,blocked_by), findings (kind, statement), later verifications. (The middle of those files was truncated when viewed; check README's "What is here" and design.md only if needed; design.md and full README were not fully read yet.) `papers/datasets/li-2015.yaml` gives all three as `primary`. CRCNS version = `unversioned`, DOIs 10.6080/K0MS3QNT (alm-1), 10.6080/K04M92GX (alm-2); DANDI doi 10.48324/dandi.000010/0.220126.1905. Header must give MD5s from checksums.md5 for files read (`crcns_md5`; datafiles.tar.gz of alm-2 = 7986ec61a19242ab578c89b4da9e14a5; NWB files listed there, whether the data_structure tar.gz files are listed is unchecked). DANDI version pinned because it is the only published version (draft has the same 158 assets; paper cites no DANDI version).

## 4. Errors and fixes
- `claims/li-2015/` old claims dir and `entries/li-2015` absent at start: I listed names only, did not read the old claims files.
- s3.py IndexError: some units have trial ids beyond the trial table (ANM210863_20130628, ANM218693_20131203, ANM219031_20131025): handled by dropping spikes with trial >= n. That script's spike comparison totals (CRCNS spikes missing in DANDI) therefore did not finish: partial output shows DANDI lacks a small share (~1 to 2%) of spikes on some units, located in few (mostly first/last/non-performing) trials. Finish this comparison if reporting it.
- DANDI event-to-trial mapping broke in 2 sessions with restarting clocks: fixed with argsort.
- m2.py errors (NaN counter, empty trial) harmless; replaced by m3.py.
- Tag peak finder over 20 ms picked responses to the second pulse (at 11+ ms): search must be limited to the first 10 ms (evoked_peak does).
- System reminders (three times) asked to make slow commands finish sooner: split into parallel parts, checks about a minute, without overloading (16 GB, 4 CPUs) or losing reliability.
- imaging_cells gives divide-by-zero warnings where F0 is 0 (some CRCNS/s1 readings).

## 5. Problem Solving: results so far (checks run and what they showed)
**Datasets**
- alm-1: 99 sessions, 19 mice, 1,408 units; labels 1,245 pyramidal (45 also PT, 27 also IT), 124 FS, 39 unclassified ('[]'). Loading 99 NWBs: 194 s with 3 workers (with DANDI in parallel, 160 s with 2 workers).
- DANDI 000010: 158 files, 23 mice, 99 ecephys + 59 ophys. Units 1,441 rows = 1,408 − 39 (intermediate units left out) + 72 (each PT/IT neuron listed twice, once PT/IT and once Pyr, same spikes). Trial labels (instruction, outcome, early) agree with CRCNS on trials good in both; "good" differs in 1,468 trials (mostly CRCNS code 9/discard trials, called non-performing in CRCNS terms variously). CRCNS test-light ("discard") trials: 4,737 have no light mark in DANDI. Light events present in 85 sessions' files not, i.e. 14+9+1 sessions have no light event; `photostim_start_time` is put at delay onset lasting 1.3 s whereas AOM trace shows 1 ms pulse pairs 11 ms apart every 500 ms from 0.3 s to 4.8 s of the trial. IT light site named "bilateral ALM" in DANDI vs right ALM ([2.5,1.5,0]) in CRCNS. DANDI metadata has no imaging depth; early_lick all False for imaging (not marked); no description for many fields.
- Two sessions (ANM214429_20130806 trial 268 on, ANM219031_20131024 trial 63 on) restart their clock half way, so times overlap; CRCNS trial ids disambiguate, DANDI spike times cannot (21 units).
- alm-1 NWB copies lack light traces for 6 mice (218453, 218457, 218693, 210861-3) though the MATLAB files have them; PhotostimulationType has undocumented codes 3,4,5 (pulse pairs over parts of the trial, IT mice 218453/218457), shown as "discard" in NWB; the documentation lists only 0,1,2,NaN. ANM210862_20130627: 41 trials labelled 0 have light and 40 labelled light have none (no constant shift fixes it). ANM214427_20130805 (70 trials) and ANM214429_20130805 (102): labelled axonal stimulation but power trace ≈0/NaN (no PT/IT cells there). ANM219253_20140121b has code 1 (PT) though only IT site. Trial-epoch lengths vary (sample 0.1–14 s, median 1.3).
- alm-2 vs DANDI imaging: 59 fields, 4 mice (an019=216219, an022=221541, an023=217951, an026=226244), 5,215 ROIs, traces/trials/times identical, labels map i→IT, p→PT, ''→unknown, 'pn'→Pyr (23), 'in'→interneuron (9); 5% filter gives **4,706 exactly** in both, DANDI `included` identical. ROI centres differ by >1 px in 5,197 cells (probably transposed masks; x/y flip not yet checked). alm-2 metadata: an019 is an Ai9 mouse with AAV9-CaMK2-Cre in pons, paper says four C57Bl/6Crl. PT labelled 0 in an019. pole_out is 1.2 s after pole_in (paper sample 1.3 s). Rate 14.84 Hz. Field size (400 vs 600 µm) not given, so distances are in pixels. Trials 1,659 HitL, 1,574 HitR, 223 ErrL, 417 ErrR, 44+12 no lick (sum order as trialTypeStr).

**Claims (CRCNS)**
- fig2-selective-fraction: script reading (e1,t2,r1,stable) **912/1,245 = 0.733**; other readings 847–989. Reproduced.
- fig2d: 219 prep only / 389 both / 304 peri only: Fig. 2d reading (b) holds; text (a) swapped → `paper_inconsistency`. Reproduced.
- fig2e: contra 427, ipsi 485 exactly; reproduced (bootstrap P≫0.05 to print).
- fig3e: PT prep/both/peri 7/16/15 (38 selective); IT 5/13/5 (23): exact with figure. Reproduced.
- fig3f-pt-contra-preferring: PT 24 contra/14 ipsi, IT 10/13 (run boot_p; expected PT P<0.05, IT ≈0.74).
- tagging-counts: labels PT 45, IT 27; failed groups and untestable not labelled → partially_reproduced.
- units-classification: units 1,408, sessions 99, mice 19, labels 124/1,245/39 exact, but computed widths (spline) give 158 <0.35, 9 intermediate, 1,241 >0.45 (linear 158/5/1,245); label groups overlap at 0.278–0.282 ms → leaning partially_reproduced (labels match exactly; widths from released 29-sample waveforms do not give the FS/intermediate split).
- behaviour-performance (19 ephys mice): no-stim trials, no-lick trials out: mouse mean 76.4%, early 14.1% (both within 70.6–86.2 and 11.7–14.3) ; no-lick in 75.8/14.1; pooled 77.3/12.6; session means 76.8/10.9; all trials 75.8/14.7 → reproduced; add imaging mice (early licks not marked, untested there) and per-mouse table.
- reaction-time: photodiode trace; first crossing of n SD of pre-cue (0.5 s) signal: 3 SD mean-of-means 56.0±24.3, medians 51.1±20.0; 5 SD 74.2, medians 65.5±18.0; 10 SD 106/87; 20 SD 138/105; fixed levels inconsistent across sessions (baseline differs). Plan: adopt reading z with a threshold justified by a null window before the cue (smallest SD with low false crossing), `assumed: true`; outcome sensitive to threshold.
- antidromic latencies: all 72 tagged cells have clear peaks (first pulse within 10 ms: PT about 1.8–4.4 ms, IT about 2.5–9.3 ms; jitter PT about 0.05–0.3, IT 0.05–0.5); IT cells of 218453/218457 (8 cells) need MAT light with codes 2–5. Means under each reading (pulses a/b, spikes i/ii/iii, collisions in/out) still to compute; failed groups not labelled → at best partially_reproduced.
- ed5g: to compute (first vs second pulse jitter, readings i and iii).
- Imaging, script reading: task-related **2,741** (58.2%), selective **1,574** (57.4%), contra **970** (61.6%), every field has both types (59 fields, 4 mice), L5 (>450 µm) labelled PT 530, IT 526; selective PT 182 (122 contra, binomial P=5.0e-6), IT 174 (83 contra, P=0.60); chi2 P=2.2e-4 (3.4e-4 with correction). Depth 450–700 inclusive: PT 509/178/120, IT 518/173/82, P 3.9e-6/0.54, chi2 1.5e-4. All depths (the only option in DANDI): PT 530/182/122, IT 843/278/149, chi2 0.0042. Claims-file reading (correct,r3,ii,s1,a,a) also gives 2,710/1,520/953, PT 178/117, IT 176/91; (correct,r3,i,s2): 2,640/1,546/965; r1/r2 readings give 1,844–2,254 task cells. All these imaging claims reproduced.
- fig4f-nearest-neighbour: script cells, within field shuffle: prob_a 0.558 vs 0.532 P=0.034; prob_b 0.235 vs 0.218 P=0.041; across fields P=0.019/0.019. With (correct,r3,i,s2): within 0.061/0.065, across 0.038/0.039. fig4f-nearest-same-type distance: script within mean 64.9 vs 66.2 px P=0.044, median P=0.040; across 0.017/0.025; other cell set within 0.12/0.086, across 0.107/0.063. So under the reading matching the paper's counts both absence tests fail (P<0.05, small effect) while paper has 0.34 and 0.61 → likely not_reproduced, with sensitivity to cell set, record assumption/question (note a possible alternative the paper used); check per-mouse/per-field and Monte Carlo error.
- Computed but not yet analysed (`ep.pkl`): fig2c time course and population dynamics, ed2c error trials, ed1 population bias, contra-ipsi forms, ed1 FS properties, fig3f contra selectivity (+onset, modulation x/y/z).

**Blocked claims (decided):** fig1d-delay-inhibition-ipsi-bias, fig1d-sample-inhibition-smaller, fig5b-pt-delay, fig5b-pt-sample, ed6b, ed6d, ed3e, ed3g, ed7, ed3-anatomy: `data_missing`. Evidence: no photoinhibition/photoactivation behaviour mice, whisker data or histology in any dataset; the only PT transgenic mouse (ANM218693, sim1×ChR2, 3 sessions, 59 units) has only 1 ms pulse pairs, no 20 Hz trains, so ED7's 2 mice/8 sessions/91 neurons are not there; ANM218457 (tlx×ChR2, one IT mouse) has 1.5 mW (0.06 mW average) 20 Hz trains in 5 sessions in sample/delay, marked discard: too little for ed6d (needs several mice, powers). ANM210861-3 (sim1) discard trials have 10 Hz 63 ms light at 47 mW, sample/delay, undocumented. Paper's stated DOI (10.6080/K0RF5RZT) differs from both dataset DOIs.

## 6. All user messages
Only one user message (plus system reminders). Its text, essentially verbatim:
"You are the author of a reproduction attempt in the reproduction registry. The repository is checked out in the current directory. Follow docs/protocol.md exactly; it is the whole method. Read it first, then README.md and docs/design.md for context. Look at the newest entry of another dataset (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats.

This is a repeat attempt on paper `li-2015` (data: DANDI:000010, CRCNS:alm-1 and CRCNS:alm-2), and it is blind (docs/protocol.md, "Repeat attempts"). The paper has datasets the earlier attempts did not test together; this attempt tests the claims on all of them. The earlier attempts have been taken out of this checkout, and the repository's history with them. Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone, as a first attempt does. A later step compares this attempt with the earlier ones; its value depends on this one being independent. If you come across an earlier attempt's results by accident, say so in your report.

Target: paper doi:10.1038/nature14178, "A motor cortex circuit for motor planning and movement", on DANDI:000010, CRCNS:alm-1 and CRCNS:alm-2. The paper's data are in 3 datasets: use every one of them that a claim needs, as each claim's `datasets` says. A reader has written the claims file in `claims/li-2015.yaml` from the paper, and a second reader has checked it. The paper's full text is under `paper/`: read it to understand the claims. The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6). Use the DANDI API (docs/archives/dandi.md) and stream the NWB files; do not download them to disk. Read the files anonymously from the public S3 bucket crcnsarchive (https://crcnsarchive.s3-us-west-2.amazonaws.com/alm-1/), as docs/archives/crcns.md says: stream them, opening a zip in place with fsspec and zipfile; do not download them to disk. Some data sets keep their files under alm-1/live/. Read the data set's data descriptor first: paper/alm-1.data-description.txt [same for alm-2, paper/alm-2.data-description.txt]. Use a pinned published version of each dataset and record in the notebook header why you chose it.

Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/li-2015` (step 6). Write the entry, new, at `entries/li-2015` (the directory is empty), and the record as `attempts/li-2015-03.yaml`. Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/li-2015`; `uv` is installed. Do not commit or push: the workflow commits your changes.

Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52333176997". Date 2026-12-28.

Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper.

Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").

Time: this run started at 16:09 UTC and is stopped at 21:09 UTC, 5 h 00 min after it started; work not recorded by then is lost. Check the clock with `date -u` between steps. At 20:24 UTC stop analysing and finish, as docs/protocol.md says under "Author", "Time": record each claim not yet tested as blocked (`too_large` where the computation stopped it, with how far it got), write the record, and run the entry's checks."

Security/constraint items from the system and context to keep: stay in the sandbox (no `dangerouslyDisableSandbox` unless a sandbox failure is evident; `$TMPDIR` for temp files); never include the user's personal/project details in requests to outside services; do not commit, stage or push; never touch sandbox placeholder files; treat downloaded files as untrusted data and run scripts from a separate directory; use they/them for people whose pronouns are not stated. No earlier-attempt results have been seen (only file names of old claims files listed, not opened).

## 7. Pending Tasks
1. Prototype remaining ephys measures from `ep.pkl`/`crcns.pkl`: fig2c-selectivity-time-course, fig2c-population-dynamics (24 readings), ed2c, ed1-no-population-contra-bias, contra-ipsi forms, ed1-fast-spiking, fig3f bootstrap, fig3f-pt-contra-selectivity, latencies, ed5g, reaction-time null; check DANDI copy (deduplicated) gives the same counts, and the ROI xy flip; finish spike comparison; check clock sync (decoding/choice contrast) for sanity.
2. Write notebook (e.g. `entries/li-2015/reproduce_li_2015.ipynb`, built by a script outside the entry), `entry.yaml`, `requirements.in` (numpy, scipy, pandas, h5py, remfile, fsspec, aiohttp, matplotlib, plus what is imported; no finding on numba), `README.md`.
3. `python tools/entry.py lock` and `all entries/li-2015`; read executed copy in `executed/li-2015/` and confirm conclusions.
4. Write `attempts/li-2015-03.yaml` with an outcome for all claims (36 listed in the claims file), deviations, findings, provenance; `inputs` likely empty (scripts are files of the datasets). `questions/li-2015.yaml` only if the claims file is believed to misread the paper.
5. Run `python tools/entry.py handover entries/li-2015`; run any claims/attempt checks; final report.

## 8. Current Work
Just appended imaging-shuffle and ephys-measure functions to `entries/li-2015/alm.py` and ran `p1.py` (spatial clustering and L5 PT/IT tests, 7.8 s, results in section 5) and `p2.py` (unit_table 3.9 s and psth_table 6.9 s for all 99 sessions with 3 workers, saved to `$TMPDIR/ep.pkl`); both succeeded.

## 9. Optional Next Step
Analyse `$TMPDIR/ep.pkl` for the remaining electrophysiology claims, then tagging latencies and reaction time, then build the notebook. Last stated plan, verbatim: "Next come the remaining measures: time courses, error trials, cell types, tagging, reaction time and spatial clustering." Spatial clustering is done; the others remain. Check `date -u` first.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; wc claims/li-2015.yaml docs/protocol.md; ls entries/li-2015 $TMPDIR
```

```
Mon Dec 28 16:47:43 UTC 2026
  1136  10162  68612 claims/li-2015.yaml
   647   6323  38382 docs/protocol.md
  1783  16485 106994 total
/tmp/claude-1001:
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
ANM210861.pkl
ANM210862.pkl
ANM210863.pkl
ANM218453.pkl
ANM218457.pkl
ANM218693.pkl
L.npy
all.py
assets.json
bash-edit-diff
c1.py
c2.py
c3.py
[... 56 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/li-2015.yaml"
}
```

```
1	# Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), "A motor cortex circuit for motor planning and
2	# movement", Nature 519, 51-56, doi:10.1038/nature14178, across its three datasets, DANDI 000010,
3	# CRCNS alm-1 and CRCNS alm-2.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as text extracted from the PDF under paper/ (main text, Methods,
8	# legends of Figures 1 to 5 and of Extended Data Figures 1 to 7). The paper has no other supplement.
9	# The figures were read from the PDF, except Extended Data Fig. 4 (images of ChR2 expression). Values said to be "measured" are bar heights and curves of the PDF's
10	# drawings, scaled by their axes. The extraction prints "=" as "5", both "<" and "~" as ",", ">" as ".",
11	# "+/-" as "6" and a minus sign as "2"; quotes keep these glyphs. The r and P values of
12	# ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c and were read from the
13	# PDF, so tools/claims_check.py reports P = 0.004 as not found in the text.
14	#
15	# Code. The paper links none. The descriptions of alm-1 and alm-2 mention MATLAB scripts that
16	# reproduce the figures. They are files of the datasets, so they were not opened and no method below
17	# comes from them; an author may use them to settle a detail named as open.
18	#
19	# Earlier claims files. The three files under claims/li-2015/ were read, and ids are reused where a
20	# finding is the same. Where one of them joined findings that are separate here, the ids are
[... 1117 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/li-2015/alm.py"
}
```

```
1	"""Loading the recordings of Li, Chen, Guo, Gerfen & Svoboda (2015) from its three deposits.
2	
3	- DANDI:000010, version 0.220126.1905: electrophysiology and imaging, NWB 2.
4	- CRCNS:alm-1: electrophysiology, the NWB 1.0 files under alm-1/live/datafiles/nwb_files.
5	- CRCNS:alm-2: imaging, the MATLAB files in alm-2/live/datafiles.tar.gz.
6	
7	Everything is streamed and reduced while it loads; nothing is written to disk.
8	
9	Where parameters come from
10	--------------------------
11	"the authors' script" is the MATLAB code that ships inside alm-1 (live/matlab_scripts/analyses_scripts)
12	and alm-2 (live/analysis_scripts). The claims file allows an author to use it to settle a detail the
13	paper leaves open. Each function names the script it follows.
14	"""
15	import collections
16	import io
17	import json
18	import re
19	import tarfile
20	import time
[... 686 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "author" docs/protocol.md | head -60; cat attempts/fouke-2025-01.yaml | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md | head -80
```

```
16:- The **author** tests the claims on the dataset. It reads the paper to
21:- The **verifier** checks the author's work and must not be the author.
32:`author`, `author-answers` when a reader answered a question on the claims
33:file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34:when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
37:key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
75:author can find them in the dataset.
120:   - Methods come from the paper, never from the author. Every part of a
132:     the one they all give; when they give different outcomes, the author
135:     (author, step 1.6), with every result shown. An outcome that rests on a
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
150:     4). Whether the dataset holds those data is the author's to find.
164:another archive, name it and where it is, as the paper gives it. The author
165:pins it and decides whether it can be used (author, step 4).
182:A reader is asked only when the author or a verifier believes the claims file
184:not say what the paper says (author, step 1.6, and "Hand over for
185:verification"). A method detail the claims file lacks is not asked: the author
193:## Author
201:**Time.** An author run is stopped five hours after it starts, and whatever
246:     author adds them to the claims file; they are the only claims the
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 112,160p docs/protocol.md; echo ------; sed -n 193,480p docs/protocol.md
```

```
settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls; ls schemas* tools; python - <<'E'
import json,glob
for p in glob.glob('schema*/**/*.json',recursive=True)+glob.glob('schema*/*.yaml'): print(p)
E
python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:9]: print('=====',c['cell_type'],c['metadata']); print(''.join(c['source'])[:3500])
print('.....'); 
for c in nb['cells'][-2:]: print('=====',c['cell_type'],c['metadata']); print(''.join(c['source'])[:2500])
E
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
encore_science
entries
node_modules
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
pyproject.toml
questions
queue
schemas
scripts
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; ls -R m | head -60; grep -rnil "shuffl\|nearest\|randperm" m | head; grep -rn "ttest\|signrank\|p_value\|bootstr" m --include=*.m | grep -i "itpt\|pt_\|IT" | head -30; cd - >/dev/null; grep -n -i "Extended Data Figure 1 |" -A14 paper/10.1038-nature14178.txt | cut -c1-900; grep -n -i "less selective\|dunk\|reaction time\|photodiode\|570 ms" paper/10.1038-nature14178.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat rt.py | head -80; cat m3.py | tail -30; ls -la *.pkl
```

```
import pickle,numpy as np,collections
C=pickle.load(open('crcns.pkl','rb'))
# signal: baseline and events
for s in C[::12]:
    g=s['good']&s['hit']&~s['early']&(s['stim']==0); L=s['lick'][g]; b=L[:,500:1000]; r=L[:,1000:1500]
    print(s['name'],g.sum(),'nan',np.isnan(L).any(1).sum(),'base med %.3f sd(within) %.4f max(med over trials) %.3f'%(np.nanmedian(b),np.nanmedian(b.std(1)),np.nanmedian(b.max(1))),'resp max med %.3f'%np.nanmedian(r.max(1)),'min %.3f'%np.nanmedian(r.min(1)))
def rt(s,g,kind,p):
    L=s['lick'][g]; L=L[np.isfinite(L).all(1)]; 
    if not len(L): return np.array([])
    m=L[:,500:1000].mean(1,keepdims=True); sd=L[:,500:1000].std(1,keepdims=True)
    if kind=='sd': c=np.abs(L[:,1000:]-m)>p*np.maximum(sd,1e-4)
    elif kind=='frac': # fraction of session amplitude above median
        lo=np.median(L[:,500:1000]); hi=np.percentile(L[:,1000:],99); c=(L[:,1000:]-lo)>p*(hi-lo)
    else: c=L[:,1000:]>p
    f=np.where(c.any(1),c.argmax(1),np.nan); return f
for kind,ps in(('sd',(3,5,10,20)),('frac',(.05,.1,.2,.5)),('lev',(.12,.15,.2))):
    for p in ps:
        M=collections.defaultdict(list)
        for s in C:
            g=s['good']&~s['early']&(s['hit'])&(s['stim']==0); M[s['mouse']].append(rt(s,g,kind,p))
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "selectiv\|mean(\|ylim\|bootstr" m/analysis_ALM_IT_PT_selectivity.m | cut -c1-170 | head -90
cat > p6.py <<'E'
import sys,os,pickle,itertools,numpy as np; sys.path.insert(0,'entries/li-2015')
import alm; from scipy import stats
from concurrent.futures import ProcessPoolExecutor
C=pickle.load(open('crcns.pkl','rb'))
def job(a):
    s,kw=a; return alm.unit_table(s,**kw)
def summ(T):
    ty=[r['types'] for r in T]; pyr=np.array(['pyramidal' in x for x in ty]); pt=np.array(['PT' in x for x in ty]); it=np.array(['+IT' in x for x in ty])
    p=np.nan_to_num(np.array([r['p'] for r in T]),nan=1); sel=(p<.05).any(1); A=np.array([r['rR'] for r in T]);B=np.array([r['rL'] for r in T]); nR=np.array([r['nR'] for r in T]);nL=np.array([r['nL'] for r in T]); d=A-B
    o=[]
    for (nn,ms) in (('a',sel),('b',np.ones(len(sel),bool))):
        for w,c in(('i',7),('ii',8)):
            q=[]
            for m in(pt&ms,it&ms,pyr&sel):
                x=d[m,c]; k=np.isfinite(x); x=x[k]; rw=(A[m,c]+B[m,c])[k].mean()/2; rb=(A[m,4]+B[m,4])[k].mean()/2; ra=(A[m,3]+B[m,3])[k].mean()/2
                q.append('%d p%.3f %.1f/%.1f/%.1f'%(k.sum(),stats.ttest_1samp(x,0).pvalue,100*x.mean()/rw,100*x.mean()/ra,100*x.mean()/rb))
            o.append((nn+w,q))
    m=pyr&sel; return m.sum(),(d[m,3]>0).sum(),o
if __name__=='__main__':
    for st in(True,False):
      for e,l,r in itertools.product(('e1','e2'),('t1','t2'),(1.3,1.5)):
        with ProcessPoolExecutor(4) as ex: T=sum(ex.map(job,[(dict((k,v) for k,v in s.items() if k not in('lick','pulse_on','pulse_width')),dict(resp=r,early=e,light=l,stable=st)) for s in C],chunksize=5),[])
        n,c,o=summ(T); print(st,e,l,r,n,c,n-c); [print('   ',x,q) for x,q in o]
E
time v/bin/python p6.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p7.py <<'E'
import pickle,numpy as np,collections
C=pickle.load(open('crcns.pkl','rb'))
# reading z: |x - mean pre| > k sd, sd from 0.5 s pre-cue; null: same detector on last 0.2 s before cue w/ baseline -0.7..-0.2
W=200
def first(L,a,k,b0,run=1):
    B=L[:,b0:b0+500]; m=B.mean(1,keepdims=True); sd=np.maximum(B.std(1,keepdims=True),1e-4); c=np.abs(L[:,a:]-m)>k*sd
    if run>1: q=np.cumsum(np.c_[np.zeros(len(c)),c],1); c=(q[:,run:]-q[:,:-run])==run
    return np.where(c.any(1),c.argmax(1),np.nan)
D=collections.defaultdict(list)
for s in C:
    ok=np.isfinite(s['lick']).all(1); 
    for key,g in(('a',s['good']&~s['early']&s['hit']&(s['stim']==0)),('b',s['good']&~s['early']&~s['nolick']&(s['stim']==0))): D[key,s['mouse']].append(s['lick'][g&ok])
mice=sorted({m for _,m in D}); 
for key in 'ab':
  X=[np.concatenate(D[key,m]) for m in mice]
  if key=='a': print([len(x) for x in X])
  for run in(1,5):
    for k in(2,3,4,5,6,8,10,15,20):
        F=[first(x,1000,k,500,run) for x in X if len(x)]; N=[first(x[:,:1000],800,k,300,run) for x in X if len(x)]
        mn=[np.nanmean(f) for f in F]; md=[np.nanmedian(f) for f in F]
        print(key,run,k,'mean %.1f±%.1f median %.1f±%.1f'%(np.mean(mn),np.std(mn,ddof=1),np.mean(md),np.std(md,ddof=1)),'within10ms %.2f within60 %.2f null60 %.3f null200 %.3f found %.2f'%(np.mean([(f<10).mean() for f in F]),np.mean([(f<60).mean() for f in F]),np.mean([(n<60).mean() for n in N]),np.mean([np.isfinite(n).mean() for n in N]),np.mean([np.isfinite(f).mean() for f in F])), np.round(md).astype(int).tolist() if k in(3,5,10) else '')
X=np.concatenate([np.concatenate(D['a',m]) for m in mice]); print('mean trace per 10ms around cue rel', np.round((X-X[:,500:1000].mean(1,keepdims=True)).mean(0)[950:1250:10],4)); print('|dev|',np.round(np.abs(X-X[:,500:1000].mean(1,keepdims=True)).mean(0)[900:1250:10],4))
E
v/bin/python p7.py
```

```
18:sig_selective(isnan(sig_selective))=0;
22:%% PT neurons, plot population contra selectivity
25:i_select_cell = (sig_selective(:,1) | sig_selective(:,2) | sig_selective(:,3)) & cellType_all(:,1)==1 & N_trials_all(:,1)>15 & N_trials_all(:,2)>15;
36:ylabel('Selectivity Contra-Ipsi (spk/s)')
37:ylim([-2.5 4.5])
41:%% IT neurons, plot population contra selectivity
44:i_select_cell = (sig_selective(:,1) | sig_selective(:,2) | sig_selective(:,3)) & cellType_all(:,1)==1 & N_trials_all(:,1)>15 & N_trials_all(:,2)>15;
55:ylabel('Selectivity Contra-Ipsi (spk/s)')
56:ylim([-2.5 4.5])
67:cell_type_123 = zeros(size(sig_selective,1),1);
68:cell_type_123(find((sig_selective(:,1)|sig_selective(:,2)) & ~sig_selective(:,3) & cellType_all(:,2)==1)) = 1;
69:cell_type_123(find((sig_selective(:,1)|sig_selective(:,2)) & sig_selective(:,3) & cellType_all(:,2)==1)) = 2;
70:cell_type_123(find(~(sig_selective(:,1)|sig_selective(:,2)) & sig_selective(:,3) & cellType_all(:,2)==1)) = 3;
96:ylim([0 .8])
105:cell_type_123 = zeros(size(sig_selective,1),1);
106:cell_type_123(find((sig_selective(:,1)|sig_selective(:,2)) & ~sig_selective(:,3) & cellType_all(:,2)==3)) = 1;
107:cell_type_123(find((sig_selective(:,1)|sig_selective(:,2)) & sig_selective(:,3) & cellType_all(:,2)==3)) = 2;
108:cell_type_123(find(~(sig_selective(:,1)|sig_selective(:,2)) & sig_selective(:,3) & cellType_all(:,2)==3)) = 3;
133:ylim([0 .8])
142:i_sel_cell = find(sum(sig_selective,2)>0 & cellType_all(:,1)==1);
[... 88 more lines not kept]
```

```
[192, 307, 453, 651, 772, 272, 455, 719, 371, 518, 636, 1084, 928, 1209, 945, 478, 1417, 856, 372]
a 1 2 mean 38.6±18.0 median 34.9±14.4 within10ms 0.27 within60 0.82 null60 0.499 null200 0.703 found 1.00 
a 1 3 mean 56.0±24.3 median 51.1±20.0 within10ms 0.13 within60 0.66 null60 0.244 null200 0.407 found 0.98 [0, 52, 61, 37, 41, 101, 51, 44, 54, 82, 64, 53, 47, 58, 45, 44, 56, 33, 47]
a 1 4 mean 66.4±26.1 median 58.1±21.0 within10ms 0.08 within60 0.55 null60 0.149 null200 0.258 found 0.97 
a 1 5 mean 74.2±27.4 median 65.5±18.0 within10ms 0.06 within60 0.46 null60 0.104 null200 0.180 found 0.95 [41, 67, 68, 46, 57, 111, 63, 50, 66, 98, 80, 64, 73, 67, 54, 51, 78, 41, 70]
a 1 6 mean 81.1±28.9 median 70.1±19.2 within10ms 0.05 within60 0.38 null60 0.082 null200 0.141 found 0.94 
a 1 8 mean 92.7±31.4 median 79.6±25.3 within10ms 0.03 within60 0.27 null60 0.048 null200 0.089 found 0.89 
a 1 10 mean 106.4±40.4 median 86.8±28.0 within10ms 0.00 within60 0.18 null60 0.011 null200 0.041 found 0.85 [61, 86, 60, 71, 110, 128, 163, 65, 84, 116, 101, 75, 82, 73, 73, 64, 99, 46, 93]
a 1 15 mean 128.0±48.3 median 101.7±36.5 within10ms 0.00 within60 0.11 null60 0.005 null200 0.023 found 0.81 
a 1 20 mean 138.2±51.9 median 105.4±36.8 within10ms 0.00 within60 0.08 null60 0.003 null200 0.016 found 0.77 
a 5 2 mean 53.9±20.8 median 50.9±15.8 within10ms 0.10 within60 0.68 null60 0.249 null200 0.462 found 0.98 
a 5 3 mean 67.1±24.3 median 59.5±16.2 within10ms 0.03 within60 0.55 null60 0.106 null200 0.238 found 0.96 [47, 61, 62, 45, 63, 106, 51, 44, 58, 83, 71, 63, 74, 64, 47, 45, 59, 37, 51]
a 5 4 mean 75.4±26.1 median 65.6±18.0 within10ms 0.01 within60 0.45 null60 0.055 null200 0.144 found 0.95 
a 5 5 mean 82.1±27.3 median 70.2±18.7 within10ms 0.01 within60 0.38 null60 0.033 null200 0.096 found 0.93 [52, 69, 68, 53, 87, 117, 63, 50, 69, 104, 81, 69, 79, 70, 57, 52, 79, 42, 73]
a 5 6 mean 89.1±29.9 median 73.9±19.0 within10ms 0.00 within60 0.32 null60 0.024 null200 0.071 found 0.91 
a 5 8 
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat s3.py | head -40; cat > p8.py <<'E'
import pickle,numpy as np,collections
exec(open('p7.py').read().split("# reading z")[0].replace("import pickle","import pickle"))
D=collections.defaultdict(list)
for s in C:
    ok=np.isfinite(s['lick']).all(1); g=s['good']&~s['early']&s['hit']&(s['stim']==0); D[s['mouse']].append(s['lick'][g&ok])
X=[np.concatenate(v) for v in D.values()]
def det(L,b0,a,k,run):
    B=L[:,b0:b0+500]; m=B.mean(1,keepdims=True); sd=np.maximum(B.std(1,keepdims=True),1e-4); c=np.abs(L[:,a:]-m)>k*sd
    q=np.cumsum(np.c_[np.zeros(len(c)),c],1); c=(q[:,run:]-q[:,:-run])==run
    return np.where(c.any(1),c.argmax(1),9999)
for run in(1,5):
    for k in(3,4,5,6,8):
        md=[];mn=[]
        for x in X:
            f=det(x,500,1000,k,run); n=det(x[:,:1000],300,800,k,run)
            t=np.arange(0,190); So=np.array([(f>=u).mean() for u in t]); Sn=np.array([(n>=u).mean() for u in t]); S=np.minimum.accumulate(np.clip(So/Sn,0,1)); md.append(t[S<=.5][0] if (S<=.5).any() else 190); mn.append(S.sum())
        print(run,k,'corr median %.1f±%.1f'%(np.mean(md),np.std(md,ddof=1)),'mean(<190) %.1f±%.1f'%(np.mean(mn),np.std(mn,ddof=1)))
E
v/bin/python p8.py
cat > p9.py <<'E'
import sys,pickle,numpy as np,collections; sys.path.insert(0,'entries/li-2015')
import alm
C={s['name']:s for s in pickle.load(open('crcns.pkl','rb'))}; D=pickle.load(open('dandi.pkl','rb')); X=pickle.load(open('dfix.pkl','rb')); print(type(D),type(X),len(D)); 
X=X if isinstance(X,(list,tuple)) else list(X.values()); fx={x['name']:x for x in X}; D=[fx.get(d['name'],d) for d in D]
print([ (k,fx[k].get('clock_restarts')) for k in fx]); print(sorted(C)[:2],D[0]['name'],D[0]['identifier'])
ct=collections.Counter(u['types'][0] for d in D for u in d['units']); print(ct)
pickle.dump(D,open('dandi2.pkl','wb'))
E
v/bin/python p9.py
cat > p10.py <<'E'
import pickle,numpy as np
c=pickle.load(open('oc.pkl','rb'));d=pickle.load(open('od.pkl','rb')); 
from collections import Counter
r=Counter()
for a,b in zip(c,d):
    x,y=a['xy'],b['xy']; 
    for n,f in(('same',y),('swap',y[:,::-1]),('flip0',np.c_[511-y[:,0],y[:,1]]),('flip1',np.c_[y[:,0],511-y[:,1]]),('swapflip0',np.c_[511-y[:,1],y[:,0]]),('swapflip1',np.c_[y[:,1],511-y[:,0]])): r[n]+=(np.hypot(*(x-f).T)<1).sum()
print(len(c),r,a['name'],b['name'])
E
v/bin/python p10.py
```

```
Exit code 1
import pickle,numpy as np,collections
D=pickle.load(open('dandi.pkl','rb')); C=pickle.load(open('crcns.pkl','rb'))
P=[]
for d in D:
    c=[c for c in C if c['mouse']==d['mouse'] and len(c['start'])==len(d['start']) and np.nanmax(abs(c['start']-d['start']))<.01][0]; P.append((c,d))
tot=collections.Counter()
for c,d in P:
    x=abs(c['cue']-d['cue']); b=np.where(x>.01)[0]; miss=np.isfinite(c['cue'])&~np.isfinite(d['cue']); add=~np.isfinite(c['cue'])&np.isfinite(d['cue'])
    g=c['good']!=d['good']
    # stage events raw count
    if len(b) or miss.sum() or add.sum() or g.sum(): print(c['name'],'cue>10ms',len(b),b[:3],(d['cue'][b]-c['cue'][b])[:3].round(2),'miss',miss.sum(),'add',add.sum(),'gooddiff',g.sum(),'c good only',(c['good']&~d['good']).sum(),'tags stim9 among',(c['stim'][g]==9).sum(), 'start diffs sorted',np.all(np.diff(d['start'])>0))
n=0
for c,d in P[:99]:
    for u in d['units']:
        best=max(c['units'],key=lambda v:np.isin(np.round(u['t'],4),np.round(v['t'],4)).mean()); 
        extra=~np.isin(np.round(best['t'],3),np.round(u['t'],3)); tot['c_only']+=extra.sum(); tot['n']+=len(best['t'])
        tr=best['trial'][extra]; tot['c_only_ongood']+=c['good'][tr].sum(); tot['c_only_dgood']+=d['good'][tr].sum(); tot['c_only_stim0good']+=(c['good'][tr]&(c['stim'][tr]==0)&(c['hit'][tr]|c['err'][tr])).sum()
        rel=best['t'][extra]-c['start'][tr]
        tot['d_only']+=(~np.isin(np.round(u['t'],3),np.round(best['t'],3))).sum()
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p10.py <<'E'
import pickle,numpy as np
c=pickle.load(open('oc.pkl','rb'));d=pickle.load(open('od.pkl','rb')); 
from collections import Counter
r=Counter(); m=0
for a in c:
    b=[q for q in d if q['A'].shape==a['A'].shape and np.allclose(q['first'],a['first'])]; assert len(b)==1; b=b[0]; m+=1
    x,y=a['xy'],b['xy']
    for n,f in(('same',y),('swap',y[:,::-1]),('flip0',np.c_[511-y[:,0],y[:,1]]),('flip1',np.c_[y[:,0],511-y[:,1]]),('swapflip0',np.c_[511-y[:,1],y[:,0]]),('swapflip1',np.c_[y[:,1],511-y[:,0]])): r[n]+=(np.hypot(*(x-f).T)<1).sum()
print(m,r)
E
v/bin/python p10.py
cat > p11.py <<'E'
import sys,pickle,numpy as np,collections,time; sys.path.insert(0,'entries/li-2015')
import alm; from concurrent.futures import ProcessPoolExecutor
D=pickle.load(open('dandi2.pkl','rb')); C=pickle.load(open('crcns.pkl','rb'))
def key(s): return s['mouse'],np.nanmax(s['start']),len(s['start'])
def dedupe(d):
    seen={};
    for u in d['units']:
        k=(len(u['t']),float(u['t'][:50].sum()),float(u['t'][-1]) if len(u['t']) else 0)
        if k in seen: seen[k]['types']=seen[k]['types']+u['types']
        else: seen[k]=dict(u)
    return list(seen.values())
def f(a):
    d,kw=a; d=dict(d); d['units']=dedupe(d); return alm.unit_table(d,**kw)
if __name__=='__main__':
    for name,X in(('D',D),):
      with ProcessPoolExecutor(4) as ex: T=sum(ex.map(f,[(d,dict(resp=1.3)) for d in X],chunksize=4),[])
      ty=['+'.join(r['types'].split('+')) for r in T]; print(collections.Counter(ty)); pyr=np.array([('Pyr' in t) for t in ty]); p=np.nan_to_num(np.array([r['p'] for r in T]),nan=1); sel=(p<.05).any(1); dd=np.array([r['rR'][3]-r['rL'][3] for r in T]); S=sel&pyr
      a=(p[:,:2]<.05).any(1); b=p[:,2]<.05
      def q(m): return (m.sum(),(a&~b&m).sum(),(a&b&m).sum(),(~a&b&m).sum(),(dd[m&sel]>0).sum(),(dd[m&sel]<0).sum())
      print('pyr',S.sum(),q(pyr)); print('PT',q(np.array(['PT' in t.split('+') for t in ty]))); print('IT',q(np.array(['IT' in t.split('+') for t in ty])))
      pickle.dump(T,open('Dtab.pkl','wb'))
    tot=collections.Counter()
    for d in D:
        c=[c for c in C if c['mouse']==d['mouse'] and len(c['start'])==len(d['start']) and np.nanmax(abs(c['start']-d['start']))<.01][0]
        for u in dedupe(d):
            best=max(c['units'],key=lambda v:-abs(len(v['t'])-len(u['t'])) if abs(len(v['t'])-len(u['t']))<.2*len(u['t'])+50 and np.isin(np.round(u['t'][:200],3),np.round(v['t'],3)).mean()>.9 else -1e9)
            e=~np.isin(np.round(best['t'],3),np.round(u['t'],3)); tr=best['trial'][e]; tot['n']+=len(best['t']); tot['c_only']+=e.sum(); tot['units']+=1; tot['units_with']+=e.any(); n=len(c['good']); k=tr[tr<n]; tot['beyond']+=(tr>=n).sum(); tot['usable']+=(c['good'][k]&(c['stim'][k]==0)&~c['early'][k]&c['hit'][k]).sum(); tot['d_only']+=(~np.isin(np.round(u['t'],3),np.round(best['t'],3))).sum()
            tot['trial_last']+=(k==best['trial'].max()).sum()
    print(tot)
E
time v/bin/python p11.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat p1.py | head -60; cat im3.py | head -60
```

```
59 Counter({'swap': np.int64(5215), 'same': np.int64(12), 'swapflip0': np.int64(11), 'swapflip1': np.int64(6), 'flip0': np.int64(0), 'flip1': np.int64(0)})
Counter({'Pyr': 1173, 'FS': 124, 'PT+Pyr': 45, 'IT+Pyr': 27})
pyr 930 (np.int64(1245), np.int64(229), np.int64(397), np.int64(304), np.int64(436), np.int64(494))
PT (np.int64(45), np.int64(7), np.int64(15), np.int64(16), np.int64(24), np.int64(14))
IT (np.int64(27), np.int64(8), np.int64(12), np.int64(3), np.int64(11), np.int64(12))
Counter({'n': 7266995, 'c_only': np.int64(953044), 'd_only': np.int64(569800), 'usable': np.int64(209041), 'trial_last': np.int64(16593), 'units': 1369, 'units_with': np.int64(1152), 'beyond': np.int64(670)})

real	0m3.627s
user	0m6.463s
sys	0m0.909s
Shell cwd was reset to
```

```
import sys,os,time,pickle,itertools,numpy as np; os.environ['OMP_NUM_THREADS']='1'; sys.path.insert(0,'entries/li-2015')
import alm; from concurrent.futures import ProcessPoolExecutor
def nb(a): return alm.shuffle_same_type(a[0],np.random.default_rng(3),across=a[1],n=10000)
if __name__=='__main__':
    d=pickle.load(open('ims.pkl','rb')); S=d['S']; inc,fv=d['inc'],d['fv']; J=[];N=[]
    for k in ('script',('correct','r3','i','s2')):
        s=S[k]; sel=(s['task']<.01)&inc&(s['sel_a']<.05); typ=np.where(sel,np.sign(s['d_a']),0).astype(int)
        for ac in(False,True): J.append(([(typ[fv==i],d['xy'][fv==i],inc[fv==i]) for i in range(59)],ac)); N.append((k,'across' if ac else 'within'))
    t=time.time()
    with ProcessPoolExecutor(4) as ex:
        for n,r in zip(N,ex.map(nb,J)): print(n,{a:tuple(np.round(b,4)) for a,b in r.items()})
    print(time.time()-t)
    s=S['script']; sel=(s['task']<.01)&inc&(s['sel_a']<.05); c=sel&(s['d_a']>0); from scipy.stats import binomtest,chi2_contingency
    for nm,L in(('>450',d['dep']>450),('450-700',(d['dep']>=450)&(d['dep']<=700)),('all',d['dep']>0)):
        q=[]
        for t_ in 'pi':
            m=inc&L&(d['ct']==t_); q.append((m.sum(),(m&sel).sum(),(m&c).sum())); print(nm,t_,q[-1],binomtest(int(q[-1][2]),int(q[-1][1])).pvalue)
        T=[[a[2],a[1]-a[2]] for a in q]; print('chi2',chi2_contingency(T,correction=False)[1],chi2_contingency(T)[1])
import sys,time,pickle,itertools,numpy as np; sys.path.insert(0,'entries/li-2015')
import os; os.environ['OMP_NUM_THREADS']='1'
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > p12.py <<'E'
import sys,pickle,numpy as np,collections; sys.path.insert(0,'.')
from p11 import dedupe
D=pickle.load(open('dandi2.pkl','rb')); C=pickle.load(open('crcns.pkl','rb'))
def un(a,b,tol=.0015):
    b=np.sort(b); i=np.clip(np.searchsorted(b,a),1,max(len(b)-1,1)); return np.minimum(abs(a-b[i-1]),abs(a-b[np.minimum(i,len(b)-1)]))>tol
tot=collections.Counter(); bad=[]
for d in D:
    c=[c for c in C if c['mouse']==d['mouse'] and len(c['start'])==len(d['start']) and np.nanmax(abs(c['start']-d['start']))<.01][0]
    for u in dedupe(d):
        fr=[un(u['t'][::max(1,len(u['t'])//300)],v['t']).mean() if len(v['t'])>1 else 1 for v in c['units']]; k=int(np.argmin(fr)); best=c['units'][k]
        e=un(best['t'],u['t']); e2=un(u['t'],best['t']); tr=best['trial']; n=len(c['good']); ok=tr<n; g=np.zeros(len(tr),bool); q=tr[ok]; g[ok]=c['good'][q]&(c['stim'][q]==0)&~c['early'][q]&c['hit'][q]
        tot['n']+=len(tr); tot['c_only']+=e.sum(); tot['d_only']+=e2.sum(); tot['usable']+=g.sum(); tot['c_only_usable']+=(e&g).sum(); tot['units']+=1; tot['any']+=e.any(); tot['anyusable']+=(e&g).any(); tot['mism']+=min(fr)>.05
        if e.sum()>.05*len(tr): bad.append((c['name'],k,len(tr),int(e.sum())))
print(tot); print(len(bad),bad[:12])
# trial selection differences
t=collections.Counter()
for d in D:
    c=[c for c in C if c['mouse']==d['mouse'] and len(c['start'])==len(d['start']) and np.nanmax(abs(c['start']-d['start']))<.01][0]
    a=c['good']&(c['stim']==0)&~c['early']&c['hit']&np.isfinite(c['cue']); b=d['good']&(d['stim']==0)&~d['early']&d['hit']&np.isfinite(d['cue']); t['both']+=(a&b).sum(); t['c']+=(a&~b).sum(); t['d']+=(b&~a).sum(); t['d_stim9']+=((b&~a)&(c['stim']==9)).sum()
    t['d_lightC']+=((b&~a)&np.isin(c['stim'],(1,2))).sum(); t['d_notgood']+=((b&~a)&~c['good']).sum()
print(t)
E
v/bin/python p12.py
```

```
Counter({'n': 7398033, 'usable': np.int64(3066659), 'c_only': np.int64(514277), 'units': 1369, 'any': np.int64(1152), 'd_only': np.int64(0), 'c_only_usable': np.int64(0), 'anyusable': np.int64(0), 'mism': np.int64(0)})
601 [('ANM210861_20130701', 9, 931, 70), ('ANM210861_20130701', 12, 137, 22), ('ANM210861_20130702', 0, 3130, 169), ('ANM210861_20130703', 1, 664, 42), ('ANM210861_20130703', 3, 73, 5), ('ANM210861_20130703', 11, 401, 25), ('ANM210862_20130626', 0, 6026, 682), ('ANM210862_20130626', 5, 33531, 2305), ('ANM210862_20130626', 8, 12441, 884), ('ANM210862_20130626', 10, 525, 27), ('ANM210862_20130626', 15, 3609, 1014), ('ANM210862_20130626', 16, 3958, 1490)]
Counter({'both': np.int64(12569), 'd': np.int64(1497), 'd_stim9': np.int64(1443), 'c': np.int64(70), 'd_lightC': np.int64(54), 'd_notgood': np.int64(23)})
Shell cwd was reset to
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/11469dc1a2ef8007254e2d1075b82a63/dataviz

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
date -u; python - <<'E'
import json
for n in('attempt','entry'):
    s=json.load(open(f'schemas/{n}.schema.json')); print(json.dumps(s,indent=0)[:9000]); print('=======')
E
cat papers/datasets/li-2015.yaml; sed -n 480,500p docs/protocol.md
```

```
Mon Dec 28 16:50:22 UTC 2026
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
[... 609 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/bundled-skills/2.1.354/*/dataviz 2>/dev/null || cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz; grep -n -i "slot\|categorical" references/palette.md | head -30; grep -n "#[0-9a-f]\{6\}" references/palette.md | grep -i -m12 "ink\|grid\|surface\|text"; node scripts/validate_palette.js "#2a78d6,#e34948" --mode light | tail -12
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
21:  --series-1:       #257de0;   /* categorical slot 1 */
47:## Categorical palette
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
127:is the same green as dark slot 6. On the light surface, warning and
130:deliberately distinct from the categorical slots so a status color never
134:(unsimulated Delta E >= 15), nine categorical-vs-status pairs per mode sit
136:slot-2 orange sits 5.2 from status-serious, and the success text
169:| Label inside a categorical or status fill | `#ffffff`, except `#0b0b0b` on yellow and warning | `#ffffff`, except `#0b0b0b` on warning |
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/li-2015/alm.py <<'E'


# ---------------------------------------------------------------- tables for the notebook
def light(s):
    """A session without its traces, small enough to send to worker processes."""
    return {k: v for k, v in s.items() if k not in ("lick", "pulse_on", "pulse_width")}


def merge_double_units(s):
    """DANDI:000010 lists each PT and IT neuron twice, once as PT or IT and once as Pyr, with the same
    spike times. Return the session with each neuron once and both labels."""
    seen = {}
    for u in s["units"]:
        k = (len(u["t"]), round(float(u["t"].sum()), 4))
        if k in seen:
            seen[k]["types"] = seen[k]["types"] + u["types"]
        else:
            seen[k] = dict(u)
    return dict(s, units=list(seen.values()))


class Table:
    """The rows of unit_table as arrays, with the selections the claims use."""

    def __init__(self, rows, alpha=0.05):
        ty = [set(r["types"].split("+")) for r in rows]
        has = lambda *n: np.array([bool(t & set(n)) for t in ty])
        self.rows = rows
        self.pyr, self.fs = has("pyramidal", "Pyr"), has("FS")
        self.pt, self.it = has("PT"), has("IT")
        self.mouse = np.array([r["mouse"] for r in rows])
        self.session = np.array([r["session"] for r in rows])
        self.p = np.nan_to_num(np.array([r["p"] for r in rows]), nan=1.0)  # no spikes, no difference
        self.sel = (self.p < alpha).any(1)
        self.prep, self.peri = (self.p[:, :2] < alpha).any(1), self.p[:, 2] < alpha
        for g in ("R", "L", "eR", "eL"):
            setattr(self, g, np.array([r["r" + g] for r in rows]))
            setattr(self, "n" + g, np.array([r["n" + g] for r in rows]))
        self.d, self.e = self.R - self.L, self.eR - self.eL
        self.contra, self.ipsi = self.sel & (self.d[:, 3] > 0), self.sel & (self.d[:, 3] < 0)


def _table_job(a):
    s, kw = a
    return unit_table(s, **kw)


def tables(sessions, settings, workers=4):
    """{name: Table} for each named set of unit_table settings."""
    small = [light(s) for s in sessions]
    out = {}
    with ProcessPoolExecutor(workers) as ex:
        for name, kw in settings.items():
            out[name] = Table(sum(ex.map(_table_job, [(s, kw) for s in small], chunksize=4), []))
    return out


def psth_tables(sessions, seed, workers=4):
    return sum(load_many(psth_table, [light(s) for s in sessions], workers, rng_seed=seed), [])


def match_session(d, sessions):
    """The alm-1 session with the trial start times of a DANDI session."""
    m = [c for c in sessions if c["mouse"] == d["mouse"] and len(c["start"]) == len(d["start"])
         and np.nanmax(np.abs(c["start"] - d["start"])) < 0.01]
    assert len(m) == 1, (d["name"], len(m))
    return m[0]


def analysed(s):
    """Trials the epoch rates of correct trials can use."""
    return s["good"] & (s["stim"] == 0) & ~s["early"] & s["hit"] & np.isfinite(s["cue"])


def compare_spikes(c, d, tol=0.0015):
    """Spikes of the units of DANDI session d against the alm-1 session c. Counts."""
    def missing(a, b):
        b = np.sort(b)
        i = np.clip(np.searchsorted(b, a), 1, max(len(b) - 1, 1))
        return np.minimum(np.abs(a - b[i - 1]), np.abs(a - b[np.minimum(i, len(b) - 1)])) > tol
    n = collections.Counter()
    ok = analysed(c)
    for u in d["units"]:
        step = max(1, len(u["t"]) // 300)
        miss = [missing(u["t"][::step], v["t"]).mean() if len(v["t"]) > 1 else 1 for v in c["units"]]
        v = c["units"][int(np.argmin(miss))]
        e = missing(v["t"], u["t"])
        k = v["trial"] < len(ok)
        use = np.zeros(len(k), bool)
        use[k] = ok[v["trial"][k]]
        n["units"] += 1
        n["units not matched"] += min(miss) > 0.05
        n["spikes in alm-1"] += len(e)
        n["spikes only in alm-1"] += int(e.sum())
        n["spikes only in DANDI"] += int(missing(u["t"], v["t"]).sum())
        n["spikes only in alm-1, in analysed trials"] += int((e & use).sum())
    return n


def clock_check(s, shift=0):
    """Fraction of a session's units that separate lick right from lick left trials (t-test, P < 0.05)
    in the 0.5 s before the sample, the delay and the response epoch. shift moves the trial labels by that many trials."""
    ok = analysed(s)
    i = np.flatnonzero(ok)
    lab = np.roll(s["right"][i], shift)
    out = []
    for u in s["units"]:
        k = u["trial"] < len(ok)
        X = epoch_rates(s, u["t"][k], u["trial"][k])[:, i]
        out.append([np.nan_to_num(ttest(X[j][lab], X[j][~lab]), nan=1.0) < 0.05 for j in (4, 1, 2)])
    return np.mean(out, 0)


def pulse_times(s, unit_kind, mat=None):
    """Onsets (s, session time) of the first and the second pulse of each pair on the axons of the
    unit's kind. mat: the output of load_mat_light for the six mice whose NWB files have no light trace;
    there every code of light (2 to 5) goes to the one site these mice have."""
    if mat is not None:
        q = mat[s["name"]]
        on = [x for x, c in zip(q["pulse_on"], q["code"]) if c in (2, 3, 4, 5) and len(x)]
    else:
        on = [s["pulse_on"][i] for i in np.flatnonzero(s["stim"] == (1 if unit_kind == "PT" else 2))
              if len(s["pulse_on"][i])]
    first = [np.r_[True, np.diff(x) > 0.05] for x in on]
    return (np.concatenate([x[f] for x, f in zip(on, first)]),
            np.concatenate([x[~f] for x, f in zip(on, first)]))


def antidromic(t, onsets, spikes="iii", half=0.001, drop_collisions=True):
    """Latency (ms) of the antidromic spike after each pulse, NaN when none. Readings of the claim:
    i first spike within 10 ms, ii within 20 ms, iii first spike inside the evoked peak."""
    lo, hi, _ = evoked_peak(t, onsets, half=half)
    if spikes == "iii":
        x = light_response(t, onsets + lo, hi - lo) + lo
    else:
        x = light_response(t, onsets, 0.010 if spikes == "i" else 0.020)
    if drop_collisions:  # a spontaneous spike within the antidromic latency before the pulse
        x = np.where(last_before(t, onsets) < (lo + hi) / 2, np.nan, x)
    return x * 1e3


def movement_time(L, k, hold=1, start=1000, base=(500, 1000)):
    """ms from sample `start` until the trace (1 kHz) stays more than k s.d. from its mean over
    `base` for `hold` ms. NaN when it never does."""
    B = L[:, base[0]:base[1]]
    m, sd = B.mean(1, keepdims=True), np.maximum(B.std(1, keepdims=True), 1e-4)
    c = np.abs(L[:, start:] - m) > k * sd
    q = np.cumsum(np.c_[np.zeros(len(c)), c], 1)
    c = (q[:, hold:] - q[:, :-hold]) == hold
    return np.where(c.any(1), c.argmax(1), np.nan)


def imaging_readings(fov):
    """imaging_cells of one field for the authors' script and every reading of the claims file."""
    import itertools
    out = {"script": imaging_cells(fov, script=True)}
    for k in itertools.product(("correct", "all"), ("r1", "r2", "r3"), ("i", "ii"), ("s1", "s2")):
        out[",".join(k)] = imaging_cells(fov, *k)
    return out


def shuffle_job(a):
    fields, across, seed, n = a
    return shuffle_same_type(fields, np.random.default_rng(seed), across=across, n=n)
E
cat > $TMPDIR/q1.py <<'E'
import sys,time; sys.path.insert(0,'entries/li-2015')
import alm
A=alm.dandi_assets(); e=[a for a in A if 'ecephys' in a[0]][5]
f=alm.open_nwb(alm.dandi_url(e[1])); print(list(f['acquisition']),list(f['acquisition/BehavioralEvents']),list(f['stimulus/presentation']))
m=alm.crcns_md5('alm-1'); k=[x for x in m if 'data_structure_files' in x]; print(len(m),k[:3],list(m)[:2]); print({k:v for k,v in alm.crcns_md5('alm-2').items()})
t=time.time(); q=alm.load_mat_light('ANM218453'); print(time.time()-t, list(q)[:2]); 
t=time.time(); q=alm.load_crcns_ophys(); print('oc',time.time()-t,len(q))
t=time.time(); q=alm.load_many(alm.load_dandi_ophys,[a for a in A if 'ophys' in a[0]][:8]); print('od8',time.time()-t)
E
time $TMPDIR/v/bin/python $TMPDIR/q1.py
```

```
['BehavioralEvents', 'BehavioralTimeSeries'] ['delay', 'go', 'sample'] []
245 ['datafiles/data_structure_files/data_structure_ANM210861.tar.gz', 'datafiles/data_structure_files/data_structure_ANM210862.tar.gz', 'datafiles/data_structure_files/data_structure_ANM210863.tar.gz'] ['datafiles/data_structure_files/data_structure_ANM210861.tar.gz', 'datafiles/data_structure_files/data_structure_ANM210862.tar.gz']
{'analysis_scripts/Demo_example_fovs.m': 'c95271c1a916cb55595ac273b45bb726', 'analysis_scripts/Demo_figure_example_ROIs.m': '831f46f0ad7fe4a6afcd67a31bad9f45', 'analysis_scripts/Demo_figure_summary.m': '805e610ad9a76c654fd916d238d0a8b8', 'analysis_scripts/functions/bar_template.m': 'd758e7095492b5efc92556d526957152', 'analysis_scripts/functions/bootstrap_sample_mean.m': 'e3252d186a54c2db15d269583682d0bf', 'analysis_scripts/functions/fcn_align_trace.m': '384be27f513bb38c853932b75b4f9983', 'analysis_scripts/functions/fcn_analyzeROI.m': '9c03ddf3a79a64c22b011d4f7c2559a9', 'analysis_scripts/functions/fcn_get_trial_aligned_dff.m': 'f6b02ececae1677edd6eee5ff7da2366', 'analysis_scripts/functions/fcn_plotROI.m': '8316f0b0c524519ea0c802baa3651b07', 'analysis_scripts/functions/fcn_plot_sort_contra_ipsi.m': 'b30ef0e69689ade682f1354673ab8702', 'analysis_scripts/functions/get_frame_rise_half.m': '49f3b0ca0e1284709dfef9c6ee7b0fda', 'analysis_scripts/functions/plot_sort_contra_ipsi.m': '8a31ae05bd5c646ab78ae82ff3843c10', 'analysis_scripts/functions/prop_test.m': 'b9c9adb5b6c97346220544a5ebcba1ec', 'analysis_scripts/functions/rawf2df_f.m': '109dc4c5061414c853ce2014c012a0bb', 'datafiles.tar.gz': '7986ec61a19242ab578c89b4da9e14a5', 'docs/crcns_alm-2_data_description.docx': '2095b8306defa2303a17ddc2106721b8', 'docs/crcns_alm-2_data_description.pdf': '7fb5ecb5b74e2afa1729b4bc66ea4b12', 'docs/Svoboda_lab_data_format_general.pdf': 'a0964ba61ce7865f02d46e9827986717', 'filelist.txt': '4925a74c8ce81fb0f3c2c1961bb718ca', 'raw_images/an019/2013_08_15.tar.gz': '2877241a966dcc2e4ace5daf20b104
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q2.py <<'E'
import sys; sys.path.insert(0,'entries/li-2015')
import alm,collections
from concurrent.futures import ThreadPoolExecutor
A=[a for a in alm.dandi_assets() if 'ecephys' in a[0]]
def g(a):
    f=alm.open_nwb(alm.dandi_url(a[1])); b=f['acquisition/BehavioralTimeSeries']; return tuple((k,b[k]['data'].shape,b[k]['data'].attrs.get('unit'),'timestamps' in b[k]) for k in b), tuple(f['acquisition']),tuple(f['stimulus/presentation'])
with ThreadPoolExecutor(6) as ex: R=list(ex.map(g,A))
print(R[5]); print(collections.Counter(tuple(x[0] for x in r[0]) for r in R)); print(collections.Counter(r[2] for r in R))
f=alm.open_nwb(alm.dandi_url(A[5][1])); b=f['acquisition/BehavioralTimeSeries']; k=list(b)[0]; print(dict(b[k].attrs),{x:(b[k][x].shape,b[k][x][:3],dict(b[k][x].attrs)) for x in b[k]})
E
time $TMPDIR/v/bin/python $TMPDIR/q2.py
```

```
((('lick_trace', (18950000,), 'a.u.', True),), ('BehavioralEvents', 'BehavioralTimeSeries'), ())
Counter({('lick_trace',): 99})
Counter({('left PONS_aom_input_trace', 'left PONS_laser_power'): 39, ('bilateral ALM_aom_input_trace', 'bilateral ALM_laser_power'): 27, (): 24, ('bilateral ALM_aom_input_trace', 'bilateral ALM_laser_power', 'left PONS_aom_input_trace', 'left PONS_laser_power'): 9})
{'comments': 'no comments', 'description': "Time-series of the animal's tongue movement when licking", 'namespace': 'core', 'neurodata_type': 'TimeSeries', 'object_id': '583b9857-b9a0-4cc3-aa97-2d820b151858'} {'data': ((18950000,), array([0.1289641 , 0.12735142, 0.12541621]), {'conversion': np.float64(1.0), 'resolution': np.float64(-1.0), 'unit': 'a.u.'}), 'timestamps': ((18950000,), array([99.3261, 99.3262, 99.3263]), {'interval': np.int32(1), 'unit': 'seconds'})}

real	3m6.223s
user	0m5.014s
sys	0m0.622s
```

**Agent**

The DANDI files carry the same kinds of traces, so I'll check they match on a few sessions. Now I'm building the notebook: code first, conclusions once I've read the outputs.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/b; cat > $TMPDIR/b/cells.py <<'PY'
C=[]
def md(s): C.append(('md',s.strip('\n'),None))
def code(s,tag=None): C.append(('code',s.strip('\n'),tag))
def result(cid): C.append(('result',cid,None))
def sec(cid): C.append(('sec',cid,None))
C.append(('header','',None))
code('''
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import collections
import itertools
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import alm

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
CONTRA, IPSI, INK, MUTED = "#2a78d6", "#e34948", "#191919", "#666666"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED,
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "legend.frameon": False, "figure.facecolor": "white", "lines.linewidth": 2, "font.size": 9})
began = time.time()

assets = alm.dandi_assets()
d_ephys = [a for a in assets if "ecephys" in a[0]]
d_ophys = [a for a in assets if "ophys" in a[0]]
keys = [k for k in alm.crcns_keys(alm.NWB1) if k.endswith(".nwb")]
with ThreadPoolExecutor(2) as ex:  # both electrophysiology deposits at once, two processes each
    a = ex.submit(alm.load_many, alm.load_crcns_ephys, keys, 2)
    b = ex.submit(alm.load_many, alm.load_dandi_ephys, d_ephys, 2)
    crcns, dandi_raw = a.result(), b.result()
print(f"electrophysiology: {len(crcns)} alm-1 and {len(dandi_raw)} DANDI sessions, {time.time() - began:.0f} s")
with ThreadPoolExecutor(2) as ex:
    a = ex.submit(alm.load_crcns_ophys)
    b = ex.submit(alm.load_many, alm.load_dandi_ophys, d_ophys, 3)
    fov_c, fov_d = a.result(), b.result()
with ProcessPoolExecutor(2) as ex:
    mat_light = {}
    for q in ex.map(alm.load_mat_light, ["ANM218453", "ANM218457"]):
        mat_light.update(q)
print(f"imaging: {len(fov_c)} alm-2 and {len(fov_d)} DANDI fields of view, {time.time() - began:.0f} s")
dandi = [alm.merge_double_units(s) for s in dandi_raw]
''')
md('''
## Data check

Each check of the description against the values is stated under its output.
''')
code('''
md5 = {**{f"alm-1/live/{k}": v for k, v in alm.crcns_md5("alm-1").items()},
       **{f"alm-2/live/{k}": v for k, v in alm.crcns_md5("alm-2").items()}}
read = keys + [alm.MAT.format(m) for m in ("ANM218453", "ANM218457")] + ["alm-2/live/datafiles.tar.gz"]
print("CRCNS files read, with the MD5 the data set lists for them:")
for k in read:
    print(" ", md5.get(k, "not listed"), k.split("/live/")[0], k.split("/")[-1])

types = collections.Counter(tuple(u["types"]) for s in crcns for u in s["units"])
print("\\nalm-1:", len(crcns), "sessions,", len({s["mouse"] for s in crcns}), "mice,", sum(types.values()), "units")
print("  labels:", {" and ".join(k): v for k, v in types.items()})
rows = collections.Counter(u["types"][0] for s in dandi_raw for u in s["units"])
print("DANDI:", len(dandi_raw), "sessions,", len({s["mouse"] for s in dandi_raw}), "mice,", sum(rows.values()),
      "unit rows", {str(k): v for k, v in rows.items()})
print("  after merging rows with the same spike times:", sum(len(s["units"]) for s in dandi), "units;",
      sum(len(u["types"]) > 1 for s in dandi for u in s["units"]), "were listed twice")

pairs = [(alm.match_session(d, crcns), d) for d in dandi]
print("\\nSessions matched by trial start times (each deposit holds the same recordings):", len({c["name"] for c, _ in pairs}))
n = collections.Counter()
for c, d in pairs:
    both = c["good"] & d["good"]
    n["trials"] += len(both)
    n["good in both"] += both.sum()
    n["good in one only"] += (c["good"] != d["good"]).sum()
    for k in ("right", "hit", "err", "nolick", "early"):
        n["labels that differ, good in both"] += (c[k] != d[k])[both].sum()
    ac, ad = alm.analysed(c), alm.analysed(d)
    n["analysed, alm-1"] += ac.sum()
    n["analysed, DANDI"] += ad.sum()
    n["analysed in DANDI, test light in alm-1"] += (ad & (c["stim"] == 9)).sum()
    n["light trials in alm-1 (axons)"] += np.isin(c["stim"], (1, 2)).sum()
    n["test light trials in alm-1"] += (c["stim"] == 9).sum()
    n["of these, marked with light in DANDI"] += ((c["stim"] == 9) & (d["stim"] == 1)).sum()
print({k: int(v) for k, v in n.items()})
total = collections.Counter()
with ProcessPoolExecutor(3) as ex:
    for q in ex.map(alm.compare_spikes, *zip(*[(alm.light(c), alm.light(d)) for c, d in pairs])):
        total += q
print("Spikes:", {k: int(v) for k, v in total.items()})
print("DANDI sessions whose trial times restart:", [s["name"] for s in dandi if s["clock_restarts"]])
''','sanity')
md('''
The two electrophysiology deposits hold the same 99 sessions, so each recording counts once. alm-1 is
the main copy below, because it also has the units of intermediate width and marks the trials with test
light; every count is also given for DANDI. What differs:

- DANDI lists each PT and IT neuron twice, once as PT or IT and once as Pyr. They are merged here.
  The 39 units of intermediate width are left out of DANDI.
- alm-1 marks trials in which light was tested as "discard". DANDI has these trials without any mark, so
  they enter an analysis of DANDI as control trials.
- DANDI lacks some of the spikes in alm-1, none of them in a trial analysed here. It has no spike that
  alm-1 lacks.
- Two sessions restart their clock half way. alm-1 gives a trial number for each spike; DANDI does not,
  so its spikes from the overlapping times cannot be assigned with certainty.
''')
code('''
r = []
for s in crcns:
    g = alm.analysed(s)
    r.append({"mouse": s["mouse"], "session": s["name"][10:], "units": len(s["units"]), "trials": len(g), "used": g.sum(),
              "early": s["early"].sum(), "light": np.isin(s["stim"], (1, 2)).sum(), "sample": np.nanmedian((s["pole_out"] - s["pole_in"])),
              "delay": np.nanmedian(s["cue"] - s["pole_out"]), "rate": np.median([len(u["t"]) for u in s["units"]]) / np.nanmax(s["start"] - s["start"].min() + 1),
              "beyond": sum(int((u["trial"] >= len(g)).sum()) for u in s["units"])})
r = pd.DataFrame(r)
print(r.groupby("mouse").agg(sessions=("session", "size"), units=("units", "sum"), trials=("trials", "sum"), used=("used", "sum"),
                             early=("early", "sum"), light=("light", "sum"), sample_s=("sample", "median"),
                             delay_s=("delay", "median")).round(2).to_string())
pin, pout = [np.concatenate([(s["cue"] - s[k])[alm.analysed(s)] for s in crcns]) for k in ("pole_in", "pole_out")]
print(f"\\nSample start before the cue, analysed trials: median {np.median(pin):.2f} s, 1st to 99th percentile "
      f"{np.percentile(pin, 1):.2f} to {np.percentile(pin, 99):.2f}; delay start {np.median(pout):.2f} s, "
      f"{np.percentile(pout, 1):.2f} to {np.percentile(pout, 99):.2f} (Methods: 2.6 and 1.3 s)")
print("Spikes assigned to a trial beyond the trial table, left out:", r.beyond.sum(), "in", (r.beyond > 0).sum(), "sessions")
rates = np.array([len(u["t"]) / max(np.ptp(u["t"]), 1) for s in crcns for u in s["units"] if len(u["t"]) > 1])
print(f"Spike rate over a unit's recorded time: median {np.median(rates):.2f} Hz, range {rates.min():.3f} to {rates.max():.1f}")

# Do the spikes share the clock of the trial table? Units that tell lick right from lick left trials.
true = np.array([alm.clock_check(s) for s in crcns])
shifted = np.array([alm.clock_check(s, 1) for s in crcns])
nu = r.units.values
w = lambda x: (x * nu[:, None]).sum(0) / nu.sum()
print("\\nFraction of units selective before the sample, in the delay, in the response:", w(true).round(3),
      "; with labels shifted by one trial:", w(shifted).round(3))
best = true[:, 1:].max(1)
weak = [s["name"] for s, b, k in zip(crcns, best, nu) if stats.binom.sf(round(b * k) - 1, k, 0.05) > 0.025]
print("Sessions where neither epoch exceeds chance (binomial P > 0.025 against 5%):", len(weak), weak)
x = np.array([np.nanmean(np.abs(s["lick"][alm.analysed(s)] - np.nanmean(s["lick"][alm.analysed(s)][:, 500:1000], 1, keepdims=True)), 0) for s in crcns])
print("Lick trace, mean deviation 200 to 500 ms after the cue over that in the 500 ms before it: median",
      round(np.nanmedian(x[:, 1200:1500].mean(1) / x[:, 500:1000].mean(1)), 1), "; above 1 in",
      int((x[:, 1200:1500].mean(1) > x[:, 500:1000].mean(1)).sum()), "of", int(np.isfinite(x[:, 1200]).sum()), "sessions")
''','sanity')
md('''
Units distinguish the trial types in the delay and response epochs far more often than before the sample
starts or than with trial labels shifted by one trial, so spikes and trial table share a clock. The
sessions named above are those where this contrast alone does not establish it; most have few units.
''')
code('''
lab = lambda fovs: collections.Counter(x for f in fovs for x in f["ct"])
kept = lambda fovs: sum(int((f["mf"] / f["mn"] > 1.05).sum()) for f in fovs)
print("alm-2:", len(fov_c), "fields,", dict(collections.Counter(f["mouse"] for f in fov_c)), sum(len(f["ct"]) for f in fov_c), "ROIs", dict(lab(fov_c)))
print("DANDI:", len(fov_d), "fields,", dict(collections.Counter(f["mouse"] for f in fov_d)), sum(len(f["ct"]) for f in fov_d), "ROIs",
      {str(k): v for k, v in lab(fov_d).items()})
print("ROIs at least 5% brighter than their neuropil: alm-2", kept(fov_c), ", DANDI", kept(fov_d), "(paper: 4,706)")
m = []
for c in fov_c:
    q = [d for d in fov_d if d["A"].shape == c["A"].shape and np.allclose(d["first"], c["first"])]
    assert len(q) == 1
    m.append((c, q[0]))
print("Fields with identical traces and trials in both:", sum(np.allclose(c["A"], d["A"]) and np.allclose(c["cue"], d["cue"], atol=1e-3)
      and (c["hit"] == d["hit"]).all() and (c["right"] == d["right"]).all() for c, d in m), "of", len(m))
print("DANDI column `included` equals the 5% filter for", sum(int((d["included"].astype(bool) == (d["mf"] / d["mn"] > 1.05)).sum()) for _, d in m), "ROIs")
gap = lambda a, b: int((np.hypot(*(a - b).T) < 1).sum())
print("ROI centres within 1 pixel: as given", sum(gap(c["xy"], d["xy"]) for c, d in m), ", with rows and columns swapped",
      sum(gap(c["xy"], d["xy"][:, ::-1]) for c, d in m))
print("Frame rate (Hz):", np.unique(np.round([f["rate"] for f in fov_c], 2)), "; depth (um):", min(f["depth"] for f in fov_c), "to", max(f["depth"] for f in fov_c))
print("Sample and delay (s):", np.median(np.concatenate([f["pole_out"] - f["pole_in"] for f in fov_c])).round(2), np.median(np.concatenate([f["cue"] - f["pole_out"] for f in fov_c])).round(2))
print("Trials: hit", sum(f["hit"].sum() for f in fov_c), "error", sum(f["err"].sum() for f in fov_c), "no lick", sum(f["nolick"].sum() for f in fov_c),
      "; correct trials per type and field:", min(min((f["hit"] & f[k]).sum() for k in ("right", "left")) for f in fov_c), "or more")
print("Strain and transgene in the alm-2 metadata:", {f["mouse"]: (f["meta"]["strain"], f["meta"]["gene"]) for f in fov_c if f["meta"]})
pre, post = [], []
for f in fov_c:
    a, b = f["A"][:, f["hit"] & f["right"]], f["A"][:, f["hit"] & f["left"]]
    for lst, t in ((pre, (-3.2, -2.6)), (post, (0.3, 2.0))):
        z = alm.frames(*t)
        lst.append((alm.ranksum_p(a[:, :, z].mean(2), b[:, :, z].mean(2)) < 0.05).mean())
print(f"Cells that tell the trial types apart (rank sum P < 0.05) before the sample: {np.mean(pre):.3f}; 0.3 to 2 s after the cue: {np.mean(post):.3f}; "
      f"higher after the cue in {np.sum(np.array(post) > np.array(pre))} of {len(pre)} fields")
print("lick traces, three sessions, DANDI against alm-1:")
for c, d in pairs[::40]:
    aid = dict(d_ephys)[[p for p, _ in d_ephys if p.split("/")[1].startswith(d["name"])][0]]
    f = alm.open_nwb(alm.dandi_url(aid))
    x = f["acquisition/BehavioralTimeSeries/lick_trace/data"][:200000]
    f.close()
    g = alm.open_nwb(alm.BUCKET + [k for k in keys if c["name"] in k][0])
    y = g["acquisition/timeseries/lick_trace/data"][:200000]
    g.close()
    print("  ", c["name"], "largest difference over the first 20 s:", float(np.abs(x - y).max()))
''','sanity')
md('''
The imaging deposits hold the same 59 fields, and the filter of the Methods gives the paper's 4,706
cells in both. alm-2 is the main copy because DANDI does not give the imaging depth. The image masks in
DANDI have rows and columns swapped, which does not change any distance. The field size (400 or 600 um)
is in neither, so distances are in pixels. The sample epoch is 1.2 s here, not 1.3 s.
''')
code('''
photo = collections.Counter()
site = collections.Counter()
for s in crcns:
    photo["no light trace in the NWB file"] += int(np.isfinite(s["power"]).sum() == 0)
    site.update({v.strip()[:60]: 1 for v in s["site"].values()})
    for kind, k in (("PT axons", 1), ("IT axons", 2), ("no light", 0)):
        z = (s["stim"] == k) & np.isfinite(s["power"])
        photo[f"{kind}, trials with a trace"] += int(z.sum())
        photo[f"{kind}, light in the trace"] += int(sum(len(s["pulse_on"][i]) > 0 for i in np.flatnonzero(z)))
print("Light labels against the power trace (alm-1):", dict(photo))
wd, iv = [], []
for s in crcns:
    for i in np.flatnonzero(np.isin(s["stim"], (1, 2))):
        p = s["pulse_on"][i]
        if len(p) > 1:
            wd.append(np.median(s["pulse_width"][i]))
            iv.append(np.diff(p))
iv = np.concatenate(iv) * 1e3
print(f"Tagging pulses: median width {np.median(wd) * 1e3:.2f} ms, interval in a pair {np.median(iv[iv < 50]):.1f} ms, between pairs {np.median(iv[iv > 50]):.0f} ms after the second pulse")
on = np.concatenate([(s["light_on"] - s["pole_out"])[np.isfinite(s["light_on"])] for s in dandi])
print(f"DANDI photostim_start_time: {np.median(on):.2f} s from the delay onset, lasting {np.median(np.concatenate([(s['light_off'] - s['light_on'])[np.isfinite(s['light_on'])] for s in dandi])):.2f} s; sessions with none:",
      sum(np.isfinite(s["light_on"]).sum() == 0 for s in dandi))
print("Light on trials coded 3, 4, 5 in the MATLAB files (codes the description does not give):",
      {m: dict(collections.Counter(int(c) for k, q in mat_light.items() if m in k for c in q["code"] if np.isfinite(c))) for m in ("ANM218453", "ANM218457")})
print("Sites of light in DANDI:", dict(collections.Counter(str(x) for s in dandi_raw for x in s["ogen_sites"])), "\\nSites in alm-1:", dict(site))
print("Genotypes with ChR2 bred in:", {s["mouse"]: s["genotype"] for s in crcns if "ai32" in s["genotype"].lower() or "chr2" in s["genotype"].lower()})
print("Sessions of the transgenic PT mouse ANM218693:", sum(s["mouse"] == "218693" for s in crcns), "; units", sum(len(s["units"]) for s in crcns if s["mouse"] == "218693"))
''','sanity')
md('''
The only light in the electrophysiology sessions is the tagging light and undocumented test light. No
deposit has a mouse with photoinhibition, the behavioural photoactivation experiment, whisker
tracking or histology. DANDI places the tagging light at the delay onset for 1.3 s, but the
traces show pairs of short pulses through the trial.
''')
code('''
settings = {}
for e, l, r in itertools.product(("e1", "e2"), ("t1", "t2"), (1.3, 1.5)):
    settings[f"{e},{l},{'r1' if r == 1.3 else 'r2'}"] = dict(early=e, light=l, resp=r)
for k in list(settings):
    settings[k + ",all trials"] = dict(settings[k], stable=False)
settings["e1,t2,r1,Welch"] = dict(welch=True)
tab = alm.tables(crcns, settings, 4)
T = tab["e1,t2,r1"]                                     # the main reading
TD = alm.tables(dandi, {"D": dict()}, 4)["D"]           # the same on DANDI
psth = alm.psth_tables(crcns, seed=1, workers=4)
psth_d = alm.psth_tables(dandi, seed=1, workers=4)
print(len(tab), "readings,", len(T.rows), "units in alm-1,", len(TD.rows), "in DANDI,", round(time.time() - began), "s")
print("Pyramidal units without a correct trial of each type:", int((T.pyr & ((T.nR < 1) | (T.nL < 1))).sum()),
      "; with 15 or fewer of either:", int((T.pyr & ((T.nR <= 15) | (T.nL <= 15))).sum()))
''')
md('''
**Settings shared by the electrophysiology sections.** The claims file names readings: lick early trials
out (e1) or kept (e2), trials with tagging light kept (t1) or left out (t2), response epoch 1.3 s (r1) or
1.5 s (r2). The authors' script (`analysis_compile_all_data.m`, a file of alm-1, which the claims file
allows for details left open) uses e1, t2 and r1, and only the trials between a unit's first and last
spike. That is the main reading, T. "All trials" drops that last rule.
''')

# ---------------- behaviour
sec('behaviour-performance')
code('''
def behaviour(sessions, light=False):
    rows = []
    for s in sessions:
        g = s["good"] & (True if light else (s["stim"] == 0)) if "good" in s else np.ones(len(s["hit"]), bool)
        early = s.get("early", np.zeros(len(g), bool))
        rows.append(dict(mouse=s["mouse"], n=g.sum(), early=(g & early).sum(), hit=(g & ~early & s["hit"]).sum(),
                         err=(g & ~early & s["err"]).sum(), nolick=(g & ~early & s["nolick"]).sum()))
    return pd.DataFrame(rows)

def summary(b):
    out = {}
    for y, name in ((0, "x no-lick kept"), (1, "y no-lick out")):
        pc = lambda q: 100 * q.hit / (q.hit + q.err + (0 if y else q.nolick))
        ea = lambda q: 100 * q.early / q.n
        m = b.groupby("mouse").sum()
        for h, q in (("a mice", m), ("b sessions", b), ("c pooled", b.drop(columns="mouse").sum().to_frame().T)):
            out[(h, name)] = (pc(q).mean(), ea(q).mean())
    return out

rows = []
for name, sess in (("alm-1", crcns), ("DANDI", dandi)):
    for light in (False, True):
        for k, (p, e) in summary(behaviour(sess, light)).items():
            rows.append(dict(data=name, trials="ii all" if light else "i no light", mean=k[0], nolick=k[1], correct=p, early=e,
                             both_match=abs(p - 78.4) <= 7.84 and abs(e - 13) <= 1.3))
print("Electrophysiology mice (per cent; paper 78.4 and ~13):")
print(pd.DataFrame(rows).round(1).to_string(index=False))
b = behaviour(crcns)
m = b.groupby("mouse").sum()
m["correct"], m["early_pct"] = 100 * m.hit / (m.hit + m.err + m.nolick), 100 * m.early / m.n
print("\\nPer mouse, no light, no-lick kept:")
print(m.round(1).to_string())
im = behaviour(fov_c)
im = im.groupby("mouse").sum()
im["correct"] = 100 * im.hit / (im.hit + im.err + im.nolick)
print("\\nImaging mice (alm-2; lick early trials are not marked, so that part is untested):")
print(im.drop(columns="early").round(1).to_string())
every = np.r_[m.correct.values, im.correct.values]
print(f"\\nAll {len(every)} mice, mean per cent correct {every.mean():.1f} (s.d. across mice {every.std(ddof=1):.1f})")
''','claim:behaviour-performance')
result('behaviour-performance')

sec('units-classification')
code('''
units = [(s, u) for s in crcns for u in s["units"]]
width = np.array([alm.spike_width(u["wave"]) for _, u in units])
raw = np.array([(np.argmin(u["wave"]) + np.argmin(u["wave"]) * 0 + np.argmax(u["wave"][np.argmin(u["wave"]):]) - np.argmin(u["wave"])) / 19.53125 for _, u in units])
kind = np.array(["FS" if "FS" in u["types"] else "pyramidal" if "pyramidal" in u["types"] else "not classified" for _, u in units])
print("alm-1:", len(units), "units,", len(crcns), "sessions,", len({s["mouse"] for s, _ in units}), "mice (paper 1,408, 99, 19)")
print("DANDI:", sum(len(s["units"]) for s in dandi), "units,", len(dandi), "sessions,", len({s["mouse"] for s in dandi}), "mice")
print("Labels:", dict(collections.Counter(kind.tolist())), "(paper FS 124, pyramidal 1,245, not classified 39)")
for name, w in (("spline", width), ("sample points", raw)):
    c = np.where(w < 0.35, "under 0.35", np.where(w > 0.45, "over 0.45", "0.35 to 0.45"))
    print(f"\\nTrough to peak, {name}: range {w.min():.3f} to {w.max():.3f} ms")
    print(pd.crosstab(kind, c).reindex(columns=["under 0.35", "0.35 to 0.45", "over 0.45"]).to_string())
for k in ("FS", "not classified", "pyramidal"):
    q = width[kind == k]
    print(f"{k:15s} width min {q.min():.3f}, median {np.median(q):.3f}, max {q.max():.3f} ms")
print("\\nIntermediate units and FS units for other limits (ms):")
for lo, hi in ((0.25, 0.45), (0.28, 0.45), (0.30, 0.45), (0.35, 0.45), (0.35, 0.50), (0.35, 0.55)):
    print(f"  {lo:.2f}, {hi:.2f}: FS {(width < lo).sum()}, intermediate {((width >= lo) & (width <= hi)).sum()}, pyramidal {(width > hi).sum()}")
print("\\nPer mouse, labels:")
print(pd.crosstab(np.array([s["mouse"] for s, _ in units]), kind).T.to_string())
fig, ax = plt.subplots(figsize=(6, 2.6))
for k, c in (("pyramidal", INK), ("FS", CONTRA), ("not classified", IPSI)):
    ax.hist(width[kind == k], np.arange(0, 1.5, 0.02), color=c, histtype="step", lw=2, label=k)
for x in (0.35, 0.45):
    ax.axvline(x, color=MUTED, lw=1, ls=":")
ax.set(xlabel="trough to peak (ms); dotted, the paper's limits", ylabel="units")
ax.legend()
plt.show()
''','claim:units-classification')
result('units-classification')

sec('fig2-selective-fraction')
code('''
rows = []
for k, t in list(tab.items()) + [("DANDI, e1,t2,r1", TD)]:
    m = t.pyr
    rows.append(dict(reading=k, pyramidal=m.sum(), selective=(m & t.sel).sum(), fraction=(m & t.sel).sum() / m.sum(),
                     match=abs((m & t.sel).sum() - 912) <= 91.2 and abs((m & t.sel).sum() / m.sum() - 0.73) <= 0.073))
print("Selective putative pyramidal neurons (paper 912 of 1,245, 0.73):")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nOther thresholds, main reading:", {a: int((T.pyr & (T.p < a).any(1)).sum()) for a in (0.01, 0.02, 0.05, 0.1)})
rng = np.random.default_rng(11)
null = []
for s in crcns:
    i = np.flatnonzero(alm.analysed(s))
    z = {k: v.copy() if isinstance(v, np.ndarray) else v for k, v in alm.light(s).items()}
    z["right"][i] = s["right"][i][rng.permutation(len(i))]
    z["left"][i] = ~z["right"][i]
    null.append(z)
N = alm.tables(null, {"n": {}}, 4)["n"]
print("Trial types shuffled within session:", int((N.pyr & N.sel).sum()), f"selective, {(N.pyr & N.sel).sum() / N.pyr.sum():.3f} (chance for three tests about 0.14)")
print("\\nPer mouse, fraction selective:", {m: round((T.sel & T.pyr & (T.mouse == m)).sum() / (T.pyr & (T.mouse == m)).sum(), 2) for m in np.unique(T.mouse)})
''','claim:fig2-selective-fraction')
result('fig2-selective-fraction')

sec('fig2d-preparatory-perimovement')
code('''
def groups(t, m):
    return [int((m & q).sum()) for q in (t.prep & ~t.peri, t.prep & t.peri, ~t.prep & t.peri)]

rows = []
for k, t in list(tab.items()) + [("DANDI, e1,t2,r1", TD)]:
    a, b, c = groups(t, t.pyr)
    rows.append(dict(reading=k, prep_only=a, both=b, peri_only=c,
                     text_a=abs(a - 219) <= 21.9 and abs(c - 389) <= 38.9 and abs(b - 304) <= 30.4,
                     figure_b=abs(a - 219) <= 21.9 and abs(b - 389) <= 38.9 and abs(c - 304) <= 30.4))
print("Text (a): 219 preparatory only, 389 peri-movement only, 304 both. Fig. 2d (b): 219, 389 both, 304 peri-movement only.")
print(pd.DataFrame(rows).to_string(index=False))
print("\\nPer mouse, main reading (preparatory only, both, peri-movement only):")
print({m: groups(T, T.pyr & (T.mouse == m)) for m in np.unique(T.mouse)})
''','claim:fig2d-preparatory-perimovement')
result('fig2d-preparatory-perimovement')

sec('fig2c-selectivity-time-course')
code('''
st = alm.T0 + alm.BIN * np.arange(len(psth[0]["psth"][0]) if "psth" in psth[0] else 511)  # window starts, s from the cue
at = lambda x: int(round((x - alm.T0) / alm.BIN))
WIN = dict(before=-2.8, sample_end=-1.5, delay_start=-1.3, delay_end=-0.2)  # starts of the 200 ms windows

def time_course(x, step=1):
    t = st[::step]
    v = {k: x[int(round((a - alm.T0) / (alm.BIN * step)))] for k, a in WIN.items()}
    pk = t[np.argmax(x)] + 0.1
    ok = v["sample_end"] > v["before"] and v["delay_end"] > v["delay_start"] and 0 <= pk <= 0.5
    return v, float(np.max(x)), pk, bool(ok)

curves = {}
for name, t, q in (("alm-1", T, psth), ("DANDI", TD, psth_d)):
    ok = [i for i in range(len(q)) if t.pyr[i] and "pt" in q[i]]
    count = (np.array([q[i]["pt"] for i in ok]) < 0.05).sum(0)
    v, mx, pk, h = time_course(count, 10)
    print(f"{name}: (1) neurons selective in 200 ms windows, {len(ok)} neurons with more than 15 correct trials of each type:",
          {k: int(x) for k, x in v.items()}, f"maximum {mx:.0f} centred at {pk:.2f} s, holds {h}; {0.05 * len(ok):.0f} expected by chance")
    s2 = [i for i in range(len(q)) if t.pyr[i] and t.sel[i] and "selA" in q[i]]
    for key, lab2 in (("selA", "10 trials of each type"), ("selB", "10 trials in all")):
        X = np.array([q[i][key] for i in s2])
        res = [time_course(X[:, r].mean(0)) for r in range(X.shape[1])]
        print(f"  (2) population selectivity, {len(s2)} neurons, {lab2}, spikes/s over {len(res)} random draws:",
              {k: f"{min(z[0][k] for z in res):.2f} to {max(z[0][k] for z in res):.2f}" for k in WIN},
              f"maximum {min(z[1] for z in res):.2f} to {max(z[1] for z in res):.2f} at {min(z[2] for z in res):.2f} to {max(z[2] for z in res):.2f} s, holds in {sum(z[3] for z in res)} of {len(res)}")
        curves[name, key] = X
    curves[name, "count"] = count
mice = np.array([T.mouse[i] for i in range(len(psth)) if T.pyr[i] and T.sel[i] and "selA" in psth[i]])
print("\\nPer mouse, population selectivity (spikes/s, mean over draws) before the sample, end of sample, start and end of delay, maximum after the cue:")
for m in np.unique(mice):
    x = curves["alm-1", "selA"][mice == m].mean((0, 1))
    print(" ", m, (mice == m).sum(), "neurons", [round(float(x[at(a)]), 2) for a in WIN.values()], round(float(x[at(0):at(1.3)].max()), 2))
fig, ax = plt.subplots(1, 2, figsize=(9, 2.8))
ax[0].bar(st[::10] + 0.1, curves["alm-1", "count"], 0.08, color=CONTRA)
ax[0].set(xlabel="window centre, s from the go cue", ylabel="selective neurons")
x = curves["alm-1", "selA"].mean(1)
ax[1].plot(st + 0.1, x.mean(0), color=INK)
se = x.std(0, ddof=1) / np.sqrt(len(x))
ax[1].fill_between(st + 0.1, x.mean(0) - se, x.mean(0) + se, color=INK, alpha=0.2, lw=0)
ax[1].set(xlabel="window centre, s from the go cue", ylabel="selectivity (spikes/s), mean and s.e.m.")
for a in ax:
    for z in (-2.6, -1.3, 0):
        a.axvline(z, color=MUTED, lw=1, ls=":")
plt.tight_layout()
plt.show()
''','claim:fig2c-selectivity-time-course')
result('fig2c-selectivity-time-course')

sec('fig2c-population-dynamics')
code('''
def dynamics(q, mask, join, var, bin_at):
    X = np.array([q[i]["psth"] for i in np.flatnonzero(mask) if "psth" in q[i]])[:, :, at(-3.3):at(1.6) + 1]
    if not join:
        X = X[:, :1] - X[:, 1:]
    X = X - X.mean(2, keepdims=True)
    v = X.var(2, keepdims=True)
    Y = (X / np.where(v > 1e-9, v if var else np.sqrt(v), 1)).reshape(-1, X.shape[2])
    Y = Y[v.reshape(-1) > 1e-9]  # a flat response has no variance to divide by
    t = st[at(-3.3):at(1.6) + 1] + {"p": 0, "q": 0.1, "r": 0.2}[bin_at]
    ref = Y[:, np.abs(t).argmin()]
    r = np.array([np.corrcoef(Y[:, i], ref)[0, 1] for i in range(Y.shape[1])])
    m = lambda a, b: r[(t >= a) & (t < b)].mean()
    return (m(-2.6, -1.3), m(-1.3, -0.65), m(-0.65, 0)), t, r

rows = []
for name, t, q in (("alm-1", T, psth), ("DANDI", TD, psth_d)):
    for (n, mask), j, v, b in itertools.product((("a selective", t.pyr & t.sel), ("b all pyramidal", t.pyr)), (True, False), (True, False), "pqr"):
        (a1, a2, a3), _, _ = dynamics(q, mask, j, v, b)
        rows.append(dict(data=name, neurons=n, vector="c joined" if j else "d difference", scale="v variance" if v else "s s.d.", bin=b,
                         sample=a1, delay_1st=a2, delay_2nd=a3, holds=a1 < 0.5 and a2 < 0.5 and a3 > max(a1, a2)))
rows = pd.DataFrame(rows)
print("Correlation of the population response with that at the cue (paper's curve about -0.1, 0.1, 0.4):")
print(rows[rows.data == "alm-1"].round(2).to_string(index=False))
print("Holds in", rows.groupby("data").holds.sum().to_dict(), "of 24 readings each")
for key in ("selA", "selB"):
    x = curves["alm-1", key].mean(0)[:, at(-1.5):at(-0.2) + 1]
    print(f"Population selectivity from the end of the sample to the cue, smallest value over draws ({key}): {x.min():.2f} spikes/s")
print("\\nPer mouse with 40 or more selective neurons, reading a,c,v,q (sample, delay first and second half):")
for m in np.unique(T.mouse):
    k = T.pyr & T.sel & (T.mouse == m)
    if k.sum() >= 40:
        print(" ", m, int(k.sum()), np.round(dynamics(psth, k, True, True, "q")[0], 2))
_, t, r = dynamics(psth, T.pyr & T.sel, True, True, "q")
_, t2, r2 = dynamics(psth, T.pyr & T.sel, True, False, "q")
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.plot(t, r, color=CONTRA, label="divided by the variance")
ax.plot(t2, r2, color=IPSI, label="divided by the s.d.")
for z in (-2.6, -1.3, 0):
    ax.axvline(z, color=MUTED, lw=1, ls=":")
ax.set(xlabel="window centre, s from the go cue", ylabel="correlation with the cue")
ax.legend()
plt.show()
''','claim:fig2c-population-dynamics')
result('fig2c-population-dynamics')

sec('ed2c-error-trials-predict-choice')
code('''
def errors(t, m, clip=None):
    f = (lambda x: x) if clip is None else (lambda x: np.clip(x, -clip, clip))
    r = [stats.pearsonr(f(t.d[m, i]), f(t.e[m, i])) for i in range(3)]
    return [x[0] for x in r], [x[1] for x in r], [float((t.d[m, i] * t.e[m, i] < 0).mean()) for i in range(3)]

target, tol = np.array([-0.12, -0.47, -0.43]), np.array([0.08, 0.065, 0.07])
rows = []
for name, t in (("alm-1", T), ("DANDI", TD)):
    S = t.pyr & t.sel
    rules = {"a 1 error": (t.neR >= 1) & (t.neL >= 1), "b 5 errors": (t.neR >= 5) & (t.neL >= 5), "c 10 errors": (t.neR >= 10) & (t.neL >= 10),
             "script (>10 correct, >5 error)": (t.nR > 10) & (t.nL > 10) & (t.neR > 5) & (t.neL > 5)}
    for k, q in rules.items():
        for clip in (None, 15):
            r, p, o = errors(t, S & q, clip)
            rows.append(dict(data=name, rule=k, limit=clip or "none", n=int((S & q).sum()), r_sample=r[0], r_delay=r[1], r_response=r[2], p_sample=f"{p[0]:.1e}", p_delay=f"{p[1]:.1e}",
                             p_response=f"{p[2]:.1e}", opposite_sample=o[0], opposite_delay=o[1], opposite_response=o[2],
                             holds=max(p) < 0.05 and max(r) < 0 and bool((np.abs(np.array(r) - target) <= tol).all()) and min(o[1:]) > 0.5))
print("Paper: r = -0.12, -0.47, -0.43.")
print(pd.DataFrame(rows).round(3).to_string(index=False))
m = T.pyr & T.sel & (T.neR >= 5) & (T.neL >= 5)
print("\\nPer mouse, reading b (neurons, r in sample, delay, response; mice with 10 or more neurons):")
for k in np.unique(T.mouse[m]):
    z = m & (T.mouse == k)
    if z.sum() >= 10:
        print(" ", k, int(z.sum()), np.round(errors(T, z)[0], 2))
fig, ax = plt.subplots(1, 3, figsize=(9, 3))
for i, a in enumerate(ax):
    a.plot(T.d[m, i], T.e[m, i], ".", ms=5, color=CONTRA, alpha=0.5)
    a.set(xlim=(-15, 15), ylim=(-15, 15), xlabel="correct trials, right - left (spikes/s)", title=("sample", "delay", "response")[i])
    print(("sample", "delay", "response")[i], "points outside the axes:", int(((np.abs(T.d[m, i]) > 15) | (np.abs(T.e[m, i]) > 15)).sum()))
ax[0].set_ylabel("error trials, right - left")
plt.tight_layout()
plt.show()
''','claim:ed2c-error-trials-predict-choice')
result('ed2c-error-trials-predict-choice')

sec('fig2e-equal-contra-ipsi')
code('''
rng = np.random.default_rng(21)
rows = []
for k, t in list(tab.items()) + [("DANDI, e1,t2,r1", TD)]:
    a, b = int((t.pyr & t.contra).sum()), int((t.pyr & t.ipsi).sum())
    rows.append(dict(reading=k, contra=a, ipsi=b, bootstrap_p=alm.boot_p(a, b, rng), binomial_two_sided=stats.binomtest(a, a + b).pvalue,
                     counts_match=abs(a - 427) <= 42.7 and abs(b - 485) <= 48.5))
print("Paper 427 contra-preferring, 485 ipsi-preferring. Bootstrap P: fraction of resamples with more ipsi than contra.")
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\\nPer mouse, contra and ipsi:", {m: (int((T.pyr & T.contra & (T.mouse == m)).sum()), int((T.pyr & T.ipsi & (T.mouse == m)).sum())) for m in np.unique(T.mouse)})
''','claim:fig2e-equal-contra-ipsi')
result('fig2e-equal-contra-ipsi')

sec('ed1-no-population-contra-bias')
code('''
rows = []
for name, t in (("alm-1", T), ("alm-1, e2,t1,r2", tab["e2,t1,r2"]), ("alm-1, all trials", tab["e1,t2,r1,all trials"]), ("DANDI", TD)):
    for (n, m), (w, c) in itertools.product((("a selective", t.pyr & t.sel), ("b all pyramidal", t.pyr)),
                                            (("i three epochs", 3), ("ii 570 ms to cue", 7), ("ii 570 ms to response end", 8))):
        x = t.d[m, c]
        x = x[np.isfinite(x)]
        rows.append(dict(data=name, neurons=n, window=w, n=len(x), mean_diff=x.mean(), sem=x.std(ddof=1) / np.sqrt(len(x)), median_diff=np.median(x), P=stats.ttest_1samp(x, 0).pvalue))
print("Lick right minus lick left (spikes/s), two-tailed t-test against 0 (paper P = 0.13):")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nPer mouse, mean difference over the three epochs, selective neurons:", {m: round(float(T.d[T.pyr & T.sel & (T.mouse == m), 3].mean()), 2) for m in np.unique(T.mouse)})
''','claim:ed1-no-population-contra-bias')
result('ed1-no-population-contra-bias')

sec('contra-ipsi-selectivity-forms')
code('''
rows = []
for name, t in (("alm-1", T), ("DANDI", TD)):
    S = t.pyr & t.sel
    x = t.d[S, 3]
    for lab2, q in (("a top quarter", 0.25), ("b top tenth", 0.1), ("top 5%", 0.05), ("top half", 0.5)):
        big = np.abs(x) >= np.quantile(np.abs(x), 1 - q)
        k, n = int((x[big] > 0).sum()), int(big.sum())
        rows.append(dict(data=name, large=lab2, neurons=n, contra=k, fraction=k / n, binomial_P=stats.binomtest(k, n).pvalue))
print("Contra-preferring among neurons with large differences (contra-preferring are", f"{(T.pyr & T.contra).sum() / (T.pyr & T.sel).sum():.3f}", "of all selective ones):")
print(pd.DataFrame(rows).round(3).to_string(index=False))

rows = []
for name, t in (("alm-1", T), ("DANDI", TD)):
    c, i = t.pyr & t.contra, t.pyr & t.ipsi
    for lab2, b in (("0.5 s before the sample", 4), ("0.4 s", 5), ("all time before", 6)):
        base = (t.R[:, b] * t.nR + t.L[:, b] * t.nL) / (t.nR + t.nL)
        for how, br, bl in (("both trial types", base, base), ("same trial type", t.R[:, b], t.L[:, b])):
            u, v = t.R[i, 3] < br[i], t.L[c, 3] < bl[c]
            rows.append(dict(data=name, baseline=lab2, from_=how, ipsi_suppressed=u.mean(), contra_suppressed=v.mean(),
                             fisher_P=stats.fisher_exact([[u.sum(), (~u).sum()], [v.sum(), (~v).sum()]])[1]))
print("\\nFraction with a rate below baseline on the non-preferred trials:")
print(pd.DataFrame(rows).round(4).to_string(index=False))
S = T.pyr & T.sel
print("\\nPer mouse (large group a: contra of all; suppressed ipsi, contra; 0.5 s baseline, both types):")
base = (T.R[:, 4] * T.nR + T.L[:, 4] * T.nL) / (T.nR + T.nL)
cut = np.quantile(np.abs(T.d[S, 3]), 0.75)
for m in np.unique(T.mouse):
    z = S & (T.mouse == m)
    g = z & (np.abs(T.d[:, 3]) >= cut)
    print(" ", m, f"{int((g & T.contra).sum())} of {int(g.sum())};", round(float((T.R[z & T.ipsi, 3] < base[z & T.ipsi]).mean()), 2), round(float((T.L[z & T.contra, 3] < base[z & T.contra]).mean()), 2))
''','claim:contra-ipsi-selectivity-forms')
result('contra-ipsi-selectivity-forms')

sec('ed1-fast-spiking-properties')
code('''
rows = []
for name, t in (("alm-1", T), ("DANDI", TD)):
    pooled = lambda b: (t.R[:, b] * t.nR + t.L[:, b] * t.nL) / (t.nR + t.nL)
    q = {"baseline a, 0.4 s (Hz)": pooled(5), "baseline b, all time before (Hz)": pooled(6),
         "selectivity i, |R-L|/(R+L)": np.abs(t.d[:, 3]) / (t.R[:, 3] + t.L[:, 3]), "selectivity ii, |R-L| (Hz)": np.abs(t.d[:, 3])}
    for k, x in q.items():
        a, b = x[t.fs & np.isfinite(x)], x[t.pyr & np.isfinite(x)]
        rows.append(dict(data=name, measure=k, n_fs=len(a), n_pyr=len(b), fs_mean=a.mean(), pyr_mean=b.mean(), fs_median=np.median(a), pyr_median=np.median(b), ranksum_P=stats.mannwhitneyu(a, b).pvalue))
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("Selective in any epoch: FS", int((T.fs & T.sel).sum()), "of", int(T.fs.sum()), f"({(T.fs & T.sel).sum() / T.fs.sum():.2f}), pyramidal {(T.pyr & T.sel).sum() / T.pyr.sum():.2f} (Extended Data Fig. 1c prints 99 FS)")
# A ratio of small counts is noisy, so neurons with few spikes look more selective. Same rates, trial types shuffled:
for lab2, m in (("FS", T.fs), ("pyramidal", T.pyr)):
    x = np.abs(N.d[:, 3]) / (N.R[:, 3] + N.L[:, 3])
    print(f"index i with trial types shuffled, {lab2}: mean {np.nanmean(x[m]):.3f}, median {np.nanmedian(x[m]):.3f}")
idx = np.abs(T.d[:, 3]) / (T.R[:, 3] + T.L[:, 3])
rate = (T.R[:, 3] + T.L[:, 3]) / 2
for lo, hi in ((1, 3), (3, 10), (10, 100)):
    z = (rate >= lo) & (rate < hi)
    print(f"index i among neurons firing {lo} to {hi} Hz: FS {np.nanmedian(idx[z & T.fs]):.3f} (n {int((z & T.fs).sum())}), pyramidal {np.nanmedian(idx[z & T.pyr]):.3f} (n {int((z & T.pyr).sum())})")
print("Per mouse with 5 or more FS, baseline a FS and pyramidal, index i FS and pyramidal (medians):")
b5 = (T.R[:, 5] * T.nR + T.L[:, 5] * T.nL) / (T.nR + T.nL)
for m in np.unique(T.mouse):
    z = T.mouse == m
    if (z & T.fs).sum() >= 5:
        print(" ", m, [round(float(np.nanmedian(v[z & k])), 2) for v in (b5, idx) for k in (T.fs, T.pyr)])
''','claim:ed1-fast-spiking-properties')
result('ed1-fast-spiking-properties')

sec('tagging-counts')
code('''
for name, sess in (("alm-1", crcns), ("DANDI", dandi)):
    n = collections.Counter(k for s in sess for u in s["units"] for k in ("PT", "IT") if k in u["types"])
    print(name, "labelled PT", n["PT"], "and IT", n["IT"], "(paper: passed 45 and 27)")
print("All labels in alm-1:", sorted({x for s in crcns for u in s["units"] for x in u["types"]}))
print("DANDI values of `quality`:", dict(collections.Counter(str(u["quality"]) for s in dandi for u in s["units"])))
print("No label for activated neurons that failed the collision test (paper 22 and 106) or could not be tested (6 and 1).")
print("Per mouse:", {m: (int((T.pt & (T.mouse == m)).sum()), int((T.it & (T.mouse == m)).sum())) for m in np.unique(T.mouse) if ((T.pt | T.it) & (T.mouse == m)).any()}, "(PT, IT)")
''','claim:tagging-counts')
result('tagging-counts')

sec('antidromic-latencies')
code('''
tagged = []
for s in crcns:
    for j, u in enumerate(s["units"]):
        k = "PT" if "PT" in u["types"] else "IT" if "IT" in u["types"] else None
        if k:
            a, b = alm.pulse_times(s, k, mat_light if s["name"] in mat_light else None)
            tagged.append(dict(mouse=s["mouse"], session=s["name"], unit=j, kind=k, t=np.sort(u["t"]), first=np.sort(a), second=np.sort(b)))
print("Tagged neurons with pulses:", dict(collections.Counter(x["kind"] for x in tagged if len(x["first"]))), "; first pulses per neuron, median", int(np.median([len(x["first"]) for x in tagged])),
      ", range", min(len(x["first"]) for x in tagged), "to", max(len(x["first"]) for x in tagged))

def latency(pulses, spikes, drop, half=0.001):
    out = {"PT": [], "IT": []}
    for x in tagged:
        v = [alm.antidromic(x["t"], x["first"], spikes, half, drop)]
        if pulses == "b":
            v.append(alm.antidromic(x["t"], x["second"], spikes, half, drop))
        v = np.concatenate(v)
        v = v[np.isfinite(v)]
        out[x["kind"]].append((v.mean() if len(v) else np.nan, v.std(ddof=1) if len(v) > 1 else np.nan, len(v)))
    return {k: np.array(v) for k, v in out.items()}

rows, main = [], None
for pulses, spikes, drop, half in ([(p, s, d, 0.001) for p, s, d in itertools.product("ab", ("i", "ii", "iii"), (True, False)) if not (p == "b" and s == "ii")]
                                   + [("a", "iii", True, h) for h in (0.0005, 0.00075, 0.0015, 0.002)]):
    q = latency(pulses, spikes, drop, half)
    if (pulses, spikes, drop, half) == ("a", "iii", True, 0.001):
        main = q
    v = [np.nanmean(q[k][:, i]) for i in (0, 1) for k in ("PT", "IT")]
    rows.append(dict(pulses=pulses, spikes=spikes, collisions="out" if drop else "kept", peak_half_width_ms=half * 1e3 if spikes == "iii" else "", PT_latency=v[0], IT_latency=v[1], PT_jitter=v[2], IT_jitter=v[3],
                     latencies_match=abs(v[0] - 2.7) <= 0.27 and abs(v[1] - 4.6) <= 0.46, jitters_match=abs(v[2] - 0.1) <= 0.05 and abs(v[3] - 0.2) <= 0.05))
print("Mean over neurons, ms (paper PT 2.7 and IT 4.6, jitter 0.1 and 0.2):")
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("\\nReading a, iii, collisions out:")
for k in ("PT", "IT"):
    q = main[k]
    print(f"  {k}: latency {q[:, 0].min():.2f} to {q[:, 0].max():.2f}, median {np.median(q[:, 0]):.2f}; jitter median {np.nanmedian(q[:, 1]):.2f}; spikes per neuron {int(q[:, 2].min())} to {int(q[:, 2].max())}")
print("  PT against IT latency, rank sum P =", f"{stats.mannwhitneyu(main['PT'][:, 0], main['IT'][:, 0]).pvalue:.1e}")
mk = {k: np.array([x["mouse"] for x in tagged if x["kind"] == k]) for k in ("PT", "IT")}
print("  per mouse, mean latency:", {k: {m: round(float(main[k][mk[k] == m, 0].mean()), 2) for m in np.unique(mk[k])} for k in main})
rng = np.random.default_rng(31)  # null: the same peak finder on pulse times moved by 100 to 400 ms
h0 = [alm.evoked_peak(x["t"], x["first"] + rng.uniform(0.1, 0.4, len(x["first"])))[2] / len(x["first"]) for x in tagged]
h1 = [alm.evoked_peak(x["t"], x["first"])[2] / len(x["first"]) for x in tagged]
print(f"  highest 0.25 ms bin, spikes per pulse: {np.median(h1):.3f} (median), with pulse times moved {np.median(h0):.3f}; higher in {sum(a > b for a, b in zip(h1, h0))} of {len(h1)} neurons")
fig, ax = plt.subplots(figsize=(4.5, 3))
for k, c in (("PT", CONTRA), ("IT", IPSI)):
    ax.plot(main[k][:, 0], main[k][:, 1], "o", ms=6, color=c, mec="white", label=k)
ax.set(xlabel="antidromic latency (ms)", ylabel="jitter, s.d. (ms)")
ax.legend()
plt.show()
''','claim:antidromic-latencies')
result('antidromic-latencies')

sec('ed5g-it-second-pulse-jitter')
code('''
rows, detail = [], None
for spikes, half, least in [(s, 0.001, n) for s in ("i", "iii") for n in (2, 10, 20)] + [("iii", h, 10) for h in (0.0005, 0.0015, 0.002)]:
    a, b, who = [], [], []
    for x in tagged:
        if x["kind"] == "IT":
            v = [alm.antidromic(x["t"], x[k], spikes, half) for k in ("first", "second")]
            v = [q[np.isfinite(q)] for q in v]
            if min(len(q) for q in v) >= least:
                a.append(v[0].std(ddof=1)); b.append(v[1].std(ddof=1)); who.append(x["mouse"])
    a, b = np.array(a), np.array(b)
    rows.append(dict(spikes=spikes, half_width_ms=half * 1e3 if spikes == "iii" else "", least_spikes=least, neurons=len(a), first=a.mean(), second=b.mean(), first_median=np.median(a), second_median=np.median(b),
                     lower_after_second=int((b < a).sum()), wilcoxon_P=stats.wilcoxon(a, b).pvalue, mean_lower=b.mean() < a.mean(), most_lower=(b < a).mean() > 0.5))
    if (spikes, half, least) == ("iii", 0.001, 2):
        detail = pd.DataFrame(dict(mouse=who, first=a, second=b))
print("Jitter (ms) of the 27 IT neurons after the first and the second pulse; neurons need least_spikes evoked spikes after each:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nPer mouse, reading iii, 2 spikes or more:")
print(detail.assign(lower=detail.second < detail["first"]).groupby("mouse").agg(neurons=("first", "size"), first=("first", "mean"), second=("second", "mean"), lower=("lower", "sum")).round(3).to_string())
''','claim:ed5g-it-second-pulse-jitter')
result('ed5g-it-second-pulse-jitter')

sec('fig3e-pt-it-both-activity-types')
code('''
rows = []
for k, t in list(tab.items()) + [("DANDI, e1,t2,r1", TD)]:
    p, i = groups(t, t.pt), groups(t, t.it)
    rows.append(dict(reading=k, PT_prep=p[0], PT_both=p[1], PT_peri=p[2], IT_prep=i[0], IT_both=i[1], IT_peri=i[2]))
print("Preparatory only, both, peri-movement only (bars of Fig. 3e, i fit PT 7, 16, 15 and IT 5, 13, 5):")
print(pd.DataFrame(rows).to_string(index=False))
for k, m, bars in (("PT", T.pt, (0.18, 0.42, 0.39)), ("IT", T.it, (0.22, 0.57, 0.22))):
    g = np.array(groups(T, m))
    print(k, "fractions", (g / g.sum()).round(2), "paper's bars", bars)
print("Neurons with preparatory and with peri-movement selectivity: PT", int((T.pt & T.prep).sum()), int((T.pt & T.peri).sum()), "; IT", int((T.it & T.prep).sum()), int((T.it & T.peri).sum()))
print("With trial types shuffled: PT", int((N.pt & N.prep).sum()), int((N.pt & N.peri).sum()), "; IT", int((N.it & N.prep).sum()), int((N.it & N.peri).sum()))
print("Per mouse (preparatory only, both, peri only): PT", {m: groups(T, T.pt & (T.mouse == m)) for m in np.unique(T.mouse[T.pt])}, "; IT", {m: groups(T, T.it & (T.mouse == m)) for m in np.unique(T.mouse[T.it])})
''','claim:fig3e-pt-it-both-activity-types')
result('fig3e-pt-it-both-activity-types')

sec('fig3f-pt-contra-preferring')
code('''
rng = np.random.default_rng(41)
rows = []
for k, t in list(tab.items()) + [("DANDI, e1,t2,r1", TD)]:
    r = dict(reading=k)
    for n, m in (("PT", t.pt), ("IT", t.it)):
        a, b = int((m & t.contra).sum()), int((m & t.ipsi).sum())
        r.update({n: f"{a} of {a + b}", n + "_frac": a / (a + b), n + "_P": alm.boot_p(a, b, rng)})
    rows.append(dict(r, holds=r["PT_P"] < 0.05 and r["IT_P"] >= 0.05))
print("Contra-preferring among selective neurons, bootstrap P (paper PT 24 of 38, P < 0.05; IT 10 of 23, P = 0.74):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
for n, m in (("PT", T.pt), ("IT", T.it)):
    a, b = int((m & (T.d[:, 3] > 0)).sum()), int((m & (T.d[:, 3] < 0)).sum())
    c = int((m & T.contra).sum())
    print(f"All {n} neurons: {a} contra, {b} ipsi, bootstrap P = {alm.boot_p(a, b, rng):.4f}; selective only, two-sided binomial P = {stats.binomtest(c, int((m & T.sel).sum())).pvalue:.3f}")
    print("  per mouse (contra, ipsi), selective:", {q: (int((m & T.contra & (T.mouse == q)).sum()), int((m & T.ipsi & (T.mouse == q)).sum())) for q in np.unique(T.mouse[m & T.sel])})
''','claim:fig3f-pt-contra-preferring')
result('fig3f-pt-contra-preferring')

sec('fig3f-pt-contra-selectivity')
code('''
def contra(t, m, c):
    x = t.d[m, c]
    k = np.isfinite(x)
    mean = lambda col: (t.R[m, col] + t.L[m, col])[k].mean() / 2
    return stats.ttest_1samp(x[k], 0).pvalue, [100 * x[k].mean() / mean(col) for col in (c, 3, 4)], x[k].mean(), int(k.sum())

rows = []
for name, t in [(k, v) for k, v in tab.items() if "Welch" not in k] + [("DANDI, e1,t2,r1", TD)]:
    for (n, sel), (w, c) in itertools.product((("a", t.sel), ("b", np.ones(len(t.sel), bool))), (("i", 7), ("ii", 8))):
        z = {k: contra(t, m, c) for k, m in (("PT", t.pt & sel), ("IT", t.it & sel), ("all", t.pyr & t.sel))}
        r = dict(reading=name, neurons=n, window=w)
        for k in z:
            r[k + "_P"] = z[k][0]
            r[k + "_xyz"] = "/".join(f"{v:.0f}" for v in z[k][1])
        rows.append(dict(r, tests=z["PT"][0] < 0.05 and z["PT"][2] > 0 and z["IT"][0] >= 0.05 and z["all"][0] >= 0.05))
rows = pd.DataFrame(rows)
print("P (t-test against 0) and modulation in per cent for denominators x window / y trial epochs / z before the sample.")
print("Paper: PT 34%, P < 0.05; IT -19%, P = 0.40; all task-selective 8%, P = 0.13.")
print(rows.round(3).to_string(index=False))
print("Combinations where the three tests come out as in the paper:", int(rows.tests.sum()), "of", len(rows), "; range of the all task-selective P in window i:",
      rows[rows.window == "i"].all_P.min().round(3), "to", rows[rows.window == "i"].all_P.max().round(3), "; of the PT P in window ii:", rows[rows.window == "ii"].PT_P.min().round(3), "to", rows[rows.window == "ii"].PT_P.max().round(3))

ps = np.array([q["psth"] if "psth" in q else np.full((2, len(st)), np.nan) for q in psth])
D = ps[:, 0] - ps[:, 1]
print("\\nOnset, first window from which PT contra-selectivity stays above 0 (P < 0.05) until the cue, and the same allowing gaps of up to 50 ms (a variant):")
for n, m in (("a selective PT", T.pt & T.sel), ("b all PT", T.pt)):
    x = D[m]
    good = (stats.ttest_1samp(x, 0, axis=0).pvalue < 0.05) & (x.mean(0) > 0)
    for lab2, o in (("p start", 0), ("q centre", 0.1), ("r end", 0.2)):
        t = st + o
        last = np.flatnonzero(t <= 1e-9)[-1]
        strict, loose, gap, j = None, None, 0, last
        while j >= 0 and good[j]:
            strict, j = t[j], j - 1
        for j in range(last, -1, -1):
            gap = 0 if good[j] else gap + 1
            if gap > 5:
                break
            if good[j]:
                loose = t[j]
        f = lambda v: "none" if v is None else f"{-1000 * v:.0f} ms"
        print(f"  {n}, {lab2}: {f(strict)} before the cue; with gaps allowed {f(loose)} (paper 570)")

print("\\nVariant, end of the window moved past the cue (start -0.57 s, from the 10 ms bins): P for PT, IT, all task-selective")
for e in (0, 0.1, 0.2, 0.3, 0.5):
    k = [at(-0.57) + 20 * j for j in range(int(round((e + 0.57) / 0.2)))]
    v = D[:, k].mean(1)
    print(f"  about {e:.1f} s:", [round(stats.ttest_1samp(v[m & np.isfinite(v)], 0).pvalue, 3) for m in (T.pt & T.sel, T.it & T.sel, T.pyr & T.sel)])
print("\\nPer mouse, mean difference in window i (spikes/s), selective PT:", {m: (int((T.pt & T.sel & (T.mouse == m)).sum()), round(float(T.d[T.pt & T.sel & (T.mouse == m), 7].mean()), 2)) for m in np.unique(T.mouse[T.pt & T.sel])})
print("selective IT:", {m: (int((T.it & T.sel & (T.mouse == m)).sum()), round(float(T.d[T.it & T.sel & (T.mouse == m), 7].mean()), 2)) for m in np.unique(T.mouse[T.it & T.sel])})
fig, ax = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
for a, (n, m) in zip(ax, (("PT", T.pt & T.sel), ("IT", T.it & T.sel), ("all task-selective", T.pyr & T.sel))):
    x = D[m][np.isfinite(D[m]).all(1)]
    se = x.std(0, ddof=1) / np.sqrt(len(x))
    a.plot(st + 0.1, x.mean(0), color=INK)
    a.fill_between(st + 0.1, x.mean(0) - se, x.mean(0) + se, color=INK, alpha=0.2, lw=0)
    a.axhline(0, color=MUTED, lw=1)
    for z in (-2.6, -1.3, 0):
        a.axvline(z, color=MUTED, lw=1, ls=":")
    a.set(title=f"{n} (n = {len(x)})", xlabel="window centre, s from the cue")
ax[0].set_ylabel("contra - ipsi (spikes/s)")
plt.tight_layout()
plt.show()
''','claim:fig3f-pt-contra-selectivity')
result('fig3f-pt-contra-selectivity')

sec('reaction-time')
code('''
L = {"a": collections.defaultdict(list), "b": collections.defaultdict(list)}
lost = 0
for s in crcns:
    g = s["good"] & ~s["early"] & (s["stim"] == 0)
    ok = np.isfinite(s["lick"]).all(1)
    lost += int((g & s["hit"] & ~ok).sum())
    L["a"][s["mouse"]].append(s["lick"][g & s["hit"] & ok])
    L["b"][s["mouse"]].append(s["lick"][g & ~s["nolick"] & ok])
L = {k: {m: np.concatenate(v) for m, v in q.items()} for k, q in L.items()}
print("Correct trials with a photodiode trace around the cue:", sum(len(v) for v in L["a"].values()), "in", len(L["a"]), "mice; without:", lost)

def over_mice(v):
    return f"{np.mean(v):.0f} +/- {np.std(v, ddof=1):.0f}", abs(np.mean(v) - 61.1) <= 10.5

rows, per = [], {}
for trials, hold, k in itertools.product("ab", (1, 5), (2, 3, 4, 5, 6, 8, 10, 15, 20)):
    f = {m: alm.movement_time(x, k, hold) for m, x in L[trials].items()}
    n = [alm.movement_time(x[:, :1000], k, hold, start=800, base=(300, 800)) for x in L[trials].values()]
    mean, median = over_mice([np.nanmean(v) for v in f.values()]), over_mice([np.nanmedian(v) for v in f.values()])
    per[trials, hold, k] = f
    rows.append(dict(trials=trials, z_sd=k, hold_ms=hold, i_mean=mean[0], i_match=mean[1], ii_median=median[0], ii_match=median[1],
                     found=np.mean([np.isfinite(v).mean() for v in f.values()]), false_60ms=np.mean([(v < 60).mean() for v in n])))
print("Reading z: first time the trace leaves its range before the cue by z_sd s.d. (and stays out for hold_ms). ms, mean +/- s.d. over mice (paper 61.1 +/- 10.5).")
print("found: trials with a crossing within 1 s. false_60ms: trials with a crossing in the 60 ms that start 200 ms before the cue.")
print(pd.DataFrame(rows).round(3).to_string(index=False))
rows = []
for lev in (0.05, 0.1, 0.2, 0.3, 0.5):
    out = {}
    for m, x in L["a"].items():
        lo, hi = np.median(x[:, 500:1000]), np.percentile(x[:, 1000:], 99)
        c = x[:, 1000:] - lo > lev * (hi - lo)
        out[m] = np.where(c.any(1), c.argmax(1), np.nan)
    mean, median = over_mice([np.nanmean(v) for v in out.values()]), over_mice([np.nanmedian(v) for v in out.values()])
    rows.append(dict(level=lev, i_mean=mean[0], i_match=mean[1], ii_median=median[0], ii_match=median[1]))
print("\\nReading k: a fixed level per mouse, as a fraction of its range from the median before the cue to the 99th percentile after it (trials a):")
print(pd.DataFrame(rows).to_string(index=False))
print("\\nPer mouse, median (ms), trials a, held 5 ms, at 3, 5, 8 s.d.:")
print({m: [int(np.nanmedian(per["a", 5, k][m])) for k in (3, 5, 8)] for m in L["a"]})
''','claim:reaction-time')
result('reaction-time')

# ---------------- imaging
md('''
## Imaging

The settings of the authors' script (`fcn_analyzeROI.m`, a file of alm-2) are one combination of choices the
Methods leave open: correct trials, the 91 frames centred on the cue frame, F0 from the first six of
them, the Kruskal-Wallis test over the first 18 bins of five frames, and selectivity from the mean over
frames 7 to 90 (reading a). It is run beside every combination the claims file names. The claims share one table.
''')
code('''
with ProcessPoolExecutor(4) as ex:
    res_c = list(ex.map(alm.imaging_readings, fov_c))
    res_d = list(ex.map(alm.imaging_readings, fov_d))

class Cells:
    def __init__(self, fovs, res):
        cat = lambda f: np.concatenate([f(x) for x in fovs])
        self.inc = cat(lambda f: f["mf"] / f["mn"] > 1.05)
        self.ct = np.array([{"p": "PT", "i": "IT"}.get(x, str(x)) for x in cat(lambda f: f["ct"])])
        self.depth = cat(lambda f: np.full(len(f["ct"]), f["depth"]))
        self.mouse = cat(lambda f: np.full(len(f["ct"]), f["mouse"]))
        self.fov = np.concatenate([np.full(len(f["ct"]), i) for i, f in enumerate(fovs)])
        self.xy = cat(lambda f: f["xy"])
        self.r = {k: {m: np.concatenate([x[k][m] for x in res]) for m in res[0][k]} for k in res[0]}
        self.L5 = self.inc & (self.depth >= 450) & (self.depth <= 700)

    def pick(self, k, sel="a", pref="a", alpha=0.01):
        q = self.r[k]
        task = (q["task"] < alpha) & self.inc
        s = task & (q["sel_" + sel] < 0.05)
        return task, s, s & (q["d_" + pref] > 0)

IC, ID = Cells(fov_c, res_c), Cells(fov_d, res_d)
near = lambda x, v, tol: abs(x - v) <= tol
rows = []
for data, I in (("alm-2", IC), ("DANDI", ID)):
    for k in I.r:
        for a, b in ([("a", "a")] if k == "script" else itertools.product("ab", "ab")):
            t, s, c = I.pick(k, a, b)
            P, Q = I.L5 & (I.ct == "PT"), I.L5 & (I.ct == "IT")
            n = I.inc.sum()
            both = sum(int((c & (I.fov == i)).any() and (s & ~c & (I.fov == i)).any()) for i in range(59))
            v = dict(data=data, reading=k, sel=a, pref=b, task=t.sum(), f_task=t.sum() / n, selective=s.sum(), f_sel=s.sum() / t.sum(), contra=c.sum(), f_contra=c.sum() / s.sum(),
                     fields_both=both, PT_sel=(P & s).sum(), PT_contra=(P & c).sum(), IT_sel=(Q & s).sum(), IT_contra=(Q & c).sum())
            v["m_task"] = near(v["task"], 2740, 274) and near(v["f_task"], 0.58, 0.058)
            v["m_sel"] = near(v["selective"], 1575, 157.5) and near(v["f_sel"], 0.57, 0.057)
            v["m_contra"] = near(v["contra"], 971, 97.1) and near(v["f_contra"], 0.61, 0.061)
            v["m_L5"] = near(v["PT_sel"], 182, 18.2) and near(v["IT_sel"], 174, 17.4)
            rows.append(v)
img = pd.DataFrame(rows)
print("Readings: trials, response epoch, task bins, F0 (as named in the claims file); sel and pref, how selectivity and preference are measured; m_ columns, within tolerance.")
print(img[img.data == "alm-2"].drop(columns="data").round(3).to_string(index=False))
same = (img[img.data == "alm-2"][["task", "selective", "contra"]].values == img[img.data == "DANDI"][["task", "selective", "contra"]].values).all(1)
print("\\nDANDI gives the same three counts in", int(same.sum()), "of", len(same), "rows; script row of DANDI:", img[(img.data == "DANDI") & (img.reading == "script")][["task", "selective", "contra", "fields_both"]].values[0].tolist())
print(round(time.time() - began), "s")
''')
sec('imaging-task-related')
code('''
A = img[img.data == "alm-2"]
u = A.drop_duplicates("reading")
print("Cells after the 5% filter:", int(IC.inc.sum()), "of", len(IC.inc), "ROIs (paper 4,706)")
print("Script:", u[u.reading == "script"][["task", "f_task"]].values[0].round(3), "(paper 2,740, 0.58); other readings", u[u.reading != "script"].task.min(), "to", u.task.max(), "; within tolerance:", u[u.m_task].reading.tolist())
task = IC.pick("script")[0]
print("Threshold P < 0.05, 0.01, 0.001:", [int(((IC.r["script"]["task"] < a) & IC.inc).sum()) for a in (0.05, 0.01, 0.001)])
rng = np.random.default_rng(51)  # null: each trial's time axis rotated by its own random amount
nul = []
for f in fov_c[::6]:
    z = alm.LEAD - 45
    k = f["mf"] / f["mn"] > 1.05
    q = []
    for side in ("right", "left"):
        x = f["A"][k][:, f["hit"] & f[side]][:, :, z:z + 90]
        x = x.reshape(x.shape[0], x.shape[1], 18, 5).mean(3)
        x = np.stack([np.roll(x[:, i], rng.integers(18), axis=1) for i in range(x.shape[1])], 1)
        q.append(alm.kruskal_p(x))
    nul.append((np.minimum(*q) < 0.01))
print(f"Null, each trial's bins rotated in time (every sixth field): {np.concatenate(nul).mean():.3f} task-related")
print("Per mouse, task-related of cells:", {m: (int((task & (IC.mouse == m)).sum()), int((IC.inc & (IC.mouse == m)).sum())) for m in np.unique(IC.mouse)})
''','claim:imaging-task-related')
result('imaging-task-related')
sec('imaging-trial-type-selective')
code('''
print("Script:", A[A.reading == "script"][["selective", "f_sel"]].values[0].round(3), "(paper 1,575, 0.57)")
print("Combinations within tolerance for both values:", int(A.m_sel.sum()), "of", len(A), "; also for the task-related counts:", int((A.m_sel & A.m_task).sum()))
print("Selective count, reading a:", A[A.sel == "a"].selective.min(), "to", A[A.sel == "a"].selective.max(), "; reading b:", A[A.sel == "b"].selective.min(), "to", A[A.sel == "b"].selective.max())
t, s, c = IC.pick("script")
print("Selective among cells that are not task-related:", int(((IC.r["script"]["sel_a"] < 0.05) & IC.inc & ~t).sum()), "of", int((IC.inc & ~t).sum()), "; 5% expected by chance")
print("Per mouse, selective of task-related:", {m: (int((s & (IC.mouse == m)).sum()), int((t & (IC.mouse == m)).sum())) for m in np.unique(IC.mouse)})
''','claim:imaging-trial-type-selective')
result('imaging-trial-type-selective')
sec('imaging-overall-contra-majority')
code('''
print("Script:", A[A.reading == "script"][["contra", "f_contra"]].values[0].round(3), "(paper 971, 0.61)")
print("Fraction contra-preferring over all combinations:", A.f_contra.min().round(3), "to", A.f_contra.max().round(3), "; both values within tolerance in", int(A.m_contra.sum()), "of", len(A))
print("Two-sided binomial test against one half, script: P =", f"{stats.binomtest(int(c.sum()), int(s.sum())).pvalue:.1e}")
print("Per mouse, contra of selective:", {m: (int((c & (IC.mouse == m)).sum()), int((s & (IC.mouse == m)).sum())) for m in np.unique(IC.mouse)})
''','claim:imaging-overall-contra-majority')
result('imaging-overall-contra-majority')
sec('fig4f-both-types-every-fov')
code('''
print("Fields", len(fov_c), "mice", len({f["mouse"] for f in fov_c}), "(paper 59 and 4)")
print("Fields with both types, script:", int(A[A.reading == "script"].fields_both.iloc[0]), "; over all combinations", int(A.fields_both.min()), "to", int(A.fields_both.max()))
nc = np.array([[int((c & (IC.fov == i)).sum()), int((s & ~c & (IC.fov == i)).sum())] for i in range(59)])
print("Per field, contra-preferring", nc[:, 0].min(), "to", nc[:, 0].max(), ", ipsi-preferring", nc[:, 1].min(), "to", nc[:, 1].max(), "; smaller of the two, five lowest fields", np.sort(nc.min(1))[:5])
print("Fields per mouse:", dict(collections.Counter(f["mouse"] for f in fov_c)))
''','claim:fig4f-both-types-every-fov')
result('fig4f-both-types-every-fov')
sec('fig4f-nearest-neighbour-not-clustered')
code('''
def fields(I, k, sel="a", pref="a", keep=None):
    _, s, c = I.pick(k, sel, pref)
    lab2 = np.where(c, 1, np.where(s, -1, 0))
    return [(lab2[I.fov == i], I.xy[I.fov == i], I.inc[I.fov == i]) for i in range(59) if keep is None or i in keep]

fit = A[A.m_task & A.m_sel & A.m_contra]
sets = [(r.reading, r["sel"], r.pref) for _, r in fit.iterrows()]
jobs, names = [], []
for k in sets:
    for across in (False, True):
        names.append((",".join(k), "ii across fields" if across else "i within field"))
        jobs.append((fields(IC, *k), across, 61, 10000 if k[0] == "script" else 4000))
for m in np.unique(IC.mouse):
    names.append(("script, mouse " + m, "i within field"))
    jobs.append((fields(IC, "script", keep=[i for i, f in enumerate(fov_c) if f["mouse"] == m]), False, 62, 4000))
names.append(("script, DANDI", "i within field"))
jobs.append((fields(ID, "script"), False, 61, 10000))
with ProcessPoolExecutor(4) as ex:
    out = list(ex.map(alm.shuffle_job, jobs))
near_t = pd.DataFrame([dict(cells=n[0], shuffle=n[1], a_prob=o["prob_a"][0], a_null=o["prob_a"][1], a_P=o["prob_a"][2], b_prob=o["prob_b"][0], b_null=o["prob_b"][1], b_P=o["prob_b"][2],
                            mean_px=o["mean"][0], mean_null=o["mean"][1], mean_P=o["mean"][2], median_px=o["median"][0], median_null=o["median"][1], median_P=o["median"][2]) for n, o in zip(names, out)])
print("Probability that the nearest neighbour has the same preference, a among selective cells, b among all cells; P is the fraction of shuffles with a larger probability (paper 0.34).")
print("Cell sets: the script and each combination whose task-related, selective and contra counts are all within tolerance.")
print(near_t[["cells", "shuffle", "a_prob", "a_null", "a_P", "b_prob", "b_null", "b_P"]].round(4).to_string(index=False))
z = near_t[~near_t.cells.str.contains("mouse|DANDI") & (near_t.cells != "script,a,a")]
print("Over the other cell sets, P < 0.05: a within", int((z[z.shuffle.str.startswith("i ")].a_P < 0.05).sum()), ", b within", int((z[z.shuffle.str.startswith("i ")].b_P < 0.05).sum()), "of", int(z.shuffle.str.startswith("i ").sum()),
      "; a across", int((z[z.shuffle.str.startswith("ii")].a_P < 0.05).sum()), ", b across", int((z[z.shuffle.str.startswith("ii")].b_P < 0.05).sum()))
print(round(time.time() - began), "s")
''','claim:fig4f-nearest-neighbour-not-clustered')
result('fig4f-nearest-neighbour-not-clustered')
sec('fig4f-nearest-same-type-distance-chance')
code('''
print("Distance (pixels) to the nearest cell of the same preference; P is the fraction of shuffles with a smaller distance (paper 0.61).")
print(near_t[["cells", "shuffle", "mean_px", "mean_null", "mean_P", "median_px", "median_null", "median_P"]].round(4).to_string(index=False))
print("Over the other cell sets, P < 0.05: mean within", int((z[z.shuffle.str.startswith("i ")].mean_P < 0.05).sum()), ", median within", int((z[z.shuffle.str.startswith("i ")].median_P < 0.05).sum()), "of", int(z.shuffle.str.startswith("i ").sum()),
      "; mean across", int((z[z.shuffle.str.startswith("ii")].mean_P < 0.05).sum()), ", median across", int((z[z.shuffle.str.startswith("ii")].median_P < 0.05).sum()))
print("Monte Carlo standard error of a P near 0.045 with 10,000 shuffles:", round(np.sqrt(0.045 * 0.955 / 10000), 4))
''','claim:fig4f-nearest-same-type-distance-chance')
result('fig4f-nearest-same-type-distance-chance')
sec('fig4g-quarter-selective')
code('''
def labelled(I, k, mask, sel="a", pref="a"):
    _, s, c = I.pick(k, sel, pref)
    return {q: (int((mask & (I.ct == q)).sum()), int((mask & (I.ct == q) & s).sum()), int((mask & (I.ct == q) & c).sum())) for q in ("PT", "IT")}

DEPTHS = {"450 to 700 um": IC.L5, "above 450 um (script)": IC.inc & (IC.depth > 450), "all depths, a variant": IC.inc}
print("(labelled, selective, contra-preferring), script; paper PT 534, 182, 122 and IT 542, 174, 83:")
for d, m in DEPTHS.items():
    v = labelled(IC, "script", m)
    print(f"  {d}: {v}; fraction selective PT {v['PT'][1] / v['PT'][0]:.3f}, IT {v['IT'][1] / v['IT'][0]:.3f}")
print("  DANDI, all depths (no depth given):", labelled(ID, "script", ID.inc))
g = fit[["reading", "sel", "pref", "PT_sel", "PT_contra", "IT_sel", "IT_contra", "m_L5"]]
print("Combinations that also match the earlier counts, 450 to 700 um:")
print(g.to_string(index=False))
print("Per mouse, 450 to 700 um:", {m: labelled(IC, "script", IC.L5 & (IC.mouse == m)) for m in np.unique(IC.mouse)})
print("Fields per depth:", dict(sorted(collections.Counter(f["depth"] for f in fov_c).items())))
''','claim:fig4g-quarter-selective')
result('fig4g-quarter-selective')
sec('fig4h-pt-contra-preferring')
code('''
def binom_rows(q):
    rows = []
    for d, m in DEPTHS.items():
        n, a, b = labelled(IC, "script", m)[q]
        rows.append(dict(cells="script, " + d, selective=a, contra=b, fraction=b / a, P=stats.binomtest(b, a).pvalue))
    for _, r in fit[fit.reading != "script"].iterrows():
        a, b = int(r[q + "_sel"]), int(r[q + "_contra"])
        rows.append(dict(cells=f"{r.reading},{r['sel']},{r.pref}, 450 to 700 um", selective=a, contra=b, fraction=b / a, P=stats.binomtest(b, a).pvalue))
    n, a, b = labelled(ID, "script", ID.inc)[q]
    return pd.DataFrame(rows + [dict(cells="DANDI script, all depths", selective=a, contra=b, fraction=b / a, P=stats.binomtest(b, a).pvalue)])

print("PT, two-sided binomial test (paper 122 of 182, 0.67, P < 0.001):")
print(binom_rows("PT").to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("Per mouse (selective, contra), 450 to 700 um:", {m: labelled(IC, "script", IC.L5 & (IC.mouse == m))["PT"][1:] for m in np.unique(IC.mouse)})
''','claim:fig4h-pt-contra-preferring')
result('fig4h-pt-contra-preferring')
sec('fig4h-it-no-bias')
code('''
print("IT, two-sided binomial test (paper 83 of 174, 0.48, P > 0.05):")
print(binom_rows("IT").to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("Per mouse (selective, contra), 450 to 700 um:", {m: labelled(IC, "script", IC.L5 & (IC.mouse == m))["IT"][1:] for m in np.unique(IC.mouse)})
''','claim:fig4h-it-no-bias')
result('fig4h-it-no-bias')
sec('fig4h-pt-more-contra-than-it')
code('''
def chi(p, i):
    t = [[p[2], p[1] - p[2]], [i[2], i[1] - i[2]]]
    return [stats.chi2_contingency(t, correction=k)[1] for k in (False, True)]
rows = []
for d, m in DEPTHS.items():
    v = labelled(IC, "script", m)
    a = chi(v["PT"], v["IT"])
    rows.append(dict(cells="script, " + d, PT=v["PT"][2] / v["PT"][1], IT=v["IT"][2] / v["IT"][1], P=a[0], P_corrected=a[1]))
for _, r in fit[fit.reading != "script"].iterrows():
    a = chi((0, r.PT_sel, r.PT_contra), (0, r.IT_sel, r.IT_contra))
    rows.append(dict(cells=f"{r.reading},{r['sel']},{r.pref}, 450 to 700 um", PT=r.PT_contra / r.PT_sel, IT=r.IT_contra / r.IT_sel, P=a[0], P_corrected=a[1]))
print("Fraction contra-preferring, chi-squared test (paper P < 0.001):")
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
v = {m: labelled(IC, "script", IC.L5 & (IC.mouse == m)) for m in np.unique(IC.mouse)}
print("Per mouse, fraction contra PT and IT:", {m: tuple(round(q[k][2] / q[k][1], 2) if q[k][1] else None for k in ("PT", "IT")) for m, q in v.items()})
print("run time", round((time.time() - began) / 60, 1), "min")
''','claim:fig4h-pt-more-contra-than-it')
result('fig4h-pt-more-contra-than-it')
C.append(('summary','',None))
PY
cat > $TMPDIR/b/build.py <<'E'
import sys,os,nbformat as nf,yaml,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cells import C
try:
    from text import RESULTS,HEADER,SUMMARY
except ImportError: RESULTS,HEADER,SUMMARY={},'# draft','## Summary'
cl={c['id']:c for c in yaml.safe_load(open('claims/li-2015.yaml'))['claims']}
nb=nf.v4.new_notebook(); nb.metadata.kernelspec=dict(name='python3',display_name='Python 3',language='python'); n=0
for k,s,t in C:
    if k=='code': c=nf.v4.new_code_cell(s); 
    else:
        if k=='header': s=HEADER
        elif k=='summary': s=SUMMARY
        elif k=='sec': s='## '+s+'\n\n> '+' '.join(cl[s]['statement'].split())+'\n>\n> '+cl[s]['source'].replace('\n',' ')
        elif k=='result': s=RESULTS.get(s,'TODO '+s)
        c=nf.v4.new_markdown_cell(s.strip())
    if t: c.metadata['tags']=[t]
    c['id']=f'c{n:03d}'; n+=1; nb.cells.append(c)
nf.write(nb,sys.argv[1])
E
cd $TMPDIR && v/bin/python -c "import yaml" 2>/dev/null || (cd $TMPDIR; uv pip install -q -p v/bin/python pyyaml)
cat > $TMPDIR/b/run.py <<'E'
import nbformat,sys,time,re; from nbclient import NotebookClient
t=time.time(); nb=nbformat.read(sys.argv[1],4); c=NotebookClient(nb,timeout=1800,allow_errors=True,resources={'metadata':{'path':sys.argv[3]}})
c.execute()
with open(sys.argv[2],'w') as f:
    for x in nb.cells:
        if x.cell_type=='code':
            f.write('\n##### %s\n'%(x.metadata.get('tags') or x.source[:60].replace('\n',' ')))
            for o in x.outputs:
                f.write(o.get('text','') or (re.sub(r'\x1b\[[0-9;]*m','','\n'.join(o.get('traceback',[])[-3:])) if o.output_type=='error' else ''))
nbformat.write(nb,sys.argv[2]+'.ipynb'); print('time',time.time()-t, sum(o.output_type=='error' for x in nb.cells if x.cell_type=='code' for o in x.outputs),'errors')
E
cd $TMPDIR; v/bin/python b/build.py b/nb.ipynb && time v/bin/python b/run.py b/nb.ipynb b/out.txt entries/li-2015; wc b/out.txt; date -u
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
time 497.78781151771545 0 errors

real	8m18.285s
user	5m44.313s
sys	0m33.344s
 1143 11841 99508 b/out.txt
Mon Dec 28 17:07:51 UTC 2026
Shell cwd was reset to
```

**Agent**

The full run took 8.3 minutes with no errors. Now to read the outputs.

**Agent calls Bash**

```bash
cut -c1-900 $TMPDIR/b/out.txt | sed -n 1,420p | grep -v "alm-1/live\|data_structure_ANM" | head -400
```

```
##### import os os.environ.setdefault("OMP_NUM_THREADS", "1") impo
electrophysiology: 99 alm-1 and 99 DANDI sessions, 282 s
imaging: 59 alm-2 and 59 DANDI fields of view, 415 s

##### ['sanity']
CRCNS files read, with the MD5 the data set lists for them:
  7986ec61a19242ab578c89b4da9e14a5 alm-2 datafiles.tar.gz

alm-1: 99 sessions, 19 mice, 1408 units
  labels: {'FS': 124, 'pyramidal': 1173, '[]': 39, 'pyramidal and IT': 27, 'pyramidal and PT': 45}
DANDI: 99 sessions, 19 mice, 1441 unit rows {'FS': 124, 'Pyr': 1245, 'IT': 27, 'PT': 45}
  after merging rows with the same spike times: 1369 units; 72 were listed twice

Sessions matched by trial start times (each deposit holds the same recordings): 99
{'trials': 31439, 'good in both': 28391, 'good in one only': 1468, 'labels that differ, good in both': 0, 'analysed, alm-1': 12639, 'analysed, DANDI': 14066, 'analysed in DANDI, test light in alm-1': 1443, 'light trials in alm-1 (axons)': 7191, 'test light trials in alm-1': 4756, 'of these, marked with light in DANDI': 9}
Spikes: {'units': 1369, 'spikes in alm-1': 7398033, 'spikes only in alm-1': 514277}
DANDI sessions whose trial times restart: ['sub-214429_ses-20130806', 'sub-219031_ses-20131024']

##### ['sanity']
        sessions  units  trials  used  early  light  sample_s  delay_s
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-700 $TMPDIR/b/out.txt | sed -n 421,800p
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664/tool-results/b110uvqeb.txt

Preview (first 2KB):
DANDI                    c 10 errors    15 338    -0.307   -0.511      -0.445  7.8e-09 6.8e-24    7.1e-18            0.533           0.636              0.660  False
DANDI script (>10 correct, >5 error)  none 579    -0.088   -0.409      -0.454  3.5e-02 9.7e-25    7.4e-31            0.518           0.598              0.656   True
DANDI script (>10 correct, >5 error)    15 579    -0.101   -0.433      -0.443  1.5e-02 7.0e-28    2.9e-29            0.518           0.598              0.656   True

Per mouse, reading b (neurons, r in sample, delay, response; mice with 10 or more neurons):
  210862 25 [ 0.25  0.04 -0.3 ]
  210863 47 [-0.39 -0.56 -0.46]
  214427 18 [-0.03 -0.05 -0.09]
  214429 13 [ 0.5   0.32 -0.08]
  214430 22 [ 0.45 -0.66 -0.69]
  218453 18 [-0.02  0.1  -0.3 ]
  218457 39 [ 0.33 -0.09 -0.43]
  218693 15 [-0.79 -0.74 -0.6 ]
  219030 28 [-0.48 -0.77  0.07]
  219031 40 [ 0.05 -0.71 -0.48]
  219033 38 [-0.22 -0.67 -0.81]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-900 $TMPDIR/b/out.txt | sed -n 801,1143p | grep -v "^alm-2\|^DANDI  "
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664/tool-results/bm8au18pp.txt

Preview (first 2KB):
     a     5        5  82 +/- 27    False  70 +/- 19      True  0.931       0.033
     a     6        5  89 +/- 30    False  74 +/- 19     False  0.913       0.024
     a     8        5 101 +/- 36    False  83 +/- 26     False  0.875       0.013
     a    10        5 109 +/- 41    False  88 +/- 29     False  0.849       0.009
     a    15        5 129 +/- 50    False 102 +/- 37     False  0.807       0.004
     a    20        5 141 +/- 54    False 106 +/- 37     False  0.765       0.003
     b     2        1  38 +/- 18    False  34 +/- 13     False  0.996       0.506
     b     3        1  55 +/- 24     True  50 +/- 20     False  0.982       0.252
     b     4        1  65 +/- 26     True  57 +/- 21      True  0.969       0.154
     b     5        1  73 +/- 27    False  64 +/- 19      True  0.954       0.109
     b     6        1  79 +/- 29    False  69 +/- 19      True  0.936       0.086
     b     8        1  90 +/- 30    False  78 +/- 25     False  0.895       0.051
     b    10        1 104 +/- 38    False  85 +/- 28     False  0.852       0.011
     b    15        1 124 +/- 46    False  98 +/- 36     False  0.803       0.005
     b    20        1 133 +/- 48    False 104 +/- 37     False  0.760       0.003
     b     2        5  54 +/- 20     True  51 +/- 15     False  0.981       0.249
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664/tool-results; sed -n 40,190p $D/b110uvqeb.txt | cut -c1-330
```

```
e1,t1,r2,all trials     402   488       0.9979              0.0044          True
e1,t2,r1,all trials     392   460       0.9892              0.0217          True
e1,t2,r2,all trials     393   454       0.9828              0.0392          True
e2,t1,r1,all trials     435   495       0.9751              0.0530          True
e2,t1,r2,all trials     435   494       0.9717              0.0570          True
e2,t2,r1,all trials     425   464       0.9044              0.2025          True
e2,t2,r2,all trials     428   463       0.8786              0.2547          True
     e1,t2,r1,Welch     432   475       0.9249              0.1631          True
    DANDI, e1,t2,r1     436   494       0.9702              0.0616          True

Per mouse, contra and ipsi: {np.str_('210861'): (2, 18), np.str_('210862'): (15, 14), np.str_('210863'): (22, 30), np.str_('214427'): (5, 13), np.str_('214429'): (15, 15), np.str_('214430'): (16, 15), np.str_('218453'): (14, 15), np.str_('218457'): (34, 46), np.str_('218693'): (16, 26), np.str_('219030'): (12, 21), np.str_('2190

##### ['claim:ed1-no-population-contra-bias']
Lick right minus lick left (spikes/s), two-tailed t-test against 0 (paper P = 0.13):
             data         neurons                    window    n  mean_diff   sem  median_diff     P
            alm-1     a selective            i three epochs  912      0.090 0.116       -0.095 0.437
            alm-1     a selective          ii 570 ms to cue  912      0.464 0.205       -0.035 0.024
            alm-1     a selective ii 570 ms to response end  912      0.009 0.170       -0.162 0.958
            alm-1 b all pyramidal            i three epochs 1243      0.061 0.086       -0.036 0.476
            alm-1 b all pyramidal          ii 570 ms to cue 1243      0.364 0.151       -0.009 0.016
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664/tool-results; sed -n 190,400p $D/b110uvqeb.txt | cut -c1-330; echo =====; sed -n 28,200p $D/bm8au18pp.txt | grep -v "^ *alm-2" | cut -c1-420 | head -130
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664/tool-results/b8suhsclh.txt

Preview (first 2KB):
  IT: latency 2.48 to 9.27, median 4.26; jitter median 0.25; spikes per neuron 21 to 576
  PT against IT latency, rank sum P = 4.9e-08
  per mouse, mean latency: {'PT': {np.str_('214427'): 2.95, np.str_('214429'): 3.03, np.str_('219030'): 2.56, np.str_('219031'): 3.05, np.str_('219033'): 2.62, np.str_('219036'): 2.92, np.str_('219037'): 2.54, np.str_('219038'): 2.51}, 'IT': {np.str_('214427'): 3.74, np.str_('218453'): 3.61, np.str_('218457'): 2.67, np.str_('219
  highest 0.25 ms bin, spikes per pulse: 0.137 (median), with pulse times moved 0.003; higher in 72 of 72 neurons

##### ['claim:ed5g-it-second-pulse-jitter']
Jitter (ms) of the 27 IT neurons after the first and the second pulse; neurons need least_spikes evoked spikes after each:
spikes half_width_ms  least_spikes  neurons  first  second  first_median  second_median  lower_after_second  wilcoxon_P  mean_lower  most_lower
     i                           2       25  0.918   1.150         0.866          1.022                  14       0.396       False        True
     i                          10       20  0.885   0.931         0.864          0.773                  12       0.898       False        True
     i                          20       20  0.885   0.931         0.864          0.773                  12       0.898       False        True
   iii           1.0             2       23  0.277   0.226         0.297          0.190                  17       0.065        True        True
   iii           1.0            10       19  0.281   0.207         0.297          0.190                  15       0.018        True        True
   iii           1.0            20       18  0.280   0.193         0.278          0.183                  15       0.003        True        True
   iii    
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee8046d-1782-4102-ab5f-43b916a2b664/tool-results; sed -n 158,400p $D/bm8au18pp.txt | cut -c1-520
```

```
Two-sided binomial test against one half, script: P = 2.4e-20
Per mouse, contra of selective: {np.str_('an019'): (358, 589), np.str_('an022'): (190, 340), np.str_('an023'): (103, 156), np.str_('an026'): (319, 489)}

##### ['claim:fig4f-both-types-every-fov']
Fields 59 mice 4 (paper 59 and 4)
Fields with both types, script: 59 ; over all combinations 54 to 59
Per field, contra-preferring 1 to 40 , ipsi-preferring 1 to 28 ; smaller of the two, five lowest fields [1 1 2 3 3]
Fields per mouse: {'an019': 21, 'an022': 13, 'an023': 11, 'an026': 14}

##### ['claim:fig4f-nearest-neighbour-not-clustered']
Probability that the nearest neighbour has the same preference, a among selective cells, b among all cells; P is the fraction of shuffles with a larger probability (paper 0.34).
Cell sets: the script and each combination whose task-related, selective and contra counts are all within tolerance.
               cells          shuffle  a_prob  a_null    a_P  b_prob  b_null    b_P
          script,a,a   i within field  0.5584  0.5317 0.0345  0.2351  0.2183 0.0433
          script,a,a ii across fields  0.5584  0.5265 0.0178  0.2351  0.2148 0.0202
 correct,r3,i,s1,a,a   i within field  0.5550  0.5379 0.1218  0.2262  0.2086 0.0328
 correct,r3,i,s1,a,a ii across fields  0.5550  0.5339 0.0865  0.2262  0.2070 0.0265
 correct,r3,i,s1,a,b   i within field  0.5523  0.5367 0.1468  0.2242  0.2082 0.0498
 correct,r3,i,s1,a,b ii across fields  0.5523  0.5328 0.1028  0.2242  0.2065 0.0370
 correct,r3,i,s2,a,a   i within field  0.5569  0.5337 0.0522  0.2303  0.2156 0.0562
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; for t in fig3e fig3f-pt-contra-pref fig3f-pt-contra-sel imaging-task imaging-trial imaging-overall; do sed -n "/claim:$t/,/^#####.*claim/p" out.txt | sed '$d' | grep -v "Per mouse" | cut -c1-260 | grep -v "all trials"; done; grep -n "Reading k" -A7 out.txt; grep "found\|Correct trials with" out.txt | cut -c1-200;  grep "^     a  *[2-5] " out.txt; grep "Per mouse, median (ms)" -A1 out.txt; grep "script   a    a" out.txt; grep "DANDI gives" out.txt; grep -c "correct,r1\|correct,r2" out.txt; grep "correct,r1,i,s1\|correct,r3,i,s2" out.txt|head -8
```

```
##### ['claim:fig3e-pt-it-both-activity-types']
Preparatory only, both, peri-movement only (bars of Fig. 3e, i fit PT 7, 16, 15 and IT 5, 13, 5):
            reading  PT_prep  PT_both  PT_peri  IT_prep  IT_both  IT_peri
           e1,t1,r1        7       14       17        6       11        5
           e1,t1,r2        6       15       19        5       12        5
           e1,t2,r1        7       16       15        5       13        5
           e1,t2,r2        7       16       16        6       12        5
           e2,t1,r1        7       14       18        6       13        6
           e2,t1,r2        6       15       20        6       13        6
           e2,t2,r1        7       16       15        4       15        5
           e2,t2,r2        6       17       16        5       14        6
     e1,t2,r1,Welch        7       16       15        5       12        6
    DANDI, e1,t2,r1        7       15       16        8       12        3
PT fractions [0.18 0.42 0.39] paper's bars (0.18, 0.42, 0.39)
IT fractions [0.22 0.57 0.22] paper's bars (0.22, 0.57, 0.22)
Neurons with preparatory and with peri-movement selectivity: PT 23 31 ; IT 18 18
With trial types shuffled: PT 5 1 ; IT 3 2

##### ['claim:fig3f-pt-contra-preferring']
Contra-preferring among selective neurons, bootstrap P (paper PT 24 of 38, P < 0.05; IT 10 of 23, P = 0.74):
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -n "/claim:ed5g/,/^#####.*fig3e/p" out.txt | cut -c1-220; cat > $TMPDIR/q3.py <<'E'
import re
p='cells.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('pd.set_option("display.width", 220)','np.set_printoptions(legacy="1.25")  # plain numbers when printed inside a dict\npd.set_option("display.width", 220)')
r('with ProcessPoolExecutor(2) as ex:\n    mat_light = {}\n    for q in ex.map(alm.load_mat_light, ["ANM218453", "ANM218457"]):','with ProcessPoolExecutor(3) as ex:\n    mat_light = {}\n    for q in ex.map(alm.load_mat_light, ["ANM218453", "ANM218457", "ANM210862"]):')
r('for m in ("ANM218453", "ANM218457")] + ["alm-2','for m in ("ANM218453", "ANM218457", "ANM210862")] + ["alm-2')
r('(np.argmin(u["wave"]) + np.argmin(u["wave"]) * 0 + np.argmax(u["wave"][np.argmin(u["wave"]):]) - np.argmin(u["wave"])) / 19.53125','np.argmax(u["wave"][np.argmin(u["wave"]):]) / 19.53125')
r('''print("Light on trials coded 3, 4, 5 in the MATLAB files (codes the description does not give):",
      {m: dict(collections.Counter(int(c) for k, q in mat_light.items() if m in k for c in q["code"] if np.isfinite(c))) for m in ("ANM218453", "ANM218457")})''','''print("Sessions with 5 or more trials labelled as light on axons but no light in the trace:",
      {s["name"]: n for s in crcns for n in [sum(len(s["pulse_on"][i]) == 0 for i in np.flatnonzero(np.isin(s["stim"], (1, 2)) & np.isfinite(s["power"])))] if n >= 5})
print("\\nMice whose NWB files have no light trace, from the MATLAB files (PhotostimulationType, whose description gives 0, 1, 2 and NaN):")
for m in ("ANM218453", "ANM218457", "ANM210862"):
    g = collections.defaultdict(list)
    for k, q in mat_light.items():
        if m in k:
            for c, o, w2, pw in zip(q["code"], q["pulse_on"], q["pulse_width"], q["power"]):
                g["none" if np.isnan(c) else int(c)].append((len(o), np.median(w2) * 1e3 if len(o) else np.nan, np.median(np.diff(o)) * 1e3 if len(o) > 1 else np.nan, pw))
    for c in sorted(g, key=str):
        x = np.array([v for v in g[c]], float)
        lit = x[x[:, 0] > 0]
        print(f"  {m} code {c}: {len(x)} trials, {len(lit)} with light" + (f"; median {np.median(lit[:, 0]):.0f} pulses of {np.median(lit[:, 1]):.1f} ms, interval {np.nanmedian(lit[:, 2]):.0f} ms, peak power {np.nanmin(lit[:, 3]):.1f} to {np.nanmax(lit[:, 3]):.1f} mW" if len(lit) else ""))
q = mat_light["ANM210862_20130627"]
lit = np.array([len(o) > 0 for o in q["pulse_on"]])
print("  ANM210862_20130627:", int((lit & (q["code"] == 0)).sum()), "trials coded 0 have light,", int((~lit & q["has"] & ~(q["code"] == 0)).sum()), "coded otherwise have none")''')
r('selective", "contra", "fields_both"]].values[0].tolist())','selective", "contra", "fields_both"]].values[0].tolist())\nx = img[img.data == "alm-2"][~same]\nprint("F0 readings of the rows that differ:", sorted({k.split(",")[-1] for k in x.reading}))')
r('print("Mean over neurons, ms (paper','print("Mean over neurons, ms (paper')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/q3.py; cp -r docs/archives/crcns.md /dev/null; date -u; grep -n "pilot-" docs/protocol.md | head -3
```

```
##### ['claim:ed5g-it-second-pulse-jitter']
Jitter (ms) of the 27 IT neurons after the first and the second pulse; neurons need least_spikes evoked spikes after each:
spikes half_width_ms  least_spikes  neurons  first  second  first_median  second_median  lower_after_second  wilcoxon_P  mean_lower  most_lower
     i                           2       25  0.918   1.150         0.866          1.022                  14       0.396       False        True
     i                          10       20  0.885   0.931         0.864          0.773                  12       0.898       False        True
     i                          20       20  0.885   0.931         0.864          0.773                  12       0.898       False        True
   iii           1.0             2       23  0.277   0.226         0.297          0.190                  17       0.065        True        True
   iii           1.0            10       19  0.281   0.207         0.297          0.190                  15       0.018        True        True
   iii           1.0            20       18  0.280   0.193         0.278          0.183                  15       0.003        True        True
   iii           0.5            10       19  0.186   0.145         0.200          0.144                  14       0.011        True        True
   iii           1.5            10       19  0.354   0.275         0.358          0.231                  13       0.104        True        True
   iii           2.0            10       19  0.455   0.354         0.411          0.271                  14       0.040        True        True

Per mouse, reading iii, 2 spikes or more:
        neurons  first  second  lower
mouse                                
214427        3  0.350   0.201      3
218453        3  0.103   0.098      2
218457        2  0.087   0.117      1
219247        4  0.316   0.377      2
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/text.py <<'PY'
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
HEADER='''
# Reproducing Li et al. (2015) from DANDI:000010, CRCNS:alm-1 and CRCNS:alm-2

**Paper.** Li N, Chen TW, Guo ZV, Gerfen CR, Svoboda K (2015). A motor cortex circuit for motor planning
and movement. *Nature* 519, 51-56. [doi:10.1038/nature14178](https://doi.org/10.1038/nature14178). The
claims file was written from the version of record (main text, Methods, figure legends and Extended Data).

**Datasets.** Everything is streamed; nothing is written to disk.

- [DANDI:000010](https://dandiarchive.org/dandiset/000010/0.220126.1905), version 0.220126.1905
  (doi:10.48324/dandi.000010/0.220126.1905), electrophysiology and imaging. The paper cites no DANDI
  version. This is the only published version, and the draft lists the same number of files (158).
- [CRCNS:alm-1](https://crcns.org/data-sets/motor-cortex/alm-1) (doi:10.6080/K0MS3QNT), electrophysiology:
  the NWB 1.0 files, and for three mice the MATLAB files.
- [CRCNS:alm-2](https://crcns.org/data-sets/motor-cortex/alm-2) (doi:10.6080/K04M92GX), imaging: the MATLAB files.

CRCNS does not version its data sets, so the record gives `unversioned`; the MD5 sums that each data set
lists for the files read are printed in the data check. The paper's data statement gives a fourth DOI,
10.6080/K0RF5RZT, which is neither of these.

**What they hold.** The electrophysiology of Figs 2 and 3 (19 mice) and the imaging of Fig. 4 (4 mice). alm-1
and 000010 are two copies of the same recordings, as are alm-2 and 000010; each recording counts once. The
photoinhibition and photoactivation behaviour, the recordings of Extended Data Fig. 7, the whisker
tracking and the anatomy are in none of them.

**Method details left open by the paper.** alm-1 and alm-2 hold the authors' MATLAB scripts. The claims
file allows them to be used to settle a detail it names as open; where they are used, the text says so, and
the other readings are shown.

| Claim | Status |
|---|---|
| behaviour-performance | tested, on the 19 electrophysiology and 4 imaging mice |
| units-classification | tested |
| fig2-selective-fraction | tested |
| fig2d-preparatory-perimovement | tested |
| fig2c-selectivity-time-course | tested |
| fig2c-population-dynamics | tested |
| ed2c-error-trials-predict-choice | tested |
| fig2e-equal-contra-ipsi | tested |
| ed1-no-population-contra-bias | tested |
| contra-ipsi-selectivity-forms | tested |
| ed1-fast-spiking-properties | tested |
| tagging-counts | tested |
| antidromic-latencies | tested |
| ed5g-it-second-pulse-jitter | tested |
| fig3e-pt-it-both-activity-types | tested |
| fig3f-pt-contra-preferring | tested |
| fig3f-pt-contra-selectivity | tested |
| reaction-time | run under every reading; blocked, methods underspecified |
| imaging-task-related | tested |
| imaging-trial-type-selective | tested |
| imaging-overall-contra-majority | tested |
| fig4f-both-types-every-fov | tested |
| fig4f-nearest-neighbour-not-clustered | tested |
| fig4f-nearest-same-type-distance-chance | tested |
| fig4g-quarter-selective | tested |
| fig4h-pt-contra-preferring | tested |
| fig4h-it-no-bias | tested |
| fig4h-pt-more-contra-than-it | tested |
| fig1d-delay-inhibition-ipsi-bias, fig1d-sample-inhibition-smaller | blocked: data missing |
| fig5b-pt-delay-activation-contra-bias, fig5b-pt-sample-activation-contra-bias | blocked: data missing |
| ed6b-pt-dose-response, ed6d-it-activation-inconsistent | blocked: data missing |
| ed3e-high-power-contra-licking, ed3g-vm1-whisker-not-licking | blocked: data missing |
| ed7-pt-activation-persistent, ed3-anatomy-it-pt-separate | blocked: data missing |
'''
R={}
R['behaviour-performance']='''**Result: reproduced.** Over the 19 electrophysiology mice, on trials without light and with no-lick trials
kept, the mean is 75.8% correct and 14.0% of trials have an early lick, both within tolerance of 78.4%
and 13%. Pooling the trials also matches (76.8% and 12.6%); the mean over sessions does not, because
early licks are 10.9% there. Early licks differ widely between mice, from 2.2% to 73.1%. The four
imaging mice perform at 77.9% to 84.3%, and the mean over all 23 mice is 76.9%; early licks are not
marked for them. These are 23 of the paper's 42 task mice.'''
R['units-classification']='''**Result: partially reproduced.** The 1,408 units, 99 sessions and 19 mice match, and the labels in alm-1 give
exactly 124 fast-spiking, 1,245 pyramidal and 39 unclassified units. The widths do not give these counts.
Measured on the deposited waveforms, 158 units are under 0.35 ms and only 9 lie between 0.35 and
0.45 ms: 34 of the 39 unclassified units have widths under 0.35 ms, next to the fast-spiking ones (which
end at 0.282 ms). The pyramidal group is clearly apart. The split between fast-spiking and intermediate
units behaves as if its limit were near 0.28 ms, not 0.35 ms. DANDI leaves the 39 units out.'''
R['fig2-selective-fraction']='''**Result: reproduced.** 912 of 1,245 putative pyramidal neurons (73.3%) are selective, the paper's exact count.
The other readings give 847 to 989 (68% to 79%), all within tolerance, and DANDI gives 930. With trial
types shuffled, 12.8% pass.'''
R['fig2d-preparatory-perimovement']='''**Result: reproduced.** The main reading gives 219 neurons with preparatory selectivity only, 389 with both and 304
with peri-movement only. These are the exact counts under reading (b), the bars of Fig. 2d. No reading of the
trials fits (a), so the text of the Results has the last two groups exchanged.'''
R['fig2c-selectivity-time-course']='''**Result: reproduced.** Both measures behave as stated. The number of selective neurons rises from 55 before the
sample (57 expected by chance) to 229 at its end, from 282 to 359 through the delay, and is largest (517) in
the window centred 0.20 s after the cue. The population selectivity goes from 0.06-0.21 to 1.06-1.23 spikes/s,
then from 1.32-1.43 to 2.16-2.34, and is largest 0.17 to 0.20 s after the cue. This holds in all 10 random
draws of the screening trials, for 10 trials of each type and for 10 in all, and in DANDI.'''
R['fig2c-population-dynamics']='''**Result: reproduced.** In all 24 readings the correlation with the response at the cue is below 0.5 in the sample
epoch and the first half of the delay and higher in the second half, while the population selectivity
stays above 0.97 spikes/s from the end of the sample to the cue. The size depends on the reading: the
second half of the delay gives -0.04 to 0.72 (about 0.4 in the paper).'''
R['ed2c-error-trials-predict-choice']='''**Result: reproduced.** With neurons that have at least 5 error trials of each type (reading b, 592 neurons),
r = -0.10, -0.48 and -0.44 in the sample, delay and response epochs, all P < 0.05 and within tolerance of
-0.12, -0.47 and -0.43; 58% and 64% of neurons have opposite signs in the delay and response. The
authors' script keeps neurons with more than 10 correct and 5 error trials of each type; with values
limited to 15 spikes/s, as in the figure, it gives -0.13, -0.47 and -0.43 over 496 neurons. With 1 or 10
error trials all signs hold and one value lies outside its tolerance. In the sample epoch only 52% of
neurons switch, and single mice differ in sign there.'''
R['fig2e-equal-contra-ipsi']='''**Result: reproduced.** 427 neurons prefer contra and 485 ipsi, the paper's exact counts, and the bootstrap finds
no contra majority (P = 0.97). The split leans to ipsi: the two-sided binomial test gives P = 0.059, and
P < 0.05 in some other readings.'''
R['ed1-no-population-contra-bias']='''**Result: reproduced.** Over the three epochs together, the window the criterion lets decide, the mean difference is
0.09 spikes/s for selective neurons (P = 0.44) and 0.06 for all pyramidal neurons (P = 0.48). In the last
570 ms of the delay there is a contra bias, 0.46 spikes/s (P = 0.024) and 0.36 (P = 0.016), so the
absence holds for the overall count and not for the late delay. Extending that window to the end of the response
gives P above 0.7.'''
R['contra-ipsi-selectivity-forms']='''**Result: reproduced.** Contra-preferring neurons are 122 of 228 (53.5%) in the top quarter of differences and 48 of 92
(52.2%) in the top tenth, although they are 46.8% of all selective neurons. The majority is slight and does
not differ from one half (binomial P = 0.32 and 0.75). Suppression on the non-preferred trials is more common
in ipsi-preferring neurons, 74% against 62% (Fisher P = 0.0002), under every baseline.'''
R['ed1-fast-spiking-properties']='''**Result: reproduced, resting on an assumption.** Fast-spiking neurons fire more before the sample (mean 9.0 against
4.0 Hz, median 6.5 against 2.4). Whether they are less selective depends on the measure. Relative to the
rate (i) they are, mean 0.138 against 0.230 and median 0.105 against 0.166; in spikes/s (ii) they are
more selective, mean 2.29 against 1.53. Reading (i) is adopted: the paper expresses selectivity as a
per cent spike rate modulation when it compares cell types (Fig. 3f, j), and a raw difference grows with
the rate. A ratio of small counts is noisier, which accounts for part of the gap (0.054 against 0.091 with trial
types shuffled), but fast-spiking neurons are also lower among neurons of similar rate.'''
R['tagging-counts']='''**Result: partially reproduced.** 45 PT and 27 IT neurons are labelled, as in the paper. Neurons that were activated but
failed the collision test (22 and 106), or could not be tested, carry no label in either deposit.'''
R['antidromic-latencies']='''**Result: partially reproduced, resting on an assumption.** With the first pulse of each pair and spikes in the
evoked peak (reading a, iii), the mean latency is 2.67 ms for PT and 4.56 ms for IT neurons (paper 2.7 and
4.6), and PT neurons are faster (P = 4.9e-08). The jitter depends on how wide the peak is taken: 0.13 and
0.26 ms at 1 ms each side, 0.12 and 0.22 at 0.75 ms (paper 0.1 and 0.2). With every first spike within 10 ms (i) the
latencies still match but the jitter is 0.63 and 0.89 ms. The groups that failed the collision test are not
labelled, so their four values cannot be tested.'''
R['ed5g-it-second-pulse-jitter']='''**Result: reproduced, resting on an assumption.** With spikes in the evoked peak (iii) the mean jitter falls from 0.28
to 0.23 ms and 17 of 23 IT neurons show the decrease (P = 0.065; with at least 10 spikes 0.28 to 0.21 ms, 15 of
19, P = 0.018). It holds for every peak width tried. With the first spike within 10 ms (i) the mean does
not fall (0.92 to 1.15 ms, 14 of 25 neurons lower). Reading (iii) is adopted because reading (i) gives a
jitter of 0.89 ms where the paper has 0.2 ms, so the paper's jitter cannot be that measure. Seven of the 17
neurons come from one mouse, and only that mouse and 214427 show it in all their neurons.'''
R['fig3e-pt-it-both-activity-types']='''**Result: reproduced.** Of 38 selective PT neurons 7 are preparatory only, 16 both and 15 peri-movement only; of 23
IT neurons 5, 13 and 5. These are the counts that fit the paper's bars. 23 PT and 18 IT neurons have
preparatory selectivity, 31 and 18 peri-movement selectivity, against 1 to 5 with trial types shuffled.'''
R['fig3f-pt-contra-preferring']='''**Result: reproduced.** Contra-preferring neurons are 24 of 38 among selective PT neurons (bootstrap P = 0.031) and 10 of
23 among IT neurons (P = 0.74), the paper's values. The PT majority is not robust: a two-sided binomial
test gives P = 0.14, all 45 PT neurons give P = 0.087, the reading with a 1.5 s response epoch gives 0.072,
and one of the eight mice goes the other way (2 contra, 7 ipsi).'''
R['fig3f-pt-contra-selectivity']='''**Result: not reproduced.** The PT part holds and the contrast with all task-selective neurons does not. In the 570 ms
before the cue, PT neurons have contra-selectivity (P = 0.027, 35% modulation of the rate over the epochs,
paper 34%) and IT neurons do not reach significance (P = 0.055, -20%, paper -19%). But all 912 task-selective
neurons have it too: P = 0.024 with a modulation of 9% to 10%, close to the paper's 8%, where the paper
has P = 0.13. In this window that P is 0.022 to 0.041 in every reading. In the longer window (ii) it is not significant, but
then PT is not either (P = 0.068). No combination on alm-1 gives the three tests; two on DANDI
do, where trials with unmarked test light count as control trials, and their PT modulation is 23% to 26%. By
the strict rule the onset is 310 ms before the cue; it is 570 ms, as printed, only if gaps of up to 50 ms
are allowed. A window that runs about 0.5 s past the cue gives P = 0.011, 0.27 and 0.15.'''
R['reaction-time']='''**Result: blocked, methods underspecified.** The photodiode trace gives a reaction time, but its value is set by the
threshold, which the paper does not give. The mean across mice runs from 35 ms at 2 s.d. to 141 ms at 20 s.d.
The paper's 61.1 ms is matched at 3 to 5 or 6 s.d., depending on the hold time and on whether each mouse
gives a mean or a median. Low thresholds are crossed by chance in many trials (24% within 60 ms before the
cue at 3 s.d.), and at the levels that keep this under 5% the median matches in one case (5 s.d.
held for 5 ms, 70 ms) and the mean in none. No signal property picks one of these, and they
give different outcomes.'''
R['imaging-task-related']='''**Result: reproduced.** The 5% filter leaves 4,706 cells, exactly as in the paper, and with the settings of the authors'
script 2,741 are task-related (58.2%, paper 2,740). The four readings with correct trials and a 3 s response epoch, and the
four with all trials, are also within tolerance; shorter response epochs give fewer cells, down to
1,844. With each trial's bins rotated in time, 0.1% pass.'''
R['imaging-trial-type-selective']='''**Result: reproduced.** 1,574 of the task-related cells are selective (57.4%, paper 1,575 and 57%). Only reading (a), the mean
over the three epochs, fits; taking any epoch (b) gives more cells for the same task-related set.'''
R['imaging-overall-contra-majority']='''**Result: reproduced.** 970 of 1,574 selective cells prefer contra trials (61.6%, paper 971 and 61%). All four mice
have a contra majority, and every combination of readings gives 59% to 66%.'''
R['fig4f-both-types-every-fov']='''**Result: reproduced.** There are 59 fields from 4 mice, and with the script's settings each has at least one cell of either
preference. Two fields have only one cell of the rarer type, and with some other readings up to 5 fields lack
one.'''
R['fig4f-nearest-neighbour-not-clustered']='''**Result: not reproduced, resting on an assumption.** With the cells that match the paper's counts to within one (the
script's settings), the nearest neighbour shares the preference more often than in shuffled data: 0.558
against 0.532 among selective cells (P = 0.035) and 0.235 against 0.218 among all cells (P = 0.043), shuffling within
each field; shuffling across fields gives P = 0.018 and 0.020. The paper has P = 0.34. The effect is small, 0.02
to 0.03 in probability, and comes mainly from one mouse (an022, P = 0.003 and 0.006; the others 0.14 to 0.44).
The result depends on the cell set: among 14 other sets that also match the counts within tolerance, 10 give P < 0.05
within fields for each version and 4 do not. The script's set is assumed, as the closest to the
paper's counts.'''
R['fig4f-nearest-same-type-distance-chance']='''**Result: not reproduced, resting on an assumption.** With the same cells, the mean distance to the nearest cell of the same
preference is 64.9 pixels against 66.2 in shuffled data (P = 0.041) and the median 53.9 against 55.5
(P = 0.040); across fields P = 0.017 and 0.023. The paper has P = 0.61. The difference is about 2% to 3% of the
distance, so the two types are intermingled in the everyday sense, but not by the paper's test. It is close to the
limit and depends on the cell set: of 14 other sets, 8 give P < 0.05 for the mean and 3 for the median.'''
R['fig4g-quarter-selective']='''**Result: reproduced.** At 450 to 700 um there are 509 labelled PT cells, 178 of them selective, and 518 IT cells, 173
selective, all within tolerance of 534, 182, 542 and 174. The script's own rule, deeper than 450 um without a lower
limit, gives 182 and 174 selective, the paper's exact numbers, out of 530 and 526. The fractions are 33% to 35%, a third
and not "approximately a quarter". DANDI gives no depth, so this selection cannot be made there.'''
R['fig4h-pt-contra-preferring']='''**Result: reproduced.** 120 of 178 selective PT cells prefer contra trials (67.4%, P = 3.9e-06); with the script's depth rule
122 of 182, the paper's exact numbers. P < 0.001 in every reading, and all three mice with labelled PT
cells have a contra majority.'''
R['fig4h-it-no-bias']='''**Result: reproduced.** 82 of 173 selective IT cells prefer contra trials (47.4%, P = 0.54); with the script's depth rule 83 of
174, the paper's exact numbers (P = 0.60). No reading gives P < 0.05. The mice differ: contra cells are a majority in
an019 and an023 and a minority in an022 and an026.'''
R['fig4h-pt-more-contra-than-it']='''**Result: reproduced.** PT cells are more often contra-preferring than IT cells, 67.4% against 47.4% (chi-squared P = 1.5e-04,
2.3e-04 with correction), in the combination that serves the two claims above and in each of the three mice with both
labels. With some other cell sets P lies between 0.001 and 0.01. Without the depth selection, which
DANDI does not allow, P = 0.004.'''
RESULTS=R
OUT=[('behaviour-performance','reproduced'),('units-classification','partially reproduced'),('fig2-selective-fraction','reproduced'),('fig2d-preparatory-perimovement','reproduced'),
('fig2c-selectivity-time-course','reproduced'),('fig2c-population-dynamics','reproduced'),('ed2c-error-trials-predict-choice','reproduced'),('fig2e-equal-contra-ipsi','reproduced'),
('ed1-no-population-contra-bias','reproduced'),('contra-ipsi-selectivity-forms','reproduced'),('ed1-fast-spiking-properties','reproduced (assumption)'),('tagging-counts','partially reproduced'),
('antidromic-latencies','partially reproduced (assumption)'),('ed5g-it-second-pulse-jitter','reproduced (assumption)'),('fig3e-pt-it-both-activity-types','reproduced'),('fig3f-pt-contra-preferring','reproduced'),
('fig3f-pt-contra-selectivity','not reproduced'),('reaction-time','blocked: methods underspecified'),('imaging-task-related','reproduced'),('imaging-trial-type-selective','reproduced'),('imaging-overall-contra-majority','reproduced'),
('fig4f-both-types-every-fov','reproduced'),('fig4f-nearest-neighbour-not-clustered','not reproduced (assumption)'),('fig4f-nearest-same-type-distance-chance','not reproduced (assumption)'),('fig4g-quarter-selective','reproduced'),
('fig4h-pt-contra-preferring','reproduced'),('fig4h-it-no-bias','reproduced'),('fig4h-pt-more-contra-than-it','reproduced')]
SUMMARY='## Summary\n\n'+FAIL+'\n\n| Claim | Outcome |\n|---|---|\n'+'\n'.join(f'| {a} | {b} |' for a,b in OUT)+'''
| fig1d-delay-inhibition-ipsi-bias, fig1d-sample-inhibition-smaller, fig5b-pt-delay-activation-contra-bias, fig5b-pt-sample-activation-contra-bias, ed6b-pt-dose-response, ed6d-it-activation-inconsistent, ed3e-high-power-contra-licking, ed3g-vm1-whisker-not-licking, ed7-pt-activation-persistent, ed3-anatomy-it-pt-separate | blocked: data missing |

**How the analysis differs from the paper's.** Details the paper leaves open (lick early trials, trials with
light, the length of the response epoch, the imaging frames compared) follow the authors' scripts in alm-1
and alm-2, with the other readings shown. The rules for a time course that "emerges" and "increases", for a dynamic
population, for large differences and for suppression are those of the claims file. The evoked peak of the tagged neurons, 1 ms each side of the
highest bin, is a choice made here. Distances between imaged cells are in pixels, as the field size is not given.

**What was found about the datasets.**

- alm-1 and 000010 hold the same 99 recording sessions, and alm-2 and 000010 the same 59 fields of view.
- 000010 does not mark the trials in which test light was given, so an analysis of its control trials includes
  them. It also lists each PT and IT neuron twice, leaves out the 39 units of intermediate width, lacks some
  spikes (none in a trial analysed here), places the tagging light at the delay onset for 1.3 s where the traces
  show 1 ms pulse pairs, and gives no imaging depth. Its image masks have rows and columns swapped.
- Two sessions restart their clock half way; in 000010 the spikes of the overlapping times cannot be assigned to
  a trial with certainty.
- In alm-1 the NWB files of six mice have no light trace although the MATLAB files do (three were opened here),
  and PhotostimulationType has codes its description does not give.
- The deposited waveforms do not give the paper's split between fast-spiking and intermediate units at 0.35 ms.
- Neurons that failed the collision test are not labelled.
- No deposit holds the photoinhibition or photoactivation behaviour, whisker tracking or histology.
- The Results exchange two groups of Fig. 2d, and call a third of the labelled neurons "approximately a quarter".
'''
PY
cd  R=$TMPDIR/b
$TMPDIR/v/bin/python $R/build.py entries/li-2015/reproduce_li_2015.ipynb
cat > entries/li-2015/requirements.in <<'E'
aiohttp
fsspec
h5py
matplotlib
numpy
pandas
remfile
requests
scipy
E
cat > entries/li-2015/entry.yaml <<'E'
schema_version: 1
name: li-2015
type: reproduction
title: A motor cortex circuit for motor planning and movement (Li et al. 2015)
description: Tests the findings of Li, Chen, Guo, Gerfen and Svoboda (2015) on the three deposits of
  their data, DANDI 000010, CRCNS alm-1 and CRCNS alm-2, which hold the silicon probe recordings from
  the anterior lateral motor cortex of 19 mice and the two-photon imaging of 4 mice. It covers task
  performance, trial-type selectivity of single neurons and of the population, tagged pyramidal tract
  and intratelencephalic neurons, and the preference and spatial arrangement of imaged neurons, and it
  compares the deposits. The optogenetic behaviour and the anatomy are not in any of them.
license: Apache-2.0
notebooks:
- path: reproduce_li_2015.ipynb
  title: Reproducing Li et al. (2015) from DANDI 000010, CRCNS alm-1 and CRCNS alm-2
  runtime_minutes: 9
helpers:
- alm.py
related:
- id: dandi:000010/0.220126.1905
  relation: uses_data
- id: crcns:alm-1/unversioned
  relation: uses_data
- id: crcns:alm-2/unversioned
  relation: uses_data
- id: doi:10.1038/nature14178
  relation: reproduces
E
rm -rf entries/li-2015/__pycache__
python tools/entry.py lock entries/li-2015 2>&1 | tail -5
grep -rn "measured" tools/*.py tests | grep -v "^tools/build_site" | head; date -u
(time python tools/entry.py all entries/li-2015) 2>&1 | tail -25; date -u
```

```
wrote li-2015/requirements.lock.txt (Python 3.13, with hashes)
tests/test_entry_tool.py:262:def test_measured_may_hold_one_value_per_expected_value(repo):
tests/test_entry_tool.py:263:    attempt = {**ATTEMPT, "outcomes": [{**ATTEMPT["outcomes"][0], "measured": [0.65, 0.23]},
Mon Dec 28 17:10:03 UTC 2026
error: entries/li-2015/entry.yaml: (top level): Additional properties are not allowed ('python' was unexpected)
error: entries/li-2015/reproduce_li_2015.ipynb: neither the notebook nor a helper names version unversioned of dataset alm-1, which entry.yaml pins
error: entries/li-2015/reproduce_li_2015.ipynb: neither the notebook nor a helper names version unversioned of dataset alm-2, which entry.yaml pins
3 error(s)

real	0m3.562s
user	0m3.426s
sys	0m0.135s
Mon Dec 28 17:10:06 UTC 2026
```

**Agent calls Bash**

```bash
git status 2>&1 | head -3; grep -n "^python" entries/*/entry.yaml | head; grep -n "'python'\|\"python\"" tools/entry.py | head; grep -n "names version" -B22 tools/entry.py | head -60
```

```
fatal: not a git repository (or any of the parent directories): .git
entries/li-2015/entry.yaml:12:python: "3.13"
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
511:    if entry.get("python"):
512:        return str(entry["python"])
646:    python = venv / "bin" / "python"
680:        {"entry": entry["name"], "python": python_of(entry_dir), "results": results}, indent=1) + "\n")
225-    versions = {d: v for d, _, v in used}
226-    if entry.get("type") in ("orientation", "reproduction"):
227-        if not dandisets:
228-            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
229-        for d, v in versions.items():
230-            if not v:
231-                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
232-    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())
233-
234-    for name in [n for n in listed if n in present]:
235-        path = entry_dir / name
236-        nb = nbformat.read(path, as_version=4)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i '/^python: "3.13"$/d' entries/li-2015/entry.yaml
python - <<'E'
p='entries/li-2015/alm.py'; s=open(p).read()
s=s.replace('DANDISET, VERSION = "000010", "0.220126.1905"\n','DANDISET, VERSION = "000010", "0.220126.1905"\nCRCNS_VERSION = "unversioned"  # CRCNS does not version alm-1 and alm-2; the notebook prints the MD5 sums\n')
open(p,'w').write(s)
import os
p=os.environ['TMPDIR']+'/b/cells.py'; s=open(p).read()
s=s.replace('print("CRCNS files read, with the MD5 the data set lists for them:")','print("DANDI version", alm.VERSION, "; CRCNS version", alm.CRCNS_VERSION)\nprint("CRCNS files read, with the MD5 the data set lists for them:")')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/b/build.py entries/li-2015/reproduce_li_2015.ipynb
(time python tools/entry.py all entries/li-2015) 2>&1 | tail -15; date -u; ls executed/li-2015
```

```
[36mCell[39m[36m [39m[32mIn[5][39m[32m, line 25[39m
[31m    [39m[31mprint("[39m
          ^
[31mSyntaxError[39m[31m:[39m unterminated string literal (detected at line 25)



0 error(s)
FAIL  reproduce_li_2015.ipynb  (426 s)

real	7m14.515s
user	3m2.818s
sys	0m32.678s
Mon Dec 28 17:17:32 UTC 2026
result.json
[This command modified 1 file you've previously read: entries/li-2015/alm.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; python - <<'E'
s=open('cells.py').read()
s=s.replace('print("\nMice whose','print("\\\\nMice whose')
s=s.replace('.values[0].tolist())\nx = img[img.data == "alm-2"][~same]','.values[0].tolist())\nx = img[img.data == "alm-2"][~same]')
open('cells.py','w').write(s)
E
$TMPDIR/v/bin/python build.py $OLDPWD/entries/li-2015/reproduce_li_2015.ipynb
cat > $TMPDIR/q4.py <<'E'
import sys,pickle,nbformat,ast,os; sys.path.insert(0,'entries/li-2015')
nb=nbformat.read('entries/li-2015/reproduce_li_2015.ipynb',4); cc=[c.source for c in nb.cells if c.cell_type=='code']
for c in cc: ast.parse(c)
import alm,numpy as np,collections
from concurrent.futures import ProcessPoolExecutor
np.set_printoptions(legacy="1.25")
if __name__=='__main__':
    T=os.environ['TMPDIR']; crcns=pickle.load(open(T+'/crcns.pkl','rb')); dandi=dandi_raw=pickle.load(open(T+'/dandi2.pkl','rb'))
    mat_light={}
    with ProcessPoolExecutor(3) as ex:
        for q in ex.map(alm.load_mat_light,["ANM218453","ANM218457","ANM210862"]): mat_light.update(q)
    exec([c for c in cc if c.startswith('photo =')][0])
E
time $TMPDIR/v/bin/python $TMPDIR/q4.py | cut -c1-600
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/q4.py", line 3, in <module>
    for c in cc: ast.parse(c)
                 ~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/ast.py", line 50, in parse
    return compile(source, filename, mode, flags,
                   _feature_version=feature_version, optimize=optimize)
  File "<unknown>", line 25
    print("
          ^
SyntaxError: unterminated string literal (detected at line 25)

real	0m0.200s
user	0m0.140s
sys	0m0.037s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; grep -n "Mice whose" -B2 cells.py | cut -c1-120; v=$TMPDIR/v/bin/python; $v build.py entries/li-2015/reproduce_li_2015.ipynb; time $v $TMPDIR/q4.py | cut -c1-600
```

```
227-print("Sessions with 5 or more trials labelled as light on axons but no light in the trace:",
228-      {s["name"]: n for s in crcns for n in [sum(len(s["pulse_on"][i]) == 0 for i in np.flatnonzero(np.isin(s["stim"
229:print("\nMice whose NWB files have no light trace, from the MATLAB files (PhotostimulationType, whose description gi
Traceback (most recent call last):
  File "/tmp/claude-1001/q4.py", line 3, in <module>
    for c in cc: ast.parse(c)
                 ~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/ast.py", line 50, in parse
    return compile(source, filename, mode, flags,
                   _feature_version=feature_version, optimize=optimize)
  File "<unknown>", line 25
    print("
          ^
SyntaxError: unterminated string literal (detected at line 25)

real	0m0.175s
user	0m0.150s
sys	0m0.028s
Shell cwd was reset to
```

**Agent**

It was a single backslash in the source, not a real newline. Fixing that.

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -i '229s/print("\\nMice/print("\\\\nMice/' cells.py; sed -n 229p cells.py | cut -c1-40; v=$TMPDIR/v/bin/python; $v build.py entries/li-2015/reproduce_li_2015.ipynb; time $v $TMPDIR/q4.py | cut -c1-700
```

```
print("\\nMice whose NWB files have no l
Light labels against the power trace (alm-1): {'no light trace in the NWB file': 23, 'PT axons, trials with a trace': 4010, 'PT axons, light in the trace': 3921, 'IT axons, trials with a trace': 3017, 'IT axons, light in the trace': 2922, 'no light, trials with a trace': 14476, 'no light, light in the trace': 0}
Tagging pulses: median width 1.00 ms, interval in a pair 11.0 ms, between pairs 489 ms after the second pulse
DANDI photostim_start_time: -0.00 s from the delay onset, lasting 1.30 s; sessions with none: 24
Sessions with 5 or more trials labelled as light on axons but no light in the trace: {'ANM214427_20130805': 76, 'ANM214429_20130805': 108}

Mice whose NWB files have no light trace, from the MATLAB files (PhotostimulationType, whose description gives 0, 1, 2 and NaN):
  ANM218453 code 0: 823 trials, 0 with light
  ANM218453 code 2: 22 trials, 22 with light; median 20 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 22.7 mW
  ANM218453 code 3: 100 trials, 100 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 22.7 mW
  ANM218453 code 4: 104 trials, 104 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.6 to 22.7 mW
  ANM218453 code 5: 97 trials, 97 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 22.7 mW
  ANM218453 code none: 420 trials, 419 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.6 to 22.7 mW
  ANM218457 code 0: 1035 trials, 0 with light
  ANM218457 code 2: 114 trials, 112 with light; median 20 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 47.1 mW
  ANM218457 code 3: 60 trials, 60 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 22.7 mW
  ANM218457 code 4: 67 trials, 67 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 47.1 mW
  ANM218457 code 5: 67 trials, 66 with light; median 8 pulses of 1.0 ms, interval 11 ms, peak power 22.7 to 47.1 mW
  ANM218457 code none
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
(time python tools/entry.py all entries/li-2015) 2>&1 | tail -8; date -u; ls executed/li-2015; cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for x in nb.cells:
    if x.cell_type=='code':
        print('\n#####',x.metadata.get('tags') or x.source[:60].replace('\n',' '))
        for o in x.outputs: print(o.get('text',''),end='')
E
$TMPDIR/v/bin/python $TMPDIR/dump.py executed/li-2015/reproduce_li_2015.ipynb > $TMPDIR/b/new.txt; diff <(sed 's/np\.str_(\([^)]*\))/\1/g;s/np\.float64(\([^)]*\))/\1/g' $TMPDIR/b/out.txt) $TMPDIR/b/new.txt | cut -c1-260 | head -90
```

```
Installed kernelspec registry-li-2015 in executed/li-2015/.venv/share/jupyter/kernels/registry-li-2015
0 error(s)
pass  reproduce_li_2015.ipynb  (486 s)

real	8m15.563s
user	5m50.739s
sys	0m37.765s
Mon Dec 28 17:26:51 UTC 2026
reproduce_li_2015.ipynb
result.json
3,4c3,4
< electrophysiology: 99 alm-1 and 99 DANDI sessions, 282 s
< imaging: 59 alm-2 and 59 DANDI fields of view, 415 s
---
> electrophysiology: 99 alm-1 and 99 DANDI sessions, 278 s
> imaging: 59 alm-2 and 59 DANDI fields of view, 403 s
6a7
> DANDI version 0.220126.1905 ; CRCNS version unversioned
108a110
>   455903de0b4efbbe3b6702d096001fd0 alm-1 data_structure_ANM210862.tar.gz
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b/fix.py <<'E'
p='text.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('With 1 or 10\nerror trials all signs hold and one value lies outside its tolerance.','With 1 or 10\nerror trials all signs hold and one or two values lie outside their tolerance.')
r("The paper's 61.1 ms is matched at 3 to 5 or 6 s.d., depending on the hold time and on whether each mouse\ngives a mean or a median.","The paper's 61.1 ms is matched at some levels between 2 and 6 s.d., depending on the hold time and on whether each\nmouse gives a mean or a median.")
r('(24% within 60 ms before the\ncue at 3 s.d.)','(24% in a 60 ms\nwindow before the cue at 3 s.d.)')
open(p,'w').write(s)
E
cd $TMPDIR/b && python fix.py; grep "^     [ab]  *6 \|^     [ab]  *2 " new.txt; cd - >/dev/null
$TMPDIR/v/bin/python $TMPDIR/b/build.py entries/li-2015/reproduce_li_2015.ipynb
cat > $TMPDIR/b/rec.py <<'PY'
import yaml,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from text import FAIL,OUT
NB='reproduce_li_2015.ipynb'
SC="Lick early trials are left out, trials with light are left out, the response epoch is 1.3 s, and only trials between a unit's first and last spike count, as in the authors' script (alm-1, analysis_compile_all_data.m). The paper does not give these details; the other readings are shown."
IMG="Trials, frames, F0 and bins follow the authors' script (alm-2, fcn_analyzeROI.m), one combination of the details the Methods leave open; the claims file's readings are shown beside it."
CUT="Peak of the latency histogram taken as 1 ms each side of its highest 0.25 ms bin, a choice made here; other widths are shown."
PX="Distances are in pixels. The field size (400 or 600 um) is in neither deposit, so fields of different size are pooled in pixels."
O=[]
def o(c,out,notes,dev=(),meas=None,assumed=False,by=None,tag=True):
    d=dict(claim=c,outcome=out)
    if by: d['blocked_by']=by
    if tag: d['notebook']=NB; d['output']='claim:'+c
    if meas is not None: d['measured']=meas
    d['notes']=notes
    if dev: d['deviations']=list(dev)
    if assumed: d['assumed']=True
    O.append(d)
rep,par,no,bl='reproduced','partially_reproduced','not_reproduced','blocked'
o('behaviour-performance',rep,"Mean over the 19 electrophysiology mice, trials without light, no-lick trials kept (readings a, i, x), 75.8% correct and 14.0% early licks. Pooled trials match too (76.8% and 12.6%). The mean over sessions does not (76.3% and 10.9%). DANDI gives 77.1% and 14.0%. Early licks range from 2.2% to 73.1% between mice. The four imaging mice perform at 77.9% to 84.3%; lick early trials are not marked there, so that part is untested on them. All 23 mice together, 76.9% correct.",
  ["The deposits hold 23 of the paper's 42 task mice.","The paper does not say how the mean is taken or which trials enter; the readings are shown and several match."],[75.8,14.0])
o('fig1d-delay-inhibition-ipsi-bias',bl,"No deposit has mice with photoinhibition of ALM. The light in the 99 electrophysiology sessions is for tagging axons, or is test light without a description, and the imaging sessions have none. The paper's data statement gives doi:10.6080/K0RF5RZT, which is not the DOI of alm-1 or alm-2.",by='data_missing',tag=False)
o('fig1d-sample-inhibition-smaller',bl,"As fig1d-delay-inhibition-ipsi-bias, on which it depends.",by='data_missing',tag=False)
o('units-classification',par,"Units, sessions and mice match, and the labels in alm-1 give 124 fast-spiking, 1,245 pyramidal and 39 unclassified units, exactly the paper's counts. Trough-to-peak widths of the deposited mean waveforms give 158 units under 0.35 ms, 9 from 0.35 to 0.45 and 1,241 over 0.45. 34 of the 39 unclassified units have widths under 0.35 ms and 4 pyramidal ones lie just under 0.45. The fast-spiking units end at 0.282 ms, so a limit near 0.28 ms, not 0.35, would separate them. DANDI has 1,369 units, without the 39. Measured values are by width.",
  ["Widths are measured on a cubic spline through the deposited mean waveforms; on the sample points alone the counts are 158, 5 and 1,245.","The other electrophysiology claims use the labels, not the widths."],[1408,99,19,158,1241,9])
o('fig2-selective-fraction',rep,"912 of 1,245 (73.3%), the paper's count. The other readings give 847 to 989, all within tolerance; DANDI gives 930. With trial types shuffled within session 12.8% pass.",[SC],[912,0.733])
o('fig2d-preparatory-perimovement',rep,"219 preparatory only, 389 both and 304 peri-movement only, exactly reading (b), the bars of Fig. 2d. Reading (a), the text, holds under no reading of the trials. DANDI gives 229, 397 and 304.",[SC,"The text and Fig. 2d disagree on the two larger groups; the figure is right."],[219,389,304])
o('fig2c-selectivity-time-course',rep,"Neurons selective in 200 ms windows go from 55 before the sample (57 expected by chance) to 229 at its end, from 282 to 359 through the delay, and peak at 517, 0.20 s after the cue. The population selectivity goes from at most 0.21 to 1.06-1.23 spikes/s, then from 1.32-1.43 to 2.16-2.34, and peaks at 0.17 to 0.20 s. Both hold in 10 of 10 random draws, for 10 trials of each type and for 10 in all, and in DANDI.",
  [SC,"Neurons need more than 15 correct trials of each type (alm-1, analysis_ALM_population_selectivity.m), which leaves 1,133 pyramidal and 848 selective neurons.","The 10 screening trials are drawn at random, a standard choice; the paper does not say which they are."])
o('fig2c-population-dynamics',rep,"The mean correlation with the response at the cue is below 0.5 in the sample epoch and the first half of the delay and higher in the second half in all 24 readings, on alm-1 and on DANDI. The second half of the delay ranges from -0.04 to 0.72 over the readings (about 0.4 in the paper). The population selectivity stays above 0.97 spikes/s from the end of the sample to the cue.",
  [SC,"The paper gives no number or threshold; the rule is the claims file's."])
o('ed2c-error-trials-predict-choice',rep,"Reading (b), at least 5 error trials of each type, 592 neurons, r = -0.098, -0.480 and -0.443 (P = 0.017, 2e-35 and 8e-30); 58% and 64% of neurons have opposite signs in the delay and response epochs. The authors' script (more than 10 correct and 5 error trials of each type, values limited to 15) gives -0.129, -0.465 and -0.427 over 496 neurons. With 1 error trial (a) or 10 (c) every r is negative and one or two values are outside tolerance. In the sample epoch only 52% of neurons switch.",
  [SC,"The paper does not say how neurons were left out; readings with 1, 5 and 10 error trials are shown, and one matches."],[-0.098,-0.48,-0.443])
o('fig2e-equal-contra-ipsi',rep,"427 contra-preferring and 485 ipsi-preferring, the paper's counts; bootstrap P = 0.97 for a contra majority. The two-sided binomial test, a variant, gives P = 0.059, and below 0.05 in some other readings, towards ipsi.",[SC],[427,485])
o('ed1-no-population-contra-bias',rep,"Over the three epochs (window i, which decides) the mean difference is 0.090 spikes/s for selective neurons (P = 0.44) and 0.061 for all pyramidal neurons (P = 0.48). In the last 570 ms before the cue it is 0.46 (P = 0.024) and 0.36 (P = 0.016), a significant contra bias; from 570 ms before the cue to the end of the response it is about 0.01 (P = 0.96 and 0.90).",
  [SC,"The readings of the window differ; window (i) decides by the criterion."])
o('contra-ipsi-selectivity-forms',rep,"Contra-preferring neurons are 122 of 228 (53.5%) in the top quarter of differences and 48 of 92 (52.2%) in the top tenth, a slight majority that does not differ from one half (binomial P = 0.32 and 0.75). On non-preferred trials 74.0% of ipsi-preferring and 62.3% of contra-preferring neurons fire below their rate before the sample (Fisher P = 0.0002), under every baseline.",
  [SC,"The paper defines neither large differences nor contra-suppression; the claims file's readings are used."])
o('ed1-fast-spiking-properties',rep,"Baseline in the last 0.4 s before the sample, mean 8.97 against 3.95 Hz and median 6.51 against 2.37. Selectivity (i), relative to the rate, mean 0.138 against 0.230 and median 0.105 against 0.166, lower in fast-spiking neurons, also among neurons of similar rate. Selectivity (ii), in spikes/s, mean 2.29 against 1.53 and median 1.25 against 0.61, higher. 80% of fast-spiking and 73% of pyramidal neurons are selective. Question for the authors, which measure is meant by less selective (Methods, Electrophysiology data analyses; Extended Data Fig. 1b to e).",
  [SC,"Assumed that less selective means relative to the firing rate (reading i), because the paper compares cell types by per cent spike rate modulation (Fig. 3f, j) and a raw difference grows with the rate. Under reading (ii) only the baseline part holds."],assumed=True)
o('tagging-counts',par,"45 PT and 27 IT neurons are labelled in both deposits, as in the paper. The neurons that failed the collision test (22 and 106) and those that could not be tested (6 and 1) have no label.",
  ["The counts come from the labels, as the criterion says; the collision test has no numerical rule in the paper."])
o('antidromic-latencies',par,"First pulses, spikes in the evoked peak (a, iii), collisions left out. Mean latency PT 2.67 and IT 4.56 ms, rank-sum P = 5e-08, both within tolerance. Mean jitter PT 0.13 and IT 0.26 ms with a peak 1 ms each side, 0.12 and 0.22 at 0.75 ms (within tolerance). With the first spike within 10 ms (i) latencies are 2.77 and 4.50 and jitters 0.63 and 0.89; within 20 ms (ii) 5.29 and 6.45. The four values of the groups that failed the collision test cannot be tested, as these neurons are not labelled. Question for the authors, which pulses and spikes the latency and jitter are taken from.",
  ["Assumed that only spikes in the evoked peak count (reading iii), as the other readings give jitters several times the paper's. "+CUT,"Pulse times of 8 IT neurons (ANM218453, ANM218457) come from the MATLAB files of alm-1, as the NWB files lack the light trace; trials with undocumented codes 3 to 5 and the uncoded ones without a mark differ in number of pulses, and codes 2 to 5 are used."],assumed=True)
o('ed5g-it-second-pulse-jitter',rep,"Evoked peak (iii), mean jitter 0.277 ms after the first and 0.226 after the second pulse, lower in 17 of 23 IT neurons (Wilcoxon P = 0.065); with at least 10 evoked spikes 0.281 and 0.207, 15 of 19 (P = 0.018). It holds for peaks of 0.5 to 2 ms each side. First spike within 10 ms (i), 0.918 and 1.150, lower in 14 of 25, so partially by that reading. 7 of the 17 neurons are from one mouse.",
  ["Assumed that jitter is taken over spikes in the evoked peak (reading iii), because reading (i) gives 0.89 ms where the paper reports 0.2 ms. "+CUT,"4 of the 27 IT neurons have fewer than 2 evoked spikes after one of the pulses and are left out."],assumed=True)
o('fig3e-pt-it-both-activity-types',rep,"PT 7 preparatory only, 16 both, 15 peri-movement only; IT 5, 13 and 5, the counts that fit the paper's bars. DANDI gives 7, 15, 16 and 8, 12, 3.",[SC])
o('fig3f-pt-contra-preferring',rep,"PT 24 of 38 (63.2%), bootstrap P = 0.031; IT 10 of 23 (43.5%), P = 0.74. The bars of the insets are 0.632 and 0.435. The PT result is not robust. A two-sided binomial test gives P = 0.14, all 45 PT neurons give P = 0.087, a 1.5 s response epoch gives P = 0.072, and one of eight mice has 2 contra and 7 ipsi.",[SC])
o('fig3f-pt-contra-selectivity',no,"The PT part holds and the contrast with all task-selective neurons does not. Selective neurons, 570 ms before the cue to the cue. PT P = 0.027 with 37%, 35% and 33% modulation (denominators x, y, z); IT P = 0.055 with -22%, -20% and -22%; all 912 task-selective neurons P = 0.024 with 9%, 10% and 10%, where the paper has 8% and P = 0.13. That P is 0.022 to 0.041 in this window under every reading. In window (ii), to the end of the response, it is not significant but PT is not either (P = 0.068). None of the 64 combinations on alm-1 gives the three tests. Two of the four on DANDI do, but there trials with unmarked test light count as control trials, and the PT modulation is 23% to 26%. By the strict rule the onset is 310 ms before the cue (window centre); with gaps of up to 50 ms allowed it is 570 ms. A window from -0.57 s to about 0.5 s after the cue gives P = 0.011, 0.27 and 0.15. Question for the authors, the window and the denominator of the modulation and test, and the rule for the onset.",
  [SC,"The paper does not give the window of the test, the denominator of the modulation or the rule for the onset; the claims file's readings are all shown."],[310,35,-20,10])
o('reaction-time',bl,"Run under every reading on 12,635 correct trials of 19 mice. The mean across mice depends on the threshold, from 35 ms at 2 s.d. of the signal before the cue to 141 ms at 20 s.d. (paper 61.1 +/- 10.5). It is within tolerance at some levels between 2 and 6 s.d. At levels crossed by chance in fewer than 5% of 60 ms windows before the cue, the median matches at 5 s.d. held for 5 ms (70 ms) and the mean at none. Fixed levels give 86 ms or more. No property of the signal picks one level, and the outcome changes with it. Question for the authors, how movement onset was detected in the photodiode trace, in which mice, and whether each mouse gives a mean or a median.",
  ["Blocked because any choice of threshold would be arbitrary; every reading is in the notebook."],by='methods_underspecified')
o('imaging-task-related',rep,"4,706 cells pass the 5% filter, exactly as in the paper, and 2,741 are task-related (58.2%). Readings with a 3 s response epoch are also within tolerance; shorter ones give down to 1,844. With each trial's bins rotated in time 0.1% pass. DANDI gives the same counts.",[IMG],[4706,2741,0.582])
o('imaging-trial-type-selective',rep,"1,574 of 2,741 (57.4%). Reading (a), the mean over the three epochs, matches; reading (b), any epoch, gives more cells and no match.",[IMG],[1574,0.574])
o('imaging-overall-contra-majority',rep,"970 of 1,574 (61.6%). All four mice have a contra majority. Every combination gives 59% to 66%.",[IMG],[970,0.616])
o('fig4f-both-types-every-fov',rep,"59 fields from 4 mice, each with both types. Two fields have a single cell of the rarer type; with some other readings up to 5 fields lack a type.",[IMG],[59,4])
o('fig4f-nearest-neighbour-not-clustered',no,"With the script's cells, probability 0.558 against 0.532 shuffled within fields among selective cells (P = 0.035) and 0.235 against 0.218 among all cells (P = 0.043); shuffled across fields P = 0.018 and 0.020. Paper P = 0.34. The effect is small and comes mainly from one mouse (an022, P = 0.003 and 0.006; the others 0.14 to 0.44). Of 14 other cell sets whose counts match the paper's within tolerance, 10 give P < 0.05 within fields for each version. Question for the authors, which cells and which shuffle the test used.",
  [IMG,"Assumed that the cells are those of the authors' script, which match the paper's counts to within one; no script for this test is in alm-2. Under 4 of 14 other sets the test within fields is not significant.",PX],assumed=True)
o('fig4f-nearest-same-type-distance-chance',no,"With the script's cells, mean distance 64.9 pixels against 66.2 shuffled within fields (P = 0.041) and median 53.9 against 55.5 (P = 0.040); across fields P = 0.017 and 0.023. Paper P = 0.61. The difference is 2% to 3%, and the P values are close to the limit. Of 14 other matching cell sets, 8 give P < 0.05 for the mean and 3 for the median. The question to the authors is that of fig4f-nearest-neighbour-not-clustered.",
  [IMG,"Assumed that the cells are those of the authors' script, as in fig4f-nearest-neighbour-not-clustered. Most other sets give no significant difference in the median.",PX],assumed=True)
o('fig4g-quarter-selective',rep,"At 450 to 700 um, 509 PT cells with 178 selective and 518 IT cells with 173 selective. The script's rule, deeper than 450 um, gives 530, 182, 526 and 174; the two selective counts are the paper's. The fractions are 33% to 35%, a third and not a quarter. DANDI has no depth; its labelled cells at all depths are 530 PT and 843 IT.",[IMG],[509,518,178,173])
o('fig4h-pt-contra-preferring',rep,"120 of 178 (67.4%), P = 4e-06; with the script's depth rule 122 of 182, the paper's numbers. P < 0.001 in every reading. The three mice with labelled PT cells all have a contra majority.",[IMG],[120,0.674])
o('fig4h-it-no-bias',rep,"82 of 173 (47.4%), P = 0.54; with the script's depth rule 83 of 174, the paper's numbers, P = 0.60. No reading gives P < 0.05. Two mice have a contra majority and two an ipsi majority.",[IMG],[82,0.474])
o('fig4h-pt-more-contra-than-it',rep,"67.4% against 47.4%, chi-squared P = 1.5e-04 (2.3e-04 with continuity correction), and higher in each of the three mice with both labels. With some other cell sets P is 0.001 to 0.01. At all depths, the only selection possible in DANDI, P = 0.004.",[IMG])
o('fig5b-pt-delay-activation-contra-bias',bl,"No deposit has the photoactivation behaviour of Sim1 mice. The one Sim1 x ChR2 mouse in the electrophysiology (ANM218693) is a recording mouse with undocumented light.",by='data_missing',tag=False)
o('fig5b-pt-sample-activation-contra-bias',bl,"As fig5b-pt-delay-activation-contra-bias, on which it depends.",by='data_missing',tag=False)
o('ed6b-pt-dose-response',bl,"As fig5b-pt-delay-activation-contra-bias, on which it depends.",by='data_missing',tag=False)
o('ed6d-it-activation-inconsistent',bl,"No deposit has the photoactivation behaviour of Tlx mice. Two recording mice of that cross (ANM218453, ANM218457) have test light whose codes are not described; the claim needs several mice at several powers with control trials meant for comparison.",by='data_missing',tag=False)
o('ed3e-high-power-contra-licking',bl,"The photoactivation behaviour of trained and untrained mice is in no deposit.",by='data_missing',tag=False)
o('ed3g-vm1-whisker-not-licking',bl,"Neither the photostimulation of the vibrissal motor cortex nor whisker tracking is in any deposit.",by='data_missing',tag=False)
o('ed7-pt-activation-persistent',bl,"The claim needs 2 mice, 8 sessions and 91 neurons with sample epoch stimulation of PT neurons. The deposits have one mouse with ChR2 in PT neurons by breeding (ANM218693, 3 sessions, 59 units), and no description of its light.",by='data_missing',tag=False)
o('ed3-anatomy-it-pt-separate',bl,"No histology is in any deposit.",by='data_missing',tag=False)
F=[('data_missing',"The photoinhibition behaviour (Fig. 1), the photoactivation behaviour (Fig. 5, Extended Data Figs 3 and 6), the recordings of Extended Data Fig. 7, the whisker tracking and the anatomy are in none of DANDI:000010, CRCNS:alm-1 and CRCNS:alm-2. The paper's data statement gives doi:10.6080/K0RF5RZT, which is neither alm-1 (10.6080/K0MS3QNT) nor alm-2 (10.6080/K04M92GX)."),
('data_missing',"Neurons that were light activated and failed the collision test (22 and 106 in the paper), or could not be tested, are not labelled in alm-1 or 000010."),
('metadata_error',"DANDI:000010 does not mark the trials in which test light was given (4,756 in alm-1, tagged discard; 9 are marked in 000010), so 1,443 correct trials with test light pass as control trials."),
('metadata_error',"DANDI:000010 gives the tagging light as one event at the delay onset lasting 1.3 s. The power traces show pairs of 1 ms pulses 11 ms apart through the trial."),
('other',"DANDI:000010 lists each of the 72 PT and IT neurons twice, once as PT or IT and once as Pyr, with the same spike times (1,441 rows for 1,369 units), and leaves out the 39 units of intermediate width."),
('data_missing',"Some spikes of alm-1 are absent from DANDI:000010 (514,277 of 7,398,033 over 1,369 units), none of them in a trial analysed here. No spike is only in 000010."),
('format_error',"In DANDI:000010 the image masks of the ROIs have rows and columns swapped against the pixel lists of alm-2 (all 5,215 ROIs)."),
('metadata_insufficient',"DANDI:000010 has no imaging depth, so the layer 5 selection of Fig. 4g and h cannot be made from it. Neither 000010 nor alm-2 says which fields are 400 and which 600 um wide."),
('format_error',"Two sessions (sub-214429_ses-20130806 and sub-219031_ses-20131024) restart their clock half way, so trial times overlap. alm-1 gives a trial number for every spike; in 000010 the spikes of the overlapping times cannot be assigned with certainty."),
('data_missing',"In alm-1 the NWB files of six mice (ANM210861 to 210863, 218453, 218457, 218693) have no light trace. The MATLAB files of the three opened here (ANM210862, 218453, 218457) have it."),
('metadata_insufficient',"PhotostimulationType in the alm-1 MATLAB files has codes 3, 4 and 5 (ANM218453 and ANM218457) that the description, which lists 0, 1, 2 and NaN, does not give."),
('metadata_error',"In alm-1, ANM210862_20130627 has 43 trials coded as without light that have light, and 44 coded otherwise that have none. In ANM214427_20130805 and ANM214429_20130805, 76 and 108 trials labelled as axonal stimulation have no light in the trace."),
('format_error',"In three alm-1 sessions 1,003 spikes carry a trial number beyond the trial table."),
('code_mismatch',"The mean waveforms in alm-1 do not give the paper's cell types at its limits. 158 units, not 124, have a trough-to-peak interval under 0.35 ms, and 34 of the 39 units labelled intermediate are among them; the labelled fast-spiking units end at 0.282 ms."),
('metadata_error',"The alm-2 metadata give mouse an019 as strain Ai9 with Rosa-lsl-tdtomato, where the paper has four C57Bl/6Crl mice, and it has no labelled PT cell. The sample epoch of the imaging sessions is 1.2 s, where the Methods give 1.3 s."),
('metadata_insufficient',"Lick early trials are not marked in the imaging sessions of either deposit."),
('paper_inconsistency',"The Results give 389 neurons with peri-movement activity only and 304 with both; the data and Fig. 2d have 389 with both and 304 with peri-movement only."),
('paper_inconsistency',"The Results call the selective labelled neurons approximately a quarter; the printed counts (182 of 534 and 174 of 542) and the data are a third."),
('methods_unavailable',"Question for the authors on Fig. 3f, j. Over which window were the spike rate modulation and its t-test taken, by which rate was the difference divided, and by which rule does selectivity start 570 ms before the cue? In the 570 ms before the cue all task-selective neurons are contra-selective at P = 0.024, where the paper has P = 0.13."),
('methods_unavailable',"Question for the authors on the reaction time of 61.1 ms. How was movement onset detected in the photodiode trace (threshold, filtering), in which mice, and is each mouse's value a mean or a median?"),
('methods_unavailable',"Question for the authors on the spatial tests of Fig. 4f. Among which cells is the nearest neighbour sought, are labels shuffled within fields or across them, and are distances in um? The test is not in the scripts of alm-2, and with the script's cells it gives P = 0.035 to 0.043 (paper 0.34) for the neighbours and 0.040 to 0.041 (paper 0.61) for the distances."),
('methods_unavailable',"Question for the authors on antidromic latency and jitter. Which pulses of a pair and which spikes count, and how was the evoked peak delimited? The assumption here is spikes within 1 ms of the peak of the latency histogram."),
('methods_unavailable',"Question for the authors on Extended Data Fig. 1. Does less selective, for fast-spiking neurons, refer to selectivity relative to the firing rate? In spikes/s they are more selective."),
]
rec=dict(schema_version=3,id='li-2015-03',datasets=[dict(archive='dandi',id='000010',version='0.220126.1905',doi='10.48324/dandi.000010/0.220126.1905',relation='primary'),
 dict(archive='crcns',id='alm-1',version='unversioned',doi='10.6080/K0MS3QNT',relation='primary'),dict(archive='crcns',id='alm-2',version='unversioned',doi='10.6080/K04M92GX',relation='primary')],
 paper='doi:10.1038/nature14178',date='2026-12-28',entry='li-2015',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-14'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52333176997')),
 outcomes=O,findings=[dict(kind=k,statement=s) for k,s in F])
cl=[c['id'] for c in yaml.safe_load(open('claims/li-2015.yaml'))['claims']]
assert sorted(cl)==sorted(x['claim'] for x in O),set(cl)^{x['claim'] for x in O}
O.sort(key=lambda x:cl.index(x['claim']))
lab=dict(OUT)
for x in O:
    if x['claim'] in lab:
        a=lab[x['claim']]; assert a.replace(' ','_').startswith(x['outcome']) and ('assumption' in a)==bool(x.get('assumed')),x['claim']
yaml.safe_dump(rec,open('attempts/li-2015-03.yaml','w'),sort_keys=False,allow_unicode=True,width=100)
NAME={'behaviour-performance':'Performance 78.4%, about 13% early responses','units-classification':'1,408 units; 124 fast-spiking, 1,245 pyramidal, 39 intermediate by spike width','fig2-selective-fraction':'73% (912 of 1,245) of pyramidal neurons are selective','fig2d-preparatory-perimovement':'219 preparatory only, 389 and 304 with peri-movement activity','fig2c-selectivity-time-course':'Selectivity emerges in the sample, grows in the delay, peaks after the cue','fig2c-population-dynamics':'Single neurons are dynamic, population selectivity is stable','ed2c-error-trials-predict-choice':'On error trials activity predicts the lick direction','fig2e-equal-contra-ipsi':'Equal numbers of contra- and ipsi-preferring neurons','ed1-no-population-contra-bias':'No contralateral bias in the overall spike count','contra-ipsi-selectivity-forms':'Large differences are mostly contra, suppression mostly ipsi','ed1-fast-spiking-properties':'Fast-spiking neurons fire more and are less selective','tagging-counts':'Collision test: 45 PT and 27 IT neurons passed, 22 and 106 failed','antidromic-latencies':'Antidromic latencies and jitter of PT and IT neurons','ed5g-it-second-pulse-jitter':'IT neurons have less jitter after a second pulse','fig3e-pt-it-both-activity-types':'PT and IT neurons have preparatory and movement activity','fig3f-pt-contra-preferring':'PT neurons are mostly contra-preferring, IT neurons not','fig3f-pt-contra-selectivity':'Contra-selectivity emerges in PT neurons only','reaction-time':'Reaction time 61.1 ms','imaging-task-related':'58% (2,740) of 4,706 imaged cells are task-related','imaging-trial-type-selective':'57% (1,575) of them are selective','imaging-overall-contra-majority':'61% (971) of these prefer contra','fig4f-both-types-every-fov':'Both types in all 59 fields of view','fig4f-nearest-neighbour-not-clustered':'Nearest neighbours share a preference no more than by chance','fig4f-nearest-same-type-distance-chance':'Distance to the nearest cell of the same type is at chance','fig4g-quarter-selective':'Selective labelled PT (182 of 534) and IT (174 of 542) cells','fig4h-pt-contra-preferring':'PT cells are mostly contra-preferring (67%)','fig4h-it-no-bias':'IT cells are not (48%)','fig4h-pt-more-contra-than-it':'PT cells are more often contra-preferring than IT cells'}
row='\n'.join(f"| {NAME[a]} | {b[0].upper()+b[1:].replace(' (assumption)',', on an assumption')} |" for a,b in OUT)
open('entries/li-2015/README.md','w').write(f'''# Li, Chen, Guo, Gerfen & Svoboda (2015) from DANDI 000010, CRCNS alm-1 and CRCNS alm-2

Tests the findings of [Li et al. (2015)](https://doi.org/10.1038/nature14178) on the three deposits of
their data: [DANDI:000010](https://dandiarchive.org/dandiset/000010/0.220126.1905), which holds both
experiments, [CRCNS:alm-1](https://crcns.org/data-sets/motor-cortex/alm-1), the silicon probe recordings
from 19 mice (Figures 2 and 3), and [CRCNS:alm-2](https://crcns.org/data-sets/motor-cortex/alm-2), the
two-photon imaging of 4 mice (Figure 4). They are two copies of the same recordings, and each recording
counts once.

| Claim | Outcome |
|---|---|
{row}
| Photoinhibition behaviour (Figure 1, two claims) | Blocked: data missing |
| Photoactivation behaviour (Figure 5, Extended Data Figures 3 and 6, six claims) | Blocked: data missing |
| Photoactivation with recordings (Extended Data Figure 7) and anatomy (Extended Data Figure 3) | Blocked: data missing |

{FAIL}

The authors' MATLAB scripts, which are files of alm-1 and alm-2, settle several details the paper leaves
open; the other readings are shown beside them. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/li-2015-03.yaml`](../../attempts/li-2015-03.yaml).

- `reproduce_li_2015.ipynb`: the analysis. It takes about eight minutes, most of it streaming the files.
- `alm.py`: loading each deposit into one form, the comparison of the deposits, and the measures of the
  paper. Other notebooks on these datasets can import it.
''')
PY
python $TMPDIR/b/rec.py && grep -rn -i "rather\|—\|–" attempts/li-2015-03.yaml entries/li-2015/README.md entries/li-2015/*.ipynb entries/li-2015/alm.py entries/li-2015/entry.yaml; python tools/entry.py --help | head -30; python tools/entry.py check entries/li-2015 2>&1 | tail -5; grep -n "attempts" tools/entry.py | head; date -u
```

```
a     2        1  39 +/- 18    False  35 +/- 14     False  0.995       0.499
     a     6        1  81 +/- 29    False  70 +/- 19      True  0.935       0.082
     a     2        5  54 +/- 21     True  51 +/- 16      True  0.980       0.249
     a     6        5  89 +/- 30    False  74 +/- 19     False  0.913       0.024
     b     2        1  38 +/- 18    False  34 +/- 13     False  0.996       0.506
     b     6        1  79 +/- 29    False  69 +/- 19      True  0.936       0.086
     b     2        5  54 +/- 20     True  51 +/- 15     False  0.981       0.249
     b     6        5  87 +/- 29    False  73 +/- 18     False  0.915       0.023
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
[... 26 more lines not kept]
```

**Agent**

Both records pass validation. One garbled sentence to fix, then the final clean run on the finished text, followed by the handover.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/b/rec.py'; s=open(p).read()
a="as the NWB files lack the light trace; trials with undocumented codes 3 to 5 and the uncoded ones without a mark differ in number of pulses, and codes 2 to 5 are used."
assert a in s
s=s.replace(a,"as the NWB files lack the light trace. Trials coded 2 to 5 are used, although codes 3 to 5 are not described; trials without a code are left out.")
open(p,'w').write(s)
E
python $TMPDIR/b/rec.py; rm -rf entries/li-2015/__pycache__
python tools/entry.py all entries/li-2015 2>&1 | tail -3
$TMPDIR/v/bin/python $TMPDIR/dump.py executed/li-2015/reproduce_li_2015.ipynb > $TMPDIR/b/new2.txt; diff $TMPDIR/b/new.txt $TMPDIR/b/new2.txt
python tools/entry.py handover entries/li-2015 2>&1 | tail -15; rm -rf entries/li-2015/__pycache__; ls -la entries/li-2015 executed/li-2015 attempts/li-2015-03.yaml; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fig.py <<'E'
import nbformat,base64,io,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
nb=nbformat.read('executed/li-2015/reproduce_li_2015.ipynb',4); P=[o.data['image/png'] for c in nb.cells if c.cell_type=='code' for o in c.outputs if 'data' in o and 'image/png' in o.data]
f,a=plt.subplots(len(P),1,figsize=(10,3.4*len(P)))
for x,p in zip(a,P): x.imshow(plt.imread(io.BytesIO(base64.b64decode(p)))); x.axis('off')
plt.tight_layout(); f.savefig(sys.argv[1],dpi=70); print(len(P))
E
$TMPDIR/v/bin/python $TMPDIR/fig.py $TMPDIR/figs.png
```

```
Installed kernelspec registry-li-2015 in executed/li-2015/.venv/share/jupyter/kernels/registry-li-2015
0 error(s)
pass  reproduce_li_2015.ipynb  (487 s)
3,4c3,4
< electrophysiology: 99 alm-1 and 99 DANDI sessions, 278 s
< imaging: 59 alm-2 and 59 DANDI fields of view, 403 s
---
> electrophysiology: 99 alm-1 and 99 DANDI sessions, 275 s
> imaging: 59 alm-2 and 59 DANDI fields of view, 402 s
199c199
< 17 readings, 1408 units in alm-1, 1369 in DANDI, 429 s
---
> 17 readings, 1408 units in alm-1, 1369 in DANDI, 430 s
959c959
< 459 s
---
> 460 s
1027c1027
< 479 s
---
[... 25 more lines not kept]
```

```
6
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls executed/li-2015/handover; grep -n "Result:\|reproduced\b" -r executed/li-2015/handover | cut -c1-160 | head; grep -c "claim:" attempts/li-2015-03.yaml; python tools/entry.py check entries/li-2015 | tail -2
```

```
alm.py
li-2015.yaml
reproduce_li_2015.ipynb
executed/li-2015/handover/li-2015.yaml:101:    Reproduced when both values are within tolerance under one combination; partially reproduced when
executed/li-2015/handover/li-2015.yaml:141:    have the stated sign at P < 0.05; partially reproduced when the fall on contralateral trials holds
executed/li-2015/handover/li-2015.yaml:157:    in both hemispheres; partially reproduced in one. In Fig. 1d the only sample epoch change with a
executed/li-2015/handover/li-2015.yaml:275:    is at about 0.2 s in Fig. 2c). Reproduced when this holds for both measures; partially reproduced
executed/li-2015/handover/li-2015.yaml:356:    response epochs; partially reproduced when the signs of r hold and another part fails.
executed/li-2015/handover/li-2015.yaml:382:    fig2-selective-fraction; partially reproduced when only the test agrees. A two-sided binomial test
executed/li-2015/handover/li-2015.yaml:405:    not reproduced when it is significant under every reading. Where they differ, window (i) decides,
executed/li-2015/handover/li-2015.yaml:428:    is higher in ipsi-preferring than in contra-preferring neurons; partially reproduced when one part
executed/li-2015/handover/li-2015.yaml:448:    lower in fast-spiking neurons; partially reproduced when only the baseline part holds. If (i) and
executed/li-2015/handover/li-2015.yaml:480:    partially reproduced when the PT and IT counts are and the two failed groups are not labelled or
66
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/b/rec.py'; s=open(p).read()
a='''"The paper gives no number or threshold; the rule is the claims file's."])'''
assert s.count(a)==1
s=s.replace(a,'''"The paper gives no number or threshold; the rule is the claims file's.","Dividing by the variance, as the Methods say, gives neurons with very few spikes large weight, and the curve then has abrupt steps (figure in the notebook); dividing by the s.d. gives a smooth curve."])''')
open(p,'w').write(s)
E
python $TMPDIR/b/rec.py && python tools/entry.py check entries/li-2015 | tail -1; ls entries/li-2015; ls questions | grep li-2015; date -u
```

```
0 error(s)
README.md
alm.py
entry.yaml
reproduce_li_2015.ipynb
requirements.in
requirements.lock.txt
Mon Dec 28 17:37:41 UTC 2026
```

**Agent**

# Report: `li-2015-03`

The attempt is complete through step 6. The entry, the record and the handover package are written, and `entry.py all` passes with 0 errors. I saw no results from earlier attempts. I only saw the file names of the old claims files under `claims/li-2015/` and did not open them. Nothing was committed.

## 1. Outcomes

38 claims: 22 reproduced, 3 partially reproduced, 3 not reproduced, 10 blocked for missing data and 1 for an unspecified method. An asterisk marks an outcome that rests on a stated assumption.**Correction to the tally above:** it is 21 reproduced, not 22 (21 + 3 + 3 + 11 blocked = 38).

| Claim | Outcome | Result (paper in brackets) |
|---|---|---|
| behaviour-performance | reproduced | 75.8% correct, 14.0% early licks (78.4, ~13) |
| units-classification | partial | labels exact; measured widths give 158 / 1,241 / 9 (124 / 1,245 / 39) |
| fig2-selective-fraction | reproduced | 912 of 1,245, exact |
| fig2d-preparatory-perimovement | reproduced | 219 / 389 / 304, as in the figure, not the text |
| fig2c-selectivity-time-course | reproduced | peak 0.20 s after the cue |
| fig2c-population-dynamics | reproduced | holds in all 24 readings |
| ed2c-error-trials-predict-choice | reproduced | r = -0.10, -0.48, -0.44 (-0.12, -0.47, -0.43) |
| fig2e-equal-contra-ipsi | reproduced | 427 and 485, exact |
| ed1-no-population-contra-bias | reproduced | P = 0.44 overall, but P = 0.024 in the late delay |
| contra-ipsi-selectivity-forms | reproduced | slight majority, 53.5% |
| ed1-fast-spiking-properties | reproduced* | only for selectivity relative to firing rate |
| tagging-counts | partial | 45 PT and 27 IT; failed groups not labelled |
| antidromic-latencies | partial* | 2.67 and 4.56 ms (2.7, 4.6); failed groups not labelled |
| ed5g-it-second-pulse-jitter | reproduced* | 0.28 to 0.23 ms, 17 of 23 neurons |
| fig3e-pt-it-both-activity-types | reproduced | exact counts |
| fig3f-pt-contra-preferring | reproduced | P = 0.031 and 0.74; the PT result is fragile |
| fig3f-pt-contra-selectivity | **not reproduced** | PT and IT parts hold; all selective neurons P = 0.024 (0.13) |
| reaction-time | blocked, methods underspecified | 35 to 141 ms depending on threshold (61.1) |
| imaging-task-related | reproduced | 2,741 of 4,706 (2,740) |
| imaging-trial-type-selective | reproduced | 1,574 (1,575) |
| imaging-overall-contra-majority | reproduced | 970 (971) |
| fig4f-both-types-every-fov | reproduced | 59 of 59 fields |
| fig4f-nearest-neighbour-not-clustered | **not reproduced*** | P = 0.035 and 0.043 (0.34) |
| fig4f-nearest-same-type-distance-chance | **not reproduced*** | P = 0.041 and 0.040 (0.61) |
| fig4g-quarter-selective | reproduced | 178 PT and 173 IT selective (182, 174) |
| fig4h-pt-contra-preferring | reproduced | 67%, P = 4e-06 |
| fig4h-it-no-bias | reproduced | 47%, P = 0.54 |
| fig4h-pt-more-contra-than-it | reproduced | P = 1.5e-04 |
| fig1d (2 claims), fig5b (2), ed6b, ed6d, ed3e, ed3g, ed7, ed3-anatomy | blocked, data missing | in none of the three deposits |

The two spatial results are weak evidence against the paper. The effect is 2 to 3%, it comes mostly from one mouse (an022), and it is not significant for some other cell sets that also match the paper's counts.

## 2. Datasets, assumptions and questions

**Datasets**
- **Same recordings:** DANDI 000010 holds the same recordings as alm-1 (99 sessions) and alm-2 (59 fields).
- **Trials in 000010:** test-light trials are not marked, so 1,443 of them pass as control trials. The tagging light has the wrong timing.
- **Units in 000010:** PT and IT neurons are listed twice, and the 39 intermediate units are left out. About 7% of alm-1's spikes are missing, none in an analysed trial.
- **Imaging in 000010:** image masks are transposed, and there is no imaging depth.
- **alm-1:** the NWB files of six mice have no light trace. Some light codes are undocumented, and some light labels are wrong in three sessions.
- **Clock restarts:** two sessions restart their clock half way.
- **Paper:** the text swaps two groups of Fig. 2d. It also calls a third of the labelled neurons "approximately a quarter".

**Assumptions**
- "Less selective" means relative to firing rate.
- Antidromic latency and jitter use only spikes in the evoked peak.
- The spatial tests use the cells selected by the authors' script.

**Questions for the paper's authors** (recorded as findings)
- What window, denominator and onset rule were used in Fig. 3f, j?
- How was reaction time detected?
- Which cells, shuffle and distance units were used in the spatial tests?
- Which pulses and spikes count for latency and jitter?
- What does "less selective" mean?

I asked no reader questions.

## 3. Protocol points

1. `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects. I removed the field.
2. CRCNS has no versions, but the check wants the version named in the code. I used `unversioned` and printed the MD5 sums.
3. `measured` has no way to say "untested". I left it out for the two tagging claims where some expected values cannot be tested.
4. The protocol does not say how to judge a claim that reproduces on one copy of the data and not on another. For fig3f-pt-contra-selectivity, 2 of 4 DANDI combinations pass the three tests and none of the 64 on alm-1 do. I followed alm-1, because DANDI's control trials include unmarked test light.
5. That claim's criterion has no outcome for "two of three tests hold". I recorded not reproduced and said which parts hold.
6. The line between "adopt an assumption" and "block" is unclear when defensible thresholds give different outcomes. I blocked reaction time.
7. The rule for absence claims (the paper's test alone) and the rule for open readings pull apart when the cell set itself is open. I adopted the cell set closest to the paper's counts, as an assumption.

## 4. Runtime and failures

- The notebook takes about 8 minutes, most of it streaming. Its numbers were identical in the last two full runs.
- One earlier full run failed on a syntax error of mine, now fixed.
- The work finished at 17:37 UTC, well before the 20:24 limit, and no claim was cut for time.

## End of run

82 turns, 71 minutes, $10.09 at API prices, result: success.
