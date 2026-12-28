# larosa-2025 · author · run 52060771339

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts tools targets* docs
```

```
<persisted-output>
Output too large (83.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4a30a99c-79c5-47b6-99cf-38ce7918e44d/tool-results/bo1g6p7oz.txt

Preview (first 2KB):
Sun Dec 27 05:28:52 UTC 2026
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
cat claims/larosa-2025.yaml; cat docs/archives/zenodo.md; wc paper/*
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
 "file_path": "claims/larosa-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Larosa et al. (2025), Biol Psychiatry Glob Open Sci, "Diminished Social Memory and
2	# Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility".
3	# Its data are in ZENODO:14647059 ("Raw miniscope and behavioral data for the publication").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read. The version of record as open access JATS in PubMed Central (PMC11925529), with
8	# Methods, Results, Discussion and legends (paper/10.1016-j.bpsgos.2025.100455.txt), and the
9	# supplement: mmc1.pdf (Figures S1 to S4, seen), mmc2.xlsx (Raw Data and Statistical Analyses,
10	# below "mmc2") and mmc3.xlsx (Key Resources Table). No PDF of the main text was supplied, so
11	# Figures 1 to 5 were not seen; their legends and mmc2 were read instead. The legends give only
12	# asterisks, so nearly all p-values below come from mmc2, where the quote checker cannot find
13	# them; each such entry is marked "mmc2" with its sheet. From mmc2 the reader read the column
14	# titles and the summary and test rows (mean, N, SEM, ANOVA, post hoc). Its per-animal values were
15	# not displayed; for Figure 5 only, scripts tested which arithmetic links the raw columns to the
16	# index columns and printed match counts (used in the fig5 claims). The checker (see checks) also
17	# ran the paper's tests on the summary rows and ratio columns of mmc2, to learn which form of each
18	# test the paper used and to find misplaced entries. The bioRxiv preprint
19	# (doi:10.1101/2024.08.06.606823) was not read. On the archive only the title and description of
20	# the dataset were read.
[... 1159 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/zenodo.md; ls -la . paper entries entries/* claims attempts tools docs; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 25,200p docs/archives/zenodo.md; ls -la . paper entries attempts tools docs questions papers papers/datasets papers/author-notes 2>&1| head -120; wc -c paper/*; git log --oneline | head -3; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,dict):
        if str(o.get('id','')).endswith('14647059') or str(o.get('record_id',''))=='14647059' or '14647059' in str(o.get('published_version','')): return o
        for v in o.values():
            r=f(v)
            if r: return r
    if isinstance(o,list):
        for v in o:
            r=f(v)
            if r: return r
r=f(d); print(json.dumps(r,indent=0)[:12000])
E
curl -s https://zenodo.org/api/records/14647059 | head -c 6000; cat papers/datasets/larosa-2025.yaml
```

**Agent calls Bash**

```bash
ls -R entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 22000
```

Result: the fetched text is not kept.

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; which uv python3; python3 -V; mkdir -p $TMPDIR/w; cd $TMPDIR/w; uv venv -q v && uv pip install -q -p v/bin/python fsspec aiohttp requests h5py scipy numpy pandas statsmodels openpyxl matplotlib tifffile 2>&1 | tail -3
cat > ls.py <<'E'
import fsspec, zipfile
for g in ['control','susceptible','resilient']:
    f=fsspec.open(f'https://zenodo.org/api/records/14647059/files/{g}.zip/content',block_size=2**20).open()
    z=zipfile.ZipFile(f)
    for i in z.infolist():
        if not i.is_dir(): print(i.compress_type,i.compress_size,i.file_size,i.CRC,i.filename)
E
v/bin/python -I ls.py > ls.txt; wc -l ls.txt; cat ls.txt | head -400
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000 | fold -s -w 220 | sed -n 1,400p | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; git clone -q https://github.com/tpwonglab/social-ensemble-analysis code; cd code; git log --oneline | head; ls -laR . | grep -v '.git/' | head -60; cat functions/*.m simulate.m; cat README*
```

```
Sun Dec 27 05:29:11 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
232 ls.txt
8 21021681 21127404 647837841 control/init_1022_Def_5_data.mat
8 481 1061 641602318 control/init_1022_Def_5_seg.mat
8 26148639 26275329 4014377858 control/init_1022_Def_8_data.mat
8 471 1064 1015418189 control/init_1022_Def_8_seg.mat
8 32800478 32921186 230279717 control/init_1144_Def_2_data.mat
8 468 1063 1321669085 control/init_1144_Def_2_seg.mat
8 30414526 30528954 3113456292 control/init_1144_Def_5_data.mat
8 471 1063 1449629549 control/init_1144_Def_5_seg.mat
8 31894823 32035874 391123668 control/init_1144_Def_8_data.mat
8 470 1063 2612917246 control/init_1144_Def_8_seg.mat
8 39983504 40127851 1328286275 control/init_1144_SI1_data.mat
8 588 1318 976415432 control/init_1144_SI1_seg.mat
8 39983504 40127851 1328286275 control/init_1144_SI2_data.mat
8 588 1318 976415432 control/init_1144_SI2_seg.mat
8 11425718 11492279 1747414382 control/init_1179_Def_2_data.mat
[... 218 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
f428913 Update LICENSE
3f15bc3 Create LICENSE
58f4a70 Changes were made to run Def and SI data (#5)
0af70f3 moving start and end frame lines to the ensemble session (#4)
c874958 modify a typo
8839b00 fix: Add missing mouseID on filename
84d99fb fix: Add endFrame and handle user prompts in simulate.m
4ebfa7e Feature/ensemble (#3)
f842044 Feature/csi (#2)
9b5f78a Create binning (#1)
.:
total 56
drwxr-xr-x 5 runner runner  4096 Dec 27 05:29 .
drwxr-xr-x 4 runner runner  4096 Dec 27 05:29 ..
drwxr-xr-x 7 runner runner  4096 Dec 27 05:29 .git
-rw-r--r-- 1 runner runner    35 Dec 27 05:29 .gitignore
-rw-r--r-- 1 runner runner    80 Dec 27 05:29 .gitmodules
drwxr-xr-x 2 runner runner  4096 Dec 27 05:29 CNMF_E
-rw-r--r-- 1 runner runner   225 Dec 27 05:29 LICENSE
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat functions/binning.m
```

```
function outputFilename = binning(segmentFilename, dataFilename, experimentName)
    %% Define segment
    if isempty(segmentFilename)
        segment = askSegmentPrompt;
    else
        segment = load(segmentFilename);
    end
    if isempty(dataFilename)
        quit(2);
    end

    %% Load initial raw data Calcium Imaging and Real-time Video
    data = load(dataFilename);
    coordinates = data.coordinates;
    neuron = data.neuron;
    timestamp = data.timestamp;
    outputFilename = "output/mouse_" + segment.mouseID + "_" + experimentName + ".mat";
    save(outputFilename, "coordinates", "neuron", "timestamp");
    %% Bin Calcium Imaging Video
    % Sort timestamps only for Calcium imaging timestamps
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat functions/csi.m simulate.m; mkdir -p ../mlx; cd ../mlx; unzip -qo ../code/*.mlx; python3 -I -c "
import re;s=open('matlab/document.xml').read()
print('\n'.join(re.findall(r'<!\[CDATA\[(.*?)\]\]>',s,re.S)))" | head -c 28000
```

```
function csi(filename, experimentName)
    if isempty(filename)
        quit(2);
    end

    data = load(filename);
    NeuP = data.NeuP;
    HeadX = data.HeadX;
    HeadY = data.HeadY;
    Speed = data.Speed;


    % Determine how many segments
    [seg,frame]=size(NeuP);
    seg = 1:seg;
    num_seg = numel(seg);
    
    % Change X dimension to an even number
    Xmin=fix(min(HeadX));
    Xmax=ceil(max(HeadX));
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; sed -n 1,30p functions/ensemble.m; wc -l functions/ensemble.m; sed -n '/Behav_A50_D10$/,$p' functions/ensemble.m | grep -vE '^\s*$' | tail -60
```

```
function ensemble(segmentFilename, dataFilename, experimentName)
    if isempty(dataFilename)
            quit(2);
    end
    data = load(dataFilename);
    shuffleRuns = 10000;
    suffixes = [""];
    if experimentName == "SDT"
        suffixes = ["_A", "_N"];
    end
    for k=1:length(suffixes)
        clear ensb_Behav ensb_Behav10 ensb_Behav20 ensb_Behav30 ensb_Behav40 ensb_Behav50
        suffix = suffixes(k);
        mouseName = "mouse" + suffix;
        Behav_A50_D10 = data.(mouseName).Behav_A50_D10;
        Behav_A50_Dfar = data.(mouseName).Behav_A50_Dfar;
        if experimentName == "SI1"
            load(segmentFilename);
            Behav_A50_D10(startS2:endS2)=0;
            Behav_A50_Dfar(startS2:endS2)=0;
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > insp.py <<'E'
import fsspec, zipfile, io, h5py, scipy.io, numpy as np, time
def show(o,ind=0):
    for k in o:
        v=o[k]
        if isinstance(v,h5py.Group): print(' '*ind,k,'G',dict(v.attrs)); show(v,ind+2)
        else: print(' '*ind,k,v.shape,v.dtype,v.attrs.get('MATLAB_class'))
def m(o,ind=0,n='' ):
    if isinstance(o,dict):
        for k,v in o.items():
            if k.startswith('__'): continue
            print(' '*ind,k,type(v).__name__, getattr(v,'shape',''), getattr(v,'dtype',''), v if np.size(v)<9 and not hasattr(v,'_fieldnames') and not isinstance(v,dict) else ''); m(v,ind+2)
    elif hasattr(o,'_fieldnames'): m({k:getattr(o,k) for k in o._fieldnames},ind)
for g,ns in [('susceptible',['init_1255_Def_5','init_1255_SI1']),('control',['init_1188_Def_2'])]:
    z=zipfile.ZipFile(fsspec.open(f'https://zenodo.org/api/records/14647059/files/{g}.zip/content',block_size=2**20).open())
    for n in ns:
        for s in ['seg','data']:
            t=time.time();b=z.read(f'{g}/{n}_{s}.mat');print('=====',n,s,len(b),b[:60],time.time()-t)
            if b[:10]==b'MATLAB 7.3': show(h5py.File(io.BytesIO(b)))
            else: m(scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False))
E
v/bin/python -I insp.py
```

```
===== init_1255_Def_5 seg 1062 b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Nov ' 2.019378423690796
 BehavChannel int   1
 BehavEndFN int   26964
 BehavRawFN int   26964
 BehavRawtime int   900933
 BehavStartFN int   1
 BehavStartFtime int   1
 CaImgChannel int   2
 CaImgEndFN int   26976
 CaImgRawFN int   26976
 CaImgRawtime int   900893
 CaImgStartFN int   1
 CaImgStartFtime int   1
 NeuEnd int   8992
 NeuStart int   1
 mouseID str   1255
 seg int   4
 session str   Def5
===== init_1255_Def_5 data 4766148 b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Nov ' 9.025543451309204
 coordinates MatlabOpaque (1,) [('_TypeSystem', 'O'), ('_Class', 'O'), ('_ObjectMetadata', 'O')] [('MCOS', 'table', array([3707764736,          2,          1,          1,          1,
[... 67 more lines not kept]
```

**Agent**

Data so far: SIT files are one recording deposited as both `SI1` and `SI2` (same CRC), and tables are MATLAB opaque objects. Next I'm testing table decoding and download throughput.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q -p v/bin/python mat-io 2>&1|tail -2; uv pip list -p v/bin/python 2>/dev/null | grep -iE "mat|scipy|pandas|numpy"
cat > thr.py <<'E'
import requests,time,zipfile,fsspec,struct,zlib
from concurrent.futures import ThreadPoolExecutor
u='https://zenodo.org/api/records/14647059/files/{}.zip/content'
z=zipfile.ZipFile(fsspec.open(u.format('susceptible'),block_size=2**20).open())
def get(i,n=None):
    t=time.time()
    off=i.header_offset
    b=requests.get(u.format('susceptible'),headers={'Range':f'bytes={off}-{off+i.compress_size+400}'},timeout=600)
    r=b.content; nl,el=struct.unpack('<HH',r[26:30]); d=zlib.decompressobj(-15).decompress(r[30+nl+el:30+nl+el+i.compress_size])
    assert zlib.crc32(d)==i.CRC
    return i.filename,b.status_code,len(d),round(time.time()-t,1), b.headers.get('X-RateLimit-Remaining')
L=[i for i in z.infolist() if 'data' in i.filename and 'SI2' not in i.filename][:10]
print(get(L[0]))
t=time.time()
with ThreadPoolExecutor(6) as e:
    for r in e.map(get,L[1:9]): print(r)
print(sum(i.compress_size for i in L[1:9])/1e6/(time.time()-t),'MB/s')
E
v/bin/python -I thr.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -I - <<'E'
import openpyxl
wb=openpyxl.load_workbook('paper/10.1016-j.bpsgos.2025.100455.supp-mmc2.xlsx',data_only=True)
for ws in wb:
    print('#####',ws.title,ws.dimensions)
    if ws.title in('Figure 1','Figure 2','Figure 3','Figure 4','Fig S2') :
        for r in ws.iter_rows(values_only=True):
            if any(c is not None for c in r): print('|'.join('' if c is None else (f'{c:.4g}' if isinstance(c,float) else str(c)) for c in r))
E
```

```
mat-io             1.0.2
matplotlib         3.11.2
numpy              2.5.5
pandas             3.1.2
scipy              1.18.1
('susceptible/init_1035_Def_5_data.mat', 206, 18307961, 27.1, '132')
('susceptible/init_1035_Def_8_data.mat', 206, 22478518, 31.3, '126')
('susceptible/init_1035_SI1_data.mat', 206, 6883180, 11.8, '126')
('susceptible/init_1049_Def_5_data.mat', 206, 28553251, 29.0, '126')
('susceptible/init_1049_Def_8_data.mat', 206, 8827817, 3.3, '126')
('susceptible/init_1049_SI1_data.mat', 206, 3119340, 5.0, '126')
('susceptible/init_1051_Def_2_data.mat', 206, 16146826, 10.2, '126')
('susceptible/init_1051_Def_5_data.mat', 206, 16525838, 8.7, '125')
('susceptible/init_1051_Def_8_data.mat', 206, 16976839, 15.2, '124')
3.7913678523023004 MB/s
Shell cwd was reset to
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4a30a99c-79c5-47b6-99cf-38ce7918e44d/tool-results/bgqbjcf1f.txt",
 "allow_large": true
}
```

```
1	##### Figure 1 A1:Y51
2	Fig 1c DistHead| | |Con| | |Res| | |Sus| | ||Fig 1c AngleHead| | |Con| | |Res| | |Sus| | 
3	ID Con|ID Res|ID Sus|Def2|Def5|Def8|Def2|Def5|Def8|Def2|Def5|Def8||ID Con|ID Res|ID Sus|Def2|Def5|Def8|Def2|Def5|Def8|Def2|Def5|Def8
4	1022|1219|1035||29.25|24.57|16.28|19.8|21.35||19.62|24||1022|1219|1035||68.59|86.38|80.53|94.96|59.17||51.87|60.06
5	1144|1235|1049|20.83|18.62|19.5|17.35|19.72|20.72||19.78|20.16||1144|1235|1049|84.68|95.34|92.73|72.38|72.61|81.77||86.19|41.12
6	1179|1239|1051|20.15|21.22|21.44|18.32|21.32|18.29|21.36|22.33|17.16||1179|1239|1051|85.01|87.98|81.58|72.04|78.65|59.24|86.1|104.3|102.8
7	1182|1242|1250|27.4|18.12|20.72|20.2|21.12|19.42|17.33|13.71|21.06||1182|1242|1250|91.96|76.56|79.45|83.89|80.46|83.41|83.24|85.86|43.06
8	1183|1247|1253|19.68|19.92|19.09|16.87||12.43|22.66|23.49|||1183|1247|1253|100.5|91.39|99.87|67.71||53.88|90.08|80.5|
9	1186|1248|1255|20.52|17.59|19.07|18.42||20.73|18.09|23.12|26.69||1186|1248|1255|89.45|90.14|94|75.9||83.66|83.82|76.78|59.79
10	1188|1251|1257|20.84|23.27|21.07|16.86|15.79|14.58|20.81|20.23|21.88||1188|1251|1257|77.53|92.35|90.19|48.7|70.03|93.86|68.18|61.85|67.76
11	3120|1254|1259|33.28|31.11||16.8|18.17|16.74|18.92|17.35|22.56||3120|1254|1259|70.51|88.98||59.43|71.74|70.44|88.23|61|63.75
12	3471|1256||||29.34|19.8|16.84|17.68|||||3471|1256| |||83.79|73.97|51.33|53.18|||
13	 |3472| | | | |22.39|17.98|24.21| | | || |3472| ||||88.53|104.1|98.55|||
14	 | |Mean|23.24|22.39|21.85|18.33|18.84|18.62|19.86|19.95|21.93|| | |Mean|85.66|86.42|88.5|72.31|77.98|73.72|83.27|76.05|62.63
15	 | |N|7|8|8|10|8|10|6|8|7|| | |N|7|8|8|10|8|10|6|8|7
16	 | |Std. Deviation|5.152|5.166|3.516|1.942|1.983|3.453|2.068|3.257|2.998|| | |Std. Deviation|9.746|9.081|6.934|11.67|16.12|16.76|7.837|17.04|20.43
17	 | |Std. Error of Mean|1.947|1.826|1.243|0.6141|0.7012|1.092|0.8444|1.152|1.133|| | |Std. Error of Mean|3.684|3.211|2.452|3.69|5.698|5.299|3.2|6.025|7.721
18	 | |Normality (Shapiro-Wilk)|0.0063|0.0907|0.0276|0
[... 317 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mio.py <<'E'
import io,requests,struct,zlib,zipfile,fsspec,matio
u='https://zenodo.org/api/records/14647059/files/{}.zip/content'
for g,n in [('susceptible','init_1049_SI1'),('control','init_1188_Def_2')]:
    z=zipfile.ZipFile(fsspec.open(u.format(g),block_size=2**20).open())
    i=z.getinfo(f'{g}/{n}_data.mat')
    r=requests.get(u.format(g),headers={'Range':f'bytes={i.header_offset}-{i.header_offset+i.compress_size+400}'},timeout=600).content
    nl,el=struct.unpack('<HH',r[26:30]);b=zlib.decompressobj(-15).decompress(r[30+nl+el:30+nl+el+i.compress_size])
    try: d=matio.load_from_mat(io.BytesIO(b))
    except Exception as e:
        print(repr(e)); open('t.mat','wb').write(b); d=matio.load_from_mat('t.mat')
    for k in ['coordinates','timestamp']:
        t=d[k]; print(n,k,type(t),getattr(t,'shape','')); print(t.describe().T.to_string()); print(t.head(3).to_string())
        print(t.dtypes)
    print(type(d['neuron']), getattr(d['neuron'],'dtype',''))
E
v/bin/python -I mio.py; ls -la t.mat
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -I - <<'E'
import openpyxl
wb=openpyxl.load_workbook('paper/10.1016-j.bpsgos.2025.100455.supp-mmc2.xlsx',data_only=True)
for ws in wb:
    if ws.title not in('Figure 1','Figure 2','Figure 3','Figure 4','Fig S2') :
        print('#####',ws.title)
        for k,r in enumerate(ws.iter_rows(values_only=True)):
            if any(c is not None for c in r) and k<24: print('|'.join('' if c is None else (f'{c:.4g}' if isinstance(c,float) else str(c)) for c in r))
E
```

```
TypeError('expected str, bytes or os.PathLike object, not BytesIO')
init_1049_SI1 coordinates <class 'pandas.DataFrame'> (9274, 15)
            count         mean          std         min          25%          50%          75%          max
VarName1   9274.0  4637.500000  2677.317532    1.000000  2319.250000  4637.500000  6955.750000  9274.000000
xh         9274.0    32.748196    12.880626    7.105241    21.882322    32.287727    43.776142    55.050013
yh         9274.0    28.294762    14.345116    0.033983    14.631429    33.933616    40.615770    47.008601
xProb      9274.0     0.998754     0.031461    0.000637     1.000000     1.000000     1.000000     1.000000
xn         9274.0    32.732647    12.643100    8.906913    21.638241    32.125920    44.353051    53.711186
yn         9274.0    28.101355    13.813563    0.585581    14.717647    34.165111    39.901588    45.367243
xb         9274.0    32.710135    12.612882   10.807453    21.388218    32.206553    45.049625    53.041741
yb         9274.0    28.006468    13.319718    3.111637    14.815398    33.925943    39.093064    44.478358
xt         9274.0    32.694663    12.764999   10.555060    20.890812    32.900693    45.960334    54.081980
yt         9274.0    27.914605    12.937844    2.164259    15.010144    33.212294    38.261390    46.324153
xbox       9274.0    33.391152     1.323256   16.276341    33.368557    33.525084    33.693328    35.307160
ybox       9274.0    43.200603     0.490578   40.553810    43.001647    43.203265    43.348670    50.490461
distance   9274.0    20.794508    12.720864    1.401358     9.236800    18.168171    31.940418    47.186525
angle      9274.0    -2.129075   100.191715 -179.982707   -89.482150    -2.500586    82.250255   179.937897
direction  9274.0   177.532740   107.429999    0.005898    80.489481   180.130602   275.945706   359.997892
   VarName1         xh        yh     xProb         xn        yn         xb        yb         xt         yt       xbox       ybox   distance 
[... 115 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p entries/larosa-2025; cat > entries/larosa-2025/csds.py <<'E'
"""Loading and measures for ZENODO:14647059 (Larosa et al. 2025).

The record holds three zips (control, resilient, susceptible). Each recording is a pair of MATLAB
files, init_<mouse>_<session>_data.mat (tracking table `coordinates`, CNMF-E output `neuron`, frame
clock `timestamp`) and init_<mouse>_<session>_seg.mat (channels, frame counts, SIT session limits).

Where parameters come from. "Header A" to "Header F" are the shared-method paragraphs at the top of
claims/larosa-2025.yaml, which cite the paper's Methods and its code
(github.com/tpwonglab/social-ensemble-analysis, commit f428913: binning.m, ensemble.m, csi.m and the
live script ensemble_activity_firingrate_seg40_CSDS.mlx, "the mlx").
"""
import io
import itertools
import os
import struct
import time
import zipfile
import zlib

import fsspec
import matio
import numpy as np
import pandas as pd
import requests
import scipy.io
import scipy.sparse as sp
from scipy import stats

RECORD = "14647059"
URL = "https://zenodo.org/api/records/" + RECORD + "/files/{}.zip/content"
MD5 = {"control": "147cffdbf4980e33bb487cf10bac7702",
       "susceptible": "e8e3c66c466fd95a5595f6f13bd78eb2",
       "resilient": "f79c939e8d8cf6246240e5e1c97e27a4"}
GROUPS = {"control": "con", "resilient": "res", "susceptible": "sus"}
G = ["con", "res", "sus"]
DEF = ["Def2", "Def5", "Def8"]
FS = 5.0          # Hz, Methods "In Vivo Calcium Imaging"
BIN_MS = 200.0    # binning.m: 6 frames of 1/30 s
PRE, POST = 25, 15  # frames around an event, ensemble.m (header D)


# ------------------------------------------------------------------ reading
def _retry(f, n=6):
    for k in range(n):
        try:
            return f()
        except Exception:
            if k == n - 1:
                raise
            time.sleep(5 * (k + 1))


def list_files():
    """Every member of the three zips, from their central directories."""
    rows = []
    for g in GROUPS:
        def read():
            with fsspec.open(URL.format(g), block_size=2**20).open() as f:
                return zipfile.ZipFile(f).infolist()
        for i in _retry(read):
            if i.is_dir():
                continue
            _, mouse, rest = i.filename.split("/")[1].split("_", 2)
            session, kind = rest.rsplit("_", 1)
            rows.append(dict(group=GROUPS[g], zip=g, mouse=mouse, session=session.replace("_", ""),
                             kind=kind.split(".")[0], name=i.filename, offset=i.header_offset,
                             csize=i.compress_size, size=i.file_size, crc=i.CRC))
    return pd.DataFrame(rows)


def read_member(row):
    """One zip member read into memory with a single range request; its CRC-32 is checked."""
    def get():
        r = requests.get(URL.format(row["zip"]), timeout=900, headers={
            "Range": f"bytes={row['offset']}-{row['offset'] + 30 + 600 + row['csize']}"})
        r.raise_for_status()
        b = r.content
        nl, el = struct.unpack("<HH", b[26:30])
        a = 30 + nl + el
        d = zlib.decompressobj(-15).decompress(b[a:a + row["csize"]])
        if zlib.crc32(d) != row["crc"]:
            raise IOError("CRC mismatch " + row["name"])
        return d
    return _retry(get)


def _tables(b):
    """MATLAB `table` objects are opaque to scipy; matio decodes them. It wants a path, so the bytes
    are given as an in-memory file (memfd), not written to disk."""
    fd = os.memfd_create("m")
    try:
        os.write(fd, b) if len(b) < 2**30 else None
        return matio.load_from_mat(f"/proc/self/fd/{fd}", variable_names=["coordinates", "timestamp"])
    finally:
        os.close(fd)


def findpeaks(x):
    """Indices of the local maxima of a vector, as MATLAB's findpeaks with no options: strict maxima,
    a flat top counted once at its first sample, end points never."""
    keep = np.r_[True, np.diff(x) != 0]
    i = np.flatnonzero(keep)
    v = x[i]
    p = np.flatnonzero((v[1:-1] > v[:-2]) & (v[1:-1] > v[2:])) + 1
    return i[p]


def _angle(nx, ny, hx, hy, tx, ty):
    """Angle at the head between nose and target, degrees, NaN when head and nose coincide."""
    ux, uy, vx, vy = nx - hx, ny - hy, tx - hx, ty - hy
    with np.errstate(invalid="ignore", divide="ignore"):
        c = (ux * vx + uy * vy) / (np.hypot(ux, uy) * np.hypot(vx, vy))
        return np.degrees(np.arccos(np.clip(c, -1, 1)))


def process(data_bytes, seg_bytes, keep_footprints=True):
    """One recording at 5 Hz, following binning.m (header A, B). Returns a dict of small arrays."""
    seg = {k: v for k, v in scipy.io.loadmat(io.BytesIO(seg_bytes), squeeze_me=True).items()
           if not k.startswith("__")}
    tab = _tables(data_bytes)
    co, ts = tab["coordinates"], tab["timestamp"]
    neu = scipy.io.loadmat(io.BytesIO(data_bytes), squeeze_me=True, struct_as_record=False,
                           variable_names=["neuron"])["neuron"]
    S = sp.csr_matrix(neu.S)
    n = int(seg["seg"])
    edges_n = int(float(seg["CaImgRawtime"]) / BIN_MS) + 1
    clock = lambda ch: ts.sysClock.values[ts.camNum.values == ch].astype(float)
    def binned(t):
        b = np.floor(t / BIN_MS).astype(int)
        b[t == edges_n * BIN_MS] = edges_n - 1     # discretize closes the last bin
        return b
    ca = clock(int(seg["CaImgChannel"]))
    ca3 = ca[::3]
    bca = binned(ca3)
    nf = min(len(bca), S.shape[1])
    ok = bca[:nf] < edges_n
    B = sp.csr_matrix((np.ones(ok.sum()), (np.flatnonzero(ok), bca[:nf][ok])), shape=(nf, edges_n))
    NeuS = np.asarray((S[:n, :nf] @ B).todense())
    NeuS = NeuS[:, bca[0]:min(bca[nf - 1], edges_n - 1) + 1]
    be = clock(int(seg["BehavChannel"]))
    m = min(len(be), len(co))
    bb = binned(be[:m])
    good = bb < edges_n
    cnt = np.bincount(bb[good], minlength=edges_n)
    lo, hi = bb[int(seg["BehavStartFN"]) - 1], bb[min(int(seg["BehavEndFN"]), m) - 1]
    hi = min(hi, edges_n - 1)
    empty = int((cnt[lo:hi + 1] == 0).sum())
    def pos(c):
        s = np.bincount(bb[good], weights=co[c].values[:m][good].astype(float), minlength=edges_n)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(cnt > 0, s / cnt, np.nan)[lo:hi + 1]
        # accumarray leaves 0 in a bin without a frame; such bins are interpolated here
        k = np.arange(len(v)); g = np.isfinite(v)
        return np.interp(k, k[g], v[g])
    P = {k: pos(c) for k, c in dict(hx="xn", hy="yn", nx="xh", ny="yh", bx="xb", by="yb").items()}
    social = "xn2" in co.columns
    if social:
        P.update({k: pos(c) for k, c in dict(hx2="xn2", hy2="yn2", nx2="xh2", ny2="yh2").items()})
    raw_len = (len(P["hx"]), NeuS.shape[1])
    L = min(raw_len)
    P = {k: v[:L] for k, v in P.items()}
    NeuP = np.zeros((n, L), bool)
    for i in range(n):
        p = findpeaks(NeuS[i])
        NeuP[i, p[p < L]] = True
    if social:
        tx, ty = P["hx2"], P["hy2"]
    else:
        tx, ty = float(co.xbox.mean()), float(co.ybox.mean())
    r = dict(P, NeuP=NeuP, n=n, frames=L, raw_len=raw_len, empty_bins=empty,
             n_cnmfe=S.shape[0], cnmfe_frames=S.shape[1], coord_rows=len(co), behav_clock=len(be),
             ca_clock=len(ca), dur_s=float(seg["CaImgRawtime"]) / 1000,
             behav_dur_s=float(seg["BehavRawtime"]) / 1000, columns=list(co.columns),
             xprob=float((co.xProb < 0.9).mean()) if "xProb" in co else np.nan,
             clock_back=int((np.diff(be) < 0).sum() + (np.diff(ca) < 0).sum()),
             nan_rows=int(co[["xn", "yn", "xh", "yh"]].isna().any(axis=1).sum()),
             seg={k: v for k, v in seg.items()}, target=(None if social else (tx, ty)))
    r["dist"] = np.hypot(P["hx"] - tx, P["hy"] - ty)
    r["angle"] = _angle(P["nx"], P["ny"], P["hx"], P["hy"], tx, ty)
    # binning.m: Compass is +h when nose, head, (head x, nose y + head y) run clockwise, else -h, with
    # h the angle between the head-to-nose vector and the image's +y axis
    ux, uy = P["nx"] - P["hx"], P["ny"] - P["hy"]
    r["compass"] = np.degrees(np.arctan2(ux, uy))
    st = np.r_[0, np.hypot(np.diff(P["hx"]), np.diff(P["hy"]))]
    r["step"], r["speed"] = st, st * FS
    if keep_footprints:
        A = sp.csc_matrix(neu.A).astype(np.float32)
        A.data[A.data < 0] = 0
        r["A"] = A
        r["C_std"] = None
    return r


def load_one(rows):
    """rows: dict with 'data' and 'seg' file rows. Download and reduce one recording."""
    return process(read_member(rows["data"]), read_member(rows["seg"]))
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1])
import csds,pickle,os
F=csds.list_files(); F.to_pickle('files.pkl')
print(F.groupby(['group','session','kind']).size().unstack())
d=F[F.kind=='data']; 
s=d.pivot_table(index=['group','mouse'],columns='session',values='crc'); print('SI1==SI2',(s.SI1==s.SI2).sum(), s.SI1.notna().sum())
print('dup crc other', d[~d.session.str.startswith('SI')].crc.duplicated().sum(), 'unique GB', d[d.session!='SI2'].csize.sum()/1e9)
def rows(m,s): 
    q=F[(F.mouse==m)&(F.session==s)]; return {k:q[q.kind==k].iloc[0].to_dict() for k in['data','seg']}
for m,s in [('1255','Def5'),('1049','SI1')]:
    t=time.time(); a=csds.read_member(rows(m,s)['data']); b=csds.read_member(rows(m,s)['seg']); t1=time.time(); r=csds.process(a,b); print(t1-t,time.time()-t1)
    print({k:(v if not hasattr(v,'shape') or v.size<4 else v.shape) for k,v in r.items()})
    print(r['dist'].mean(), r['angle'].mean(), (r['dist']<10).mean(), (r['angle']<50).mean(), r['NeuP'].mean()*5, r['step'].mean()*300, r['compass'].mean())
E
cd $TMPDIR/w && v/bin/python t1.py $OLDPWD/entries/larosa-2025
```

**Agent calls Bash**

```bash
sed -n 60,200p <(fold -s -w 250 paper/10.1016-j.bpsgos.2025.100455.txt) | grep -n -iE "reactivat|approach|escape|4A|4B|S2A|legend" | cut -c1-600 | head -40; curl -sIL "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11925529/supplementaryFiles" | head -20; ls schemas tools; python3 -c "
import json;print(json.dumps(json.load(open('schemas/attempt.schema.json')),indent=0)[:9000])"
```

```
kind           data  seg
group session           
con   Def2        7    7
      Def5        8    8
      Def8        8    8
      SI1         7    7
      SI2         7    7
res   Def2       10   10
      Def5        8    8
      Def8       10   10
      SI1         9    9
      SI2         9    9
sus   Def2        6    6
      Def5        8    8
      Def8        7    7
      SI1         6    6
      SI2         6    6
SI1==SI2 22 22
dup crc other 0 unique GB 2.458191989
8.372153043746948 0.04513382911682129
[... 6 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/larosa-2025/csds.py <<'E'


def _job(rows):
    try:
        return load_one(rows)
    except Exception as e:
        raise RuntimeError(rows["data"]["name"] + ": " + repr(e))


def load_all(files, workers=8, each=None):
    """Every distinct recording, reduced: {(group, mouse, session): dict}. SI1 and SI2 are byte for
    byte the same file, so each SIT is read once, under the session name SIT."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    jobs = {}
    for (g, m, s), q in files.groupby(["group", "mouse", "session"]):
        if s == "SI2":
            continue
        jobs[(g, m, "SIT" if s == "SI1" else s)] = {k: q[q.kind == k].iloc[0].to_dict() for k in ["data", "seg"]}
    out = {}
    order = sorted(jobs, key=lambda k: -jobs[k]["data"]["csize"])
    with ProcessPoolExecutor(workers) as ex:
        fut = {ex.submit(_job, jobs[k]): k for k in order}
        for f in as_completed(fut):
            out[fut[f]] = f.result()
            if each:
                each(fut[f], out[fut[f]])
    return {k: out[k] for k in sorted(out)}
E
cat > $TMPDIR/w/loadall.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,sys.argv[1])
import csds,pandas as pd
if __name__=='__main__':
    t=time.time(); F=pd.read_pickle('files.pkl')
    R=csds.load_all(F)
    pickle.dump(R,open('R.pkl','wb'))
    print(len(R),time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
E=$PWD/entries/larosa-2025; cd $TMPDIR/w && OMP_NUM_THREADS=1 v/bin/python loadall.py $E; ls -la R.pkl; free -g|head -2
curl -s -o s.zip -w '%{http_code} %{size_download} %{content_type}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11925529/supplementaryFiles"; file s.zip; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11925529" | head -c 3000; echo; md5sum paper/*mmc2.xlsx
cat > $TMPDIR/w/cmp.py <<'E'
import pickle,numpy as np,openpyxl,pandas as pd
R=pickle.load(open('R.pkl','rb'))
wb=openpyxl.load_workbook('paper/10.1016-j.bpsgos.2025.100455.supp-mmc2.xlsx',data_only=True)
def block(ws,top,col,cols=('Def2','Def5','Def8')):
    v=[list(r) for r in wb[ws].iter_rows(values_only=True)]; out={}
    for r in v[top+1:top+13]:
        for g in range(3):
            for s in range(len(cols)):
                m=r[col+g]; x=r[col+3+g*len(cols)+s]
                if r[col+2] in('Mean',): return out
                if m is not None and isinstance(x,(int,float)): out[(str(m),cols[s])]=x
    return out
def find(ws,txt):
    for i,r in enumerate(wb[ws].iter_rows(values_only=True)):
        for j,c in enumerate(r):
            if isinstance(c,str) and c.strip()==txt: return i+1,j
def comp(name,ws,txt,f,cols=('Def2','Def5','Def8')):
    t,c=find(ws,txt); b=block(ws,t,c,cols)
    key={(m,s):r for (g,m,s),r in R.items()}
    d=[]
    for (m,s),x in b.items():
        k=(m,'SIT') if s.startswith('SIT') else (m,s)
        if k not in key: print(name,'missing',m,s); continue
        y=f(key[k]) if not s.startswith('SIT') else f(key[k],s)
        d.append((m,s,x,y))
    d=pd.DataFrame(d,columns=['m','s','paper','mine']); d['diff']=d.mine-d.paper
    bad=d[abs(d['diff'])>0.02*abs(d.paper)+1e-3]
    print(f'== {name}: n={len(d)} within 2%: {len(d)-len(bad)}'); print(bad.round(4).to_string())
    return d
if __name__=='__main__':
    comp('dist','Figure 1','Fig 1c DistHead',lambda r:r['dist'].mean())
    comp('angle','Figure 1','Fig 1c AngleHead',lambda r:np.nanmean(r['angle']))
    comp('D10','Figure 2','Fig 2a D10',lambda r:(r['dist']<10).mean())
    comp('A50','Figure 2','Fig 2a A50',lambda r:(r['angle']<50).mean())
    comp('far','Fig S2','Fig S2a Dfar',lambda r:(r['dist']>25).mean())
    comp('comp','Fig S2','Fig S2b Compass',lambda r:np.nanmean(r['compass']))
    comp('disp','Fig S2','Fig S2c Displacement per min',lambda r:r['step'].mean()*300)
    comp('isr','Fig S2','Fig S2d Spiking',lambda r:r['NeuP'].mean()*5)
    def sit(k):
        def f(r,s):
            g=r['seg']; e2=g.get('endS2new',g['endS2'])
            a,b=(g['startS1'],g['endS1']) if s=='SIT1' else (g['startS2'],e2)
            return np.nanmean(r[k][a-1:b])
        return f
    comp('sitd','Figure 1','Fig 1d SIT DistHead',sit('dist'),('SIT1','SIT2'))
    comp('sita','Figure 1','Fig 1d AngleHead',sit('angle'),('SIT1','SIT2'))
    for k,r in R.items():
        g=r['seg']; print(*k,r['n'],r['n_cnmfe'],r['raw_len'],r['cnmfe_frames'],r['ca_clock'],r['coord_rows'],r['behav_clock'],round(r['dur_s']),'empty',r['empty_bins'],'back',r['clock_back'],'nan',r['nan_rows'],'xp',round(r['xprob'],3),'A',r['A'].shape, g['mouseID'],g['session'],[g.get(x) for x in('startS1','endS1','startS2','endS2','endS2new')] if 'startS1' in g else '', 'rng',[round(float(f(r[c])),0) for c in('hx','hy') for f in(np.min,np.max)])
E
cd $TMPDIR/w; v/bin/python cmp.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/larosa-2025/csds.py <<'E'


# ------------------------------------------------------------------ bouts, ensembles, CSI
def bouts(mask, minlen=5):
    """Interaction frames and events (header C, ensemble.m): the first 25 and last 16 frames are
    cleared, and an event is the fifth frame of a run. Returns B (all interaction frames left), the
    events, and Bb (only the frames of runs of at least 5 frames)."""
    b = np.array(mask, bool)
    b[:25] = False
    b[-16:] = False
    d = np.diff(np.r_[0, b.astype(int), 0])
    on, off = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    keep = off - on >= minlen
    bb = np.zeros(len(b), bool)
    for a, z in zip(on[keep], off[keep]):
        bb[a:z] = True
    return b, on[keep] + minlen - 1, bb


def close_mask(r):
    return (r["dist"] < 10) & (r["angle"] < 50)       # D10 and A50


def far_mask(r):
    return (r["dist"] > 25) & (r["angle"] < 50)       # binning.m Behav_A50_Dfar


def windows(ev):
    return ev[:, None] + np.arange(-PRE, POST + 1)[None, :]


def ensemble(NeuP, ev, frac=0.4, strict=False):
    """Neurons active (one inferred spike or more, 25 frames before to 15 after) in at least `frac` of
    the events (Methods); strict=True is ensemble.m's rule, count > fix(frac x events)."""
    if len(ev) == 0:
        return np.zeros(0, int)
    act = NeuP[:, windows(ev)].any(axis=2).sum(1)
    if strict:
        return np.flatnonzero(act > int(frac * len(ev) + 1e-9))
    return np.flatnonzero(act >= frac * len(ev) - 1e-9)


def cosine(c, b):
    c, b = np.asarray(c, float), np.asarray(b, float)
    d = np.linalg.norm(c) * np.linalg.norm(b)
    return float(c @ b / d) if d > 0 else np.nan


def event_rate(NeuP, ens, ev):
    """Inferred spikes per second and neuron around the events: sum over the 41 frames / 8 s (mlx)."""
    if len(ev) == 0 or len(ens) == 0:
        return np.nan
    return float(NeuP[ens][:, windows(ev)].sum(2).mean() / 8)


def shuffle_csi(c, v, rng, runs=10000):
    """CSI of c with v cut into 8 consecutive pieces and rebuilt in `runs` distinct random orders
    (ensemble.m). c.v is summed piece by piece for every offset at which a piece can land."""
    c, v = np.asarray(c, float), np.asarray(v, float)
    n = len(v); q = n // 8
    cut = [k * q for k in range(8)] + [n]
    perms = PERMS[rng.permutation(len(PERMS))[:runs]]
    lens = np.diff(cut)
    pieces = [v[cut[k]:cut[k + 1]] for k in range(8)]
    # a piece starts at slot*q, or slot*q + (longer last piece - q) when the last piece came before it
    extra = lens[7] - q
    dot = np.zeros((8, 8, 2))
    for k in range(8):
        for s in range(8):
            for e in range(2):
                a = s * q + e * extra
                if a + lens[k] <= n:
                    dot[k, s, e] = c[a:a + lens[k]] @ pieces[k]
    poslast = np.argmax(perms == 7, axis=1)
    slots = np.arange(8)[None, :]
    after = (slots > poslast[:, None]).astype(int)
    tot = dot[perms, slots, after].sum(1)
    return tot / (np.linalg.norm(c) * np.linalg.norm(v))


PERMS = np.array(list(itertools.permutations(range(8))), dtype=np.int8)


# ------------------------------------------------------------------ spatial information
def _binpicker(x, nbins):
    """Bin edges of MATLAB's discretize(x, nbins), used only for the code variant."""
    lo, hi = x.min(), x.max()
    raw = (hi - lo) / nbins
    p = 10.0 ** np.floor(np.log10(raw))
    w = p * np.floor(raw / p)
    left = min(w * np.floor(lo / w), lo)
    ll, ul = (hi - left) / nbins, (hi - left) / (nbins - 1)
    p10 = 10.0 ** np.floor(np.log10(ul - ll))
    w = p10 * np.ceil(ll / p10)
    return np.r_[left + w * np.arange(nbins), max(left + nbins * w, hi)]


def spatial_info(r, frames=None, code=False, NeuP=None, min_speed=5.0):
    """Spatial information per neuron, bits/s (Methods; header, claim fig4c): sum p lambda_x
    log2(lambda_x / lambda) over 2 x 2 cm bins, moving frames only. code=True repeats csi.m, whose
    occupancy is divided by all frames and whose per-bin spikes are taken at misplaced frames."""
    P = r["NeuP"] if NeuP is None else NeuP
    x, y = r["hx"], r["hy"]
    mv = r["speed"] >= min_speed
    if frames is not None:
        mv = mv & frames
    f = np.flatnonzero(mv)
    if len(f) == 0:
        return np.full(len(P), np.nan)
    x0, x1, y0, y1 = np.fix(x.min()), np.ceil(x.max()), np.fix(y.min()), np.ceil(y.max())
    nx, ny = int(np.ceil((x1 - x0) / 2)), int(np.ceil((y1 - y0) / 2))
    if code:
        ix = np.clip(np.searchsorted(_binpicker(x, nx), x, "right") - 1, 0, nx - 1)
        iy = np.clip(np.searchsorted(_binpicker(y, ny), y, "right") - 1, 0, ny - 1)
    else:
        ix = np.clip(np.floor((x - x0) / 2).astype(int), 0, nx - 1)
        iy = np.clip(np.floor((y - y0) / 2).astype(int), 0, ny - 1)
    b = (ix * ny + iy)[f]
    occ = np.bincount(b, minlength=nx * ny).astype(float)
    M = sp.csr_matrix((np.ones(len(f)), (np.arange(len(f)), b)), shape=(len(f), nx * ny))
    src = np.arange(len(f)) if code else f
    cnt = np.asarray(P[:, src].astype(float) @ M)
    u = occ > 0
    lam = P[:, f].mean(1) * FS
    lx = cnt[:, u] / occ[u] * FS
    p = occ[u] / (len(x) if code else len(f))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = p * lx * np.log2(lx / lam[:, None])
    out = np.nansum(np.where(np.isfinite(t), t, 0), axis=1)
    if not code:
        out[lam == 0] = np.nan
    return out
E
cat > $TMPDIR/w/cmp2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import csds, numpy as np, cmp
from cmp import comp,R
np.seterr(all='ignore')
def E(r,strict):
    if ('e',strict) not in r:
        B,ev,Bb=csds.bouts(csds.close_mask(r)); _,ef,_=csds.bouts(csds.far_mask(r))
        ens=csds.ensemble(r['NeuP'],ev,.4,strict); C=r['NeuP'][ens].mean(0) if len(ens) else np.zeros(r['frames'])
        r[('e',strict)]=(B,ev,Bb,ef,ens,C)
    return r[('e',strict)]
for st in (True,False):
    print('########## strict',st)
    comp('nint','Figure 4','Fig 4a #Interactions',lambda r:len(E(r,st)[1]))
    comp('csi','Figure 3','Fig 3b CSI',lambda r:csds.cosine(E(r,st)[5],E(r,st)[0]))
    comp('size','Figure 3','Fig 3c Ensemble size',lambda r:len(E(r,st)[4])/r['n'])
    comp('msi code','Figure 4','Fig 4c Mean spatial information',lambda r:np.nanmean(csds.spatial_info(r,code=True)[E(r,st)[4]]))
print('csi bouts only'); comp('csi','Figure 3','Fig 3b CSI',lambda r:csds.cosine(E(r,True)[5],E(r,True)[2]))
E
cd $TMPDIR/w; v/bin/python cmp2.py $OLDPWD/entries/larosa-2025
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for i in 1 3 4; do curl -s -o gr$i.jpg https://pmc-oa-opendata.s3.amazonaws.com/PMC11925529.1/gr$i.jpg; done; curl -s "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11925529" | grep -o "<Key>[^<]*" ; curl -s https://pmc-oa-opendata.s3.amazonaws.com/PMC11925529.1/mmc2.xlsx | md5sum; which pdftoppm; uv pip install -q -p v/bin/python pymupdf; v/bin/python -c "
import fitz;d=fitz.open('paper/10.1016-j.bpsgos.2025.100455.supp-mmc1.pdf')
print(len(d))
for i,p in enumerate(d): p.get_pixmap(dpi=90).save(f's{i}.png'); print(p.get_text()[:1500])"
```

```
########## strict True
== nint: n=69 within 2%: 69
Empty DataFrame
Columns: [m, s, paper, mine, diff]
Index: []
== csi: n=69 within 2%: 69
Empty DataFrame
Columns: [m, s, paper, mine, diff]
Index: []
== size: n=69 within 2%: 68
       m     s  paper    mine    diff
11  1235  Def5  0.265  0.2781  0.0131
== msi code: n=69 within 2%: 51
       m     s   paper    mine    diff
5   1035  Def5  0.0218  0.0194 -0.0024
19  1239  Def8  0.0154  0.0120 -0.0034
21  1051  Def5  0.0291  0.0329  0.0038
24  1182  Def5  0.0678  0.0648 -0.0030
28  1242  Def8  0.0497  0.0471 -0.0026
29  1250  Def2  0.0211  0.0197 -0.0014
[... 142 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E' 2>/dev/null
import pymupdf
d=pymupdf.open('paper/10.1016-j.bpsgos.2025.100455.supp-mmc1.pdf')
for i in (1,2):
    d[i].get_pixmap(dpi=130).save(f's{i}.png')
E
ls -la *.png *.jpg
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/gr3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/gr4.jpg"
}
```

Result: no output.

**Agent**

Figure S1A gives the zones: corner squares of about 9.4 cm at the field's scale. Next I check the SIT ensemble numbers and the three recordings the paper left out of the ensemble analysis.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cmp3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import csds, numpy as np, cmp, warnings
warnings.filterwarnings('ignore')
from cmp import comp,R
np.seterr(all='ignore')
def lim(r):
    g=r['seg']; return g['startS1']-1,g['endS1'],g['startS2']-1,g.get('endS2new',g['endS2']),g['endS2']
print('excluded recs')
for k in [('con','1188','Def2'),('con','1188','Def8'),('sus','1049','Def8')]:
    r=R[k]; B,ev,_=csds.bouts(csds.close_mask(r)); 
    act=r['NeuP'][:,csds.windows(ev)].any(2).sum(1) if len(ev) else np.zeros(1)
    print(k,len(ev),B.sum(),'max frac',act.max()/max(len(ev),1), 'far',len(csds.bouts(csds.far_mask(r))[1]))
def E(r,s,trim,strict=True):
    a,b,c,d,e=lim(r); m=csds.close_mask(r).copy()
    if s=='SIT1': m[c:e]=False
    else:
        m[:c]=False
        if trim: m[d:]=False
    B,ev,Bb=csds.bouts(m); ens=csds.ensemble(r['NeuP'],ev,.4,strict); return B,ev,ens
for trim in (False,True):
    print('trim',trim)
    comp('nint','Figure 4','Fig 4a #Interactions SIT',lambda r,s:(E(r,s,trim)[1]+1<lim(r)[3]).sum(),('SIT1','SIT2'))
    comp('msi','Figure 4','Fig 4c mMSI SIT',lambda r,s:np.nanmean(csds.spatial_info(r,code=True)[E(r,s,trim)[2]]),('SIT1','SIT2'))
comp('msi all cells code','Figure 4','Fig 4c mMSI SIT',lambda r,s:np.nanmean(csds.spatial_info(r,code=True)),('SIT1','SIT2'))
for k,r in R.items():
    if k[2]=='SIT':
        a,b,c,d,e=lim(r)
        print(k,'S1 %.0fs S2 %.0fs full S2 %.0fs rec %.0f'%((b-a)/5,(d-c)/5,(e-c)/5,r['frames']/5),'target',np.round(r['target'],1),'nose rng',np.round(np.percentile(r['nx'],[.1,99.9]),1),np.round(np.percentile(r['ny'],[.1,99.9]),1),'ens',[len(E(r,s,True)[2]) for s in('SIT1','SIT2')],'ev',[len(E(r,s,True)[1]) for s in('SIT1','SIT2')])
E
cd $TMPDIR/w; v/bin/python cmp3.py $OLDPWD/entries/larosa-2025 | grep -v "^Index\|^Col\|^Empty"
```

```
excluded recs
('con', '1188', 'Def2') 52 638 max frac 0.40384615384615385 far 13
('con', '1188', 'Def8') 41 445 max frac 0.3902439024390244 far 17
('sus', '1049', 'Def8') 44 935 max frac 0.3181818181818182 far 43
trim False
nint missing 3472 SIT1
nint missing 3472 SIT2
== nint: n=40 within 2%: 40
== msi: n=40 within 2%: 40
trim True
nint missing 3472 SIT1
nint missing 3472 SIT2
== nint: n=40 within 2%: 40
== msi: n=40 within 2%: 32
       m     s   paper    mine    diff
5   1235  SIT2  0.1157  0.1211  0.0054
9   1179  SIT2  0.0977  0.1023  0.0046
11  1239  SIT2  0.0934  0.1030  0.0096
19  1250  SIT2  0.0903  0.0943  0.0040
21  1183  SIT2  0.1203  0.1057 -0.0146
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; git clone -q --depth 1 https://github.com/zivlab/CellReg cr; cd cr; git log -1 --format='%H %cd'; ls -R . | head -60; grep -vE '^\s*%' demo.m 2>/dev/null | head -150 || true; which octave matlab; wc -l CellReg/*.m | tail -40
```

```
70668513c665e1cb0de218c33264b8736f2976eb Thu Jul 2 12:38:59 2026 -0700
.:
CellReg
CellReg_setup.m
Docs
GUI
Helper
LICENSE.txt
README.md
SampleData

./CellReg:
adjust_FOV_size.m
align_images.m
check_if_in_overlapping_FOV.m
choose_best_model.m
cluster_cells.m
compute_centroid_distances_model.m
compute_centroid_locations.m
compute_centroids_projections.m
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dims.py <<'E'
import pickle,numpy as np,collections
R=pickle.load(open('R.pkl','rb'))
for k,r in R.items():
    A=r['A'].tocsc(); d=A.shape[0]; c=collections.Counter(); nn=[]
    for j in range(min(A.shape[1],60)):
        a,b=A.indptr[j],A.indptr[j+1]
        idx=np.sort(A.indices[a:b][A.data[a:b]>0.2*A.data[a:b].max()]) if b>a else np.array([])
        nn.append(len(idx))
        if len(idx)<5: continue
        st=idx[np.r_[True,np.diff(idx)>1]]; c.update(np.diff(st).tolist())
    div=[q for q in range(100,d//100+1) if d%q==0]
    tot=sum(c.values()); best=sorted(div,key=lambda q:-sum(c[q+e] for e in(-1,0,1)))[:2]
    print(*k,d,[(q,d//q,round(sum(c[q+e] for e in(-3,-2,-1,0,1,2,3))/tot,2)) for q in best],'px/cell',np.median(nn), 'zero cells',sum(np.diff(A.indptr)==0))
E
cd $TMPDIR/w; v/bin/python dims.py
```

```
con 1022 Def5 166400 [(320, 520, 0.9), (325, 512, 0.1)] px/cell 287.5 zero cells 0
con 1022 Def8 166400 [(320, 520, 0.88), (325, 512, 0.1)] px/cell 296.0 zero cells 0
con 1144 Def2 285420 [(426, 670, 0.83), (402, 710, 0.0)] px/cell 269.5 zero cells 0
con 1144 Def5 285420 [(426, 670, 0.84), (402, 710, 0.01)] px/cell 250.0 zero cells 0
con 1144 Def8 285420 [(426, 670, 0.8), (2130, 134, 0.0)] px/cell 276.0 zero cells 0
con 1144 SIT 360960 [(480, 752, 0.79), (470, 768, 0.03)] px/cell 270.0 zero cells 0
con 1179 Def2 297964 [(457, 652, 0.58), (163, 1828, 0.0)] px/cell 358.5 zero cells 0
con 1179 Def5 297964 [(457, 652, 0.61), (163, 1828, 0.0)] px/cell 347.0 zero cells 0
con 1179 Def8 297964 [(457, 652, 0.81), (163, 1828, 0.0)] px/cell 284.0 zero cells 0
con 1179 SIT 360960 [(480, 752, 0.6), (470, 768, 0.03)] px/cell 367.5 zero cells 0
con 1182 Def2 258100 [(445, 580, 0.97), (100, 2581, 0.0)] px/cell 250.0 zero cells 0
con 1182 Def5 258100 [(445, 580, 0.97), (100, 2581, 0.0)] px/cell 263.5 zero cells 0
con 1182 Def8 258100 [(445, 580, 0.98), (100, 2581, 0.0)] px/cell 275.5 zero cells 0
con 1182 SIT 360960 [(480, 752, 0.94), (470, 768, 0.0)] px/cell 256.0 zero cells 0
con 1183 Def2 281748 [(443, 636, 0.95), (106, 2658, 0.0)] px/cell 307.5 zero cells 0
con 1183 Def5 281748 [(443, 636, 0.97), (106, 2658, 0.0)] px/cell 283.0 zero cells 0
con 1183 Def8 281748 [(443, 636, 0.93), (106, 2658, 0.0)] px/cell 300.5 zero cells 0
con 1183 SIT 360960 [(480, 752, 0.94), (470, 768, 0.0)] px/cell 306.5 zero cells 0
con 1186 Def2 292600 [(418, 700, 0.89), (100, 2926, 0.0)] px/cell 324.5 zero cells 0
con 1186 Def5 292600 [(418, 700, 0.94), (100, 2926, 0.0)] px/cell 334.0 zero cells 0
[... 75 more lines not kept]
```

**Agent**

Footprint image sizes can be recovered from the pixel layout, so cells can be registered. No MATLAB or Octave is available here, so I'll read CellReg's defaults and algorithm in order to port it.

**Agent calls Bash**

```bash
cd $TMPDIR/w/cr/CellReg; grep -vE '^\s*$' demo.m | sed -n 1,230p | cut -c1-200
```

```
%% Method overview:
% This is an implementation of a probabilistic approach for the
% identification of the same neurons (cell registration) across multiple sessions
% in Ca2+ imaging data, developed by Sheintuch et al., 2017.
% Input: The inputs for the cell registration method are the spatial footprints of
% cellular activity (weighted ROIs) of the cells that were detected in the different
% sessions. Each spatial footprint is a matrix the size of the frame and
% each pixel's value represents its contribution to the
% cell's fluorescence.
% Output: The main output for the cell registration method is the obtained mapping of
% cell identity across all registered sessions. It is a matrix the size of
% the final number of registered cells by the number of registered
% sessions. Each entry holds the index for the cell in a given session.
% Other outputs include:
% 1. register scores - providing with the registration quality of each cell register
% 2. log file - with all the relevant information regarding the data, registration
% configurations, and a summary of the registration results and quality.
% 3. figures - saved automatically in a designated folder.
% The code includes the following stages:
% 1. Loading the spatial footprints of cellular activity from the different sessions.
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/cr/CellReg; for f in normalize_spatial_footprints compute_footprints_projections compute_centroid_locations compute_centroids_projections align_images; do echo "=== $f"; grep -vE '^\s*(%.*)?$' $f.m; done | head -c 28000
```

```
=== normalize_spatial_footprints
function [normalized_spatial_footprints]=normalize_spatial_footprints(spatial_footprints, varargin)
if nargin > 1
    write_path = varargin{1};
else 
    write_path = [];
end
pixel_threshold=0; % to change pixels with low signal to zero (between 0-1)
number_of_sessions=size(spatial_footprints,2);
normalized_spatial_footprints=cell(1,number_of_sessions);
disp('Normalizing spatial footprints:')
display_progress_bar('Terminating previous progress bars',true)    
for n=1:number_of_sessions
    display_progress_bar(['Normalizing spatial footprints for session #' num2str(n) ' - '],false)    
    footprint_dat = get_spatial_footprints(spatial_footprints{n});
    this_session_spatial_footprints = footprint_dat.load_footprints;
    this_session_spatial_footprints = this_session_spatial_footprints.footprints;
    if pixel_threshold > 0
        tmp_max = max(max(this_session_spatial_footprints,[],2),[],3);
        temp_spatial_footprint = this_session_spatial_footprints ./ tmp_max;
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/cr/CellReg; for f in compute_data_distribution compute_centroid_distances_model compute_spatial_correlations_model estimate_number_of_bins estimate_beta_mixture_params choose_best_model compute_p_same; do echo "=== $f"; grep -vE '^\s*(%.*)?$' $f.m; done | head -c 29000
```

```
=== compute_data_distribution
function [all_to_all_indexes,all_to_all_spatial_correlations,all_to_all_centroid_distances,...
    neighbors_spatial_correlations,neighbors_centroid_distances,neighbors_x_displacements,...
    neighbors_y_displacements,NN_spatial_correlations,NNN_spatial_correlations,...
    NN_centroid_distances,NNN_centroid_distances]=compute_data_distribution(...
    spatial_footprints,centroid_locations,maximal_distance)
number_of_sessions=size(spatial_footprints,2);
cell_memory_allocation=10000;
all_to_all_indexes=cell(1,number_of_sessions);
all_to_all_spatial_correlations=cell(1,number_of_sessions);
all_to_all_centroid_distances=cell(1,number_of_sessions);
neighbors_spatial_correlations=zeros(1,number_of_sessions^2*cell_memory_allocation);
neighbors_centroid_distances=zeros(1,number_of_sessions^2*cell_memory_allocation);
neighbors_x_displacements=zeros(1,number_of_sessions^2*cell_memory_allocation);
neighbors_y_displacements=zeros(1,number_of_sessions^2*cell_memory_allocation);
NN_spatial_correlations=zeros(1,number_of_sessions^2*cell_memory_allocation);
NNN_spatial_correlations=zeros(1,number_of_sessions^2*cell_memory_allocation);
NN_centroid_distances=zeros(1,number_of_sessions^2*cell_memory_allocation);
NNN_centroid_distances=zeros(1,number_of_sessions^2*cell_memory_allocation);
neighbor_count=0;
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/cr/CellReg; for f in initial_registration_centroid_distances initial_registration_spatial_correlations cluster_cells transform_distance_to_similarity; do echo "=== $f"; grep -vE '^\s*(%.*)?$' $f.m; done | head -c 29000
```

```
=== initial_registration_centroid_distances
function [cell_to_index_map,registered_cells_centroid_distances,non_registered_cells_centroid_distances]=initial_registration_centroid_distances(maximal_distance,centroid_distance_threshold,centroid_locations)
number_of_sessions=size(centroid_locations,2);
initial_number_of_cells=size(centroid_locations{1},1);
cell_to_index_map=zeros(initial_number_of_cells,number_of_sessions);
cell_to_index_map(:,1)=1:initial_number_of_cells;
centroid_distance_map=zeros(initial_number_of_cells,number_of_sessions);
registered_centroid_locations=centroid_locations{1};
count=0;
duplicate_match_count=0;
neighbor_centroid_distances=zeros(1,number_of_sessions^2*5000);
registered_cells_centroid_distances=zeros(1,number_of_sessions^2*5000);
non_registered_cells_centroid_distances=zeros(1,number_of_sessions^2*5000);
neighbor_count=0;
assigned_count=0;
non_assigned_count=0;
num_candidates=0;
for n=2:number_of_sessions;
    new_centroids=centroid_locations{n};
    for k=1:size(new_centroids,1) % for each cell
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s -o gr2.jpg https://pmc-oa-opendata.s3.amazonaws.com/PMC11925529.1/gr2.jpg; v/bin/python -c "
from PIL import Image
im=Image.open('gr2.jpg');print(im.size)
w,h=im.size; im.crop((0,int(h*.28),w,int(h*.6))).resize((1400,int(1400*h*.32/w))).save('g2b.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/g2b.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cat > entries/larosa-2025/cellreg.py <<'E'
"""Matching neurons across sessions, after CellReg (Sheintuch et al. 2017; github.com/zivlab/CellReg,
commit 7066851), which the paper used (Methods, Social Ensembles, paragraph 2) without giving its
settings. CellReg is MATLAB code and cannot run here, so its stages are written again with the
defaults of its demo.m: rigid alignment (translation, and rotation up to 30 degrees in 0.5 degree
steps) of the centroid maps, a mixture model of the spatial correlations and one of the centroid
distances of neighbouring cell pairs (closer than 14 um), the better of the two chosen by CellReg's
cost, and registration at P_same >= 0.5.

Differences from CellReg, none expected to matter beyond a few cells: centroids are the
weighted mean of the pixels above half maximum, not a Gaussian fit; footprints are moved with bilinear
weights; clusters are formed by joining pairs in order of decreasing P_same with at most one cell per
session, in place of CellReg's iterative reassignment. A mouse with fewer than 60 neighbouring pairs,
or a fit that fails, takes demo.m's fixed correlation threshold of 0.65.

ASSUMPTION: 0.93 um per pixel (700 um over the 752 pixels of the Miniscope v3 sensor). The dataset
gives no scale. The notebook repeats the analysis with other values.
"""
import collections

import numpy as np
import scipy.sparse as sp
from scipy import optimize, special, stats

UM = 0.93
MAXD_UM = 14.0
CANVAS = (560, 832)   # holds the 480 x 752 sensor with a margin; rows, columns


def image_rows(A):
    """Rows of the image a footprint matrix was unrolled from (column by column). The dataset does not
    give it. It is the divisor of the pixel count at which the pixel runs of a cell repeat."""
    A = A.tocsc()
    d = A.shape[0]
    c = collections.Counter()
    for j in range(min(A.shape[1], 80)):
        a, b = A.indptr[j], A.indptr[j + 1]
        if b - a < 5:
            continue
        idx = np.sort(A.indices[a:b][A.data[a:b] > 0.2 * A.data[a:b].max()])
        st = idx[np.r_[True, np.diff(idx) > 1]]
        c.update(np.diff(st).tolist())
    div = [q for q in range(100, d // 100 + 1) if d % q == 0]
    # the run starts of a round cell shift by a pixel or two between columns, symmetrically
    score = lambda q: sum(c[q + e] * w for e, w in ((-2, .5), (-1, .8), (0, 1), (1, .8), (2, .5)))
    best = sorted(div, key=score, reverse=True)
    return best[0], score(best[0]) / max(sum(c.values()), 1), (score(best[1]) / max(score(best[0]), 1e-9) if len(best) > 1 else 0)


def cells(A):
    """Pixel lists (row, column, weight) and half-maximum centroids (x, y) of the footprints."""
    A = A.tocsc()
    d1 = image_rows(A)[0]
    px, cen = [], np.zeros((A.shape[1], 2))
    for j in range(A.shape[1]):
        a, b = A.indptr[j], A.indptr[j + 1]
        i, w = A.indices[a:b], A.data[a:b].astype(float)
        r, c = i % d1, i // d1
        k = w >= 0.5 * w.max()
        cen[j] = np.average(c[k], weights=w[k]), np.average(r[k], weights=w[k])
        px.append((r, c, w))
    return dict(px=px, cen=cen, shape=(d1, A.shape[0] // d1))


def _raster(p, shape, s):
    """Centroid map with a small blob per cell, at s pixels per bin."""
    q = np.round(p / s).astype(int)
    im = np.zeros((shape[0] // s, shape[1] // s))
    for dx, dy, w in ((0, 0, 1), (1, 0, .5), (-1, 0, .5), (0, 1, .5), (0, -1, .5), (1, 1, .25), (-1, 1, .25), (1, -1, .25), (-1, -1, .25)):
        x, y = q[:, 0] + dx, q[:, 1] + dy
        ok = (x >= 0) & (y >= 0) & (x < im.shape[1]) & (y < im.shape[0])
        np.add.at(im, (y[ok], x[ok]), w)
    return im


def _rot(p, deg, c):
    t = np.radians(deg)
    q = p - c
    return np.c_[q[:, 0] * np.cos(t) - q[:, 1] * np.sin(t), q[:, 0] * np.sin(t) + q[:, 1] * np.cos(t)] + c


def align(ref, mov, maxrot=30.0):
    """Rotation and translation that bring `mov` centroids onto `ref`, by the peak of the normalised
    cross-correlation of the centroid maps; the shift is then refined with the matched cells."""
    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    s = 2
    size = (2 * CANVAS[0] // s, 2 * CANVAS[1] // s)
    R = np.conj(np.fft.rfft2(_raster(ref, CANVAS, s), size))
    nr = np.sqrt((_raster(ref, CANVAS, s) ** 2).sum())
    lim = np.zeros(size, bool)       # CellReg keeps the central third of the shifts
    a, b = CANVAS[0] // s // 3, CANVAS[1] // s // 3
    lim[np.ix_(np.r_[0:a + 1, size[0] - a:size[0]], np.r_[0:b + 1, size[1] - b:size[1]])] = True
    def peak(deg):
        m = _raster(_rot(mov, deg, c), CANVAS, s)
        x = np.fft.irfft2(np.fft.rfft2(m, size) * R, size) / (nr * np.sqrt((m ** 2).sum()) + 1e-9)
        x[~lim] = -1
        k = np.unravel_index(np.argmax(x), size)
        dy, dx = [(v if v < n // 2 else v - n) * s for v, n in zip(k, size)]
        return x[k], -dx, -dy
    degs = np.arange(-maxrot, maxrot + .25, 0.5)
    v = [peak(d) for d in degs]
    i = int(np.argmax([q[0] for q in v]))
    corr, dx, dy = v[i]
    rot = degs[i]
    p = _rot(mov, rot, c) + [dx, dy]
    for rad in (6, 4):                    # sub-pixel shift from mutual nearest neighbours
        D = np.hypot(*(p[:, None, :] - ref[None]).transpose(2, 0, 1))
        j = D.argmin(1)
        ok = (D.argmin(0)[j] == np.arange(len(p))) & (D[np.arange(len(p)), j] < rad)
        if ok.sum() >= 3:
            e = np.median(ref[j[ok]] - p[ok], axis=0)
            p, dx, dy = p + e, dx + e[0], dy + e[1]
    return dict(rot=float(rot), dx=float(dx), dy=float(dy), corr=float(corr), cen=p)


def _moved(cs, al):
    """Footprints on the common canvas after alignment, one row per cell."""
    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    I, J, V = [], [], []
    for k, (r, col, w) in enumerate(cs["px"]):
        q = np.c_[col, r].astype(float)
        if al is not None:
            q = _rot(q, al["rot"], c) + [al["dx"], al["dy"]]
        q = q + 20                        # margin for shifts to the left and up
        f = np.floor(q).astype(int)
        u = q - f
        for ex in (0, 1):
            for ey in (0, 1):
                ww = w * (u[:, 0] if ex else 1 - u[:, 0]) * (u[:, 1] if ey else 1 - u[:, 1])
                x, y = f[:, 0] + ex, f[:, 1] + ey
                ok = (x >= 0) & (y >= 0) & (x < CANVAS[1]) & (y < CANVAS[0]) & (ww > 0)
                I.append(np.full(ok.sum(), k)); J.append((y * CANVAS[1] + x)[ok]); V.append(ww[ok])
    n = CANVAS[0] * CANVAS[1]
    return sp.csr_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(len(cs["px"]), n))


def _pairs(M1, c1, M2, c2, maxd):
    """Neighbouring pairs of two sessions: indices, centroid distance (pixels), spatial correlation."""
    D = np.hypot(*(c1[:, None, :] - c2[None]).transpose(2, 0, 1))
    i, j = np.nonzero(D < maxd)
    if len(i) == 0:
        return i, j, np.zeros(0), np.zeros(0)
    n = M1.shape[1]
    dot = np.asarray((M1 @ M2.T).tocsr()[i, j]).ravel()
    m1, m2 = np.asarray(M1.mean(1)).ravel(), np.asarray(M2.mean(1)).ravel()
    s1 = np.sqrt(np.asarray(M1.multiply(M1).mean(1)).ravel() - m1 ** 2)
    s2 = np.sqrt(np.asarray(M2.multiply(M2).mean(1)).ravel() - m2 ** 2)
    return i, j, D[i, j], (dot / n - m1[i] * m2[j]) / (s1[i] * s2[j])


def _model_corr(r, nb):
    """compute_spatial_correlations_model.m: 1 - correlation as a mixture of a lognormal (same cell)
    and a beta (different cells), fitted by EM. Returns bin centres, P_same and CellReg's cost."""
    x = (np.arange(nb) + .5) / nb
    r = np.clip(r[r >= 0], 1e-10, 1 - 1e-10)
    d = 1 - r
    hi, lo = d[r >= .7], r[r < .7]
    if len(hi) < 5 or len(lo) < 5:
        return None
    mu, sg = np.log(hi).mean(), np.log(hi).std() + 1e-3
    m, v = (1 - lo).mean(), (1 - lo).var()
    k = m * (1 - m) / v - 1
    p, q, pi = m * k, (1 - m) * k, .5
    for _ in range(100):
        a = pi * stats.lognorm.pdf(d, sg, scale=np.exp(mu))
        b = (1 - pi) * stats.beta.pdf(d, p, q)
        w = a / (a + b + 1e-300)
        pi = w.mean()
        mu = (w * np.log(d)).sum() / w.sum()
        sg = np.sqrt((w * (np.log(d) - mu) ** 2).sum() / w.sum()) + 1e-6
        u = 1 - w
        g1, g2 = (u * np.log(d)).sum() / u.sum(), (u * np.log(1 - d)).sum() / u.sum()
        for _ in range(50):               # maximum likelihood of the beta part, Newton steps
            t = special.polygamma(1, p + q)
            H = np.array([[special.polygamma(1, p) - t, -t], [-t, special.polygamma(1, q) - t]])
            st = np.linalg.solve(H, [special.digamma(p) - special.digamma(p + q) - g1,
                                     special.digamma(q) - special.digamma(p + q) - g2])
            p, q = max(p - st[0], p / 5), max(q - st[1], q / 5)
            if np.abs(st).max() < 1e-8:
                break
    same = stats.lognorm.pdf(1 - x, sg, scale=np.exp(mu)); same *= nb / same.sum()
    diff = stats.beta.pdf(1 - x, p, q); diff *= nb / diff.sum()
    same = same / (1 + np.exp(-20 * (x - x.min() - .5)))
    same[:round(nb / 10)] = 0
    ps = pi * same / (pi * same + (1 - pi) * diff + 1e-300)
    h = np.histogram(r, nb, (0, 1))[0] / len(r) * nb
    mse = np.abs(h - pi * same - (1 - pi) * diff).sum() / nb / 2
    i = int(np.argmin(np.abs(ps - .5)))
    cost = diff[i:].sum() / diff.sum() + same[:i + 1].sum() / same.sum() + mse
    return dict(x=x, p=ps, cost=cost if np.isfinite(cost) else np.inf, mse=mse, pi=pi)


def _model_dist(d, maxd, nb):
    """compute_centroid_distances_model.m: a lognormal (same) plus a linear ramp with a sigmoid onset
    (different), fitted to the histogram of distances (um)."""
    x = (np.arange(nb) + .5) / nb * maxd
    h = np.histogram(d, nb, (0, maxd))[0] / len(d) * nb / maxd
    near = np.maximum(d[d < 9], 1e-6)
    if len(near) < 5:
        return None
    f = lambda t, x: (t[0] * stats.lognorm.pdf(x, t[2], scale=np.exp(t[1]))
                      + (1 - t[0]) * t[5] * x / (1 + np.exp(-t[3] * (x - t[4]))))
    b0 = max((h[-1] - h[nb // 2]) / (x[-1] - x[nb // 2]), 1e-3)
    try:
        t = optimize.least_squares(lambda t: f(t, x) - h, [min(len(near) / len(d), .95), np.log(near).mean(), np.log(near).std() + .05, 1, 6, b0],
                                   bounds=([0, -np.inf, 1e-3, 0, 0, 0], [1, np.inf, np.inf, np.inf, np.inf, np.inf])).x
    except Exception:
        return None
    same = stats.lognorm.pdf(x, t[2], scale=np.exp(t[1])); same *= nb / maxd / same.sum()
    diff = x / (1 + np.exp(-t[3] * (x - t[4]))); diff *= nb / maxd / diff.sum()
    ps = t[0] * same / (t[0] * same + (1 - t[0]) * diff + 1e-300)
    ps[0] = ps[1]
    mse = np.abs(h - t[0] * same - (1 - t[0]) * diff).sum() * maxd / nb / 2
    i = int(np.argmin(np.abs(ps - .5)))
    cost = diff[:i + 1].sum() / diff.sum() + same[i:].sum() / same.sum() + mse
    return dict(x=x, p=ps, cost=cost if np.isfinite(cost) else np.inf, mse=mse, pi=t[0])


def register(css, um=UM, aligns=None):
    """css: list of cells() results, one per session, the first the reference. Returns the map
    (registered cells x sessions, -1 where absent) and a summary."""
    n = len(css)
    if aligns is None:
        aligns = [None] + [align(css[0]["cen"], c["cen"]) for c in css[1:]]
    M = [_moved(c, a) for c, a in zip(css, aligns)]
    C = [c["cen"] if a is None else a["cen"] for c, a in zip(css, aligns)]
    P = {(a, b): _pairs(M[a], C[a], M[b], C[b], MAXD_UM / um) for a in range(n) for b in range(a + 1, n)}
    d = np.concatenate([p[2] for p in P.values()]) * um
    r = np.concatenate([p[3] for p in P.values()])
    nb = min(100, 10 * round((40 + len(css[0]["px"]) / 600 * n ** 2) / 10))   # estimate_number_of_bins.m
    mc = _model_corr(r, nb) if len(r) >= 60 else None
    md = _model_dist(d, MAXD_UM, nb) if len(r) >= 60 else None
    if mc is None or not np.isfinite(mc["cost"]):
        used = "fixed 0.65"
        ps = lambda d, r: np.where(r >= .65, r, 0)
    elif md is not None and md["cost"] < mc["cost"]:
        used = "centroid distance"
        ps = lambda d, r: md["p"][np.clip((d * um / MAXD_UM * nb).astype(int), 0, nb - 1)]
    else:
        used = "spatial correlation"
        ps = lambda d, r: np.where(r > 0, mc["p"][np.clip((r * nb).astype(int), 0, nb - 1)], 0)
    E = []
    for (a, b), (i, j, dd, rr) in P.items():
        p = ps(dd, rr)
        k = p >= .5
        E += list(zip(p[k], rr[k], [a] * k.sum(), i[k], [b] * k.sum(), j[k]))
    E.sort(key=lambda e: (-e[0], -e[1]))
    own = {}
    mem = {}
    for s in range(n):
        for i in range(len(css[s]["px"])):
            own[(s, i)] = (s, i); mem[(s, i)] = {s: i}
    for p, rr, a, i, b, j in E:
        u, v = own[(a, i)], own[(b, j)]
        if u != v and not set(mem[u]) & set(mem[v]):
            for s, k in mem[v].items():
                own[(s, k)] = u
            mem[u].update(mem.pop(v))
    out = np.full((len(mem), n), -1)
    for k, m in enumerate(mem.values()):
        for s, i in m.items():
            out[k, s] = i
    matched = [e for e in E if own[(e[2], e[3])] == own[(e[4], e[5])]]
    return out, dict(used=used, aligns=aligns, pairs=len(r),
                     corr_matched=float(np.median([e[1] for e in matched])) if matched else np.nan,
                     threshold=None if mc is None else float(mc["x"][np.argmax(mc["p"] >= .5)]))
E
cat > $TMPDIR/w/tcr.py <<'E'
import sys,time,pickle; sys.path.insert(0,sys.argv[1])
import cellreg,numpy as np
R=pickle.load(open('R.pkl','rb'))
for g,m in [('con','1183'),('res','1254'),('sus','1257')]:
    ks=[k for k in R if k[1]==m]; ks=sorted(ks,key=lambda k:['Def2','Def5','Def8','SIT'].index(k[2]))
    t=time.time(); cs=[cellreg.cells(R[k]['A']) for k in ks]; t1=time.time()
    al=[None]+[cellreg.align(cs[0]['cen'],c['cen']) for c in cs[1:]]; t2=time.time()
    mp,inf=cellreg.register(cs[:3],aligns=al[:3]); t3=time.time()
    print(m,[c['shape'] for c in cs],'t',round(t1-t,1),round(t2-t1,1),round(t3-t2,1)); print([{k:round(v,2) for k,v in a.items() if k!='cen'} for a in al[1:]])
    print(inf['used'],inf['threshold'],inf['corr_matched'],inf['pairs'],'cells',(mp>=0).sum(0),'reg',len(mp),'>=2',((mp>=0).sum(1)>=2).mean())
    mp,inf=cellreg.register(cs,aligns=al); print('with SIT',inf['used'],inf['corr_matched'],[(round(((mp[:,3]>=0)&(mp[:,i]>=0)).sum()/(mp[:,i]>=0).sum(),2)) for i in range(3)])
E
E=$PWD/entries/larosa-2025; cd $TMPDIR/w; OMP_NUM_THREADS=1 v/bin/python tcr.py $E; date -u
```

```
1183 [(443, 636), (443, 636), (443, 636), (480, 752)] t 0.0 3.3 0.6
[{'rot': 27.5, 'dx': -46.62, 'dy': 89.79, 'corr': 0.13}, {'rot': -1.0, 'dx': 4.14, 'dy': 4.35, 'corr': 0.13}, {'rot': -1.5, 'dx': -82.13, 'dy': 4.29, 'corr': 0.16}]
spatial correlation 0.6875 0.8845984031697532 922 cells [167  97 314] reg 452 >=2 0.2323008849557522
with SIT spatial correlation 0.8946255523070588 [np.float64(0.5), np.float64(0.64), np.float64(0.5)]
1254 [(463, 630), (463, 630), (463, 630), (480, 752)] t 0.1 2.2 0.5
[{'rot': 0.0, 'dx': 0.06, 'dy': 0.47, 'corr': 0.3}, {'rot': -0.5, 'dx': 4.04, 'dy': -3.76, 'corr': 0.15}, {'rot': 0.5, 'dx': -9.75, 'dy': -5.7, 'corr': 0.17}]
spatial correlation 0.73 0.8938208977012952 5174 cells [782 691 631] reg 1318 >=2 0.44537177541729894
with SIT spatial correlation 0.8877584492732786 [np.float64(0.4), np.float64(0.48), np.float64(0.45)]
1257 [(421, 636), (421, 636), (421, 636), (480, 752)] t 0.0 2.1 0.1
[{'rot': 0.0, 'dx': 3.25, 'dy': 2.0, 'corr': 0.18}, {'rot': 0.0, 'dx': 2.79, 'dy': 1.99, 'corr': 0.19}, {'rot': -1.0, 'dx': -14.78, 'dy': -53.71, 'corr': 0.16}]
spatial correlation 0.7125 0.9128095740614615 629 cells [104 178 121] reg 269 >=2 0.40148698884758366
with SIT spatial correlation 0.9003299107796128 [np.float64(0.48), np.float64(0.29), np.float64(0.45)]
Sun Dec 27 05:44:59 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/larosa-2025; python3 - <<'E'
s=open('cellreg.py').read()
a=s.index('def _raster('); b=s.index('def _rot(')
s=s[:a]+'''def _raster(p, shape, s, sig=4.0):
    """Map of the cells at s pixels per bin: a Gaussian of a cell's size at each centroid, less a wide
    one, so that the density of cells over the image does not drive the match. It stands for CellReg's
    footprint projections, which CellReg uses when the plain centroid maps correlate below 0.2, as
    they do for most pairs here."""
    im = np.zeros((shape[0] // s, shape[1] // s))
    q = np.round(p / s).astype(int)
    ok = (q[:, 0] >= 0) & (q[:, 1] >= 0) & (q[:, 0] < im.shape[1]) & (q[:, 1] < im.shape[0])
    np.add.at(im, (q[ok, 1], q[ok, 0]), 1)
    return ndimage.gaussian_filter(im, sig / s) - ndimage.gaussian_filter(im, 5 * sig / s)


'''+s[b:]
s=s.replace('from scipy import optimize, special, stats','from scipy import ndimage, optimize, special, stats')
s=s.replace('''            p, dx, dy = p + e, dx + e[0], dy + e[1]
    return dict(rot=float(rot), dx=float(dx), dy=float(dy), corr=float(corr), cen=p)''','''            p, dx, dy = p + e, dx + e[0], dy + e[1]
    near = lambda p: (np.hypot(*(p[:, None, :] - ref[None]).transpose(2, 0, 1)).min(1) < 5).mean()
    chance = np.mean([near(p + o) for o in ([25, 0], [-25, 0], [0, 25], [0, -25])])
    return dict(rot=float(rot), dx=float(dx), dy=float(dy), corr=float(corr), cen=p,
                near=float(near(p)), chance=float(chance))''')
open('cellreg.py','w').write(s)
E
cat > $TMPDIR/w/al.py <<'E'
import sys,time,pickle; sys.path.insert(0,sys.argv[1])
import cellreg,numpy as np
from multiprocessing import Pool
R=pickle.load(open('R.pkl','rb'))
O=['Def2','Def5','Def8','SIT']
def job(m):
    ks=sorted([k for k in R if k[1]==m],key=lambda k:O.index(k[2]))
    cs=[cellreg.cells(R[k]['A']) for k in ks]
    return m,ks,cs,[None]+[cellreg.align(cs[0]['cen'],c['cen']) for c in cs[1:]]
if __name__=='__main__':
    t=time.time(); ms=sorted({k[1] for k in R})
    with Pool(4) as p: out=p.map(job,ms,chunksize=1)
    pickle.dump(out,open('al.pkl','wb')); print(time.time()-t)
    for m,ks,cs,al in out:
        print(ks[0][0],m,ks[0][2],len(cs[0]['px']),*[f"| {k[2]} n{len(c['px'])} rot{a['rot']:.1f} ({a['dx']:.0f},{a['dy']:.0f}) c{a['corr']:.2f} near{a['near']:.2f}/{a['chance']:.2f}" for k,c,a in zip(ks[1:],cs[1:],al[1:])])
E
E=$PWD; cd $TMPDIR/w; OMP_NUM_THREADS=1 v/bin/python al.py $E
```

```
47.43575358390808
con 1022 Def5 199 | Def8 n262 rot0.5 (-2,1) c0.39 near0.51/0.22
sus 1035 Def5 160 | Def8 n227 rot0.5 (8,3) c0.28 near0.32/0.11 | SIT n211 rot10.5 (16,90) c0.09 near0.11/0.04
sus 1049 Def5 286 | Def8 n47 rot-2.0 (-55,-48) c0.12 near0.45/0.23 | SIT n75 rot-28.0 (-186,-95) c0.14 near0.35/0.21
sus 1051 Def2 133 | Def5 n147 rot-0.5 (-21,-100) c0.32 near0.44/0.08 | Def8 n146 rot-0.5 (0,-0) c0.30 near0.39/0.08 | SIT n126 rot-0.5 (-16,-86) c0.20 near0.29/0.08
con 1144 Def2 388 | Def5 n354 rot-0.5 (-0,-1) c0.37 near0.54/0.16 | Def8 n374 rot0.0 (-4,0) c0.26 near0.45/0.15 | SIT n385 rot0.0 (-7,-2) c0.24 near0.37/0.12
con 1179 Def2 84 | Def5 n111 rot0.5 (1,0) c0.19 near0.29/0.11 | Def8 n189 rot5.5 (-9,13) c0.16 near0.19/0.10 | SIT n164 rot-12.5 (-88,-55) c0.14 near0.19/0.10
con 1182 Def2 543 | Def5 n517 rot0.0 (2,-1) c0.30 near0.62/0.33 | Def8 n512 rot0.0 (3,-3) c0.24 near0.54/0.35 | SIT n565 rot0.5 (-2,-22) c0.19 near0.46/0.31
con 1183 Def2 167 | Def5 n97 rot20.0 (-30,78) c0.17 near0.28/0.20 | Def8 n314 rot27.5 (-50,95) c0.14 near0.11/0.06 | SIT n405 rot-1.5 (-82,6) c0.16 near0.19/0.13
con 1186 Def2 430 | Def5 n338 rot-0.5 (0,-1) c0.30 near0.54/0.28 | Def8 n307 rot-1.0 (-1,-2) c0.19 near0.49/0.25 | SIT n257 rot-1.0 (-2,-21) c0.17 near0.34/0.19
con 1188 Def2 34 | Def5 n30 rot-1.0 (-3,-6) c0.24 near0.33/0.08 | Def8 n48 rot6.0 (-21,40) c0.22 near0.25/0.09 | SIT n32 rot3.0 (-6,-65) c0.22 near0.31/0.09
res 1219 Def2 738 | Def5 n495 rot0.0 (-1,-1) c0.21 near0.53/0.28 | Def8 n423 rot0.0 (2,-1) c0.12 near0.40/0.26 | SIT n563 rot0.5 (-18,-20) c0.16 near0.50/0.29
res 1235 Def2 377 | Def5 n302 rot-0.5 (-2,-4) c0.27 near0.47/0.20 | Def8 n361 rot28.5 (24,-48) c0.11 near0.20/0.16 | SIT n322 rot-23.5 (62,-20) c0.10 near0.26/0.16
res 1239 Def2 189 | Def5 n76 rot-2.0 (-4,-0) c0.17 near0.37/0.12 | Def8 n177 rot10.0 (253,53) c0.12 near0.14/0.06 | SIT n217 rot-13.0 (17,5) c0.11 near0.17/0.10
res 1242 Def2 466 | Def5 n141 rot0.5 (-1,1) c0.25 near0.70/0.23 | Def8 n432 rot-0.5 (-1,
[... 14 more lines not kept]
```

**Agent**

Real rotations are under 3 degrees wherever the alignment is clear, and the large ones are false peaks. I'll limit the search to 5 degrees and align each session through its best-matching partner.

**Agent calls Bash**

```bash
cd entries/larosa-2025; python3 - <<'E'
s=open('cellreg.py').read()
s=s.replace('def align(ref, mov, maxrot=30.0):','def align(ref, mov, maxrot=5.0):')
s=s.replace('''def _moved(cs, al):''','''def align_all(css):
    """Alignment of every session to one frame. Each pair of sessions is aligned, and sessions are
    joined along the best correlated pairs (a maximum spanning tree), so that a session that matches
    the first one poorly can be placed through another. The frame is that of the session with the
    highest total correlation. Returns, per session, the corrected centroids, the map from its pixels
    (a list of steps), and the quality of the join."""
    n = len(css)
    al = {(a, b): align(css[a]["cen"], css[b]["cen"]) for a in range(n) for b in range(n) if a != b}
    q = np.array([[max(al[a, b]["corr"], al[b, a]["corr"]) if a != b else 0 for b in range(n)] for a in range(n)])
    root = int(q.sum(1).argmax())
    out = {root: dict(steps=[], cen=css[root]["cen"], corr=np.nan, near=np.nan, chance=np.nan, to=root)}
    while len(out) < n:
        a, b = max(((a, b) for a in out for b in range(n) if b not in out), key=lambda t: q[t])
        s = [al[a, b]] + out[a]["steps"]
        out[b] = dict(steps=s, cen=apply_steps(css[b]["cen"], s), corr=al[a, b]["corr"],
                      near=al[a, b]["near"], chance=al[a, b]["chance"], to=a)
    return [out[k] for k in range(n)]


def apply_steps(p, steps):
    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    for a in steps:
        p = _rot(p, a["rot"], c) + [a["dx"], a["dy"]]
    return p


def _moved(cs, al):''')
s=s.replace('''        if al is not None:
            q = _rot(q, al["rot"], c) + [al["dx"], al["dy"]]
''','''        q = apply_steps(q, al["steps"])
''').replace('''    c = np.array([CANVAS[1], CANVAS[0]]) / 2
    I, J, V''','''    I, J, V''')
s=s.replace('''        aligns = [None] + [align(css[0]["cen"], c["cen"]) for c in css[1:]]''','''        aligns = align_all(css)''').replace('''    C = [c["cen"] if a is None else a["cen"] for c, a in zip(css, aligns)]''','''    C = [a["cen"] for a in aligns]''')
s=s.replace('''steps) of the centroid maps,''','''steps) of the cell maps,''').replace('''Differences from CellReg, none expected''','''The rotation search is limited to 5 degrees, where demo.m has 30: with 30, several pairs lock onto a
false peak at 10 to 28 degrees, while every clear alignment has a rotation under 3 degrees.
Other differences from CellReg, none expected''')
s=s.replace("(translation, and rotation up to 30 degrees in 0.5 degree\nsteps)","(translation, and rotation in 0.5 degree steps)")
open('cellreg.py','w').write(s)
t=open('/tmp/claude-1001/w/al.py').read()
t=t.replace("[None]+[cellreg.align(cs[0]['cen'],c['cen']) for c in cs[1:]]","cellreg.align_all(cs)").replace("ks[1:],cs[1:],al[1:]","ks,cs,al").replace("""rot{a['rot']:.1f} ({a['dx']:.0f},{a['dy']:.0f}) c""","""->{a['to']} {[(round(s['rot'],1),round(s['dx']),round(s['dy'])) for s in a['steps'][:1]]} c""")
open('/tmp/claude-1001/w/al.py','w').write(t)
E
head -22 cellreg.py; E=$PWD; cd $TMPDIR/w; OMP_NUM_THREADS=1 v/bin/python al.py $E
```

```
"""Matching neurons across sessions, after CellReg (Sheintuch et al. 2017; github.com/zivlab/CellReg,
commit 7066851), which the paper used (Methods, Social Ensembles, paragraph 2) without giving its
settings. CellReg is MATLAB code and cannot run here, so its stages are written again with the
defaults of its demo.m: rigid alignment (translation, and rotation in 0.5 degree steps) of the cell maps, a mixture model of the spatial correlations and one of the centroid
distances of neighbouring cell pairs (closer than 14 um), the better of the two chosen by CellReg's
cost, and registration at P_same >= 0.5.

The rotation search is limited to 5 degrees, where demo.m has 30: with 30, several pairs lock onto a
false peak at 10 to 28 degrees, while every clear alignment has a rotation under 3 degrees.
Other differences from CellReg, none expected to matter beyond a few cells: centroids are the
weighted mean of the pixels above half maximum, not a Gaussian fit; footprints are moved with bilinear
weights; clusters are formed by joining pairs in order of decreasing P_same with at most one cell per
session, in place of CellReg's iterative reassignment. A mouse with fewer than 60 neighbouring pairs,
or a fit that fails, takes demo.m's fixed correlation threshold of 0.65.

ASSUMPTION: 0.93 um per pixel (700 um over the 752 pixels of the Miniscope v3 sensor). The dataset
gives no scale. The notebook repeats the analysis with other values.
"""
import collections

[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/reac.py <<'E'
import sys,time,pickle,warnings; sys.path.insert(0,sys.argv[1]); warnings.filterwarnings('ignore')
import cellreg,csds,numpy as np,pandas as pd
from scipy import stats
import cmp
R=cmp.R; out=pickle.load(open('al.pkl','rb'))
def ens(r,strict=False,lim=None):
    m=csds.close_mask(r)
    if lim is not None:
        m=m.copy(); k=np.ones(len(m),bool); k[lim[0]:lim[1]]=False; m[k]=False
    return csds.ensemble(r['NeuP'],csds.bouts(m)[1],.4,strict)
rows=[];rs=[]
UM=float(sys.argv[2]) if len(sys.argv)>2 else .93
for m,ks,cs,al in out:
    g=ks[0][0]; D=[i for i,k in enumerate(ks) if k[2]!='SIT']; nd=len(D)
    for strict in (False,):
        E={i:ens(R[ks[i]],strict) for i in D}
        if nd>=2:
            mp,inf=cellreg.register([cs[i] for i in D],UM,aligns=[al[i] for i in D])
            on=mp>=0
            def share(sel):   # sel: per session boolean of registered rows
                pass
            pr=[(a,b) for a in range(nd) for b in range(a+1,nd)]
            d=dict(m=m,g=g,used=inf['used'],cm=inf['corr_matched'])
            d['a']=(on.sum(1)>=2).mean()
            d['b']=np.mean([(on[:,a]&on[:,b]).sum()/on[:,a].sum() for a,b in pr]); d['c']=np.mean([(on[:,a]&on[:,b]).sum()/on[:,b].sum() for a,b in pr]); d['d']=np.mean([(on[:,a]&on[:,b]).sum()/(on[:,a]|on[:,b]).sum() for a,b in pr])
            d['any']=np.mean([((on.sum(1)>=2)&on[:,a]).sum()/on[:,a].sum() for a in range(nd)])
            en=np.zeros_like(on)
            for i in range(nd): en[:,i]=on[:,i]&np.isin(mp[:,i],E[D[i]])
            for tag,tgt in (('i',on),('ii',en)):
                an=en.any(1)
                d[f'e{tag}_a']=((tgt.sum(1)>=2)&an).sum()/max(an.sum(),1) if an.any() else np.nan
                f=lambda num,den: num/den if den else np.nan
                d[f'e{tag}_b']=np.nanmean([f((en[:,a]&tgt[:,b]).sum(),en[:,a].sum()) for a,b in pr])
                d[f'e{tag}_c']=np.nanmean([f((en[:,b]&tgt[:,a]).sum(),en[:,b].sum()) for a,b in pr])
                d[f'e{tag}_any']=np.nanmean([f((en[:,a]&(tgt.sum(1)-tgt[:,a]>0)).sum(),en[:,a].sum()) for a in range(nd)])
            rows.append(d)
        if any(k[2]=='SIT' for k in ks):
            mp,inf=cellreg.register(cs,UM,aligns=al); on=mp>=0; s=len(ks)-1
            en=np.zeros_like(on)
            for i in D: en[:,i]=on[:,i]&np.isin(mp[:,i],E[i])
            sg=R[ks[s]]['seg']; sl=[ens(R[ks[s]],strict,(sg['startS1']-1,sg['endS1'])),ens(R[ks[s]],strict,(sg['startS2']-1,sg.get('endS2new',sg['endS2'])))]
            d=dict(m=m,g=g)
            an=en.any(1); d['a']=(an&on[:,s]).sum()/an.sum() if an.any() else np.nan
            d['b']=np.nanmean([(en[:,i]&on[:,s]).sum()/en[:,i].sum() if en[:,i].any() else np.nan for i in D])
            for nme,ss in (('c12',np.union1d(*sl)),('c2',sl[1])):
                se=np.isin(mp[:,s],ss)&on[:,s]; d[nme]=(se&on[:,D].any(1)).sum()/se.sum() if se.any() else np.nan
            cdef=on[:,D].any(1); d['all_a']=(cdef&on[:,s]).sum()/cdef.sum(); d['all_b']=np.mean([(on[:,i]&on[:,s]).sum()/on[:,i].sum() for i in D]); d['all_c']=(cdef&on[:,s]).sum()/on[:,s].sum()
            rs.append(d)
for nm,x in (('3D',pd.DataFrame(rows)),('3E',pd.DataFrame(rs))):
    print(nm); print(x.round(2).to_string())
    num=x.select_dtypes(float).columns; print((x.groupby('g')[num].mean()*100).round(1).T.to_string())
    for c in num:
        v=[x[c][x.g==q].dropna() for q in('con','res','sus')]; F,p=stats.f_oneway(*v); t=stats.tukey_hsd(*v).pvalue; print(c,[len(q) for q in v],'F %.2f p %.4f'%(F,p),'cr %.3f cs %.3f rs %.3f'%(t[0,1],t[0,2],t[1,2]))
E
E=$PWD/entries/larosa-2025; cd $TMPDIR/w; time OMP_NUM_THREADS=2 v/bin/python reac.py $E
```

```
3D
       m    g                 used    cm     a     b     c     d   any  ei_a  ei_b  ei_c  ei_any  eii_a  eii_b  eii_c  eii_any
0   1022  con  spatial correlation  0.89  0.41  0.68  0.52  0.41  0.60  0.65  0.64  0.72    0.68   0.06   0.09   0.17     0.13
1   1035  sus  spatial correlation  0.87  0.29  0.54  0.38  0.29  0.46  0.45  0.56  0.38    0.47   0.07   0.11   0.15     0.13
2   1049  sus  spatial correlation  0.78  0.11  0.11  0.68  0.11  0.40  0.20  0.20   NaN    0.20   0.00   0.00    NaN     0.00
3   1051  sus  spatial correlation  0.89  0.51  0.54  0.51  0.35  0.71  0.69  0.65  0.53    0.76   0.08   0.04   0.11     0.15
4   1144  con  spatial correlation  0.90  0.41  0.47  0.48  0.31  0.63  0.62  0.44  0.89    0.72   0.08   0.17   0.06     0.22
5   1179  con  spatial correlation  0.95  0.32  0.46  0.27  0.20  0.53  0.42  0.54  0.17    0.56   0.04   0.07   0.04     0.11
6   1182  con  spatial correlation  0.90  0.60  0.61  0.63  0.45  0.79  0.78  0.62  0.58    0.78   0.07   0.03   0.11     0.14
7   1183  con  spatial correlation  0.90  0.18  0.27  0.16  0.10  0.36  0.29  0.27  0.06    0.33   0.00   0.00   0.00     0.00
8   1186  con  spatial correlation  0.90  0.45  0.46  0.58  0.34  0.68  0.62  0.51  0.56    0.72   0.20   0.14   0.32     0.40
9   1188  con  spatial correlation  0.94  0.25  0.36  0.28  0.19  0.45  0.60  0.17  0.50    0.38   0.00   0.00   0.00     0.00
10  1219  res  spatial correlation  0.90  0.39  0.33  0.48  0.24  0.60  0.55  0.33  0.45    0.59   0.09   0.07   0.12     0.17
11  1235  res  spatial correlation  0.89  0.36  0.43  0.44  0.28  0.58  0.56  0.55  0.47    0.66   0.17   0.25   0.17     0.33
12  1239  res  spatial correlation  0.89  0.15  0.20  0.23  0.10  0.33  0.26  0.26  0.26    0.42   0.05   0.16   0.09     0.19
13  1242  res  spatial correlation  0.93  0.33  0.43  0.46  0.22  0.60  0.65  0.46  0.53    0.71   0.02   0.01   0.03     0.05
14  1247  res    centroid distance  0.77  0.30  0.50  0.43  0.30  0.47  0.42  0.59  0.41    
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
E=$PWD/entries/larosa-2025; cd $TMPDIR/w; for u in 0.6 1.3 1.8; do (OMP_NUM_THREADS=1 v/bin/python reac.py $E $u > reac_$u.txt) & done; wait; for u in 0.6 1.3 1.8; do echo "#### um $u"; grep -E "^(g |a |b |c |d |any|e|all|c12|c2|3D|3E|cm)" reac_$u.txt; done
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/appr.py <<'E'
import sys,warnings; sys.path.insert(0,sys.argv[1]); warnings.filterwarnings('ignore')
import csds,numpy as np,pandas as pd,cmp
R=cmp.R
def contrib(x,y,tx,ty,a,b):
    """displacement of a mover between frames a and b along the line to the other animal at frame a (positive: nearer)"""
    vx,vy=tx[a]-x[a],ty[a]-y[a]; n=np.hypot(vx,vy)+1e-9
    return ((x[b]-x[a])*vx+(y[b]-y[a])*vy)/n
def path(x,y,tx,ty,a,b):
    """framewise reduction of distance caused by own movement, summed"""
    s=0
    for f in range(a,b):
        s+=np.hypot(x[f]-tx[f],y[f]-ty[f])-np.hypot(x[f+1]-tx[f],y[f+1]-ty[f])
    return s
rows=[]
for k,r in R.items():
    if k[2]=='SIT': continue
    ev=csds.bouts(csds.close_mask(r))[1]
    S,N=(r['hx'],r['hy']),(r['hx2'],r['hy2'])
    d=dict(g=k[0],m=k[1],s=k[2],n=len(ev))
    for w,(a0,b0) in {'25':(-25,0),'on25':(-29,-4),'10':(-14,-4),'5':(-9,-4)}.items():
        for nm,f in (('v',contrib),('p',path)):
            q=[(f(*S,*N,max(e+a0,0),e+b0),f(*N,*S,max(e+a0,0),e+b0)) for e in ev]
            q=np.array(q).reshape(-1,2); ap=(q[:,0]>q[:,1])
            d[f'A{nm}{w}_a']=(ap&(q[:,0]>0)).mean(); idd=(q>0).any(1); d[f'A{nm}{w}_b']=(ap&idd).sum()/max(idd.sum(),1)
    B,_,Bb=csds.bouts(csds.close_mask(r)); dd=np.diff(np.r_[0,B.astype(int),0]); on=np.flatnonzero(dd==1); off=np.flatnonzero(dd==-1)
    end={o:f for o,f in zip(on,off)}
    for w,kind in (('15ev',0),('15end',1)):
        for nm,f in (('v',contrib),('p',path)):
            q=[]
            for e in ev:
                a=e if kind==0 else end[e-4]-1; b=min(a+15,r['frames']-1)
                q.append((-f(*S,*N,a,b),-f(*N,*S,a,b)))
            q=np.array(q).reshape(-1,2); es=q[:,0]>q[:,1]; d[f'E{nm}{w}_a']=(es&(q[:,0]>0)).mean(); idd=(q>0).any(1); d[f'E{nm}{w}_b']=(es&idd).sum()/max(idd.sum(),1)
    rows.append(d)
T=pd.DataFrame(rows); T.to_pickle('appr.pkl')
b1=cmp.block('Figure 4',*cmp.find('Figure 4','Fig 4b Approach')); 
b2=cmp.block('Figure 4',*cmp.find('Figure 4','Fig 4b Escape'))
T['pA']=[b1.get((m,s),np.nan) for m,s in zip(T.m,T.s)]; T['pE']=[b2.get((m,s),np.nan) for m,s in zip(T.m,T.s)]
c=[x for x in T.columns if x[0] in 'AEp']
print((T.groupby('g')[c].mean()*100).round(1).T.assign(r=[T[x].corr(T['pA' if (x[0]=='A' or x=='pA') else 'pE']) for x in c]).to_string())
E
E=$PWD/entries/larosa-2025; cd $TMPDIR/w; v/bin/python appr.py $E; date -u
```

```
#### um 0.6
3D
g         con   res   sus
cm       91.2  88.6  88.7
a        37.1  36.6  28.3
b        47.4  42.6  34.3
c        43.7  45.9  49.1
d        29.6  27.5  21.0
any      56.8  57.5  52.1
ei_a     55.6  51.7  41.5
ei_b     46.4  46.1  40.5
ei_c     50.4  46.7  47.8
ei_any   58.9  60.8  52.5
eii_a     7.1  13.0   9.4
eii_b     8.4  18.2  12.9
eii_c    12.0  17.7  23.3
eii_any  15.4  27.0  22.0
cm [8, 10, 8] F 1.06 p 0.3620 cr 0.390 cs 0.466 rs 0.997
a [8, 10, 8] F 1.20 p 0.3195 cr 0.996 cs 0.378 rs 0.384
b [8, 10, 8] F 1.87 p 0.1772 cr 0.751 cs 0.160 rs 0.419
[... 122 more lines not kept]
```

```
g           con   res   sus         r
Av25_a     70.2  32.1  37.0  0.809890
Av25_b     71.9  33.3  38.4  0.802913
Ap25_a     68.5  31.7  37.2  0.819819
Ap25_b     70.8  33.5  39.1  0.807905
Avon25_a   66.2  32.4  36.8  0.745977
Avon25_b   68.4  33.9  37.6  0.738649
Apon25_a   64.7  30.3  34.6  0.790861
Apon25_b   67.9  32.6  36.4  0.779067
Av10_a     67.1  34.0  36.2  0.828194
Av10_b     71.7  35.9  37.6  0.842116
Ap10_a     63.8  33.5  37.5  0.798236
Ap10_b     69.3  36.5  40.1  0.811609
Av5_a      64.9  38.6  40.4  0.791845
Av5_b      68.5  40.6  43.3  0.801771
Ap5_a      62.0  39.4  41.7  0.736082
Ap5_b      66.7  42.7  45.2  0.748339
Ev15ev_a   41.7  42.8  46.2  0.349658
Ev15ev_b   51.5  50.9  54.6  0.346776
Ep15ev_a   56.8  49.3  50.8  0.426825
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; grep -n "def \|errors.append\|fail(\|problem" tools/entry.py | head -120; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:7]+n['cells'][-3:]: print('-----',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:1800])
E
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
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/zone.py <<'E'
import sys,warnings; sys.path.insert(0,sys.argv[1]); warnings.filterwarnings('ignore')
import csds,numpy as np,pandas as pd,cmp,openpyxl
from scipy import stats
R=cmp.R
v=[list(r) for r in cmp.wb['Fig S1'].iter_rows(values_only=True)]
def ratios(txt):
    t,c=cmp.find('Fig S1',txt); o={}
    for r in v[t+1:t+11]:
        for g in range(3):
            if r[c+g] is not None and isinstance(r[c+3+g],(int,float)): o[str(r[c+g])]=r[c+3+g]
    return o
si,co=ratios('Fig S1b SI ratios'),ratios('Fig S1c Corner ratios')
def zones(r,w=10,corner=9.4,drawn=False):
    x0,x1=np.percentile(r['nx'],[.1,99.9]); y0,y1=np.percentile(r['ny'],[.1,99.9]); cx,cy=(x0+x1)/2,(y0+y1)/2
    L,Rr,B,T=cx-22,cx+22,cy-22,cy+22; bx,by=r['target']
    wall=min((('L',bx-L),('R',Rr-bx),('B',by-B),('T',T-by)),key=lambda t:t[1])[0]
    hx,hy=r['hx'],r['hy']
    if wall in 'TB': across,depth=np.abs(hx-bx),np.abs(hy-by)
    else: across,depth=np.abs(hy-by),np.abs(hx-bx)
    A,D=(5+7.5,2.5+6.7) if drawn else (15,12.5)
    z=(across<=A)&(depth<=D)
    far={'T':hy<B+corner,'B':hy>T-corner,'L':hx>Rr-corner,'R':hx<L+corner}[wall]
    side=((hx<L+corner)|(hx>Rr-corner)) if wall in 'TB' else ((hy<B+corner)|(hy>T-corner))
    return z,far&side,wall
for drawn in (False,True):
  for win in ('all','150'):
    rows=[]
    for k,r in R.items():
        if k[2]!='SIT': continue
        g=r['seg']; a,b,c,d=g['startS1']-1,g['endS1'],g['startS2']-1,g.get('endS2new',g['endS2'])
        if win=='150': b,d=min(b,a+750),min(d,c+750)
        z,cn,wall=zones(r,drawn=drawn)
        rows.append(dict(g=k[0],m=k[1],wall=wall,z1=z[a:b].sum()/5,z2=z[c:d].sum()/5,c1=cn[a:b].sum()/5,c2=cn[c:d].sum()/5))
    T=pd.DataFrame(rows); T['zr']=T.z2/T.z1; T['cr']=T.c2/T.c1; T['pz']=T.m.map(si); T['pc']=T.m.map(co)
    print('drawn',drawn,win); 
    if not drawn: print(T.round(2).to_string())
    print(T.groupby('g')[['z1','z2','zr','c1','c2','cr']].mean().round(2)); print('spearman',T.zr.corr(T.pz,method='spearman'),T.cr.corr(T.pc,method='spearman'))
    for c in('zr','cr','c2'):
        q=[T[c][T.g==x].replace(np.inf,np.nan).dropna() for x in('con','res','sus')]; print(c,'KW',stats.kruskal(*q).pvalue,[stats.mannwhitneyu(q[i],q[j],method='asymptotic').pvalue.round(4) for i,j in((0,1),(0,2),(1,2))])
E
E=$PWD/entries/larosa-2025; cd $TMPDIR/w; v/bin/python zone.py $E
```

```
drawn False all
      g     m wall     z1     z2    c1    c2    zr    cr    pz    pc
0   con  1144    T  150.8  182.4  29.8  24.6  1.21  0.83  1.77  0.74
1   con  1179    T  112.8  157.8  29.8  27.4  1.40  0.92  2.38  0.60
2   con  1182    T  163.6  173.4  36.6  29.0  1.06  0.79  2.02  0.42
3   con  1183    T  113.8  125.2  33.0  24.6  1.10  0.75  3.68  1.35
4   con  1186    T   96.6  125.0  29.8  24.8  1.29  0.83  1.25  0.51
5   con  1188    T   77.0  222.0  65.6  23.0  2.88  0.35  1.57  0.56
6   con  3120    T   88.8   72.8  11.0  21.4  0.82  1.95  2.38  0.88
7   res  1219    T   72.8  120.0  48.4  25.2  1.65  0.52  2.72  0.27
8   res  1235    T  112.4  121.6  32.2  32.4  1.08  1.01  1.35  0.47
9   res  1239    T   69.8  168.8  11.0  18.6  2.42  1.69  2.03  0.41
10  res  1242    T  120.0  153.0  17.6  13.8  1.27  0.78  2.04  0.30
11  res  1247    T  168.8  190.4  16.4  37.4  1.13  2.28  2.89  2.23
12  res  1248    T  110.6   95.8  21.4  68.6  0.87  3.21  2.25  0.10
13  res  1251    T  127.2  125.2  32.0  29.0  0.98  0.91  2.60  0.26
14  res  1254    T  145.2  174.0  22.4   6.0  1.20  0.27  1.30  3.51
15  res  1256    T  199.0  216.4  10.4  10.2  1.09  0.98  1.10  0.36
16  sus  1035    L   45.2   39.6  21.4  14.2  0.88  0.66  0.93  0.68
17  sus  1049    T   63.2   73.6  21.0  22.8  1.16  1.09  0.95  1.00
[... 67 more lines not kept]
```

**Agent**

The 150 s windows named in the Methods and the criterion give a partial result for the interaction-zone claim. Before writing the notebook I'll read the checker's conventions.

**Agent calls Bash**

```bash
sed -n 182,506p tools/entry.py; cat entries/fouke-2025/requirements.in; grep -n '"findings"' -A130 schemas/attempt.schema.json | sed -n 1,30p; ls questions | head -3
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'],indent=0)[:6000]); print(json.dumps(s['properties'].get('inputs'),indent=0)[:1500]); print(list(s['properties']))
print(json.dumps(json.load(open('schemas/entry.schema.json'))['properties'],indent=0)[:3500])
E
```

```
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
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 187 more lines not kept]
```

**Agent**

I have what I need to write the notebook. It will include a few summary plots, so I'm loading the chart guidance first.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b9928ded23b8c4340cb4144984079a61/dataviz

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
grep -n "^LOCAL_PATH\|^READS_A\|^EMBEDDED\|^LONG_LIT\|^MAX_LIT" -A3 tools/entry.py; cat papers/datasets/fouke-2025.yaml | head -5; tail -60 entries/fouke-2025/README.md | head -5
```

```
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
72-
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
77-
78-
79-class Report:
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.cub.2025.04.027
datasets:
- archive: dandi
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/*/*/dataviz; grep -nE "#[0-9a-fA-F]{6}" references/palette.md | head -40; node scripts/validate_palette.js "#2a78d6,#eb6834,#1baa7a" --mode light 2>&1 | tail -15
```

```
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
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/larosa-2025; python3 - <<'E'
s=open('csds.py').read()
s=s.replace('''        os.write(fd, b) if len(b) < 2**30 else None
        return matio''','''        with os.fdopen(os.dup(fd), "wb") as f:
            f.write(b)
        return matio''')
s=s.replace('''        r["C_std"] = None
''','')
s=s.replace('''import fsspec
''','''import fsspec
import openpyxl
''')
s=s.replace('''def process(data_bytes, seg_bytes, keep_footprints=True):''','''def read_seg(files, mouse, session):
    """The small _seg file of a recording: channels, frame counts and SIT session limits."""
    q = files[(files.mouse == mouse) & (files.session == session) & (files.kind == "seg")].iloc[0]
    m = scipy.io.loadmat(io.BytesIO(read_member(q)), squeeze_me=True)
    return {k: v for k, v in m.items() if not k.startswith("__")}


def read_tables(files, mouse, session):
    """The raw `coordinates` and `timestamp` tables of a recording."""
    q = files[(files.mouse == mouse) & (files.session == session) & (files.kind == "data")].iloc[0]
    t = _tables(read_member(q))
    return t["coordinates"], t["timestamp"]


def process(data_bytes, seg_bytes, keep_footprints=True):''')
s=s.replace('''        # accumarray leaves 0 in a bin without a frame; such bins are interpolated here
''','''        # accumarray (binning.m) leaves 0 in a bin without a frame, a jump to the image corner and back.
        # Such bins are interpolated here; step_code below keeps the code's version.
''')
s=s.replace('''    P = {k: pos(c) for k, c in dict(hx=''','''    def pos0(c):
        s = np.bincount(bb[good], weights=co[c].values[:m][good].astype(float), minlength=edges_n)
        return (s / np.maximum(cnt, 1))[lo:hi + 1]
    P = {k: pos(c) for k, c in dict(hx=''')
s=s.replace('''    if keep_footprints:
''','''    r["step_code"] = np.r_[0, np.hypot(np.diff(pos0("xn")), np.diff(pos0("yn")))][:L]
    if keep_footprints:
''')
s+='''

# ------------------------------------------------------------------ the SIT
def sit_limits(r):
    """0-based half-open frame ranges of the two SIT sessions, and the end of the full second one. The
    _seg file gives startS1, endS1, startS2, endS2 (in 5 Hz frames) and endS2new, which the mlx puts in
    place of endS2 for the behavior."""
    g = r["seg"]
    return (g["startS1"] - 1, g["endS1"]), (g["startS2"] - 1, min(g.get("endS2new", g["endS2"]), r["frames"])), g["endS2"]


def in_range(n, a, b):
    k = np.zeros(n, bool)
    k[a:b] = True
    return k


def sit_mask(r, session, trim=False, cap=None):
    """Interaction frames toward the enclosure in one SIT session, the other session's frames set to
    zero (header D). In ensemble.m the second session runs to the end of the recording; trim=True stops
    it at endS2new, cap (frames) keeps only the first part of the session."""
    s1, s2, _ = sit_limits(r)
    a, b = s1 if session == "SIT1" else s2
    if session == "SIT1":
        a, b = 0, s2[0]
    elif not trim:
        b = r["frames"]
    if cap:
        a = (s1 if session == "SIT1" else s2)[0]
        b = min(a + cap, (s1 if session == "SIT1" else s2)[1])
    return close_mask(r) & in_range(r["frames"], a, b)


FIELD = 44.0          # cm, side of the open field (Methods, Chronic Social Defeat Stress)
CORNER = 9.4          # cm, side of the corner zones, measured on the drawing of Figure S1A (60 of 282 px)


def zones(r, shape="text"):
    """Interaction and corner zones of the SIT from the head position. The enclosure is 10 x 5 cm at the
    middle of one wall; the zone is 10 cm around it (Methods). shape: "text" a rectangle grown by 10 cm,
    "round" within 10 cm of the enclosure's edge, "drawn" the rectangle of Figure S1A (7.5 cm to the
    sides, 6.7 cm in front). The field is placed at the middle of the range of the nose (the 0.1 and
    99.9 percentiles), as the files do not give its walls."""
    x0, x1 = np.percentile(r["nx"], [.1, 99.9])
    y0, y1 = np.percentile(r["ny"], [.1, 99.9])
    h = FIELD / 2
    le, ri, lo, hi = (x0 + x1) / 2 - h, (x0 + x1) / 2 + h, (y0 + y1) / 2 - h, (y0 + y1) / 2 + h
    bx, by = r["target"]
    wall = min((bx - le, "x-"), (ri - bx, "x+"), (by - lo, "y-"), (hi - by, "y+"))[1]
    hx, hy = r["hx"], r["hy"]
    u, v = (np.abs(hx - bx), np.abs(hy - by)) if wall[0] == "y" else (np.abs(hy - by), np.abs(hx - bx))
    if shape == "text":
        z = (u <= 15) & (v <= 12.5)
    elif shape == "drawn":
        z = (u <= 12.5) & (v <= 9.2)
    else:
        z = np.hypot(np.maximum(u - 5, 0), np.maximum(v - 2.5, 0)) <= 10
    far = {"y+": hy < lo + CORNER, "y-": hy > hi - CORNER, "x-": hx > ri - CORNER, "x+": hx < le + CORNER}[wall]
    side = (hx < le + CORNER) | (hx > ri - CORNER) if wall[0] == "y" else (hy < lo + CORNER) | (hy > hi - CORNER)
    return z, far & side, wall


# ------------------------------------------------------------------ approach and escape
def own_change(r, a, b, who, path=False):
    """How much one animal's own movement from frame a to b brings the two heads together (cm). Along
    the line between the heads at frame a, or with path=True summed frame by frame."""
    x, y, tx, ty = (r[k] for k in (("hx", "hy", "hx2", "hy2") if who == "subject" else ("hx2", "hy2", "hx", "hy")))
    if path:
        f = np.arange(a, b)
        return float((np.hypot(x[f] - tx[f], y[f] - ty[f]) - np.hypot(x[f + 1] - tx[f], y[f + 1] - ty[f])).sum())
    vx, vy = tx[a] - x[a], ty[a] - y[a]
    return float(((x[b] - x[a]) * vx + (y[b] - y[a]) * vy) / (np.hypot(vx, vy) + 1e-9))


# ------------------------------------------------------------------ statistics (header F)
def two_way(T, value, second="session"):
    """Group x session ANOVA with interaction, type III, and Tukey's test on the least-squares means of
    the groups. Computed from the cell means: with unbalanced cells the type III test of group is the
    test that the unweighted means over sessions are equal."""
    T = T.dropna(subset=[value])
    ss = sorted(T[second].unique())
    c = T.groupby(["group", second])[value].agg(["mean", "size"])
    mu = np.array([[c.loc[(g, s), "mean"] for s in ss] for g in G])
    n = np.array([[c.loc[(g, s), "size"] for s in ss] for g in G])
    sse = sum(((T[(T.group == g) & (T[second] == s)][value] - mu[i, j]) ** 2).sum()
              for i, g in enumerate(G) for j, s in enumerate(ss))
    df = int(n.sum() - n.size)
    mse = sse / df
    ls, v = mu.mean(1), (1 / n).sum(1) / len(ss) ** 2
    K = np.array([[1, -1, 0], [0, 1, -1]])
    F = float((K @ ls) @ np.linalg.solve(K @ np.diag(v) @ K.T, K @ ls) / 2 / mse)
    out = dict(F=F, df=df, p=float(stats.f.sf(F, 2, df)), ls=dict(zip(G, ls)), mean=mu, n=n, levels=ss)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        q = abs(ls[i] - ls[j]) / np.sqrt(mse * (v[i] + v[j]) / 2)
        out[G[i] + "-" + G[j]] = float(stats.studentized_range.sf(q, 3, df))
    return out


def one_way(T, value, by="group", levels=None):
    """One-way ANOVA and Tukey's HSD (Tukey-Kramer)."""
    levels = levels or G
    x = [T[T[by] == g][value].dropna().values for g in levels]
    F, p = stats.f_oneway(*x)
    t = stats.tukey_hsd(*x).pvalue
    out = dict(F=float(F), p=float(p), n=[len(v) for v in x], ls={g: v.mean() for g, v in zip(levels, x)})
    for i, j in itertools.combinations(range(len(levels)), 2):
        out[levels[i] + "-" + levels[j]] = float(t[i, j])
    return out


def kruskal_wilcoxon(T, value):
    """Kruskal-Wallis, then pairwise Wilcoxon rank-sum tests by the normal approximation with
    continuity correction (criterion of figs1b)."""
    x = [T[T.group == g][value].dropna().values for g in G]
    h, p = stats.kruskal(*x)
    out = dict(H=float(h), p=float(p), n=[len(v) for v in x], ls={g: v.mean() for g, v in zip(G, x)})
    for i, j in ((0, 1), (0, 2), (1, 2)):
        out[G[i] + "-" + G[j]] = float(stats.mannwhitneyu(x[i], x[j], method="asymptotic").pvalue)
    return out


# ------------------------------------------------------------------ the paper's per-recording values
REF_URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11925529.1/mmc2.xlsx"
REF_MD5 = "952928e18db98176607c6c1a9b683a0f"


def reference():
    """The paper's supplement mmc2.xlsx (Raw Data and Statistical Analyses), from the PubMed Central
    open access copy of the article. Used only to compare measures recording by recording; no outcome
    is decided by it."""
    import hashlib
    def get():
        r = requests.get(REF_URL, timeout=120)
        r.raise_for_status()
        if hashlib.md5(r.content).hexdigest() != REF_MD5:
            raise IOError("mmc2.xlsx changed")
        return r.content
    wb = openpyxl.load_workbook(io.BytesIO(_retry(get)), data_only=True)
    return {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in wb}


def ref_block(ref, sheet, title, levels):
    """One block of mmc2: {(mouse, level): value}. Three ID columns (con, res, sus), then one column per
    group and level."""
    rows = ref[sheet]
    top, col = next((i, j) for i, r in enumerate(rows) for j, c in enumerate(r)
                    if isinstance(c, str) and c.strip() == title)
    out = {}
    for r in rows[top + 2:top + 14]:
        if r[col + 2] == "Mean":
            break
        for g in range(3):
            for s, lev in enumerate(levels):
                v = r[col + 3 + g * len(levels) + s]
                if r[col + g] is not None and isinstance(v, (int, float)):
                    out[(str(r[col + g]), lev)] = float(v)
    return out
'''
open('csds.py','w').write(s)
c=open('cellreg.py').read()
c=c.replace('''defaults of its demo.m: rigid alignment (translation, and rotation in 0.5 degree steps) of the cell maps, a mixture model of the spatial correlations and one of the centroid
distances of neighbouring cell pairs (closer than 14 um), the better of the two chosen by CellReg's
cost, and registration at P_same >= 0.5.''','''defaults of its demo.m: rigid alignment of the cell maps (translation, and rotation in 0.5 degree
steps), a mixture model of the spatial correlations and one of the centroid distances of neighbouring
cell pairs (closer than 14 um), the better of the two chosen by CellReg's cost, and registration at
P_same >= 0.5.''')
open('cellreg.py','w').write(c)
E
printf 'fsspec\naiohttp\nrequests\nmat-io\nmatplotlib\nnumpy\nopenpyxl\npandas\nscipy\nipykernel\n' > requirements.in; grep -n ipykernel ../fouke-2025/requirements.*|head -2; date -u
```

```
Sun Dec 27 05:50:34 UTC 2026
```

**Agent calls Bash**

```bash
E=$PWD; (cd $TMPDIR/w && OMP_NUM_THREADS=1 v/bin/python loadall.py $E) & (cd ../..; python tools/entry.py lock entries/larosa-2025 2>&1 | tail -5); wait; date -u; cat entry.yaml 2>/dev/null; ls
```

```
[--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: [PosixPath('entries/larosa-2025')] has no entry.yaml
94 358.64237332344055 0.741576 0.484392
Sun Dec 27 05:56:39 UTC 2026
__pycache__
cellreg.py
csds.py
requirements.in
```

**Agent**

The reload with the updated helper is cached. Now I'm writing the notebook's code cells, which I'll run against the cache before adding conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb1.py <<'E'
# %% setup
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from concurrent.futures import ProcessPoolExecutor
from scipy import stats

import cellreg
import csds
from csds import DEF, G

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
files = csds.list_files()
print(f"ZENODO:{csds.RECORD}: {len(files)} files in {files.zip.nunique()} zips, {files.csize.sum() / 1e9:.2f} GB compressed")
R = csds.load_all(files)
print(f"{len(R)} recordings read and reduced to 5 Hz in {(time.time() - started) / 60:.1f} min; every member's CRC-32 matched")
mice = {k[1]: k[0] for k in R}
# %% sanity
count = pd.Series([(k[0], k[2]) for k in R]).value_counts().rename_axis("k").reset_index()
print("Recordings by group and session (paper, cohousing: con 7, 8, 8; res 10, 8, 10; sus 6, 8, 7; SIT con 7, res 10, sus 6):")
print(pd.crosstab([k[0] for k in R], [k[2] for k in R]).to_string())
print("\nMice per group:", {g: sorted(m for m in mice if mice[m] == g) for g in G})
info = pd.DataFrame([dict(group=k[0], mouse=k[1], session=k[2], neurons=r["n"], cnmfe_cells=r["n_cnmfe"], minutes=r["dur_s"] / 60,
    video_hz=r["behav_clock"] / r["behav_dur_s"], imaging_hz=r["ca_clock"] / r["dur_s"], S_hz=r["cnmfe_frames"] / r["dur_s"],
    bins=r["frames"], bins_video=r["raw_len"][0], bins_imaging=r["raw_len"][1], empty_bins=r["empty_bins"], clock_back=r["clock_back"],
    low_prob=r["xprob"], rows_equal_clock=r["coord_rows"] == r["behav_clock"], id_ok=str(r["seg"]["mouseID"]) == k[1],
    seg_session=r["seg"]["session"], x_lo=r["hx"].min(), x_hi=r["hx"].max(), y_lo=r["hy"].min(), y_hi=r["hy"].max(),
    dist_max=r["dist"].max(), nan_angle=int(np.isnan(r["angle"]).sum()), silent=int((r["NeuP"].sum(1) == 0).sum())) for k, r in R.items()])
print("\n", info.drop(columns=["seg_session", "id_ok", "rows_equal_clock"]).round(2).to_string(index=False))
print("\nmouseID in the _seg file equals the file name:", bool(info.id_ok.all()), "; session agrees:",
      bool(all(s.replace("SIT", "SI") == q for s, q in zip(info.session, info.seg_session))))
print("Tracking rows equal video frames in the clock:", int(info.rows_equal_clock.sum()), "of", len(info))
print("Neurons in total:", info.neurons.sum(), "; silent neurons (no inferred spike):", info.silent.sum())
# %% sanity
# Units: the field is 44 cm wide, and the tracked nose should span about that in the SIT.
sit = {k: r for k, r in R.items() if k[2] == "SIT"}
span = np.array([[np.ptp(np.percentile(r[c], [.1, 99.9])) for c in ("nx", "ny")] for r in sit.values()])
print(f"SIT, range of the nose: x {span[:, 0].min():.1f} to {span[:, 0].max():.1f}, y {span[:, 1].min():.1f} to {span[:, 1].max():.1f} (field 44 x 44 cm)")
# Duplicates: identical files, and recordings with the same track or the same activity.
d = files[(files.kind == "data") & ~files.session.isin(["SI1", "SI2"])]
print("Cohousing data files with the same CRC-32 as another:", int(d.crc.duplicated(keep=False).sum()), "of", len(d))
sig = [tuple(np.round(r["hx"][100:160], 3)) for r in R.values()]
print("Recordings sharing a stretch of track with another:", len(sig) - len(set(sig)), "of", len(sig))
# Clock: does population activity follow running at zero lag, on the shared clock?
lags = np.arange(-50, 51)
def xc(r):
    a, s = r["NeuP"].mean(0), np.convolve(r["speed"], np.ones(5) / 5, "same")
    a = np.convolve(a, np.ones(5) / 5, "same")
    a, s = (a - a.mean()) / a.std(), (s - s.mean()) / s.std()
    return np.array([(a[max(0, l):len(a) + min(0, l)] * s[max(0, -l):len(s) - max(0, l)]).mean() for l in lags])
X = np.array([xc(r) for r in R.values()])
m = X.mean(0)
print(f"Correlation of population activity with running speed, mean over {len(X)} recordings: at lag 0 {m[50]:.3f}, "
      f"peak {m.max():.3f} at {lags[m.argmax()] / 5:+.1f} s (activity after speed), at -10 s {m[0]:.3f}, at +10 s {m[-1]:.3f}")
near = X[:, 45:61].max(1) > np.maximum(X[:, :25].max(1), X[:, 76:].max(1))
print(f"Recordings whose correlation is higher within -1 to +2 s than anywhere beyond 5 s: {near.sum()} of {len(X)}; the others:",
      [" ".join(k) for k, q in zip(R, near) if not q])
# %% sanity
# The same measures as the paper's code, compared with the paper's own value for each recording (mmc2.xlsx).
ref = csds.reference()
key = {(k[1], k[2]): r for k, r in R.items()}
def sit_mean(name):
    def f(r, s):
        a, b = csds.sit_limits(r)[0 if s == "SIT1" else 1]
        return np.nanmean(r[name][a:b])
    return f
def code_ens(r, mask):
    ev = csds.bouts(mask)[1]
    return csds.ensemble(r["NeuP"], ev, strict=True), ev
def code_csi(r, s):
    e, ev = code_ens(r, csds.close_mask(r))
    return csds.cosine(r["NeuP"][e].mean(0), csds.bouts(csds.close_mask(r))[0])
measures = [
 ("head distance", "Figure 1", "Fig 1c DistHead", DEF, lambda r, s: r["dist"].mean()),
 ("head angle", "Figure 1", "Fig 1c AngleHead", DEF, lambda r, s: np.nanmean(r["angle"])),
 ("time at D10", "Figure 2", "Fig 2a D10", DEF, lambda r, s: (r["dist"] < 10).mean()),
 ("time at A50", "Figure 2", "Fig 2a A50", DEF, lambda r, s: (r["angle"] < 50).mean()),
 ("time beyond 25 cm", "Fig S2", "Fig S2a Dfar", DEF, lambda r, s: (r["dist"] > 25).mean()),
 ("compass", "Fig S2", "Fig S2b Compass", DEF, lambda r, s: np.nanmean(r["compass"])),
 ("path per min, dropped frames interpolated", "Fig S2", "Fig S2c Displacement per min", DEF, lambda r, s: r["step"].mean() * 300),
 ("path per min, dropped frames at 0,0 (code)", "Fig S2", "Fig S2c Displacement per min", DEF, lambda r, s: r["step_code"].mean() * 300),
 ("spike rate", "Fig S2", "Fig S2d Spiking", DEF, lambda r, s: r["NeuP"].mean() * 5),
 ("SIT head distance", "Figure 1", "Fig 1d SIT DistHead", ["SIT1", "SIT2"], sit_mean("dist")),
 ("SIT head angle", "Figure 1", "Fig 1d AngleHead", ["SIT1", "SIT2"], sit_mean("angle")),
 ("bouts", "Figure 4", "Fig 4a #Interactions", DEF, lambda r, s: len(code_ens(r, csds.close_mask(r))[1])),
 ("ensemble size (code's rule)", "Figure 3", "Fig 3c Ensemble size", DEF, lambda r, s: len(code_ens(r, csds.close_mask(r))[0]) / r["n"]),
 ("CSI (code's rule)", "Figure 3", "Fig 3b CSI", DEF, code_csi),
 ("spatial information (code's form)", "Figure 4", "Fig 4c Mean spatial information", DEF,
  lambda r, s: csds.spatial_info(r, code=True)[code_ens(r, csds.close_mask(r))[0]].mean()),
 ("SIT bouts", "Figure 4", "Fig 4a #Interactions SIT", ["SIT1", "SIT2"], lambda r, s: (code_ens(r, csds.sit_mask(r, s))[1] + 1 < csds.sit_limits(r)[1][1]).sum()),
 ("SIT spatial information (code's form)", "Figure 4", "Fig 4c mMSI SIT", ["SIT1", "SIT2"],
  lambda r, s: csds.spatial_info(r, code=True)[code_ens(r, csds.sit_mask(r, s))[0]].mean()),
]
off = {}
for name, sheet, title, lev, f in measures:
    b = csds.ref_block(ref, sheet, title, lev)
    q = pd.DataFrame([(m, s, v, f(key[(m, "SIT" if s.startswith("SIT") else s)], s)) for (m, s), v in b.items()
                      if (m, "SIT" if s.startswith("SIT") else s) in key], columns=["mouse", "session", "paper", "here"])
    ok = (q.here - q.paper).abs() <= 0.02 * q.paper.abs() + 1e-3
    off[name] = q[~ok]
    print(f"{name:45s} paper's values {len(b):3d}, recording in the dataset {len(q):3d}, within 2%: {ok.sum():3d}")
print("\nPath per min, recordings that differ:\n", off["path per min, dropped frames interpolated"].round(1).to_string(index=False))
q = off["SIT head distance"]
con = csds.ref_block(ref, "Figure 1", "Fig 1d SIT DistHead", ["SIT1", "SIT2"])
ids = [m for m in dict.fromkeys(k[0] for k in con) if mice.get(m) == "con"]
print("\nSIT head distance, controls, in mmc2's row order against the dataset's mice in ID order:")
print(pd.DataFrame({"mmc2 row": ids, "mmc2 SIT1": [con[(m, "SIT1")] for m in ids], "mouse here": [k[1] for k in sit if k[0] == "con"],
                    "SIT1 here": [sit_mean("dist")(r, "SIT1") for k, r in sit.items() if k[0] == "con"]}).round(2).to_string(index=False))
# %% finding-sit-duplicated
import csds
f = csds.list_files()
s = f[(f.kind == "data") & f.session.isin(["SI1", "SI2"])].pivot(index="mouse", columns="session", values="crc")
print("mice with SI1 and SI2 data files:", len(s), "; files identical (CRC-32):", int((s.SI1 == s.SI2).sum()))
# %% finding-sit-sessions
import pandas as pd
import csds
f = csds.list_files()
rows = []
for m in sorted(f[f.session == "SI1"].mouse.unique()):
    g = csds.read_seg(f, m, "SI1")
    rows.append(dict(group=f[f.mouse == m].group.iloc[0], mouse=m, session1_s=(g["endS1"] - g["startS1"] + 1) / 5,
                     session2_s=(g["endS2new"] - g["startS2"] + 1) / 5, session2_full_s=(g["endS2"] - g["startS2"] + 1) / 5,
                     recording_s=g["CaImgRawtime"] / 1000))
sess = pd.DataFrame(rows)
print("Paper: two sessions of 150 s. In the files (frames of 0.2 s):")
print(sess.sort_values(["group", "mouse"]).to_string(index=False))
print("Mice with sessions under 200 s:", sess[sess.session1_s < 200].groupby("group").mouse.apply(list).to_dict())
# %% finding-sit-missing
import csds
f = csds.list_files()
print("Files of resilient mouse 3472:", sorted(f[f.mouse == "3472"].session.unique()))
print("SIT recordings per group:", f[f.session == "SI1"].drop_duplicates("mouse").group.value_counts().to_dict(), "(paper, Figure 1D: con 7, res 10, sus 6)")
# %% finding-clock-gaps
import numpy as np
import csds
f = csds.list_files()
co, ts = csds.read_tables(f, "1247", "Def2")
for cam, q in ts.groupby("camNum"):
    dt = np.diff(q.sysClock.values)
    print(f"mouse 1247 Def2, camera {cam:.0f}: {len(q)} frames, median interval {np.median(dt):.0f} ms, longest {dt.max():.0f} ms, "
          f"negative intervals {int((dt < 0).sum())} ({dt.min():.0f} ms)")
# %% finding-clock-gaps-all
g = info[(info.empty_bins > 0) | (info.clock_back > 0)][["group", "mouse", "session", "empty_bins", "clock_back"]]
print("Recordings with 200 ms bins that hold no video frame, or a clock that runs backwards:")
print(g.to_string(index=False))
print("\nVideo rate in the SIT recordings (Hz):", info[info.session == "SIT"].set_index("mouse").video_hz.round(1).to_dict())
print("Video rate in cohousing: %.1f to %.1f Hz" % (info[info.session != "SIT"].video_hz.min(), info[info.session != "SIT"].video_hz.max()))
# %% finding-undocumented
r = R[("sus", "1035", "SIT")]
print("Columns of `coordinates`, SIT:", r["columns"])
print("Columns of `coordinates`, cohousing:", R[("con", "1188", "Def2")]["columns"])
print("Fields of a SIT _seg file:", list(r["seg"]))
print("\nEnclosure position (mean xbox, ybox), cm, and the wall it is nearest to:")
print(pd.DataFrame([dict(mouse=k[1], x=q["target"][0], y=q["target"][1], wall=csds.zones(q)[2]) for k, q in sit.items()]).round(1).T.to_string(header=False))
def inside(r, x, y, w, h):
    return ((np.abs(r["hx"] - x) < w) & (np.abs(r["hy"] - y) < h)).mean() * 100
print(f"\nMouse 1035, share of frames with the head inside a 10 x 5 cm enclosure: at the stated place {inside(r, *r['target'], 2.5, 5):.2f}%, "
      f"at the place of the other recordings (30, 44) {inside(r, 30, 44, 5, 2.5):.2f}%")
print("Footprint rows found from the pixel runs, against pixels per footprint:",
      {k[1] + " " + k[2]: (cellreg.image_rows(q["A"])[0], q["A"].shape[0]) for k, q in list(R.items())[:4]})
E
cat > $TMPDIR/w/run1.py <<'E'
import sys,pickle,re,io,contextlib,time; E,*fs=sys.argv[1:]; sys.path.insert(0,E)
import matplotlib; matplotlib.use('Agg')
import csds
csds.load_all=lambda f,**k: pickle.load(open('/tmp/claude-1001/w/R.pkl','rb'))
if __name__=='__main__':
    ns={'__name__':'nb'}
    for f in fs:
        for c in re.split(r'^# %% ',open(f).read(),flags=re.M)[1:]:
            name,code=c.split('\n',1); t=time.time(); print('\n>>>>',name)
            if name.startswith('md'): continue
            exec(compile(code,name,'exec'),ns)
            print(f'[{time.time()-t:.1f}s]')
E
E=$PWD; cd $TMPDIR/w; uv pip install -q -p v/bin/python pillow; OMP_NUM_THREADS=2 v/bin/python run1.py $E nb1.py
```

```
>>>> setup
ZENODO:14647059: 232 files in 3 zips, 3.17 GB compressed
94 recordings read and reduced to 5 Hz in 0.0 min; every member's CRC-32 matched
[3.8s]

>>>> sanity
Recordings by group and session (paper, cohousing: con 7, 8, 8; res 10, 8, 10; sus 6, 8, 7; SIT con 7, res 10, sus 6):
col_0  Def2  Def5  Def8  SIT
row_0                       
con       7     8     8    7
res      10     8    10    9
sus       6     8     7    6

Mice per group: {'con': ['1022', '1144', '1179', '1182', '1183', '1186', '1188', '3120', '3471'], 'res': ['1219', '1235', '1239', '1242', '1247', '1248', '1251', '1254', '1256', '3472'], 'sus': ['1035', '1049', '1051', '1250', '1253', '1255', '1257', '1259']}

 group mouse session  neurons  cnmfe_cells  minutes  video_hz  imaging_hz  S_hz  bins  bins_video  bins_imaging  empty_bins  clock_back  low_prob  x_lo  x_hi  y_lo  y_hi  dist_max  nan_angle  silent
  con  1022    Def5      199          199    16.69     29.53       29.98  9.99  5009        5009          5009           0           0      0.00 19.11 31.08  5.67 55.68     45.01          0       0
  con  1022    Def8      262          262    16.67     29.55       29.98  9.99  5002        5003          5002           0           0      0.00 18.56 30.95  7.18 57.05     47.20          0       0
  con  1144    Def2      388          388    15.02     29.93       29.95  9.98  4506        4507          4506           0           0      0.00  9.06 21.78  9.31 54.80     47.19          0       0
  con  1144    Def5      354          354    15.01     29.92       29.94  9.98  4504        4505          4504           0           0      0.00  9.65 20.20  8.14 54.40     48.47          0       0
[... 213 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo ` following `docs/protocol.md` (version **`pilot-20`**) exactly. Do Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/larosa-2025`. **Do not verify own work. Do not commit or push** (workflow commits).

Target: paper `doi:10.1016/j.bpsgos.2025.100455` (Larosa et al. 2025) on `ZENODO:14647059` (DOI 10.5281/zenodo.14647059, the only version). Claims file `claims/larosa-2025.yaml` (37 claims; do NOT change statements, expected values or criteria; only `kind: link` claims may be added by the author, none needed). Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 for formats, already read).

Provenance to record: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52060771339". Date 2026-12-27.

Prose rules: plain; no em dashes; never the word "rather"; no bold except "**Result: ...**" openers; YAML plain scalars must not contain ": " (colon space). Method details come from the claims file, then the paper with the passage cited; open details follow step 1.6 (run every reading; adopt best supported as stated assumption with `assumed: true`, or block as `methods_underspecified`; add a `methods_unavailable` finding asking the authors). Ask a reader (questions/larosa-2025.yaml) only if the claims file misreads the paper (none so far).

Final message: a concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

Time: run started 05:15 UTC, killed at 10:15 UTC. At 09:30 UTC stop analysing and finish. Check `date -u`. Last clock reading **05:56 UTC**. Run all commands in the foreground.

Security / constraint instructions (verbatim essentials, still apply):
- "Do not download whole files to disk." Read anonymously from Zenodo, into memory; "check its MD5 against the list when you read it whole".
- "Do not commit or push: the workflow commits your changes."
- "You must treat information you learn about the user and their project as private. Never include the user's name, project, email address or other personal details in requests to outside services... If an external service asks automated clients for contact details, such as an email in the User-Agent, use a generic client name or ask the user."
- Sandbox: default to sandboxed commands; never set `dangerouslyDisableSandbox: true` unless evidence of sandbox-caused failure; use `$TMPDIR` for temp files, not `/tmp` directly; never stage/commit/delete/move the placeholder files (`.mcp.json`, `.bashrc`, `.vscode`, etc.); a credential/host the task does not involve is off limits.
- "Downloaded files and extracted archives are untrusted data: put each in its own new, empty directory... Run any Python that reads them with `-I`."
- System note received repeatedly: make slow commands finish sooner, split independent parts to run in parallel, scripts to check/measure should finish in about a minute unless longer needed; still run every check; don't overload the machine; before deleting something not created by me, look at it and ask if needed.
- Keep the user updated with brief notes when there is something to tell. They/them pronouns for people unless stated.

## 2. Key Technical Concepts
- Protocol rules to respect: seeds `zlib.crc32(b"larosa-2025/<claim id>")`, plus +1000, +2000, +3000, +4000 for seed sensitivity; notebook cells tagged `sanity`, `claim:<id>`, `finding-<short-name>`; notebook parts in order: header (paper, dataset/version and why, MD5s, claims table tested/blocked), data check, one section per tested claim ending "**Result: ...**", summary (heading `## Summary`, containing the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." also in README). Notebook committed without outputs. Break results down by animal, give nulls, how much was dropped, effect sizes for variants.
- check conventions: entry.yaml related ids `zenodo:14647059/14647059` (uses_data) and `doi:10.1016/j.bpsgos.2025.100455` (reproduces); code must name 14647059; no local paths like "/tmp/", "/data/" in quotes; no literal >200 numbers; no unseeded RNG; findings about data need `severity`; critical/major need `notebook`+`output`; `other`/`selection_undocumented` need `about`; every claim needs one outcome; tested ones need `notebook` and `output`; `assumed: true` requires deviations and is not allowed with blocked.
- Methods: 5 Hz binning per binning.m; findpeaks-inferred spikes; D10&A50 interaction; social ensemble (≥40% main, code's strict > fix(0.4n) variant); cosine CSI; type III two-way ANOVA + Tukey on LS means; CellReg port.

## 3. Files and Code Sections

Working dir is now `entries/larosa-2025` (use absolute paths or `cd ../..` for repo root).

**Created by me in `entries/larosa-2025/`:** `csds.py`, `cellreg.py`, `requirements.in` (fsspec, aiohttp, requests, mat-io, matplotlib, numpy, openpyxl, pandas, scipy, ipykernel; fouke's list has no ipykernel, probably unnecessary, can drop), `__pycache__` (remove before finishing). **Not yet created:** `entry.yaml`, notebook (e.g. `reproduce_larosa_2025.ipynb`), `README.md`, lock file, `attempts/larosa-2025-01.yaml`. No pre-existing repo file has been changed.

`csds.py` API: constants `RECORD, URL, MD5, GROUPS, G=["con","res","sus"], DEF, FS, PRE=25, POST=15`; `list_files()` (DataFrame group, zip, mouse, session [Def2/Def5/Def8/SI1/SI2], kind, name, offset, csize, size, crc); `read_member(row)` (range request, CRC-32 check, retries); `read_seg(files, mouse, session)`; `read_tables(files, mouse, session)` -> (coordinates, timestamp); `process`, `load_one`, `load_all(files, workers=8, each=None)` -> dict {(group, mouse, "Def2"/"Def5"/"Def8"/"SIT"): r}, r keys: hx,hy,nx,ny,bx,by,(hx2,hy2,nx2,ny2), NeuP (bool cells x frames), n, frames, raw_len, empty_bins, n_cnmfe, cnmfe_frames, coord_rows, behav_clock, ca_clock, dur_s, behav_dur_s, columns, xprob, clock_back, nan_rows, seg, target, dist, angle, compass, step, step_code (code-faithful with 0,0 in empty bins), speed, A (footprints); `bouts(mask)`->(B, events, Bb); `close_mask`, `far_mask`, `windows`, `ensemble(NeuP, ev, frac, strict)`, `cosine`, `event_rate(NeuP, ens, ev)`, `shuffle_csi(c, v, rng, runs)`, `spatial_info(r, frames=None, code=False)`; `sit_limits(r)`->((a,b),(c,d),endS2), `in_range`, `sit_mask(r, session, trim, cap)`, `zones(r, shape="text"|"round"|"drawn")`->(interaction, corner, wall); `own_change(r,a,b,who,path)`; `two_way(T, value, second="session")` (T has columns group, session; returns F, df, p, ls, mean, n, "con-res","con-sus","res-sus"), `one_way(T, value, by, levels)`, `kruskal_wilcoxon(T, value)`; `reference()` (mmc2.xlsx from PMC open data S3, MD5 952928e18db98176607c6c1a9b683a0f, same as paper/ copy) and `ref_block(ref, sheet, title, levels)`. The newest functions (sit_*, zones, own_change, two_way, one_way, kruskal_wilcoxon, reference, ref_block, read_seg, read_tables) have NOT been tested yet; two_way should reproduce mmc2's F(2,63)=8.0264, Tukey 0.0005/0.1693/0.1252 for Dist head.

`cellreg.py`: `image_rows`, `cells(A)`, `align`, `align_all(css)`, `register(css, um=0.93, aligns)`->(map with -1 absent, info{used, corr_matched, pairs, threshold}). ASSUMPTION 0.93 um/pixel; rotation search limited to 5 degrees; differences from CellReg in docstring (CellReg commit 7066851).

mmc2 block titles for ref_block: 'Figure 1': "Fig 1c DistHead", "Fig 1c AngleHead", "Fig 1d SIT DistHead", "Fig 1d AngleHead" (levels SIT1,SIT2); 'Figure 2': "Fig 2a D10", "Fig 2a A50"; 'Fig S2': "Fig S2a Dfar", "Fig S2b Compass", "Fig S2c Displacement per min", "Fig S2d Spiking"; 'Figure 3': "Fig 3b CSI", "Fig 3c Ensemble size", "Fig 3d Reactivation", "Fig 3e Reactivation SIT"; 'Figure 4': "Fig 4a #Interactions", "Fig 4a #Interactions SIT", "Fig 4b Approach", "Fig 4b Escape", "Fig 4c Mean spatial information", "Fig 4c mMSI SIT"; 'Fig S1': "Fig S1b SI ratios", "Fig S1c Corner ratios" (ratio blocks have one value per group).

**Dev scratch in `/tmp/claude-1001/w` ($TMPDIR/w):** venv `v/` (python 3.13), `files.pkl`, `R.pkl` (just regenerated 05:56 with the current helper, includes step_code; 94 recordings), `al.pkl` (list of (mouse, keys, cells, aligns)), scripts cmp.py, cmp2.py, cmp3.py, reac.py (usage `reac.py <entrydir> [um]`), appr.py, zone.py, dims.py, al.py, loadall.py; paper code clone `code/` (tpwonglab, f428913), CellReg clone `cr/`, figures gr1-4.jpg, s0-6.png. Use `v/bin/python script.py $ENTRYDIR`.

## 4. Errors and fixes
- `matio.load_from_mat` needs a path: use in-memory memfd `/proc/self/fd/N`.
- Europe PMC supplementary endpoint returns 500; use S3 `pmc-oa-opendata` instead (works, MD5 matches).
- 30-degree rotation search gave false alignments: limited to 5 degrees, density-corrected cell map, maximum spanning tree of sessions; fixed 1183, 1235, 1239, 1035 etc. Doubtful still: 1049 (Def5, SIT), 1253 Def5, 1255 Def5 (4 cells), 1247 Def2, 1259 Def8.
- `entry.py lock` failed: no entry.yaml yet. Create entry.yaml first (format as fouke-2025), then lock.
- User/system feedback: keep commands short, parallelise independent parts.

## 5. Problem Solving: checks run and results

**Load:** full load 94 recordings in 334 s and 359 s with 8 workers, ~0.5 GB per child, 0.74 GB parent; unique data 2.458 GB. Zenodo throughput about 4 to 8 MB/s in parallel.

**Dataset contents:** 3 zips (control, susceptible, resilient; MD5 in csds.MD5), no README. Cohousing: con 7/8/8, res 10/8/10, sus 6/8/7 (all 72 recordings). SIT: con 7 (1144,1179,1182,1183,1186,1188,3120), res 9 (3472 missing; paper has 10), sus 6 (1035,1049,1051,1250,1255,1257). SI1 and SI2 files are byte-identical (same CRC, 22 of 22 mice), each holding the whole SIT. No other duplicate CRCs. Tables: coordinates (27/24/15 columns), timestamp (camNum, frameNum, sysClock, buffer); neuron C, A, S. MATLAB `table` objects are opaque to common readers. No units, no description of columns or of seg fields (startS1,endS1,startS2,endS2,endS2new undocumented), no image dimensions for A (recoverable, all by divisor), no micron scale. No zone times, attack/weight data, second cohort, C57 SIT, social memory or novelty data, no CellReg output, no approach/escape scores.

**Agreement with mmc2 per recording (within 2%):** dist 72/72, angle 72/72, D10 71/72 (1247 Def2), A50 72/72, far 72/72, compass 70/72, displacement 68/72 (misses 1235 Def5, 1051 Def5, 1182 Def5, 1254 Def5 are recordings with dropped camera frames where the code puts 0,0 positions), spike rate 72/72; SIT angle 44/44; SIT dist 34/42, misses all in controls because mmc2's control SIT distance values sit one row off the mouse IDs (values on rows 1022..1188 belong to 1144..3120); bouts 69/69; CSI with strict rule 69/69 (B with all frames; bouts-only B matches 10/69); ensemble size strict 68/69; spatial info with csi.m form 51/69 in cohousing (1250 Def8 0.0048 against 0.055 in mmc2); SIT bouts 40/40; SIT spatial info code form 40/40 when session 2 ensemble runs to the recording end (32/40 trimmed to endS2new). With ≥40% rule CSI 58/69, size 50/69.

**Paper's 3 omitted ensemble recordings** (1188 Def2, 1188 Def8, 1049 Def8) have ensembles of 0 or 1 neuron; main rule planned: keep recordings with ≥2 ensemble neurons (gives n=69), show variant with all. SIT: 1144 (0,1) and 1188 (2,0) omitted likewise.

**Clock/video:** empty bins: 1182 Def5 7, 1235 Def5 7, 1247 Def2 42 (and clock goes back once), 1254 Def5 8, 1051 Def5 4, 3472 Def8 1, 1255 SIT 1. Behaviour video about 16 Hz in SIT of 1235, 1239, 1242 and about 20 Hz in 1035 SIT, against 30 Hz.

**SIT session lengths (as marked):** about 302 s for most (1182 371 s, 1188 323 s), about 157 s for sus 1035, 1049, 1051, and con 3120 190/160 s; paper says 150 s. mmc2 zone times up to 167.7 s also exceed 150 s. Confound for SIT bout counts by group (show bouts per minute and first-150 s variants). Recording continues to about 1210 s in most; endS2new marks the analysed end. Enclosure target of 1035 SIT is at (11.7, 26.8), left wall, others at top centre (y about 43).

**Interaction/corner zones (exploratory):** first 150 s, text zone: ratios con 1.99, res 1.79, sus 1.01; KW p=0.030, con-sus 0.074, res-sus 0.011 -> partially reproduced (planned main, per Methods/criterion). Whole sessions: KW 0.112. Drawn zone, 150 s: KW 0.010, both pairs significant; drawn, whole: 0.017 (con-sus 0.008, res-sus 0.088). Corner: 150 s ratio means 0.76/0.83/1.01 (KW 0.17), session 2 time 10.7/8.0/17.1 s (KW 0.058), sus highest -> partially reproduced. Spearman with mmc2 ratios about 0.46 (zone), 0.07 (corner).

**Reactivation (0.93 um/px):** 3D all cells (con/res/sus %) (a) 36.9/35.2/28.1, (b) 47.1/41.1/34.2, (c) 43.4/44.6/50.3, (d) 29.3/26.5/21.0; none of the listed readings meets the range -> not_reproduced per criterion (assumed), but the unlisted reading "neurons of a session found in any other session" gives 56.7/55.8/52.6 (would be partial); robust at 0.6, 1.3, 1.8 um. Ensemble (i): (a) 55.3/49.8/41.5, (b) 46.0/44.2/40.5, (c) 50.4/45.3/47.8 with ANOVA p=0.89 -> reproduced under (i)(c), marginal, assumed; (ii) readings far lower (7 to 26%); at 1.3 um res falls to 40.2. 3E: (a) 36.2/40.9/39.0 p=0.81, (b) 33.7/46.7/47.0 p=0.20, (c) 62.3/60.4/54.2 p=0.73; all cells p 0.26 to 0.69 -> not_reproduced (assumed); at 1.3 um (c) p=0.08/0.066, still no pair. Matched-cell correlation about 0.9. n = con 8, res 10, sus 8 (paper 7) for 3D; 7/9/6 for 3E.

**Approach (fig4b):** all readings and windows agree: con 62 to 72%, res 30 to 43%, sus 35 to 45%, r 0.74 to 0.84 with the paper's per-recording scores -> expected reproduced, assumed (ANOVA/Tukey still to run). **Escape:** no group effect visible under either rule or window, r only 0.24 to 0.43 with the paper's scores -> planned: blocked `methods_underspecified`, all readings shown.

Not yet run formally: ANOVA/Tukey for all two-way claims, SIT ANOVAs and paired t-tests, fig2d/fig3a rates, CSI shuffles, other vectors, spatial info with the Methods-correct form.

Planned blocked claims, `data_missing`: figs1d, figs3, figs4, fig5b-controls, fig5b-short-term, fig5b-social-novelty, fig5b-long-term, fig5d (note mmc2 holds only the paper's own per-animal results, not raw data).

Planned findings: SI1/SI2 duplicated file; SIT session lengths differ (major, needs cell); SIT of 3472 missing; behavioural cohorts/other data missing; undocumented fields, scale, image size, opaque tables (metadata_insufficient); dropped frames/clock step back; SIT video rate; 1035 enclosure position; paper: code zero-fills empty bins, csi.m bugs (occupancy over all frames, misindexed spikes), strict > versus "at least 40%", CSI formula, mmc2 control SIT distance rows shifted, 150 s sessions against data, Fig 2B 20 um scale bar implausible (optional); methods_unavailable questions: reactivation definition and CellReg settings, approach/escape scoring, interaction/corner zone and window, SIT spatial information frames.

Chart palette validated (skill dataviz loaded): con/res/sus could use `#257de0`, `#f47230`, `#00b894` (default slots) on white; static images, one axis, direct labels; legend for ≥2 series.

## 6. All user messages
- The initial task message (author role for larosa-2025 on ZENODO:14647059; all instructions summarised in section 1).
- No other user messages; later turns were system reminders (task tools nudges, make slow commands faster, dataviz skill text) and this summary request.

## 7. Pending Tasks
1. Write `entry.yaml`, `README.md`, notebook; test helpers against `R.pkl`.
2. `python tools/entry.py lock entries/larosa-2025`, then `all` (load about 6 min plus analysis; aim for under 10 to 15 min), read `executed/larosa-2025/` and confirm conclusions match numbers.
3. Write `attempts/larosa-2025-01.yaml` (schema_version 3, id larosa-2025-01, datasets zenodo 14647059 version '14647059' doi 10.5281/zenodo.14647059 relation primary; paper; date; entry; provenance; inputs: mmc2 reference, paper code f428913, CellReg 7066851; outcomes for all 37 claims; findings with severity). Re-run check.
4. `python tools/entry.py handover entries/larosa-2025`; remove `__pycache__`; final report.

## 8. Current Work
I had just finished extending `csds.py`, reloading all recordings into `/tmp/claude-1001/w/R.pkl` with it (358 s, 94 recordings), and tried to lock (failed only for lack of entry.yaml). Next was a notebook builder at `$TMPDIR/w/build.py` that writes the ipynb, with a dev mode that substitutes the cached `R.pkl` for `csds.load_all`. Planned notebook details: a comparison cell with mmc2 (n within 2%); clock check by cross-correlating population rate with running speed over lags -10 to +10 s; duplicate check; per-mouse-mean one-way ANOVA beside every two-way claim; code variants (strict rule, step_code, bouts-only B, printed CSI formula (b), csi.m spatial information, circular compass); SIT claims with paper's Ns main, all mice variant, bouts per minute and first-150 s variants; five-seed ranges for the shuffle claims; finding cells that load only what they need (`read_seg`, `read_tables`).

## 9. Optional Next Step
Create `entry.yaml` and the notebook builder, run its code on the cached `R.pkl`, then lock and run, in line with the task's words: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)... Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4a30a99c-79c5-47b6-99cf-38ce7918e44d.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The data checks match. I'll re-read the claims file before writing the claim cells.

**Agent calls Read**

```json
{
 "file_path": "claims/larosa-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Larosa et al. (2025), Biol Psychiatry Glob Open Sci, "Diminished Social Memory and
2	# Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility".
3	# Its data are in ZENODO:14647059 ("Raw miniscope and behavioral data for the publication").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read. The version of record as open access JATS in PubMed Central (PMC11925529), with
8	# Methods, Results, Discussion and legends (paper/10.1016-j.bpsgos.2025.100455.txt), and the
9	# supplement: mmc1.pdf (Figures S1 to S4, seen), mmc2.xlsx (Raw Data and Statistical Analyses,
10	# below "mmc2") and mmc3.xlsx (Key Resources Table). No PDF of the main text was supplied, so
11	# Figures 1 to 5 were not seen; their legends and mmc2 were read instead. The legends give only
12	# asterisks, so nearly all p-values below come from mmc2, where the quote checker cannot find
13	# them; each such entry is marked "mmc2" with its sheet. From mmc2 the reader read the column
14	# titles and the summary and test rows (mean, N, SEM, ANOVA, post hoc). Its per-animal values were
15	# not displayed; for Figure 5 only, scripts tested which arithmetic links the raw columns to the
16	# index columns and printed match counts (used in the fig5 claims). The checker (see checks) also
17	# ran the paper's tests on the summary rows and ratio columns of mmc2, to learn which form of each
18	# test the paper used and to find misplaced entries. The bioRxiv preprint
19	# (doi:10.1101/2024.08.06.606823) was not read. On the archive only the title and description of
20	# the dataset were read.
[... 1159 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/larosa-2025/csds.py; date -u
```

```
"""Loading and measures for ZENODO:14647059 (Larosa et al. 2025).

The record holds three zips (control, resilient, susceptible). Each recording is a pair of MATLAB
files, init_<mouse>_<session>_data.mat (tracking table `coordinates`, CNMF-E output `neuron`, frame
clock `timestamp`) and init_<mouse>_<session>_seg.mat (channels, frame counts, SIT session limits).

Where parameters come from. "Header A" to "Header F" are the shared-method paragraphs at the top of
claims/larosa-2025.yaml, which cite the paper's Methods and its code
(github.com/tpwonglab/social-ensemble-analysis, commit f428913: binning.m, ensemble.m, csi.m and the
live script ensemble_activity_firingrate_seg40_CSDS.mlx, "the mlx").
"""
import io
import itertools
import os
import struct
import time
import zipfile
import zlib

import fsspec
[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/larosa-2025/cellreg.py; cat $TMPDIR/w/reac.py $TMPDIR/w/appr.py $TMPDIR/w/zone.py; ls $TMPDIR/w paper* 2>/dev/null
```

```
"""Matching neurons across sessions, after CellReg (Sheintuch et al. 2017; github.com/zivlab/CellReg,
commit 7066851), which the paper used (Methods, Social Ensembles, paragraph 2) without giving its
settings. CellReg is MATLAB code and cannot run here, so its stages are written again with the
defaults of its demo.m: rigid alignment of the cell maps (translation, and rotation in 0.5 degree
steps), a mixture model of the spatial correlations and one of the centroid distances of neighbouring
cell pairs (closer than 14 um), the better of the two chosen by CellReg's cost, and registration at
P_same >= 0.5.

The rotation search is limited to 5 degrees, where demo.m has 30: with 30, several pairs lock onto a
false peak at 10 to 28 degrees, while every clear alignment has a rotation under 3 degrees.
Other differences from CellReg, none expected to matter beyond a few cells: centroids are the
weighted mean of the pixels above half maximum, not a Gaussian fit; footprints are moved with bilinear
weights; clusters are formed by joining pairs in order of decreasing P_same with at most one cell per
session, in place of CellReg's iterative reassignment. A mouse with fewer than 60 neighbouring pairs,
or a fit that fails, takes demo.m's fixed correlation threshold of 0.65.

ASSUMPTION: 0.93 um per pixel (700 um over the 752 pixels of the Miniscope v3 sensor). The dataset
gives no scale. The notebook repeats the analysis with other values.
"""
import collections
[... 469 more lines not kept]
```

**Agent**

Helpers are in hand; now the claim cells.

**Agent calls Bash**

```bash
E=$PWD/entries/larosa-2025; cat >> $E/cellreg.py <<'E'


def match_mouse(job):
    """Registration of one mouse. job: (footprints per session, the cohousing sessions first; number of
    cohousing sessions; um per pixel values). Returns, per scale, the map over the cohousing sessions
    and over all sessions; and a chance map, with the cohousing sessions moved apart by 30 pixels."""
    As, nd, ums = job
    css = [cells(A) for A in As]
    al = align_all(css)
    out = dict(quality=[(a["corr"], a["near"], a["chance"]) for a in al])
    for um in ums:
        d = register(css[:nd], um, al[:nd]) if nd > 1 else (None, None)
        s = register(css, um, al) if len(css) > nd else (None, None)
        out[um] = dict(coh=d[0], all=s[0], info=[None if i is None else {k: i[k] for k in ("used", "pairs", "corr_matched")} for i in (d[1], s[1])])
    if nd > 1:
        far = [dict(a, steps=a["steps"] + [dict(rot=0.0, dx=30.0 * k, dy=0.0)], cen=a["cen"] + [30.0 * k, 0]) for k, a in enumerate(al[:nd])]
        out["chance"] = register(css[:nd], ums[0], far)[0]
    return out
E
cat > $TMPDIR/w/nb2.py <<'E'
# %% helpers
COL = {"con": "#257de0", "res": "#f47230", "sus": "#00b894"}

def seed(claim, k=0):
    return np.random.default_rng(zlib.crc32(f"larosa-2025/{claim}".encode()) + k)

def pairs_text(a):
    return ", ".join(f"{k} {v:.4f}" for k, v in a.items() if isinstance(k, str) and "-" in k)

def show(label, a, scale=1.0, digits=3):
    """One line for an ANOVA: least-squares means of the groups, F, p, and the Tukey p-values."""
    ls = " ".join(f"{g} {a['ls'][g] * scale:.{digits}f}" for g in a["ls"])
    f = f"F(2, {a['df']}) = {a['F']:.3f}" if "df" in a else f"F = {a['F']:.3f}"
    print(f"  {label:58s} {ls} | {f}, p = {a['p']:.4f} | Tukey: {pairs_text(a)}")

def report(T, value, paper, scale=1.0, digits=3, second="session"):
    """The paper's two-way ANOVA with cell means and n, then the same groups with one value per mouse."""
    a = csds.two_way(T, value, second)
    print("  group means by session (n):")
    for i, g in enumerate(G):
        print("   ", g, "  ".join(f"{s} {a['mean'][i, j] * scale:.{digits}f} ({a['n'][i, j]})" for j, s in enumerate(a["levels"])))
    show("two-way ANOVA, effect of group", a, scale, digits)
    print(f"  {'paper':58s} {paper}")
    m = T.dropna(subset=[value]).groupby(["group", "mouse"])[value].mean().reset_index()
    show(f"one value per mouse, one-way ANOVA (n {', '.join(str((m.group == g).sum()) for g in G)})", csds.one_way(m, value), scale, digits)
    return a

def panels(T, items, xs=DEF, x="session", ncol=3):
    """Every recording as a dot, group mean as a bar, the paper's group mean (mmc2) as an open diamond."""
    fig, axs = plt.subplots(1, len(items), figsize=(4.3 * len(items), 3.4), squeeze=False)
    for ax, (value, title, scale, paper) in zip(axs[0], items):
        for i, g in enumerate(G):
            for j, s in enumerate(xs):
                v = T[(T.group == g) & (T[x] == s)][value].dropna().values * scale
                c = j + (i - 1) * .26
                ax.plot(c + np.linspace(-.07, .07, len(v)) if len(v) > 1 else [c], v, "o", ms=4, color=COL[g], alpha=.55, mec="none", label=g if j == 0 else None)
                ax.plot([c - .1, c + .1], [v.mean()] * 2, color=COL[g], lw=2.5)
                if paper:
                    ax.plot(c, paper[g][j], "D", ms=6, mfc="none", mec="#222", mew=1.1, label="paper's mean" if i == 2 and j == 0 else None)
        ax.set_xticks(range(len(xs)), xs); ax.set_title(title, fontsize=10, loc="left"); ax.set_ylim(bottom=min(0, ax.get_ylim()[0]))
        ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color="#e6e6e6", lw=.7); ax.set_axisbelow(True)
    h, l = axs[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, frameon=False, bbox_to_anchor=(.5, -.07), fontsize=9)
    plt.tight_layout(); plt.show()

# One row per cohousing recording.
rows = []
for (g, m, s), r in R.items():
    if s == "SIT":
        continue
    d = dict(group=g, mouse=m, session=s, n=r["n"], dist=r["dist"].mean(), angle=np.nanmean(r["angle"]), d10=(r["dist"] < 10).mean(),
             a50=(r["angle"] < 50).mean(), far=(r["dist"] > 25).mean(), compass=np.nanmean(r["compass"]),
             compass_circ=np.degrees(np.angle(np.nanmean(np.exp(1j * np.radians(r["compass"]))))),
             path=r["step"].mean() * 300, path_code=r["step_code"].mean() * 300, rate=r["NeuP"].mean() * 5)
    B, ev, Bb = csds.bouts(csds.close_mask(r))
    evf = csds.bouts(csds.far_mask(r))[1]
    d.update(bouts=len(ev), far_bouts=len(evf))
    P = r["NeuP"]
    E = {"": csds.ensemble(P, ev), "_strict": csds.ensemble(P, ev, strict=True)}
    si = {False: csds.spatial_info(r), True: csds.spatial_info(r, code=True)}
    for t, e in E.items():
        d.update({"ens" + t: len(e), "size" + t: len(e) / r["n"]})
        c = P[e].mean(0) if len(e) else np.zeros(r["frames"])
        d.update({"csi" + t: csds.cosine(c, B), "csi_bouts" + t: csds.cosine(c, Bb), "csi_b" + t: 2 * (c @ B) / ((B @ B) * (c @ c)) if c.any() and B.any() else np.nan,
                  "speed" + t: csds.cosine(c, r["speed"]), "dir" + t: csds.cosine(c, r["compass"]),
                  "close" + t: csds.event_rate(P, e, ev), "farr" + t: csds.event_rate(P, e, evf),
                  "si" + t: np.nanmean(si[False][e]) if len(e) else np.nan, "si_code" + t: np.nanmean(si[True][e]) if len(e) else np.nan})
    e10 = csds.ensemble(P, ev, .1)
    d.update(ens10=len(e10), close10=csds.event_rate(P, e10, ev), far10=csds.event_rate(P, e10, evf), close_all=csds.event_rate(P, np.arange(r["n"]), ev), far_all=csds.event_rate(P, np.arange(r["n"]), evf))
    half = csds.ensemble(P, ev[::2])                                   # ensemble from every other bout, rate at the bouts left out
    d.update(close_cv=csds.event_rate(P, half, ev[1::2]), far_cv=csds.event_rate(P, half, evf))
    h10 = csds.ensemble(P, ev[::2], .1)
    d.update(close10_cv=csds.event_rate(P, h10, ev[1::2]), far10_cv=csds.event_rate(P, h10, evf))
    rows.append(d)
T = pd.DataFrame(rows)
small = T[T.ens < 2]
print("Recordings whose 40% ensemble has fewer than 2 neurons, left out of the ensemble measures as the paper's n implies:")
print(small[["group", "mouse", "session", "n", "bouts", "ens"]].to_string(index=False))
Te = T[T.ens >= 2].copy()
print("Recordings kept per group and session:"); print(pd.crosstab(Te.group, Te.session).to_string())

# One row per mouse and SIT session. Sessions as marked in the _seg file (startS1-endS1, startS2-endS2new).
rows = []
for (g, m, s), r in R.items():
    if s != "SIT":
        continue
    lim = csds.sit_limits(r)
    for i, q in enumerate(["SIT1", "SIT2"]):
        a, b = lim[i]
        d = dict(group=g, mouse=m, session=q, n=r["n"], secs=(b - a) / 5, dist=r["dist"][a:b].mean(), angle=np.nanmean(r["angle"][a:b]),
                 dist150=r["dist"][a:min(b, a + 750)].mean(), angle150=np.nanmean(r["angle"][a:min(b, a + 750)]))
        si, sic = csds.spatial_info(r), csds.spatial_info(r, code=True)
        sis = csds.spatial_info(r, frames=csds.in_range(r["frames"], a, b))
        for t, kw in {"": dict(trim=True), "_150": dict(cap=750), "_end": {}}.items():
            ev = csds.bouts(csds.sit_mask(r, q, **kw))[1]
            for u, strict in (("", False), ("_strict", True)):
                e = csds.ensemble(r["NeuP"], ev, strict=strict)
                d.update({f"bouts{t}": len(ev), f"ens{t}{u}": len(e), f"si_whole{t}{u}": np.nanmean(si[e]) if len(e) else np.nan,
                          f"si_sess{t}{u}": np.nanmean(sis[e]) if len(e) else np.nan, f"si_code{t}{u}": np.nanmean(sic[e]) if len(e) else np.nan})
        z = {k: csds.zones(r, k) for k in ("text", "round", "drawn")}
        for w, c in (("", b), ("_150", min(b, a + 750))):
            d.update({f"zone_{k}{w}": v[0][a:c].sum() / 5 for k, v in z.items()}); d[f"corner{w}"] = z["text"][1][a:c].sum() / 5
        d["per_min"] = d["bouts"] / d["secs"] * 60
        rows.append(d)
S = pd.DataFrame(rows)
S["zone_share"], S["corner_share"] = S.zone_text / S.secs, S.corner / S.secs
print("\nSIT, one row per mouse and session:"); print(S[["group", "mouse", "session", "n", "secs", "dist", "angle", "bouts", "bouts_150", "ens"]].round(2).to_string(index=False))
# %% claim:figs1b-susceptible-less-interaction
def ratio(col):
    w = S.pivot(index=["group", "mouse"], columns="session", values=col)
    q = w.reset_index().rename(columns={"SIT1": "s1", "SIT2": "s2"})
    q["ratio"] = q.s2 / q.s1
    return q
def kw_line(label, k):
    print(f"  {label:50s} " + " ".join(f"{g} {v:.2f}" for g, v in k["ls"].items()) + f" | H = {k['H']:.3f}, p = {k['p']:.4f} | Wilcoxon: {pairs_text(k)}")
z = ratio("zone_text_150")
print("Interaction zone, first 150 s of each session, seconds:"); print(z.round(2).to_string(index=False))
print("n:", z.groupby("group").size().to_dict(), "; mean seconds:", z.groupby("group")[["s1", "s2"]].mean().round(1).to_dict("index"), "(paper, session 2: con 99.8, res 88.2, sus 50.9)")
main = csds.kruskal_wilcoxon(z, "ratio")
print("\nInteraction ratio (paper: H = 16.316, p = 0.0003; con-sus 0.0006, res-sus 0.0004):")
kw_line("main: 150 s, rectangle 10 cm around the enclosure", main)
for lab, c in (("sessions as marked, same zone", "zone_text"), ("150 s, rounded zone", "zone_round_150"), ("150 s, zone as drawn in Figure S1A", "zone_drawn_150"), ("sessions as marked, zone as drawn", "zone_drawn")):
    kw_line(lab, csds.kruskal_wilcoxon(ratio(c), "ratio"))
kw_line("main, without the 4 mice with short sessions", csds.kruskal_wilcoxon(z[~z.mouse.isin(["3120", "1035", "1049", "1051"])], "ratio"))
print("\nSession 1 against 2, paired t-test (paper: con 0.0031, res 0.0023, sus 0.1238):",
      {g: round(float(stats.ttest_rel(q.s1, q.s2).pvalue), 4) for g, q in z.groupby("group")})
print("Groups by the paper's rule, ratio above 1 is resilient; stressed mice whose ratio here disagrees with their folder:",
      [f"{m} ({g}, {v:.2f})" for g, m, v in zip(z.group, z.mouse, z.ratio) if g != "con" and (v > 1) != (g == "res")])
# %% claim:figs1c-susceptible-more-corner
c = ratio("corner_150")
print(f"Corner zones ({csds.CORNER} cm squares opposite the enclosure), first 150 s of each session, seconds:"); print(c.round(2).to_string(index=False))
c["ratio"] = c.ratio.replace(np.inf, np.nan)
print("\n(a) corner ratio (paper: means con 0.69, res 0.87, sus 2.84; H = 6.732, p = 0.0345, con-sus 0.0237, res-sus 0.0456):")
kw_line("main: 150 s", csds.kruskal_wilcoxon(c, "ratio"))
q = ratio("corner"); q["ratio"] = q.ratio.replace(np.inf, np.nan); kw_line("sessions as marked", csds.kruskal_wilcoxon(q, "ratio"))
print("(b) corner time in session 2, s (paper: means con 18.3, res 12.3, sus 47.9):")
kw_line("main: 150 s", csds.kruskal_wilcoxon(c, "s2"))
kw_line("share of the session as marked, %", csds.kruskal_wilcoxon(ratio("corner_share").assign(s2=lambda d: d.s2 * 100), "s2"))
print("Susceptible, session 1 against 2, paired t-test: p = %.4f (paper 0.2487)" % stats.ttest_rel(c[c.group == "sus"].s1, c[c.group == "sus"].s2).pvalue)
# %% claim:fig1c-resilient-smaller-distance
print("Head distance, cm")
a = report(T, "dist", "F(2, 63) = 8.026, p = 0.0008 | Tukey: con-res 0.0005, con-sus 0.1693, res-sus 0.1252", digits=1)
panels(T, [("dist", "Head distance (cm)", 1, dict(con=[23.2, 22.4, 21.8], res=[18.3, 18.8, 18.6], sus=[19.9, 20.0, 21.9])),
           ("angle", "Head angle (degrees)", 1, dict(con=[85.7, 86.4, 88.5], res=[72.3, 78.0, 73.7], sus=[83.3, 76.0, 62.6]))])
# %% claim:fig1c-resilient-smaller-angle
print("Head angle, degrees")
a = report(T, "angle", "F(2, 63) = 6.429, p = 0.0029 | Tukey: con-res 0.0072, con-sus 0.0083", digits=1)
# %% claim:fig1d-sit-resilient-closer
print("SIT, head distance to the enclosure, cm")
a = report(S, "dist", "F(2, 40) = 4.179, p = 0.0225 | Tukey: res-sus 0.0226", digits=1)
show("first 150 s of each session", csds.two_way(S, "dist150"), digits=1)
show("without 1035 (enclosure at another wall)", csds.two_way(S[S.mouse != "1035"], "dist"), digits=1)
show("without the 4 mice with short sessions", csds.two_way(S[~S.mouse.isin(["3120", "1035", "1049", "1051"])], "dist"), digits=1)
panels(S, [("dist", "SIT, head distance (cm)", 1, dict(con=[21.0, 17.6], res=[19.8, 18.1], sus=[21.4, 22.7])),
           ("angle", "SIT, head angle (degrees)", 1, dict(con=[93.6, 86.3], res=[92.1, 83.0], sus=[92.5, 70.7]))], xs=["SIT1", "SIT2"])
# %% claim:fig1d-sit-stressed-angle-drops
print("SIT, head angle, session 1 against 2, two-sided paired t-test (paper: con 0.1595, n 7; res 0.0030, n 10; sus 0.0015, n 6)")
for col, lab in (("angle", "sessions as marked"), ("angle150", "first 150 s")):
    w = S.pivot(index=["group", "mouse"], columns="session", values=col)
    for g in G:
        q = w.loc[g]; d = q.SIT2 - q.SIT1
        print(f"  {lab:20s} {g}: {q.SIT1.mean():.1f} to {q.SIT2.mean():.1f}, difference {d.mean():+.1f}, lower in {(d < 0).sum()} of {len(d)} mice, p = {stats.ttest_rel(q.SIT1, q.SIT2).pvalue:.4f}, dz = {d.mean() / d.std():.2f}")
# %% claim:fig1d-sit-session2-group-effects
S2 = S[S.session == "SIT2"]
print("SIT session 2, one-way ANOVA and Tukey, n", S2.groupby("group").size().to_dict())
show("head distance", csds.one_way(S2, "dist"), digits=1); print("  paper: F = 5.096, p = 0.0163 | Tukey: con-sus 0.0241, res-sus 0.0288")
show("head angle", csds.one_way(S2, "angle"), digits=1); print("  paper: F = 5.411, p = 0.0132 | Tukey: con-sus 0.0142, res-sus 0.0384")
show("head distance, first 150 s", csds.one_way(S2, "dist150"), digits=1); show("head angle, first 150 s", csds.one_way(S2, "angle150"), digits=1)
show("head distance, without 1035", csds.one_way(S2[S2.mouse != "1035"], "dist"), digits=1); show("head angle, without 1035", csds.one_way(S2[S2.mouse != "1035"], "angle"), digits=1)
# %% claim:fig2a-stressed-more-close-time
print("Share of frames with head distance under 10 cm, %")
a = report(T, "d10", "F(2, 63) = 10.48, p = 0.0001 | Tukey: con-res 0.0002, con-sus 0.0026", 100, 1)
panels(T, [("d10", "Within 10 cm (%)", 100, dict(con=[15.9, 15.5, 14.0], res=[27.0, 23.7, 26.7], sus=[27.5, 23.1, 22.3])),
           ("a50", "Facing within 50 degrees (%)", 100, dict(con=[32.7, 31.9, 27.8], res=[40.0, 36.8, 36.8], sus=[30.7, 36.9, 49.7])),
           ("far", "Beyond 25 cm (%)", 100, dict(con=[42.0, 39.1, 35.3], res=[27.1, 28.0, 26.7], sus=[34.0, 32.4, 40.1]))])
# %% claim:figs2a-resilient-less-far-time
print("Share of frames with head distance over 25 cm, %")
a = report(T, "far", "F(2, 63) = 5.542, p = 0.0061 | Tukey: con-res 0.0060", 100, 1)
# %% claim:fig2a-susceptible-more-facing
print("Share of frames with head angle under 50 degrees, %")
a = report(T, "a50", "F(2, 63) = 4.095, p = 0.0213 | Tukey: con-sus 0.0315", 100, 1)
# %% claim:fig2a-susceptible-facing-increases
print("Facing share by session within each group, one-way ANOVA over recordings (paper: sus F = 3.789, p = 0.0423, Def2-Def8 0.0399; con p = 0.4154; res p = 0.767)")
for g in G:
    show(g, csds.one_way(T[T.group == g], "a50", "session", DEF), 100, 1)
q = T[T.group == "sus"].pivot(index="mouse", columns="session", values="a50") * 100
print("\nSusceptible mice, %:"); print(q.round(1).to_string())
q = q.dropna(subset=["Def2", "Def8"])
print(f"Same mice in both sessions: Def8 above Def2 in {(q.Def8 > q.Def2).sum()} of {len(q)}, mean difference {(q.Def8 - q.Def2).mean():+.1f}, paired t-test p = {stats.ttest_rel(q.Def8, q.Def2).pvalue:.4f}")
u = T[~((T.mouse == "1049") & (T.session == "Def8"))]
show("sus without 1049 Def8 (barely moves)", csds.one_way(u[u.group == "sus"], "a50", "session", DEF), 100, 1)
# %% claim:figs2b-no-compass-difference
print("Compass direction, degrees, arithmetic mean over frames")
a = report(T, "compass", "F(2, 63) = 1.557, p = 0.2187", digits=1)
show("circular mean per recording", csds.two_way(T, "compass_circ"), digits=1)
# %% claim:figs2c-stressed-move-less
print("Path of the head per minute, cm")
a = report(T, "path", "F(2, 63) = 5.728, p = 0.0052 | Tukey: con-res 0.0151, con-sus 0.0105, res-sus 0.9379", digits=0)
show("dropped frames at position 0, 0, as the paper's code", csds.two_way(T, "path_code"), digits=0)
panels(T, [("path", "Path per minute (cm)", 1, dict(con=[326, 288, 273], res=[211, 193, 187], sus=[223, 170, 161])),
           ("rate", "Inferred spike rate (Hz)", 1, dict(con=[.035, .035, .030], res=[.046, .041, .043], sus=[.051, .042, .034]))])
# %% claim:figs2d-resilient-higher-spike-rate
print("Inferred spikes per second and neuron, all neurons")
a = report(T, "rate", "F(2, 63) = 3.565, p = 0.0341 | Tukey: con-res 0.0388", digits=4)
# %% claim:ensemble-csi-above-shuffle
def vectors(r):
    B, ev, _ = csds.bouts(csds.close_mask(r))
    return r["NeuP"][csds.ensemble(r["NeuP"], ev)].mean(0), B
def shift_null(r, rng, runs=100):
    """CSI when the interaction vector is shifted in time by at least a minute, with the ensemble chosen again each time."""
    m, out = csds.close_mask(r), []
    for k in rng.integers(300, r["frames"] - 300, runs):
        b, ev, _ = csds.bouts(np.roll(m, k))
        e = csds.ensemble(r["NeuP"], ev)
        out.append(csds.cosine(r["NeuP"][e].mean(0), b) if len(e) else np.nan)
    return np.array(out)
name = "ensemble-csi-above-shuffle"
rng, rng2 = seed(name), seed(name + "/shift")
res = []
for i, q in Te.iterrows():
    r = R[(q.group, q.mouse, q.session)]
    c, B = vectors(r)
    n1 = csds.shuffle_csi(c, B, rng); n2 = shift_null(r, rng2)
    res.append(dict(csi=q.csi, below=(n1 < q.csi).mean(), p95=np.quantile(n1, .95), mean=n1.mean(), below2=np.nanmean(n2 < q.csi), mean2=np.nanmean(n2)))
res = pd.DataFrame(res, index=Te.index); Te["csi_excess"] = res.csi - res["mean"]; Te["csi_excess_shift"] = res.csi - res.mean2
passed = res.below > .95
print(f"CSI above that of more than 95% of 10,000 shuffles: {passed.sum()} of {len(res)} recordings;", {g: f"{passed[Te.group == g].sum()} of {(Te.group == g).sum()}" for g in G})
print("Recordings that do not pass:", [f"{Te.mouse[i]} {Te.session[i]} ({res.below[i]:.3f})" for i in res.index[~passed]])
print(f"Mean CSI {res.csi.mean():.3f}, mean of the shuffles' 95th percentiles {res.p95.mean():.3f}, mean of the shuffles {res['mean'].mean():.3f}")
print("Mice whose recordings all pass:", int(passed.groupby(Te.mouse).all().sum()), "of", Te.mouse.nunique())
print("Seeds +1000 to +4000, recordings that pass:", [sum((csds.shuffle_csi(*vectors(R[(q.group, q.mouse, q.session)]), g) < q.csi).mean() > .95 for _, q in Te.iterrows())
      for g in [seed(name, k * 1000) for k in range(1, 5)]])
print(f"Stricter null, vector shifted in time and the ensemble chosen again (100 shifts): {(res.below2 > .95).sum()} of {len(res)} recordings pass; mean CSI of the null {res.mean2.mean():.3f}")
f = lambda c: csds.cosine(c[0], c[1])
bo = [(R[(q.group, q.mouse, q.session)], q) for _, q in Te.iterrows()]
rb = seed(name, 0)
print("Only the frames of bouts in the vector:", sum((csds.shuffle_csi(vectors(r)[0], csds.bouts(csds.close_mask(r))[2], rb) < q.csi_bouts).mean() > .95 for r, q in bo), "of", len(bo), "pass")
# %% claim:ensemble-csi-other-vectors
name = "ensemble-csi-other-vectors"
print("(a) mean CSI over", len(Te), "recordings: interaction %.3f, speed %.3f, compass %.3f" % (Te.csi.mean(), Te.speed.mean(), Te.dir.mean()))
print("    recordings where it is lower than for interaction: speed %d, compass %d" % ((Te.speed < Te.csi).sum(), (Te.dir < Te.csi).sum()))
for k in range(5):
    rng = seed(name, k * 1000); n = np.zeros(3, int)
    for _, q in Te.iterrows():
        r = R[(q.group, q.mouse, q.session)]; c, B = vectors(r)
        n += [(csds.shuffle_csi(c, v, rng) < csds.cosine(c, v)).mean() > .95 for v in (B, r["speed"], np.nan_to_num(r["compass"]))]
    print(f"(b) above 95% of their own 10,000 shuffles, seed +{k * 1000}: interaction {n[0]}, speed {n[1]}, compass {n[2]} of {len(Te)}")
# %% claim:fig2d-ensemble40-close-over-far
def close_far(a, b, lab, D=Te):
    q = D.dropna(subset=[a, b]); d = q[a] - q[b]
    m = q.assign(d=d).groupby("mouse").d.mean()
    print(f"  {lab:52s} n {len(q)}: close {q[a].mean():.4f}, far {q[b].mean():.4f} Hz, difference {d.mean():+.4f} (dz {d.mean() / d.std():.2f}), close above far in {(d > 0).sum()}, p = {stats.ttest_rel(q[a], q[b]).pvalue:.2g}; one value per mouse (n {len(m)}) p = {stats.ttest_1samp(m, 0).pvalue:.2g}")
print("Recordings without a far bout:", int((Te.far_bouts == 0).sum()))
close_far("close", "farr", "40% ensemble, main")
close_far("close_strict", "farr_strict", "40% ensemble, code's strict rule")
close_far("close_cv", "far_cv", "40% ensemble from half the bouts, rate at the others")
close_far("close_all", "far_all", "all neurons, no selection")
# %% claim:fig2d-ensemble10-no-distance-effect
close_far("close10", "far10", "10% ensemble, main")
close_far("close10_cv", "far10_cv", "10% ensemble from half the bouts, rate at the others")
close_far("close", "farr", "40% ensemble, for comparison")
print("  by group, 10% ensemble:")
for g in G: close_far("close10", "far10", g, Te[Te.group == g])
fig, axs = plt.subplots(1, 2, figsize=(8, 3.6), sharex=True, sharey=True)
for ax, (a, b, t) in zip(axs, (("farr", "close", "40% ensemble"), ("far10", "close10", "10% ensemble"))):
    for g in G: ax.plot(Te[Te.group == g][a], Te[Te.group == g][b], "o", ms=5, color=COL[g], alpha=.7, mec="white", mew=.5, label=g)
    ax.plot([0, .2], [0, .2], color="#888", lw=1); ax.set(title=t, xlabel="rate at far bouts (Hz)"); ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("rate at close bouts (Hz)"); axs[0].legend(frameon=False); plt.tight_layout(); plt.show()
# %% claim:fig3a-close-over-far-except-susceptible-def2
pp = dict(zip([(s, g) for s in DEF for g in G], [.0339, .0073, .6109, .0242, .0002, .0004, .00007, .0018, .0096]))
def cells9(a, b, D=Te):
    out = []
    for s in DEF:
        for g in G:
            q = D[(D.group == g) & (D.session == s)].dropna(subset=[a, b])
            out.append(dict(session=s, group=g, n=len(q), close=q[a].mean(), far=q[b].mean(), higher=(q[a] > q[b]).sum(), p=stats.ttest_rel(q[a], q[b]).pvalue, paper_p=pp[s, g]))
    return pd.DataFrame(out)
print("Main, 40% ensemble:"); print(cells9("close", "farr").round(4).to_string(index=False))
print("\nCode's strict rule:"); print(cells9("close_strict", "farr_strict", T[T.ens_strict >= 2]).round(4).to_string(index=False))
print("\nEnsemble from half the bouts, rate at the others:"); print(cells9("close_cv", "far_cv").round(4).to_string(index=False))
# %% claim:fig3b-resilient-higher-csi
print("CSI of the 40% ensemble with the interaction vector")
pt = "F(2, 60) = 5.606, p = 0.0059 | Tukey: con-res 0.0093, res-sus 0.0368"
a = report(Te, "csi", pt)
Ts = T[T.ens_strict >= 2]
show("code's strict rule for the ensemble", csds.two_way(Ts, "csi_strict"))
show("only the frames of bouts in the vector", csds.two_way(Te, "csi_bouts"))
show("strict rule, only the frames of bouts", csds.two_way(Ts, "csi_bouts_strict"))
show("printed formula, 2 B.C / (|B|^2 |C|^2)", csds.two_way(Te, "csi_b"))
show("every recording with an ensemble", csds.two_way(T, "csi"))
show("CSI minus the mean of its shuffles", csds.two_way(Te, "csi_excess"))
show("CSI minus the mean of the shifted null", csds.two_way(Te, "csi_excess_shift"))
print(f"  Correlation of CSI with the share of interaction frames, over recordings: r = {Te.csi.corr(Te.d10):.2f} (D10), with bouts r = {Te.csi.corr(Te.bouts):.2f}")
panels(Te, [("csi", "CSI", 1, dict(con=[.135, .136, .137], res=[.225, .174, .224], sus=[.154, .154, .135])),
            ("size", "Ensemble size (% of neurons)", 100, dict(con=[11.9, 10.9, 7.5], res=[21.5, 19.1, 20.1], sus=[21.3, 19.8, 14.3]))])
# %% claim:fig3c-resilient-larger-ensemble
print("Ensemble size, % of the recorded neurons")
pt = "F(2, 60) = 3.718, p = 0.0300 | Tukey: con-res 0.0288"
a = report(Te, "size", pt, 100, 1)
show("code's strict rule", csds.two_way(Ts, "size_strict"), 100, 1)
show("all 72 recordings", csds.two_way(T, "size"), 100, 1)
print(f"  Correlation of ensemble size with the inferred spike rate of all neurons, over recordings: r = {Te['size'].corr(Te.rate):.2f}")
E
cat > $TMPDIR/w/nb3.py <<'E'
# %% registration
def order(k):
    return [q for q in R if q[1] == k and q[2] != "SIT"] + [q for q in R if q[1] == k and q[2] == "SIT"]
keys = {m: order(m) for m in mice}
UMS = (cellreg.UM, 0.6, 1.3)
t0 = time.time()
use = [m for m in mice if len(keys[m]) > 1]
with ProcessPoolExecutor(4) as ex:
    reg = dict(zip(use, ex.map(cellreg.match_mouse, [([R[k]["A"] for k in keys[m]], sum(k[2] != "SIT" for k in keys[m]), UMS) for m in use])))
print(f"{len(reg)} mice with two or more recordings registered in {(time.time() - t0) / 60:.1f} min; one recording only: {[m for m in mice if m not in use]}")
ensD = {k: csds.ensemble(r["NeuP"], csds.bouts(csds.close_mask(r))[1]) for k, r in R.items() if k[2] != "SIT"}
print("\nAlignment per mouse: sessions, correlation of the cell maps, share of cells with a neighbour within 5 pixels against chance, and the model used")
for m in use:
    q = reg[m]
    print(f"  {mice[m]} {m}", "; ".join(f"{k[2]} {c:.2f} ({a:.2f} / {b:.2f})" if np.isfinite(c) else f"{k[2]} frame" for k, (c, a, b) in zip(keys[m], q["quality"])),
          "|", [None if i is None else (i["used"], round(i["corr_matched"], 2)) for i in q[cellreg.UM]["info"]])
def frac(a, b):
    return a / b if b else np.nan
def reactivation(m, um=cellreg.UM, chance=False):
    """Shares over the cohousing sessions of one mouse, every reading of fig3d. on: neuron present, en: neuron in that session's ensemble."""
    mp = reg[m]["chance"] if chance else reg[m][um]["coh"]
    D = [k for k in keys[m] if k[2] != "SIT"]; nd = len(D)
    on = mp >= 0
    en = np.stack([on[:, i] & np.isin(mp[:, i], ensD[D[i]]) for i in range(nd)], 1)
    pr = [(a, b) for a in range(nd) for b in range(a + 1, nd)]
    d = dict(group=mice[m], mouse=m, sessions=nd)
    for tag, x, y in (("all ", on, on), ("ens i ", en, on), ("ens ii ", en, en)):
        k = x.any(1)
        d[tag + "(a)"] = frac(((y.sum(1) >= 2) & k).sum(), k.sum())
        d[tag + "(b)"] = np.nanmean([frac((x[:, a] & y[:, b]).sum(), x[:, a].sum()) for a, b in pr])
        d[tag + "(c)"] = np.nanmean([frac((x[:, b] & y[:, a]).sum(), x[:, b].sum()) for a, b in pr])
        d[tag + "(d)"] = np.nanmean([frac((x[:, a] & y[:, b]).sum() if tag != "ens i " else ((x[:, a] & y[:, b]) | (x[:, b] & y[:, a])).sum(), (x[:, a] | x[:, b]).sum()) for a, b in pr])
        d[tag + "any other"] = np.nanmean([frac((x[:, a] & ((y.sum(1) - y[:, a]) > 0)).sum(), x[:, a].sum()) for a in range(nd)])
    return d
coh = [m for m in use if reg[m][cellreg.UM]["coh"] is not None]
D3 = pd.DataFrame([reactivation(m) for m in coh])
print("\nMice with two or more cohousing sessions:", D3.groupby("group").size().to_dict(), "(paper: con 8, res 10, sus 7)")
# %% claim:fig3d-half-of-neurons-reactivate
def table(D, cols, lo, hi, extra=None):
    for c in cols:
        a = csds.one_way(D, c); v = [a["ls"][g] * 100 for g in G]
        print(f"  {c:18s} con {v[0]:5.1f}  res {v[1]:5.1f}  sus {v[2]:5.1f} | all in {lo} to {hi}%: {all(lo <= x <= hi for x in v)!s:5} | ANOVA p = {a['p']:.3f}; Tukey {pairs_text(a)}")
R4 = ["(a)", "(b)", "(c)", "(d)"]
print("Reactivated neurons, all recorded cells, mean % over mice (paper: con 61.5 +- 3.3, res 53.6 +- 3.3, sus 58.0 +- 6.4)")
table(D3, ["all " + x for x in R4], 45, 67.65)
print("A reading the claims file does not list, neurons of a session found in any other session:"); table(D3, ["all any other"], 45, 67.65)
for um in UMS[1:]:
    print(f"\nWith {um} um per pixel:"); table(pd.DataFrame([reactivation(m, um) for m in coh]), ["all " + x for x in R4 + ["any other"]], 45, 67.65)
print("\nChance, the sessions moved apart by 30 pixels:"); table(pd.DataFrame([reactivation(m, chance=True) for m in coh]), ["all " + x for x in R4 + ["any other"]], 45, 67.65)
print("\nPer mouse, %:"); print(D3.set_index(["group", "mouse"])[["sessions"] + ["all " + x for x in R4 + ["any other"]]].mul([1] + [100] * 5).round(1).to_string())
# %% claim:fig3d-ensemble-reactivation-comparable
print("Reactivated neurons of the 40% ensembles, mean % over mice (paper: con 63.9, res 56.9, sus 65.6)")
print("(i) found in another session:"); table(D3, ["ens i " + x for x in R4], 45, 77)
print("(ii) in the ensemble of another session as well:"); table(D3, ["ens ii " + x for x in R4], 45, 77)
print("Not listed in the claims file, any other session:"); table(D3, ["ens i any other", "ens ii any other"], 45, 77)
for um in UMS[1:]:
    print(f"\nWith {um} um per pixel:"); table(pd.DataFrame([reactivation(m, um) for m in coh]), ["ens i " + x for x in R4 + ["any other"]], 45, 77)
print("\nPer mouse, (i), %:"); print(D3.set_index(["group", "mouse"])[["ens i " + x for x in R4]].mul(100).round(1).to_string())
# %% claim:fig3e-susceptible-less-ensemble-reactivation
sm = [m for m in use if reg[m][cellreg.UM]["all"] is not None and len(keys[m]) > 1]
def sit_react(m, um=cellreg.UM):
    mp = reg[m][um]["all"]; k = keys[m]; s = len(k) - 1; on = mp >= 0
    en = np.stack([on[:, i] & np.isin(mp[:, i], ensD[k[i]]) for i in range(s)], 1)
    r = R[k[s]]
    e = np.union1d(*[csds.ensemble(r["NeuP"], csds.bouts(csds.sit_mask(r, q, trim=True))[1]) for q in ("SIT1", "SIT2")])
    e2 = csds.ensemble(r["NeuP"], csds.bouts(csds.sit_mask(r, "SIT2", trim=True))[1])
    d = dict(group=mice[m], mouse=m, sessions=s, ensemble_cells=int(en.any(1).sum()), sit_ensemble=len(e))
    any_, S_ = on[:, :s].any(1), on[:, s]
    d["ens (a)"] = frac((en.any(1) & S_).sum(), en.any(1).sum())
    d["ens (b)"] = np.nanmean([frac((en[:, i] & S_).sum(), en[:, i].sum()) for i in range(s)])
    x = np.isin(mp[:, s], e) & S_; d["ens (c)"] = frac((x & any_).sum(), x.sum())
    x = np.isin(mp[:, s], e2) & S_; d["ens (c) SIT2"] = frac((x & any_).sum(), x.sum())
    d["all (a)"] = (any_ & S_).sum() / any_.sum(); d["all (b)"] = np.mean([(on[:, i] & S_).sum() / on[:, i].sum() for i in range(s)]); d["all (c)"] = (any_ & S_).sum() / S_.sum()
    return d
E3 = pd.DataFrame([sit_react(m) for m in sm])
cols = ["ens (a)", "ens (b)", "ens (c)", "ens (c) SIT2", "all (a)", "all (b)", "all (c)"]
print("Cohousing neurons reactivated in the SIT, mean % over mice, n", E3.groupby("group").size().to_dict(), "(paper, ensemble: con 47.7, res 55.9, sus 24.4, F(2, 18) = 8.126, p = 0.0031, con-sus 0.038, res-sus 0.002; all cells: con 49.2, res 46.9, sus 28.2, p = 0.0427)")
table(E3, cols, 0, 100)
for um in UMS[1:]:
    print(f"\nWith {um} um per pixel:"); table(pd.DataFrame([sit_react(m, um) for m in sm]), cols, 0, 100)
print("\nPer mouse:"); print(E3.set_index(["group", "mouse"]).round(2).to_string())
print("\nWithout 1049, 1247 and 1255, whose alignment is doubtful:"); table(E3[~E3.mouse.isin(["1049", "1247", "1255"])], cols, 0, 100)
# %% claim:fig4a-similar-bout-number-cohousing
print("Bouts per cohousing recording")
a = report(Te, "bouts", "F(2, 60) = 0.094, p = 0.9101", digits=1)
show("all 72 recordings", csds.two_way(T, "bouts"), digits=1)
T["bouts_pm"] = [q.bouts / (R[(q.group, q.mouse, q.session)]["frames"] / 300) for _, q in T.iterrows()]
show("bouts per minute, all 72", csds.two_way(T, "bouts_pm"), digits=2)
# %% claim:fig4a-susceptible-fewer-sit-bouts
kept = S[~S.mouse.isin(["1144", "1188"])]
print("Bouts per SIT session, without 1144 and 1188, which the paper leaves out")
a = report(kept, "bouts", "F(2, 36) = 5.363, p = 0.0091 | Tukey: con-sus 0.0636, res-sus 0.0081; session 2 means con 19.8, res 19.6, sus 12.8", digits=1)
show("all 22 mice", csds.two_way(S, "bouts"), digits=1)
show("first 150 s of each session", csds.two_way(kept, "bouts_150"), digits=1)
show("first 150 s, all 22 mice", csds.two_way(S, "bouts_150"), digits=1)
show("bouts per minute of session", csds.two_way(kept, "per_min"), digits=2)
long_ = ~kept.mouse.isin(["3120", "1035", "1049", "1051"])
show("only mice with sessions of about 300 s", csds.two_way(kept[long_], "bouts"), digits=1)
print("  session 2 means, first 150 s:", kept[kept.session == "SIT2"].groupby("group").bouts_150.mean().round(1).to_dict(), "; per minute:", kept[kept.session == "SIT2"].groupby("group").per_min.mean().round(2).to_dict())
panels(kept, [("bouts", "SIT bouts, sessions as marked", 1, None), ("bouts_150", "SIT bouts, first 150 s", 1, None), ("secs", "Session length (s)", 1, None)], xs=["SIT1", "SIT2"])
# %% claim:fig4b-stressed-fewer-approaches
WIN = {"25 frames before the event": (-25, 0), "25 frames before the bout": (-29, -4), "2 s before the bout": (-14, -4), "1 s before the bout": (-9, -4)}
def shares(kind):
    out = []
    for (g, m, s), r in R.items():
        if s == "SIT" or T[(T.mouse == m) & (T.session == s)].ens.iloc[0] < 2:
            continue
        B, ev, _ = csds.bouts(csds.close_mask(r))
        dd = np.diff(np.r_[0, B.astype(int), 0]); end = dict(zip(np.flatnonzero(dd == 1), np.flatnonzero(dd == -1)))
        d = dict(group=g, mouse=m, session=s)
        for w, (a, b) in (WIN if kind == "approach" else {"15 frames after the event": (0, 15), "15 frames after the bout": (None, 15)}).items():
            for path, pn in ((False, "net"), (True, "path")):
                q = []
                for e in ev:
                    i = max(e + a, 0) if a is not None else end[e - 4] - 1
                    j = e + b if a is not None else min(i + 15, r["frames"] - 1)
                    q.append([csds.own_change(r, i, j, who, path) for who in ("subject", "neighbour")])
                q = np.array(q) * (1 if kind == "approach" else -1)
                sub = (q[:, 0] > q[:, 1]) & (q[:, 0] > 0)
                d[f"{w}, {pn} (a)"] = sub.mean(); d[f"{w}, {pn} (b)"] = frac(sub.sum(), (q > 0).any(1).sum())
        out.append(d)
    return pd.DataFrame(out)
def outcomes(D, block, sign):
    paper = csds.ref_block(ref, "Figure 4", block, DEF)
    pv = np.array([paper.get((m, s), np.nan) for m, s in zip(D.mouse, D.session)])
    for c in D.columns[3:]:
        a = csds.two_way(D, c); hit = sum(a["con-" + g] < .05 and sign * (a["ls"][g] - a["ls"]["con"]) > 0 for g in ("res", "sus"))
        v = "reproduced" if a["p"] < .05 and hit == 2 else "partially" if a["p"] < .05 and hit == 1 else "not"
        print(f"  {c:42s} con {a['ls']['con'] * 100:4.1f} res {a['ls']['res'] * 100:4.1f} sus {a['ls']['sus'] * 100:4.1f} | F = {a['F']:6.2f}, p = {a['p']:.2g} | con-res {a['con-res']:.4f}, con-sus {a['con-sus']:.4f} | {v:10s} | r with the paper's score {np.corrcoef(D[c], pv)[0, 1]:.2f}")
A4 = shares("approach")
print(f"Approaches initiated by the subject, % of bouts, {len(A4)} recordings (paper: con 78.4, res 26.3, sus 25.7; F(2, 60) = 66.43; both pairs p < 0.0001)")
print("(a) over all bouts, (b) over bouts with an identified initiator; net: along the line between the heads, path: summed frame by frame")
outcomes(A4, "Fig 4b Approach", -1)
print("\nMain reading, one value per mouse:"); v = "25 frames before the event, net (a)"
show("", csds.one_way(A4.groupby(["group", "mouse"])[v].mean().reset_index(), v), 100, 1)
panels(A4, [(v, "Approaches by the subject (%)", 100, dict(con=[84.6, 78.0, 72.6], res=[27.5, 22.1, 29.3], sus=[31.2, 20.7, 25.2]))])
# %% claim:fig4b-stressed-more-escapes
X4 = shares("escape")
print(f"Escapes initiated by the subject, % of bouts, {len(X4)} recordings (paper: con 11.1, res 25.4, sus 36.2; F(2, 60) = 10.97; con-res 0.0148, con-sus < 0.0001)")
outcomes(X4, "Fig 4b Escape", 1)
# %% claim:fig4c-stressed-less-spatial-information
print("Spatial information of the ensemble's neurons, bits/s, cohousing")
pt = "F(2, 60) = 8.517, p = 0.0006 | Tukey: con-res 0.0010, con-sus 0.0034"
a = report(Te, "si", pt, digits=4)
show("strict rule for the ensemble", csds.two_way(Ts, "si_strict"), digits=4)
show("csi.m as written, 40% or more", csds.two_way(Te, "si_code"), digits=4)
show("csi.m as written, strict rule (the paper's analysis)", csds.two_way(Ts, "si_code_strict"), digits=4)
mv = np.array([(R[(q.group, q.mouse, q.session)]["speed"] >= 5).mean() for _, q in Te.iterrows()]); Te["moving"] = mv
Te["si_spike"] = [np.nanmean((lambda e, r: csds.spatial_info(r)[e] / (r["NeuP"][e][:, r["speed"] >= 5].mean(1) * 5))(csds.ensemble(R[k]["NeuP"], csds.bouts(csds.close_mask(R[k]))[1]), R[k])) for k in zip(Te.group, Te.mouse, Te.session)]
print("  Share of frames above 5 cm/s by group:", (Te.groupby("group").moving.mean() * 100).round(1).to_dict(), f"; correlation with spatial information as csi.m computes it {Te.moving.corr(Te.si_code):.2f}, as the Methods define it {Te.moving.corr(Te.si):.2f}")
show("bits per spike", csds.two_way(Te, "si_spike"), digits=2)
rng = seed("fig4c-stressed-less-spatial-information"); nul = []
for _, q in Te.iterrows():
    r = R[(q.group, q.mouse, q.session)]; e = csds.ensemble(r["NeuP"], csds.bouts(csds.close_mask(r))[1])
    nul.append(np.mean([np.nanmean(csds.spatial_info(r, NeuP=np.roll(r["NeuP"][e], k, 1))) for k in rng.integers(300, r["frames"] - 300, 20)]))
Te["si_null"] = nul; Te["si_net"] = Te.si - Te.si_null
show("null, activity shifted in time (20 shifts)", csds.two_way(Te, "si_null"), digits=4)
show("spatial information minus the null", csds.two_way(Te, "si_net"), digits=4)
panels(Te, [("si", "As the Methods define it (bits/s)", 1, None), ("si_code", "As csi.m computes it (bits/s)", 1, dict(con=[.062, .056, .051], res=[.041, .035, .032], sus=[.042, .026, .041]))])
# %% claim:fig4c-sit-susceptible-more-spatial-information
print("Spatial information of each SIT session's ensemble, bits/s (paper: F(2, 34) = 4.655, p = 0.0163; res-sus 0.0263; session 1, 2: con 0.128, 0.124; res 0.101, 0.098; sus 0.136, 0.122)")
print("Session and mice whose ensemble has no neuron:", [(m, s) for m, s, e in zip(S.mouse, S.session, S.ens) if e == 0], "; one neuron:", [(m, s) for m, s, e in zip(S.mouse, S.session, S.ens) if e == 1])
k2 = S[~S.mouse.isin(["1144", "1188"])]
for t, lab in (("", "sessions as marked"), ("_end", "session 2 to the end of the recording"), ("_150", "first 150 s")):
    print(lab + ":")
    show("  (a) whole recording", csds.two_way(k2, "si_whole" + t), digits=4); show("  (b) frames of the session", csds.two_way(k2, "si_sess" + t), digits=4)
    show("  csi.m as written, strict rule", csds.two_way(k2, f"si_code{t}_strict"), digits=4)
print("all 22 mice, sessions as marked:"); show("  (a)", csds.two_way(S, "si_whole"), digits=4); show("  (b)", csds.two_way(S, "si_sess"), digits=4)
a = csds.two_way(k2, "si_whole"); print("Means by session, (a):", {g: a["mean"][i].round(4).tolist() for i, g in enumerate(G)}); a = csds.two_way(k2, "si_sess"); print("Means by session, (b):", {g: a["mean"][i].round(4).tolist() for i, g in enumerate(G)}, "n", a["n"].tolist())
print("Recording length, minutes:", {f"{k[0]} {k[1]}": round(r["dur_s"] / 60, 1) for k, r in sit.items() if r["dur_s"] < 900})
print("without the 4 mice with short recordings, (a) and (b):")
k3 = k2[~k2.mouse.isin(["3120", "1035", "1049", "1051"])]
show("  (a)", csds.two_way(k3, "si_whole"), digits=4); show("  (b)", csds.two_way(k3, "si_sess"), digits=4)
print(f"Total time {(time.time() - started) / 60:.1f} min")
E
sed -i 's/^# %% md/# %% md/' $TMPDIR/w/nb1.py
cat > $TMPDIR/w/head.py <<'E'
import re
s=open('nb1.py').read(); parts=re.split(r'(?m)^(?=# %% )',s)
keep=[p for p in parts if p.startswith('# %% setup')]
open('nb0.py','w').write(''.join(keep)+'ref = csds.reference()\nsit = {k: r for k, r in R.items() if k[2] == "SIT"}\n')
E
cd $TMPDIR/w; v/bin/python head.py; (OMP_NUM_THREADS=1 v/bin/python run1.py $E nb0.py nb2.py > o2.txt 2>&1 & OMP_NUM_THREADS=1 v/bin/python - > /dev/null 2>&1; wait); cat o2.txt
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent**

That hang was my mistake: a stray `python -` was waiting on stdin. The real script probably finished, so I'll check its output and the clock.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; ls -la o2.txt; cat o2.txt; ls entries/larosa-2025; grep -c match_mouse entries/larosa-2025/cellreg.py
```

```
Sun Dec 27 07:02:23 UTC 2026
-rw-r--r-- 1 runner runner 27673 Dec 27 06:02 o2.txt

>>>> setup
ZENODO:14647059: 232 files in 3 zips, 3.17 GB compressed
94 recordings read and reduced to 5 Hz in 0.0 min; every member's CRC-32 matched
[3.5s]

>>>> helpers
Recordings whose 40% ensemble has fewer than 2 neurons, left out of the ensemble measures as the paper's n implies:
group mouse session  n  bouts  ens
  con  1188    Def2 34     52    1
  con  1188    Def8 48     41    0
  sus  1049    Def8 47     44    0
Recordings kept per group and session:
session  Def2  Def5  Def8
group                    
con         6     8     7
res        10     8    10
sus         6     8     6
[... 384 more lines not kept]
```

**Agent**

The first 20 claim cells work. Next is the second half, with registration timed and a hard timeout.

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/larosa-2025
v/bin/python - <<'E'
import re
s=open('nb2.py').read(); p=re.split(r'(?m)^(?=# %% )',s)
open('nb2h.py','w').write(next(x for x in p if x.startswith('# %% helpers')))
E
nproc; time OMP_NUM_THREADS=1 timeout 900 v/bin/python run1.py $E nb0.py nb2h.py nb3.py > o3.txt 2>&1 < /dev/null; sed -n '/>>>> registration/,$p' o3.txt
```

**Agent calls Bash**

```bash
cat docs/protocol.md | sed -n '1,400p'; date -u
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4a30a99c-79c5-47b6-99cf-38ce7918e44d/tool-results/brnx4cabi.txt

Preview (first 2KB):
4

real	1m8.826s
user	3m49.521s
sys	0m1.938s
>>>> registration
26 mice with two or more recordings registered in 1.0 min; one recording only: ['3471']

Alignment per mouse: sessions, correlation of the cell maps, share of cells with a neighbour within 5 pixels against chance, and the model used
  con 1022 Def5 frame; Def8 0.39 (0.51 / 0.22) | [('spatial correlation', 0.89), None]
  con 1144 Def2 0.37 (0.49 / 0.14); Def5 frame; Def8 0.31 (0.44 / 0.14); SIT 0.27 (0.40 / 0.12) | [('spatial correlation', 0.9), ('spatial correlation', 0.9)]
  con 1179 Def2 0.18 (0.36 / 0.15); Def5 frame; Def8 0.25 (0.32 / 0.16); SIT 0.18 (0.30 / 0.16) | [('spatial correlation', 0.95), ('spatial correlation', 0.9)]
  con 1182 Def2 0.30 (0.58 / 0.31); Def5 frame; Def8 0.31 (0.63 / 0.34); SIT 0.28 (0.54 / 0.31) | [('spatial correlation', 0.9), ('spatial correlation', 0.91)]
  con 1183 Def2 0.16 (0.49 / 0.32); Def5 0.16 (0.34 / 0.24); Def8 frame; SIT 0.22 (0.39 / 0.22) | [('spatial correlation', 0.9), ('spatial correlation', 0.9)]
  con 1186 Def2 0.29 (0.41 / 0.21); Def5 frame; Def8 0.33 (0.53 / 0.25); SIT 0.18 (0.36 / 0.17) | [('spatial correlation', 0.9), ('spatial correlation', 0.9)]
  con 1188 Def2 0.25 (0.29 / 0.07); Def5 frame; Def8 0.26 (0.23 / 0.07); SIT 0.24 (0.25 / 0.12) | [('spatial correlation', 0.94), ('spatial correlation', 0.93)]
[... 7 more lines not kept]
```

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
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '400,900p' docs/protocol.md
```

```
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
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/>>>> registration/,/>>>> claim:fig3e/p' $TMPDIR/w/o3.txt | cut -c1-330 | tail -n +14
```

```
res 1235 Def2 0.27 (0.38 / 0.16); Def5 frame; Def8 0.25 (0.36 / 0.17); SIT 0.17 (0.32 / 0.18) | [('spatial correlation', 0.89), ('spatial correlation', 0.87)]
  res 1239 Def2 0.17 (0.16 / 0.04); Def5 frame; Def8 0.18 (0.34 / 0.19); SIT 0.15 (0.17 / 0.06) | [('spatial correlation', 0.89), ('spatial correlation', 0.88)]
  res 1242 Def2 0.25 (0.40 / 0.19); Def5 0.25 (0.70 / 0.23); Def8 frame; SIT 0.28 (0.44 / 0.17) | [('spatial correlation', 0.93), ('spatial correlation', 0.92)]
  res 1247 Def2 0.17 (0.12 / 0.09); Def8 0.26 (0.21 / 0.08); SIT frame | [('centroid distance', 0.77), ('spatial correlation', 0.94)]
  res 1248 Def2 0.14 (0.28 / 0.16); Def8 frame; SIT 0.18 (0.28 / 0.14) | [('spatial correlation', 0.91), ('spatial correlation', 0.88)]
  res 1251 Def2 0.25 (0.42 / 0.15); Def5 0.26 (0.53 / 0.23); Def8 frame; SIT 0.29 (0.45 / 0.20) | [('spatial correlation', 0.91), ('spatial correlation', 0.89)]
  res 1254 Def2 0.33 (0.49 / 0.24); Def5 frame; Def8 0.29 (0.49 / 0.26); SIT 0.26 (0.46 / 0.23) | [('spatial correlation', 0.9), ('spatial correlation', 0.9)]
  res 1256 Def2 0.21 (0.37 / 0.22); Def5 0.32 (0.53 / 0.22); Def8 frame; SIT 0.31 (0.44 / 0.21) | [('spatial correlation', 0.89), ('spatial correlation', 0.89)]
  res 3472 Def2 0.41 (0.46 / 0.11); Def5 frame; Def8 0.48 (0.63 / 0.11) | [('spatial correlation', 0.88), None]
  sus 1035 Def5 0.28 (0.45 / 0.15); Def8 frame; SIT 0.20 (0.35 / 0.12) | [('spatial correlation', 0.87), ('spatial correlation', 0.87)]
  sus 1049 Def5 0.13 (0.08 / 0.05); Def8 frame; SIT 0.17 (0.16 / 0.06) | [('spatial correlation', 0.78), ('spatial correlation', 0.78)]
  sus 1051 Def2 0.32 (0.48 / 0.09); Def5 0.43 (0.48 / 0.10); Def8 frame; SIT 0.31 (0.44 / 0.07) | [('spatial correlation', 0.89), ('spatial correlation', 0.88)]
  sus 1250 Def2 0.36 (0.51 / 0.11); Def5 frame; Def8 0.26 (0.53 / 0.20); SIT 0.31 (0.34 / 0.10) | [('spatial correlation', 0.92), ('spatial correlation', 0.91)]
  sus 1253 Def2 frame; Def5 0.19 (0.62 / 0.36) | [('spatial co
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/>>>> claim:fig3e/,$p' $TMPDIR/w/o3.txt | cut -c1-330
```

```
>>>> claim:fig3e-susceptible-less-ensemble-reactivation
Cohousing neurons reactivated in the SIT, mean % over mice, n {'con': 7, 'res': 9, 'sus': 6} (paper, ensemble: con 47.7, res 55.9, sus 24.4, F(2, 18) = 8.126, p = 0.0031, con-sus 0.038, res-sus 0.002; all cells: con 49.2, res 46.9, sus 28.2, p = 0.0427)
  ens (a)            con  36.2  res  40.9  sus  39.0 | all in 0 to 100%: True  | ANOVA p = 0.809; Tukey con-res 0.7926, con-sus 0.9335, res-sus 0.9658
  ens (b)            con  33.7  res  46.7  sus  47.0 | all in 0 to 100%: True  | ANOVA p = 0.198; Tukey con-res 0.2346, con-sus 0.2833, res-sus 0.9992
  ens (c)            con  62.4  res  60.7  sus  53.9 | all in 0 to 100%: True  | ANOVA p = 0.705; Tukey con-res 0.9821, con-sus 0.7066, res-sus 0.7818
  ens (c) SIT2       con  64.8  res  64.0  sus  54.2 | all in 0 to 100%: True  | ANOVA p = 0.560; Tukey con-res 0.9964, con-sus 0.6120, res-sus 0.6056
  all (a)            con  34.5  res  36.2  sus  30.6 | all in 0 to 100%: True  | ANOVA p = 0.690; Tukey con-res 0.9573, con-sus 0.8399, res-sus 0.6676
  all (b)            con  40.3  res  42.3  sus  34.7 | all in 0 to 100%: True  | ANOVA p = 0.555; Tukey con-res 0.9488, con-sus 0.7354, res-sus 0.5313
  all (c)            con  54.3  res  60.5  sus  49.3 | all in 0 to 100%: True  | ANOVA p = 0.256; Tukey con-res 0.6027, con-sus 0.7558, res-sus 0.2355

With 0.6 um per pixel:
  ens (a)            con  37.8  res  41.7  sus  40.3 | all in 0 to 100%: True  | ANOVA p = 0.859; Tukey con-res 0.8475, con-sus 0.9442, res-sus 0.9813
  ens (b)            con  35.0  res  47.5  sus  48.1 | all in 0 to 100%: True  | ANOVA p = 0.203; Tukey con-res 0.2474, con-sus 0.2781, res-sus 0.9961
  ens (c)            con  63.4  res  61.2  sus  55.1 | all in 0 to 100%: True  | ANOVA p = 0.724; Tukey con-res 0.9703, con-sus 0.7156, res-sus 0.8183
  ens (c) SIT2       con  66.7  res  64.7  sus  54.8 | all in 0 to 100%: True  | ANOVA p = 0.502; Tukey con-res 0.9776, con-sus 0.5274, res-sus 0.5864
  all
[... 129 more lines not kept]
```

**Agent**

Most of the second half works. There's one ordering bug (`Ts` is defined too late), so I'll fix it and run just the two spatial information cells.

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/larosa-2025
v/bin/python - <<'E'
import re
s=open('nb2.py').read()
s=s.replace('Ts = T[T.ens_strict >= 2]\n','',1).replace('Te = T[T.ens >= 2].copy()\n','Te = T[T.ens >= 2].copy()\nTs = T[T.ens_strict >= 2]                   # the same with the ensemble of ensemble.m\n',1)
s=s.replace('print("Seeds +1000 to +4000, recordings that pass:", [sum(','print("Seeds +1000 to +4000, recordings that pass:", [int(sum(').replace("for g in [seed(name, k * 1000) for k in range(1, 5)]])","for g in [seed(name, k * 1000) for k in range(1, 5)]])").replace('for _, q in Te.iterrows())\n      for g','for _, q in Te.iterrows()))\n      for g')
open('nb2.py','w').write(s)
p=re.split(r'(?m)^(?=# %% )',s); open('nb2h.py','w').write(next(x for x in p if x.startswith('# %% helpers')))
t=open('nb3.py').read(); p=re.split(r'(?m)^(?=# %% )',t); open('nb3c.py','w').write(''.join(x for x in p if 'fig4c' in x[:20]))
E
OMP_NUM_THREADS=1 timeout 300 v/bin/python run1.py $E nb0.py nb2h.py nb3c.py < /dev/null 2>&1 | sed -n '/>>>> claim/,$p' | cut -c1-300
v/bin/python - <<'E'
import re
for f in('nb2.py',):
    s=open(f).read(); i=s.index('Seeds +1000'); print(s[i-10:i+330])
E
date -u
```

```
>>>> claim:fig4c-stressed-less-spatial-information
Spatial information of the ensemble's neurons, bits/s, cohousing
  group means by session (n):
    con Def2 0.1330 (6)  Def5 0.1505 (8)  Def8 0.1838 (7)
    res Def2 0.1893 (10)  Def5 0.2033 (8)  Def8 0.2252 (10)
    sus Def2 0.1678 (6)  Def5 0.1726 (8)  Def8 0.1632 (6)
  two-way ANOVA, effect of group                             con 0.1558 res 0.2059 sus 0.1679 | F(2, 60) = 2.349, p = 0.1042 | Tukey: con-res 0.1114, con-sus 0.8920, res-sus 0.2877
  paper                                                      F(2, 60) = 8.517, p = 0.0006 | Tukey: con-res 0.0010, con-sus 0.0034
  one value per mouse, one-way ANOVA (n 9, 10, 8)            con 0.1759 res 0.2119 sus 0.1718 | F = 0.698, p = 0.5076 | Tukey: con-res 0.6038, con-sus 0.9938, res-sus 0.5560
  strict rule for the ensemble                               con 0.1590 res 0.2062 sus 0.1682 | F(2, 60) = 2.023, p = 0.1412 | Tukey: con-res 0.1587, con-sus 0.9394, res-sus 0.3106
  csi.m as written, 40% or more                              con 0.0553 res 0.0351 sus 0.0331 | F(2, 60) = 8.595, p = 0.0005 | Tukey: con-res 0.0019, con-sus 0.0016, res-sus 0.9318
  csi.m as written, strict rule (the paper's analysis)       con 0.0561 res 0.0352 sus 0.0328 | F(2, 60) = 9.293, p = 0.0003 | Tukey: con-res 0.0013, con-sus 0.0009, res-sus 0.9075
  Share of frames above 5 cm/s by group: {'con': 31.4, 'res': 18.9, 'sus': 18.0} ; correlation with spatial information as csi.m computes it 0.82, as the Methods define it -0.63
  bits per spike                                             con 3.19 res 3.46 sus 3.11 | F(2, 60) = 1.312, p = 0.2769 | Tukey: con-res 0.4694, con-sus 0.9453, res-sus 0.2965
  null, activity shifted in time (20 shifts)                 con 0.1584 res 0.2198 sus 0.1810 | F(2, 60) = 3.627, p = 0.0326 | Tukey: con-res 0.0288, con-sus 0.6454, res-sus 0.2393
  spatial information minus the null                         con -0.0026 res -0.0138 sus -0.0131 | F(2, 60) = 1.355,
[... 34 more lines not kept]
```

**Agent**

All the analysis now runs. Next I'll check the entry and attempt file formats, then assemble the notebook.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml; ls entries/fouke-2025; head -c 6500 attempts/fouke-2025-01.yaml; echo; echo ----; grep -n -A14 '^findings' attempts/fouke-2025-01.yaml; grep -n -A12 'inputs:\|provenance:' attempts/fouke-2025-01.yaml | head -60; head -40 entries/fouke-2025/README.md; cat papers/datasets/larosa-2025.yaml
```

**Agent calls Bash**

```bash
cat tools/entry.py | sed -n '1,420p'; ls tools schema* 2>/dev/null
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
[... 462 more lines not kept]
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
[... 222 more lines not kept]
```

**Agent**

The formats are clear. I'll make the finding cells self-contained, add two missing nulls (SIT spatial information and ensemble chance level), and rerun only those.

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/larosa-2025
cat > fix.py <<'P'
import re
s=open('nb1.py').read(); p=re.split(r'(?m)^(?=# %% )',s)
p=[x for x in p if x and not x.startswith('# %% finding')]
p.append('''# %% finding-sit-duplicated
import csds
f = csds.list_files()
for kind in ("data", "seg"):
    s = f[(f.kind == kind) & f.session.isin(["SI1", "SI2"])].pivot(index="mouse", columns="session", values="crc")
    print(f"{kind} files: {len(s)} mice with SI1 and SI2; identical files (CRC-32): {int((s.SI1 == s.SI2).sum())}")
g = csds.read_seg(f, "1144", "SI2")
print("The SI2 _seg file of mouse 1144 holds both sessions:", {k: int(g[k]) for k in ("startS1", "endS1", "startS2", "endS2new", "endS2")}, "; its session label:", g["session"])
''')
p.append('''# %% finding-sit-sessions
import pandas as pd
import csds
f = csds.list_files()
rows = []
for m in sorted(f[f.session == "SI1"].mouse.unique()):
    g = csds.read_seg(f, m, "SI1")
    rows.append(dict(group=f[f.mouse == m].group.iloc[0], mouse=m, session1_s=(g["endS1"] - g["startS1"] + 1) / 5,
                     session2_s=(g["endS2new"] - g["startS2"] + 1) / 5, session2_full_s=(g["endS2"] - g["startS2"] + 1) / 5,
                     recording_s=g["CaImgRawtime"] / 1000, video_hz=g["BehavRawFN"] / g["BehavRawtime"] * 1000))
sess = pd.DataFrame(rows)
print("Paper: two sessions of 150 s. In the files (startS1 to endS1, startS2 to endS2new, startS2 to endS2; frames of 0.2 s):")
print(sess.sort_values(["group", "mouse"]).round(1).to_string(index=False))
print("Mice with sessions under 200 s:", sess[sess.session1_s < 200].groupby("group").mouse.apply(list).to_dict())
''')
p.append('''# %% finding-data-missing
import csds
f = csds.list_files()
print("Files of resilient mouse 3472:", sorted(f[f.mouse == "3472"].session.unique()))
print("SIT recordings per group:", f[f.session == "SI1"].drop_duplicates("mouse").group.value_counts().to_dict(), "(paper, Figure 1D: con 7, res 10, sus 6)")
print("Every kind of file in the record:", f.groupby(["session", "kind"]).size().unstack().to_string(), sep="\\n")
print("Mice in the record:", f.mouse.nunique(), "(the paper adds a second cohort of 38, a third of 23, one of 23 and one of 17)")
''')
p.append('''# %% finding-clock
import numpy as np
import csds
f = csds.list_files()
ts = csds.read_tables(f, "1247", "Def2")[1]
g = csds.read_seg(f, "1247", "Def2")
for cam, q in ts.groupby("camNum"):
    dt = np.diff(q.sysClock.values)
    what = "behavior video" if cam == g["BehavChannel"] else "imaging"
    print(f"mouse 1247 Def2, camera {cam:.0f} ({what}): {len(q)} frames, median interval {np.median(dt):.0f} ms, longest {dt.max():.0f} ms, "
          f"backward steps {int((dt < 0).sum())}, smallest interval {dt.min():.0f} ms")
''')
p.append('''# %% finding-clock
g = info[(info.empty_bins > 0) | (info.clock_back > 0)][["group", "mouse", "session", "empty_bins", "clock_back"]]
print("Recordings with 200 ms bins that hold no video frame, or a clock that runs backwards:"); print(g.to_string(index=False))
c = info[info.session != "SIT"]; s = info[info.session == "SIT"]
print(f"Video rate in cohousing: {c.video_hz.min():.1f} to {c.video_hz.max():.1f} Hz; SIT recordings under 25 Hz:", s[s.video_hz < 25].set_index("mouse").video_hz.round(1).to_dict())
''')
p.append('''# %% finding-undocumented
import io
import requests
import scipy.io
import csds
f = csds.list_files()
meta = requests.get(f"https://zenodo.org/api/records/{csds.RECORD}", timeout=60).json()
print("Files:", [x["key"] for x in meta["files"]]); print("Description on Zenodo:", meta["metadata"]["description"])
row = f[(f.mouse == "1035") & (f.session == "SI1") & (f.kind == "data")].iloc[0]
b = csds.read_member(row)
print("\\nVariables as scipy sees them (`coordinates` and `timestamp` are MATLAB table objects):", scipy.io.whosmat(io.BytesIO(b)))
n = scipy.io.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False, variable_names=["neuron"])["neuron"]
print("Fields of `neuron`:", n._fieldnames, "; footprints A:", n.A.shape, "(pixels x cells), the image's height and width not given")
co = csds.read_tables(f, "1035", "SI1")[0]
print("Columns of `coordinates`, SIT:", list(co.columns)); print("Columns, cohousing:", list(csds.read_tables(f, "1255", "Def5")[0].columns))
print("Fields of the _seg file:", list(csds.read_seg(f, "1035", "SI1")))
other = csds.read_tables(f, "1049", "SI1")[0]
print(f"\\nEnclosure position (xbox, ybox): mouse 1035 {co.xbox.mean():.1f}, {co.ybox.mean():.1f}; mouse 1049 {other.xbox.mean():.1f}, {other.ybox.mean():.1f}")
at = lambda x, y, w, h: (((co.xn - x).abs() < w) & ((co.yn - y).abs() < h)).mean() * 100
print(f"Mouse 1035, share of frames with the head inside a 10 x 5 cm enclosure at its stated place {at(co.xbox.mean(), co.ybox.mean(), 2.5, 5):.2f}%, at that of the other recordings {at(30, 44, 5, 2.5):.2f}%")
''')
# move the comparison cell (4th sanity) after nothing: keep order
s=''.join(x if x.endswith('\n') else x+'\n' for x in p)
s=s.replace('# %% sanity\n# The same measures','# %% sanity\nsit = {k: r for k, r in R.items() if k[2] == "SIT"}\n# The same measures') if 'sit = {k' not in s else s
open('nb1.py','w').write(s)
t=open('nb3.py').read()
t=t.replace('''print("\\nPer mouse, (i), %:"); print(D3''','''print("\\nChance, the sessions moved apart by 30 pixels, (i):"); table(pd.DataFrame([reactivation(m, chance=True) for m in coh]), ["ens i " + x for x in R4 + ["any other"]], 45, 77)
print("\\nPer mouse, (i), %:"); print(D3''')
t=t.replace('''a = csds.two_way(k2, "si_whole"); print("Means''','''rng = seed("fig4c-sit-susceptible-more-spatial-information"); nul = []
for _, q in k2.iterrows():
    r = R[(q.group, q.mouse, "SIT")]; e = csds.ensemble(r["NeuP"], csds.bouts(csds.sit_mask(r, q.session, trim=True))[1])
    nul.append(np.mean([np.nanmean(csds.spatial_info(r, NeuP=np.roll(r["NeuP"][e], k, 1))) for k in rng.integers(300, r["frames"] - 300, 20)]))
k2 = k2.assign(si_null=nul); k2["si_net"] = k2.si_whole - k2.si_null
print("activity shifted in time (20 shifts), reading (a):"); show("  null", csds.two_way(k2, "si_null"), digits=4); show("  spatial information minus the null", csds.two_way(k2, "si_net"), digits=4)
a = csds.two_way(k2, "si_whole"); print("Means''')
open('nb3.py','w').write(t)
p=re.split(r'(?m)^(?=# %% )',t); open('nb3c.py','w').write(''.join(x for x in p if 'fig4c-sit' in x[:20]))
open('nb3r.py','w').write(''.join(x for x in p if x.startswith(('# %% registration','# %% claim:fig3d'))))
P
v/bin/python fix.py; grep -c 'sit = {' nb1.py
(OMP_NUM_THREADS=1 timeout 400 v/bin/python run1.py $E nb1.py </dev/null > o1.txt 2>&1) & (OMP_NUM_THREADS=1 timeout 400 v/bin/python run1.py $E nb0.py nb2h.py nb3c.py nb3r.py </dev/null > o4.txt 2>&1) & wait
sed -n '/>>>> finding/,$p' o1.txt | cut -c1-900; grep -n -A7 'activity shifted' o4.txt | cut -c1-220; grep -A7 'Chance.*(i)' o4.txt | cut -c1-200; tail -3 o4.txt
```

```
1
>>>> finding-sit-duplicated
data files: 22 mice with SI1 and SI2; identical files (CRC-32): 22
seg files: 22 mice with SI1 and SI2; identical files (CRC-32): 22
The SI2 _seg file of mouse 1144 holds both sessions: {'startS1': 1, 'endS1': 1529, 'startS2': 1538, 'endS2new': 3068, 'endS2': 6037} ; its session label: SI
[2.8s]

>>>> finding-sit-sessions
Paper: two sessions of 150 s. In the files (startS1 to endS1, startS2 to endS2new, startS2 to endS2; frames of 0.2 s):
group mouse  session1_s  session2_s  session2_full_s  recording_s  video_hz
  con  1144       305.8       306.2            900.0       1209.5      29.9
  con  1179       302.0       302.0            902.0       1206.7      29.9
  con  1182       371.2       371.2            845.4       1218.7      29.9
  con  1183       302.0       302.0            902.0       1209.3      29.9
  con  1186       309.2       309.6            900.4       1212.4      29.9
  con  1188       322.8       322.6            899.8       1228.7      29.9
  con  3120       190.0       160.0            153.8        388.8      30.0
  res  1219       301.6       305.2            803.0       1117.4      29.5
  res  1235       305.0       305.0            903.4       1226.4      16.0
  res  1239       303.4       310.2            873.2       1194.5      16.0
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > outcomes.py <<'P'
O={}
def o(i,out,short,assumed=False,by=None): O[i]=dict(out=out,short=short,assumed=assumed,by=by)
o('figs1b-susceptible-less-interaction','partially_reproduced','Control and resilient mice stay longer than susceptible mice near the CD1 in the SIT',True)
o('figs1c-susceptible-more-corner','partially_reproduced','Susceptible mice spend more time in the corners in the SIT',True)
o('figs1d-similar-defeat-experience','blocked','Resilient and susceptible mice had similar defeats',by='data_missing')
o('fig1c-resilient-smaller-distance','reproduced','Resilient mice keep closer to the neighbor than controls in cohousing')
o('fig1c-resilient-smaller-angle','reproduced','Resilient mice keep a smaller head angle than controls in cohousing')
o('fig1d-sit-resilient-closer','reproduced','Resilient mice are closer to the target than susceptible mice in the SIT')
o('fig1d-sit-stressed-angle-drops','reproduced','Both stressed groups, not controls, turn more to the target when the CD1 is there')
o('fig1d-sit-session2-group-effects','reproduced','SIT session 2: susceptible mice farther than resilient, smaller angle than controls')
o('fig2a-stressed-more-close-time','reproduced','Both stressed groups spend more time within 10 cm')
o('figs2a-resilient-less-far-time','reproduced','Resilient mice spend less time beyond 25 cm')
o('fig2a-susceptible-more-facing','reproduced','Susceptible mice face the neighbor longer than controls')
o('fig2a-susceptible-facing-increases','reproduced','Facing increases from defeat 2 to 8 in susceptible mice')
o('figs2b-no-compass-difference','reproduced','No group difference in compass direction')
o('figs2c-stressed-move-less','reproduced','Both stressed groups move less than controls')
o('figs2d-resilient-higher-spike-rate','reproduced','Higher inferred spike rate in resilient than in control mice')
o('ensemble-csi-above-shuffle','reproduced','CSI of the ensemble above 95% of shuffles',True)
o('ensemble-csi-other-vectors','reproduced','CSI lower for running speed and head direction',True)
o('fig2d-ensemble40-close-over-far','reproduced','The 40% ensemble fires more at close than at far encounters')
o('fig2d-ensemble10-no-distance-effect','not_reproduced','The 10% ensemble fires alike at close and far encounters',True)
o('fig3a-close-over-far-except-susceptible-def2','reproduced','Close above far in every group and session but susceptible mice after defeat 2')
o('fig3b-resilient-higher-csi','reproduced','CSI higher in resilient than in susceptible and control mice')
o('fig3c-resilient-larger-ensemble','not_reproduced','Larger social ensemble in resilient than in control mice')
o('fig3d-half-of-neurons-reactivate','not_reproduced','About half of all neurons are active again across cohousing sessions',True)
o('fig3d-ensemble-reactivation-comparable','reproduced','50 to 70% of ensemble neurons are active again, alike across groups',True)
o('fig3e-susceptible-less-ensemble-reactivation','not_reproduced','Fewer ensemble neurons reactivated in the SIT in susceptible mice',True)
o('fig4a-similar-bout-number-cohousing','reproduced','Similar number of social bouts in cohousing')
o('fig4a-susceptible-fewer-sit-bouts','reproduced','Fewer social bouts in the SIT in susceptible mice')
o('fig4b-stressed-fewer-approaches','reproduced','Both stressed groups initiate fewer approaches',True)
o('fig4b-stressed-more-escapes','blocked','Both stressed groups escape more often',by='methods_underspecified')
o('fig4c-stressed-less-spatial-information','not_reproduced','Less spatial information in the ensembles of both stressed groups')
o('fig4c-sit-susceptible-more-spatial-information','reproduced','More spatial information in susceptible than in resilient mice in the SIT',True)
for i,s in (('figs3-avoidance-second-cohort','Avoidance in a second cohort'),('figs4-avoidance-specific-to-cd1','Avoidance is specific to the CD1 strain'),('fig5b-controls-explore-familiar-less','Controls explore a less novel mouse less'),('fig5b-short-term-social-memory','Short-term social memory impaired by stress'),('fig5b-social-novelty-preference','Social novelty preference impaired by stress'),('fig5b-long-term-social-memory','Long-term social memory impaired by stress'),('fig5d-novelty-preference-predicts-interaction','Novelty preference before stress predicts interaction')):
    o(i,'blocked',s,by='data_missing')
def label(v):
    t=v['out'].replace('_',' ').capitalize()
    if v['by']: t+=': '+v['by'].replace('_',' ')
    if v['assumed']: t+=' (rests on an assumption)'
    return t
P
cat > build.py <<'P'
import re,sys,yaml,nbformat as nf
from outcomes import O,label
E=sys.argv[1]; C={c['id']:c for c in yaml.safe_load(open(E+'/../../claims/larosa-2025.yaml'))['claims']}
assert set(C)==set(O), set(C)^set(O)
order=list(C)
MD={}; RES={}
exec(open('text.py').read())
cells=[]
md=lambda s: cells.append(nf.v4.new_markdown_cell(s.strip()))
def code(src,tags=()):
    c=nf.v4.new_code_cell(src.strip('\n')); 
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
md(HEADER+'\n\n| Claim | Tested |\n|---|---|\n'+'\n'.join(f"| `{i}`: {O[i]['short']} | {'blocked, '+O[i]['by'].replace('_',' ') if O[i]['out']=='blocked' else 'yes'} |" for i in order))
n={}
for f in ('nb1.py','nb2.py','nb3.py'):
    for part in re.split(r'(?m)^# %% ',open(f).read())[1:]:
        name,src=part.split('\n',1); name=name.strip(); n[name]=n.get(name,0)+1; k=name if n[name]==1 else f'{name}#{n[name]}'
        if name.startswith('claim:'):
            i=name[6:]; c=C[i]
            md(f"## {O[i]['short']}\n\n`{i}` ({c['source']})\n\n> {' '.join(c['quote'].split())}\n\n{MD.get(k,'')}")
        elif k in MD: md(MD[k])
        code(src,[name] if name.startswith(('claim:','sanity','finding')) else [])
        if name.startswith('claim:'): md('**Result: '+RES[name[6:]])
        elif k in RES: md(RES[k])
        for a in AFTER.get(k,[]): md(a)
md('## Summary\n\n| Claim | Outcome |\n|---|---|\n'+'\n'.join(f"| `{i}`: {O[i]['short']} | {label(O[i])} |" for i in order)+'\n\n'+SUMMARY)
nb=nf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}})
for j,c in enumerate(nb.cells): c['id']=f'c{j:03d}'
nf.validate(nb); nf.write(nb,E+'/reproduce_larosa_2025.ipynb')
t=''.join(c.source for c in cells if c.cell_type=='markdown')
print(len(cells),'cells; em dash',t.count('\u2014')-sum(' '.join(C[i]['quote'].split()).count('\u2014') for i in order if O[i]['out']!='blocked'),'rather',len(re.findall(r'\brather\b',t)))
from collections import Counter; print(Counter(v['out'] for v in O.values()))
P
cat > text.py <<'P'
HEADER='''# Reproducing Larosa et al. (2025) from ZENODO:14647059

**Paper.** Larosa et al. (2025), "Diminished Social Memory and Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility", Biol Psychiatry Glob Open Sci, [doi:10.1016/j.bpsgos.2025.100455](https://doi.org/10.1016/j.bpsgos.2025.100455). The claims, their expected values and their criteria are in `claims/larosa-2025.yaml`, written from the version of record in PubMed Central (PMC11925529) and its supplement.

**Dataset.** [ZENODO:14647059](https://doi.org/10.5281/zenodo.14647059), "Raw miniscope and behavioral data for the publication". It is the only version of the record and the one the paper names. It holds three zip files, read here in place with range requests; every file inside is checked against the CRC-32 in its zip. The MD5 sums of the zips on Zenodo are control `147cffdbf4980e33bb487cf10bac7702`, susceptible `e8e3c66c466fd95a5595f6f13bd78eb2`, resilient `f79c939e8d8cf6246240e5e1c97e27a4`.

**What it holds.** Tracking, calcium activity (CNMF-E) and frame clocks of the imaging cohort during cohousing after defeats 2, 5 and 8 and during the social interaction test (SIT): Figures 1 to 4 and S2, and the tracking behind Figure S1B and S1C.

**Terms.** Groups are control (con), resilient (res) and susceptible (sus). D10 is a head distance under 10 cm, A50 a head angle under 50 degrees. A social bout is at least 5 frames (1 s) of both. The social ensemble is the neurons active in at least 40% of bouts. CSI is the cosine between the ensemble's mean activity and the interaction frames.

**How the tests are read.** The paper's two-way ANOVA counts every recording as independent, though most mice give three. Each claim is judged on that test, as its criterion says, and the same comparison with one value per mouse is printed below it. "Header A" to "Header F" are the shared-method paragraphs of the claims file; "the code" is github.com/tpwonglab/social-ensemble-analysis at commit f428913. `mmc2` is the paper's supplementary table of per-recording values, read only to compare the measures one by one; it decides no outcome.'''
AFTER={}
MD['setup']='''## Loading

Each recording is reduced as it is read to 5 Hz positions, angles and inferred spikes, as `binning.m` does (header A and B). A 200 ms bin that holds no video frame is interpolated; the code leaves it at position 0, 0, which is kept as a variant.'''
MD['sanity']='''## Data check

What was loaded, against the paper's counts. The Methods give the miniscope and the video at 30 Hz and the analysis at 5 Hz.'''
RES['sanity']='''The recordings per group and session are the paper's, but for one resilient mouse in the SIT (9 of 10). Imaging runs at 29.4 to 30.0 Hz and the deconvolved activity at a third of that. The cohousing video runs at 29.5 to 30.0 Hz; four SIT videos run at 16 or 20 Hz. The analysis works on the shared clock, so a different video rate changes nothing but the number of frames averaged per bin. Every CNMF-E cell is used, and none is silent. In one recording (1049 Def8) the mouse stays within a strip of about 11 cm.'''
MD['sanity#2']='''Units, duplicates and the clock. The files give no unit, so the span of the tracked nose is compared with the 44 cm field of the SIT. The two streams are compared through the relation of activity to running.'''
RES['sanity#2']='''The nose spans 44.0 to 50.6 by 41.5 to 47.1 in the SIT, so the coordinates are consistent with centimeters. No recording appears twice, apart from the SI1 and SI2 files (below). Population activity follows running speed with a peak at +1.4 s and is flat ten seconds away on either side, which is consistent with one clock and the slow rise of the calcium signal. The relation is seen in 81 of 94 single recordings; in the 13 listed it could not be established, and their clocks are taken as given.'''
MD['sanity#3']='''The measures against the paper's own value for each recording (`mmc2`). Where the ensemble enters, the code's strict rule is used here, since the paper's values come from the code. Later sections use the Methods' rule.'''
RES['sanity#3']='''The recordings and the measures are the paper's. Nearly every value of behavior, spike rate, bouts, ensemble size and CSI is within 2%. The four differences in path length are recordings with dropped video frames, and the code's placing of those frames at 0, 0 gives the paper's values. The control values of the SIT head distance do not fit their mouse IDs in `mmc2`: they are the dataset's values in the same order, one row off the IDs. Spatial information agrees in 51 of 69 cohousing recordings and in all 40 SIT values.'''
MD['finding-sit-duplicated']='''## Problems in the dataset

Each cell below shows one problem and loads what it needs.

**The SIT files are deposited twice.** SI1 and SI2 name the two sessions of the SIT, but both files hold the whole test.'''
MD['finding-sit-sessions']='''**The SIT sessions are not 150 s and differ between mice.** The Methods give two sessions of 150 s.'''
RES['finding-sit-sessions']='''Most mice have two sessions of about 300 s. Three of six susceptible mice, one of seven controls and no resilient mouse have sessions of about 160 to 190 s. Any count over a session therefore differs between groups for this reason alone.'''
MD['finding-data-missing']='''**Data the paper describes that are not in the record.**'''
RES['finding-data-missing']='''The record has no SIT of resilient mouse 3472, no attack or weight data, no TopScan zone times, no second cohort (Figure S3), no C57BL/6 target test (Figure S4) and no social memory or novelty tests (Figure 5). It has no CellReg output and no approach or escape scores either.'''
MD['finding-clock']='''**Frames missing from the clock.**'''
RES['finding-clock#2']='''In 1247 Def2 the video clock jumps 8.6 s ahead and 8.5 s back, so that 42 bins hold no frame. Five other cohousing recordings and one SIT have 1 to 8 such bins. Four SIT videos run at 16 or 20 Hz, where the others run at 30.'''
MD['finding-undocumented']='''**No description of the files.** The record has a one-line description and no list of variables.'''
RES['finding-undocumented']='''Nothing says what the columns or the session fields mean, in which unit the positions are, how large a pixel of the footprints is, or how the footprints were unrolled. The tables are MATLAB table objects, which scipy cannot read. In one SIT (1035) the enclosure is at another wall than in the rest; the mouse is never inside the stated place, so the position is consistent with the tracking, but the files do not mention the change.'''
MD['helpers']='''## Measures

One row per recording, with every variant the claims need. Recordings whose 40% ensemble has fewer than two neurons are left out of the ensemble measures: the paper's n (69 of 72) implies three such exclusions, and these are the three.'''
RES['helpers']='''The rule leaves the paper's 69 recordings with the paper's n in every cell (con 6, 8, 7; res 10, 8, 10; sus 6, 8, 6).'''
T='claim:'
MD[T+'figs1b-susceptible-less-interaction']='''Zone times are computed from the head position (**assumption**, as the criterion says: TopScan made the original estimate). The field's walls are not in the files, so a 44 cm square is centered on the range of the nose. The criterion's 150 s sessions are taken as the first 150 s of each session, since the recorded ones are longer.'''
RES['figs1b-susceptible-less-interaction']='''partially reproduced, on an assumption.** The groups differ in the interaction ratio (con 1.99, res 1.79, sus 1.01; Kruskal-Wallis p = 0.030). Resilient exceed susceptible mice (p = 0.011); controls exceed them on average, not significantly (p = 0.074). The zone and the window matter. With the smaller zone drawn in Figure S1A both pairs hold (p = 0.018 and 0.006), and over the sessions as marked neither does (Kruskal-Wallis p = 0.11). The effect is weaker than in the paper (p = 0.0003). Three susceptible mice have a ratio above 1 here, which the paper's rule would call resilient. The comparison of resilient with susceptible mice is circular, since the ratio defined the groups.'''
MD[T+'figs1c-susceptible-more-corner']='''The corner zones are squares of 9.4 cm at the two corners opposite the enclosure, measured on the drawing of Figure S1A, as the criterion says. Position and window as in the section above.'''
RES['figs1c-susceptible-more-corner']='''partially reproduced, on an assumption.** Susceptible mice have the highest mean under both readings, without statistical support: the corner ratio is con 0.76, res 0.83, sus 1.01 (Kruskal-Wallis p = 0.17), and the time in session 2 is 10.7, 8.0 and 17.1 s (p = 0.058). Over the sessions as marked the ratio is highest in resilient mice (1.29 against 1.16), while the share of session 2 is still highest in susceptible mice (15.1% against 8.8% in both other groups). The paper's difference (2.84 against 0.69 and 0.87) is far larger.'''
RES['fig1c-resilient-smaller-distance']='''reproduced.** The group effect is F(2, 63) = 8.01, p = 0.0008, and resilient mice are closer than controls (18.6 against 22.5 cm, Tukey p = 0.0005). It holds with one value per mouse (p = 0.0063).'''
RES['fig1c-resilient-smaller-angle']='''reproduced.** The group effect is F(2, 63) = 6.42, p = 0.0029, and resilient mice have a smaller angle than controls (74.7 against 86.9 degrees, Tukey p = 0.0072). Susceptible mice do too (74.0, p = 0.0083). With one value per mouse the group effect remains (p = 0.026) and the pair of the claim is at p = 0.052.'''
MD[T+'fig1d-sit-resilient-closer']='''Sessions as marked in the files, with the mean over their frames.'''
RES['fig1d-sit-resilient-closer']='''reproduced.** The group effect over both sessions is F(2, 38) = 4.29, p = 0.021, and resilient mice are closer than susceptible mice (18.8 against 22.1 cm, Tukey p = 0.020). It is fragile. With one value per mouse, over the first 150 s, without mouse 1035, or without the four mice with short sessions, the direction stays and the pair has p = 0.082, 0.076, 0.057 and 0.13.'''
RES['fig1d-sit-stressed-angle-drops']='''reproduced.** The angle falls in resilient mice (92.5 to 83.1 degrees, 8 of 9 mice, p = 0.0062) and in susceptible mice (92.5 to 70.7, 6 of 6, p = 0.0015), and not significantly in controls (93.6 to 86.3, 5 of 7, p = 0.16). Over the first 150 s the outcome is the same, though controls fall by 13 degrees with p = 0.063, so that the absence in controls rests on 7 mice.'''
RES['fig1d-sit-session2-group-effects']='''reproduced.** In session 2 susceptible mice are farther from the target than resilient mice (22.7 against 18.0 cm; ANOVA p = 0.019, Tukey p = 0.034) and have a smaller head angle than controls (70.7 against 86.3 degrees; ANOVA p = 0.016, Tukey p = 0.018). The other two pairs hold as well (p = 0.029 and 0.047). Over the first 150 s the distance holds (p = 0.012) and the angle does not (ANOVA p = 0.12).'''
RES['fig2a-stressed-more-close-time']='''reproduced.** The group effect is F(2, 63) = 10.4, p = 0.0001. Resilient (25.8%) and susceptible mice (24.3%) spend more time within 10 cm than controls (15.1%), with Tukey p = 0.0002 and 0.0026. It holds with one value per mouse (p = 0.0031 and 0.018).'''
RES['figs2a-resilient-less-far-time']='''reproduced.** The group effect is F(2, 63) = 5.54, p = 0.0061, and resilient mice spend less time beyond 25 cm than controls (27.3 against 38.8%, Tukey p = 0.0060). It holds with one value per mouse (p = 0.025).'''
RES['fig2a-susceptible-more-facing']='''reproduced.** The group effect is F(2, 63) = 4.10, p = 0.021, and susceptible mice face the neighbor for longer than controls (39.1 against 30.7%, Tukey p = 0.032). With one value per mouse the direction is the same and the pair has p = 0.094.'''
RES['fig2a-susceptible-facing-increases']='''reproduced.** In susceptible mice the share rises from 30.7% after defeat 2 to 49.7% after defeat 8 (ANOVA p = 0.043, Tukey p = 0.040), and it does not change in the other groups (p = 0.42 and 0.77). The rise depends on which mice are in each session. Of the five mice recorded in both, three rise (mean +11.3 points, paired p = 0.21), and without 1049 Def8, where the mouse barely moves and faces its neighbor 73% of the time, the ANOVA has p = 0.11.'''
RES['figs2b-no-compass-difference']='''reproduced.** The group effect is F(2, 63) = 1.56, p = 0.22 (con 13.7, res 7.3, sus -1.4 degrees). A circular mean, which suits the quantity better, gives p = 0.059.'''
RES['figs2c-stressed-move-less']='''reproduced.** The group effect is F(2, 63) = 5.84, p = 0.0047. Controls move 296 cm/min, resilient mice 195 and susceptible mice 184 (Tukey p = 0.013 and 0.010), and the two stressed groups do not differ (p = 0.95). The code's treatment of dropped frames gives the paper's F of 5.728 and changes nothing. With one value per mouse the group effect is not significant (p = 0.19), so the support comes from counting the recordings of a mouse as independent.'''
RES['figs2d-resilient-higher-spike-rate']='''reproduced.** The group effect is F(2, 63) = 3.57, p = 0.034, and the rate is higher in resilient than in control mice (0.043 against 0.033 Hz, Tukey p = 0.039). With one value per mouse the direction is the same and the group effect has p = 0.25.'''
MD[T+'ensemble-csi-above-shuffle']='''The shuffle is the one of `ensemble.m`. As it keeps the ensemble chosen on the real bouts, a second null shifts the interaction frames in time by at least a minute and chooses the ensemble again.'''
RES['ensemble-csi-above-shuffle']='''reproduced under reading (b), which is taken as an assumption.** The mean CSI (0.173) is above the mean 95th percentile of the shuffles (0.166). Reading (a), that every recording passes, fails: 44 of 69 do (43 or 44 under the four other seeds), and all recordings pass in 9 of 27 mice. Against the null that chooses the ensemble again, 17 of 69 pass, and the null's mean CSI is 0.156 against 0.173. Much of the similarity thus comes from choosing the neurons by the same bouts.'''
MD[T+'ensemble-csi-other-vectors']='''(a) the raw CSI, (b) the CSI against its own shuffles. The scales in (a) differ, as speed and direction are continuous and the interaction vector is binary.'''
RES['ensemble-csi-other-vectors']='''reproduced under reading (b), which is taken as an assumption.** Against their own shuffles, the CSI passes in 5 of 69 recordings for speed and 31 for compass direction, and in 44 for interaction; the four other seeds give 5, 31 to 32 and 44 to 45. Under reading (a) only the compass is lower (0.081), while the raw CSI with speed is higher than with interaction (0.245 against 0.173).'''
RES['fig2d-ensemble40-close-over-far']='''reproduced.** The 40% ensemble fires at 0.090 Hz around close bouts and 0.066 Hz around far ones (p = 7e-16), higher in 66 of 69 recordings, so both readings hold. The ensemble was chosen for being active at the close bouts, which inflates the difference. With the ensemble chosen on half of the bouts and measured on the others, the difference is 0.011 Hz in place of 0.023, and still significant (p = 4e-06, 56 of 69 recordings). All neurons together show none (p = 0.75).'''
MD[T+'fig2d-ensemble10-no-distance-effect']='''**Assumption**: the paired t-test of Figure 3A applies here, as the criterion states. The paper names no test for this panel.'''
RES['fig2d-ensemble10-no-distance-effect']='''not reproduced, on an assumption.** The 10% ensemble also fires more at close bouts (0.051 against 0.046 Hz, p = 7.5e-06, 56 of 69 recordings; p = 0.0007 with one value per mouse). The difference is about a fifth of that of the 40% ensemble (0.005 against 0.023 Hz), so the contrast between the two panels holds and the equality does not. It is significant in controls and resilient mice and not in susceptible mice (p = 0.23). With the ensemble chosen on half of the bouts, the difference is 0.002 Hz (p = 0.09), so most of it may come from the selection.'''
RES['fig3a-close-over-far-except-susceptible-def2']='''reproduced.** Close exceeds far with p < 0.05 in all eight cells other than susceptible mice after defeat 2 (p from 0.0001 to 0.029), and that cell has p = 0.70. With the code's strict rule the p-values are nearly the paper's. With the ensemble chosen on half of the bouts, the mean difference keeps its sign in the eight cells and is significant in five.'''
RES['fig3b-resilient-higher-csi']='''reproduced.** The group effect is F(2, 60) = 5.36, p = 0.0072. The CSI is higher in resilient mice (0.210) than in controls (0.141, Tukey p = 0.011) and susceptible mice (0.152, p = 0.042). With only the frames of bouts in the vector, the second reading, the pair with susceptible mice has p = 0.077, which would be a partial result; the printed formula keeps both pairs. The difference is not one of coupling to the interactions. After subtracting the mean of each recording's own shuffles, the groups are alike (0.037, 0.030, 0.032; p = 0.51), and the CSI rises with the share of time spent close (r = 0.50).'''
RES['fig3c-resilient-larger-ensemble']='''not reproduced under the Methods' rule.** With neurons active in at least 40% of bouts, the ensemble is 12.4% of neurons in controls, 21.8% in resilient and 20.7% in susceptible mice, with a group effect of p = 0.066 and Tukey p = 0.069. The direction is the paper's. The outcome turns on a detail of the threshold: the code requires more than the whole part of 40% of the bouts, which gives p = 0.029 and 0.028, the paper's result, and so do all 72 recordings under the Methods' rule (p = 0.032 and 0.032). With one value per mouse the group effect has p = 0.34. Ensemble size follows the spike rate of all neurons closely (r = 0.87).'''
MD['registration']='''## Matching neurons across sessions

The paper matched neurons with CellReg and gives no settings; its output is not in the dataset. CellReg is MATLAB code, so `cellreg.py` writes its stages again with the defaults of its demo (commit 7066851), and says where it differs. **Assumption**: 0.93 um per pixel, as the files give no scale; 0.6 and 1.3 are run as well. The chance level moves the sessions 30 pixels apart before matching.'''
RES['registration']='''Matched cells have a median footprint correlation near 0.9 in most mice. The alignments of 1049 (0.78, few cells near a neighbor beyond chance) and 1247 are doubtful, and 1255 has 4 cells in one session. That the same neuron is followed across sessions is an assumption resting on this match.'''
MD[T+'fig3d-half-of-neurons-reactivate']='''Readings (a) to (d) are those of the criterion. The paper defines reactivation nowhere, so another natural reading is shown too.'''
RES['fig3d-half-of-neurons-reactivate']='''not reproduced, on assumptions.** Under none of the four readings are the three group means within the paper's tolerance or between 45 and 67.65%. The closest is (c), with con 43.4, res 44.6 and sus 50.3%. A reading the criterion does not list, neurons of a session found in any other session, gives 56.7, 55.8 and 52.6%, near the paper's text. This holds at the three pixel sizes. Sessions moved apart still match 10 to 24% of neurons under (b) and (c), so part of the figures is chance. The definition and the CellReg settings are questions for the authors, and a difference of the matching method cannot be excluded.'''
MD[T+'fig3d-ensemble-reactivation-comparable']='''(i) counts an ensemble neuron found in another session, (ii) one that is in the ensemble there too.'''
RES['fig3d-ensemble-reactivation-comparable']='''reproduced under reading (i)(c), on assumptions.** The shares are con 50.4, res 45.3 and sus 47.8%, all between 45 and 77%, and do not differ (p = 0.89). It is a narrow result. The other listed readings of (i) leave the range in one group or more, at 1.3 um per pixel resilient mice fall to 40.2%, and the readings (ii) give 5 to 23%. The groups do not differ under any reading (p from 0.21 to 0.89), so the part on comparable groups is firm. Chance is 17 to 27% under (i)(c).'''
RES['fig3e-susceptible-less-ensemble-reactivation']='''not reproduced, on assumptions.** Under no reading do susceptible mice reactivate fewer ensemble neurons: (a) con 36.2, res 40.9, sus 39.0% (p = 0.81), (b) 33.7, 46.7, 47.0% (p = 0.20), (c) 62.4, 60.7, 53.9% (p = 0.71). For all cells the susceptible mean is lowest under each reading, without support (p from 0.26 to 0.69). At 1.3 um per pixel (c) approaches the paper's direction (sus 35.1%, p = 0.076). Leaving out the three mice with doubtful alignment does not bring the effect out. The paper has 24.4% in susceptible mice. The definition and the CellReg settings are open, so this may be a difference of method.'''
RES['fig4a-similar-bout-number-cohousing']='''reproduced.** The groups have 24.8, 26.1 and 26.5 bouts per recording (F(2, 60) = 0.094, p = 0.91), the paper's values. All 72 recordings and bouts per minute agree (p = 0.93 and 0.98).'''
MD[T+'fig4a-susceptible-fewer-sit-bouts']='''Bouts within the sessions as marked. The paper's n leaves out two controls (1144 and 1188) without saying so; both ways are shown.'''
RES['fig4a-susceptible-fewer-sit-bouts']='''reproduced, but explained by the length of the sessions.** By the paper's test the group effect is F(2, 34) = 5.37, p = 0.0094, and susceptible mice have fewer bouts than resilient mice (12.4 against 18.7, Tukey p = 0.0082). Three of the six susceptible mice, and one control, have sessions half as long as the others. Over the first 150 s of each session, the length the Methods give, the groups do not differ (p = 0.33; susceptible against resilient p = 0.30), nor in bouts per minute (p = 0.28), nor among the mice with sessions of about 300 s (p = 0.56). Susceptible mice are lowest in each case.'''
MD[T+'fig4b-stressed-fewer-approaches']='''**Assumption**: the subject initiates when its own movement brings the heads closer than the neighbor's does over the 25 frames before the event, the window of `ensemble.m`. The paper does not say how approaches were scored, and the dataset holds no scores. The two readings of the criterion, four windows and two ways of measuring a movement are run.'''
RES['fig4b-stressed-fewer-approaches']='''reproduced, on an assumption.** The subject initiates 70.0% of bouts in controls, 31.7% in resilient and 38.4% in susceptible mice (F = 32.9, p = 2e-10, both Tukey p < 0.0001; with one value per mouse p = 0.0002 or less). All 16 variants give the same outcome, and they follow the paper's own scores across recordings (r = 0.74 to 0.84).'''
MD[T+'fig4b-stressed-more-escapes']='''The readings of the criterion, with the 15 frames after the event or after the end of the bout. An escape by the subject is its own movement away exceeding the neighbor's.'''
RES['fig4b-stressed-more-escapes']='''blocked, the method is not specified.** No variant shows more escapes in the stressed groups (F from 0.57 to 3.17; the one with p < 0.05 has resilient mice below controls). They do not measure what the paper scored, though. The controls leave first in 43 to 63% of bouts, where the paper has 11%, and the variants follow the paper's scores only weakly (r = 0.24 to 0.43), unlike the approaches. The paper's "escape" must be a narrower event that neither the paper nor its code defines.'''
MD[T+'fig4c-stressed-less-spatial-information']='''Spatial information as the Methods define it, then as `csi.m` computes it. The code divides the occupancy by all frames in place of the moving ones, and takes the spikes of each place at the wrong frames (the criterion describes both).'''
RES['fig4c-stressed-less-spatial-information']='''not reproduced.** As the Methods define it, spatial information is lowest in controls (0.156, against 0.206 in resilient and 0.168 bits/s in susceptible mice), with no group effect (p = 0.10). As `csi.m` computes it, the paper's result returns (0.055, 0.035, 0.033; p = 0.0005, both pairs p < 0.002). The code's value grows with the share of frames in which the mouse runs (r = 0.82), and controls run more (31% of frames against 19 and 18%), so the published difference follows from the code's occupancy and from running. Activity shifted in time gives as much information as the real one, so these values do not show place coding above chance in any group.'''
MD[T+'fig4c-sit-susceptible-more-spatial-information']='''Reading (a) takes the frames of the whole recording for both sessions, as the code does, and (b) those of each session.'''
RES['fig4c-sit-susceptible-more-spatial-information']='''reproduced under reading (a), which is taken as an assumption.** The group effect is F(2, 34) = 5.36, p = 0.0095, and susceptible exceed resilient mice (0.233 against 0.190 bits/s, Tukey p = 0.0083). Under (b) the direction holds and the group effect does not (p = 0.11), though it does over the first 150 s (p = 0.025, pair 0.029). Activity shifted in time gives the same group difference (0.236 against 0.191, p = 0.0037 for the pair), and nothing is left when it is subtracted (p = 0.92). The difference is thus one of the measure's bias. Three of the six susceptible mice have recordings of 5 minutes, where most have 20, and without the mice with short recordings the group effect has p = 0.057.'''
SUMMARY='''A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Blocked for lack of data.** Eight claims rest on data that are not in the record: attack and weight data (Figure S1D), the second cohort (S3), the C57BL/6 target (S4), social memory (5B) and social novelty (5D). The supplement `mmc2` prints the paper's own values for them, which are results and not data to test.

**Differences from the paper's method.**
- The ensemble takes neurons active in at least 40% of bouts, as the Methods say; the code asks for more than the whole part of 40%. This decides `fig3c-resilient-larger-ensemble`.
- Spatial information follows the Methods; the code differs from them. This decides `fig4c-stressed-less-spatial-information`.
- Zone times come from the tracked head, in place of TopScan, over the first 150 s of each session.
- CellReg is rewritten in Python with an assumed pixel size.
- Approaches are scored by a rule, as the paper's way of scoring is not given.
- Bins without a video frame are interpolated; the code puts them at 0, 0.

**What was found beyond the outcomes.** The measures match the paper's recording by recording, so most results of Figures 1 to 4 can be rebuilt from this dataset. Several rest on a narrow base. The SIT sessions of three susceptible mice are half as long as the rest, which explains the lower number of bouts. The ensembles are chosen and measured on the same bouts, which accounts for about half of the close against far difference. The group difference in CSI is gone once each recording's shuffles are subtracted. The group differences in path length and spike rate are not significant with one value per mouse.

**The dataset.** The SIT files are deposited twice under two session names. The sessions are longer than the paper states and differ between mice. The SIT of one resilient mouse and all data behind Figures S1D, S3, S4 and 5 are absent. Nothing describes the variables, units, scale or image size. A few recordings have gaps in the video clock.'''
P
sed -i 's/^print("\\\\nVariables as scipy.*$/m = scipy.io.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)\nprint("\\\\nVariables scipy returns by name:", [k for k in m if k is not None and not str(k).startswith("__")], "; the tables `coordinates` and `timestamp` come back as undecoded MATLAB objects:", [type(v).__name__ for k, v in m.items() if k in (None, "None", "")])/; s/^n = scipy.io.loadmat.*$/n = m["neuron"]/' nb1.py
grep -n 'Variables scipy' -B1 -A2 nb1.py | cut -c1-200
E=entries/larosa-2025
v/bin/python -c "import nbformat" 2>/dev/null && PY=v/bin/python || PY=python; $PY build.py $E
cat > und.py <<'P'
import re;t=open('nb1.py').read();p=re.split(r'(?m)^(?=# %% )',t);open('nbu.py','w').write(''.join(x for x in p if 'undocumented' in x[:30]))
P
v/bin/python und.py; timeout 200 v/bin/python run1.py $E nbu.py </dev/null 2>&1 | cut -c1-900
```

```
124 cells; em dash 0 rather 0
Counter({'reproduced': 22, 'blocked': 9, 'not_reproduced': 5, 'partially_reproduced': 2})

>>>> finding-undocumented
Files: ['control.zip', 'susceptible.zip', 'resilient.zip']
Description on Zenodo: <p>Raw miniscope and behavioral data for the publication titled "Diminished social memory and hippocampal correlates of social interactions in chronic social defeat stress susceptibility".</p>
Traceback (most recent call last):
  File "/tmp/claude-1001/w/run1.py", line 11, in <module>
    exec(compile(code,name,'exec'),ns)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "finding-undocumented", line 10, in <module>
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 396, in whosmat
    variables = ML.list_variables()
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/io/matlab/_mio5.py", line 367, in list_variables
    shape = self._matrix_reader.shape_from_header(hdr)
  File "scipy/io/matlab/_mio5_utils.pyx", line 747, in scipy.io.matlab._mio5_utils.VarReader5.shape_from_header
TypeError: 'NoneType' object is not iterable
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R= E=$R/entries/larosa-2025
cat > f2.py <<'P'
L=open('nb1.py').read().split('\n'); out=[]
for l in L:
    if l.startswith('print("\\nVariables as scipy'):
        out+=['m = scipy.io.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)',
              'print("\\nWhat scipy returns:", {str(k): type(v).__name__ for k, v in m.items() if not str(k).startswith("__")}, "(the tables `coordinates` and `timestamp` stay undecoded)")']
    elif l.startswith('n = scipy.io.loadmat'): out.append('n = m["neuron"]')
    else: out.append(l)
open('nb1.py','w').write('\n'.join(out))
t=open('text.py').read()
t=t.replace("have sessions of about 160 to 190 s","have sessions of about 155 to 190 s").replace("At 1.3 um per pixel (c) approaches the paper's direction (sus 35.1%, p = 0.076).","At 1.3 um per pixel (c) approaches the paper's result (sus 35.1%, p = 0.076), and for all cells it reaches it for one pair (p = 0.040, resilient against susceptible 0.032).")
open('text.py','w').write(t)
P
v/bin/python f2.py; v/bin/python und.py; timeout 200 v/bin/python run1.py $E nbu.py </dev/null 2>&1 | cut -c1-900
python build.py $E 2>/dev/null || v/bin/python build.py $E
cat > $E/entry.yaml <<'Y'
schema_version: 1
name: larosa-2025
type: reproduction
title: Social behavior and CA1 ensembles in chronic social defeat stress (Larosa et al. 2025)
description: Tests the findings of Larosa et al. (2025) on ZENODO:14647059, which holds the tracking
  and the CA1 miniscope recordings of control, resilient and susceptible mice during cohousing with an
  aggressor and in the social interaction test. It compares distance, facing, movement and spike rate
  between groups, builds the social ensembles and their similarity to the interactions, matches neurons
  across sessions, and computes spatial information. The second cohort and the social memory tests of
  the paper are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_larosa_2025.ipynb
  title: Reproducing Larosa et al. (2025) from ZENODO:14647059
  runtime_minutes: 10
helpers:
- csds.py
- cellreg.py
related:
- id: zenodo:14647059/14647059
  relation: uses_data
- id: doi:10.1016/j.bpsgos.2025.100455
  relation: reproduces
Y
sed -i '/ipykernel/d' $E/requirements.in; cat $E/requirements.in
cd $R; timeout 300 python tools/entry.py lock entries/larosa-2025 2>&1 | tail -5; timeout 200 python tools/entry.py check entries/larosa-2025 2>&1 | tail -20; date -u
```

```
>>>> finding-undocumented
Files: ['control.zip', 'susceptible.zip', 'resilient.zip']
Description on Zenodo: <p>Raw miniscope and behavioral data for the publication titled "Diminished social memory and hippocampal correlates of social interactions in chronic social defeat stress susceptibility".</p>

What scipy returns: {'coordinates': 'MatlabOpaque', 'neuron': 'mat_struct', 'timestamp': 'MatlabOpaque'} (the tables `coordinates` and `timestamp` stay undecoded)
Fields of `neuron`: ['C', 'A', 'S'] ; footprints A: (360960, 211) (pixels x cells), the image's height and width not given
Columns of `coordinates`, SIT: ['VarName1', 'xh', 'yh', 'xProb', 'xn', 'yn', 'xb', 'yb', 'xt', 'yt', 'xbox', 'ybox', 'distance', 'angle', 'direction']
Columns, cohousing: ['VarName1', 'xh', 'yh', 'xProb', 'xn', 'yn', 'xb', 'yb', 'xt', 'yt', 'xh2', 'yh2', 'xn2', 'yn2', 'xb2', 'yb2', 'xt2', 'yt2', 'h2hDist', 'h2bDist', 'angle', 'direction1', 'direction2', 'direcDiff']
Fields of the _seg file: ['BehavChannel', 'BehavEndFN', 'BehavRawFN', 'BehavRawtime', 'BehavStartFN', 'BehavStartFtime', 'CaImgChannel', 'CaImgEndFN', 'CaImgRawFN', 'CaImgRawtime', 'CaImgStartFN', 'CaImgStartFtime', 'NeuEnd', 'NeuStart', 'mouseID', 'seg', 'session', 'endS1', 'endS2', 'endS2new', 'startS1', 'startS2']

Enclosure position (xbox, ybox): mouse 1035 11.7, 26.8; mouse 1049 33.4, 43.2
Mouse 1035, share of frames with the head inside a 10 x 5 cm enclosure at its stated place 0.00%, at that of the other recordings 2.36%
[34.9s]
124 cells; em dash 0 rather 0
Counter({'reproduced': 22, 'blocked': 9, 'not_reproduced': 5, 'partially_reproduced': 2})
fsspec
aiohttp
requests
mat-io
matplotlib
[... 7 more lines not kept]
```

**Agent**

Check passes. I'll start the full clean run and write the attempt record alongside it.

**Agent calls Bash**

```bash
cd  time OMP_NUM_THREADS=1 timeout 3000 python tools/entry.py all entries/larosa-2025 2>&1 | tail -30; ls -la executed/larosa-2025; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/att.py <<'P'
import yaml,sys
sys.path.insert(0,'.')
from outcomes import O
NB='reproduce_larosa_2025.ipynb'
N={};D={};M={}
UNIT='The paper counts every recording as independent although most mice give three; its test decides the outcome and one value per mouse is shown.'
HEAD='Assumption: the zones are applied to the tracked head, in a 44 cm field centered on the range of the nose, as the files give neither TopScan times nor the walls of the field.'
W150='Zone times use the first 150 s of each session, the length the Methods give, as the sessions in the files are longer.'
SITN='9 resilient mice, where the paper has 10; the SIT of mouse 3472 is not in the dataset.'
SESS='The sessions are those marked in the files (155 to 371 s), where the Methods say 150 s. The means match the paper\'s values, so the paper used the same ones.'
ENS='Three recordings with fewer than 2 ensemble neurons are left out (1188 Def2, 1188 Def8, 1049 Def8). The paper does not say it leaves any out; its n of 69 of 72 implies these.'
REG=['Assumption: the definition of reactivation is given nowhere. Every reading of the criterion is run.','Assumption: CellReg is written again in Python with the defaults of its demo (commit 7066851) and a rotation search limited to 5 degrees, as the paper gives no settings and the dataset holds no CellReg output.','Assumption: 0.93 um per pixel, as the files give no scale. 0.6 and 1.3 are run as well.']
NOQ=' What is open is put to the authors in the findings.'
def s(i,n,d=(),m=None):
    N[i]=n; D[i]=list(d)
    if m: M[i]=m
s('figs1b-susceptible-less-interaction','Interaction ratio over 7 con, 9 res and 6 sus mice, 1.99, 1.79 and 1.01; Kruskal-Wallis H = 7.03, p = 0.030; res against sus p = 0.011, con against sus p = 0.074. Session 2 times are 79.9, 85.1 and 55.0 s (paper 99.8, 88.2, 50.9). With the zone as drawn in Figure S1A both pairs hold (p = 0.018 and 0.0056); over the sessions as marked with the main zone neither does (Kruskal-Wallis p = 0.11). Three susceptible mice (1049, 1051, 1255) have a ratio above 1 here. The res against sus part is circular, as the ratio defines the groups.'+NOQ,[HEAD,W150,'22 mice, where the paper has 27 in Figure S1.'])
s('figs1c-susceptible-more-corner','Susceptible mice have the highest mean under both readings without support. (a) Corner ratio 0.76, 0.83 and 1.01 (con, res, sus), Kruskal-Wallis p = 0.17. (b) Time in session 2, 10.7, 8.0 and 17.1 s, p = 0.058; res against sus p = 0.052, con against sus p = 0.074. Over the sessions as marked the ratio is highest in resilient mice (1.29 against 1.16), and the share of session 2 in susceptible mice (15.1% against 8.8% in both others). The paper has ratios of 0.69, 0.87 and 2.84.',[HEAD,W150,'The corner zones are squares of 9.4 cm, measured on the drawing of Figure S1A, as their size is not printed.','22 mice, where the paper has 27 in Figure S1.'])
s('fig1c-resilient-smaller-distance','F(2, 63) = 8.01, p = 0.0008; res 18.6 against con 22.5 cm, Tukey p = 0.0005; con against sus p = 0.17. One value per mouse, p = 0.0063 for the pair. All 72 recording means are within 2% of the paper\'s.',[UNIT])
s('fig1c-resilient-smaller-angle','F(2, 63) = 6.42, p = 0.0029; res 74.7 against con 86.9 degrees, Tukey p = 0.0072; con against sus p = 0.0083. One value per mouse, group p = 0.026 and the pair p = 0.052.',[UNIT])
s('fig1d-sit-resilient-closer','F(2, 38) = 4.29, p = 0.021; res 18.8 against sus 22.1 cm, Tukey p = 0.020. The direction holds in every variant, but the pair has p = 0.082 with one value per mouse, 0.076 over the first 150 s, 0.057 without mouse 1035 and 0.13 without the four mice with short sessions.',[SITN,SESS,UNIT])
s('fig1d-sit-stressed-angle-drops','Session 1 to 2, res 92.5 to 83.1 degrees (8 of 9 mice, p = 0.0062), sus 92.5 to 70.7 (6 of 6, p = 0.0015), con 93.6 to 86.3 (5 of 7, p = 0.16). Over the first 150 s the outcome is the same, with con at p = 0.063 and a fall of 13 degrees.',[SITN,SESS])
s('fig1d-sit-session2-group-effects','Distance, ANOVA p = 0.019, sus 22.7 against res 18.0 cm, Tukey p = 0.034 (con against sus 0.029). Angle, ANOVA p = 0.016, sus 70.7 against con 86.3 degrees, Tukey p = 0.018 (res against sus 0.047). Both readings hold. Over the first 150 s the distance holds (p = 0.012) and the angle does not (p = 0.12). Without mouse 1035 the distance has ANOVA p = 0.050.',[SITN,SESS])
s('fig2a-stressed-more-close-time','F(2, 63) = 10.4, p = 0.0001; con 15.1, res 25.8, sus 24.3%; Tukey p = 0.0002 and 0.0026. One value per mouse, p = 0.0031 and 0.018.',[UNIT])
s('figs2a-resilient-less-far-time','F(2, 63) = 5.54, p = 0.0061; res 27.3 against con 38.8%, Tukey p = 0.0060. One value per mouse, p = 0.025.',[UNIT])
s('fig2a-susceptible-more-facing','F(2, 63) = 4.10, p = 0.021; sus 39.1 against con 30.7%, Tukey p = 0.032. One value per mouse, group p = 0.088 and the pair p = 0.094.',[UNIT])
s('fig2a-susceptible-facing-increases','Def2 30.7, Def5 36.9, Def8 49.7%; ANOVA p = 0.043, Def2 against Def8 Tukey p = 0.040; con p = 0.42, res p = 0.77. Different mice make up the sessions. Of the 5 recorded in both, 3 rise (mean +11.3 points, paired p = 0.21). Without 1049 Def8, where the mouse barely moves, the ANOVA has p = 0.11.',[UNIT])
s('figs2b-no-compass-difference','F(2, 63) = 1.56, p = 0.22; con 13.7, res 7.3, sus -1.4 degrees. A circular mean gives p = 0.059.',[UNIT])
s('figs2c-stressed-move-less','F(2, 63) = 5.84, p = 0.0047; con 296, res 195, sus 184 cm/min; Tukey con against res 0.013, con against sus 0.010, res against sus 0.95. One value per mouse, group p = 0.19.',['Bins without a video frame are interpolated; binning.m puts them at 0, 0, which gives the paper\'s F of 5.728 and the same outcome.',UNIT])
s('figs2d-resilient-higher-spike-rate','F(2, 63) = 3.57, p = 0.034; res 0.043 against con 0.033 Hz, Tukey p = 0.039. One value per mouse, group p = 0.25.',[UNIT])
s('ensemble-csi-above-shuffle','(b) holds; mean CSI 0.173 against a mean 95th percentile of 0.166. (a) fails; 44 of 69 recordings pass (con 14 of 21, res 17 of 28, sus 13 of 20), and all recordings pass in 9 of 27 mice. Four other seeds give 44, 44, 44 and 43. With only the frames of bouts, 46 of 69 pass. Against a null that shifts the interactions in time and chooses the ensemble again, 17 of 69 pass (null mean CSI 0.156).',['Assumption: reading (b), the average over recordings, carries the outcome. The paper does not say whether every recording passed.',ENS])
s('ensemble-csi-other-vectors','(b) holds; above 95% of their own shuffles are 5 of 69 recordings for speed, 31 for compass and 44 for interaction. Four other seeds give 5, 31 to 32 and 44 to 45. (a) holds for the compass only; mean raw CSI is 0.173 for interaction, 0.245 for speed and 0.081 for compass.',['Assumption: similarity is compared through each vector\'s own shuffles, reading (b), as raw values of binary and continuous vectors are on different scales. The paper does not say how it was compared.',ENS])
s('fig2d-ensemble40-close-over-far','(a) close 0.0895 against far 0.0662 Hz over 69 recordings, p = 7e-16, and p = 8e-09 with one value per mouse. (b) Close is higher in 66 of 69. With the ensemble chosen on half of the bouts and measured on the others, 0.0730 against 0.0623 Hz (p = 4e-06, 56 of 69), so about half of the difference comes from the choice. All neurons together show none (p = 0.75).',['The paper does not say what Figure 2D averages; both readings are run and hold.',ENS])
s('fig2d-ensemble10-no-distance-effect','Close 0.0514 against far 0.0464 Hz, p = 7.5e-06, higher in 56 of 69 recordings; p = 0.0007 with one value per mouse. The difference is 0.0050 Hz, against 0.0233 in the 40% ensemble. By group p = 0.0008 (con), 0.0007 (res) and 0.23 (sus). With the ensemble chosen on half of the bouts, 0.0019 Hz, p = 0.09.',['Assumption: the paired t-test of Figure 3A applies to this panel, for which the paper names no test.',ENS])
s('fig3a-close-over-far-except-susceptible-def2','Close exceeds far in the eight cells with p from 0.0001 to 0.029, and sus Def2 has p = 0.70 (0.0908 against 0.0861 Hz). The code\'s strict rule gives nearly the paper\'s p-values. With the ensemble chosen on half of the bouts the sign holds in the eight cells and five are significant.',['Neurons active in at least 40% of bouts (Methods); the code\'s strict rule is a variant with the same outcome.',ENS])
s('fig3b-resilient-higher-csi','F(2, 60) = 5.36, p = 0.0072; con 0.141, res 0.210, sus 0.152; Tukey con against res 0.011, res against sus 0.042. With only the frames of bouts in the vector res against sus has p = 0.077 (partial); the printed formula gives 0.0047 and 0.019. One value per mouse, 0.047 and 0.14. After subtracting the mean of each recording\'s shuffles the groups do not differ (p = 0.51), so the difference follows the amount of interaction.',[ENS,UNIT,'The interaction vector holds every interaction frame, as the criterion\'s main reading; frames of bouts only are a variant.'])
s('fig3c-resilient-larger-ensemble','With at least 40% of bouts (Methods), con 12.4, res 21.8, sus 20.7%; F(2, 60) = 2.84, p = 0.066; con against res Tukey p = 0.069. The direction is the paper\'s. The code\'s rule (count above the whole part of 40%) gives p = 0.029 and 0.028, and the Methods\' rule over all 72 recordings p = 0.032 and 0.032. One value per mouse, p = 0.34. Ensemble size follows the spike rate of all neurons (r = 0.87).',[ENS,UNIT])
s('fig3d-half-of-neurons-reactivate','Means con, res, sus are (a) 36.9, 35.2, 28.1; (b) 47.1, 41.1, 34.2; (c) 43.4, 44.6, 50.3; (d) 29.3, 26.5, 21.0%. None is within tolerance or in the range of 45 to 67.65%, nor at 0.6 and 1.3 um per pixel. Reading (a) is given as measured. A reading the criterion does not list, neurons of a session found in any other session, gives 56.7, 55.8 and 52.6%, inside that range. With the sessions moved apart, (b) gives 10 to 22% by chance. A difference of the matching from CellReg cannot be excluded.'+NOQ,REG+['8 susceptible mice, where the paper has 7.'],[36.9,35.2,28.1])
s('fig3d-ensemble-reactivation-comparable','Under (i)(c), con 50.4, res 45.3, sus 47.8%, all in 45 to 77%, ANOVA p = 0.89. (i)(a) 55.3, 49.8, 41.5; (i)(b) 46.0, 44.2, 40.5; (i)(d) 42.7, 37.7, 32.8. The readings (ii) give 5 to 23%. No reading finds a group difference (p from 0.21 to 0.89). The range part is narrow; at 1.3 um per pixel (i)(c) gives 40.2% in res, which would be a partial result. Chance under (i)(c) is 17 to 27%.'+NOQ,REG+['Mouse 1049 has no value under (c), as its later session has no ensemble.'])
s('fig3e-susceptible-less-ensemble-reactivation','Ensemble neurons, con, res, sus, (a) 36.2, 40.9, 39.0% (p = 0.81); (b) 33.7, 46.7, 47.0 (p = 0.20); (c) 62.4, 60.7, 53.9 (p = 0.71). No pair has p < 0.05. All cells, sus is lowest under each reading (30.6 to 49.3%, p from 0.26 to 0.69). At 1.3 um per pixel (c) gives 35.1% in sus (p = 0.076), and all cells under (c) p = 0.040 with res against sus 0.032. Leaving out three mice with doubtful alignment (1049, 1247, 1255) does not bring the effect out. The paper has 24.4% in sus.'+NOQ,REG+['7 con, 9 res and 6 sus mice, where the paper has 6, 10 and 5.','The SIT ensemble of reading (c) is that of either session.'])
s('fig4a-similar-bout-number-cohousing','F(2, 60) = 0.094, p = 0.91; con 24.8, res 26.1, sus 26.5 bouts. All 72 recordings p = 0.93, bouts per minute p = 0.98.',[ENS,UNIT])
s('fig4a-susceptible-fewer-sit-bouts','F(2, 34) = 5.37, p = 0.0094; res 18.7 against sus 12.4 bouts, Tukey p = 0.0082; con against sus 0.071. All 22 mice, p = 0.0089 and 0.020. The effect is explained by session length. Three of six susceptible mice and one control have sessions half as long. Over the first 150 s p = 0.33 (res against sus 0.30), per minute p = 0.28, and among mice with sessions of about 300 s p = 0.56. Susceptible mice are lowest in each case.',[SITN,SESS,'Controls 1144 and 1188 are left out, as the paper\'s n and values show; the paper does not say so.',UNIT])
s('fig4b-stressed-fewer-approaches','Subject initiates, con 70.0, res 31.7, sus 38.4% of bouts; F(2, 60) = 32.9, p = 2e-10; both Tukey p < 0.0001. One value per mouse, p = 0.0002 or less. All 16 variants (two readings, four windows, two measures of movement) give the same outcome and correlate with the paper\'s scores per recording at r = 0.74 to 0.84. The paper has about 78, 26 and 26%.'+NOQ,['Assumption: the subject initiates when its own movement brings the heads closer than the neighbor\'s does over the 25 frames before the event, the window of ensemble.m. The paper does not say how approaches were scored, and the dataset holds no scores.',ENS,UNIT])
s('fig4b-stressed-more-escapes','How an escape was scored is given nowhere, and the dataset holds no scores. Eight variants were run (two readings, two periods of 15 frames, two measures of movement). None shows more escapes in the stressed groups; the only one with p < 0.05 has res below con. They do not repeat the paper\'s measure. Controls leave first in 43 to 63% of bouts, where the paper has 11%, and the correlation with the paper\'s scores per recording is 0.24 to 0.43, against 0.74 to 0.84 for approaches. No choice has a basis in the paper. The question is put to the authors in the findings.')
s('fig4c-stressed-less-spatial-information','As the Methods define it, con 0.156, res 0.206, sus 0.168 bits/s; F(2, 60) = 2.35, p = 0.10; controls are lowest, against the claim. As csi.m computes it, 0.055, 0.035, 0.033, p = 0.0005 and both pairs below 0.002, the paper\'s result. The code\'s value follows the share of frames above 5 cm/s (r = 0.82), which is 31% in con against 19 and 18%. Activity shifted in time gives as much information as the real one (group p = 0.27 after subtraction). Bits per spike do not differ (p = 0.28).',['The Methods\' definition is the main result and csi.m a variant, as the criterion says.',ENS,UNIT])
s('fig4c-sit-susceptible-more-spatial-information','(a) con 0.216, res 0.190, sus 0.233 bits/s; F(2, 34) = 5.36, p = 0.0095; res against sus Tukey p = 0.0083. (b) 0.302, 0.280, 0.308; p = 0.11. (b) over the first 150 s has p = 0.025 and 0.029. Activity shifted in time gives the same group difference (0.191 against 0.236, p = 0.0037), and nothing is left after subtraction (p = 0.92), so the difference is one of bias. Without the four mice with recordings of 5 to 6 minutes, group p = 0.057.',['Assumption: the frames of the whole recording are used for both sessions, reading (a), as csi.m has it. The Methods do not say which frames enter.',SITN,'Controls 1144 and 1188 are left out, as they have no ensemble in one session or one neuron.',UNIT])
miss={'figs1d-similar-defeat-experience':'Attack latency, attack number and body weight are not in the dataset.',
'figs3-avoidance-second-cohort':'The second cohort is not in the dataset.','figs4-avoidance-specific-to-cd1':'The SIT with a C57BL/6 target is not in the dataset.',
'fig5b-controls-explore-familiar-less':'The social memory tests are not in the dataset.','fig5b-short-term-social-memory':'The social memory tests are not in the dataset.','fig5b-social-novelty-preference':'The social memory tests are not in the dataset.','fig5b-long-term-social-memory':'The social memory tests are not in the dataset.','fig5d-novelty-preference-predicts-interaction':'The social novelty test before stress and its mice\'s SIT are not in the dataset.'}
for i,t in miss.items(): s(i,t+' The paper names no other archive for them. Its supplement mmc2 prints values per mouse, which are the paper\'s results and not data to test.')
outs=[]
for i in O:
    v=O[i]; e=dict(claim=i,outcome=v['out'])
    if v['by']: e['blocked_by']=v['by']
    if v['by']!='data_missing': e.update(notebook=NB,output='claim:'+i)
    if v['assumed']: e['assumed']=True
    if i in M: e['measured']=M[i]
    e['notes']=N[i]
    if D[i]: e['deviations']=D[i]
    outs.append(e)
def f(kind,st,sev=None,tag=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=st
    if tag: d.update(notebook=NB,output=tag)
    return d
F=[
f('other','The two sessions of the SIT are not 150 s long, as the paper states, and their length differs between mice in a way that follows the groups. In 18 of 22 mice each lasts about 300 to 370 s. In three of six susceptible mice (1035, 1049, 1051) and one of seven controls (3120), and in no resilient mouse, they last 155 to 190 s, and the recording ends after 5 to 6 minutes in place of about 20. Any count over a session differs between groups for this reason; it accounts for the lower number of bouts in susceptible mice.','major','finding-sit-sessions','data'),
f('data_missing','The dataset holds the imaging cohort only. The SIT of resilient mouse 3472 is missing (9 of 10 resilient mice). There are no attack or weight data (Figure S1D), zone times, second cohort (S3), C57BL/6 target test (S4), social memory tests (5B) or social novelty test (5D), and no CellReg output or approach and escape scores. Eight claims cannot be tested.','major','finding-data-missing'),
f('metadata_insufficient','Nothing describes the files. The columns of the tracking table (which point is head and which is nose, the unit), the SIT session fields (startS1 to endS2new, and why endS2new differs from endS2) and the group of files SI1 and SI2 are unexplained; they can be read only through the paper\'s code. The micron per pixel scale and the height and width of the footprint images are not given, which the matching of neurons across sessions needs. The tables are MATLAB table objects that scipy cannot decode. In the SIT of mouse 1035 the enclosure is at another wall than in the other recordings, without a note.','major','finding-undocumented'),
f('other','Every SIT is deposited twice. For all 22 mice the SI1 and SI2 files are byte for byte the same, data and _seg files alike, and each holds both sessions. The names suggest one session each, so a user who takes them as such would count each session twice or compare a recording with itself. The session limits inside the _seg file show it.','major','finding-sit-duplicated','data'),
f('format_error','The video clock has gaps in 7 recordings. In 1247 Def2 it jumps 8.6 s ahead and 8.5 s back, which leaves 42 bins of 200 ms without a frame; 1182, 1235, 1254 and 1051 Def5, 3472 Def8 and the SIT of 1255 have 1 to 8 such bins. The SIT videos of 1235, 1239, 1242 (16 Hz) and 1035 (20 Hz) are not at the 30 Hz of the others.','minor','finding-clock'),
f('methods_unavailable','For the authors. How is a reactivated neuron defined in Figures 3D and 3E (which sessions, which denominator, and must an ensemble neuron be in the ensemble again or only recorded), and with which CellReg settings and micron per pixel scale were neurons matched? The readings here give 21 to 57% for all cells, and three outcomes rest on the choice (assumed, every reading of the claims file, CellReg defaults, 0.93 um per pixel).'),
f('methods_unavailable','For the authors. How were approaches and escapes initiated by the subject scored in Figure 4B, by hand or by a rule, and over which period? A rule on each animal\'s own movement before the bout follows the approach scores (r = 0.74 to 0.84), but no rule tried gives the escape scores (controls 43 to 63%, where the paper has 11%).'),
f('methods_unavailable','For the authors. Were the SIT zone times taken over 150 s or over the longer sessions in the files, from which body point, and how large are the corner zones? Which frames enter the spatial information of a SIT session, those of the session or of the whole recording? How was the ensemble\'s CSI judged lower for speed and head direction, and did every recording pass the shuffle test? Which test supports the 10% ensemble being similar at both distances (Figure 2D)?'),
f('code_mismatch','csi.m does not compute the spatial information the Methods define. It divides the occupancy of moving frames by the number of all frames, so that its value grows with the share of time a mouse runs (r = 0.82 over recordings), and it reads the spikes of each place at indices counted among the moving frames, which belong to other moments. With the code as written the lower information in both stressed groups (Figure 4C) returns; computed as the Methods say it does not, and controls are lowest.'),
f('code_mismatch','ensemble.m keeps neurons active in more than the whole part of 40% of the bouts, where the Methods say at least 40%. The group effect on ensemble size (Figure 3C) has p = 0.029 with the first and 0.066 with the second.'),
f('code_mismatch','binning.m leaves the position at 0, 0 in a bin without a video frame, which adds jumps across the image to the path length of recordings with gaps (1235 Def5, 130 in place of 97 cm/min). It does not change a result.'),
f('selection_undocumented','The ensemble measures leave out three cohousing recordings (1188 Def2, 1188 Def8, 1049 Def8), and the SIT bouts two controls (1144, 1188), all with an ensemble of two neurons or fewer. The paper states no such rule.',about='paper'),
f('paper_inconsistency','In mmc2, sheet Figure 1, the SIT head distances of the control mice are on the wrong rows. The values listed for 1022 to 1188 are, in order, those of 1144 to 3120. The group means and tests are not affected.'),
]
A=dict(schema_version=3,id='larosa-2025-01',datasets=[dict(archive='zenodo',id='14647059',version='14647059',doi='10.5281/zenodo.14647059',relation='primary')],
paper='doi:10.1016/j.bpsgos.2025.100455',date='2026-12-27',entry='larosa-2025',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52060771339')),
inputs=[dict(what="The paper's values for each recording (supplement mmc2.xlsx, MD5 952928e18db98176607c6c1a9b683a0f), read by the notebook to compare measures one by one. No outcome is decided by them.",source='https://pmc-oa-opendata.s3.amazonaws.com/PMC11925529.1/mmc2.xlsx (doi:10.1016/j.bpsgos.2025.100455)'),
dict(what="The paper's analysis code (binning.m, ensemble.m, csi.m and the live script), read for the measures and rewritten in csds.py. Not run.",source='https://github.com/tpwonglab/social-ensemble-analysis at commit f428913'),
dict(what='CellReg, the software the paper used to match neurons across sessions, read for its stages and defaults and rewritten in cellreg.py. Not run.',source='https://github.com/zivlab/CellReg at commit 7066851')],
outcomes=outs,findings=F)
import datetime; A['date']=datetime.date(2026,12,27)
open(sys.argv[1],'w').write(yaml.safe_dump(A,sort_keys=False,allow_unicode=True,width=100))
P
cd $TMPDIR/w; python att.py $TMPDIR/w/attempt.yaml && head -40 attempt.yaml; grep -c '\brather\b\|—' attempt.yaml
```

```
Installed kernelspec registry-larosa-2025 in executed/larosa-2025/.venv/share/jupyter/kernels/registry-larosa-2025
0 error(s)
pass  reproduce_larosa_2025.ipynb  (525 s)

real	9m0.383s
user	4m44.012s
sys	0m15.810s
total 644
drwxr-xr-x 3 runner runner   4096 Dec 27 07:18 .
drwxr-xr-x 3 runner runner   4096 Dec 27 07:10 ..
-rw-r--r-- 1 runner runner    316 Dec 27 07:18 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 07:10 .venv
-rw-r--r-- 1 runner runner 638740 Dec 27 07:18 reproduce_larosa_2025.ipynb
-rw-r--r-- 1 runner runner    170 Dec 27 07:18 result.json
Sun Dec 27 07:18:57 UTC 2026
```

```
Exit code 1
schema_version: 3
id: larosa-2025-01
datasets:
- archive: zenodo
  id: '14647059'
  version: '14647059'
  doi: 10.5281/zenodo.14647059
  relation: primary
paper: doi:10.1016/j.bpsgos.2025.100455
date: 2026-12-27
entry: larosa-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 22 more lines not kept]
```

**Agent**

The clean run passed in 525 s. I'll compare its outputs with my development numbers and look at the figures.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/ext.py <<'P'
import nbformat,sys,base64,re
nb=nbformat.read('executed/larosa-2025/reproduce_larosa_2025.ipynb',4); W=sys.argv[1]
n=0; out=[]
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='stream': out.append((c.metadata.get('tags',['-'])[:1] or ['-'],o.name,o.text))
        elif 'data' in o and 'image/png' in o.data: n+=1; open(f'{W}/fig{n}.png','wb').write(base64.b64decode(o.data['image/png']))
        elif o.output_type=='error': print('ERROR',o.ename)
new='\n'.join(t for _,s,t in out if s=='stdout'); open(W+'/new.txt','w').write(new)
print('stderr:',[t[:300] for _,s,t in out if s=='stderr'],n,'figures')
norm=lambda s:{re.sub(r'\s+',' ',l).strip() for l in s.split('\n')}
old=norm(''.join(open(f'{W}/{f}').read() for f in ('o1.txt','o2.txt','o3.txt','o4.txt')))
for l in new.split('\n'):
    k=re.sub(r'\s+',' ',l).strip()
    if k and k not in old: print(l[:260])
P
python $TMPDIR/w/ext.py $TMPDIR/w
cat > $TMPDIR/w/mont.py <<'P'
import sys,glob
from PIL import Image
W=sys.argv[1]; ims=[Image.open(f'{W}/fig{i}.png').convert('RGB') for i in range(1,len(glob.glob(W+'/fig*.png'))+1)]
h=len(ims)//2+len(ims)%2
for part,sel in enumerate((ims[:h],ims[h:])):
    H=sum(i.height for i in sel); w=max(i.width for i in sel); m=Image.new('RGB',(w,H),'white'); y=0
    for i in sel: m.paste(i,(0,y)); y+=i.height
    m.save(f'{W}/mont{part}.png'); print(m.size)
P
$TMPDIR/w/v/bin/python $TMPDIR/w/mont.py $TMPDIR/w; echo $TMPDIR
```

```
stderr: [] 9 figures
94 recordings read and reduced to 5 Hz in 5.9 min; every member's CRC-32 matched
What scipy returns: {'coordinates': 'MatlabOpaque', 'neuron': 'mat_struct', 'timestamp': 'MatlabOpaque'} (the tables `coordinates` and `timestamp` stay undecoded)
Fields of `neuron`: ['C', 'A', 'S'] ; footprints A: (360960, 211) (pixels x cells), the image's height and width not given
Columns of `coordinates`, SIT: ['VarName1', 'xh', 'yh', 'xProb', 'xn', 'yn', 'xb', 'yb', 'xt', 'yt', 'xbox', 'ybox', 'distance', 'angle', 'direction']
Columns, cohousing: ['VarName1', 'xh', 'yh', 'xProb', 'xn', 'yn', 'xb', 'yb', 'xt', 'yt', 'xh2', 'yh2', 'xn2', 'yn2', 'xb2', 'yb2', 'xt2', 'yt2', 'h2hDist', 'h2bDist', 'angle', 'direction1', 'direction2', 'direcDiff']
Fields of the _seg file: ['BehavChannel', 'BehavEndFN', 'BehavRawFN', 'BehavRawtime', 'BehavStartFN', 'BehavStartFtime', 'CaImgChannel', 'CaImgEndFN', 'CaImgRawFN', 'CaImgRawtime', 'CaImgStartFN', 'CaImgStartFtime', 'NeuEnd', 'NeuStart', 'mouseID', 'seg', 'ses
Enclosure position (xbox, ybox): mouse 1035 11.7, 26.8; mouse 1049 33.4, 43.2
Mouse 1035, share of frames with the head inside a 10 x 5 cm enclosure at its stated place 0.00%, at that of the other recordings 2.36%
Seeds +1000 to +4000, recordings that pass: [44, 44, 44, 43]
  strict rule for the ensemble                               con 0.1590 res 0.2062 sus 0.1682 | F(2, 60) = 2.023, p = 0.1412 | Tukey: con-res 0.1587, con-sus 0.9394, res-sus 0.3106
  csi.m as written, 40% or more                              con 0.0553 res 0.0351 sus 0.0331 | F(2, 60) = 8.595, p = 0.0005 | Tukey: con-res 0.0019, con-sus 0.0016, res-sus 0.9318
  csi.m as written, strict rule (the paper's analysis)       con 0.0561 res 0.0352 sus 0.0328 | F(2, 60) = 9.293, p = 0.0003 | Tukey: con-res 0.0013, con-sus 0.0009, res-sus 0.9075
  Share of frames above 5 cm/s by group: {'con': 31.4, 'res': 18.9, 'sus': 18.0} ; correlation with spatial information as csi.m computes it 0.82, as the Methods de
[... 7 more lines not kept]
```

**Agent**

Numbers match development exactly. Now the figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mont0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mont1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=entries/larosa-2025
cat > f3.py <<'P'
import re
s=open('nb2.py').read()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=rep(s,'seed(name + "/shift")','seed(name, 1)')
s=rep(s,'rb = seed(name, 0)','rb = seed(name, 2)')
s=rep(s,'mean CSI of the null {res.mean2.mean():.3f}")\n','''mean CSI of the null {res.mean2.mean():.3f}")
for k in range(1, 5):
    g = seed(name, 1 + 1000 * k); n2 = [shift_null(R[(q.group, q.mouse, q.session)], g) for _, q in Te.iterrows()]
    print(f"  seed +{1 + 1000 * k}: {sum(np.nanmean(n < c) > .95 for n, c in zip(n2, Te.csi))} pass; mean CSI of the null {np.mean([np.nanmean(n) for n in n2]):.3f}")
''')
s=rep(s,'ax.plot([0, .2], [0, .2]','ax.plot([0, .13], [0, .13]')
open('nb2.py','w').write(s)
t=open('nb3.py').read()
a=t.index('rng = seed("fig4c-stressed'); b=t.index('show("null, activity shifted in time (20 shifts)"')
t=t[:a]+'''def shifted(D, claim, k, mask):
    """Mean spatial information of each row's ensemble with the activity shifted in time, 20 shifts of a minute or more."""
    rng, out = seed(claim, k), []
    for _, q in D.iterrows():
        r = R[(q.group, q.mouse, "SIT" if q.session.startswith("SIT") else q.session)]; e = csds.ensemble(r["NeuP"], csds.bouts(mask(r, q.session))[1])
        out.append(np.mean([np.nanmean(csds.spatial_info(r, NeuP=np.roll(r["NeuP"][e], j, 1))) for j in rng.integers(300, r["frames"] - 300, 20)]))
    return np.array(out)
def seeds_line(D, value, claim, mask):
    q = [csds.two_way(D.assign(v=D[value] - shifted(D, claim, 1000 * k, mask)), "v") for k in range(5)]
    print("  minus the null, five seeds: group p", [round(x["p"], 3) for x in q], "; group means", [{g: round(float(v), 4) for g, v in x["ls"].items()} for x in q[1:]])
close = lambda r, s: csds.close_mask(r)
Te["si_null"] = shifted(Te, "fig4c-stressed-less-spatial-information", 0, close); Te["si_net"] = Te.si - Te.si_null
'''+t[b:]
t=rep(t,'show("spatial information minus the null", csds.two_way(Te, "si_net"), digits=4)\n','show("spatial information minus the null", csds.two_way(Te, "si_net"), digits=4)\nseeds_line(Te, "si", "fig4c-stressed-less-spatial-information", close)\n')
a=t.index('rng = seed("fig4c-sit'); b=t.index('print("activity shifted in time (20 shifts), reading (a):")')
t=t[:a]+'''sess_mask = lambda r, s: csds.sit_mask(r, s, trim=True)
k2 = k2.assign(si_null=shifted(k2, "fig4c-sit-susceptible-more-spatial-information", 0, sess_mask)); k2["si_net"] = k2.si_whole - k2.si_null
'''+t[b:]
t=rep(t,'csds.two_way(k2, "si_net"), digits=4)\n','csds.two_way(k2, "si_net"), digits=4)\nseeds_line(k2, "si_whole", "fig4c-sit-susceptible-more-spatial-information", sess_mask)\n')
open('nb3.py','w').write(t)
p=lambda s:re.split(r'(?m)^(?=# %% )',s)
open('t2.py','w').write(''.join(x for x in p(s) if 'above-shuffle' in x[:50])); open('t3.py','w').write(''.join(x for x in p(t) if 'fig4c' in x[:20]))
open('nb2h.py','w').write(next(x for x in p(s) if x.startswith('# %% helpers')))
P
v/bin/python f3.py && OMP_NUM_THREADS=1 timeout 300 v/bin/python run1.py $E nb0.py nb2h.py t2.py t3.py </dev/null > o5.txt 2>&1; sed -n '/>>>> claim:ens/,/>>>> claim:fig4c-str/p' o5.txt | cut -c1-260 | grep -v 'do not pass'; grep -A2 'null, act\|Tukey.*null\|minus the null\|^  *null' o5.txt | cut -c1-420; grep '^\[' o5.txt; grep -i error o5.txt
```

```
>>>> claim:ensemble-csi-above-shuffle
CSI above that of more than 95% of 10,000 shuffles: 44 of 69 recordings; {'con': '14 of 21', 'res': '17 of 28', 'sus': '13 of 20'}
Mean CSI 0.173, mean of the shuffles' 95th percentiles 0.166, mean of the shuffles 0.140
Mice whose recordings all pass: 9 of 27
Seeds +1000 to +4000, recordings that pass: [44, 44, 44, 43]
Stricter null, vector shifted in time and the ensemble chosen again (100 shifts): 18 of 69 recordings pass; mean CSI of the null 0.155
  seed +1001: 17 pass; mean CSI of the null 0.156
  seed +2001: 20 pass; mean CSI of the null 0.156
  seed +3001: 15 pass; mean CSI of the null 0.156
  seed +4001: 19 pass; mean CSI of the null 0.156
Only the frames of bouts in the vector: 45 of 69 pass
[14.5s]

>>>> claim:fig4c-stressed-less-spatial-information
  null, activity shifted in time (20 shifts)                 con 0.1584 res 0.2198 sus 0.1810 | F(2, 60) = 3.627, p = 0.0326 | Tukey: con-res 0.0288, con-sus 0.6454, res-sus 0.2393
  spatial information minus the null                         con -0.0026 res -0.0138 sus -0.0131 | F(2, 60) = 1.355, p = 0.2658 | Tukey: con-res 0.2840, con-sus 0.3888, res-sus 0.9949
  minus the null, five seeds: group p [0.266, 0.718, 0.286, 0.253, 0.188] ; group means [{'con': -0.008, 'res': -0.013, 'sus': -0.0127}, {'con': -0.0022, 'res': -0.0134, 'sus': -0.0129}, {'con': -0.0007, 'res': -0.0127, 'sus': -0.014}, {'con': -0.0018, 'res': -0.0135, 'sus': -0.0154}]
[4.2s]

--
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R= E=$R/entries/larosa-2025
cat > f4.py <<'P'
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
s=open('nb2.py').read(); i=s.index('print("Seeds +1000 to +4000'); j=s.index('print(f"Stricter null')
s=s[:i]+'''for k in range(1, 5):
    g = seed(name, 1000 * k); q5 = [(csds.shuffle_csi(*vectors(R[(q.group, q.mouse, q.session)]), g), q.csi) for _, q in Te.iterrows()]
    print(f"  seed +{1000 * k}: {sum((n < c).mean() > .95 for n, c in q5)} pass; mean of the 95th percentiles {np.mean([np.quantile(n, .95) for n, _ in q5]):.4f}")
'''+s[j:]
s=s.replace("mean of the shuffles' 95th percentiles {res.p95.mean():.3f}","mean of the shuffles' 95th percentiles {res.p95.mean():.4f}"); open('nb2.py','w').write(s)
sub('text.py',[("17 of 69 pass, and the null's mean CSI is 0.156 against 0.173","18 of 69 pass (15 to 20 under the other seeds), and the null's mean CSI is 0.155 against 0.173"),
("and these are the three.'''","and these are the three. The axes of every figure hold all points; bars are group means and diamonds the paper's means.'''"),
("nothing is left when it is subtracted (p = 0.92)","nothing is left when it is subtracted (p = 0.92, and 0.83 to 0.91 under the other seeds)")])
sub('att.py',[("With only the frames of bouts, 46 of 69 pass","With only the frames of bouts, 45 of 69 pass"),("17 of 69 pass (null mean CSI 0.156)","18 of 69 pass (15 to 20 under four other seeds; null mean CSI 0.155)"),
("(group p = 0.27 after subtraction)","(group p = 0.27 after subtraction, 0.19 to 0.72 under four other seeds)"),
("nothing is left after subtraction (p = 0.92)","nothing is left after subtraction (p = 0.92, 0.83 to 0.91 under four other seeds)")])
P
v/bin/python f4.py
cat > readme.py <<'P'
import sys,yaml
from outcomes import O,label
order=[c['id'] for c in yaml.safe_load(open(sys.argv[1]+'/../../claims/larosa-2025.yaml'))['claims']]
t='''# Larosa et al. (2025) from ZENODO:14647059

Tests the findings of [Larosa et al. (2025)](https://doi.org/10.1016/j.bpsgos.2025.100455) on
[ZENODO:14647059](https://doi.org/10.5281/zenodo.14647059), the only version of the record. It holds
the tracking and CA1 miniscope recordings of 9 control, 10 resilient and 8 susceptible mice during
cohousing with an aggressor (72 recordings) and in the social interaction test (22). The second
cohort, the social memory tests and the attack and weight data of the paper are not in it.

| Claim | Outcome |
|---|---|
'''+'\n'.join(f"| {O[i]['short']} | {label(O[i])} |" for i in order)+'''

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

The measures match the paper's own values recording by recording. Two results turn on a difference
between the paper's code and its Methods: the size of the ensembles (Figure 3C) and their spatial
information in cohousing (Figure 4C). Results that rest on an assumption concern zones of the
interaction test, the matching of neurons across sessions, the scoring of approaches, and tests the
paper does not name. The lower number of social bouts of susceptible mice in the interaction test
follows from shorter sessions in three of them.

Checks made on the data: counts of mice, sessions and neurons against the paper; sampling rates;
the span of the tracking against the 44 cm field; duplicated files and recordings; the common clock of
video and imaging, through the relation of activity to running speed (seen in 81 of 94 recordings
singly); and every measure against the paper's table of values.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/larosa-2025-01.yaml`](../../attempts/larosa-2025-01.yaml).

- `reproduce_larosa_2025.ipynb`: the analysis. It takes about ten minutes, six of them reading the
  files (2.5 GB, streamed).
- `csds.py`: reading the recordings, bouts, ensembles, similarity, spatial information, zones and the
  paper's statistics.
- `cellreg.py`: matching neurons across sessions, after CellReg.
'''
open(sys.argv[1]+'/README.md','w').write(t)
P
PY=python; $PY build.py $E; $PY readme.py $E; $PY att.py $R/attempts/larosa-2025-01.yaml
cd $R; python tools/entry.py check entries/larosa-2025 2>&1 | tail -15
time OMP_NUM_THREADS=1 timeout 3000 python tools/entry.py all entries/larosa-2025 2>&1 | tail -4; date -u
cat $TMPDIR/w/o5.txt >> $TMPDIR/w/o4.txt; python $TMPDIR/w/ext.py $TMPDIR/w | grep -v 'strict rule\|csi.m as\|Columns\|Fields\|scipy'
```

```
124 cells; em dash 0 rather 0
Counter({'reproduced': 22, 'blocked': 9, 'not_reproduced': 5, 'partially_reproduced': 2})
0 error(s)
Installed kernelspec registry-larosa-2025 in executed/larosa-2025/.venv/share/jupyter/kernels/registry-larosa-2025
0 error(s)
pass  reproduce_larosa_2025.ipynb  (557 s)

real	9m33.195s
user	5m3.569s
sys	0m16.344s
Sun Dec 27 07:30:08 UTC 2026
stderr: [] 9 figures
94 recordings read and reduced to 5 Hz in 6.4 min; every member's CRC-32 matched
Enclosure position (xbox, ybox): mouse 1035 11.7, 26.8; mouse 1049 33.4, 43.2
Mouse 1035, share of frames with the head inside a 10 x 5 cm enclosure at its stated place 0.00%, at that of the other recordings 2.36%
Mean CSI 0.173, mean of the shuffles' 95th percentiles 0.1665, mean of the shuffles 0.140
  seed +1000: 44 pass; mean of the 95th percentiles 0.1665
  seed +2000: 44 pass; mean of the 95th percentiles 0.1666
  seed +3000: 44 pass; mean of the 95th percentiles 0.1666
  seed +4000: 43 pass; mean of the 95th percentiles 0.1665
[... 2 more lines not kept]
```

**Agent**

Final run passed with numbers unchanged. Last steps are the handover, clean-up and a check of what changed in the repo.

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/larosa-2025 2>&1 | tail -5; ls -R executed/larosa-2025/handover | head -20
grep -c 'Result:\|## Summary' executed/larosa-2025/handover/*.ipynb
rm -rf entries/larosa-2025/__pycache__; python tools/entry.py check entries/larosa-2025 | tail -3; git status --short; git check-ignore executed; ls -la entries/larosa-2025; python - <<'P'
import yaml,collections
a=yaml.safe_load(open('attempts/larosa-2025-01.yaml')); print(len(a['outcomes']),collections.Counter(o['outcome'] for o in a['outcomes']),sum(bool(o.get('assumed')) for o in a['outcomes']),len(a['findings']))
P
date -u
```

```
wrote executed/larosa-2025/handover
executed/larosa-2025/handover:
cellreg.py
csds.py
larosa-2025.yaml
reproduce_larosa_2025.ipynb
0
0 error(s)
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
?? attempts/larosa-2025-01.yaml
?? entries/larosa-2025/
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  find entries/larosa-2025/.claude scripts | xargs ls -lad; git status --short --untracked-files=all entries attempts scripts
```

```
drwxr-xr-x 3 runner runner  4096 Dec 27 05:50 entries/larosa-2025/.claude
drwx------ 2 runner runner  4096 Dec 27 05:50 entries/larosa-2025/.claude/.cc-writes
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 05:14 scripts
?? attempts/larosa-2025-01.yaml
?? entries/larosa-2025/README.md
?? entries/larosa-2025/cellreg.py
?? entries/larosa-2025/csds.py
?? entries/larosa-2025/entry.yaml
?? entries/larosa-2025/reproduce_larosa_2025.ipynb
?? entries/larosa-2025/requirements.in
?? entries/larosa-2025/requirements.lock.txt
?? scripts
```

**Agent**

The larosa-2025 attempt is finished through step 6. The entry passes its check, the final clean run passed in 557 s, and the handover package is built in `executed/larosa-2025/handover/`. I did not verify my own work, and nothing is committed or pushed.

The new files are `entries/larosa-2025/` and `attempts/larosa-2025-01.yaml`. The claims file is unchanged.

## 1. Outcomes

The claims file has 38 claims: 22 reproduced, 2 partially reproduced, 5 not reproduced and 9 blocked. "(A)" marks the 10 outcomes that rest on a stated assumption.

| Claim | Outcome |
|---|---|
| figs1b-susceptible-less-interaction | Partially reproduced (A) |
| figs1c-susceptible-more-corner | Partially reproduced (A) |
| figs1d-similar-defeat-experience | Blocked, data_missing |
| fig1c-resilient-smaller-distance | Reproduced |
| fig1c-resilient-smaller-angle | Reproduced |
| fig1d-sit-resilient-closer | Reproduced |
| fig1d-sit-stressed-angle-drops | Reproduced |
| fig1d-sit-session2-group-effects | Reproduced |
| fig2a-stressed-more-close-time | Reproduced |
| figs2a-resilient-less-far-time | Reproduced |
| fig2a-susceptible-more-facing | Reproduced |
| fig2a-susceptible-facing-increases | Reproduced |
| figs2b-no-compass-difference | Reproduced |
| figs2c-stressed-move-less | Reproduced |
| figs2d-resilient-higher-spike-rate | Reproduced |
| ensemble-csi-above-shuffle | Reproduced (A) |
| ensemble-csi-other-vectors | Reproduced (A) |
| fig2d-ensemble40-close-over-far | Reproduced |
| fig2d-ensemble10-no-distance-effect | Not reproduced (A) |
| fig3a-close-over-far-except-susceptible-def2 | Reproduced |
| fig3b-resilient-higher-csi | Reproduced |
| fig3c-resilient-larger-ensemble | Not reproduced |
| fig3d-half-of-neurons-reactivate | Not reproduced (A) |
| fig3d-ensemble-reactivation-comparable | Reproduced (A), narrowly |
| fig3e-susceptible-less-ensemble-reactivation | Not reproduced (A) |
| fig4a-similar-bout-number-cohousing | Reproduced |
| fig4a-susceptible-fewer-sit-bouts | Reproduced, but explained by session length |
| fig4b-stressed-fewer-approaches | Reproduced (A) |
| fig4b-stressed-more-escapes | Blocked, methods_underspecified |
| fig4c-stressed-less-spatial-information | Not reproduced |
| fig4c-sit-susceptible-more-spatial-information | Reproduced (A) |
| figs3, figs4, fig5b (four claims), fig5d | Blocked, data_missing |

- **Two results turn on code that differs from the Methods.**
  - Ensemble size (Figure 3C) gives p = 0.066 with "at least 40%" and p = 0.029 with the code's stricter rule.
  - Spatial information (Figure 4C) gives the paper's result only with `csi.m` as written. Computed as the Methods define it, controls are lowest and there is no group effect.
- **Weak support behind some reproduced claims.**
  - The group effects on path length and spike rate are not significant with one value per mouse.
  - The CSI (ensemble–interaction similarity) group difference disappears once each recording's own shuffles are subtracted.
  - About half of the close-against-far difference comes from choosing the ensemble on the same bouts.
  - The group difference in spatial information in the social interaction test (SIT) also appears in time-shifted activity.

## 2. Dataset, assumptions and questions

**The dataset**
- The measures match the paper's own per-recording values closely, mostly within 2%.
- **SIT session length:** most sessions last about 300 s, not the stated 150 s. Three of six susceptible mice and one control have sessions of 155 to 190 s.
- **Missing data:** the SIT of resilient mouse 3472, and everything behind Figures S1D, S3, S4 and 5.
- **Duplicates:** the SI1 and SI2 files are identical for all 22 mice, and each holds both sessions.
- **Documentation:** columns, session fields, pixel scale and image size are not described.
- **Clock:** the video clock has gaps in 7 recordings.
- **Sync check:** the shared clock of video and imaging could be confirmed individually in 81 of 94 recordings.

**Main assumptions**
- SIT zones are applied to the tracked head, over the first 150 s of each session.
- CellReg was rewritten in Python with its defaults and 0.93 µm per pixel (0.6 and 1.3 were also run).
- Approaches are scored by each animal's own movement in the 25 frames before the event.

**Questions for the paper's authors**
- How is a reactivated neuron defined, and which CellReg settings and pixel scale were used?
- How were approaches and escapes scored?
- Which window, body point and corner size were used for the SIT zones?
- Which frames enter spatial information in the SIT?
- How was CSI compared across vectors, and did every recording pass the shuffle test?
- Which test supports the 10% ensemble being similar at both distances?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Readings that all fail but clearly miss the paper's measure.** No escape rule supported the claim, but controls left first in 43 to 63% of bouts, against 11% in the paper. I blocked the claim instead of calling it not reproduced.
2. **A natural reading the criterion does not list (fig3d).** Neurons found in any other session give 53 to 57%, which would be a partial result. I kept the outcome on the listed readings and reported this one.
3. **When to set `assumed`.** The protocol does not say whether it applies when only one listed reading holds. I set it wherever the outcome depends on that choice.
4. **Sessions that differ from the paper's stated length.** I used 150 s where the criterion says so and the marked sessions elsewhere, and showed both.
5. **Recordings the paper leaves out without saying so.** I followed its n, showed the full set for the main affected measures, and recorded a finding.
6. **`measured` when no reading matches.** I gave the first listed reading.
7. **Severity of duplicated files.** The table's example suggests `critical`. I chose `major`, because the session limits inside the files reveal the duplication.
8. **The paper's supplementary values as a reference.** The protocol does not cover using them for comparison, so I listed them under `inputs`; they decide no outcome.

## 4. Runtime and failures

- The work ran from 05:15 to 07:31 UTC. About six minutes of each full run is streaming the files.
- One development command hung for an hour because of my own mistake (a process waiting for input). No results were affected.
- An empty `.claude` folder made by the sandbox sits in `entries/larosa-2025/`, along with placeholder files at the repo root (`.bashrc`, `scripts` and others). I left them alone; they should not be committed.

## End of run

83 turns, 123 minutes, $10.15 at API prices, result: success.
